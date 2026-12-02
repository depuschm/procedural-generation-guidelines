<!-- rule-prefix: CA -->
# Cellular automata

Scope: grids whose cells change state step by step according to the states of their neighbours. The page covers cave levels made from a random fill and a few smoothing steps, the notation and parameters of the rules, smoothing and erosion of other maps, falling-sand simulations, and running a cellular automaton in a world built from chunks. Caves as a kind of content, including noise caves and random walks, are in [caves](../specific/caves/README.md). Checking that a level is connected is in [caves](../specific/caves/README.md) and the [taxonomy](taxonomy.md). Seeds are in [randomness](randomness.md).

> Entries are sorted by score from 1 to 10 ([criteria](../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

## Adopted references

- `8` [Constructive generation methods for dungeons and levels](https://www.pcgbook.com/chapter03.pdf) (Shaker, Liapis, Togelius, Lopes and Bidarra, chapter 3 of the PCG textbook, section 3.4): **start here.** What a cellular automaton is (a grid, a set of states, transition rules and a neighbourhood), the Moore and von Neumann neighbourhoods, and Johnson et al.'s infinite caves. It also names the method's limit: each parameter changes several features at once, so you can't ask for a map with given requirements, such as a number of rooms with a certain connectivity.
- `8` [Cellular automata for real-time generation of infinite cave levels](https://julian.togelius.com/Johnson2010Cellular.pdf) (Lawrence Johnson, Georgios N. Yannakakis and Julian Togelius, PCG Workshop 2010): the method behind the game Cave Crawler. Base grids of 50 × 50 cells start with 50 percent rock, and a cell becomes rock when at least T = 5 of its 8 neighbours are rock. The paper describes a level by four parameters (the rock ratio r, the iterations n, the threshold T and the neighbourhood size M) plus the seed, and joins neighbouring grids with tunnels and extra iterations.
- `7` [Cellular Automata Method for Generating Random Cave-Like Levels](https://www.roguebasin.com/index.php/Cellular_Automata_Method_for_Generating_Random_Cave-Like_Levels) (RogueBasin): **start here for cave levels on a grid.** It describes the 4-5 rule on 45 percent walls for 5 iterations, and a second rule that also fills large open spaces. It shows how the fill ratio and the rules change the result, and gives three fixes for isolated caves: tweaking the rules, a flood fill that keeps one region, and blanking a horizontal strip before the iterations.
- `7` [Exploring the Tech and Design of Noita](https://www.youtube.com/watch?v=prXuyMCgbTc) (Petri Purho, GDC 2019; also on [GDC Vault](https://gdcvault.com/play/1025695/Exploring-the-Tech-and-Design)): the physics engine of Noita, a roguelite in a destructible world where every pixel is simulated. According to the GDC Vault summary, it covers scaling the falling-sand simulation up to large continuous worlds and adding destructible rigid bodies.
- `7` [Noita: a Game Based on Falling Sand Simulation](https://80.lv/articles/noita-a-game-based-on-falling-sand-simulation) (interview with Petri Purho, 80 Level, 2019; Developer): the same engine in writing. Each material has simple rules (liquids try down, then sideways; gases do the same upwards; fire tries to ignite a random neighbour), the world is updated from the bottom up, and it is split into 64 × 64 chunks that are updated in four checkerboard passes on several threads.
- `7` [Cellular Automata](https://natureofcode.com/cellular-automata/) (Daniel Shiffman, The Nature of Code, chapter 7): the background, with code: Wolfram's one-dimensional automata, the Game of Life, the three ways to handle the edges of the grid, and why each generation needs its own array.

## How it works

A cellular automaton is a grid of cells, each in one of a few states, such as rock and floor. In each step, called a generation, every cell gets a new state from its own state and the states of its neighbours in the previous generation. The neighbourhood is usually the Moore neighbourhood, the 8 cells around a cell, or the von Neumann neighbourhood, the 4 cells above, below, left and right; both can be made larger, as the cells within M steps ([PCG book, chapter 3](https://www.pcgbook.com/chapter03.pdf)). Two-state rules that count neighbours are written in B/S notation: the digits after B are the neighbour counts at which an empty cell becomes live (birth), and those after S the counts at which a live cell stays live (survival). Conway's Game of Life is B3/S23 ([Eppstein, Lifelike rules](https://ics.uci.edu/~eppstein/ca/lifelike.html), [Wikipedia, Life-like cellular automaton](https://en.wikipedia.org/wiki/Life-like_cellular_automaton)), and Golly appends V for the von Neumann neighbourhood ([Golly, QuickLife](https://golly.sourceforge.io/Help/Algorithms/QuickLife.html)). With walls as the live cells, RogueBasin's 4-5 rule is B5678/S45678.

Caves come from a random fill followed by a few generations of a smoothing rule. The fill ratio has a strong effect: in Kun's tests, raising the live cells from 45 to 50 percent gives many more disconnected caverns. RogueBasin's 4-5 rule on 45 percent walls sometimes leaves isolated caves and sometimes one huge open space, and its tweak, a 40 percent fill with a second rule for the first generations, avoids most of both. Johnson et al. start with 50 percent rock and find that more iterations give wider caves, and that the threshold T has a great effect on the ratio of rock to floor ([Kun, The Cellular Automaton Method for Cave Generation](https://www.jeremykun.com/2012/07/29/the-cellular-automaton-method-for-cave-generation/), [RogueBasin](https://www.roguebasin.com/index.php/Cellular_Automata_Method_for_Generating_Random_Cave-Like_Levels), [Johnson et al.](https://julian.togelius.com/Johnson2010Cellular.pdf)). These rules settle quickly: Kun's cave rule B678/S345678 almost always stops changing within 15 steps. The cost per generation grows with the area of the neighbourhood, (2M + 1)² cells for each cell of the grid ([Johnson et al.](https://julian.togelius.com/Johnson2010Cellular.pdf)).

<div class="demo" data-demo="cellular-automata" data-step="4" data-steps="1-5" markdown>

[Interactive demo: caves from cellular automata, steps 1 to 5](../demos/cellular-automata.html#step=4&steps=1-5)

</div>

A cellular automaton doesn't guarantee that the caves are connected. Check the finished map with a flood fill from the start ([`CAVE-6`](../specific/caves/README.md#CAVE-6)), keep the largest region and regenerate when it is too small ([`CAVE-7`](../specific/caves/README.md#CAVE-7)), and treat a level the player can't finish as a failure ([`TAX-1`](taxonomy.md#TAX-1), [`DUNG-1`](../specific/dungeons/README.md#DUNG-1)). Wolverson's tutorial turns unreachable floor into wall with a distance map from the start, and puts the exit on the farthest reachable tile, as in [`DUNG-5`](../specific/dungeons/README.md#DUNG-5) ([Wolverson, Cellular Automata Maps](https://bfnightly.bracketproductions.com/chapter_27.html)). When a level must meet requirements that a cellular automaton can't be asked for, such as a given number of rooms, see [constraint solving](constraint-solving.md).

<div class="demo" data-demo="cellular-automata" data-step="7" data-steps="6-7" markdown>

[Interactive demo: finding and joining the separate caves, steps 6 and 7](../demos/cellular-automata.html#step=7&steps=6-7)

</div>

The same idea smooths and erodes other maps. Kun shapes a cave on a coarse grid, scales it up and removes the corners with a second automaton, B5678/S5678. The Anneal rule, B4678/S35678, is a twisted majority rule that shortens the boundaries between live and dead regions ([Wikipedia, Life-like cellular automaton](https://en.wikipedia.org/wiki/Life-like_cellular_automaton)). Olsen describes thermal and hydraulic erosion of heightmaps as iterated cellular automata, in which material moves to lower neighbours ([Olsen, Realtime Procedural Terrain Generation](https://web.mit.edu/cesium/Public/terrain.pdf)); erosion as a pass is [`TERR-10`](../specific/terrain/README.md#TERR-10).

Mindustry starts each sector as walls with channels cut along ridges of noise, smooths it with four rounds of a rule that counts walls in a disc of radius 3, 24 neighbours, and after its rooms and paths walls off with a flood fill whatever the start can't reach ([Mindustry v160.8, BasicGenerator.java](https://github.com/Anuken/Mindustry/blob/v160.8/core/src/mindustry/maps/generators/BasicGenerator.java)):

<div class="demo" data-demo="mindustry-sectors" data-step="5" data-steps="4-10" markdown>

[Interactive demo: a sector made playable, as in Mindustry, steps 4 to 10](../demos/mindustry-sectors.html#step=5&steps=4-10)

</div>

Falling-sand games run a cellular automaton during play. Noita gives every pixel a material with simple movement rules, and updates the world from the bottom up, because otherwise only the bottom row of a falling pile would move in each frame ([80 Level, Noita](https://80.lv/articles/noita-a-game-based-on-falling-sand-simulation)). Such simulations update cells in place, in a chosen order, unlike the generation-by-generation rules above.

<div class="demo" data-demo="falling-sand" data-step="3" data-steps="2-6" markdown>

[Interactive demo: falling sand, steps 2 to 6](../demos/falling-sand.html#step=3&steps=2-6)

</div>

HyperRogue runs one during play too, on the hyperbolic plane: the Living Cave starts with rock on 55% of its cells, and each turn a weighted majority rule reshapes the walls near the player ([HyperRogue v13.1p, landgen.cpp](https://github.com/zenorogue/hyperrogue/blob/v13.1p/landgen.cpp), [complex.cpp](https://github.com/zenorogue/hyperrogue/blob/v13.1p/complex.cpp)):

<div class="demo" data-demo="hyperrogue-lands" data-step="8" data-steps="8-8" markdown>

[Interactive demo: the Living Cave, as in HyperRogue, step 8](../demos/hyperrogue-lands.html#step=8&steps=8-8)

</div>

A cell's next state depends on its neighbours, so a cellular automaton is not a function of position alone, and a chunked world needs a neighbour-aware pass ([`DENS-2`](density-functions.md#DENS-2), [`CAVE-5`](../specific/caves/README.md#CAVE-5)). In many cellular automata an effect spreads at most one cell per generation, the "speed of light" ([Wikipedia, Spaceship](https://en.wikipedia.org/wiki/Spaceship_%28cellular_automaton%29)). With a neighbourhood of size M that is M cells per generation, so after n generations a cell depends on the first generation within n × M cells of it. Johnson et al. handle borders differently. Whenever they generate a base grid, they also generate its four neighbours to the north, south, east and west. Where two grids don't connect, they dig a tunnel between the floor cells closest to the border, and then run two more iterations over the joined grids ([Johnson et al.](https://julian.togelius.com/Johnson2010Cellular.pdf)). The textbook describes the same step with all nine neighbouring rooms ([PCG book, chapter 3](https://www.pcgbook.com/chapter03.pdf)). Those extra iterations change grids that were already generated, so the cave depends on the order in which the player visits it, unless the changed grids are stored.

<div class="demo" data-demo="cellular-automata" data-step="8" data-steps="8-8" markdown>

[Interactive demo: adding a neighbouring chunk, step 8](../demos/cellular-automata.html#step=8&steps=8-8)

</div>

## Techniques

| Technique | What it does | Good for | Source |
| --- | --- | --- | --- |
| Random fill | Makes each cell rock with a probability from the seed, such as 45 percent (RogueBasin) or 50 percent (Johnson et al.) | The first generation of a cave | [RogueBasin](https://www.roguebasin.com/index.php/Cellular_Automata_Method_for_Generating_Random_Cave-Like_Levels), [Johnson et al.](https://julian.togelius.com/Johnson2010Cellular.pdf) |
| 4-5 rule (B5678/S45678) | A cell becomes wall when at least 5 of the 9 cells in its 3 × 3 block are walls, itself included | Smoothing a random fill into caves in about 5 generations | [RogueBasin](https://www.roguebasin.com/index.php/Cellular_Automata_Method_for_Generating_Random_Cave-Like_Levels), [Unity, Procedural patterns to use with Tilemaps, part 2](https://unity.com/blog/engine-platform/procedural-patterns-to-use-with-tilemaps-part-2) |
| Threshold rule with a neighbourhood size | A cell becomes rock when at least T cells within M steps are rock, whatever it was before: T = 5 with M = 1 (B5678/S5678), or T = 13 with M = 2 for smoother caves | Tunnels whose width and smoothness are set by parameters | [Johnson et al.](https://julian.togelius.com/Johnson2010Cellular.pdf) |
| Open-space fill | Also makes a cell wall when its 5 × 5 block, without the four corners (21 cells), holds at most 2 walls, for the first 4 generations, then switches to the 4-5 rule | Breaking up large open areas | [RogueBasin](https://www.roguebasin.com/index.php/Cellular_Automata_Method_for_Generating_Random_Cave-Like_Levels) |
| von Neumann neighbourhood | Counts only the 4 orthogonal neighbours | Fewer checks per cell: Olsen uses it to speed up erosion | [Unity, part 2](https://unity.com/blog/engine-platform/procedural-patterns-to-use-with-tilemaps-part-2), [Olsen](https://web.mit.edu/cesium/Public/terrain.pdf) |
| Clustering and erosion passes | NetHack's Gnomish Mines start from 40 percent floor, run one clustering pass in place, then a buffered pass and two erosion passes that turn floor with few floor neighbours into rock | Organic caves with smooth corners and no tiny islands | [Boris the Brave, Gnomish Mines](https://www.boristhebrave.com/2026/10/18/dungeon-generation-in-the-gnomish-mines-of-nethack/) |
| Coarse shape, then upscale and smooth | Runs B678/S345678 on a coarse grid, scales the result up, then smooths each resolution once with B5678/S5678 | Large maps with large caves | [Kun](https://www.jeremykun.com/2012/07/29/the-cellular-automaton-method-for-cave-generation/) |
| Flood fill and keep one region | Fills from a random open cell, turns everything it doesn't reach into wall, and starts over when the region is too small | Connected cave levels that still look natural | [RogueBasin](https://www.roguebasin.com/index.php/Cellular_Automata_Method_for_Generating_Random_Cave-Like_Levels) |
| Horizontal blanking | Clears a strip 3 or 4 cells tall across the middle after the random fill, so no wall can run across the whole map | Fewer disconnected caves | [RogueBasin](https://www.roguebasin.com/index.php/Cellular_Automata_Method_for_Generating_Random_Cave-Like_Levels) |
| Tunnels and smoothing across grids | Digs a tunnel where two neighbouring grids don't connect, then runs two more generations over the joined grids | Infinite caves made of screens | [Johnson et al.](https://julian.togelius.com/Johnson2010Cellular.pdf), [PCG book, chapter 3](https://www.pcgbook.com/chapter03.pdf) |
| Thermal erosion | Moves part of a cell's height to lower neighbours where the slope is steeper than the talus angle, generation after generation | Weathered slopes and scree on heightmaps | [Olsen](https://web.mit.edu/cesium/Public/terrain.pdf) |
| Falling sand | Moves each pixel by its material's rules, such as down and then sideways for liquids, updating the world from the bottom up | Simulated powders, liquids, gases and fire during play | [80 Level, Noita](https://80.lv/articles/noita-a-game-based-on-falling-sand-simulation) |
| Game of Life (B3/S23) | Births a cell with exactly 3 live neighbours and keeps it with 2 or 3; patterns can die out, repeat or move | Background: the best-known rule, not a generator by itself | [Wikipedia, Conway's Game of Life](https://en.wikipedia.org/wiki/Conway%27s_Game_of_Life), [Nature of Code](https://natureofcode.com/cellular-automata/) |

## Key rules

### Running the automaton

- `6` `CA-1` **Compute each generation from an unchanged copy of the previous one, unless you update in place on purpose.** The textbook rule takes every new state from the neighbourhood at the previous step, and Wolverson warns that writing into the cells you are still counting gives a very odd map. NetHack's first Gnomish Mines pass and Olsen's fast erosion update in place by design, NetHack to keep cells from flip-flopping and Olsen to stop holes from over-filling, which also saves a little time. ([PCG book, chapter 3](https://www.pcgbook.com/chapter03.pdf), [Wolverson, Cellular Automata Maps](https://bfnightly.bracketproductions.com/chapter_27.html), [Nature of Code](https://natureofcode.com/cellular-automata/), [Boris the Brave, Gnomish Mines](https://www.boristhebrave.com/2026/10/18/dungeon-generation-in-the-gnomish-mines-of-nethack/), [Olsen](https://web.mit.edu/cesium/Public/terrain.pdf))
- `6` `CA-2` **Decide what the cells beyond the edge of the grid count as: solid rock for a closed level, the opposite edge only for a world that wraps around, and the real neighbouring cells in a chunked world.** The Nature of Code lists constant edges, wrapping and separate edge rules, and cave tutorials keep a solid border, such as Unity's `edgesAreWalls` option and Kun's fixed live border. ([Nature of Code](https://natureofcode.com/cellular-automata/), [Unity, part 2](https://unity.com/blog/engine-platform/procedural-patterns-to-use-with-tilemaps-part-2), [Kun](https://www.jeremykun.com/2012/07/29/the-cellular-automaton-method-for-cave-generation/))
- `5` `CA-3` **Give each job its own pass and rule, such as a rule that breaks up or clusters the fill first and a smoothing rule after it.** RogueBasin switches from its open-space rule to the plain 4-5 rule after four generations, NetHack follows a clustering pass with erosion passes, and Kun smooths an upscaled map with a second automaton. ([RogueBasin](https://www.roguebasin.com/index.php/Cellular_Automata_Method_for_Generating_Random_Cave-Like_Levels), [Boris the Brave, Gnomish Mines](https://www.boristhebrave.com/2026/10/18/dungeon-generation-in-the-gnomish-mines-of-nethack/), [Kun](https://www.jeremykun.com/2012/07/29/the-cellular-automaton-method-for-cave-generation/))
- `5` `CA-4` **Match the cell size to the features you want: shape a large map on a coarse grid and then upscale and smooth it, or use a larger neighbourhood, instead of running an 8-neighbour rule on a fine grid.** Such a rule makes features only a few cells across, so very large maps look less natural, or like camouflage at 200 × 200 in Kun's tests; Johnson et al.'s 2-step neighbourhood gives smoother caves at a higher cost per cell. ([Kun](https://www.jeremykun.com/2012/07/29/the-cellular-automaton-method-for-cave-generation/), [RogueBasin](https://www.roguebasin.com/index.php/Cellular_Automata_Method_for_Generating_Random_Cave-Like_Levels), [Johnson et al.](https://julian.togelius.com/Johnson2010Cellular.pdf))

### Chunked and infinite worlds

- `5` `CA-5` **To generate one chunk of a cellular automaton on its own, run it on the chunk plus a margin of n × M cells on every side, fill the first generation from each cell's world coordinates, and keep only the chunk.** An effect spreads at most M cells per generation, so the kept cells come out as they would on one infinite grid, in any order of generation ([`SEED-5`](randomness.md#SEED-5)); re-running generations over chunks that already exist, as Johnson et al. do, changes them. ([Wikipedia, Spaceship](https://en.wikipedia.org/wiki/Spaceship_%28cellular_automaton%29), [Johnson et al.](https://julian.togelius.com/Johnson2010Cellular.pdf))
- `4` `CA-6` **When a simulation such as falling sand moves cells across chunk borders, limit how far one chunk's update may reach, and never update two chunks whose reach overlaps at the same time.** Noita updates its 64 × 64 chunks in four checkerboard passes and lets pixels move at most 32 pixels beyond their chunk, so its threads need no locks; [`DENS-3`](density-functions.md#DENS-3) sets the same kind of limit for decoration passes. ([80 Level, Noita](https://80.lv/articles/noita-a-game-based-on-falling-sand-simulation))

## How to check

- `8` [Breadth First Search](https://www.redblobgames.com/pathfinding/a-star/introduction.html) (Red Blob Games): a flood fill from the start marks every reachable cell; compare it with the cells that must be reachable, and measure the largest region, in a test that runs over many seeds. Checks `CAVE-6` and `CAVE-7`.
- `5` [Hypothesis](https://hypothesis.readthedocs.io/en/latest/) (Python) or [fast-check](https://fast-check.dev/) (JavaScript and TypeScript): property-based tests over random seeds and chunk positions, which assert that a chunk generated with its margin equals the same area cut from one large grid generated at once, and that a smoothing pass gives the same map when the grid is scanned in reverse order. Checks `SEED-5`, "To generate one chunk of a cellular automaton on its own, …" and "Compute each generation from an unchanged copy of the previous one, …".

## Tools and libraries

- `5` [rot.js: Cellular automata generator](https://ondras.github.io/rot.js/manual/#map/cellular) (rot.js 2.2.1, JavaScript): `ROT.Map.Cellular` takes born and survive neighbour counts, a topology of 4, 6 or 8 neighbours and a random fill, defaults to RogueBasin's rule, and can connect every open region afterwards.
- `5` [Golly](https://golly.sourceforge.io/) (Golly 5.1): a free, open-source program for exploring the Game of Life and many other cellular automata, with Lua and Python scripting; useful for trying B/S rules before coding them. Its [QuickLife help](https://golly.sourceforge.io/Help/Algorithms/QuickLife.html) documents the B/S notation and the V and H suffixes for von Neumann and hexagonal neighbourhoods.

## Used in

| Example | How it uses this | Source |
| --- | --- | --- |
| [NetHack](../examples/nethack/README.md), Gnomish Mines | Starts from 40 percent floor and runs four passes over the 8 neighbours with different rules; the first, a clustering pass, is updated in place and the others are buffered | [Boris the Brave, Gnomish Mines](https://www.boristhebrave.com/2026/10/18/dungeon-generation-in-the-gnomish-mines-of-nethack/) |
| [Noita](../examples/noita/README.md) | The whole world is a falling-sand simulation of materials, updated bottom-up in 64 × 64 chunks; the world itself is laid out from Sean Barrett's herringbone Wang tiles (Developer, 2019) | [80 Level, Noita](https://80.lv/articles/noita-a-game-based-on-falling-sand-simulation) |
| Cave Crawler (research game) | Generates each 50 × 50 screen of an endless cave with a cellular automaton, together with its neighbours, in the few hundred milliseconds it has each time the player leaves a screen | [Johnson et al.](https://julian.togelius.com/Johnson2010Cellular.pdf), [PCG book, chapter 3](https://www.pcgbook.com/chapter03.pdf) |
| [Unexplored](../examples/unexplored/README.md) | Gives caves, tunnels and barriers a rough shape with small cellular automata when the coarse plan becomes a tile map (Analysis) | [Boris the Brave, Dungeon Generation in Unexplored](https://www.boristhebrave.com/2021/04/10/dungeon-generation-in-unexplored/) |
| [Brogue](../examples/brogue/README.md) | Grows caverns and lakes as blobs: 55% of cells filled at random, then five rounds in which a cell is born with 6 or more neighbours for caverns (5 for lakes) and survives with 4 or more, keeping the largest blob (Developer, source code of Community Edition 1.15.1) | [Brogue CE 1.15.1, Architect.c](https://github.com/tmewett/BrogueCE/blob/v1.15.1/src/brogue/Architect.c), [Grid.c](https://github.com/tmewett/BrogueCE/blob/v1.15.1/src/brogue/Grid.c) |
| [Screeps](../examples/screeps/README.md) | Fills a share of a room's cells with wall at random, then smooths it for a few generations with a rule on each 3 × 3 block, the 4-5 rule among others, and smooths swamps in a pass of their own | [Screeps backend, map.js](https://github.com/screeps/backend-local/blob/723767a450f245e67f2ebff39fe4d98a6ff8fbc9/lib/cli/map.js) |
| [Mindustry](../examples/mindustry/README.md) | Smooths each sector's walls with four rounds of an automaton that counts walls in a disc of radius 3 around each tile, 24 neighbours | [Mindustry v160.8, BasicGenerator.java](https://github.com/Anuken/Mindustry/blob/v160.8/core/src/mindustry/maps/generators/BasicGenerator.java) |
| [HyperRogue](../examples/hyperrogue/README.md) | Runs a weighted majority rule on the Living Cave's walls every turn near the player, on a hyperbolic grid, reading the states from a copy | [HyperRogue v13.1p, complex.cpp](https://github.com/zenorogue/hyperrogue/blob/v13.1p/complex.cpp) |
| [KeeperRL](../examples/keeperrl/README.md) | Defines a cellular automaton once, as a macro of its map scripting language: four rounds in which a cell stays or becomes set when at least 5 of the 9 cells around it are, used for the world map's lakes and islands and for caves | [KeeperRL 1.0, random_layouts.txt](https://github.com/miki151/keeperrl/blob/1_0_hotfix_19/data_free/game_config/random_layouts.txt) |

## Tutorials and further reading

- `6` [The Cellular Automaton Method for Cave Generation](https://www.jeremykun.com/2012/07/29/the-cellular-automaton-method-for-cave-generation/) (Jeremy Kun, 2012): B/S notation, the cave rule B678/S345678 with a fixed border, why it fails on fine grids, and a smoothing automaton for upscaled maps, with an interactive demo.
- `6` [Cellular Automata Maps](https://bfnightly.bracketproductions.com/chapter_27.html) (Herbert Wolverson, Roguelike Tutorial in Rust): a complete cave builder in Rust: 45 percent walls, 10 generations into a copy of the map, culling unreachable areas with a distance map, and spawn regions from cellular noise.
- `6` [Procedural patterns to use with Tilemaps, part 2](https://unity.com/blog/engine-platform/procedural-patterns-to-use-with-tilemaps-part-2) (Ethan Bruins, Unity, 2018): caves on a Unity tilemap from Perlin noise, random walks and cellular automata with the Moore and von Neumann neighbourhoods, in C#.
- `6` [Realtime Procedural Terrain Generation](https://web.mit.edu/cesium/Public/terrain.pdf) (Jacob Olsen, 2004): fractal terrain, then thermal and hydraulic erosion as iterated cellular automata, with faster variants that use the von Neumann neighbourhood and update in place.
- `5` [Lifelike Rules and Pattern Notation](https://ics.uci.edu/~eppstein/ca/lifelike.html) (David Eppstein): the B/S notation for rules like Life's, and the run-length encoded format for patterns.
- `5` [Life-like cellular automaton](https://en.wikipedia.org/wiki/Life-like_cellular_automaton) (Wikipedia): the three notations for rules, and a list of named rules such as Anneal, Diamoeba and Life without Death.
- `5` [Conway's Game of Life](https://en.wikipedia.org/wiki/Conway%27s_Game_of_Life) (Wikipedia): the rules, history and patterns of the best-known cellular automaton.
- `4` [Spaceship (cellular automaton)](https://en.wikipedia.org/wiki/Spaceship_%28cellular_automaton%29) (Wikipedia): the "speed of light" c, one cell per generation, which in many cellular automata is the fastest an effect can spread.
