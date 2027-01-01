<!-- rule-prefix: DENS -->
# Density functions

Scope: implicit generators, where a function of position returns a value (a density, or solid versus air) and is built as a graph of small modules. This page covers when such a function is enough, how to build and speed up the graph, and which parts of a world need explicit passes that look at neighbours instead. Terrain and caves built this way are in [terrain](../specific/terrain/README.md) and [caves](../specific/caves/README.md). The noise functions inside the graph are in [noise](noise.md), and seeds in [randomness](randomness.md). Turning a field into a mesh, with marching cubes and the methods that followed it, is in [meshes and models](../specific/meshes/README.md).

<!-- first -->
**Good to know first:** [Land from numbers](../specific/terrain/README.md#height-from-noise). The [learning paths](learning-paths.md) put all ideas in order.
<!-- /first -->

> Entries are sorted by score from 1 to 10 ([criteria](../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

## Adopted references

- `8` [3D Cube World Level Generation](https://accidentalnoise.sourceforge.net/minecraftworlds.html) (Joshua Tippetts, Accidental Noise Library, 2011): **start here.** Builds side-view and 3D block terrain from one module graph: gradient, select, domain translation and scaling, terrain types, caves and caching. It also says plainly what an implicit method cannot do.
- `8` [Generating Complex Procedural Terrains Using the GPU](https://developer.nvidia.com/gpugems/gpugems3/part-i-geometry/chapter-1-generating-complex-procedural-terrains-using-gpu) (Ryan Geiss, GPU Gems 3, NVIDIA): the same idea for smooth terrain. A density function that is positive inside rock starts as a ground plane, then gains noise octaves, domain warping, floors and terraces, and is meshed with marching cubes on the GPU.
- `8` [Distance functions](https://iquilezles.org/articles/distfunctions/) (Inigo Quilez): signed distance functions for primitives, and the operations that combine them (union, subtraction, intersection, smooth union, repetition). It is a related implicit idea from rendering: a function of position that measures the distance to a surface.
- `7` [Implicit Modules](https://accidentalnoise.sourceforge.net/implicit.html) (Accidental Noise Library documentation): what each module of the article does, including Select with threshold and falloff, TranslateDomain, ScaleDomain, Bias, Combiner, AutoCorrect and Cache. Any parameter can be a constant or another module.
- `7` [Density function](https://minecraft.wiki/w/Density_function) (Minecraft Wiki): the module types of Minecraft Java Edition's data-driven terrain, with the history of each type since 1.18.2.
- `7` [Noise router](https://minecraft.wiki/w/Noise_router) (Minecraft Wiki): how Minecraft wires its density functions together. `final_density` decides solid or air for each block, and separate functions feed biome placement.

## How it works

An implicit generator answers one question for any point: what is here? It takes coordinates, returns a value, and never looks at neighbouring points. In [Astroneer](../examples/astroneer/README.md) the value is a density: above 0 there's ground, below 0 there's air, and digging takes away from it ([Game Developer, 2019](https://www.gamedeveloper.com/design/what-i-astroneer-i-s-devs-learned-while-leaving-early-access)). The demo builds a small planet from such numbers. A volcano, a bridge and a cave each only add to them or take away:

<div class="demo" data-demo="a-planet-is-a-number-for-every-point" data-step="3" data-steps="1-8" markdown>

[Interactive demo: a planet is a number for every point, steps 1 to 8](../demos/a-planet-is-a-number-for-every-point.html#step=3&steps=1-8)

</div>

Tippetts' article builds a whole block world this way. A gradient along the vertical axis gives "solid below, open above". A select module turns it into a sharp step at a threshold. Adding a fractal to the input coordinates before the gradient sees them (turbulence, or translating the domain) makes hills, and because the shift differs at every height, also overhangs and floating islands.

<div class="demo" data-demo="terrain-pipeline" data-step="2" data-steps="1-4" markdown>

[Interactive demo: a world from one function, steps 1 to 4, from a gradient to turbulence](../demos/terrain-pipeline.html#step=2&steps=1-4)

</div>

Each step is a module, and modules take other modules as inputs, so the generator is a graph. The modules fall into a few kinds: generators (gradient, noise fractals, spheres), modules that change the output (scale and offset, bias, clamp), modules that change the input coordinates (translate, scale or rotate the domain), combiners (add, multiply, minimum, maximum) and selectors (select, blend). [libnoise](https://libnoise.sourceforge.net/docs/group__modules.html) groups its modules the same way, [FastNoise2](https://github.com/Auburn/FastNoise2) builds them as a node graph, and Minecraft Java Edition stores its world shape as a tree of [density functions](https://minecraft.wiki/w/Density_function) in data packs.

Noise is slow, and the cost grows with every module. Each octave of each fractal is one more noise sample at every point, in 3D for every block of a volume. A sub-graph that two modules read, such as the terrain function that both the ground and the caves use, runs twice unless it is cached. Slow noise is the first drawback Tippetts lists ([Tippetts, 3D Cube World Level Generation](https://accidentalnoise.sourceforge.net/minecraftworlds.html)).

<div class="demo" data-demo="terrain-pipeline" data-step="10" data-steps="10-11" markdown>

[Interactive demo: a world from one function, steps 10 and 11, caching and the cost of noise](../demos/terrain-pipeline.html#step=10&steps=10-11)

</div>

A field made of many shapes can skip most of its evaluations. As of 2015, Dreams kept each sculpture as a list of 1 to 100,000 shapes, joined by a soft minimum that equals the hard minimum once two values are more than a radius apart. Its evaluator starts from a coarse grid, gives each cell a list of the shapes that could still affect it, and splits the cells near the surface while shortening their lists; on test models that saved well over 99% of the work of evaluating every shape everywhere ([Evans, slides 22 to 34](https://advances.realtimerendering.com/s2015/AlexEvans_SIGGRAPH-2015-sml.pdf)).

<div class="demo" data-demo="dreams-edits" data-step="6" data-steps="3-7" markdown>

[Interactive demo: the soft blend, brute force and an evaluator that culls edits per cell, steps 3 to 7](../demos/dreams-edits.html#step=6&steps=3-7)

</div>

Space Engineers skips work by block instead. Each asteroid is two filled and two removed shapes whose surfaces noise pushes in and out by at most a set amount, so every shape has bounds. Asked for a block of voxels, the provider marks it empty or full from those bounds without reading any noise, and evaluates sample by sample only the blocks that a surface may cross; the detail noise is read only within 6 m of a surface ([SpaceEngineers repository](https://github.com/KeenSoftwareHouse/SpaceEngineers)). The demo below does this in two dimensions, with shapes and noise of its own ([`DENS-12`](#DENS-12)).

<div class="demo" data-demo="recipe-asteroids" data-step="7" data-steps="6-8" markdown>

[Interactive demo: asteroids kept as a recipe, noise, bounds and levels of detail, steps 6 to 8](../demos/recipe-asteroids.html#step=7&steps=6-8)

</div>

The list of rules can also change while the game runs. In [Star Wars Galaxies](../examples/star-wars-galaxies/README.md) the ground of each planet was a stack of rules, many of them with an area, and a rule could be attached to an object. A camp on a cliff made its own little ledge, and when the camp was deleted, its rule went with it and the cliff was as before. The price is that every point has to check every rule: hundreds of them slowed the calculation down, so the artists had a budget ([Koster, SWG's Dynamic World](https://www.raphkoster.com/2015/04/20/swgs-dynamic-world/)). The demo below does this with an island, rules and numbers of its own.

<div class="demo" data-demo="land-from-rules" data-step="8" data-steps="7-9" markdown>

[Interactive demo: a land from a stack of rules, steps 7 to 9](../demos/land-from-rules.html#step=8&steps=7-9)

</div>

**One curve for points and for a density.** A density function answers how much of something belongs at a spot. The same shape can also place single points. [Gaia Sky](../examples/gaia-sky/README.md) draws the arms of a galaxy both ways: stars are placed one by one near a curve, and gas is a density that uses the same curve, so the two show one galaxy. Noise in the density must not be finer than the grid that it is worked out on ([galgen.billboard.comp.glsl](https://github.com/langurmonkey/gaiasky/blob/c3ba10af67796a4cfb1d772200a31eb15fdb790b/assets/shader/compute/galgen.billboard.comp.glsl), [galaxy.glsl](https://github.com/langurmonkey/gaiasky/blob/c3ba10af67796a4cfb1d772200a31eb15fdb790b/assets/shader/lib/galaxy.glsl), [demo](../demos/a-galaxy-from-its-class.html#step=5)).

Minecraft's set of functions changes between versions. Java Edition 26.3 (September 2026) replaced `y_clamped_gradient` with `gradient`, renamed `cache_once` to `cache`, removed `cache_2d`, `flat_cache` and `shifted_noise` (the `noise` function gained shift fields instead), and switched evaluation to single precision. Java Edition 26.4, in pre-release now, replaces `interpolated` with `upscale` and adds `domain_warp`. `range_choice` and `spline` remain ([Minecraft Wiki, Density function](https://minecraft.wiki/w/Density_function)).

The demo below builds an overworld in the manner of Minecraft from one density function: splines that turn climate noises into a height offset and a factor, a height bias plus 3D noise, solid wherever the density is above zero, and caves as more terms of the same function.

<div class="demo" data-demo="minecraft-overworld" data-step="4" data-steps="3-6" markdown>

[Interactive demo: the overworld from density functions, steps 3 to 6](../demos/minecraft-overworld.html#step=4&steps=3-6)

</div>

Evaluating one point at a time has a price: the function cannot ask about its surroundings. Tippetts writes that grass and other living things, snow, ice and water need explicit methods, which analyse or simulate the environment: how much sunlight does a block get, is there water nearby, where does water flow? So the usual design is a pure function for the shape, followed by passes that look at neighbours. Minecraft works this way too: `final_density` places stone or air, then surface rules replace the top blocks, carvers cut caves, and features such as trees come in a later step ([Minecraft Wiki, World generation](https://minecraft.wiki/w/World_generation)).

<div class="demo" data-demo="terrain-pipeline" data-step="12" data-steps="12-12" markdown>

[Interactive demo: a world from one function, step 12, a pass that looks at neighbours](../demos/terrain-pipeline.html#step=12&steps=12-12)

</div>

The last demo of this part shows how little it takes to hang land in the air: a noise, a bar that says from which value on there's rock, and two ramps that raise the bar upwards and downwards. In its third step the bar goes down until the islands grow together into one land.

<div class="demo" data-demo="a-cellar-in-the-sky" data-step="2" data-steps="1-5" markdown>

[Interactive demo: a cellar in the sky, steps 1 to 5](../demos/a-cellar-in-the-sky.html#step=2&steps=1-5)

</div>

## Techniques

| Technique | What it does | Good for | Source |
| --- | --- | --- | --- |
| Gradient | Returns a value that changes linearly along a line segment, and stays at the end values beyond it | The base "solid below, air above" field | [ANL, Implicit Modules](https://accidentalnoise.sourceforge.net/implicit.html), [Minecraft Wiki, Density function](https://minecraft.wiki/w/Density_function) |
| Select (threshold) | Takes one of two inputs depending on whether a control value is above a threshold; a falloff blends them across a band | Turning a field into solid and air; switching between terrain types | [ANL, Implicit Modules](https://accidentalnoise.sourceforge.net/implicit.html), [libnoise, Select](https://libnoise.sourceforge.net/docs/classnoise_1_1module_1_1Select.html) |
| Translate domain (turbulence, domain warping) | Adds another function's output to the input coordinates before evaluating the source | Hills, overhangs, floating islands, organic shapes | [ANL, Implicit Modules](https://accidentalnoise.sourceforge.net/implicit.html), [libnoise, Turbulence](https://libnoise.sourceforge.net/docs/classnoise_1_1module_1_1Turbulence.html), [Quilez, Domain warping](https://iquilezles.org/articles/warp/) |
| Scale domain | Multiplies the input coordinates, one factor per axis | Changing frequency; a factor of 0 removes an axis, which turns a 2D noise into a 1D heightmap | [Tippetts, 3D Cube World Level Generation](https://accidentalnoise.sourceforge.net/minecraftworlds.html) |
| Scale and offset, bias, gain, clamp | Remap a module's output range, or push its values towards one end | Fitting ranges before a threshold; tuning how fast caves grow with depth | [ANL, Implicit Modules](https://accidentalnoise.sourceforge.net/implicit.html) |
| Combiner | Adds or multiplies its inputs, or takes their minimum, maximum or average | Multiplying a cave mask into the ground; layering shapes | [ANL, Implicit Modules](https://accidentalnoise.sourceforge.net/implicit.html) |
| Cache | Stores the result for a position and returns it when asked again for the same position | Sub-graphs that several modules read | [libnoise, Cache](https://libnoise.sourceforge.net/docs/classnoise_1_1module_1_1Cache.html), [Minecraft Wiki, Density function](https://minecraft.wiki/w/Density_function) |
| Spline | Maps an input through a cubic curve given as points with values and slopes; values can be nested splines | Shaping noise into terrain height | [Minecraft Wiki, Density function](https://minecraft.wiki/w/Density_function) |
| Range choice, interval select | Choose between functions by the range an input value falls in | "If, then, else" inside the graph | [Minecraft Wiki, Density function](https://minecraft.wiki/w/Density_function) |
| Interpolate or upscale | Sample the input on a coarser grid and interpolate inside each cell | Cheaper evaluation of smooth fields | [Minecraft Wiki, Density function](https://minecraft.wiki/w/Density_function) |
| Signed distance function | Returns the distance to a shape's surface, negative inside | Exact geometric shapes, combined with noise | [Quilez, Distance functions](https://iquilezles.org/articles/distfunctions/) |
| Smooth minimum | A union of two fields that blends them where they come close | Melting shapes together without a sharp crease | [Quilez, Smooth minimum](https://iquilezles.org/articles/smin/) |
| Marching cubes | Builds a triangle mesh where a 3D field crosses its threshold (see the [meshing demo](../demos/meshing.html#step=3&steps=1-5)) | Rendering smooth density terrain | [Bourke, Polygonising a scalar field](https://paulbourke.net/geometry/polygonise/), [Geiss, GPU Gems 3](https://developer.nvidia.com/gpugems/gpugems3/part-i-geometry/chapter-1-generating-complex-procedural-terrains-using-gpu) |

## Key rules

### Purity

- `8` `DENS-1` **Keep the generator a pure function of the seed and the position, and store player changes separately, as edits applied on top of it.** The function describes only the untouched world, so changes made in play must be tracked another way. A pure function can be evaluated in any order, in parallel and for an infinite world. Seeding by coordinates is in [randomness](randomness.md). It also makes changes easy to take back. If a player of Transport Fever 2 removes a road, the old landscape returns, and paint on the ground can be wiped off "to get back to the generated state". Give each edit an address that outlives a change of the rule, such as a place, or the square that a thing grew from together with seed and step. Never use its number in the order of making ([demo](../demos/one-tree-in-ten.html#step=3)). ([Tippetts, 3D Cube World Level Generation](https://accidentalnoise.sourceforge.net/minecraftworlds.html), [Red Blob Games, Making maps with noise functions](https://www.redblobgames.com/maps/terrain-from-noise/), [Transport Fever 2, Urban Games, 2019](https://www.youtube.com/watch?v=pQ-j30eACeY))

### Implicit shape, explicit passes

- `8` `DENS-2` **Add a neighbour-aware pass for what a point function can't express.** Keep the shape implicit, and use explicit passes for surface materials, water, vegetation, snow and erosion, because a point function has no notion of flow, gravity or what lies next to the point. Minecraft orders its generation this way: density first, then surface rules, carvers and features. ([Tippetts, 3D Cube World Level Generation](https://accidentalnoise.sourceforge.net/minecraftworlds.html), [Minecraft Wiki, World generation](https://minecraft.wiki/w/World_generation))
- `6` `DENS-3` **Limit how far an explicit pass may read and write, for example to the chunks next to the one it works on, so that chunks can still be generated one at a time.** Minecraft lets features place blocks only within the 3×3 chunks around the chunk being decorated, and places only the part of a structure that lies inside the current chunk. ([Minecraft Wiki, World generation](https://minecraft.wiki/w/World_generation))
- `5` `DENS-15` **When a structure is larger than the part of the world in memory, plan it on a coarser layer or in a map of its own, and let each cell or chunk near the player read from that what it should be.** In The Cluster, a region layer plans the main paths through about 50 areas, and the chunk of each area asks it for its connections and special places before it builds them. HyperRogue's Camelot is a circle of billions of cells: the cells near the player link to a second map centred on the circle, and the distance to its centre says what each one is. ([Johansen, Planning at Scale](https://runevision.github.io/LayerProcGen/md_PlanningAtScale.html), [HyperRogue, Programming](https://roguetemple.com/z/hyper/dev.php), [Sources of HyperRogue, part II](https://zenorogue.blogspot.com/2016/03/sources-of-hyperrogue-part-ii.html))

### Graph structure

- `7` `DENS-4` **Cache every sub-graph that more than one module reads, so that it runs once per position.** Without a cache, the whole chain under it is recomputed for every module that reads it. Tippetts caches the combined terrain function because both the ground and the caves read it. ([Tippetts, 3D Cube World Level Generation](https://accidentalnoise.sourceforge.net/minecraftworlds.html), [libnoise, Cache](https://libnoise.sourceforge.net/docs/classnoise_1_1module_1_1Cache.html), [Minecraft Wiki, Density function](https://minecraft.wiki/w/Density_function))
- `6` `DENS-5` **Know the output range of every module, and remap it (with scale and offset, or an auto-correct module) before a threshold or selector reads it.** Fractals, especially multifractals, return values in odd ranges, and noise libraries disagree on their ranges, so a fixed threshold changes meaning when its source changes. A sum of several layers of noise mostly lies near its middle. If it decides where trees stand, a place that should be 30% wood can end up with 9% ([our sum](../examples/outerra/README.md#rock-grass-snow-or-forest)). ([ANL, Implicit Modules](https://accidentalnoise.sourceforge.net/implicit.html), [Red Blob Games, Making maps with noise functions](https://www.redblobgames.com/maps/terrain-from-noise/), [Outerra, Tree placement, 2008](https://outerra.blogspot.com/2008/08/tree-placement.html))
- `6` `DENS-6` **Blend where two shapes meet, with a select falloff, a blend or a smooth minimum, and keep the hard threshold for the final solid-or-air decision.** A hard switch between two terrain types leaves a visible step, while a falloff band or a smooth union melts them together. ([ANL, Implicit Modules](https://accidentalnoise.sourceforge.net/implicit.html), [libnoise, Select](https://libnoise.sourceforge.net/docs/classnoise_1_1module_1_1Select.html), [Quilez, Smooth minimum](https://iquilezles.org/articles/smin/))
- `6` `DENS-11` **When players or modders should be able to change the world, define the graph as data, not as code.** Since 1.18.2, Minecraft's density functions and noise router are data-pack files, so data packs can change terrain, caves and structures without a code mod. ([Mojang, Minecraft Java Edition 1.18.2](https://www.minecraft.net/en-us/article/minecraft-java-edition-1-18-2), [Minecraft Wiki, Custom world generation](https://minecraft.wiki/w/Custom_world_generation))

### Cost

- `7` `DENS-7` **Set a budget for the noise evaluations per sample, and keep the number of fractals and their octaves low.** A fractal adds one noise layer per octave, at every sample, and in 3D the time adds up quickly. Slow noise is the first drawback Tippetts lists. Minecraft's documentation warns that `domain_warp` (26.4) with fast-changing offsets can slow generation down a lot. ([Tippetts, 3D Cube World Level Generation](https://accidentalnoise.sourceforge.net/minecraftworlds.html), [ANL, Implicit Modules](https://accidentalnoise.sourceforge.net/implicit.html), [Minecraft Wiki, Density function](https://minecraft.wiki/w/Density_function))
- `6` `DENS-13` **Evaluate a field made of many shapes region by region: give each region the list of shapes that can reach it, mark regions that lie wholly inside or outside without evaluating them, and evaluate sample by sample only where a surface may pass.** Dreams splits a coarse grid towards the surface while shortening each cell's list of edits, which saved well over 99% of the work on its test models; Space Engineers marks whole blocks of an asteroid empty or full from the bounds of its shapes, and evaluates only the shapes that reach a block. It needs shapes whose reach is bounded ([`DENS-12`](#DENS-12)). ([Evans, Learning from Failure, slides 24 to 34](https://advances.realtimerendering.com/s2015/AlexEvans_SIGGRAPH-2015-sml.pdf), [SpaceEngineers repository](https://github.com/KeenSoftwareHouse/SpaceEngineers))
- `5` `DENS-12` **Keep the reach of every shape bounded, so that an evaluator can skip the shapes that can't affect a region: leave out operations whose reach has no bound, use smooth blends that equal the hard minimum beyond their radius, and widen each shape's bounds by that radius when culling.** Dreams left out edits that deform space or blur, and its soft minimum "has no effect once abs(a - b) > r". Quilez's quadratic and circular smooth minimums share that property, while the exponential, sigmoid and square-root ones change the shapes everywhere in space. ([Evans, Learning from Failure, slides 22 and 30](https://advances.realtimerendering.com/s2015/AlexEvans_SIGGRAPH-2015-sml.pdf), [Quilez, Smooth minimum](https://iquilezles.org/articles/smin/))
- `5` `DENS-8` **Derive related fields from one fractal, remapped with scale and offset, instead of giving each its own fractal.** Tippetts gives each of his three terrain types a separate fractal and notes that basing them all on one remapped fractal would have saved a lot of processing time. ([Tippetts, 3D Cube World Level Generation](https://accidentalnoise.sourceforge.net/minecraftworlds.html))
- `5` `DENS-9` **Evaluate each field in as few dimensions as it needs, such as 2D for a field that does not change with height.** The cost of a noise function grows with the number of coordinates it takes. Minecraft's `slice` function removes an axis from its input. ([ANL, Implicit Modules](https://accidentalnoise.sourceforge.net/implicit.html), [Minecraft Wiki, Density function](https://minecraft.wiki/w/Density_function))
- `5` `DENS-10` **Evaluate slowly changing parts of the graph on a coarser grid and interpolate between the samples.** Minecraft provides `interpolated` for this, which samples its input per cell and interpolates at each block, and `upscale` in 26.4, whose modes cost more the more samples they need. ([Minecraft Wiki, Density function](https://minecraft.wiki/w/Density_function))
- `4` `DENS-14` **When a hierarchy of cubic cells evaluates your shapes, consider measuring distance in the max norm, the largest of the three axis distances, because a ball is then a cube like the cells.** One distance from a cell's centre then says exactly whether the shape passes through the cell, and for many simple shapes it takes only quadratic equations. Not every shape is that cheap (a torus needs a polynomial of degree 8), and the norm changes when a shape is rotated. ([Evans, 2015, slide 29](https://advances.realtimerendering.com/s2015/AlexEvans_SIGGRAPH-2015-sml.pdf), [Varadhan et al., 2003](https://gamma.cs.unc.edu/RECONS/maxnorm.pdf))

## Tools and libraries

- `5` [FastNoise2](https://github.com/Auburn/FastNoise2): a node-graph noise library in C++17 that uses SIMD instructions on x86, ARM and WebAssembly. Graphs are built in code or in its visual node editor, and can be saved as compact encoded strings. Bindings for C#, Rust, Java and Unreal Engine. Version 1.1.1.
- `5` [libnoise: Noise modules](https://libnoise.sourceforge.net/docs/group__modules.html): a C++ library of generator, modifier, combiner, selector and transformer modules, with a Cache module for shared inputs.
- `5` [Density Function Generator](https://misode.github.io/worldgen/density-function/) (misode): a browser editor for Minecraft density functions, for Java Edition 26.2 to 26.4.

## Used in

| Example | How it uses this | Source |
| --- | --- | --- |
| [Minecraft](../examples/minecraft/README.md) | Java Edition's overworld shape is a tree of data-driven density functions; `final_density` decides solid or air for each block, and surface rules, carvers and features follow as later steps | [Minecraft Wiki, Noise router](https://minecraft.wiki/w/Noise_router), [Minecraft Wiki, World generation](https://minecraft.wiki/w/World_generation) |
| [Terraria](../examples/terraria/README.md) | The contrast: the world is built by a fixed sequence of named explicit passes (Terrain, Tunnels, Small Holes, cave passes and many more), described from the 1.4.4.9 source code | [Terraria Wiki, World generation](https://terraria.wiki.gg/wiki/World_generation) |
| [Factorio](../examples/factorio/README.md) | Gives every tile, tree, rock and resource a probability, and resources a richness, from noise expressions of the position and the map seed, which the game's data defines and mods can replace. Since 2.0 an expression is a string of maths, compiled for each surface into noise programs | [Noise expressions, Auxiliary Docs](https://lua-api.factorio.com/latest/auxiliary/noise-expressions.html), [Earendel and Genhis, Friday Facts #390](https://factorio.com/blog/post/fff-390) |
| [Horizon Zero Dawn](../examples/horizon-zero-dawn/README.md) | In 2D, for placement rather than terrain: artists click logic networks together that turn world data maps into one density map per asset; the graphs are flattened into layers and compiled into compute shaders, or run by a GPU interpreter that steps through them in the game (Developer, GDC 2017) | [van Muijden, speaker notes](https://www.slideshare.net/slideshow/gpubased-procedural-placement-in-horizon-zero-dawn/72897079) |
| [Dreams](../examples/dreams/README.md) | A field defined only by a list of player-placed signed distance shapes, joined by a soft minimum that equals the hard minimum beyond a radius, so that a hierarchical evaluator can cull shapes from each cell; distances are bounded in the max norm (Developer, 2015 talk, before release) | [Evans, Learning from Failure](https://advances.realtimerendering.com/s2015/AlexEvans_SIGGRAPH-2015-sml.pdf) |
| [Space Engineers](../examples/space-engineers/README.md) | An asteroid is a field of signed-distance shapes joined by a minimum and a maximum; each shape's bounds let whole blocks be filled or emptied without evaluating noise, and players' edits are stored on top of the field | [SpaceEngineers repository](https://github.com/KeenSoftwareHouse/SpaceEngineers), [Rosa, 2014](https://blog.marekrosa.org/2014/12/space-engineers-super-large-worlds_17/) |
| [Pioneer](../examples/pioneer/README.md) | Reads the density of a sector from a picture with one pixel for about 12 sectors, blending four pixels since February 2026, after visible blocks (Developer: source code, release notes) | [Galaxy.cpp, 2026-02-03](https://github.com/pioneerspacesim/pioneer/blob/20260203/src/galaxy/Galaxy.cpp), [Changelog.txt](https://github.com/pioneerspacesim/pioneer/blob/5aa96504b9c53cd2d27684506f6bbc3e896ef10c/Changelog.txt) |
| [Limit Theory](../examples/limit-theory/README.md) | An asteroid is a ball whose radius comes from cellular noise, sampled on grids from 96 to 5 samples a side and meshed with surface nets (Developer: source code) | [Asteroid.lua](https://github.com/JoshParnell/ltheory/blob/21d450406b2a742b2773692198e7a908a9978ec4/script/Gen/Asteroid.lua), [asteroid.glsl](https://github.com/JoshParnell/ltheory/blob/21d450406b2a742b2773692198e7a908a9978ec4/res/shader/fragment/sdf/asteroid.glsl) |
| [Hytale](../examples/hytale/README.md) | V2: designers link density nodes in a visual editor. Above 0 is solid. Sampling every fourth or eighth block upwards cut the terrain stage from 14 ms to 8 or 6 ms in one example of the studio (Official data, 0.8.3) | [Density](https://docs.hytale.com/hytale-generator/density/), [Material Provider](https://docs.hytale.com/hytale-generator/material-provider/) |
| [Luanti](../examples/luanti/README.md) | Its v7 map generator writes terrain chunk by chunk and only into nodes that are still unset, so it never overwrites what a neighbouring chunk put there; games register biomes, ores and decorations as data (Developer: source code, Official data) | [mapgen_v7.cpp](https://github.com/luanti-org/luanti/blob/5.18.1/src/mapgen/mapgen_v7.cpp), [lua_api.md](https://github.com/luanti-org/luanti/blob/5.18.1/doc/lua_api.md) |
| [No Man's Sky](../examples/no-mans-sky/README.md) | Fills the voxels of a planet from 3D noises; density falls with height, so that no blobs float above mountains, and caves are cut afterwards by removing density (Analysis of a talk) | [Notes on McKendrick's talk](https://www.jianshu.com/p/ea0fbd7abd6d) |
| [Townscaper](../examples/townscaper/README.md) | Each cell looks at its corners, filled or empty, as marching cubes does, and takes a hand-made piece that is bent to fit the skewed cell (Developer, in an interview; Analysis) | [Thompson, How Townscaper Works](https://www.gamedeveloper.com/game-platforms/how-townscaper-works-a-story-four-games-in-the-making) |
| [Veloren](../examples/veloren/README.md) | Computes its world on a coarse grid and interpolates each column between the 4 × 4 nearest cells; the spline for the height never overshoots, so it adds no bumps between cells (Developer: source code) | [sim/mod.rs](https://gitlab.com/veloren/veloren/-/blob/v0.18.0/world/src/sim/mod.rs) |
| [Vintage Story](../examples/vintage-story/README.md) | A block is rock where 3D noise beats a threshold that depends on the height and the landform. The bounds of the noise in each column let most blocks be decided without computing it. Passes that need neighbouring chunks follow later (Developer: source code, 1.22.7) | [GenTerra.cs](https://github.com/anegostudios/vsessentialsmod/blob/06673b67318e002332b6aa8b3d0308f11d2aba99/Systems/WorldGen/Standard/ChunkGen/1.GenTerra/GenTerra.cs), [EnumWorldGenPass.cs](https://github.com/anegostudios/vsapi/blob/63d33f70018c606fb0f70ead900fe90625fbd7b2/Server/Worldgen/EnumWorldGenPass.cs) |
| [Space Station 14](../examples/space-station-14/README.md) | Rebuilds ground from the seed and the position, and stores only the tiles that were changed (source code, 22 December 2026) | [BiomeSystem.cs](https://github.com/space-wizards/space-station-14/blob/111c43c169aa944e77db384f0c192d1719a512a2/Content.Server/Parallax/BiomeSystem.cs) |
| [Star Wars Galaxies](../examples/star-wars-galaxies/README.md) | Asked a stack of layered rules for the height at any position, in any order; every point was checked against every rule, so artists had a budget of rules (Developer, 2015) | [Koster, SWG's Dynamic World](https://www.raphkoster.com/2015/04/20/swgs-dynamic-world/) |
| [Infinigen](../examples/infinigen/README.md) | Land elements as signed distance functions joined by minimum, meshed once roughly for placing things and once finely around the camera (Developer: source code, May 2024) | [scene.py](https://github.com/princeton-vl/infinigen/blob/f5bcba8de47623da9b715348cf95822445e0e9a7/infinigen/terrain/scene.py), [core.py](https://github.com/princeton-vl/infinigen/blob/f5bcba8de47623da9b715348cf95822445e0e9a7/infinigen/terrain/core.py) |
| [Gaia Sky](../examples/gaia-sky/README.md) | Gas, dust and bulge of a galaxy as one density formula, evaluated in a 3D grid, with noise finer than the grid left out (Developer: source code, 4.0.2) | [galaxy.glsl](https://github.com/langurmonkey/gaiasky/blob/c3ba10af67796a4cfb1d772200a31eb15fdb790b/assets/shader/lib/galaxy.glsl) |
| [Material Maker](../examples/material-maker/README.md) | Every texture is a graph of functions of position, kept as data; a stored picture is put in front of steps that read their input many times (Developer: source code, 1.8, December 2026) | [manual, Texture nodes](https://rodzill4.github.io/material-maker/doc/texture_nodes.html) |
| [Astroneer](../examples/astroneer/README.md) | Whole planets as graphs of noise functions that give each voxel a density and a probability for objects, without knowledge of the neighbouring ground; compiled to machine code. Special objects need a separate search (Developer, 1.0 and 1.43) | [Game Developer, 2018](https://www.gamedeveloper.com/design/devs-weigh-in-on-the-best-ways-to-use-but-not-abuse-procedural-generation), [Unreal Engine, 2019](https://www.unrealengine.com/spotlights/how-system-era-softworks-leveraged-ue4-to-create-astroneer-s-wonderful-universe), [1.43.2](https://steamcommunity.com/games/361420/announcements/detail/679632054236743106) |
| [Minecraft mods](../examples/minecraft/mods.md#islands-in-the-air-the-aether) | The Aether's floating islands: one noise in three dimensions and two ramps that make rock rarer upwards and downwards (our reading) | [The Aether, skylands.json](https://github.com/The-Aether-Team/The-Aether/blob/e07d30e16fbd0f09cc067b39594035e395dcf996/src/generated/resources/data/aether/worldgen/noise_settings/skylands.json) |

## Tutorials and further reading

- `8` [Domain warping](https://iquilezles.org/articles/warp/) (Inigo Quilez): distorting a function's input with another function, the general form of turbulence.
- `7` [Polygonising a scalar field](https://paulbourke.net/geometry/polygonise/) (Paul Bourke, 1994): marching cubes, the standard way to turn a density field into a triangle mesh, with lookup tables and example code.
- `7` [Smooth minimum](https://iquilezles.org/articles/smin/) (Inigo Quilez): smooth unions that blend implicit shapes together.
