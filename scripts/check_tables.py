#!/usr/bin/env python3
"""Finds broken table rows: text behind the last bar, or a row with more or fewer cells than its table.

Usage: python3 scripts/check_tables.py

A row like that still shows on the website, but with a stray note or with cells missing.
"""

import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
FOLDERS = ("general", "specific", "examples", "docs", "demos")


def broken(text):
    """The broken rows of a page: [(line number, what is wrong)]."""
    found, code, cells = [], False, None
    for number, line in enumerate(text.split("\n"), 1):
        code ^= line.lstrip().startswith("```")
        if code or not line.startswith("|"):
            cells = None
            continue
        if not line.rstrip().endswith("|"):
            found.append((number, f"text behind the last bar: {line[-60:]}"))
        count = len(re.findall(r"(?<!\\)\|", line))
        cells = cells or count
        if count != cells:
            found.append((number, f"{count - 1} cells in a table with {cells - 1}"))
    return found


if __name__ == "__main__":
    pages = [ROOT / "README.md"] + [page for folder in FOLDERS for page in sorted((ROOT / folder).rglob("*.md"))]
    faults = [f"{page.relative_to(ROOT)}:{number}: {fault}" for page in pages for number, fault in broken(page.read_text(encoding="utf-8"))]
    print("\n".join(faults) or f"OK: the tables of {len(pages)} pages are whole.")
    sys.exit(bool(faults))
