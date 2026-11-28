<!-- rule-prefix: CONTENT -->
# <Content type>

<!--
Copy this folder to specific/<content-type>/ and replace every placeholder, including the rule prefix on line 1
(upper-case and unique, for example TERR). Reference first: if a source already explains how to generate this
content well, adopt it and keep "Key rules" short. Every list item and table row must contain a link to a source
that supports it (checked by scripts/check_citations.py). Every reference entry and key rule starts with its
score, 1-10 (see RANKING.md). Write new rules without an ID: `python3 scripts/rank.py fix` assigns IDs, adds new
links to sources.csv for you to score, sorts the lists and adds the legend line. Delete this comment when done.
-->

Scope: what content this covers, and which layer of the [Hendrikx pyramid](../../general/taxonomy.md) it belongs to.

## Adopted references

- `9` [The best explanation of how to generate this content](https://example.com/guide): what it covers. **Start here.**

## How it works

Two or three short paragraphs of context, with demos where they help (see CONTRIBUTING.md, section 5).

## Techniques

| Technique | What it does | Good for | Source |
| --- | --- | --- | --- |
| <Technique, linking its general/ page> | One sentence | One sentence | [Source](https://example.com/technique) |

## Key rules

Only rules the adopted references don't already cover, or choices between options they leave open.

- `8` `CONTENT-1` **Short imperative rule.** One sentence of explanation. ([Source title](https://example.com/source))

## How to check

- `7` [Test or tool](https://example.com/tool-docs): what it checks. Checks `CONTENT-1`.

## Tools and libraries

- `6` [Library](https://example.com/library): what it provides.

## Used in

| Example | How it generates this content | Source |
| --- | --- | --- |
| [Game](../../examples/_template/README.md) | One sentence | [Source](https://example.com/game-talk) |

## Tutorials and further reading

- `6` [Tutorial](https://example.com/tutorial): what you will learn.
