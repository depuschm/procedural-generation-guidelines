#!/usr/bin/env python3
"""Labels and overview of the interactive demos, from demos/demos.csv.

demos/demos.csv has one row for each demo: its short title, its kind, what comes from the sources, what is our own,
what a reader learns, the topic it is listed under, its points (RANKING.md, "Scoring demos"), and the steps that turn
to something else, if there are any. The game pages in the overview are those that embed the demo. From that, `fix` writes
  - the label box under the introduction of every demo,
  - the overview by topic in demos/README.md, between the two "overview" comments.
A demo that no longer teaches enough isn't deleted: a row in demos/archive.csv (which game pages it was on, since
when, why, what to see instead) puts it into the archive at the end of the overview, and the reason into its box.
`check` changes nothing and fails if a demo has no row, a row is incomplete, a page still embeds a demo from
the archive, or `fix` would change something. `npm test` runs it first, so a demo without an honest label doesn't pass.

Usage: python3 scripts/demos.py fix|check
"""

import csv
import datetime
import html
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ARCHIVE = "demos/archive.csv"
FIELDS = ["demo", "title", "kind", "told", "ours", "learn", "topic"]
POINTS = {"focus": 2, "insight": 3, "ease": 2}  # the most that a demo gets for each
BACKING = {"game": 3, "method": 3, "outline": 2, "own": 1}  # points that follow from the label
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


def rows(path="demos/demos.csv"):
    with open(ROOT / path, newline="", encoding="utf-8") as file:
        return {row["demo"]: row for row in csv.DictReader(file)}


def score(row):
    """From 1 to 10: the sum of the points in RANKING.md."""
    return BACKING[row["kind"]] + sum(int(row[name]) for name in POINTS)


def day(iso):
    """2026-12-31 as 31 December 2026."""
    date = datetime.date.fromisoformat(iso)
    return f"{date.day} {date:%B %Y}"


def spoken(steps):
    """[1, 2, 3, 6] as "1 to 3 and 6"."""
    runs = []
    for step in steps:
        if runs and step == runs[-1][-1] + 1:
            runs[-1].append(step)
        else:
            runs.append([step])
    parts = []
    for run in runs:
        parts += [f"{run[0]} to {run[-1]}"] if len(run) > 2 else map(str, run)
    return " and ".join(filter(None, [", ".join(parts[:-1]), parts[-1]]))


def extras(row):
    """The sentence on the steps that turn to something else, and the dashed border of their buttons."""
    steps = [int(step) for step in row["extra"].split()]
    if not steps:
        return ""
    turn = "Steps {} turn" if len(steps) > 1 else "Step {} turns"
    buttons = ", ".join(f"body:not(.embed) #steps > button:nth-child({step})" for step in steps)
    return (f'<span data-extra-steps="{row["extra"]}" style="display: block; margin-top: 6px"><b>{turn.format(spoken(steps))} to something else:</b> '
            f'{html.escape(row["about"])}. The other steps make sense without {"them" if len(steps) > 1 else "it"}.</span><style>{buttons} {{ border-style: dashed; }}</style>')


def box(row, archived=None, data=None):
    label, colour, _ = KINDS[row["kind"]]
    text = html.escape
    # "In outline" looks like the first label with its inside left open.
    chip, line = ("color: inherit", "dashed") if row["kind"] == "outline" else (f"background: {colour}; color: #fff", "solid")
    note = ""
    if archived:
        instead = " and ".join(f'<a href="{name}.html">{text(data[name]["title"])}</a>' for name in archived["instead"].split())
        note = (f'<span style="display: block; margin-bottom: 8px"><b>In the archive since {day(archived["since"])}.</b> {text(archived["why"])}'
                f'{f" See instead: {instead}." if instead else ""}</span>')
    return (f'\n  <div class="demo-label" data-full-only data-demo-label="{row["kind"]}" style="border: 1px solid var(--border); border-left: 4px solid {colour};'
            f' background: var(--card); border-radius: 0 8px 8px 0; padding: 8px 14px; margin: 0 0 16px; max-width: 80ch; font-size: .92rem">{note}'
            f'<strong style="display: inline-block; {chip}; border: 1.5px {line} {colour}; border-radius: 999px; padding: 1px 10px; margin-right: 8px">{label}</strong>'
            f'<b>From the sources:</b> {text(row["told"])}. <b>Our own:</b> {text(row["ours"])}.{extras(row)}</div>')


def labelled(page, row, archived=None, data=None):
    """The demo's page with the label box right after its introduction."""
    page = BOX.sub("", page)
    lede = LEDE.search(page)
    return page[:lede.end()] + box(row, archived, data) + page[lede.end():]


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


def game_links(folders):
    """Links to the example pages in these folders."""
    return ", ".join(f"[{heading(ROOT / 'examples' / folder / 'README.md').split(': ')[0]}](../examples/{folder}/README.md)" for folder in folders)


def games():
    """The folders of the example pages that embed each demo: {demo: [folder]}."""
    found = {}
    for page in sorted((ROOT / "examples").glob("[!_]*/README.md")):
        for name in dict.fromkeys(re.findall(r'data-demo="([a-z0-9-]+)"', page.read_text(encoding="utf-8"))):
            found.setdefault(name, []).append(page.parent.name)
    return found


def embedded(names):
    """Pages that embed one of these demos: [(name, page)]."""
    pages = [path for folder in ("general", "specific", "examples") for path in sorted((ROOT / folder).rglob("*.md"))]
    return [(name, path.relative_to(ROOT).as_posix()) for path in pages
            for name in re.findall(r'data-demo="([a-z0-9-]+)"', path.read_text(encoding="utf-8")) if name in names]


def overview(everything, archive):
    data = {name: row for name, row in everything.items() if name not in archive}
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
        rows = sorted((r for r in data.values() if r["topic"] == topic), key=lambda r: (-score(r), order[r["kind"]], r["title"].lower()))
        if not rows:
            continue
        count = "1 demo" if len(rows) == 1 else f"{len(rows)} demos"
        out += [f"### {name}", "", f"{count}. The guidelines: [{name}]({page}).", "",
                "| Score | Demo | What you learn | Label | Game page |", "| --- | --- | --- | --- | --- |"]
        for r in rows:
            example = game_links(pages.get(r["demo"], []))
            out.append(f"| {score(r)} | [{r['title']}]({r['demo']}.html) | {r['learn']} | {KINDS[r['kind']][0]} | {example} |")
        out.append("")
    if archive:
        link = lambda name: f"[{everything[name]['title']}]({name}.html)"
        out += ["## Archive", "", "Demos that no page shows any more. They still work, and each says why it is here. "
                "The number behind the demo to see instead is its score.", "",
                "| Score | Demo | Game page | Since | Why it is here | See instead |", "| --- | --- | --- | --- | --- | --- |"]
        out += [f"| {score(everything[name])} | {link(name)} | {game_links(row['pages'].split())} | {day(row['since'])} | {row['why']} | "
                f"{', '.join(f'{link(other)} ({score(everything[other])})' for other in row['instead'].split())} |"
                for name, row in sorted(archive.items(), key=lambda item: (-score(everything[item[0]]), everything[item[0]]["title"].lower()))]
        out.append("")
    return "\n".join(out) + "\n"


def problems(data, archive):
    """What is wrong with demos/demos.csv and demos/archive.csv themselves."""
    files = {path.stem for path in (ROOT / "demos").glob("*.html")}
    known = {topic for topic, _, _ in topics()}
    found = [f"{name}: no row in demos/demos.csv" for name in sorted(files - set(data))]
    found += [f"{name}: a row in demos/demos.csv, but no demo" for name in sorted(set(data) - files)]
    for name, row in data.items():
        found += [f"{name}: {field} is empty" for field in FIELDS if not row[field].strip()]
        found += [f"{name}: {field} must be a number from 0 to {most}" for field, most in POINTS.items()
                  if row[field] not in map(str, range(most + 1))]
        if bool(row["extra"].strip()) != bool(row["about"].strip()):
            found.append(f"{name}: extra and about belong together")
        if row["extra"].split() != [str(step) for step in sorted({int(step) for step in re.findall(r"\d+", row["extra"])})]:
            found.append(f"{name}: extra must be step numbers in order, such as 8 9 10")
        if row["kind"] not in KINDS:
            found.append(f"{name}: unknown kind {row['kind']!r}")
        if row["topic"] not in known:
            found.append(f"{name}: unknown topic {row['topic']!r}")
        found += [f"{name}: {field} is too long ({len(row[field].split())} words, at most {most})"
                  for field, most in (("told", 28), ("ours", 20), ("learn", 20), ("about", 20)) if len(row[field].split()) > most]
    for name, row in archive.items():
        found += [f"{name}: {field} is empty in {ARCHIVE}" for field in ("since", "why") if not row[field].strip()]
        found += [f"{name}: {ARCHIVE} names the unknown demo {other}" for other in [name, *row["instead"].split()] if other not in data]
        found += [f"{name}: {ARCHIVE} names the unknown game page {folder}" for folder in row["pages"].split()
                  if not (ROOT / "examples" / folder / "README.md").exists()]
    found += [f"{name}: in the archive, but {page} still embeds it" for name, page in embedded(archive)]
    return found


def main(command):
    data, archive = rows(), rows(ARCHIVE)
    found = problems(data, archive)
    if found:
        print("\n".join(found))
        return 1
    stale = []
    wanted = {ROOT / f"demos/{name}.html": lambda text, row=row: labelled(text, row, archive.get(row["demo"]), data) for name, row in data.items()}
    wanted[ROOT / "demos/README.md"] = lambda text: OVERVIEW.sub(lambda m: m.group(1) + overview(data, archive) + m.group(2), text)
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
    print("\n".join(f"{path}: out of date, run python3 scripts/demos.py fix" for path in stale) or f"{len(data)} demos have their labels, {len(archive)} of them in the archive.")
    return 1 if stale else 0


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in ("fix", "check"):
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
