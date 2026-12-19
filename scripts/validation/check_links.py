#!/usr/bin/env python3
"""Check relative Markdown targets; external URLs are reviewed separately."""

from pathlib import Path
from urllib.parse import unquote
import re

ROOT = Path(__file__).resolve().parents[2]
LINK = re.compile(r"(?<!!)\[[^]]+\]\(([^)]+)\)")


def main() -> int:
    broken = []
    checked = 0
    for page in ROOT.rglob("*.md"):
        if ".terraform" in page.parts or ".git" in page.parts:
            continue
        for target in LINK.findall(page.read_text(encoding="utf-8")):
            target = target.split()[0].strip("<>")
            if target.startswith(("https://", "http://", "mailto:", "#")):
                continue
            checked += 1
            local = unquote(target.split("#")[0].split("?")[0])
            if local and not (page.parent / local).exists():
                broken.append((page.relative_to(ROOT), target))
    for page, target in broken:
        print(f"Broken link: {page} -> {target}")
    print(f"Checked {checked} relative Markdown links; {len(broken)} broken")
    return bool(broken)


if __name__ == "__main__":
    raise SystemExit(main())
