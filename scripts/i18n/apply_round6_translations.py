#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Round 6 i18n: append translations for newly extracted keys and update
existing entries affected by the App ID / App Group terminology change."""
import json
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO / "scripts" / "i18n"))
from extract_strings import unescape_tsv_field  # noqa: E402

TSV = REPO / "scripts" / "i18n" / "translations_zh_Hans.tsv"
EXTRACTED = REPO / "scripts" / "i18n" / "extracted.json"
KEEP = REPO / "scripts" / "i18n" / "keep_english.txt"

NL = "\n"

# New translations: key (real string) -> Chinese value (real string).
NEW = {
    "%@ (%@)": "%1$@（%2$@）",
    "%@, %@ (%@)": "%1$@，%2$@（%3$@）",
    "%lld features": "%lld 项功能",
    "%lld Files": "%lld 个文件",
    "%lld Folders": "%lld 个文件夹",
    "%lld items": "%lld 个项目",
    "'%1$@' exists on the Apple Developer Portal. Do you want to delete it from Apple's servers as well, or only delete the local cache?": "“%1$@”已存在于 Apple 开发者网站上。要从 Apple 的服务器上一起删除它，还是只删除本地缓存？",
    "'Device IP' is mandatory. 'RemotePair Port' is optional (prefers auto-discovery or default %@).": "“Device IP”为必填项。“RemotePair Port”为可选项（优先自动发现，默认为 %1$@）。",
    "(%@)": "（%1$@）",
    "0 items (Zero KB)": "0 个项目（0 KB）",
    "1 File": "1 个文件",
    "1 Folder": "1 个文件夹",
    "A provisioning profile for the app could not be found: %1$@": "找不到该应用的描述文件：%1$@",
    "Advertising server...": "正在广播服务器…",
    "An error occurred during pairing.": "配对过程中发生错误。",
    "An error occurred during pairing: %1$@": "配对过程中发生错误：%1$@",
    "An error occurred while clearing the cache: %1$@": "清除缓存时发生错误：%1$@",
    "An error occurred while using SideJIT: %1$@": "使用 SideJIT 时发生错误：%1$@",
    "An item named “%1$@” already exists in this folder. Enter a new name to copy:": "此文件夹中已存在名为“%1$@”的项目。输入一个新名称以拷贝：",
    "An unknown error occurred.": "发生未知错误。",
    "App Backups Directory": "应用备份目录",
    "App Bundle ID": "应用 Bundle ID",
    "App Group": "应用群组",
    "App Group Container (%@)": "应用群组容器（%1$@）",
    "App Groups (%lld)": "应用群组（%lld）",
    "App ID (Identifier)": "应用 ID（标识符）",
    "Architectures": "架构",
    "Are you sure you want to delete %1$@%2$@? This will also remove any associated provisioning profiles.": "确定要删除 %1$@%2$@ 吗？此操作还会移除所有关联的描述文件。",
    "Are you sure you want to delete '%1$@' (%2$@) from Apple Developer Portal?": "确定要从 Apple 开发者网站删除“%1$@”（%2$@）吗？",
    "Are you sure you want to delete '%1$@' (%2$@) from the Apple Developer Portal?": "确定要从 Apple 开发者网站删除“%1$@”（%2$@）吗？",
    "Are you sure you want to delete '%1$@' from local storage? Any apps assigned to this profile will revert to default.": "确定要从本地存储中删除“%1$@”吗？分配至此描述文件的所有应用将恢复为默认设置。",
    "Are you sure you want to delete '%1$@' from the Apple Developer Portal?": "确定要从 Apple 开发者网站删除“%1$@”吗？",
    "Are you sure you want to disable '%1$@' on the Apple Developer Portal? Disabled devices will not be included in newly generated provisioning profiles.": "确定要在 Apple 开发者网站上停用“%1$@”吗？停用的设备将不会包含在新生成的描述文件中。",
    "Are you sure you want to permanently delete these %1$lld items?": "确定要永久删除这 %1$lld 个项目吗？",
    "Are you sure you want to revoke '%1$@' on the Apple Developer Portal? This action cannot be undone.": "确定要在 Apple 开发者网站上吊销“%1$@”吗？此操作无法撤销。",
    "Assigned: %@": "已分配：%1$@",
    "Associated Certificates (%lld)": "关联的证书（%lld）",
    "Associated Devices (%lld)": "关联的设备（%lld）",
    "Available Space: %@": "可用空间：%1$@",
    "Bulk Rename %1$lld Items": "批量重命名 %1$lld 个项目",
    "Bundle ID": "Bundle ID",
    "CDHash": "CDHash",
    "Capabilities & Features (%lld)": "功能与特性（%lld）",
    "Cert: %@": "证书：%1$@",
    "Certificate Serial": "证书序列号",
    "Certificates (%1$lld/%2$lld)": "证书（%1$lld/%2$lld）",
    "Certificates (%lld)": "证书（%lld）",
    "Connecting to device...": "正在连接设备…",
    "Created": "创建时间",
    "Created Date": "创建日期",
    "Current Device UDID not available": "当前设备 UDID 不可用",
    "Delete %1$lld Selected Items?": "删除选中的 %1$lld 个项目？",
    "Delete All (%lld)": "全部删除（%lld）",
    "Delete “%1$@”?": "删除“%1$@”？",
    "Developer Disk Image (DDI)": "开发者磁盘镜像（DDI）",
    "Device": "设备",
    "Device Connected": "设备已连接",
    "Device Reachability (Ping)": "设备可达性（Ping）",
    "Devices (%1$lld/%2$lld)": "设备（%1$lld/%2$lld）",
    "Encrypted (DRM)": "已加密（DRM）",
    "Ensure both devices are on the same Wi-Fi.": "确保两台设备连接同一个 Wi-Fi。",
    "Enter a base name (items will be renamed Name_1, Name_2...):": "输入一个基础名称（项目将被重命名为 Name_1、Name_2……）：",
    "Enter a new name:": "输入新名称：",
    "Enter the 6-digit code shown on your Apple TV / device screen.": "输入你的 Apple TV / 设备屏幕上显示的 6 位数字码。",
    "Enter the pairing code shown below on your other device settings screen.": "在另一台设备的设置界面上输入下方显示的配对码。",
    "Entry Point": "入口点",
    "Expiration Date": "失效日期",
    "Expires": "失效日期",
    "Expires: %@": "有效期至：%1$@",
    "Fetched Device UDID: %1$@...": "已获取设备 UDID：%1$@……",
    "File": "文件",
    "Format Version": "格式版本",
    "Found certificate '%1$@' in this profile, but no matching private key (.p12) was found in SideStore." + NL + NL + "Continuing means this profile will not be usable for signing apps until a matching signing certificate with private key is imported.": "此描述文件中包含证书“%1$@”，但 SideStore 中未找到匹配的私钥（.p12）。" + NL + NL + "继续导入意味着，在导入带有私钥的匹配签名证书之前，此描述文件无法用于签名应用。",
    "Found matching signing certificate '%1$@' with private key in SideStore." + NL + NL + "Would you like to link and save this profile?": "在 SideStore 中找到带有私钥的匹配签名证书“%1$@”。" + NL + NL + "要关联并保存此描述文件吗？",
    "Free Developer Profile": "免费开发者描述文件",
    "Group ID: %@": "群组 ID：%1$@",
    "ID: %@": "ID：%1$@",
    "Import canceled: %1$@": "已取消导入：%1$@",
    "Initiating pairing handshake on %1$@:%2$@...": "正在与 %1$@:%2$@ 发起配对握手……",
    "Installed Date": "安装日期",
    "Invalid parameters: " + NL + "%1$@": "参数无效：" + NL + "%1$@",
    "Invalid server response: %1$@": "服务器响应无效：%1$@",
    "IPSec/IKEv2 Tunnel": "IPSec/IKEv2 隧道",
    "Local VPN": "本地 VPN",
    "Machine Identifier": "机器标识符",
    "Managed By": "管理者",
    "Manual (Portal)": "手动（门户网站）",
    "Min iOS": "最低 iOS 版本",
    "Min OS Version": "最低系统版本",
    "Minimuxer has not been started yet: %1$@" + NL + NL + "Please complete pairing or start minimuxer before performing operations.": "minimuxer 尚未启动：%1$@" + NL + NL + "执行操作前请先完成配对或启动 minimuxer。",
    "N/A": "不适用",
    "Network Connection Error:" + NL + "%1$@" + NL + NL + "Please connect to Wi-Fi before attempting further operations.": "网络连接错误：" + NL + "%1$@" + NL + NL + "请先连接 Wi-Fi 再尝试操作。",
    "Network Connectivity": "网络连接",
    "No": "否",
    "No App Groups found on Developer Portal.": "开发者网站上未找到应用群组。",
    "No App IDs registered on Developer Portal.": "开发者网站上尚未注册应用 ID。",
    "No certificates found on Developer Portal.": "开发者网站上未找到证书。",
    "No devices registered on Developer Portal.": "开发者网站上尚未注册设备。",
    "No matching App Groups found.": "未找到匹配的应用群组。",
    "No matching App IDs found.": "未找到匹配的应用 ID。",
    "No matching certificates found.": "未找到匹配的证书。",
    "No matching devices found.": "未找到匹配的设备。",
    "No matching Provisioning Profiles found.": "未找到匹配的描述文件。",
    "No matching provisioning profiles found.": "未找到匹配的描述文件。",
    "No Provisioning Profiles found on Developer Portal.": "开发者网站上未找到描述文件。",
    "No provisioning profiles installed. Tap '+' to import or pull to refresh.": "尚未安装描述文件。轻点“+”导入，或下拉刷新。",
    "No registered %@ devices found on this team.": "此团队下未找到已注册的 %1$@ 设备。",
    "No supported update could be found for “%1$@”.": "找不到“%1$@”支持的更新。",
    "Open Remote Pairing on your Apple TV / Vision Pro / host device to discover this server.": "在你的 Apple TV / Vision Pro / 主机设备上打开“远程配对”以发现此服务器。",
    "Override Peer IP": "覆盖对端 IP",
    "Pairing Failed": "配对失败",
    "Pairing file": "配对文件",
    "Pairing Required: %1$@" + NL + NL + "Without a valid pairing file, SideStore operations cannot connect to your device. Please pair your device or import a valid pairing file.": "需要配对：%1$@" + NL + NL + "没有有效的配对文件，SideStore 操作将无法连接你的设备。请配对你的设备或导入有效的配对文件。",
    "Paste": "粘贴",
    "Paste %1$lld Items": "粘贴 %1$lld 个项目",
    "Paste “%1$@”": "粘贴“%1$@”",
    "Path": "路径",
    "Please enter Apple ID password for %@ to complete sign-in.": "请输入 %1$@ 的 Apple ID 密码以完成登录。",
    "Portal ID": "门户网站 ID",
    "Private Documents": "私有文档",
    "Profile Created": "描述文件创建时间",
    "Profile Expires": "描述文件失效时间",
    "public only": "仅公钥",
    "Ready to pair": "准备配对",
    "Refreshed Date": "刷新日期",
    "Registered App IDs (%lld)": "已注册的应用 ID（%lld）",
    "Registered Devices (%lld)": "已注册的设备（%lld）",
    "Remote Endpoint IP": "远程端点 IP",
    "Remote Server": "远程服务器",
    "Rename Item": "重命名项目",
    "Rename “%1$@”": "重命名“%1$@”",
    "Serial: %@": "序列号：%1$@",
    "SideStore could not determine this device's UDID: %1$@" + NL + NL + "Please replace your pairing using iloader or idevice_pair.": "SideStore 无法确定此设备的 UDID：%1$@" + NL + NL + "请使用 iloader 或 idevice_pair 重新配对。",
    "SideStore is unable to reach the device endpoint:" + NL + "%1$@" + NL + NL + "Please check your Connection Configuration in Settings.": "SideStore 无法访问设备端点：" + NL + "%1$@" + NL + NL + "请在设置中检查你的连接配置。",
    "SideStore was denied permission to launch %1$@.": "SideStore 未获准启动 %1$@。",
    "SideStore's shared app group “%1$@” could not be accessed.": "无法访问 SideStore 的共享应用群组“%1$@”。",
    "Signer: %@": "签名者：%1$@",
    "Signing Rules": "签名规则",
    "Size": "大小",
    "Success!": "成功！",
    "Successfully paired with %1$@ (%2$@)!" + NL + "Pairing file saved to documents.": "已成功与 %1$@（%2$@）配对！" + NL + "配对文件已存储到“文件”。",
    "Tap Start to advertise this device on the local network.": "轻点“启动”即可在局域网中广播此设备。",
    "Team ID": "团队 ID",
    "Team ID: %@": "团队 ID：%1$@",
    "Team Identifier": "团队标识符",
    "Team Name": "团队名称",
    "Temporary Directory (tmp)": "临时目录（tmp）",
    "The app bundle could not be found: %1$@": "找不到应用 bundle：%1$@",
    "The app is in an invalid format: %1$@": "应用格式无效：%1$@",
    "The app's Info.plist could not be found: %1$@": "找不到应用的 Info.plist：%1$@",
    "The current pairing file is invalid. Reason: %1$@" + NL + NL + "Please make sure to input a valid pairing file! If the issue persists, replace your pairing with iloader or idevice_pair.": "当前配对文件无效。原因：%1$@" + NL + NL + "请务必导入有效的配对文件！如果问题仍然存在，请使用 iloader 或 idevice_pair 重新配对。",
    "The following action(s) from sign-in are required to complete account setup:" + NL + NL + "%1$@": "需要完成以下来自登录的操作以完成账户设置：" + NL + NL + "%1$@",
    "The signing certificate used to install “%1$@” has expired. Please re-sign or reinstall the app.": "用于安装“%1$@”的签名证书已过期。请重新签名或重新安装该应用。",
    "The signing certificate used to install “%1$@” was revoked on the Apple Developer portal. Please re-sign or reinstall the app.": "用于安装“%1$@”的签名证书已在 Apple 开发者网站上被吊销。请重新签名或重新安装该应用。",
    "this App Group": "此应用群组",
    "this App ID": "此应用 ID",
    "this certificate": "此证书",
    "This profile": "此描述文件",
    "this profile": "此描述文件",
    "This provisioning profile contains %1$lld developer certificate(s), but none match any signing certificates in SideStore." + NL + NL + "Continuing means this profile will not be usable for signing apps until a matching signing certificate with private key is imported.": "此描述文件包含 %1$lld 个开发者证书，但均与 SideStore 中的任何签名证书都不匹配。" + NL + NL + "继续导入意味着，在导入带有私钥的匹配签名证书之前，此描述文件无法用于签名应用。",
    "This will permanently delete all %1$lld provisioning profile(s) for team '%2$@' on Apple's developer portal. SideStore will automatically generate fresh profiles on next app install or refresh.": "此操作将永久删除团队“%2$@”在 Apple 开发者网站上的全部 %1$lld 个描述文件。SideStore 会在下次安装或刷新应用时自动生成新的描述文件。",
    "Total Sealed Files": "封存文件总数",
    "Tunnel Iface IP": "隧道接口 IP",
    "Tunnel Peer IP": "隧道对端 IP",
    "Type: %@": "类型：%1$@",
    "until it expires automatically after the remaining days of its usual 7-day validity.": "在通常 7 天有效期的剩余天数结束后自动过期。",
    "until it expires automatically in %lld days (from its usual 7-day validity).": "在 %lld 天（基于通常的 7 天有效期）后自动过期。",
    "until it expires automatically in 1 day (from its usual 7-day validity).": "在 1 天（基于通常的 7 天有效期）后自动过期。",
    "Uses Main Profile": "使用主描述文件",
    "UUID": "UUID",
    "Version 1 (SHA-1)": "版本 1（SHA-1）",
    "Version 2 (SHA-256)": "版本 2（SHA-256）",
    "VPN Connection Error:" + NL + "%1$@" + NL + NL + "Please make sure LocalDevVPN is connected and running properly.": "VPN 连接错误：" + NL + "%1$@" + NL + NL + "请确保 LocalDevVPN 已正确连接并正在运行。",
    "VPN Tunnel (utun)": "VPN 隧道（utun）",
    "Waiting for connection...": "等待连接……",
    "Warning: Deleting %1$@%2$@ does not free up an App ID slot." + NL + NL + "This App ID will become reserved and will not be available for use %3$@" + NL + NL + "Are you sure you want to delete it?": "警告：删除 %1$@%2$@ 不会释放应用 ID 名额。" + NL + NL + "此应用 ID 将被保留，在 %3$@ 之前不可使用。" + NL + NL + "确定要删除它吗？",
    "Xcode (Team Profile)": "Xcode（团队描述文件）",
    "Yes": "是",
    "Yes (Xcode Cloud)": "是（Xcode Cloud）",
    "Your active custom/third-party signing certificate (Team: %1$@) has expired." + NL + NL + "If you did not intend to use a custom certificate, please reset it in Settings -> Advanced -> Certificates.": "你当前生效的自定义/第三方签名证书（团队：%1$@）已过期。" + NL + NL + "如果你并非有意使用自定义证书，请在 设置 -> 高级设置 -> 证书 中重置。",
    "Your active custom/third-party signing certificate (Team: %1$@) was revoked on the Developer Portal." + NL + NL + "If you did not intend to use a custom certificate, please reset it in Settings -> Advanced -> Certificates.": "你当前生效的自定义/第三方签名证书（团队：%1$@）已在开发者网站上被吊销。" + NL + NL + "如果你并非有意使用自定义证书，请在 设置 -> 高级设置 -> 证书 中重置。",
    "Your pledge is no longer active. Please renew it to continue using %1$@ normally.": "你的赞助已失效。请续订以正常使用 %1$@。",
}

# Existing entries whose value must change (terminology / consistency fixes).
UPDATES = {
    "App IDs": "应用 ID",
    "App Groups": "应用群组",
    "App Groups enable data sharing across multiple apps and extensions within the same developer team. Tap a group to edit its name or delete it.": "应用群组可在同一开发者团队内的多个应用与扩展之间共享数据。轻点某个组即可修改其名称或将其删除。",
    "Associated App Groups": "关联的应用群组",
    "Select the App Groups to associate with this App ID, then tap Save.": "选择要与此应用 ID 关联的应用群组，然后轻点“存储”。",
    "No App Groups available on this team. Create an App Group first.": "此团队下没有可用的应用群组。请先创建一个应用群组。",
    "No App IDs found. Create an App ID first.": "未找到应用 ID。请先创建一个应用 ID。",
    "Choose from registered team App IDs or specify a custom App ID / identifier.": "从团队已注册的应用 ID 中选择，或指定自定义的应用 ID / 标识符。",
    "Enable Background Refresh to automatically refresh apps in the background when connected to Wi-Fi. \n\nEnable Disable Idle Timeout to allow SideStore to keep your device awake during a refresh or install of any apps.": "开启“后台刷新”后，连接 Wi-Fi 时会自动在后台刷新应用。\n\n开启“禁用空闲超时”后，SideStore 可在刷新或安装应用期间保持设备不进入休眠。",
}

# Keys intentionally kept in English (value == key) must also be listed here.
KEEP_ENGLISH_NEW = ["Bundle ID", "CDHash", "UUID"]
KEEP_ENGLISH_REMOVE = ["App IDs", "App Groups"]


def escape(value: str) -> str:
    return (
        value.replace("\\", "\\\\")
        .replace("\n", "\\n")
        .replace("\t", "\\t")
        .replace("\r", "\\r")
        .replace('"', '\\"')
    )


def main() -> None:
    extracted = json.loads(EXTRACTED.read_text(encoding="utf-8"))
    extracted_keys = {e["key"] for e in extracted["entries"]}

    # Sanity: every NEW key must actually be extracted, and must not already exist.
    existing: dict[str, str] = {}
    order: list[str] = []
    for line in TSV.read_text(encoding="utf-8-sig").splitlines():
        if not line.strip() or line.startswith("#") or "\t" not in line:
            continue
        key, _, value = line.partition("\t")
        k = unescape_tsv_field(key)
        existing[k] = value
        order.append(k)

    unknown = [k for k in NEW if k not in extracted_keys]
    assert not unknown, f"NEW keys not found in extraction: {unknown!r}"
    # idempotent: keys already applied by a previous run are skipped
    already = [k for k in NEW if k in existing]
    todo = {k: v for k, v in NEW.items() if k not in existing}
    print(f"skipping {len(already)} already-applied keys; appending {len(todo)}")
    missing_updates = [k for k in UPDATES if k not in existing]
    assert not missing_updates, f"UPDATE keys not present in TSV: {missing_updates!r}"

    lines = TSV.read_text(encoding="utf-8").splitlines()
    out: list[str] = []
    for line in lines:
        if "\t" not in line or not line.strip() or line.startswith("#"):
            out.append(line)
            continue
        key = unescape_tsv_field(line.partition("\t")[0])
        if key in UPDATES:
            out.append(escape(key) + "\t" + escape(UPDATES.pop(key)))
        else:
            out.append(line)
    assert not UPDATES, f"UPDATE keys not consumed: {list(UPDATES)!r}"

    for key, value in todo.items():
        # keys/values may legitimately contain real newlines; they must be
        # escaped to the two-character sequence "\n" before hitting the TSV.
        assert "\n" not in escape(key) and "\n" not in escape(value), f"real newline leaked for {key!r}"
        out.append(escape(key) + "\t" + escape(value))

    text = "\n".join(out) + "\n"
    assert "\ufeff" not in text
    TSV.write_text(text, encoding="utf-8")

    keep_lines = [
        ln for ln in KEEP.read_text(encoding="utf-8-sig").splitlines()
        if unescape_tsv_field(ln.lstrip().rstrip("\r")) not in KEEP_ENGLISH_REMOVE
    ]
    for key in KEEP_ENGLISH_NEW:
        if key not in keep_lines:
            keep_lines.append(key)
    KEEP.write_text("\n".join(keep_lines) + "\n", encoding="utf-8")

    print(f"appended {len(todo)} new translations; TSV now has {len(out)} lines")


if __name__ == "__main__":
    main()
