# Mapgen4: paint a mountain, and the rivers move

Mapgen4 is not a game. It is a free map generator that runs in the browser, made by Amit Patel, who writes explanations for game makers as Red Blob Games. A seed gives a first island. Then a person paints mountains, valleys and water on it with a brush, and wind, rain, rivers and the colours of the land follow while they paint ([Mapgen4](https://www.redblobgames.com/maps/mapgen4/)). Patel built it from July to November 2018 and kept a public diary of the work ([Goals, August 2018](https://simblob.blogspot.com/2018/08/mapgen4-goals.html), [Mapgen4, November 2018](https://simblob.blogspot.com/2018/11/mapgen4.html)). The code is open.

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

Whoever lets people paint in a generated world meets the same questions. What may a stroke change, and what must stay? How does all of it answer in time? Five points make this tool worth a look:

- **Each stroke starts the whole simulation again.** Only what a stroke can't change is worked out beforehand, such as the points of the map and its noise ([De-optimizing mapgen4](https://www.redblobgames.com/blog/2025-04-22-de-optimizing-mapgen4/), [worker.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/worker.ts)).
- **People paint what they see.** An earlier version stored hidden wishes, such as mountains in this area, and worked the land out from them. It was dropped after a test with users ([Elevation painting, revisited](https://simblob.blogspot.com/2018/09/mapgen4-elevation-painting-revisited.html)).
- **Rivers grow from the sea up to their springs.** So the water of every piece of land finds a way to the sea or into a deep lake, however many hollows the painting has ([River representation](https://simblob.blogspot.com/2018/10/mapgen4-river-representation.html)).
- **The same result every time isn't enough.** A quick shortcut made rivers flicker where nobody was painting. In our model one mountain moves 40% of the drawn rivers elsewhere with the shortcut, and 4% without it ([below](#how-far-does-one-stroke-reach), this page's own model, after [the commit of 3 September 2018](https://github.com/redblobgames/mapgen4/commit/4906bbf2e112ac0f79bcc186bf4f39820e43f9a8)).
- **Speed cost freedom.** Seven years later Patel had to slow the program down again before they could try new ideas in it ([De-optimizing mapgen4](https://www.redblobgames.com/blog/2025-04-22-de-optimizing-mapgen4/)).

**Terms.** The map is a *mesh*: a net of points joined to triangles. The area around each point is a *region*. So there are two kinds of places, regions and triangles, and each triangle lies between three regions. A *course* is the direction in which the water leaves a triangle. A *hollow* is a place from which every way leads up. A *worker* is a second thread of a web page that calculates while the page goes on reacting.

**A note on evidence.** Patel's posts of 2018, 2023 and 2025 tell the reasons and what went wrong (Developer). What the program does today is read from its public code in the state of 8 December 2026 (commit 860a3ae), and the messages that Patel wrote to single changes are quoted as such (Developer, code or commit). What the code does is this page's reading. We also tried the tool on its own page on 27 December 2026 and compared pictures of the screen (Observed). *This page's own* marks our counts and [our model](#how-our-numbers-were-made).

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Amit Patel (Red Blob Games). Begun in July 2018 from experiments of 2017, beta on 13 November, finished on 28 November 2018. Changed in 2021, 2023 and 2025 (Developer) | [Mapgen4, November 2018](https://simblob.blogspot.com/2018/11/mapgen4.html), [Beta](https://simblob.blogspot.com/2018/11/mapgen4-beta.html), [Mapgen4](https://www.redblobgames.com/maps/mapgen4/) |
| Generates | One [land](../../specific/terrain/README.md) with sea, mountains, rain, rivers and climate colours. No towns, names or roads (Developer) | [Mapgen4](https://www.redblobgames.com/maps/mapgen4/), [Goals](https://simblob.blogspot.com/2018/08/mapgen4-goals.html) |
| When | While a person paints or moves a slider (Developer) | [Mapgen4](https://www.redblobgames.com/maps/mapgen4/) |
| Seed | A number from 1 up. It sets the noise: the first shape, the hills, the coasts and the sea floor. The points of the mesh and the places of the peaks are the same for all seeds (Developer, code) | [mapgen4.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/mapgen4.ts), [map.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/map.ts), [generate-points.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/generate-points.ts) |
| Approach | Noise and a brush for the shape, a one-pass [simulation](../../general/simulation.md) for rain, and a search from the sea for the rivers (Developer) | [Elevation](https://simblob.blogspot.com/2018/08/mapgen4-elevation.html), [Rainfall](https://simblob.blogspot.com/2018/09/mapgen4-rainfall.html), [River representation](https://simblob.blogspot.com/2018/10/mapgen4-river-representation.html) |
| Size | 25,434 regions and 50,864 triangles, with a few helpers around the edge (Observed: the page writes both numbers into the browser's log) | [Mapgen4](https://www.redblobgames.com/maps/mapgen4/) |
| Licence | Code: Apache 2.0. Maps: "Everything you create with it is yours to do with as you please" (Developer) | [Repository](https://github.com/redblobgames/mapgen4), [Mapgen4](https://www.redblobgames.com/maps/mapgen4/) |

## Adopted references

- `7` [Mapgen4 Procedural Map Generator](https://www.redblobgames.com/maps/mapgen4/) (Red Blob Games, 2018, updated since; Developer): the tool itself, its two goals, and a list of all posts about it. **Start here.**
- `7` [Mapgen4: elevation](https://simblob.blogspot.com/2018/08/mapgen4-elevation.html) (Amit Patel, 26 August 2018; Developer): three generators and their orders of steps, and why the mountains should follow the wished look.
- `7` [Mapgen4: bug fixes](https://simblob.blogspot.com/2018/09/mapgen4-bug-fixes.html) (Amit Patel, 26 September 2018; Developer): rivers that didn't reach the sea, places where no mountain would grow, and what the cure cost in looks.
- `7` [Priority-Flood](https://arxiv.org/abs/1511.04463) (Richard Barnes, Clarence Lehman and David Mulla, 2014; research): the family of methods that let water find its way inwards from the edge of a map. By this page's reading its algorithm 4 works like mapgen4's search for rivers.
- `6` [Mapgen4: elevation painting](https://simblob.blogspot.com/2018/09/mapgen4-elevation-painting.html) (Amit Patel, 3 September 2018; Developer): the first brush, the flicker, and a try with WebAssembly.
- `6` [Mapgen4: elevation painting revisited](https://simblob.blogspot.com/2018/09/mapgen4-elevation-painting-revisited.html) (Amit Patel, 11 September 2018; Developer): why hidden wishes were given up, and three meanings of "previous elevation".
- `6` [Mapgen4: rainfall](https://simblob.blogspot.com/2018/09/mapgen4-rainfall.html) (Amit Patel, 15 September 2018; Developer): four ways to place climates, and the one that was chosen.
- `6` [Mapgen4: river representation](https://simblob.blogspot.com/2018/10/mapgen4-river-representation.html) (Amit Patel, 8 October 2018; Developer): rivers as trees in two plain lists of numbers.
- `6` [Mapgen4: river appearance](https://simblob.blogspot.com/2018/09/mapgen4-river-appearance.html) (Amit Patel, 7 September 2018; Developer): how a river gets onto triangles.
- `6` [Mapgen4: oblique projection](https://simblob.blogspot.com/2018/09/mapgen4-oblique-projection.html) and [outlines](https://simblob.blogspot.com/2018/10/mapgen4-outlines.html) (Amit Patel, September and October 2018; Developer): the look of a drawn map.
- `6` [Mapgen4: goals](https://simblob.blogspot.com/2018/08/mapgen4-goals.html) (Amit Patel, 16 August 2018; Developer): the plan, with a yes or no for each experiment of 2017.
- `6` [De-optimizing mapgen4](https://www.redblobgames.com/blog/2025-04-22-de-optimizing-mapgen4/) (Red Blob Games, 22 April 2025; Developer): what the speed had cost.

## What Patel wanted, and what fell away

Mapgen4 has two goals: a "hand-drawn inspired look", and being "able to paint your own features on the map" ([Mapgen4](https://www.redblobgames.com/maps/mapgen4/)). The project had begun with another one: maps for a game with needs of its own. That game was cancelled. "Now my goal is to make good looking maps", Patel wrote in August 2018. Painting still stood on the list with a "MAYBE" ([Goals](https://simblob.blogspot.com/2018/08/mapgen4-goals.html)). Ten days later they missed the old kind of goal: "Without a specific game in mind, I find it hard to evaluate the map generator" ([Elevation](https://simblob.blogspot.com/2018/08/mapgen4-elevation.html)).

The older generators had been made for a game. [Realm of the Mad God](../realm-of-the-mad-god/README.md) needed islands on which one climbs steadily from the beach to the peak, and mapgen2 built them so. What mapgen4 gave up or turned round:

| | mapgen2, for Realm of the Mad God | mapgen4 | Source |
| --- | --- | --- | --- |
| Order of the steps | Noise makes coasts, coasts make heights, heights make rivers | Noise and brush make heights, and these make coasts and rivers | [Elevation](https://simblob.blogspot.com/2018/08/mapgen4-elevation.html) |
| Hollows | The heights are built so that there are none | There are some, and the rivers must cope with them | [Goals](https://simblob.blogspot.com/2018/08/mapgen4-goals.html) |
| Climate | Follows the distance to rivers, so no river can cross a desert | Follows rain, so rain in one place can feed a river through a dry one | [Rainfall](https://simblob.blogspot.com/2018/09/mapgen4-rainfall.html) |
| Direction of the search for rivers | Down from the mountains | Up from the sea | [De-optimizing mapgen4](https://www.redblobgames.com/blog/2025-04-22-de-optimizing-mapgen4/) |
| Editing | Not possible | Possible, with a brush | [De-optimizing mapgen4](https://www.redblobgames.com/blog/2025-04-22-de-optimizing-mapgen4/) |

The plan of August 2018 also crossed out towns, nations, natural resources, trade routes, named areas and ragged borders, to keep the project small. Wind and rain stood there with a "NO" as well, and were built a month later ([Goals](https://simblob.blogspot.com/2018/08/mapgen4-goals.html), [Rainfall](https://simblob.blogspot.com/2018/09/mapgen4-rainfall.html)).

## How it works

The steps follow the program of December 2026, in the order in which one stroke runs through it. The map is 1,000 units wide and high. Heights go from −1, the deepest sea, over 0, the coast, to 1.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Scatter the points, once for everybody.** First come the points for mountain peaks, at least 35 units apart. All others fill the gaps, at least 5.5 units apart. Two rows of points close the edge. The list is made in advance and loaded as a file | Poisson-disc sampling ([`SAMP-2`](../../general/sampling.md#SAMP-2)) | Developer (code, post) | [generate-points.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/generate-points.ts), [config.js](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/config.js), [Bug fixes](https://simblob.blogspot.com/2018/09/mapgen4-bug-fixes.html) |
| 2 | **Join them to a net.** The points become triangles. The centres of the triangles around a point are the corners of its region. (True Voronoi cells have other corners, which can lie outside their triangle.) Lists of plain numbers say which side lies next to which | Delaunay triangles and a dual mesh | Developer (code, posts) | [mesh.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/mesh.ts), [dual-mesh](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/dual-mesh/index.ts), [Alternatives to Voronoi diagrams](https://www.redblobgames.com/x/1721-voronoi-alternative/) |
| 3 | **Draw a first land from the seed**, on a coarse grid of 128 × 128 cells. Noise gives land and sea, and a setting pulls the rim down to an island. Where a second noise is close to zero, the land rises to ranges | [Noise](../../general/noise.md) and island shaping ([`TERR-6`](../../specific/terrain/README.md#TERR-6)) | Developer (code) | [painting.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/painting.ts) |
| 4 | **Paint into the same grid.** There are four tools, and each pulls the cells towards one height: ocean −0.25, water −0.05, valley 0.05, mountain 1. The four brushes reach from 2.5 to 16 cells and are soft at the rim. The longer one stays, the stronger the effect. A stroke is always mixed with the heights that were there when it began | Soft brush | Developer (code) | [painting.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/painting.ts) |
| 5 | **Send the grid to the worker.** If the worker is still busy, the page only notes that there is more to do. The next run then takes the newest state, and those in between are skipped | A second thread ([`SIM-3`](../../general/simulation.md#SIM-3)) | Developer (code, post) | [mapgen4.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/mapgen4.ts), [Threads](https://simblob.blogspot.com/2018/09/mapgen4-threads.html) |
| 6 | **Give each triangle a height.** The painted value is read between the four nearest cells, and fine noise frays the coasts. The square of this value then mixes two kinds of land. Low values give hills from noise, no higher than about 0.04 to start with. High ones give mountains: cones around the peaks of step 1, which lose about a tenth of the full height with each triangle. A region gets the mean of its triangles, and counts as water if one of them is | Distance fields for peaks | Developer (code, posts) | [map.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/map.ts), [Elevation](https://simblob.blogspot.com/2018/08/mapgen4-elevation.html) |
| 7 | **Let the wind blow once over the map.** The regions are visited in the order of the wind. Each takes the mean moisture of its neighbours on the windward side. Water adds some. High land can hold less, and part of what is too much falls as rain. A share of the moisture rains down everywhere, without being used up | Wind and rain shadow ([`SIM-7`](../../general/simulation.md#SIM-7)) | Developer (post, code) | [Rainfall](https://simblob.blogspot.com/2018/09/mapgen4-rainfall.html), [map.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/map.ts) |
| 8 | **Find the courses from the sea upwards.** All triangles deeper than −0.1 go into a queue. The lowest one in the queue is always next. Each neighbour that nobody has reached yet will drain into it, and joins the queue with its own height. In the end every triangle has a course, down to the sea or to a deep lake | Search with a priority queue | Developer (post, code) | [River representation](https://simblob.blogspot.com/2018/10/mapgen4-river-representation.html), [map.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/map.ts) |
| 9 | **Add up the water, from the springs down.** The list of step 8 is read backwards. Every triangle of land adds the square of its rain, times a setting, and hands everything on. Where the water would have to run uphill, the next triangle is cut down to the height of the last one | Rivers as trees; cutting instead of filling | Developer (post, code) | [River representation](https://simblob.blogspot.com/2018/10/mapgen4-river-representation.html), [map.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/map.ts) |
| 10 | **Fold the surface.** Between two regions and the two triangles beside their border lies a piece with four corners. It is folded along one of its diagonals: as a ridge, or as a valley if water runs across or a coast lies there. Even a trickle too small to be drawn makes a valley | Ridge or valley for each side | Developer (post, code) | [Procedural elevation, 2017](https://www.redblobgames.com/x/1725-procedural-elevation/), [geometry.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/geometry.ts) |
| 11 | **Lay the rivers onto the triangles.** Two rivers can meet in a triangle, but none ever splits. So a triangle holds a spring, a bend or a fork, and a fork is drawn as two bends on top of each other. Below a limit nothing is drawn. Above it the width grows with the square root of the water beyond the limit | Curves inside triangles | Developer (posts, code) | [River appearance](https://simblob.blogspot.com/2018/09/mapgen4-river-appearance.html), [geometry.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/geometry.ts) |
| 12 | **Draw it like an old map.** Rivers and coasts are seen from above, and mountains from the side. Dark lines stand where the height jumps from one point of the picture to the next. The colours come from a table with height on one side and rain on the other | [Oblique projection, outlines, colour table](#how-it-is-drawn) | Developer (posts, code) | [Oblique projection](https://simblob.blogspot.com/2018/09/mapgen4-oblique-projection.html), [Outlines](https://simblob.blogspot.com/2018/10/mapgen4-outlines.html), [render.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/render.ts), [colormap.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/colormap.ts) |

The next demo builds the steps from rain to rivers on a coarser mesh ([Rainfall](https://simblob.blogspot.com/2018/09/mapgen4-rainfall.html)):

<div class="demo" data-demo="rainfall-and-rivers" data-step="6" data-steps="2-8" markdown>

[Interactive demo: rain and rivers from one wind, steps 2 to 8](../../demos/rainfall-and-rivers.html#step=6&steps=2-8)

</div>

Some of these steps need a closer look.

**Mountains wait in the ground.** A brush doesn't make a peak. The peaks have had their places since step 1, and painting wakes those that are there. When they were drawn at random on the net, some spots stayed flat however long one painted ([Bug fixes](https://simblob.blogspot.com/2018/09/mapgen4-bug-fixes.html)). Even spacing cured that and brought a new fault. All parts of the net became so alike that rivers and mountains looked "nowhere near as random" as before. A reader wrote that the old mountains looked better, and Patel agreed ([Bug fixes, with comments](https://simblob.blogspot.com/2018/09/mapgen4-bug-fixes.html)).

**Hills are there for the rivers.** The low noise on flat land is hardly meant to be seen. A note in the code says that its main purpose is to make rivers wind ([map.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/map.ts)).

**The square of the rain is a guess that worked.** "From tweaking, I found that the square of rainfall seemed to be a good starting point, even though it doesn't make sense", says the message to the change of 15 September 2018 ([commit](https://github.com/redblobgames/mapgen4/commit/c66186b457461bbb9d0668b3519b94a95c854394)).

**Two kinds of water aren't the same to a river.** The search begins only in water deeper than −0.1. Rivers run through shallower water, because small lakes at frayed coasts used to swallow them ([commit of 22 November 2018](https://github.com/redblobgames/mapgen4/commit/f2228469b1baa530e714f326178a802fa2961404)). So the tool with which one paints a pond matters. We painted small ponds onto rivers at 12 random places, first with "Water", then with "Ocean". One place lay so near to the sea that the pond ran into it. At the 11 others "Ocean" always ended the river. With "Water" a river left the pond again at 7 places, and at 4 it ended there ([Mapgen4](https://www.redblobgames.com/maps/mapgen4/), Observed on 27 December 2026). By our reading of the code the reason is the bottom of the pond, which noise makes uneven: a single triangle below −0.1 is enough to turn it into a goal for rivers ([map.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/map.ts)).

**The search has relatives among geographers.** Barnes and others describe a method for height maps that "climbs into depressions through their lowest outlet and takes the path of steepest descent" to the bottom. Then the water of the hollow leaves by that way. They call it carving, because it "drills through their walls" ([Barnes, Lehman and Mulla, 2014](https://arxiv.org/abs/1511.04463)). That mapgen4 does the same is this page's reading. Patel calls the search Dijkstra's algorithm in the posts, and noted in a commit that it "wasn't actually using" it ([Elevation painting](https://simblob.blogspot.com/2018/09/mapgen4-elevation-painting.html), [commit of 4 October 2018](https://github.com/redblobgames/mapgen4/commit/fb1d7848b7944a3cd32f701bca85274d78e83d44)).

### How it is drawn

Drawn maps of invented worlds show rivers from above and mountains from the side, and Patel wanted both in one picture. The usual ways to turn a 3D model skew one or the other. A *shear* does it: every point stays where a view from above puts it, and is then pushed up the page by its height. This is one matrix, without pasted pictures of mountains ([Oblique projection](https://simblob.blogspot.com/2018/09/mapgen4-oblique-projection.html)).

For the lines, the land is first drawn with its height in place of a colour. A second pass looks for jumps between neighbouring points of this picture and darkens them ([Outlines](https://simblob.blogspot.com/2018/10/mapgen4-outlines.html)). The light doesn't follow nature either, but a way of shading from cartography ([Goals](https://simblob.blogspot.com/2018/08/mapgen4-goals.html), [Outlines](https://simblob.blogspot.com/2018/10/mapgen4-outlines.html)).

One part of the look was a fault. In 2025 Patel found that the heights had been packed wrongly into two colour channels. The error had given the mountainsides a grain. "I like the old look better. But don't want to keep the bug", they wrote. A slider named mountain_folds now roughens the slopes on purpose ([Mapgen4's use of WebGL2](https://www.redblobgames.com/blog/2025-10-13-mapgen4-webgl2/)).

## Fast enough for a brush

"I wanted every edit to re-run the entire simulation from scratch", Patel wrote in 2025 ([De-optimizing mapgen4](https://www.redblobgames.com/blog/2025-04-22-de-optimizing-mapgen4/)). What is really counted again, by the code:

| When | What is worked out | Source |
| --- | --- | --- |
| Once, before anybody opens the page | The points of the mesh and the places of the peaks (Developer, code) | [generate-points-file.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/generate-points-file.ts) |
| When the page opens | Triangles, neighbours, lengths of the sides (Developer, code) | [mesh.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/mesh.ts) |
| When the seed changes | Six layers of noise for every triangle, and the first land. The distance to the peaks too, also if the setting for jagged mountains changes (Developer, code) | [map.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/map.ts), [painting.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/painting.ts) |
| When the wind turns | The order in which the regions are visited (Developer, code) | [map.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/map.ts) |
| With every movement of the brush and every slider that isn't for the view | All heights, rain, courses, water, folds and river shapes, for the whole map (Developer, code) | [worker.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/worker.ts) |

How it became quick, as the diary tells it:

| Date | What changed | Time for one map | Source |
| --- | --- | --- | --- |
| 16 August 2018 | Code of the year before | 5,500 ms, with 100 ms as the goal (Developer) | [Goals](https://simblob.blogspot.com/2018/08/mapgen4-goals.html) |
| 26 August | Much time spent on "optimizing and restructuring the code" | 600 ms (Developer) | [Elevation](https://simblob.blogspot.com/2018/08/mapgen4-elevation.html) |
| 3 September | More of the same, and the first brush | About 400 ms once, then 120 ms while painting (Developer) | [Elevation painting](https://simblob.blogspot.com/2018/09/mapgen4-elevation-painting.html) |
| 3 September | One function rewritten in C and compiled to WebAssembly. The code already kept its numbers in plain arrays, and Patel suspected that there was little left to win | That function ran 10 to 20% slower (Developer) | [Elevation painting](https://simblob.blogspot.com/2018/09/mapgen4-elevation-painting.html) |
| 5 September | Everything moved into a worker | "It feels more responsive but the timing data suggests it's actually slower" (Developer, commit) | [commit of 5 September 2018](https://github.com/redblobgames/mapgen4/commit/65c1de28f3e3ae53b620f20682cacb213f48e95d) |
| 12 September | Hidden wishes and their distance fields dropped | They had taken roughly 20 to 30% of the work (Developer, commit) | [commit of 12 September 2018](https://github.com/redblobgames/mapgen4/commit/b477043ce2be1d3a53a4d9c5d5fbcc397bd84adb) |
| 29 April 2023 | A new library packed the points closer: 30,000 regions instead of 25,000. The spacing went from 5 to 5.5 to make up for it | Back to the old speed (Developer, commit) | [commit of 29 April 2023](https://github.com/redblobgames/mapgen4/commit/cb56747657cc6a297673ca89204e88ad3b241fab) |

The plan of 2018 spoke of several workers. The code has one ([Threads](https://simblob.blogspot.com/2018/09/mapgen4-threads.html), [worker.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/worker.ts)).

**What wasn't needed after all.** The table of ready-made river pieces, sorted by the width at both ends, could have been a single row, and the curves could have been drawn by the graphics card, says the post of 2025 ([River shader](https://www.redblobgames.com/blog/2025-09-30-mapgen4-river-shader/)). A move to a newer version of WebGL brought only "minor" gains ([WebGL2](https://www.redblobgames.com/blog/2025-10-13-mapgen4-webgl2/)). Leaving a drawing library behind did more: the program that a visitor loads shrank from 169,215 to 88,048 bytes ([Renderer](https://www.redblobgames.com/blog/2025-09-29-mapgen4-renderer/)).

**What the speed cost.** "Mapgen4 is stuck", Patel had written on Twitter: fast code is hard to turn into another design, "I often can't even see the other designs anymore". In 2025 they joined the old, slow drawing code of mapgen2 to the generator of mapgen4, and then built an experiment with traders on it ([De-optimizing mapgen4](https://www.redblobgames.com/blog/2025-04-22-de-optimizing-mapgen4/), [Trade routes](https://www.redblobgames.com/blog/2025-05-08-mapgen4-trade-routes/)).

## What was tried and dropped

| What | Why it went | Source |
| --- | --- | --- |
| Rivers first, and land built to fit them (2017) | In tests, heights didn't meet at the ridges, or not where rivers join. "I failed", says the write-up. In 2018 Patel adds that they couldn't make it fast enough (Developer) | [Procedural elevation](https://www.redblobgames.com/x/1725-procedural-elevation/), [Elevation](https://simblob.blogspot.com/2018/08/mapgen4-elevation.html) |
| Mountains from noise | They don't look like the single peaks of drawn maps. "I should generate elevation to match the look I want" (Developer) | [Elevation](https://simblob.blogspot.com/2018/08/mapgen4-elevation.html) |
| Painting wishes: areas marked as mountain, valley or sea, with a smooth passage worked out between them | On the map one sees only the result. Who wanted a mountain gone painted valley on it, but the spot was often marked as valley already, "so nothing happens!" (Developer) | [Elevation painting revisited](https://simblob.blogspot.com/2018/09/mapgen4-elevation-painting-revisited.html) |
| A quick queue for the rivers | It took 5 ms and the exact one 20 ms, but rivers flickered in places that nobody touched (Developer) | [Elevation painting](https://simblob.blogspot.com/2018/09/mapgen4-elevation-painting.html) |
| Wind as a flowing gas | More than fits into the week that was set aside for it (Developer) | [Rainfall](https://simblob.blogspot.com/2018/09/mapgen4-rainfall.html) |
| Climates from plain noise | Tried, and "wasn't interesting" (Developer) | [Rainfall](https://simblob.blogspot.com/2018/09/mapgen4-rainfall.html) |
| Beginning the search for rivers at the edge of the map, then at the coast | The first forced links between separate seas. With the second, rivers stopped short of the water (Developer) | [Bug fixes](https://simblob.blogspot.com/2018/09/mapgen4-bug-fixes.html) |
| One field in which people choose height and bumpiness together (2025) | It "is tricky to use", and the space between peaks matters too, which it doesn't control (Developer) | [Mapgen4 painting experiment](https://www.redblobgames.com/x/2542-mapgen4-painting/) |

"I should have started earlier with the user interface", Patel wrote after the third row. "It's driving many decisions in how the rest of the system works" ([Elevation painting revisited](https://simblob.blogspot.com/2018/09/mapgen4-elevation-painting-revisited.html)).

The demo tries both ways on mashed potato. A spoonbill works in the mash with a spoon, or it writes wishes on a slip from which a machine heaps the dish. With an eraser for the wishes, 28 of 100 strokes don't do what one expects, most of them because the lump was the machine's own. The dish, the eraser and the counts are the demo's own.

<div class="demo" data-demo="the-lump-that-stayed" data-step="3" data-steps="1-10" markdown>

[Interactive demo: the lump that stayed, steps 1 to 10](../../demos/the-lump-that-stayed.html#step=3&steps=1-10)

</div>

## What the seed fixes, and what the brush

A finished map consists of three things: the sliders, the seed, and 16,384 painted heights. The seed alone gives the map again only as long as nobody has painted. After the first stroke the fields for seed and island shape are locked until one presses Reset (code, and Observed). While testing, Patel had noticed that it was "too easy to lose your painted features" ([painting.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/painting.ts), [commit of 4 December 2018](https://github.com/redblobgames/mapgen4/commit/7b7f84ed7cbaa51f26e9a5975a09af27fa67e7ae)). The page offers the finished picture for download. We found nothing in the code that saves or loads the painted heights, and no step back other than Reset ([mapgen4.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/mapgen4.ts)).

Seeds don't hold for ever either. Maps made after the changes of April 2023 "won't exactly match" the older ones, says the page ([Mapgen4](https://www.redblobgames.com/maps/mapgen4/)). Patel first broke the old seeds in the course of a rebuild, then went back to the former random numbers so that at least the outlines agree ([commit of 29 April 2023](https://github.com/redblobgames/mapgen4/commit/cb56747657cc6a297673ca89204e88ad3b241fab)).

## Where the accounts differ

| | One account | Another | Source |
| --- | --- | --- | --- |
| How slow was it at first? | 5,500 ms for generating and drawing, with 100 ms as the goal (August 2018). That asks for a factor of 55 | 30 seconds, with 30 ms as the ideal: "I needed to speed it up by a factor of 1000" (April 2025) | [Goals](https://simblob.blogspot.com/2018/08/mapgen4-goals.html), [De-optimizing mapgen4](https://www.redblobgames.com/blog/2025-04-22-de-optimizing-mapgen4/) |
| Which points? | In August 2018 evenly spread points were "too slow" and "too obvious in output", and a shaken grid took their place | Since September 2018 the points are evenly spread again, but worked out beforehand | [Goals](https://simblob.blogspot.com/2018/08/mapgen4-goals.html), [Bug fixes](https://simblob.blogspot.com/2018/09/mapgen4-bug-fixes.html) |
| What is a stroke mixed with? | The heights before each dab of the brush, "tweaked", says Patel's comment of 20 September 2018 | The heights before the whole stroke, says the code since October 2018 | [Elevation painting revisited, comments](https://simblob.blogspot.com/2018/09/mapgen4-elevation-painting-revisited.html), [commit of 4 October 2018](https://github.com/redblobgames/mapgen4/commit/1719c079ced959d84107f55d57bcab577e129c67) |

## How far does one stroke reach?

The flicker is the most useful fault in this story. The quick queue always gave the same rivers for the same land. But "it isn't 'continuous'", says the message to the change that removed it: "small changes to one part of the map can change other parts of the map" ([commit of 3 September 2018](https://github.com/redblobgames/mapgen4/commit/4906bbf2e112ac0f79bcc186bf4f39820e43f9a8)). Patel had seen it coming. A note in the code of 30 August calls the step "fragile" and says that it "may behave badly when updating small parts of the map" ([map.js of August 2018](https://github.com/redblobgames/mapgen4/blob/80e3146c5b2fd00742e8fcd60009ec47c8a995e8/map.js)). Neither text gives a number. How bad was it, how still is the exact way, and does stillness have to cost four times as much? We looked at the real tool and built a small one of our own.

### On the page itself

On 27 December 2026 we painted on the map of the page itself with the medium brush, one stroke at a time, at random places on several lands. After each stroke we compared the picture with the one before and pressed Reset. We looked only at places farther from the stroke than the brush reaches ([method](#how-our-numbers-were-made)).

| Stroke | Drawn rivers beyond the brush that are gone | Most in one stroke | Land beyond the brush whose colour has changed at all | Most in one stroke | Source |
| --- | --- | --- | --- | --- | --- |
| Mountain, 60 strokes on five lands | 6.1% | 28.7% | 11.7% | 32.0% | Observed on [Mapgen4](https://www.redblobgames.com/maps/mapgen4/), 27 December 2026 |
| Valley, 24 strokes on three lands | 2.6% | 12.4% | 4.4% | 11.0% | Observed on [Mapgen4](https://www.redblobgames.com/maps/mapgen4/), 27 December 2026 |

So most of the land stays as it was, down to the last pixel. We looked at two pairs of pictures by eye. In one the new mountain had left a dry strip on its far side from the wind, and a river there had lost its upper end. The other mountain stood at the coast and changed hardly anything beyond itself. After Reset the picture was the same as at the start all 84 times, and seed 187 gave the same picture in two visits ([Mapgen4](https://www.redblobgames.com/maps/mapgen4/), Observed).

### In a small model

Our model is a square of 20,000 triangles with sea, hills, painted mountains, wind and rain, made after the steps above with numbers of our own ([all details](#how-our-numbers-were-made)). We paint one mountain at a random place and look only at the land *outside* the brush. Only the order changes in which the search for rivers takes the triangles:

- **Exact**: always the lowest one that waits. This is mapgen4 since September 2018 ([map.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/map.ts)).
- **Quick**: first come, first served. But before each step the first in the row is compared with up to five others, spread evenly over the row, and a lower one takes its place. This is mapgen4 before, by our reading of its [code of 30 August 2018](https://github.com/redblobgames/mapgen4/blob/80e3146c5b2fd00742e8fcd60009ec47c8a995e8/map.js).
- **256 steps**: heights are rounded to 256 levels, with a row for each level and first come, first served within it. That is our addition. Barnes and others mention such rounding as a way to save time ([Barnes, Lehman and Mulla, 2014](https://arxiv.org/abs/1511.04463)).

| Order | Drawn rivers elsewhere that are gone after one mountain | Gone at each small movement of a brush | Gone after a single triangle rises by 0.001 | Land that drains the same way as with the exact order | Time for one search | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Exact | 3.7% | 0.5% | 0.0% | 100% | 2.9 ms | this page's own model, after [map.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/map.ts) |
| Quick | 39.7% | 31.2% | 6.3% | 80% | 0.9 ms | this page's own model, after [map.js of August 2018](https://github.com/redblobgames/mapgen4/blob/80e3146c5b2fd00742e8fcd60009ec47c8a995e8/map.js) |
| 256 steps | 3.9% | 0.6% | 0.0% | 90% | 0.6 ms | this page's own model, after [Barnes, Lehman and Mulla, 2014](https://arxiv.org/abs/1511.04463) |

With the quick order about as many rivers appear anew as vanish, with the others somewhat fewer. Each order uses only the heights of triangles that already wait, which a program has at hand.

**The quick queue redraws a third of the rivers at every movement.** That is the flicker. In 24 of 100 cases it is enough to lift one triangle of 20,000 by a thousandth, about a twentieth of a hill. The exact order leaves almost everything alone. It can't do so everywhere, though: where two ways are nearly equally low, the smallest change decides between them, and a whole river jumps.

**A few turned courses move many rivers.** We had expected the quick order to turn 10 to 30% of all courses elsewhere, and the exact one under 1%. So it came: 18% and 0.2%. We hadn't expected what it does to the rivers, 40% of which vanish. Water passes through many triangles in a row, and one that turns takes it from all below. That is only half of the reason: as many triangles turned by lot take away about 19%. The quick queue's turned triangles lie together, which is probably the rest ([demo](../../demos/the-brook-that-jumped.html); this page's own model, after [map.js of August 2018](https://github.com/redblobgames/mapgen4/blob/80e3146c5b2fd00742e8fcd60009ec47c8a995e8/map.js)).

**What still moves has a reason.** With the exact order, all changed river pieces but a few in a thousand lie downstream of the brush, or downstream of land where the rain has changed. If only the rain may change, 3.2% of the pieces elsewhere come or go. If only the courses may, it is 4.2%, and with both 6.0%.

**Stillness doesn't have to be slow.** With 256 levels the search took less time than the quick queue and was as calm as the exact one. One might fear that rounding brings the flicker back, because many triangles then share a level. In our model it doesn't. The price is another one: a tenth of the land drains to another side than with exact heights. We don't know whether Patel ever tried it (this page's own model, after [Barnes, Lehman and Mulla, 2014](https://arxiv.org/abs/1511.04463)).

**We had the wrong cause first.** We thought the trouble came from choosing the five places by the length of the row, which changes with every stroke. But with places at fixed distances of 100 the rivers jump nearly as much, 38%, and at distances of 20 it is 25%. If the first is compared with the next four in the row, it is 9%, and only half of the land drains as with the exact order. Of the distances that we tried, the wider was always the wilder. The note in the old code expects that more looks make rivers follow the land more closely. They do, but the jumps stay: with 30 looks in place of five, 93% of the land drains as with the exact order, and 21% of the rivers elsewhere still vanish (this page's own model, after [map.js of August 2018](https://github.com/redblobgames/mapgen4/blob/80e3146c5b2fd00742e8fcd60009ec47c8a995e8/map.js)).

**The row remembers every swap.** That is the cause. Each triangle that is taken puts its neighbours at the end of the row, so a change made early shifts nearly every seat that comes later. We swapped two waiting triangles once and changed no height at all. Early in the search that takes away about half of the drawn rivers, at half time a fifth, and after three quarters a twentieth. The exact order forgets such a swap, because it depends only on which triangles wait. And a little looking is worse than none. With two looks about half of the rivers elsewhere vanish, with none about 6%, but then the water hardly follows the land (this page's own model, after [map.js of August 2018](https://github.com/redblobgames/mapgen4/blob/80e3146c5b2fd00742e8fcd60009ec47c8a995e8/map.js)).

The demo below shows this on a garden with a capybara, a row of waiting stones that one can watch, and a stone that is lifted by a millimetre.

<div class="demo" data-demo="the-brook-that-jumped" data-step="4" data-steps="2-8" markdown>

[Interactive demo: The brook that jumped, steps 2 to 8](../../demos/the-brook-that-jumped.html#step=4&steps=2-8)

</div>

**Would it pay to count only what changes?** One mountain of middle size changes some number, be it height, rain, course or water, in about a quarter of all triangles. So a program that skipped all others could become four times as fast at best, and it would have to know them before it counts. Patel needed a factor of 55 by the diary, and of 1,000 by the later account (this page's own model, after [De-optimizing mapgen4](https://www.redblobgames.com/blog/2025-04-22-de-optimizing-mapgen4/)).

Does this hold elsewhere? Each row changes one thing against the first:

| What is changed | Exact | Quick | 256 steps | Source |
| --- | --- | --- | --- | --- |
| Our starting point: mountain, medium brush | 3.7% | 39.7% | 3.9% | this page's own model, after [map.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/map.ts) |
| Valley painted | 2.4% | 39.0% | 2.7% | this page's own model, after [painting.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/painting.ts) |
| Water painted | 2.5% | 38.4% | 3.0% | this page's own model, after [painting.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/painting.ts) |
| Ocean painted | 3.2% | 52.6% | 3.9% | this page's own model, after [painting.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/painting.ts) |
| Small brush | 1.8% | 33.0% | 1.9% | this page's own model, after [painting.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/painting.ts) |
| Large brush | 6.3% | 45.6% | 6.7% | this page's own model, after [painting.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/painting.ts) |
| 5,000 triangles | 3.2% | 34.4% | 3.4% | this page's own model, after [map.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/map.ts) |
| 45,000 triangles | 3.5% | 42.7% | 3.9% | this page's own model, after [map.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/map.ts) |
| Points spread evenly at random, as in step 1, and not a shaken grid | 3.8% | 38.0% | 4.1% | this page's own model, after [generate-points.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/generate-points.ts) |
| Hills two and a half times as high | 3.2% | 39.6% | 3.5% | this page's own model, after [map.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/map.ts) |
| No hills | 3.7% | 39.4% | 3.9% | this page's own model, after [map.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/map.ts) |
| Three times as much water needed for a drawn river | 6.2% | 43.3% | 6.4% | this page's own model, after [geometry.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/geometry.ts) |
| A third of the water is enough | 2.6% | 34.0% | 2.8% | this page's own model, after [geometry.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/geometry.ts) |
| The same rain everywhere | 0.3% | 33.8% | 0.3% | this page's own model, after [Rainfall](https://simblob.blogspot.com/2018/09/mapgen4-rainfall.html) |

### What becomes of the hollows

In the same model, 26% of all steps along a drawn river lead uphill before anything is done about it. The cut of step 9 lowers 9% of the land and 47% of the triangles with a drawn river. In half of our maps the deepest cut took away between 0.07 and 0.24, where a full mountain has 1. Filling the hollows instead would raise 15% of the land and move three times as much ground (this page's own model, after [Barnes, Lehman and Mulla, 2014](https://arxiv.org/abs/1511.04463)). How much depends on the land. In the garden of the [demo](../../demos/the-brook-that-jumped.html#step=9) cutting moves half of what filling would, and a mixture of both less than either.

In August 2018 Patel had named both, "canyons" and "filling", as possible cures ([Goals](https://simblob.blogspot.com/2018/08/mapgen4-goals.html)). The cut is what the code has. In October they thought about a further pass to make the canyons nicer, and left it out, because "there aren't that many canyons" ([River representation](https://simblob.blogspot.com/2018/10/mapgen4-river-representation.html)). By our reading the cut reaches only the triangles. The regions beside them keep their height, and so does the painting. So a cut can come and go as people paint, and never adds up ([map.ts](https://github.com/redblobgames/mapgen4/blob/860a3ae1c3594abbbf6fc1536ea52500d555119b/map.ts)).

**What our numbers can't show.** The model isn't mapgen4. Its shares depend on the size of the brush and on the limit for drawn rivers, as the table shows. That one order is calm and the other wild held in every row. We can't say whether people would mind a tenth of the land draining otherwise, or whether 4% of the rivers feels like much. We measured the time of the search alone, on one computer ([Elevation painting](https://simblob.blogspot.com/2018/09/mapgen4-elevation-painting.html) has Patel's own times).

## What others took from it

We found no source in which the maker of a released game says that they used mapgen4 or its method. Its traces lie closer to home. In 2022 Patel made [an animated version](https://www.redblobgames.com/x/2218-mapgen4-animated/), and in 2025 [a hybrid with mapgen2](https://www.redblobgames.com/x/2513-mapgen4-alternate-ui/) and [a map with moving traders](https://www.redblobgames.com/blog/2025-05-08-mapgen4-trade-routes/).

It was a conversation, too. Patel took the project up again in 2018 "in part inspired by" the work of Scott Turner and of Azgaar, whose [Fantasy Map Generator](../azgaars-fantasy-map-generator/README.md) has a page here ([Goals](https://simblob.blogspot.com/2018/08/mapgen4-goals.html)). Both wrote comments in the diary. After hints from Azgaar and from Frank Gennari, who makes 3DWorld, Patel adjusted the brush ([Elevation painting revisited, comments](https://simblob.blogspot.com/2018/09/mapgen4-elevation-painting-revisited.html)). Turner sent readers of their own blog to Patel's post on evenly spread points ([Lord of the Rings Map Style](https://heredragonsabound.blogspot.com/2018/10/lord-of-rings-map-style.html)).

## Family

What came before and after, as far as sources say, with what each one changed in how it makes its content. The table is data from [lineage.csv](../lineage.csv), shown with the other families on [Families of games](../families.md):

<!-- lineage:mapgen -->

| Game | Year | Descends from | What it changed in generation | Evidence | Source |
| --- | --- | --- | --- | --- | --- |
| [mapgen1](../realm-of-the-mad-god/README.md) | 2010 | — | The first of this family: height and moisture from Perlin noise, for the first version of Realm of the Mad God; the team picked one map by eye | Developer | [Simple map generation](https://simblob.blogspot.com/2010/01/simple-map-generation.html), [Making maps with noise functions](https://www.redblobgames.com/maps/terrain-from-noise/) |
| [mapgen2 (Realm of the Mad God)](../realm-of-the-mad-god/README.md) | 2010 | mapgen1 (successor) | Voronoi polygons in place of a grid, noise only for the coast, height from the distance to the coast, then rivers, moisture and biomes. The game used its maps from 2010 to 2024 | Developer | [Polygonal Map Generation for Games](https://theory.stanford.edu/~amitp/game-programming/polygon-map-generation/), [RotMG map seeds](https://www.redblobgames.com/blog/2025-11-07-rotmg-seeds/) |
| mapgen3 | 2014 | mapgen2 (Realm of the Mad God) (successor) | Abandoned: the language, the data structures and the methods were all changed at the same time | Developer | [Mapgen3](https://www.redblobgames.com/maps/mapgen3/) |
| [Azgaar's Fantasy Map Generator](../azgaars-fantasy-map-generator/README.md) | 2017 | mapgen2 (Realm of the Mad God) (influence) | Voronoi cells after Patel's tutorial, which describes mapgen2, but heights from hills that spread over the cells instead of from the distance to the coast. Cultures, states, towns, routes, religions and names came on top later | Developer | [Azgaar, Voronoi Graph (2017)](https://azgaar.wordpress.com/2017/03/30/voronoi-graph/), [README](https://github.com/Azgaar/Fantasy-Map-Generator/blob/3cd1a6b599a6b56d35299fe92d0fa68199b5f754/README.md) |
| mapgen2 (HTML5) | 2017 | mapgen2 (Realm of the Mad God) (rewrite) | Much faster, with some features dropped and others added, such as temperature by latitude | Developer | [Polygonal Map Generation, HTML5 version](https://simblob.blogspot.com/2017/09/mapgen2-html5.html) |
| mapgen4 | 2018 | mapgen2 (Realm of the Mad God) (successor) | Height from noise and from what the user paints, and wind, evaporation and rain that decide biomes and rivers, so that a river can cross a desert | Developer | [Mapgen4](https://www.redblobgames.com/maps/mapgen4/), [Mapgen4: rainfall](https://simblob.blogspot.com/2018/09/mapgen4-rainfall.html) |

<!-- /lineage:mapgen -->

## Versions

| Version | What changed in generation | Source |
| --- | --- | --- |
| mapgen3 (2014) | Abandoned. New language, new data structures and new methods at once were "too much" | [Mapgen3](https://www.redblobgames.com/maps/mapgen3/) |
| Experiments of 2017 | Regions, rivers, painting, wind and drawing tried one by one, first for a game that was later cancelled | [Goals](https://simblob.blogspot.com/2018/08/mapgen4-goals.html), [Procedural river drainage basins](https://www.redblobgames.com/x/1723-procedural-river-growing/) |
| Beta (13 November 2018) and first finished version (28 November 2018) | All steps above. From 22 November rivers cross shallow lakes | [Beta](https://simblob.blogspot.com/2018/11/mapgen4-beta.html), [Mapgen4, November 2018](https://simblob.blogspot.com/2018/11/mapgen4.html), [commit of 22 November 2018](https://github.com/redblobgames/mapgen4/commit/f2228469b1baa530e714f326178a802fa2961404) |
| December 2021 | A tiny brush, slow painting with the shift key, brushes that follow the pressure of a pen, and a slider for the steepness of mountains | [commit of 9 December 2021](https://github.com/redblobgames/mapgen4/commit/d54963ea6490432dddd705ba5e91d78db6c90a70), [commit of 4 December 2021](https://github.com/redblobgames/mapgen4/commit/04b7636209e70616e5ebef19ec510cbb18f619e6) |
| April 2023 | New points and a clean edge of the map. Old seeds give similar maps, not the same | [Improving mapgen4's boundaries, part 2](https://simblob.blogspot.com/2023/04/improving-mapgen4s-boundaries-part-2.html), [commit of 29 April 2023](https://github.com/redblobgames/mapgen4/commit/cb56747657cc6a297673ca89204e88ad3b241fab) |
| September and October 2025 | Drawing rewritten. Rivers are drawn by the graphics card, and a slider sets the folds of the mountains. By our reading, what the generator does stayed the same | [Renderer](https://www.redblobgames.com/blog/2025-09-29-mapgen4-renderer/), [River shader](https://www.redblobgames.com/blog/2025-09-30-mapgen4-river-shader/), [WebGL2](https://www.redblobgames.com/blog/2025-10-13-mapgen4-webgl2/) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Let people paint the thing that they see, not a hidden wish from which it is worked out. Otherwise a stroke can do nothing, and nobody knows why | [Taxonomy](../../general/taxonomy.md): no rule yet | [Elevation painting revisited](https://simblob.blogspot.com/2018/09/mapgen4-elevation-painting-revisited.html) |
| If a map answers while somebody paints, test it with the smallest change you can make, and look at the places far away. A generator can give the same result every time and still flicker | [`TAX-57`](../../general/taxonomy.md#TAX-57) | [commit of 3 September 2018](https://github.com/redblobgames/mapgen4/commit/4906bbf2e112ac0f79bcc186bf4f39820e43f9a8), and this page's own model |
| Work out beforehand what no stroke can change, such as points, neighbours and noise, and count the rest anew | [`TAX-3`](../../general/taxonomy.md#TAX-3) | [De-optimizing mapgen4](https://www.redblobgames.com/blog/2025-04-22-de-optimizing-mapgen4/) |
| Spread evenly what must be found everywhere, such as places for mountains. Then look at the picture again, because even points can look dull | [`SAMP-1`](../../general/sampling.md#SAMP-1), [`SAMP-2`](../../general/sampling.md#SAMP-2) | [Bug fixes](https://simblob.blogspot.com/2018/09/mapgen4-bug-fixes.html) |
| Start rivers at the sea if the land has hollows. Each then reaches the sea or a lake, and passes can be cut where it would climb | [`TERR-52`](../../specific/terrain/README.md#TERR-52), and [`SIM-6`](../../general/simulation.md#SIM-6) is near | [River representation](https://simblob.blogspot.com/2018/10/mapgen4-river-representation.html), [Barnes, Lehman and Mulla, 2014](https://arxiv.org/abs/1511.04463) |
| Set a fixed time for a part whose use you can't judge yet, and begin with the simplest version that shows the effect. One straight wind was enough for rain shadows | [`SIM-8`](../../general/simulation.md#SIM-8) | [Rainfall](https://simblob.blogspot.com/2018/09/mapgen4-rainfall.html) |
| Keep generator and drawing apart. Patel could join another generator's slow and simple drawing code to this one to try things out | [`SIM-3`](../../general/simulation.md#SIM-3), [`TAX-84`](../../general/taxonomy.md#TAX-84) | [De-optimizing mapgen4](https://www.redblobgames.com/blog/2025-04-22-de-optimizing-mapgen4/) |
| Expect that code made for speed fits one design only. Keep the slow version, or plan the time to make it slow again | [Taxonomy](../../general/taxonomy.md): no rule yet | [De-optimizing mapgen4](https://www.redblobgames.com/blog/2025-04-22-de-optimizing-mapgen4/) |

## How our numbers were made

**On the page.** The tool ran in Chromium without a visible window, on a map of 1,100 × 1,090 pixels. We set the height of the mountains and the strength of the outlines to 0, so that the picture is flat and nothing hides a river. All other sliders stayed as they were. The lands were those of seed 187, with which the page starts, and of seeds 1 to 4, with 12 mountains each. The valleys were painted on seeds 187, 1 and 2, eight on each. The mouse was held on one spot for about 2.4 seconds. A pixel counts as water if its blue is above its green by more than 8 of 255. Land is what isn't water when the slider for the rivers' water stands at 0. Everything within 95 units of the stroke was left out: the brush reaches 78 units, and the rest is a margin. Shares of rivers are over all strokes together, those of land the mean of all strokes ([Mapgen4](https://www.redblobgames.com/maps/mapgen4/), Observed on 27 December 2026).

**The land of the model.** The map is a square of 100 × 100 units. A grid of 101 × 101 points stands one unit apart. Every point that isn't on the rim is moved by a random amount of up to 0.25 in each direction. Each square between four points is cut along its shorter diagonal, which gives 20,000 triangles. The painted value of a triangle, taken at the mean of its corners, starts as 0.5 + N − d². N is a sum of four layers of noise with cells of 50, 25, 12.5 and 6.25 units, weighted 1, ½, ¼ and ⅛ and divided by 1.875. A layer has a random number from −1 to 1 at each crossing of a square lattice, joined by 3t² − 2t³. The distance d is the larger of the two distances from the middle, as a share of half the side. Where the value v is above 0, a range can lift it to min(1, 5v) · (1 − |M| ÷ 0.2), if that is more. M is noise again, with cells of 25 and 12.5 units, weighted 1 and ½ and divided by 1.5. Everything is kept between −1 and 1.

**Heights.** Below 0 the height is 1.4 times the value v, and at least −1. Above 0 it is (1 − v²) · hill + v² · cone. The hill is 0.02 · (1 + K), with K as one layer of noise with cells of 6.25 units. The cone is 1 minus a sixth of the distance to the nearest peak, and at least 0.01. Each square of 4 × 4 units has one peak, at a random place in its middle 2 × 2 units. A point has the mean height of the triangles around it, or −0.001 if that is above 0 and one of them lies under water.

**A stroke** is finished at once. Up to the inner radius a triangle takes the tool's value, and from there to the outer radius the effect falls to nothing in a straight line. The medium brush has radii of 3.91 and 7.81 units, the small one 1.56 and 4.69, the large one 7.81 and 12.5. These are mapgen4's brushes as shares of the map, and the four values are mapgen4's too. The middle is the centre of a land triangle drawn at random.

**Rain** follows step 7. The wind blows along x, and the points are visited by their x. A point takes the mean moisture of all neighbours with a smaller x, and 0.9 of that is its rain. A point on the rim then has the moisture 1. Water adds half its depth. If more is left than 1 minus the height, half of the surplus goes, and 0.9 of that is added to the rain. The rain of a triangle is the mean of its corners.

**Rivers.** Triangles below −0.1 come first, in the order of their numbers, row by row. Each of them drains to its lowest neighbour, if that is lower. Then the search runs in one of the three orders. Neighbours are looked at in the order of the triangle's sides, and equal heights in the order of arrival. The level of a height h among 256 is (h + 1) ÷ 2 · 256, rounded down. The quick order takes the sea first. After that it looks at the last place in the row and at up to four more towards the front, each a fifth of the row's length apart, rounded up, and swaps whenever one is lower than the first. (The post speaks of four places, the code goes through up to five.) Every land triangle adds the square of its rain. A river is drawn from 29 up, as if 29 triangles had full rain. That is 0.15% of the map, the share at which mapgen4 starts to draw with its first settings.

**What was counted.** The main row has 100 maps with 5 strokes each, and the other rows 40 maps with 5. *Elsewhere* is the land before the stroke whose middle is farther from the brush than the outer radius. *Gone* is the share of the drawn river triangles there that aren't drawn any more, over all strokes together. The moving brush is the small one with the mountain, in ten steps of one unit in a random direction, on 60 maps with 5 walks each. The single triangle was lifted 600 times. For it, *elsewhere* is measured from all ten places. With 5,000 or 45,000 triangles the random shift of the points keeps its share of their spacing, and the limit for drawn rivers its share of the map. The margins (standard errors, from one map to the next) are at most 0.6 points for the exact order and for the 256 steps, and 0.7 to 2.1 for the quick one. For evenly spread points we threw random points that keep 0.84 units apart until 4,000 throws in a row failed, which gives about 9,200, and joined them to Delaunay triangles. The trials with fixed distances look at five places, 20 or 100 apart, from the farthest to the nearest. Each trial of an order has the 100 maps of the main row. The swap was tried on 40 maps, with the triangles at one and two thirds of the row, and so were the searches with no look and with two. The shares that drain alike come from 60 maps, the numbers on hollows from 200. Times are for 20,000 triangles in Node.js 22. With 50,562 triangles they were 7.8, 2.3 and 1.5 ms.

**The check.** A second program in another language repeats the model from this description. It keeps the waiting triangles in a sorted list, finds the moisture by going back against the wind, and walks the rain of every single triangle down to the sea. On six maps of the first program, each before and after a stroke, and on four more with evenly spread points, it found the same rain, the same courses in all three orders and the same water on land, triangle by triangle. On 40 maps of its own it got 3.8, 39.8 and 4.4% for the first column of the table. It repeated the rows of the second table on maps of its own too, all but the one with evenly spread points. They came out within 0.9 points for the exact order and the 256 steps, and within 4 points for the quick one. For the other orders that we tried, its shares lie within 1.3 points of the first.

## Open-source implementations

- `6` [redblobgames/mapgen4](https://github.com/redblobgames/mapgen4) (Developer): the whole program in TypeScript, Apache 2.0. Patel calls it "messy code that's not easy to reuse" ([comment of October 2019](https://simblob.blogspot.com/2018/11/mapgen4.html)).
- `6` [redblobgames/mapgen2](https://github.com/redblobgames/mapgen2) (Developer): the simpler relative, Apache 2.0. In 2025 Patel found it easier to extend.

## Tutorials and further reading

- `7` [Voronoi maps tutorial](https://www.redblobgames.com/x/2022-voronoi-maps-tutorial/) (Red Blob Games): a small map of this kind, built step by step.
- `7` [2D Point Sets](https://www.redblobgames.com/x/1830-jittered-grid/) (Red Blob Games): shaken grids against evenly spread points, with sliders.
- `6` [Procedural river drainage basins](https://www.redblobgames.com/x/1723-procedural-river-growing/) (Red Blob Games, June 2017; Developer): rivers that grow from the edge, as a toy to click on.
- `6` [Procedural elevation](https://www.redblobgames.com/x/1725-procedural-elevation/) (Red Blob Games, July 2017; Developer): four failed ways from rivers to heights, and the folding of the surface.
- `5` [Mapgen4: threads](https://simblob.blogspot.com/2018/09/mapgen4-threads.html) (Amit Patel, 5 September 2018; Developer): first steps with a worker, with what surprised Patel.
