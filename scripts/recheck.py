#!/usr/bin/env python3
"""Work through docs/link-recheck.md with Firecrawl, a batch at a time.

The re-check list holds links that were checked some other way than with Firecrawl. Firecrawl's credits come as a
daily allowance (about 80 web pages; a PDF costs one credit per page), so the list is worked through in batches, by agents that follow
.claude/skills/reverify-sources/firecrawl-agent.md. This script makes the batches and applies the results.

Usage:
  python3 scripts/recheck.py batches OUT_DIR [--count N] [--size N]
      Write the next N batch files (default 3) of SIZE links (default 30) to OUT_DIR, in priority order:
      links not read at the cited address, cited links that were left out, links only partly checked, then links
      checked without Firecrawl, web pages before documents and the highest score first, and last the left-out
      links that nothing cites yet.
      Links on Reddit are left out (Firecrawl's scrape refuses Reddit; see the list's note), and so are rows that
      Firecrawl has already tried, which carry a "Firecrawl YYYY-MM-DD:" note and need a person.

  python3 scripts/recheck.py apply DATE RESULT.csv [...]
      Apply the agents' result files (columns url, verdict, final_url, places, evidence, fix):
      ok           sets the source's verified date in sources.csv to DATE and deletes its rows from the list;
      credits-out  changes nothing, so the link comes up again in the next batches;
      anything else (ok-redirect, partial, wrong, gone, blocked) adds a "Firecrawl DATE: verdict" note to its rows
                   and is printed, for a person to fix. After fixing a wrong or ok-redirect link, list it in a result
                   file of its own with the verdict ok and apply that.
"""
import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LIST = ROOT / "docs" / "link-recheck.md"
SOURCES = ROOT / "sources.csv"
TRIED = re.compile(r"Firecrawl \d{4}-\d{2}-\d{2}:")
ORDER = ["Not read at the cited address", "Left out because they couldn't be fetched", "Only partly checked",
         "Checked without Firecrawl"]


def scores():
    with SOURCES.open(encoding="utf-8", newline="") as handle:
        return {row["url"]: int(row["score"] or 0) for row in csv.DictReader(handle)}


def sections():
    """{section title: [(url, row dict, line, section title)]} for the sections of the re-check list that hold rows."""
    found, title, columns = {}, None, None
    for line in LIST.read_text(encoding="utf-8").split("\n"):
        if line.startswith("## "):
            title, columns = line[3:].strip(), None
        elif line.startswith("| URL"):
            columns = [cell.strip() for cell in line.strip().strip("|").split("|")]
        elif line.startswith("| http") and title and columns:
            cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
            row = dict(zip(columns, cells + [""] * (len(columns) - len(cells))))
            found.setdefault(title, []).append((row["URL"], row, line, title))
    return found


def is_document(url):
    """True for PDFs, slides and PostScript files, which cost a credit per page."""
    return re.search(r"\.(pdf|pptx?|ps|docx?)(\.gz)?($|[?#])|/pdf/|downloadpdf", url.lower()) is not None


def batches(out, count, size):
    known, rows = scores(), sections()
    def usable(entry):
        return "reddit.com" not in entry[0] and not TRIED.search(entry[2])
    cited_left = [e for e in rows.get(ORDER[1], []) if e[0] in known]
    queue = (rows.get(ORDER[0], []) + cited_left + rows.get(ORDER[2], [])
             + sorted(rows.get(ORDER[3], []), key=lambda e: (is_document(e[0]), -known.get(e[0], 0)))
             + [e for e in rows.get(ORDER[1], []) if e[0] not in known])
    queue = [e for e in queue if usable(e)]
    seen, unique = set(), []
    for entry in queue:
        if entry[0] not in seen:
            seen.add(entry[0])
            unique.append(entry)
    out.mkdir(parents=True, exist_ok=True)
    written = []
    for n in range(count):
        chunk = unique[n * size:(n + 1) * size]
        if not chunk:
            break
        path = out / f"batch-{n + 1:02d}.csv"
        with path.open("w", encoding="utf-8", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(["section", "score", "url", "details"])
            for url, row, _, title in chunk:
                details = " | ".join(f"{k}: {v}" for k, v in row.items() if k != "URL")
                writer.writerow([title, known.get(url, ""), url, details])
        written.append((path, len(chunk)))
    for path, n in written:
        print(f"{path}: {n} links")
    print(f"{len(unique)} links still to check with Firecrawl")


def apply(date, files):
    results = []
    for name in files:
        with open(name, encoding="utf-8", newline="") as handle:
            results += list(csv.DictReader(handle))
    verdict = {}
    for row in results:
        verdict[row["url"].strip()] = row
    ok = {url for url, row in verdict.items() if row["verdict"].strip() == "ok"}
    noted = {url: row for url, row in verdict.items() if row["verdict"].strip() not in ("ok", "credits-out")}

    with SOURCES.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    dated = 0
    for row in rows:
        if row["url"] in ok:
            row["verified"] = date
            dated += 1
    with SOURCES.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=["score", "title", "url", "verified"], lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)

    lines, kept, removed, annotated = LIST.read_text(encoding="utf-8").split("\n"), [], 0, 0
    for line in lines:
        url = line.split("|")[1].strip() if line.startswith("| http") else None
        if url in ok:
            removed += 1
            continue
        if url in noted and not TRIED.search(line):
            row = noted[url]
            note = f"Firecrawl {date}: {row['verdict'].strip()}"
            reason = re.sub(r"\s+", " ", (row.get("fix") or row.get("evidence") or "")).replace("|", "/").strip()
            if reason:
                note += f", {reason[:300].rstrip('. ')}"
            cells = line.rstrip().rstrip("|").split("|")
            cells[2] = f" **{note}.** {cells[2].strip()} "
            line = "|".join(cells) + "|"
            annotated += 1
        kept.append(line)
    LIST.write_text("\n".join(kept), encoding="utf-8")

    print(f"ok: {len(ok)} links, {dated} verified dates set, {removed} rows removed from the re-check list")
    print(f"noted: {annotated} rows got a Firecrawl note")
    for name in ("ok-redirect", "wrong", "gone", "partial", "blocked"):
        group = [row for row in noted.values() if row["verdict"].strip() == name]
        if group:
            print(f"\n{name}: {len(group)}")
            for row in group:
                print(f"  {row['url']} {row.get('final_url', '')} {(row.get('fix') or row.get('evidence') or '')[:200]}")
    waiting = sum(1 for row in verdict.values() if row["verdict"].strip() == "credits-out")
    if waiting:
        print(f"\ncredits-out: {waiting} links stay on the list for the next batches")


def main():
    args = sys.argv[1:]
    if len(args) >= 2 and args[0] == "batches":
        count = int(args[args.index("--count") + 1]) if "--count" in args else 3
        size = int(args[args.index("--size") + 1]) if "--size" in args else 30
        batches(Path(args[1]), count, size)
    elif len(args) >= 3 and args[0] == "apply" and re.fullmatch(r"\d{4}-\d{2}-\d{2}", args[1]):
        apply(args[1], args[2:])
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    main()
