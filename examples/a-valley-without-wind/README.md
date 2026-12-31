# A Valley Without Wind: an endless world, and a sequel that went back to hand-made pieces

A Valley Without Wind is an action and adventure game seen from the side, for PC. Players run, jump and cast spells through caves, buildings and open land in a world that never ends. Arcen Games released it in April 2012 ([Steam](https://store.steampowered.com/app/209330/A_Valley_Without_Wind/)). The sequel followed ten months later, in February 2013 ([Steam](https://store.steampowered.com/app/228320/A_Valley_Without_Wind_2/)). Its worlds have an end, and its land is put together from pieces that people drew ([Park, September 2012](https://christophermpark.blogspot.com/2012/09/a-valley-without-wind-2-full-sequel.html)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

A handful of people wanted a world without end. That asks for a generator. They also wanted a game in which one jumps, and there a gap that is one step too wide stops everything. The lead developer, Chris Park, wrote about it as it went, including what was thrown away. So this page is less about one finished generator than about a search that took two years.

- **No method lasted long.** In the open land hand-made maps replaced recipes, and seven weeks later digging programs replaced the maps. A generator for buildings with 52 steps of cleaning up was dropped a month after it had been presented ([below](#what-was-tried-and-given-up)).
- **The dropped generator had a test for its ways. For the released one we found none.** Seen from above, a search found the rooms that couldn't be reached, and cut doors. Seen from the side, the player got help instead: ledges, planks, a spell for high jumps ([below](#is-there-a-way-through)).
- **A ledge in nine places of ten isn't a way out in nine caves of ten.** In a small model of ours it is so in four of ten. One plank in the player's bag closes more than half of the gap. A search that adds the missing ledges closes all of it, and needs one or two of them ([below](#what-is-a-ledge-in-nine-places-of-ten-worth)).
- **Part of the sameness was a bug.** The first release had hundreds of hand-made rooms and showed only dozens of them ([below](#why-it-looked-alike)).
- **The sequel pleased the press and lost the players.** That is what Park says, and two of three counts agree ([below](#the-sequel-changes-its-mind)).

**Terms.** A *chunk* is one area in which the player can walk about, such as one cave or one stretch of land. A *region* is one square of the world map and holds many chunks. The studio calls every building and every system of caves a *dungeon*. *Seeding* here means that the program puts things into a place. A *slice* is the sequel's word for a hand-made piece of land.

**A note on evidence.** What we know about the method comes from Chris Park, who wrote much of the generator and also drew many of the pictures. So Park speaks first-hand, but on a blog that was also there to win players. Most posts are from 2011, before the release, and describe a game that changed every few weeks. Each row therefore names its date. Two interviews look back, one of early 2013 and one of 2015. Independent are Noel Berry, whose recipe for caves the game took over, and the reviewers. The studio's own website, wiki and forum bar automated readers, so we haven't read the release notes. Nothing here comes from the game's files. Numbers of our own are marked, and [explained at the end](#how-our-model-was-made).

Related pages: [Terraria](../terraria/README.md) and [Starbound](../starbound/README.md) also show a generated world from the side, but there players can dig. [Spelunky](../spelunky/README.md) draws a safe path first. [Cloudberry Kingdom](../cloudberry-kingdom/README.md) lets a program play each level. [Chasm](../chasm/README.md) and [Magicmaker](../magicmaker/README.md) check where the player can go. The page on [platformer levels](../../specific/platformer-levels/README.md) compares such methods.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Arcen Games. A Valley Without Wind on 24 April 2012, A Valley Without Wind 2 on 18 February 2013. Each comes with the other (Developer) | [Steam, first game](https://store.steampowered.com/app/209330/A_Valley_Without_Wind/), [Steam, second game](https://store.steampowered.com/app/228320/A_Valley_Without_Wind_2/) |
| Team | One artist, Park, at "about half-time", who also programmed and designed. A second programmer and designer, Keith. Others for music, press work and maps (Developer, February and May 2011). For the sequel an outside studio drew the art, at one point with 23 artists (Developer, January 2013) | [Park, February 2011](https://christophermpark.blogspot.com/2011/02/massive-content-generation-techniques.html), [May 2011](https://christophermpark.blogspot.com/2011/05/valley-without-wind-pre-alpha-10.html), [January 2013](https://christophermpark.blogspot.com/2013/01/valley-2-and-shattered-haven-plans-and.html) |
| Generates | World map, open land, caves, the plan and the contents of buildings. Game space and game bits in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers) (Developer) | [Park, June 2011](https://christophermpark.blogspot.com/2011/06/valley-without-wind-alpha-12-side-view.html), [September 2011](https://christophermpark.blogspot.com/2011/09/avww-update-windstorms-fast-travel.html) |
| When | First game: at "the absolute last possible moment", when somebody goes there. Sequel: the whole world at the start (Developer) | [Park, August 2011](https://christophermpark.blogspot.com/2011/08/valley-without-wind-13-beta-gameplay.html), [September 2012](https://christophermpark.blogspot.com/2012/09/a-valley-without-wind-2-full-sequel.html) |
| Seed | The early generator for buildings gave the same plan for the same seed, style and floor. We found no source on a seed for whole worlds (Developer, May 2011) | [Park, interior generator](https://christophermpark.blogspot.com/2011/05/avww-interior-generator-technical.html) |
| Approach | Many small random steps inside one another, some fed by people and some not. No test of the finished chunk is mentioned for either game ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes)) (Developer) | [Park, April 2011](https://christophermpark.blogspot.com/2011/04/q-in-what-ways-is-valley-without-wind.html), [June 2012](https://christophermpark.blogspot.com/2012/06/reflections-on-valley-without-winds.html) |

## Adopted references

- `7` [AVWW Interior Generator (Technical Overview)](https://christophermpark.blogspot.com/2011/05/avww-interior-generator-technical.html) (Chris Park, May 2011; Developer): a generator for floor plans, step by step, with the reasons against two other methods. It was made for the view from above, which was given up a month later. **Start here.**
- `6` ["The Process"-Footnotes: An interview with Chris Park of Arcen Games](https://videogametourism.at/content/process-footnotes-interview-chris-park-arcen-games/) (Christof Zurschmitten, held in 2013, published in January 2014; Developer interview): both games in hindsight, just before the second came out.
- `6` [A Valley Without Wind Alpha #12](https://christophermpark.blogspot.com/2011/06/valley-without-wind-alpha-12-side-view.html) (Chris Park, June 2011, title shortened; Developer): what the change to the side view did to caves, jumps and buildings.
- `6` [Reflections On A Valley Without Wind's Transformation From 1.0 to 1.1](https://christophermpark.blogspot.com/2012/06/reflections-on-valley-without-winds.html) (Chris Park, June 2012; Developer): what players said about the first release, and the bug that hid most rooms.
- `6` [A Valley Without Wind 2 - a full sequel](https://christophermpark.blogspot.com/2012/09/a-valley-without-wind-2-full-sequel.html) (Chris Park, September 2012, title shortened; Developer): the plan for the sequel, five months before its release.
- `6` [Procedural Generation - The Caves](https://noelberry.ca/posts/thecaves/) (Noel Berry, April 2011; Developer of another game): the recipe that the game's caves began with.
- `5` [A Valley Without Wind Pre-Alpha #10](https://christophermpark.blogspot.com/2011/05/valley-without-wind-pre-alpha-10.html) (Chris Park, May 2011, title shortened; Developer): hand-made maps with chance in them, for the view from above.
- `5` [A Valley Without Wind #14 - Beta Gameplay Footage Part Two](https://www.youtube.com/watch?v=TCbB7sf5KEI) (Chris Park, August 2011, video, 12 minutes, title shortened; Developer): the ledges in the caves, near the end.
- `5` [Developer Spotlight: An Interview With Chris Park From Arcen Games](https://gameverse.com/2015/07/16/developer-spotlight-an-interview-with-chris-park-from-arcen-games/) (Ben Pope, GameVerse, July 2015; Developer interview): two and a half years after the sequel, which game people play.
- `4` [Review: A Valley Without Wind (PC)](https://www.digitallydownloaded.net/2012/06/review-a-valley-without-wind-pc.html) (Digitally Downloaded, June 2012; Observed): the first release, before version 1.1, by somebody who looked closely at what repeats.

## How it works

These are the steps of the first game after the change to the side view, from June 2011 to version 1.1 of June 2012. No source gives the whole order, so the order is this page's: from the large to the small.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Lay out the world map.** Each square is a region of one kind, such as an icy wood. Kinds belong to families that spread over several squares, some of them rare. Within a family, single kinds are rare again | [Layers of chance](../../general/taxonomy.md) | Developer (February 2011; unchanged in June 2011) | [February 2011](https://christophermpark.blogspot.com/2011/02/multiplayer-world-map-regions-and.html), [June 2011](https://christophermpark.blogspot.com/2011/06/valley-without-wind-alpha-12-side-view.html) |
| 2 | **Wait.** A chunk is made when somebody walks into it, and then saved. So a new version of the game shows its new things in every room that nobody has entered, also in old worlds | [Generating on demand](../../general/taxonomy.md#TAX-3) | Developer (August 2011) | [August 2011](https://christophermpark.blogspot.com/2011/08/valley-without-wind-13-beta-gameplay.html) |
| 3 | **Give the region a row of surface chunks** with hills, buildings and holes in the ground. Some holes lead to chains of caves. In a few kinds of region the caves go down for ever | [Side-view terrain](../../specific/terrain/README.md) | Developer (June and August 2011) | [June 2011](https://christophermpark.blogspot.com/2011/06/valley-without-wind-alpha-12-side-view.html), [video #13](https://www.youtube.com/watch?v=BkZhmXw8rIw) |
| 4 | **Draw the plan of a dungeon** as a tree of rooms. Side passages, such as ventilation ducts, and second entrances add other ways. Some buildings have more than 1,000 rooms | [A tree with extra links](../../specific/dungeons/README.md#DUNG-7) | Developer (August 2011) | [August 2011, with comments](https://christophermpark.blogspot.com/2011/08/valley-without-wind-13-beta-gameplay.html) |
| 5 | **Dig the caves.** A digger wanders through solid ground and now and then "puts down a friend". Some ground can't be dug. A few numbers decide the look: full of stalactites under abandoned towns, big and round under deserts | [Diggers](../../general/agents.md) | Developer (June 2011, 2013) | [June 2011](https://christophermpark.blogspot.com/2011/06/valley-without-wind-alpha-12-side-view.html), [interview, 2013](https://videogametourism.at/content/process-footnotes-interview-chris-park-arcen-games/) |
| 6 | **Take a hand-made shape for each room of a building.** Staff and players drew them in a map editor. Forts and pyramids also get mazes that a program makes whole | [Hand-made rooms in a generated plan](../../specific/dungeons/README.md#DUNG-9) | Developer (September 2011) | [September 2011](https://christophermpark.blogspot.com/2011/09/avww-update-windstorms-fast-travel.html), [October 2011](https://christophermpark.blogspot.com/2011/10/more-reflections-after-month-of-valley.html) |
| 7 | **Fill the rooms** with doors, monsters and objects. Some are bombed out and hold nothing. Their doors say so with a sign | [Contents after the plan](../../specific/dungeons/README.md#DUNG-4) | Developer (September 2011) | [September 2011](https://christophermpark.blogspot.com/2011/09/avww-update-windstorms-fast-travel.html), [locales, September 2011](https://christophermpark.blogspot.com/2011/09/valley-without-wind-locales-and-enemies.html) |
| 8 | **Put ledges into caves and tunnels**, by chance, fewer the deeper one gets | [Is there a way through?](#is-there-a-way-through) | Developer (August and September 2011) | [Video #14](https://www.youtube.com/watch?v=TCbB7sf5KEI), [September 2011](https://christophermpark.blogspot.com/2011/09/avww-update-windstorms-fast-travel.html) |
| 9 | **Pour poisonous water into the pits** that nobody can climb out of. It kills most monsters in about 5 seconds and a healthy player in 60 | [Fluids in a step of their own](../../specific/caves/README.md#CAVE-8) | Developer (June 2011) | [June 2011](https://christophermpark.blogspot.com/2011/06/valley-without-wind-alpha-12-side-view.html) |
| 10 | **Make a few chunks special** (version 1.1). An *infestation* changes the rules of a single cave, for example with dangerous waterfalls. Before, most rules held for a whole region | [Rare outliers](../../general/taxonomy.md#TAX-23) | Developer (June 2012) | [June 2012](https://christophermpark.blogspot.com/2012/06/reflections-on-valley-without-winds.html) |

Step 9 has a side effect that the makers liked. Monsters come out of nests, fall from ledge to ledge and end in the water. So there are always some about, and they don't pile up at the bottom ([Park, June 2011](https://christophermpark.blogspot.com/2011/06/valley-without-wind-alpha-12-side-view.html)).

### Berry's caves

In April 2011 Noel Berry, who was making a small game with a brother, explained how its caves are dug ([The Caves](https://noelberry.ca/posts/thecaves/)). A digger starts in the middle of a grid of 400 × 300 cells. At each step it turns one neighbouring cell of rock into air and moves there. With a chance of about 8% it leaves a new digger behind. A digger with no rock around it stops. When 400 diggers have been made, the work ends. The result is "cluttered with horrible little bits of dirt everywhere", so a second pass removes single cells, thin strands and tiny islands.

Two months later Park named this post as the basis of the game's caves, "extended" so that they can break through rolling hills and form overhangs and floating islands ([June 2011](https://christophermpark.blogspot.com/2011/06/valley-without-wind-alpha-12-side-view.html)). Such a digger can't leave a closed pocket, because it always starts from open ground ([`WALK-2`](../../general/agents.md#WALK-2)). But that is a promise for somebody who flies. It says nothing about somebody who jumps.

## What was tried and given up

| When | For what | Who did what | Why it went | Source |
| --- | --- | --- | --- | --- |
| Until April 2011, seen from above | Open land | People wrote a *chunk script*, a broad recipe. The program followed it and put buildings and trees down | It felt "big and empty". The shortest way between two points "was always basically a line" | [May 2011](https://christophermpark.blogspot.com/2011/05/valley-without-wind-pre-alpha-10.html) |
| May 2011 | Open land | People drew maps of obstacles in an editor, with room for chance. Three maps in six variants gave "thousands of possible obstacle setups per individual map" | Not a failure. The view changed, and diggers "completely removed the need" for them | [May 2011](https://christophermpark.blogspot.com/2011/05/valley-without-wind-pre-alpha-10.html), [June 2011](https://christophermpark.blogspot.com/2011/06/valley-without-wind-alpha-12-side-view.html) |
| May 2011, only considered | Buildings | The same method, maps with variants | See below | [Interior generator](https://christophermpark.blogspot.com/2011/05/avww-interior-generator-technical.html) |
| May and June 2011 | Buildings | People wrote small room patterns. The program mixed them, cut doors and cleaned up | The view changed. That "invalidated most of the work" | [Interior generator](https://christophermpark.blogspot.com/2011/05/avww-interior-generator-technical.html), [June 2011](https://christophermpark.blogspot.com/2011/06/valley-without-wind-alpha-12-side-view.html) |
| From August 2011, seen from the side | Buildings | People drew whole rooms. The program chose, joined and filled them | Kept: still in use in version 1.1. Generated mazes were added by September | [Video #13](https://www.youtube.com/watch?v=BkZhmXw8rIw), [September 2011](https://christophermpark.blogspot.com/2011/09/avww-update-windstorms-fast-travel.html) |
| Sequel, 2013 | Everything | People drew a little over 3,000 slices. The program combines them | | [Interview, 2013](https://videogametourism.at/content/process-footnotes-interview-chris-park-arcen-games/) |

**Why the maps with variants weren't used for buildings.** Outside they worked well, because nature is "nice and blobby and organic", and nobody notices a stream in an odd place. Inside, people know what is right. When the first bathroom opens straight into the kitchen, "the jig is up". The outer shape was fixed as well, because each house was one finished picture. There were already about three dozen of them, all with different outlines. So the maps would have been much work and would still have looked alike ([Park, May 2011](https://christophermpark.blogspot.com/2011/05/avww-interior-generator-technical.html)).

**What came instead.** Park looked at roguelikes, but their dungeons float in black, empty space and don't fill a house. So a generator of its own was built in about a week. It took the idea of Jason LaPier, another developer, to write room patterns as small blocks of letters and to mix them row by row. The outline of the house, the doors and the stairs came first. The rooms were laid over them, and whatever clashed was cleaned up afterwards ([Park, May 2011](https://christophermpark.blogspot.com/2011/05/avww-interior-generator-technical.html)).

**The cleaning was the real work.** The rooms stood after a day or two, and Park thought that it was nearly done. Then came 22 steps on the provisional plan and 30 more on the final one, "another 2,000 lines of code that would be required for cleanup alone". But the cleaning also made variety: "a ton of room shapes emerging that were never in the base room templates" ([Park, May 2011](https://christophermpark.blogspot.com/2011/05/avww-interior-generator-technical.html)). By July there were about 60 steps, and the program was given away with its source code, because the game no longer needed it ([Park, July 2011](https://christophermpark.blogspot.com/2011/07/old-avww-top-down-interior-generator.html)).

**A maze is more fun than a house.** Real offices are built so that people get through quickly. Here the way should be "as convoluted and challenging as possible", within reason. The open land had shown it. It came to life only when streams and chasms stood in the way ([Park, May 2011](https://christophermpark.blogspot.com/2011/05/avww-interior-generator-technical.html)).

**The camera decided more than any algorithm.** On 27 May 2011, after months of complaints about the view from above, Park settled on the side view. The technical post on the buildings was eight days old. The code for the new view took about three working days, by Park's estimate ([decision](https://christophermpark.blogspot.com/2011/06/valley-without-winds-switch-to-side.html), [June 2011](https://christophermpark.blogspot.com/2011/06/valley-without-wind-alpha-12-side-view.html)). The idea of a side view was older than both generators: the two designers had talked about it on the day after Christmas.

The demo builds a guest house in the order of the post: outline, door and stairs, then letter blocks in rows, the cleaning, doors, and the search. Park names no single cleaning step in full, so the three in the demo are ours. In our 100 houses they still gave two rooms of three their shape. A random door for each room left somebody locked in in 92 of them, and the search in none. Step 8 turns the same plan on its side.

<div class="demo" data-demo="a-house-from-letter-patterns" data-step="5" data-steps="1-8" markdown>

[Interactive demo: How a house is filled with rooms, and nobody is locked in, steps 1 to 8](../../demos/a-house-from-letter-patterns.html#step=5&steps=1-8)

</div>

## Is there a way through?

The three generators of rooms answer this in three ways.

| | How a way is made sure | What it doesn't cover | Source |
| --- | --- | --- | --- |
| Buildings seen from above (May 2011, dropped) | A search finds groups of floor that aren't joined. Doors are cut at random among the places that would join them, until all are | A house with two front doors may fall into two halves on purpose. Rooms that can't be joined become chasms | [Interior generator](https://christophermpark.blogspot.com/2011/05/avww-interior-generator-technical.html) |
| First game, seen from the side | We found no source that mentions a test. The program puts in ledges by chance, and the player brings tools | Everything else | [June 2011](https://christophermpark.blogspot.com/2011/06/valley-without-wind-alpha-12-side-view.html), [video #14](https://www.youtube.com/watch?v=TCbB7sf5KEI) |
| Sequel | People draw the land. One of the team looked after "bad slices", which "tend to be game-breaking", and repaired them when they were found | How slices are matched, no source says | [January 2013](https://christophermpark.blogspot.com/2013/01/valley-2-and-shattered-haven-plans-and.html) |

From above, a floor is a floor: who can go in can go out. From the side, falling is easy and climbing isn't. The makers knew this. There are "inescapable pits", they wrote, and a player who goes into a deep cave without enough planks "to get back out" is going "to die down in that cave". In [Minecraft](../minecraft/README.md) and Terraria people dig themselves out. Here that isn't possible ([Park, June 2011](https://christophermpark.blogspot.com/2011/06/valley-without-wind-alpha-12-side-view.html)). So the game hands out means, more and more of them.

| From | What the player gets | Its limit | Source |
| --- | --- | --- | --- |
| June 2011 | A spell that throws the player about four times as high as a jump, also in mid-air | It costs magic points, and 1.5 seconds must pass before the next | [June 2011](https://christophermpark.blogspot.com/2011/06/valley-without-wind-alpha-12-side-view.html) |
| Announced in June 2011, in use by August | Wooden platforms to put down as bridges or ladders | As many as one carries | [June 2011](https://christophermpark.blogspot.com/2011/06/valley-without-wind-alpha-12-side-view.html), [video #14](https://www.youtube.com/watch?v=TCbB7sf5KEI) |
| June 2011 | Poisoned water at the bottom of the pits, so that nobody has to wait for the end | It is the end of that character. Another takes over | [June 2011](https://christophermpark.blogspot.com/2011/06/valley-without-wind-alpha-12-side-view.html) |
| August 2011 | Ledges that are there already. What players said pointed that way too. One can jump up through a ledge and drop down through it | About 90% of them are there in most areas, 10% in the lava fields | [Video #14](https://www.youtube.com/watch?v=TCbB7sf5KEI) |
| September 2011 | A scroll that leads back to any place already seen in the region | Two are given for free, more must be made | [September 2011](https://christophermpark.blogspot.com/2011/09/avww-update-windstorms-fast-travel.html) |
| Version 1.1, June 2012 | Double and triple jumps in a slot of their own. They were there before, but whoever took them gave up all other gifts for the legs | They have to be found | [June 2012](https://christophermpark.blogspot.com/2012/06/reflections-on-valley-without-winds.html) |

The ledges are also a dial for difficulty. With each cave system further down, there are usually about 10% fewer, and after about ten there are none ([Park, September 2011](https://christophermpark.blogspot.com/2011/09/avww-update-windstorms-fast-travel.html)).

### What is a ledge in nine places of ten worth?

That 90% of the ledges are there sounds like a safe way. No source says what it means for somebody at the bottom of a cave. So we built a small model: 5,000 caves by Berry's recipe, a player as tall as one cell who jumps two cells high, and a ladder of ledges beside every drop that is too tall for that jump. Each ledge is there with the chance in the first column. Then we asked from which places the player can come back to the entrance.

| Each ledge is there with | Places without a way back | Caves in which everybody gets out | With one plank in the bag | With three | Source |
| --- | --- | --- | --- | --- | --- |
| 100% | none | 100% | 100% | 100% | [This page's model](#how-our-model-was-made) |
| 99% | 4% | 93% | 99.7% | 100% | [This page's model](#how-our-model-was-made) |
| 90% | 39% | 41% | 78% | 99% | [This page's model](#how-our-model-was-made) |
| 80% | 69% | 12% | 40% | 87% | [This page's model](#how-our-model-was-made) |
| 50% | 98% | 0% | 0.1% | 1.4% | [This page's model](#how-our-model-was-made) |
| 10% | 99% | 0% | 0% | 0.1% | [This page's model](#how-our-model-was-made) |

- **The step from safe to hopeless is short.** With every ledge in place all come back. At 90% more than a third of all places have no way back, at 80% more than two thirds. Mostly it is all or nothing: one missing ledge near the entrance locks up nearly the whole cave ([model](#how-our-model-was-made)).
- **The reason is that a ladder is as good as its worst rung.** The average drop here is 15 cells, which takes seven ledges. If each is there with 90%, the whole ladder is there with 48%. We tested in 3,000 more caves how much this matters. If each ladder is drawn as one piece, with the same 90%, 14% of the places are lost and not 37%. The other cause is that a way home may need several climbs. If only the first of them had to work, 21% would be lost ([model](#how-our-model-was-made)).
- **A few planks help more than a few ledges.** At 90%, one plank frees everybody in 78 of 100 caves, and three do in 99. At 50% the worst place of a typical cave needs nine planks, at 10% thirty ([model](#how-our-model-was-made)).
- **A repair would have been cheap.** Draw the ledges at 90%, look for places without a way back, and complete a ladder that leads out. That takes 1.3 more ledges for a cave on average, beside the 479 that are there, and then everybody gets out of every cave. Without any luck, a repair alone needs 114 ledges instead of 532. A better search would get by with fewer, because ours picks its ladders at random. But then there is often just one way up, and the way back is a fifth longer (145 cells instead of 119) ([model](#how-our-model-was-made)).

The demo has small caves with 14 to 30 places for ledges, a frog that hops, and a door. At 90% it loses 28 of 100 places. It also shows the fewest ledges that a repair needs, on average less than half a ledge for each cave (the demo's own counts).

<div class="demo" data-demo="nine-ledges-of-ten" data-step="4" data-steps="2-10" markdown>

[Interactive demo: Nine ledges of ten, steps 2 to 10](../../demos/nine-ledges-of-ten.html#step=4&steps=2-10)

</div>

So the game's two half-measures, ledges and planks, fit together better than either does alone. In the model that holds as long as most ledges are there. Further down the number of planks needed grows quickly, which is what the makers say they want there: planning before one goes. The dropped generator for buildings had contained just such a repair, a search and a door. For the caves we found no word about one.

This is a statement about our caves. How the game places its ledges, how high its jump is, and how many cells its caves have, no source says. The game's scrolls also lead out of any cave.

## Too much world

A world without end has a trouble of its own. Either the player trips over treasure all the time, and then it feels small. Or there is so much space that people "trawl immense tracts of land" ([Park, 7 October 2011](https://christophermpark.blogspot.com/2011/10/some-reflections-after-two-weeks-of.html)). The makers meant buildings with 1,000 rooms to be read like a map: find the rooms that matter, and get out. Some players did just that. Others searched every room, which the game never punished, "but it sure is boring to do" ([same post](https://christophermpark.blogspot.com/2011/10/some-reflections-after-two-weeks-of.html)).

| What was done | Why | Source |
| --- | --- | --- |
| No experience for small monsters | It had made people search every corner | [August 2011](https://christophermpark.blogspot.com/2011/08/valley-without-wind-13-beta-gameplay.html) |
| Signs on doors, and maps that mark the rooms worth a visit | So that one can pass by the rest | [Video #13](https://www.youtube.com/watch?v=BkZhmXw8rIw), [review, June 2012](https://www.digitallydownloaded.net/2012/06/review-a-valley-without-wind-pc.html) |
| Rooms with good finds in most buildings | One building is then worth the way | [26 October 2011](https://christophermpark.blogspot.com/2011/10/more-reflections-after-month-of-valley.html) |
| Experience to be found at the end of long, dead corridors | They "previously were just a frustration" | [26 October 2011](https://christophermpark.blogspot.com/2011/10/more-reflections-after-month-of-valley.html) |

## Why it looked alike

Two reviewers of the first release say the same thing in different words. "Levels lack the designed feel", writes one ([The Controller Online, April 2012](https://thecontrolleronline.com/2012/04/a-valley-without-wind-review/)). The other looked closer: in buildings "a majority of the room structures are heavily re-used", and such rooms "do not encourage the player to venture into them" ([Digitally Downloaded, 21 June 2012](https://www.digitallydownloaded.net/2012/06/review-a-valley-without-wind-pc.html)).

A week earlier Park had explained why. Staff and players had drawn "hundreds and hundreds" of rooms, "but only dozens were actually being seen at 1.0 because of that bug" ([14 June 2012](https://christophermpark.blogspot.com/2012/06/reflections-on-valley-without-winds.html)). The reviewer notes that version 1.1 wasn't tested. So the review blames the method for what was partly a slip (our reading).

But only partly. Repeats come sooner than one expects, because each new room can match any of those before it. If all shapes were equally likely, the first repeat would come on average with the room or slice named here (our calculation):

| Shapes to choose from | First repeat, on average | How often each comes in 1,000 draws | Source |
| --- | --- | --- | --- |
| 36, as an example of "dozens" | 8th room | 28 times | [Park, June 2012](https://christophermpark.blogspot.com/2012/06/reflections-on-valley-without-winds.html) |
| 300, as an example of "hundreds" | 22nd room | 3 times | [Park, June 2012](https://christophermpark.blogspot.com/2012/06/reflections-on-valley-without-winds.html) |
| 3,000, like the sequel's slices | 69th slice | 0.3 times | [Interview, 2013](https://videogametourism.at/content/process-footnotes-interview-chris-park-arcen-games/) |

Ten times as many pieces delay the first repeat only about three times. If a game chooses less evenly, it comes sooner still. Park said something close to this before the game had any content: with three things to choose from, even pure chance doesn't feel random ([April 2011](https://christophermpark.blogspot.com/2011/04/q-in-what-ways-is-valley-without-wind.html)).

After the release the caves got two new ways of digging and the infestations of step 10. Players should not know what comes next, and rules for whole regions had made that too easy ([June 2012](https://christophermpark.blogspot.com/2012/06/reflections-on-valley-without-winds.html)).

## The sequel changes its mind

| | First game | Sequel | Source |
| --- | --- | --- | --- |
| World | Without end, made where somebody goes | One size chosen at the start, made at once. It can be won and lost | [September 2012](https://christophermpark.blogspot.com/2012/09/a-valley-without-wind-2-full-sequel.html) |
| Land | Dug by programs. Rooms of buildings drawn by hand | Slices drawn by hand, for caves, buildings and open land, joined by the program | [September 2012](https://christophermpark.blogspot.com/2012/09/a-valley-without-wind-2-full-sequel.html), [interview, 2013](https://videogametourism.at/content/process-footnotes-interview-chris-park-arcen-games/) |
| Enemies | Placed by the program | By the plan of 2012, people mark in the slice which of 11 broad classes stands where | [September 2012](https://christophermpark.blogspot.com/2012/09/a-valley-without-wind-2-full-sequel.html) |
| Getting on | Planks, spells, scrolls | No planks. Falling damage and rising lava go as well | [September 2012](https://christophermpark.blogspot.com/2012/09/a-valley-without-wind-2-full-sequel.html) |

Why? One reason is movement. If the ground is "actually built for you rather than just being procedural all over the place", that makes a big difference to how it feels to run on it ([September 2012](https://christophermpark.blogspot.com/2012/09/a-valley-without-wind-2-full-sequel.html)). The interview of 2013 gives the general reason. Rules for good encounters become many and complicated, and "the more specific you get with the rules, the less procedural it is, and therefore the less interesting". Loosen them, and odd things happen. Tighten them, and everything gets bland. The first game had struck that balance as well as it could, Park thought. In our reading, a slice gets round this: what is hard to say as a rule is simply drawn ([interview, 2013](https://videogametourism.at/content/process-footnotes-interview-chris-park-arcen-games/)).

Did it help? The sources disagree.

| Who | First game | Sequel | Source |
| --- | --- | --- | --- |
| Critics, average on Metacritic | 54 of 100, from 12 reviews | 68, from 6 reviews | [First](https://www.metacritic.com/game/a-valley-without-wind/), [second](https://www.metacritic.com/game/a-valley-without-wind-2/) |
| Reviews by players on Steam, share of positive ones | 64% of 197 | 48% of 112 | [First](https://store.steampowered.com/app/209330/A_Valley_Without_Wind/), [second](https://store.steampowered.com/app/228320/A_Valley_Without_Wind_2/) |
| Players on Metacritic | 6.6 of 10, from 65 | 7.0, from 33 | [First](https://www.metacritic.com/game/a-valley-without-wind/), [second](https://www.metacritic.com/game/a-valley-without-wind-2/) |
| Chris Park, 2015 | "Players prefer the first one by a huge margin", and play it about five times as much | "Probably the one I prefer" | [GameVerse, 2015](https://gameverse.com/2015/07/16/developer-spotlight-an-interview-with-chris-park-from-arcen-games/) |

We read the scores on 27 December 2026. The groups are small. And they can't tell what the slices did, because nearly everything else changed too: art, controls, crafting, a strategy game on the map. Hand-made pieces alone didn't cure the sameness. "Stages don't tend to vary much from each other", says a review of the sequel ([ProvenGamer, 2013](https://provengamer.com/2013/02/27/a-valley-without-wind-2-review/)). Another finds "interesting levels" ([GameConnect](https://www.gameconnect.net/content/6615/a-valley-without-wind-2-review/2/)). Park expected as much. You will recognise pieces, says the interview, but it is still more interesting than land by program alone ([2013](https://videogametourism.at/content/process-footnotes-interview-chris-park-arcen-games/)).

**What does Park say in hindsight about generated worlds?** Three things.

- **They save no time.** "Ultimately, I don't think that procedural generation saves you any time at all." It gives other experiences for the same time ([interview, 2013](https://videogametourism.at/content/process-footnotes-interview-chris-park-arcen-games/)). In 2011 the plan had sounded different: with one half-time artist, one of the bigger games of its kind ([February 2011](https://christophermpark.blogspot.com/2011/02/massive-content-generation-techniques.html)).
- **They change the genre.** Games like Metroid live from tight levels to which one returns. A generated one lacks that tightness, so "it's something else" ([interview, 2013](https://videogametourism.at/content/process-footnotes-interview-chris-park-arcen-games/)).
- **Something was lost with the disorder.** The first game was rougher and uglier, but "elementally fun", and that gets "somewhat lost in the sequel" ([GameVerse, 2015](https://gameverse.com/2015/07/16/developer-spotlight-an-interview-with-chris-park-from-arcen-games/)).

## What the sources don't say

- We found no source that describes a test of finished caves or rooms in either released game. That doesn't prove that there was none. The release notes, which we couldn't read, may mention one ([the longest account of 1.0 and 1.1](https://christophermpark.blogspot.com/2012/06/reflections-on-valley-without-winds.html) doesn't).
- We found no numbers for the jump, the size of the character, or the size of a chunk seen from the side. The 256 × 256 tiles of May 2011 belong to the view from above ([May 2011](https://christophermpark.blogspot.com/2011/05/valley-without-wind-pre-alpha-10.html)).
- We found no source that says how slices are joined, how many make a stage, or what the program does if none fits ([September 2012](https://christophermpark.blogspot.com/2012/09/a-valley-without-wind-2-full-sequel.html)).
- An interview by AiGameDev.com about the enemies of this game, from 2012, turned up in our search, but the site no longer answers. Park's own remarks on enemies are in the [reflections of June 2012](https://christophermpark.blogspot.com/2012/06/reflections-on-valley-without-winds.html).

## Versions

| Version | What changed in generation | Source |
| --- | --- | --- |
| February to April 2011, seen from above | World map of regions, chunks from recipes | [February 2011](https://christophermpark.blogspot.com/2011/02/multiplayer-world-map-regions-and.html) |
| Pre-alpha 10, 2 May 2011 | Hand-made maps with chance in them, chunks of 256 × 256 tiles | [May 2011](https://christophermpark.blogspot.com/2011/05/valley-without-wind-pre-alpha-10.html) |
| 19 May 2011 | Generator for floor plans, never released as part of the game | [Interior generator](https://christophermpark.blogspot.com/2011/05/avww-interior-generator-technical.html), [July 2011](https://christophermpark.blogspot.com/2011/07/old-avww-top-down-interior-generator.html) |
| Alpha 12, 20 June 2011 | Side view, caves by diggers | [June 2011](https://christophermpark.blogspot.com/2011/06/valley-without-wind-alpha-12-side-view.html) |
| Public beta, late September 2011 | Hand-made and generated rooms, fewer ledges with depth, scrolls that lead back | [September 2011](https://christophermpark.blogspot.com/2011/09/avww-update-windstorms-fast-travel.html) |
| 1.0, 24 April 2012 | First release. A bug hides most room shapes | [Steam](https://store.steampowered.com/app/209330/A_Valley_Without_Wind/), [June 2012](https://christophermpark.blogspot.com/2012/06/reflections-on-valley-without-winds.html) |
| 1.1, June 2012 | The bug is spoken of as past. Two new ways to dig caves (added since 1.0), infestations | [June 2012](https://christophermpark.blogspot.com/2012/06/reflections-on-valley-without-winds.html) |
| A Valley Without Wind 2, 18 February 2013 | Finite worlds, land from slices | [Steam](https://store.steampowered.com/app/228320/A_Valley_Without_Wind_2/), [interview, 2013](https://videogametourism.at/content/process-footnotes-interview-chris-park-arcen-games/) |

The first game stayed as it was and came with the second, because changes this deep would have angered those who had bought it ([September 2012](https://christophermpark.blogspot.com/2012/09/a-valley-without-wind-2-full-sequel.html)).

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Where players fall further than they jump, test the way back and not only the way there | [`DUNG-27`](../../specific/dungeons/README.md#DUNG-27), [`CAVE-6`](../../specific/caves/README.md#CAVE-6) | [June 2011](https://christophermpark.blogspot.com/2011/06/valley-without-wind-alpha-12-side-view.html), [this page's model](#how-our-model-was-made) |
| A chance for each ledge isn't a chance for the way. Look at the result after the draw, and repair what is missing | [`DUNG-3`](../../specific/dungeons/README.md#DUNG-3), [`TAX-19`](../../general/taxonomy.md#TAX-19) | [Video #14](https://www.youtube.com/watch?v=TCbB7sf5KEI), [this page's model](#how-our-model-was-made) |
| If you can't promise a way out, let the player carry one, say what it costs, and count how far it goes | [`PLAT-29`](../../specific/platformer-levels/README.md#PLAT-29), [`TAX-1`](../../general/taxonomy.md#TAX-1), [`PLAT-25`](../../specific/platformer-levels/README.md#PLAT-25) | [June 2011](https://christophermpark.blogspot.com/2011/06/valley-without-wind-alpha-12-side-view.html), [Yu on Spelunky's bombs](https://www.gamedeveloper.com/design/explorer-gmk-an-excerpt-from-the-spelunky-book) |
| Count which hand-made pieces the generator really shows. A bug that hides most of them gives no error, only a dull game | [`TAX-33`](../../general/taxonomy.md#TAX-33) | [June 2012](https://christophermpark.blogspot.com/2012/06/reflections-on-valley-without-winds.html), [review, June 2012](https://www.digitallydownloaded.net/2012/06/review-a-valley-without-wind-pc.html) |
| Settle the view and the movement before you build the generator. The new view made most of the work on buildings useless | [`TAX-24`](../../general/taxonomy.md#TAX-24) | [June 2011](https://christophermpark.blogspot.com/2011/06/valley-without-wind-alpha-12-side-view.html) |
| If pieces are laid over one another, plan for the cleaning. It can be longer than the generator, and it makes shapes that nobody drew | [`TAX-82`](../../general/taxonomy.md#TAX-82) | [Interior generator](https://christophermpark.blogspot.com/2011/05/avww-interior-generator-technical.html) |
| Give dead ends a purpose, and mark rooms that have none | [`DUNG-8`](../../specific/dungeons/README.md#DUNG-8) | [26 October 2011](https://christophermpark.blogspot.com/2011/10/more-reflections-after-month-of-valley.html), [locales, September 2011](https://christophermpark.blogspot.com/2011/09/valley-without-wind-locales-and-enemies.html) |
| If you change what a generator is like, keep the old one for those who love it. Here they were many | [`TAX-70`](../../general/taxonomy.md#TAX-70) | [September 2012](https://christophermpark.blogspot.com/2012/09/a-valley-without-wind-2-full-sequel.html), [GameVerse, 2015](https://gameverse.com/2015/07/16/developer-spotlight-an-interview-with-chris-park-from-arcen-games/) |

## How our model was made

The model answers one question: if ledges are drawn one by one, from how many places can a jumping player get back? It uses nothing from the game but the idea.

**The caves.** We wrote Berry's recipe anew, from its description. A grid of 400 × 300 cells is solid. A digger starts in the middle. In each round every digger opens one random neighbour of solid rock, out of four, and moves there. With 8% it leaves a new digger on that cell. Without rock around it, it stops; if it is the last, it walks through open cells until it finds rock. The work ends with the 400th digger. Then all rock cells with at most two neighbours of rock are removed at once, and after that all islands of at most four cells. A cave has about 5,900 open cells and 370 places to stand, and its lowest floor lies about 113 cells below its highest.

**The player** is as tall and as wide as one cell. A jump rises two cells at most. For each cell up or down the player can drift one cell sideways, so a jump on level ground crosses a gap of three cells. A fall of any height does no harm. The entrance is the highest floor of the cave.

**The ledges.** Wherever a floor ends at a drop of more than two cells, a ladder stands in the column beside it: one ledge every second cell, counted from the ground. One can jump up through a ledge, stand on it and drop through it. A cave has about 530 places for ledges. Each is filled with the given chance.

**What is counted.** Only floors that the player can reach from the entrance. A place is lost if no way leads back. For planks we count the fewest that a player needs from the worst place of a cave, if each may be put under the feet at any moment of a jump or fall.

**The repair.** As long as a place is lost, take one ladder at random that leads from a lost place to one with a way back, and fill in all its missing ledges.

**The check.** A second program was written apart, in another language. It shares no code with the first and works differently: it lists for each place where a jump can end, where the first program follows every state of the jump. For planks it solves the whole cave by repeated comparison. It dug 500 caves of its own, the first program 5,000.

| Ledges at 90% | First program | Second program | Source |
| --- | --- | --- | --- |
| Places without a way back | 38.6% | 39.0% | [The model above](#how-our-model-was-made) |
| Caves in which everybody gets out | 41.1% | 39.8% | [The model above](#how-our-model-was-made) |
| One plank is enough, three are enough | 78.0%, 99.0% | 80.4%, 98.8% | [The model above](#how-our-model-was-made) |
| Ledges added by the repair, on average | 1.3 | 1.4 | [The model above](#how-our-model-was-made) |
| Ledges in place at 100% | 532 | 533 | [The model above](#how-our-model-was-made) |

Twelve more runs of the first program, with 2,000 caves each, gave 36% to 40% of the places lost, and 39% to 43% of the caves without anybody locked in. The numbers jump about like this because a single cave is mostly nearly free or nearly closed: in one run of 1,000 caves, 59% had at most a tenth of their places lost, and 37% had more than nine tenths lost.

**How far it holds.** We changed one setting at a time, with 1,000 caves each and ledges at 90%. With half as many diggers 38% of the places are lost. With a jump of three cells and a ledge every third, 24%. With a ledge in every single cell, only 8%, because the jump then reaches over one that is missing. With the entrance in the middle of the cave instead of the top, 3%, but still a third of the caves lock somebody in. So the share of lost places depends a lot on the setting, and most of all on whether the player can skip a ledge. In every case a chance of 90% left some caves locked, and the repair took less than two ledges on average.

Three more settings were tried later, without the repair. With the entrance on the lowest floor only 1% of the places are lost, since falling now leads home. But 11% of all places can't be reached any more, and 23 of 100 caves still lock somebody in. If "about 90%" means whole ladders and not single ledges, about a third of the caves lock somebody in, and not almost 60 of 100. And our jumper steers very freely in the air. If a hop and the fall after it may drift only two cells to the side, about two thirds of the places are lost.

**What it can't show.** Berry's recipe digs in all directions alike, so the caves are full of narrow shafts. The game's caves came from several recipes that we don't know, and were surely easier to climb in places. The model also doesn't know monsters, doors that lead on, or the scrolls. The percentages would be others in the game. What carries over is the order: a chance for each ledge promises little, a search with a repair promises everything, and it costs hardly any ledges.
