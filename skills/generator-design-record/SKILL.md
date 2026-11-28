---
name: generator-design-record
description: Write a generator design record, a short document that records how a procedural generator is designed and why, for a new generator or a major change to one, such as a world, terrain, dungeon, level, item or quest generator. Covers what it makes and must guarantee, online or offline, the technique and the options considered, the pipeline, seeds and versioning, validation and retries, cost budgets and how variety will be measured, each linked to the Procedural Generation Guidelines' rules. Use when the user asks to design, plan, document or decide on a generator, or when a review ends with a design decision worth recording.
argument-hint: "[generator name]"
---

# Generator design record

Record the design of one generator, or one significant change to it, per document. It works like an architecture decision record, with the questions that matter for generators added.

## 1. Find the existing convention

Look for existing design records or ADRs in `docs/decisions/`, `docs/adr/`, `docs/design/` or the directory named in an `.adr-dir` file.

- **If they exist**, follow their template, filename pattern, numbering and status values, and add the generator sections of [template.md](template.md) that they lack.
- **If none exist**, create `docs/decisions/` and use [template.md](template.md).

Number = highest existing number + 1, zero-padded to four digits. Filename: `NNNN-short-title-in-kebab-case.md`. The title names the generator and the main choice, for example "Generate cave levels with cellular automata and a connectivity check".

## 2. Read the guidelines it will cite

The guidelines root is `${CLAUDE_PLUGIN_ROOT}`, or two directories above this file. Read `general/taxonomy.md` and `general/randomness.md` always, then the technique and content-type files that apply (the table in the `generator-review` skill lists them), and the example pages of games that solved the same problem.

## 3. Collect the content

Fill in the template from the conversation and the code. **Ask the user for anything you can't find**, especially the guarantees and the budgets. Don't invent numbers, dates or decision-makers.

- **What it makes, and when**: the layer of the Hendrikx pyramid, and online or offline with what that costs (`TAX-3`).
- **Guarantees**: what must always hold, such as "the exit is reachable", and what may fail (`TAX-1`, `TAX-2`). Write them as testable statements.
- **Technique**: at least two real options, compared against the guarantees, the look and the cost, with the guideline files that describe each. Link a demo from `demos/` where one shows the technique.
- **Pipeline**: the stages in order, marking which are functions of position and which are passes that look at neighbours (`DENS-1`, `DENS-2`). The `pipeline-diagram` skill can draw it.
- **Seeds and versions**: where the seed comes from, how sub-seeds are derived, how the generator is versioned and what happens to old seeds (`SEED-1`, `SEED-3`, `SEED-8`, `SEED-10`).
- **Validation and retries**: how the guarantees are checked, the retry limit and the fallback (`TAX-4`, `DUNG-12`).
- **Budgets**: time per chunk, level or world, and memory.
- **Variety**: the metrics for expressive range, and what a good spread looks like (`TAX-6`, `TAX-7`).
- **Consequences**: both good and bad. A design with no downsides is incomplete.
- **Confirmation**: the tests that will hold the design in place, such as determinism, golden seeds, reachability over many seeds, and a time budget.

Set `status: proposed` unless the user says the design is already decided, and set `date` to today.

## 4. Finish

Show the path to the new file, the chosen technique, the guarantees, and the open questions the user still needs to answer.
