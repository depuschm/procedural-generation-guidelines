<!-- rule-prefix: CONS -->
# Constraint solving

Scope: generators that describe what valid output looks like and let a solver find it: Wave Function Collapse (WFC) and model synthesis, Wang tiles and herringbone Wang tiles, and answer set programming. It covers contradictions and the ways to recover from them: restarting, backtracking and modifying in blocks. Generate-and-test loops are covered in the [taxonomy](taxonomy.md), seeds in [randomness](randomness.md), and grammars, the other way to encode structure in rules, in [grammars](grammars.md).

> Entries are sorted by score from 1 to 10 ([criteria](../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

## Adopted references

- `9` [WaveFunctionCollapse](https://github.com/mxgmn/WaveFunctionCollapse) (Maxim Gumin, 2016): the reference implementation and its README. It covers the overlapping and simple tiled models, the observe-and-propagate loop, the lowest-entropy heuristic, contradictions, constrained synthesis, the tile symmetry system and the work it builds on, and lists ports and games. **Start here.**
- `9` [Model Synthesis](https://paulmerrell.org/wp-content/uploads/2021/06/thesis.pdf) (Paul Merrell, PhD thesis, 2009) and its [project page](https://paulmerrell.org/model-synthesis/): the earlier algorithm that WFC reimplements. It learns adjacency constraints from an example model, generates large 2D and 3D models by propagating each removed label to neighbouring cells (an arc consistency algorithm, as his [comparison with WFC](https://paulmerrell.org/wp-content/uploads/2021/07/comparison.pdf) calls it), proves that the general problem is NP-hard, and modifies the model in parts to avoid failures.
- `8` [Comparing Model Synthesis and Wave Function Collapse](https://paulmerrell.org/wp-content/uploads/2021/07/comparison.pdf) (Paul Merrell, 2021): the two differences between the algorithms, scan order against lowest entropy and modifying in blocks, and experiments in which WFC fails on large outputs that model synthesis generates in seconds.
- `8` [WaveFunctionCollapse is Constraint Solving in the Wild](https://dl.acm.org/doi/pdf/10.1145/3102071.3110566) (Isaac Karth and Adam Smith, FDG 2017): WFC in the terms of constraint solving, its history, and experiments with an answer set programming version. They find that propagation, not the entropy heuristic, makes WFC work, and that global constraints need backtracking.
- `8` [Answer Set Programming for Procedural Content Generation: A Design Space Approach](https://adamsmith.as/papers/tciaig-asp4pcg.pdf) (Adam Smith and Michael Mateas, IEEE Transactions on Computational Intelligence and AI in Games, 2011): generators written as logic programs that describe the design space, with choice rules for what may be true and integrity constraints for what must not be, solved by a general answer set solver. It argues that carving flaws out of a design space is easier than guessing a procedure that avoids them.
- `8` [ASP with applications to mazes and levels](https://www.pcgbook.com/chapter08.pdf) (Mark Nelson and Adam Smith, *Procedural Content Generation in Games*, chapter 8, 2016): a step-by-step introduction to answer set programming, generating mazes and dungeon levels with the clingo solver.
- `8` [Herringbone Tiles](https://nothings.org/gamedev/herringbone/herringbone_tiles.html) (Sean Barrett, 2011): Wang tiles filled in scan order, the "complete stochastic set" of tiles that can never get stuck, large tiles placed first, and herringbone tiles, which hide the grid and give dungeon maps complex connectivity without any search. The [collection page](https://nothings.org/gamedev/herringbone/) links the follow-up, tile sets and code.
- `7` [Wave Function Collapse Explained](https://www.boristhebrave.com/2020/04/13/wave-function-collapse-explained/) (Boris the Brave, 2020): constraint programming from first principles, with Sudoku as the example: variables, domains, propagation, guessing and backtracking, then WFC as a solver that guesses at random, the least-entropy choice, support counts for fast propagation, and the overlapping model.
- `7` [Constraint-Based Tile Generators](https://www.boristhebrave.com/2021/10/31/constraint-based-tile-generators/) (Boris the Brave, 2021): the design space of WFC-like generators, part by part: the model (adjacency or overlapping), how constraints are inferred (from samples, labels or tile contents), the solver, the cell and tile heuristics, how contradictions are handled, and the grid.
- `7` [Model Synthesis and Modifying in Blocks](https://www.boristhebrave.com/2021/10/26/model-synthesis-and-modifying-in-blocks/) (Boris the Brave, 2021): model synthesis compared with WFC, and the three ways to deal with contradictions, with animations: restarting, backtracking and modifying in overlapping blocks from a known-good starting state.
- `7` [Wave Function Collapse tips and tricks](https://www.boristhebrave.com/2020/02/08/wave-function-collapse-tips-and-tricks/) (Boris the Brave, 2020): designing tilesets (marching cubes corners, room tiles, foundations, big tiles), fixed tiles, the path constraint for connectivity, and varying the tileset by level and by region, with Bad North and Caves of Qud as examples.

## How it works

A constraint-based generator states what valid output looks like instead of how to build it. Each cell of a grid is a variable, the tiles it may still hold are its domain, and rules about which tiles may sit next to each other are the constraints. The solver repeats three steps: it picks an undecided cell, chooses one of the tiles still possible there, and propagates the choice by removing tiles from other cells that no longer fit, a step called arc consistency. Making the choices at random is what turns a solver into a generator ([Boris the Brave, Model Synthesis and Modifying in Blocks](https://www.boristhebrave.com/2021/10/26/model-synthesis-and-modifying-in-blocks/)).

<div class="demo" data-demo="wave-function-collapse" data-step="5" data-steps="1-6" markdown>

[Interactive demo: Wave Function Collapse, steps 1 to 6](../demos/wave-function-collapse.html#step=5&steps=1-6)

</div>

Paul Merrell's model synthesis (2007) did this mainly for 3D models, with adjacencies learned from an example model and cells filled in scan order ([Merrell, Model Synthesis](https://paulmerrell.org/model-synthesis/), [Merrell, Comparing Model Synthesis and WFC](https://paulmerrell.org/wp-content/uploads/2021/07/comparison.pdf)). Maxim Gumin's WFC (2016) focused on 2D images and pixel art, and added two ideas. The overlapping model requires every N×N window of the output to appear somewhere in a sample image. The lowest-entropy heuristic picks next the cell with the fewest likely options. WFC's simple tiled model keeps only the adjacency rules, given as a list of tiles and the pairs of tiles that may touch ([Gumin, WaveFunctionCollapse](https://github.com/mxgmn/WaveFunctionCollapse)).

The order matters most on large outputs. For small ones it has little effect, but for some large textures picking the lowest-entropy cell greatly increases the failure rate, which Merrell gives as the main reason WFC failed far more often than model synthesis in his tests ([Merrell, Comparing Model Synthesis and WFC](https://paulmerrell.org/wp-content/uploads/2021/07/comparison.pdf)). The demo runs both orders on one tile set with the same seed.

<div class="demo" data-demo="model-synthesis" data-step="5" data-steps="2-5" markdown>

[Interactive demo: model synthesis and Wave Function Collapse, steps 2 to 5](../demos/model-synthesis.html#step=5&steps=2-5)

</div>

When propagation leaves a cell with no possible tile, the solver has reached a contradiction. Deciding whether a sample allows any output at all is NP-hard, so no fast method avoids contradictions in every case, although with a reasonable tileset they are rare. The reference WFC gives up and starts again, general constraint solvers backtrack to an earlier choice, and model synthesis solves a large area as many small, overlapping blocks ([Gumin, WaveFunctionCollapse](https://github.com/mxgmn/WaveFunctionCollapse), [Program.cs](https://github.com/mxgmn/WaveFunctionCollapse/blob/master/Program.cs), [Boris the Brave, Model Synthesis and Modifying in Blocks](https://www.boristhebrave.com/2021/10/26/model-synthesis-and-modifying-in-blocks/)).

<div class="demo" data-demo="wave-function-collapse" data-step="7" data-steps="7-8" markdown>

[Interactive demo: contradictions and weights, steps 7 and 8](../demos/wave-function-collapse.html#step=7&steps=7-8)

</div>

Modifying in blocks starts from an output known to be valid, such as grass everywhere, and refills one overlapping block at a time, so a contradiction costs only that block, and a block that keeps failing can fall back to what was there ([Boris the Brave, Model Synthesis and Modifying in Blocks](https://www.boristhebrave.com/2021/10/26/model-synthesis-and-modifying-in-blocks/)).

<div class="demo" data-demo="model-synthesis" data-step="6" data-steps="6-7" markdown>

[Interactive demo: modifying in blocks, steps 6 and 7](../demos/model-synthesis.html#step=6&steps=6-7)

</div>

Wang tiles are the simplest case: square tiles with labelled edges, placed left to right and top to bottom, so that each new tile has to match only the two tiles already beside it. With at least one tile for every combination of labels on those two edges, this never gets stuck. Sean Barrett's herringbone Wang tiles use 2:1 rectangles laid in a herringbone pattern instead, which hides the grid ([Barrett, Herringbone Tiles](https://nothings.org/gamedev/herringbone/herringbone_tiles.html)). Answer set programming is the most general case: the whole generator is a logic program, and a general solver such as clingo finds outputs that satisfy it ([Smith and Mateas, 2011](https://adamsmith.as/papers/tciaig-asp4pcg.pdf)).

<div class="demo" data-demo="herringbone-wang-tiles" data-step="3" data-steps="1-5" markdown>

[Interactive demo: herringbone Wang tiles, steps 1 to 5](../demos/herringbone-wang-tiles.html#step=3&steps=1-5)

</div>

The PCG book's chapter on answer set programming builds a small dungeon this way, one rule at a time: a choice rule opens the design space, integrity constraints cut it down, and style constraints shape what is left ([Nelson and Smith, chapter 8](https://www.pcgbook.com/chapter08.pdf)).

<div class="demo" data-demo="asp-dungeon" data-step="2" data-steps="1-7" markdown>

[Interactive demo: a dungeon from an answer set program, steps 1 to 7](../demos/asp-dungeon.html#step=2&steps=1-7)

</div>

The same program can also generate a way to play the level together with the level, and then require something of every way to play it, such as a minimum of walking in each phase of play, so that no way through is a straight run from start to finish ([Nelson and Smith, chapter 8](https://www.pcgbook.com/chapter08.pdf)).

<div class="demo" data-demo="asp-dungeon" data-step="9" data-steps="8-10" markdown>

[Interactive demo: a dungeon from an answer set program, steps 8 to 10](../demos/asp-dungeon.html#step=9&steps=8-10)

</div>

The variables need not be cells of a grid. Watch Dogs: Legion fills in a person's profile as fields that limit each other, such as job, income, age and clothes: it fixes first the field that matters most at that moment, then spreads the choice to the other fields with a flood fill over sets of allowed values ([4Gamer, Census talk, 2021](https://www.4gamer.net/games/464/G046433/20210726074/)). The demo shows the idea with six fields of its own.

<div class="demo" data-demo="legion-census" data-step="3" data-steps="2-5" markdown>

[Interactive demo: a person filled in on demand, steps 2 to 5](../demos/legion-census.html#step=3&steps=2-5)

</div>

Constraints can also say only where things may go. A 0 A.D. map script makes each area with a placer, fills it with a painter, and keeps it only where its constraints allow, such as 20 tiles from every base, trying again a set number of times ([0 A.D. Release 28, library.js](https://gitea.wildfiregames.com/0ad/0ad/src/tag/v0.28.0/binaries/data/mods/public/maps/random/rmgen/library.js)):

<div class="demo" data-demo="0ad-maps" data-step="7" data-steps="5-8" markdown>

[Interactive demo: a map from placers, painters and constraints, as in 0 A.D., steps 5 to 8](../demos/0ad-maps.html#step=7&steps=5-8)

</div>

## Techniques

| Technique | What it does | Good for | Source |
| --- | --- | --- | --- |
| Simple tiled model | Fills a grid so that every pair of neighbouring tiles is in a list of allowed adjacencies | Tile maps and 3D scenes from a hand-made tileset | [Gumin, WaveFunctionCollapse](https://github.com/mxgmn/WaveFunctionCollapse) |
| Overlapping model | Requires every N×N window of the output to appear in a sample image; a larger N copies the sample more closely | Pixel art, textures and levels learned from one example image | [Gumin, WaveFunctionCollapse](https://github.com/mxgmn/WaveFunctionCollapse) |
| Model synthesis | Learns adjacencies from an example model, fills cells in scan order, and modifies large models in overlapping parts | Large 2D and 3D models, such as cities and buildings | [Merrell, Model Synthesis](https://paulmerrell.org/wp-content/uploads/2021/06/thesis.pdf), [Merrell, Comparing Model Synthesis and WFC](https://paulmerrell.org/wp-content/uploads/2021/07/comparison.pdf) |
| Restarting | Throws the output away on a contradiction and starts again | Small outputs with local constraints, where contradictions are rare | [Heaton, The Wavefunction Collapse Algorithm explained very clearly](https://robertheaton.com/2018/12/17/wavefunction-collapse-algorithm/) |
| Backtracking | Saves the state before each choice, and on a contradiction undoes the latest choice and rules it out | Small, tightly constrained outputs, and outputs with global constraints | [Boris the Brave, Wave Function Collapse Explained](https://www.boristhebrave.com/2020/04/13/wave-function-collapse-explained/), [DeBroglie, Features](https://boristhebrave.github.io/DeBroglie/articles/features.html) |
| Modifying in blocks | Solves a large area as overlapping blocks, each starting from known-good borders, and restarts only the block that fails | Large outputs, and deterministic infinite generation | [Boris the Brave, Model Synthesis and Modifying in Blocks](https://www.boristhebrave.com/2021/10/26/model-synthesis-and-modifying-in-blocks/), [Boris the Brave, Infinite Modifying in Blocks](https://www.boristhebrave.com/2021/11/08/infinite-modifying-in-blocks/) |
| Fixed tiles (constrained synthesis) | Sets some cells before solving, and lets the solver fill in around them | Entrances and exits, hand-made set pieces, and output of other generators | [Gumin, WaveFunctionCollapse](https://github.com/mxgmn/WaveFunctionCollapse), [Boris the Brave, WFC tips and tricks](https://www.boristhebrave.com/2020/02/08/wave-function-collapse-tips-and-tricks/) |
| Path constraint | Adds a global requirement that the marked tiles form one connected region | Connected rooms, and roads and rivers between fixed points | [Boris the Brave, WFC tips and tricks](https://www.boristhebrave.com/2020/02/08/wave-function-collapse-tips-and-tricks/) |
| Wang tiles | Places square tiles with labelled edges in scan order, each matching the tiles already placed | Fast tilings that can't fail when the tile set is complete | [Barrett, Herringbone Tiles](https://nothings.org/gamedev/herringbone/herringbone_tiles.html) |
| Herringbone Wang tiles | Lays 2:1 and 1:2 rectangles in a herringbone pattern, with six kinds of edge matchups | Dungeon maps that look less like a grid, generated in any order | [Barrett, Herringbone Wang Tiles](https://nothings.org/gamedev/herringbone/), [Barrett, Herringbone Tiles](https://nothings.org/gamedev/herringbone/herringbone_tiles.html) |
| Answer set programming (ASP) | Describes the design space with choice rules and integrity constraints, and lets a general solver find answer sets | Mazes, levels, puzzles and rule sets with many or global constraints | [Smith and Mateas, 2011](https://adamsmith.as/papers/tciaig-asp4pcg.pdf), [PCG book, chapter 8](https://www.pcgbook.com/chapter08.pdf) |

## Key rules

### Tilesets and constraints

- `7` `CONS-1` **Find out how your tileset fails before you tune the solver.** A set with a tile for every combination of edge labels can be filled in scan order without ever failing, even around pre-placed tiles, while tiles that force long, thin features to continue, such as walls, pipes or a tunnel with no end piece, fail often; let such features end or branch, or plan them with another method. ([Barrett, Herringbone Tiles](https://nothings.org/gamedev/herringbone/herringbone_tiles.html), [Gumin, WaveFunctionCollapse](https://github.com/mxgmn/WaveFunctionCollapse), [Thompson, How Townscaper Works](https://www.gamedeveloper.com/game-platforms/how-townscaper-works-a-story-four-games-in-the-making), [Kleineberg, Infinite city with WFC](https://marian42.de/article/wfc/), [Boris the Brave, Infinite Modifying in Blocks](https://www.boristhebrave.com/2021/11/08/infinite-modifying-in-blocks/))
- `7` `CONS-2` **Get large-scale structure and variety from outside the tile rules.** WFC constrains only nearby tiles, so large outputs look samey and unplanned; lay out the coarse structure with another method first, fix it as constraints, and switch the allowed tiles per level or per region. ([Boris the Brave, Wave Function Collapse Explained](https://www.boristhebrave.com/2020/04/13/wave-function-collapse-explained/), [Boris the Brave, WFC tips and tricks](https://www.boristhebrave.com/2020/02/08/wave-function-collapse-tips-and-tricks/), [Bucklew, Tile-Based Map Generation using WFC in Caves of Qud](https://www.gdcvault.com/play/1026263/Math-for-Game-Developers-Tile))
- `7` `CONS-3` **Build the connections that play needs into the solve, or add them in a later pass.** Local adjacency rules don't make a level connected: use a global path constraint, a tile heuristic that keeps the decided area navigable, or a pass that adds doors after the solve, and then check the result as [`DUNG-1`](../specific/dungeons/README.md#DUNG-1) and [`CAVE-6`](../specific/caves/README.md#CAVE-6) ask. ([Boris the Brave, WFC tips and tricks](https://www.boristhebrave.com/2020/02/08/wave-function-collapse-tips-and-tricks/), [Gumin, WaveFunctionCollapse](https://github.com/mxgmn/WaveFunctionCollapse), [Thompson, How Townscaper Works](https://www.gamedeveloper.com/game-platforms/how-townscaper-works-a-story-four-games-in-the-making), [Bucklew, Caves of Qud](https://www.gdcvault.com/play/1026263/Math-for-Game-Developers-Tile), [Karth and Smith, 2017](https://dl.acm.org/doi/pdf/10.1145/3102071.3110566))
- `6` `CONS-4` **Put hard requirements in constraints and preferences in the tile choice.** The solver always satisfies constraints, so keep them for what the content must have, and steer what would be nice to have, such as tile frequencies or easy navigation, with the weights or the heuristic that picks a tile. ([Boris the Brave, Constraint-Based Tile Generators](https://www.boristhebrave.com/2021/10/31/constraint-based-tile-generators/), [Thompson, How Townscaper Works](https://www.gamedeveloper.com/game-platforms/how-townscaper-works-a-story-four-games-in-the-making), [Smith and Mateas, 2011](https://adamsmith.as/papers/tciaig-asp4pcg.pdf))
- `6` `CONS-5` **Place fixed and oversized pieces first, then let the solver fill in around them.** Fixed tiles, such as entrances, exits and hand-made set pieces, join the output seamlessly when they are set before solving, while a large tile placed in the middle of a scan-order fill can clash with the edges already placed next to it. ([Gumin, WaveFunctionCollapse](https://github.com/mxgmn/WaveFunctionCollapse), [Boris the Brave, WFC tips and tricks](https://www.boristhebrave.com/2020/02/08/wave-function-collapse-tips-and-tricks/), [Barrett, Herringbone Tiles](https://nothings.org/gamedev/herringbone/herringbone_tiles.html))

### Solving

- `8` `CONS-6` **Choose how to handle contradictions by output size and constraints.** Restart small outputs with local constraints, backtrack when you add global constraints (it is slow and uses much memory, so keep the output small), and modify large outputs in overlapping blocks that start from known-good borders; cap each as [`TAX-4`](taxonomy.md#TAX-4) and [`DUNG-14`](../specific/dungeons/README.md#DUNG-14) ask. ([Boris the Brave, Model Synthesis and Modifying in Blocks](https://www.boristhebrave.com/2021/10/26/model-synthesis-and-modifying-in-blocks/), [Karth and Smith, 2017](https://dl.acm.org/doi/pdf/10.1145/3102071.3110566), [DeBroglie, Features](https://boristhebrave.github.io/DeBroglie/articles/features.html), [Merrell, Comparing Model Synthesis and WFC](https://paulmerrell.org/wp-content/uploads/2021/07/comparison.pdf))
- `6` `CONS-7` **Decide next a cell beside the area already decided, by lowest entropy or by a scan, never a random cell.** Picking cells at random is pathological and leads to many conflicts, lowest entropy avoids the directional bias of a scan, and on some large outputs a scan fails far less often, so measure both. ([Karth and Smith, 2017](https://dl.acm.org/doi/pdf/10.1145/3102071.3110566), [Gumin, WaveFunctionCollapse](https://github.com/mxgmn/WaveFunctionCollapse), [Merrell, Comparing Model Synthesis and WFC](https://paulmerrell.org/wp-content/uploads/2021/07/comparison.pdf), [Boris the Brave, Constraint-Based Tile Generators](https://www.boristhebrave.com/2021/10/31/constraint-based-tile-generators/))
- `6` `CONS-13` **Place first the things that have the fewest places they can go.** Something with few candidate places, placed late, often finds them taken, while something with many can still go elsewhere; Wave Function Collapse decides cells in the same order, the cell with the fewest tiles left first. Unciv places its natural wonders in order of their number of candidate tiles, gives regions first to the civilizations whose start biases allow the fewest, and places the city-states with the most start biases first, which a comment says is "so they do not lose scarce matching tiles". ([Unciv 5.0.4, NaturalWonderGenerator.kt](https://github.com/yairm210/Unciv/blob/5.0.4/core/src/com/unciv/logic/map/mapgenerator/NaturalWonderGenerator.kt), [MapRegions.kt](https://github.com/yairm210/Unciv/blob/5.0.4/core/src/com/unciv/logic/map/mapgenerator/mapregions/MapRegions.kt), [MinorCivPlacer.kt](https://github.com/yairm210/Unciv/blob/5.0.4/core/src/com/unciv/logic/map/mapgenerator/mapregions/MinorCivPlacer.kt), [Gumin, WaveFunctionCollapse](https://github.com/mxgmn/WaveFunctionCollapse), [Boris the Brave, Constraint-Based Tile Generators](https://www.boristhebrave.com/2021/10/31/constraint-based-tile-generators/))
- `5` `CONS-8` **Use a general solver, such as answer set programming, when the constraints are global or many.** A hand-written arc-consistency solver is fast and easy to customise for local tile rules, while a general solver handles global constraints and backtracking for you, but is harder to put into a game engine. ([Compton, So you want to build a generator…](https://galaxykate0.tumblr.com/post/139774965871/so-you-want-to-build-a-generator), [Boris the Brave, Constraint-Based Tile Generators](https://www.boristhebrave.com/2021/10/31/constraint-based-tile-generators/), [Smith and Mateas, 2011](https://adamsmith.as/papers/tciaig-asp4pcg.pdf), [Karth and Smith, 2017](https://dl.acm.org/doi/pdf/10.1145/3102071.3110566))

### Seeds and determinism

- `8` `CONS-9` **Draw every choice the solver makes, including tie-breaks, from one seeded generator.** The reference WFC builds its generator from the seed and breaks ties between equal cells with seeded noise, while some libraries fall back to the platform's generator, such as C's `rand()`, unless you pass one in; see [`SEED-1`](randomness.md#SEED-1) and [`SEED-2`](randomness.md#SEED-2). ([Gumin, WFC Model.cs](https://github.com/mxgmn/WaveFunctionCollapse/blob/master/Model.cs), [Barrett, stb_herringbone_wang_tile.h](https://github.com/nothings/stb/blob/master/stb_herringbone_wang_tile.h))
- `7` `CONS-10` **Give every restart its own seed, derived from the world seed and the attempt number.** A restart with the same seed makes the same choices and meets the same contradiction (given a fixed seed, the reference program passes that seed to all ten of its retries), and a fresh random seed loses reproducibility; derive it as [`SEED-3`](randomness.md#SEED-3) describes. ([Gumin, WFC Program.cs](https://github.com/mxgmn/WaveFunctionCollapse/blob/master/Program.cs), [Heaton, The Wavefunction Collapse Algorithm explained very clearly](https://robertheaton.com/2018/12/17/wavefunction-collapse-algorithm/))
- `5` `CONS-11` **In chunked or infinite worlds, make each chunk depend on a fixed set of neighbouring blocks, not on the order the player visits them.** Chunks solved in the order the player reaches them give different worlds for the same seed, and a contradiction can't be restarted once part of the world has been shown; a fixed, layered pattern of overlapping blocks keeps generation deterministic and bounded per chunk (compare [`DENS-3`](density-functions.md#DENS-3)). ([Boris the Brave, Infinite Modifying in Blocks](https://www.boristhebrave.com/2021/11/08/infinite-modifying-in-blocks/), [Kleineberg, Infinite city with WFC](https://marian42.de/article/wfc/))

### Combinations

- `6` `CONS-12` **When a generator combines features or parts at random, let the main choice list what may join it instead of allowing every pairing, and keep tuning the list.** Starbound lets each dominant biome list the biomes that may appear with it, after pairs such as ice trees next to lava; a RimWorld landmark's primary feature sets the chance of each secondary feature; and each Borderlands 3 part lists the parts it needs and the parts it excludes. ([Starbounder, Biome](https://starbounder.org/Biome), [Chucklefish, Biomic enhancement](https://playstarbound.com/august-26th-biomic-enhancement/), [RimWorld Wiki, Landmarks](https://rimworldwiki.com/wiki/Landmarks), [BLCMods, Borderlands 3 Parts](https://github.com/BLCM/BLCMods/wiki/Borderlands-3-Item-and-Weapon-Parts))

## How to check

- `7` [Jest snapshot testing](https://jestjs.io/docs/snapshot-testing): golden-seed snapshots of the solver's output catch a change in the tileset, the heuristic, the random source or the retry seeds. Checks `CONS-9` and `CONS-10`.
- `7` [Breadth First Search: multiple start points](https://www.redblobgames.com/pathfinding/distance-to-any/) (Red Blob Games): a flood fill over the solved map, run over many seeds, finds areas that the player must reach but can't. Checks `CONS-3`.
- `5` [Hypothesis](https://hypothesis.readthedocs.io/en/latest/) (Python) or [fast-check](https://fast-check.dev/) (JavaScript and TypeScript): property-based tests that solve many seeds and output sizes, assert that every pair of neighbours in the output is allowed, and record the number of contradictions, restarts and backtracks against a budget. Checks `CONS-1` and `CONS-6`.

## Tools and libraries

- `6` [DeBroglie](https://boristhebrave.github.io/DeBroglie/) (Boris the Brave): a C# library and command-line program for WFC in 2D, 3D and on hexagonal grids, with the adjacent and overlapping models, path and other global constraints, and optional backtracking.
- `6` [model-synthesis](https://github.com/merrell42/model-synthesis) (Paul Merrell): the author's C++ code for model synthesis, with simple tiled, overlapping and 3D tiled-model inputs, AC-3 or AC-4 propagation, modifying in parts, and many sample models.
- `6` [stb_herringbone_wang_tile](https://nothings.org/gamedev/herringbone/herringbone_src.html) (Sean Barrett): a public-domain, single-header C library that makes templates for herringbone and corner Wang tiles and generates maps from the edited tile images, with sample tile sets for rooms and corridors, caves and mazes.
- `6` [clingo](https://potassco.org/clingo/) (Potassco): the answer set solver used in the PCG book's chapter 8 and in Karth and Smith's experiments, combining the gringo grounder and the clasp solver, with control over grounding and solving.
- `5` [fast-wfc](https://github.com/math-fehr/fast-wfc) (Mathieu Fehr and Nathanaëlle Courant): a C++17 implementation of WFC focused on speed, under the MIT licence. Its optimisations, which cut the run time of the overlapping model by an order of magnitude, are now in the reference code.

## Used in

| Example | How it uses this | Source |
| --- | --- | --- |
| [Bad North](../examples/bad-north/README.md) | Builds each island with a 3D WFC from over 300 tiles, prefers tiles that keep the island navigable, and restarts from a saved state when an island fails its checks (Analysis with developer quotes, and the developer's talk) | [Thompson, How Townscaper Works](https://www.gamedeveloper.com/game-platforms/how-townscaper-works-a-story-four-games-in-the-making), [Stålberg, Wave Function Collapse in Bad North](https://www.youtube.com/watch?v=0bcZb-SsnrA), [Gumin, WaveFunctionCollapse](https://github.com/mxgmn/WaveFunctionCollapse) |
| [Townscaper](../examples/townscaper/README.md) | Runs WFC in real time on an irregular grid of quadrilaterals, and always picks the highest-priority tile that fits, so players can make a given piece appear by building the right shape (Analysis with developer quotes) | [Thompson, How Townscaper Works](https://www.gamedeveloper.com/game-platforms/how-townscaper-works-a-story-four-games-in-the-making), [Boris the Brave, Constraint-Based Tile Generators](https://www.boristhebrave.com/2021/10/31/constraint-based-tile-generators/) |
| [Caves of Qud](../examples/caves-of-qud/README.md) | Generates ruins in several passes: coarse architecture first, details with WFC in the middle passes, then connectivity and population (Developer, GDC 2019) | [Bucklew, Tile-Based Map Generation using WFC in Caves of Qud](https://www.gdcvault.com/play/1026263/Math-for-Game-Developers-Tile) |
| [Noita](../examples/noita/README.md) | Fills each biome with hand-drawn tiles laid in a herringbone pattern with Sean Barrett's herringbone Wang tiles, which the developers chose because the pattern hides the edges between tiles (Developer, 2019) | [80 Level, Noita](https://80.lv/articles/noita-a-game-based-on-falling-sand-simulation) |
| Infinite city (Marian Kleineberg, PROCJAM 2018) | Generates an infinite city with WFC in chunks around the player, and backtracks when a slot has no module left, because a restart would change what the player has already seen (Developer) | [Kleineberg, Infinite city with WFC](https://marian42.de/article/wfc/) |
| [Watch Dogs: Legion](../examples/watch-dogs-legion/README.md) | Fills in a person's 19 demographic fields, each of which limits the others: the allowed values are stored as bits, and a flood fill spreads each choice to the other fields, starting from the field that matters most | [4Gamer, Census talk, 2021](https://www.4gamer.net/games/464/G046433/20210726074/) |
| [Cataclysm: Dark Days Ahead](../examples/cataclysm-dda/README.md) | Grows mutable special locations, such as anthills, from overmap tiles whose typed joins must match, in phases that end by closing every open join | [OVERMAP.md](https://github.com/CleverRaven/Cataclysm-DDA/blob/0.I-1/doc/JSON/OVERMAP.md) |
| [Tales of Maj'Eyal](../examples/tales-of-maj-eyal/README.md) | The orc Prides fill an area inside a hand-made frame with overlapping Wave Function Collapse, then add walls, doors and levers in a later pass | [ToME 1.7.6 source](https://te4.org/dl/t-engine/t-engine4-src-1.7.6-nomusic.tar.bz2) |
| [Rust](../examples/rust/README.md) | Places hand-made monuments by priority, so that the launch site appears on every seed, tries many placements and keeps the one that fits the most, and places roadside monuments after all the others so that they don't take the space of large ones (Developer) | [Devblog 176](https://rust.facepunch.com/news/devblog-176), [Devblog 188](https://rust.facepunch.com/news/devblog-188), [CCTV Update](https://rust.facepunch.com/news/cctv-update) |
| [Simon Tatham's Portable Puzzle Collection](../examples/simon-tathams-puzzles/README.md) | Generates puzzles that a solver of human deductions can finish: Mines and Net tweak a random grid where the solver gets stuck, Solo and Slant remove clues while the solver still succeeds, and Rectangles runs its solver while it places its numbers (Developer) | [Tatham, Puzzle generation](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/devel/writing.html#writing-generation) |
| [Game-O-Matic](../examples/game-o-matic/README.md) | Chooses each win, lose and structure recipe by its preconditions: strict ones for what it needs and weighted ones for what suits it, tested on every binding of its variables, with the best score applied (Developer, 2012) | [Treanor et al., 2012](https://www.pcgworkshop.com/archive/treanor2012gameomatic.pdf) |
| [Infinite Refraction](../examples/infinite-refraction/README.md) | An answer set program guesses a puzzle and its reference solution, with layout and style as constraints; a disjunctive extension keeps a puzzle only if every other solution has the same network of beams, and the tester's counterexamples become nogoods for the generator (Developer, papers and source code, 2013 to 2015) | [generate.lp](https://raw.githubusercontent.com/edbutler/infinite-refraction/61535d5fdbeddfec3865683ee598fd2f4e4825e1/generator/refraction/generate.lp), [Smith, Butler and Popović, 2013](https://adamsmith.as/papers/fdg2013_shortcuts.pdf), [Butler et al., 2015](https://adamsmith.as/papers/pn1061-butlerA.pdf) |

## Tutorials and further reading

- `7` [Wave Function Collapse in Bad North](https://www.youtube.com/watch?v=0bcZb-SsnrA) (Oskar Stålberg, Everything Procedural Conference 2018, talk): the developer's own talk on how Bad North uses WFC.
- `6` [The Wavefunction Collapse Algorithm explained very clearly](https://robertheaton.com/2018/12/17/wavefunction-collapse-algorithm/) (Robert Heaton, 2018): WFC explained with a wedding seating plan, then with tiles: collapsing, propagating, lowest entropy, and restarting or backtracking on a contradiction.
- `6` [Infinite Modifying in Blocks](https://www.boristhebrave.com/2021/11/08/infinite-modifying-in-blocks/) (Boris the Brave, 2021): lazy, deterministic, constant-time infinite WFC, from four layers of overlapping blocks.
- `6` [How Townscaper Works: A Story Four Games in the Making](https://www.gamedeveloper.com/game-platforms/how-townscaper-works-a-story-four-games-in-the-making) (Tommy Thompson, AI and Games, 2022): Brick Block, Bad North and Townscaper, with long quotes from an interview with Oskar Stålberg on navigability, validation, failures and irregular grids.
- `6` [Infinite procedurally generated city with the Wave Function Collapse algorithm](https://marian42.de/article/wfc/) (Marian Kleineberg, 2019): 3D modules whose faces carry numbered connectors, boundary constraints, chunked infinite generation and backtracking.
- `6` [Wave](https://oskarstalberg.com/game/wave/wave.html) (Oskar Stålberg): an interactive version of WFC's tiled model that runs in the browser.
