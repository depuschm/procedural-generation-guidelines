# <Game or tool>

<!--
Copy this folder to examples/<game>/ and replace every placeholder. Example pages describe how a real game or
tool generates its content. They have no key rules and no rule prefix (ADR-0006). Every list item and table row
must contain a link. Give every claim its evidence (Developer, Official data, Wiki, Analysis or Observed, see
RANKING.md) and say which version of the game it applies to. Summarise in your own words: don't copy the game's
code, assets or long passages from sources. Reference entries start with their score (from sources.csv, added by
`python3 scripts/rank.py fix`). Delete this comment when done.
-->

Overview: what the game is, what it generates, and why its generator is worth studying. Two or three short paragraphs.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | <Studio, year> | [Source](https://example.com/about) |
| Generates | <Content, with its layer of the [Hendrikx pyramid](../../general/taxonomy.md)> | [Source](https://example.com/worldgen) |
| When | <At world creation, per chunk while playing, per run, …> | [Source](https://example.com/worldgen) |
| Seed | <What the seed is and what it reproduces> | [Source](https://example.com/seed) |
| Approach | <Constructive or generate-and-test, implicit or pass-based, …, see the [taxonomy](../../general/taxonomy.md)> | [Source](https://example.com/talk) |

## Adopted references

- `8` [Developer talk or post about the generator](https://example.com/talk) (Developer): what it covers.

## How it works

The generator as numbered steps, in the order the game runs them, for the version named in the heading.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | <What this step does> | [Technique](../../general/README.md) | Developer | [Source](https://example.com/talk) |

## Versions

| Version | What changed in generation | Source |
| --- | --- | --- |
| <1.0 (2011)> | <What changed> | [Source](https://example.com/changelog) |

## Lessons

What other generators can learn from this one.

| Lesson | Related rules | Source |
| --- | --- | --- |
| <Lesson in one sentence> | `CONTENT-1` | [Source](https://example.com/talk) |

## Open-source implementations

- `6` [Re-implementation, tool or mod that shows the technique](https://example.com/repo): what it demonstrates.

## Tutorials and further reading

- `6` [Analysis or tutorial](https://example.com/analysis) (Analysis): what you will learn.
