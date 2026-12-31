# Rainbow Six Siege: ten players, one hole

Rainbow Six Siege is a first-person shooter by Ubisoft Montreal, in which five people play against five ([Ubisoft, October 2014](https://www.ubisoft.com/en-ca/game/rainbow-six/siege/news-updates/2RajWqXiRECRbknzYmBYw6/behind-the-wall-series-dev-spotlight)). It came out in late 2015 ([L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I)), and Ubisoft celebrated its tenth birthday in 2025 ([Ubisoft, November 2025](https://www.ubisoft.com/en-us/game/rainbow-six/siege/news-updates/5fooUo5ycpFjTtktOoUuPV/celebrate-10-years-of-siege-with-daily-free-rewards-in-december)). One team has shut itself in, with a hostage for example. The other wants to get in ([L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I)). Both may shoot and blast holes into the building: to walk through, to shoot through or only to see. Each hole is cut where the wall was hit, in the shape that the hit asks for. The system behind it is called RealBlast ([Ubisoft, 2016](https://news.ubisoft.com/en-us/article/4GHX2yepSaKkflLjLAlpwO/the-art-of-destruction-in-rainbow-six-siege-an-interview-with-julien-lheureux)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

Most games that break things swap a whole object for a broken one that somebody made beforehand. Siege works the hole out while people play ([L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I)). That raises three questions. What does the program do, and what did artists prepare? How do ten computers get the same hole? And who else has to learn that there is a hole now?

- **The program cuts, and artists draw the knife.** A wall is a flat shape with a [pattern taken out of it](#what-is-prepared-and-what-is-worked-out). For wood the pattern is painted by hand ([L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I)).
- **The hole itself isn't sent.** The computers tell each other about the hit, and each one cuts for itself. That works only if all of them [cut in the same order](#how-do-ten-players-get-the-same-hole), or if the order doesn't matter ([L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I)).
- **What wasn't shared came back.** In 2016 bits of rubble were too small to matter. In 2019 they were on Ubisoft's list of faults, because [one player could see past them and the other couldn't](#what-wasnt-the-same-after-all) ([Ubisoft, July 2019](https://www.ubisoft.com/en-au/game/rainbow-six/siege/news-updates/4KwIM4pcTYMwpLoc8pGtVl/top-issues-and-community-concerns), [Season Void Edge, 2020](https://www.ubisoft.com/en-gb/game/rainbow-six/siege/news-updates/seasons/voidedge)).
- **Two small models of ours** count what the sources only name: [how often two walls end up different](#how-much-does-the-order-matter), and [what it saves to turn many small holes into one](#many-small-holes-or-one-big-one).

**Terms.** The *cutter* is the shape that is taken out of a wall. The *host* is the computer whose order of events counts for all. A calculation is *deterministic* if the same input always gives the same result.

**A note on evidence.** Three makers explain their own work: Julien L'Heureux, a technical lead at Ubisoft Montreal who worked on RealBlast, and Jalal Eddine El Mansouri, who built part of the renderer, both on stage in March 2016, and the audio director Louis Philippe Dion in an article of 2017. The two talks were read as machine-made captions, which garble some words. We quote only what is clear, and say where we guess. Ubisoft's blog posts and patch notes have no named author (Developer). Statements from 2014 and early 2015 describe a game that wasn't finished. *This page's own* marks our sums, readings and models. Nothing here comes from the game's files.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Ubisoft Montreal, late 2015. RealBlast comes from a separate technology group inside Ubisoft and had been used before, in Assassin's Creed IV (Developer) | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I), [Ubisoft, 2016](https://news.ubisoft.com/en-us/article/4GHX2yepSaKkflLjLAlpwO/the-art-of-destruction-in-rainbow-six-siege-an-interview-with-julien-lheureux), [Ubisoft, November 2025](https://www.ubisoft.com/en-us/game/rainbow-six/siege/news-updates/5fooUo5ycpFjTtktOoUuPV/celebrate-10-years-of-siege-with-daily-free-rewards-in-december) |
| Generates | The outline of each hole, the mesh of what is left of the wall, and the dressing of its edge. These are game bits in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers) (the sorting is ours) | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |
| When | During play, after each hit, in the background. With many layers it's ready two or three pictures later (Developer) | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |
| Seed | The place of the hit starts the random numbers for that hole (Developer) | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |
| Approach | Constructive ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes)): subtract one flat shape from another | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |
| Made beforehand | The layers of each wall, what stands behind it, the painted cutters, the pieces for the edges, and the choice of what may break (Developer) | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I), [Granito, MCV, 2016](https://mcvuk.com/development-news/breaking-down-the-right-walls-ubisoft-montreal-on-texturing-rainbow-six-sieges-destructible-world/) |

## Adopted references

- `7` [The Art of Destruction in Rainbow Six: Siege](https://www.youtube.com/watch?v=SjkQxowsL0I) (Julien L'Heureux, Ubisoft Montreal, GDC 2016, video; Developer): the whole system in 48 minutes, from the cut to the network, with what was given up. **Start here.**
- `7` [Dynamic audio in destructible levels in Rainbow Six: Siege](https://www.gamedeveloper.com/design/game-design-deep-dive-dynamic-audio-in-destructible-levels-in-i-rainbow-six-siege-i-) (Louis Philippe Dion, Game Developer, January 2017; Developer): how a sound finds its way round walls that may open or close at any time.
- `6` [Rendering Rainbow Six Siege](https://www.youtube.com/watch?v=RAy8UoO2blc) (Jalal Eddine El Mansouri, Ubisoft Montreal, GDC 2016, video; Developer): why a wall with a few holes makes the whole picture more expensive, and what was done about it. Most of the talk is about other things.
- `6` [The unlikely story of Teardown Multiplayer](https://blog.voxagon.se/2026/03/13/teardown-multiplayer.html) (Dennis Gustafsson, March 2026; Developer of another game): the same problem in a world of small cubes, ten years later, solved in nearly the same way.
- `6` [Real Time Dynamic Fracture with Volumetric Approximate Convex Decompositions](https://matthias-research.github.io/pages/publications/fractureSG2013.pdf) (Matthias Müller, Nuttapong Chentanez and Tae-Yong Kim, NVIDIA, 2013; paper): patterns made in advance and laid at the place of the hit, for whole buildings.
- `6` [The Destruction (and Reconstruction) of Destructible Environments in Video Games](https://www.theringer.com/2024/02/02/video-games/destruction-video-games-battlefield-bad-company-red-faction-battlebit-teardown-the-finals) (Ben Lindbergh, The Ringer, February 2024; Developers of other games, interviewed): the makers of Red Faction, Battlefield, Teardown and The Finals on what breaking worlds cost them.
- `5` [The Art of Destruction in Rainbow Six Siege, an interview with Julien L'Heureux](https://news.ubisoft.com/en-us/article/4GHX2yepSaKkflLjLAlpwO/the-art-of-destruction-in-rainbow-six-siege-an-interview-with-julien-lheureux) (Ubisoft News, March 2016; Developer): where RealBlast comes from, and why cutting by program is harder than breaking in advance. Short.
- `5` [Dev Blog: Explosions & Shrapnel in Y5S1](https://www.ubisoft.com/en-gb/game/rainbow-six/siege/news-updates/1QkezaGoRkDWqcQ6duGvtk) (Ubisoft, February 2020; Developer): how a blast looks for what it hits, and why walls had shielded people too well.
- `5` [Y6S2 Pre-Season Designer's Notes](https://www.ubisoft.com/en-us/game/rainbow-six/siege/news-updates/76KxHcLFOo2PdhSS4t1HmZ/y6s2-preseason-designers-notes) (Ubisoft, May 2021; Developer): why nobody may look through a single bullet hole any more.
- `5` [Breaking down the (right) walls](https://mcvuk.com/development-news/breaking-down-the-right-walls-ubisoft-montreal-on-texturing-rainbow-six-sieges-destructible-world/) (Lucas Granito, senior tech artist, MCV/Develop, April 2016; Developer: interview): how players see what breaks.
- `4` [Rainbow Six Siege interview: how destruction works](https://www.pcgamer.com/rainbow-six-siege-interview-how-destruction-works-moddability-hostage-design/2/) (Andrew Witts and Olivier Couture, PC Gamer, June 2014; Developer, before release): layers in a wall, bullets that react to each, more sound through a hole.
- `4` [Rainbow Six Siege status report](https://www.ubisoft.com/en-gb/game/rainbow-six/siege/news-updates/HyDyYTuRkWtyYQ3WDFeEL/rainbow-six-siege-status-report) (Ubisoft, June 2020; Developer): why sound faults are hard to find in a building that changes.

## How it works

L'Heureux tells the parts and not one list, so the order of the later steps is this page's reading. It's the state of the release and the first months of 2016.

| Step | What happens | Evidence | Source |
| --- | --- | --- | --- |
| 1 | **Build a wall in layers.** Parts of different materials are modelled apart. One wall is plasterboard, wood and plasterboard again. What stands behind it, or in a cupboard, must be modelled too, since it may come into view | Developer (the layers: 2014, before release) | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I), [Witts, PC Gamer, 2014](https://www.pcgamer.com/rainbow-six-siege-interview-how-destruction-works-moddability-hostage-design/2/) |
| 2 | **Make it flat.** The program looks for the plane of the layer and projects it, so a wall becomes a flat outline. This works "only on planar like objects", and buildings are full of these | Developer | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |
| 3 | **Take the hit.** The game says what hit, where, and how. A blast has a shape of its own, round for a grenade and long for a Claymore mine, and test rays go from its middle to all that lies inside | Developer (the blast: 2020) | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I), [Ubisoft, February 2020](https://www.ubisoft.com/en-gb/game/rainbow-six/siege/news-updates/1QkezaGoRkDWqcQ6duGvtk) |
| 4 | **Choose a cutter.** Material and weapon decide which. Random parts start from the place of the hit | Developer | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |
| 5 | **Cut.** The cutter's outline is subtracted from the wall's. What is left is split into triangles by ear clipping, which takes off one corner after another (our reading of the captions). It isn't the fastest method, but robust. Then the wall is made solid again with the help of the plane from step 2 | Developer | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |
| 6 | **Dress the edge.** Stickers on the surface are cut along with it. Other flat pieces hang on an edge or a corner, also inside the wall, and go when that edge goes | Developer | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |
| 7 | **Join.** Several bullets close together make one bigger hole (see [below](#many-small-holes-or-one-big-one)) | Developer | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |
| 8 | **Let go what hangs on nothing.** Pieces are points in a net, and what touches is linked. A part without links to the rest becomes an object of its own | Developer (told of RealBlast in general) | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |
| 9 | **Simplify for physics.** Small holes are left out, as nobody can climb through. The rest is put together from convex shapes, worked out flat. Bullet holes don't change the physics at all | Developer | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |
| 10 | **Throw rubble.** Ready-made pieces are set where they fit. In an example of El Mansouri's there are more than 100 | Developer | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I), [El Mansouri, GDC 2016](https://www.youtube.com/watch?v=RAy8UoO2blc) |
| 11 | **Tell the others.** One report says what broke, by which weapon and where the parts are. Sound, computer-controlled enemies and effects read it (see [below](#who-else-must-learn-of-the-hole)) | Developer | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |

It began with one material. In late 2012 the team was asked for window panes that break by program. The panes convinced the project, wood and brick followed, and early in 2013 there was a playable demo ([L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I)). The designer Andrew Witts tells it from the other side: the new Rainbow Six started again in January 2013, saw the breakthrough and "just grabbed it" ([PC Gamer, 2014](https://www.pcgamer.com/rainbow-six-siege-interview-how-destruction-works-moddability-hostage-design/)). The demo wasn't robust, wasn't online and had no tools. The basic idea hardly changed in the three years to the release. The work went into everything around it ([L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I)).

In the demo you throw snowballs at a gingerbread house. It shows the way from the cutter to the triangles, close hits that become one hole, a part that comes loose, and four screens that get only the place of the hit. The shapes, the sizes and the number of hits for a big hole are ours:

<div class="demo" data-demo="a-hole-nobody-drew" data-step="1" data-steps="1-8" markdown>

[Interactive demo: how a wall breaks wherever you hit it, steps 1 to 8](../../demos/a-hole-nobody-drew.html#step=1&steps=1-8)

</div>

### What is prepared, and what is worked out

| Part | Prepared by people | Worked out during play | Source |
| --- | --- | --- | --- |
| Wall | Layers, materials, which walls break | The new outline and mesh after each hit | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |
| Shape of the hole | Wood: a repeating picture of the cuts, painted by an artist | Which part of the picture lies at the hit. Other cutters are an ellipse or a square with set sizes, a pattern of fragments inside (our reading of a garbled word), or a mix, as for glass | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |
| Edge of the hole | Flat pieces and stickers | Where they sit, and which of them are gone | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |
| Rubble | Models of the pieces | How many, and where they fly | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |
| Cost | "Some training" for artists, who had to learn what makes a cut expensive | Time, cut into small portions | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |

A research paper of 2013 has the same division of labour. Artists make a few general patterns, and the program lays them at the place of the hit. The authors name what was wrong with models broken in advance: the pattern doesn't fit the place that was hit, and every object needs its own. They also name the price. Some artists hesitate "due to the loss of precise control" ([Müller, Chentanez and Kim, 2013](https://matthias-research.github.io/pages/publications/fractureSG2013.pdf)).

### What it costs

| Number | What it counts | Source |
| --- | --- | --- |
| About 6 ms | Budget for a wall, that is, two layers cut by program. A picture at 60 a second has 16.7 ms for everything (our sum) | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |
| 2 to 3 pictures | How much later a cut arrives with many layers of wood. That is 33 to 50 ms (our sum) | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |
| 100 ms | A cut may even take this long, says L'Heureux, without slowing the picture, because it runs beside it | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |
| More than 100 | Pieces of rubble in one example | [El Mansouri, GDC 2016](https://www.youtube.com/watch?v=RAy8UoO2blc) |
| 10,500 to 476 | Orders to draw in one shown scene with destruction, before and after grouping by material: 412 for the picture and 64 for shadows | [El Mansouri, GDC 2016](https://www.youtube.com/watch?v=RAy8UoO2blc) |

The breaching charge gets a head start. The game knows some pictures ahead that it will go off, so it cuts the wall early and shows the result at the bang ([L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I)).

## How do ten players get the same hole?

"Every player needs to see it the same way", says L'Heureux. The plain answer would be to send the new wall to everybody. That takes too much of the connection. So only the event is sent, and each computer works out the hole. For this the talk sets up a contract between the game and RealBlast: same input, same order, same result. The work must be deterministic ([L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I)).

- **Same input.** Numbers are rounded to save data on the way. So the sender must use the rounded number as well, not the exact one ([L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I); compare [`SEED-45`](../../general/randomness.md#SEED-45)).
- **Same random numbers.** Each hole starts its own from the place of the hit, which everybody knows ([L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I)).
- **Same order.** In Siege the network already delivers events in one order. If several arrive within one picture, that mustn't matter ([L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I)).
- **No physics.** For moving bodies the rule is "don't do it". Rubble is small, shots go through it, and it isn't shared ([L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I)).

Then the shooter spoils it. Somebody who fires wants to see the hole at once, not after the message has gone to the host and back. But if my computer cuts my hole first, its order is no longer the host's. With holes that join, says L'Heureux, the walls then drift apart ([L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I)).

**The way out is to split the hit in two.** The small hole is cut at once by the shooter's computer. The damage, which decides about the big hole, is counted only when the host says so, for the shooter as well. L'Heureux admits that this isn't perfect. In tests the walls had the same number of corners in the same places, with tiny differences now and then. A cleaner way was thought about and left: undo your own cuts when news arrives, and do them again in the right order. With a slow connection that is a lot of work done twice ([L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I)).

### How much does the order matter?

L'Heureux doesn't say how often walls would differ. So we built a small model. Two players shoot at the same spot of a wall, one from each side, 20 shots each. Each computer cuts its own hits at once, and the other's when the message comes. The message goes through the host, so it takes as long as one player's signal there and back. At the end we compare the two walls. The table gives the share of 5,000 to 8,000 such duels in which they differ.

| What each hit does | 30 ms there and back | 60 ms | 110 ms | Source |
| --- | --- | --- | --- | --- |
| Cuts a small hole. Its ragged edge follows from the place of the hit | 0% | 0% | 0% | this page's own model, after [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |
| The same, but the edge comes from one row of random numbers that both computers started alike | 75% | 100% | 100% | this page's own model, after [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |
| The same as the first, but the other computer asks again whether there is still wall at this place | 16% | 29% | 48% | this page's own model, after [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |
| The same as the first, and the third hit within 12 cm makes a big hole, on each computer in its own order | 33% | 55% | 79% | this page's own model, after [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |
| The same, but only the host counts, and says where the big holes go | 0% | 0% | 0% | this page's own model, after [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |
| Our variant: the wall has fixed squares of 20 cm, and the third hit in a square makes a big hole in its middle | 0% | 0% | 0% | this page's own model, compare the "cell structure" in [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |

- **Taking away doesn't mind the order.** Cut A and then B, or B and then A: the same wall is left. What minds the order is a count that uses hits up, drawing from a common row, and asking what is there now. A count that only adds up doesn't mind it, as in our fixed squares (this page's own model, after [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I)).
- **The differences aren't small.** In the row with the joined holes, half of the walls that differ do so by more than 300 cm², a patch of about 18 by 18 cm. Where the other computer asks again, it's only about 30 cm² (this page's own model, after [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I)).
- **A rule can also be made so that the order is all the same.** Our fixed squares need no host. They cost aim, but that is the fault of the squares and not of the freedom from order. If the shots scatter by 5 cm, the big hole lies 8 cm from the point aimed at, in place of 4, and comes after 4.3 hits in place of 3.5. If each hit adds a mark to every spot around it instead, and three marks open a spot, the order is all the same as well, and the aim is as good as with joined hits. The price is a number for every spot, and more is cut away (our count with bites of a caterpillar, [demo](../../demos/who-bit-first.html)). L'Heureux calls Siege's rule the "cell structure". Whether its cells are fixed squares, the talk doesn't say, and the trouble with the order speaks against it (our reading of [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I)).
- **One host costs a wait.** The host sees its own big holes at once, and the other player waits for the signal there and back. In the demo the counter can sit anywhere between the two, and their waits always add up to the same (our own sum, after [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I)).

In the demo two caterpillars bite one leaf that is seen in two houses. It tries all 120 orders of five bites under six rules, and compares ten ways to keep the two leaves alike.

<div class="demo" data-demo="who-bit-first" data-step="5" data-steps="5-10" markdown>

[Interactive demo: Who bit first?, steps 5 to 10](../../demos/who-bit-first.html#step=5&steps=5-10)

</div>

**What the model can't say.** How often it happened in Siege. It knows two shooters and a perfect network. The share depends on how fast and how close people shoot: with other settings the 79% became anything from 58% to 89%. A ping (the time there and back) of 110 ms is about what Ubisoft still called acceptable in 2020 ([status report](https://www.ubisoft.com/en-gb/game/rainbow-six/siege/news-updates/HyDyYTuRkWtyYQ3WDFeEL/rainbow-six-siege-status-report)). Small errors in the arithmetic, which the talk mentions, aren't in the model.

**Settings.** One shot every 80 ms, and the second player starts up to 80 ms later. Shots scatter by 15 cm (standard deviation) in both directions. A small hole has 12 corners at 2.8 to 5.2 cm, a big one at 10.5 to 19.5 cm. A bullet that finds the wall open on its own computer flies through, and nothing is sent. The even fire makes the row with common random numbers so regular: two messages cross in 2 × 30 of 80 cases at 30 ms, which are the 75%. Walls differ if more than 1 cm² is open on one side only. The message takes equally long from the shooter to the host and from there to the other player. A second program, written apart in another language, ran 600 duels for each case and agrees within chance. So does a third, written for a last check from this page alone, with 2,500 duels for each of the first four rows. The figures on aim were counted twice, too.

### Another game, the same answer

Teardown is a game in which everything is made of small cubes and can be broken. A first try at playing together, in 2021, sent the changed cubes and "completely choked the connection when large objects were destroyed". The version that works sends orders: cut a hole in this shape at this place, hand that piece to another body. They travel in a stream that keeps their order, and each computer carries them out. The cutting was rewritten in whole numbers, so that all get the same result ([Gustafsson, 2026](https://blog.voxagon.se/2026/03/13/teardown-multiplayer.html)).

The two differ in what they do with the rest. In Teardown the host sends the places of moving things all the time, and corrects those that have drifted, the ones in view first. Siege left its rubble alone. And Teardown has one more use for its orders. Who joins late gets the whole list and breaks the world in the same way, as long as the list isn't too long ([Gustafsson, 2026](https://blog.voxagon.se/2026/03/13/teardown-multiplayer.html)).

Siege's replays seem to work alike. When they were new, in March 2021, Ubisoft listed a fault: jump ahead and then back, and the holes are wrong. If you have played the scene "normally at least once", they are right ([Y6S1 patch notes](https://www.ubisoft.com/en-gb/game/rainbow-six/siege/news-updates/2aVk29GIryIx6CNXtfz6LW/y6s1-crimson-heist-patch-notes-addendum)). That fits a recording of events that must be played in order. Ubisoft doesn't explain it.

## Many small holes, or one big one?

"Instead of making it so it looks like cheese we decided we'll make a bigger hole", says L'Heureux. It looks better, designers and players like it, and it's faster ([L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I)). How much faster? We shot at a wall of 4 by 2.5 metres, in bursts of ten at random places, and counted the triangles of its front. The brackets give the share of the wall that is open.

| Shots | Every hole stays small | The third hit within 12 cm makes a big hole | For comparison: squares of 5 cm that are there or gone | Source |
| --- | --- | --- | --- | --- |
| 30 | 263 (1% open) | 114 (2%) | 62 | this page's own model, after [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |
| 100 | 851 (3%) | 349 (8%) | 177 | this page's own model, after [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |
| 300 | 2,392 (10%) | 893 (21%) | 424 | this page's own model, after [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |
| 1,000 | 6,441 (28%) | 1,712 (54%) | 915 | this page's own model, after [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |
| 3,000 | 11,263 (60%) | 1,350 (89%) | 1,136 | this page's own model, after [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |
| 6,000 | 11,634 (80%) | 718 (97%) | 772 | this page's own model, after [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |

- **The big hole swallows the small ones.** But it also opens more wall, so compare walls that are open to the same degree. A wall that is 47% open has 9,734 triangles with small holes only, after 2,000 shots. One that is 54% open has 1,712 with joined ones, after 1,000 (this page's own model, after [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I)).
- **Nothing grows for ever.** Once most of the wall is gone, the corners go with it. With small holes this takes some 6,000 shots at one wall. In a real round that is as good as never, we think (this page's own model, after [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I)).
- **A grid needs fewer triangles, and shows steps.** L'Heureux was asked about small cubes. They may not give the look you want, and changing a whole engine to them is a huge step for a large company ([L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I)).

Red Faction had the same worry in 2001. It subtracted the shape of an explosion from the world, and each blast left new triangles. Its makers limited the rockets that a player can get. If too much was broken in a large level, the game also quietly mended what was broken at its start. "We never really even heard anyone complain about that", says its lead designer Alan Lawrance ([The Ringer, 2024](https://www.theringer.com/2024/02/02/video-games/destruction-video-games-battlefield-bad-company-red-faction-battlebit-teardown-the-finals)).

**Settings.** Small holes have a radius of 4 cm, big ones of 15 cm, and both have 12 corners. A burst scatters by 8 cm. The big hole lies in the middle of its three or more hits. Bullets that meet a hole make no new one. In the grid a hit takes out the square that it meets and those whose middle is within 4 cm, and what is left is merged into rectangles of two triangles each. 1,000 walls for each figure up to 1,000 shots, 100 for the rest. A second program that builds the outlines in another way, with 30 to 100 walls for each figure up to 1,000 shots, agrees to within 4%. A third, which cuts the shapes with a library for geometry, does so up to 6,000 shots. The grid was counted a second time as well.

## Who else must learn of the hole?

Lawrance says of Red Faction that breaking walls "affects almost everything else in the game" ([The Ringer, 2024](https://www.theringer.com/2024/02/02/video-games/destruction-video-games-battlefield-bad-company-red-faction-battlebit-teardown-the-finals)). In Siege the list looks like this:

| Who | What changes | Source |
| --- | --- | --- |
| The picture | A whole wall hides what is behind it, and the game needn't draw that. A few bullet holes are enough to spoil this. The answer was to test smaller parts, and to draw all that shares a material together | [El Mansouri, GDC 2016](https://www.youtube.com/watch?v=RAy8UoO2blc) |
| Light | A room can't rely on light worked out in advance, and more shadows move | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |
| The feet of computer-controlled enemies | The map of where they can walk must get the new opening, or they stand waiting beside it | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |
| Their eyes | The same report tells them where a look can pay off, so that they needn't test everywhere, and don't know too much | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |
| Sound | Points inside each breakable wall are shut until it's broken nearby. A sound takes the cheapest way through the open ones | [Dion, 2017](https://www.gamedeveloper.com/design/game-design-deep-dive-dynamic-audio-in-destructible-levels-in-i-rainbow-six-siege-i-) |
| Blasts | Until 2020 a wall limited how far a blast could hurt, though it broke, so a charge was deadlier in the open than indoors. Since then each object on the way takes away a part | [Ubisoft, February 2020](https://www.ubisoft.com/en-gb/game/rainbow-six/siege/news-updates/1QkezaGoRkDWqcQ6duGvtk), [Season Void Edge, 2020](https://www.ubisoft.com/en-gb/game/rainbow-six/siege/news-updates/seasons/voidedge) |
| Level designers | They keep some choke points, and players make new ones | [Witts, GamesRadar+, 2015](https://www.gamesradar.com/rainbow-six-siege-interview/) |

**Sound is the finest case.** The price of a way is its length, plus its bends, plus what is in the way. A whole wall can't be passed at all on this route. A barricade adds to the price, by its material. The game then plays the sound from where the way comes in, not from where it was made. Ways can also shut again, when players put up a barricade or reinforce a wall. How many points a wall needs was found by trying. More are more exact and cost more ([Dion, 2017](https://www.gamedeveloper.com/design/game-design-deep-dive-dynamic-audio-in-destructible-levels-in-i-rainbow-six-siege-i-)).

What if a hole falls between two points? In the demo's paper house, with points at most 20 cm apart and notes that reach 4 cm, 41 of 100 mouse holes open nothing. If the notes reach 12 cm, none is missed, but 27 of 100 open a point in a wall that's whole. What "nearby" means in the game isn't told, and all numbers here are the demo's own.

<div class="demo" data-demo="what-does-a-mouse-hole-let-through" data-step="4" data-steps="2-9" markdown>

[Interactive demo: what does a mouse hole let through, steps 2 to 9](../../demos/what-does-a-mouse-hole-let-through.html#step=4&steps=2-9)

</div>

Dion gives a reason that isn't about realism. Had sounds only been muffled through walls, defenders could have reinforced everything, listened, and shot at whoever walked past the weak spots: "a major wall hack". The way round leaves a doubt about where somebody is ([Dion, 2017](https://www.gamedeveloper.com/design/game-design-deep-dive-dynamic-audio-in-destructible-levels-in-i-rainbow-six-siege-i-)). It leaves other doubts, too. In 2020 Ubisoft wrote that players get confused when a sound comes through a small hole that they don't know of, and that large parts of the system had to be rebuilt ([status report](https://www.ubisoft.com/en-gb/game/rainbow-six/siege/news-updates/HyDyYTuRkWtyYQ3WDFeEL/rainbow-six-siege-status-report)). A new version came in June 2025 ([Ubisoft, May 2025](https://news.ubisoft.com/en-gb/article/t63XgnGFUidxcAZQiPqoe/rainbow-six-siege-x-and-operation-daybreak-year-10-roadmap-reveal-details)). How it treats holes, we found no source that says. [Overwatch](../overwatch-sound/README.md) also goes by the length of the way ([`AUDIO-51`](../../specific/sound-and-music/README.md#AUDIO-51)).

## What wasn't the same after all

L'Heureux left out of the network what seemed too small to matter. The later notes read like an answer. That the one led to the other is our reading, though Ubisoft names the cause itself: "this is done client-side".

| When | What happened | Source |
| --- | --- | --- |
| March 2016 | Rubble isn't shared. It's small, and bullets go through it | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |
| July 2019 | On Ubisoft's list of pressing issues: bits stuck in half-broken barricades cause "players to have different sight lines" | [Ubisoft, July 2019](https://www.ubisoft.com/en-au/game/rainbow-six/siege/news-updates/4KwIM4pcTYMwpLoc8pGtVl/top-issues-and-community-concerns) |
| Early 2020 | A half-broken barricade now makes much smaller bits, and a broken one leaves less on the window sill. The note doesn't say that rubble is shared now | [Season Void Edge, 2020](https://www.ubisoft.com/en-gb/game/rainbow-six/siege/news-updates/seasons/voidedge) |
| May 2021, for the coming season | Bodies turn into a see-through sign, because server and players' computers place them a little differently, and that could block a view unfairly | [Y6S2 Designer's Notes](https://www.ubisoft.com/en-us/game/rainbow-six/siege/news-updates/76KxHcLFOo2PdhSS4t1HmZ/y6s2-preseason-designers-notes) |
| May 2021, for the coming season | Nobody can look through a single bullet hole in a soft wall any more. You need several shots, so that the hole is big enough to be noticed. Barricades, window panes and the insides of props are left out | [Y6S2 Designer's Notes](https://www.ubisoft.com/en-us/game/rainbow-six/siege/news-updates/76KxHcLFOo2PdhSS4t1HmZ/y6s2-preseason-designers-notes) |

The last case is another kind of unfairness. Here everybody may have the same hole. But whoever stands close to it can look out, and somebody across the room sees a dot, if anything (our reading). Players were divided over whether this was clever or cheap ([PC Gamer, 2023](https://www.pcgamer.com/rainbow-six-siege-keeps-reinventing-itself-in-ways-other-games-are-too-scared-to-try/)). Ubisoft's reason is that the victims had no fair chance to notice ([Y6S2 Designer's Notes](https://www.ubisoft.com/en-us/game/rainbow-six/siege/news-updates/76KxHcLFOo2PdhSS4t1HmZ/y6s2-preseason-designers-notes)). The cure is a trick for the eye: small holes got an opaque screen inside "that you can only notice if you're really looking for it" ([PC Gamer, 2023](https://www.pcgamer.com/rainbow-six-siege-keeps-reinventing-itself-in-ways-other-games-are-too-scared-to-try/), Observed). So a hole can be there for bullets and not for looks (our reading).

## What may not break

- **Materials tell.** "Basically wood and drywall were destructible, but brick, concrete and metal were not." No sign on the screen says so, because the makers wanted players to know it by looking ([Granito, MCV, 2016](https://mcvuk.com/development-news/breaking-down-the-right-walls-ubisoft-montreal-on-texturing-rainbow-six-sieges-destructible-world/)). The demo of 2013 still broke bricks ([L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I)).
- **Floors open for bullets, not for people.** You can shoot and throw grenades through a broken floor, but never go through it. For that there are trapdoors ([L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I)).
- **Players can take the choice away.** Defenders reinforce walls for the round. Each had two of these in the plan of 2014 ([Ubisoft, November 2014](https://www.ubisoft.com/en-us/game/rainbow-six/siege/news-updates/2RyPUypY9DdzDH2433hqTs/behind-the-wall-series-tools-of-defense)).
- **Limits make the feature.** With something like this "you're not really defining what the feature can do. You're defining what the feature can't do", said the designer Chris Lee before release ([Ubisoft, October 2014](https://www.ubisoft.com/en-ca/game/rainbow-six/siege/news-updates/2RajWqXiRECRbknzYmBYw6/behind-the-wall-series-dev-spotlight)).

Red Faction's makers put doors and walls of metal where the story needed them, and were "never totally happy" with it ([The Ringer, 2024](https://www.theringer.com/2024/02/02/video-games/destruction-video-games-battlefield-bad-company-red-faction-battlebit-teardown-the-finals)). Teardown took the opposite road. Nearly everything breaks, so the only obstacles left are height, water and distance, and the task is to find short ways ([Gustafsson, Game Developer, 2021](https://www.gamedeveloper.com/design/combining-bombastic-heists-with-a-fully-destructible-voxel-world-in-i-teardown-i-), [The Ringer, 2024](https://www.theringer.com/2024/02/02/video-games/destruction-video-games-battlefield-bad-company-red-faction-battlebit-teardown-the-finals)). Siege stands between them. It has no script to protect, and its game is about which walls are still there (our reading).

## Next to other breaking worlds

| Game | What was made beforehand | What is worked out during play | Together over a network | Source |
| --- | --- | --- | --- | --- |
| Red Faction (2001) | The world as solid shapes, a rough model of an explosion | The world minus the explosion | Possible, with "technical challenges" | [The Ringer, 2024](https://www.theringer.com/2024/02/02/video-games/destruction-video-games-battlefield-bad-company-red-faction-battlebit-teardown-the-finals) |
| Red Faction: Guerrilla (2009) | Buildings of finished chunks, with a steel frame inside. The ground doesn't break | Whether what is left can still carry its weight | 16 players | [The Ringer, 2024](https://www.theringer.com/2024/02/02/video-games/destruction-video-games-battlefield-bad-company-red-faction-battlebit-teardown-the-finals) |
| Battlefield: Bad Company 2 (2010) | Parts of buildings, whole and broken | Which parts are gone, and when a house falls | 32 players. What is near and in view is sent first | [The Ringer, 2024](https://www.theringer.com/2024/02/02/video-games/destruction-video-games-battlefield-bad-company-red-faction-battlebit-teardown-the-finals), [Game Maker's Toolkit, 2025](https://www.youtube.com/watch?v=JZ9GRFD-mSc) |
| Rainbow Six Siege (2015) | Layers, cutters, edges, rubble | The outline of each hole, at the place of the hit | Ten players. Events are sent, and everyone cuts | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |
| Teardown (2022; playing together was added later) | Things made of small cubes | Which cubes are gone, and which parts come loose | Orders are sent, and everyone cuts. The rest is corrected | [Gustafsson, 2026](https://blog.voxagon.se/2026/03/13/teardown-multiplayer.html) |
| The Finals (2023) | Buildings of finished chunks | Whether they still stand | The server works out all movement and breaking | [The Ringer, 2024](https://www.theringer.com/2024/02/02/video-games/destruction-video-games-battlefield-bad-company-red-faction-battlebit-teardown-the-finals), [Game Maker's Toolkit, 2025](https://www.youtube.com/watch?v=JZ9GRFD-mSc) |

[Battlefield](../battlefield/README.md) also marks its craters in the ground. [Astroneer](../astroneer/README.md) and [Space Engineers](../space-engineers/README.md) let players change a field of numbers in place of a flat outline.

## Where the sources don't agree

- **Who was first?** L'Heureux calls players who reshape the surroundings "a definite first" for competitive shooters ([Ubisoft, 2016](https://news.ubisoft.com/en-us/article/4GHX2yepSaKkflLjLAlpwO/the-art-of-destruction-in-rainbow-six-siege-an-interview-with-julien-lheureux)). In Red Faction people cut holes in shared matches in 2001 ([Farris, 2001](https://www.redfactionwiki.com/wiki/Interview_with_Jeff_Farris_-_CVS), an interview kept by a fan wiki, because the magazine's page is gone).
- **What becomes of the rubble?** L'Heureux says that it's all ready-made and used again "super aggressively" ([L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I)). El Mansouri, on the same day, says that some is made by program and that most of it lies there for the whole round, up to three minutes, and longer against the computer ([El Mansouri, GDC 2016](https://www.youtube.com/watch?v=RAy8UoO2blc)). Both can be true if only the moving bodies are used again and the pictures of them stay. Neither says so.
- **Never the same twice, or always the same?** In Siege "explosions never happen the same way twice", says the blog ([Ubisoft, February 2020](https://www.ubisoft.com/en-gb/game/rainbow-six/siege/news-updates/1QkezaGoRkDWqcQ6duGvtk)). The talk asks for the same result each time from the same input ([L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I)). They fit together: the place is never quite the same, and the place decides.

## What the sources don't say

Which cutter belongs to which weapon, how large the holes are, and how many hits make a big one. Whether the big hole's place depends on the last hit, the middle of all or a fixed cell. How often walls really differed. What today's version still has of the system of 2016, after ten years and Siege X. How the computer-controlled players of recent years learn about holes. Whether rubble has ever been shared since.

An article by Trusted Reviews has a reason why floors open only for bullets. It doesn't open for us. The caption of the memory figures in L'Heureux's talk is garbled, so we leave them out.

## Versions

| Version | What changed in the holes | Source |
| --- | --- | --- |
| Before Siege | The naval forts in Assassin's Creed IV: Black Flag were the first thing that came out with RealBlast. L'Heureux calls them easy to manage beside cutting by program (Developer) | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I), [Ubisoft, 2016](https://news.ubisoft.com/en-us/article/4GHX2yepSaKkflLjLAlpwO/the-art-of-destruction-in-rainbow-six-siege-an-interview-with-julien-lheureux) |
| Demo, early 2013 | Glass, wood, brick, floors and ceilings break. Not online (Developer) | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |
| Release, late 2015 | Flat layers cut by program, holes that join, events in the host's order (Developer) | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |
| Year 1, Season 1 (2016) | Curved walls can be cut as well (Developer) | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I) |
| Year 5, Season 1 (2020) | Shrapnel makes holes that show where a blast came from. Bits of barricades get smaller (Developer) | [Ubisoft, February 2020](https://www.ubisoft.com/en-gb/game/rainbow-six/siege/news-updates/1QkezaGoRkDWqcQ6duGvtk), [Season Void Edge, 2020](https://www.ubisoft.com/en-gb/game/rainbow-six/siege/news-updates/seasons/voidedge) |
| Year 6, Season 2 (2021) | Single bullet holes in soft walls are closed to looks (Developer) | [Y6S2 Designer's Notes](https://www.ubisoft.com/en-us/game/rainbow-six/siege/news-updates/76KxHcLFOo2PdhSS4t1HmZ/y6s2-preseason-designers-notes) |
| Siege X, June 2025 | Gas pipes that explode, smoke detectors and metal detectors in every map, a new sound system, and a mode for two teams of six. The post doesn't mention changes to walls (Developer) | [Ubisoft, May 2025](https://news.ubisoft.com/en-gb/article/t63XgnGFUidxcAZQiPqoe/rainbow-six-siege-x-and-operation-daybreak-year-10-roadmap-reveal-details) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| If players change the world together, send what was done and not what came out. Then a hole costs the same few numbers, however large it is. All must do it in the same order | [`SEED-58`](../../general/randomness.md#SEED-58), [`SEED-45`](../../general/randomness.md#SEED-45) | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I), [Gustafsson, 2026](https://blog.voxagon.se/2026/03/13/teardown-multiplayer.html) |
| Do at once what comes out the same in any order. Leave to the host what counts, joins or asks what is there now | [`SEED-59`](../../general/randomness.md#SEED-59), [`SIM-1`](../../general/simulation.md#SIM-1) | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I), and this page's own model |
| Let each hole draw its random numbers from the place of the hit, not from a common row | [`SEED-3`](../../general/randomness.md#SEED-3), [`SEED-5`](../../general/randomness.md#SEED-5) | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I), and this page's own model |
| Let artists make the pattern of the break, not the broken thing, and lay it at the hit | [`MESH-33`](../../specific/meshes/README.md#MESH-33) | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I), [Müller, Chentanez and Kim, 2013](https://matthias-research.github.io/pages/publications/fractureSG2013.pdf) |
| Put a limit on how complicated damage can get. Join small holes, drop what nobody can use, or mend the oldest | [`MESH-32`](../../specific/meshes/README.md#MESH-32) | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I), [The Ringer, 2024](https://www.theringer.com/2024/02/02/video-games/destruction-video-games-battlefield-bad-company-red-faction-battlebit-teardown-the-finals), and this page's own model |
| Before you let players change the world, list all that was worked out from it in advance, and give each a way to hear of a change | [`TAX-96`](../../general/taxonomy.md#TAX-96), [`TAX-91`](../../general/taxonomy.md#TAX-91) | [L'Heureux, GDC 2016](https://www.youtube.com/watch?v=SjkQxowsL0I), [The Ringer, 2024](https://www.theringer.com/2024/02/02/video-games/destruction-video-games-battlefield-bad-company-red-faction-battlebit-teardown-the-finals), [Dion, 2017](https://www.gamedeveloper.com/design/game-design-deep-dive-dynamic-audio-in-destructible-levels-in-i-rainbow-six-siege-i-) |
| What isn't shared between computers must not be able to hide anybody | [`SEED-28`](../../general/randomness.md#SEED-28) | [Season Void Edge, 2020](https://www.ubisoft.com/en-gb/game/rainbow-six/siege/news-updates/seasons/voidedge), [Y6S2 Designer's Notes](https://www.ubisoft.com/en-us/game/rainbow-six/siege/news-updates/76KxHcLFOo2PdhSS4t1HmZ/y6s2-preseason-designers-notes) |
| Give each material one answer to "does it break?", and let the look alone tell it | [`TAX-66`](../../general/taxonomy.md#TAX-66) | [Granito, MCV, 2016](https://mcvuk.com/development-news/breaking-down-the-right-walls-ubisoft-montreal-on-texturing-rainbow-six-sieges-destructible-world/) |

## Tutorials and further reading

- `5` [How Games Do Destruction](https://www.youtube.com/watch?v=JZ9GRFD-mSc) (Mark Brown, Game Maker's Toolkit, October 2025, video; Analysis): six ways to break things in 19 minutes, with Siege in one sentence. Good for the difference between swapping, slicing, cubes and stress.
