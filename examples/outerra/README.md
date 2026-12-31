# Outerra: the Earth below 76 metres

Outerra is a planet engine, a program that shows the whole Earth from space down to a blade of grass without a break. A small team in Bratislava has worked on it since at least 2008, with Brano Kemen and Laco Hrabcak among them ([Outerra blog, July 2008](https://outerra.blogspot.com/2008/07/intro.html), [Outerra blog, July 2012](https://outerra.blogspot.com/2012/07/opengl-insights-book.html), [outerra.com](https://www.outerra.com/)). Its first game was meant to be Anteworld, about rebuilding a world without people. It came out on 25 February 2012 as a free tech demo and a paid early version, and stayed a sandbox ([Outerra blog, February 2012](https://outerra.blogspot.com/2012/02/outerra-tech-demo-released.html), [outerra.com](https://www.outerra.com/)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

The heights of the land are measured. But the measured points lay 76 metres apart in 2009, and still did in 2015 ([Outerra blog, 22 May 2009](https://outerra.blogspot.com/2009/05/progressive-download.html), [Outerra blog, May 2015](https://outerra.blogspot.com/2015/05/evaluation-of-30m-elevation-data-in.html)). Between two of them there is room for a house and its garden. This page asks what the program puts there, how it decides, and how it all stays the same when somebody comes back. In short:

- **The rule was good.** Kemen's rule of 2009 gives flat ground little roughness, steep ground much, and calms everything below the angle at which rubble comes to rest ([Outerra blog, February 2009](https://outerra.blogspot.com/2009/02/procedural-terrain-algorithm.html)). We measured three mountains in Switzerland, and their ground does much the same ([below](#does-real-ground-follow-the-rule)).
- **No rule for the strength keeps water flowing.** Invented bumps of exactly the right strength made 4 to 35 times as many closed dips as the real ground has. In 2015 the makers saw "a lot of small dips" themselves ([Outerra blog, May 2015](https://outerra.blogspot.com/2015/05/evaluation-of-30m-elevation-data-in.html)). [We looked for the reason](#the-dips-that-no-strength-can-mend).
- **Finer data can make it worse.** The strength of the noise belongs to the distance between the points. In our model, on a grid twice as fine, the old strength made about 4 to 5 times as many dips as before ([below](#why-finer-data-made-trouble)).
- **Everything depends on the place alone.** A tree's position, kind and height come from the coordinates of its cell, so every computer grows the same forest ([Outerra blog, 29 August 2008](https://outerra.blogspot.com/2008/08/tree-placement.html), comment of 2012).

**Terms.** A *grid* stores one height for each point of an even net. A *tile* is a square piece of the ground that is worked out as a whole. *Noise* means random values that change smoothly from place to place. The *angle of repose* is the steepest slope on which loose rubble stays put. *Curvature* says whether the ground bulges like a hilltop or sags like a hollow. A *dip* is a place from which water can't run off.

**A note on evidence.** The main source is the team's own blog, 77 posts from July 2008 to January 2018. Most are unsigned and written in the first person. One of them also stands under Kemen's name on Game Developer ([Kemen in Game Developer, June 2009](https://www.gamedeveloper.com/programming/roads)), so we take Kemen for the author. The posts describe the engine of their day, and we give the date each time. For the years after 2018 there are only three things: a public interface for people who make mods, with its default settings ([Outerra, env.h, December 2026](https://github.com/Outerra/anteworld/blob/c934988b38fafd9744b7a1ea7c4f89e4b6a81558/include/ot/env.h)), the team's wiki, and a store page. *Our own* marks sums and models of this page. Nothing here comes from the program's files.

Related pages: [Ghost of Tsushima](../ghost-of-tsushima/README.md) built its grass after Outerra's post, and tells how a blade is made. [SSX](../ssx/README.md) shows how little coarse heights can hold. [Microsoft Flight Simulator](../microsoft-flight-simulator/README.md) and [X-Plane](../x-plane/README.md) rebuild the same planet from photos and from maps.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Outerra, Bratislava. Blog since July 2008, Anteworld demo and early version on 25 February 2012. A company called TitanIM uses the engine for military training (2014). Outerra World Sandbox, published by MicroProse, was still marked "Coming soon" on 27 December 2026 (Developer) | [Outerra blog, July 2008](https://outerra.blogspot.com/2008/07/intro.html), [Outerra blog, February 2012](https://outerra.blogspot.com/2012/02/outerra-tech-demo-released.html), [Outerra blog, December 2014](https://outerra.blogspot.com/2014/12/titanim-outerra-based-military.html), [Steam, Outerra World Sandbox](https://store.steampowered.com/app/575020/) |
| Generates | All ground finer than the data, its materials, forests, grass and rocks. In the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers) that is game space and game bits (Developer; the layers are ours) | [Outerra blog, February 2009](https://outerra.blogspot.com/2009/02/procedural-terrain-algorithm.html), [Outerra blog, 29 August 2008](https://outerra.blogspot.com/2008/08/tree-placement.html), [Outerra blog, May 2012](https://outerra.blogspot.com/2012/05/procedural-grass-rendering.html), [Outerra blog, February 2014](https://outerra.blogspot.com/2014/02/2013-retrospective-2014-look-ahead.html) |
| When | While the program runs, tile by tile, mostly on the graphics card. Only the packing of the measured heights is done before (Developer) | [Outerra blog, July 2008](https://outerra.blogspot.com/2008/07/intro.html), [Outerra blog, 13 April 2011](https://outerra.blogspot.com/2011/04/new-terrain-mapper-tool.html) |
| Seed | None named in any source that we could read. The random numbers come from the coordinates (Developer) | [Outerra blog, 29 August 2008](https://outerra.blogspot.com/2008/08/tree-placement.html) |
| Approach | Measured data as the coarse start, then refined by rules and noise, then roads and other lines laid in (Developer) | [Outerra blog, July 2008](https://outerra.blogspot.com/2008/07/intro.html), [Outerra blog, March 2013](https://outerra.blogspot.com/2013/03/craters.html) |
| Input | Radar heights from the Space Shuttle (SRTM), better ones from Viewfinder Panoramas for Eurasia (2011), and the sea floor at 1 km (2012) (Developer) | [Outerra blog, 14 April 2011](https://outerra.blogspot.com/2011/04/comparison-of-old-and-new-datasets.html), [Outerra blog, February 2012](https://outerra.blogspot.com/2012/02/outerra-tech-demo-released.html) |
| What is public | The engine isn't, as far as we found. The interface for mods may be used for non-commercial and non-military purposes (Official data) | [readme of the interface](https://github.com/Outerra/anteworld/blob/c934988b38fafd9744b7a1ea7c4f89e4b6a81558/readme.md) |

## Adopted references

- `7` [Evaluation of 30m elevation data in Outerra](https://outerra.blogspot.com/2015/05/evaluation-of-30m-elevation-data-in.html) (Outerra blog, 27 May 2015; Developer): what finer data brought, what it cost, and what went wrong. **Start here if you work with measured heights.**
- `7` [Integrating Vector Data - Roads](https://outerra.blogspot.com/2010/05/integrating-vector-data-roads.html) (Outerra blog, 25 May 2010; Developer): how a road is laid into ground that is refined step by step, with pictures of the stages.
- `7` [Four Million Acres, Seriously: GPU-Based Procedural Terrains in 'Serious Sam 4: Planet Badass'](https://gpuopen.com/download/gdc-2019-agtd2-4-million-acres-serious-sam-4.pdf) (Alen Ladavac, Croteam, GDC 2019, slides; Developer of another engine): the same kind of ground in another studio, from 32 metres down. It names the Outerra blog as a source.
- `7` [Real-time Terrain Enhancement with Controlled Procedural Patterns](https://diglib.eg.org/items/43319e3d-ba25-4762-971b-ac838ec21fb8) (Charline Grenier, Éric Guérin, Éric Galin and Basile Sauvage, Computer Graphics Forum, 2024; Analysis): detail that follows the slope, and a measurement of how badly plain noise lets water flow. Free to read at the Eurographics library.
- `7` [Summary of the Validation of the Second Version of the ASTER GDEM](https://isprs-archives.copernicus.org/articles/XXXIX-B4/291/2012/isprsarchives-XXXIX-B4-291-2012.pdf) (David J. Meyer and others, ISPRS Archives, 2012; Analysis): how small a thing the radar heights really show, in table 2.
- `6` [Procedural terrain algorithm visualization](https://outerra.blogspot.com/2009/02/procedural-terrain-algorithm.html) (Outerra blog, 26 February 2009; Developer): one piece of land after each step of the rule. **Start here for the rule.**
- `6` [Horizontal displacement](https://outerra.blogspot.com/2009/11/horizontal-displacement-2.html) (Outerra blog, 12 November 2009; Developer): how points are pushed sideways to make rock bulge, with pictures of the settings.
- `6` [Tree placement](https://outerra.blogspot.com/2008/08/tree-placement.html) (Outerra blog, 29 August 2008, with a comment of 2012; Developer): where trees stand, and why everybody sees the same ones.
- `6` [Procedural grass rendering](https://outerra.blogspot.com/2012/05/procedural-grass-rendering.html) (Outerra blog, 27 May 2012; Developer): a height map of the grass first, then the blades.
- `6` [env.h](https://github.com/Outerra/anteworld/blob/c934988b38fafd9744b7a1ea7c4f89e4b6a81558/include/ot/env.h) (Outerra, interface for mods, state of 1 December 2026; Official data): the settings for forest and snow, with their defaults. The same numbers stand there since 2017.
- `5` [A new terrain mapper tool](https://outerra.blogspot.com/2011/04/new-terrain-mapper-tool.html) (Outerra blog, 13 April 2011; Developer): how the Earth is packed.
- `5` [Procedural system](https://raw.githubusercontent.com/wiki/Outerra/anteworld/Procedural-system.md) and [Road Settings](https://raw.githubusercontent.com/wiki/Outerra/anteworld/Road-Settings.md) (Outerra wiki, 2023 to 2026; Official data): what a road is made of today.

## How it works

No source gives one list of steps. The order is ours, and the dates say how old each statement is.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Pack the planet.** A tool lays the measured heights onto the six faces of a cube around the Earth and stores them in layers from coarse to fine (wavelets). About 70 GB of data became about 12 | [A cube for a sphere](../../specific/space/README.md) | Developer (May 2009, April 2011) | [Outerra blog, 22 May 2009](https://outerra.blogspot.com/2009/05/progressive-download.html), [Outerra blog, 13 April 2011](https://outerra.blogspot.com/2011/04/new-terrain-mapper-tool.html) |
| 2 | **Fetch what is near.** The finer layers of a tile are loaded only when somebody comes close. A landing in the mountains needed 30 to 40 MB | Levels of detail in a quadtree | Developer (May 2009) | [Outerra blog, 22 May 2009](https://outerra.blogspot.com/2009/05/progressive-download.html) |
| 3 | **Halve the distance.** The graphics card puts new points between the known ones on a smooth curve and adds noise. Then it does the same again, down to centimetres. How strong the noise is depends on slope, curvature and height ([below](#what-goes-between-two-points)) | [Invented detail](../../specific/terrain/README.md#TERR-36) | Developer (July 2008, February 2009) | [Outerra blog, July 2008](https://outerra.blogspot.com/2008/07/intro.html), [Outerra blog, February 2009](https://outerra.blogspot.com/2009/02/procedural-terrain-algorithm.html) |
| 4 | **Push sideways.** On steep ground the points also move away from the slope, so that rock bulges and overhangs a little | Displacement by noise | Developer (November 2009) | [Outerra blog, November 2009](https://outerra.blogspot.com/2009/11/horizontal-displacement-2.html) |
| 5 | **Make it look finer than it is.** The light is worked out from a finer round of the same noise than the mesh has | Normal maps from the generator | Developer (comment, February 2010) | [Outerra blog, February 2009](https://outerra.blogspot.com/2009/02/procedural-terrain-algorithm.html) |
| 6 | **Choose the ground.** Rock, grass, dry grass or snow, by slope, curvature and height, with noise that mixes them ([below](#rock-grass-snow-or-forest)) | [Materials by slope and height](../../specific/textures/README.md#TEX-9) | Developer (January 2009, July 2010) | [Outerra blog, January 2009](https://outerra.blogspot.com/2009/01/playing-with-detail-texturing.html), [Outerra blog, July 2010](https://outerra.blogspot.com/2010/07/collection-of-screenshots-from.html) |
| 7 | **Plant.** Each cell of about 2 by 2 metres holds one tree or none. The place gives a chance, and noise decides how high the chance must be | [Density first](../../specific/vegetation/README.md#VEG-7) | Developer (August 2008) | [Outerra blog, 3 August 2008](https://outerra.blogspot.com/2008/08/lots-of-trees.html), [Outerra blog, 29 August 2008](https://outerra.blogspot.com/2008/08/tree-placement.html) |
| 8 | **Raise the grass.** Noise gives a map of the height of the grass, a point about every 30 cm. Near the camera blades grow from it. Farther off only the top of the grass is drawn, as a surface | [Blades made in each frame](../ghost-of-tsushima/README.md) | Developer (May 2012) | [Outerra blog, May 2012](https://outerra.blogspot.com/2012/05/procedural-grass-rendering.html) |
| 9 | **Lay in roads and craters.** They are stored as lines and points and drawn into the heights of each tile when it is made ([below](#a-road-on-ground-that-isnt-there-yet)) | Lines over a heightmap | Developer (May 2010, March 2013) | [Outerra blog, May 2010](https://outerra.blogspot.com/2010/05/integrating-vector-data-roads.html), [Outerra blog, March 2013](https://outerra.blogspot.com/2013/03/craters.html) |
| 10 | **Hand the ground to the wheels.** Vehicles and people touch heights that are read back from the graphics card, in June 2010 about 15 cm apart | One ground for picture and physics | Developer (November 2008, June 2010) | [Outerra blog, 7 November 2008](https://outerra.blogspot.com/2008/11/collisions-terrain-vs-jose.html), [Outerra blog, June 2010](https://outerra.blogspot.com/2010/06/dirt-roads.html) |

### One ruler for all sizes

The posts name many sizes: 152 metres, 76, 38, about 10, 1.2, 0.15. They look like odd choices, but all are the same length cut in half again and again. The interface has a function for the edge of a tile: a quarter of the way round the planet, halved once for each level ([Outerra, cubeface.h, December 2026](https://github.com/Outerra/anteworld/blob/c934988b38fafd9744b7a1ea7c4f89e4b6a81558/include/ot/cubeface.h)). We put the Earth's radius into it.

| Halvings | Distance (our own sum) | What the makers say at this size | Source |
| --- | --- | --- | --- |
| 16 | 152.9 m | The first heights, "~152 meters" | [Outerra blog, July 2008](https://outerra.blogspot.com/2008/07/intro.html) |
| 17 | 76.4 m | The heights from May 2009, "76m sampling" | [Outerra blog, 22 May 2009](https://outerra.blogspot.com/2009/05/progressive-download.html) |
| 18 | 38.2 m | The test with finer data, "38m" | [Outerra blog, May 2015](https://outerra.blogspot.com/2015/05/evaluation-of-30m-elevation-data-in.html) |
| 20 | 9.6 m | The ground is prepared for a road at "~10m" | [Outerra blog, May 2010](https://outerra.blogspot.com/2010/05/integrating-vector-data-roads.html) |
| 22 | 2.4 m | One tree "in roughly each 2x2 meter square" | [Outerra blog, 3 August 2008](https://outerra.blogspot.com/2008/08/lots-of-trees.html) |
| 23 | 1.2 m | Heights for the wheels, first "around 1.2m" | [Outerra blog, June 2010](https://outerra.blogspot.com/2010/06/dirt-roads.html) |
| 25 | 0.30 m | The map of the grass, "roughly 30cm" | [Outerra blog, May 2012](https://outerra.blogspot.com/2012/05/procedural-grass-rendering.html) |
| 26 | 0.15 m | Heights for the wheels, later "around 0.15m" | [Outerra blog, June 2010](https://outerra.blogspot.com/2010/06/dirt-roads.html) |

That the numbers hang together in this way is our reading. A second sum supports it: six faces with 131,072 by 131,072 points and two bytes for each are 192 GB (counted with 1,024), and the post of 2009 says that the data at 76 metres is "192GB" ([Outerra blog, 22 May 2009](https://outerra.blogspot.com/2009/05/progressive-download.html)).

The table also says how much is invented. From 76 metres to 15 centimetres there are nine halvings. For each measured height the program makes up about 262,000 others (our own sum, after [Outerra blog, 22 May 2009](https://outerra.blogspot.com/2009/05/progressive-download.html) and [Outerra blog, June 2010](https://outerra.blogspot.com/2010/06/dirt-roads.html)). Stored, the Earth would then take about 50 million GB. The whole data set of the demo has about 12 ([Outerra blog, February 2012](https://outerra.blogspot.com/2012/02/outerra-tech-demo-released.html)).

## What goes between two points?

The post of February 2009 shows the same land again and again ([Outerra blog, February 2009](https://outerra.blogspot.com/2009/02/procedural-terrain-algorithm.html)). [`TERR-36`](../../specific/terrain/README.md#TERR-36) rests on tries 3 and 4. The last two are the interesting ones.

| Try | What was done | What Kemen saw | Source |
| --- | --- | --- | --- |
| 1 | New points on straight lines | The bare grid, only to show how coarse it is | [Outerra blog, February 2009](https://outerra.blogspot.com/2009/02/procedural-terrain-algorithm.html) |
| 2 | New points on smooth curves | "molten ice cream hills" | [Outerra blog, February 2009](https://outerra.blogspot.com/2009/02/procedural-terrain-algorithm.html) |
| 3 | The same noise everywhere | It "Doesn't look right". Nothing seems worn by water, and all places look alike | [Outerra blog, February 2009](https://outerra.blogspot.com/2009/02/procedural-terrain-algorithm.html) |
| 4 | Less noise on flat ground, more on steep ground | The valleys get better. The slopes are "still too monotonous" | [Outerra blog, February 2009](https://outerra.blogspot.com/2009/02/procedural-terrain-algorithm.html) |
| 5 | Below the angle of repose, still less noise: here rubble has settled | Wide meadows on gentle slopes, with a rock here and there | [Outerra blog, February 2009](https://outerra.blogspot.com/2009/02/procedural-terrain-algorithm.html) |
| 6 | More noise where the ground bulges, depending on height as well | A repair. Summits are flat at the very top, so the rule for slopes had made them too smooth | [Outerra blog, February 2009](https://outerra.blogspot.com/2009/02/procedural-terrain-algorithm.html) |

Two later posts of 2009 added the sideways push. In May it knew only how steep the ground was ([Outerra blog, 29 May 2009](https://outerra.blogspot.com/2009/05/horizontal-displacement.html)). In November it also knew to which side the slope falls, and could push rock out of the hill or carve it in ([Outerra blog, November 2009](https://outerra.blogspot.com/2009/11/horizontal-displacement-2.html)). Cliffs and canyon walls it still couldn't make ([Outerra blog, November 2009](https://outerra.blogspot.com/2009/11/horizontal-displacement-2.html)). And it had a price: on the steep parts, collisions "are no longer accurate" ([Outerra blog, 29 May 2009](https://outerra.blogspot.com/2009/05/horizontal-displacement.html)).

This demo goes through the tries on a whole mountain. Steps 2 and 4 to 7 are the tries 2 to 6, and step 3 shows how the points are made. Step 8 is about [the same tree](#the-same-tree-near-and-far) on two screens. The makers tell no numbers, so all of them are ours, partly from the measurements below.

<div class="demo" data-demo="land-between-the-measured-points" data-step="7" data-steps="1-8" markdown>

[Interactive demo: The land between the measured points, steps 1 to 8](../../demos/land-between-the-measured-points.html#step=7&steps=1-8)

</div>

A second demo does it along one line, on a heap of garden soil with a size and numbers of its own: a few measured heights, a smooth curve, and bumps by lot in each round.

<div class="demo" data-demo="a-shorter-inchworm-a-worse-hill" data-step="3" data-steps="1-5" markdown>

[Interactive demo: a shorter inchworm, a worse hill, steps 1 to 5](../../demos/a-shorter-inchworm-a-worse-hill.html#step=3&steps=1-5)

</div>

### Does real ground follow the rule?

Kemen judged by eye. No post compares the result with ground that has been measured finely. For parts of the Alps there are heights every 2 metres, free to use ([swisstopo, swissALTI3D](https://www.swisstopo.admin.ch/en/height-model-swissalti3d), [swisstopo, terms of use](https://www.swisstopo.admin.ch/en/terms-of-use-free-geodata-and-geoservices)), so we did.

**The measurement.** Three squares of nearly 4 by 4 kilometres in Switzerland: the Eiger, a mountain with a famous wall, the Titlis, and the Weissfluh above Davos, a gentler ski mountain. We kept one height for every 64 metres, the mean of its square, drew smooth curves through these, and compared them with the real ground. The *strength* is what is missing in one square of 64 metres (root mean square, in metres). The slope is read from the coarse heights alone.

| Slope on the coarse grid | Eiger: half of the squares miss more than | Titlis | Weissfluh | Source |
| --- | --- | --- | --- | --- |
| 5 to 15 degrees | 2.5 m | 1.4 m | 2.1 m | our own measurement, heights from [swisstopo, swissALTI3D](https://www.swisstopo.admin.ch/en/height-model-swissalti3d) |
| 15 to 25 | 2.3 m | 2.8 m | 2.5 m | our own measurement, heights from [swisstopo, swissALTI3D](https://www.swisstopo.admin.ch/en/height-model-swissalti3d) |
| 25 to 35 | 3.0 m | 3.4 m | 2.5 m | our own measurement, heights from [swisstopo, swissALTI3D](https://www.swisstopo.admin.ch/en/height-model-swissalti3d) |
| 35 to 45 | 5.2 m | 5.5 m | 3.9 m | our own measurement, heights from [swisstopo, swissALTI3D](https://www.swisstopo.admin.ch/en/height-model-swissalti3d) |
| 45 to 60 | 7.1 m | 10.8 m | 8.6 m (only 27 squares) | our own measurement, heights from [swisstopo, swissALTI3D](https://www.swisstopo.admin.ch/en/height-model-swissalti3d) |

So try 5 was a good idea. Up to about 35 degrees the roughness hardly grows with the slope on the Eiger and the Weissfluh, and slowly on the Titlis. Then it grows fast. The source code of Arnis reports the same border for Swiss heights cut down to 30 metres. On slopes "under about 35°" such data misses less than a metre, and on faces of 45 to 55 degrees 3 to 4 metres ([Arnis, detail.rs](https://github.com/louis-e/arnis/blob/00ca325cf42482c992eb1d1af2af701b695987d3/src/elevation/detail.rs)).

How good is each rule as a guess? We fitted it on two mountains and tried it on the third. The *typical error* is a factor: 2 means that a guess is typically off by a factor of two, up or down.

| Rule for the strength | Eiger: typical error, squares right to within a factor of 2 | Titlis | Weissfluh | Source |
| --- | --- | --- | --- | --- |
| The same everywhere | 2.39, 61% | 2.80, 53% | 2.16, 59% | our own model, heights from [swisstopo, swissALTI3D](https://www.swisstopo.admin.ch/en/height-model-swissalti3d) |
| In proportion to the slope | 1.94, 73% | 1.97, 72% | 1.95, 72% | our own model, heights from [swisstopo, swissALTI3D](https://www.swisstopo.admin.ch/en/height-model-swissalti3d) |
| Even below a limit, growing above it | 1.88, 75% | 2.03, 70% | 1.76, 79% | our own model, heights from [swisstopo, swissALTI3D](https://www.swisstopo.admin.ch/en/height-model-swissalti3d) |
| The same, and more where the ground bulges | 1.80, 76% | 1.95, 73% | 1.63, 84% | our own model, heights from [swisstopo, swissALTI3D](https://www.swisstopo.admin.ch/en/height-model-swissalti3d) |
| About the best that slope and curvature can tell | 1.71, 81% | 1.81, 78% | 1.62, 86% | our own model, heights from [swisstopo, swissALTI3D](https://www.swisstopo.admin.ch/en/height-model-swissalti3d) |

- **Kemen's rule leaves little to gain.** With all its parts it comes close to the best guess that can be made from slope and curvature. The rest depends on things that the heights don't show, such as the kind of rock (the last part is our guess; our own model, heights from [swisstopo, swissALTI3D](https://www.swisstopo.admin.ch/en/height-model-swissalti3d)).
- **The limit found itself.** We didn't tell the program about rubble. It chose 26, 28 and 23 degrees as the best limit. That is lower than the 35 above, probably because a slope that is steep in parts looks gentler on a coarse grid (our own model, heights from [swisstopo, swissALTI3D](https://www.swisstopo.admin.ch/en/height-model-swissalti3d)).
- **Tops yes, hollows no.** Of the shapes finer than 16 metres, bulging ground has a little more than its slope suggests, on all three mountains. Hollows don't. So it was right to look at one sign of the curvature only (our own model, heights from [swisstopo, swissALTI3D](https://www.swisstopo.admin.ch/en/height-model-swissalti3d)).

One thing noise can't do is to come nearer to the truth. The smooth curve is off by the strength. With invented bumps of the same strength on top, the error at each point grows by a factor of 1.4 on average (our own sum). The bumps are there for the eye and for the wheels.

## The dips that no strength can mend

What does the invented ground do to water? We counted the closed dips of at least half a metre in depth on the same three mountains, first on the real ground and then on the coarse grid with invented detail.

| Ground | Eiger: dips per km² | Titlis | Weissfluh | Source |
| --- | --- | --- | --- | --- |
| Real ground | 59 | 8.5 | 10 | our own model, heights from [swisstopo, swissALTI3D](https://www.swisstopo.admin.ch/en/height-model-swissalti3d) |
| Smooth curves alone | 0.1 | 0.1 | 0.7 | our own model, heights from [swisstopo, swissALTI3D](https://www.swisstopo.admin.ch/en/height-model-swissalti3d) |
| The same noise everywhere | 117 | 101 | 406 | our own model, rule after [Outerra blog, February 2009](https://outerra.blogspot.com/2009/02/procedural-terrain-algorithm.html) |
| Noise in proportion to the slope | 173 | 141 | 75 | our own model, rule after [Outerra blog, February 2009](https://outerra.blogspot.com/2009/02/procedural-terrain-algorithm.html) |
| Noise by the whole rule: limit and tops | 185 | 148 | 108 | our own model, rule after [Outerra blog, February 2009](https://outerra.blogspot.com/2009/02/procedural-terrain-algorithm.html) |
| Noise with the true strength in every square | 218 | 301 | 184 | our own model, heights from [swisstopo, swissALTI3D](https://www.swisstopo.admin.ch/en/height-model-swissalti3d) |

- **The rule helps where the land is gentle.** On the Weissfluh the same noise everywhere made 40 times as many dips as there are, the whole rule 11 times. On the two steep mountains the rule made more dips than the same noise everywhere, since it puts much more noise on the steep parts (our own model, rule after [Outerra blog, February 2009](https://outerra.blogspot.com/2009/02/procedural-terrain-algorithm.html)).
- **A better guess of the strength doesn't help.** Even with the true strength there are 4, 35 and 19 times as many as in reality. As few remain only if the noise is cut to 0.6, 0.3 and 0.4 of the true strength, and then the ground is too smooth (our own model, heights from [swisstopo, swissALTI3D](https://www.swisstopo.admin.ch/en/height-model-swissalti3d)).

What is it, then? We changed one thing at a time and always kept the true strength.

| Detail with the true strength | Eiger: dips per km² | Titlis | Weissfluh | Source |
| --- | --- | --- | --- | --- |
| Noise, drawn out down the hill like gullies | 49 | 73 | 43 | our own model, heights from [swisstopo, swissALTI3D](https://www.swisstopo.admin.ch/en/height-model-swissalti3d) |
| Noise, drawn out along the hill like ledges | 166 | 227 | 133 | our own model, heights from [swisstopo, swissALTI3D](https://www.swisstopo.admin.ch/en/height-model-swissalti3d) |
| The real detail of a place 900 metres away | 98 | 108 | 45 | our own model, heights from [swisstopo, swissALTI3D](https://www.swisstopo.admin.ch/en/height-model-swissalti3d) |
| The real detail of the same place, turned upside down | 157 | 154 | 80 | our own model, heights from [swisstopo, swissALTI3D](https://www.swisstopo.admin.ch/en/height-model-swissalti3d) |

- **Even real shapes make dips in the wrong place.** Moved away, the same detail had 1.7, 13 and 4.5 times as many dips as at home. Upside down it was worse still. So detail must fit the ground under it. Ice, water and falling rock shaped small and large forms together, and noise knows nothing of that (the reason is our reading; our own model, heights from [swisstopo, swissALTI3D](https://www.swisstopo.admin.ch/en/height-model-swissalti3d)).
- **Gullies drain, but not every mountain has them.** Drawing the noise out down the hill took away about three quarters of the dips. But the real missing shapes of the Eiger and the Titlis are 1.6 to 1.9 times as steep down the hill as along it (root mean square). They are ledges more than gullies. On the Weissfluh the two are about even (our own model, heights from [swisstopo, swissALTI3D](https://www.swisstopo.admin.ch/en/height-model-swissalti3d)). Arnis draws its noise out along the hill, "like rock bands" ([Arnis, detail.rs](https://github.com/louis-e/arnis/blob/00ca325cf42482c992eb1d1af2af701b695987d3/src/elevation/detail.rs)). That comes nearer to real rock, and to more dips.
- **Water stays only where a bump is steeper than the hill under it.** That explains most of these counts. On a tilted plane noise makes many dips as long as the plane is gentle, and hardly any once the plane is one and a half times as steep as the noise's own slopes. So drawing the noise out downhill helps, because it makes the bumps gentler in just that direction (our own model, compare the [demo](../../demos/where-the-puddles-go.html); heights from [swisstopo, swissALTI3D](https://www.swisstopo.admin.ch/en/height-model-swissalti3d)).
- **Direction and strength together go farthest.** Noise that is drawn out downhill and also follows the slope leaves 9, 11 and 5 dips per km² on the Eiger, the Titlis and the Weissfluh, if the rule is learned from the typical square of the other two mountains. With their average it's 24, 18 and 15, and with the mountain's own average 13, 40 and 9. On the Eiger that is always fewer than in reality, on the Weissfluh half to one and a half times as many, and on the Titlis one to five times as many. Fewer isn't always better: with the first rule the Eiger has a sixth of its real dips and is too smooth (our own model, rule after [Outerra blog, February 2009](https://outerra.blogspot.com/2009/02/procedural-terrain-algorithm.html), heights from [swisstopo, swissALTI3D](https://www.swisstopo.admin.ch/en/height-model-swissalti3d)).

In the demo a toad has only a coarse map of its hill, and a program makes up the rest. You can change the strength, the shapes and their direction, let it rain, and compare ten ways with the real hill.

<div class="demo" data-demo="where-the-puddles-go" data-step="6" data-steps="3-9" markdown>

[Interactive demo: Where do the puddles go?, steps 3 to 9](../../demos/where-the-puddles-go.html#step=6&steps=3-9)

</div>

Others have measured this too. Grenier and three co-authors asked how much rock has to be removed until all water can leave a refined landscape. Plain noise needed more than an erosion simulation on all three of their landscapes, 128 against 25 on the third, and their own noise that follows the slope lay between ([Grenier et al., 2024](https://diglib.eg.org/items/43319e3d-ba25-4762-971b-ac838ec21fb8), table 1, without a unit). "Noise introduces a lot of local pits in the terrain", they write ([Grenier et al., 2024](https://diglib.eg.org/items/43319e3d-ba25-4762-971b-ac838ec21fb8)).

For Outerra this may have mattered little for years. The demo of 2012 had no rivers or lakes ([Outerra blog, February 2012](https://outerra.blogspot.com/2012/02/outerra-tech-demo-released.html)). When rivers were planned, they weren't meant to find their way by themselves. They were to be cut in as lines, like roads, with profiles for the "river bed" ([Outerra blog, February 2014](https://outerra.blogspot.com/2014/02/2013-retrospective-2014-look-ahead.html)).

### Why finer data made trouble

In 2015 the team tried heights from a source with a point every 30 metres. Three things in the post fit together with what others have measured.

- **It holds less than it promises.** The new data was "still noticeably filtered and smoothed", and the author put its real resolution nearer to 90 metres ([Outerra blog, May 2015](https://outerra.blogspot.com/2015/05/evaluation-of-30m-elevation-data-in.html)). Measured against better maps, it shows things of 72 to 77 metres, and the older data things of 97 to 102 ([Meyer et al., 2012](https://isprs-archives.copernicus.org/articles/XXXIX-B4/291/2012/isprsarchives-XXXIX-B4-291-2012.pdf), table 2). So the finest thing in the new data is about as large as a step of Outerra's old grid (our reading).
- **The old grid was enough.** Filled from the new source, the grid of 76 metres looked "way better" and stayed about as large. A grid of 38 metres took three times the room, 39 GB in place of 12.5, and the author wasn't sure that it was worth it ([Outerra blog, May 2015](https://outerra.blogspot.com/2015/05/evaluation-of-30m-elevation-data-in.html)).
- **The invented detail went wrong.** On the finer grid the refinement seemed to be "overreacting and producing a lot of small dips" ([Outerra blog, May 2015](https://outerra.blogspot.com/2015/05/evaluation-of-30m-elevation-data-in.html)). A year before, the team had written that its rules were "so far tuned for details below 100m", and that Mars, with a point every 500 metres, needed settings of its own ([Outerra blog, February 2014](https://outerra.blogspot.com/2014/02/2013-retrospective-2014-look-ahead.html)).

The post goes on to say that the smoothing of the data has "some negative consequences" for the refinement ([Outerra blog, May 2015](https://outerra.blogspot.com/2015/05/evaluation-of-30m-elevation-data-in.html)). The other thing that could be wrong is the strength, if it had been tuned for the old grid. We tried both with a grid of 32 metres in place of 64:

| Start | Eiger: dips per km² | Titlis | Weissfluh | Source |
| --- | --- | --- | --- | --- |
| 64 m grid, whole rule (as above) | 185 | 148 | 108 | our own model, rule after [Outerra blog, February 2009](https://outerra.blogspot.com/2009/02/procedural-terrain-algorithm.html) |
| 32 m grid, strength measured for 32 m | 114 | 96 | 37 | our own model, rule after [Outerra blog, February 2009](https://outerra.blogspot.com/2009/02/procedural-terrain-algorithm.html) |
| 32 m grid blurred over 78 m, strength for 32 m | 124 | 107 | 40 | our own model, rule after [Outerra blog, February 2009](https://outerra.blogspot.com/2009/02/procedural-terrain-algorithm.html) |
| 32 m grid, strength still that for 64 m | 692 | 587 | 515 | our own model, rule after [Outerra blog, February 2009](https://outerra.blogspot.com/2009/02/procedural-terrain-algorithm.html) |
| 32 m grid blurred over 78 m, strength for 64 m | 712 | 609 | 559 | our own model, rule after [Outerra blog, February 2009](https://outerra.blogspot.com/2009/02/procedural-terrain-algorithm.html) |

The blur added about a tenth to the dips. The wrong strength made six to fourteen times as many. On the finer grid the bumps are half as long, and must be less than half as high: about 44% was right on our mountains. Whether this is what happened in Outerra, we can't say. It's enough of a reason to tune the strength again after every change of the data.

**What the model can't say.** How Outerra's ground really looks. Its noise, its numbers and its order of steps aren't public. Three mountains in one country aren't the Earth: no desert, no coast, no plain. The number of dips also depends on small choices. If the random numbers of the finest noise lie on the corners of the cells that we count, and not in their middle, noise of true strength leaves a fifth to a quarter fewer dips, which is still 3 to 27 times as many as in reality. It depends on how fast the noise gets weaker with each halving. We used 0.55, near what the real ground has (0.48 to 0.67). With 0.45 the noise of true strength made about half as many dips, still 1.8 to 17 times as many as in reality. Counting only dips deeper than 1 or 2 metres, or already those of 0.2, doesn't change the picture. The Swiss heights have errors of their own.

**Settings, for whoever wants to count again.** The squares are those of [SSX](../ssx/README.md#would-the-real-ground-do), tiles of 2 metres, of which we use the first 1,984 by 1,984 cells from the north-west corner. A coarse height is the mean of 32 by 32 cells and stands in their middle. Between coarse heights runs a Catmull-Rom curve, first along the rows, then along the columns. The two outermost squares on each side are left out of all counts. Slope: from the two neighbours to the east and west and the two to the north and south. Curvature: the coarse height minus the mean of these four. All fits are least squares on the logarithm of the strength plus 0.05 metres. So a rule learns the typical square and not the average one, which is higher because a few squares miss very much. The slope enters as its tangent, and for the second rule 0.02 is added to it. Rule 3 is a × (the larger of slope and limit ÷ limit) to the power p, with whole degrees from 5 to 59 tried as limits. Rule 4 multiplies this by (1 + curvature ÷ 5 metres) to another power where the ground bulges, and is fitted anew. The "best" row takes the mean logarithm of the 60 squares on the other two mountains that are most alike in slope (in tens of degrees) and curvature (inverse hyperbolic sine of half of it). Noise: normally distributed random numbers on grids of 32, 16, 8 and 4 metres (16, 8 and 4 on the finer start), drawn through by the same curve. Each number stands in the middle of its square, as the coarse heights do. Each grid counts 0.55 times the one before, and the sum is scaled to a strength of 1 and multiplied by the rule's strength, which is read in straight lines between the middles of the squares. Drawn-out noise: the mean along the slope of the smooth ground, one grid step to each side, in steps of half a grid step, then scaled again. Moved detail: the real detail divided by its own strength, which is read in straight lines as well, taken from 640 metres to the north and 640 to the west (at the edge, from the other side of the square), times the strength of the new place. Water: the ground in cells of 4 metres is filled up from the edge until everything drains to one of eight neighbours. Cells under water that touch are one dip. The numbers are the means of five draws, which differ by less than 6% from the mean. A second program, written apart in another language, with other random numbers and another way to fill the dips, gave all tables again, the counts to within 9% and mostly within 3%. A third, written for a last check from this text alone, repeats the slopes, four of the rules and most of the dips. Strengths and errors are the same, and the dips agree to within 3%, and to within 11% for the detail that was moved, except on the finer grid with the old strength. There it has 1 to 12% fewer, because it works out that strength from the slopes of the finer grid.

In the demo a shorter worm measures the heap at twice as many places. If the program goes on with its old list of bumps, the copy has twelve hollows, and the real heap five. If it takes the bumps by the distance between the points, the copy has five as well. These are the demo's own rules, not Outerra's.

<div class="demo" data-demo="a-shorter-inchworm-a-worse-hill" data-step="6" data-steps="6-10" markdown>

[Interactive demo: a shorter inchworm, a worse hill, steps 6 to 10](../../demos/a-shorter-inchworm-a-worse-hill.html#step=6&steps=6-10)

</div>

## Rock, grass, snow or forest?

| Cover | How it is decided | When | Evidence | Source |
| --- | --- | --- | --- | --- |
| Rock | Ground steeper than a set angle of repose. Bulging ground counts as slightly steeper, so that rock shows at the top of a slope | January 2009 | Developer | [Outerra blog, January 2009](https://outerra.blogspot.com/2009/01/playing-with-detail-texturing.html) |
| Grass | Gentler ground gets one of three pictures. Noise mixes them, with dry grass likelier on slopes. A second noise shifts the colours a little | January 2009 | Developer | [Outerra blog, January 2009](https://outerra.blogspot.com/2009/01/playing-with-detail-texturing.html) |
| Snow | Ground flatter than a critical slope that depends on the height. The author calls it "A quick hack" | July 2010 | Developer | [Outerra blog, July 2010](https://outerra.blogspot.com/2010/07/collection-of-screenshots-from.html) |
| Snow, later | A "virtual elevation" that rises towards the poles and with the curvature. Snow begins at 4,900 metres, and at 6,000 covers all but steep rock | Defaults of 2017 to 2026 | Official data | [Outerra, env.h, December 2026](https://github.com/Outerra/anteworld/blob/c934988b38fafd9744b7a1ea7c4f89e4b6a81558/include/ot/env.h) |
| Forest | A chance from height, slope and curvature, held against noise | August 2008 | Developer | [Outerra blog, 29 August 2008](https://outerra.blogspot.com/2008/08/tree-placement.html) |
| Forest, later | Each place has a given density of plants. Limits with soft edges for height, slope and curvature remain, and the sunny side counts | In the program since 2013, defaults of 2017 to 2026 | Developer, Official data | [Outerra blog, February 2014](https://outerra.blogspot.com/2014/02/2013-retrospective-2014-look-ahead.html), [Outerra, env.h, December 2026](https://github.com/Outerra/anteworld/blob/c934988b38fafd9744b7a1ea7c4f89e4b6a81558/include/ot/env.h) |

**Why noise in the forest?** First every place with a chance above a fixed limit had its tree. That gave "large continuous forest areas". With a limit that changes smoothly, there were clearings, separate woods and "an occasional lonely tree" ([Outerra blog, 29 August 2008](https://outerra.blogspot.com/2008/08/tree-placement.html)).

This has a side effect that the post doesn't mention. Noise that is a sum of several layers mostly lies near its middle. Say that it swings around 0.5 with a spread of 0.15 (standard deviation). Then a place that should be three tenths wood gets 9%, and one that should be seven tenths gets 91% (our own sum, for the method of [Outerra blog, 29 August 2008](https://outerra.blogspot.com/2008/08/tree-placement.html)). Thin woods vanish and dense ones close. If a density is given, spread the noise evenly over its range first ([`DENS-5`](../../general/density-functions.md#DENS-5)).

**From one forest to many.** The demo of 2012 had "just a single biome", northern forest for the whole planet ([Outerra blog, February 2012](https://outerra.blogspot.com/2012/02/outerra-tech-demo-released.html)). During 2013 came the colours of the land and the density of its plants ([Outerra blog, February 2014](https://outerra.blogspot.com/2014/02/2013-retrospective-2014-look-ahead.html)). So the density says how much grows, and the shape of the ground says where exactly (our reading). We found no source that says where the densities come from. The interface doesn't say how its limits are joined into one number, or in which units slope and curvature are given.

**Snow by latitude.** The header gives the shift as 3,500 metres times the sine of the latitude ([Outerra, env.h, December 2026](https://github.com/Outerra/anteworld/blob/c934988b38fafd9744b7a1ea7c4f89e4b6a81558/include/ot/env.h)). If it is simply added to the height, snow begins at 4,900 metres on the equator, 2,360 in the Swiss Alps and 1,870 at 60 degrees north (our own sum, at zero curvature).

## The same tree, near and far

**Coming back.** In 2012 somebody asked under the post on trees whether another player would see the same bush. The answer: the randomness "is deterministic". The world coordinates of a cell are scrambled into a few numbers. They move the tree within its cell and choose its kind and height ([Outerra blog, 29 August 2008](https://outerra.blogspot.com/2008/08/tree-placement.html)). Nothing has to be stored, and the order in which tiles are made doesn't matter ([`SEED-5`](../../general/randomness.md#SEED-5)).

**Going up.** Trees and grass have a stand-in for the distance:

| Thing | Near | Far | Source |
| --- | --- | --- | --- |
| Trees | A flat picture for each tree, more than 500,000 at once | Where a point of the ground covers more than 2 by 2 metres, only the colour of the tree is left in it | [Outerra blog, 3 August 2008](https://outerra.blogspot.com/2008/08/lots-of-trees.html) |
| Grass | Blades, up to 45 metres away | The surface of the grass tops, coloured like it | [Outerra blog, May 2012](https://outerra.blogspot.com/2012/05/procedural-grass-rendering.html) |

The grass has a reason in play. In the game ArmA 2, wrote a reader in 2011, somebody lying in high grass can be seen from afar as if on bare ground, since the grass isn't drawn there ([Outerra blog, May 2011](https://outerra.blogspot.com/2011/05/bumpy-grass-effect.html), comment). Outerra's answer is the surface. What the blades hide near the camera, "will be hidden under the distant canopy as well" ([Outerra blog, May 2012](https://outerra.blogspot.com/2012/05/procedural-grass-rendering.html)). [Ghost of Tsushima](../ghost-of-tsushima/README.md#lessons) solved another part of this and fixed one height for all grass that hides.

## A road on ground that isn't there yet

A road is easy to press into a finished landscape. Here the landscape gets new points with every step that somebody takes towards it. Three versions led to the answer:

| When | How | What was wrong or new | Source |
| --- | --- | --- | --- |
| June 2009 | A curve through a few points is drawn into the heights and the materials of a tile. At the sides the road's height fades into the ground | A first concept. Road markings are too fine for the map of materials | [Outerra blog, June 2009](https://outerra.blogspot.com/2009/06/roads.html) |
| May 2010 | The ground is filled and cut at a step of about 10 metres first. Then the noise refines it, and the road is laid in exactly at the end | The cut through a hill had been "unnaturally smooth". Now only the border of the road is, and the bank gets as rough as the hill | [Outerra blog, May 2010](https://outerra.blogspot.com/2010/05/integrating-vector-data-roads.html) |
| June 2010 | A road has a profile with a number for each place across it: 1 follows the curve exactly, less lets the ground and the noise through | One method for asphalt and for tracks with ruts | [Outerra blog, June 2010](https://outerra.blogspot.com/2010/06/dirt-roads.html) |
| April 2012 | Finer pieces, and a narrower border on the inside of bends | No more spikes beside the road and folds in bends | [Outerra blog, April 2012](https://outerra.blogspot.com/2012/04/road-interpolator.html) |
| 2023 to 2026 | Profiles with lanes, kerbs, pavements and banks. Models such as guard rails repeat along the line. A bridge leaves the ground alone | Official data. A tunnel still wipes out what stands above it (August 2026) | [Outerra wiki, Procedural system](https://raw.githubusercontent.com/wiki/Outerra/anteworld/Procedural-system.md), [Outerra wiki, Road Settings](https://raw.githubusercontent.com/wiki/Outerra/anteworld/Road-Settings.md) |

The order is the point. Prepare the ground while it's still coarse, let the program roughen it, and put in what must be exact last. Trees stay away from the road and its border by themselves, and the same method levels the ground for runways ([Outerra blog, May 2010](https://outerra.blogspot.com/2010/05/integrating-vector-data-roads.html)). Craters use the same stage. One takes 64 bits, and like roads they cost something only when a tile is made ([Outerra blog, March 2013](https://outerra.blogspot.com/2013/03/craters.html)).

## What is measured, computed and made by hand?

| Thing | Measured | Computed | By hand | Source |
| --- | --- | --- | --- | --- |
| Land | Heights every 76 m (2009), sea floor every 1 km | Everything between | Nothing | [Outerra blog, 22 May 2009](https://outerra.blogspot.com/2009/05/progressive-download.html), [Outerra blog, February 2012](https://outerra.blogspot.com/2012/02/outerra-tech-demo-released.html) |
| Ground | Perhaps the colours of the land, which are given since 2013. From where, no source says | Rock, grass and snow | The pictures. "The textures didn't come from an artist", says the post of 2009 | [Outerra blog, February 2014](https://outerra.blogspot.com/2014/02/2013-retrospective-2014-look-ahead.html), [Outerra blog, January 2009](https://outerra.blogspot.com/2009/01/playing-with-detail-texturing.html) |
| Plants | Perhaps their density, given since 2013 | Place, kind and height of each tree, every blade | No source says how the pictures of the trees were made | [Outerra blog, February 2014](https://outerra.blogspot.com/2014/02/2013-retrospective-2014-look-ahead.html), [Outerra blog, 29 August 2008](https://outerra.blogspot.com/2008/08/tree-placement.html), [Outerra blog, May 2012](https://outerra.blogspot.com/2012/05/procedural-grass-rendering.html) |
| Roads and airfields | Planned in 2014 from OpenStreetMap | Banks, cuts, ruts | The points of the line, one by one (2010 to 2012) | [Outerra blog, February 2014](https://outerra.blogspot.com/2014/02/2013-retrospective-2014-look-ahead.html), [Outerra blog, May 2010](https://outerra.blogspot.com/2010/05/integrating-vector-data-roads.html), [Outerra blog, March 2012](https://outerra.blogspot.com/2012/03/road-tool.html) |
| Towns | Not in the demo. The store page of World Sandbox promises roads, buildings, forests and waterways from "multiple data sources" | Not told | Ready-made objects, placed one by one (2012) | [Steam, Outerra World Sandbox](https://store.steampowered.com/app/575020/), [Outerra blog, February 2012](https://outerra.blogspot.com/2012/02/outerra-tech-demo-released.html) |

In nothing that we could read does a village come from noise. In 2013 Kemen said that the game "is not planning to recreate present-day Earth" ([Kemen in Lo-Ping, May 2013](https://www.lo-ping.org/2013/05/17/interview-outerra-a-playable-earth/2/)). A year later many people wanted "all the civilization stuff" ([Outerra blog, February 2014](https://outerra.blogspot.com/2014/02/2013-retrospective-2014-look-ahead.html)).

## What was tried and given up?

| Tried | What came of it | Source |
| --- | --- | --- |
| The same noise everywhere | Replaced by the rule with slope, angle of repose and curvature (2009) | [Outerra blog, February 2009](https://outerra.blogspot.com/2009/02/procedural-terrain-algorithm.html) |
| A fixed limit for trees | Replaced by a limit made of noise (2008) | [Outerra blog, 29 August 2008](https://outerra.blogspot.com/2008/08/tree-placement.html) |
| A sideways push that knows only how steep it is | Replaced by one that knows the direction (2009) | [Outerra blog, 29 May 2009](https://outerra.blogspot.com/2009/05/horizontal-displacement.html), [Outerra blog, November 2009](https://outerra.blogspot.com/2009/11/horizontal-displacement-2.html) |
| An older packing tool, partly made outside the team | It needed a week for the Earth. The new one needed an hour (2011) | [Outerra blog, 13 April 2011](https://outerra.blogspot.com/2011/04/new-terrain-mapper-tool.html) |
| A finer sea floor | It had been blown up from coarser data. The program took the invented points for real ones, and an island of Hawaii looked "much worse" than from 1 km (2015) | [Outerra blog, May 2015](https://outerra.blogspot.com/2015/05/evaluation-of-30m-elevation-data-in.html) |
| New heights from NASA (NASADEM, early version) | In one bad area better than before, but "basically unusable without extensive corrections". In the Amazon delta the land sank below zero (2018) | [Outerra blog, January 2018](https://outerra.blogspot.com/2018/01/preliminary-comparison-of-nasadem.html) |

The sea floor teaches the most. Refinement needs to know which points are real. Whoever fills a grid with points between the measured ones, before the program sees it, takes away its chance to do that better (our reading of [Outerra blog, May 2015](https://outerra.blogspot.com/2015/05/evaluation-of-30m-elevation-data-in.html)).

## Others with the same recipe

| Program | Starts from | How the gap is filled | Evidence | Source |
| --- | --- | --- | --- | --- |
| Outerra | 76 m, measured | Smooth curves, noise by slope, angle of repose and curvature, push to the side | Developer (2009) | [Outerra blog, February 2009](https://outerra.blogspot.com/2009/02/procedural-terrain-algorithm.html), [Outerra blog, November 2009](https://outerra.blogspot.com/2009/11/horizontal-displacement-2.html) |
| Serious Sam 4 (Croteam) | 32 m, made beforehand, for a land of about 128 by 128 km | Smooth curves, more noise higher up and above the angle of repose, push to the side after Outerra's blog. Where somebody edits, the invented heights are frozen and stored | Developer (2019, game unfinished) | [Ladavac, GDC 2019, slides](https://gpuopen.com/download/gdc-2019-agtd2-4-million-acres-serious-sam-4.pdf), [GDC Vault, abstract](https://www.gdcvault.com/play/1025815) |
| [Arnis](../arnis/README.md) | 30 m, measured, where nothing finer exists | Noise in bands along the hill, only on steep ground, with a measured strength | Developer (source code, December 2026) | [Arnis, detail.rs](https://github.com/louis-e/arnis/blob/00ca325cf42482c992eb1d1af2af701b695987d3/src/elevation/detail.rs) |

Croteam's slides warn that ground made by a program alone is slow and "Looks artificial", "but only if you generate everything!" ([Ladavac, GDC 2019, slides](https://gpuopen.com/download/gdc-2019-agtd2-4-million-acres-serious-sam-4.pdf)). Their density of plants is a map, too, and works together with height, slope and curvature as in Outerra ([Ladavac, GDC 2019, slides](https://gpuopen.com/download/gdc-2019-agtd2-4-million-acres-serious-sam-4.pdf)).

## What the sources don't say

- **Which grid today's version uses,** and with which noise. The last word on both is from 2015 ([Outerra blog, May 2015](https://outerra.blogspot.com/2015/05/evaluation-of-30m-elevation-data-in.html)).
- **Where the colours of the land and the densities of plants come from** ([Outerra blog, February 2014](https://outerra.blogspot.com/2014/02/2013-retrospective-2014-look-ahead.html)).
- **How rivers and lakes are made** in World Sandbox, and how towns are filled ([Steam, Outerra World Sandbox](https://store.steampowered.com/app/575020/)).
- **What happens to roads and buildings** when new heights are put under them ([Outerra blog, May 2015](https://outerra.blogspot.com/2015/05/evaluation-of-30m-elevation-data-in.html)).
- **How a tree is made.** The posts speak only of where it stands ([Outerra blog, 29 August 2008](https://outerra.blogspot.com/2008/08/tree-placement.html)).

The team's forum may answer some of this. It gave only error messages when we asked for it on 27 December 2026. An hour of talk with Kemen from June 2011 is announced on the blog as a podcast ([Outerra blog, June 2011](https://outerra.blogspot.com/2011/06/podcast-about-outerra.html)), but its site couldn't be opened safely.

## Family

What came after, as far as sources say, with what each one changed in how it makes its content. The table is data from [lineage.csv](../lineage.csv), shown with the other families on [Families of games](../families.md):

<!-- lineage:outerra -->

| Game | Year | Descends from | What it changed in generation | Evidence | Source |
| --- | --- | --- | --- | --- | --- |
| Outerra | 2008 | — | The first of this family: a whole Earth whose detail below the measured grid is invented on the graphics card, and since 2012 grass that grows blade by blade from a map of its height | Developer | [Outerra blog, July 2008](https://outerra.blogspot.com/2008/07/intro.html), [Outerra blog, May 2012](https://outerra.blogspot.com/2012/05/procedural-grass-rendering.html) |
| [Ghost of Tsushima](../ghost-of-tsushima/README.md) | 2020 | Outerra (influence) | Every blade of grass is made on the graphics card in each frame, from a jittered grid and maps, and all plants move in the wind | Developer | [Wohllaib, GDC 2021](https://www.youtube.com/watch?v=Ibe1JBF5i5Y), [Rockenbeck, GDC 2021](https://www.youtube.com/watch?v=d61_o4CGQd8) |
| Serious Sam 4 | 2020 | Outerra (influence) | Ground for about 128 by 128 km from a grid of 32 m, with noise by height and angle of repose. The slides name Kemen's blog for the points that are pushed sideways on steep slopes | Developer | [Ladavac, GDC 2019, slides](https://gpuopen.com/download/gdc-2019-agtd2-4-million-acres-serious-sam-4.pdf), [Steam](https://store.steampowered.com/app/257420/Serious_Sam_4/) |
| Ghost of Yōtei | 2025 | Ghost of Tsushima (sequel) | Twice as many items from the system on the graphics card, and a buffer of weapon strokes that plants read, so that most of them can be cut | Developer | [Bentley, 2025](https://blog.playstation.com/2025/10/23/ghost-of-yotei-tech-deep-dive/) |

<!-- /lineage:outerra -->

## Versions

| Date | What changed in generation | Source |
| --- | --- | --- |
| July 2008 | First post. Heights about 150 metres apart, detail by noise, first trees in August | [Outerra blog, July 2008](https://outerra.blogspot.com/2008/07/intro.html), [Outerra blog, 3 August 2008](https://outerra.blogspot.com/2008/08/lots-of-trees.html) |
| 2009 | The rule for the noise (February), heights every 76 metres (May), push to the side (May, November), first roads (June) | [Outerra blog, February 2009](https://outerra.blogspot.com/2009/02/procedural-terrain-algorithm.html), [Outerra blog, 22 May 2009](https://outerra.blogspot.com/2009/05/progressive-download.html), [Outerra blog, 29 May 2009](https://outerra.blogspot.com/2009/05/horizontal-displacement.html), [Outerra blog, June 2009](https://outerra.blogspot.com/2009/06/roads.html) |
| 2010 | Roads that change the ground around them, dirt tracks, physics at 15 cm | [Outerra blog, May 2010](https://outerra.blogspot.com/2010/05/integrating-vector-data-roads.html), [Outerra blog, June 2010](https://outerra.blogspot.com/2010/06/dirt-roads.html) |
| April 2011 | New packing tool. Heights with "much better erosion shapes". The old ones had been blurred, and the noise "didn't like it" | [Outerra blog, 13 April 2011](https://outerra.blogspot.com/2011/04/new-terrain-mapper-tool.html), [Outerra blog, 14 April 2011](https://outerra.blogspot.com/2011/04/comparison-of-old-and-new-datasets.html) |
| February 2012 | Demo and early version, with one biome | [Outerra blog, February 2012](https://outerra.blogspot.com/2012/02/outerra-tech-demo-released.html) |
| 2012 and 2013 | Grass blades (May 2012), craters (March 2013), random rocks, colours and plant density | [Outerra blog, May 2012](https://outerra.blogspot.com/2012/05/procedural-grass-rendering.html), [Outerra blog, March 2013](https://outerra.blogspot.com/2013/03/craters.html), [Outerra blog, February 2014](https://outerra.blogspot.com/2014/02/2013-retrospective-2014-look-ahead.html) |
| 2015 to 2018 | Tests with new heights. The posts don't say what was taken over | [Outerra blog, May 2015](https://outerra.blogspot.com/2015/05/evaluation-of-30m-elevation-data-in.html), [Outerra blog, January 2018](https://outerra.blogspot.com/2018/01/preliminary-comparison-of-nasadem.html) |
| 2023 to 2026 | Documentation for roads, bridges, tunnels and mods. World Sandbox isn't released | [Outerra wiki, Procedural system](https://raw.githubusercontent.com/wiki/Outerra/anteworld/Procedural-system.md), [Outerra wiki, Road Settings](https://raw.githubusercontent.com/wiki/Outerra/anteworld/Road-Settings.md), [Steam, Outerra World Sandbox](https://store.steampowered.com/app/575020/) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Keep invented detail low and even up to the angle of repose, let it grow above, and give bulging ground a little more. Slope alone is only half of the rule | [`TERR-36`](../../specific/terrain/README.md#TERR-36) | [Outerra blog, February 2009](https://outerra.blogspot.com/2009/02/procedural-terrain-algorithm.html), [Arnis, detail.rs](https://github.com/louis-e/arnis/blob/00ca325cf42482c992eb1d1af2af701b695987d3/src/elevation/detail.rs), our model |
| Tie the strength of the noise to the distance between the measured points, and set it again when the data changes. Twice as fine means less than half as strong | [`TERR-53`](../../specific/terrain/README.md#TERR-53) | [Outerra blog, February 2014](https://outerra.blogspot.com/2014/02/2013-retrospective-2014-look-ahead.html), [Outerra blog, May 2015](https://outerra.blogspot.com/2015/05/evaluation-of-30m-elevation-data-in.html), [Arnis, detail.rs](https://github.com/louis-e/arnis/blob/00ca325cf42482c992eb1d1af2af701b695987d3/src/elevation/detail.rs), our model |
| Count the closed dips after you have added detail. If water should run there, noise of any strength needs a repair afterwards, or rivers cut in as lines | [`SIM-6`](../../general/simulation.md#SIM-6), [`TERR-52`](../../specific/terrain/README.md#TERR-52) | [Outerra blog, May 2015](https://outerra.blogspot.com/2015/05/evaluation-of-30m-elevation-data-in.html), [Grenier et al., 2024](https://diglib.eg.org/items/43319e3d-ba25-4762-971b-ac838ec21fb8), our model |
| Fill the grid that you have from better data before you make it finer. It may cost nothing and bring most of the gain | [`TERR-50`](../../specific/terrain/README.md#TERR-50) | [Outerra blog, May 2015](https://outerra.blogspot.com/2015/05/evaluation-of-30m-elevation-data-in.html), [Meyer et al., 2012](https://isprs-archives.copernicus.org/articles/XXXIX-B4/291/2012/isprsarchives-XXXIX-B4-291-2012.pdf) |
| Give the program the points that were measured, not a copy that somebody has blown up to a finer grid | [`TERR-50`](../../specific/terrain/README.md#TERR-50) | [Outerra blog, May 2015](https://outerra.blogspot.com/2015/05/evaluation-of-30m-elevation-data-in.html) |
| Prepare the ground for a road while it is coarse, let the noise roughen it, and lay in the exact part last | [`TERR-51`](../../specific/terrain/README.md#TERR-51) | [Outerra blog, May 2010](https://outerra.blogspot.com/2010/05/integrating-vector-data-roads.html) |
| Work out each plant from the coordinates of its cell | [`SEED-5`](../../general/randomness.md#SEED-5) | [Outerra blog, 29 August 2008](https://outerra.blogspot.com/2008/08/tree-placement.html) |
| If grass can hide something near the camera, draw its height in the distance as well | [Vegetation](../../specific/vegetation/README.md): no rule yet | [Outerra blog, May 2012](https://outerra.blogspot.com/2012/05/procedural-grass-rendering.html), [Outerra blog, May 2011](https://outerra.blogspot.com/2011/05/bumpy-grass-effect.html) |
| When noise decides against a map of densities, spread its values evenly first, or thin woods vanish and dense ones close | [`DENS-5`](../../general/density-functions.md#DENS-5) | [Outerra blog, 29 August 2008](https://outerra.blogspot.com/2008/08/tree-placement.html), our own sum |
