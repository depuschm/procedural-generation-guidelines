# Just Cause: who plants a thousand square kilometres?

Just Cause is a series of action games by Avalanche Studios, made in Stockholm and New York ([Kelly in PC Gamer, April 2015](https://www.pcgamer.com/grappling-with-the-chaos-of-just-cause-3/)). One man with a grappling hook, a parachute and too many explosives brings down dictators on large islands. The studio has made four of them: in 2006 ([Avalanche, Just Cause](https://avalanchestudios.com/games/just-cause)), 2010 ([Sundberg in Gamereactor, 2010](https://www.gamereactor.eu/interview-avalanche-studios/)), 2015 ([Gamereactor, October 2015](https://www.gamereactor.eu/new-just-cause-3-dev-diary-show-off-the-huge-game-world/)) and 2018 ([Gamereactor, December 2018](https://www.gamereactor.eu/just-cause-4-review/)). Each of the four lands covers about a thousand square kilometres ([below](#four-games-one-size)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

In a video by the studio, one of its developers says that Just Cause 2 has ten million trees ([Avalanche Studios in the Jungle, 2013](https://www.youtube.com/watch?v=8q_m7MtU2IA)). That is more than anybody would care to set by hand. This page asks who does it, how a bare height map becomes a dressed landscape, what is left for people, and what goes wrong. In short:

- **Rules plant, people mend.** In two later games by the studio, a tool fills the ground with materials and plants by height, slope and other data. Then people paint and move things by hand ([Kraftling and Ljunggren in 80 Level, March 2019](https://80.lv/articles/generation-zero-behind-the-scenes), [Strecker in GamingBolt, November 2017](https://gamingbolt.com/thehunter-call-of-the-wild-interview-hunting-beasts)).
- **For Just Cause itself nobody says so in a source that we could read.** The makers speak of its ground, its caves and its far forests ([Blomberg in MCV, October 2015](https://mcvuk.com/development-news/how-cat-scan-technology-is-building-just-cause-3s-world/), [Persson in TechRadar, May 2015](https://www.techradar.com/news/gaming/mad-max-shows-off-the-future-of-video-game-graphics-today-1292720)). How its plants were placed stays open ([below](#what-the-sources-dont-say)).
- **The ground changed more than the plants.** In the second game it was a height map. In the third it became a volume that can hold caves ([Blomberg in MCV, October 2015](https://mcvuk.com/development-news/how-cat-scan-technology-is-building-just-cause-3s-world/)).
- **How you store the map matters more than how you read it.** In our own model, a map that stores the share of forest in each cell puts the forest's edge four times as near to the right place as a map that stores only "forest" or "meadow". But it lets narrow paths grow over ([below](#a-forests-edge-from-a-coarse-map)).

**Terms.** A *height map* stores one height for each point of an even net. A *material* is a kind of ground, such as grass or rock, with its picture. A *cell* is one square of a map. A *lookup* is the question what a map says at one place. A *billboard* is a flat picture that stands in for a tree far away. *Vegetation* means all plants, from trees to grass.

**A note on evidence.** The makers' words here come from interviews and from two short videos, not from technical papers. Three of the most useful accounts are about other games of the studio, and we name the game each time. Call of the Wild comes from Expansive Worlds, a subsidiary that shares the technology and the office ([Strecker in GamingBolt, November 2017](https://gamingbolt.com/thehunter-call-of-the-wild-interview-hunting-beasts)). The studio itself says that Just Cause 4, Rage 2, theHunter: Call of the Wild and Generation Zero run on one engine, Apex ([Avalanche, Our technology](https://avalanchestudios.com/technology)). That doesn't prove that all were planted with the same tool. Two people from Avalanche gave a talk on exactly this subject in 2013, and we haven't read its slides ([below](#what-the-sources-dont-say)). *Our own* marks sums and models of this page. Nothing here comes from the games' files.

Related pages: [Ghost Recon Wildlands](../ghost-recon-wildlands/README.md) and [Far Cry 5](../far-cry-5/README.md) show the same job at another publisher, told in much more detail. [Outerra](../outerra/README.md) grows trees from maps while the program runs. [Horizon Zero Dawn](../horizon-zero-dawn/README.md) does it around the player on the graphics card.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Avalanche Studios, founded in 2003. Just Cause on 22 September 2006, Just Cause 2 in March 2010, Just Cause 3 at the end of November 2015, Just Cause 4 in December 2018 (Developer for the first; press) | [Avalanche, Just Cause](https://avalanchestudios.com/games/just-cause), [Sundberg in Gamereactor, 2010](https://www.gamereactor.eu/interview-avalanche-studios/), [Gamereactor, October 2015](https://www.gamereactor.eu/new-just-cause-3-dev-diary-show-off-the-huge-game-world/), [Gamereactor, December 2018](https://www.gamereactor.eu/just-cause-4-review/) |
| Generates | Kinds of ground and plants, from rules on the land. In the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers) these are game bits on a game space that people sculpt (Developer, for Generation Zero and Call of the Wild; the layers are ours) | [Kraftling and Ljunggren in 80 Level, March 2019](https://80.lv/articles/generation-zero-behind-the-scenes), [Pihl and Darnis in PC Gamer, July 2019](https://www.pcgamer.com/how-the-hunter-call-of-the-wild-devs-create-the-prettiest-forests/) |
| When | In the studio, before release, in Generation Zero: "Most things are on the implementation side", so all players get the same world. Only loot is drawn for each player session (Developer) | [Kraftling and Ljunggren in 80 Level, March 2019](https://80.lv/articles/generation-zero-behind-the-scenes) |
| Seed | None named in any source that we could read | [Kraftling and Ljunggren in 80 Level, March 2019](https://80.lv/articles/generation-zero-behind-the-scenes), [Pihl and Darnis in PC Gamer, July 2019](https://www.pcgamer.com/how-the-hunter-call-of-the-wild-devs-create-the-prettiest-forests/) |
| Approach | People shape the land, rules dress it, people mend the result (Developer, for the same two games) | [Kraftling and Ljunggren in 80 Level, March 2019](https://80.lv/articles/generation-zero-behind-the-scenes), [Strecker in GamingBolt, November 2017](https://gamingbolt.com/thehunter-call-of-the-wild-interview-hunting-beasts) |
| Team | For Call of the Wild "just a couple of people" make a map of 16 × 16 km (Developer, July 2019) | [Pihl and Darnis in PC Gamer, July 2019](https://www.pcgamer.com/how-the-hunter-call-of-the-wild-devs-create-the-prettiest-forests/) |

## Adopted references

- `6` [Generation Zero: Behind the Scenes](https://80.lv/articles/generation-zero-behind-the-scenes) (Emil Kraftling and Daniel Ljunggren in an interview with Kirill Tokarev, 80 Level, 12 March 2019; Developer): the whole way from a rough height map to a finished landscape, in one paragraph. **Start here.**
- `6` [How The Hunter: Call of the Wild devs create the prettiest forests](https://www.pcgamer.com/how-the-hunter-call-of-the-wild-devs-create-the-prettiest-forests/) (Andy Kelly, PC Gamer, 23 July 2019; Developer: words of Peppe Pihl and Kevin Darnis): who does what, and where rules end.
- `6` [How CAT-scan technology is building Just Cause 3's world](https://mcvuk.com/development-news/how-cat-scan-technology-is-building-just-cause-3s-world/) (interview with Linus Blomberg, MCV, 16 October 2015; Developer): why the studio gave up height maps, and what that cost.
- `5` [Mad Max shows off the future of video game graphics today](https://www.techradar.com/news/gaming/mad-max-shows-off-the-future-of-video-game-graphics-today-1292720) (Kevin Lee, TechRadar, 1 May 2015; Developer: words of Emil Persson): how a forest gets simpler with distance.
- `5` [theHunter: Call of the Wild Interview: Hunting Beasts](https://gamingbolt.com/thehunter-call-of-the-wild-interview-hunting-beasts) (interview with Philipp Strecker by Ravi Sinha, GamingBolt, 14 November 2017; Developer): the brush after the rule.
- `4` [Avalanche Studios in the Jungle](https://www.youtube.com/watch?v=8q_m7MtU2IA) (video by the studio, 5 minutes; Developer): the ten million trees.
- `4` [How Avalanche Keeps Just Cause 3 Vista Original](https://gameinformer.com/b/features/archive/2014/11/26/how-avalanche-keeps-just-cause-3-vista-original) (Ben Reeves, Game Informer, 26 November 2014; Developer: words of Zach Schlappi): the kinds of landscape on Medici.

## Why not by hand?

"Imagine placing all those trees by hand!" says Peppe Pihl, world designer of Call of the Wild ([Pihl and Darnis in PC Gamer, July 2019](https://www.pcgamer.com/how-the-hunter-call-of-the-wild-devs-create-the-prettiest-forests/)). We did the sum for Just Cause 2.

- **Time.** At one tree a second, ten million trees take 2,778 hours, or 69 weeks of 40 hours (our own sum, after [Avalanche Studios in the Jungle, 2013](https://www.youtube.com/watch?v=8q_m7MtU2IA)).
- **Density.** On 32 × 32 kilometres that is one tree for every 100 square metres, sea and towns included (our own sum, after [Avalanche Studios in the Jungle, 2013](https://www.youtube.com/watch?v=8q_m7MtU2IA) and [Lemne in Gamereactor, August 2009](https://www.gamereactor.eu/just-cause-2-preview/)).
- **Memory.** A list with 5 bytes for each tree, 4 for its place in a block and 1 for its kind, has 50 MB. A map of the whole land with one byte for each square of 16 × 16 metres has 4 MB (our own sum, after [Avalanche Studios in the Jungle, 2013](https://www.youtube.com/watch?v=8q_m7MtU2IA)).

What if people correct the result? Say that each correction takes 8 bytes.

| What is stored | Size | Source |
| --- | --- | --- |
| A list of all trees | 50 MB | our own sum, after [Avalanche Studios in the Jungle, 2013](https://www.youtube.com/watch?v=8q_m7MtU2IA) |
| A map, and a rule that plants from it | 4 MB | our own sum, after [Avalanche Studios in the Jungle, 2013](https://www.youtube.com/watch?v=8q_m7MtU2IA) |
| The same, with 1 tree in 100 corrected by hand | 4.8 MB | our own sum, after [Avalanche Studios in the Jungle, 2013](https://www.youtube.com/watch?v=8q_m7MtU2IA) |
| The same, with 1 tree in 10 corrected by hand | 12 MB | our own sum, after [Avalanche Studios in the Jungle, 2013](https://www.youtube.com/watch?v=8q_m7MtU2IA) |

So corrections don't spoil the saving. The list is as small only when more than half of all trees have been touched. But at one tree in ten the corrections already take twice as much room as the map. The byte counts are ours. How the studio stored its trees we found in no source. All this holds for a list with five bytes for each tree. If place and kind follow from the square that a tree grows in, one bit for each square stores the whole forest. So memory isn't the best reason to keep the rule. That the rule can be changed is ([demo](../../demos/one-tree-in-ten.html)).

## How it works

No source gives the steps for a Just Cause game. Kraftling and Ljunggren, the directors of Generation Zero, give them for theirs, as what the studio learned in more than 15 years of open worlds ([Kraftling and Ljunggren in 80 Level, March 2019](https://80.lv/articles/generation-zero-behind-the-scenes)). Steps 5 and 8 come from other games of the studio.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Rough heights.** A map and "a rough estimation of a height map" | [Terrain](../../specific/terrain/README.md) | Developer (Generation Zero, 2019) | [Kraftling and Ljunggren in 80 Level, March 2019](https://80.lv/articles/generation-zero-behind-the-scenes) |
| 2 | **Sculpt.** People shape the ground by hand, in three dimensions. The terrain editor for Just Cause 3 leaves out much of what the game shows, so that it runs faster | [Volumes instead of height maps](../../specific/terrain/README.md#TERR-1) | Developer (Generation Zero, 2019; Just Cause 3, 2015) | [Kraftling and Ljunggren in 80 Level, March 2019](https://80.lv/articles/generation-zero-behind-the-scenes), [Just Cause, The Devs Behind The Cause, September 2015](https://www.youtube.com/watch?v=KxK95eJfGlw) |
| 3 | **Lay materials.** The ground gets "default and specific layers of materials". In Call of the Wild one person makes the terrain, and another spreads the materials over it with a tool | [Materials by the shape of the land](../../specific/textures/README.md#TEX-9) | Developer (both games, 2019) | [Kraftling and Ljunggren in 80 Level, March 2019](https://80.lv/articles/generation-zero-behind-the-scenes), [Pihl and Darnis in PC Gamer, July 2019](https://www.pcgamer.com/how-the-hunter-call-of-the-wild-devs-create-the-prettiest-forests/) |
| 4 | **Populate.** A tool fills in "entire material and vegetation sets" by "elevation, slope, and other data". Artists set the rules and can change their values at any time | [Density from maps](../../specific/vegetation/README.md#VEG-7) | Developer (Generation Zero, 2019) | [Kraftling and Ljunggren in 80 Level, March 2019](https://80.lv/articles/generation-zero-behind-the-scenes) |
| 5 | **Paint.** Most plants come from the tool. "We paint vegetation with brushes and adjust by hand afterwards" | [Paint over the result](../../specific/vegetation/README.md#VEG-14) | Developer (Call of the Wild, 2017) | [Strecker in GamingBolt, November 2017](https://gamingbolt.com/thehunter-call-of-the-wild-interview-hunting-beasts) |
| 6 | **Build places.** People set down locations, buildings and props. Roads are drawn as curves, and poles and street lamps line up along them by themselves. Some places are kits with several set-ups, picked at random | Lines and kits | Developer (Generation Zero, 2019) | [Kraftling and Ljunggren in 80 Level, March 2019](https://80.lv/articles/generation-zero-behind-the-scenes) |
| 7 | **Go round again.** Last changes to the terrain, and fine tuning of the plants. "Then we iterate and iterate as much as we can" | Hand work at the end | Developer (Generation Zero, 2019) | [Kraftling and Ljunggren in 80 Level, March 2019](https://80.lv/articles/generation-zero-behind-the-scenes) |
| 8 | **Draw it.** Near trees are full models. Farther off trees are drawn in batches, then as billboards, and very far away the forest is only a texture on the ground | [Less detail with distance](../../specific/vegetation/README.md#VEG-5) | Developer (Just Cause 3, 2015) | [Persson in TechRadar, May 2015](https://www.techradar.com/news/gaming/mad-max-shows-off-the-future-of-video-game-graphics-today-1292720) |

Three remarks.

- **The rules are the design.** "There's no magic 'create world' button", says Pihl. The rules "have been carefully designed", and where the result is bad, "good old-fashioned manual labour" mends it ([Pihl and Darnis in PC Gamer, July 2019](https://www.pcgamer.com/how-the-hunter-call-of-the-wild-devs-create-the-prettiest-forests/)).
- **One change moves everything.** By altering the values of the rules, artists can make "huge changes to how the world is perceived with little effort" ([Kraftling and Ljunggren in 80 Level, March 2019](https://80.lv/articles/generation-zero-behind-the-scenes)). What then becomes of the plants that somebody had moved by hand, no source that we found says. In our demo it depends on how a correction is remembered. By the number of the tree, fewer than 1 of 100 still does what was meant after 10% more trees. By the square or the place it's 99 ([demo](../../demos/one-tree-in-ten.html)).
- **Rules place more than plants.** Each reserve of Call of the Wild also has hundreds of thousands of "need zones" for its animals, and rules make them ([Pihl and Darnis in PC Gamer, July 2019](https://www.pcgamer.com/how-the-hunter-call-of-the-wild-devs-create-the-prettiest-forests/)).

<div class="demo" data-demo="one-tree-in-ten" data-step="3" data-steps="1-6" markdown>

[Interactive demo: One tree in ten, steps 1 to 6](../../demos/one-tree-in-ten.html#step=3&steps=1-6)

</div>

### What the rules stand on

For Just Cause 3 the art director Zach Schlappi names five kinds of landscape, each with colours of its own: a rough and a smooth coast, farmland with lavender and sunflowers, scrubland, forest, and icy mountains. Schlappi counts them as five, though the list has six if both coasts count ([Schlappi in Game Informer, November 2014](https://gameinformer.com/b/features/archive/2014/11/26/how-avalanche-keeps-just-cause-3-vista-original)). Panau, the land of the second game, has five climate zones ([Avalanche, Just Cause 2](https://avalanchestudios.com/games/just-cause-2)). Solís, in the fourth, has four biomes: rainforest, grassland, desert and mountains ([PC Gamer, 15 September 2018](https://www.pcgamer.com/just-cause-4-shows-off-rainforest-jungle-and-desert-biomes-in-new-video/)).

The studio also looks at the real thing. In 2013 some of its people went to Costa Rica and recorded rainforest, sky and surf ([Avalanche Studios in the Jungle, 2013](https://www.youtube.com/watch?v=8q_m7MtU2IA)). For the reserve Revontuli Coast in Call of the Wild a world designer called Tony says that much work goes into understanding the flora of a region before the work on a map begins ([Expansive Worlds, The Nature of Revontuli Coast, July 2022](https://callofthewild.thehunter.com/en/news/developer-diary-nature-revontuli-coast)).

### Four games, one size

The number that the publisher and the studio give is nearly always the same.

| Game | What is said | In km² (our own sum) | Source |
| --- | --- | --- | --- |
| Just Cause, 2006 | "over 250,000 acres", in a text for the trade fair E3 | 1,012 | [Worthplaying, Just Cause at E3, May 2006](https://worthplaying.com/event/E3/E3_2006_May_11th/65992-just-cause-ps2xboxx360pc-features-screens/) |
| Just Cause 2, 2010 | "1000Km sq is pretty big!" (Peter Johansson, lead designer, 2008). A visitor to the studio writes 32 × 32 km (2009) | 1,000 or 1,024 | [Johansson in GamesRadar, March 2008](https://www.gamesradar.com/qa-more-chaos-for-just-cause-2/2/), [Lemne in Gamereactor, August 2009](https://www.gamereactor.eu/just-cause-2-preview/) |
| Just Cause 3, 2015 | "over 400 square miles" | 1,036 | [Avalanche, Just Cause 3](https://avalanchestudios.com/games/just-cause-3) |
| Just Cause 4, 2018 | "1024 square kilometres" | 1,024 | [Avalanche, Just Cause 4](https://avalanchestudios.com/games/just-cause-4) |

A square with sides of 32 kilometres fits all four. That it is one and the same grid is our reading. The text of 2006 contradicts itself: another sentence in it says 1,225 square miles, more than three times as much ([Worthplaying, Just Cause at E3, May 2006](https://worthplaying.com/event/E3/E3_2006_May_11th/65992-just-cause-ps2xboxx360pc-features-screens/)).

So the games didn't grow in area, but in what lies on it. "We could have made the island of Panau bigger but that would not have really added anything", said Johansson of the second game in 2008 ([Johansson in GamesRadar, March 2008](https://www.gamesradar.com/qa-more-chaos-for-just-cause-2/2/)). For the third, Avalanche told Game Informer that it wanted "to focus now on density" ([GamingBolt, November 2014](https://gamingbolt.com/just-cause-3-developer-talks-about-world-size-and-destruction)).

## From height map to digital clay

"As with most other open world games, the landscapes of Just Cause 2 were based on 'height maps'", says Linus Blomberg, co-founder and technical head of the studio. One height for each point can't hold overhangs, tunnels or caves ([Blomberg in MCV, October 2015](https://mcvuk.com/development-news/how-cat-scan-technology-is-building-just-cause-3s-world/)). In games like this one you spend as much time in the air as on the ground, Blomberg adds, so the upright direction matters.

For Just Cause 3 the studio changed to *scalar fields*. That is a value for each point in space, as in the pictures of a CAT scan. The ground is wherever the value passes a limit (this last sentence is our explanation, see [density functions](../../general/density-functions.md)). In the studio it is called "digital clay" ([Blomberg in MCV, October 2015](https://mcvuk.com/development-news/how-cat-scan-technology-is-building-just-cause-3s-world/)).

| | Height map | Volume | Separate models set on the ground | Source |
| --- | --- | --- | --- | --- |
| Overhangs, tunnels, caves | No | Yes | Yes (our reading) | [Blomberg in MCV, October 2015](https://mcvuk.com/development-news/how-cat-scan-technology-is-building-just-cause-3s-world/) |
| Price, in Blomberg's words | none named | "many orders of magnitudes of more data". The whole tool chain was rewritten and runs on graphics cards | "very labor-intensive to create", much memory, and hard to simplify with distance | [Blomberg in MCV, October 2015](https://mcvuk.com/development-news/how-cat-scan-technology-is-building-just-cause-3s-world/) |

Emil Persson, then head of research, names the gain for the eye: no separate models, no stretched textures and no visible seams ([Persson in TechRadar, May 2015](https://www.techradar.com/news/gaming/mad-max-shows-off-the-future-of-video-game-graphics-today-1292720)). For the rules it means that a place is no longer just a point on a map. Under an arch there are two grounds, one above the other (our reading). How the planting tool deals with that, we found in no source.

## What goes wrong, and who mends it

A tree that hangs in the air is a fault that anybody can see. Do such trees still turn up after years? We read 22 pages of patch and release notes for Call of the Wild, from June 2022 to December 2026. Four of them mend plants in the wrong place.

| Date | What was mended | Source |
| --- | --- | --- |
| 24 March 2025 | Placement of plants near a lighthouse, and grass that stuck through things | [Patch notes, March 2025](https://callofthewild.thehunter.com/en/news/patch-notes-march25) |
| 16 June 2025 | "We've grounded a floating tree outside Retz Notch Hut". Also grass "in an odd place" near an outpost | [Patch notes, June 2025](https://callofthewild.thehunter.com/en/news/snowfall-update-patch-notes-june-16th-2025) |
| 15 June 2026 | "we grounded a floating tree near Ramthali Outpost" | [Patch 9.2 notes](https://callofthewild.thehunter.com/en/news/patch-notes-9-2) |
| 7 December 2026 | Trees taken out of a lake, a bush taken off a road, "some floating rocks and vegetation" brought down | [Patch 9.4 notes](https://callofthewild.thehunter.com/en/news/patch-notes-9-4) |

Two things strike us. Most faults are named by the hut, lake or road beside them. That fits a world where people look closely only at the places they use (our reading). And the two trees at the huts were mended one at a time. The notes don't say whether a rule or a hand had put them there. Step 7 above offers a possible cause: in Generation Zero, on the same engine, the terrain gets its last changes after the plants are in ([Kraftling and Ljunggren in 80 Level, March 2019](https://80.lv/articles/generation-zero-behind-the-scenes)). That Call of the Wild is made in the same order is our guess. Whoever works like that needs a pass that sets everything down again, as [Ghost Recon Wildlands](../ghost-recon-wildlands/README.md) had one every day.

<div class="demo" data-demo="one-tree-in-ten" data-step="8" data-steps="7-10" markdown>

[Interactive demo: One tree in ten, steps 7 to 10](../../demos/one-tree-in-ten.html#step=8&steps=7-10)

</div>

The work itself can go wrong as well. The summary of the talk of 2013 names troubles in the studio's making of content: "unreliable compilers, long turnaround times and broken builds". It promises to tell what was mended in the years after Just Cause 2 ([SIGGRAPH 2013 course, website](https://github.com/pjcozzi/massiveworlds/blob/02f24325cb071572286f7a8282a2a12e483f01da/index.html)). *Compiler* here means the program that turns the artists' data into the form that the game loads (our reading).

Distance is another source of trouble. In February 2026 trees weren't drawn properly "at very long range" ([Patch 9.0 notes](https://callofthewild.thehunter.com/en/news/patch-notes-9-0)), and in December bushes seen through a scope still had the coarse form for far away ([Patch 9.4 notes](https://callofthewild.thehunter.com/en/news/patch-notes-9-4)).

## A forest's edge from a coarse map

The tools above read maps, and maps have cells. How large they were, how the tool reads them, and how the forest's edge hides the squares, no source that we found says. So we built the case ourselves: one map, two kinds of ground, forest and meadow, and ten ways to ask the map whether a tree may stand at a spot.

**The set-up.** A landscape with soft, winding edges between forest and meadow. A map with cells of 16 metres. Spots for trees, 4 metres from their neighbours. All lengths are our choice, and only their proportions matter. We measure four things.

**Grid by place.** Take two neighbouring spots of which one is planted and the other isn't. How often does a border between cells run between them? If the grid doesn't show, that is 30%, because so many of all pairs lie in two different cells.

**Grid by direction.** How often does the wood change along a slanted step, against a step along the rows of the map? Without a grid the two are equal, 1.00. For large squares it goes up to 1.41.

**Edge off.** How far, on average, is the edge from where it should be?

**Unrest.** How many times as often does the wood change between neighbours as in the true landscape? A clean edge has 1, an edge with trees mixed into the meadow more.

| Way to ask the map | Bits for each cell of 16 m | Grid by place (30%) | Grid by direction (1.00) | Edge off | Unrest | Source |
| --- | --- | --- | --- | --- | --- | --- |
| 1. Take the cell the spot lies in | 1 | 100% | 1.34 | 3.9 m | 1.2 | our own model, for a tool as in [Pihl and Darnis in PC Gamer, July 2019](https://www.pcgamer.com/how-the-hunter-call-of-the-wild-devs-create-the-prettiest-forests/) |
| 2. Shift each spot by lot, up to half a cell each way | 1 | 35% | 1.00 | 5.3 m | 2.6 | our own model; the same as the pick in [`VEG-22`](../../specific/vegetation/README.md#VEG-22), after [Wohllaib, GDC 2021](https://www.youtube.com/watch?v=Ibe1JBF5i5Y) |
| 3. Shift by smooth noise with short waves, so that neighbours move together | 1 | 30% | 1.00 | 7.3 m | 1.6 | our own model, for a tool as in [Pihl and Darnis in PC Gamer, July 2019](https://www.pcgamer.com/how-the-hunter-call-of-the-wild-devs-create-the-prettiest-forests/) |
| 4. The same with long waves | 1 | 30% | 1.14 | 7.4 m | 1.3 | our own model, for a tool as in [Pihl and Darnis in PC Gamer, July 2019](https://www.pcgamer.com/how-the-hunter-call-of-the-wild-devs-create-the-prettiest-forests/) |
| 5. Average the four nearest cells, forest above one half | 1 | 71% | 1.06 | 3.0 m | 1.1 | our own model, for a tool as in [Pihl and Darnis in PC Gamer, July 2019](https://www.pcgamer.com/how-the-hunter-call-of-the-wild-devs-create-the-prettiest-forests/) |
| 6. Cells of 8 m, read as in 1 | 4 | 100% (56%) | 1.27 | 2.0 m | 1.2 | our own model, for a tool as in [Pihl and Darnis in PC Gamer, July 2019](https://www.pcgamer.com/how-the-hunter-call-of-the-wild-devs-create-the-prettiest-forests/) |
| 7. Cells of 4 m, read as in 1 | 16 | 100% (96%) | 1.12 | 1.0 m | 1.1 | our own model, for a tool as in [Pihl and Darnis in PC Gamer, July 2019](https://www.pcgamer.com/how-the-hunter-call-of-the-wild-devs-create-the-prettiest-forests/) |
| 8. Store the share of forest in each cell, average, forest above one half | 8 | 38% | 1.00 | 0.9 m | 1.0 | our own model, for a tool as in [Pihl and Darnis in PC Gamer, July 2019](https://www.pcgamer.com/how-the-hunter-call-of-the-wild-devs-create-the-prettiest-forests/) |
| 9. The same with only four steps for the share | 2 | 46% | 1.02 | 1.6 m | 1.0 | our own model, for a tool as in [Pihl and Darnis in PC Gamer, July 2019](https://www.pcgamer.com/how-the-hunter-call-of-the-wild-devs-create-the-prettiest-forests/) |
| 10. As 8, but each spot draws its own limit | 8 | 32% | 1.00 | 6.4 m | 3.6 | our own model, for a tool as in [Pihl and Darnis in PC Gamer, July 2019](https://www.pcgamer.com/how-the-hunter-call-of-the-wild-devs-create-the-prettiest-forests/) |

In rows 6 and 7 the borders are those of the smaller cells. The number in brackets is what one would see there without a grid.

**Tricks in reading hide the squares, but push the edge away.** Ways 2 and 3 make the grid almost or quite invisible. In exchange the edge lies farther off than with no trick at all. How far depends on the size of the shift, not on its kind. A typical shift is 4.6 metres in way 2 and 8 in ways 3 and 4. At the same size all three put the edge equally far off, by 5.3 metres. They differ only in how much the edge frays ([demo](../../demos/the-path-that-grew-over.html)).

**We had expected the lot to hide the grid completely. It doesn't quite.** With way 2, 35% of the changes still sit on a border instead of 30%. The lot makes a soft slope from forest to meadow, and the middle of the slope lies on the border between the cells (our own model; the pick is described in [Wohllaib, GDC 2021](https://www.youtube.com/watch?v=Ibe1JBF5i5Y)).

**The strength of way 3 is a guess.** With half the shift the stairs show a little (1.06). With twice the shift the edge is off by 13 metres.

**Bending isn't hiding.** Long waves carry whole squares aside. The changes sit on the borders no more often than by chance, but the edge still runs in stairs.

**What is stored counts most.** One byte for the share does as well as sixteen cells of types in its place. Even 2 bits beat four times as many cells. And for the same byte, four smaller cells with 2 bits each do a little better than one with 8, 0.7 metres against 0.9 ([demo](../../demos/the-path-that-grew-over.html)).

<div class="demo" data-demo="the-path-that-grew-over" data-step="3" data-steps="1-5" markdown>

[Interactive demo: The path that grew over, steps 1 to 5](../../demos/the-path-that-grew-over.html#step=3&steps=1-5)

</div>

One question remains. Could somebody know the share? Yes, if the rule can be asked many times for each cell while the map is made, or if a brush with a soft edge paints it. If you get a finished map of types, you can't, and ways 1 to 5 are all that is left. Then way 5 is right more often, and ways 2 and 3 hide the squares better.

This was two kinds of ground. With more kinds, a map of types needs only a few more bits, while a map of shares needs one share for each kind but one. With 4 bits for a share the edge was off by 1.0 metre. At eight kinds of ground that makes 28 bits for each cell of 16 metres. A map of types needs 12 bits there with cells of 8 metres, and 48 with cells of 4 (our own sum). So the more kinds there are, the smaller the lead.

### The winner loses the path

Then somebody cuts a path through the wood. A straight lane, free of trees, in any direction, stored in the same map of 16 metre cells. How much of the lane stays free?

| Way to ask the map | Lane of 4 m | 8 m | 12 m | 16 m | 24 m | 32 m | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1. The cell the spot lies in | 28% | 52% | 67% | 76% | 84% | 88% | our own model, for hand work as in [Pihl and Darnis in PC Gamer, July 2019](https://www.pcgamer.com/how-the-hunter-call-of-the-wild-devs-create-the-prettiest-forests/) |
| 2. Shift by lot | 22% | 42% | 57% | 67% | 78% | 83% | our own model, for hand work as in [Pihl and Darnis in PC Gamer, July 2019](https://www.pcgamer.com/how-the-hunter-call-of-the-wild-devs-create-the-prettiest-forests/) |
| 5. Average of four cells | 23% | 45% | 64% | 76% | 88% | 91% | our own model, for hand work as in [Pihl and Darnis in PC Gamer, July 2019](https://www.pcgamer.com/how-the-hunter-call-of-the-wild-devs-create-the-prettiest-forests/) |
| 6. Cells of 8 m | 52% | 76% | 84% | 88% | 92% | 94% | our own model, for hand work as in [Pihl and Darnis in PC Gamer, July 2019](https://www.pcgamer.com/how-the-hunter-call-of-the-wild-devs-create-the-prettiest-forests/) |
| 8. Share of forest | 0% | 2% | 44% | 83% | 97% | 98% | our own model, for hand work as in [Pihl and Darnis in PC Gamer, July 2019](https://www.pcgamer.com/how-the-hunter-call-of-the-wild-devs-create-the-prettiest-forests/) |
| 10. Share, own limit for each spot | 19% | 36% | 50% | 60% | 73% | 80% | our own model, for hand work as in [Pihl and Darnis in PC Gamer, July 2019](https://www.pcgamer.com/how-the-hunter-call-of-the-wild-devs-create-the-prettiest-forests/) |

For narrow lanes the best way of the first table is the worst. A lane of half a cell seldom takes more than half of a cell, and the average with the neighbours brings it below one half. So the lane grows over. A map of types tears it into pieces, but at least keeps its area. For wide lanes the share is the best again.

**Free ground isn't a way through.** Say that a bush fills a square of 4 metres, and that nobody squeezes between two that touch at a corner. Then a lane of 8 metres can be walked from end to end in only 2 of 100 cases with a map of types, although half of its ground is free, and never with a map of shares. At 16 metres, one whole cell, it turns round: 96 of 100 lanes hold in the map of shares and 10 in the map of types. That one needs up to 1.4 cells, for lanes that run at 45 degrees ([demo](../../demos/the-path-that-grew-over.html), 4,000 straight lanes of 160 metres for each width).

<div class="demo" data-demo="the-path-that-grew-over" data-step="6" data-steps="6-10" markdown>

[Interactive demo: The path that grew over, steps 6 to 10](../../demos/the-path-that-grew-over.html#step=6&steps=6-10)

</div>

So a path or a road doesn't belong in that map. Keep it as a line with a width, and clear the spots along it afterwards. In Generation Zero roads are such curves ([Kraftling and Ljunggren in 80 Level, March 2019](https://80.lv/articles/generation-zero-behind-the-scenes)), though nobody says that this was the reason. Outerra also keeps its roads as lines ([Outerra](../outerra/README.md#a-road-on-ground-that-isnt-there-yet)).

### How the model was made

**Land.** The value at a place is the sum of 64 cosine waves. The wavelength is drawn between 100 and 800 metres, evenly on a logarithmic scale. Direction and start are drawn evenly over the full circle. The height of a wave is in proportion to its length. Where the sum is above zero there is forest. We used 20 such lands of 2,048 × 2,048 metres. The map goes on beyond the rim.

**Map.** A type is the true answer at the middle of the cell. A share is the part of 16 × 16 points in the cell that are forest. In way 9 it is cut to 1/8, 3/8, 5/8 or 7/8.

**Spots.** In each land 600,000 pairs. The first spot lies anywhere, the second 4 metres away in a random direction. For the direction test there are two more partners, one along a row or a column and one at 45 degrees.

**Ways.** In way 2 both coordinates move by −8 to +8 metres, drawn anew for each spot. In ways 3 and 4 each coordinate moves by 8 metres times a sum of 64 waves of equal height, scaled to a mean square of 1. Their wavelengths are 32 to 64 metres, or 96 to 192. "Average" weighs the four nearest middles of cells by nearness, separately in each direction. An average of exactly one half is meadow.

**Edge off** is the area with the wrong answer divided by the length of the true edge. That length follows from how often neighbours differ in the true land. For ways 1, 6 and 7 the direction was worked out exactly from 60 lands, because the draws scatter by about 0.01.

**Lanes.** The forest is full, the lane straight, its direction and place even over everything possible. Counted are spots in the lane.

**What we changed to test it.** The shortest wave to 25, 50 and 200 metres, the step between spots to 2 and 8 metres, and the height of the waves. Way 1 stayed at 3.8 to 3.9 metres and way 5 at 3.0 to 3.2. Way 8 went from 0.8 metres on the smoothest land to 1.6 on the roughest, so its lead shrinks where the edge is ragged. The unrest of way 2 depends on the step: 4.9 at 2 metres, 1.5 at 8.

**Check.** A second program without draws went over a fixed net of places in 16 directions and worked with exact chances, on lands of its own. The edges agree to 0.1 metres, the places to one point in a hundred, the directions to 0.04, and the lanes to one point. A third program, written from this text alone, gave the same numbers within the same limits.

The tests count, they don't look. Whether a person sees 35% in place of 30%, or 1.06 in place of 1.00, we haven't asked anybody. Crowns, shadows and bushes will hide much. And the true edge is known only in the model. A studio can measure the same if it can ask its rule at a fine step.

## What the sources don't say

- **How Just Cause was planted.** For none of the four games did we find a source that we could read and that says how trees and stones got to their places. The text of 2006 promises a "procedurally generated landscape" that does away with loading times, without a word on how ([Worthplaying, Just Cause at E3, May 2006](https://worthplaying.com/event/E3/E3_2006_May_11th/65992-just-cause-ps2xboxx360pc-features-screens/)). Blomberg and Persson speak of the ground and of drawing ([Blomberg in MCV, October 2015](https://mcvuk.com/development-news/how-cat-scan-technology-is-building-just-cause-3s-world/), [Persson in TechRadar, May 2015](https://www.techradar.com/news/gaming/mad-max-shows-off-the-future-of-video-game-graphics-today-1292720)).
- **The talk that we haven't read.** Emil Persson and Joel de Vahl spoke at SIGGRAPH 2013 on "Populating a Massive Game World". The course's website has the summary and offers the slides ([SIGGRAPH 2013 course, website](https://github.com/pjcozzi/massiveworlds/blob/02f24325cb071572286f7a8282a2a12e483f01da/index.html)). We used the summary alone. Whoever wants to know how the second game was filled should look there first.
- **Numbers of the tool.** Not one source gives the size of a cell, the number of materials on a patch, the distance between trees or the time that a new run takes ([Kraftling and Ljunggren in 80 Level, March 2019](https://80.lv/articles/generation-zero-behind-the-scenes), [Pihl and Darnis in PC Gamer, July 2019](https://www.pcgamer.com/how-the-hunter-call-of-the-wild-devs-create-the-prettiest-forests/), [Strecker in GamingBolt, November 2017](https://gamingbolt.com/thehunter-call-of-the-wild-interview-hunting-beasts)).
- **Water, coasts and caves.** We know that caves came with the new ground ([Blomberg in MCV, October 2015](https://mcvuk.com/development-news/how-cat-scan-technology-is-building-just-cause-3s-world/)), but not who digs them. For Revontuli Coast the makers say only that shallow crossings lie all over the map, so that people and animals get across ([Expansive Worlds, The Nature of Revontuli Coast, July 2022](https://callofthewild.thehunter.com/en/news/developer-diary-nature-revontuli-coast)).

## Versions

| Version | What changed in generation | Source |
| --- | --- | --- |
| Just Cause (2006) | Advertised with a "procedurally generated landscape". First version of the studio's own engine | [Worthplaying, Just Cause at E3, May 2006](https://worthplaying.com/event/E3/E3_2006_May_11th/65992-just-cause-ps2xboxx360pc-features-screens/), [Avalanche, Just Cause](https://avalanchestudios.com/games/just-cause) |
| Just Cause 2 (2010) | Ground from height maps. Ten million trees, by the studio's own count | [Blomberg in MCV, October 2015](https://mcvuk.com/development-news/how-cat-scan-technology-is-building-just-cause-3s-world/), [Avalanche Studios in the Jungle, 2013](https://www.youtube.com/watch?v=8q_m7MtU2IA) |
| Just Cause 3 (2015) | Ground from volumes, with caves and overhangs. New tools on graphics cards | [Blomberg in MCV, October 2015](https://mcvuk.com/development-news/how-cat-scan-technology-is-building-just-cause-3s-world/) |
| theHunter: Call of the Wild (notes of 2017 and 2019) | Most plants by rules, then brushes and hands | [Strecker in GamingBolt, November 2017](https://gamingbolt.com/thehunter-call-of-the-wild-interview-hunting-beasts), [Pihl and Darnis in PC Gamer, July 2019](https://www.pcgamer.com/how-the-hunter-call-of-the-wild-devs-create-the-prettiest-forests/) |
| Just Cause 4 (2018) | Four biomes on about the same area. On the Apex engine, like Call of the Wild and Generation Zero. No source that we found says what changed in the planting | [PC Gamer, 15 September 2018](https://www.pcgamer.com/just-cause-4-shows-off-rainforest-jungle-and-desert-biomes-in-new-video/), [Avalanche, Our technology](https://avalanchestudios.com/technology) |
| Generation Zero (2019) | Materials and plants from one set of rules, on ground from volumes | [Kraftling and Ljunggren in 80 Level, March 2019](https://80.lv/articles/generation-zero-behind-the-scenes) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Count first. Ten million trees at one a second are more than a year of work, and a list of them is many times as large as the map that they grow from | [`TAX-82`](../../general/taxonomy.md#TAX-82) | [Avalanche Studios in the Jungle, 2013](https://www.youtube.com/watch?v=8q_m7MtU2IA), our own sum |
| Let rules fill the wide land, and spend hands on the places where people walk, look and fight | [`TERR-22`](../../specific/terrain/README.md#TERR-22) | [Pihl and Darnis in PC Gamer, July 2019](https://www.pcgamer.com/how-the-hunter-call-of-the-wild-devs-create-the-prettiest-forests/), [Kraftling and Ljunggren in 80 Level, March 2019](https://80.lv/articles/generation-zero-behind-the-scenes) |
| Give artists a brush that works on top of the rule, and keep its strokes apart from what the rule made. The second half is our advice: these makers change rules at any time and also mend by hand, and don't say how the two get along | [`VEG-14`](../../specific/vegetation/README.md#VEG-14), [`TAX-53`](../../general/taxonomy.md#TAX-53) | [Strecker in GamingBolt, November 2017](https://gamingbolt.com/thehunter-call-of-the-wild-interview-hunting-beasts), [Kraftling and Ljunggren in 80 Level, March 2019](https://80.lv/articles/generation-zero-behind-the-scenes) |
| After the last change to the ground, set every plant down again, and search for trees in the air and in lakes by program | [`TERR-9`](../../specific/terrain/README.md#TERR-9) | [Patch notes, June 2025](https://callofthewild.thehunter.com/en/news/snowfall-update-patch-notes-june-16th-2025), [Patch 9.2 notes](https://callofthewild.thehunter.com/en/news/patch-notes-9-2), [Patch 9.4 notes](https://callofthewild.thehunter.com/en/news/patch-notes-9-4) |
| Choose between height map and volume by whether you need caves and overhangs, and count the new tools as part of the price | [`TERR-1`](../../specific/terrain/README.md#TERR-1) | [Blomberg in MCV, October 2015](https://mcvuk.com/development-news/how-cat-scan-technology-is-building-just-cause-3s-world/) |
| If plants are read from a coarse map, store how much of each cell is forest, not only whether. If you only have types, average them to be nearer the truth, or shift the lookup to hide the squares | [`VEG-22`](../../specific/vegetation/README.md#VEG-22) | our own model, for a tool as in [Pihl and Darnis in PC Gamer, July 2019](https://www.pcgamer.com/how-the-hunter-call-of-the-wild-devs-create-the-prettiest-forests/) |
| Keep paths and roads as lines. A map of shares loses most of what is narrower than about three quarters of a cell, and a way through needs a whole one | [`VEG-29`](../../specific/vegetation/README.md#VEG-29). For roads in the ground see [`TERR-51`](../../specific/terrain/README.md#TERR-51) | [Kraftling and Ljunggren in 80 Level, March 2019](https://80.lv/articles/generation-zero-behind-the-scenes), our own model |
| End the forest as a texture on the ground, by way of batches and billboards | [`VEG-5`](../../specific/vegetation/README.md#VEG-5) | [Persson in TechRadar, May 2015](https://www.techradar.com/news/gaming/mad-max-shows-off-the-future-of-video-game-graphics-today-1292720) |
