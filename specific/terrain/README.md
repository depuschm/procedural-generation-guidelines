<!-- rule-prefix: TERR -->
# Terrain

Scope: the ground of the game space layer of the [Hendrikx pyramid](../../general/taxonomy.md): heightmaps for top-down and 3D worlds, side-view 2D terrain, and 3D voxel or density terrain, with biomes, chunks and erosion. Caves are in [caves](../caves/README.md). Building terrain as one function of position, and the passes that follow it, is in [density functions](../../general/density-functions.md). Octaves, ridged noise and domain warping are in [noise](../../general/noise.md). Whole planets, their grids on the sphere and precision at planetary scale are in [space](../space/README.md). Meshing voxel and density terrain is in [meshes and models](../meshes/README.md).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

## Adopted references

- `9` [Polygonal Map Generation for Games](https://theory.stanford.edu/~amitp/game-programming/polygon-map-generation/) (Amit Patel, 2010): islands on Voronoi polygons. Elevation is the distance from the coast, then redistributed; rivers are added; moisture falls off with the distance from fresh water; biomes come from an adapted Whittaker diagram. Its gameplay constraints came partly from Realm of the Mad God.
- `8` [Making maps with noise functions](https://www.redblobgames.com/maps/terrain-from-noise/) (Amit Patel, Red Blob Games, 2015, updated until 2022): **start here for heightmaps.** Interactive: noise as elevation, frequency and octaves, redistribution with a power, water level, biomes from elevation and moisture, islands, ridges, terraces, wraparound and infinite maps, and the limits of the approach.
- `8` [3D Cube World Level Generation](https://accidentalnoise.sourceforge.net/minecraftworlds.html) (Joshua Tippetts, Accidental Noise Library, 2011): **start here for side-view and voxel terrain.** Terrain as one density function: why floating islands appear, how scaling y to 0 turns the function into a heightmap, how a little sideways turbulence brings overhangs back, and how low-frequency selectors switch between lowlands, highlands and mountains.
- `8` [Generating Complex Procedural Terrains Using the GPU](https://developer.nvidia.com/gpugems/gpugems3/part-i-geometry/chapter-1-generating-complex-procedural-terrains-using-gpu) (Ryan Geiss, GPU Gems 3, NVIDIA): smooth 3D density terrain with overhangs and caves, built from a ground plane, noise octaves, warping, floors, terraces and hand-placed flat spots, meshed with marching cubes.
- `7` [World generation](https://minecraft.wiki/w/World_generation) (Minecraft Wiki): a production generator step by step: chunks, 3D density, surface, carvers, and features limited to a 3×3 chunk area.

## How it works

A heightmap stores one number per column. Red Blob Games builds one from noise: noise at several frequencies is added up (octaves), raised to a power to flatten the valleys, cut at a water level, and combined with a second noise for moisture to choose biomes. Every position is computed on its own, so the map is fast, can be generated in parallel and can be infinite. The same article names the limits: places do not relate to each other, every part of the map feels the same, and there are no global features such as a river that runs from the highest peak to the sea.

A density function stores one value per point in space instead (per point of the plane, for side-view 2D terrain), and the ground is wherever the value passes a threshold. That allows overhangs, arches, caves and floating islands, which a heightmap cannot represent. Tippetts shows what goes wrong and how to fix it. If a fractal shifts the vertical coordinate differently at every height, rock floats in the air. Scaling the fractal's vertical input to 0 turns it into a 1D heightmap and removes the islands, and a small sideways turbulence brings back cliffs and overhangs. Varied land then comes from separate shapes for lowlands, highlands and mountains, chosen by one low-frequency fractal through selects with a falloff band.

<div class="demo" data-demo="terrain-pipeline" data-step="5" data-steps="4-7" markdown>

[Interactive demo: a world from one function, steps 4 to 7, from floating islands to a heightmap, overhangs and terrain types](../../demos/terrain-pipeline.html#step=5&steps=4-7)

</div>

Side-view worlds are often built as a stack of layers. A [Starbound](../../examples/starbound/README.md) planet runs from space through the atmosphere, the surface and three underground layers to the core. Each layer has its own biomes, and on most planets the underground layers are chosen apart from the surface biomes, so a few biomes and layers make many different planets.

<div class="demo" data-demo="starbound-layers" data-step="6" data-steps="2-7" markdown>

[Interactive demo: a planet in layers, steps 2 to 7](../../demos/starbound-layers.html#step=6&steps=2-7)

</div>

A map for several players must also be fair ([`TERR-15`](#TERR-15), [`TERR-16`](#TERR-16)). Freeciv scores every tile by what a city there could produce, totals the scores for each island before it gives out islands, and relaxes its threshold step by step until every player has a start; its fair islands generator instead copies one island for every player ([Freeciv 3.2.7, startpos.c](https://github.com/freeciv/freeciv/blob/R3_2_7/server/generator/startpos.c), [mapgen.c](https://github.com/freeciv/freeciv/blob/R3_2_7/server/generator/mapgen.c)):

<div class="demo" data-demo="freeciv-islands" data-step="12" data-steps="10-16" markdown>

[Interactive demo: fair islands and scored starts, as in Freeciv, steps 10 to 16](../../demos/freeciv-islands.html#step=12&steps=10-16)

</div>

The size of the map changes what fits on it ([`TERR-19`](#TERR-19)). [Rust](../../examples/rust/README.md) leaves the launch site and the excavator out of maps smaller than 3,500, the ring road out of maps smaller than 4,000 and the railway out of maps smaller than 4,250, and has prefab mountains only from 5,000 ([Transport Helicopter Update](https://rust.facepunch.com/news/transport-helicopter-update), [CCTV Update](https://rust.facepunch.com/news/cctv-update), [Zipline & Rail Update](https://rust.facepunch.com/news/zipline-update), [Modular Turrets (February 2020)](https://rust.facepunch.com/news/february-2020)).

<div class="demo" data-demo="rust-island" data-step="11" data-steps="8-11" data-hash="size=3750" markdown>

[Interactive demo: an island of 3,750 m, as in Rust, steps 8 to 11](../../demos/rust-island.html#step=11&steps=8-11&size=3750)

</div>

Large or infinite worlds are generated in chunks, such as Minecraft's columns of 16×16 blocks. A function of world position gives the same value on both sides of a chunk border, so seams appear only where something is local to a chunk: noise sampled in chunk coordinates, a pass that reads or writes across the border, or meshes of neighbouring chunks built at different levels of detail ([Minecraft Wiki, World generation](https://minecraft.wiki/w/World_generation), [Lengyel, Transvoxel](https://transvoxel.org/)).

What one chunk writes into its neighbours needs a rule too. Luanti generates each mapchunk with a border of one mapblock around it, so that trees and caves can reach across, and fills only the nodes that are still unset, so that what a neighbour wrote survives ([Luanti 5.18.1, mapgen.cpp](https://github.com/luanti-org/luanti/blob/5.18.1/src/mapgen/mapgen.cpp)):

<div class="demo" data-demo="luanti-mapchunk" data-step="13" data-steps="11-13" markdown>

[Interactive demo: a mapchunk and its neighbour, as in Luanti, steps 11 to 13](../../demos/luanti-mapchunk.html#step=13&steps=11-13)

</div>

Real landscapes are shaped by water. Particle-based hydraulic erosion drops many droplets on a heightmap; each slides downhill, exchanges sediment with the ground and slowly evaporates. Nick McDonald's implementation needs about 200,000 particles for a good result, which took 10 to 20 seconds. Because each droplet's path depends on the terrain around it, erosion is an explicit pass, not something a point function can compute ([McDonald, Simple Particle-Based Hydraulic Erosion](https://nickmcd.me/2020/04/10/simple-particle-based-hydraulic-erosion/)).

Rivers can also come from rainfall without moving any ground. Mapgen4 builds a tree of rivers on its triangle mesh, from each river's mouth at the coast uphill to its springs, then lets the rain on each triangle flow down the tree to the coast, adding up on the way; two rivers can join, but one never splits ([Patel, Mapgen4: river representation](https://simblob.blogspot.com/2018/10/mapgen4-river-representation.html)).

<div class="demo" data-demo="rainfall-and-rivers" data-step="8" data-steps="6-8" markdown>

[Interactive demo: rivers from rainfall, steps 6 to 8](../../demos/rainfall-and-rivers.html#step=8&steps=6-8)

</div>

## Techniques

| Technique | What it does | Good for | Source |
| --- | --- | --- | --- |
| Heightmap from noise octaves | Adds noise at several frequencies and amplitudes into one elevation per column | Top-down maps and 3D landscapes without overhangs | [Red Blob Games, Making maps with noise functions](https://www.redblobgames.com/maps/terrain-from-noise/) |
| Redistribution | Raises elevation to a power, or passes it through a curve | Flat valleys and steep peaks; a chosen share of land and water | [Red Blob Games, Making maps with noise functions](https://www.redblobgames.com/maps/terrain-from-noise/), [Patel, Polygonal Map Generation](https://theory.stanford.edu/~amitp/game-programming/polygon-map-generation/) |
| Terraces | Rounds elevation to a fixed number of levels | Stepped hills and plateaus | [Red Blob Games, Making maps with noise functions](https://www.redblobgames.com/maps/terrain-from-noise/), [Geiss, GPU Gems 3](https://developer.nvidia.com/gpugems/gpugems3/part-i-geometry/chapter-1-generating-complex-procedural-terrains-using-gpu) |
| Island shaping | Mixes elevation with a shape that falls off with the distance from the centre | Bounded maps surrounded by water | [Red Blob Games, Making maps with noise functions](https://www.redblobgames.com/maps/terrain-from-noise/) |
| Density terrain | Thresholds a vertical gradient that noise has perturbed | Overhangs, arches, caves and floating islands | [Tippetts, 3D Cube World Level Generation](https://accidentalnoise.sourceforge.net/minecraftworlds.html), [Geiss, GPU Gems 3](https://developer.nvidia.com/gpugems/gpugems3/part-i-geometry/chapter-1-generating-complex-procedural-terrains-using-gpu) |
| Heightmap inside a density function | Scales the vertical input of the shaping noise to 0 | Side-view and voxel terrain without floating islands | [Tippetts, 3D Cube World Level Generation](https://accidentalnoise.sourceforge.net/minecraftworlds.html), [Minecraft Wiki, Noise router](https://minecraft.wiki/w/Noise_router) |
| Terrain types chosen by a selector | A low-frequency noise picks between shapes, with a falloff band between them | Plains, hills and mountains in one world | [Tippetts, 3D Cube World Level Generation](https://accidentalnoise.sourceforge.net/minecraftworlds.html), [libnoise, Tutorial 5](https://libnoise.sourceforge.net/tutorials/tutorial5.html) |
| Biomes from elevation and moisture | Looks up the biome in a table indexed by two fields, after Whittaker | Biomes that do not form bands along contour lines | [Red Blob Games, Making maps with noise functions](https://www.redblobgames.com/maps/terrain-from-noise/), [Patel, Polygonal Map Generation](https://theory.stanford.edu/~amitp/game-programming/polygon-map-generation/) |
| Voronoi polygon map | Builds the map on irregular polygons, with elevation from the coast and moisture from rivers | Islands with rivers and coasts designed around gameplay | [Patel, Polygonal Map Generation](https://theory.stanford.edu/~amitp/game-programming/polygon-map-generation/) |
| Particle hydraulic erosion | Droplets run downhill, carrying and depositing sediment | Valleys, ridges and plateaus that look worn by water | [McDonald, Simple Particle-Based Hydraulic Erosion](https://nickmcd.me/2020/04/10/simple-particle-based-hydraulic-erosion/), [Lague, Hydraulic-Erosion](https://github.com/SebLague/Hydraulic-Erosion) |
| Transition cells | Stitch voxel meshes of different resolutions together | Level of detail without cracks at chunk borders | [Lengyel, Transvoxel](https://transvoxel.org/) |

## Key rules

### Heightmap or density

- `8` `TERR-1` **Choose between a heightmap and a density function early: a heightmap when the ground never needs overhangs, arches or caves, and a density function when it does.** A heightmap holds one height per column, so it cannot put ground above air. Minecraft uses 3D density for exactly this reason. ([Red Blob Games, Making maps with noise functions](https://www.redblobgames.com/maps/terrain-from-noise/), [Tippetts, 3D Cube World Level Generation](https://accidentalnoise.sourceforge.net/minecraftworlds.html), [Minecraft Wiki, World generation](https://minecraft.wiki/w/World_generation))
- `7` `TERR-2` **In a density function, let the large-scale shape vary only horizontally, by scaling the vertical input of the shaping noise to 0, and add vertical variation only as small, bounded turbulence.** Full vertical perturbation makes floating islands. A small sideways turbulence or a small vertical scale brings back cliffs and overhangs without them. ([Tippetts, 3D Cube World Level Generation](https://accidentalnoise.sourceforge.net/minecraftworlds.html), [Minecraft Wiki, Noise router](https://minecraft.wiki/w/Noise_router))

### Variety

- `7` `TERR-3` **Choose terrain types, such as plains, hills and mountains, with a low-frequency selector noise, and blend them with a falloff band, so that one world holds several kinds of land.** Endless miles of one pattern get boring and look unrealistic. ([Tippetts, 3D Cube World Level Generation](https://accidentalnoise.sourceforge.net/minecraftworlds.html), [libnoise, Tutorial 5](https://libnoise.sourceforge.net/tutorials/tutorial5.html))
- `7` `TERR-4` **Pick biomes from at least two independent fields, such as elevation (or temperature) and moisture, each from its own seed or offset.** With elevation alone, biomes form bands that follow the contour lines. ([Red Blob Games, Making maps with noise functions](https://www.redblobgames.com/maps/terrain-from-noise/), [Patel, Polygonal Map Generation](https://theory.stanford.edu/~amitp/game-programming/polygon-map-generation/))
- `6` `TERR-11` **Shape the terrain independently of the biomes, so that any biome can lie on any landform.** Since 1.18, Minecraft varies the terrain's shape and height independently from biomes, so a forest or a desert can sit on a hill without a special hill biome; from Beta 1.8 to 1.17, each biome set the height of its ground. ([Mojang, New World Generation in Java Available for Testing](https://www.minecraft.net/en-us/article/new-world-generation-java-available-testing))
- `6` `TERR-5` **Reshape elevation with a redistribution curve, such as a power, before you set the water level and the biomes.** A power above 1 pushes middle elevations down into flat valleys, and a lookup curve allows any profile. ([Red Blob Games, Making maps with noise functions](https://www.redblobgames.com/maps/terrain-from-noise/), [Patel, Polygonal Map Generation](https://theory.stanford.edu/~amitp/game-programming/polygon-map-generation/))
- `6` `TERR-13` **Make the start predictable and calm, and let resources, danger and the size of landforms grow with the distance from it.** Factorio guarantees a patch each of iron, copper, coal and stone near the spawn, makes ore patches bigger and richer and enemy bases bigger and more frequent further out, and since 2.0 swings between huge lakes and wide plains only far from the start. Space Age's Vulcanus has a starting area designed by hand to show which terrain holds which resource, and the seed only rotates and mirrors it. ([TOGoS, Friday Facts #258](https://factorio.com/blog/post/fff-258), [resource-autoplace.lua](https://github.com/wube/factorio-data/blob/master/core/lualib/resource-autoplace.lua), [base noise-expressions.lua](https://github.com/wube/factorio-data/blob/master/base/prototypes/noise-expressions.lua), [Earendel, Friday Facts #401](https://factorio.com/blog/post/fff-401), [Earendel, Friday Facts #386](https://factorio.com/blog/post/fff-386))
- `6` `TERR-21` **Place the seeds of all regions first, grow them together until they meet, and use the borders where they meet.** Age of Empires II places the origin of every land before any land grows, then grows all lands at once until each fills its share or runs into a border or another land; Freeciv's fracture map grows random points until they meet their neighbours, gives each region one height, and puts hills and mountains where a tile stands above its neighbours, which makes ranges where regions of different heights meet. ([Zetnus](https://docs.google.com/document/d/1jnhZXoeL9mkRUJxcGlKnO98fIwFKStP_OBozpr0CHXo/edit), [Longturn, Map Generator](https://longturn.readthedocs.io/en/stable/Coding/mapgen.html), [fracture_map.c](https://github.com/freeciv/freeciv/blob/R3_2_7/server/generator/fracture_map.c))
- `4` `TERR-6` **For a bounded map such as an island, lower the elevation towards the edges with a shaping function of the distance from the centre.** Mixing the noise with that shape keeps the borders under water and the centre on land. ([Red Blob Games, Making maps with noise functions](https://www.redblobgames.com/maps/terrain-from-noise/))

### Fair starts

- `6` `TERR-15` **On a map for several players, score every possible start by what the land around it can give, total the score over the area a player will use, and compare those totals before you place anyone.** Freeciv scores each tile by what a city there could produce, smooths the score over its neighbourhood, totals it for each island and gives out islands by their totals; it then picks starts among the best tiles, keeps them apart, and relaxes its threshold step by step instead of failing. ([Freeciv 3.2.7, startpos.c](https://github.com/freeciv/freeciv/blob/R3_2_7/server/generator/startpos.c), [Longturn, Map Generator](https://longturn.readthedocs.io/en/stable/Coding/mapgen.html))
- `6` `TERR-16` **Where fairness matters more than variety, build what each player needs by construction: the same starting base for everyone, starts in a regular pattern that players can choose, or one player's area copied for every player.** 0 A.D. gives every player the same buildings, units and resources at the same distances, with only their angles random, and places players at equal angles, on parallel lines or in team groups; Freeciv's fair islands generator makes one island with its start, resources and huts and copies it for every player, turned and mirrored at random so that the copies don't look alike. ([0 A.D. Release 28, player.js](https://gitea.wildfiregames.com/0ad/0ad/src/tag/v0.28.0/binaries/data/mods/public/maps/random/rmgen-common/player.js), [real_tabasco_sauce, PR #7005](https://gitea.wildfiregames.com/0ad/0ad/pulls/7005), [Freeciv 3.2.7, mapgen.c](https://github.com/freeciv/freeciv/blob/R3_2_7/server/generator/mapgen.c))
- `6` `TERR-17` **Scale the map and its shared resources to the number of players, not only to the map's size.** 0 A.D.'s maps for multiplayer scale the metal in their mines with the number of players and add slightly more mines "for fairer distribution", and they place food in 3 groups per player; Freeciv can set the map's size as a number of land tiles per player. ([wraitii, balanced mines (0 A.D. commit)](https://gitea.wildfiregames.com/0ad/0ad/commit/e1a0cabf5a162eff48e702dd8244710c7634e7ff), [0 A.D. Release 28, gaia_entities.js](https://gitea.wildfiregames.com/0ad/0ad/src/tag/v0.28.0/binaries/data/mods/public/maps/random/rmgen-common/gaia_entities.js), [Freeciv 3.2.7, settings.c](https://github.com/freeciv/freeciv/blob/R3_2_7/server/settings.c))

### Map size

- `6` `TERR-19` **Decide for each feature how it scales with the map's size: its height, its number, or whether it appears at all, and leave out what would crowd a small map.** OpenTTD's highest peak grows with the map's shorter side, because a single mountain would cover a small map in slopes, and since 15.0 its numbers of towns and industries follow the share of land, not only the area; Rust leaves the ring road off maps smaller than 4,000 "since it takes away too much space", and adds rails only from 4,250 and prefab mountains only from 5,000. ([OpenTTD 15.3, tgp.cpp](https://github.com/OpenTTD/OpenTTD/blob/15.3/src/tgp.cpp), [New game (OpenTTD wiki)](https://wiki.openttd.org/en/Manual/New%20game), [PeterN, PR #10063](https://github.com/OpenTTD/OpenTTD/pull/10063), [CCTV Update](https://rust.facepunch.com/news/cctv-update), [Zipline & Rail Update](https://rust.facepunch.com/news/zipline-update), [Modular Turrets (February 2020)](https://rust.facepunch.com/news/february-2020))

### Rivers

- `5` `TERR-20` **Widen rivers downstream, with the distance they have run, so that thin branches gather into a wide trunk.** Since 13.0, an OpenTTD river that reaches the sea grows to two tiles wide after a third of its length and three after two thirds, and Rust's rivers have widened the longer they get since October 2024. ([2TallTyler, PR #9628](https://github.com/OpenTTD/OpenTTD/pull/9628), [yapf_river_builder.cpp](https://github.com/OpenTTD/OpenTTD/blob/15.3/src/pathfinder/yapf/yapf_river_builder.cpp), [World Update 2.0](https://rust.facepunch.com/news/world_update_2))

### Handing over to the game

- `5` `TERR-12` **Hand the game the intermediate fields, such as elevation and moisture, not only the finished map.** The game can then derive its own layers from them: Realm of the Mad God's developers took mapgen2's elevation and moisture as arrays and generated their own biomes, monster zones and vegetation. ([Amit Patel, Polygon map generation FAQ](https://simblob.blogspot.com/2012/02/polygon-map-generation-faq.html))

### Chunks and seams

- `8` `TERR-7` **Sample every field in world coordinates, never in chunk-local coordinates, so that neighbouring chunks agree along their borders.** A function of world position returns the same value whichever chunk asks, which is what makes infinite terrain possible. Seeding by coordinates is in [randomness](../../general/randomness.md), and the reach of passes that look at neighbours is in [density functions](../../general/density-functions.md). ([Red Blob Games, Making maps with noise functions](https://www.redblobgames.com/maps/terrain-from-noise/), [Tippetts, 3D Cube World Level Generation](https://accidentalnoise.sourceforge.net/minecraftworlds.html))
- `6` `TERR-14` **Test an endless world far from its origin, where large coordinates break the maths.** Townscaper's grid showed seams far from the centre because of floating-point errors, and Minecraft's terrain broke up into the "Far Lands" 12,550,824 blocks from the centre, from Infdev until Beta 1.8. ([Stålberg, Lighthouses](https://steamcommunity.com/games/1291340/announcements/detail/2926739921528673513), [Minecraft Wiki, World generation/History](https://minecraft.wiki/w/World_generation/History))
- `4` `TERR-8` **When you mesh density terrain at several levels of detail, stitch the borders between resolutions, for example with Transvoxel transition cells.** Meshes of neighbouring blocks at different resolutions leave cracks and holes along their shared boundary. ([Lengyel, Transvoxel](https://transvoxel.org/))

### Order of passes

- `7` `TERR-9` **Place objects only after the terrain under them is final.** Passes that reshape terrain late can break objects placed before them, such as Terraria's chests and other multi-tile objects. Minecraft places features after the terrain, the surface and the carvers. ([tModLoader wiki, World Generation](https://github.com/tModLoader/tModLoader/wiki/World-Generation), [Minecraft Wiki, World generation](https://minecraft.wiki/w/World_generation))
- `5` `TERR-18` **After the main shape, run small repair passes for what plays badly, such as wide areas of hills and mountains, islands of one tile and coasts that rise too steeply.** Freeciv puts plains "here and there" in highlands because it doesn't want "huge areas of hills/mountains", and turns islands of one tile into sea; OpenTTD lets the land rise only a little per tile for up to 35 tiles in from the edges that must be water, so that coasts slope gently. ([Freeciv 3.2.7, mapgen.c](https://github.com/freeciv/freeciv/blob/R3_2_7/server/generator/mapgen.c), [OpenTTD 15.3, tgp.cpp](https://github.com/OpenTTD/OpenTTD/blob/15.3/src/tgp.cpp))

### Hand-made worlds

- `6` `TERR-22` **In a world that people lay out by hand, let scripts do the large, repetitive work, and keep editing by hand for the small places where play is tight.** Ultima Online's second map was painted flat with dummy tiles, then scripts raised its tiers, varied the tiles, added slopes and placed the transition tiles, and only narrow passages and ramps were edited by hand; Far Cry 5's team built procedural tools to fill its large open spaces quickly, while still allowing fine tuning of smaller locations for tight gameplay. ([Koster, Ultima Online terrain](https://www.raphkoster.com/games/snippets/ultima-online-terrain/), [Carrier, Far Cry 5](https://blog.playstation.com/2018/03/22/the-procedural-world-generation-of-far-cry-5/))

### Erosion

- `5` `TERR-10` **Add erosion as an explicit pass over a finished heightmap region, and budget its run time.** Droplets travel across many cells, so the result cannot be computed at a point, and a convincing result can take hundreds of thousands of droplets. ([McDonald, Simple Particle-Based Hydraulic Erosion](https://nickmcd.me/2020/04/10/simple-particle-based-hydraulic-erosion/), [Lague, Hydraulic-Erosion](https://github.com/SebLague/Hydraulic-Erosion))

## Tools and libraries

- `6` [Hydraulic-Erosion](https://github.com/SebLague/Hydraulic-Erosion) (Sebastian Lague): a Unity project that simulates droplet erosion on a heightmap, with a video and an interactive demo.

## Used in

| Example | How it generates this content | Source |
| --- | --- | --- |
| [Minecraft](../../examples/minecraft/README.md) | Java Edition: the terrain is a 3D density function evaluated for every block, so it has overhangs, and the world is generated in chunks of 16×16 blocks; climate noises such as continentalness and erosion also place biomes | [Minecraft Wiki, World generation](https://minecraft.wiki/w/World_generation), [Minecraft Wiki, Noise router](https://minecraft.wiki/w/Noise_router) |
| [Terraria](../../examples/terraria/README.md) | Side-view 2D terrain built by explicit passes: Terrain shapes the surface of dirt and stone, then Tunnels, Dunes, Small Holes, cave passes and dozens more edit it (described from the 1.4.4.9 source; the current version is 1.4.6.1) | [Terraria Wiki, World generation](https://terraria.wiki.gg/wiki/World_generation) |
| [Realm of the Mad God](../../examples/realm-of-the-mad-god/README.md) | The first map generator (2010) used Perlin noise for altitude and moisture and picked the vegetation from both; after about six months of alpha testing it was replaced by a Voronoi polygon generator | [Patel, Simple map generation](https://simblob.blogspot.com/2010/01/simple-map-generation.html), [Red Blob Games, Making maps with noise functions](https://www.redblobgames.com/maps/terrain-from-noise/) |
| [Spore](../../examples/spore/README.md) | Stores each planet's height on the six faces of a cube map, raises it with brushes that particle systems move across the surface, and textures it from height, slope and curvature (Developer, 2007) | [Compton et al., Creating Spherical Worlds](https://www.cs.cmu.edu/~ajw/s2007/0251-SphericalWorlds.pdf) |
| [Starbound](../../examples/starbound/README.md) | A wrapping side-view planet is a stack of layers from space to the core, each with primary and secondary biomes; on most planets the underground layers are chosen independently of the surface biomes (Wiki, 1.4) | [Starbounder, Layer](https://starbounder.org/Layer), [Starbounder, Planets](https://starbounder.org/Planets) |
| [Factorio](../../examples/factorio/README.md) | Since 2.0, Nauvis's elevation mixes land bridges made from ridges, plateaus, small detail and a variation that grows with the distance from the start; cliffs follow an elevation of their own, and path lines cut through cliffs and trees keep a way across the map | [Earendel, Friday Facts #401](https://factorio.com/blog/post/fff-401) |
| [OpenTTD](../../examples/openttd/README.md) | Builds the heightmap from octaves of value noise, sets the sea level from a histogram of the heights so that a chosen share is under water, and caps the peaks by terrain type and map size | [OpenTTD 15.3, tgp.cpp](https://github.com/OpenTTD/OpenTTD/blob/15.3/src/tgp.cpp) |
| [Freeciv](../../examples/freeciv/README.md) | Builds a height map from blurred random values, midpoint displacement or regions grown from points, then ranks the heights so that the sea level gives the share of land that the settings ask for | [Freeciv 3.2.7, mapgen_utils.c](https://github.com/freeciv/freeciv/blob/R3_2_7/server/generator/mapgen_utils.c), [Freeciv 3.2.7, mapgen.c](https://github.com/freeciv/freeciv/blob/R3_2_7/server/generator/mapgen.c) |
| [Mindustry](../../examples/mindustry/README.md) | Colours the globe and lays out the floor of every sector from the same function of a point on the sphere, so the planet view shows what a sector will look like | [Mindustry v160.8, PlanetGenerator.java](https://github.com/Anuken/Mindustry/blob/v160.8/core/src/mindustry/maps/generators/PlanetGenerator.java) |
| [Luanti](../../examples/luanti/README.md) | Eight map generators shape the land from 2D and 3D noise in chunks of 80 nodes, then biomes, chosen by heat and humidity, dress the stone | [Luanti 5.18.1, mapgen_v7.cpp](https://github.com/luanti-org/luanti/blob/5.18.1/src/mapgen/mapgen_v7.cpp), [mg_biome.cpp](https://github.com/luanti-org/luanti/blob/5.18.1/src/mapgen/mg_biome.cpp) |
| [0 A.D.](../../examples/0-ad/README.md) | Builds its random maps from placers that choose tiles, painters that set terrain, height and objects, and constraints that keep them apart, with the biomes kept as data apart from the scripts | [0 A.D. Release 28, RandomMap.js](https://gitea.wildfiregames.com/0ad/0ad/src/tag/v0.28.0/binaries/data/mods/public/maps/random/rmgen/RandomMap.js) |
| [Age of Empires](../../examples/age-of-empires/README.md) | Age of Empires II's scripts place every land's origin first, then grow all lands at once to their share of the map, and give each player the same starting objects; Age of Empires IV places resources by areas that are accessible from one start or contested between several | [Zetnus, Random Map Scripting Guide](https://docs.google.com/document/d/1jnhZXoeL9mkRUJxcGlKnO98fIwFKStP_OBozpr0CHXo/edit), [Age of Empires IV, Generated Map Basics](https://support.ageofempires.com/hc/en-us/articles/4865310033684-Generated-Map-Basics) |
| [Civilization](../../examples/civilization/README.md) | Civilization V divides each landmass into regions of about equal fertility, one per civilization, and improves each start; Civilization VII grows continents on Voronoi cells by rules, which it found easier to steer than fractal noise | [CivFanatics, AssignStartingPlots defaults for VP](https://forums.civfanatics.com/threads/assignstartingplots-defaults-for-vp.662444/), [Firaxis, Improved Map Generation](https://civilization.2k.com/civ-vii/game-guide/gameplay/map-generation/) |
| [Unciv](../../examples/unciv/README.md) | Divides the land into regions of equal fertility, one per civilization, then scores possible starts over three rings and improves the chosen ones, as Civilization V does | [Unciv 5.0.4, MapRegions.kt](https://github.com/yairm210/Unciv/blob/5.0.4/core/src/com/unciv/logic/map/mapgenerator/mapregions/MapRegions.kt) |
| [Rust](../../examples/rust/README.md) | Builds an island from fast noise with noise distortion, fits artists' mountains into it, then splits it into tiers by loot: a temperate start area on a random side of the map, and biomes at random in the other tiers (Developer) | [Devblog 59](https://rust.facepunch.com/news/devblog-59), [Devblog 184](https://rust.facepunch.com/news/devblog-184) |
| [Elite Dangerous](../../examples/elite-dangerous/README.md) | Landable planets: noise graphs on a cube of quadtree patches in Horizons (2015); since Odyssey (2021), terrain shapes generated offline and placed by stochastic sampling, blending and rotation, with hand-made stamps at special sites (Developer) | [Ross, Generating the Universe in Elite: Dangerous](https://80.lv/articles/generating-the-universe-in-elite-dangerous), [Frontier, Planetary Tech recap](https://store.steampowered.com/news/app/359320/view/3049470618894624612) |
| [Horizon Zero Dawn](../../examples/horizon-zero-dawn/README.md) | The landforms, rock formations and mountains were made by hand; 2D world data maps, baked with World Machine and Houdini and painted over in layers, are read during play by the placement of plants, rocks and wildlife, by shaders and by sound (Developer, 2017–2018) | [van Muijden, speaker notes](https://www.slideshare.net/slideshow/gpubased-procedural-placement-in-horizon-zero-dawn/72897079), [80 Level, Interview With the Team](https://80.lv/articles/horizon-zero-dawn-interview-with-the-team) |

## Tutorials and further reading

- `6` [Simple Particle-Based Hydraulic Erosion](https://nickmcd.me/2020/04/10/simple-particle-based-hydraulic-erosion/) (Nick McDonald, 2020): a short, complete droplet erosion algorithm, with timings and results.
- `6` [Tutorial 5: Creating more complex terrain](https://libnoise.sourceforge.net/tutorials/tutorial5.html) (libnoise): mountains from ridged multifractal noise and plains from billow noise, chosen by a terrain-type noise through a Select module with edge falloff.
- `6` [The World Generation of Minecraft](https://www.alanzucconi.com/2022/06/05/minecraft-world-generation/) (Alan Zucconi, 2022) (Analysis): how Minecraft's terrain and biomes are built, up to the 1.18 climate parameters.
