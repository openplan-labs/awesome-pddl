#!/usr/bin/env python3
"""Generate docs/index.html from README.md.

The README is the single source of truth. This script parses its sections and
entries into JSON and injects them into scripts/template.html, so the site can
never drift from the list. CI rebuilds the site and fails if docs/ is stale.

Usage: python3 scripts/build_site.py
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README = ROOT / "README.md"
TEMPLATE = ROOT / "scripts" / "template.html"
OUTPUT = ROOT / "docs" / "index.html"

# Structural sections that are not resource categories.
SKIP_SECTIONS = {"Contents", "Contributing"}

ENTRY = re.compile(r"^- \[(?P<name>[^\]]+)\]\((?P<url>[^)\s]+)\)(?: - (?P<desc>.+))?$")


def parse_readme(text: str) -> list[dict]:
    entries: list[dict] = []
    section = None
    subsection = None
    for line in text.splitlines():
        if line.startswith("## "):
            section = line[3:].strip()
            subsection = None
            continue
        if line.startswith("### "):
            subsection = line[4:].strip()
            continue
        if section in SKIP_SECTIONS or section is None:
            continue
        m = ENTRY.match(line.strip())
        if m:
            entries.append(
                {
                    "section": section,
                    "subsection": subsection,
                    "name": m["name"],
                    "url": m["url"],
                    "desc": (m["desc"] or "").strip(),
                }
            )
    return entries


def main() -> int:
    entries = parse_readme(README.read_text())
    if len(entries) < 10:
        print(f"error: only {len(entries)} entries parsed — README format changed?")
        return 1
    sections: list[str] = []
    for e in entries:
        if e["section"] not in sections:
            sections.append(e["section"])
    payload = json.dumps(
        {"sections": sections, "entries": entries},
        ensure_ascii=False,
        separators=(",", ":"),
        sort_keys=True,
    )
    html = TEMPLATE.read_text().replace("/*__DATA__*/null", payload)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(html)
    print(f"{OUTPUT.relative_to(ROOT)}: {len(entries)} entries in {len(sections)} sections")
    return 0


if __name__ == "__main__":
    sys.exit(main())
