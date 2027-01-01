"""Round 6 follow-up: translate the ternary-branch keys.

The extractor now understands `cond ? "A" : "B"` (see
``ternary_branch_literals``), which surfaced 83 keys that were silently
rendering English inside SwiftUI ternaries - health check rows, storage
explorer sort/wrap toggles, the App info segmented controls, certificate
pickers, Bonjour filter dialog, ... None of them were reachable before.

Terminology follows the 2026-10-12 decision: ``App ID`` / ``App Group`` /
``TCP`` / ``UDP`` stay English (glossary section 2).

Run from the repository root:
    python scripts/i18n/apply_round6_ternary_translations.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TSV = ROOT / "scripts" / "i18n" / "translations_zh_Hans.tsv"
EXTRACTED = ROOT / "scripts" / "i18n" / "extracted.json"
KEEP = ROOT / "scripts" / "i18n" / "keep_english.txt"

NEW: dict[str, str] = {
    # HealthCheckView - dependency subtitles and the all-green banner
    "All requirements met. Local device pairing & VPN tunnel active.": "所有条件均已满足。本地设备配对与 VPN 隧道正常。",
    "All requirements met. Local device pairing & Remote server connection active.": "所有条件均已满足。本地设备配对与远程服务器连接正常。",
    "Connected": "已连接",
    "Disconnected": "已断开连接",
    "Loaded (Connection down)": "已加载（连接已断开）",
    "Mounted": "已挂载",
    "No Connection": "无连接",
    "Not Mounted (JIT unavailable)": "未挂载（JIT 不可用）",
    "Unreachable": "无法访问",
    "Unverified / Missing": "未验证 / 缺失",
    "Verified": "已验证",
    "Wi-Fi Active": "Wi-Fi 已连接",
    # Developer portal - App ID detail / manual profile
    "App ID Details": "App ID 详情",
    "Apple automatically provisions active certificates and devices for this App ID and platform.": "Apple 会为此 App ID 和该平台自动配置生效的证书与设备。",
    "Manually select which signing certificates and test devices are authorized.": "手动选择授权哪些签名证书和测试设备。",
    "Select All": "全选",
    "Deselect All": "取消全选",
    "Manual": "手动",
    "Xcode Managed": "Xcode 管理",
    "Not Available": "不可用",
    # SideJIT server config
    "Auto (Bonjour mDNS)": "自动（Bonjour mDNS）",
    "Manual Override": "手动覆盖",
    "Resolving…": "正在解析……",
    # User customizations
    "Automatically fix App Group casing mismatches": "自动修复 App Group 大小写不匹配",
    "Required for free developer accounts": "免费开发者账户必需",
    "Prefer App Bundle": "优先使用 App Bundle",
    # Info.plist / entitlements editors
    "Collapse": "收起",
    "Copied": "已拷贝",
    "Copied!": "已拷贝！",
    "Copy JSON": "拷贝 JSON",
    "Copy XML": "拷贝 XML",
    "Wrap: On": "自动换行：开",
    "Wrap: Off": "自动换行：关",
    "Extension": "扩展",
    "Main App": "主应用",
    "Free Account": "免费账户",
    "Paid Developer": "付费开发者",
    # Anisette server list (AltStore)
    "Could Not Reach Servers": "无法连接到服务器",
    "No Internet Connection": "无网络连接",
    "Hide": "隐藏",
    "Unhide": "取消隐藏",
    "Hide Hidden": "隐藏已隐藏项",
    "Show Hidden": "显示已隐藏项",
    # Storage explorer
    "Disable Text Wrap": "关闭文本换行",
    "Enable Text Wrap": "开启文本换行",
    "Don't Group Folders First": "文件夹不优先排序",
    "Group Folders First": "文件夹优先排序",
    "Done Selecting": "完成选择",
    # Pairing file screens
    "EDIT RAW XML": "编辑原始 XML",
    "RAW XML CONTENT": "原始 XML 内容",
    "Lockdown Pairing File": "Lockdown 配对文件",
    "Remote Pairing File": "远程配对文件",
    "Select Device To Pair": "选择要配对的设备",
    "Select Server Interface": "选择服务器接口",
    # Bundle resource browser / code resources
    "Empty directory": "空目录",
    "No results": "无结果",
    "Select Files": "选择文件",
    "No sealed files found": "未找到密封文件",
    # App info view
    "Info.plist (Bundle)": "Info.plist（Bundle）",
    "Info.plist (Resigned)": "Info.plist（重签）",
    "Provisioning Profile (Bundle)": "描述文件（Bundle）",
    "Provisioning Profile (Resigned)": "描述文件（重签）",
    "No Bundle Info.plist Found": "未找到 Bundle Info.plist",
    "No Bundle Profile Found": "未找到 Bundle 描述文件",
    "No Resigned Info.plist Cached": "未缓存重签 Info.plist",
    "No Resigned Profile Cached": "未缓存重签描述文件",
    "Switch to Bundle Info.plist": "切换到 Bundle Info.plist",
    "Switch to Bundle Profile": "切换到 Bundle 描述文件",
    "Switch to Resigned Info.plist": "切换到重签 Info.plist",
    "Switch to Resigned Profile": "切换到重签描述文件",
    # Certificates
    "Hide Details": "隐藏详情",
    "Reveal Details": "显示详情",
    "No active local certificate found.Import a .p12 file to sign your apps.": "未找到生效的本地证书。请导入 .p12 文件来签名你的应用。",
    "No active local certificate found.Create a new certificate or import a .p12 file to sign your apps.": "未找到生效的本地证书。请创建新证书或导入 .p12 文件来签名你的应用。",
    "Select the certificate type and machine name. This registers the certificate on Apple's servers and saves the private key locally.": "请选择证书类型和机器名称。这会在 Apple 的服务器上注册该证书，并在本地保存私钥。",
    "This certificate type requires a paid Apple Developer account.": "此证书类型需要付费的 Apple 开发者账户。",
    "public": "公钥",
    # Bonjour discovery filter dialog
    "Group: None": "分组：无",
    "Group: First Letter": "分组：按首字母",
    "Sort: Name (A to Z)": "排序：名称（升序）",
    "Sort: Name (Z to A)": "排序：名称（降序）",
    # Protocol names - glossary section 2 keeps these English
    "TCP": "TCP",
    "UDP": "UDP",
}

KEEP_ENGLISH_NEW: tuple[str, ...] = ("TCP", "UDP")


def unescape_tsv_field(s: str) -> str:
    out: list[str] = []
    i = 0
    while i < len(s):
        c = s[i]
        if c == "\\" and i + 1 < len(s):
            nxt = s[i + 1]
            if nxt == "n":
                out.append("\n")
                i += 2
                continue
            if nxt == "t":
                out.append("\t")
                i += 2
                continue
            if nxt == "r":
                out.append("\r")
                i += 2
                continue
            if nxt == "\\":
                out.append("\\")
                i += 2
                continue
            if nxt == '"':
                out.append('"')
                i += 2
                continue
        out.append(c)
        i += 1
    return "".join(out)


def escape(s: str) -> str:
    return (
        s.replace("\\", "\\\\")
        .replace("\n", "\\n")
        .replace("\t", "\\t")
        .replace("\r", "\\r")
        .replace('"', '\\"')
    )


def main() -> int:
    report = json.loads(EXTRACTED.read_text(encoding="utf-8"))
    extracted_keys = {e.get("key") or e.get("base") for e in report["entries"]}

    lines = TSV.read_text(encoding="utf-8").splitlines()
    existing: set[str] = set()
    for line in lines:
        if not line.strip() or line.startswith("#") or "\t" not in line:
            continue
        existing.add(unescape_tsv_field(line.partition("\t")[0]))

    unknown = [k for k in NEW if k not in extracted_keys]
    assert not unknown, f"keys not found in extraction: {unknown!r}"
    stale = [k for k in NEW if k in existing]
    assert not stale, f"keys already in the TSV: {stale!r}"

    out = list(lines)
    for key, value in NEW.items():
        assert "\n" not in escape(key) and "\n" not in escape(value)
        out.append(escape(key) + "\t" + escape(value))
    TSV.write_text("\n".join(out) + "\n", encoding="utf-8")

    keep_lines = [
        ln for ln in KEEP.read_text(encoding="utf-8-sig").splitlines() if ln.strip()
    ]
    added: list[str] = []
    for key in KEEP_ENGLISH_NEW:
        if key not in keep_lines:
            keep_lines.append(key)
            added.append(key)
    KEEP.write_text("\n".join(keep_lines) + "\n", encoding="utf-8")

    print(f"appended {len(NEW)} translations")
    print(f"keep_english.txt: added {added}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
