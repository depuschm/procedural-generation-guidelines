# Marvel's Spider-Man: one Manhattan, built by people and programs at once

Marvel's Spider-Man is an action-adventure game by Insomniac Games. It came out on 7 September 2018 for PlayStation 4 ([Fitzgerald and Hastings, 2018](https://blog.playstation.com/2018/09/06/insomniac-interview-the-tech-behind-marvels-spider-man)). Players swing on webs through an open Manhattan, run up its towers, and walk past its shops. Two more games use the same city. Marvel's Spider-Man: Miles Morales (2020) covers it in snow, and Marvel's Spider-Man 2 (2023) adds parts of Brooklyn and Queens ([Halperin, 2024](https://www.youtube.com/watch?v=TOtjVHHK2ck)). This page is about that city, and not about swinging or story.

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

The city of 2018 has 544 roads, 1,202 alleys and 8,300 buildings ([Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE)). Its makers built it in about three years, in a studio of some 250 people who also worked on other games ([Ruskin, GDC 2019](https://www.youtube.com/watch?v=KDhKyIZd3O8)). They did it with programs that set down whole streets, and with people who changed the same streets by hand, at the same time. How do you do that without wiping out each other's work? The people who did it have told us, on several stages, and they don't pretend that it went smoothly.

- **People drew the lines, programs filled them.** A person drew a street as a curve and a house as an outline. A program put down asphalt, walls, ledges, traffic lights and crimes ([below](#who-laid-down-what)).
- **The plan was one thing after the other. It didn't hold.** Streets still changed when work on the houses beside them was well under way, and each change hit the neighbours ([below](#the-plan-and-what-became-of-it)).
- **One changed avenue reaches a fifth of the city.** By our calculation nine such changes are enough to touch half of all hand work once ([below](#how-far-a-change-reaches)).
- **The game's Manhattan is a fifth of the real one, but about as densely built.** It has fewer houses, and not smaller ones, as far as the numbers show ([below](#a-fifth-of-the-real-island)).
- **The question isn't solved.** In 2024, after three games, one of the makers said: "I don't think we've really cracked that problem" ([below](#how-hand-work-survives)).

**Terms.** *Houdini* is a program by SideFX for building 3D models with rules. A *tile* is a square of 128 × 128 m, the piece in which the city is loaded and worked on. A *prefab* is a finished group of parts that can be put down as one. *Markup* means invisible notes for the game, such as an edge that can be climbed. A *vignette* is a small scene in the street, such as an arrest. The makers call a *procedural* step one that a program does by rules. *Sunset Overdrive* (2014) is the studio's game before this one.

**A note on evidence.** Nearly everything here comes from people who built the city, and four of them speak about their own work. David Santiago wrote the systems that generate it. Josue Benavidez drew its first map. Ryan Benno dressed its houses. Xray Halperin came to games in 2016 ([CGWORLD, round table, 2024](https://cgworld.jp/article/202411-hmc-02.html)) and built tools for all three of these. Elan Ruskin, who works on the engine, sums up how the city was made and sends the listener to Santiago for the details. We read the talks as machine-made captions, which garble names, so we quote only what is clear. One further report is in Japanese. We found no independent study of how this city was generated. Nothing here comes from the game's files. Numbers of our own are marked, and [explained at the end](#how-our-numbers-were-made).

Related pages: [Far Cry 5](../far-cry-5/README.md) and [Ghost Recon Wildlands](../ghost-recon-wildlands/README.md) filled a countryside with the same software and remade it every night or every month. [Watch Dogs: Legion](../watch-dogs-legion/README.md) generates the people of a city, and [City of Gangsters](../city-of-gangsters/README.md) their families. The page on [cities](../../specific/cities/README.md) explains the usual order from roads to blocks to houses.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Insomniac Games. 7 September 2018 (PlayStation 4), Miles Morales on 12 November 2020 (PlayStation 4 and 5), Marvel's Spider-Man 2 on 20 October 2023 (PlayStation 5). Versions for PC came later (Developer, press) | [Fitzgerald and Hastings, 2018](https://blog.playstation.com/2018/09/06/insomniac-interview-the-tech-behind-marvels-spider-man), [Game Informer, 2020](https://gameinformer.com/2020/11/20/spider-man-miles-morales-is-missing-this-major-new-york-city-landmark) |
| Generates | Streets, pavements, the walls and roofs of ordinary houses, climbing edges, traffic, people, street furniture, signs, crimes, zones of echo, light samples, and the far view of the city ([Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers): game bits, game space and game systems) (Developer) | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE), [Halperin, 2024](https://www.youtube.com/watch?v=TOtjVHHK2ck) |
| When | In the studio. "Most of the data is pre-baked, not generated at runtime" (Developer) | [Halperin, 2024](https://www.youtube.com/watch?v=TOtjVHHK2ck) |
| Seed | We found no mention of a seed that players could choose. All of them get the same city | [Halperin, 2024](https://www.youtube.com/watch?v=TOtjVHHK2ck) |
| Approach | A chain of programs in Houdini and Python that read curves, outlines and settings made by people, and write files that people may change ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes); the words are this page's) (Developer) | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE), [Ruskin, GDC 2019](https://www.youtube.com/watch?v=KDhKyIZd3O8) |
| How dense | About 600,000 water tanks, antennas, fire escapes and the like, which is 72 for each building (our calculation). More than 350 kinds of shop fronts. Usually more than a thousand people in view, and about 180 cars, of which 25 drive (Developer) | [Ruskin, GDC 2019](https://www.youtube.com/watch?v=KDhKyIZd3O8), [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE) |
| Team | At most 15 people for the open world's art, usually 8 to 12. For the procedural tools one person in 2013 and two in 2016. In 2024 about ten people used Houdini all day, and 50 to 60 for about a fifth of theirs (Developer) | [Benno, GDC 2019](https://www.youtube.com/watch?v=RgUaPmDJ2r4), [Halperin, 2024](https://www.youtube.com/watch?v=TOtjVHHK2ck), [CGWORLD, round table, 2024](https://cgworld.jp/article/202411-hmc-02.html) |

## Adopted references

- `8` [Procedurally Crafting Manhattan for Marvel's Spider-Man](https://www.youtube.com/watch?v=4aw9uyj9MAE) (David Santiago, GDC 2019, video, 67 minutes; Developer): every generating system, the plan for their order, why the plan broke, and what replaced it. **Start here.**
- `7` [Building New York in Marvel's Spider-Man: It's Still Just Level Design](https://www.youtube.com/watch?v=Bix1nLgneR4) (Josue Benavidez, GDC 2019, video, 48 minutes; Developer): how the first map was drawn, and the tests that set the size of blocks, streets and parks.
- `7` [EPC2024: Ten Years of Tech Art for Marvel's Spider-Man](https://www.youtube.com/watch?v=TOtjVHHK2ck) (Xray Halperin, 2024, video, 38 minutes, title shortened; Developer): what was kept, changed and given up over three games.
- `7` [Marvel's Spider-Man: A Technical Postmortem](https://www.youtube.com/watch?v=KDhKyIZd3O8) (Elan Ruskin, GDC 2019, video, 63 minutes; Developer): how the city was loaded, drawn and squeezed onto a disc, with a short part on how it was generated.
- `6` [Marvel's Spider-Man: A Deep Dive Into the Look Creation of Manhattan](https://www.youtube.com/watch?v=RgUaPmDJ2r4) (Ryan Benno, Brian Mullen and Matt McAuliffe, GDC 2019, video, 94 minutes; Developer): houses, light and materials from the artists' side. The captions that we read stop before the end.
- `5` [Report on Halperin's two talks in Tokyo](https://cgworld.jp/article/202411-hmc-01.html) (Hirokazu Okawara, CGWORLD, November 2024, in Japanese, title ours; Developer, reported): the same story as the talk of 2024, with a few details more. A [second part](https://cgworld.jp/article/202411-hmc-02.html) has a round table.
- `5` [Making Insomniac's Spider-Man do what a spider can](https://www.gamedeveloper.com/design/making-insomniac-s-i-spider-man-i-do-what-a-spider-can) (Bryant Francis, interview with Ryan Smith, 2018; Developer interview): districts and Central Park as things to swing through.

## How it works

These are the steps for the game of 2018. The order is that of Santiago's talk, as far as it gives one. In truth many steps ran again and again, side by side.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Put down the landmarks.** A designer set the famous buildings first, then a few famous roads such as Park Avenue, and filled the rest with ordinary streets. The first sketch had one box for each block, and took a day or two | [A coarse map first](../../specific/cities/README.md#CITY-3) | Developer | [Benavidez, GDC 2019](https://www.youtube.com/watch?v=Bix1nLgneR4) |
| 2 | **Turn a drawing into curves.** A program read a drawn map and made curves for the roads. It also put boxes at random into the blocks. Colours in the drawing said how large they may be | [Drive every stage from maps](../../specific/cities/README.md#CITY-2) | Developer | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE) |
| 3 | **Give each street a size and a direction.** People set the avenues. The program chose the rest from shares, something like 70% one-way streets, and 70% of those with one lane to drive and one to park. Later, designers fixed the streets that a chase or a story needed | [Fix some, draw the rest](../../general/taxonomy.md#TAX-61) | Developer | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE) |
| 4 | **Lay the ground.** From the curves come streets, pavements and the sea wall. Extra curves and shapes cut into the ground or change its material. Each tile is sliced into 16 models. Central Park's ground was made by hand and then run through the same steps | [Roads](../../specific/cities/README.md#roads) | Developer | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE), [Halperin, 2024](https://www.youtube.com/watch?v=TOtjVHHK2ck) |
| 5 | **Rough out the houses.** Designers set heights and widths with boxes, until one could swing through. Where a gap stays between two houses, the program draws an alley | [Lots and buildings](../../specific/cities/README.md#buildings) | Developer | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE) |
| 6 | **Shape the houses.** Artists replace the boxes with outlines that are pulled upwards, with steps and corners. That takes 5 to 15 minutes for a house, sometimes 20 | [The mass before the façade](../../specific/cities/README.md#CITY-13) | Developer | [Benno, GDC 2019](https://www.youtube.com/watch?v=RgUaPmDJ2r4), [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE) |
| 7 | **Dress them.** The program covers the faces with pieces from a building kit, such as walls, windows and corners. It knows them by their names. It makes a roof to fit, and puts tanks and machines on it | [Shape grammars](../../general/grammars.md#GRAM-2) | Developer | [Benno, GDC 2019](https://www.youtube.com/watch?v=RgUaPmDJ2r4), [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE) |
| 8 | **Note where one can climb and swing.** Edges and volumes for webs are worked out from the finished house, also from one that was built or changed by hand | [Tactical data from the level](../../specific/behaviour/README.md#BHV-27) | Developer | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE), [Ruskin, GDC 2019](https://www.youtube.com/watch?v=KDhKyIZd3O8) |
| 9 | **Start the traffic.** Paths for people run from corner to corner, those for cars from crossing to crossing, with the turns that are allowed. Paths drawn by hand, as in a park, are joined in where they cross | [Networks](../../general/sampling.md#networks-between-points) | Developer | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE) |
| 10 | **Furnish the streets.** Lights, hydrants, trees, manholes and carts follow, and signs with the right street name at each corner | [Placing points](../../general/sampling.md#placing-points) | Developer | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE), [Halperin, 2024](https://www.youtube.com/watch?v=TOtjVHHK2ck) |
| 11 | **Place crimes and scenes.** 29 kinds of crimes and 25 kinds of vignettes have rules of their own, for more than 3,000 places each ([below](#strict-rules-and-loose-ones)) | [When something must have a place](../../general/taxonomy.md#TAX-62) | Developer | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE) |
| 12 | **Work out what follows from all this.** Zones of echo, samples of light, and a simple version of each house for the far view | [Pipelines of passes](../../general/taxonomy.md#pipelines-of-passes) | Developer | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE), [Halperin, 2024](https://www.youtube.com/watch?v=TOtjVHHK2ck) |
| 13 | **Finish by hand.** Artists swap pieces, build shop fronts and dress the streets. Since late in the project each shop front holds a version for day and one for night, and programs help to switch them | [Hand work where it counts](../../specific/terrain/README.md#TERR-22) | Developer | [Benno, GDC 2019](https://www.youtube.com/watch?v=RgUaPmDJ2r4) |
| 14 | **Do it again.** Data from everybody's last saved state is gathered about every day, and the programs run. Early on, the whole city was made anew overnight | [Regenerate on a schedule](../../general/taxonomy.md#TAX-22) | Developer | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE) |

In the demo you hold the pencil. You draw five streets as lines and some twenty houses as boxes, and one program after the other adds its part: streets and alleys, walls and windows, edges to climb on, lamps and letter boxes, traffic. Whatever you change, they work out anew. At the end something nice happens on a roof that meets the demands [below](#strict-rules-and-loose-ones), and things put there by hand are left hanging in the air. The town and most numbers are the demo's own:

<div class="demo" data-demo="a-city-from-lines-and-boxes" data-step="2" data-steps="1-8" markdown>

[Interactive demo: A city from lines and boxes, steps 1 to 8](../../demos/a-city-from-lines-and-boxes.html#step=2&steps=1-8)

</div>

Density is also a matter of loading. A tile may bring only 20 megabytes at once, because a new one is due every second or so when Spider-Man is fast. So shop interiors and potted plants wait. They come when the player slows down, since nobody sees them from five storeys up at full speed ([Ruskin, GDC 2019](https://www.youtube.com/watch?v=KDhKyIZd3O8), [Fitzgerald and Hastings, 2018](https://blog.playstation.com/2018/09/06/insomniac-interview-the-tech-behind-marvels-spider-man)).

## Who laid down what

| Part | What people laid down | What the program made of it | What people changed afterwards | Source |
| --- | --- | --- | --- | --- |
| Streets | Curves, with names that say what they are | Asphalt, pavement, kerbs, lanes, directions | Sizes and directions of chosen streets, crossings with five or six arms | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE), [Benavidez, GDC 2019](https://www.youtube.com/watch?v=Bix1nLgneR4), [Halperin, 2024](https://www.youtube.com/watch?v=TOtjVHHK2ck) |
| Ordinary houses | Outlines and heights, and the kit to use | Walls, corners, roof, climbing edges | Pieces, materials, shop fronts, ornaments | [Benno, GDC 2019](https://www.youtube.com/watch?v=RgUaPmDJ2r4) |
| Landmarks | Their place, and the building itself (the second is our reading) | Climbing edges, which it can work out for any building | | [Benavidez, GDC 2019](https://www.youtube.com/watch?v=Bix1nLgneR4), [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE) |
| Two prison islands | Everything, in the end | Nothing that stayed | | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE) |
| Central Park | The ground | Tiles, and shapes that tell the sound what one walks on | Paths, drawn as curves | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE) |
| Crimes | Rules for each kind, and how many a district needs | Places, props, paths for the enemies | Those that the program marked as doubtful, and others | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE), [Halperin, 2024](https://www.youtube.com/watch?v=TOtjVHHK2ck) |
| Echo | One district as a trial, in two or three days | Zones for all streets and gaps, renewed whenever the city changed | | [Halperin, 2024](https://www.youtube.com/watch?v=TOtjVHHK2ck) |
| Puddles | At first painted by hand | Then set where the ground is wet enough | Artists could paint over it | [Ruskin, GDC 2019](https://www.youtube.com/watch?v=KDhKyIZd3O8), [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE) |

The last line has a sequel. A trailer had shown a scene with a large puddle. When a later trailer showed the scene again, the puddle was gone, and "the internet lost its mind". People suspected that reflections had been cut to make the game faster. Ruskin asked 14 people in the studio and found the reason. The puddles had been painted by hand. That was too much work, so a program now placed them ([Ruskin, GDC 2019](https://www.youtube.com/watch?v=KDhKyIZd3O8)). This one wasn't among them (our reading). Whoever lets a program take over something that people have already seen should expect that they notice (our reading).

**How much did it save?** Benno compares one step. In Sunset Overdrive people covered a house with wall pieces by hand, and that took between 30 minutes and four hours. Now it takes 5 to 15 minutes ([Benno, GDC 2019](https://www.youtube.com/watch?v=RgUaPmDJ2r4)). For 8,300 buildings that means 4,150 to 33,200 hours against 690 to 2,075 (our calculation, if each house is done once). The time wasn't saved but spent: "all that additional time went into additional iterations" and more hand work, says Santiago ([Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE)). The tools cost time as well. Halperin names about a month for the street signs, two or three months for the tool that rebuilds parts of the city from their files, and at least a year for the far view ([CGWORLD, round table, 2024](https://cgworld.jp/article/202411-hmc-02.html)).

**The boxes were a detour.** At first Benno and the other artists got little from the program. One designer had to block out the whole city, and put down "a giant cube" where houses should stand. The program turned each into a huge building in a single style. Taking those apart was so much work that artists sometimes built the house by hand instead. Then Benno found out that the program could also read outlines, an old tool of the designers that artists hadn't used. A test house took 45 minutes, and a second time 45 minutes because the first was wrong. Within two days the art team had changed its way of working ([Benno, GDC 2019](https://www.youtube.com/watch?v=RgUaPmDJ2r4)). So the generator hadn't been too weak. It had been given too little (our reading).

## A fifth of the real island

Benavidez wanted the world "to feel like a real place", and wanted players to swing through it without getting stuck ([Benavidez, GDC 2019](https://www.youtube.com/watch?v=Bix1nLgneR4)). These two wishes pull in different directions. The answer was a series of tests, each for one question.

| Question | Test | Result | Source |
| --- | --- | --- | --- |
| How does a city of this size feel? | The first sketch, a box for each block | An answer after a day or two, to this one question | [Benavidez, GDC 2019](https://www.youtube.com/watch?v=Bix1nLgneR4) |
| How large is a block? | Cities with the same houses and different blocks | Between the real size and a small one | [Benavidez, GDC 2019](https://www.youtube.com/watch?v=Bix1nLgneR4) |
| How wide is a street? | An "almost infinitely long street" that gets wider and wider | Narrow streets are easy to swing in, but feel tight. The middle won | [Benavidez, GDC 2019](https://www.youtube.com/watch?v=Bix1nLgneR4) |
| How large is Central Park? | Several parks | Again in the middle. The park "defines the overall size of the island", says Smith, the game's director | [Benavidez, GDC 2019](https://www.youtube.com/watch?v=Bix1nLgneR4), [Smith, 2018](https://www.gamedeveloper.com/design/making-insomniac-s-i-spider-man-i-do-what-a-spider-can) |
| Do the measures hold everywhere? | Slices from all parts of the map, joined to a small city | It became the test ground for swinging | [Benavidez, GDC 2019](https://www.youtube.com/watch?v=Bix1nLgneR4) |

One measure was wrong all the same. When about half of one of the first districts was built, there was no room in the streets for the things that make a street. So the measures for streets were changed, and much of that district was done again. Benavidez blames their own focus on measures, which had left no room for the artists' work ([Benavidez, GDC 2019](https://www.youtube.com/watch?v=Bix1nLgneR4)).

The city was also made smaller. Strips were cut off at its sides, and it still felt right. Cuts in the middle were tried, too. They moved the landmarks, and the island no longer felt like Manhattan ([Benavidez, GDC 2019](https://www.youtube.com/watch?v=Bix1nLgneR4)). And where five or six streets meet, as in the south of the real island, the traffic program had no answer. There the makers closed one or two arms, with a building site or with parked cars ([Benavidez, GDC 2019](https://www.youtube.com/watch?v=Bix1nLgneR4)).

How much of the real Manhattan is left? We compared the makers' numbers with the city's own public data.

| | In the game | In the real Manhattan | Game to real | Source |
| --- | --- | --- | --- | --- |
| Area | 11.9 km² (726 tiles) | 59.1 km² of land | 20% | [Halperin, 2024](https://www.youtube.com/watch?v=TOtjVHHK2ck), [borough boundaries](https://data.cityofnewyork.us/City-Government/Borough-Boundaries/gthc-hcne/about_data), [our count](#how-our-numbers-were-made) |
| Buildings | 8,300 | 44,600 | 19% | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE), [City of New York, buildings](https://data.cityofnewyork.us/City-Government/BUILDING/5zhs-2jue/about_data) |
| Buildings per km² | 698 | 754 | 93% | [Our count](#how-our-numbers-were-made) |
| Groups of buildings that touch | 3,250 | about 7,600 | 43% | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE), [our count](#how-our-numbers-were-made) |
| Such groups per km² | 273 | 128 | 2.1 times | [Our count](#how-our-numbers-were-made) |

So, on average, the game doesn't shrink houses until the island fits. It takes a fifth of the land and puts about a fifth of the houses on it. But it breaks them up. For its area it has about twice as many separate groups of houses as the real city, and so more gaps. That fits the 1,202 alleys, which are "mostly fictitious", says Santiago ([Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE)). Ruskin jokes that the real Lower Manhattan has seven, and gives the reason for the others: crime needs an alley to take place in ([Ruskin, GDC 2019](https://www.youtube.com/watch?v=KDhKyIZd3O8)). The comparison has limits. Some tiles at the shore hold water. We take what Santiago calls an edifice, the "contiguous buildings or structures within a block", for the same thing as our groups. And another maker gives another number of buildings ([below](#what-the-numbers-count)).

## The plan, and what became of it

The plan had three phases ([Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE)).

1. **The layout.** Designers draw roads and boxes. Programs fill them, so that one can swing through at once ([Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE)).
2. **The bulk.** Artists shape the houses, district by district, and programs make nearly everything else. In this phase nobody touches by hand what a program makes. People change what goes in: curves, outlines, settings. Otherwise they are "at the risk of losing work" ([Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE)).
3. **The polish.** All is approved and locked. People work by hand, and programs only renew what follows, such as light and climbing edges ([Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE)).

The aim was 80%: people should have at most a fifth of the work that they'd usually have ([Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE)).

It was a good plan for a team that finishes its city evenly. This one couldn't. Missions, demos and milestones each needed other places, so a polished tile lay beside a rough one. Artists who gave a neighbourhood its character wanted other streets than the plan. And one other street meant other traffic, other crimes, other pavements in several districts. Santiago had expected trouble at the shore, where little happens. What came was "a domino effect beyond what we imagined" ([Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE)).

Benavidez saw the same from the other side. The city was so large that its final art had to begin almost at once. So designers had to build their missions into streets that were already finished: "we ended up doing things quicker on the art side than we could keep up with on the design side" ([Benavidez, GDC 2019](https://www.youtube.com/watch?v=Bix1nLgneR4)). Planners and artists were each too early for the other.

It took several meetings over weeks to agree on something new ([Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE)):

- **Sort the steps by what they need, not by what they make.** A traffic light needs only a road and a corner. A letter box must also keep away from alleys, bus stops and crossings. As long as one program places both, a new alley touches the traffic lights, too. So each got a step of its own ([Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE)).
- **Free each tile from its neighbours**, as far as that goes, so that one can work on it alone ([Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE)).
- **Lock each thing** as soon as all that it needs is locked ([Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE)).
- **Give up districts.** Any patch of neighbouring tiles that has come far enough can go on ([Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE)).
- **Split what has two sets of rules.** If a crime may happen in the street or on a roof, these are two steps, because roofs are ready later than streets ([Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE)).

Even so, the roads were locked only in late January 2018, and the ground was last generated in late June, a little over two months before the game was in the shops ([Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE)). If work began three years before the release, as Ruskin says, the roads stayed open for 80% of that time (our calculation).

The aim of 80% was exceeded, says Santiago. By how much, and how it was measured, we didn't find ([Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE)). Benno says of the houses alone that the program brought them "more than halfway there" ([Benno, GDC 2019](https://www.youtube.com/watch?v=RgUaPmDJ2r4)).

## How far a change reaches

What is a domino effect, in numbers? The makers don't say. But they give enough to work it out. A change concerns its own tiles and those around them, because the contents of a tile depend at least on its neighbours. Even a moved crime can touch nine tiles ([Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE)). We took a plain rectangle of 45 × 16 tiles, 5.8 km long and 2 km wide, with 720 tiles like the game. Then we asked how many changes it takes until half of all hand work lies in a tile that had to be made again after the work was done.

| One change of | Tiles | Share of the city | Changes until half of the hand work is touched | Source |
| --- | --- | --- | --- | --- |
| An avenue from end to end | 135 | 19% | 9 | [Our calculation](#how-our-numbers-were-made) |
| A cross street from shore to shore | 48 | 7% | 24 | [Our calculation](#how-our-numbers-were-made) |
| An alley or a crime within one tile | 9 | 1.3% | 136 | [Our calculation](#how-our-numbers-were-made) |

Here hand work and changes arrive evenly over the whole time. One avenue does as much as fifteen alleys. What to lock first depends on what you count. For the harm that is left over, it's the reach times the number of changes still to come. For the harm saved by each change that you forbid, only the reach matters, and then the avenues come first.

Two of the cures were to free each tile from its neighbours and to lock things early. Which one does more? We tried both with nine changed avenues.

| Changes of avenues come | A change also redoes the neighbours | A change redoes its own tiles only | Source |
| --- | --- | --- | --- |
| at any time | 52% | 24% | [Our calculation](#how-our-numbers-were-made) |
| only in the first 80% of the time | 41% | 19% | [Our calculation](#how-our-numbers-were-made) |
| only in the first third | 17% | 8% | [Our calculation](#how-our-numbers-were-made) |

A lock after a third of the time does a little more than cutting the reach to a third, and both together do the most. If a piece of work counts again each time that it's touched, the two cures do the same. But the lock must really be early. At 80%, where the game's roads were locked, it saves only a fifth of the harm. So if changes came evenly, the lock can't have been what helped most in this game. More must have come from freer tiles, and from steps that leave hand work alone (our reading). The calculation knows only tiles. It doesn't know that a road may move by a metre or by a block, that most changes may have come early, or that people work where the camera looks. "Touched" means that somebody has to look again, not that all is lost.

Changes didn't come evenly, by Santiago's account. Artists asked for other roads while they worked their way through the districts ([Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE)). Then an early lock saves much less. The demo has a town in which people finish one street after the other, and only streets where they have begun still move. There a lock after a third of the year leaves 71% of the visits and not a third, and one at 80% leaves 95%. Freeing the squares from their neighbours helps in every kind of year alike (the demo's own counts).

<div class="demo" data-demo="the-street-that-moves-last" data-step="5" data-steps="1-7" markdown>

[Interactive demo: The street that moves last, steps 1 to 7](../../demos/the-street-that-moves-last.html#step=5&steps=1-7)

</div>

## How hand work survives

| Means | How it works | Where it ends | Source |
| --- | --- | --- | --- |
| **Change what goes in** | Move the curve or the outline, and let the program do the rest | Small corrections that no setting covers | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE) |
| **Mark what a program made** | What carries the mark can be made again at any time without harm to hand work | Things that belong together must hang together. Otherwise somebody puts cans beside a generated cart, the program moves the cart, and there are "floating soda cans". The example is invented, but similar things happened | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE) |
| **Read the result back** | Houses go out as readable files, are changed by hand, and come back. The program then adds only climbing edges and the like | Unusual houses still need them by hand | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE), [Ruskin, GDC 2019](https://www.youtube.com/watch?v=KDhKyIZd3O8), [Halperin, 2024](https://www.youtube.com/watch?v=TOtjVHHK2ck) |
| **Take it out for good** | Artists may cut a part off from the programs | From then on they do everything there themselves | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE) |
| **Keep paint apart from the model** (Marvel's Spider-Man 2) | Dirt and wear are stored in a block of space around the house instead of in its corners. They stay when the model changes | Coarse, with one to four dots for each metre | [Halperin, 2024](https://www.youtube.com/watch?v=TOtjVHHK2ck) |
| **Talk** | Names that say what is what, and agreements about who works where | It holds as long as everybody keeps to it (our reading) | [Halperin, 2024](https://www.youtube.com/watch?v=TOtjVHHK2ck), [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE) |

Ruskin calls going back and forth between program and hand "cyclic and annoying", and says that it was bearable because all tools read the same plain format, JSON. It hadn't been chosen for that. The studio had once wanted to build its tools as web pages, and the format was left over ([Ruskin, GDC 2019](https://www.youtube.com/watch?v=KDhKyIZd3O8)).

Is it solved? In 2024 somebody in the audience asked Halperin about it. Once artists begin to change things, one has to be careful, was the answer, because "it's easy to kind of stomp over that with a procedural system". Much comes down to names, or to "just talking to people". And then: "I don't think we've really cracked that problem" ([Halperin, 2024](https://www.youtube.com/watch?v=TOtjVHHK2ck)). The makers of Ghost Recon Wildlands, another studio, had put it more strictly in 2017: when you build on top of what a program made, "you have to lock it", or your changes are gone with the next update ([Martinez and Delassus, 2017](https://80.lv/articles/procedural-technology-in-ghost-recon-wildlands)).

## Strict rules and loose ones

One kind of crime happens on roofs, with enemies who have jet packs. For it the program looks for a roof with 64 m² of free space. Within 40 m there must be two more roofs of this kind, at most 20 m higher or lower, with a clear way between them. Paths lead from each roof down to the street ([Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE)).

Santiago's advice on such rules is unusual: don't make them perfect. A perfect rule takes for ever to write. It also finds too few places, and then somebody has to notice that crimes are missing and find spots for them. It's better, for example, to put all 160 crimes on the map, some of them badly, than 120 good ones. "We don't need to be 100% accurate", because people go over it anyway. Moving something is less work than missing it ([Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE)). Three things keep this from becoming a mess:

- **The program says how sure it is.** What it doubts is marked. This grew into a check for the whole city, also for things made by hand ([Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE)).
- **It repairs only what is certain.** A starting point for people inside a solid house is deleted if it's useless, and moved if it can be saved. In all other cases a person decides ([Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE)).
- **What isn't settled sleeps.** Doubtful things stay in the files but don't appear in the game until somebody has mended them ([Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE)).

In 2024 Halperin showed the same for vignettes. A program compares the boxes around the things in a scene with the city around it and marks what may overlap. A person then looks at each case. The rule for an arrest is short: at least 150 m from the next one, on the other side of the street, and more than 9 m from a crossing ([Halperin, 2024](https://www.youtube.com/watch?v=TOtjVHHK2ck)).

How strict is the rule with the three roofs? We asked the real Manhattan, with the outlines and heights of its 44,600 buildings.

| Buildings that still qualify, if there must be | 64 m² of roof, whatever its shape | Room for a circle of 64 m² | Source |
| --- | --- | --- | --- |
| room on the roof | 97% | 39% | [Our count](#how-our-numbers-were-made) |
| and two more such roofs within 40 m | 96% | 38% | [Our count](#how-our-numbers-were-made) |
| and these at most 20 m higher or lower | 92% | 33% | [Our count](#how-our-numbers-were-made) |
| and nothing taller in between | 91% | 32% | [Our count](#how-our-numbers-were-made) |

The rule sounds strict, but in a dense city three of its four conditions cost little. All depends on what "free space" means. Counted as area, nine of ten buildings will do. Counted as a round place to fight in, a third. So before you loosen a rule, find out which of its conditions throws the most away. On real roofs there are also tanks and stairs, which aren't in the data, so fewer would do.

The same count shows why such crimes break so easily. Within 40 m of a typical building stand 20 others (9 to 33 for the middle 80%). Each of them can turn the result around. And whoever looks 40 m around a point in a grid of 128 m sees 2.6 tiles on average. Only one point in seven has all it needs in its own tile (our calculation).

## Three games in one city

| | 2018 | Miles Morales, 2020 | Marvel's Spider-Man 2, 2023 | Source |
| --- | --- | --- | --- | --- |
| Tiles | 720 or 726 | 735 | 1,794 | [Halperin, 2024](https://www.youtube.com/watch?v=TOtjVHHK2ck) |
| New for the city | | Snow and ice. Clues for enemies who jump from roof to roof | Brooklyn and Queens, sand after one battle, a black growth after another | [Halperin, 2024](https://www.youtube.com/watch?v=TOtjVHHK2ck) |
| Changes in the story | Extra layers of objects for each act. Fragile: they hung on names, and the far view hardly supported them | The same | Each object says in which state of the world it appears. The far view follows | [Halperin, 2024](https://www.youtube.com/watch?v=TOtjVHHK2ck) |
| Wetness, dirt, ice | Painted into the corners of the models | The same | In blocks of space around houses and ground | [Halperin, 2024](https://www.youtube.com/watch?v=TOtjVHHK2ck) |
| Puddles | Objects set by a program | | Part of the ground's material. The old objects were deleted | [Halperin, 2024](https://www.youtube.com/watch?v=TOtjVHHK2ck), [CGWORLD, 2024](https://cgworld.jp/article/202411-hmc-01.html) |
| The far view | Made in Houdini, with some help by hand | The same, in finer quality | Made by the studio's own tools and "fairly automated". The old way was "no longer viable" | [Halperin, 2024](https://www.youtube.com/watch?v=TOtjVHHK2ck), [Kircher, GDC 2024, abstract](https://gdcvault.com/play/1034403/) |
| Programs in artists' hands | Buttons in the editor that make a house or its far view anew | The same, and a tool that builds things along a curve, such as a road ramp or a row of trees | Houdini inside the level editor | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE), [Halperin, 2024](https://www.youtube.com/watch?v=TOtjVHHK2ck) |
| Light samples per tile | 4 | 4 (our reading) | 9 | [Halperin, 2024](https://www.youtube.com/watch?v=TOtjVHHK2ck) |

What stayed is the network of curves for the streets. The ground, the traffic, the echo, the places where people appear and all street signs come from it. For Brooklyn and Queens it simply grew ([Halperin, 2024](https://www.youtube.com/watch?v=TOtjVHHK2ck)). What was thrown away are mostly clever makeshifts (our reading): layers held together by names, paint that hung on corners, objects for puddles. Steps with a clear task found new uses. In 2020 a program measured kerbs and the feet of house walls, left out corners and driveways, and laid down pieces of snow of fitting length. Three years later the part for house walls laid down sand ([Halperin, 2024](https://www.youtube.com/watch?v=TOtjVHHK2ck)).

A landmark can also be lost. The Chrysler Building stood in the game of 2018. It then got new owners, talks about its use failed, and since 2020 another tower stands in its place ([Game Informer, 2020](https://gameinformer.com/2020/11/20/spider-man-miles-morales-is-missing-this-major-new-york-city-landmark)).

## What the numbers count

The makers don't always give the same number. That's no scandal, but one should know it before quoting.

| What | Who says what | Our reading | Source |
| --- | --- | --- | --- |
| Tiles in 2018 | About 800 (Fitzgerald, 2018), 700 (Ruskin), 726 and, later in the same talk, 720 (Halperin) | Round numbers beside exact ones. 726 or 720 may differ by special tiles, but nobody explains it | [Fitzgerald and Hastings, 2018](https://blog.playstation.com/2018/09/06/insomniac-interview-the-tech-behind-marvels-spider-man), [Ruskin, GDC 2019](https://www.youtube.com/watch?v=KDhKyIZd3O8), [Halperin, 2024](https://www.youtube.com/watch?v=TOtjVHHK2ck) |
| Buildings in 2018 | "Over 8,300" (Santiago), 8,300 (Ruskin, Halperin), over 9,800 (Benno, who adds that nobody is quite sure) | We use 8,300. With 9,800 the city would be 9% denser than the real one instead of 7% less | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE), [Ruskin, GDC 2019](https://www.youtube.com/watch?v=KDhKyIZd3O8), [Halperin, 2024](https://www.youtube.com/watch?v=TOtjVHHK2ck), [Benno, GDC 2019](https://www.youtube.com/watch?v=RgUaPmDJ2r4) |
| Buildings per tile | Five to eight in most tiles (Benno) | 8,300 on 726 tiles would be 11. Perhaps groups are meant, or tiles in the centre with large houses | [Benno, GDC 2019](https://www.youtube.com/watch?v=RgUaPmDJ2r4) |
| Size | 6 × 3 km of space to play in (Santiago), 5.5 km from north to south (Ruskin) | The island isn't a rectangle. The tiles add up to 11.9 km², not 18 | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE), [Ruskin, GDC 2019](https://www.youtube.com/watch?v=KDhKyIZd3O8) |
| Size in 2023 | The area "nearly doubled", with 1,794 tiles | That is 2.5 times as many tiles. The river may explain it. We found no explanation | [Halperin, 2024](https://www.youtube.com/watch?v=TOtjVHHK2ck) |
| Time for the ground | One hour to prepare and about five to generate (Santiago), about seven (Ruskin) | They agree well. At two minutes a tile it needs a day on one computer, so about five ran at once | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE), [Ruskin, GDC 2019](https://www.youtube.com/watch?v=KDhKyIZd3O8) |
| Time for one kind of thing in the whole city | About 25 minutes (Santiago), about 40 (Ruskin) | Two people, two memories, or two dates | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE), [Ruskin, GDC 2019](https://www.youtube.com/watch?v=KDhKyIZd3O8) |

## What the sources don't say

- We found no source that says how much of the finished city a program made and how much people did. The 80% is an aim, and the makers say only that they passed it ([Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE)).
- We found no rule for how the building kits are chosen for a house beyond the artist's choice, and none for how the pieces are fitted to a face whose length they don't divide ([Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE), [Benno, GDC 2019](https://www.youtube.com/watch?v=RgUaPmDJ2r4)).
- We found no list of the rules for the crimes. Two are told as examples ([Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE), [Halperin, 2024](https://www.youtube.com/watch?v=TOtjVHHK2ck)).
- We found no number for what the new order saved, or for how much work was lost before it ([Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE)).
- How Brooklyn and Queens were laid out, we found only in outline. In 2024 Santiago gave a talk on the tools of Marvel's Spider-Man 2, with "successful and less than successful examples". We found no version of it that we could read ([Santiago, GDC 2024, abstract](https://gdcvault.com/play/1034803/Technical-Artist-Summit-Procedural-Tool)).
- The tests by players and by the quality team are hardly mentioned. One lighting artist says that testers looked for crimes that would happen in the dark ([Mullen, GDC 2019](https://www.youtube.com/watch?v=RgUaPmDJ2r4)).

## Versions

| Date | What happened to the city | Source |
| --- | --- | --- |
| 2014 | Sunset Overdrive: roads and pavements by program, houses covered by hand, a map of hexagons | [Benno, GDC 2019](https://www.youtube.com/watch?v=RgUaPmDJ2r4), [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE) |
| January to March of one year, by 2015 | The first map of Manhattan, in about three months. The year isn't named, but in 2015 the studio measured how much memory a tile in Hell's Kitchen took | [Benavidez, GDC 2019](https://www.youtube.com/watch?v=Bix1nLgneR4), [Ruskin, GDC 2019](https://www.youtube.com/watch?v=KDhKyIZd3O8) |
| October 2017 to March 2018 | Layers for day, night and the acts of the story, from the idea to the finished system | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE) |
| Late January 2018 | The roads are locked | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE) |
| Late June 2018 | The ground is generated for the last time | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE) |
| 7 September 2018 | Marvel's Spider-Man | [Fitzgerald and Hastings, 2018](https://blog.playstation.com/2018/09/06/insomniac-interview-the-tech-behind-marvels-spider-man) |
| 12 November 2020 | Miles Morales, in winter, without the Chrysler Building | [Halperin, 2024](https://www.youtube.com/watch?v=TOtjVHHK2ck), [Game Informer, 2020](https://gameinformer.com/2020/11/20/spider-man-miles-morales-is-missing-this-major-new-york-city-landmark) |
| 20 October 2023 | Marvel's Spider-Man 2. Manhattan was revised, too | [Benavidez, 2023](https://press-start.com.au/features/2023/10/20/we-spoke-to-insomniac-about-bringing-new-york-to-life-in-marvels-spider-man-2/), [Game Informer, 2020](https://gameinformer.com/2020/11/20/spider-man-miles-morales-is-missing-this-major-new-york-city-landmark) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Lock first what reaches furthest, such as roads, and let people polish only what can no longer change under their hands | [`TAX-92`](../../general/taxonomy.md#TAX-92), [`TAX-53`](../../general/taxonomy.md#TAX-53), [`TERR-9`](../../specific/terrain/README.md#TERR-9) | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE), [Martinez and Delassus, 2017](https://80.lv/articles/procedural-technology-in-ghost-recon-wildlands), [our calculation](#how-our-numbers-were-made) |
| Cut the generator where the needs differ. Two things belong into one step only if they need the same things | [`TAX-21`](../../general/taxonomy.md#TAX-21) | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE) |
| Work out climbing edges, echo and the far view from the finished city, hand work included, and do it again by program | [`TAX-91`](../../general/taxonomy.md#TAX-91), [`TAX-51`](../../general/taxonomy.md#TAX-51) | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE), [Ruskin, GDC 2019](https://www.youtube.com/watch?v=KDhKyIZd3O8) |
| If the program isn't sure, let it put the thing down, mark it, and keep it asleep until a person has looked | [`TAX-62`](../../general/taxonomy.md#TAX-62), [`TAX-67`](../../general/taxonomy.md#TAX-67) | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE), [Halperin, 2024](https://www.youtube.com/watch?v=TOtjVHHK2ck) |
| Before you loosen a rule, count what each of its conditions throws away | [`TAX-29`](../../general/taxonomy.md#TAX-29) | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE), [our count](#how-our-numbers-were-made) |
| Let people give the shape and the program the skin. Try out what people can feed into it before you judge it | [`TERR-22`](../../specific/terrain/README.md#TERR-22), [`CITY-13`](../../specific/cities/README.md#CITY-13) | [Benno, GDC 2019](https://www.youtube.com/watch?v=RgUaPmDJ2r4) |
| To make a real city smaller, cut at its rim, make the blocks a little smaller, and leave the middle and the landmarks where they are. Then compare how densely both are built | [`TERR-46`](../../specific/terrain/README.md#TERR-46), [`CITY-3`](../../specific/cities/README.md#CITY-3) | [Benavidez, GDC 2019](https://www.youtube.com/watch?v=Bix1nLgneR4), [our count](#how-our-numbers-were-made) |
| Test the width of a street with everything that will stand in it, not only with the way people move | [`CITY-24`](../../specific/cities/README.md#CITY-24) | [Benavidez, GDC 2019](https://www.youtube.com/watch?v=Bix1nLgneR4) |
| Do one district by hand before you write the program. Then you know what it has to make, and what it saves | [`TAX-82`](../../general/taxonomy.md#TAX-82) | [Halperin, 2024](https://www.youtube.com/watch?v=TOtjVHHK2ck) |

## How our numbers were made

**The real Manhattan.** The City of New York publishes the outline and the height of every building ([City of New York, buildings](https://data.cityofnewyork.us/City-Government/BUILDING/5zhs-2jue/about_data)) and the area of its boroughs without water ([borough boundaries](https://data.cityofnewyork.us/City-Government/Borough-Boundaries/gthc-hcne/about_data)). We took all entries of the kind "building" whose lot lies in the borough of Manhattan, on 27 December 2026. These are 44,600. Entries of other kinds, such as garages, aren't counted (569), and small islands that belong to the borough are. The city records buildings of more than about 37 m² and 3.7 m in height, and divides rows without a visible border along the lots ([notes on the data](https://raw.githubusercontent.com/CityOfNewYork/nyc-geo-metadata/master/Metadata/Metadata_BuildingFootprints.md)). For 47 buildings it gives no height; in our count they don't qualify. The borough has 59.1 km² of land. A group is a set of buildings of which each is at most half a metre from the next. We found 7,575 groups, and a second program that measures differently 7,596. With one metre there are about 350 fewer. The game's area is 726 × 128 m × 128 m, without regard to the water in some tiles.

**The reach.** The city is a rectangle of 45 × 16 tiles. An avenue takes a random column, a cross street a random row, an alley a random tile. With neighbours, one more tile on each side is touched, less at the rim. Work arrives evenly in time and space. Each change comes at a random moment before the lock, and all moments are equally likely. The number of changes is the same with an early lock as with a late one, so an early lock doesn't win by forbidding changes. The first program works the shares out exactly. The second, written apart in another language, plays the events one by one, 3,000 times for each setting, with 720 pieces of work (600 times for alleys). The largest difference between the two is 0.4 percentage points.

**The roofs.** A building's height above sea level is its ground plus its roof. Two roofs are "within 40 m" if their outlines come that close at one point. A free circle of 64 m² has a radius of 4.5 m, and we look for one every half metre. "Nothing taller in between" means: on the shortest line between two roofs stands no third building that is more than 2 m higher than both. Buildings side by side count as different roofs. If we join those that touch and differ by at most 1 m in height, and ask for two *other* roofs, 90% and 31% remain instead of 91% and 32%. The second program, also written apart, tested 20,000 random buildings and got 97.0, 96.3, 92.0 and 91.5% for the first column, and 38.5, 37.6, 32.7 and 32.2% for the second. We also made the limits harder. With 20 m instead of 40, 86% and 25% remain. With 5 m in height instead of 20, 79% and 21%. The room on the roof always cost the most when it's counted as a circle.

**The surroundings of a point.** A circle with a radius of 40 m in a grid of 128 m touches 1 + 4 × 40 ÷ 128 + π × 40² ÷ 128² = 2.6 tiles on average. It stays within one tile if its centre is at least 40 m from each side, and that is (48 ÷ 128)² = 14% of all places.

None of this says how the game's own roofs are made. We don't have them, and wouldn't look for them in its files.
