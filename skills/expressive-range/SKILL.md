---
name: expressive-range
description: Measure the expressive range of a procedural generator, the method of Smith and Whitehead, which generates many samples over many seeds, scores each on two or three metrics and plots them as 2D histograms to show what the generator makes, how often, and what it never makes. Compares before and after a change, finds biases, holes and "oatmeal" sameness, and writes a reproducible script and a short report. Use when the user asks how varied a generator's output is, whether a change made it better or worse, or to evaluate or tune a level, map, dungeon, terrain or item generator.
argument-hint: "[generator path or command] [metrics]"
---

# Expressive range

Find out what a generator actually makes, following `TAX-7` and the method of Smith and Whitehead, "Analyzing the Expressive Range of a Level Generator" (2010), which `general/taxonomy.md` adopts with its source link.

## 1. Find a way to run the generator

Locate the entry point that turns a seed (and parameters) into one result, and a way to call it in a loop without a game window: a test harness, a command-line tool, a headless mode, or a small script that imports the generator. If none exists, write the smallest harness that does, in the project's language, and keep it next to the generator's tests. The generator must be deterministic for this to mean anything (`SEED-1`); if the same seed gives different results, stop and report that first.

## 2. Choose the metrics

Pick two or three metrics that capture what players notice, together with the user. Each must be a number computed from one result. Good metrics are independent of each other and describe the design, not the implementation:

| Content | Example metrics |
| --- | --- |
| Platformer levels | Linearity and leniency (Smith and Whitehead) |
| Dungeons and levels | Number of rooms, length of the path from start to goal, branching factor, share of dead ends, loops |
| Caves and maps | Open area, number of regions before cleanup, size of the largest region, mean distance to the nearest wall |
| Terrain | Height range, share of water, roughness, number of distinct biomes |
| Items, names, text | Value or rarity spread, length, how many results are exact duplicates |

Write down what each metric means and how it's computed, so that later runs compare like with like.

## 3. Generate and score

- Generate a large batch with fixed, recorded seeds: the paper used 10,000 levels; use at least 1,000 when generation is slow.
- Score every result, and save the raw table (seed, metrics) as CSV.
- Time the batch, so that cost changes show up too.

## 4. Plot and read

- Plot a 2D histogram (heat map) for each pair of metrics, with the same axes and bins in every run. Matplotlib's `hist2d` works; for the web, a canvas heat map does.
- Read it like the paper does: where results cluster, which corners are empty (things the generator can't make), and whether the spread matches what the design wants.
- Look at actual results from the clusters and the corners, not only at numbers: show a grid of thumbnails for a few seeds from each, which also shows whether results that differ in numbers look different to people (`TAX-6`).

## 5. Compare and report

When evaluating a change, run the same seeds and metrics before and after, and show the two heat maps side by side.

```markdown
## Expressive range: <generator>, <version or commit>

**Samples:** <N> seeds (<range>), <time> · **Metrics:** <metric A>, <metric B>, <metric C>

### What it makes
<2–4 sentences: the clusters, their sizes, and what typical results look like>

### What it never makes
<the empty regions, and whether the design wants them>

### Compared with <previous version>
<what moved, with the side-by-side plots>

### Recommendations
<parameter or design changes, each linked to a rule ID where one applies, for example `TAX-6`>
```

Commit the harness, the metric definitions and the seed list, so that the analysis can be repeated after every change, as `TAX-7` asks.
