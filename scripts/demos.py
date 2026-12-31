#!/usr/bin/env python3
"""Labels and overview of the interactive demos, from demos/demos.csv.

demos/demos.csv has one row for each demo: its short title, its kind, what comes from the sources, what is our own,
what a reader learns, and the topic it is listed under. The game pages in the overview are those that
embed the demo. From that, `fix` writes
  - the label box under the introduction of every demo,
  - the overview by topic in demos/README.md, between the two "overview" comments.
`check` changes nothing and fails if a demo has no row, a row is incomplete, or `fix` would change
something. `npm test` runs it first, so a demo without an honest label doesn't pass.

Usage: python3 scripts/demos.py fix|check
"""

import csv
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FIELDS = ["demo", "title", "kind", "told", "ours", "learn", "topic"]
KINDS = {
    # kind: (label in the demo, colour of the label, explanation in the overview)
    "game": ("How the game does it", "#2f6f3e",
             "The rules are those of a real game or program, known from its code, its data or a careful analysis. "
             "The setting is often ours, and where a number is ours too, the demo says so."),
    "outline": ("How the game does it, in outline", "#2f6f3e",
                "The makers describe what their game does, step by step or in a few sentences, but not the exact rules. We filled the gaps, and the demo says with what."),
    "method": ("A known method", "#2b5c9e", "The steps follow a paper, an article or a well-known technique, as its source describes it."),
    "own": ("Our own question", "#8a5200",
            "The demo takes one idea from a source and then asks something of its own. The rules and counts are ours, so it tells little about the game it names."),
}
FOLDERS = {"specific": "Demos by kind of content", "general": "Demos by technique"}
BOX = re.compile(r'\n[ \t]*<div class="demo-label"[^\n]*</div>')
LEDE = re.compile(r'<p class="lede" data-full-only>.*?</p>', re.S)
OVERVIEW = re.compile(r"(<!-- overview -->\n).*?(<!-- /overview -->)", re.S)


def rows():
    with open(ROOT / "demos/demos.csv", newline="", encoding="utf-8") as file:
        return {row["demo"]: row for row in csv.DictReader(file)}


def box(row):
    label, colour, _ = KINDS[row["kind"]]
    text = html.escape
    # "In outline" looks like the first label with its inside left open.
    chip, line = ("color: inherit", "dashed") if row["kind"] == "outline" else (f"background: {colour}; color: #fff", "solid")
    return (f'\n  <div class="demo-label" data-full-only data-demo-label="{row["kind"]}" style="border: 1px solid var(--border); border-left: 4px solid {colour};'
            f' background: var(--card); border-radius: 0 8px 8px 0; padding: 8px 14px; margin: 0 0 16px; max-width: 80ch; font-size: .92rem">'
            f'<strong style="display: inline-block; {chip}; border: 1.5px {line} {colour}; border-radius: 999px; padding: 1px 10px; margin-right: 8px">{label}</strong>'
            f'<b>From the sources:</b> {text(row["told"])}. <b>Our own:</b> {text(row["ours"])}.</div>')


def labelled(page, row):
    """The demo's page with the label box right after its introduction."""
    page = BOX.sub("", page)
    lede = LEDE.search(page)
    return page[:lede.end()] + box(row) + page[lede.end():]


def heading(path):
    return re.search(r"^# (.+)$", path.read_text(encoding="utf-8"), re.M).group(1)


def topics():
    """The guideline pages in the order of the two indexes: [(topic, page, title)]."""
    found = []
    for folder in FOLDERS:
        for link in re.findall(r"^[-*] .*?\]\(([\w/-]+\.md)\)", (ROOT / folder / "README.md").read_text(encoding="utf-8"), re.M):
            topic = f"{folder}/{link}".removesuffix("/README.md").removesuffix(".md")
            if topic not in [t for t, _, _ in found]:
                found.append((topic, f"../{folder}/{link}", heading(ROOT / folder / link)))
    return found


def games():
    """The example pages that embed each demo: {demo: [(folder, title)]}."""
    found = {}
    for page in sorted((ROOT / "examples").glob("[!_]*/README.md")):
        for name in dict.fromkeys(re.findall(r'data-demo="([a-z0-9-]+)"', page.read_text(encoding="utf-8"))):
            found.setdefault(name, []).append((page.parent.name, heading(page).split(": ")[0]))
    return found


def overview(data):
    pages = games()
    order = {kind: number for number, kind in enumerate(KINDS)}
    out = [""]
    out += [f"- **{label}** ({sum(r['kind'] == kind for r in data.values())} demos): {text}" for kind, (label, _, text) in KINDS.items()]
    out.append("")
    part = None
    for topic, page, name in topics():
        if topic.split("/")[0] != part:
            part = topic.split("/")[0]
            out += [f"## {FOLDERS[part]}", ""]
        rows = sorted((r for r in data.values() if r["topic"] == topic), key=lambda r: (order[r["kind"]], r["title"].lower()))
        if not rows:
            continue
        count = "1 demo" if len(rows) == 1 else f"{len(rows)} demos"
        out += [f"### {name}", "", f"{count}. The guidelines: [{name}]({page}).", "",
                "| Demo | What you learn | Label | Game page |", "| --- | --- | --- | --- |"]
        for r in rows:
            example = ", ".join(f"[{game}](../examples/{folder}/README.md)" for folder, game in pages.get(r["demo"], []))
            out.append(f"| [{r['title']}]({r['demo']}.html) | {r['learn']} | {KINDS[r['kind']][0]} | {example} |")
        out.append("")
    return "\n".join(out) + "\n"


def problems(data):
    """What is wrong with demos/demos.csv itself."""
    files = {path.stem for path in (ROOT / "demos").glob("*.html")}
    known = {topic for topic, _, _ in topics()}
    found = [f"{name}: no row in demos/demos.csv" for name in sorted(files - set(data))]
    found += [f"{name}: a row in demos/demos.csv, but no demo" for name in sorted(set(data) - files)]
    for name, row in data.items():
        found += [f"{name}: {field} is empty" for field in FIELDS if not row[field].strip()]
        if row["kind"] not in KINDS:
            found.append(f"{name}: unknown kind {row['kind']!r}")
        if row["topic"] not in known:
            found.append(f"{name}: unknown topic {row['topic']!r}")
        found += [f"{name}: {field} is too long ({len(row[field].split())} words, at most {most})"
                  for field, most in (("told", 28), ("ours", 20), ("learn", 20)) if len(row[field].split()) > most]
    return found


def main(command):
    data = rows()
    found = problems(data)
    if found:
        print("\n".join(found))
        return 1
    stale = []
    wanted = {ROOT / f"demos/{name}.html": lambda text, row=row: labelled(text, row) for name, row in data.items()}
    wanted[ROOT / "demos/README.md"] = lambda text: OVERVIEW.sub(lambda m: m.group(1) + overview(data) + m.group(2), text)
    for path, change in wanted.items():
        old = path.read_text(encoding="utf-8")
        new = change(old)
        if new != old:
            stale.append(path.relative_to(ROOT).as_posix())
            if command == "fix":
                path.write_text(new, encoding="utf-8")
    if command == "fix":
        print(f"{len(data)} demos; {len(stale)} file(s) rewritten.")
        return 0
    print("\n".join(f"{path}: out of date, run python3 scripts/demos.py fix" for path in stale) or f"{len(data)} demos have their labels.")
    return 1 if stale else 0


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in ("fix", "check"):
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
