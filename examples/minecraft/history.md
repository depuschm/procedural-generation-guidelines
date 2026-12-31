# Minecraft: history of world generation

How Minecraft's world generation and the meaning of its seeds changed, from the first test versions in 2009 to Java Edition 26.3 (September 2026) and the 26.4 pre-releases. Bedrock Edition has its own history; the last table summarises it. For how the current generator works, see the [overview](README.md) and the [terrain page](terrain.md).

## Before 1.18

### The first generators (2009 to 2011)

| Version | What changed | Evidence | Source |
| --- | --- | --- | --- |
| Pre-Classic rd-20090515 (May 2009) | A simple level generator | Wiki | [Minecraft Wiki, World seed: Java Edition history](https://minecraft.wiki/w/World_seed#Java_Edition) |
| Indev 0.31 (January 2010) | Players choose a level type (island, floating, flat or original), shape and size: levels are still finite | Wiki | [Minecraft Wiki, World seed: Java Edition history](https://minecraft.wiki/w/World_seed#Java_Edition) |
| Infdev (February to June 2010) | Infinite worlds, generated as the player moves. The generator changes in a way that breaks old seeds several times; from Infdev 20100327 the "Far Lands" appear at 12,550,824 blocks from the centre | Wiki | [Minecraft Wiki, World generation/History](https://minecraft.wiki/w/World_generation/History) |
| The earliest versions | A 2D Perlin noise heightmap set the shape of the world: fast, but unable to make overhangs | Developer | [Persson, Terrain generation, Part 1 (archived)](https://web.archive.org/web/20120129194417/http://notch.tumblr.com/post/3746989361/terrain-generation-part-1) |
| Later (described in 2011) | 3D Perlin noise read as density: below 0 is air, 0 and above is ground, with the height added so that the bottom is solid and the top is open | Developer | [Persson, Terrain generation, Part 1 (archived)](https://web.archive.org/web/20120129194417/http://notch.tumblr.com/post/3746989361/terrain-generation-part-1) |
| Later (described in 2011) | Sampling the 3D noise for every block was too slow and gave no flat areas, so the noise is sampled at a lower resolution, 8 times coarser horizontally and 4 times vertically, and interpolated linearly. This fixed both problems | Developer | [Persson, Terrain generation, Part 1 (archived)](https://web.archive.org/web/20120129194417/http://notch.tumblr.com/post/3746989361/terrain-generation-part-1) |
| Alpha 1.2.0, "Halloween Update" (30 October 2010) | A new terrain generator with the first biomes, 12 of them, chosen from climate values. Old seeds generate different worlds | Wiki | [Minecraft Wiki, Java Edition Alpha v1.2.0](https://minecraft.wiki/w/Java_Edition_Alpha_v1.2.0), [World generation/History: Halloween Update](https://minecraft.wiki/w/World_generation/History#Halloween_Update_terrain_generator) |
| Beta 1.3 | Players can enter a seed: any 64-bit integer, or text that is hashed into one | Wiki | [Minecraft Wiki, World seed: Java Edition history](https://minecraft.wiki/w/World_seed#Java_Edition) |

### Biomes set the height (Beta 1.8 to 1.17)

| Version | What changed | Evidence | Source |
| --- | --- | --- | --- |
| Beta 1.8, "Adventure Update" (14 September 2011) | An overhaul: terrain forms large continents in an open ocean, biomes come from a fractal-based algorithm instead of climate values, and each biome now controls the terrain height. Adds rivers, oceans and extreme hills as biomes, and strongholds, villages, mineshafts and ravines. The Far Lands no longer generate | Wiki | [Minecraft Wiki, World generation/History: Adventure Update](https://minecraft.wiki/w/World_generation/History#Adventure_Update_terrain_generator), [Java Edition Beta 1.8](https://minecraft.wiki/w/Java_Edition_Beta_1.8) |
| How the biome map was built | A stack of "layers" refines a coarse map of land and ocean, about 1 land cell in 10, each cell 4096 blocks wide. "Zoom" layers double the resolution with small random errors, "add island" layers grow and erode the land, climate layers assign and smooth temperatures, and each temperature picks its biomes. Separate stacks draw rivers along the edges of a noise map and set ocean temperatures | Analysis | [Zucconi, The World Generation of Minecraft](https://www.alanzucconi.com/2022/06/05/minecraft-world-generation/) |
| How terrain used the map | The biome map decided the height each region could have, before the surface, the carvers and the features | Analysis | [Zucconi, The World Generation of Minecraft](https://www.alanzucconi.com/2022/06/05/minecraft-world-generation/) |
| 1.2.1 (snapshot 12w03a) | Adds jungles, which shifts the placement of all major land biomes. From 12w07a the Anvil format stores biomes in the world, so a changed seed no longer changes the biomes of saved chunks | Wiki | [Minecraft Wiki, World generation/History](https://minecraft.wiki/w/World_generation/History), [World seed: Java Edition history](https://minecraft.wiki/w/World_seed#Java_Edition) |
| 1.7.2, "The Update that Changed the World" (25 October 2013) | Another overhaul, "just like with Beta 1.8": many new biomes and variants, much smaller oceans, and the Amplified world type | Wiki | [Minecraft Wiki, World generation/History: The Update that Changed the World](https://minecraft.wiki/w/World_generation/History#The_Update_that_Changed_the_World_terrain_generator), [Java Edition 1.7.2](https://minecraft.wiki/w/Java_Edition_1.7.2) |
| 1.13 (snapshot 18w06a) | The world generator is rewritten in a mostly non-breaking way | Wiki | [Minecraft Wiki, World seed: Java Edition history](https://minecraft.wiki/w/World_seed#Java_Edition) |
| 1.16.2 (snapshot 20w28a, July 2020) | Experimental support for a `worldgen` folder in data packs: biomes, carvers, features, structures, surface builders, processor lists and jigsaw template pools | Developer | [Mojang, Minecraft Snapshot 20w28a](https://www.minecraft.net/en-us/article/minecraft-snapshot-20w28a) |
| 1.17 snapshots | The first noise caves, from 21w06a, tested in 1.17 snapshots and then moved to 1.18 | Wiki | [Minecraft Wiki, World generation/History](https://minecraft.wiki/w/World_generation/History) |

## Caves & Cliffs and after (1.18 to 26.4)

| Version | What changed | Evidence | Source |
| --- | --- | --- | --- |
| 1.18 experimental snapshots (July to September 2021) | Mojang tests the new generator separately: new height and depth, new mountain biomes, cheese, spaghetti and noodle caves, local water and lava levels, cave biomes, and "natural variation in terrain shape and elevation, independently from biomes" | Developer | [Mojang, New World Generation in Java Available for Testing](https://www.minecraft.net/en-us/article/new-world-generation-java-available-testing) |
| 1.18, "Caves & Cliffs: Part II" (30 November 2021) | The Overworld uses the multi-noise biome source, terrain is independent of biomes, the world reaches from Y −64 to 319, and noise caves, aquifers and ore veins arrive. New chunks blend into chunks from older versions | Wiki | [Minecraft Wiki, Java Edition 1.18](https://minecraft.wiki/w/Java_Edition_1.18) |
| 1.18 snapshots 21w41a and 21w43a | The random number generator for Overworld generation changes from a linear congruential generator to xoroshiro128++, which reshuffles all seeds: Mojang told players to "expect all worlds to look different". 21w43a reshuffles them again for chunk blending | Developer, Wiki | [Mojang, Minecraft Snapshot 21w41a](https://www.minecraft.net/en-us/article/minecraft-snapshot-21w41a), [Minecraft Wiki, World generation/History](https://minecraft.wiki/w/World_generation/History) |
| 1.18.2 (28 February 2022) | Density functions and the noise router become data-pack files, and experimental data packs can add structures and structure sets | Developer | [Mojang, Minecraft Java Edition 1.18.2](https://www.minecraft.net/en-us/article/minecraft-java-edition-1-18-2), [Minecraft Wiki, Density function: History](https://minecraft.wiki/w/Density_function#History) |
| 1.19 | The terrain shaper splines move from the noise settings into density functions (22w11a), and the "slide" settings are replaced by gradients (22w12a). World presets define the dimensions | Wiki | [Minecraft Wiki, Custom world generation](https://minecraft.wiki/w/Custom_world_generation), [Density function: History](https://minecraft.wiki/w/Density_function#History) |
| 1.19.3 (snapshot 22w42a) | The vanilla worldgen files are stored in the game's `.jar` | Wiki | [Minecraft Wiki, Custom world generation](https://minecraft.wiki/w/Custom_world_generation) |
| 1.19.4 | Biome parameter tables can be separate data-pack files | Wiki | [Minecraft Wiki, Dimension definition](https://minecraft.wiki/w/Dimension_definition) |
| 1.20 (snapshot 23w16a) | The chunk statuses `liquid_carvers` and `heightmaps` are removed, and `initialize_light` is added | Wiki | [Minecraft Wiki, Chunk format](https://minecraft.wiki/w/Chunk_format) |
| 1.21.9 (snapshot 25w31a) | Adds `find_top_surface`; the noise router gets `preliminary_surface_level` instead of scanning a density for the surface | Wiki | [Minecraft Wiki, Density function: History](https://minecraft.wiki/w/Density_function#History), [Noise router](https://minecraft.wiki/w/Noise_router) |
| 26.1 (24 March 2026) | The first release with year-based version numbers ("year.drop.hotfix"), after 1.21.11 | Wiki | [Minecraft Wiki, Java Edition 26.1](https://minecraft.wiki/w/Java_Edition_26.1) |
| 26.2 | `interval_select` replaces `weird_scaled_sampler`; sulfur caves are added | Wiki | [Minecraft Wiki, Density function: History](https://minecraft.wiki/w/Density_function#History), [World generation/History](https://minecraft.wiki/w/World_generation/History) |
| 26.3 (15 September 2026) | A large clean-up of the data format: `gradient` replaces `y_clamped_gradient`, `cache` replaces `cache_once`, `cache_2d`, `flat_cache` and `cache_all_in_cell`, `noise` takes the shifts of the removed `shifted_noise`, and many arithmetic functions are added. Density functions and noises are computed in single precision. Noise files describe an fBm configuration | Wiki | [Minecraft Wiki, Density function: History](https://minecraft.wiki/w/Density_function#History), [Noise](https://minecraft.wiki/w/Noise) |
| 26.3, other changes | The `noise`, `surface` and `carvers` chunk statuses become one `terrain` status; surface rules become material rules; aquifers and ore veins move out of the noise router; `worldgen/configured_feature` becomes `worldgen/feature`. Adds dappled forests and abandoned camps | Wiki | [Minecraft Wiki, Chunk format](https://minecraft.wiki/w/Chunk_format), [Noise settings](https://minecraft.wiki/w/Noise_settings), [Configured feature](https://minecraft.wiki/w/Configured_feature), [Java Edition 26.3](https://minecraft.wiki/w/Java_Edition_26.3) |
| 26.4 (in pre-release; planned for December 2026) | `upscale` replaces `interpolated`, `domain_warp` is added, biomes are stored per block, and ice caves are added. These may still change before release | Wiki | [Minecraft Wiki, Density function: History](https://minecraft.wiki/w/Density_function#History), [Chunk format](https://minecraft.wiki/w/Chunk_format), [Java Edition 26.4](https://minecraft.wiki/w/Java_Edition_26.4) |

What mods do at the border between old and new land is compared on the page on [mods](mods.md#what-happens-to-the-games-own-land).

## Seeds across versions

A seed only means something together with a version of the generator.

| Version | What happened to seeds | Evidence | Source |
| --- | --- | --- | --- |
| Infdev, Alpha 1.2.0, Beta 1.8, 1.7.2 | Each changed the generator so that the same seed makes a different world; 1.2.1 made a smaller break | Wiki | [Minecraft Wiki, World seed: Java Edition history](https://minecraft.wiki/w/World_seed#Java_Edition) |
| Beta 1.3 | Seeds can be entered. Text is hashed with Java's `String.hashCode()`, so text seeds give only 2³² different worlds | Wiki | [Minecraft Wiki, World seed: General](https://minecraft.wiki/w/World_seed#General) |
| 1.18 experimental snapshot 1 | Another break; seeds are effectively 48-bit for a while | Wiki | [Minecraft Wiki, World seed: Java Edition history](https://minecraft.wiki/w/World_seed#Java_Edition) |
| 1.18 snapshots 21w41a and 21w43a | The new random number generator brings back 64-bit seeds (bug MC-236650 had reported that 1.18 had only 2⁴⁸ seeds), and seeds are reshuffled twice | Developer, Wiki | [Mojang, Minecraft Snapshot 21w41a](https://www.minecraft.net/en-us/article/minecraft-snapshot-21w41a), [Minecraft Wiki, World seed: Java Edition history](https://minecraft.wiki/w/World_seed#Java_Edition) |
| 1.18.2 | The seed 0 can be used; before, it meant "pick a random seed" | Wiki | [Minecraft Wiki, World seed: Java Edition history](https://minecraft.wiki/w/World_seed#Java_Edition) |
| Bedrock Edition 1.18.30 | Bedrock Edition accepts 64-bit seeds (it started with 32-bit seeds); since 1.18 its terrain and biomes match Java Edition for the same seed, but structures, features, carver caves and mob spawns don't | Wiki | [Minecraft Wiki, World seed: Bedrock Edition history](https://minecraft.wiki/w/World_seed#Bedrock_Edition), [Overlap between editions](https://minecraft.wiki/w/World_seed#Overlap_between_editions) |

## Bedrock Edition

| Version | What changed | Evidence | Source |
| --- | --- | --- | --- |
| Pocket Edition v0.9.0 alpha | The first large change in the mobile edition's generator; old seeds give different worlds | Wiki | [Minecraft Wiki, World generation: History](https://minecraft.wiki/w/World_generation#History), [World seed: Bedrock Edition history](https://minecraft.wiki/w/World_seed#Bedrock_Edition) |
| Bedrock Edition 1.18.0 | The Caves & Cliffs generator, with new caves, mountains and terrain height; the random number generator is replaced in the betas, as in Java Edition | Wiki | [Minecraft Wiki, World seed: Bedrock Edition history](https://minecraft.wiki/w/World_seed#Bedrock_Edition) |
