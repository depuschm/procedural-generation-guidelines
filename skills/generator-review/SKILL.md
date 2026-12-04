---
name: generator-review
description: Review the code or design of a procedural generator against the Procedural Generation Guidelines, such as a terrain, cave, dungeon, map, level, item, loot, plant, city, name, quest, texture, sound, music, puzzle or rules generator, or procedural animation, or any code that uses seeds, random numbers, noise, density functions, cellular automata, Wave Function Collapse, grammars or generate-and-test loops. Checks determinism and seeding, guarantees and validation, retry limits, chunking and seams, performance budgets and expressive range, and produces a findings report where every finding cites a rule ID and its source. Use when asked to review, audit or improve a generator, to find why seeds don't reproduce worlds, or before shipping generated content.
argument-hint: "[path | PR/branch | design doc]"
---

# Generator review

Review the target against this repository's guidelines. Every finding has to trace back to a written rule and its source.

## Locate the guidelines

The guidelines root is `${CLAUDE_PLUGIN_ROOT}`. If that placeholder wasn't replaced with a path, the root is two directories above this `SKILL.md` file. You need:

- `<root>/RULES.md`: every rule with its ID, score, level and main source
- `<root>/general/README.md` and `<root>/specific/README.md`: the guideline files
- `<root>/examples/README.md`: how real games solve the same problems, for comparison

## 1. Scope

Work out what to review from the request (`$ARGUMENTS` if given): a whole project or folder (find the generator code first), a pull request or branch (`git diff <base>...HEAD`), or a design document (review the proposal, and ask for what's missing). If the scope is unclear in a large repository, ask once; otherwise state your assumption and continue.

## 2. Find the generator and classify it

Search for the code that generates content: names such as `generate`, `worldgen`, `mapgen`, `level`, `dungeon`, `terrain`, `chunk`, `seed`, `noise`, `procedural`, and calls to random and noise libraries. Then classify it with [general/taxonomy.md](../../general/taxonomy.md): what it makes (the layer of the Hendrikx pyramid), when it runs (online or offline), and how (constructive, generate-and-test, implicit function or passes).

Load the guideline files that match:

| You find | Read |
| --- | --- |
| Any generator | `general/taxonomy.md` and `general/randomness.md` (always) |
| Random number calls, seeds, hashing, saved or shared worlds | `general/randomness.md` |
| Perlin, simplex, value or cellular noise; fBm and octaves; FastNoiseLite, libnoise, ANL | `general/noise.md` |
| A function of position (density, solid or air), node or module graphs, chunked or infinite worlds | `general/density-functions.md` |
| Grid rules that update cells from their neighbours | `general/cellular-automata.md` |
| Placing objects or points, Voronoi cells, Delaunay triangles, Lloyd relaxation | `general/sampling.md` |
| Wave Function Collapse, tilesets with adjacency rules, constraint solvers, answer set programming | `general/constraint-solving.md` |
| L-systems, shape or graph grammars, text grammars such as Tracery, Markov chains | `general/grammars.md` |
| Random walks, drunkard's walks, digger agents, maze algorithms | `general/agents.md` |
| Evolutionary or other search over candidates, fitness or evaluation functions, MAP-Elites | `general/search-based.md` |
| Erosion, rainfall, climate, plant growth or history simulated over many steps; falling-sand simulations | `general/simulation.md` and `general/cellular-automata.md` |
| Models trained on existing content: Markov chains learned from data, neural networks, language models | `general/machine-learning.md` |
| Heightmaps, voxel or side-view terrain, biomes, erosion | `specific/terrain/` |
| Caves, tunnels, carvers | `specific/caves/` |
| Rooms, corridors, dungeon floors, level layouts, hand-made room templates | `specific/dungeons/` |
| Loot, drop tables, affixes, rarity, item levels, weapons built from parts | `specific/items/` |
| Trees and plants, foliage scattering, forests | `specific/vegetation/` |
| Roads, city blocks and lots, buildings, towns and villages | `specific/cities/` |
| Generated characters and NPCs: names, traits and personalities, relationships, memories and grudges, routines | `specific/characters/` |
| Behaviour that is evolved, trained or learned: neuroevolution, dynamic scripting, opponents trained by reinforcement learning, drivers learned from players | `specific/behaviour/` |
| Quests, missions, generated stories and histories, directors and drama managers | `specific/quests/` |
| Inverse kinematics, foot placement, ragdolls, animation of generated bodies | `specific/animation/` |
| Noise textures, texture synthesis, tiling, material graphs, generated sprites | `specific/textures/` |
| 3D models from modelling operators, marching cubes and other isosurfaces, voxel meshing, parts joined at slots, creature bodies, levels of detail | `specific/meshes/` |
| Barks and dialogue chosen by rules, text from grammars and templates, generated descriptions and in-world writing, language models writing lines | `specific/dialogue-and-text/` |
| Sound effects from parameters, generative or adaptive music | `specific/sound-and-music/` |
| Puzzle generators, solvers, difficulty estimates | `specific/puzzles/` |
| Generated rules, game description languages, whole generated games | `specific/game-design/` |

Rules and sources are sorted by score (1–10, see `<root>/RANKING.md`): check the highest-scored rules first.

## 3. Gather evidence

Map before you judge, and record file paths and line numbers:

- **Randomness**: every random call in generation code. Flag the platform's global or unseeded generators (`Math.random`, `UnityEngine.Random` without its own state, `rand()`, `random.random()` on the module, `std::random_device` as a source), and standard-library distributions whose output isn't specified across platforms (`SEED-1`, `SEED-2`, `SEED-7`).
- **Seeds**: where the world seed comes from, how sub-seeds for chunks, levels or systems are derived (from stable keys or from the order of generation, `SEED-3`), whether the generator has a version stored with the seed (`SEED-8`), and whether the seed is shown and can be entered (`SEED-12`).
- **Determinism tests**: a test that runs the same seed twice, or golden-seed snapshots in CI ("How to check" in `general/randomness.md`).
- **Guarantees**: what the generator must always deliver, such as a reachable exit, and how that is ensured, by construction or by validation (`TAX-1`, `TAX-2`, `DUNG-1`, `CAVE-6`).
- **Retry loops**: every generate-and-test or retry loop, and whether it has a limit and a fallback (`TAX-4`, `DUNG-12`).
- **Chunks and seams**: whether fields are sampled in world coordinates (`TERR-7`, `NOISE-5`) and how far neighbour passes read (`DENS-3`).
- **Cost**: the noise evaluations per sample, octaves, caching of shared sub-graphs, and timing (`DENS-4`, `DENS-7`, `NOISE-7`).
- **Variety**: whether anyone measured the expressive range or looks at many samples at once (`TAX-6`, `TAX-7`). The `expressive-range` skill can do this.

## 4. Evaluate

- Report only findings that map to a rule in the loaded files. Cite the rule by ID, with its score and title as written, and copy its source link exactly from the guideline file. Never invent a rule or a URL.
- Keep evidence (what the code does) separate from judgement (why it matters).
- Where an example page shows how a real game handled the same problem, name it: "Minecraft versions its generator and blends old chunks (see `examples/minecraft/history.md`)". Keep the evidence label the page gives.
- Note what is done well, briefly.
- Put observations that no guideline covers in a separate section, marked as opinion.

Severity starts from the rule's score, adjusted for the actual impact: **High** (usually 9–10) for broken seeds or saves, content that can't be completed, or generation that can hang; **Medium** (usually 6–8) for seams, cost and missing tests; **Low** (usually 1–5) for hygiene.

## 5. Report

```markdown
## Generator review: <scope>

**Generator:** <what it makes, when it runs, how> · **Guidelines applied:** <files>

### Summary
<2–4 sentences: overall shape, top risks, strengths>

### Findings
| # | Severity | Finding | Evidence | Guideline | Source |
| --- | --- | --- | --- | --- | --- |
| 1 | High | <what is wrong and why it matters> | `src/world/Chunk.cs:88` | `SEED-3` (9): "Derive sub-seeds from the world seed and stable keys, not from the order of generation." | <source link copied from the guideline file> |

### Recommendations
1. <Concrete next step, linked to finding numbers. For a design choice with real trade-offs, suggest a generator design record (the `generator-design-record` skill).>
2. <Where a guideline's "How to check" section names a test that would catch a violated rule, recommend adding it.>

### Not covered by the guidelines
- <Observation (opinion, no source)> → candidate for a new guideline
```

Don't change code during a review unless the user asks.
