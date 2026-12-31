# Minecraft

Minecraft builds practically endless worlds of blocks. It generates them chunk by chunk, as players explore, from one world seed. This page describes Minecraft: Java Edition. The current release is 26.3 (September 2026); 26.4 is in pre-release. Bedrock Edition shares the terrain and biomes, but not everything else; each section says where it differs.

Its generator is worth studying for three reasons. First, since 1.18 (2021) the terrain is one function of position, a "density function" built from noises, as in the [density functions](../../general/density-functions.md) guideline, while separate passes add surface blocks, caves, features and structures. Second, most of that function is data: data packs can rewrite terrain, biomes, features and structures without code. Third, the developers explained it in public, and the community documents it in detail.

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

This page has four subpages:

| Page | What it covers | Source |
| --- | --- | --- |
| [Terrain since 1.18](terrain.md) | Climate parameters, the noise router and density functions, splines, noise caves, aquifers, what data packs can change, and a comparison with the Accidental Noise article | [Minecraft Wiki, Density function](https://minecraft.wiki/w/Density_function) |
| [Biomes, features and structures](structures.md) | Biome sources, the decoration steps, structure sets and jigsaw structures | [Minecraft Wiki, World generation](https://minecraft.wiki/w/World_generation) |
| [Mods](mods.md) | Twelve mods that generate land, rivers, cities, dungeons and trees in other ways, among them TerraForged, The Aether, TerraFirmaCraft and The Lost Cities | [McJty, City generation](https://mcjty.eu/docs/mods/lost-cities/city_generation) |
| [History](history.md) | How generation and the meaning of seeds changed from 2009 to 26.4 | [Minecraft Wiki, World generation/History](https://minecraft.wiki/w/World_generation/History) |

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Mojang. Markus "Notch" Persson wrote the first generators; the first test version dates from May 2009. Java Edition 26.3 was released on 15 September 2026; 26.4, now in pre-release, is planned for December 2026. Since 26.1 (March 2026), version numbers are year-based (26.1 followed 1.21.11) | [Persson, Terrain generation, Part 1 (archived)](https://web.archive.org/web/20120129194417/http://notch.tumblr.com/post/3746989361/terrain-generation-part-1), [Minecraft Wiki, World seed (history)](https://minecraft.wiki/w/World_seed#Java_Edition), [Java Edition 26.3](https://minecraft.wiki/w/Java_Edition_26.3), [Java Edition 26.1](https://minecraft.wiki/w/Java_Edition_26.1) |
| Generates | Terrain, caves, water and lava, biomes, ores, features such as trees, and structures such as villages: the game-space layers of the [Hendrikx pyramid](../../general/taxonomy.md) | [Minecraft Wiki, World generation](https://minecraft.wiki/w/World_generation) |
| When | Per chunk (16 × 16 blocks, full height), on demand while players play. A chunk moves through ordered generation steps, and chunks far from players can wait at an early step | [Minecraft Wiki, World generation: Steps](https://minecraft.wiki/w/World_generation#Steps) |
| Seed | A 64-bit number; text is hashed to a 32-bit number. The same seed, version and settings give the same terrain, biomes and structure positions. Bedrock Edition shares terrain and biomes for the same seed, but not structures or features | [Minecraft Wiki, World seed](https://minecraft.wiki/w/World_seed) |
| Approach | Constructive and online ([taxonomy](../../general/taxonomy.md)). Terrain is an implicit function of position, evaluated per block; later passes read neighbouring blocks and chunks | [Kniberg, Reinventing Minecraft world generation](https://www.youtube.com/watch?v=ob3VwY4JyzE), [Minecraft Wiki, World generation: Generation](https://minecraft.wiki/w/World_generation#Generation) |
| Data-driven | Java Edition only: JSON files in data packs define dimensions, noise settings, density functions, noises, biomes, carvers, features and structures | [Minecraft Wiki, Custom world generation](https://minecraft.wiki/w/Custom_world_generation) |

## Adopted references

- `9` [Reinventing Minecraft world generation](https://www.youtube.com/watch?v=ob3VwY4JyzE) (Henrik Kniberg, Mojang, Jfokus 2022, video, Developer): the developer who rebuilt the terrain for 1.18 explains chunk steps, noise, splines for continentalness, erosion and peaks and valleys, 3D density with a squashing factor, noise caves and biome lookup tables. **Start here.**
- `7` [World generation](https://minecraft.wiki/w/World_generation) (Minecraft Wiki, Wiki): the current generation steps, climate parameters, terrain, noise caves, aquifers, ore veins, surface, carvers, structures and decoration steps, for Java Edition with notes on Bedrock Edition.
- `7` [Density function](https://minecraft.wiki/w/Density_function) (Minecraft Wiki, Wiki): every density function type in the data-pack format, with a history of renames and removals up to the 26.4 pre-release.
- `7` [New World Generation in Java Available for Testing](https://www.minecraft.net/en-us/article/new-world-generation-java-available-testing) (Mojang, 2021, Developer): the Caves & Cliffs: Part II changes and the developers' tuning notes from seven experimental snapshots.
- `7` [Terrain generation, Part 1](https://web.archive.org/web/20120129194417/http://notch.tumblr.com/post/3746989361/terrain-generation-part-1) (Markus Persson, 2011, archived copy, Developer): the original switch from a 2D heightmap to 3D density, sampled on a coarse grid and interpolated.
- `6` [The World Generation of Minecraft](https://www.alanzucconi.com/2022/06/05/minecraft-world-generation/) (Alan Zucconi, 2022, Analysis): the layered biome stack used from Beta 1.8 to 1.17, and an overview of 1.18.
- `6` [Custom world generation](https://minecraft.wiki/w/Custom_world_generation) (Minecraft Wiki, Wiki): which parts of generation data packs can change, with links to each file format.
- `6` [World generation/History](https://minecraft.wiki/w/World_generation/History) (Minecraft Wiki, Wiki): every known generation change, version by version, for Java, Bedrock and the console editions.

## How it works

The steps a chunk goes through in Java Edition 26.3, in the order the game runs them. A chunk that isn't finished is a "proto-chunk"; at the last step it becomes a normal chunk.

| Step | Status in 26.3 | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- | --- |
| 1 | `empty` | Nothing is generated yet | — | Wiki | [Minecraft Wiki, World generation: Steps](https://minecraft.wiki/w/World_generation#Steps) |
| 2 | `structure_starts` | Decides whether a structure starts in this chunk, and if so lays out all its pieces and stores them | [Randomness](../../general/randomness.md) | Wiki | [Minecraft Wiki, World generation: Structures](https://minecraft.wiki/w/World_generation#Structures) |
| 3 | `structure_references` | Stores, in every nearby chunk, a reference to the structure starts that reach into it | [Randomness](../../general/randomness.md) | Wiki | [Minecraft Wiki, World generation: Structures](https://minecraft.wiki/w/World_generation#Structures) |
| 4 | `biomes` | Computes and stores the biomes from six climate parameters; no blocks yet. Biomes are stored in cells of 4 × 4 × 4 blocks (per block in the 26.4 pre-release) | [Terrain](../../specific/terrain/README.md) | Wiki | [Minecraft Wiki, Dimension definition](https://minecraft.wiki/w/Dimension_definition), [Chunk format](https://minecraft.wiki/w/Chunk_format) |
| 5 | `terrain` | Fills the chunk from the final density function (stone or air), lets aquifers choose water, lava or air for the empty space, replaces surface blocks with material rules, and runs carvers for caves and canyons. Until 26.2 these were three statuses: `noise`, `surface` and `carvers` | [Density functions](../../general/density-functions.md) | Wiki | [Minecraft Wiki, World generation: Steps](https://minecraft.wiki/w/World_generation#Steps), [Chunk format](https://minecraft.wiki/w/Chunk_format) |
| 6 | `features` | Places structure pieces and features (ores, trees, plants, lakes, …) in 11 decoration steps, then computes the final heightmaps | [Density functions](../../general/density-functions.md) | Wiki | [Minecraft Wiki, World generation: Decoration steps](https://minecraft.wiki/w/World_generation#Decoration_steps) |
| 7 | `initialize_light` | Starts the lighting engine and finds the light sources | — | Wiki | [Minecraft Wiki, World generation: Steps](https://minecraft.wiki/w/World_generation#Steps) |
| 8 | `light` | Computes the light level of every block | — | Wiki | [Minecraft Wiki, World generation: Lighting](https://minecraft.wiki/w/World_generation#Lighting) |
| 9 | `spawn` | Spawns the first animals (Java Edition only; Bedrock Edition spawns them later, while playing) | — | Wiki | [Minecraft Wiki, World generation: Mob spawning](https://minecraft.wiki/w/World_generation#Mob_spawning) |
| 10 | `full` | Turns the proto-chunk into a playable chunk and runs the block updates that earlier steps postponed | — | Wiki | [Minecraft Wiki, World generation: Steps](https://minecraft.wiki/w/World_generation#Steps) |

The developer's own summary of these steps is shorter: shape the terrain as stone and air, fill water, replace the surface by biome, then add features and structures.

| Claim | Evidence | Source |
| --- | --- | --- |
| A chunk is generated in steps: terrain shaping (stone or air), water filling, surface replacement by biome, then features and structures | Developer | [Kniberg, Reinventing Minecraft world generation](https://www.youtube.com/watch?v=ob3VwY4JyzE) |
| Each chunk must fit its neighbours seamlessly, even when they were generated years apart or by another version | Developer | [Kniberg, Reinventing Minecraft world generation](https://www.youtube.com/watch?v=ob3VwY4JyzE) |
| Asked about alternatives such as machine learning, the developer said performance pushed the design most: the world is generated on the fly, and a pre-generated world would have allowed more options | Developer | [Kniberg, Reinventing Minecraft world generation](https://www.youtube.com/watch?v=ob3VwY4JyzE) |
| Features can spill into neighbouring chunks that already have their features, so two worlds from the same seed and version can differ slightly, depending on the order in which chunks were generated | Wiki | [Minecraft Wiki, World generation: Generation](https://minecraft.wiki/w/World_generation#Generation) |

[Terrain since 1.18](terrain.md) describes step 5 in detail, and [Biomes, features and structures](structures.md) describes steps 2 to 4 and 6, with one demo on [ores and trees](../../demos/same-seed-another-walk.html) and one on [villages](../../demos/a-village-at-its-open-ends.html).

The demo below builds step 5 on noises of its own: climate noises, splines to a height offset and a factor, a 3D density, caves, aquifers and biomes, from above and in a side view.

<div class="demo" data-demo="minecraft-overworld" data-step="5" data-steps="1-8" markdown>

[Interactive demo: the overworld from density functions, steps 1 to 8](../../demos/minecraft-overworld.html#step=5&steps=1-8)

</div>

### Seeds

| Question | Answer (Java Edition 26.3 unless stated) | Evidence | Source |
| --- | --- | --- | --- |
| What is the seed? | A 64-bit number. Text that isn't a number is turned into a 32-bit number with Java's `String.hashCode()`, so text seeds reach only 2³² of the 2⁶⁴ possible worlds | Wiki | [Minecraft Wiki, World seed: General](https://minecraft.wiki/w/World_seed#General) |
| What does it reproduce? | With the same version and generator, the same terrain. Deleted chunks regenerate the same way. Changing the seed or the generator makes new chunks that no longer match the old ones | Wiki | [Minecraft Wiki, World seed: World generation](https://minecraft.wiki/w/World_seed#World_generation) |
| What doesn't it reproduce exactly? | Where features overlap across chunk borders, the result can depend on the order chunks were generated in, so on the players' routes | Wiki | [Minecraft Wiki, World generation: Generation](https://minecraft.wiki/w/World_generation#Generation) |
| How do structures use it? | Each structure set has its own salt, combined with the seed and the chunk position, so structure types are placed independently on their own grids | Wiki | [Minecraft Wiki, Structure set](https://minecraft.wiki/w/Structure_set) |
| Does it survive updates? | No. Updates that change the generator, usually by adding biomes, make the same seed generate different terrain. Major breaks were Infdev, Alpha 1.2.0, Beta 1.8, 1.7.2 and 1.18; when 1.18 changed its random number generator, Mojang told players to "expect all worlds to look different". See [History](history.md) | Wiki, Developer | [Minecraft Wiki, World seed: Java Edition history](https://minecraft.wiki/w/World_seed#Java_Edition), [Mojang, Minecraft Snapshot 21w41a](https://www.minecraft.net/en-us/article/minecraft-snapshot-21w41a) |
| What happens to old worlds? | Saved chunks stay as they are and new chunks use the new generator. Since 1.18, new chunks blend their terrain and biomes into old ones instead of leaving a hard border | Wiki | [Minecraft Wiki, Java Edition 1.18](https://minecraft.wiki/w/Java_Edition_1.18) |
| Is it the same in Bedrock Edition? | For 64-bit seeds, terrain and biomes are the same since 1.18. Structures, features, carver caves and mob spawns differ. Bedrock Edition accepts 64-bit seeds since 1.18.30 | Wiki | [Minecraft Wiki, World seed: Overlap between editions](https://minecraft.wiki/w/World_seed#Overlap_between_editions) |
| Can tools use it? | Seed maps compute biomes and structure positions from the seed and version alone, without running the game | Analysis | [Chunkbase, Seed Map](https://www.chunkbase.com/apps/seed-map), [Cubiomes](https://github.com/Cubitect/cubiomes) |
| Can it be recovered? | Yes: because the seed determines structure positions, a mod can work out the seed from structures it sees in play | Analysis | [SeedcrackerX](https://github.com/19MisterX98/SeedcrackerX) |

## Minecraft's family

Games whose developers say they took something from Minecraft's generator, with what each changed. The table is generated from [lineage.csv](../lineage.csv), and [Families of games](../families.md) shows it with the other families as one tree.

<!-- lineage:minecraft -->

| Game | Year | Descends from | What it changed in generation | Evidence | Source |
| --- | --- | --- | --- | --- | --- |
| Minecraft | 2009 | — | The first of this family: an infinite world of blocks generated on demand, chunk by chunk, with terrain as a function of position and caves, ores and structures added in later passes | Developer; Wiki | [Kniberg, Reinventing Minecraft world generation](https://www.youtube.com/watch?v=ob3VwY4JyzE), [Minecraft Wiki, World generation](https://minecraft.wiki/w/World_generation) |
| [Luanti (Minetest)](../luanti/README.md) | 2010 | Minecraft (influence) | Begun by Perttu Ahola as a challenge while Minecraft was in alpha, made from scratch without its code. Its engine has eight map generators that differ only in how they shape the land, and each game registers its biomes, ores and decorations as data | Developer (interview); Wiki | [Wikinews, interview with Perttu Ahola (2020)](https://en.wikinews.org/wiki/Open_source_game_developer_Perttu_Ahola_talks_about_Minetest_with_Wikinews), [About Luanti](https://docs.luanti.org/about/luanti/), [Luanti 5.18.1, mapgen_v7.cpp](https://github.com/luanti-org/luanti/blob/5.18.1/src/mapgen/mapgen_v7.cpp) |
| [Vintage Story](../vintage-story/README.md) | 2016 | Minecraft (influence) | Begun in 2016 as a game of its own, with a new engine, to carry on the vision of Vintagecraft, a total conversion mod with its own terrain generation. Its world is built on a geology: provinces and rock layers first, then ores that only appear in certain rocks | Developer | [Anego Studios, About us](https://www.vintagestory.at/aboutus.html/), [Tyron, World Generation Part 2 (2016)](https://www.vintagestory.at/blog.html/news/world-generation-part-2-r10/), [Vintage Story essentials mod, GenRockStrata.cs](https://github.com/anegostudios/vsessentialsmod/blob/06673b67318e002332b6aa8b3d0308f11d2aba99/Systems/WorldGen/Standard/ChunkGen/2.GenRockStrata/GenRockStrata.cs) |
| [Deep Rock Galactic](../deep-rock-galactic/README.md) | 2018 | Minecraft (influence) | Its lead programmer had the idea while exploring Minecraft's caves, and the first prototype copied Minecraft's block-based generation. The blocks gave way to caves carved from hand-made room templates of spheres, half spheres and planes, roughened with noise and joined by tunnels, and only the caves a mission needs are generated | Developer | [Game Rant, interview (2021)](https://gamerant.com/deep-rock-galactic-interview-ghost-ship-history-player-growth-3-million/), [PCGamesN, Making it in Unreal (2018)](https://www.pcgamesn.com/deep-rock-galactic/deep-rock-galactic-unreal-engine-4), [Ghost Ship, Cave generation (2024)](https://steamcommunity.com/games/DeepRockGalactic/announcements/detail/4593196713081471259) |
| [Crafter](../crafter/README.md) | 2021 | Minecraft (influence) | Minecraft's survival rules made small for tests of learning programs: a flat world of 64 × 64 cells, new for every attempt, from one noise read at nine depths, and creatures kept near a goal in each square | Developer (paper; source code) | [Hafner, Benchmarking the Spectrum of Agent Capabilities](https://arxiv.org/abs/2109.06780), [worldgen.py](https://github.com/danijar/crafter/blob/e04542a2159f1aad3d4c5ad52e8185717380ee3a/crafter/worldgen.py) |
| Craftax | 2024 | Craftax-Classic (based on) | Nine generated floors, among them caves and dungeons, in place of one map | Developer (paper) | [Matthews et al., 2024](https://arxiv.org/abs/2402.16801) |
| Craftax-Classic | 2024 | Crafter (rewrite) | The same kind of world, up to 250 times faster: Perlin noise in place of OpenSimplex noise, coal and iron spread over all stone, and a switch that puts a diamond in every world | Developer (paper; source code) | [Matthews et al., 2024](https://arxiv.org/abs/2402.16801), [world_gen.py](https://github.com/MichaelTMatthews/Craftax/blob/d8499d3da008f21c8b67404aae72551c9b1d636a/craftax/craftax_classic/world_gen.py) |
| [Oasis](../oasis/README.md) | 2024 | Minecraft (influence) | No engine and no generator: a neural network trained on recordings of Minecraft being played draws each frame from the last ones and the player's input, so no world is stored | Developer; Analysis | [MIT Technology Review, October 2024](https://www.technologyreview.com/2024/10/31/1106461/this-ai-generated-minecraft-may-represent-the-future-of-real-time-video-generation/), [Oasis project page](https://oasis-model.github.io/) |

<!-- /lineage:minecraft -->

## Versions

The main turning points. [History](history.md) lists them in detail.

| Version | What changed in generation | Source |
| --- | --- | --- |
| Pre-Classic to Infdev (2009–2010) | First a 2D heightmap, then 3D Perlin noise read as density, sampled on a coarse grid and interpolated; infinite worlds from Infdev (Developer) | [Persson, Terrain generation, Part 1 (archived)](https://web.archive.org/web/20120129194417/http://notch.tumblr.com/post/3746989361/terrain-generation-part-1) |
| Alpha 1.2.0 (2010) | First biomes, from climate values (Wiki) | [Minecraft Wiki, World generation/History: Halloween Update](https://minecraft.wiki/w/World_generation/History#Halloween_Update_terrain_generator) |
| Beta 1.8 (2011) | New generator: continents in an open ocean, biomes from a fractal-based algorithm instead of climate values, and biomes control terrain height (Wiki) | [Minecraft Wiki, World generation/History: Adventure Update](https://minecraft.wiki/w/World_generation/History#Adventure_Update_terrain_generator) |
| 1.7.2 (2013) | Another overhaul, with many new biomes and smaller oceans (Wiki) | [Minecraft Wiki, World generation/History: The Update that Changed the World](https://minecraft.wiki/w/World_generation/History#The_Update_that_Changed_the_World_terrain_generator) |
| 1.16.2 (2020) | Experimental custom world generation in data packs (Developer) | [Mojang, Minecraft Snapshot 20w28a](https://www.minecraft.net/en-us/article/minecraft-snapshot-20w28a) |
| 1.18 (2021) | New generator: multi-noise biomes independent of terrain, height from −64 to 320, noise caves, aquifers, ore veins, chunk blending (Developer, Wiki) | [Mojang, New World Generation in Java Available for Testing](https://www.minecraft.net/en-us/article/new-world-generation-java-available-testing), [Minecraft Wiki, Java Edition 1.18](https://minecraft.wiki/w/Java_Edition_1.18) |
| 1.18.2 (2022) | Density functions and the noise router become data-pack files (Developer) | [Mojang, Minecraft Java Edition 1.18.2](https://www.minecraft.net/en-us/article/minecraft-java-edition-1-18-2) |
| 26.3 (2026) | Large clean-up of the data format; single-precision evaluation; `noise`, `surface` and `carvers` merge into one `terrain` step (Wiki) | [Minecraft Wiki, Density function: History](https://minecraft.wiki/w/Density_function#History), [Chunk format](https://minecraft.wiki/w/Chunk_format) |

## Lessons

What other generators can learn from this one. The related rules are named by page and title until they have IDs.

| Lesson | Related rules | Source |
| --- | --- | --- |
| Data-driven generation lets players and modders change terrain, biomes and structures without code | [`DENS-11`](../../general/density-functions.md#DENS-11) | [Mojang, Minecraft Java Edition 1.18.2](https://www.minecraft.net/en-us/article/minecraft-java-edition-1-18-2), [Minecraft Wiki, Custom world generation](https://minecraft.wiki/w/Custom_world_generation) |
| Choosing biomes from several independent climate parameters, as the nearest point in a six-dimensional table, keeps neighbouring biomes plausible | [`TERR-4`](../../specific/terrain/README.md#TERR-4) | [Kniberg, Reinventing Minecraft world generation](https://www.youtube.com/watch?v=ob3VwY4JyzE), [Minecraft Wiki, World generation: Overworld](https://minecraft.wiki/w/World_generation#Overworld) |
| Shape terrain first and let biomes adapt: since 1.18, biomes no longer set the height, unlike Beta 1.8 to 1.17. Terrain and biomes share noises but are configured separately | [`TERR-11`](../../specific/terrain/README.md#TERR-11) | [Mojang, New World Generation in Java Available for Testing](https://www.minecraft.net/en-us/article/new-world-generation-java-available-testing), [Kniberg, Reinventing Minecraft world generation](https://www.youtube.com/watch?v=ob3VwY4JyzE) |
| Every change to the generator changes what a seed means; Minecraft broke seeds in many updates and now blends new chunks into old ones | [`SEED-8`](../../general/randomness.md#SEED-8) and [`SEED-10`](../../general/randomness.md#SEED-10) | [Minecraft Wiki, World seed](https://minecraft.wiki/w/World_seed#Java_Edition), [Mojang, Minecraft Snapshot 21w41a](https://www.minecraft.net/en-us/article/minecraft-snapshot-21w41a) |
| Features that spill into neighbouring chunks make the result depend on the order chunks were generated in | [`SEED-3`](../../general/randomness.md#SEED-3); [`DENS-3`](../../general/density-functions.md#DENS-3) | [Minecraft Wiki, World generation: Generation](https://minecraft.wiki/w/World_generation#Generation), [Custom world generation](https://minecraft.wiki/w/Custom_world_generation) |
| Each chunk must fit its neighbours, even across versions, so every field is a function of world position | [`TERR-7`](../../specific/terrain/README.md#TERR-7) | [Kniberg, Reinventing Minecraft world generation](https://www.youtube.com/watch?v=ob3VwY4JyzE) |
| Evaluate expensive 3D noise on a coarse grid and interpolate: Notch found it both faster and more playable | [`DENS-10`](../../general/density-functions.md#DENS-10) | [Persson, Terrain generation, Part 1 (archived)](https://web.archive.org/web/20120129194417/http://notch.tumblr.com/post/3746989361/terrain-generation-part-1), [Minecraft Wiki, Density function](https://minecraft.wiki/w/Density_function#interpolated) |
| Compute shared sub-results once, and fields that ignore height only once per column | [`DENS-4`](../../general/density-functions.md#DENS-4) and [`DENS-9`](../../general/density-functions.md#DENS-9) | [Minecraft Wiki, Density function: cache](https://minecraft.wiki/w/Density_function#cache), [flat_cache](https://minecraft.wiki/w/Density_function#flat_cache) |
| A point function decides solid or air; surface blocks, trees and structures need later passes that look at neighbours | [`DENS-2`](../../general/density-functions.md#DENS-2); [`TERR-9`](../../specific/terrain/README.md#TERR-9) | [Minecraft Wiki, Material rule](https://minecraft.wiki/w/Material_rule), [Tippetts, 3D Cube World Level Generation](https://accidentalnoise.sourceforge.net/minecraftworlds.html) |
| Caves can come from the same density function as the terrain (noise caves) or from a later carving pass (carvers); Minecraft uses both, and decides the fluids in a separate step with barriers between them (aquifers) | [`CAVE-5`](../../specific/caves/README.md#CAVE-5) and [`CAVE-8`](../../specific/caves/README.md#CAVE-8) | [Minecraft Wiki, World generation: Noise caves](https://minecraft.wiki/w/World_generation#Noise_caves), [Aquifers](https://minecraft.wiki/w/World_generation#Aquifers) |
| Give each kind of structure its own salt, so that structure types are placed independently | [`SEED-3`](../../general/randomness.md#SEED-3) | [Minecraft Wiki, Structure set](https://minecraft.wiki/w/Structure_set) |
| Generating on the fly limits the options: performance drove the 1.18 design | [`TAX-3`](../../general/taxonomy.md#TAX-3) | [Kniberg, Reinventing Minecraft world generation](https://www.youtube.com/watch?v=ob3VwY4JyzE) |
| Players share seeds: Minecraft shows the seed with `/seed` and accepts text or numbers | [`SEED-12`](../../general/randomness.md#SEED-12) | [Minecraft Wiki, World seed](https://minecraft.wiki/w/World_seed) |

## Open-source implementations

- `7` [Cubiomes](https://github.com/Cubitect/cubiomes): a standalone C library (MIT) that mimics the biome and structure generation of Java Edition, with both the layered biome generators of versions up to 1.17 and the noise-based ones from 1.18. It is meant for fast seed finders and map viewers, and doesn't generate blocks.
- `6` [Cubiomes Viewer](https://github.com/Cubitect/cubiomes-viewer): a graphical seed finder and biome and structure map, built on Cubiomes, for Java Edition releases up to 1.21 (GPLv3).
- `6` [mcmeta](https://github.com/misode/mcmeta): the vanilla data pack, including all worldgen JSON files, and the data generator's reports, with one commit per Java Edition version and snapshot. Use it to read or diff the real density functions of any version.
- `6` [Data Pack Generators](https://github.com/misode/misode.github.io) (misode): browser editors for data-pack files, including the [density function generator](https://misode.github.io/worldgen/density-function/) that the Minecraft Wiki links to (MIT).
- `5` [SeedcrackerX](https://github.com/19MisterX98/SeedcrackerX): a Fabric mod that recovers the world seed from structures seen in play, for versions 1.16.5 to 26.3 (MIT).
- `4` [Amidst](https://github.com/toolbox4minecraft/amidst): a map of biomes and structures for a seed and version, without creating the world (GPLv3). The project is looking for a new maintainer.

## Tutorials and further reading

- `7` [Noise router](https://minecraft.wiki/w/Noise_router) (Minecraft Wiki, Wiki): the router's fields, with a worked example that builds a flat world and then hills from a gradient and a noise.
- `6` [Minecraft terrain generation in a nutshell](https://www.youtube.com/watch?v=CSa5O6knuwI) (Henrik Kniberg, 2022, video, Developer): a shorter overview by the same developer.
