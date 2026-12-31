# Instructions for AI agents

This repository is a curated, source-linked collection of procedural generation guidelines: techniques, content types, examples of how real games generate their content, interactive demos, and AI skills that apply them.

## Using the guidelines (in other projects)

- Guidelines live in `general/` (foundations and techniques) and `specific/<content-type>/`. Examples of real games are in `examples/<game>/`.
- When you apply or cite a guideline, use the rule's ID (for example `SEED-1`, listed in [RULES.md](RULES.md)) and include the rule's source link.
- Every source, rule and demo has a score from 1 to 10 ([RANKING.md](RANKING.md)), and lists are sorted by it. Read the highest-scored entries first. Use rule scores to weigh findings: 9–10 strongly recommended, 6–8 recommended, 1–5 conditional.
- When you describe how a game generates its content, say what the evidence is (Developer, Official data, Wiki, Analysis or Observed) and which version it applies to, as the example pages do.
- Don't invent rules, links or facts about games. If no guideline covers a question, say so.

## Editing this repository

Follow [CONTRIBUTING.md](CONTRIBUTING.md). The rules that matter most:

1. **Reference first.** If an authoritative source exists, add it under "Adopted references" instead of rewriting it.
2. **Every list item and table row in `general/`, `specific/` and `examples/` must contain a link** to a source that supports it. Prose paragraphs are for context only.
3. **Verify every link you add** by fetching it. Make sure it loads and actually supports the statement. Never add a URL from memory without checking it.
4. **Score every new entry** following [RANKING.md](RANKING.md): sources in `sources.csv`, rules inline. Then run `python3 scripts/rank.py fix`, which assigns rule IDs. Never edit or reuse rule IDs by hand.
5. **Example pages describe; they have no key rules** ([ADR-0006](docs/decisions/0006-examples-describe-and-have-no-rules.md)). Put rules in `general/` or `specific/` and link them from the example's "Lessons" table.
6. **Demos follow the contract in [demos/README.md](demos/README.md)**: deterministic, seed and settings in the address, steps numbered from 1. Run `npm test` after changing one.
7. Run `python3 scripts/check_citations.py` and `python3 scripts/rank.py check` after editing guideline files.
8. When adding a content type or an example, update the indexes in `README.md` and in `specific/README.md` or `examples/README.md`.
9. Planned but unscheduled work, such as a future section of experiments built from the demos, is in [docs/roadmap.md](docs/roadmap.md). Read it before adding a new kind of content or a new section to the website.
10. **Don't edit files in `tooling/`.** It's a downloaded copy of [guidelines-tooling](https://github.com/depuschm/guidelines-tooling), which other guidelines repositories use too, and it's updated automatically. Change shared scripts and workflows there, and this repository's settings in `guidelines.toml`.
