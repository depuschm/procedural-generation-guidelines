---
status: proposed
date: YYYY-MM-DD
decision-makers: <names or roles>
---

# <Generator>: <the main choice, for example "caves from cellular automata with a connectivity check">

## What it makes

<The content, its layer of the Hendrikx pyramid, and where it appears in the game.>

* **When it runs:** <offline at build time | when a world is created | on demand, per chunk or level>, because <reason>. <What that costs: build time, generation time while playing, storage.>

## Guarantees

What must always be true of every result, and what may vary or fail.

* **Always:** <a testable statement, for example "every room the player must visit is reachable from the start">
* **Never:** <for example "a chunk border is visible">
* **May fail and be retried or dropped:** <optional content>

## Considered options

* <Option 1, with the guideline file that describes it>
* <Option 2>
* <Keep the current generator, if there is one>

## Decision

Chosen option: "<option>", because <why it meets the guarantees, the look and the budget better than the others>.

### Pipeline

| Stage | What it does | Kind | Reads | Writes |
| --- | --- | --- | --- | --- |
| 1 | <for example "elevation from fBm"> | <function of position | pass with neighbours | validation> | <seed, fields> | <field or grid> |

<Optionally a Mermaid diagram from the pipeline-diagram skill.>

### Seeds and versions

* **Seed:** <where it comes from, its size, whether players see and enter it>
* **Sub-seeds:** <how each chunk, level or system derives its own from stable keys>
* **Generator version:** <stored where, and what happens to old seeds after a change>

### Validation and retries

* **Checks:** <how each guarantee is checked>
* **Retries:** <the limit, and the fallback when it's reached>

### Budgets

* **Time:** <per chunk, level or world, on the target hardware>
* **Memory:** <peak>

### Variety

* **Metrics:** <two or three, for example "open area" and "path length from start to exit">
* **Target:** <what a good spread looks like, and what would count as oatmeal>

## Consequences

* Good, because <…>
* Bad, because <…>

## Confirmation

* <Determinism test: the same seed twice gives identical output>
* <Golden-seed snapshots in CI>
* <Guarantee tests over many seeds, for example reachability on 10,000 seeds>
* <Time budget test>
* <Expressive range report, refreshed after changes>

## More information

* Guidelines: <rule IDs with their source links, for example `TAX-1`, `SEED-8`>
* Examples: <games that solved the same problem, with their example pages>
