---
status: accepted
date: 2026-12-31
decision-makers: depuschm
---

# Weak demos go to an archive

## Context and Problem Statement

When all 543 demos got their labels ([ADR-0008](0008-every-demo-says-what-it-is.md)), a few turned out to teach too little: their results are what anybody would expect, or they run on invented rules although the game's real ones are known. What happens to a demo that is weak, or that a better one replaces?

## Considered Options

* Delete it, since the history of the repository keeps it
* Leave it where it is
* Move it to an archive that says why it is there

## Decision Outcome

Chosen option: "Move it to an archive that says why it is there". Nobody looks for an idea in the history of a repository, and a weak demo can still have one good step, a drawing or a piece of code that we want again. So the file stays where it is and keeps working. [demos/archive.csv](../../demos/archive.csv) says since when it is in the archive, why, and what to see instead. `python3 scripts/demos.py fix` writes that into the demo and lists it at the end of [the overview](../../demos/README.md#archive). No page embeds it any more.

### Consequences

* Good, because nothing is lost, old links keep working, and bringing a demo back takes one line.
* Good, because the reason stands in the demo itself, so the same mistake isn't made twice.
* Bad, because archived demos still have to pass the test, which takes a few seconds for each.

### Confirmation

`npm test` runs `python3 scripts/demos.py check`, which fails if a row in the archive is incomplete or if a page still embeds an archived demo.
