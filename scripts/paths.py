#!/usr/bin/env python3
"""Learning paths: which idea needs which, and in what order to learn them.

general/learning-ideas.csv has one row for each idea:

  id      a short, stable name, such as "noise"
  idea    the name shown to readers
  term    the usual name of the technique, for looking it up
  says    the idea in a sentence or two, in plain words
  needs   ids of the ideas that one has to know first (real needs only), separated by spaces
  page    the section that explains it, such as general/noise.md#how-it-works
  demo    the demo to play, by its file name without .html, and
  step    the step at which to open it, or the steps to play, such as 1-5
  level   1 (easy), 2 (takes longer) or 3 (hard)

general/learning-paths.csv has one row for each path: its id, title, what it is about, the ids of its ideas in their
order, and games to look at afterwards (Markdown). The first one is the short path, which the others may build on.

From these, `fix` writes
  - the overview, the paths and the table of all ideas in general/learning-paths.md, between its "glance", "paths"
    and "ideas" comments,
  - the line "Good to know first" under the scope of every guideline page that explains an idea.
`check` changes nothing and fails if an idea comes before something that it needs, if a link leads nowhere, if a demo
is in the archive, or if `fix` would change something. `npm test` runs it.

Usage: python3 scripts/paths.py fix|check
"""

import csv
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PAGE = "general/learning-paths.md"
LEVELS = {"1": "easy", "2": "takes longer", "3": "hard"}
FIRST = re.compile(r"<!-- first -->\n.*?<!-- /first -->\n\n", re.S)
PATHS = re.compile(r"(<!-- paths -->\n).*?(<!-- /paths -->)", re.S)
GLANCE = re.compile(r"(<!-- glance -->\n).*?(<!-- /glance -->)", re.S)
IDEAS = re.compile(r"(<!-- ideas -->\n).*?(<!-- /ideas -->)", re.S)
MOST = 3  # links in "Good to know first"


def table(name):
    with open(ROOT / name, newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def ideas():
    return {row["id"]: {**row, "needs": row["needs"].split()} for row in table("general/learning-ideas.csv")}


def paths():
    return [{**row, "ideas": row["ideas"].split()} for row in table("general/learning-paths.csv")]


def demos():
    return {row["demo"]: row for row in table("demos/demos.csv")}


def slug(heading):
    return re.sub(r"[^\w\- ]", "", heading.replace("`", "")).strip().lower().replace(" ", "-")


def relative(target, page):
    """A repository path as a link from another page."""
    return os.path.relpath(target, os.path.dirname(page) or ".").replace(os.sep, "/")


def link(idea, page):
    return f'[{idea["idea"]}]({relative(idea["page"], page)})'


def in_words(parts):
    return parts[0] if len(parts) == 1 else ", ".join(parts[:-1]) + " and " + parts[-1]


def every_need(name, known):
    """All ideas that an idea rests on, directly or not."""
    found = set()
    for need in known[name]["needs"]:
        found |= {need} | every_need(need, known)
    return found


def at_step(idea):
    """What follows a demo's address to open it at the right step. Without a step, some demos open near their end."""
    first, _, last = idea["step"].partition("-")
    return f"#step={first}&steps={first}-{last}" if last else f"#step={first}"


def play(idea, titles):
    return f'[{titles[idea["demo"]]["title"]}](../demos/{idea["demo"]}.html{at_step(idea)})'


def path_table(path, short, known, titles):
    """The stops of a path. An idea's needs are either earlier stops of the same path or stops of the short one."""
    lines = []
    if path is not short:
        needed = {need for name in path["ideas"] for need in known[name]["needs"]} & set(short["ideas"])
        needed |= {deeper for name in needed for deeper in every_need(name, known)}
        stops = [short["ideas"].index(name) + 1 for name in short["ideas"] if name in needed]
        lines += ["From the [short path](#the-short-path) you need "
                  + (f"stop{'s' if len(stops) > 1 else ''} {in_words([str(n) for n in stops])}." if stops else "nothing: you can start here at once."), ""]
    lines += ["| The idea | Play | Read |", "| --- | --- | --- |"]
    for number, name in enumerate(path["ideas"], start=1):
        idea = known[name]
        page, anchor = idea["page"].split("#")
        lines.append(f'| **{number}. {idea["idea"]}** ({idea["term"]}). {idea["says"]} *{LEVELS[idea["level"]].capitalize()}.* | {play(idea, titles)} | '
                     f'[{section_title(page, anchor)}]({relative(idea["page"], PAGE)}) |')
    return "\n".join(lines) + "\n"


def glance(known, all_paths, titles):
    """All paths on a few lines."""
    lines = ["| Path | Its stops, each with a demo to play |", "| --- | --- |"]
    for path in all_paths:
        stops = " → ".join(f'[{known[name]["idea"]}]({play(known[name], titles).split("](")[1]}' for name in path["ideas"])
        lines.append(f'| [{path["title"]}](#{slug(path["title"])}) | {stops} |')
    return "\n".join(lines) + "\n"


def headings(page):
    return {slug(h): h.replace("`", "") for h in re.findall(r"^#+ (.+)$", (ROOT / page).read_text(encoding="utf-8"), re.M)}


def section_title(page, anchor):
    found = headings(page)
    title = re.search(r"^# (.+)$", (ROOT / page).read_text(encoding="utf-8"), re.M).group(1)
    return f"{title}: {found[anchor]}"


def ideas_table(known, all_paths, titles):
    """Every idea with what it needs, in the order of the pages, for whoever wants to look something up."""
    on = {name: path["title"] for path in reversed(all_paths) for name in path["ideas"]}
    lines = ["| The idea | Usual name | Know this first | Play | Path | How hard |", "| --- | --- | --- | --- | --- | --- |"]
    for name, idea in known.items():
        needs = ", ".join(link(known[need], PAGE) for need in idea["needs"]) or "nothing"
        path = f"[{on[name]}](#{slug(on[name])})" if name in on else "on none"
        lines.append(f"| {link(idea, PAGE)} | {idea['term']} | {needs} | {play(idea, titles)} | {path} | {LEVELS[idea['level']]} |")
    return "\n".join(lines) + "\n"


def good_to_know(page, known):
    """The line under a guideline page's scope: what its ideas need from other pages, without what follows from that."""
    here = [idea for idea in known.values() if idea["page"].split("#")[0] == page]
    needs = {need for idea in here for need in idea["needs"] if known[need]["page"].split("#")[0] != page}
    needs -= {deeper for need in needs for deeper in every_need(need, known)}
    order = [name for name in known if name in needs]
    words = in_words([link(known[name], page) for name in order]) if order else "nothing, you can start here"
    return (f"<!-- first -->\n**Good to know first:** {words}. "
            f"The [learning paths]({relative(PAGE, page)}) put all ideas in order.\n<!-- /first -->\n\n"), len(order)


def rendered(known, all_paths, titles):
    """{page: text} as it should be."""
    texts = {}
    text = (ROOT / PAGE).read_text(encoding="utf-8")
    sections = []
    for number, path in enumerate(all_paths):
        if number == 1:
            sections.append("## One path for each goal\n\nChoose what you would like to understand or to make. The order of the paths doesn't matter.")
        section = f'{"###" if number else "##"} {path["title"]}\n\n{path["about"]}\n\n' + path_table(path, all_paths[0], known, titles)
        if path["games"]:
            section += f'\n**Games to look at afterwards:** {path["games"]}\n'
        sections.append(section.rstrip("\n"))
    text = PATHS.sub(lambda m: m.group(1) + "\n" + "\n\n".join(sections) + "\n\n" + m.group(2), text)
    text = GLANCE.sub(lambda m: m.group(1) + "\n" + glance(known, all_paths, titles) + "\n" + m.group(2), text)
    texts[PAGE] = IDEAS.sub(lambda m: m.group(1) + "\n" + ideas_table(known, all_paths, titles) + "\n" + m.group(2), text)
    for page in sorted({idea["page"].split("#")[0] for idea in known.values()}):
        text = FIRST.sub("", (ROOT / page).read_text(encoding="utf-8"))
        line, _ = good_to_know(page, known)
        # After the scope and before the note on scores
        texts[page] = re.sub(r"^(?=> Entries are sorted by score)", lambda m: line, text, count=1, flags=re.M)
    return texts


def problems(known, all_paths, titles):
    found, archive = [], {row["demo"] for row in table("demos/archive.csv")}
    for name, idea in known.items():
        where = f"learning-ideas.csv, {name}"
        found += [f"{where}: needs {need}, which isn't in the list" for need in idea["needs"] if need not in known]
        page, _, anchor = idea["page"].partition("#")
        if not (ROOT / page).exists() or anchor not in headings(page):
            found.append(f"{where}: {idea['page']} leads nowhere")
        if idea["demo"] not in titles:
            found.append(f"{where}: there is no demo {idea['demo']}")
        elif idea["demo"] in archive:
            found.append(f"{where}: {idea['demo']} is in the archive")
        if idea["level"] not in LEVELS or not re.fullmatch(r"\d+(-\d+)?", idea["step"]):
            found.append(f"{where}: give the level (1 to 3) and the step")
    if found:
        return found
    order = list(known)
    for name, idea in known.items():
        found += [f"learning-ideas.csv: {need} must stand above {name}, which needs it" for need in idea["needs"] if order.index(need) > order.index(name)]
    if found:
        return found
    short = set(all_paths[0]["ideas"])
    for path in all_paths:
        seen = set() if path is all_paths[0] else set(short)
        for name in path["ideas"]:
            if name not in known:
                found.append(f"learning-paths.csv, {path['id']}: there is no idea {name}")
                continue
            found += [f"learning-paths.csv, {path['id']}: {name} needs {need}, which comes later or not at all"
                      for need in known[name]["needs"] if need not in seen]
            if path is not all_paths[0] and name in short:
                found.append(f"learning-paths.csv, {path['id']}: {name} is already on the short path")
            seen.add(name)
    for page in {idea["page"].split("#")[0] for idea in known.values()}:
        if good_to_know(page, known)[1] > MOST:
            found.append(f"{page}: needs more than {MOST} ideas first")
    return found


def main(command):
    known, all_paths, titles = ideas(), paths(), demos()
    found = problems(known, all_paths, titles)
    if not found:
        for page, text in rendered(known, all_paths, titles).items():
            path = ROOT / page
            if path.read_text(encoding="utf-8") != text:
                if command == "fix":
                    path.write_text(text, encoding="utf-8")
                else:
                    found.append(f"{page}: out of date (run python3 scripts/paths.py fix)")
    for problem in found:
        print(problem)
    print(f"{len(found)} problem(s)." if found else f"OK: {len(all_paths)} learning paths and {len(known)} ideas are in order.")
    return 1 if found else 0


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1] not in ("fix", "check"):
        sys.exit(__doc__)
    sys.exit(main(sys.argv[1]))
