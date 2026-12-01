<!-- rule-prefix: TAX -->
# Taxonomy

The map of the field: what a generator makes, how it behaves, how to judge what it makes, and which families of technique exist. The other pages use the terms defined here.

> Entries are sorted by score from 1 to 10 ([criteria](../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

## Adopted references

- `9` [Procedural Content Generation in Games, chapter 1: Introduction](https://www.pcgbook.com/chapter01.pdf) (Togelius, Shaker and Nelson, final author version, 2016): the definition of procedural content generation (PCG), the desirable properties of a generator (section 1.5) and the current taxonomy of how generators behave (section 1.6). **Start here.**
- `9` [Procedural Content Generation for Games: A Survey](https://atlarge-research.com/pdfs/2013-hendrikx-procedural.pdf) (Hendrikx, Meijer, Van der Velden and Iosup, ACM Transactions on Multimedia Computing, Communications and Applications 9(1), 2013, authors' copy): the six layers of game content, and the methods used for each layer.
- `9` [Search-based Procedural Content Generation: A Taxonomy and Survey](https://julian.togelius.com/Togelius2011Searchbased.pdf) (Togelius, Yannakakis, Stanley and Browne, IEEE Transactions on Computational Intelligence and AI in Games 3(3), 2011, author's copy): the original five distinctions, which the textbook later revised, and the case for search guided by an evaluation function.
- `9` [So you want to build a generator…](https://galaxykate0.tumblr.com/post/139774965871/so-you-want-to-build-a-generator) (Kate Compton, 2016): how to plan a generator from lists of good and bad properties, the main families of methods, the ways generators fail, and the 10,000 bowls of oatmeal problem.
- `9` [Analyzing the Expressive Range of a Level Generator](https://dl.acm.org/doi/pdf/10.1145/1814256.1814260) (Smith and Whitehead, PCG Workshop 2010): the original expressive range analysis, which plots 10,000 generated levels on two metrics to show what a generator tends to make.
- `8` [Practical Procedural Generation for Everyone](https://www.youtube.com/watch?v=WumyfLEa6bU) (Kate Compton, GDC 2017): a catalogue of methods, sorted into additive methods that build up a space of good content and subtractive methods that remove the bad, with their costs.
- `8` [Procedural Content Generation in Games, chapter 12: Evaluating content generators](https://www.pcgbook.com/chapter12.pdf) (Shaker, Smith and Yannakakis, 2016): expressive range, content metrics and studies with players.

## How it works

The textbook defines PCG as "the algorithmic creation of game content with limited or indirect user input" ([chapter 1](https://www.pcgbook.com/chapter01.pdf)). Three questions place any generator on the map: what it makes, how it behaves, and how good its output is.

### What is generated: the six layers

Hendrikx et al. sort game content into six layers, ordered by complexity, where each layer uses the techniques and content of the layers below it ([survey](https://atlarge-research.com/pdfs/2013-hendrikx-procedural.pdf)). The [content-type pages](../specific/README.md) are grouped by these layers. The survey files levels under game scenarios, as the order in which challenges unfold, and floor plans under game space, as indoor maps. This repository files [dungeons and levels](../specific/dungeons/README.md) under game space.

| Layer, from the bottom | What it is | Examples in the survey | Pages here | Source |
| --- | --- | --- | --- | --- |
| 1. Game bits | Elementary units of content, which usually don't engage the player on their own | Textures, sound, vegetation, buildings, behaviour; fire, water, stone and clouds | [Items and loot](../specific/items/README.md), [vegetation](../specific/vegetation/README.md), [animation](../specific/animation/README.md), [textures and sprites](../specific/textures/README.md), [sound and music](../specific/sound-and-music/README.md) | [Hendrikx et al., section 2.1](https://atlarge-research.com/pdfs/2013-hendrikx-procedural.pdf) |
| 2. Game space | The environment the game takes place in, partly filled with game bits that players move among | Indoor maps, outdoor maps, bodies of water | [Terrain](../specific/terrain/README.md), [caves](../specific/caves/README.md), [dungeons and levels](../specific/dungeons/README.md) | [Hendrikx et al., section 2.2](https://atlarge-research.com/pdfs/2013-hendrikx-procedural.pdf) |
| 3. Game systems | Systems modelled on real complex systems, which make the game more believable | Ecosystems, road networks, urban environments, entity behaviour | [Cities, roads and buildings](../specific/cities/README.md), [Ecosystems and economies](../specific/ecosystems-and-economies/README.md) | [Hendrikx et al., section 2.3](https://atlarge-research.com/pdfs/2013-hendrikx-procedural.pdf) |
| 4. Game scenarios | The way and order in which game events unfold, often hidden from the player | Puzzles, storyboards, story, levels | [Quests, stories and histories](../specific/quests/README.md), [puzzles](../specific/puzzles/README.md) | [Hendrikx et al., section 2.4](https://atlarge-research.com/pdfs/2013-hendrikx-procedural.pdf) |
| 5. Game design | The rules and goals of the game, and its aesthetic parts, such as a dramatic arc or a graphical theme | System design, world design | [Game rules and whole games](../specific/game-design/README.md) | [Hendrikx et al., section 2.5](https://atlarge-research.com/pdfs/2013-hendrikx-procedural.pdf) |
| 6. Derived content | Content created as a side product of the game world, such as records of what players did | News and broadcasts, leaderboards | [Derived content](../specific/derived-content/README.md) | [Hendrikx et al., section 2.6](https://atlarge-research.com/pdfs/2013-hendrikx-procedural.pdf) |

### How a generator behaves: seven axes

Togelius et al. proposed five distinctions in 2011 ([taxonomy and survey](https://julian.togelius.com/Togelius2011Searchbased.pdf)). The textbook revised them into the seven axes below: "random seeds versus parameter vectors" became "degree and dimensions of control", and "generic versus adaptive" and "automatic generation versus mixed authorship" were added ([chapter 1, section 1.6](https://www.pcgbook.com/chapter01.pdf)). The axes are mostly independent, so a generator takes one position on each.

| Axis (the textbook's wording) | One end | Other end | Source |
| --- | --- | --- | --- |
| Online versus offline | Online: generated while the player plays, which allows endless variation and content adapted to the player | Offline: generated during development, or before a game session starts | [Textbook, chapter 1](https://www.pcgbook.com/chapter01.pdf), [Togelius et al.](https://julian.togelius.com/Togelius2011Searchbased.pdf) |
| Necessary versus optional | Necessary: required to complete a level, so it must always be correct | Optional: extra content that can be thrown away or swapped for other content | [Textbook, chapter 1](https://www.pcgbook.com/chapter01.pdf), [Togelius et al.](https://julian.togelius.com/Togelius2011Searchbased.pdf) |
| Degree and dimensions of control | A random seed is the only control | A set of parameters controls the output along several dimensions | [Textbook, chapter 1](https://www.pcgbook.com/chapter01.pdf) |
| Generic versus adaptive | Generic: generated without taking the player into account | Adaptive: generated from an analysis of how this player has played | [Textbook, chapter 1](https://www.pcgbook.com/chapter01.pdf) |
| Stochastic versus deterministic | Stochastic: the same content usually can't be recreated | Deterministic: the same starting point and parameters give the same content again (see [randomness and seeds](randomness.md)) | [Textbook, chapter 1](https://www.pcgbook.com/chapter01.pdf), [Togelius et al.](https://julian.togelius.com/Togelius2011Searchbased.pdf) |
| Constructive versus generate-and-test | Constructive: generated in one pass | Generate-and-test: generate and test in a loop until a result passes | [Textbook, chapter 1](https://www.pcgbook.com/chapter01.pdf), [Togelius et al.](https://julian.togelius.com/Togelius2011Searchbased.pdf) |
| Automatic generation versus mixed authorship | Automatic: designers only tune the parameters | Mixed authorship: designers or players take part in the design process | [Textbook, chapter 1](https://www.pcgbook.com/chapter01.pdf) |

A layer and a position on each axis describe a generator well. Take the floors of The Binding of Isaac, as Boris the Brave reconstructs them from a decompilation and from answers by the developers: game space, generated during play, necessary, because the player must reach the boss, and generate-and-test. The floor is grown room by room at random, then checked: it must have the right number of rooms, and the boss room must not touch the start room. If it fails, the generator starts again ([Boris the Brave](https://www.boristhebrave.com/2020/09/12/dungeon-generation-in-binding-of-isaac/)).

<div class="demo" data-demo="room-floors" data-step="5" data-steps="1-5" markdown>

[Interactive demo: rooms on a grid, steps 1 to 5, ending with the check and retry](../demos/room-floors.html#step=5&steps=1-5)

</div>

The terrain in Joshua Tippetts' cube-world article is constructive and implicit: one function that can be evaluated at any point, with a value that doesn't depend on the points around it. Turbulence shifts a simple gradient, and floating islands appear ([Tippetts, 3D Cube World Level Generation](https://accidentalnoise.sourceforge.net/minecraftworlds.html)). Because no point waits for another, any part of the world can be generated in any order. The [density functions](density-functions.md) page explains the approach.

<div class="demo" data-demo="terrain-pipeline" data-step="4" data-steps="1-4" markdown>

[Interactive demo: a world from one function, steps 1 to 4, ending with turbulence](../demos/terrain-pipeline.html#step=4&steps=1-4)

</div>

### How good it is: properties and measures

The textbook lists five properties that a generator may need, in different amounts for different games ([chapter 1, section 1.5](https://www.pcgbook.com/chapter01.pdf)). Compton adds that variety only counts when players can see it ([So you want to build a generator…](https://galaxykate0.tumblr.com/post/139774965871/so-you-want-to-build-a-generator)), and Smith and Whitehead show how to measure what a generator tends to make ([expressive range](https://dl.acm.org/doi/pdf/10.1145/1814256.1814260)).

| Property or measure | The question it answers | Source |
| --- | --- | --- |
| Speed | How long may generation take? Anything from milliseconds during play to months during development | [Textbook, section 1.5](https://www.pcgbook.com/chapter01.pdf) |
| Reliability | Does the generator guarantee that its content meets given quality criteria? | [Textbook, section 1.5](https://www.pcgbook.com/chapter01.pdf) |
| Controllability | Can a person, or an algorithm such as a player-adaptive system, specify aspects of the output? | [Textbook, section 1.5](https://www.pcgbook.com/chapter01.pdf) |
| Expressivity and diversity | Is the output varied, or all minor variations on one theme? | [Textbook, section 1.5](https://www.pcgbook.com/chapter01.pdf) |
| Creativity and believability | Does the content look designed, rather than made by a generator? | [Textbook, section 1.5](https://www.pcgbook.com/chapter01.pdf) |
| Possibility space | What can the generator make at all? Most of it should have the good properties, and little or none the bad ones | [Compton, So you want to build a generator…](https://galaxykate0.tumblr.com/post/139774965871/so-you-want-to-build-a-generator) |
| Perceptual uniqueness, not mathematical uniqueness | Will players see the difference? 10,000 bowls of oatmeal can all be mathematically unique and still look like a lot of oatmeal. Perceptual differentiation (this one isn't identical to the last) is the easier bar, perceptual uniqueness (each one is memorable) the harder one | [Compton, So you want to build a generator…](https://galaxykate0.tumblr.com/post/139774965871/so-you-want-to-build-a-generator) |
| Expressive range | Which kinds of content does the generator make, how often, and which can't it make? Many samples, scored on a few metrics and plotted, show biases and holes | [Smith and Whitehead, 2010](https://dl.acm.org/doi/pdf/10.1145/1814256.1814260) |

## Techniques

Compton's essay groups methods by how they work: distribution, parametric methods, tile-based methods, grammars, constraint solvers, and agents and simulations ([So you want to build a generator…](https://galaxykate0.tumblr.com/post/139774965871/so-you-want-to-build-a-generator)). In her GDC 2017 talk she also sorts them into additive methods, which build up content, and subtractive methods, which filter, rank or search it, such as generate-and-test ([Practical Procedural Generation for Everyone](https://www.youtube.com/watch?v=WumyfLEa6bU)). The families below follow the textbook's chapters. The linked ones have their own page, with a demo where one helps.

| Technique | What it does | Good for | Source |
| --- | --- | --- | --- |
| [Randomness and seeds](randomness.md) | Turns a seed into a repeatable series of decisions | Recreating the same content from the same seed and parameters | [Textbook, chapter 1](https://www.pcgbook.com/chapter01.pdf) |
| [Noise](noise.md) | Gives smooth, random-looking values at any point, often summed over several scales (fractal noise) | Heightmaps, landscapes and textures | [Textbook, chapter 4](https://www.pcgbook.com/chapter04.pdf) |
| [Density functions](density-functions.md) | Builds terrain as one function of position, chained from simple modules | Infinite voxel worlds with overhangs, floating islands and caves | [Tippetts, 3D Cube World Level Generation](https://accidentalnoise.sourceforge.net/minecraftworlds.html) |
| [Sampling and Voronoi](sampling.md) | Scatters seed points (on a jittered grid, by Poisson disc sampling or with relaxation) and splits the space into cells around them | Region and island maps, with biomes and rivers | [Red Blob Games, Voronoi maps tutorial](https://www.redblobgames.com/x/2022-voronoi-maps-tutorial/) |
| [Cellular automata](cellular-automata.md) | Updates every cell again and again from the states of its neighbours | Fast, cave-like levels | [Textbook, chapter 3, section 3.4](https://www.pcgbook.com/chapter03.pdf) |
| [Agents and random walks](agents.md) | Moves one or more agents that dig tunnels and rooms, or shape terrain, as they go | Organic dungeons and caves; landscapes with more control than fractals | [Textbook, chapter 3, section 3.3](https://www.pcgbook.com/chapter03.pdf), [chapter 4, section 4.4](https://www.pcgbook.com/chapter04.pdf) |
| [Grammars and L-systems](grammars.md) | Rewrites symbols by rules, then reads the result as geometry or structure | Plants (L-systems), and missions and level structure (graph grammars) | [Textbook, chapter 5](https://www.pcgbook.com/chapter05.pdf) |
| [Constraint solving and Wave Function Collapse](constraint-solving.md) | Fills a grid or structure so that every hard constraint holds; Wave Function Collapse does this with arc consistency and a "fewest options first" heuristic | Tile maps whose every neighbourhood must match an example | [Karth and Smith, WaveFunctionCollapse is Constraint Solving in the Wild](https://dl.acm.org/doi/pdf/10.1145/3102071.3110566) |
| [Search-based and evolutionary](search-based.md) | Searches a space of candidates, such as with an evolutionary algorithm, scored by an evaluation function | Content with goals you can measure, such as balance or playability | [Textbook, chapter 2](https://www.pcgbook.com/chapter02.pdf) |
| [Simulation](simulation.md) | Runs a process over the content, such as wind, rainfall and evaporation | Biomes and rivers that follow from the climate | [Red Blob Games, mapgen4](https://www.redblobgames.com/maps/mapgen4/) |
| [Machine learning](machine-learning.md) | Trains a model on existing content and generates new content from it | Content in the style of an existing set of levels, maps or cards | [Summerville et al., Procedural Content Generation via Machine Learning](https://arxiv.org/abs/1702.00539) |

## Key rules

### Before you choose a technique

- `10` `TAX-1` **Make necessary content always correct, and let only optional content fail.** An impassable dungeon, an unplayable rule set or an unbeatable monster is never acceptable when it stops the player from progressing; optional content may be thrown away or swapped. ([Togelius et al., 2011](https://julian.togelius.com/Togelius2011Searchbased.pdf), [Textbook, chapter 1](https://www.pcgbook.com/chapter01.pdf))
- `9` `TAX-2` **Write down what the generator must guarantee before you choose a technique.** List the properties that good output has and the deal-breakers it must never have: the deal-breakers are your constraints, and together the two lists decide which methods can work. ([Compton, So you want to build a generator…](https://galaxykate0.tumblr.com/post/139774965871/so-you-want-to-build-a-generator), [Textbook, chapter 1, section 1.5](https://www.pcgbook.com/chapter01.pdf))
- `8` `TAX-3` **Choose online or offline generation on purpose, and budget for what it costs.** Online generation gives endless and player-adapted variation, but it must be very fast, take a predictable time and give a predictable quality; offline generation runs during development, so it can take far longer. ([Togelius et al., 2011](https://julian.togelius.com/Togelius2011Searchbased.pdf), [Textbook, chapter 1](https://www.pcgbook.com/chapter01.pdf))
- `6` `TAX-14` **When players create with a generator, let them shape the large forms and let the generator fill in the details, within limits that artists set.** In Townscaper the player places blocks, and the generator varies the small details, such as garden walls that appear only at the corners of houses or where colours change. Spore's rigblocks are parts that deform with handles: they sit between fixed models made by artists and a free sculpting tool, so that players get variety and the results keep the artists' quality. ([Thompson, How Townscaper Works](https://www.gamedeveloper.com/game-platforms/how-townscaper-works-a-story-four-games-in-the-making), [PC Gamer, Townscaper's developer on its 'radically casual' design](https://www.pcgamer.com/townscapers-developer-on-how-its-radically-casual-design-is-inspiring-a-new-wave-of-low-stress-builders-to-adapt-the-blueprint/), [Choy et al., Rigblocks](https://www.cs.cmu.edu/~ajw/s2007/0248-Rigblocks.pdf))
- `5` `TAX-11` **Decide how much bad luck a seed may deal: whether a run may be very hard or lost by chance, or the generator must adapt to the player.** FTL doesn't adapt: its enemies are tuned to what a player should have by each sector, and its developers accept that some runs are lost by chance. Ghost Ship accepts that Deep Rock Galactic's generators sometimes deal a "brutally unfair" mission, because the surprises and the wins against the odds are part of the fun. ([Craddock, The Making of FTL, chapter 4](https://episodiccontentmag.com/2015/08/10/anything-but-sports-the-making-of-ftl-chapter-4-of-4/), [Pedersen, The Beginning of The Endgame](https://steamcommunity.com/games/DeepRockGalactic/announcements/detail/3033663093810259961))
- `5` `TAX-15` **Build the generator on the game's own representations and operations, so that generated content behaves like everything else in the game.** Deep Rock Galactic carves its caves with the same drilling operation that players use to dig, so that generated and dug terrain look and behave the same. Shadows of Doubt builds everything on its grid of 1.8 m tiles, which serves pathfinding, drawing and generation, and the doors between its generated rooms also serve as portals for deciding what to draw. ([PCGamesN, 2018](https://www.pcgamesn.com/deep-rock-galactic/deep-rock-galactic-unreal-engine-4), [Jefferies, DevBlog 13](https://colepowered.com/shadows-of-doubt-devblog-13-creating-procedural-interiors/), [Jefferies, DevBlog 22](https://colepowered.com/shadows-of-doubt-devblog-22-doors-galore/))

### Generate and test

- `8` `TAX-4` **Put a limit on every generate-and-test loop.** When valid results are rare or the constraints are many, the loop can run forever: cap the tries and keep a fallback, rank candidates instead of only rejecting them, or move to a constraint solver or a more conservative generator. ([Compton, So you want to build a generator…](https://galaxykate0.tumblr.com/post/139774965871/so-you-want-to-build-a-generator), [Compton, Practical Procedural Generation for Everyone](https://www.youtube.com/watch?v=WumyfLEa6bU), [Togelius et al., 2011](https://julian.togelius.com/Togelius2011Searchbased.pdf))
- `5` `TAX-5` **When you can't yet test quality in code, curate seeds.** Generate many results offline, keep the seeds of the good ones, and ship only those; this needs a [deterministic generator](randomness.md). ([Compton, Practical Procedural Generation for Everyone](https://www.youtube.com/watch?v=WumyfLEa6bU))

### Judging the output

- `8` `TAX-6` **Aim for perceptual differentiation, not only mathematical uniqueness.** Players must see that each result differs from the last: millions of mathematically unique outputs can still look like the same bowl of oatmeal. ([Compton, So you want to build a generator…](https://galaxykate0.tumblr.com/post/139774965871/so-you-want-to-build-a-generator), [Textbook, chapter 1, section 1.5](https://www.pcgbook.com/chapter01.pdf))
- `7` `TAX-7` **Measure the expressive range before you ship, and again after you change the generator.** Generate a large batch, score each result on a few metrics and plot them, to find biases and gaps that single samples hide. ([Smith and Whitehead, 2010](https://dl.acm.org/doi/pdf/10.1145/1814256.1814260), [Textbook, chapter 12](https://www.pcgbook.com/chapter12.pdf))

### Pipelines of passes

- `6` `TAX-9` **Build debug switches that show the result of every step of generation and every try of a search, and keep them off in normal builds.** Rare cases are where generators break: Brogue's inspection switches draw each stage of a level and wait for a key, and NetHack's debug build prints every depth it tries for each special level. Walker says rare edge cases were the hardest problem and needed a lot of testing. ([Brogue CE 1.15.1, Architect.c](https://github.com/tmewett/BrogueCE/blob/v1.15.1/src/brogue/Architect.c), [NetHack 5.0.0, dungeon.c](https://github.com/NetHack/NetHack/blob/NetHack-5.0.0_Released/src/dungeon.c), [Smith, Interview with Brian Walker](https://www.rockpapershotgun.com/how-do-roguelikes-generate-levels))
- `5` `TAX-8` **When other code can change your list of passes, give every pass a stable name, and find passes by name, not by position.** Mods or later systems may already have added, removed or moved passes, so a counted index can point at the wrong one; tModLoader lists Terraria's passes by name for this reason. ([tModLoader wiki, Vanilla World Generation Steps](https://github.com/tModLoader/tModLoader/wiki/Vanilla-World-Generation-Steps))
- `5` `TAX-10` **Run generation scripts that others can write in a sandbox, with limits on memory and on the number of instructions.** NetHack 5.0 runs its Lua level scripts this way, so a script with an endless loop or a runaway table stops with an error instead of hanging the game or using all its memory. ([NetHack 5.0.0, nhlua.c](https://github.com/NetHack/NetHack/blob/NetHack-5.0.0_Released/src/nhlua.c))

### Settings and tuning

- `6` `TAX-12` **Keep the generator's numbers in named settings that mean what players expect, so that variants and presets come from one generator.** Rapid Brogue and Bullet Brogue are shorter games made from Brogue's generator by changing constants only. RimWorld's storytellers are one algorithm with different settings, and Factorio's presets, such as Rail world and Death world, are values of the same sliders; Factorio 0.17 replaced the water sliders "frequency" and "size", which confused even the developer, with "scale" and "coverage". ([Brogue CE 1.15.1, GlobalsRapidBrogue.c](https://github.com/tmewett/BrogueCE/blob/v1.15.1/src/variants/GlobalsRapidBrogue.c), [GlobalsBulletBrogue.c](https://github.com/tmewett/BrogueCE/blob/v1.15.1/src/variants/GlobalsBulletBrogue.c), [RimWorld Wiki, AI Storytellers](https://rimworldwiki.com/wiki/AI_Storytellers), [Factorio Wiki, Map generator: presets](https://wiki.factorio.com/Map_generator#Map_generation_presets), [TOGoS, Friday Facts #282](https://factorio.com/blog/post/fff-282))
- `5` `TAX-13` **Keep tuning the generator after release from what players report, and check each change with them.** Dead Cells' developers kept tuning the length and the maze-like shape of each biome, several times at players' suggestion. Valve halved the distance at which Left 4 Dead's Infected spawn in finales, then asked players in a poll, who preferred the change 4 to 1. Gearbox says that Borderlands 3's legendary guns dropped too often, which made them and other loot feel less special. ([Dead Cells, patch notes, update 6](https://deadcells.com/patchnotes/6), [update 11](https://deadcells.com/patchnotes/11), [update 18](https://deadcells.com/patchnotes/18), [Valve, July 15th Update](https://www.l4d.com/blog/post.php?id=5852), [Valve, July 29th Update](https://www.l4d.com/blog/post.php?id=5957), [2K, Gameplay Showcase](https://2k.com/games/borderlands/borderlands-4/news/gameplay-showcase/))

## How to check

- `9` [Expressive range analysis](https://dl.acm.org/doi/pdf/10.1145/1814256.1814260) (Smith and Whitehead, 2010): generate thousands of samples (the paper uses 10,000 levels), score each on two metrics, such as linearity and leniency, and plot a 2D histogram; repeat for each parameter setting and compare the plots. Checks `TAX-7`, and gives evidence for "Aim for perceptual differentiation, not only mathematical uniqueness".
- `8` [Simulation-based evaluation](https://www.pcgbook.com/chapter02.pdf) (textbook, chapter 2, section 2.4.2): an AI agent plays through each generated piece of content, for example to find a path from the start to the end; run it over many seeds. Checks `TAX-1`.

## Used in

| Example | Where it sits on the map | Source |
| --- | --- | --- |
| [The Binding of Isaac](../examples/the-binding-of-isaac/README.md) | Game space generated during play: necessary floors made by generate-and-test, retried until they have the right number of rooms and a boss room away from the start | [Boris the Brave, Dungeon Generation in Binding of Isaac](https://www.boristhebrave.com/2020/09/12/dungeon-generation-in-binding-of-isaac/) |
| [Caves of Qud](../examples/caves-of-qud/README.md) | Game space and game scenarios, created in two phases: world generation at the start of a game describes the zones, and each zone is fully built during play only when the player enters it (Developer, 2020) | [Grinblat and Bucklew, Warm Rocks for Cold Lizards](https://ceur-ws.org/Vol-2862/paper5.pdf) |
| [Diablo](../examples/diablo/README.md) | Game space generated online when the player enters a level, by constructive generators inside a generate-and-test loop that retries a whole level until it passes its checks (Analysis, 1.09) | [Boris the Brave, Diablo 1](https://www.boristhebrave.com/2019/07/14/dungeon-generation-in-diablo-1/) |
| [Elite](../examples/elite/README.md) | Game space generated on demand by a constructive, deterministic generator. With no test in code, the authors tried seeds by eye and threw away a galaxy that held a rude name (Developer, 1984) | [Spufford, Masters of their universe](https://www.theguardian.com/books/2003/oct/18/features.weekend) |
| [NetHack](../examples/nethack/README.md) | Game space generated during play, plus derived content: when a hero dies, the level can be saved as a bones file, which a later game loads in place of a new level a third of the time (Wiki, Developer, 5.0.0) | [NetHack Wiki, Bones](https://nethackwiki.com/wiki/Bones), [NetHack 5.0.0, bones.c](https://github.com/NetHack/NetHack/blob/NetHack-5.0.0_Released/src/bones.c) |
| [Dungeon Crawl Stone Soup](../examples/dungeon-crawl-stone-soup/README.md) | Game space made by generate and test: a level is built up to 50 times, and the last tries leave out random vaults (Developer, source code of 0.34.1) | [Stone Soup 0.34.1, dungeon.cc](https://github.com/crawl/crawl/blob/0.34.1/crawl-ref/source/dungeon.cc) |
| [Borderlands](../examples/borderlands/README.md) | Borderlands 3 has over a billion possible guns, but Gearbox says that past a threshold the number stops mattering, so it sought variety in how each manufacturer's guns play (Developer, 2019) | [GamesRadar+, 2019](https://www.gamesradar.com/does-borderlands-3-have-too-many-guns-we-definitely-reached-a-threshold-where-it-doesnt-matter-how-big-the-number-is/) |

## Tutorials and further reading

The [reading list](reading-list.md) collects the books, explainers, talks, papers and communities of the field.
