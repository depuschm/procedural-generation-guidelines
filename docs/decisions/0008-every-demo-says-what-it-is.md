---
status: accepted
date: 2026-12-31
decision-makers: depuschm
---

# Every demo says how much of it comes from the sources

## Context and Problem Statement

By the end of 2026 there were 543 demos. Some follow a game's published code line by line. Others take one remark by a designer and then ask a question of their own, with rules that we made up. Both kinds looked the same to a reader, and the difference stood only in the footer. The list of all demos had become one table of 543 long rows. How can a reader see at once what a demo tells about the game it names, and find the right one?

## Decision Drivers

* Nobody should take our own toy for the way a game works.
* A demo on a question of our own can still teach a lot, so it needn't go. It has to say what it is.
* The label must not depend on who wrote the demo's text, and must not get lost when a demo changes.

## Considered Options

* Leave it to the introduction and the footer of each demo
* Keep only demos that follow a source closely
* Give every demo one of four labels, with a line on what is told and what is ours, from one list

## Decision Outcome

Chosen option: "four labels from one list". [demos/demos.csv](../../demos/demos.csv) has a row for every demo, and `python3 scripts/demos.py fix` writes from it the box under the introduction of each demo and the overview by topic in [demos/README.md](../../demos/README.md).

* **How the game does it**: the rules that run are the real ones, known from code, official data or a careful analysis.
* **How the game does it, in outline**: the makers describe what they do, but not the exact rules. We filled the gaps.
* **A known method**: the steps follow a paper, an article or a well-known technique.
* **Our own question**: one idea from a source, then rules and counts of our own.

What decides is where the rules that run in most of the steps come from. The number of sources doesn't count, and neither does the setting: a game's real rules stay real when a squirrel follows them.

### Consequences

* Good, because a reader sees the label before the first step, and the website shows it under every embedded demo as well.
* Good, because the overview says in one plain sentence what each demo teaches. Many titles are playful and don't.
* Bad, because every new demo needs one more row, and the line between two labels is sometimes a judgement.
* Neutral, because the labels don't rank demos: a question of our own can be the better lesson.

### Confirmation

`npm test` runs `python3 scripts/demos.py check` first. It fails if a demo has no row, if a row is incomplete, or if a box or the overview is out of date.
