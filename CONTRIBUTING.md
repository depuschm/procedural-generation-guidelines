# Contributing

## 1. Reference first

Before writing anything, look for an existing source that covers the topic. Prefer sources in this order:

1. Primary sources: the paper, article or reference implementation by the person who invented the technique, and the developers' own talks, posts and books about their game's generator
2. Official documentation of tools, engines and games, such as a game's documentation of its data-driven world generation
3. Recognised explainers and textbooks, such as complete interactive explanations and free textbooks
4. Well-maintained community wikis, analyses and open-source implementations

If such a source exists, **add it under "Adopted references"** with one line saying what it covers and when to use it. Don't restate its content.

Write your own rule under "Key rules" only when:

- no single source covers the point, or several sources need to be combined,
- sources disagree and we have to pick one, or
- a generator's author needs to choose between options the sources leave open.

Even then, the rule must link to the source or sources that support it.

**General rule or content-type rule?** Check [RULES.md](RULES.md) before adding a rule. If a general rule already states the principle, a content-type rule should add only what is specific to that content, and name the general rule's ID, not restate it. For example, the terrain rule on chunk seams names the general rule on seeding by coordinates. When three or more content types need the same principle, add it to `general/` and keep the content-type rules to their specifics.

## 2. Where things go

| Folder | What it holds | Key rules? |
| --- | --- | --- |
| [`general/`](general/README.md) | Foundations and techniques that apply to any generator: taxonomy, seeds and randomness, noise, density functions, and the other technique families | Yes |
| [`specific/`](specific/README.md) | One folder per kind of content, grouped by the layers of the Hendrikx pyramid: terrain, caves, dungeons, items, quests, … | Yes |
| [`examples/`](examples/README.md) | One folder per real game or tool, describing how it generates its content | **No** ([ADR-0006](docs/decisions/0006-examples-describe-and-have-no-rules.md)) |
| [`demos/`](demos/README.md) | Interactive demos that pages embed | — ([ADR-0007](docs/decisions/0007-interactive-demos-in-the-repository.md)) |

## 3. File format

### Guideline files (`general/` and `specific/`)

Every guideline file uses these sections. Leave out any section that would be empty.

```markdown
<!-- rule-prefix: TOPIC -->
# Topic

One or two sentences on scope.

> Entries are sorted by score from 1 to 10 ([criteria](../RANKING.md)): … (added by rank.py fix)

## Adopted references

- `9` [Title](https://…): what it covers and when to use it.

## How it works

Short prose for context, plus demos (see section 5). No rules here, and keep it short: link to the
adopted references for the full explanation.

## Techniques

| Technique | What it does | Good for | Source |
| --- | --- | --- | --- |
| Name | One sentence | One sentence | [Source](https://…) |

## Key rules

### Subsection

- `8` `TOPIC-1` **Short imperative rule.** One sentence of explanation. ([Source](https://…))

## How to check

- `7` [Test or tool](https://…): what it checks automatically. Checks `TOPIC-1`.

## Tools and libraries

- `6` [Library](https://…): what it provides, and for which languages or engines.

## Used in

| Example | How it uses this | Source |
| --- | --- | --- |
| [Game](../examples/game/README.md) | One sentence | [Source](https://…) |

## Tutorials and further reading

- `6` [Title](https://…): what you will learn.
```

### Example pages (`examples/`)

Copy [`examples/_template/README.md`](examples/_template/README.md). Example pages describe; they don't prescribe. They have no "Key rules" section and no rule prefix. They link to the techniques in `general/` and `specific/`, and their "Lessons" table names the rules a lesson relates to. Every claim names its evidence: Developer, Official data, Wiki, Analysis or Observed ([RANKING.md](RANKING.md#evidence-for-how-a-game-works)). Describe the technique, never copy the game's code or assets, and say which version of the game a description applies to.

### Rules for every file

- **Every list item and every table row must contain a link.** A parent item whose sub-items each have a link is fine. Prose paragraphs give context only. Don't put rules in them.
- **Every reference entry and key rule starts with its score** in backticks. **Key rules also have an ID.** See [Scores, IDs and freshness](#4-scores-ids-and-freshness) below.
- **"How to check"** lists tests and tools that check rules automatically, such as a determinism test in CI. Name the rule IDs each one checks, and link its documentation.
- Link to the most specific page that supports the statement, not to a site's home page.
- Keep rules short. If a rule needs more than two sentences, the source probably deserves an "Adopted references" entry instead.
- Don't paste large excerpts or code from sources. Summarise in your own words and link.
- If you use an abbreviation that readers may not know, add it to [GLOSSARY.md](GLOSSARY.md). The website shows its meaning as a tooltip wherever it appears.

## 4. Scores, IDs and freshness

**Scores.** Every source and every key rule has a score from 1 to 10. [RANKING.md](RANKING.md) defines the criteria and levels.

- **Sources**: the score lives in [sources.csv](sources.csv), one row per URL. A reference entry shows the score of its first link.
- **Key rules**: the score is written at the start of the rule, for example `` `8` `SEED-3` **Rule.** ``.

**Rule IDs.** Every key rule has a stable ID, made of the file's prefix and a number, such as `SEED-3` or `TERR-2`. The prefix is declared on the file's first line as `<!-- rule-prefix: SEED -->`.

- New rules get the next free number automatically. Don't pick numbers yourself.
- A rule keeps its ID when it's reworded, re-scored or re-sorted.
- When a rule is removed, its ID is retired in [rules.csv](rules.csv) and never reused. To move a rule to another file, remove it and add it as a new rule there.
- [RULES.md](RULES.md) lists every rule by ID. Every rule ID that a file mentions must exist.

**Freshness.** Each source has a `verified` date in `sources.csv`, the last time someone confirmed the page still says what it's cited for.

- New links get today's date. You must have verified them (see [AGENTS.md](AGENTS.md)).
- Sources older than a year show up in the CI summary. Re-verify them with the `reverify-sources` project skill, or by hand: read the page, then update the date or fix the entry.

After adding or changing entries, run:

```bash
python3 scripts/rank.py fix
```

The command:

- adds new links to `sources.csv` with an empty score and removes unused ones,
- copies scores into the reference entries and gives new rules an ID,
- sorts every list by score,
- regenerates [SOURCES.md](SOURCES.md), [RULES.md](RULES.md) and the checklists.

Fill in the empty scores, then run it again. Lists must be tight (no blank lines between items) to be sorted.

## 5. Demos

Demos live in [`demos/`](demos/README.md), one self-contained HTML file each. They follow the demo contract there: deterministic, with the seed and settings in the address, and the steps numbered from 1.

To embed a demo in a page, put this where the reader needs it, usually right after the paragraph it illustrates:

```html
<div class="demo" data-demo="terrain-pipeline" data-step="3" data-steps="2-4" markdown>

[Interactive demo: a world from one function, steps 2 to 4](../demos/terrain-pipeline.html#step=3&steps=2-4)

</div>
```

- `data-demo` is the file name in `demos/` without `.html`.
- `data-step` is the step it opens at, and `data-steps` limits the step buttons to a range. Both are optional. One demo can be embedded at different steps on different pages.
- A page in `general/` or `specific/` embeds at most nine demos, in "How it works", and the ones with the best scores that explain its basics. Any other demo gets a plain link behind the sentence or the rule that it shows. It stays embedded on its game page, and [the overview](demos/README.md) lists it by topic. When a better demo comes, it takes the place of a weaker one.
- `data-seed` sets the seed, and `data-hash` adds any other settings, in the demo's own address format.
- The link inside is what readers see without JavaScript, and what GitHub shows. Keep it pointing at the same demo and steps, and keep the blank lines around it: without them, GitHub shows the raw Markdown.

The website turns the block into the live demo when the reader scrolls to it. A demo illustrates its sources and doesn't replace them: the page that embeds it still cites them.

**Say what a demo is.** Every demo has a row in [`demos/demos.csv`](demos/demos.csv): its title, its kind, what comes from the sources, what is our own, and one plain sentence on what a reader learns. The kinds are explained in [demos/README.md](demos/README.md). What decides is where the rules that run in the demo come from, not which game it names. If you can't tell from the sources how the game does it, the kind is `outline` or `own`, and that's fine: say so. The row also has the points for the demo's score ([RANKING.md](RANKING.md#scoring-demos)). `python3 scripts/demos.py fix` writes the label into the demo and the row into the overview, and `npm test` checks both.

**Don't delete a demo.** One that no longer teaches enough goes into the archive, with the reason, so that we can still use it later. [demos/README.md](demos/README.md#moving-a-demo-to-the-archive) has the steps.

## 6. Adding a content type or an example

**A content type** (`specific/`):

1. Copy [`specific/_template/`](specific/_template/README.md) to `specific/<content-type>/` (lower-case, hyphenated).
2. Fill in `README.md`, and set a new, unique rule prefix in its first line. Split into more files only when the README gets long, keeping the prefix so the rule IDs don't change.
3. Add it to [specific/README.md](specific/README.md), under its layer of the pyramid, and to the table in the root [README.md](README.md).
4. Give it a sidebar icon for the website in `NAV_ICONS` in [scripts/site_extras.py](scripts/site_extras.py).

**An example** (`examples/`):

1. Copy [`examples/_template/`](examples/_template/README.md) to `examples/<game>/`.
2. Fill it in, and split big games into more files, such as `terrain.md` and `history.md`.
3. If sources say what it descends from and what it changed in generation, add a row to [examples/lineage.csv](examples/lineage.csv) (the family tree of games: what each game changed, not whether it improved) and run `python3 scripts/lineage.py fix`, which regenerates the family tables on the pages and the tree on [Families of games](examples/families.md).
4. Add it to [examples/README.md](examples/README.md) under its genre, using the genres its Wikipedia article lists (add a genre heading only when no existing one fits; something that isn't a game, such as a tool, goes under "Tools and other media"), and to the table in the root [README.md](README.md), and to the "Used in" tables of the techniques it uses.

## 7. Checks

Run these before opening a pull request:

```bash
python3 scripts/check_citations.py                     # every list item and table row has a link
python3 scripts/rank.py check                          # scores, IDs, sort order and generated files
python3 scripts/lineage.py check                       # the family tree of games: sources and generated tables
python3 scripts/paths.py check                         # the learning paths: nothing comes before what it needs
python3 scripts/verify_sources.py                      # no broken or retired sources (needs network)
python3 scripts/verify_sources.py --stale              # sources not verified in the last year
python3 scripts/check_tables.py                        # no table row is broken (npm test runs it too)
npm ci && npm test                                     # every demo loads, is deterministic and embeds
lychee --config tooling/lychee.toml --config lychee.toml './**/*.md'   # links resolve (https://lychee.cli.rs/)
claude plugin validate .                               # plugin and marketplace manifests are valid
zizmor .                                               # workflows are secure (https://docs.zizmor.sh/)
```

`check_citations.py`, `rank.py`, `verify_sources.py`, `build_site.py`, the shared settings of the link check and the website, and most CI checks are used by several guidelines repositories. They live in [guidelines-tooling](https://github.com/depuschm/guidelines-tooling). The scripts download its newest version into `tooling/`, which git ignores, and update it before each use. For lychee and before `pip install`, do that yourself with `python3 scripts/shared.py`. To change something shared, change it in that repository. This repository's own settings are in [`guidelines.toml`](guidelines.toml). The website's icons, demos and examples are in [scripts/site_extras.py](scripts/site_extras.py), and its name and logo in [`zensical.toml`](zensical.toml).

To preview the website, install the generator once and build or serve it:

```bash
python3 scripts/shared.py                # downloads the shared settings into tooling/
pip install -r requirements.txt
python3 scripts/build_site.py            # builds build/site/ in strict mode, like CI
python3 scripts/build_site.py --serve    # live preview at http://localhost:8000
```

The script stages the Markdown and the demos, and generates the navigation from the indexes, so a new file appears on the site once it's linked from its index. Links to files that aren't on the site, such as CSV files and scripts, point to GitHub.

CI runs the same checks on every push and pull request, and weekly to catch link rot and retired pages. `verify_sources.py` catches pages that still answer HTTP 200 but redirect to a home, 404 or "deprecated" page, or that serve an empty page marked `noindex`, which a plain link checker misses.

Server errors don't fail the build. A server error (HTTP 502–504) usually means a temporary outage: it passes the link check, and `verify_sources.py` lists the source as unreachable, as it does for timeouts and missing DNS records. The source re-check (`.claude/skills/reverify-sources`) follows up on unreachable sources.

### Sites that block automated link checks

Some sites return `403` to bots even when the page exists. They are listed in [`lychee.toml`](lychee.toml) under `exclude`. Check those links by hand, and only add a domain to the list after confirming in a browser that the page works.

### Pages that move or disappear

Old game-development pages move often: blogs change hosts, and talks move between video sites. When a source breaks, first check whether the page or its whole site just moved. Look for a redirect or a move notice, check whether other links to the same site broke too, and search for the page's title. If it moved, update the link and read the new page. If the page is gone, an archived copy (for example on the Internet Archive) may stand in for a primary source that has no other home: link the archived copy and say so in the entry. Ask the repository owner before removing a source that has no replacement.

## 8. Licensing of contributions

By contributing, you agree that guideline content is licensed under [CC BY 4.0](LICENSE), and code, demos and skills under [MIT](LICENSE-CODE), as described in the [README](README.md#license).

## 9. Changing the skills

Skills live in `skills/<name>/SKILL.md` ([Agent Skills format](https://agentskills.io/specification)). Keep the `name` field equal to the folder name. Keep `description` under 1024 characters and lead with what the skill does and when to use it. Skills must cite guideline files and their sources, and must not invent rules or links.
