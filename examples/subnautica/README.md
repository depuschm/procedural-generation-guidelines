# Subnautica: a generated sea that became one sea for everybody

Subnautica is a game about surviving on an alien planet that is nearly all ocean. The player crash-lands, dives, gathers minerals, builds a base and submarines, and works out what happened there. It's made by Unknown Worlds. Early access began on 16 December 2014 ([Unknown Worlds, December 2014](https://unknownworlds.com/en/news/subnautica-early-access-released)), and version 1.0 came out on 23 January 2018 ([Steam, Subnautica](https://store.steampowered.com/app/264710/Subnautica/)). Below Zero followed in May 2021 ([Steam, Below Zero](https://store.steampowered.com/app/848450/Subnautica_Below_Zero/)). Subnautica 2 has been in early access since 14 May 2026 ([Steam, Subnautica 2](https://store.steampowered.com/app/1962700/Subnautica_2/)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

The makers began with a generator and gave it up in 2014, before anybody could buy the game. Since then all players dive in the same sea. Only a few things are still left to chance: where one starts, and where some of the finds lie. This page asks what was generated, why that ended, and what the little bit of chance that stayed is worth to somebody who plays a second time. In short:

- **Two ways of generating failed, for different reasons.** Pieces of 16 metres, put together by lot, made flat land. Land from formulas felt less special than places made by hand, and the two didn't go together ([SteveRock, June 2014](https://forums.unknownworlds.com/discussion/134904/prefab-areas-the-move-away-from-procedural-generation), [Unknown Worlds, August 2014](https://unknownworlds.com/en/news/friday-subnautica-dev-blog)).
- **The cheapest lot fooled many players.** Each new game starts at another place, and many thought that the whole sea was generated ([Cleveland, GDC 2019](https://www.youtube.com/watch?v=7R-x9NSBS2Y)).
- **Years later the studio tried again, with minerals.** For Subnautica 2 a tool was to deal them out anew in every game. That lot was dropped. If "the titanium is like 3 ft to the left", nobody notices ([Duck, Unreal Fest 2026](https://www.youtube.com/watch?v=AalP65lrtpo)).
- **What counts is how many looks a player must take again.** In [our model](#what-does-a-lot-give-back) a new start gives back nothing of the search, and new places for whole areas hardly anything. Eight fixed places for each rare thing, made by hand and drawn by lot, still give back most of it in the tenth game, as long as nobody publishes a list and nothing shows that a place is empty.

A note on evidence. Nearly everything here comes from the makers: their blog, their forum, which is closed but can still be read, two talks and a launch stream. We read the talks and the stream as captions made by a machine, without the pictures, and those of the stream break off before its end. Posts by players are marked Observed. Nothing comes from the game's files. The studio itself has published how its land is stored, and only that text is used here. People of the forum keep the names that they use there. SteveRock did the terrain technology, and Flayra is the director Charlie Cleveland ([Cleveland, October 2014](https://unknownworlds.com/en/news/subnautica-earliest-access-state-game)).

Related pages: [Project Zomboid](../project-zomboid/README.md) fills a map drawn by hand anew for each game. [Astroneer](../astroneer/README.md) also keeps its land as a volume, and players may dig there. [Barotrauma](../barotrauma/README.md) generates an ocean of caves for every trip. [A Link to the Past Randomizer](../alttpr/README.md) leaves a finished world as it is and deals out only the finds.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Unknown Worlds. Early access on 16 December 2014, version 1.0 on 23 January 2018. Below Zero 2021, Subnautica 2 in early access since 2026 | [Unknown Worlds, December 2014](https://unknownworlds.com/en/news/subnautica-early-access-released), [Steam, Subnautica](https://store.steampowered.com/app/264710/Subnautica/), [Steam, Below Zero](https://store.steampowered.com/app/848450/Subnautica_Below_Zero/), [Steam, Subnautica 2](https://store.steampowered.com/app/1962700/Subnautica_2/) |
| Generates | Until 2014 the sea floor and its caves ([terrain](../../specific/terrain/README.md), [caves](../../specific/caves/README.md)). In the finished game the places of resources and of some finds ([items](../../specific/items/README.md)). In the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers) that is game space first, game bits later (this page's sorting) | [Unknown Worlds, January 2014](https://unknownworlds.com/en/news/subnautica-concept-art-cave-thing), [Launch stream, January 2018](https://www.youtube.com/watch?v=QdDkVg6pELQ) |
| When | The land once, by people. The start with every new game | [Launch stream, January 2018](https://www.youtube.com/watch?v=QdDkVg6pELQ), [Cleveland, GDC 2019](https://www.youtube.com/watch?v=7R-x9NSBS2Y) |
| Seed | None that players see, as far as we found | [Our search](#what-the-sources-dont-say) |
| Approach | Made by hand, with chance for what lies in it. Offline for the land ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes), the terms are this page's) | [Squeal Like a Pig, November 2014](https://steamcommunity.com/app/264710/discussions/0/620696522132523981) |

## Adopted references

- `7` [Prefab areas (the move away from procedural generation)](https://forums.unknownworlds.com/discussion/134904/prefab-areas-the-move-away-from-procedural-generation) (forum, with answers by SteveRock, June 2014; Developer): what went wrong with pieces, and why a new start is the cheaper lot. **Start here.**
- `7` [Lessons Learned from Building a Very Large Open World Game in UE5](https://www.youtube.com/watch?v=AalP65lrtpo) (Sam Duck, Unreal Fest Chicago 2026, video; Developer): two tools that place minerals by rule, what each cost, and what became of them.
- `7` [Terrain data format](https://unknownworlds.com/en/news/terrain-data-format) (Unknown Worlds, July 2017; Official data): how the land is stored, down to the byte.
- `6` [Friday Subnautica dev blog](https://unknownworlds.com/en/news/friday-subnautica-dev-blog) (Unknown Worlds, August 2014; Developer): the announcement that the generator is gone.
- `6` [No More TERRAFORMER & DIGGING?!](https://forums.unknownworlds.com/discussion/142291/no-more-terraformer-digging) (forum, with answers by Flayra, May 2016; Developer): why players may no longer dig.
- `6` [Steve's Dev-Stream-of-Consciousness](https://forums.unknownworlds.com/discussion/134753/steves-dev-stream-of-consciousness) (SteveRock, May to September 2014; Developer): how cells become a smooth floor, and what that costs.
- `6` [Subnautica Launch Livestream](https://www.youtube.com/watch?v=QdDkVg6pELQ) (Unknown Worlds, January 2018, video; Developer): the lead level designer on generated land and on dealing out resources, one of the lead programmers on loading a volume.
- `6` [The Design of Subnautica](https://www.youtube.com/watch?v=7R-x9NSBS2Y) (Charlie Cleveland, GDC 2019, video; Developer): the start by lot, the shape of the map, the edge of the world.
- `5` [New loot system and tech tree design](https://unknownworlds.com/en/news/new-loot-system-tech-tree-design) (Unknown Worlds, February 2015; Developer): why each material got one place of its own.

## From a generator to one sea

| When | What happened | Source |
| --- | --- | --- |
| November 2013 | SteveRock names the goal: "an interesting place to explore", beyond "what most people expect from a procedurally generated world" (Developer) | [SteveRock, November 2013](https://forums.unknownworlds.com/discussion/133187/level-design) |
| January 2014 | A generator makes land with caves in it. Areas that artists have built in advance are planned beside it (Developer) | [Unknown Worlds, January 2014](https://unknownworlds.com/en/news/subnautica-concept-art-cave-thing) |
| February 2014 | The studio gives the generator away as the Subnautica Terrain Test, "a tool that allows you to use the technology we are developing for Subnautica to generate your own procedural underwater terrain" (Developer) | [Unknown Worlds, February 2014](https://unknownworlds.com/en/news/subnautica-terrain-test-released) |
| Some time before June 2014 | The world is laid "for a while" from pieces of 16 metres, at random. For a show in April 2014 a program makes the cliffs (Developer) | [SteveRock, June 2014](https://forums.unknownworlds.com/discussion/134904/prefab-areas-the-move-away-from-procedural-generation), [Unknown Worlds, April 2014](https://unknownworlds.com/en/news/subnautica-pre-alpha-screenshots-continued) |
| June 2014 | SteveRock explains to disappointed players why people now build the areas (Developer) | [SteveRock, June 2014](https://forums.unknownworlds.com/discussion/134904/prefab-areas-the-move-away-from-procedural-generation), [SteveRock, on the Destructoid interview, June 2014](https://forums.unknownworlds.com/discussion/134899/destructoid-takes-a-dive-subnautica) |
| August 2014 | The blog: "We shifted away from a procedural, randomized world and have decided on a hand-crafted one", after months of trying (Developer) | [Unknown Worlds, August 2014](https://unknownworlds.com/en/news/friday-subnautica-dev-blog) |

The makers give these reasons:

- **Pieces must fit, and fitting makes them flat.** With 16-metre pieces "everything was looking very flat", because the edges have to line up. Tricks against that became "unwieldy" for the level designers ([SteveRock, June 2014](https://forums.unknownworlds.com/discussion/134904/prefab-areas-the-move-away-from-procedural-generation)).
- **Larger pieces shut out what is larger still.** Pieces of 200 to 400 metres, as a player proposed, give more control. But then there's no "Grand Canyon" and no huge lava tunnel overhead, and the edges must still be blended ([SteveRock, June 2014](https://forums.unknownworlds.com/discussion/134904/prefab-areas-the-move-away-from-procedural-generation)).
- **People see through it.** Pieces by lot are "not very interesting once players figure out what it's doing" ([SteveRock, June 2014](https://forums.unknownworlds.com/discussion/134904/prefab-areas-the-move-away-from-procedural-generation)). The lead level designer said the same of both ways, formulas and pieces, in 2018: "it's quite clear that it's procedural" ([Launch stream, January 2018](https://www.youtube.com/watch?v=QdDkVg6pELQ)).
- **Generated and hand-made didn't mix.** Generated areas "generally felt less special than hand-crafted areas, and those two never played well together" ([Unknown Worlds, August 2014](https://unknownworlds.com/en/news/friday-subnautica-dev-blog)).
- **The team had other hands.** A player proposed rules for each kind of area. That could be "a full time job", SteveRock answered, and it needs computing time on the player's machine: "we don't have that many programmers. We do have 3 level designers though" ([SteveRock, on the Destructoid interview, June 2014](https://forums.unknownworlds.com/discussion/134899/destructoid-takes-a-dive-subnautica)). A developer who signs as Squeal Like a Pig adds that a strong world generator would have cost "many of the large and important gameplay features" ([Squeal Like a Pig, November 2014](https://steamcommunity.com/app/264710/discussions/0/620696522132523981)).

**Why flat?** The posts don't say which heights the edges of those pieces had. In the next demo a beaver lays a garden from pieces of one metre, and we changed one thing at a time. It's the one height of all edges that makes the land flat, not the lot and not the small size. Two places eight metres apart differ by 6 cm then, and by 98 cm in land that is as steep and was never cut into pieces. If pieces may be lifted until their edges fit, the same lot makes large hills (30 cm), but nobody can say beforehand where. In a sea that may not do, if anything in a piece hangs on its depth. A canyon needs edges that let it through, at any size of the pieces, and somebody who lays its way first.

<div class="demo" data-demo="flat-says-the-heron" data-step="5" data-steps="2-7" markdown>

[Interactive demo: Flat, says the heron, steps 2 to 7](../../demos/flat-says-the-heron.html#step=5&steps=2-7)

</div>

Two sentences of that June look ahead. Is it worth it "just to re-arrange large areas? Not really convinced of that. It's much simpler for us to, for example, just randomize the player's start position each time" ([SteveRock, June 2014](https://forums.unknownworlds.com/discussion/134904/prefab-areas-the-move-away-from-procedural-generation)). That's what the game does.

## How the finished sea works

No source gives the whole of it, and the order is partly this page's. The steps are about the first game.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Shape the land by hand.** The world is "entirely constructed out of voxels", small cells of space. The team sculpted it inside the Unity editor, with "their own level-building tools" | [A volume, not a height map](../../specific/terrain/README.md#TERR-1) | Developer (technical director Max McGuire and Unity, 2021 or later) | [Unity, case study](https://create.unity.com/creating-the-undersea-world-of-subnautica-case-study) |
| 2 | **Lead down.** The map is "almost like a pyramid". One starts near the top, and whoever swims on in any direction gets deeper, to what matters | [Danger by distance](../../specific/terrain/README.md#TERR-13) | Developer (March 2019) | [Cleveland, GDC 2019](https://www.youtube.com/watch?v=7R-x9NSBS2Y) |
| 3 | **End in nothing.** At the edge the floor drops into an abyss, and large creatures wait there. Cliffs and invisible walls were thought about and left out | [Lower the edge](../../specific/terrain/README.md#TERR-6) | Developer (March 2019) | [Cleveland, GDC 2019](https://www.youtube.com/watch?v=7R-x9NSBS2Y) |
| 4 | **Store it.** Each cell of 1 m³ holds a material and its distance to the surface. Cubes of 32 m are stored as octrees, trees that split a cube into eight. A cube full of rock is a single node. 125 of them make a batch of 160 m | [Distances in a grid](../../general/density-functions.md) | Official data (July 2017) | [Unknown Worlds, July 2017](https://unknownworlds.com/en/news/terrain-data-format) |
| 5 | **Turn cells into a surface.** In 2014 with dual marching cubes, one round of finer faces and one of smoothing. In 2017 the studio names Dual Contouring | [Choice of the surface method](../../specific/meshes/README.md#MESH-2) | Developer (August 2014), Official data (July 2017) | [SteveRock, May to September 2014](https://forums.unknownworlds.com/discussion/134753/steves-dev-stream-of-consciousness), [Unknown Worlds, July 2017](https://unknownworlds.com/en/news/terrain-data-format) |
| 6 | **Make it coarser far away.** Rings of growing cells around the player, then a program that takes triangles away but leaves the borders of each block alone, so that the blocks meet | [Lock the borders](../../specific/meshes/README.md#MESH-19) | Developer (2014, during development) | [SteveRock, May to September 2014](https://forums.unknownworlds.com/discussion/134753/steves-dev-stream-of-consciousness) |
| 7 | **Set how much of each thing there is.** Level designers choose for resources and plants "at what rate and density" they appear. For limestone, say, they change the numbers and press a button. A tool then acts as if a player opened every batch, and shows all the limestone of the world | [Rates as data](../../specific/items/README.md#ITEM-7) | Developer (January 2018) | [Launch stream, January 2018](https://www.youtube.com/watch?v=QdDkVg6pELQ) |
| 8 | **Give each material its place.** Since February 2015 most kinds lie "primarily in one and only one place", so that players know where to go. What is inside a chunk of rock stayed random | [Places that can be read](../../specific/items/README.md#ITEM-23) | Developer (February 2015) | [Unknown Worlds, February 2015](https://unknownworlds.com/en/news/new-loot-system-tech-tree-design) |
| 9 | **Draw the finds.** Fragments of machines, which are scanned to learn a plan, lie in known places. Which kind lies in which of them can differ from game to game. Some are fixed | [Slots filled by lot](../../specific/dungeons/README.md#DUNG-22) | Observed (February 2018) | [Forum, on fragments by lot, February 2018](https://steamcommunity.com/app/264710/discussions/0/1700541698690643632/), [Forum, on resources and fragments, February 2018](https://steamcommunity.com/app/264710/discussions/0/2860219962093351023/) |
| 10 | **Draw the start.** A new game begins at a random spot in the middle of the map. The escape pod always faces the wreck of the big spaceship | A start by lot | Developer (March 2019) | [Cleveland, GDC 2019](https://www.youtube.com/watch?v=7R-x9NSBS2Y) |
| 11 | **Let life come back.** Creatures return after they were killed, since May 2016. One can fish an area empty, and it fills again. Whether minerals return is disputed among players | [Refill what was taken](../../specific/ecosystems-and-economies/README.md#ECO-15) | Developer (May 2016, January 2018), Observed (February 2018) | [Unknown Worlds, May 2016](https://unknownworlds.com/en/news/machinery-update-released), [Launch stream, January 2018](https://www.youtube.com/watch?v=QdDkVg6pELQ), [Forum, on what comes back, February 2018](https://steamcommunity.com/app/264710/discussions/0/2860219962101071581/) |

**How large it is.** The box is 4,096 by 4,096 metres wide and 3,200 high, 160 of them above the water ([Unknown Worlds, July 2017](https://unknownworlds.com/en/news/terrain-data-format)). That's 54 billion cells. At four bytes each they would fill 215 gigabytes (our sum). In August 2014, with less in each cell, the tree took "usually under 50mb"; for how much land isn't said ([SteveRock, May to September 2014](https://forums.unknownworlds.com/discussion/134753/steves-dev-stream-of-consciousness)).

**What a volume costs.** Open worlds often have a height map, one of the lead programmers said at the launch, and that makes it easy to show the near in detail and the far coarsely. With caves everywhere that was no option, and a volume is "an order of magnitude harder" to load while the player swims ([Launch stream, January 2018](https://www.youtube.com/watch?v=QdDkVg6pELQ)). In return the floor looks good "up close and from all angles", in a game where one swims "with your face in the sand" ([SteveRock, May to September 2014](https://forums.unknownworlds.com/discussion/134753/steves-dev-stream-of-consciousness)).

**Who decided on the land.** Cleveland, who designed the game, left the talks about the world. Art, level design and rules had been waiting for each other. So artists and level designers made the world that they loved, "and I had to fit the gameplay to the world" ([Cleveland, GDC 2019](https://www.youtube.com/watch?v=7R-x9NSBS2Y)).

## Digging, in and out again

For two years players could change the sea floor. The technology was built for it: SteveRock made the surfaces on the player's computer, and not in advance, "so we can support terrain modding" ([SteveRock, May to September 2014](https://forums.unknownworlds.com/discussion/134753/steves-dev-stream-of-consciousness)). In November 2014 the blog found digging so addictive "that it must be illegal" ([Unknown Worlds, 13 November 2014](https://unknownworlds.com/en/news/dev-update-2)). In January 2015 came the terraformer, a tool that takes up ground and puts it down elsewhere ([Unknown Worlds, January 2015](https://unknownworlds.com/en/news/subnautica-update-8-released)).

In May 2016 it was missing in the version for the Xbox One. Flayra gave two kinds of reasons. Every change "had to be saved out when you swam away", which was slow. And digging "breaks the feel of the world" and "works against the idea of gating, because you can just dig your way anywhere" ([Flayra, May 2016](https://forums.unknownworlds.com/discussion/142291/no-more-terraformer-digging)). On the PC it went in January 2017, and bases no longer cut into the rock ([Forum, on digging after 24 January 2017](https://forums.unknownworlds.com/discussion/147614/question-about-terrain-deformation-after-24th-january), [Forum, on terrain deformation, February 2017](https://forums.unknownworlds.com/discussion/148084/terrain-deformation), Observed). One player there speaks of a save of 3 gigabytes. When the plan was new, SpacedInvader found that it "would be a strange absence", with so much advanced technology in the story ([Forum, on removing the terraformer, January 2016](https://forums.unknownworlds.com/discussion/140191/removing-the-terraformer), Observed).

So for two years the surfaces were worked out during play for the sake of something that the finished game doesn't have. For the volume itself the caves are reason enough.

## Subnautica 2: the same question again, with minerals

The sequel left the volume behind: "we chose not to use voxels in Subnautica 2 like the predecessors", says the level designer Artyom O'Rielly. The world is built from models. O'Rielly calls it "entirely handcrafted": a plan on paper, blocks and cylinders to test size and depth, then rocks and plants made for the area ([Unknown Worlds, June 2025, video](https://www.youtube.com/watch?v=xyG963F4q-8)). The programmer Sam Duck puts it more carefully: "none of this is procedurally generated at runtime", but there are some procedural tools, for instance to scatter models, to lay cliffs along a line and to make the roots of a tree ([Duck, Unreal Fest 2026](https://www.youtube.com/watch?v=AalP65lrtpo)).

The minerals were to be different in every game, "so that when you played the game the next time, they wouldn't all be in the same spot". Duck tells what became of that ([Duck, Unreal Fest 2026](https://www.youtube.com/watch?v=AalP65lrtpo)):

| Try | How it worked | What went wrong | Source |
| --- | --- | --- | --- |
| 1 | From one spot in open water the tool felt its way through all the water of the map with rays, and marked places on every surface it met. Rules said which mineral fits where. The lot was drawn during play | Up to a couple of hours for a large region, by hand after each change. Nobody saw the result before play, and minerals spoiled the look of finished places. Players "didn't really get much from this" | [Duck, Unreal Fest 2026](https://www.youtube.com/watch?v=AalP65lrtpo) |
| 2 | No lot during play. The map was cut into cells of 1 metre, the rules ran only on cells that fit, and the result was baked into the level, at night on a machine of its own | From 15 to 20 seconds it grew to 20 or 30 minutes. Faults came in overnight. It took hours to mark where minerals may lie, "which meant we ended up just placing resources manually in the map" | [Duck, Unreal Fest 2026](https://www.youtube.com/watch?v=AalP65lrtpo) |

"So you take months of work, put it in trash", Duck sums up. The talk also says that the game shipped "with that system" and that it works well. So it isn't clear how much of the minerals in the first release came from the tool and how much from people ([Duck, Unreal Fest 2026](https://www.youtube.com/watch?v=AalP65lrtpo)). Eight days after the release an update added silver, because players couldn't find any ([Unknown Worlds, May 2026](https://unknownworlds.com/en/news/subnautica-2-ea1-hotfix-2), [GamesRadar+, May 2026](https://www.gamesradar.com/games/survival/subnautica-2-adding-better-callouts-for-silver-in-first-patch-as-players-struggle-to-find-any/)).

## What does a lot give back?

So the studio has three answers to one question: what should change for somebody who comes back to a sea made by hand? Re-arranging areas isn't worth it. A new start is cheap, and many took the sea for generated. Moved titanium goes unnoticed. The sources give no counts, so we built a toy to see what each of them gives back, and what else would.

A sea of 64 by 64 cells is divided into 16 areas. Eight things that a player needs lie in eight of them. The player sees two cells far, in the sea's usual haze, and swims one cell per step. A **newcomer** knows nothing and always goes to the nearest place not yet seen. It takes 787 steps to find all eight. Somebody who knows every place needs 155. The difference is the search. The table says how much of it is left in the second game, in parts of 100. The player forgets nothing. A dash means that we didn't ask.

| What changes for the second game | Players who know the rule | Players who aren't told | Source |
| --- | --- | --- | --- |
| Nothing | 0 | 0 | [our model](#how-our-numbers-were-made) |
| The start, and one must first find a landmark | 3 | – | [our model](#how-our-numbers-were-made) |
| Each thing, by up to 2 cells (still in sight) | 0 | 0 | [our model](#how-our-numbers-were-made) |
| Each thing, by up to 4 cells | 4 | 5 | [our model](#how-our-numbers-were-made) |
| Each thing, by up to 8 cells | 18 | 30 | [our model](#how-our-numbers-were-made) |
| Each thing, by up to 12 cells | 36 | 113 | [our model](#how-our-numbers-were-made) |
| Each thing, to any cell of its own area | 20 | 103 | [our model](#how-our-numbers-were-made) |
| The 16 areas change places, and any corner of one tells which it is | 4 | – | [our model](#how-our-numbers-were-made) |
| The same, but only the middle of an area tells it | 20 | – | [our model](#how-our-numbers-were-made) |
| One thing, to any cell of the sea, while seven stay | 41 | – | [our model](#how-our-numbers-were-made) |
| All things, to any cell of the sea | 100 | 150 | [our model](#how-our-numbers-were-made) |

**Duck is right about the titanium.** As long as a thing stays in sight of its old place, nothing of the search comes back. In the toy the first limit is how far one can see. A second one, where half of the search is back, lies at about 16 cells here. It follows the gap between two things more than the haze ([demo](../../demos/the-walrus-has-been-here-before.html#step=4)).

**One thing far beats all things a little.** If a single thing lies anywhere and seven stay, 41 of 100 are back. If all eight move by up to 4 cells, it's 4. The search ends with the last thing, and for one that is missing a player must look through everything that wasn't on the way.

**SteveRock's doubt holds, too, if areas can be recognised.** We had expected that new places for the 16 areas would give back a quarter of the search. It was 4 in 100. One look at a corner settles where a whole area is. If only a landmark in its middle tells it, it's 20.

**A new start gives back nothing.** Only somebody who must first find a landmark loses a little. What it changes is the first view. Somebody who stopped the first game after 100 steps has seen 16 in 100 cells of the sea. In 39 of 100 second games this player finds nothing known in the first view. After a first game of 800 steps, with nearly all seen, that happens in fewer than 1 in 100 ([our model](#how-our-numbers-were-made)). So the lot for the start works on people who have seen little. That fits what Cleveland tells: players believed in a new world, and could replay it "maybe a couple times" ([Cleveland, GDC 2019](https://www.youtube.com/watch?v=7R-x9NSBS2Y)).

**Not being told can be worse than being new.** From about 10 to 12 cells on, players who trust their memory need longer than a newcomer. They go to the old place, circle around it, and only then look elsewhere. When that begins to hurt depends on how far they circle, which is our guess. The more things move, the more a game should say so.

In the next demo a walrus comes back each summer to a foggy bay of 32 by 32 cells, where a puffin has hidden eight things. Other numbers come out than in our larger sea, but the ways stand in the same order.

<div class="demo" data-demo="the-walrus-has-been-here-before" data-step="5" data-steps="2-7" markdown>

[Interactive demo: The walrus has been here before, steps 2 to 7](../../demos/the-walrus-has-been-here-before.html#step=5&steps=2-7)

</div>

### A few places made by hand

A thing needn't move to just any spot. Say each has a few fixed places, spread over the whole sea, and a lot picks one for each game. People can build these places, so nothing lies where it looks wrong. How long does it take until a player has learned them?

| Places for each thing | Game 2 | Game 5 | Game 10 | Game 20 | With a list of all places | Source |
| --- | --- | --- | --- | --- | --- | --- |
| 2 | 82 | 21 | 4 | 3 | 3 | [our model](#how-our-numbers-were-made) |
| 4 | 94 | 67 | 26 | 9 | 8 | [our model](#how-our-numbers-were-made) |
| 8 | 97 | 87 | 64 | 33 | 15 | [our model](#how-our-numbers-were-made) |
| 16 | 99 | 95 | 86 | 66 | 24 | [our model](#how-our-numbers-were-made) |

- **Eight places are nearly as good as any place, at first, if an empty one leaves no trace.** In the second game 97 of 100 parts of the search are back, and in the tenth still 64 ([our model](#how-our-numbers-were-made)). This player notes only where a thing was found. Our first version didn't say so, and it matters. A player who knows an empty place again when it comes into sight has seen most of the 64 places in the first game. For this one 45 are left in the second game, 29 in the fifth and 25 in the tenth ([demo](../../demos/the-walrus-has-been-here-before.html#step=9)).
- **A list from other players ends it at once.** With 8 places the search falls to 15, in the second game as in the twentieth ([our model](#how-our-numbers-were-made)). A sea generated anew for each game has no such list, unless players share its seed. A lot over hand-made places does, and players tell each other to look it up ([Forum, on fragments by lot, February 2018](https://steamcommunity.com/app/264710/discussions/0/1700541698690643632/), Observed).
- **Not where it lay before.** If the lot never repeats a place until all were used, 8 places give the full search for 8 games, and after that 15 ([our model](#how-our-numbers-were-made)). But a program can only do this if it keeps a note outside the single save.
- **A readable sea has less to give back.** If players know the area of each thing, they search there first, and at most 20 in 100 can come back, however the lot falls ([our model](#how-our-numbers-were-made)). That's the price of step 8, where each material got a place of its own so that nobody searches in vain.
- **For common things none of this matters.** With one of each kind in the sea, a newcomer needs 770 steps and somebody who knows all places 140. With 16 of each it's 101 against 38, with 64 it's 27 against 20 ([our model](#how-our-numbers-were-made)). A lot is worth its price for the few rare things.

The next demo shows it for the smaller bay, with huts that the walrus remembers, sees or has on a list from a friend. Dummies that are never used help to hide the empty huts, but it takes many: with 64 huts in use and 64 more, 75 of 100 are left in the second summer in place of 60.

<div class="demo" data-demo="the-walrus-has-been-here-before" data-step="9" data-steps="8-10" markdown>

[Interactive demo: The walrus has been here before, steps 8 to 10](../../demos/the-walrus-has-been-here-before.html#step=9&steps=8-10)

</div>

What can the program know? The place that it drew, the haze, and the number of places. It can't know whether the player has read a list or remembers the last game. And our numbers count steps, not joy. A long search can also be the reason why somebody stops.

## What players said

- **On the start by lot.** In June 2018 Thomas Croft insists that every new game is different: "just the terrain changes". Demolition414 answers: "its exactly the same every time. you just start a different part of the starting area" ([Forum, on replaying, June 2018](https://steamcommunity.com/app/264710/discussions/0/1694923613863400649/), Observed). So Cleveland's story has a witness.
- **On coming back.** "With each new game, it just gets easier and easier....nearly a chore", writes Harry82, who wants the finds dealt anew. Tarkannen thinks that returning players unlock things too quickly ([Forum, on fragments, September 2016](https://forums.unknownworlds.com/discussion/145475/thoughts-on-fragment-randomizaiton), Observed). Khanwolf, in the eighth game, disagrees: "you wont remember the spots anyway. you will just remember the crazy fear" ([Forum, on the static world, February 2016](https://steamcommunity.com/app/264710/discussions/0/412446890552065921/), Observed).
- **On bad luck.** Jhonny G found about 30 fragments for the arms of a machine, and only one of the drill arm that was wanted ([Forum, on fragments by lot, February 2018](https://steamcommunity.com/app/264710/discussions/0/1700541698690643632/)). ImHelping had a whole submarine in five minutes and writes: "Even if you have the whole map memorized, luck often matters more than skill" ([Forum, on resources and fragments, February 2018](https://steamcommunity.com/app/264710/discussions/0/2860219962093351023/), both Observed).
- **On one sea instead of many.** Andy Kelly found in Subnautica what they had wanted from No Man's Sky, and prefers "one, or a handful, of interesting, hand-crafted planets" ([Kelly, PC Gamer, January 2018](https://www.pcgamer.com/subnautica-gave-me-the-experience-i-wanted-from-no-mans-sky/)). Robert Yang, who writes about level design, names a price of the dark. Since the game has no map, its designers usually have to put the important wrecks in the middle of each region, "and then just pray you see it" ([Yang, February 2018](https://www.blog.radiator.debacle.us/2018/02/mapping-sea-floors-of-subnautica.html)).

## What the sources don't say

We found nothing on the following: what the first generator computed, beyond caves and cliffs; whether anything of its land is left in the finished sea; how the tools for the volume look, and whether they roughen or erode a slope by themselves; by which rules plants are strewn, beyond a rate and a density; how light depends on depth; how large the start area is and how the lot is drawn; how many places a fragment has, how the lot weighs them, and whether a game makes sure that all needed fragments exist; how large the sea of Below Zero is and what is drawn in it; how the minerals in Subnautica 2 lie now. We found no seed that a player could read or type in.

## Versions

| Version | What changed in generation | Source |
| --- | --- | --- |
| Terrain Test (February 2014) | The generator as a tool for everybody | [Unknown Worlds, February 2014](https://unknownworlds.com/en/news/subnautica-terrain-test-released) |
| Before early access (summer 2014) | Generated land out, areas by level designers in | [Unknown Worlds, August 2014](https://unknownworlds.com/en/news/friday-subnautica-dev-blog) |
| Early access (December 2014) | One sea for all, still with holes. A developer calls it "just a fraction" of what is planned | [Squeal Like a Pig, November 2014](https://steamcommunity.com/app/264710/discussions/0/620696522132523981) |
| Update 8 (January 2015) | Saving, and the terraformer | [Unknown Worlds, January 2015](https://unknownworlds.com/en/news/subnautica-update-8-released) |
| Experimental version (February 2015) | New loot system, with one main place for each material | [Unknown Worlds, February 2015](https://unknownworlds.com/en/news/new-loot-system-tech-tree-design) |
| Machinery Update (May 2016) | Creatures come back after they were killed | [Unknown Worlds, May 2016](https://unknownworlds.com/en/news/machinery-update-released) |
| Xbox One (May 2016), PC (January 2017) | No more digging | [Flayra, May 2016](https://forums.unknownworlds.com/discussion/142291/no-more-terraformer-digging), [Forum, on digging after 24 January 2017](https://forums.unknownworlds.com/discussion/147614/question-about-terrain-deformation-after-24th-january) |
| Subnautica 2 (May 2026) | Models in place of a volume. Hand-placed, about 3 by 1.5 km so far, with 100,000 objects | [Duck, Unreal Fest 2026](https://www.youtube.com/watch?v=AalP65lrtpo), [Unknown Worlds, June 2025, video](https://www.youtube.com/watch?v=xyG963F4q-8) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Compare the generator early with a place made by hand, and stop when the gap stays. The makers tried for months, and stopped before the first sale | [`TAX-65`](../../general/taxonomy.md#TAX-65), [`TAX-20`](../../general/taxonomy.md#TAX-20) | [Unknown Worlds, August 2014](https://unknownworlds.com/en/news/friday-subnautica-dev-blog) |
| Count your people. Three level designers and few programmers are a reason for work by hand | [`TAX-82`](../../general/taxonomy.md#TAX-82) | [SteveRock, on the Destructoid interview, June 2014](https://forums.unknownworlds.com/discussion/134899/destructoid-takes-a-dive-subnautica) |
| If pieces must line up at the edges, look at what that does to the land. Large forms need a height that is handed on from piece to piece. If they should stand in a certain place, they need a plan | [`CONS-2`](../../general/constraint-solving.md#CONS-2) | [SteveRock, June 2014](https://forums.unknownworlds.com/discussion/134904/prefab-areas-the-move-away-from-procedural-generation) |
| Before you deal out finds anew in every game, ask what a player would notice. Compare the distance moved with how far one can see | Close to it: [`TAX-57`](../../general/taxonomy.md#TAX-57), test what each setting changes | [Duck, Unreal Fest 2026](https://www.youtube.com/watch?v=AalP65lrtpo), [our model](#what-does-a-lot-give-back) |
| For players who come back, spread the lot over a few separate places for each rare thing, let nothing show that a place is empty, and expect that lists will go round | [`DUNG-22`](../../specific/dungeons/README.md#DUNG-22), [`TAX-17`](../../general/taxonomy.md#TAX-17), [`TAX-27`](../../general/taxonomy.md#TAX-27) | [Our model](#a-few-places-made-by-hand) |
| Decide between a sea that can be read and one that surprises. Signs help the first game and shorten the second | [`ITEM-23`](../../specific/items/README.md#ITEM-23), [`TAX-66`](../../general/taxonomy.md#TAX-66) | [Unknown Worlds, February 2015](https://unknownworlds.com/en/news/new-loot-system-tech-tree-design), [our model](#a-few-places-made-by-hand) |
| Before players may dig, count what each change costs to save, and what digging does to the ways that you have closed | [`TAX-96`](../../general/taxonomy.md#TAX-96) | [Flayra, May 2016](https://forums.unknownworlds.com/discussion/142291/no-more-terraformer-digging) |
| If a tool places things by rule, show the result in the editor, over the whole world, before anybody plays. Count its upkeep, too | Close to it: [`TAX-60`](../../general/taxonomy.md#TAX-60), test a design as it changes, and [`TAX-94`](../../general/taxonomy.md#TAX-94) | [Launch stream, January 2018](https://www.youtube.com/watch?v=QdDkVg6pELQ), [Duck, Unreal Fest 2026](https://www.youtube.com/watch?v=AalP65lrtpo) |

## How our numbers were made

**The sea.** It has 64 × 64 cells and 16 square areas of 16 × 16. Eight areas are drawn by lot, and in each a cell for one thing. The start is a cell drawn from the middle square of 16 × 16 cells. A step goes to one of the eight neighbours of a cell. The player sees all cells up to two columns and two rows away, the start included, and nothing blocks the view.

**The rules of the player.** Before each step: (1) Take what lies in the cell; the game is over with the eighth thing. (2) If a thing still needed has been seen, go there, the nearest first. (3) Else, if there are unseen cells on the player's list, go to the nearest of these. (4) Else go to the nearest unseen cell of the sea. Distance is the larger of the two differences in columns and rows, and one goes diagonally first. Among equals a lot decides. A target is kept until it has been seen, or something needed comes into sight, or the list changes.

**What is on the list.** For a newcomer nothing. For somebody who knows everything the eight true cells. For players who know the rule every cell where a needed thing can be: the square around its old place, cut off at the edge of the sea, or its area. The old cell belongs to them, and each has the same chance. If areas change places, it's the thing's cell inside each position whose area hasn't been recognised. A position is recognised when any of its cells is seen, or only its middle one. For the landmark row the player starts as a newcomer and gets the list when the middle cell of any area is seen. In the table of fixed places the list holds the places where the player has found this thing before, and after that rule 4 applies. The places are drawn from the whole sea, and so are the copies of common things, of which the player needs one of each kind.

**Players who aren't told** go to the old places, the nearest first, and stand on them. If the thing isn't in sight there, they look at the unseen cells around the old place, up to 8 cells away: those nearest to it first, among these the nearest to the player, then by lot. Then comes the next old place. When none is left, rule 4 applies. The 8 cells are our guess, and they decide where the last column jumps. With 4 cells in place of 8, things that move by up to 8 cells give 93 in place of 30. With 16 cells, things that move by up to 12 give 72 in place of 113, and a sea dealt anew gives 228 in place of 150.

**What is counted.** Steps. "Left" is the steps of the returning player minus those of one who knows everything, divided by the same difference for a newcomer, all three in the same second game. Each number of the first table rests on 20,000 seas, each of the second on 2,500. The first can be off by one, the second by two. For the first view a newcomer without anything to find swims 100 or 800 steps, 5,000 times, and we look whether the first view from a second start in the middle square holds a cell that was seen.

**Does it hang on our settings?** We repeated the first table with sight 1 and 4, with 4 and 16 things, with a sea of 32 or 128 cells and areas to match, with areas of 8 and 32 cells, with starts from the whole sea, and with a player who prefers the step that shows most. In all of them a thing that stays in sight gave back 2 or less, and re-arranged areas gave back less if any corner tells them than if only the middle does. The other numbers move. With 64 small areas, new places for them give back 17 and 43 in place of 4 and 20. A thing that can lie anywhere in its area gives 3 if there are 64 areas, and 65 if there are four.

**Checks.** A second program in another language, written from the rules above, works on whole maps and keeps no counts between steps. In 600 seas for each number of both tables it gave the same within chance. For one thing the way of somebody who knows it can be worked out exactly: 21.96 steps, and the program says 21.96. On seas of 5 × 5 and 6 × 6 cells with sight 1, a third program went through every lot of a newcomer: 3.420 and 5.220 steps, against 3.424 and 5.223 in 300,000 games each. **Two errors of ours.** At first, players who weren't told looked at the old place from afar and then swam off by lot, which gave 74 in place of 5 for things up to 4 cells away. And for the new start we had first compared only games of the same length, which made it look better than it is.

**What the toy can't show.** Its sea is flat. Real players forget, use a compass, dread the dark and run out of air. A sea with ups and downs has fewer ways, and caves hide things that are near. So the numbers say how the ways compare, not how long a dive takes.
