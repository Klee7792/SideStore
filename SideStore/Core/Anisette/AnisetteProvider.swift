//
//  AnisetteProvider.swift
//  SideStore
//
//  Created by Magesh K on 8/9/26.
//  Copyright © 2026 SideStore. All rights reserved.
//

import Foundation
import SideSign

enum AnisetteProvider {
    static func fetch(handler: AnisetteServerHandler? = nil) async throws -> ALTAnisetteData {
        if UserDefaults.standard.useOnDeviceAnisette {
            debugLog("[AnisetteProvider] Fetching anisette via On-Device Anisette (ODA)...")
            return try await OnDeviceAnisetteManager.shared.fetchAnisetteData()
        } else {
            debugLog("[AnisetteProvider] Fetching anisette via remote server...")
            return try await fetchRemote(handler: handler)
        }
    }

    private static func fetchRemote(handler: AnisetteServerHandler? = nil) async throws -> ALTAnisetteData {
        let serverUrlStrings = await AnisetteServersManager.shared.getActiveServerURLs()
        var servers = serverUrlStrings.compactMap { URL(string: $0) }
        if servers.isEmpty {
            // Sign-in falls back to the same list, so its identity has to stay usable without a synced one.
            servers = AppConstants.Anisette.Servers.preferredForSignIn.compactMap { URL(string: $0) }
        }
        guard !servers.isEmpty else {
            throw AnisetteError.noServersConfigured
        }

        let lastServer = UserDefaults.standard.menuAnisetteURL
        let startIndex = servers.firstIndex(where: { $0.absoluteString == lastServer }) ?? 0

        let provider = SideSign.AnisetteDataManager.shared
        let existingBlob = AnisetteConfigManager.shared.anisetteAdiBlob.flatMap { Data(base64Encoded: $0) }
        let identifier = await AnisetteConfigManager.shared.resolveDeviceIdentifier()
        let headers = await AnisetteConfigManager.shared.makeRequestHeaders()

        let (anisetteData, newAdiBlob) = try await provider.fetchAnisetteDataWithFailover(
            servers: UserDefaults.standard.disableAnisetteRotation ? [servers[startIndex]] : servers,
            startIndex: startIndex,
            identifier: identifier,
            existingAdiBlob: existingBlob,
            headers: headers,
            onError: { error in
                if let anisetteError = error as? SideSign.AnisetteError,
                   case .outdatedV1Server(let serverURL, _) = anisetteError {
                    if UserDefaults.standard.defaultServerURL == serverURL.absoluteString {
                        return true
                    }
                    if let handler = handler {
                        let shouldContinue = try await handler.warnOutdatedAnisetteServer()
                        if shouldContinue {
                            UserDefaults.standard.defaultServerURL = serverURL.absoluteString
                        }
                        return shouldContinue
                    }
                }
                return false
            },
            onSuccess: { successfulServer in
                UserDefaults.standard.menuAnisetteURL = successfulServer.absoluteString
                debugLog("[AnisetteProvider] Successfully fetched Anisette data from \(successfulServer.absoluteString)")
            }
        )

        if let freshBlob = newAdiBlob {
            AnisetteConfigManager.shared.anisetteAdiBlob = freshBlob.base64EncodedString()
        }

        return anisetteData
    }
}

// MARK: - Sign-in

/// An anisette identity that is only kept once Apple has accepted it.
struct SignInIdentity: Sendable {
    let identifier: UUID
    let adiBlob: Data
    let serialNumber: String
}

extension AnisetteProvider {
    /// Servers in the order sign-in asks them.
    static func signInServers() async -> [URL] {
        var active = await AnisetteServersManager.shared.getActiveServerURLs()
        if active.isEmpty {
            // The list is not synced at launch while On-Device Anisette is on.
            _ = try? await AnisetteServersManager.shared.syncWithRemote()
            active = await AnisetteServersManager.shared.getActiveServerURLs()
        }
        let preferred = AppConstants.Anisette.Servers.preferredForSignIn
        if active.isEmpty { active = preferred }

        let selected = UserDefaults.standard.menuAnisetteURL
        if UserDefaults.standard.disableAnisetteRotation, let url = URL(string: selected) {
            return [url]
        }

        let ordered = active.filter { $0 == selected }
            + preferred.filter { $0 != selected && active.contains($0) }
            + active.filter { $0 != selected && !preferred.contains($0) }
        return ordered.compactMap { URL(string: $0) }
    }

    /// Headers for one sign-in attempt. Nothing is saved: a refused identity must not replace a working one.
    static func fetchForSignIn(_ attempt: SignInAttempt) async throws -> (data: ALTAnisetteData, identity: SignInIdentity) {
        let config = AnisetteConfigManager.shared
        let provider = SideSign.AnisetteDataManager.shared

        var identifier = UUID()
        var savedBlob: Data?
        // Only reuse an identity whose serial we know, so provisioning and sign-in always agree.
        if attempt.reusesSavedIdentity,
           let savedSerial = UserDefaults.standard.signInAnisetteSerialNumber,
           !savedSerial.isEmpty,
           let blob = config.anisetteAdiBlob.flatMap({ Data(base64Encoded: $0) }) {
            identifier = await config.resolveDeviceIdentifier()
            savedBlob = blob
        }

        var headers = await config.makeRequestHeaders(client: attempt.client)
        // One synthetic serial per identity, used for both provisioning and every Apple request.
        let signInSerial = headers.serialNumber ?? randomSyntheticSerial()
        if savedBlob == nil {
            headers.serialNumber = signInSerial
        }

        provider.clearCache()
        var (data, newBlob) = try await provider.fetchAnisetteData(
            mode: .remote(server: attempt.server),
            identifier: identifier,
            existingAdiBlob: savedBlob,
            headers: headers
        )
        data.serialNumber = signInSerial
        guard let blob = newBlob ?? savedBlob else {
            throw SideSign.AnisetteError.invalidAnisetteData
        }
        return (data, SignInIdentity(identifier: identifier, adiBlob: blob, serialNumber: signInSerial))
    }

    /// 12 characters, 4th character "0" so it cannot be a real Mac serial.
    /// Apple started refusing the all-zero C02000000000 with -20970 on 2027-01-01;
    /// each identity picks a fixed random serial in C02000010000...C02000019999.
    private static func randomSyntheticSerial() -> String {
        "C0200001" + String(format: "%04d", Int.random(in: 0...9999))
    }

    /// Keeps the identity Apple accepted, with the server and client it belongs to.
    static func save(_ identity: SignInIdentity, from attempt: SignInAttempt) {
        let config = AnisetteConfigManager.shared
        config.anisetteIdentifier = identity.identifier.uuidString
        config.anisetteAdiBlob = identity.adiBlob.base64EncodedString()
        config.signInClient = attempt.client
        UserDefaults.standard.signInAnisetteSerialNumber = identity.serialNumber
        UserDefaults.standard.menuAnisetteURL = attempt.server.absoluteString
        // Later requests have to come from the same kind of identity.
        UserDefaults.standard.useOnDeviceAnisette = false
        SideSign.AnisetteDataManager.shared.clearCache()
    }
}
