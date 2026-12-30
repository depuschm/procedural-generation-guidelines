# Terraria

Terraria (Re-Logic, 2011) is a two-dimensional, side-view sandbox game. When the player creates a world, the game builds the whole finite world at once: the terrain, caves, liquids, biomes, the Dungeon and other structures, ores, chests and plants. It does this with a long, fixed list of named generation passes. Each pass reads and changes the same grid of tiles. This page describes the PC version 1.4.6 (November 2026). The detailed list of passes comes from the 1.4.4.9 code, and the current version may differ in small ways.

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

Terraria is the clearest public example of a pass-based generator. Because every pass can look at what earlier passes left behind, the generator can let sand fall, settle water and lava, add grass to caves that already exist, and keep structures apart. That is the opposite of the implicit approach in Joshua Tippetts' article on cube-world generation, which starts from a 2D terrain "like what you see in games like Terraria" but computes every point on its own, without looking at its neighbours.

A note on evidence: Re-Logic hasn't published a description of its generator. The pass list comes from the [Terraria Wiki](https://terraria.wiki.gg/wiki/World_generation), which reads the game's code, and from [tModLoader](https://github.com/tModLoader/tModLoader/wiki/World-Generation), a community modding API that exposes the game's own world-generation classes. tModLoader is not published by Re-Logic, so this page labels it Analysis, not Official data, even though it is the closest thing to official data for the pass structure. Its stable version is still based on Terraria 1.4.4 ([tModLoader, 1.4.5 update information](https://github.com/tModLoader/tModLoader/issues/5070)). Re-Logic's own words are limited to patch notes and a developer Q&A.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Re-Logic. First released on PC on 16 May 2011. The current PC version is 1.4.6, released on 24 November 2026 | [Terraria Wiki, Desktop version history](https://terraria.wiki.gg/wiki/Desktop_version_history) |
| Generates | One finite world of tiles, background walls and objects: terrain, caves, liquids, biomes, structures such as the Dungeon and the Jungle Temple, ores, chests and plants. These are the game bits and game space layers of the [Hendrikx pyramid](../../general/taxonomy.md) | [Terraria Wiki, World generation](https://terraria.wiki.gg/wiki/World_generation) |
| When | Once, when the player creates a world. It takes from a few seconds to several minutes, depending on the world size and the computer. When Hardmode starts during play, a second, short list of passes changes the existing world | [Terraria Wiki, World generation](https://terraria.wiki.gg/wiki/World_generation), [tModLoader, ModSystem](https://docs.tmodloader.net/docs/stable/class_mod_system.html) |
| World size | Small 4200 × 1200 tiles, medium 6400 × 1800, large 8400 × 2400 (width × height) | [Terraria Wiki, World size](https://terraria.wiki.gg/wiki/World_size) |
| Seed | The full seed has five parts: size, difficulty, evil biome, special seeds and an identifier. A text identifier is turned into a number with CRC-32. Two worlds with the same seed are almost identical, provided the other parts match | [Terraria Wiki, World Seed](https://terraria.wiki.gg/wiki/World_Seed) |
| Approach | Constructive and pass-based: an ordered list of named passes, each a `GenPass`, edits one shared tile map (see the [taxonomy](../../general/taxonomy.md)) | [tModLoader wiki, World Generation](https://github.com/tModLoader/tModLoader/wiki/World-Generation) |

## Adopted references

- `8` [3D Cube World Level Generation](https://accidentalnoise.sourceforge.net/minecraftworlds.html) (Joshua Tippetts): the implicit, one-function approach that this page compares Terraria with, and its own list of what that approach can't do.
- `7` [World generation](https://terraria.wiki.gg/wiki/World_generation) (Terraria Wiki; Wiki): every pass in order, with the text the game shows while it runs and what it does, taken from the 1.4.4.9 code. **Start here** for the pass list.
- `6` [World Generation](https://github.com/tModLoader/tModLoader/wiki/World-Generation) (tModLoader wiki; Analysis): how a pass is built, how mods add passes by name, the seeded random generator, the tile "runner" and shape helpers, and which passes must come before others.
- `6` [Vanilla World Generation Steps](https://github.com/tModLoader/tModLoader/wiki/Vanilla-World-Generation-Steps) (tModLoader wiki; Analysis): the pass names in order, with the warning to find passes by name, never by a counted index.
- `6` [Terraria 1.4.5: Bigger & Boulder - Available Now!](https://forums.terraria.org/index.php?threads/terraria-1-4-5-bigger-boulder-available-now.145773/) (Re-Logic; Developer): the developer's notes on the seed menu, combinable special seeds, secret seeds and world-generation fixes in 1.4.5.

## How it works

The table groups the passes into phases, in the order they run in the 1.4.4.9 list. Pass names are in code font. The Terraria Wiki and the tModLoader list put a few passes in a different place, such as `Floating Islands` and `Slush`, and some passes run only for special seeds.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | `Reset` starts the generator for a new world. Random choices come from one shared generator, `WorldGen.genRand`, which the world seed sets up, so the seed decides almost everything that follows | [Randomness](../../general/randomness.md) | Wiki, Analysis | [Terraria Wiki, World generation](https://terraria.wiki.gg/wiki/World_generation), [tModLoader wiki](https://github.com/tModLoader/tModLoader/wiki/World-Generation) |
| 2 | `Terrain` shapes the surface. Afterwards the world holds only dirt near the surface and stone in the cavern layer | [Terrain](../../specific/terrain/README.md) | Wiki | [Terraria Wiki, World generation](https://terraria.wiki.gg/wiki/World_generation) |
| 3 | Passes such as `Dunes`, `Ocean Sand`, `Tunnels`, `Mount Caves`, `Rocks In Dirt`, `Dirt In Rocks` and `Clay` add sand, hills, surface tunnels and patches of one material inside another | [Terrain](../../specific/terrain/README.md) | Wiki | [Terraria Wiki, World generation](https://terraria.wiki.gg/wiki/World_generation) |
| 4 | `Small Holes`, `Dirt Layer Caves`, `Rock Layer Caves` and `Surface Caves` dig openings and caves. Some small holes are filled with water or lava, depending on depth | [Caves](../../specific/caves/README.md) | Wiki | [Terraria Wiki, World generation](https://terraria.wiki.gg/wiki/World_generation) |
| 5 | Biomes are made by converting tiles that are already there: `Generate Ice Biome` turns dirt and stone inside a trapezoid into snow and ice, and `Jungle` turns them into mud. `Full Desert`, `Mushroom Patches`, `Marble`, `Granite` and `Floating Islands` follow | [Terrain](../../specific/terrain/README.md) | Wiki | [Terraria Wiki, World generation](https://terraria.wiki.gg/wiki/World_generation) |
| 6 | `Dirt To Mud`, `Silt`, `Shinies` and `Webs` scatter materials. `Shinies` places ores as many small random blobs, with larger and more frequent blobs in deeper bands | [Randomness](../../general/randomness.md) | Wiki, Analysis | [Terraria Wiki, World generation](https://terraria.wiki.gg/wiki/World_generation), [tModLoader wiki](https://github.com/tModLoader/tModLoader/wiki/World-Generation) |
| 7 | Large regions are carved: `Underworld` (which also settles all liquid in the world), `Corruption` (the evil biome and its chasms), `Lakes`, `Dungeon` (the whole Dungeon at once), `Mountain Caves`, `Beaches` and `Gems`. `Gems` is the last vanilla pass that uses the tile runner, the blob tool that overwrites tiles | [Dungeons](../../specific/dungeons/README.md) | Wiki, Analysis | [Terraria Wiki, World generation](https://terraria.wiki.gg/wiki/World_generation), [tModLoader wiki](https://github.com/tModLoader/tModLoader/wiki/World-Generation) |
| 8 | The world settles, with the first big structures in between: `Gravitating Sand` lets floating sand fall, then come pyramids, Living Trees, the Jungle Temple and hives, then `Settle Liquids` and `Smooth World` | [Terrain](../../specific/terrain/README.md) | Wiki | [Terraria Wiki, World generation](https://terraria.wiki.gg/wiki/World_generation) |
| 9 | Treasure and small structures: life crystals, statues, buried, surface and water chests, spider caves, pots, Hellforges, traps and other objects. Structure code records the area it used, so that later code doesn't build over it. Chests must come after ores, because the ore pass would break them | [Dungeons](../../specific/dungeons/README.md) | Wiki, Analysis | [Terraria Wiki, World generation](https://terraria.wiki.gg/wiki/World_generation), [tModLoader wiki](https://github.com/tModLoader/tModLoader/wiki/World-Generation) |
| 10 | `Spreading Grass` spreads grass. `Spawn Point` sets the spawn near the horizontal centre of the world, and `Guide` places the first NPC there. Then trees, herbs, weeds, vines, flowers and moss are planted, and `Settle Liquids Again` runs | [Terrain](../../specific/terrain/README.md) | Wiki | [Terraria Wiki, World generation](https://terraria.wiki.gg/wiki/World_generation) |
| 11 | Clean-up and last details: `Tile Cleanup`, `Micro Biomes` (small structures), `Stalac` (stalactites and gem trees), `Remove Broken Traps` and `Final Cleanup` | [Dungeons](../../specific/dungeons/README.md) | Wiki | [Terraria Wiki, World generation](https://terraria.wiki.gg/wiki/World_generation) |
| 12 | Later, in play: when Hardmode starts, a short list of tasks ("Hardmode Good", "Hardmode Evil", "Hardmode Walls" and others) changes the existing world. Mods can change this list too | [Taxonomy](../../general/taxonomy.md) | Analysis | [tModLoader, ModSystem](https://docs.tmodloader.net/docs/stable/class_mod_system.html) |

Mods change the generator by editing the list itself. tModLoader passes the list of passes to each mod before generation starts. A mod finds a vanilla pass by its name, inserts its own pass before or after it, or disables a pass: disabling "Planting Trees", for example, gives a world without trees ([tModLoader, ModSystem](https://docs.tmodloader.net/docs/stable/class_mod_system.html)). Inside a pass, code can read any tile, for example to place ore only next to snow ([tModLoader wiki](https://github.com/tModLoader/tModLoader/wiki/World-Generation)).

Many passes depend on the tiles around a position, not only on the position itself. Jungle grass is added to the caves that earlier passes dug, floating sand is allowed to fall, liquids are settled, and dirt walls are removed from the openings of surface caves ([Terraria Wiki, World generation](https://terraria.wiki.gg/wiki/World_generation)). Each of these needs to know which tiles are next to which.

The demo builds a hill by the sea in this way, with nine animals in place of the passes. All its jobs, faults and counts are its own, not Terraria's. Each animal sees only what the others have left on the map. The reader can put six of them in another order, and then sand hangs in the air, moss drowns and jars break. Of all 720 orders, nine gave a sound hill every time.

<div class="demo" data-demo="one-map-many-hands" data-step="4" data-steps="1-10" markdown>

[Interactive demo: one map, many hands, steps 1 to 10](../../demos/one-map-many-hands.html#step=4&steps=1-10)

</div>

## Pass-based and implicit generation

Tippetts' article and Terraria make worlds that look alike, but they are built in opposite ways. The implicit method computes each point from a function of its position alone. Terraria's passes work on a shared map that earlier passes have already filled.

| Question | Terraria (ordered passes) | Implicit function (Tippetts) | Source |
| --- | --- | --- | --- |
| What can one step see? | Everything earlier passes left in the tile map, such as whether there is snow nearby | Only its own position: the value at a point doesn't depend on the values around it | [tModLoader wiki](https://github.com/tModLoader/tModLoader/wiki/World-Generation), [Tippetts](https://accidentalnoise.sourceforge.net/minecraftworlds.html) |
| Liquids, falling blocks, grass | Dedicated passes settle liquids, let sand fall and spread grass | The article says the method doesn't suit grass and other living things, snow and ice, or water, because they need to know their surroundings | [Terraria Wiki, World generation](https://terraria.wiki.gg/wiki/World_generation), [Tippetts](https://accidentalnoise.sourceforge.net/minecraftworlds.html) |
| Does order matter? | Yes. A pass that overwrites tiles breaks chests and other multi-tile objects placed before it, so large terrain edits come early and objects come late | No. Each point is computed alone, so points can be computed in any order | [tModLoader wiki](https://github.com/tModLoader/tModLoader/wiki/World-Generation), [Tippetts](https://accidentalnoise.sourceforge.net/minecraftworlds.html) |
| How do you extend it? | Add, remove or move a named pass in the list | Combine more functions into the one function | [tModLoader, ModSystem](https://docs.tmodloader.net/docs/stable/class_mod_system.html), [Tippetts](https://accidentalnoise.sourceforge.net/minecraftworlds.html) |
| What is a world? | A finite map, generated completely when the world is created | Any point can be computed when it's needed | [Terraria Wiki, World generation](https://terraria.wiki.gg/wiki/World_generation), [Tippetts](https://accidentalnoise.sourceforge.net/minecraftworlds.html) |
| What does it cost? | A Re-Logic programmer says reducing generation time was one of the team's hardest problems in 1.4, and they relied on profilers | Noise is slow, so the article advises using few fractals and few octaves | [Re-Logic, Journey's End Q&A](https://forums.terraria.org/index.php?threads/behind-the-scenes-of-journeys-end-a-q-a-with-the-programmers-and-artists-of-terraria.102130/), [Tippetts](https://accidentalnoise.sourceforge.net/minecraftworlds.html) |

The two approaches combine well: a function can give the large shape, and later passes can add what needs neighbours. The next demo, on Tippetts' article, shows both. Step 11 computes the terrain one point at a time. Step 12 adds a second pass that looks at each tile's neighbours to let light in, flood caves with water and place grass, dirt and sand.

<div class="demo" data-demo="terrain-pipeline" data-step="12" data-steps="11-12" markdown>

[Interactive demo: a world from one function, steps 11 and 12, with a second pass that looks at neighbours](../../demos/terrain-pipeline.html#step=12&steps=11-12)

</div>

## Versions

| Version | What changed in generation | Source |
| --- | --- | --- |
| 1.0 (16 May 2011) | World generation is part of the first release | [Terraria Wiki, World generation](https://terraria.wiki.gg/wiki/World_generation), [Desktop version history](https://terraria.wiki.gg/wiki/Desktop_version_history) |
| 1.3.4 (15 November 2016) | World seeds appear as an experimental feature | [Terraria Wiki, World Seed](https://terraria.wiki.gg/wiki/World_Seed) |
| 1.4.0.1, Journey's End (16 May 2020) | World seeds become a full feature. The first special seeds arrive: "not the bees" and the Drunk world ("5162020") | [Terraria Wiki, 1.4.0.1](https://terraria.wiki.gg/wiki/1.4.0.1), [Special world seeds](https://terraria.wiki.gg/wiki/Special_world_seeds) |
| 1.4.0.3 to 1.4.3 (2020 to 2021) | More special seeds: For the Worthy, Celebration Mk 10 and The Constant | [Terraria Wiki, Special world seeds](https://terraria.wiki.gg/wiki/Special_world_seeds) |
| 1.4.4 (28 September 2022) | Three more special seeds: No Traps; "Don't dig up", which heavily changes generation so that the player starts in the Underworld; and "Get fixed boi", which combines the main features of the other special seeds | [Terraria Wiki, 1.4.4](https://terraria.wiki.gg/wiki/1.4.4) |
| 1.4.4.9 (17 November 2022) | The last 1.4.4 version. The wiki's pass list is taken from its code, and stable tModLoader is still based on 1.4.4 | [Terraria Wiki, World generation](https://terraria.wiki.gg/wiki/World_generation), [tModLoader, 1.4.5 update information](https://github.com/tModLoader/tModLoader/issues/5070) |
| 1.4.5.0, Bigger and Boulder (27 January 2026) | A seed menu in world creation. Special seeds can be combined, and a seed now reproduces worlds made with special seeds. A new Skyblock seed and new secret seeds. Liquids merge more cleanly during generation, and small worlds get a lower maximum surface height. What were called "secret seeds" before are now "special seeds" | [Re-Logic, 1.4.5 patch notes](https://forums.terraria.org/index.php?threads/terraria-1-4-5-bigger-boulder-available-now.145773/), [Terraria Wiki, 1.4.5.0](https://terraria.wiki.gg/wiki/1.4.5.0), [Special world seeds](https://terraria.wiki.gg/wiki/Special_world_seeds) |
| 1.4.6 (24 November 2026) | Mainly crossplay. The secret seed "creepy crawlies" adds more spider nests | [Terraria Wiki, 1.4.6](https://terraria.wiki.gg/wiki/1.4.6) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Give every pass a stable name, and let other code find passes by name, not by position, because another mod may already have changed the list | [`TAX-8`](../../general/taxonomy.md#TAX-8) | [tModLoader wiki, Vanilla World Generation Steps](https://github.com/tModLoader/tModLoader/wiki/Vanilla-World-Generation-Steps) |
| Draw every random choice from the one generator that the world seed sets up, or the seed stops reproducing the world | [`SEED-1`](../../general/randomness.md#SEED-1) | [tModLoader wiki](https://github.com/tModLoader/tModLoader/wiki/World-Generation) |
| Put every setting that changes generation into the seed that players share: size, difficulty, evil biome and special seeds are part of Terraria's seed | [`SEED-12`](../../general/randomness.md#SEED-12) | [Terraria Wiki, World Seed](https://terraria.wiki.gg/wiki/World_Seed), [Terraria Wiki, 1.4.5.0](https://terraria.wiki.gg/wiki/1.4.5.0) |
| Finish large terrain edits before you place objects, and place objects before decoration, because later terrain edits break what is already placed | [`TERR-9`](../../specific/terrain/README.md#TERR-9) | [tModLoader wiki](https://github.com/tModLoader/tModLoader/wiki/World-Generation) |
| Decide liquids in their own steps after the caves exist: Terraria fills some holes with water or lava by depth, and settles all liquids in later passes | [`CAVE-8`](../../specific/caves/README.md#CAVE-8) | [Terraria Wiki, World generation](https://terraria.wiki.gg/wiki/World_generation) |
| Record the area each structure uses, so that later passes don't build over it | [`DUNG-15`](../../specific/dungeons/README.md#DUNG-15) | [tModLoader wiki](https://github.com/tModLoader/tModLoader/wiki/World-Generation) |
| Use passes that read neighbours for liquids, falling blocks and surface materials, which a function of position alone can't produce | [`DENS-2`](../../general/density-functions.md#DENS-2) | [Terraria Wiki, World generation](https://terraria.wiki.gg/wiki/World_generation), [Tippetts](https://accidentalnoise.sourceforge.net/minecraftworlds.html) |
| Give developers a way to step through passes one at a time and to see when a pass gives a different result from the last run: Terraria's PC version has a world-generation debug mode with snapshots after each pass | [`SEED-1`](../../general/randomness.md#SEED-1) | [Terraria Wiki, World generation](https://terraria.wiki.gg/wiki/World_generation) |
| Treat generation time as part of the design: "no one likes long generation times", so profile the generator | [`TAX-3`](../../general/taxonomy.md#TAX-3) | [Re-Logic, Journey's End Q&A](https://forums.terraria.org/index.php?threads/behind-the-scenes-of-journeys-end-a-q-a-with-the-programmers-and-artists-of-terraria.102130/) |
| Make generator variants easy to find and combine. Re-Logic added a seed menu because players didn't know the special seeds existed, and typing codes was a pain | [`SEED-12`](../../general/randomness.md#SEED-12) | [Re-Logic, 1.4.5 patch notes](https://forums.terraria.org/index.php?threads/terraria-1-4-5-bigger-boulder-available-now.145773/) |

## Tutorials and further reading

- `6` [ModSystem class reference](https://docs.tmodloader.net/docs/stable/class_mod_system.html) (tModLoader docs; Analysis): the hooks that run before, during and after world generation, and the Hardmode task list.
- `6` [Special world seeds](https://terraria.wiki.gg/wiki/Special_world_seeds) (Terraria Wiki; Wiki): the seeds selectable in the seed menu, what each changes and when each was added.
- `5` [Secret world seeds](https://terraria.wiki.gg/wiki/Secret_world_seeds) (Terraria Wiki; Wiki): the hidden seeds of 1.4.5 and 1.4.6, and how the game recognises them.
