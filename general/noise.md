<!-- rule-prefix: NOISE -->
# Noise

Scope: coherent noise, meaning smooth pseudo-random functions of position, and the usual ways of combining it: octaves (fBm), billow and ridged variants, and domain warping. The hashes that noise is built on are covered in [randomness](randomness.md). Turning noise into solid terrain and caves is covered in [density functions](density-functions.md), [terrain](../specific/terrain/README.md) and [caves](../specific/caves/README.md).

> Entries are sorted by score from 1 to 10 ([criteria](../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

## Adopted references

- `9` [Improving Noise](https://mrl.cs.nyu.edu/~perlin/paper445.pdf) (Ken Perlin, SIGGRAPH 2002) and its [Java reference implementation](https://mrl.cs.nyu.edu/~perlin/noise/): fixes the two defects of the original 1985 noise, second-order discontinuities across cell faces and clumping of gradients near the axes, with a new fade curve and a fixed set of 12 gradient directions.
- `8` [Making maps with noise functions](https://www.redblobgames.com/maps/terrain-from-noise/) (Amit Patel, Red Blob Games, 2015, last updated 2022): an interactive guide from one noise sample to a full map: frequency, octaves, redistribution, biomes from a second noise, ridged noise, terraces, wraparound and infinite maps. **Start here.**
- `8` [Noise Hardware](https://userpages.cs.umbc.edu/olano/s2002c36/ch02.pdf) (Ken Perlin, SIGGRAPH 2002 course notes): Perlin's own description of simplex noise, which uses a grid of simplices (triangles in 2D, tetrahedra in 3D) instead of cubes.
- `8` [Simplex noise demystified](https://itn-web.it.liu.se/~stegu76/simplexnoise/simplexnoise.pdf) (Stefan Gustavson, 2005): explains classic Perlin noise and then simplex noise step by step, and lists simplex noise's advantages: lower cost in higher dimensions, no noticeable directional artifacts, and a continuous gradient that is cheap to compute.
- `8` [OpenSimplex2](https://github.com/KdotJPG/OpenSimplex2) (KdotJPG): reference implementations of OpenSimplex2 (also called OpenSimplex2F), which looks most like simplex noise and is about as fast, and OpenSimplex2S, which looks most like the 2014 OpenSimplex and which the author recommends for ridged noise. 2D to 4D, in C#, Java, GLSL, HLSL and Rust, mostly under CC0.
- `8` [fBM](https://iquilezles.org/articles/fbm/) (Inigo Quilez): what the octave count, lacunarity and gain mean, how the gain relates to the Hurst exponent (G = 2^−H), why G = 0.5 is the usual choice, and how fBm makes level of detail easy.
- `8` [Domain warping](https://iquilezles.org/articles/warp/) (Inigo Quilez): distorting the input of a noise with other noises, as in f(p) = fbm(p + fbm(p + fbm(p))), for swirling, organic patterns.
- `8` [3D Cube World Level Generation](https://accidentalnoise.sourceforge.net/minecraftworlds.html) (Joshua Tippetts, Accidental Noise Library, 2011): builds a Minecraft-like world from one chain of noise modules: a gradient, a threshold, fBm turbulence, terrain types chosen by low-frequency noise, and caves from thresholded ridged noise. The terrain-pipeline demo on this page follows it.
- `7` [The Book of Shaders: Noise](https://thebookofshaders.com/11/), [Cellular noise](https://thebookofshaders.com/12/) and [Fractal Brownian Motion](https://thebookofshaders.com/13/) (Patricio Gonzalez Vivo and Jen Lowe): editable shader examples of value and gradient noise, Worley's cellular noise, and fBm with lacunarity and gain, turbulence and ridges.
- `6` [libnoise glossary](https://libnoise.sourceforge.net/glossary/index.html) (Jason Bevins): short definitions of coherent noise, octave, frequency, lacunarity and persistence. Note that libnoise calls the sum of octaves "Perlin noise".

## How it works

Coherent noise returns similar values for nearby positions and unrelated values for distant ones. Most kinds hash the corners of a lattice and interpolate between them. Value noise interpolates random values and tends to look blocky. Gradient noise, of which Perlin noise is the best-known kind, gives each lattice point a random gradient instead, so its value is zero at every lattice point. Simplex noise and OpenSimplex2 place the gradients on a simplex grid, which costs less in higher dimensions and has fewer axis-aligned artifacts. Cellular (Worley) noise measures the distance to the nearest random feature points, which gives cell-like patterns.

Perlin repaired his own noise in 2002. The old fade curve left a break in the second derivative at the faces of the cells, which shows as straight lines on a lit surface, and the old random gradients could line up along an axis and make clumps; the new noise has a smoother curve and 12 fixed directions that avoid the axes ([Perlin, Improving Noise](https://mrl.cs.nyu.edu/~perlin/paper445.pdf), [reference implementation](https://mrl.cs.nyu.edu/~perlin/noise/)). The demo builds 3D noise from one cell and puts old and new side by side. Its measurements are its own: the lines go completely with the new curve, but the new directions remove the strongest values only along the edges of the grid. Anywhere else, both noises have about as many:

<div class="demo" data-demo="improving-noise" data-step="6" data-steps="1-10" markdown>

[Interactive demo: Perlin noise, repaired by its inventor, steps 1 to 10](../demos/improving-noise.html#step=6&steps=1-10)

</div>

Gustavson's paper explains the two-dimensional case step by step. It skews the plane so that its grid of triangles becomes a grid of squares, finds which triangle a point is in, and adds up one contribution from each of the triangle's three corners: the corner's gradient, damped by a falloff that depends only on the distance. Classic noise instead interpolates between the four corners of a square ([Gustavson, Simplex noise demystified](https://itn-web.it.liu.se/~stegu76/simplexnoise/simplexnoise.pdf)). The demo builds it one piece at a time. Its last step puts both noises side by side, each with a rose of slope directions; the roses are the demo's own measurement, not the paper's:

<div class="demo" data-demo="simplex-noise" data-step="8" data-steps="1-10" markdown>

[Interactive demo: simplex noise, corner by corner, steps 1 to 10](../demos/simplex-noise.html#step=8&steps=1-10)

</div>

One noise layer has one feature size, set by its frequency. Fractal Brownian motion (fBm) adds several layers, called octaves: each octave multiplies the frequency by the lacunarity (usually 2) and the amplitude by the gain or persistence (usually 0.5). Taking the absolute value of each octave gives "billow" noise with rounded bumps and sharp creases; inverting those creases gives ridged noise, with sharp crests.

Domain warping changes where a noise is sampled instead of what it returns: it offsets the input coordinates by another noise. The word "turbulence" means two different things in the sources. Perlin and *The Book of Shaders* use it for an fBm of absolute values, which is billow noise. Tippetts and the Accidental Noise Library use it for domain warping. In the demo, step 3 moves every point by a different random amount, and step 4 warps the height coordinate of a simple gradient with fBm instead, which bends the ground surface into hills, overhangs and floating islands.

<div class="demo" data-demo="terrain-pipeline" data-step="4" data-steps="2-6" markdown>

[Interactive demo: a world from one function, steps 2 to 6](../demos/terrain-pipeline.html#step=4&steps=2-6)

</div>

Ridged noise has its crests where the underlying noise crosses zero, so it forms thin lines in 2D and thin sheets or tubes in 3D. Thresholding it keeps only the region near the crests, which makes narrow, connected, winding tunnels. Step 8 of the demo carves caves this way, and step 9 makes them grow with depth.

<div class="demo" data-demo="terrain-pipeline" data-step="8" data-steps="8-9" markdown>

[Interactive demo: a world from one function, steps 8 and 9](../demos/terrain-pipeline.html#step=8&steps=8-9)

</div>

Octaves finer than a pixel can't be drawn, and keeping them makes the picture alias. A band of Perlin noise holds a much wider range of frequencies than its octave, so the band at the pixel size holds both detail that should be drawn and detail too fine to draw: leaving it out loses detail, keeping it aliases, and film production fades bands out early, so detail disappears into the distance. Wavelet noise builds each band from a tile of random numbers minus a shrunk and regrown copy of itself, which leaves almost nothing outside the band, so a band can be dropped where it becomes too fine. The paper also shows that a flat slice through 3D noise is not limited to one band even when the 3D noise is, and projects the noise onto the surface instead ([Cook and DeRose, Wavelet Noise](https://research.pixar.com/docs/2005.SiggraphPapers.CD.pdf)). On the demo's plane to the horizon the gain it measures is moderate: about 1.2 times as much fine detail for the same aliasing.

<div class="demo" data-demo="wavelet-noise" data-step="6" data-steps="1-7" markdown>

[Interactive demo: noise that keeps to its band, steps 1 to 7](../demos/wavelet-noise.html#step=6&steps=1-7)

</div>

Noise doesn't have to be a height. In a flow field, a grid of angles laid over a picture, each noise value becomes an angle, and a curve is drawn by reading the angle under it, taking a small step that way, and reading again. Because the noise is continuous, the curves bend smoothly and don't cross; rounding the angles to a few directions gives sharp bends instead. Tyler Hobbs, who uses flow fields in much of his generative art, finds Perlin noise overdone for this and recommends inventing other ways to set the angles ([Hobbs, Flow Fields](https://www.tylerxhobbs.com/words/flow-fields)).

<div class="demo" data-demo="flow-fields" data-step="4" data-steps="3-7" markdown>

[Interactive demo: curves that follow a grid of angles, steps 3 to 7](../demos/flow-fields.html#step=4&steps=3-7)

</div>

## Techniques

| Technique | What it does | Good for | Source |
| --- | --- | --- | --- |
| Value noise | Interpolates random values stored at lattice points | Simple, soft variation where some blockiness is acceptable | [The Book of Shaders: Noise](https://thebookofshaders.com/11/) |
| Gradient (Perlin) noise | Interpolates random gradients at lattice points; the 2002 version uses a smoother fade curve and 12 fixed gradients | The classic general-purpose noise, in 1D to 3D | [Perlin, Improving Noise](https://mrl.cs.nyu.edu/~perlin/paper445.pdf) |
| Simplex noise | Sums the contributions of the N + 1 corners of the simplex that contains the point | Higher dimensions, fewer directional artifacts, cheap analytic gradient | [Gustavson, Simplex noise demystified](https://itn-web.it.liu.se/~stegu76/simplexnoise/simplexnoise.pdf) |
| OpenSimplex2 (F and S) | Simplex-type gradient noise with revised lattices and gradient tables, free of patent claims as far as the author knows | A modern default for 2D to 4D noise; the S variant for ridged noise | [KdotJPG, OpenSimplex2](https://github.com/KdotJPG/OpenSimplex2) |
| Cellular (Worley) noise | Returns the distance to the nearest (or second-nearest) random feature point, checking the neighbouring cells | Cell-like patterns, and regions of equal value (Voronoi diagrams) | [The Book of Shaders: Cellular noise](https://thebookofshaders.com/12/), [Giesen, How to generate cellular textures](https://fgiesen.wordpress.com/2010/03/28/how-to-generate-cellular-textures/) |
| Fractal Brownian motion (fBm) | Sums octaves of noise with frequency times lacunarity and amplitude times gain | Terrain, clouds and any natural-looking detail at several scales | [Quilez, fBM](https://iquilezles.org/articles/fbm/) |
| Billow | Takes the absolute value of each octave before summing | Clouds and rocks | [libnoise, Billow](https://libnoise.sourceforge.net/docs/classnoise_1_1module_1_1Billow.html) |
| Ridged multifractal | Takes the absolute value of each octave and inverts it, so creases become crests | Craggy mountains and marble; caves when thresholded | [libnoise, RidgedMulti](https://libnoise.sourceforge.net/docs/classnoise_1_1module_1_1RidgedMulti.html), [Tippetts](https://accidentalnoise.sourceforge.net/minecraftworlds.html) |
| Domain warping | Offsets the input coordinates by another noise before sampling | Swirls and organic shapes; overhangs when the vertical axis of a 3D density is warped | [Quilez, Domain warping](https://iquilezles.org/articles/warp/), [Tippetts](https://accidentalnoise.sourceforge.net/minecraftworlds.html) |
| Analytic noise derivatives | Computes the gradient of the noise together with its value | Normals for lighting without extra samples, and modified fBm for terrain | [Quilez, Gradient noise derivatives](https://iquilezles.org/articles/gradientnoise/), [Quilez, Value noise derivatives](https://iquilezles.org/articles/morenoise/) |

## Key rules

### Choosing a noise

- `7` `NOISE-1` **Prefer simplex-type noise, such as OpenSimplex2, over classic Perlin noise when axis-aligned artifacts would show.** Perlin noise's cubic grid is biased along the axes, which shows in octaves that line up, while simplex-type noise has no noticeable directional artifacts. ([Perlin, Improving Noise](https://mrl.cs.nyu.edu/~perlin/paper445.pdf), [Gustavson, Simplex noise demystified](https://itn-web.it.liu.se/~stegu76/simplexnoise/simplexnoise.pdf), [Red Blob Games, Octaves](https://www.redblobgames.com/maps/terrain-from-noise/#octaves), [Godot 4.7, FastNoiseLite](https://docs.godotengine.org/en/stable/classes/class_fastnoiselite.html))
- `7` `NOISE-14` **Build what gameplay depends on from a structure you control, such as a graph, and use noise for detail that gameplay doesn't constrain.** A noise function only knows its neighbourhood, so it doesn't reliably make large structures such as mountain ranges, rivers and roads. Amit Patel built Realm of the Mad God's maps from a polygon graph for this reason, and the game added noise on top for vegetation, biome borders and monster habitats. ([Amit Patel, Polygon map generation FAQ](https://simblob.blogspot.com/2012/02/polygon-map-generation-faq.html))
- `6` `NOISE-2` **If you use Perlin noise, use the 2002 improved version.** The original fade curve 3t² − 2t³ has a second derivative that isn't zero at cell faces, which shows on displaced surfaces; the improved version uses 6t⁵ − 15t⁴ + 10t³. ([Perlin, Improving Noise](https://mrl.cs.nyu.edu/~perlin/paper445.pdf), [Perlin, reference implementation](https://mrl.cs.nyu.edu/~perlin/noise/))
- `6` `NOISE-3` **Place objects with Poisson-disc sampling or a jittered grid, not with high-frequency noise.** Red Blob Games recommends these over picking the peaks of high-frequency simplex or Perlin noise, for example to place trees. ([Red Blob Games, Trees](https://www.redblobgames.com/maps/terrain-from-noise/#trees))
- `4` `NOISE-4` **Check the licence and patent status of the noise code you ship.** US patent 6,867,776 covered some 3D and higher uses of simplex noise until it expired on 2022-01-08, OpenSimplex was created in 2014 to avoid it, and OpenSimplex2 is mostly CC0. ([Google Patents, US6867776B2](https://patents.google.com/patent/US6867776B2/en), [Wikipedia, OpenSimplex noise](https://en.wikipedia.org/wiki/OpenSimplex_noise), [KdotJPG, OpenSimplex2](https://github.com/KdotJPG/OpenSimplex2))
- `3` `NOISE-16` **On a curved space without flat coordinates, build a smooth random field by cutting the space many times at random and adding a random step on one side of each cut.** HyperRogue gives every straight line of its hyperbolic plane a step of +1 or -1 and adds up the lines between a tile and the start, and the result looks the same everywhere; Sato's planet cuts the sphere into two halves again and again and moves one half in or out. On a sphere, 3D noise is usually simpler ([`SPACE-2`](../specific/space/README.md#SPACE-2)). ([HyperRogue, Programming](https://roguetemple.com/z/hyper/dev.php), [Sato, Pangea](https://www2.kuh.kumamoto-u.ac.jp/jsato/Pangea/index.htm))

### Sampling

- `9` `NOISE-5` **Sample noise at world coordinates multiplied by a frequency, never at raw pixel, cell or chunk-local indices.** Gradient noise is zero at every integer lattice point, the frequency (one over the wavelength) sets the feature size, and world coordinates make neighbouring chunks meet without seams. ([Gustavson, Simplex noise demystified](https://itn-web.it.liu.se/~stegu76/simplexnoise/simplexnoise.pdf), [Red Blob Games, Frequency](https://www.redblobgames.com/maps/terrain-from-noise/#frequency), [Red Blob Games, To infinity and beyond](https://www.redblobgames.com/maps/terrain-from-noise/#infinite))
- `8` `NOISE-6` **Seed or offset each noise layer separately.** Elevation, moisture, caves and even the octaves of one fBm are correlated when they share a seed and an origin, so give each its own seed, or offset its coordinates by a large constant. ([Red Blob Games, Octaves](https://www.redblobgames.com/maps/terrain-from-noise/#octaves), [Red Blob Games, Demo](https://www.redblobgames.com/maps/terrain-from-noise/#demo), [Tippetts, 3D Cube World Level Generation](https://accidentalnoise.sourceforge.net/minecraftworlds.html))
- `7` `NOISE-7` **Choose the octave count for cost as well as for detail.** Every octave is one more noise evaluation per sample, and octaves whose wavelength is smaller than the sample spacing (a pixel, block or vertex) add cost but no visible detail, so reduce octaves with distance or level of detail. ([libnoise, Perlin module](https://libnoise.sourceforge.net/docs/classnoise_1_1module_1_1Perlin.html), [Quilez, fBM](https://iquilezles.org/articles/fbm/))
- `6` `NOISE-8` **Test the noise at the largest coordinates the game allows.** Far from the origin, lattice indices can overflow, as in Minecraft's Far Lands, and some hashes start to repeat, which SquirrelNoise version 5 fixed. ([Minecraft Wiki, Far Lands](https://minecraft.wiki/w/Far_Lands), [SquirrelNoise5](http://eiserloh.net/noise/SquirrelNoise5.hpp))
- `6` `NOISE-15` **For a map that wraps, sample the noise on a circle in one more dimension for each axis that wraps, with a circumference as long as the map is on that axis.** The edges then meet without a seam and features keep their size: a map that wraps from east to west samples 3D noise on a cylinder, and one that also wraps from north to south samples 4D noise on a torus. Red Blob Games gives the code for both, Unciv samples a cylinder whose circumference is a full wrap of its hex map, and Starbound samples its cave noise "around a circle with circumference equal to the world width". ([Red Blob Games, Wraparound maps](https://www.redblobgames.com/maps/terrain-from-noise/#wraparound), [Unciv 5.0.4, MapGenerationRandomness.kt](https://github.com/yairm210/Unciv/blob/5.0.4/core/src/com/unciv/logic/map/mapgenerator/MapGenerationRandomness.kt), [Chucklefish, October 27th – Caves](https://playstarbound.com/october-27th-caves/))

### Combining and shaping

- `6` `NOISE-9` **Normalise the result of combining octaves to the range you need.** The sum of octaves has a different range from one octave, and even one octave isn't guaranteed to stay within −1 to +1, so divide by the sum of amplitudes and clamp. ([Red Blob Games, Demo](https://www.redblobgames.com/maps/terrain-from-noise/#demo), [libnoise, Perlin module](https://libnoise.sourceforge.net/docs/classnoise_1_1module_1_1Perlin.html))
- `5` `NOISE-10` **Keep octaves from lining up.** Use a lacunarity slightly off 2, such as 1.99 or 2.01, or rotate each octave, so the peaks and zeros of the octaves don't coincide into regular patterns. ([Quilez, fBM](https://iquilezles.org/articles/fbm/), [Red Blob Games, Octaves](https://www.redblobgames.com/maps/terrain-from-noise/#octaves))
- `5` `NOISE-11` **Use ridged noise for sharp crests and thin tunnels, and billow noise for rounded shapes.** Ridged noise is the usual base for craggy mountains and, thresholded, for caves; billow suits clouds and rocks. ([libnoise, RidgedMulti](https://libnoise.sourceforge.net/docs/classnoise_1_1module_1_1RidgedMulti.html), [libnoise, Billow](https://libnoise.sourceforge.net/docs/classnoise_1_1module_1_1Billow.html), [Tippetts, 3D Cube World Level Generation](https://accidentalnoise.sourceforge.net/minecraftworlds.html), [Red Blob Games, Ridged noise](https://www.redblobgames.com/maps/terrain-from-noise/#ridged))
- `5` `NOISE-12` **Warp the domain to break up the regular look of plain fBm.** Offsetting the input by another fBm gives organic, swirling shapes, and warping the vertical coordinate of a 3D density gives overhangs. ([Quilez, Domain warping](https://iquilezles.org/articles/warp/), [Tippetts, 3D Cube World Level Generation](https://accidentalnoise.sourceforge.net/minecraftworlds.html))
- `4` `NOISE-13` **Compute noise derivatives analytically when you need gradients.** It is faster and more accurate than taking extra samples for finite differences. ([Quilez, Gradient noise derivatives](https://iquilezles.org/articles/gradientnoise/), [Quilez, Value noise derivatives](https://iquilezles.org/articles/morenoise/))

## How to check

- `7` [Jest snapshot testing](https://jestjs.io/docs/snapshot-testing): golden-seed snapshots of each noise layer catch an accidental change of noise type, seed or library version; see the golden-seed test in [randomness](randomness.md). Checks `NOISE-6`.
- `5` [Hypothesis](https://hypothesis.readthedocs.io/en/latest/) (Python) or [fast-check](https://fast-check.dev/) (JavaScript and TypeScript): property-based tests that sample each noise layer at generated positions, including very large ones, and assert that the output is finite and inside the normalised range, that sampling at integer indices isn't constant, and that two layers aren't identical. Checks `NOISE-9`, `NOISE-8`, `NOISE-5` and `NOISE-6`.
- `5` [Google Benchmark](https://github.com/google/benchmark) (C++): measures the cost per sample as octaves are added, to set an octave budget. Checks `NOISE-7`.

## Tools and libraries

- `6` [FastNoiseLite](https://github.com/Auburn/FastNoiseLite) (Auburn): a portable, single-file library for C, C++, C#, Java, JavaScript and TypeScript, Rust, Go, GLSL, HLSL and other languages, with OpenSimplex2, OpenSimplex2S, cellular, Perlin and value noise, fractal modes and domain warp, under the MIT licence. Its [documentation](https://github.com/Auburn/FastNoiseLite/wiki/Documentation) lists the defaults: seed 1337, frequency 0.01, 3 octaves, lacunarity 2 and gain 0.5.
- `6` [Godot FastNoiseLite](https://docs.godotengine.org/en/stable/classes/class_fastnoiselite.html) (Godot 4.7): FastNoiseLite built into the engine as a resource.
- `6` [webgl-noise](https://github.com/stegu/webgl-noise) (Stefan Gustavson): GLSL simplex, classic Perlin and cellular noise in 2D to 4D, plus the tiling psrdnoise functions with derivatives, with no textures or lookup tables, under the MIT licence.
- `5` [FastNoise2](https://github.com/Auburn/FastNoise2) (Auburn): a node-based C++ library that uses SIMD instructions, with a visual node editor and bindings for C#, Unreal Engine, Rust and Java, under the MIT licence.
- `5` [Unity.Mathematics noise](https://docs.unity3d.com/Packages/com.unity.mathematics@1.3/api/Unity.Mathematics.noise.html) (Unity Mathematics 1.3.2): classic and periodic Perlin, simplex and cellular noise for C#.
- `5` [libnoise](https://libnoise.sourceforge.net/) (Jason Bevins, 2003–2007): a C++ library of chainable noise modules, such as Perlin, RidgedMulti and Billow, with eight tutorials.
- `5` [Accidental Noise Library](https://accidentalnoise.sourceforge.net/) (Joshua Tippetts): chainable implicit noise modules in 2D to 6D; its [source repository](https://github.com/JTippetts/accidental-noise-library) holds a header-only C++11 version.

## Used in

| Example | How it uses this | Source |
| --- | --- | --- |
| [Minecraft](../examples/minecraft/README.md) | Java Edition data-pack noises are sums of octaves with a first octave, an octave count and an amplitude per octave; according to the wiki, the 26.3 snapshots added normalisation fields and moved noise from double to single precision | [Minecraft Wiki, Noise](https://minecraft.wiki/w/Noise) |
| [Minecraft](../examples/minecraft/README.md) | The Far Lands of Java Edition before Beta 1.8 came from integer overflow in the terrain noise far from the origin (Wiki) | [Minecraft Wiki, Far Lands](https://minecraft.wiki/w/Far_Lands) |
| [Caves of Qud](../examples/caves-of-qud/README.md) | Uses FastNoise for walls, and a NoiseMap, which raises random seed points and blurs them, to spread water in lakes and rivers and clumps of trees (Wiki) | [Caves of Qud wiki, Zone procedural generation](https://wiki.cavesofqud.com/wiki/Modding:Zone_Procedural_Generation) |
| [Starbound](../examples/starbound/README.md) | Cave noise wraps around the planet: the 2D noise is sampled around a circle whose circumference is the world's width, so the caves join without a seam (Developer, 2014) | [Chucklefish, October 27th – Caves](https://playstarbound.com/october-27th-caves/) |
| [OpenTTD](../examples/openttd/README.md) | Calls its generator TerraGenesis Perlin, but sums octaves of value noise: random values on a lattice, interpolated, drawn from the game's seeded stream | [OpenTTD 15.3, tgp.cpp](https://github.com/OpenTTD/OpenTTD/blob/15.3/src/tgp.cpp) |
| [Cataclysm: Dark Days Ahead](../examples/cataclysm-dda/README.md) | Places forests, lakes and the ocean where octaves of simplex noise, sampled at absolute tile positions with the world's seed, pass a threshold, so neighbouring overmaps agree | [Cataclysm: DDA 0.I-1, overmap_noise.cpp](https://github.com/CleverRaven/Cataclysm-DDA/blob/0.I-1/src/overmap_noise.cpp) |
| [Luanti](../examples/luanti/README.md) | Sums octaves of value noise, which its documentation called Perlin noise until version 5.12 | [Luanti 5.18.1, noise.cpp](https://github.com/luanti-org/luanti/blob/5.18.1/src/noise.cpp), [Luanti, pull request #15858](https://github.com/luanti-org/luanti/pull/15858) |
| [HyperRogue](../examples/hyperrogue/README.md) | Makes fractal landscapes on the hyperbolic plane from steps of +1 or −1 along straight lines, summed down the tree of cells | [HyperRogue: Programming](https://roguetemple.com/z/hyper/dev.php) |
| [Unciv](../examples/unciv/README.md) | Makes all 13 map types from Perlin noise, plain or ridged, mixed with shape masks, and samples 3D noise on a cylinder so that maps that wrap have no seam | [Unciv 5.0.4, MapGenerationRandomness.kt](https://github.com/yairm210/Unciv/blob/5.0.4/core/src/com/unciv/logic/map/mapgenerator/MapGenerationRandomness.kt) |
| [Elite Dangerous](../examples/elite-dangerous/README.md) | Horizons' planet terrain comes from noise graphs fed with each point's position, the planet's identifier and its data; for millimetre precision on whole planets, Frontier wrote 64-bit and dual-float noise libraries (Developer) | [Ross, Generating the Universe in Elite: Dangerous](https://80.lv/articles/generating-the-universe-in-elite-dangerous) |
| [Space Nerds In Space](../examples/space-nerds-in-space/README.md) | Takes the curl of 4D simplex fBm on a sphere as the velocity field of its gas giants, with an offset along the fourth axis as the knob for a different field; earthlike picks colours by fBm and height (Developer) | [gaseous-giganticus.1](https://raw.githubusercontent.com/smcameron/gaseous-giganticus/f08cc5d683197481e9a3bde2e7b76afff8762c34/gaseous-giganticus.1), [earthlike slides](https://smcameron.github.io/space-nerds-in-space/earthlike/example/slideshow.html) |
| [Oolite](../examples/oolite/README.md) | Sums octaves of value noise from one 128 × 128 table on a flat planet map whose lattice wraps, or, at Extra Detail since 1.86, octaves of gradient noise with the 1985 fade curve read at the 3D point on the sphere; both stop adding octaves by the map's height (Developer: source code, 1.92.1) | [OOPlanetTextureGenerator.m](https://raw.githubusercontent.com/OoliteProject/oolite/1.92.1/src/Core/Materials/OOPlanetTextureGenerator.m) |
| [Space Engineers](../examples/space-engineers/README.md) | Each asteroid has a large-scale simplex noise and a one-octave detail noise, ridged or billow at random, evaluated only within 6 m of the surface | [SpaceEngineers repository](https://github.com/KeenSoftwareHouse/SpaceEngineers) |
| [Infinite Mario Bros](../examples/infinite-mario-bros/README.md) | The world map's water is where one seeded improved-Perlin field, summed over 8 octaves, is above another; a third field places decorations (Developer: source code, 2006 release) | [MapScene.java](https://raw.githubusercontent.com/josago/ATAA2014/0fb05f28d1a5e5462d3c8ebf0523f1846065589d/src/com/mojang/mario/MapScene.java), [ImprovedNoise.java](https://raw.githubusercontent.com/josago/ATAA2014/0fb05f28d1a5e5462d3c8ebf0523f1846065589d/src/com/mojang/mario/level/ImprovedNoise.java) |
| [Limit Theory](../examples/limit-theory/README.md) | Eight octaves of cellular noise set the radius of an asteroid in every direction and depth (Developer: source code) | [asteroid.glsl](https://github.com/JoshParnell/ltheory/blob/21d450406b2a742b2773692198e7a908a9978ec4/res/shader/fragment/sdf/asteroid.glsl) |
| [Ghost of Tsushima](../examples/ghost-of-tsushima/README.md) | 2D Perlin noise, scrolled in the direction of the wind, gives the strength of the wind at every place; the grass adds a second, finer layer, and trees and bushes share the coarse one (Developer, 2021) | [Wohllaib, GDC 2021](https://www.youtube.com/watch?v=Ibe1JBF5i5Y), [Vainio, 2021](https://blog.playstation.com/2021/01/12/how-stunning-visual-effects-bring-ghost-of-tsushima-to-life/) |

## Tutorials and further reading

- `8` [A cellular texture basis function](https://doi.org/10.1145/237170.237267) (Steven Worley, SIGGRAPH 1996): the original paper on cellular noise.
- `6` [Gradient noise derivatives](https://iquilezles.org/articles/gradientnoise/) and [value noise derivatives](https://iquilezles.org/articles/morenoise/) (Inigo Quilez): computing the gradient together with the value, and using it to shape fBm terrain.
- `5` [Noise and Turbulence](https://mrl.cs.nyu.edu/~perlin/doc/oscar.html) (Ken Perlin): Perlin's page on his 1997 Academy Award for procedural texture, with links to his noise tutorial and improved noise.
- `5` [libnoise, RidgedMulti](https://libnoise.sourceforge.net/docs/classnoise_1_1module_1_1RidgedMulti.html): how ridged-multifractal noise modifies each octave, after F. Kenton Musgrave.
