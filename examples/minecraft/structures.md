# Minecraft: biomes, features and structures

How Minecraft: Java Edition 26.3 places biomes, features and structures: the `structure_starts`, `structure_references`, `biomes` and `features` [chunk steps](README.md#how-it-works). This page is brief and links the Minecraft Wiki pages for the details. How the climate parameters choose a biome is on the [terrain page](terrain.md#climate-parameters).

## How it works

### Biomes

| Topic | What happens | Evidence | Source |
| --- | --- | --- | --- |
| How many | Java Edition has 67 biome types: 56 in the Overworld, 5 in the Nether, 5 in the End, and one used only by a superflat preset. Bedrock Edition has 89, of which 27 are unused | Wiki | [Minecraft Wiki, Biome](https://minecraft.wiki/w/Biome) |
| Biome sources | Each dimension names a biome source. The Overworld and the Nether use `multi_noise` with a preset parameter table; the End uses `the_end`, which picks its biomes by the distance from the origin and the erosion value; `fixed` and `checkerboard` are for custom worlds | Wiki | [Minecraft Wiki, Dimension definition](https://minecraft.wiki/w/Dimension_definition) |
| Resolution | Biomes are stored per cell of 4 × 4 × 4 blocks. In the 26.4 pre-release they are stored per block | Wiki | [Minecraft Wiki, Dimension definition](https://minecraft.wiki/w/Dimension_definition), [Chunk format](https://minecraft.wiki/w/Chunk_format) |
| What a biome defines | Its climate, its carvers, its features for each decoration step, its mob spawns, and sky, water, grass and foliage colours | Wiki | [Minecraft Wiki, Biome definition (Java Edition)](https://minecraft.wiki/w/Biome_definition_%28Java_Edition%29), [Custom world generation](https://minecraft.wiki/w/Custom_world_generation) |
| Cave biomes | Chosen by the depth parameter together with the other parameters: dripstone caves, lush caves, the deep dark, sulfur caves (since 26.2), and ice caves (in the 26.4 pre-release) | Wiki | [Minecraft Wiki, World generation: Overworld](https://minecraft.wiki/w/World_generation#Overworld), [World generation/History](https://minecraft.wiki/w/World_generation/History) |
| Bedrock Edition | Since 1.18, the same 64-bit seed gives the same biomes in both editions | Wiki | [Minecraft Wiki, World seed: Overlap between editions](https://minecraft.wiki/w/World_seed#Overlap_between_editions) |

### Features

Features are small decorations, such as ores, trees, plants and lakes. Structure pieces are placed in the same step, and the two together are called decorations.

| Topic | What happens | Evidence | Source |
| --- | --- | --- | --- |
| Size | A feature can write blocks only in the 3 × 3 chunks around the chunk it is placed in. Features are placed per chunk and can't be found with commands, unlike structures | Wiki | [Minecraft Wiki, Custom world generation](https://minecraft.wiki/w/Custom_world_generation) |
| Which features | The game collects the biomes of the chunk and its 8 neighbours and makes the list of features those biomes allow | Wiki | [Minecraft Wiki, World generation: Generation](https://minecraft.wiki/w/World_generation#Generation) |
| Order | In each decoration step, structure pieces are placed first, then features. Each feature has placement rules: how many attempts, where in the chunk, and checks on the biome and the blocks around | Wiki | [Minecraft Wiki, World generation: Generation](https://minecraft.wiki/w/World_generation#Generation) |
| Data | A configured feature sets the options of a feature type, and the types themselves are code. A placed feature adds placement modifiers, such as a count, a height range or a biome filter | Wiki | [Minecraft Wiki, Configured feature](https://minecraft.wiki/w/Configured_feature), [Placed feature](https://minecraft.wiki/w/Placed_feature) |
| Order dependence | Features can spill into neighbouring chunks that already have their features, so the result can depend on the order chunks were generated in | Wiki | [Minecraft Wiki, Feature](https://minecraft.wiki/w/Feature) |

The 11 decoration steps, in the order they run:

| Step | Name | Examples in vanilla 26.3 | Source |
| --- | --- | --- | --- |
| 1 | `raw_generation` | Small End islands | [Minecraft Wiki, World generation: Decoration steps](https://minecraft.wiki/w/World_generation#Decoration_steps) |
| 2 | `lakes` | Lava lakes | [Minecraft Wiki, World generation: Decoration steps](https://minecraft.wiki/w/World_generation#Decoration_steps) |
| 3 | `local_modifications` | Amethyst geodes, icebergs | [Minecraft Wiki, World generation: Decoration steps](https://minecraft.wiki/w/World_generation#Decoration_steps) |
| 4 | `underground_structures` | Trial chambers, buried treasure, mineshafts, trail ruins, monster rooms, fossils | [Minecraft Wiki, World generation: Decoration steps](https://minecraft.wiki/w/World_generation#Decoration_steps) |
| 5 | `surface_structures` | All other structures, including strongholds, desert wells, blue ice patches | [Minecraft Wiki, World generation: Decoration steps](https://minecraft.wiki/w/World_generation#Decoration_steps) |
| 6 | `strongholds` | Unused | [Minecraft Wiki, World generation: Decoration steps](https://minecraft.wiki/w/World_generation#Decoration_steps) |
| 7 | `underground_ores` | Ore blobs, and sand, gravel and clay disks | [Minecraft Wiki, World generation: Decoration steps](https://minecraft.wiki/w/World_generation#Decoration_steps) |
| 8 | `underground_decoration` | Infested block blobs, Nether blobs and ores | [Minecraft Wiki, World generation: Decoration steps](https://minecraft.wiki/w/World_generation#Decoration_steps) |
| 9 | `fluid_springs` | Water and lava springs | [Minecraft Wiki, World generation: Decoration steps](https://minecraft.wiki/w/World_generation#Decoration_steps) |
| 10 | `vegetal_decoration` | Trees, bamboo, cacti, kelp and other plants | [Minecraft Wiki, World generation: Decoration steps](https://minecraft.wiki/w/World_generation#Decoration_steps) |
| 11 | `top_layer_modification` | Freezing the top layer (snow and ice) | [Minecraft Wiki, World generation: Decoration steps](https://minecraft.wiki/w/World_generation#Decoration_steps) |

The demo follows small things from the first try to the finished land, on hills of its own. Then two hedgehogs walk through the same land on different ways, and the two results aren't quite the same. The wiki says that this can happen in the game too, "depending on the players' travel routes" ([Minecraft Wiki, Feature](https://minecraft.wiki/w/Feature)). How often it does there isn't known; the demo's shares are its own, and so are the ways out that it compares.

<div class="demo" data-demo="same-seed-another-walk" data-step="7" data-steps="1-10" markdown>

[Interactive demo: same seed, another walk, steps 1 to 10](../../demos/same-seed-another-walk.html#step=7&steps=1-10)

</div>

### Structures

Structures are large decorations, such as villages, strongholds and ocean monuments. The [Structure](https://minecraft.wiki/w/Structure) page of the Minecraft Wiki lists them all.

| Topic | What happens | Evidence | Source |
| --- | --- | --- | --- |
| Placement | Structures belong to structure sets. Most sets use `random_spread`: a grid of cells `spacing` chunks wide, one attempt per cell at a random offset that keeps at least `separation` chunks between attempts, randomised by the seed and the set's own `salt`. A `frequency` can skip attempts. Strongholds use `concentric_rings` instead | Wiki | [Minecraft Wiki, Structure set](https://minecraft.wiki/w/Structure_set), [World generation: Structures](https://minecraft.wiki/w/World_generation#Structures) |
| Biome check | At each attempt a structure from the set is chosen. If the biome there doesn't allow it, no structure is placed | Wiki | [Minecraft Wiki, World generation: Structures](https://minecraft.wiki/w/World_generation#Structures) |
| Surface check | Since 1.18 some structures, such as desert pyramids, jungle temples and woodland mansions, also depend on the surface height near the attempt, so tools that only compute biomes can report false positions | Analysis | [Cubiomes](https://github.com/Cubitect/cubiomes) |
| Three steps | `structure_starts` lays out every piece of a structure that starts in the chunk; `structure_references` tells nearby chunks about it; the `features` step places the part of each piece that lies in the chunk | Wiki | [Minecraft Wiki, World generation: Structures](https://minecraft.wiki/w/World_generation#Structures) |
| Size and terrain | Structures are placed globally, can be found with `/locate`, and can add or remove terrain around their pieces | Wiki | [Minecraft Wiki, Custom world generation](https://minecraft.wiki/w/Custom_world_generation) |
| Jigsaw structures | A start piece is picked from a template pool. Each jigsaw block in a placed piece asks for a connecting piece from its target pool, which must match by name and orientation, stay in the bounding box and not overlap other pieces, up to a maximum depth. Processors then change blocks in each piece | Wiki | [Minecraft Wiki, Jigsaw structure](https://minecraft.wiki/w/Jigsaw_structure), [Template pool](https://minecraft.wiki/w/Template_pool) |
| Which use jigsaw | Pillager outposts (Java Edition only), villages, bastion remnants, ancient cities, trail ruins, trial chambers and abandoned camps | Wiki | [Minecraft Wiki, Jigsaw structure](https://minecraft.wiki/w/Jigsaw_structure) |
| Hardcoded structures | Other types, such as buried treasure, desert pyramids and Nether fortresses, are placed by code; their files only set common options | Wiki | [Minecraft Wiki, Structure definition](https://minecraft.wiki/w/Structure_definition) |
| Bedrock Edition | Placement parameters are mostly similar, with small differences, but structures generate differently for the same seed. Most jigsaw structures are hardcoded in Bedrock Edition; only abandoned camps, trial chambers and trail ruins are data-driven | Wiki | [Minecraft Wiki, World generation: Structures](https://minecraft.wiki/w/World_generation#Structures), [Jigsaw structure](https://minecraft.wiki/w/Jigsaw_structure), [World seed: Overlap between editions](https://minecraft.wiki/w/World_seed#Overlap_between_editions) |

YUNG's API, a mod, adds limits and conditions to such pieces: a highest number, a least distance from the start, a piece that closes an open end ([Mods](mods.md#limits-for-pieces-yungs-api)).

The demo builds hamlets in this way, with land, pieces and numbers of its own. From the game it takes only the grid of 34 chunks with a gap of 8, which the wiki gives for villages, and the order of the steps ([Minecraft Wiki, Structure set](https://minecraft.wiki/w/Structure_set), [Jigsaw structure](https://minecraft.wiki/w/Jigsaw_structure)). It also shows what a shared salt does, what happens without a second list, and why a plan made beforehand comes out the same in whatever order the chunks are built.

<div class="demo" data-demo="a-village-at-its-open-ends" data-step="5" data-steps="1-9" markdown>

[Interactive demo: a village that grows at its open ends, steps 1 to 9](../../demos/a-village-at-its-open-ends.html#step=5&steps=1-9)

</div>
