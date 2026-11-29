#!/usr/bin/env python3
"""Families of games: who descends from whom, and what each changed in generation.

The data is examples/lineage.csv, one row per game (or generator):

  id        a short, stable name, such as "nethack"
  game      the name shown in tables
  year      the year of its first release
  parents   ids of the games it descends from, separated by ";", empty for the first of a family
  relation  how it relates to its parents: fork, port, variant, rewrite, version, influence, ...
  changed   what it changed in generation compared with its parents (a description, not a judgement)
  evidence  Developer, Official data, Wiki, Analysis or Observed, as on the example pages
  sources   Markdown links to the sources that support the row
  page      the repository path of its example page, if it has one
  family    the family it belongs to, such as "rogue"

A page shows a family's table between the markers <!-- lineage:FAMILY --> and <!-- /lineage:FAMILY -->.
The table is generated: edit the CSV, then run this script.

Usage:
  python3 scripts/lineage.py check   Verify the data and that every table is up to date (used by CI).
  python3 scripts/lineage.py fix     Rewrite the tables from the data.
"""
import csv
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "examples" / "lineage.csv"
FIELDS = ["id", "game", "year", "parents", "relation", "changed", "evidence", "sources", "page", "family"]
LINK = re.compile(r"\[[^\]]+\]\((https?://[^)\s]+)\)")
MARKERS = re.compile(r"(<!-- lineage:([a-z0-9-]+) -->\n)(.*?)(<!-- /lineage:\2 -->)", re.S)


def load():
    with DATA.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        if reader.fieldnames != FIELDS:
            sys.exit(f"{DATA.relative_to(ROOT)}: the columns must be {', '.join(FIELDS)}")
        return list(reader)


def validate(rows):
    problems, ids = [], {}
    for n, row in enumerate(rows, start=2):
        where = f"{DATA.relative_to(ROOT)}:{n}"
        if row["id"] in ids:
            problems.append(f"{where}: the id {row['id']} is used twice")
        ids[row["id"]] = row
        if not re.fullmatch(r"\d{4}", row["year"]):
            problems.append(f"{where}: the year must have four digits")
        if not row["changed"].strip() or not row["evidence"].strip():
            problems.append(f"{where}: say what it changed and what the evidence is")
        if not LINK.search(row["sources"]):
            problems.append(f"{where}: every row needs at least one source link")
        if bool(row["parents"].strip()) != bool(row["relation"].strip()):
            problems.append(f"{where}: give a relation exactly when there are parents")
        if row["page"] and not (ROOT / row["page"]).exists():
            problems.append(f"{where}: the page {row['page']} doesn't exist")
    for n, row in enumerate(rows, start=2):
        for parent in filter(None, (p.strip() for p in row["parents"].split(";"))):
            if parent not in ids:
                problems.append(f"{DATA.relative_to(ROOT)}:{n}: the parent {parent} isn't in the data")
    return problems


def table(rows, family, page):
    """The Markdown table of one family, with links relative to the page that shows it."""
    ids = {row["id"]: row for row in rows}

    def name(row):
        if not row["page"] or row["page"] == page:  # no link to the page the table is on
            return row["game"]
        target = os.path.relpath(ROOT / row["page"], (ROOT / page).parent)
        return f"[{row['game']}]({Path(target).as_posix()})"

    members = sorted((r for r in rows if r["family"] == family), key=lambda r: (r["year"], r["game"]))
    lines = ["| Game | Year | Descends from | What it changed in generation | Evidence | Source |",
             "| --- | --- | --- | --- | --- | --- |"]
    for row in members:
        parents = [ids[p.strip()]["game"] for p in row["parents"].split(";") if p.strip()]
        descends = f"{', '.join(parents)} ({row['relation']})" if parents else "—"
        lines.append(f"| {name(row)} | {row['year']} | {descends} | {row['changed']} | {row['evidence']} | {row['sources']} |")
    return "\n".join(lines) + "\n"


def pages_with_tables():
    for folder in ("examples", "general", "specific"):
        for path in sorted((ROOT / folder).rglob("*.md")):
            if "<!-- lineage:" in path.read_text(encoding="utf-8"):
                yield path


def render(rows, write):
    stale = []
    for path in pages_with_tables():
        page = path.relative_to(ROOT).as_posix()
        text = path.read_text(encoding="utf-8")
        new = MARKERS.sub(lambda m: m.group(1) + "\n" + table(rows, m.group(2), page) + "\n" + m.group(4), text)
        if new != text:
            stale.append(page)
            if write:
                path.write_text(new, encoding="utf-8")
    return stale


def main():
    if len(sys.argv) != 2 or sys.argv[1] not in ("check", "fix"):
        sys.exit(__doc__)
    rows = load()
    problems = validate(rows)
    stale = render(rows, write=sys.argv[1] == "fix")
    if sys.argv[1] == "fix":
        for page in stale:
            print(f"updated {page}")
    else:
        problems += [f"{page}: its family table is out of date (run lineage.py fix)" for page in stale]
    for problem in problems:
        print(problem)
    if problems:
        sys.exit(f"\n{len(problems)} problem(s) in the families of games.")
    print(f"OK: {len(rows)} games in the families of games, every one with a source, and the tables are up to date.")


if __name__ == "__main__":
    main()
