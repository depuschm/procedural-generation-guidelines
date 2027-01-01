<!-- rule-prefix: CAVE -->
# Caves

Scope: caves in 2D and 3D, part of the game space layer of the [Hendrikx pyramid](../../general/taxonomy.md): side-view caves under a surface, top-down cave levels, and tunnels and caverns in voxel worlds. It covers noise caves inside a density function, cellular automata, random walks and worm carvers, filling caves with water or lava, and checking that the player can reach them. The ground the caves cut into is in [terrain](../terrain/README.md), and the method of building both as one function of position is in [density functions](../../general/density-functions.md). Room-and-corridor levels are in [dungeons](../dungeons/README.md).

<!-- first -->
**Good to know first:** [Ask the neighbours](../../general/cellular-automata.md#cells-that-look-at-their-neighbours) and [A way that is always there](../dungeons/README.md#one-connected-space). The [learning paths](../../general/learning-paths.md) put all ideas in order.
<!-- /first -->

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

## Adopted references

- `8` [3D Cube World Level Generation](https://accidentalnoise.sourceforge.net/minecraftworlds.html) (Joshua Tippetts, Accidental Noise Library, 2011): **start here for noise caves.** Its cave section thresholds a one-octave ridged multifractal, perturbs it, multiplies it into the ground, and makes it grow with depth. Its 3D section intersects two ridged noises to get tunnels.
- `7` [Cellular Automata Method for Generating Random Cave-Like Levels](https://www.roguebasin.com/index.php/Cellular_Automata_Method_for_Generating_Random_Cave-Like_Levels) (RogueBasin): **start here for cave levels on a grid.** A random fill, then repeated smoothing with the 4-5 rule; the isolated cave problem and three fixes: tweaking the rules, flood fill, and blanking a horizontal strip.
- `7` [Cave](https://minecraft.wiki/w/Cave) (Minecraft Wiki): Minecraft Java Edition's noise caves (cheese, spaghetti and noodle caves, and noise pillars), its carver caves, and the aquifers that fill caves with water, lava or air, with the history since the 1.17 snapshots.
- `5` [Random Walk Cave Generation](https://www.roguebasin.com/index.php/Random_Walk_Cave_Generation) (RogueBasin): the drunkard's walk, which carves a level that is always fully connected.

## How it works

A noise cave is a place where a second field says "open" inside ground that is otherwise solid. Tippetts uses a ridged multifractal with a single octave: its ridges form thin, winding lines, and a threshold on it gives 2D tunnels. He multiplies this 0-or-1 mask into the ground, so the caves only remove rock. Near the surface such caves cut large holes, so he multiplies the cave shape by the cached terrain function, which grows with depth: entrances stay small and open into large caverns further down.

<div class="demo" data-demo="terrain-pipeline" data-step="8" data-steps="8-9" markdown>

[Interactive demo: a world from one function, steps 8 and 9, caves along ridges that grow with depth](../../demos/terrain-pipeline.html#step=8&steps=8-9)

</div>

In 3D, the same single ridged noise carves curved shells instead of tunnels. Tippetts' fix is two ridged noises with different seeds, each thresholded, and multiplied together, so that a cave opens only where both are open: along the lines where the two shells cross.

<div class="demo" data-demo="terrain-pipeline" data-step="13" data-steps="13-13" markdown>

[Interactive demo: a world from one function, step 13, tunnels from two ridged noises](../../demos/terrain-pipeline.html#step=13&steps=13-13)

</div>

Minecraft Java Edition has used noise caves since 1.18 as part of its base terrain: large cheese caves where the noise is high, long spaghetti caves and thin noodle caves along the edges between high and low noise, and stone pillars inside them. Carver caves are added afterwards as features, and aquifers decide what fills each open block ([Minecraft Wiki, Cave](https://minecraft.wiki/w/Cave)).

[Starbound](../../examples/starbound/README.md) builds side-view caves from several noises, each with one job: where along a layer a cave runs, how high its ceiling is, how low its floor is, and how much it tilts. Tall chambers come from the same method with other settings, and worm caves add the vertical links. Each noise is sampled around a circle as long as the world is wide, so the caves wrap around the planet without a seam.

<div class="demo" data-demo="karst-caves" data-step="8" data-steps="1-9" markdown>

[Interactive demo: caves from noises with one job each, steps 1 to 9](../../demos/karst-caves.html#step=8&steps=1-9)

</div>

Cellular automata and walkers work on a grid and look at neighbours, so they are explicit methods. A cellular automaton starts from random walls (about 45 percent) and repeatedly makes each cell more like its neighbours, which leaves smooth cave shapes but often isolated pockets. A random walk carves a path cell by cell, so everything it opens is connected. Worm carvers, often called "Perlin worms", move a sphere along a path that noise steers, and carve a long tunnel where it passes. Minecraft's carver caves work this way ([Zucconi, The World Generation of Minecraft](https://www.alanzucconi.com/2022/06/05/minecraft-world-generation/)).

<div class="demo" data-demo="cellular-automata" data-step="4" data-steps="1-7" markdown>

[Interactive demo: caves from cellular automata, steps 1 to 7](../../demos/cellular-automata.html#step=4&steps=1-7)

</div>

A walker doesn't stop at the border of a chunk (one of the squares in which a large world is made). Vintage Story therefore lets every chunk run all the walks that could reach it, each with the same random numbers, and dig only the part that lies inside itself. The chunks can then be made in any order ([GenPartial.cs](https://github.com/anegostudios/vsessentialsmod/blob/06673b67318e002332b6aa8b3d0308f11d2aba99/Systems/WorldGen/Standard/GenPartial.cs)).

<div class="demo" data-demo="caves-across-chunks" data-step="6" data-steps="3-10" markdown>

[Interactive demo: tunnels that cross chunk borders, steps 3 to 10](../../demos/caves-across-chunks.html#step=6&steps=3-10)

</div>

Deep Rock Galactic builds its caves from hand-made room templates instead: each template is a cluster of simple volumes, such as spheres, half spheres and planes, which the generator warps, mirrors and overlaps, carves out of solid rock with the same operation that players dig with, and roughens with the biome's noise ([Ghost Ship, Cave generation](https://steamcommunity.com/games/DeepRockGalactic/announcements/detail/4593196713081471259), [PCGamesN, 2018](https://www.pcgamesn.com/deep-rock-galactic/deep-rock-galactic-unreal-engine-4)).

<div class="demo" data-demo="drg-caves" data-step="4" data-steps="3-8" markdown>

[Interactive demo: caves from templates of spheres, steps 3 to 8](../../demos/drg-caves.html#step=4&steps=3-8)

</div>

**Side caves away from the way through.** [Barotrauma](../../examples/barotrauma/README.md) plans its tunnels first and gives each side cave the nearest point that is still far enough from all of them. To find it, the generator works out the distance to the nearest tunnel for a grid of points, and does so again after every cave. Only then is the ground made ([Level.cs](https://github.com/FakeFishGames/Barotrauma/blob/421399c809e4c56ee7ceb0427ab2c6eb1796152a/Barotrauma/BarotraumaShared/SharedSource/Map/Levels/Level.cs)).

<div class="demo" data-demo="passage-first" data-step="4" data-steps="3-6" markdown>

[Interactive demo: places for side caves, steps 3 to 6](../../demos/passage-first.html#step=4&steps=3-6)

</div>

**Signs on the surface.** The land can tell players where it is hollow. In [Hytale](../../examples/hytale/README.md), when the second generator places a dark ash tree, it looks for empty blocks below the ground, so the tree stands only above a cave ([The Future of World Generation](https://hytale.com/news/2026/1/the-future-of-world-generation)). In the demo, such a tree makes a shaft more than twice as likely to meet a cave, although about half of the caves still have no sign.

<div class="demo" data-demo="look-before-you-place" data-step="7" data-steps="6-10" markdown>

[Interactive demo: things that look before they stand, steps 6 to 10](../../demos/look-before-you-place.html#step=7&steps=6-10)

</div>

Whoever can dig needs no promise of an open way ([`TAX-34`](../../general/taxonomy.md#TAX-34)). In [Deep Rock Galactic: Survivor](../../examples/deep-rock-galactic-survivor/README.md) the ground is mended until it hangs together, and then rock is laid on it wherever a second noise says so ([Boll, December 2026](https://80.lv/articles/how-deep-rock-galactic-survivor-s-levels-were-designed-around-mining), [`CAVE-6`](#CAVE-6)). In the demo a mole digs its way through:

<div class="demo" data-demo="a-cave-that-lets-you-dig" data-step="4" data-steps="3-8" markdown>

[Interactive demo: a cave that lets you dig, steps 3 to 8](../../demos/a-cave-that-lets-you-dig.html#step=4&steps=3-8)

</div>

[Another demo](../../demos/a-bucket-of-oats-and-a-shovel.html#step=4) compares this with the usual test on snowed-in islands. With snow on 35% of the land the test throws 2.4 islands away for each one that it keeps, and many of them lacked a single block.

## Techniques

| Technique | What it does | Good for | Source |
| --- | --- | --- | --- |
| Thresholded ridged noise | Opens space where a one-octave ridged multifractal is above a threshold | 2D tunnels inside density terrain | [Tippetts, 3D Cube World Level Generation](https://accidentalnoise.sourceforge.net/minecraftworlds.html) |
| Two intersecting ridged noises | Opens space only where two independent ridged noises are both above their thresholds | 3D tunnels that are not sheets | [Tippetts, 3D Cube World Level Generation](https://accidentalnoise.sourceforge.net/minecraftworlds.html) |
| Depth attenuation | Multiplies the cave field by a value that grows with depth | Small entrances and large caverns deep down | [Tippetts, 3D Cube World Level Generation](https://accidentalnoise.sourceforge.net/minecraftworlds.html) |
| Cheese, spaghetti and noodle caves | Open large pockets where 3D noise is high, and tunnels along the edges between high and low noise | Varied caves computed with the base terrain | [Minecraft Wiki, Cave](https://minecraft.wiki/w/Cave), [Minecraft Wiki, World generation](https://minecraft.wiki/w/World_generation) |
| Cellular automata | Fills a grid at random, then smooths it: a cell becomes wall when at least 5 cells of its 3×3 area are walls | Natural-looking cave levels on a bounded grid | [RogueBasin, Cellular Automata Method](https://www.roguebasin.com/index.php/Cellular_Automata_Method_for_Generating_Random_Cave-Like_Levels) |
| Random walk (drunkard's walk) | A walker moves at random and turns every cell it visits into floor | Levels that must be fully connected | [RogueBasin, Random Walk Cave Generation](https://www.roguebasin.com/index.php/Random_Walk_Cave_Generation) |
| Worm carvers ("Perlin worms") | A sphere moves in gently changing directions and carves a tunnel along its path | Long tunnels with branches and rooms | [Zucconi, The World Generation of Minecraft](https://www.alanzucconi.com/2022/06/05/minecraft-world-generation/), [Minecraft Wiki, Cave](https://minecraft.wiki/w/Cave), [libnoise, Perlin worms](https://libnoise.sourceforge.net/examples/worms/index.html) |
| Aquifers | Decide for each open block whether it holds water, lava or air, and put stone between fluids at different levels | Underground lakes and lava pools without fluid leaking between them | [Minecraft Wiki, Cave](https://minecraft.wiki/w/Cave) |
| Flood fill | Marks every cell that can be reached from a start cell | Finding isolated pockets and checking reachability | [Red Blob Games, Introduction to A*](https://www.redblobgames.com/pathfinding/a-star/introduction.html), [RogueBasin, Cellular Automata Method](https://www.roguebasin.com/index.php/Cellular_Automata_Method_for_Generating_Random_Cave-Like_Levels) |

## Key rules

### Shape

- `6` `CAVE-1` **Compute caves as a separate mask and apply it to the finished ground, for example by multiplying the ground with a 0-or-1 cave field, so that the caves only remove rock.** Cave settings can then be tuned without moving the surface. ([Tippetts, 3D Cube World Level Generation](https://accidentalnoise.sourceforge.net/minecraftworlds.html))
- `6` `CAVE-2` **Scale cave size with depth, so that entrances near the surface stay small and caverns open up deeper down.** Without this, caves cut large holes out of the surface. ([Tippetts, 3D Cube World Level Generation](https://accidentalnoise.sourceforge.net/minecraftworlds.html))
- `6` `CAVE-3` **In 3D, open tunnels only where two independent ridged noises both pass their thresholds; one ridged noise carves curved shells.** Give the two noises different seeds. ([Tippetts, 3D Cube World Level Generation](https://accidentalnoise.sourceforge.net/minecraftworlds.html))
- `4` `CAVE-4` **Perturb cave noise along more than one axis.** Perturbing only along x leaves occasional smooth, unnatural tunnels in the x direction. ([Tippetts, 3D Cube World Level Generation](https://accidentalnoise.sourceforge.net/minecraftworlds.html))

### Choosing a method

- `5` `CAVE-5` **Use noise caves when chunks must be generated independently, and walkers or cellular automata on a bounded area when you need control over connectivity.** Noise caves are computed with the base terrain, point by point; cellular automata need their neighbours, and a single random walk guarantees a connected level. Minecraft combines noise caves with carvers. A walker can still cross chunks that are made one at a time if each chunk replays every walk in range, as in Vintage Story; the price is that each walk is run many times. In Galak-Z one automaton for a whole level looked right, but nothing could be placed in it by a program. The game kept it for single rooms, which people then finish. ([Vintage Story, GenPartial.cs](https://github.com/anegostudios/vsessentialsmod/blob/06673b67318e002332b6aa8b3d0308f11d2aba99/Systems/WorldGen/Standard/GenPartial.cs), [Minecraft Wiki, Cave](https://minecraft.wiki/w/Cave), [RogueBasin, Random Walk Cave Generation](https://www.roguebasin.com/index.php/Random_Walk_Cave_Generation), [RogueBasin, Cellular Automata Method](https://www.roguebasin.com/index.php/Cellular_Automata_Method_for_Generating_Random_Cave-Like_Levels), [Galak-Z, Aikman, GDC 2015](https://www.youtube.com/watch?v=38xLmlomvyE))

### Connectivity

- `8` `CAVE-6` **Check that every area the player must reach is connected, with a flood fill from the start or the entrance, and fill, connect or regenerate what it does not reach.** Cellular automata often leave isolated pockets, which can block the player's progress. The general principle is in [`TAX-1`](../../general/taxonomy.md#TAX-1), and [dungeons](../dungeons/README.md) has the same check for room levels. ([RogueBasin, Cellular Automata Method](https://www.roguebasin.com/index.php/Cellular_Automata_Method_for_Generating_Random_Cave-Like_Levels), [Red Blob Games, Introduction to A*](https://www.redblobgames.com/pathfinding/a-star/introduction.html))
- `5` `CAVE-7` **For natural-looking cave levels, keep the largest connected region, fill in the rest, and regenerate when that region covers too little of the map, instead of joining regions with corridors.** Joined regions tend to look unnatural, and on large maps retrying until there is no isolated region almost never succeeds. Limit the retries, as in [`TAX-4`](../../general/taxonomy.md#TAX-4). ([RogueBasin, Cellular Automata Method](https://www.roguebasin.com/index.php/Cellular_Automata_Method_for_Generating_Random_Cave-Like_Levels))

### Filling caves

- `5` `CAVE-9` **Mark what lies below with something that grows only above it, so that players can learn to read the surface.** Hytale's dark ash trees look for empty blocks under the ground when they are placed, and stand above caves with special resources; the studio wants players to learn the sign. Minecraft's azalea trees "subtly indicate the presence of lush caves below", with roots that reach down to the cave. ([Hytale, The Future of World Generation](https://hytale.com/news/2026/1/the-future-of-world-generation), [Minecraft.net, Rooted Dirt, 2022](https://www.minecraft.net/en-us/article/block-week--rooted-dirt), [Minecraft Wiki, Azalea tree](https://minecraft.wiki/w/Azalea_tree))
- `5` `CAVE-8` **Decide what fills each open space, such as air, water or lava, in its own step after the caves are shaped, and keep solid barriers between bodies of fluid with different levels.** Minecraft's aquifers do this for every non-solid block and add stone rims where two fluid bodies meet. ([Minecraft Wiki, Cave](https://minecraft.wiki/w/Cave))

## How to check

- `8` [Breadth First Search](https://www.redblobgames.com/pathfinding/a-star/introduction.html) (Red Blob Games): a flood fill from the start marks every reachable cell; compare it with the cells that must be reachable, in a test that runs over many seeds. Checks `CAVE-6`.

## Used in

| Example | How it generates this content | Source |
| --- | --- | --- |
| [Minecraft](../../examples/minecraft/README.md) | Java Edition 1.18 and later: cheese, spaghetti and noodle noise caves are part of the base terrain, carver caves and canyons are added afterwards, and aquifers fill caves with water, lava or air | [Minecraft Wiki, Cave](https://minecraft.wiki/w/Cave) |
| [Terraria](../../examples/terraria/README.md) | Cave passes in a fixed order: Small Holes (some filled with water or lava by depth), Dirt Layer Caves, Rock Layer Caves (larger) and Surface Caves (straight or zigzag tunnels); described from the 1.4.4.9 source | [Terraria Wiki, World generation](https://terraria.wiki.gg/wiki/World_generation) |
| [Diablo](../../examples/diablo/README.md) | The Caves stage glues rough-edged blocks together and erodes the walls, then starts again unless the level has at least 600 floor cells and a flood fill from one floor cell reaches all the others (Analysis, 1.09) | [Boris the Brave, Diablo 1](https://www.boristhebrave.com/2019/07/14/dungeon-generation-in-diablo-1/), [Devilution, drlg_l3.cpp](https://github.com/diasurgical/devilution/blob/master/Source/drlg_l3.cpp) |
| [Starbound](../../examples/starbound/README.md) | "Karst" caves: cave layers at a minimum spacing, with one Perlin noise for where each cave runs, one for its ceiling, a flatter one for its floor and a slow one that tilts it, then tall chambers and worm caves for the connections (Developer, 2014) | [Chucklefish, October 27th – Caves](https://playstarbound.com/october-27th-caves/) |
| [Deep Rock Galactic](../../examples/deep-rock-galactic/README.md) | Each room is a hand-made template of intersecting spheres, half spheres and planes, carved from solid rock and roughened by the biome's noise only between the template's outer and inner boundaries; tunnels join the rooms at their exits (Developer, 2024) | [Ghost Ship, Cave generation (2024)](https://steamcommunity.com/games/DeepRockGalactic/announcements/detail/4593196713081471259) |
| [Delver](../../examples/delver/README.md) | Digs cave rooms with a random walk, raises and sinks the floor with the distance from the walls, and in 60% of them runs a second walk that turns the rock it crosses into lava or a deeper drop | [Delver Engine, CaveRoom.java](https://github.com/Interrupt/delverengine/blob/master/core/src/main/java/com/interrupt/dungeoneer/generator/rooms/CaveRoom.java) |
| [Veloren](../../examples/veloren/README.md) | Builds caves as a network of curved tunnels on five levels, between nodes at hashed positions in large cells, and chooses a cave biome for each part by humidity, temperature, depth and minerals | [Veloren 0.18.0, layer/cave.rs](https://gitlab.com/veloren/veloren/-/blob/v0.18.0/world/src/layer/cave.rs) |
| [Screeps](../../examples/screeps/README.md) | Checks every new room with a flood fill over its open cells, builds it again when they aren't all connected, and switches to another terrain type after 100 failures | [Screeps backend, map.js](https://github.com/screeps/backend-local/blob/723767a450f245e67f2ebff39fe4d98a6ff8fbc9/lib/cli/map.js) |
| [Luanti](../../examples/luanti/README.md) | Carves tunnels where the ridges of two 3D noises meet, fades in large caverns with depth, and adds random-walk caves that reach into neighbouring chunks | [Luanti 5.18.1, cavegen.cpp](https://github.com/luanti-org/luanti/blob/5.18.1/src/mapgen/cavegen.cpp) |
| [Obsidian](../../examples/obsidian/README.md) | Shapes cave rooms in Doom levels with a cellular automaton | [Obsidian v21, automata.lua](https://github.com/GTD-Carthage/Obsidian-Content/blob/Obsidian-v21-20251226/scripts/automata.lua) |
| [HyperRogue](../../examples/hyperrogue/README.md) | Fills the Living Cave's cells with wall 55% of the time, then reshapes them during play with a majority rule | [HyperRogue v13.1p, landgen.cpp](https://github.com/zenorogue/hyperrogue/blob/v13.1p/landgen.cpp), [HyperRogue v13.1p, complex.cpp](https://github.com/zenorogue/hyperrogue/blob/v13.1p/complex.cpp) |
| [Tales of Maj'Eyal](../../examples/tales-of-maj-eyal/README.md) | The Cavern generator thresholds noise, keeps the largest connected open area, and starts again when it has fewer than 900 cells | [ToME 1.7.6 source](https://te4.org/dl/t-engine/t-engine4-src-1.7.6-nomusic.tar.bz2) |
| [Hytale](../../examples/hytale/README.md) | V1, format of 0.8.3: each zone names a set of cave types. A cave starts at a scattered entrance point, by default 80 blocks below the surface, and grows from node to child node, each a cylinder, pipe, ellipsoid, distorted shape or prefab (Official data). No source found describes the caves of V2 | [CaveTypes](https://docs.hytale.com/assets/worldgen/cavetypes/), [CaveNodes](https://docs.hytale.com/assets/worldgen/cavenodes/) |
| [Dwarf Fortress](../../examples/dwarf-fortress/README.md) | Adds layers of caverns and magma below the rock layers of the finished world, just before a last check of the world against the player's settings (Developer, Wiki) | [Adams, Q&A (2019)](https://www.gamedeveloper.com/design/q-a-dissecting-the-development-of-i-dwarf-fortress-i-with-creator-tarn-adams), [Advanced world generation](https://dwarffortresswiki.org/index.php/Advanced_world_generation) |
| [KeeperRL](../../examples/keeperrl/README.md) | Digs until everything is connected: path search joins random pairs of open squares, with rock dearer than open ground, then a flood fill finds the next square it can't reach and joins that too (Developer: source code) | [level_maker.cpp](https://github.com/miki151/keeperrl/blob/1_0_hotfix_19/level_maker.cpp) |
| [No Man's Sky](../../examples/no-mans-sky/README.md) | Removes density along "Perlin worms" after the terrain has been filled with 3D noise (Analysis of a talk) | [Notes on McKendrick's talk](https://www.jianshu.com/p/ea0fbd7abd6d) |
| [RimWorld](../../examples/rimworld/README.md) | Caves form on half of the mountainous local maps and on a quarter of those with large hills, sometimes with dormant insect hives (Wiki) | [RimWorld Wiki, World generation: Generation process](https://rimworldwiki.com/wiki/World_generation#Generation_process) |
| [Rust](../../examples/rust/README.md) | Natural caves are hand-made pieces that the map generator places (Developer) | [Devblog 138](https://rust.facepunch.com/news/devblog-138) |
| [Mindustry](../../examples/mindustry/README.md) | Clean-up of the open ground: a median filter removes single odd tiles, and a flood fill from the start turns every open tile it can't reach into wall (Developer: source code) | [BasicGenerator.java](https://github.com/Anuken/Mindustry/blob/v160.8/core/src/mindustry/maps/generators/BasicGenerator.java) |
| [Vintage Story](../../examples/vintage-story/README.md) | A walker digs each cave in 109 to 144 steps with branches and shafts. Each chunk column replays the caves of all columns up to 5 away and digs only its own part. Below height 12 the caves fill with basalt or lava (Developer: source code, 1.22.7) | [GenCaves.cs](https://github.com/anegostudios/vsessentialsmod/blob/06673b67318e002332b6aa8b3d0308f11d2aba99/Systems/WorldGen/Standard/ChunkGen/3.GenCaves/GenCaves.cs), [GenPartial.cs](https://github.com/anegostudios/vsessentialsmod/blob/06673b67318e002332b6aa8b3d0308f11d2aba99/Systems/WorldGen/Standard/GenPartial.cs) |
| [Battle for Wesnoth](../../examples/battle-for-wesnoth/README.md) | A Lua generator for some campaign maps grows chambers by random spread and digs passages between them as cheapest paths; the map's author lists the chambers, their chances and their links (Developer: source code, 1.21.0-dev) | [cave_map_generator.lua](https://github.com/wesnoth/wesnoth/blob/de1a76fbda1d9df8b3aed05abb1c7a55eedc7df1/data/lua/cave_map_generator.lua), [4_Gathering_Materials.cfg](https://github.com/wesnoth/wesnoth/blob/de1a76fbda1d9df8b3aed05abb1c7a55eedc7df1/data/campaigns/Sceptre_of_Fire/scenarios/4_Gathering_Materials.cfg) |
| [Barotrauma](../../examples/barotrauma/README.md) | How caves for divers sit beside a path for a submarine: each cave goes to the point on a distance field that is closest to the tunnels but far enough away, a jagged line from midpoint displacement and two to four branches shape it, and a straight passage joins it to the nearest tunnel (Developer: source code, 1.15.41.0) | [Level.cs](https://github.com/FakeFishGames/Barotrauma/blob/421399c809e4c56ee7ceb0427ab2c6eb1796152a/Barotrauma/BarotraumaShared/SharedSource/Map/Levels/Level.cs), [CaveGenerationParams.cs](https://github.com/FakeFishGames/Barotrauma/blob/421399c809e4c56ee7ceb0427ab2c6eb1796152a/Barotrauma/BarotraumaShared/SharedSource/Map/Levels/CaveGenerationParams.cs) |
| [The Riftbreaker](../../examples/the-riftbreaker/README.md) | Crystal Caverns: tiles filled with rock that players can dig, opened by black and white masks drawn and turned at random, with a second kind of mask for skylights (Developer, 2023) | [Tiles for the Caverns, 2023](https://steamcommunity.com/games/780310/announcements/detail/3695806473537025152) |
| [Procgen Benchmark](../../examples/procgen-benchmark/README.md) (CaveFlyer) | A cellular automaton, the largest area, and only the surroundings of the shortest route from start to goal, which is opened again after every further round of smoothing (Developer, source code, 2019 to 2026) | [caveflyer.cpp](https://github.com/openai/procgen/blob/37b521dbb530f0734fd82f72d921f5e0e715c0d1/procgen/src/games/caveflyer.cpp), [roomgen.cpp](https://github.com/openai/procgen/blob/37b521dbb530f0734fd82f72d921f5e0e715c0d1/procgen/src/roomgen.cpp) |
| [Crafter](../../examples/crafter/README.md) | Seen from above: caves where one noise passes a threshold deep inside a mountain, and tunnels where a fine noise with stretched coordinates does, once along each axis. Nothing joins them, because the player can dig (Developer: source code, version 1.8.3) | [worldgen.py](https://github.com/danijar/crafter/blob/e04542a2159f1aad3d4c5ad52e8185717380ee3a/crafter/worldgen.py) |
| [Mother Machine](../../examples/mother-machine/README.md) | Caves from chunks whose outline people draw as a flat line; Houdini turns it into rock for every biome in advance, and Unreal's PCG adds plants (Developer, 2025) | [Kristmann, The Art of Chaos](https://steamcommunity.com/games/1555980/announcements/detail/655941948402566461) |
| [Core Keeper](../../examples/core-keeper/README.md) | Seen from above: walls, tunnels, chambers and pits from thresholds on one type of noise, computed on the graphics card since 1.0 as one pixel for each tile, with a setting for each kind of opening (Developer, Official data) | [Mod SDK changelog, 1.0](https://modding.corekeepergame.com/changelog/mod-sdk-changelog/1.0), [KYORA blog #02](https://chucklefish.org/blog/kyora-development-blog-02/) |
| [Watabou's Procgen Arcana](../../examples/procgen-arcana/README.md) | Cave/Glade 2.0.2 grows areas on hidden hexagons, joins them by door cells, shrinks some to corridors, then bends the outline until the grid is gone; drawn with trees, the same map is a glade (Analysis; Developer) | [Boris the Brave, 2023](https://www.boristhebrave.com/2023/11/19/how-does-cave-glade-generator-work/), [Cave/Glade](https://watabou.github.io/cave.html) |
| [Astroneer](../../examples/astroneer/README.md) | Several layers of caves, a mantle and a core, each built like a surface biome with noise, plants and resources of its own; caverns open up further down (Developer, one planet before 1.0) | [Vlog 032](https://www.youtube.com/watch?v=3qwptlfZTes) |
| [Galak-Z](../../examples/galak-z/README.md) | Grows small cave rooms with a cellular automaton, lets artists paint over them in layers, and hides the squares of the grid behind ready-made rocks along the edges; one automaton for a whole level looked right but couldn't be filled (Developer: talks, 2014 and 2015) | [Aikman, Unite 2014](https://www.youtube.com/watch?v=ySTpjT6JYFU), [Aikman, GDC 2015](https://www.youtube.com/watch?v=38xLmlomvyE) |
| [Tears of the Kingdom](../../examples/tears-of-the-kingdom/README.md) | More than 200 caves shaped by hand for play; a program adds the detail on ceilings and walls and leaves the ground of the main way alone (Developer, reported) | [Famitsu, caves, August 2024](https://www.famitsu.com/article/202408/15204) |
| [Rescue on Fractalus!](../../examples/rescue-on-fractalus/README.md) | Its follow-up The Eidolon (1985) turns the same fractal mountains over to make the walls and ceilings of a maze of caves (Developer) | [Zzap!64, February 1986](https://archive.org/stream/zzapp_64_issue_010_600dpi/Zzap640010Hi_djvu.txt), [Fox, Electron Dance](https://www.electrondance.com/changing-lives-david-fox-part-1/) |
| [Deep Rock Galactic: Survivor](../../examples/deep-rock-galactic-survivor/README.md) | Flat caves as a plateau over an abyss: noise with a bias towards the borders, small islands removed and tiny holes filled, rock from a second noise and worn by an erosion pass, all of it on a grid of blocks that can be dug (Developer, 2026) | [Boll, 80.lv, December 2026](https://80.lv/articles/how-deep-rock-galactic-survivor-s-levels-were-designed-around-mining) |
| [A Valley Without Wind](../../examples/a-valley-without-wind/README.md) (Arcen Games) | Seen from the side: caves by many small diggers after a recipe by Noel Berry, with other numbers for each kind of region, open to rolling hills, with poisoned water in the pits that nobody can climb out of (Developer, 2011 and 2013) | [June 2011](https://christophermpark.blogspot.com/2011/06/valley-without-wind-alpha-12-side-view.html), [Berry, The Caves](https://noelberry.ca/posts/thecaves/) |
| [Subnautica](../../examples/subnautica/README.md#from-a-generator-to-one-sea) | Generated caves in early 2014, then caves by level designers in a volume; players could dig until January 2017 (Developer; the date for the PC is Observed) | [Unknown Worlds, January 2014](https://unknownworlds.com/en/news/subnautica-concept-art-cave-thing), [Flayra, May 2016](https://forums.unknownworlds.com/discussion/142291/no-more-terraformer-digging) |

## Tutorials and further reading

- `6` [The World Generation of Minecraft](https://www.alanzucconi.com/2022/06/05/minecraft-world-generation/) (Alan Zucconi, 2022) (Analysis): Minecraft's carver caves as "Perlin worms", and the 1.18 noise caves as thresholds on 3D noise.
- `5` [Example: Perlin worms](https://libnoise.sourceforge.net/examples/worms/index.html) (libnoise): animated worms whose segment angles come from noise sampled along a line, the steering idea behind worm carvers.
