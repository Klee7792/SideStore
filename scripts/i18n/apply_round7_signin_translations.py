#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Add zh-Hans entries for the -20970 sign-in fix and upstream iPad sidebar strings.

Idempotent: re-running leaves the table unchanged. Run extract -> this script -> render -> validate.
"""

from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TSV = ROOT / "scripts/i18n/translations_zh_Hans.tsv"

ENTRIES = {
    "Attempt %d. This can take a few minutes.": "第 %d 次尝试。这可能需要几分钟。",
    "SIDEBAR": "侧边栏",
    "Sidebar Tab Group (drag to reorder)": "侧边栏标签组（拖动以排序）",
    "Share Tab Order With Tab Bar": "与标签栏共享排序",
    "Needs a relaunch. On: the sidebar rows can be dragged to reorder, but the tab bar shows a single SideStore group. Off: all tabs show in the tab bar.": "需要重新启动才能生效。开启时：可拖动侧边栏中的条目排序，但标签栏只显示一个 SideStore 分组；关闭时：所有标签都显示在标签栏中。",
    "Sidebar tab group disabled": "侧边栏标签组已禁用",
    "The grouped sidebar didn't work on the last launch (a crash or empty content), so it was switched off and flat tabs are used. Drag-to-reorder in the sidebar is unavailable.": "上次启动时分组侧边栏未能正常工作（发生崩溃或内容为空），因此已将其关闭并改用平铺标签。侧边栏拖动排序暂不可用。",
}


def main() -> int:
    raw = TSV.read_text(encoding="utf-8")
    lines = raw.splitlines()
    existing = {
        line.split("\t", 1)[0]
        for line in lines
        if line and not line.startswith("#") and "\t" in line
    }
    missing = {k: v for k, v in ENTRIES.items() if k not in existing}
    if not missing:
        print("All entries already present; nothing to do.")
        return 0

    # Insert each new entry in case-insensitive key order among data lines.
    for key, value in missing.items():
        assert "\t" not in key and "\t" not in value and "\n" not in value
        assert key.count("%d") == value.count("%d"), f"placeholder mismatch: {key}"
        entry = f"{key}\t{value}"
        insert_at = None
        for idx, line in enumerate(lines):
            if not line or line.startswith("#") or "\t" not in line:
                continue
            other_key = line.split("\t", 1)[0]
            if other_key.lower() > key.lower():
                insert_at = idx
                break
        if insert_at is None:
            insert_at = len(lines)
        lines.insert(insert_at, entry)

    TSV.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Added {len(missing)} entries to {TSV}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
