# Minecraft: mods that generate in other ways

A mod is a change to a game made by its players. Minecraft's own generator decides block by block with functions of the position, and [the page on its terrain](terrain.md) shows how. Many mods replace that generator or build on top of it, and some solve problems that the game leaves alone: rivers that flow, layers of rock that fit together, cities with a street plan. This page is part of the [Minecraft example](README.md).

It describes twelve mods for people who build generators. They are a choice, and popularity was not the measure. A mod is here if it shows a technique that the game doesn't have, or shows it more clearly, and if its makers' words or its public code let us say how it works. All versions and dates are as of 31 December 2026.

In short:

- **A slow process can run in an endless world if each step belongs to a place.** TerraForged lets raindrops wear down the land in overlapping tiles. In our model of that idea, 3% of the columns along a border come out wrong, against 40% without the overlap ([ReTerraForged, Erosion.java](https://github.com/racoonman2/ReTerraForged/blob/98fd3a28f2ebd638319e797a9138a3418484150f/common/src/main/java/raccoonman/reterraforged/world/worldgen/tile/filter/Erosion.java)).
- **Nobody gets a perfect river.** Of the [five ways compared below](#five-ways-to-make-a-river), each gives something up: the slope, free direction, or the certainty of reaching the sea ([Streams, README of 1.0 beta](https://github.com/delvr/Farseek-Mods/blob/5bf5a8f7da8b7441d33f30a2e651d5d8407265bf/src/streamsMain/README.md)).
- **What is larger than a chunk is planned on a coarser map first**, such as the continents of TerraFirmaCraft and the streets of The Lost Cities ([TerraFirmaCraft, RegionGenerator.java](https://github.com/TerraFirmaCraft/TerraFirmaCraft/blob/bf5646cdc8f9a2130bb7e5f91e716a6d45bdb6a1/src/main/java/net/dries007/tfc/world/region/RegionGenerator.java), [McJty, City generation](https://mcjty.eu/docs/mods/lost-cities/city_generation)).
- **Ask the land before you build.** The bronze dungeon of The Aether looks for rock that is thick enough to hide it. If there is none, it isn't built ([The Aether, BronzeDungeonStructure.java](https://github.com/The-Aether-Team/The-Aether/blob/e07d30e16fbd0f09cc067b39594035e395dcf996/src/main/java/com/aetherteam/aether/world/structure/BronzeDungeonStructure.java)).
- **A world belongs to the generator that began it.** The Lost Cities saves with each world which plan it uses, so that an update doesn't change it ([McJty, City generation](https://mcjty.eu/docs/mods/lost-cities/city_generation)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

A note on evidence. "Developer" means the makers' own words. "Our reading" means that we read the public code or data files and say in our own words what they do. We ran none of the mods. The game makes its world in chunks, columns of 16 × 16 blocks.

## At a glance

| Mod | What it shows | Made by | Minecraft versions | Kept up? | Licence of the code | Source |
| --- | --- | --- | --- | --- | --- | --- |
| TerraForged and its continuation ReTerraForged | Erosion by drops | dags and Won-Ton; racoonman2 | 1.20.2 (ReTerraForged, read here); 1.21.11 (TerraForged, in work) | ReTerraForged's main branch: no, since February 2024. TerraForged: again since December 2026 | MIT | [ReTerraForged, README](https://github.com/racoonman2/ReTerraForged/blob/98fd3a28f2ebd638319e797a9138a3418484150f/README.md), [TerraForged, README for 1.21.11](https://github.com/TerraForged/TerraForged/blob/7b7502f7ddb3a9cd91cf64d7a5d416be7e85c7ab/README.md) |
| Tectonic | A river's line used twice | Apollo | 1.18.2 to 26.3 | Yes, December 2026 | MIT | [Modrinth, Tectonic](https://modrinth.com/mod/tectonic) |
| The Aether | Islands in the air, and dungeons that must fit them | The Aether Team | Beta 1.7.3 to 1.21.1 | Yes, June 2026 | LGPL 3.0 (pictures and sounds: all rights reserved) | [Modrinth, The Aether](https://modrinth.com/mod/aether), [The Aether, README](https://github.com/The-Aether-Team/The-Aether/blob/e07d30e16fbd0f09cc067b39594035e395dcf996/docs/README.md) |
| TerraFirmaCraft | Plates, climate, rock layers, rivers | Bioxx, Kittychanley, AlcatrazEscapee, Dries007 and others | 1.7.10 to 1.21.1 | Yes, December 2026 | EUPL 1.2 | [Modrinth, TerraFirmaCraft](https://modrinth.com/mod/terrafirmacraft), [TerraFirmaCraft, README](https://github.com/TerraFirmaCraft/TerraFirmaCraft/blob/bf5646cdc8f9a2130bb7e5f91e716a6d45bdb6a1/README.md) |
| Streams | Rivers that flow | delvr | 1.12 and 26.2 (beta) | Yes, September 2026 | MIT | [Modrinth, Streams](https://modrinth.com/mod/lkKoniya) |
| The Lost Cities | Streets as a function of the place | McJty | 1.10.2 to 26.4 | Yes, December 2026 | MIT | [Modrinth, The Lost Cities](https://modrinth.com/mod/the-lost-cities) |
| Doomlike Dungeons | Rooms that grow, and a repair pass | Jared Blackburn | 1.12.2 to 1.20.1 | Yes, December 2026 | MIT | [Modrinth, Doomlike Dungeons](https://modrinth.com/mod/doomlike-dungeons), [Doomlike Dungeons, LICENSE](https://github.com/BlackJar72/DoomlikeDungeons/blob/1decb0ee667efe7500f5a17aad8284a027841a05/LICENSE) |
| Recurrent Complex | A maze from pieces, with a look ahead | Lukas Tenbrink (Ivorius) | 1.12.2 | Small changes, August 2026 | MIT | [Recurrent Complex, README](https://github.com/Ivorforce/RecurrentComplex/blob/8cd8d4b18d4d26a466d7e58538aec70d2524751d/README.md), [Recurrent Complex, LICENSE](https://github.com/Ivorforce/RecurrentComplex/blob/8cd8d4b18d4d26a466d7e58538aec70d2524751d/LICENSE) |
| YUNG's API | Limits and conditions for pieces | YUNGNICKYOUNG | 1.18.2 to 26.1.2 | Yes, December 2026 | LGPL 3.0 | [Modrinth, YUNG's API](https://modrinth.com/mod/yungs-api) |
| Mystcraft | Worlds that players write | XCompWiz | 1.2.5 to 1.12.2 | No, last change May 2024 | LGPL 3.0 (Modrinth: all rights reserved) | [Modrinth, Mystcraft](https://modrinth.com/mod/mystcraft), [Mystcraft, LICENSE](https://github.com/Mystcraft/Mystcraft-Legacy/blob/9bc8ddc061845df0cd5ea47f4fdef773cff786ae/LICENSE) |
| Terra | A generator made of text files | Polyhedral Development | 1.13 to 1.21.8; code for 26.3 | Yes, November 2026 | MIT and GPL 3.0 | [Modrinth, Terra](https://modrinth.com/mod/terra), [Terra, README](https://github.com/PolyhedralDev/Terra/blob/05ddc8b8a66e17412670647cce78ef837b091256/README.md) |
| Dynamic Trees | Trees that grow by a signal | ferreusveritas, Max Hyper and others | 1.16.4 to 26.1.2 | Yes, August 2026 | MIT | [Modrinth, Dynamic Trees](https://modrinth.com/mod/dynamictrees), [Dynamic Trees, LICENSE](https://github.com/DynamicTreesTeam/DynamicTrees/blob/8bf66d83ac3a707fe482782fe21d2cb732527c66/LICENSE) |

## Adopted references

- `8` [McJty, City generation](https://mcjty.eu/docs/mods/lost-cities/city_generation) (McJty; Developer): the manual of the street plan, with odds, distances, saved modes and a list of what it can't do.
- `7` [Blackburn, How It Works](https://github.com/BlackJar72/DoomlikeDungeons/blob/1decb0ee667efe7500f5a17aad8284a027841a05/DoomlikeDugeons-HowItWorks.pdf) (Jared Blackburn; Developer): a design paper from the empty grid to a dungeon that can be walked, with reasons and weak spots.
- `6` [TerraFirmaCraft documentation, World Preset](https://terrafirmacraft.github.io/Documentation/1.21.x/worldgen/world-preset/) (TerraFirmaCraft; Developer): how rocks are chosen layer by layer.
- `6` [Dynamic Trees wiki, World generation](https://github.com/DynamicTreesTeam/DynamicTrees/wiki/World-generation) (ferreusveritas; Developer): why large trees can't be grown while the world is made, and what to do instead.
- `6` [Streams, README of 1.0 beta](https://github.com/delvr/Farseek-Mods/blob/5bf5a8f7da8b7441d33f30a2e651d5d8407265bf/src/streamsMain/README.md) (delvr; Developer): one page on what an endless world takes away from a river.
- `6` [Realistic Terrain Generation, VERSIONING.md](https://github.com/Team-RTG/Realistic-Terrain-Generation/blob/e3fe63dd954a93c7cb17fdc8f59d6c14837821c3/docs/VERSIONING.md) (WhichOnesPink; Developer): which updates keep the land and which may bring seams.

## The shape of the land

### Erosion without seams: TerraForged and ReTerraForged

A common way to copy what rain does to land is to let thousands of drops run downhill, take soil where they are fast and leave it where they are slow. That needs a finished map, but Minecraft's world is made in pieces.

| Step | What happens in ReTerraForged for 1.20.2 (our reading) | Source |
| --- | --- | --- |
| 1 | The land is made in tiles of 8 × 8 chunks, 128 blocks wide | [ReTerraForged, PerformanceConfig.java](https://github.com/racoonman2/ReTerraForged/blob/98fd3a28f2ebd638319e797a9138a3418484150f/common/src/main/java/raccoonman/reterraforged/config/PerformanceConfig.java) |
| 2 | Each tile is made larger than needed, by one chunk on every side by default. The margin is thrown away in the end | [ReTerraForged, GeneratorContext.java](https://github.com/racoonman2/ReTerraForged/blob/98fd3a28f2ebd638319e797a9138a3418484150f/common/src/main/java/raccoonman/reterraforged/world/worldgen/GeneratorContext.java) |
| 3 | Every chunk gets its drops, 135 by default, from a random seed made of the chunk's place in the world. Each drop lives for 12 steps | [ReTerraForged, Erosion.java](https://github.com/racoonman2/ReTerraForged/blob/98fd3a28f2ebd638319e797a9138a3418484150f/common/src/main/java/raccoonman/reterraforged/world/worldgen/tile/filter/Erosion.java), [ReTerraForged, BuiltinPresets.java](https://github.com/racoonman2/ReTerraForged/blob/98fd3a28f2ebd638319e797a9138a3418484150f/common/src/main/java/raccoonman/reterraforged/data/preset/settings/BuiltinPresets.java) |

Step 3 is the clever one. Two neighbouring tiles both work on the strip between them, and because the seed belongs to the chunk, both let the same drops fall there. How much does that help? We built a small model and compared the step in height across a tile's border with land worn down in one piece ([how](#how-our-numbers-were-made)).

| Model | Border columns with a wrong step | Mean error in blocks | Source |
| --- | --- | --- | --- |
| No margin | 40.4% | 0.22 | Our model of [ReTerraForged, Erosion.java](https://github.com/racoonman2/ReTerraForged/blob/98fd3a28f2ebd638319e797a9138a3418484150f/common/src/main/java/raccoonman/reterraforged/world/worldgen/tile/filter/Erosion.java) |
| A margin of 16 blocks, but each tile draws its own drops | 38.3% | 0.27 | Our model of [ReTerraForged, Erosion.java](https://github.com/racoonman2/ReTerraForged/blob/98fd3a28f2ebd638319e797a9138a3418484150f/common/src/main/java/raccoonman/reterraforged/world/worldgen/tile/filter/Erosion.java) |
| A margin of 16 blocks, drops drawn by chunk | 3.0% | 0.02 | Our model of [ReTerraForged, Erosion.java](https://github.com/racoonman2/ReTerraForged/blob/98fd3a28f2ebd638319e797a9138a3418484150f/common/src/main/java/raccoonman/reterraforged/world/worldgen/tile/filter/Erosion.java) |
| A margin of 32 blocks, drops drawn by chunk | 1.0% | 0.01 | Our model of [ReTerraForged, Erosion.java](https://github.com/racoonman2/ReTerraForged/blob/98fd3a28f2ebd638319e797a9138a3418484150f/common/src/main/java/raccoonman/reterraforged/world/worldgen/tile/filter/Erosion.java) |

So the margin alone brings almost nothing. Even with shared drops a small error stays, because each drop changes the ground for the next one.

### A river's line, used twice: Tectonic

Tectonic makes larger continents and higher mountains, and describes them in [data files](terrain.md#what-data-packs-can-change), which the game reads without new code. Where the mountains are too high for a river, "terrain gets carved for rivers to continue underground" (Developer, [Modrinth, Tectonic](https://modrinth.com/mod/tectonic)).

The files show how (our reading, version 3.0.25). A river lies where [a certain noise](terrain.md#climate-parameters) is near zero, a line that winds through the land. Tectonic asks the same noise again further down, between heights 32 and 72, but only inland and in mountainous land. There it opens a tunnel. The river outside and the one inside meet because both follow one line ([Tectonic, underground river parameters](https://github.com/Apollounknowndev/tectonic/blob/34241bdb35acda67b5367d49f354c66c05e098e2/src/common/main/resources/resourcepacks/tectonic/data/tectonic/worldgen/density_function/underground_river/parameters.json), [Tectonic, underground river total](https://github.com/Apollounknowndev/tectonic/blob/34241bdb35acda67b5367d49f354c66c05e098e2/src/common/main/resources/resourcepacks/tectonic/data/tectonic/worldgen/density_function/underground_river/total.json)).

### Islands in the air: The Aether

The Aether adds a dimension, a second world behind a portal, made of floating islands. The Minecraft Wiki says that Brandon Pearce (Kingbdogz), later a game designer at Mojang, created it independently in 2010 ([Minecraft Wiki, Kingbdogz](https://minecraft.wiki/w/Kingbdogz)). The project's README speaks of its "original state from 2011". The Aether Team, which looks after the mod today, wants to stay close to that (Developer, [The Aether, README](https://github.com/The-Aether-Team/The-Aether/blob/e07d30e16fbd0f09cc067b39594035e395dcf996/docs/README.md)). We found no page by the makers that settles the date.

The land comes from two data files (our reading, version 1.5.10 for Minecraft 1.21.1). One noise in three dimensions gives each point a value ([The Aether, base_3d_noise_aether.json](https://github.com/The-Aether-Team/The-Aether/blob/e07d30e16fbd0f09cc067b39594035e395dcf996/src/generated/resources/data/aether/worldgen/density_function/base_3d_noise_aether.json)). The point is rock if the value is high enough for its height ([The Aether, skylands.json](https://github.com/The-Aether-Team/The-Aether/blob/e07d30e16fbd0f09cc067b39594035e395dcf996/src/generated/resources/data/aether/worldgen/noise_settings/skylands.json)):

| Height | The noise must be above | Effect | Source |
| --- | --- | --- | --- |
| Up to 8, and from 128 | Never enough | Open sky below and above | Our calculation from [The Aether, skylands.json](https://github.com/The-Aether-Team/The-Aether/blob/e07d30e16fbd0f09cc067b39594035e395dcf996/src/generated/resources/data/aether/worldgen/noise_settings/skylands.json) |
| 24 | 0.33 | Undersides taper off | Our calculation from [The Aether, skylands.json](https://github.com/The-Aether-Team/The-Aether/blob/e07d30e16fbd0f09cc067b39594035e395dcf996/src/generated/resources/data/aether/worldgen/noise_settings/skylands.json) |
| 40 to 56 | 0.18 | Most rock lies here | Our calculation from [The Aether, skylands.json](https://github.com/The-Aether-Team/The-Aether/blob/e07d30e16fbd0f09cc067b39594035e395dcf996/src/generated/resources/data/aether/worldgen/noise_settings/skylands.json) |
| 92 | 0.43 | Few peaks remain | Our calculation from [The Aether, skylands.json](https://github.com/The-Aether-Team/The-Aether/blob/e07d30e16fbd0f09cc067b39594035e395dcf996/src/generated/resources/data/aether/worldgen/noise_settings/skylands.json) |

So two ramps that make rock rarer upwards and downwards are the whole trick. There is no list of islands. The sea level is set below the world, so no water fills the gaps.

The game's own End also has islands, but of another kind. The wiki describes one large island, then about 1,000 blocks of nothing, then smaller islands as far as the world goes ([Minecraft Wiki, The End](https://minecraft.wiki/w/The_End)). For them the game has a noise function of its own ([Minecraft Wiki, Density function](https://minecraft.wiki/w/Density_function)). The Aether uses only general building blocks, so everybody can copy its method with data files.

How its dungeons find a place is told [further down](#a-place-for-a-dungeon-the-aether). An addon by other makers, Deep Aether, brings more biomes to the dimension ([Modrinth, Deep Aether](https://modrinth.com/mod/deep-aether)).

## Rock, climate and rivers

### A world with a cause: TerraFirmaCraft

TerraFirmaCraft overhauls the whole generator, "from adding plate tectonics, to flowing rivers, to mountain ranges" (Developer, [TerraFirmaCraft, README](https://github.com/TerraFirmaCraft/TerraFirmaCraft/blob/bf5646cdc8f9a2130bb7e5f91e716a6d45bdb6a1/README.md)). These are the main steps for 1.21.1:

| Step | What happens | Evidence | Source |
| --- | --- | --- | --- |
| 1 | The world is cut into irregular cells about 12,000 blocks wide. Each is planned as a whole on a coarse map with one point every 128 blocks, in 18 tasks | Our reading | [TerraFirmaCraft, RegionGenerator.java](https://github.com/TerraFirmaCraft/TerraFirmaCraft/blob/bf5646cdc8f9a2130bb7e5f91e716a6d45bdb6a1/src/main/java/net/dries007/tfc/world/region/RegionGenerator.java), [TerraFirmaCraft, Units.java](https://github.com/TerraFirmaCraft/TerraFirmaCraft/blob/bf5646cdc8f9a2130bb7e5f91e716a6d45bdb6a1/src/main/java/net/dries007/tfc/world/region/Units.java) |
| 2 | Each cell is a plate and draws a direction and a speed. Where two plates would move towards each other there are mountains, volcanoes or deep trenches; where they would part, rift seas and ridges | Our reading | [TerraFirmaCraft, AddContinentsAndSetOceanDepths.java](https://github.com/TerraFirmaCraft/TerraFirmaCraft/blob/bf5646cdc8f9a2130bb7e5f91e716a6d45bdb6a1/src/main/java/net/dries007/tfc/world/region/AddContinentsAndSetOceanDepths.java), [TerraFirmaCraft, AddMountainsAndBarrierIslands.java](https://github.com/TerraFirmaCraft/TerraFirmaCraft/blob/bf5646cdc8f9a2130bb7e5f91e716a6d45bdb6a1/src/main/java/net/dries007/tfc/world/region/AddMountainsAndBarrierIslands.java) |
| 3 | Temperature changes from north to south and rain from east to west, both in waves. The sea evens out the temperature and brings rain | Our reading | [TerraFirmaCraft, AnnotateClimate.java](https://github.com/TerraFirmaCraft/TerraFirmaCraft/blob/bf5646cdc8f9a2130bb7e5f91e716a6d45bdb6a1/src/main/java/net/dries007/tfc/world/region/AnnotateClimate.java) |
| 4 | Each place gets a kind of ground: ocean floor, volcanic, land or uplifted | Our reading | [TerraFirmaCraft, ChooseRocks.java](https://github.com/TerraFirmaCraft/TerraFirmaCraft/blob/bf5646cdc8f9a2130bb7e5f91e716a6d45bdb6a1/src/main/java/net/dries007/tfc/world/region/ChooseRocks.java) |
| 5 | The top rock is drawn from a list for that ground, and each rock names the list from which the rock under it comes. Under basalt, for example, lies one from the list called mafic | Developer | [TerraFirmaCraft documentation, World Preset](https://terrafirmacraft.github.io/Documentation/1.21.x/worldgen/world-preset/) |
| 6 | Rivers grow from the coast inland (see below) | Our reading | [TerraFirmaCraft, AddRiversAndLakes.java](https://github.com/TerraFirmaCraft/TerraFirmaCraft/blob/bf5646cdc8f9a2130bb7e5f91e716a6d45bdb6a1/src/main/java/net/dries007/tfc/world/region/AddRiversAndLakes.java) |

Nothing moves in step 2. One look at the arrows says where mountains should be. Step 5 suits any kind of layers: a chain of "what may lie under this" is easy to write and keeps the order believable.

### Rivers that flow: Streams

Streams gives rivers a current. Its version for Minecraft 1.12 had rivers that "flow down the terrain through slopes and waterfalls" (Developer, [Streams, README for 1.12](https://github.com/delvr/Streams/blob/8943c1d1ccc52530683b508812ce88755b3292ac/README.md)). It built them from the mouth upstream (our reading, [Streams, RiverUpstreamComponent.scala](https://github.com/delvr/Streams/blob/8943c1d1ccc52530683b508812ce88755b3292ac/src/main/scala/streams/world/gen/structure/RiverUpstreamComponent.scala)). The new version, a beta for 26.2, has two kinds:

- **Main stems** are long and wide and flow until they find a sea. They stay at sea level all the way and run from east to west, at a fixed distance from each other (Developer, [Streams, README of 1.0 beta](https://github.com/delvr/Farseek-Mods/blob/5bf5a8f7da8b7441d33f30a2e651d5d8407265bf/src/streamsMain/README.md)).
- **Tributaries** are small and come down from the hills. The program takes a square of 8 × 8 chunks beside a main stem, picks two springs on its high edge and an outlet at the bottom, and searches for the path with the least climbing (our reading, [Streams, TributaryBasin.scala](https://github.com/delvr/Farseek-Mods/blob/5bf5a8f7da8b7441d33f30a2e651d5d8407265bf/src/streamsMain/scala/streams/world/gen/segments/TributaryBasin.scala), [Streams, TributaryNode.scala](https://github.com/delvr/Farseek-Mods/blob/5bf5a8f7da8b7441d33f30a2e651d5d8407265bf/src/streamsMain/scala/streams/world/gen/segments/TributaryNode.scala)).

The reason for the straight stems: in an endless world "we cannot know much of the terrain in advance" (Developer, [Streams, README of 1.0 beta](https://github.com/delvr/Farseek-Mods/blob/5bf5a8f7da8b7441d33f30a2e651d5d8407265bf/src/streamsMain/README.md)).

### Five ways to make a river

| Way | How it works | What it is sure of | What it gives up | Source |
| --- | --- | --- | --- | --- |
| From the sea inland (TerraFirmaCraft) | Starts at the coast. Each step must stay on land and may not come nearer to the sea. Then the river is widened downstream | It ends in the sea | Any slope: the water lies at sea level. It can't leave its plate | Our reading of [TerraFirmaCraft, AddRiversAndLakes.java](https://github.com/TerraFirmaCraft/TerraFirmaCraft/blob/bf5646cdc8f9a2130bb7e5f91e716a6d45bdb6a1/src/main/java/net/dries007/tfc/world/region/AddRiversAndLakes.java), [TerraFirmaCraft, River.java](https://github.com/TerraFirmaCraft/TerraFirmaCraft/blob/bf5646cdc8f9a2130bb7e5f91e716a6d45bdb6a1/src/main/java/net/dries007/tfc/world/river/River.java) |
| Spokes (ReTerraForged) | Main rivers run from near the middle of a continent to its coast, and forks branch off | It ends in the sea | Variety: each continent gets a star of rivers | Our reading of [ReTerraForged, BaseRiverGenerator.java](https://github.com/racoonman2/ReTerraForged/blob/98fd3a28f2ebd638319e797a9138a3418484150f/common/src/main/java/raccoonman/reterraforged/world/worldgen/rivermap/river/BaseRiverGenerator.java), [ReTerraForged, SimpleRiverGenerator.java](https://github.com/racoonman2/ReTerraForged/blob/98fd3a28f2ebd638319e797a9138a3418484150f/common/src/main/java/raccoonman/reterraforged/world/worldgen/continent/simple/SimpleRiverGenerator.java) |
| To the lowest neighbour (TerraForged 0.3) | The land is a grid of points, and each sends its water to the lowest one beside it | It runs downhill, and only the surroundings must be known | The sea: a point without a lower neighbour ends the river | Our reading of [TerraForged, RiverGenerator.java](https://github.com/TerraForged/TerraForged/blob/6dd607ebfd41a3b7274e090b1f2cf565d53d1d44/src/main/java/com/terraforged/mod/worldgen/noise/continent/river/RiverGenerator.java) |
| Straight stems and searched side rivers (Streams 1.0) | Described above | The current, and an outlet for each side river | Free direction of the large rivers | [Streams, README of 1.0 beta](https://github.com/delvr/Farseek-Mods/blob/5bf5a8f7da8b7441d33f30a2e651d5d8407265bf/src/streamsMain/README.md) |
| A line in the noise (Tectonic) | A river is where a noise is near zero | Speed: each point can be asked alone | A source, a mouth and a direction | Our reading of [Tectonic, underground river parameters](https://github.com/Apollounknowndev/tectonic/blob/34241bdb35acda67b5367d49f354c66c05e098e2/src/common/main/resources/resourcepacks/tectonic/data/tectonic/worldgen/density_function/underground_river/parameters.json) |

## Cities: The Lost Cities

The Lost Cities covers the land with abandoned towns. Older versions decided chunk by chunk where a street runs. The newer plan is a pure function: the world's seed and a chunk's place are enough to say which road runs there (Developer, [McJty, City generation](https://mcjty.eu/docs/mods/lost-cities/city_generation)).

| Layer | How it is decided | Evidence | Source |
| --- | --- | --- | --- |
| Main roads | Every eighth line of chunks may be one. Each fourth of these always is, the others with a chance of 45%. So gaps are 8 to 32 chunks wide | Developer | [McJty, City generation](https://mcjty.eu/docs/mods/lost-cities/city_generation) |
| Side streets | None, one or two in each direction, straight through a whole block of the main roads. Short dead ends branch off | Developer | [McJty, City generation](https://mcjty.eu/docs/mods/lost-cities/city_generation) |
| Bridges | A main road may cross up to 12 chunks without a city. The chance is drawn once for the whole bridge | Developer | [McJty, City generation](https://mcjty.eu/docs/mods/lost-cities/city_generation), [McJty, Profile options](https://mcjty.eu/docs/mods/lost-cities/profile_options) |
| Highways | At most one hub in each square of 128 × 128 chunks. Two hubs are joined only if each picks the other | Developer | [McJty, City generation](https://mcjty.eu/docs/mods/lost-cities/city_generation) |

The rule for highways is neat. Both ends can work out the answer alone, and they always agree.

Two sentences of the manual fit any generator. Decisions "must not depend on query order, cache warmth, thread identity, or generation timing" ([McJty, Thread safety](https://mcjty.eu/docs/mods/lost-cities/thread_safety)). And "Merely loading an old world does not opt it into new generation" ([McJty, City generation](https://mcjty.eu/docs/mods/lost-cities/city_generation)): the plan in use is saved with each dimension.

## Dungeons and pieces

### Rooms that grow, then a repair: Doomlike Dungeons

In Minecraft, players can dig through any wall, so this mod has no locks and keys. Its design paper describes how a dungeon is made (all Developer):

1. A few important rooms come first: entrances and goals. To join two of them, new rooms sprout from both in turns until they meet ([Blackburn, How It Works](https://github.com/BlackJar72/DoomlikeDungeons/blob/1decb0ee667efe7500f5a17aad8284a027841a05/DoomlikeDugeons-HowItWorks.pdf)).
2. Each room starts as a single tile and grows towards a size drawn before. If it stays too small, it is given up ([Blackburn, How It Works](https://github.com/BlackJar72/DoomlikeDungeons/blob/1decb0ee667efe7500f5a17aad8284a027841a05/DoomlikeDugeons-HowItWorks.pdf)).
3. Rooms get inner walls, pits, pools and doors by chance ([Blackburn, How It Works](https://github.com/BlackJar72/DoomlikeDungeons/blob/1decb0ee667efe7500f5a17aad8284a027841a05/DoomlikeDugeons-HowItWorks.pdf)).
4. A last pass repairs what that has blocked. It searches a way from door to door on which each step costs 1 and each change to the room 16 more. So it finds the way with the fewest changes, and the program makes just those ([Blackburn, How It Works](https://github.com/BlackJar72/DoomlikeDungeons/blob/1decb0ee667efe7500f5a17aad8284a027841a05/DoomlikeDugeons-HowItWorks.pdf)).

The fourth step lets the third one be careless. The paper names weak spots too: a dungeon is built in one go, which can make the game stutter, and it can differ slightly with the side from which the player comes ([Blackburn, How It Works](https://github.com/BlackJar72/DoomlikeDungeons/blob/1decb0ee667efe7500f5a17aad8284a027841a05/DoomlikeDugeons-HowItWorks.pdf)).

### A maze that looks ahead: Recurrent Complex

Recurrent Complex places buildings from files that anybody can add (Developer, [Recurrent Complex wiki, File Types](https://github.com/Ivorforce/RecurrentComplex/wiki/File-Types)). Some are mazes made of hand-built pieces on a grid (our reading). The program puts down pieces at random and takes the last ones back if it gets stuck ([Recurrent Complex, MazeComponentConnector.java](https://github.com/Ivorforce/RecurrentComplex/blob/8cd8d4b18d4d26a466d7e58538aec70d2524751d/src/main/java/ivorius/reccomplex/world/gen/feature/structure/generic/maze/components/MazeComponentConnector.java)). Before each piece it asks an easier question: with the pieces at hand, could the parts that must be joined still be joined through the empty cells? If not, the piece isn't placed ([Recurrent Complex, ReachabilityStrategy.java](https://github.com/Ivorforce/RecurrentComplex/blob/8cd8d4b18d4d26a466d7e58538aec70d2524751d/src/main/java/ivorius/reccomplex/world/gen/feature/structure/generic/maze/rules/ReachabilityStrategy.java)). After too many steps back, the maze is finished with flaws rather than not at all.

### Limits for pieces: YUNG's API

The game builds villages from pieces that ask for a fitting neighbour ([jigsaw structures](structures.md#structures)). YUNG's API keeps that idea and adds limits (our reading):

- A piece can have a highest number, and can be tried before all others ([YUNG's API, YungJigsawPoolElement.java](https://github.com/YUNG-GANG/YUNGs-Mods/blob/fa2cd2c9ca7db4d5ef1642bbaf0199a037519563/YUNGs-API/Common/src/main/java/com/yungnickyoung/minecraft/yungsapi/world/structure/jigsaw/element/YungJigsawPoolElement.java)).
- A piece can have conditions, such as its height, its distance from the start, or another piece nearby ([YUNG's API, StructureConditionType.java](https://github.com/YUNG-GANG/YUNGs-Mods/blob/fa2cd2c9ca7db4d5ef1642bbaf0199a037519563/YUNGs-API/Common/src/main/java/com/yungnickyoung/minecraft/yungsapi/world/structure/condition/StructureConditionType.java)).
- A piece from which nothing could grow on can be swapped for one that closes the end ([YUNG's API, YungJigsawSinglePoolElement.java](https://github.com/YUNG-GANG/YUNGs-Mods/blob/fa2cd2c9ca7db4d5ef1642bbaf0199a037519563/YUNGs-API/Common/src/main/java/com/yungnickyoung/minecraft/yungsapi/world/structure/jigsaw/element/YungJigsawSinglePoolElement.java)).

In YUNG's Better Strongholds this gives a simple rule for the portal room: once, no earlier than eight pieces from the start, and then before anything else ([YUNG's Better Strongholds, hall_doorway.json](https://github.com/YUNG-GANG/YUNGs-Mods/blob/fa2cd2c9ca7db4d5ef1642bbaf0199a037519563/YUNGs-Better-Strongholds/Common/src/main/resources/data/betterstrongholds/worldgen/template_pool/hall_doorway.json)).

### A place for a dungeon: The Aether

An island in the air is a poor building site. The Aether's three dungeons deal with that in three ways (our reading):

| Dungeon | How it is built | How it finds its place | Source |
| --- | --- | --- | --- |
| Bronze | Hand-made rooms, up to eight, joined by a program | It hides inside rock. Before anything is built, the program asks the terrain function about the four corners of the chunk and takes the thickest layer of rock. If none is higher than the boss room, it tries the eight chunks around, then gives up. Every further room must have rock at its corners too. In the end a tunnel is dug until it meets the air | [The Aether, BronzeDungeonStructure.java](https://github.com/The-Aether-Team/The-Aether/blob/e07d30e16fbd0f09cc067b39594035e395dcf996/src/main/java/com/aetherteam/aether/world/structure/BronzeDungeonStructure.java), [The Aether, BronzeDungeonBuilder.java](https://github.com/The-Aether-Team/The-Aether/blob/e07d30e16fbd0f09cc067b39594035e395dcf996/src/main/java/com/aetherteam/aether/world/structurepiece/bronzedungeon/BronzeDungeonBuilder.java) |
| Silver | A hand-made temple, filled by a program: 3 × 3 × 3 cells with stairs and chests, and doors set by a random walk from cell to cell | It may hang free. The height is drawn, but never far below the ground, and a bed of clouds goes under it | [The Aether, SilverDungeonStructure.java](https://github.com/The-Aether-Team/The-Aether/blob/e07d30e16fbd0f09cc067b39594035e395dcf996/src/main/java/com/aetherteam/aether/world/structure/SilverDungeonStructure.java), [The Aether, SilverDungeonBuilder.java](https://github.com/The-Aether-Team/The-Aether/blob/e07d30e16fbd0f09cc067b39594035e395dcf996/src/main/java/com/aetherteam/aether/world/structurepiece/silverdungeon/SilverDungeonBuilder.java) |
| Gold | A hand-made ball of rock, with 8 to 12 smaller balls round it and small caves cut in | It brings its own island. The height is drawn, and the whole is lifted if the entrance would lie in the ground | [The Aether, GoldDungeonStructure.java](https://github.com/The-Aether-Team/The-Aether/blob/e07d30e16fbd0f09cc067b39594035e395dcf996/src/main/java/com/aetherteam/aether/world/structure/GoldDungeonStructure.java) |

The demo asks both questions in a flat sky of its own: how islands come out of one noise and two ramps, and how dormice find rock that is thick enough for an apple cellar. Asking only the four corners misses an open wall in 32 of 100 places there. How often the mod's dungeons meet such a hole, its files don't tell.

<div class="demo" data-demo="a-cellar-in-the-sky" data-step="2" data-steps="1-10" markdown>

[Interactive demo: a cellar in the sky, steps 1 to 10](../../demos/a-cellar-in-the-sky.html#step=2&steps=1-10)

</div>

## Worlds that players write: Mystcraft

In Mystcraft, players put pages into a book and travel to the world, or Age, that it describes. A page can stand for a kind of land, a weather or a sun. "The Age will automatically select symbols to fill in logic it is missing" (Developer, [Modrinth, Mystcraft](https://modrinth.com/mod/mystcraft)).

Behind this is a grammar, a set of rules for how a whole is made of parts (our reading). A world needs land, biomes, weather, light, suns, moons, stars and more ([Mystcraft, GrammarRules.java](https://github.com/Mystcraft/Mystcraft-Legacy/blob/9bc8ddc061845df0cd5ea47f4fdef773cff786ae/src/main/java/com/xcompwiz/mystcraft/data/GrammarRules.java)). The program puts the player's pages in their places and draws the rest by chance ([Mystcraft, GrammarTree.java](https://github.com/Mystcraft/Mystcraft-Legacy/blob/9bc8ddc061845df0cd5ea47f4fdef773cff786ae/src/main/java/com/xcompwiz/mystcraft/grammar/GrammarTree.java)). So a book with few pages still gives a whole world: people fix what they like, and rules complete the rest ([`TAX-61`](../../general/taxonomy.md#TAX-61)).

To keep players from ordering a world full of diamonds, each Age has a number called instability, and a high one brings bad effects. A second page for the same thing, such as two kinds of land, raises it ([Mystcraft, AgeController.java](https://github.com/Mystcraft/Mystcraft-Legacy/blob/9bc8ddc061845df0cd5ea47f4fdef773cff786ae/src/main/java/com/xcompwiz/mystcraft/world/AgeController.java)). The mod also counts the ore in the chunks that were really made and compares it with the normal world ([Mystcraft, ChunkProfiler.java](https://github.com/Mystcraft/Mystcraft-Legacy/blob/9bc8ddc061845df0cd5ea47f4fdef773cff786ae/src/main/java/com/xcompwiz/mystcraft/world/profiling/ChunkProfiler.java)). It judges what came out, not what was asked for.

A living relative is RFTools Dimensions by McJty, up to 26.3, where worlds are put together from collected parts ([McJty, RFTools Dimensions](https://mcjty.eu/docs/mods/rftools-dimensions), [Modrinth, RFTools Dimensions](https://modrinth.com/mod/rftools-dimensions)).

## A tool for others: Terra

Terra reads its world from a pack of text files. It runs as a mod on Fabric and as a plugin on servers such as Paper ([Terra, README](https://github.com/PolyhedralDev/Terra/blob/05ddc8b8a66e17412670647cce78ef837b091256/README.md)). The manual builds a world from one line: a point is solid if a formula is positive there, so 64 minus the height gives flat ground at height 64. Then noise is added. A command loads the pack again while the game runs ([Terra documentation, Terrain](https://terra.polydev.org/config/development/pack-from-scratch/terrain.html)). Biomes are made on a coarse map which is refined stage by stage ([Terra documentation, Biome pipeline](https://terra.polydev.org/config/development/pack-from-scratch/pipeline.html)).

Big Globe by Builderb0y (1.19.2 to 26.3, version 6 all rights reserved) goes a step further: its world is written in small scripts (Developer, [Modrinth, Big Globe](https://modrinth.com/mod/big-globe)). Named values read one another ([Big Globe documentation, ColumnEntry](https://github.com/Builderb0y/BigGlobe/blob/6c26f3574932e3085dbdbe863145bf1f277a7ac5/docs/files/data/modid/bigglobe/worldgen/column_value/ColumnEntry.md)), and each can say where it is valid, so that costly noise is computed only there ([Big Globe documentation, Valid](https://github.com/Builderb0y/BigGlobe/blob/6c26f3574932e3085dbdbe863145bf1f277a7ac5/docs/files/data/modid/bigglobe/worldgen/column_value/Valid.md)).

## Plants: Dynamic Trees

A tree in the game appears in one moment. In Dynamic Trees it grows. A signal with limited energy runs from the root through the branches, picks its way by chance and adds a piece at the end. On the way back, each branch gets about as thick as those it carries together: the square of its radius is the sum of their squares (our reading, [Dynamic Trees, BasicBranchBlock.java](https://github.com/DynamicTreesTeam/DynamicTrees/blob/8bf66d83ac3a707fe482782fe21d2cb732527c66/common/src/main/java/com/dtteam/dynamictrees/block/branch/BasicBranchBlock.java)).

Growing a forest this way while the world is made is too slow: one chunk could take up to a minute (Developer, [Dynamic Trees wiki, World generation](https://github.com/DynamicTreesTeam/DynamicTrees/wiki/World-generation)). So the trees are grown beforehand. The maker let trees of each kind grow in closed chambers and saved each as a short text made from 16 commands, such as go forward, turn north and fork. The goal was 20 variants for each size ([Dynamic Trees wiki, JoCodes](https://github.com/DynamicTreesTeam/DynamicTrees/wiki/JoCodes)). When the world is made, circles are packed side by side, their size taken from a noise that stands for how dense the wood is. Each circle gets a tree of its size, so that no two trees grow into each other ([Dynamic Trees wiki, World generation](https://github.com/DynamicTreesTeam/DynamicTrees/wiki/World-generation)).

## What happens to the game's own land

| Mod | Replaces or adds | Old and new land | Can others change it with data files alone? | Source |
| --- | --- | --- | --- | --- |
| Tectonic | Replaces the shape of the land | Marks the chunks it saves, and hands those without a mark to the game's blending as old land (our reading). A page of its wiki warns of hard borders all the same | Yes, it is a data pack itself | [Modrinth, Tectonic](https://modrinth.com/mod/tectonic), [Tectonic, SerializableChunkDataMixin.java](https://github.com/Apollounknowndev/tectonic/blob/34241bdb35acda67b5367d49f354c66c05e098e2/src/shared/26.2/main/java/dev/worldgen/tectonic/mixin/SerializableChunkDataMixin.java), [Tectonic wiki, Terratonic FAQ](https://github.com/Apollounknowndev/tectonic/wiki/Terratonic-FAQ) |
| ReTerraForged | Replaces land and rivers | We found no statement | Its numbers can be set; the erosion is code | [ReTerraForged, BuiltinPresets.java](https://github.com/racoonman2/ReTerraForged/blob/98fd3a28f2ebd638319e797a9138a3418484150f/common/src/main/java/raccoonman/reterraforged/data/preset/settings/BuiltinPresets.java) |
| TerraFirmaCraft | Replaces everything | A world type of its own | Rocks and settings; the 18 tasks are code | [TerraFirmaCraft documentation, World Preset](https://terrafirmacraft.github.io/Documentation/1.21.x/worldgen/world-preset/) |
| Streams 1.0 beta | Replaces the game's rivers | "Do not use with an existing world!" | Not told | [Streams, README of 1.0 beta](https://github.com/delvr/Farseek-Mods/blob/5bf5a8f7da8b7441d33f30a2e651d5d8407265bf/src/streamsMain/README.md) |
| Terra | Replaces everything | Not told | Yes, that is its purpose | [Terra documentation, Terrain](https://terra.polydev.org/config/development/pack-from-scratch/terrain.html) |
| The Lost Cities | Adds cities to the land | An old world keeps its old plan | Buildings and styles; the street plan by its settings | [McJty, City generation](https://mcjty.eu/docs/mods/lost-cities/city_generation), [McJty, Asset structure](https://mcjty.eu/docs/mods/lost-cities/asset_structure) |
| Doomlike Dungeons, Recurrent Complex, YUNG's API | Add dungeons and buildings | Not told | Themes, building files, and pieces with their limits | [Modrinth, Doomlike Dungeons](https://modrinth.com/mod/doomlike-dungeons), [Recurrent Complex wiki, File Types](https://github.com/Ivorforce/RecurrentComplex/wiki/File-Types), [YUNG's Better Strongholds, hall_doorway.json](https://github.com/YUNG-GANG/YUNGs-Mods/blob/fa2cd2c9ca7db4d5ef1642bbaf0199a037519563/YUNGs-Better-Strongholds/Common/src/main/resources/data/betterstrongholds/worldgen/template_pool/hall_doorway.json) |
| Mystcraft, The Aether | Add worlds beside the game's | No border, because the land is in another dimension | Mystcraft: not told. The Aether: the land; its dungeons are code | [Modrinth, Mystcraft](https://modrinth.com/mod/mystcraft), [The Aether, skylands.json](https://github.com/The-Aether-Team/The-Aether/blob/e07d30e16fbd0f09cc067b39594035e395dcf996/src/generated/resources/data/aether/worldgen/noise_settings/skylands.json) |
| Dynamic Trees | Replaces trees | Not told | Tree shapes are text files | [Dynamic Trees wiki, JoCodes](https://github.com/DynamicTreesTeam/DynamicTrees/wiki/JoCodes) |

The game itself has blended new chunks into old ones since 1.18 ([Minecraft Wiki, Java Edition 1.18](https://minecraft.wiki/w/Java_Edition_1.18)). That smooths a step in the ground, but it can't continue a river that ends at the border.

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Run a slow process on overlapping tiles, and tie every random start to a place in the world. The overlap is of little use without that | [`SIM-4`](../../general/simulation.md#SIM-4), [`SEED-3`](../../general/randomness.md#SEED-3) | [ReTerraForged, Erosion.java](https://github.com/racoonman2/ReTerraForged/blob/98fd3a28f2ebd638319e797a9138a3418484150f/common/src/main/java/raccoonman/reterraforged/world/worldgen/tile/filter/Erosion.java) |
| Grow a river from its mouth inland. Then it can't end on dry land | [Terrain](../../specific/terrain/README.md): no rule yet. [`TERR-20`](../../specific/terrain/README.md#TERR-20) for its width | [TerraFirmaCraft, AddRiversAndLakes.java](https://github.com/TerraFirmaCraft/TerraFirmaCraft/blob/bf5646cdc8f9a2130bb7e5f91e716a6d45bdb6a1/src/main/java/net/dries007/tfc/world/region/AddRiversAndLakes.java) |
| If two things should meet, draw them from the same field, as the river outside and the one in the mountain | [`DENS-8`](../../general/density-functions.md#DENS-8) | [Tectonic, underground river parameters](https://github.com/Apollounknowndev/tectonic/blob/34241bdb35acda67b5367d49f354c66c05e098e2/src/common/main/resources/resourcepacks/tectonic/data/tectonic/worldgen/density_function/underground_river/parameters.json) |
| Plan what is larger than a chunk on a coarser map, and make that plan a function of the seed and the place | [`DENS-15`](../../general/density-functions.md#DENS-15), [`SEED-3`](../../general/randomness.md#SEED-3) | [McJty, City generation](https://mcjty.eu/docs/mods/lost-cities/city_generation), [TerraFirmaCraft, RegionGenerator.java](https://github.com/TerraFirmaCraft/TerraFirmaCraft/blob/bf5646cdc8f9a2130bb7e5f91e716a6d45bdb6a1/src/main/java/net/dries007/tfc/world/region/RegionGenerator.java) |
| Save the way of generating with the world. Before an update, tell players whether their world still opens and whether new land will match | [`SEED-8`](../../general/randomness.md#SEED-8), [`SEED-10`](../../general/randomness.md#SEED-10) | [McJty, City generation](https://mcjty.eu/docs/mods/lost-cities/city_generation), [Realistic Terrain Generation, VERSIONING.md](https://github.com/Team-RTG/Realistic-Terrain-Generation/blob/e3fe63dd954a93c7cb17fdc8f59d6c14837821c3/docs/VERSIONING.md) |
| Look for a place that can hold the thing before you build it. If there may be none, build nothing or bring the ground along | [`DUNG-54`](../../specific/dungeons/README.md#DUNG-54), [`TAX-62`](../../general/taxonomy.md#TAX-62) | [The Aether, BronzeDungeonStructure.java](https://github.com/The-Aether-Team/The-Aether/blob/e07d30e16fbd0f09cc067b39594035e395dcf996/src/main/java/com/aetherteam/aether/world/structure/BronzeDungeonStructure.java), [The Aether, GoldDungeonStructure.java](https://github.com/The-Aether-Team/The-Aether/blob/e07d30e16fbd0f09cc067b39594035e395dcf996/src/main/java/com/aetherteam/aether/world/structure/GoldDungeonStructure.java) |
| Decorate freely, then repair the way through with the fewest changes | [`DUNG-3`](../../specific/dungeons/README.md#DUNG-3), [`CONS-3`](../../general/constraint-solving.md#CONS-3) | [Blackburn, How It Works](https://github.com/BlackJar72/DoomlikeDungeons/blob/1decb0ee667efe7500f5a17aad8284a027841a05/DoomlikeDugeons-HowItWorks.pdf) |
| Before you place a piece, ask an easier question: can the rest still be joined at all? | [`CONS-19`](../../general/constraint-solving.md#CONS-19), [`CONS-6`](../../general/constraint-solving.md#CONS-6) | [Recurrent Complex, ReachabilityStrategy.java](https://github.com/Ivorforce/RecurrentComplex/blob/8cd8d4b18d4d26a466d7e58538aec70d2524751d/src/main/java/ivorius/reccomplex/world/gen/feature/structure/generic/maze/rules/ReachabilityStrategy.java) |
| Give pieces a highest number and a least distance, and close open ends with a piece made for it | [`DUNG-8`](../../specific/dungeons/README.md#DUNG-8), [`DUNG-9`](../../specific/dungeons/README.md#DUNG-9) | [YUNG's API, YungJigsawSinglePoolElement.java](https://github.com/YUNG-GANG/YUNGs-Mods/blob/fa2cd2c9ca7db4d5ef1642bbaf0199a037519563/YUNGs-API/Common/src/main/java/com/yungnickyoung/minecraft/yungsapi/world/structure/jigsaw/element/YungJigsawSinglePoolElement.java), [YUNG's Better Strongholds, hall_doorway.json](https://github.com/YUNG-GANG/YUNGs-Mods/blob/fa2cd2c9ca7db4d5ef1642bbaf0199a037519563/YUNGs-Better-Strongholds/Common/src/main/resources/data/betterstrongholds/worldgen/template_pool/hall_doorway.json) |
| If wishes have a price, measure what was really made instead of the wish | [Taxonomy](../../general/taxonomy.md): no rule yet | [Mystcraft, ChunkProfiler.java](https://github.com/Mystcraft/Mystcraft-Legacy/blob/9bc8ddc061845df0cd5ea47f4fdef773cff786ae/src/main/java/com/xcompwiz/mystcraft/world/profiling/ChunkProfiler.java) |
| Grow slow things beforehand, save them as short texts, and give each copy room of its own size | [`VEG-4`](../../specific/vegetation/README.md#VEG-4), [`VEG-10`](../../specific/vegetation/README.md#VEG-10) | [Dynamic Trees wiki, JoCodes](https://github.com/DynamicTreesTeam/DynamicTrees/wiki/JoCodes), [Dynamic Trees wiki, World generation](https://github.com/DynamicTreesTeam/DynamicTrees/wiki/World-generation) |

## What the sources don't tell

We can't say how often a method fails or how much time it takes. For about half of the mods we found no word on the border between old and new land. ReTerraForged's code is almost three years old, and the new TerraForged may work differently. The wiki pages of Dynamic Trees go back to Minecraft 1.7, and details may have changed.

## How our numbers were made

**The seams.** Our program wears down made-up land with drops, with the default numbers of ReTerraForged: 135 drops for each chunk, 12 steps, a brush with a radius of 4 blocks, tiles of 128 blocks. For 40 pieces of land we compared 128 rows across a border, 5,120 columns in all, with the same land worn down in one piece. A step counts as wrong if it differs after rounding to whole blocks. A second program in another language gave the same counts. On flatter and steeper land, the 3.0% became 3.8% and 5.4%, and with 250 drops for each chunk 6.3%. This is a model of the idea, not the mod, whose land is different and is smoothed afterwards ([ReTerraForged, Erosion.java](https://github.com/racoonman2/ReTerraForged/blob/98fd3a28f2ebd638319e797a9138a3418484150f/common/src/main/java/raccoonman/reterraforged/world/worldgen/tile/filter/Erosion.java)).

**The islands.** We solved the file's formula for the noise value at which air turns to rock, at 15 heights, once by algebra and once by trying values in a second program. Both gave the same numbers ([The Aether, skylands.json](https://github.com/The-Aether-Team/The-Aether/blob/e07d30e16fbd0f09cc067b39594035e395dcf996/src/generated/resources/data/aether/worldgen/noise_settings/skylands.json)).
