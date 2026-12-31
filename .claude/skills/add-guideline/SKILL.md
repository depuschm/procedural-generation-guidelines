---
name: add-guideline
description: Add or update a guideline, example or demo embed in this Procedural Generation Guidelines repository, the reference-first way. Finds and adopts existing authoritative sources before writing new rules, verifies every link, keeps the file format, updates the indexes, and runs the checks. Use when asked to add a technique, content type, rule, source, tutorial, or an example of how a game generates its content (for example "add L-systems", "add a page about Spelunky" or "add a rule about chunk seams").
argument-hint: "[technique, content type or game]"
---

# Add a guideline

Follow [CONTRIBUTING.md](../../../CONTRIBUTING.md). This skill turns it into steps.

## 1. Place it

- A technique or foundation that applies to any generator → a file in `general/`. Extend an existing file before creating a new one.
- A kind of content (terrain, dungeons, items, quests, …) → `specific/<content-type>/`. For a new one, copy `specific/_template/README.md`.
- How a real game or tool generates its content → `examples/<game>/`, from `examples/_template/README.md`. Example pages describe and have **no key rules**: put a lesson's rule in `general/` or `specific/` and name it in the example's "Lessons" table.

## 2. Find existing sources first

Search for authoritative sources, in this order: primary sources (the inventor's paper or article, the reference implementation, the developers' own talks and posts), official documentation of tools and games, recognised explainers and textbooks, then community wikis, analyses and open-source implementations.

- **If a source covers the topic well**, add it under **Adopted references** with a one-line description. Don't restate it.
- **Write a key rule only if** no single source covers the point, sources disagree, or a choice has to be made. Every rule still needs a supporting link.
- **For examples**, give every claim its evidence (Developer, Official data, Wiki, Analysis or Observed, see [RANKING.md](../../../RANKING.md#evidence-for-how-a-game-works)) and the game version it applies to. Prefer the developers' own words. A wiki or an analysis can carry the detail, but say that's what it is.

## 3. Verify every link

For each URL you add:

1. Fetch it and confirm it loads (HTTP 200 after redirects). Watch for soft 404s: the site redirects to its home page or to a "deprecated" or "no longer available" page, or shows a "not found" page with status 200. Compare the final URL with the one you requested.
2. Confirm the page actually supports the statement you attach to it. Quote it to yourself before writing the entry.
3. If the URL permanently redirects, use the final, canonical URL.
4. Link to the most specific page, not a site's home page.
5. If the site refuses scripts (HTTP 403 or a bot check), make sure that the page exists as [CONTRIBUTING.md](../../../CONTRIBUTING.md#sites-that-block-automated-link-checks) describes, and add it to `exclude` in `lychee.toml` in the same commit, with the date and the reason: the whole site only if it refuses scripts on every page, otherwise just that address. Without the entry, the link check on `main` fails. Never exclude a page that is gone (HTTP 404); look for its new address.

Never add a URL from memory without fetching it. Old game-development pages move often: if a primary source is only on an archive, link the archived copy and say so.

## 4. Write it in the house format

```markdown
- `8` **Short imperative rule.** One sentence of explanation. ([Source title](https://…))
```

Every list item and table row in `general/`, `specific/` and `examples/` needs at least one link. Keep rules to one or two sentences.

## 5. Score it

Score every new source and rule from 1 to 10 using the criteria tables in [RANKING.md](../../../RANKING.md). Don't guess: name the criteria behind each score in your summary.

- **Rules**: write the score at the start of the rule, for example `` `8` **Rule.** ``. Don't write an ID: `fix` assigns the next free one for the file's prefix (`<!-- rule-prefix: … -->` on line 1).
- **Sources**: run `python3 scripts/rank.py fix`. It adds new links to `sources.csv` with an empty score and today's `verified` date. Fill in the `score` column (and tidy the `title` if the link text was generic), then run `fix` again. It copies the scores into the entries, sorts the lists and regenerates SOURCES.md, RULES.md and the checklists.
- **Checks**: if a test or tool can check the rule automatically, add it under "How to check" with the rule IDs it checks, and link its documentation.

## 6. Demos

If a demo in `demos/` illustrates the text, embed it right after the paragraph it illustrates, at the right steps (CONTRIBUTING.md, section 5). Check the step numbers against the demo's own step list. A page in `general/` or `specific/` embeds at most nine demos: link the others, or replace a weaker one. If a demo would help but none exists, say so in your summary: demos are built separately, following the contract in `demos/README.md`.

## 7. Update the indexes (new files, content types or examples)

- `README.md`: the tables of content types and examples.
- `general/README.md`, `specific/README.md` or `examples/README.md`.
- The "Used in" tables of the techniques an example uses, and `NAV_ICONS` in `scripts/site_extras.py` for a new folder's sidebar icon.

## 8. Check

```bash
python3 scripts/check_citations.py
python3 scripts/rank.py check
lychee --config tooling/lychee.toml --config lychee.toml './**/*.md'   # if lychee is installed
python3 scripts/build_site.py             # if zensical is installed: strict build
```

Fix any failures. Then summarise what you added and list every new source URL.
