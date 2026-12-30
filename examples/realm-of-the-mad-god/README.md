# Realm of the Mad God

Realm of the Mad God (RotMG) is a co-operative multiplayer role-playing game, made by Wild Shadow Studios in 2010 and 2011, run by Kabam from 2012 and by DECA Games since 2016. Until 2024 its world, the Realm, was an island: new players started alone on the beach and later met on the central mountain to fight bosses. Those maps came from generators written by Amit Patel (Red Blob Games), who worked with Wild Shadow on the game. His 2010 article "Polygonal Map Generation for Games" describes the generator, mapgen2, which builds islands from Voronoi polygons. He later called the article influential, and many other map generators started from it.

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

The game did not generate maps while players played. The developers ran the generator offline, picked maps they liked and shipped thirteen fixed maps, which the game used from 2010 to 2024. In 2024 DECA Games replaced them with a new map, and the sources don't say how that map was made.

This page describes mapgen2 as Amit wrote it in 2010, in Flash, and says for each step whether the game used it, as far as Amit's posts say. The game's own later steps were never published. The page then follows the generators that came before and after it, from mapgen1 to mapgen4. Amit's own pages are Developer evidence for the generator. His statements about what the game changed are partly his own reading of the shipped maps, and the page says so where it matters.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Wild Shadow Studios (Alex Carobus and Rob Shillingsburg). Public beta from January 2010, browser release on 20 June 2011, on Steam from 20 February 2012. Run by Kabam from June 2012 and by DECA Games from July 2016. The Unity remake *Realm of the Mad God Exalt* came out on 22 July 2020 | [Wikipedia, Realm of the Mad God](https://en.wikipedia.org/wiki/Realm_of_the_Mad_God) |
| Map generators | Amit Patel: mapgen1 with Perlin noise (January 2010), used for the first six months of alpha testing, then mapgen2 with Voronoi polygons (summer 2010) | [Making maps with noise functions](https://www.redblobgames.com/maps/terrain-from-noise/), [Polygonal Map Generation for Games](https://theory.stanford.edu/~amitp/game-programming/polygon-map-generation/) |
| Generates | The Realm's island map, which is the game space layer of the [Hendrikx pyramid](../../general/taxonomy.md): coastline, elevation, rivers, moisture and biomes, exported as a 2048 × 2048 tile grid. The game added its own biomes, monster zones and vegetation on top, and used the polygons to place quests. Dungeons are a separate system, with random layouts for most of them | [Polygon map generation FAQ](https://simblob.blogspot.com/2012/02/polygon-map-generation-faq.html), [Wikipedia](https://en.wikipedia.org/wiki/Realm_of_the_Mad_God) |
| When | Offline, by the developers: thirteen generated maps shipped with the game and were used from 2010 to 2024. Between instances of the same map, the ground and the building locations stay the same, while the buildings themselves and the trees vary | [Red Blob Games, RotMG map seeds](https://www.redblobgames.com/blog/2025-11-07-rotmg-seeds/), [RealmEye wiki, Maps of the Realm](https://www.realmeye.com/wiki/maps-of-the-realm) |
| Seed | A mapgen2 seed is a number plus a variant, such as `30997-1`. The variant changes the rivers and biomes but keeps the island shape. The developers didn't keep the seeds of the shipped maps; in 2025 Amit found close matches for nine of the thirteen | [Red Blob Games, RotMG map seeds](https://www.redblobgames.com/blog/2025-11-07-rotmg-seeds/), [Rotmg Map Seeds write-up](https://www.redblobgames.com/x/2544-rotmg-map-seeds/) |
| Approach | Constructive, run offline and chosen by hand. Noise shapes only the coastline. A graph of polygons carries everything that gameplay depends on, such as elevation, rivers and moisture (see the [taxonomy](../../general/taxonomy.md)) | [Polygonal Map Generation for Games](https://theory.stanford.edu/~amitp/game-programming/polygon-map-generation/) |

## Adopted references

- `9` [Polygonal Map Generation for Games](https://theory.stanford.edu/~amitp/game-programming/polygon-map-generation/) ([archived copy](https://web.archive.org/web/20260101103942/http://www-cs-students.stanford.edu/~amitp/game-programming/polygon-map-generation/)) (Amit Patel, 2010, updated 2025; Developer): the whole mapgen2 pipeline, the gameplay needs behind each step, what the game used, and the history of the project. **Start here.** The original host didn't answer on 2026-11-28, so the archived copy is linked too.
- `8` [Mapgen2 Procedural Island Map Generator](https://www.redblobgames.com/maps/mapgen2/) (Red Blob Games, 2017; Developer): the HTML5 version of the demo, with seeds and variants, source code, and notes on what to change for a game with other needs.
- `7` [Mapgen4 Procedural Map Generator](https://www.redblobgames.com/maps/mapgen4/) (Red Blob Games, 2018; Developer): the successor, where you paint mountains and oceans and it simulates wind and rain, with a list of all its blog posts.
- `7` [Polygon map generation FAQ](https://simblob.blogspot.com/2012/02/polygon-map-generation-faq.html) (Amit Patel, 2012; Developer): how the polygons became the game's tile map, and what the game did with the exported data.
- `7` [RotMG map seeds](https://www.redblobgames.com/blog/2025-11-07-rotmg-seeds/) (Red Blob Games, 2025; Developer): the thirteen maps that shipped, and the search for their lost seeds.

## How it works

Mapgen2 works backwards from what the game needed. Players had to be able to walk uphill from the beach to the mountain, and to follow rivers down to the beach, so elevation had to rise steadily from the coast. Amit therefore built the coastline first and derived everything else from distances on a graph of polygons, using noise only for shapes that gameplay didn't constrain ([Polygonal Map Generation for Games](https://theory.stanford.edu/~amitp/game-programming/polygon-map-generation/)).

| Step | What happens in mapgen2 (2010) | In Realm of the Mad God | Technique | Evidence | Source |
| --- | --- | --- | --- | --- | --- |
| 1 | A random number generator whose seed can be reset makes each map reproducible from its seed and variant | The seeds weren't recorded, so the shipped maps can only be matched approximately | [Randomness](../../general/randomness.md) | Developer | [Polygonal Map Generation](https://theory.stanford.edu/~amitp/game-programming/polygon-map-generation/), [RotMG map seeds](https://www.redblobgames.com/blog/2025-11-07-rotmg-seeds/) |
| 2 | Random points are made more even with two rounds of an approximate Lloyd relaxation, which moves each point to the average of its polygon's corners. They become Voronoi polygons. The final demo also moves the corners, which gives a barycentric dual mesh instead of true Voronoi polygons | The polygons were the structure the game used to place quests | [Noise](../../general/noise.md) | Developer | [Polygonal Map Generation](https://theory.stanford.edu/~amitp/game-programming/polygon-map-generation/), [FAQ](https://simblob.blogspot.com/2012/02/polygon-map-generation-faq.html) |
| 3 | The map is stored as two linked graphs: polygon centres with their Delaunay neighbours, for anything about adjacency, and polygon corners with their edges, for anything about shapes | Not documented separately | [Terrain](../../specific/terrain/README.md) | Developer | [Polygonal Map Generation](https://theory.stanford.edu/~amitp/game-programming/polygon-map-generation/) |
| 4 | Island shape: corners are marked land or water by Perlin noise, by sine waves around the centre ("radial"), by a square or by a blob logo. Polygons follow their corners, and the map border is water. A flood fill from the border separates the ocean from lakes | Most of the matched maps used the Perlin shape, one the blob and one the radial shape. The square wasn't used | [Noise](../../general/noise.md) | Developer | [Polygonal Map Generation](https://theory.stanford.edu/~amitp/game-programming/polygon-map-generation/), [Rotmg Map Seeds write-up](https://www.redblobgames.com/x/2544-rotmg-map-seeds/) |
| 5 | Elevation is the distance from the coast, set on the corners. Lakes are skipped, so they stay flat. Then elevations are reshaped so that low land is much more common than high land. Every downhill path ends at the ocean | Used: elevation stands for difficulty, and the mountains had to be in the centre. The game's elevation differs a little: it has shallow water where mapgen2 has land and removes unconnected islands, and Amit believes it flattens ground for buildings and quest sites | [Terrain](../../specific/terrain/README.md) | Developer | [Polygonal Map Generation](https://theory.stanford.edu/~amitp/game-programming/polygon-map-generation/), [FAQ](https://simblob.blogspot.com/2012/02/polygon-map-generation-faq.html), [Rotmg Map Seeds write-up](https://www.redblobgames.com/x/2544-rotmg-map-seeds/) |
| 6 | Rivers start at random corners in the mountains and follow the steepest way down to the ocean along polygon edges. Where rivers merge, their flow adds up, and the drawn width grows with the square root of the flow | The game used mapgen2's rivers, but not the flow data | [Terrain](../../specific/terrain/README.md) | Developer | [Rotmg Map Seeds write-up](https://www.redblobgames.com/x/2544-rotmg-map-seeds/), [Simple map generation, comments](https://simblob.blogspot.com/2010/01/simple-map-generation.html) |
| 7 | Moisture falls with the distance from fresh water, that is rivers and lakes. Then it is reshaped so that dry and wet areas are equally common | Used, also to place vegetation and monsters | [Noise](../../general/noise.md) | Developer | [Polygonal Map Generation](https://theory.stanford.edu/~amitp/game-programming/polygon-map-generation/) |
| 8 | Biomes come from a table adapted from the Whittaker diagram: four elevation zones, standing in for temperature, against six moisture zones. Water polygons become ocean, lake, ice or marsh, and land next to the ocean becomes beach | The game had its own biome code, derived from this table | [Terrain](../../specific/terrain/README.md) | Developer | [Polygonal Map Generation](https://theory.stanford.edu/~amitp/game-programming/polygon-map-generation/), [Rotmg Map Seeds write-up](https://www.redblobgames.com/x/2544-rotmg-map-seeds/) |
| 9 | Noisy edges hide the polygons: each border is replaced by a line subdivided at random inside a quadrilateral, so that lines never cross. The demo adds a noise texture, blended colours and lighting | The sources don't say whether the exported game maps used noisy edges | [Noise](../../general/noise.md) | Developer | [Polygonal Map Generation](https://theory.stanford.edu/~amitp/game-programming/polygon-map-generation/) |
| 10 | Extra modules: roads along elevation contour lines, meant to run at right angles to the rivers, and lava on high, dry edges | Amit built the roads for the game, because players followed rivers up to the mountains, where they died. The sources don't say whether roads or lava shipped | [Dungeons](../../specific/dungeons/README.md) | Developer | [Polygonal Map Generation](https://theory.stanford.edu/~amitp/game-programming/polygon-map-generation/) |
| 11 | Export: the polygons are drawn into a bitmap, and its elevation and moisture are written out as arrays | The game asked for a 2048 × 2048 tile map with elevation and moisture arrays, and generated its own biomes, monster zones and vegetation from them | [Terrain](../../specific/terrain/README.md) | Developer | [FAQ](https://simblob.blogspot.com/2012/02/polygon-map-generation-faq.html) |

In short, the game kept the parts that encode gameplay, the island, the elevation that rises to the centre, the rivers and the moisture, and replaced the rest with its own biomes, vegetation and monsters. Amit says the game "doesn't use most of the features of this map generator" ([Polygonal Map Generation for Games](https://theory.stanford.edu/~amitp/game-programming/polygon-map-generation/)).

The first demo is about steps 5, 6 and 10: one height that shapes the land and also says how dangerous it is, rivers that lead newcomers up to the peak, and roads that keep their height. The island, the animals and all counts are the demo's own. In its model the river is a trap mostly for those who land at its mouth, and the demo says how little is left of that on random beaches.

<div class="demo" data-demo="the-river-leads-to-the-bear" data-step="6" data-steps="1-10" markdown>

[Interactive demo: the river leads to the bear, steps 1 to 10](../../demos/the-river-leads-to-the-bear.html#step=6&steps=1-10)

</div>

The second demo shows the beginning of the same article, steps 2, 3 and 4: points, the graph of polygons and a small island.

<div class="demo" data-demo="sampling-and-voronoi" data-step="8" data-steps="6-8" markdown>

[Interactive demo: relaxed points, the dual graph and a small island in the style of mapgen2, steps 6 to 8](../../demos/sampling-and-voronoi.html#step=8&steps=6-8)

</div>

## Family

What came before and after, as far as sources say, with what each one changed in how it makes its content. The table is data from [lineage.csv](../lineage.csv), shown with the other families on [Families of games](../families.md):

<!-- lineage:mapgen -->

| Game | Year | Descends from | What it changed in generation | Evidence | Source |
| --- | --- | --- | --- | --- | --- |
| mapgen1 | 2010 | — | The first of this family: height and moisture from Perlin noise, for the first version of Realm of the Mad God; the team picked one map by eye | Developer | [Simple map generation](https://simblob.blogspot.com/2010/01/simple-map-generation.html), [Making maps with noise functions](https://www.redblobgames.com/maps/terrain-from-noise/) |
| mapgen2 (Realm of the Mad God) | 2010 | mapgen1 (successor) | Voronoi polygons in place of a grid, noise only for the coast, height from the distance to the coast, then rivers, moisture and biomes. The game used its maps from 2010 to 2024 | Developer | [Polygonal Map Generation for Games](https://theory.stanford.edu/~amitp/game-programming/polygon-map-generation/), [RotMG map seeds](https://www.redblobgames.com/blog/2025-11-07-rotmg-seeds/) |
| mapgen3 | 2014 | mapgen2 (Realm of the Mad God) (successor) | Abandoned: the language, the data structures and the methods were all changed at the same time | Developer | [Mapgen3](https://www.redblobgames.com/maps/mapgen3/) |
| [Azgaar's Fantasy Map Generator](../azgaars-fantasy-map-generator/README.md) | 2017 | mapgen2 (Realm of the Mad God) (influence) | Voronoi cells after Patel's tutorial, which describes mapgen2, but heights from hills that spread over the cells instead of from the distance to the coast. Cultures, states, towns, routes, religions and names came on top later | Developer | [Azgaar, Voronoi Graph (2017)](https://azgaar.wordpress.com/2017/03/30/voronoi-graph/), [README](https://github.com/Azgaar/Fantasy-Map-Generator/blob/3cd1a6b599a6b56d35299fe92d0fa68199b5f754/README.md) |
| mapgen2 (HTML5) | 2017 | mapgen2 (Realm of the Mad God) (rewrite) | Much faster, with some features dropped and others added, such as temperature by latitude | Developer | [Polygonal Map Generation, HTML5 version](https://simblob.blogspot.com/2017/09/mapgen2-html5.html) |
| [mapgen4](../mapgen4/README.md) | 2018 | mapgen2 (Realm of the Mad God) (successor) | Height from noise and from what the user paints, and wind, evaporation and rain that decide biomes and rivers, so that a river can cross a desert | Developer | [Mapgen4](https://www.redblobgames.com/maps/mapgen4/), [Mapgen4: rainfall](https://simblob.blogspot.com/2018/09/mapgen4-rainfall.html) |

<!-- /lineage:mapgen -->

## Versions

| Version | What changed in generation | Source |
| --- | --- | --- |
| mapgen1 (December 2009 to January 2010) | Perlin noise for elevation and moisture, both reshaped to a target distribution, plus a west-to-east wind that carries moisture. Written for the game's first version, made in 30 days for a TIGSource competition. The team picked one map by eye, seed 72689, and placed spawn points by hand. Used for the first six months of alpha testing | [Simple map generation](https://simblob.blogspot.com/2010/01/simple-map-generation.html), [Making maps with noise functions](https://www.redblobgames.com/maps/terrain-from-noise/) |
| mapgen2 in Flash (summer 2010) | Voronoi polygons, noise only for the coastline, elevation from the distance to the coast, rivers, moisture from the distance to fresh water, Whittaker-style biomes, noisy edges, roads and lava. Its maps were used in the game from 2010 to 2024 | [Polygonal Map Generation for Games](https://theory.stanford.edu/~amitp/game-programming/polygon-map-generation/), [RotMG map seeds](https://www.redblobgames.com/blog/2025-11-07-rotmg-seeds/) |
| mapgen2 in HTML5 (September 2017) | Rewritten in JavaScript: much faster, with some features dropped and some added, such as temperature that depends on latitude. Not used in the game | [Polygonal Map Generation, HTML5 version](https://simblob.blogspot.com/2017/09/mapgen2-html5.html), [Polygonal Map Generation for Games](https://theory.stanford.edu/~amitp/game-programming/polygon-map-generation/) |
| mapgen3 | A failure: Amit changed the language, the data structures and the algorithms at the same time | [De-optimizing mapgen4](https://www.redblobgames.com/blog/2025-04-22-de-optimizing-mapgen4/) |
| mapgen4 (2018, updated 2023 and 2025) | Elevation from noise and from what the user paints. Wind, evaporation and rainfall decide biomes and river flow, so a river can now cross a desert. It was first meant for another game, which was cancelled, and then for maps that look hand-drawn | [Mapgen4](https://www.redblobgames.com/maps/mapgen4/), [Mapgen4: elevation](https://simblob.blogspot.com/2018/08/mapgen4-elevation.html), [Mapgen4: rainfall](https://simblob.blogspot.com/2018/09/mapgen4-rainfall.html) |
| Experiments (2025) | A hybrid that draws mapgen4's generator with mapgen2's renderer, towns and roads on mapgen2, and the search for the seeds of the shipped maps | [De-optimizing mapgen4](https://www.redblobgames.com/blog/2025-04-22-de-optimizing-mapgen4/), [RotMG map seeds](https://www.redblobgames.com/blog/2025-11-07-rotmg-seeds/) |
| The game's Realm Rework (open beta April 2024, out of beta November 2024) | DECA Games replaced the thirteen maps with "brand new realm maps for the first time in 13 years": 2048 × 2048 tiles, with Rookie, Adept and Veteran regions, so that the hardest area is no longer in the centre. There is now one world map, with fixed biomes and fixed points for encounters. Neither DECA nor the wiki says how the map was made, or whether mapgen2 was involved | [DECA Games, Public Testing: Realm Rework](https://remaster.realmofthemadgod.com/?p=3688), [DECA Games, Update 4.2.1.1](https://remaster.realmofthemadgod.com/?p=4117), [RealmEye wiki, The Realm](https://www.realmeye.com/wiki/the-realm) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Start from what gameplay needs, here elevation that stands for difficulty and rises steadily from the coast, and choose algorithms that guarantee it | [`TAX-2`](../../general/taxonomy.md#TAX-2) | [Polygonal Map Generation for Games](https://theory.stanford.edu/~amitp/game-programming/polygon-map-generation/) |
| Use a structure such as a graph for what gameplay depends on, and noise only for variety that gameplay doesn't constrain | [`NOISE-14`](../../general/noise.md#NOISE-14) | [Polygonal Map Generation for Games](https://theory.stanford.edu/~amitp/game-programming/polygon-map-generation/) |
| Reshape generated values to the distribution you want, as mapgen2 does for elevation and moisture | [`TERR-5`](../../specific/terrain/README.md#TERR-5) | [Polygonal Map Generation for Games](https://theory.stanford.edu/~amitp/game-programming/polygon-map-generation/) |
| Spread points evenly before building polygons, with Lloyd relaxation or Poisson disc sampling, because plain random points clump | [`NOISE-3`](../../general/noise.md#NOISE-3) | [Polygonal Map Generation for Games](https://theory.stanford.edu/~amitp/game-programming/polygon-map-generation/) |
| Choose biomes from two fields, elevation and moisture, through a table adapted from the Whittaker diagram | [`TERR-4`](../../specific/terrain/README.md#TERR-4) | [Polygonal Map Generation for Games](https://theory.stanford.edu/~amitp/game-programming/polygon-map-generation/) |
| Start with a quick, generic generator, watch how players use the maps, and then build one for the needs you found | [`TAX-2`](../../general/taxonomy.md#TAX-2) | [Making maps with noise functions](https://www.redblobgames.com/maps/terrain-from-noise/) |
| When you can't yet judge map quality in code, generate offline and pick by eye: the team chose mapgen1's seed 72689 this way, and shipped thirteen chosen mapgen2 maps | [`TAX-5`](../../general/taxonomy.md#TAX-5) and [`TAX-3`](../../general/taxonomy.md#TAX-3) | [Simple map generation](https://simblob.blogspot.com/2010/01/simple-map-generation.html), [RotMG map seeds](https://www.redblobgames.com/blog/2025-11-07-rotmg-seeds/) |
| Record the seed and the generator version of every generated map you ship: RotMG's developers didn't, and the seeds had to be searched for fifteen years later | [`SEED-8`](../../general/randomness.md#SEED-8) | [RotMG map seeds](https://www.redblobgames.com/blog/2025-11-07-rotmg-seeds/) |
| Export intermediate fields, such as elevation and moisture, so that the game can add its own layers | [`TERR-12`](../../specific/terrain/README.md#TERR-12) | [Polygon map generation FAQ](https://simblob.blogspot.com/2012/02/polygon-map-generation-faq.html) |
| Don't copy a recipe made for one game: Amit says mapgen2's order of steps was chosen for RotMG, and other games may need other orders | [`TAX-2`](../../general/taxonomy.md#TAX-2) | [Mapgen4: goals](https://simblob.blogspot.com/2018/08/mapgen4-goals.html), [Mapgen2](https://www.redblobgames.com/maps/mapgen2/) |

## Open-source implementations

- `6` [redblobgames/mapgen2](https://github.com/redblobgames/mapgen2) (Developer): the JavaScript version of mapgen2 from 2017, with user interface and rendering, under the Apache 2.0 licence.
- `6` [redblobgames/mapgen4](https://github.com/redblobgames/mapgen4) (Developer): mapgen4 in JavaScript and TypeScript, fast enough to regenerate while you paint, under the Apache 2.0 licence.
- `5` [amitp/mapgen2](https://github.com/amitp/mapgen2) (Developer): the original ActionScript 3 source from 2010, with the road, lava, watershed and noisy-edge modules, under the MIT licence.
- `4` [amitp/mapgen](https://github.com/amitp/mapgen) (Developer): mapgen1, the Perlin-noise generator used for the game's alpha testing, under the MIT licence.

## Tutorials and further reading

- `8` [Making maps with noise functions](https://www.redblobgames.com/maps/terrain-from-noise/) (Red Blob Games): the noise-based method of mapgen1, as an interactive tutorial with code.
- `7` [Voronoi maps tutorial](https://www.redblobgames.com/x/2022-voronoi-maps-tutorial/) (Red Blob Games, 2020): build a simplified mapgen2 step by step in JavaScript, from seed points to rivers.
- `7` [Mapgen4: elevation](https://simblob.blogspot.com/2018/08/mapgen4-elevation.html) (Amit Patel, 2018; Developer): why mapgen2 set elevation from the coastline for RotMG, and why mapgen4 went back to noise.
- `6` [Simple map generation](https://simblob.blogspot.com/2010/01/simple-map-generation.html) (Amit Patel, 2010; Developer): mapgen1 and what the game did with its map, with later comments by Amit on mapgen2.
- `6` [Rotmg Map Seeds write-up](https://www.redblobgames.com/x/2544-rotmg-map-seeds/) (Red Blob Games, 2025; Developer): how the shipped maps were matched to seeds, and where the game's maps differ from mapgen2's output.
- `6` [Polygonal Map Generation, HTML5 version](https://simblob.blogspot.com/2017/09/mapgen2-html5.html) (Amit Patel, 2017; Developer): the 2017 experiments that led to the JavaScript version.
- `6` [Mapgen4: goals](https://simblob.blogspot.com/2018/08/mapgen4-goals.html) (Amit Patel, 2018; Developer): what mapgen4 changed and why mapgen2's recipe was specific to one game.
- `6` [Mapgen4: rainfall](https://simblob.blogspot.com/2018/09/mapgen4-rainfall.html) (Amit Patel, 2018; Developer): wind, evaporation and rain on a polygon mesh.
- `6` [De-optimizing mapgen4](https://www.redblobgames.com/blog/2025-04-22-de-optimizing-mapgen4/) (Red Blob Games, 2025; Developer): mapgen1, mapgen2 and mapgen4 compared, and what happened to mapgen3.
