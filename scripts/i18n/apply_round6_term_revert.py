"""Round 6 follow-up: revert the App ID / App Group terminology to English.

The user reversed the round-6 decision (2026-10-12): "App IDs / App Group
还是保留英文吧，「开发者网站服务」我不应该过度翻译". So the proper nouns go
back to English everywhere - exactly the state build #7 shipped - while every
other round-6 fix stays in place (templates, ``String(format:)``,
``LocalizedStringKey`` parameters, empty states, alert copy).

What this script does:

* rewrites ``应用 ID`` -> ``App ID`` and ``应用群组`` -> ``App Group`` in the
  *values* of ``translations_zh_Hans.tsv`` (keys are never touched);
* puts the pure-term rows back into ``keep_english.txt`` because their value
  becomes identical to the key again;
* reverts the six storyboard rows in ``AltStore/zh-Hans.lproj/Main.strings``
  to their build #7 English values.

Idempotent. Run from the repository root:
    python scripts/i18n/apply_round6_term_revert.py
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent.parent
TSV = ROOT / "scripts" / "i18n" / "translations_zh_Hans.tsv"
KEEP = ROOT / "scripts" / "i18n" / "keep_english.txt"
MAIN_STRINGS = ROOT / "AltStore" / "zh-Hans.lproj" / "Main.strings"

#: Proper nouns that stay English. Order matters: the longer form first.
TERM_REPLACEMENTS: tuple[tuple[str, str], ...] = (
    ("应用 ID 密钥", "App ID Key"),
    ("应用 ID", "App ID"),
    ("应用群组", "App Group"),
)

#: Rows whose value is only the term - they become identical to the key again
#: and therefore have to be listed in keep_english.txt.
PURE_TERM_KEYS: tuple[str, ...] = (
    "App ID",
    "App IDs",
    "App ID Key",
    "App Group",
    "App Groups",
)

#: Build #7 values for the storyboard rows touched by the term consistency pass.
#: Two of them were already half-translated in #7 ("App IDs 说明" / "查看 App IDs"),
#: so they go back to exactly that, not to the full English string.
MAIN_STRINGS_REVERT: dict[str, str] = {
    '"3Co-uv-Fhb.title" = "应用 ID";': '"3Co-uv-Fhb.title" = "App IDs";',
    '"y1A-Nm-mw7.title" = "应用 ID";': '"y1A-Nm-mw7.title" = "App IDs";',
    '"83Z-Ih-nOW.text" = "应用 ID 说明";': '"83Z-Ih-nOW.text" = "App IDs 说明";',
    '"LLv-8I-6Of.text" = "5/10 个应用 ID";': '"LLv-8I-6Of.text" = "5/10 App IDs";',
    '"Zna-7n-kBz.text" = "10 个应用 ID";': '"Zna-7n-kBz.text" = "10 App IDs";',
    '"NHb-0F-cHZ.normalTitle" = "查看应用 ID";': '"NHb-0F-cHZ.normalTitle" = "查看 App IDs";',
    # already re-applied on a second run - keep them pinned to the #7 values
    '"83Z-Ih-nOW.text" = "App IDs Description";': '"83Z-Ih-nOW.text" = "App IDs 说明";',
    '"NHb-0F-cHZ.normalTitle" = "View App IDs";': '"NHb-0F-cHZ.normalTitle" = "查看 App IDs";',
}

#: Absolute values for every row the term sweep touched. A blind find/replace
#: cannot restore the two things it breaks: the CJK/Latin spacing on both sides
#: of the term, and the plural of the English noun (``App IDs`` vs ``App ID``).
SPACING_FIXUPS: dict[str, str] = {
    "%@ App IDs": "%@ 个 App ID",
    "%@ App IDs Remaining": "剩余 %@ 个 App ID",
    "1 App ID": "1 个 App ID",
    "1 App ID Remaining": "剩余 1 个 App ID",
    "App Group Container Inaccessible": "无法访问 App Group 容器",
    "App Group Discrepancy": "App Group 不一致",
    "Each app and app extension installed with SideStore must register an App ID with Apple."
    + "\n\n"
    + "App IDs for paid developer accounts never expire, and there is no limit to how many you can create.":
        "通过 SideStore 安装的每个应用和应用扩展都必须向 Apple 注册一个 App ID。"
        "\n\n付费开发者账户的 App ID 永不过期，且创建数量没有限制。",
    "Each app and app extension installed with SideStore must register an App ID with Apple. Apple limits non-developer Apple IDs to 10 App IDs at a time."
    + "\n\n"
    + "**App IDs can't be deleted**, but they do expire after one week. SideStore will automatically renew App IDs for all active apps once they've expired.":
        "通过 SideStore 安装的每个应用和应用扩展都必须向 Apple 注册一个 App ID。Apple 限制非开发者 Apple ID 同时最多只能有 10 个 App ID。"
        "\n\n**App ID 无法删除**，但会在一周后过期。过期后 SideStore 会自动为所有已启用的应用续期 App ID。",
    "Keep App Extensions (Register App ID for Each Extension)": "保留应用扩展（为每个扩展注册 App ID）",
    "Non-developer Apple IDs are limited to creating 10 App IDs per week.": "非开发者 Apple ID 每周最多只能创建 10 个 App ID。",
    "Unable to access the shared App Group container. Refusing to create or use a private sandbox fallback database.": "无法访问共享的 App Group 容器。拒绝创建或使用私有的沙盒备用数据库。",
    "App Group Details": "App Group 详情",
    "App Groups": "App Groups",
    "App Groups enable data sharing across multiple apps and extensions within the same developer team. Tap a group to edit its name or delete it.": "App Groups 可在同一开发者团队内的多个应用与扩展之间共享数据。轻点某个组即可修改其名称或将其删除。",
    "App IDs": "App IDs",
    "Associated App Groups": "关联的 App Groups",
    "Choose App ID": "选择 App ID",
    "Choose from registered team App IDs or specify a custom App ID / identifier.": "从团队已注册的 App ID 中选择，或指定自定义的 App ID / 标识符。",
    "Create App Group": "创建 App Group",
    "Delete App Group?": "删除 App Group？",
    "Register App ID": "注册 App ID",
    "Remove App Group": "移除 App Group",
    "Select the App Groups to associate with this App ID, then tap Save.": "选择要与此 App ID 关联的 App Groups，然后轻点“存储”。",
    "Team App ID": "团队 App ID",
    "No App Groups available on this team. Create an App Group first.": "此团队下没有可用的 App Group。请先创建一个 App Group。",
    "No App IDs found. Create an App ID first.": "未找到 App ID。请先创建一个 App ID。",
    "No special features enabled for this App ID.": "此 App ID 没有启用任何特殊功能。",
    "Sync App IDs": "同步 App IDs",
    "App Group Container (%@)": "App Group 容器（%1$@）",
    "App Groups (%lld)": "App Groups（%lld）",
    "No App Groups found on Developer Portal.": "开发者网站上未找到 App Group。",
    "No App IDs registered on Developer Portal.": "开发者网站上尚未注册 App ID。",
    "No matching App Groups found.": "未找到匹配的 App Group。",
    "No matching App IDs found.": "未找到匹配的 App ID。",
    "Registered App IDs (%lld)": "已注册的 App IDs（%lld）",
    "SideStore's shared app group “%1$@” could not be accessed.": "无法访问 SideStore 的共享 App Group“%1$@”。",
    "this App Group": "此 App Group",
    "this App ID": "此 App ID",
    "Warning: Deleting %1$@%2$@ does not free up an App ID slot."
    + "\n\n"
    + "This App ID will become reserved and will not be available for use %3$@"
    + "\n\nAre you sure you want to delete it?":
        "警告：删除 %1$@%2$@ 不会释放 App ID 名额。"
        "\n\n此 App ID 将被保留，在 %3$@ 之前不可使用。"
        "\n\n确定要删除它吗？",
}

#: Protocol names the glossary already keeps English; they surfaced as keys when
#: the extractor learned to read ternary branches (BonjourDiscoveryView.swift:878).
PROTOCOL_KEYS: tuple[str, ...] = ("TCP", "UDP")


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


def revert_value(value: str) -> str:
    for zh, en in TERM_REPLACEMENTS:
        value = value.replace(zh, en)
    return value


def main() -> int:
    lines = TSV.read_text(encoding="utf-8").splitlines()
    out: list[str] = []
    changed = 0
    became_pure: list[str] = []
    seen_fixups: set[str] = set()
    for line in lines:
        if "\t" not in line or not line.strip() or line.startswith("#"):
            out.append(line)
            continue
        key, _, value = line.partition("\t")
        decoded_key = unescape_tsv_field(key)
        decoded = unescape_tsv_field(value)
        target = SPACING_FIXUPS.get(decoded_key)
        if target is not None:
            seen_fixups.add(decoded_key)
            if target != decoded:
                changed += 1
            if target == decoded_key:
                became_pure.append(decoded_key)
            out.append(escape(decoded_key) + "\t" + escape(target))
            continue
        reverted = revert_value(decoded)
        if reverted != decoded:
            changed += 1
            if reverted == decoded_key:
                became_pure.append(decoded_key)
            out.append(escape(decoded_key) + "\t" + escape(reverted))
        else:
            out.append(line)

    missing_fixups = [k for k in SPACING_FIXUPS if k not in seen_fixups]
    assert not missing_fixups, f"fixup keys not found in TSV: {missing_fixups!r}"

    TSV.write_text("\n".join(out) + "\n", encoding="utf-8")

    keep_lines: list[str] = [
        ln for ln in KEEP.read_text(encoding="utf-8-sig").splitlines() if ln.strip()
    ]
    added: list[str] = []
    for key in PURE_TERM_KEYS + PROTOCOL_KEYS:
        if key not in keep_lines:
            keep_lines.append(key)
            added.append(key)
    KEEP.write_text("\n".join(keep_lines) + "\n", encoding="utf-8")

    ms_text = MAIN_STRINGS.read_text(encoding="utf-8")
    ms_reverted = 0
    for zh_row, en_row in MAIN_STRINGS_REVERT.items():
        if zh_row in ms_text:
            ms_text = ms_text.replace(zh_row, en_row)
            ms_reverted += 1
    MAIN_STRINGS.write_text(ms_text, encoding="utf-8")

    print(f"TSV: {changed} values reverted to English terms")
    print(f"values now identical to key: {sorted(set(became_pure))}")
    print(f"keep_english.txt: added {added}")
    print(f"Main.strings: {ms_reverted} rows back to build #7 English")
    return 0


if __name__ == "__main__":
    sys.exit(main())
