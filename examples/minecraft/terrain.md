# Minecraft: terrain since 1.18

How Minecraft: Java Edition shapes its Overworld terrain, from 1.18 ("Caves & Cliffs: Part II", November 2021) to the current release, 26.3. This is the `terrain` step of the [chunk steps](README.md#how-it-works). Version notes say where the data format changed. Bedrock Edition generates the same terrain and biomes for the same 64-bit seed, but its generator isn't described by data-pack files: density functions exist only in Java Edition.

## How it works

The terrain is one function of position, the "final density". It is built from noises and simple operations, and a data pack can rewrite it. The [density functions](../../general/density-functions.md) guideline describes this kind of generator in general; this page shows how Minecraft fills it in.

### Climate parameters

Six parameters decide the biome at each position. Three of them also shape the terrain.

| Parameter | Noise router field | What it does | Evidence | Source |
| --- | --- | --- | --- | --- |
| Temperature | `temperature` | Biome choice only, in five levels from cold to hot; it doesn't change the terrain | Wiki | [Minecraft Wiki, World generation: Overworld](https://minecraft.wiki/w/World_generation#Overworld), [Noise router](https://minecraft.wiki/w/Noise_router) |
| Humidity, also called vegetation | `vegetation` | Biome choice only, in five levels from dry to wet | Wiki | [Minecraft Wiki, World generation: Overworld](https://minecraft.wiki/w/World_generation#Overworld) |
| Continentalness | `continents` | Ocean, coast or inland, in ranges from mushroom fields and deep ocean to far inland. Higher values also raise the average terrain height | Wiki | [Minecraft Wiki, World generation: Overworld](https://minecraft.wiki/w/World_generation#Overworld), [Splines](https://minecraft.wiki/w/World_generation#Splines) |
| Erosion | `erosion` | Flat or mountainous, in seven levels: high erosion gives low, flat land, low erosion gives slopes and peaks | Wiki | [Minecraft Wiki, World generation: Overworld](https://minecraft.wiki/w/World_generation#Overworld), [Splines](https://minecraft.wiki/w/World_generation#Splines) |
| Weirdness, also called ridges | `ridges` | Biome variants, such as a bamboo jungle instead of a jungle, and shattered terrain | Wiki, Developer | [Minecraft Wiki, World generation: Overworld](https://minecraft.wiki/w/World_generation#Overworld), [Kniberg, Reinventing Minecraft world generation](https://www.youtube.com/watch?v=ob3VwY4JyzE) |
| Peaks and valleys | Computed from weirdness as 1 − \|3 · \|weirdness\| − 2\| | Terrain height: the "valleys" level is low enough for rivers where continentalness is low or erosion high | Wiki | [Minecraft Wiki, World generation: Overworld](https://minecraft.wiki/w/World_generation#Overworld), [Splines](https://minecraft.wiki/w/World_generation#Splines) |
| Depth | `depth` | Not a noise: about 0 at the surface, growing by 1/128 per block downwards. It decides between surface biomes and cave biomes such as lush caves, dripstone caves and the deep dark | Wiki | [Minecraft Wiki, World generation: Overworld](https://minecraft.wiki/w/World_generation#Overworld) |

| How biomes are chosen | Evidence | Source |
| --- | --- | --- |
| Each biome covers intervals of the six parameters. A position takes the biome whose intervals are closest in this six-dimensional space | Wiki | [Minecraft Wiki, World generation: Overworld](https://minecraft.wiki/w/World_generation#Overworld) |
| The developers describe the surface biome table as a five-dimensional lookup, configured so that biomes that look wrong together, such as desert and snowy peaks, rarely meet. Cave biomes are added on top of them in three dimensions | Developer | [Kniberg, Reinventing Minecraft world generation](https://www.youtube.com/watch?v=ob3VwY4JyzE) |
| Terrain and biomes read the same noises but are configured separately, a "soft coupling": mountain biomes usually land on mountainous terrain, but nothing forces it | Developer | [Kniberg, Reinventing Minecraft world generation](https://www.youtube.com/watch?v=ob3VwY4JyzE) |
| The Overworld and Nether tables are presets in the game's code. A data pack can replace them with its own list of parameter points, in a `multi_noise_biome_source_parameter_list` file (since 1.19.4) | Wiki | [Minecraft Wiki, Dimension definition](https://minecraft.wiki/w/Dimension_definition) |

### From climate to blocks

The stages inside the `terrain` step, in order. Until 26.2 the first stages were the `noise` status, material rules the `surface` status and carvers the `carvers` status.

| Stage | What happens | Evidence | Source |
| --- | --- | --- | --- |
| 1. Splines | Cubic splines map continentalness, erosion and peaks and valleys to a height offset and a vertical stretch factor. The splines are nested: a point on the continentalness curve leads to further curves for erosion and for peaks and valleys | Developer, Wiki | [Kniberg, Reinventing Minecraft world generation](https://www.youtube.com/watch?v=ob3VwY4JyzE), [Minecraft Wiki, World generation: Splines](https://minecraft.wiki/w/World_generation#Splines) |
| 2. 3D density | A 3D noise gives every block a density. A height bias, the developers' "squashing factor", pushes it towards air high up and stone low down, and the height offset moves the whole surface up or down. A weaker bias, as in the Amplified world type, lets more 3D noise through, with more overhangs | Developer, Wiki | [Kniberg, Reinventing Minecraft world generation](https://www.youtube.com/watch?v=ob3VwY4JyzE), [Minecraft Wiki, World generation: 3D noise](https://minecraft.wiki/w/World_generation#3D_noise) |
| 3. Solid or air | Where the final density is above 0, the noise settings' default block is placed (stone in the Overworld). Elsewhere, the aquifer decides between air and fluid | Wiki | [Minecraft Wiki, Noise router](https://minecraft.wiki/w/Noise_router) |
| 4. Noise caves | Caves are part of the same function. Cheese caves are the regions where a noise is high, which gives large chambers. Spaghetti and the thinner noodle caves are the thin band where a noise is close to zero (its absolute value below a constant), which gives long tunnels. Noise pillars stand inside big cheese caves | Developer, Wiki | [Kniberg, Reinventing Minecraft world generation](https://www.youtube.com/watch?v=ob3VwY4JyzE), [Minecraft Wiki, World generation: Noise caves](https://minecraft.wiki/w/World_generation#Noise_caves) |
| 5. Coarse grid | The density is computed at the corners of cells and interpolated in between. Since 26.3 the `interpolated` function sets the cell size; before, the noise settings did. The 26.4 pre-release replaces it with `upscale`, which offers several interpolation modes | Wiki | [Minecraft Wiki, Density function: interpolated](https://minecraft.wiki/w/Density_function#interpolated) |
| 6. Structure beards | Around structures that adapt to the terrain, the `beardifier` raises or cuts the terrain to fit the pieces. Until 26.2 the game added it to the final density on its own; from 26.3 it isn't added implicitly | Wiki | [Minecraft Wiki, Density function: beardifier](https://minecraft.wiki/w/Density_function#beardifier), [Noise router](https://minecraft.wiki/w/Noise_router) |
| 7. Blending | Where new chunks border chunks saved by an older version, blending functions ease the new terrain and biomes into the old ones (since 1.18) | Wiki | [Minecraft Wiki, Java Edition 1.18](https://minecraft.wiki/w/Java_Edition_1.18), [Density function: blend_density](https://minecraft.wiki/w/Density_function#blend_density) |
| 8. Aquifers | Each empty position is empty, flooded (water below sea level) or filled up to a local fluid level, picked per cell of 16 × 40 × 16 blocks. Water or lava is picked per cell of 64 × 40 × 64 blocks; above Y −10 it is always water, and below Y −55 always lava. Noise-shaped barriers keep different fluids, and fluid and air, apart | Wiki | [Minecraft Wiki, World generation: Aquifers](https://minecraft.wiki/w/World_generation#Aquifers) |
| 9. Ore veins | Large copper and iron veins come from three noises (toggle, ridge and gap) between Y −60 and 51. Since 26.3 an `ore_vein` material rule configures them | Wiki | [Minecraft Wiki, World generation: Ore veins](https://minecraft.wiki/w/World_generation#Ore_veins), [Java Edition 26.3 Snapshot 10](https://minecraft.wiki/w/Java_Edition_26.3_Snapshot_10) |
| 10. Material rules | Rules replace the default block by position: grass and dirt near the surface, depending on the depth below it, biome-specific blocks, terracotta bands in badlands, and the deepslate and bedrock transitions. They were called surface rules until 26.3 | Wiki | [Minecraft Wiki, Material rule](https://minecraft.wiki/w/Material_rule) |
| 11. Carvers | Carver caves (branching tunnels, sometimes from a room) and canyons are cut through the result. Each carver has a chance to start in each chunk | Wiki | [Minecraft Wiki, World generation: Carvers](https://minecraft.wiki/w/World_generation#Carvers), [Carver definition](https://minecraft.wiki/w/Carver_definition) |

The demo below follows the climate parameters and stages 1 to 4 and 8 on noises of its own, so a seed doesn't give a Minecraft world: five climate noises, peaks and valleys, the nested splines, the 3D density with its height bias, noise caves, aquifers, and biomes picked as the closest entry in the climate space. Its footer lists what it leaves out, such as the coarse grid, structure beards, blending and carvers.

<div class="demo" data-demo="minecraft-overworld" data-step="8" data-steps="1-8" markdown>

[Interactive demo: the overworld from density functions, steps 1 to 8](../../demos/minecraft-overworld.html#step=8&steps=1-8)

</div>

| Tuning notes from the developers (1.18 experimental snapshots, 2021) | Evidence | Source |
| --- | --- | --- |
| Peaks above about Y 260 are cut off into plateaus, to leave players room to build on top | Developer | [Mojang, New World Generation in Java Available for Testing](https://www.minecraft.net/en-us/article/new-world-generation-java-available-testing) |
| Biome placement was smoothed over several snapshots to reduce "microbiomes" and temperature clashes, such as snow in the middle of a desert | Developer | [Mojang, New World Generation in Java Available for Testing](https://www.minecraft.net/en-us/article/new-world-generation-java-available-testing) |
| Aquifers were tuned so that coastlines and rivers use sea level, and so that caves under oceans connect to the underground more often | Developer | [Mojang, New World Generation in Java Available for Testing](https://www.minecraft.net/en-us/article/new-world-generation-java-available-testing) |
| Aquifers were especially difficult to get right, "a whole separate chapter" | Developer | [Kniberg, Reinventing Minecraft world generation](https://www.youtube.com/watch?v=ob3VwY4JyzE) |

### The noise router

The noise router is the part of the noise settings that names the density function for each job. Its fields in 26.3:

| Field | What it computes | Version notes | Source |
| --- | --- | --- | --- |
| `final_density` | Solid (above 0) or not, for every block | From 26.3 the structure beards are no longer added to it implicitly | [Minecraft Wiki, Noise router](https://minecraft.wiki/w/Noise_router) |
| `chunk_surface_level` | A 2D estimate of the surface height, a little below the real terrain, used by aquifers and material rules | Called `preliminary_surface_level` from 1.21.9 to 26.2; before 1.21.9 the game found it by scanning `initial_density_without_jaggedness` | [Minecraft Wiki, Noise router](https://minecraft.wiki/w/Noise_router) |
| `temperature`, `vegetation`, `continents`, `erosion`, `depth`, `ridges` | The climate parameters, for biome placement only. Terrain shape comes from `final_density`, which reads the same noises | Unchanged since 1.18.2 | [Minecraft Wiki, Noise router](https://minecraft.wiki/w/Noise_router) |
| Aquifer and ore-vein functions | Until 26.2 the router also held `barrier`, `fluid_level_floodedness`, `fluid_level_spread`, `lava` and three vein noises. 26.3 moved the aquifer functions to the `aquifers` field of the noise settings, and the veins to the `ore_vein` material rule | 26.3 | [Minecraft Wiki, Noise router](https://minecraft.wiki/w/Noise_router), [Noise settings](https://minecraft.wiki/w/Noise_settings) |

### Density function types

The types in 26.3, grouped as the Minecraft Wiki groups them. Each is a JSON object in `data/<namespace>/worldgen/density_function`, or inline where another function needs an input.

| Family | Types | What they're for | Source |
| --- | --- | --- | --- |
| Markers | `cache`, `interpolated` (`upscale` in the 26.4 pre-release) | Compute an input once per position, or on a coarse grid | [Minecraft Wiki, Density function: Marker functions](https://minecraft.wiki/w/Density_function#Marker_functions) |
| Noise sampling | `noise` (with optional `shift_x`, `shift_y`, `shift_z` since 26.3), `shift`, `shift_a`, `shift_b`, `old_blended_noise` | Sample a named noise at scaled and optionally offset coordinates; `old_blended_noise` samples a legacy noise | [Minecraft Wiki, Density function: Noise sampling functions](https://minecraft.wiki/w/Density_function#Noise_sampling_functions) |
| Arithmetic | `add`, `sub`, `mul`, `div`, `min`, `max`, `abs`, `clamp`, `square`, `cube`, `sqrt`, `pow`, `log`, `floor`, `ceil`, `round`, and more | Combine and reshape values; many were added in 26.3 | [Minecraft Wiki, Density function: Mathematical density functions](https://minecraft.wiki/w/Density_function#Mathematical_density_functions) |
| Mapped | `gradient`, `spline`, `squeeze`, `lerp` | Map a coordinate to a range, map a value through a cubic spline, or blend two inputs | [Minecraft Wiki, Density function: Mapped density functions](https://minecraft.wiki/w/Density_function#Mapped_density_functions) |
| Conditional | `range_choice`, `interval_select`, `half_negative`, `quarter_negative` | Choose between functions by the value of an input | [Minecraft Wiki, Density function: Conditional density functions](https://minecraft.wiki/w/Density_function#Conditional_density_functions) |
| Other | `beardifier`, `blend_alpha`, `blend_density`, `blend_offset`, `distance_to_point`, `end_outer_islands`, `find_top_surface`, `ore_vein`, `slice` | Structures, blending with old chunks, the End islands, finding a surface, and dropping one axis | [Minecraft Wiki, Density function: Other density functions](https://minecraft.wiki/w/Density_function#Other_density_functions) |
| Noises | A noise file sets the octaves to add up. Since 26.3 it describes a fractal Brownian motion (fBm) configuration (`base_octave`, `octave_count`, `amplitude_modifiers`, `base_amplitude`, `normalize`); before, it had `firstOctave` and `amplitudes` | Turn [noise](../../general/noise.md) into octave sums | [Minecraft Wiki, Noise](https://minecraft.wiki/w/Noise) |
| Precision | Since 26.3, density functions and noises use single-precision floating point in every intermediate step, not double precision | All of the above | [Minecraft Wiki, Density function: History](https://minecraft.wiki/w/Density_function#History) |

### What data packs can change

Java Edition only. Every file is JSON under `data/<namespace>/`, mostly in `worldgen/`. The game's own files have been in the game's `.jar` since 1.19.3, and the community mirrors them for every version.

| Files | What they control | Since | Evidence | Source |
| --- | --- | --- | --- | --- |
| `worldgen/world_preset`, `dimension` | Which dimensions a world has, and for each the generator, the noise settings and the biome source | 1.16.2; world presets since 1.19 | Wiki | [Minecraft Wiki, Custom world generation](https://minecraft.wiki/w/Custom_world_generation), [Dimension definition](https://minecraft.wiki/w/Dimension_definition) |
| `worldgen/noise_settings` | Default block and fluid, sea level, the noise router, material rules, aquifers and the spawn target | 1.16.2 (20w29a) | Wiki | [Minecraft Wiki, Noise settings](https://minecraft.wiki/w/Noise_settings) |
| `worldgen/density_function`, `worldgen/noise` | The terrain function itself and its noises; Mojang wrote that "a lot of the cave generation" became configurable | 1.18.2 | Developer, Wiki | [Mojang, Minecraft Java Edition 1.18.2](https://www.minecraft.net/en-us/article/minecraft-java-edition-1-18-2), [Minecraft Wiki, Density function](https://minecraft.wiki/w/Density_function) |
| `worldgen/multi_noise_biome_source_parameter_list` | Biome parameter tables | 1.19.4 | Wiki | [Minecraft Wiki, Dimension definition](https://minecraft.wiki/w/Dimension_definition) |
| `worldgen/biome`, `worldgen/carver` (`configured_carver` when introduced) | Biomes (climate, features, carvers, mob spawns, colours) and carvers | 1.16.2 (20w28a) | Developer, Wiki | [Mojang, Minecraft Snapshot 20w28a](https://www.minecraft.net/en-us/article/minecraft-snapshot-20w28a), [Minecraft Wiki, Biome definition (Java Edition)](https://minecraft.wiki/w/Biome_definition_%28Java_Edition%29), [Carver definition](https://minecraft.wiki/w/Carver_definition) |
| `worldgen/feature` (`configured_feature` until 26.2), `worldgen/placed_feature` | Features and where they are tried. The feature types themselves are in code; files only configure them | 1.16.2; renamed in 26.3 | Wiki | [Minecraft Wiki, Configured feature](https://minecraft.wiki/w/Configured_feature), [Placed feature](https://minecraft.wiki/w/Placed_feature) |
| `worldgen/structure`, `worldgen/structure_set`, `worldgen/template_pool`, `worldgen/processor_list` | Structures and their placement. Jigsaw structures are fully data-driven; other structure types are placed by code | 1.16.2; structure sets since 1.18.2 | Developer, Wiki | [Mojang, Minecraft Java Edition 1.18.2](https://www.minecraft.net/en-us/article/minecraft-java-edition-1-18-2), [Minecraft Wiki, Structure definition](https://minecraft.wiki/w/Structure_definition) |
| The game's own data | All vanilla worldgen files, stored in the game since 1.19.3 and mirrored per version and snapshot by the community | 1.19.3 | Wiki, Official data | [Minecraft Wiki, Custom world generation](https://minecraft.wiki/w/Custom_world_generation), [mcmeta](https://github.com/misode/mcmeta) |
| Bedrock Edition | No density functions or noise settings. Add-ons can define some jigsaw structures (abandoned camps, trial chambers, trail ruins) and override structure sets | Current | Wiki | [Minecraft Wiki, Jigsaw structure](https://minecraft.wiki/w/Jigsaw_structure), [Structure set](https://minecraft.wiki/w/Structure_set) |

Mods show how far such files reach. Tectonic uses them to lead rivers under mountains, and The Aether to make floating islands from one noise and two ramps ([Mods](mods.md#the-shape-of-the-land)).

### Compared with the Accidental Noise article

Joshua Tippetts' "3D Cube World Level Generation" (2011) builds a Minecraft-*style* generator from modules of his Accidental Noise Library (ANL). It is not Minecraft's code, and Minecraft didn't use it. But its module graph and Minecraft's density functions solve the same problems, and most modules have a close counterpart. The names below are as the Minecraft Wiki's Density function page lists them, current and removed.

| ANL module (2011) | Role in the article | Minecraft, 1.18.2 to 26.2 | Minecraft 26.3 | Sources |
| --- | --- | --- | --- | --- |
| `gradient` | Maps height to a value, the base "sky above, ground below" | `y_clamped_gradient` | `gradient` with `axis` set to `y` (since 26.3 snapshot 6) | [Tippetts](https://accidentalnoise.sourceforge.net/minecraftworlds.html), [Density function: y_clamped_gradient](https://minecraft.wiki/w/Density_function#y_clamped_gradient), [gradient](https://minecraft.wiki/w/Density_function#gradient) |
| `select` with a threshold | Step function: solid on one side, open on the other | `range_choice`; and the final density is cut at 0 by the game itself | `range_choice`, and `interval_select` for several thresholds (since 26.2) | [Tippetts](https://accidentalnoise.sourceforge.net/minecraftworlds.html), [Density function: range_choice](https://minecraft.wiki/w/Density_function#range_choice), [interval_select](https://minecraft.wiki/w/Density_function#interval_select), [Noise router](https://minecraft.wiki/w/Noise_router) |
| `select` with a falloff | Blends smoothly between two terrain types near the threshold | No single function | `lerp` (since 26.3 snapshot 4) | [Tippetts](https://accidentalnoise.sourceforge.net/minecraftworlds.html), [Density function: lerp](https://minecraft.wiki/w/Density_function#lerp) |
| `fractal` (fBm, billow, ridged multifractal) | Octaves of noise for the terrain shapes | `noise`, referencing a noise file with a first octave and amplitudes | `noise`, whose noise file describes an fBm configuration | [Tippetts](https://accidentalnoise.sourceforge.net/minecraftworlds.html), [Density function: noise](https://minecraft.wiki/w/Density_function#noise), [Noise](https://minecraft.wiki/w/Noise) |
| Thresholded ridged multifractal | Caves along the ridges of a noise; in 3D, two of them multiplied to make tunnels | The developer describes spaghetti and noodle caves the same way: the absolute value of a noise below a constant. Functions: `abs`, and `weird_scaled_sampler` (which returns an absolute value) until 26.2 | `abs`, `interval_select` | [Tippetts](https://accidentalnoise.sourceforge.net/minecraftworlds.html), [Kniberg, Reinventing Minecraft world generation](https://www.youtube.com/watch?v=ob3VwY4JyzE), [Density function: weird_scaled_sampler](https://minecraft.wiki/w/Density_function#weird_scaled_sampler) |
| `autocorrect` | Rescales a fractal's output to a known range | No direct counterpart; `clamp` only cuts values off | The noise file's `normalize` field, which sets the expected output range; `clamp` | [Tippetts](https://accidentalnoise.sourceforge.net/minecraftworlds.html), [Density function: clamp](https://minecraft.wiki/w/Density_function#clamp), [Noise](https://minecraft.wiki/w/Noise) |
| `scaleoffset` | Scales and shifts a module's output | `add`, `mul` | `add`, `mul`, and `sub`, `div` (since 26.3) | [Tippetts](https://accidentalnoise.sourceforge.net/minecraftworlds.html), [Density function: Mathematical density functions](https://minecraft.wiki/w/Density_function#Mathematical_density_functions) |
| `translatedomain` | Moves the input coordinates by another module ("turbulence"), which bends the ground | `shifted_noise`, whose shifts are density functions | `noise` with `shift_x`, `shift_y`, `shift_z`; the 26.4 pre-release adds a general `domain_warp` | [Tippetts](https://accidentalnoise.sourceforge.net/minecraftworlds.html), [Density function: shifted_noise](https://minecraft.wiki/w/Density_function#shifted_noise), [domain_warp](https://minecraft.wiki/w/Density_function#domain_warp) |
| `scaledomain` with the y scale at 0 | Makes a noise ignore height, which turns it into a heightmap and removes floating islands | `noise` with `y_scale` 0, and `flat_cache` to compute once per column | `noise` with `y_scale` 0, and `slice` at y = 0 | [Tippetts](https://accidentalnoise.sourceforge.net/minecraftworlds.html), [Noise router](https://minecraft.wiki/w/Noise_router), [Density function: flat_cache](https://minecraft.wiki/w/Density_function#flat_cache), [slice](https://minecraft.wiki/w/Density_function#slice) |
| `cache` | Stores a result so modules that share an input compute it once | `cache_once`, `cache_2d`, `flat_cache`, `cache_all_in_cell` | `cache` | [Tippetts](https://accidentalnoise.sourceforge.net/minecraftworlds.html), [Density function: cache](https://minecraft.wiki/w/Density_function#cache), [cache_2d](https://minecraft.wiki/w/Density_function#cache_2d) |
| `combiner` (multiply, add, …) | Combines modules, for example multiplies the caves into the ground | `mul`, `add`, `min`, `max` | The same | [Tippetts](https://accidentalnoise.sourceforge.net/minecraftworlds.html), [Density function: Mathematical density functions](https://minecraft.wiki/w/Density_function#Mathematical_density_functions) |
| `bias` | Reshapes a value's range through a curve | `spline` and `squeeze` reshape values too, more freely | The same | [Tippetts](https://accidentalnoise.sourceforge.net/minecraftworlds.html), [Density function: spline](https://minecraft.wiki/w/Density_function#spline) |
| Lowland, highland and mountain types, picked by a low-frequency noise through `select` | Terrain types | Nested splines on continentalness, erosion and peaks and valleys change the height offset and squashing factor smoothly, instead of switching between types | The same | [Tippetts](https://accidentalnoise.sourceforge.net/minecraftworlds.html), [Kniberg, Reinventing Minecraft world generation](https://www.youtube.com/watch?v=ob3VwY4JyzE) |
| Not in the article, which has no interpolation module | — | `interpolated`, on a cell size set in the noise settings | `interpolated` with its own cell size (`upscale` in the 26.4 pre-release) | [Persson, Terrain generation, Part 1 (archived)](https://web.archive.org/web/20120129194417/http://notch.tumblr.com/post/3746989361/terrain-generation-part-1), [Density function: interpolated](https://minecraft.wiki/w/Density_function#interpolated) |
| None: the article says an implicit function can't place grass or snow, which need to know their surroundings | Materials | Surface rules, then features | Material rules, then features | [Tippetts](https://accidentalnoise.sourceforge.net/minecraftworlds.html), [Minecraft Wiki, Material rule](https://minecraft.wiki/w/Material_rule) |

The last row is the main difference in design. Both generators answer "solid or air?" with one function of position. The article stops there and says that grass, snow and similar materials need methods that look at the surroundings. Minecraft adds them in later stages: material rules use the depth below the surface, and features check the blocks around them. The demo below builds the article's function step by step, and opens at such a second pass.

<div class="demo" data-demo="terrain-pipeline" data-step="12" markdown>

[Interactive demo: a world from one function, step 12, what a point function cannot do](../../demos/terrain-pipeline.html#step=12)

</div>

| Tool | What it shows | Source |
| --- | --- | --- |
| ANL module reference | What each ANL module does: Gradient, Select, TranslateDomain, ScaleDomain, ScaleOffset, Combiner, Bias, Fractal, Blend, AutoCorrect, … | [Accidental Noise Library, Implicit modules](https://accidentalnoise.sourceforge.net/implicit.html) |
| Density function generator | A browser editor for Minecraft density function files, linked from the Minecraft Wiki | [misode, Density function generator](https://misode.github.io/worldgen/density-function/) |
