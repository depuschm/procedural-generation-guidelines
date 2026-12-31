# Astroneer: planets made of noise that players can dig to the core

Astroneer is a sandbox game about exploring space. One to four players land on a planet, gather materials, build bases and vehicles, and travel on to other worlds ([Steam](https://store.steampowered.com/app/361420/ASTRONEER/)). It is made by System Era Softworks, a studio in Seattle. Early access began on 16 December 2016, and version 1.0 came out on 6 February 2019 ([Unreal Engine, 2019](https://www.unrealengine.com/spotlights/how-system-era-softworks-leveraged-ue4-to-create-astroneer-s-wonderful-universe)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

A tool in the player's hands digs into the ground, piles it up or colours it, anywhere on seven round worlds and "all the way down into the core" ([Steam](https://store.steampowered.com/app/361420/ASTRONEER/)). That was one of the first goals: "procedural planets that the player can deform all the way to the center" ([TechCrunch, 2016](https://techcrunch.com/2016/09/22/voxels-are-in-vogue-among-indie-developers/)).

Three things make it worth studying. The studio replaced its generator during early access, and its engineers explain both the old one and the new one. The program that makes the land and the players who dig in it change the same data: a density for each small piece of space. And ten years of patch notes show what such worlds suffer from: cracks in the ground, two players who see different land, and planets on which a thing that the player needs never appeared.

**Terms.** A *voxel* is one small cell of a 3D grid. Its *density* is a number that says whether there is ground or air. A *seam* is a crack where two pieces of ground don't meet. A *decorator* is the studio's word for a plant, a rock or another object that dresses the land. A *POI* (point of interest) is a special place or object, such as a wreck. The *host* is the player whose computer runs a shared game; the others are *clients*, called guests here. *Terrain 2.0* is the studio's name for the generator that came with version 1.0.

**Where the facts come from.** Nearly everything comes from the studio (Developer): interviews with its engineers and founders, excerpts from a stream on GDC's Twitch channel, its video diaries, and its patch notes from 2017 to 2026. The videos were read as machine-made captions. No source found describes the whole generator, so this page puts it together from parts, and each row says when it was told. The game's files, and what others have read out of them, are not used.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | System Era Softworks. Early access on 16 December 2016, version 1.0 on 6 February 2019. This page covers versions up to the Anniversary Update of 16 December 2026 | [Unreal Engine, 2019](https://www.unrealengine.com/spotlights/how-system-era-softworks-leveraged-ue4-to-create-astroneer-s-wonderful-universe), [December 2026](https://steamcommunity.com/games/361420/announcements/detail/706665705156641299) |
| Generates | The land, caves, plants, rocks, deposits and special places of seven planets and moons, and of an eighth in the expansion Glitchwalkers. In the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers) that is mostly game space; the sorting is this page's | [Steam](https://store.steampowered.com/app/361420/ASTRONEER/), [1.43.2](https://steamcommunity.com/games/361420/announcements/detail/679632054236743106), [November 2024](https://steamcommunity.com/games/361420/announcements/detail/4447961970261360687) |
| When | Two moments. Special objects get their places when a save is made. Land and decorators appear on the fly, with nothing generated at load time, as an engineer said of version 1.0. Joining the two statements is this page's reading | [1.43.2](https://steamcommunity.com/games/361420/announcements/detail/679632054236743106), [Unreal Engine, 2019](https://www.unrealengine.com/spotlights/how-system-era-softworks-leveraged-ue4-to-create-astroneer-s-wonderful-universe) |
| Seed | One for each planet. Players can set and share it since July 2023 | [Custom Games, 2023](https://steamcommunity.com/games/361420/announcements/detail/3685682069234949597) |
| Approach | Implicit: layers of noise give each point its ground and its objects ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes)). Beside that there is a search with ever weaker demands for things that must exist | [Unreal Engine, 2019](https://www.unrealengine.com/spotlights/how-system-era-softworks-leveraged-ue4-to-create-astroneer-s-wonderful-universe), [1.43.2](https://steamcommunity.com/games/361420/announcements/detail/679632054236743106) |
| Tools | Unreal Engine 4 (as of 2019), with access to its source code, and an editor of the studio's own inside it, where noise and placement are wired as a graph | [Unreal Engine, 2019](https://www.unrealengine.com/spotlights/how-system-era-softworks-leveraged-ue4-to-create-astroneer-s-wonderful-universe), [Game Developer, 2018](https://www.gamedeveloper.com/design/devs-weigh-in-on-the-best-ways-to-use-but-not-abuse-procedural-generation) |

## Adopted references

- `7` [What Astroneer's devs learned while leaving Early Access](https://www.gamedeveloper.com/design/what-i-astroneer-i-s-devs-learned-while-leaving-early-access) (Bryant Francis, Game Developer, 1 April 2019) (Developer: co-founder Brendan Wilson in his own words, excerpts from a stream): density, marching cubes, what happens when a player digs, and what a generated world can't prepare. **Start here.**
- `7` [Devs weigh in on the best ways to use (but not abuse) procedural generation](https://www.gamedeveloper.com/design/devs-weigh-in-on-the-best-ways-to-use-but-not-abuse-procedural-generation) (Game Developer, 12 March 2018) (Developer: interview with engineer Zabir Hoque, among others): why the first tool was thrown away, and how a graph for voxels replaced it.
- `7` [How System Era Softworks leveraged UE4 to create Astroneer's wonderful universe](https://www.unrealengine.com/spotlights/how-system-era-softworks-leveraged-ue4-to-create-astroneer-s-wonderful-universe) (Jimmy Thang, Unreal Engine, 12 June 2019) (Developer: interview with engineer Sam Wolpert and creative director Adam Bromell): the old and the new generator side by side.
- `6` [Half Of A Planet, New Minerals, The Goonies - SES Vlog 032](https://www.youtube.com/watch?v=3qwptlfZTes) (System Era, autumn 2018, video) (Developer; read as machine-made captions): a planet cut in half in the editor, layer by layer.
- `6` [Patch 1.43.2](https://steamcommunity.com/games/361420/announcements/detail/679632054236743106) (System Era, Steam, 12 August 2026) (Developer: patch notes): why some planets lacked an object that a mission needs, and how the repair reaches old saves.
- `5` [Custom Games Update](https://steamcommunity.com/games/361420/announcements/detail/3685682069234949597) (System Era, Steam, 13 July 2023) (Developer: patch notes): which numbers of the generator players may change.
- `5` [SES Vlog 007: Terrain 2.0 - Volcanoes, Water & More](https://www.youtube.com/watch?v=JtvuK7UK730) (System Era, July 2017, video) (Developer; read as machine-made captions): the first prototype, a volcano on an island.
- `5` [Inspired Space: Inside the Development of Astroneer](https://www.unrealengine.com/developer-interviews/inspired-space-inside-the-development-of-astroneer) (Brian Rowe, Unreal Engine, 28 May 2016) (Developer: interview with the four founders): the first generator, before early access.
- `4` [Glitchwalkers DLC, New Planet Details, Field Trips - SES Vlog 039](https://www.youtube.com/watch?v=XO5cawLjjXI) (System Era, 2024, video) (Developer; read as machine-made captions): why a second new world was dropped.
- `4` [Voxels are in vogue among indie developers](https://techcrunch.com/2016/09/22/voxels-are-in-vogue-among-indie-developers/) (TechCrunch, 22 September 2016) (Developer: short interview with co-founder Jacob Liechty): why voxels, and why "soft" ones.

## How it works

The demo builds a planet in the way that the makers describe, with formulas and sizes of its own: a ball of numbers, then hills, a volcano, a bridge, caves and plants. In step 7 you dig, down to the core if you like:

<div class="demo" data-demo="a-planet-is-a-number-for-every-point" data-step="3" data-steps="1-8" markdown>

[Interactive demo: a planet is a number for every point, steps 1 to 8](../../demos/a-planet-is-a-number-for-every-point.html#step=3&steps=1-8)

</div>

The steps describe the generator since version 1.0. The sources tell the parts, not the order, so from step 3 on the order is this page's choice.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Wire a planet as a graph.** The studio builds each planet in an editor inside Unreal. Nodes for noise and for placing objects are joined to a graph. It is translated to machine code at once while somebody edits, so that the change shows live. For the finished game it is translated beforehand, for speed | [Rules as a graph, turned into fast code](../../general/taxonomy.md#TAX-58) | Developer (told in 2018 and 2019) | [Game Developer, 2018](https://www.gamedeveloper.com/design/devs-weigh-in-on-the-best-ways-to-use-but-not-abuse-procedural-generation), [Unreal Engine, 2019](https://www.unrealengine.com/spotlights/how-system-era-softworks-leveraged-ue4-to-create-astroneer-s-wonderful-universe) |
| 2 | **Make a new save.** It gets newly generated planets. Since version 1.28 of July 2023 the player can set a seed for each planet first. How the seed enters the graph isn't told | [A seed that players can share](../../general/randomness.md#SEED-12) | Developer (1.28, 1.43) | [Custom Games, 2023](https://steamcommunity.com/games/361420/announcements/detail/3685682069234949597), [1.43.2](https://steamcommunity.com/games/361420/announcements/detail/679632054236743106) |
| 3 | **Find places for special objects.** While the save is made, the game looks for spots for probes, wrecks, ports and other POIs. Each kind has demands of its own on the place. Since 1.43.2 a search that fails lowers the demands and goes on until it finds a spot | [Conditions that give way in order](../../general/taxonomy.md#TAX-62) | Developer (1.43) | [1.43.2](https://steamcommunity.com/games/361420/announcements/detail/679632054236743106) |
| 4 | **Split the surface into biomes.** A few layers on top of the noise keep the biomes apart. The Exotic Moon, a test planet shown before 1.0, had three. Each biome has a weight, which players can change since 1.28 | [Biomes](../../specific/terrain/README.md) | Developer (1.0, 1.28; one planet before 1.0) | [Unreal Engine, 2019](https://www.unrealengine.com/spotlights/how-system-era-softworks-leveraged-ue4-to-create-astroneer-s-wonderful-universe), [Vlog 032](https://www.youtube.com/watch?v=3qwptlfZTes), [Custom Games, 2023](https://steamcommunity.com/games/361420/announcements/detail/3685682069234949597) |
| 5 | **Stack more layers below.** On the Exotic Moon the crust had about three layers of caves, then came the mantle and the core. The builder treats each like a surface: "subterranean biomes", with their own plants and resources. Further down, the caverns open up, and the ground may be harder to dig | [Caves that grow with depth](../../specific/caves/README.md#CAVE-2) | Developer (one planet before 1.0) | [Vlog 032](https://www.youtube.com/watch?v=3qwptlfZTes) |
| 6 | **Work out a density for each voxel** from layered noise functions. A positive number means ground, a negative one air. The functions don't need to know the neighbouring parts of the planet. In 2018 Hoque named two kinds of noise, Perlin and billow, mixed by hand after tests with players | [Density functions](../../general/density-functions.md#DENS-1) | Developer (told in 2018 and 2019) | [Game Developer, 2019](https://www.gamedeveloper.com/design/what-i-astroneer-i-s-devs-learned-while-leaving-early-access), [Unreal Engine, 2019](https://www.unrealengine.com/spotlights/how-system-era-softworks-leveraged-ue4-to-create-astroneer-s-wonderful-universe), [Game Developer, 2018](https://www.gamedeveloper.com/design/devs-weigh-in-on-the-best-ways-to-use-but-not-abuse-procedural-generation) |
| 7 | **Turn the voxels into a surface.** Marching cubes lays a skin of triangles where the density changes its sign. The same step gives the shape against which things collide. It runs piece by piece, on one chunk of the ground at a time | [Marching cubes](../../specific/meshes/README.md#MESH-2) | Developer (told in 2019) | [Game Developer, 2019](https://www.gamedeveloper.com/design/what-i-astroneer-i-s-devs-learned-while-leaving-early-access) |
| 8 | **Add plants, rocks and resources** on the fly. The graph gives each voxel a probability for objects as well as its ground. Hoque calls a talk on [Horizon Zero Dawn](../horizon-zero-dawn/README.md) "a huge influence", but here it is done in 3D. Unreal's system for foliage makes the large numbers possible | [From densities to plants](../../specific/vegetation/README.md#VEG-7) | Developer (told in 2018 and 2019) | [Game Developer, 2018](https://www.gamedeveloper.com/design/devs-weigh-in-on-the-best-ways-to-use-but-not-abuse-procedural-generation), [Unreal Engine, 2019](https://www.unrealengine.com/spotlights/how-system-era-softworks-leveraged-ue4-to-create-astroneer-s-wonderful-universe), [Vlog 032](https://www.youtube.com/watch?v=3qwptlfZTes) |
| 9 | **Show distant ground more coarsely.** Since 1.7 of November 2019 an item in Creative Mode keeps the ground around it at the finest level, so that large sculptures can be seen from afar. No more than 7 work at once | [Coarser blocks far away](../../specific/meshes/README.md#MESH-21) | Developer (2017, 1.7) | [Vlog 007](https://www.youtube.com/watch?v=JtvuK7UK730), [Creative Update, 2019](https://steamcommunity.com/games/361420/announcements/detail/2550655293412918362) |
| 10 | **Let the players dig.** The tool adds to the density or takes from it, and the game builds only the chunks nearby again. It doesn't have to look at the old triangles | [Rebuild only what an edit touches](../../specific/meshes/README.md#MESH-20) | Developer (told in 2019) | [Game Developer, 2019](https://www.gamedeveloper.com/design/what-i-astroneer-i-s-devs-learned-while-leaving-early-access) |
| 11 | **Save it, and share it.** Changes to the ground are saved with the game. In a shared game the guests' computers made the land themselves in 2017, or a patch couldn't have stopped them from "generating different terrain than the Host" (this page's reading) | Not told. For a common way see [`DENS-1`](../../general/density-functions.md#DENS-1) | Developer (Patch 196, 1.0.4) | [1.0.4](https://steamcommunity.com/games/361420/announcements/detail/1753492327000345652), [Patch 196](https://steamcommunity.com/games/361420/announcements/detail/1437063363251116989) |

**What the sources don't say.** They give no formulas, no size of a voxel or a chunk, and no number of layers for the finished planets. They don't tell how a border between biomes is blended, how a deposit gets its size, or how dug ground is stored and sent. For the missing objects of step 3 they say "very rare", without a number ([1.43.2](https://steamcommunity.com/games/361420/announcements/detail/679632054236743106)).

### Two generators

The first generator served through early access, while the second was built beside it from 2017 on. Since December 2026 owners of the game on Steam can also start the early access version of October 2017 ([Anniversary Update](https://steamcommunity.com/games/361420/announcements/detail/706665705156641299)), so both generators can be played.

| | Early access, from 2016 | Since version 1.0, 2019 | Source |
| --- | --- | --- | --- |
| How a planet is described | A tree of objects with settings. Hoque calls it a "stack of modifiers" that change a ball one after the other | A graph of noise functions | [Unreal Engine, 2019](https://www.unrealengine.com/spotlights/how-system-era-softworks-leveraged-ue4-to-create-astroneer-s-wonderful-universe), [Game Developer, 2018](https://www.gamedeveloper.com/design/devs-weigh-in-on-the-best-ways-to-use-but-not-abuse-procedural-generation) |
| When it is made | The entire planet while the game loads | On the fly, piece by piece | [Unreal Engine, 2019](https://www.unrealengine.com/spotlights/how-system-era-softworks-leveraged-ue4-to-create-astroneer-s-wonderful-universe) |
| Mountains | "The same mountains all over again", pressed in "like a stamp" and mashed together | Each comes from noise, "within a set of rules" | [Vlog 032](https://www.youtube.com/watch?v=3qwptlfZTes) |
| Caves | One layer by Wilson's account, two by the video diary. Little else could be done "easily" | Layers with contents down to the core | [Game Developer, 2019](https://www.gamedeveloper.com/design/what-i-astroneer-i-s-devs-learned-while-leaving-early-access), [Vlog 032](https://www.youtube.com/watch?v=3qwptlfZTes) |
| Plants and rocks | Few, "sparsely populated". More would have made loading too slow | "Far more" of them | [Unreal Engine, 2019](https://www.unrealengine.com/spotlights/how-system-era-softworks-leveraged-ue4-to-create-astroneer-s-wonderful-universe) |
| A new kind of land | Work on the tool itself each time, and sometimes a new modifier | A new graph, if the shape can be written as a function | [Game Developer, 2018](https://www.gamedeveloper.com/design/devs-weigh-in-on-the-best-ways-to-use-but-not-abuse-procedural-generation) |
| Updates | Hard to do without breaking saves | The rules can change without breaking them, says Wilson. The notes below show limits | [Game Developer, 2019](https://www.gamedeveloper.com/design/what-i-astroneer-i-s-devs-learned-while-leaving-early-access) |

In 2017 the studio hoped above all for speed, which would also allow more players in one game ([Patch 199](https://steamcommunity.com/games/361420/announcements/detail/2401962215193178879)). The table shows where the old system was slow, and what else it couldn't do. To know the ground at any one place, the old system needed the whole tree of objects. So a richer planet meant a longer wait ([Unreal Engine, 2019](https://www.unrealengine.com/spotlights/how-system-era-softworks-leveraged-ue4-to-create-astroneer-s-wonderful-universe)). And each modifier had its place built in. The one that dug tunnels couldn't be turned round to make a bridge above the ground, unless somebody wrote a new modifier for just that ([Game Developer, 2018](https://www.gamedeveloper.com/design/devs-weigh-in-on-the-best-ways-to-use-but-not-abuse-procedural-generation)).

The first prototype shows the new way of thinking. The volcano of July 2017 is a cone with a ball cut out of it, and noise laid over it. Its place and the crater's can follow a noise function or a random one. So the team can ask for a planet with many volcanoes, a few or none. The island stood in water, but that was only a test ([Vlog 007](https://www.youtube.com/watch?v=JtvuK7UK730)).

### Noise doesn't promise anything

A noise function answers one question: what is here? It can't tell whether a suitable place exists anywhere on the planet. For grass that doesn't matter. For an object that a mission needs, it does. (The explanation is this page's; the studio describes only the search and its failure.) The patch notes return to this for five years:

| Version | What was missing | What was done | Source |
| --- | --- | --- | --- |
| 1.20, June 2021 | Some players had no spot to land on the planet Glacio | At least 12 spots instead of 1, and one more biome in which they may lie | [Jet Powered Update](https://steamcommunity.com/games/361420/announcements/detail/3013452606352713231) |
| 1.24, March 2022 | Landing zones without any ground below them | "Much less likely" now | [Controls Update](https://steamcommunity.com/games/361420/announcements/detail/3117060763980345506) |
| 1.26, September 2022 | Objects of the vehicle mission "sometimes fail to spawn" | Listed as known | [1.26](https://steamcommunity.com/games/361420/announcements/detail/5303574338925515506) |
| 1.43.2, August 2026 | In rare cases, nine kinds of POI, storms included, could find no viable place | Demands are lowered step by step until a place is found | [1.43.2](https://steamcommunity.com/games/361420/announcements/detail/679632054236743106) |
| 1.44.4, September 2026 | In new saves since update 43, two kinds of large structure lacked the hard ground below them | Repaired. Storms also keep off the Gateway Chambers in new saves | [1.44.4](https://steamcommunity.com/games/361420/announcements/detail/698775523599320122) |

Until 2026 the makers saw two ways out when a search failed: leave the object out, or load for ever. "Failing to place an item is better than sitting on the loading screen forever", they write ([1.43.2](https://steamcommunity.com/games/361420/announcements/detail/679632054236743106)). Lowering the demands is the third way.

The repair also reaches old saves, because it sits in the core of the generator. The game adds a POI only where a save has fewer than it should, and tries not to put it on top of what players have built. Storms appear in new places ([1.43.2](https://steamcommunity.com/games/361420/announcements/detail/679632054236743106)).

### Cracks in the ground

| When | What went wrong | Source |
| --- | --- | --- |
| February 2017 | A race condition (work whose order isn't fixed) sometimes made strange terrain (repaired in Patch 125) | [Patch 125](https://steamcommunity.com/games/361420/announcements/detail/630905083618673606) |
| May 2017 | Seams in shared games, or after loading a save (repaired in Patch 158) | [Patch 158](https://steamcommunity.com/games/361420/announcements/detail/1306452257547519247) |
| July 2017 | Guests got other land than the host. The generator also gave varying results, with seams around the landing zone (repaired in Patch 196) | [Patch 196](https://steamcommunity.com/games/361420/announcements/detail/1437063363251116989) |
| July 2018 | New kinds of POI made seams in old saves. The notes promise an end to this with Terrain 2.0 | [0.9.0](https://steamcommunity.com/games/361420/announcements/detail/1703932717942462969) |
| March 2019 | Guests saw seams where the host had dug near deposits (several repairs in 1.0.9) | [1.0.9](https://steamcommunity.com/games/361420/announcements/detail/1817670802671125301) |
| May 2019 | Seams between biomes whose ground differs in hardness (repaired in 1.1). Those that players had already uncovered may stay | [1.1](https://steamcommunity.com/games/361420/announcements/detail/1625147622796850607) |
| November 2019 | The land of host and guests got out of step (repaired in 1.7). The repair itself would "most likely" leave marks on dug ground in old saves | [Creative Update](https://steamcommunity.com/games/361420/announcements/detail/2550655293412918362) |
| July 2025 | Host and guests sometimes see different land in the same place. A known fault in 1.34.47; loading again usually helps | [July 2025](https://steamcommunity.com/games/361420/announcements/detail/518594755730342021) |

Most of these faults have one thing in common, by this page's reading: the same place was worked out twice, and the results differed. Twice can mean on two computers, before and after loading, or in two versions of the game.

The demo below lets two children dig in the same sand dune, each on their own computer, and tries such faults one by one. The way of sharing is the demo's own, because the studio doesn't tell its method. It also shows a fault of another kind: a chunk that isn't drawn again after a dig in its neighbour. All numbers agree then, only the picture is old, and loading mends it. That would fit the note of July 2025, that loading again usually helps ([July 2025](https://steamcommunity.com/games/361420/announcements/detail/518594755730342021)), but the studio doesn't name the cause.

<div class="demo" data-demo="two-people-one-dune" data-step="6" data-steps="2-9" markdown>

[Interactive demo: Two people, one dune, steps 2 to 9](../../demos/two-people-one-dune.html#step=6&steps=2-9)

</div>

### The knobs that players get

Since July 2023 a new save can be a Custom Game. Each planet then has settings for gravity, wind and seed. Each biome, cave layers included, has a weight, and a frequency each for POIs, decorators, puzzles, resources and snail shells. A whole set of settings gets a number that friends can type in ([Custom Games, 2023](https://steamcommunity.com/games/361420/announcements/detail/3685682069234949597)).

The studio chose freedom over safety: "we opted to give you options rather than limit them". The notes warn that some settings can slow the game down or make a save impossible to finish ([Custom Games, 2023](https://steamcommunity.com/games/361420/announcements/detail/3685682069234949597)). Two later notes show what that means:

- With decorators set to 0 in the caves of Calidor, shells stopped appearing too, although snail shells have a setting of their own. A known fault in December 2023 ([1.29.61](https://steamcommunity.com/games/361420/announcements/detail/3889483908337013238)).
- In July 2026 the upper limit of some biome settings was lowered, because saves beyond it could crash while loading ([1.42.3](https://steamcommunity.com/games/361420/announcements/detail/686385098423010970)).

### What people still do by hand

- **Landmarks.** Handmade pieces break up the generated land, so that it seems less random. Each has an "area of influence" that reaches into the land around it ([Game Developer, 2018](https://www.gamedeveloper.com/design/devs-weigh-in-on-the-best-ways-to-use-but-not-abuse-procedural-generation)).
- **A gentle start.** As Hoque told it in 2018, the land around the first landing has only rolling hills and gentle slopes. Cliffs, caves and mountains come further out, and other planets use the noise in harder ways ([Game Developer, 2018](https://www.gamedeveloper.com/design/devs-weigh-in-on-the-best-ways-to-use-but-not-abuse-procedural-generation)). The rule is [`TERR-13`](../../specific/terrain/README.md#TERR-13).
- **Testing.** For the expansion Glitchwalkers of 2024 the team planned a moon beside the new planet, and dropped it. There was time to build it, says the project lead. But somebody would have had to run around a whole second world and test its resources, placements and seams, and the team preferred to polish one ([Vlog 039](https://www.youtube.com/watch?v=XO5cawLjjXI)).
- **The next game.** STARSEEKER: Astroneer Expeditions, out since 11 June 2026, uses voxels again ([Game Rant, 2025](https://gamerant.com/starseeker-astroneer-expeditions-co-op-interview/), [June 2026](https://steamcommunity.com/games/361420/announcements/detail/615450776305664974)). Its first planet, Tephra, is "carefully crafted" and "not procedurally generated as we've done before" ([October 2025](https://steamcommunity.com/games/361420/announcements/detail/501711331410315397)). No source found gives the reason.

## Family

What came before and after, as far as sources say, with what each one changed in how it makes its content. The table is data from [lineage.csv](../lineage.csv), shown with the other families on [Families of games](../families.md):

<!-- lineage:horizon-zero-dawn -->

| Game | Year | Descends from | What it changed in generation | Evidence | Source |
| --- | --- | --- | --- | --- | --- |
| [Horizon Zero Dawn](../horizon-zero-dawn/README.md) | 2017 | — | The first of this family: hand-made plants and rocks placed around the player during play, from density maps that artists describe with networks of logic | Developer | [van Muijden, speaker notes](https://www.slideshare.net/slideshow/gpubased-procedural-placement-in-horizon-zero-dawn/72897079) |
| Astroneer | 2019 | Horizon Zero Dawn (influence) | The idea of artists' graphs that give a probability for each object, carried from a map to three dimensions: each voxel of a planet gets its ground and its objects from one graph | Developer | [Game Developer, 2018](https://www.gamedeveloper.com/design/devs-weigh-in-on-the-best-ways-to-use-but-not-abuse-procedural-generation) |
| Horizon Forbidden West | 2022 | Horizon Zero Dawn (sequel) | A higher density of assets. A placement system still places most of the plants, often in batches of hundreds, and a new way of texturing draws them; no source found describes changes to the logic itself | Developer | [McLaren, Adventures with Deferred Texturing](https://media.gdcvault.com/GDC+2022/Speaker+Slides/AdventuresWithDeferred_McLaren_James.pdf) |

<!-- /lineage:horizon-zero-dawn -->

## Versions

| Version | What changed in generation | Source |
| --- | --- | --- |
| Before early access, May 2016 | Biomes designed by artists and picked "semi-randomly"; plants, minerals and features placed at random (Developer) | [Unreal Engine, 2016](https://www.unrealengine.com/developer-interviews/inspired-space-inside-the-development-of-astroneer) |
| Patch 196, July 2017 | The volcano island is finished as a prototype of Terrain 2.0; players still get the first generator (Developer) | [Patch 196](https://steamcommunity.com/games/361420/announcements/detail/1437063363251116989) |
| Patch 199, August 2017 | Work on carrying the prototype over to round planets (Developer) | [Patch 199](https://steamcommunity.com/games/361420/announcements/detail/2401962215193178879) |
| Excavation Update, October 2017 | Terrain 2.0 runs in the engine and can be dug; the tools for authors come next (Developer) | [October 2017](https://steamcommunity.com/games/361420/announcements/detail/1462966762716946947) |
| Research Update, December 2017 | The engineers begin to hand the new system over to the artists (Developer) | [December 2017](https://steamcommunity.com/games/361420/announcements/detail/2502178086850446320) |
| 0.10.5, November 2018 | One unfinished planet of the new system as a public test, with a fixed seed, so that everybody could walk on the same land and tell others about places (Developer) | [0.10.5](https://steamcommunity.com/games/361420/announcements/detail/1716330301599620916) |
| 1.0, February 2019 | Seven new planets, made with the new generator. Saves from 0.10.5 can't be used (Developer) | [0.10.5](https://steamcommunity.com/games/361420/announcements/detail/1716330301599620916), [Unreal Engine, 2019](https://www.unrealengine.com/spotlights/how-system-era-softworks-leveraged-ue4-to-create-astroneer-s-wonderful-universe) |
| 1.28, July 2023 | Seeds and settings for each planet and biome (Developer) | [Custom Games, 2023](https://steamcommunity.com/games/361420/announcements/detail/3685682069234949597) |
| Glitchwalkers, November 2024 | Aeoluz, the largest planet so far, with 8 new biomes and reworked caves (Developer) | [November 2024](https://steamcommunity.com/games/361420/announcements/detail/4447961970261360687) |
| 1.43.2, August 2026 | The search for a POI's place goes on until it succeeds, in old saves as well (Developer) | [1.43.2](https://steamcommunity.com/games/361420/announcements/detail/679632054236743106) |

## Lessons

What other generators can learn from this one. Lessons that no rule covers yet name the page they belong to.

| Lesson | Related rules | Source |
| --- | --- | --- |
| List the few things that every world must contain, and search for their places when the world is made. If the search fails, lower the demands step by step instead of leaving the thing out. Then look at the new places too: here the ground under two structures had to be repaired a month later | [`TAX-62`](../../general/taxonomy.md#TAX-62), [`TAX-1`](../../general/taxonomy.md#TAX-1) | [1.43.2](https://steamcommunity.com/games/361420/announcements/detail/679632054236743106), [1.44.4](https://steamcommunity.com/games/361420/announcements/detail/698775523599320122) |
| When you repair such a fault, repair the worlds in play as well: count what each should have, add only what is missing, and keep off what players have built | [`TAX-68`](../../general/taxonomy.md#TAX-68) | [1.43.2](https://steamcommunity.com/games/361420/announcements/detail/679632054236743106) |
| If one place can only be worked out with the whole planet in memory, every plant you add makes the loading longer. Functions that need no neighbours take that limit away | [`DENS-1`](../../general/density-functions.md#DENS-1), [`TAX-3`](../../general/taxonomy.md#TAX-3) | [Unreal Engine, 2019](https://www.unrealengine.com/spotlights/how-system-era-softworks-leveraged-ue4-to-create-astroneer-s-wonderful-universe) |
| Don't build into a tool where its result belongs. A tunnel that can only be dug below ground can't become a bridge. Small functions that artists wire together can be used in places nobody planned | [Density functions](../../general/density-functions.md): no rule yet | [Game Developer, 2018](https://www.gamedeveloper.com/design/devs-weigh-in-on-the-best-ways-to-use-but-not-abuse-procedural-generation) |
| Let the generator and the players change the same data. If both write densities, one step turns the result into a surface, and digging costs only the chunks it touches | [`MESH-1`](../../specific/meshes/README.md#MESH-1), [`MESH-20`](../../specific/meshes/README.md#MESH-20) | [Game Developer, 2019](https://www.gamedeveloper.com/design/what-i-astroneer-i-s-devs-learned-while-leaving-early-access) |
| If several computers work out the same land, compare their results, and do it again after digging and after loading. This studio repaired differences between host and guests in 2017 and 2019 and listed one again in 2025 | [`SEED-26`](../../general/randomness.md#SEED-26), [`SEED-19`](../../general/randomness.md#SEED-19) | [Patch 196](https://steamcommunity.com/games/361420/announcements/detail/1437063363251116989), [Creative Update](https://steamcommunity.com/games/361420/announcements/detail/2550655293412918362), [July 2025](https://steamcommunity.com/games/361420/announcements/detail/518594755730342021) |
| Before you hand a setting to players, try it at 0 and at its largest value, alone. At one end something else may vanish, at the other the save may no longer load | [`TAX-57`](../../general/taxonomy.md#TAX-57), [`TAX-52`](../../general/taxonomy.md#TAX-52) | [1.29.61](https://steamcommunity.com/games/361420/announcements/detail/3889483908337013238), [1.42.3](https://steamcommunity.com/games/361420/announcements/detail/686385098423010970) |
| A generated world saves the building, not the testing. Before you promise another planet, count the days that people need to walk over it | [`TAX-5`](../../general/taxonomy.md#TAX-5) | [Vlog 039](https://www.youtube.com/watch?v=XO5cawLjjXI) |
