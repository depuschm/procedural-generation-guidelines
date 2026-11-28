---
status: accepted
date: 2026-11-28
decision-makers: depuschm
---

# Example pages describe how real games generate content, and have no rules

## Context and Problem Statement

Readers learn procedural generation best from real games: how Minecraft builds its terrain, how Terraria builds a world, how The Binding of Isaac grows a floor. These are descriptions of one game's choices, often of one version, and they rest on sources of very different reliability: the developers' own talks, official data formats, community wikis, third-party analyses, or only observation. Where do these descriptions go, and how do they relate to the rules?

## Decision Drivers

* Readers want to look up "how does game X do it", and to see each technique at work.
* A game's choice isn't a recommendation: it fits that game, at that time.
* Claims about how a game works must be checkable, and their reliability visible.

## Considered Options

* Mix game descriptions into the technique and content-type pages
* Write rules about games, such as "do it like Minecraft"
* A separate `examples/` folder of descriptive pages without rules, which link to the techniques and to the rules they illustrate

## Decision Outcome

Chosen option: "A separate `examples/` folder", because it keeps "what a game does" apart from "what we recommend". Example pages follow [`examples/_template`](../../examples/_template/README.md): at a glance, the generator as numbered steps, versions, lessons and implementations. Every claim names its evidence (Developer, Official data, Wiki, Analysis or Observed, see [RANKING.md](../../RANKING.md#evidence-for-how-a-game-works)) and the game version it applies to. A lesson that deserves a rule gets one in `general/` or `specific/`, and the example's "Lessons" table names its ID.

### Consequences

* Good, because readers find each game in one place, and each technique page links to the games that use it ("Used in").
* Good, because rules stay general, and the evidence labels show how far to trust each claim about a game.
* Bad, because a game update can make a page outdated. Version notes and the source re-check address that.

### Confirmation

`scripts/rank.py check` fails if a file in `examples/` has key rules, or names a rule ID that doesn't exist. `scripts/check_citations.py` checks that every list item and table row in `examples/` has a link.
