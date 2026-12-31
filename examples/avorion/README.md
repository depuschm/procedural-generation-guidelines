# Avorion: ships grown part by part, and why so many became sticks

Avorion is a space game about trade, mining and war in which ships and stations are built from blocks. Blocks can have any size, and what is shot off breaks off ([Steam](https://store.steampowered.com/app/445220/Avorion/)). Players build their own ships. The rest is made by the program while they explore: all other ships, the stations, the peoples (called factions) and the sectors of the galaxy ([Boxelware, avorion.net](https://www.avorion.net/)). Konstantin Kronfeldner, known as koonschi, began it as a hobby and later founded the studio Boxelware. It entered early access on 23 January 2017 ([koonschi, December 2016](https://community.boxelware.com/index.php?/topic/449-new-trailer-and-steam-store-page-live/)). Version 1.0 came out on 9 March 2020 ([Boxelware, avorion.net](https://www.avorion.net/)), and version 2.6 in December 2026 ([Boxelware, December 2026](https://store.steampowered.com/news/app/445220/view/679643473055320294)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

For three years players met generated ships that were long and thin as sticks and spun when they were hit. This page asks where these sticks came from, what cures them, and whether a cure costs what the makers wanted most: that one can tell a faction by its ships. In short:

- **A ship grows from one block.** The program hangs ready-made parts on connector points, again and again. People built the parts in the game's own editor ([cepheni, May 2022](https://community.boxelware.com/index.php?/topic/8795-stylegeneratorlua/)).
- **The team names two causes for the sticks**: too few parts with several connectors, and a choice that took the end points "way too often" ([cepheni, May 2022](https://community.boxelware.com/index.php?/topic/8795-stylegeneratorlua/)). By [our model](#where-do-the-sticks-come-from) each can do it alone. More parts with several connectors cure the first. They cure the second if an end point is the end of a chain. If it's the place farthest out, they help only when many parts close a branch.
- **A limit on the shape, tested before each part, is the cheapest cure.** In [our model](#what-does-a-cure-cost) it takes all sticks away, and factions stay as easy to tell apart as before. But if most parts close a branch, it gets stuck and has to start again.
- **How much a look needs in common depends on who looks.** Say half of all parts are the same in every ship of a faction. [Our simplest viewer](#can-one-tell-the-factions-apart) then names the right one of eight 56 times in 100, and three others do so 80 to 95 times. A sign that is seen at once, such as a colour, helps them all.

A note on evidence. The makers have written a lot about what changed and little about how it's done. "We won't bore you with the internals", koonschi wrote about the new generator ([koonschi, 25 February 2020](https://community.boxelware.com/index.php?/topic/6022-update-0322-generator-rework-amp-endgame-content-release-february-26th-2020/)). Its script is "one of the few scripts that isn't openly available", because it's "a big selling point" ([cepheni, May 2022](https://community.boxelware.com/index.php?/topic/8795-stylegeneratorlua/)). So the account of how a ship grows rests on one answer in the forum, by a member of the team. Nothing here comes from the game's files, and we left out what players found in them. Forum posts are marked Developer when the team wrote them, and Observed when players did.

Related pages: [Beat Hazard](../beat-hazard/README.md) also hangs parts on marked places, and its first ships looked like a mess. In [Cloud Gardens](../cloud-gardens/README.md) the parts of a plant take turns. [Limit Theory](../limit-theory/README.md) pulls ships out of simple solids, and [Spaceship Generator](../spaceship-generator/README.md) asks each face of a hull which way it looks.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Boxelware. Free early versions, for instance 0.4 in August 2013, early access on 23 January 2017, version 1.0 on 9 March 2020, 2.0 in September 2021 | [koonschi, August 2013](https://community.boxelware.com/index.php?/topic/73-version-04-is-out/), [koonschi, December 2016](https://community.boxelware.com/index.php?/topic/449-new-trailer-and-steam-store-page-live/), [Boxelware, avorion.net](https://www.avorion.net/), [cepheni, September 2021](https://community.boxelware.com/index.php?/topic/7724-update-20-is-finally-out/) |
| Generates | Ships and stations ([meshes](../../specific/meshes/README.md)), factions with their styles and areas, sectors ([space](../../specific/space/README.md)), and turrets with drawn values. In the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers) that is game bits and game space (this page's sorting) | [Boxelware, avorion.net](https://www.avorion.net/), [koonschi, January 2020](https://community.boxelware.com/index.php?/topic/5937-new-ship-generator-teaser-trailer/), [koonschi, February 2019](https://community.boxelware.com/index.php?/topic/5275-beta-branch-patch-021-patchnotes/) |
| When | A sector when somebody first enters it, ships also during play | [koonschi, April 2019](https://steamcommunity.com/app/445220/discussions/0/1679189548068216837/), [koonschi, August 2017](https://community.boxelware.com/index.php?/topic/3588-dev-progress-multithreading-update/) |
| Seed | One for the galaxy, which players can read and use again. Shipyards take a seed of their own, a number or a word since October 2016. Turret factories have one too, and since version 2.2 a button draws it anew | [Forum, February 2022](https://steamcommunity.com/app/445220/discussions/0/3184610952510377685/), [koonschi, October 2016](https://community.boxelware.com/index.php?/topic/349-patchnotes-october-15th-2016/), [koonschi, July 2022](https://community.boxelware.com/index.php?/topic/8886-update-22-into-the-rift-dlc-patch-notes/) |
| Approach | Constructive: growth from a first block by hanging on parts that people made. Online, with mixed authorship ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes), the terms are this page's) | [cepheni, May 2022](https://community.boxelware.com/index.php?/topic/8795-stylegeneratorlua/) |

## Adopted references

- `7` [stylegenerator.lua](https://community.boxelware.com/index.php?/topic/8795-stylegeneratorlua/) (forum, with an answer by cepheni of the Boxelware team, May 2022; Developer): the only account of how a ship is put together, in one paragraph. The other posts of the thread rest on the game's scripts. **Start here.**
- `6` [New Ship Generator Teaser Trailer](https://community.boxelware.com/index.php?/topic/5937-new-ship-generator-teaser-trailer/) (koonschi, January 2020; Developer): what a faction's style holds, and what it's for.
- `6` [Beta Branch Patch 0.32](https://community.boxelware.com/index.php?/topic/5993-beta-branch-patch-032-generator-improvements-endgame-content-and-tons-more/) (koonschi, February 2020; Developer): the notes to the new generator, with the kinds of ships and what stays as it was.
- `6` [Some Background on the new Map Commands](https://community.boxelware.com/index.php?/topic/7704-some-background-on-the-new-map-commands/) (koonschi, September 2021; Developer): why sectors come first in this engine, and what that costs.
- `5` [Beta Branch Patch 0.29](https://community.boxelware.com/index.php?/topic/5831-beta-branch-patch-029-preliminary-notes/) (koonschi, November 2019; Developer): what a sector will hold can be foretold without making it.
- `5` [Dev Progress: Multithreading Update](https://community.boxelware.com/index.php?/topic/3588-dev-progress-multithreading-update/) (koonschi, August 2017; Developer): what part of the time goes into the plan of a ship.
- `5` [Interview with koonschi](https://community.boxelware.com/index.php?/topic/2142-interview-with-koonschi-german-entwickler-interview-mit-koonschi-deutsch/) (forum, February 2017; a German video interview by Dad, summed up in English by Fox): how the game grew out of a ship generator. We couldn't open the video.
- `4` [Problems with stick-like ships](https://community.boxelware.com/index.php?/topic/3074-problems-with-stick-like-ships/) (forum, April to May 2017; Observed): players for and against the sticks.

## How it works

The order is partly this page's. No source gives the whole of it. The steps describe the generator since version 0.32 (February 2020), unless another date stands there.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Areas before sectors.** Most of the galaxy is made from the bottom up: "sectors are generated first, everything else comes from them". The areas of the factions are an exception and come from above. Since 2.0 each area has an inner part, safe and full of factories, and an outer part with more empty sectors | [Outside first, inside later](../../general/taxonomy.md#TAX-98) | Developer (July and September 2021) | [koonschi, September 2021](https://community.boxelware.com/index.php?/topic/7704-some-background-on-the-new-map-commands/), [koonschi, July 2021](https://community.boxelware.com/index.php?/topic/7338-update-20-preliminary-patch-notes-summary/) |
| 2 | **Foretell a sector.** Since 0.29 the program can work out "most of the content of a sector, without having to generate it", such as which factories it will have. Prices around it follow from that | [Outside first, inside later](../../general/taxonomy.md#TAX-98) | Developer (November and December 2019) | [koonschi, November 2019](https://community.boxelware.com/index.php?/topic/5831-beta-branch-patch-029-preliminary-notes/), [koonschi, December 2019](https://community.boxelware.com/index.php?/topic/5873-update-0295-supply-amp-demand-economy-and-difficulty/) |
| 3 | **Give the faction a style.** Its ships share colour, structure and features "like spikes" | [A common parent](../../specific/characters/README.md#CHAR-32) | Developer (January 2020) | [koonschi, January 2020](https://community.boxelware.com/index.php?/topic/5937-new-ship-generator-teaser-trailer/) |
| 4 | **Give each kind of craft a look.** There are styles for the plain ship, the miner, the freighter and the carrier, and one for each type of station. A faction can have several types of ships. Those of one type are "very similar to each other, but not completely alike" | [A common parent](../../specific/characters/README.md#CHAR-32) | Developer (January and February 2020) | [koonschi, January 2020](https://community.boxelware.com/index.php?/topic/5937-new-ship-generator-teaser-trailer/), [koonschi, February 2020](https://community.boxelware.com/index.php?/topic/5993-beta-branch-patch-032-generator-improvements-endgame-content-and-tons-more/) |
| 5 | **Set the first block.** The ship begins with one "root block" | [Growth from a root](#where-do-the-sticks-come-from) | Developer (May 2022) | [cepheni, May 2022](https://community.boxelware.com/index.php?/topic/8795-stylegeneratorlua/) |
| 6 | **Hang on parts.** The program tries to attach part templates, for instance a nose, an engine or an arm with solar panels. A new part can only go to a connector point, and brings connector points of its own | [Parts with slots](../../specific/meshes/README.md#MESH-11) | Developer (May 2022) | [cepheni, May 2022](https://community.boxelware.com/index.php?/topic/8795-stylegeneratorlua/) |
| 7 | **Do it again** "with that and multiple iterations", until a ship or a station stands. When it stops isn't told | Growth in rounds | Developer (May 2022) | [cepheni, May 2022](https://community.boxelware.com/index.php?/topic/8795-stylegeneratorlua/) |
| 8 | **Set size and material by place.** Ships grow towards the centre of the galaxy. Since 2019 only the three latest materials of a region are used, so that no iron ship turns up among better ones | [Growth with distance](../../specific/terrain/README.md#TERR-13), turned towards the middle | Developer (October 2016, February 2019) | [koonschi, October 2016](https://community.boxelware.com/index.php?/topic/349-patchnotes-october-15th-2016/), [koonschi, February 2019](https://community.boxelware.com/index.php?/topic/5275-beta-branch-patch-021-patchnotes/) |
| 9 | **Bring it into play.** The plan of blocks took 80 to 98 in 100 parts of the time that a new ship needed. So since August 2017 it's made beside the running game | [A budget for work during play](../../general/taxonomy.md#TAX-3) | Developer (August 2017, before the new generator) | [koonschi, August 2017](https://community.boxelware.com/index.php?/topic/3588-dev-progress-multithreading-update/) |
| 10 | **Leave the known world alone.** New styles only appear in sectors that nobody has seen yet. The same held for new parts in 2022: "only affects newly discovered factions" | [Old land stays](../../specific/terrain/README.md#TERR-43) | Developer (February 2020, July 2022) | [koonschi, February 2020](https://community.boxelware.com/index.php?/topic/5993-beta-branch-patch-032-generator-improvements-endgame-content-and-tons-more/), [koonschi, July 2022](https://community.boxelware.com/index.php?/topic/8886-update-22-into-the-rift-dlc-patch-notes/) |

The demo shows steps 3 to 7 with a box of eight parts of our own. Hang the first ship together by hand, then let the program draw the parts, and at last take two parts out of the box and see the ships turn into sticks:

<div class="demo" data-demo="a-ship-grows-from-one-block" data-step="3" data-steps="1-8" markdown>

[Interactive demo: how a spaceship grows from a single block, steps 1 to 8](../../demos/a-ship-grows-from-one-block.html#step=3&steps=1-8)

</div>

## How the makers fought bad ships

The ship generator is older than the game. By Fox's summary of the interview, Kronfeldner wanted a game like the X series with generated ships and first wrote a program for them. Then they showed it to a friend: all these ships made of little boxes! The friend asked why players shouldn't build with the boxes ([forum, February 2017](https://community.boxelware.com/index.php?/topic/2142-interview-with-koonschi-german-entwickler-interview-mit-koonschi-deutsch/)).

What the first generator did wrong can be read from the players' complaints. What was done about it stands in the notes to each version:

| Date | What happened | Source |
| --- | --- | --- |
| May 2016 | A tester finds "several layers of similar blocks" on generated ships. koonschi: "this is a result of the generator, and it's not a bug" (Developer) | [Forum, May 2016](https://community.boxelware.com/index.php?/topic/252-stacked-generated-ships-085-windows-server/) |
| July 2016 | Tchey finds that all ships "look too similar". Aki thinks that few basic shapes and one square main hull are the reason. koonschi promises freighters with "a more distinct style". But: "Since players have unique designs in mind, their ships will also have unique designs" (Observed; Developer) | [Forum, July 2016](https://community.boxelware.com/index.php?/topic/309-general-design-not-very-readable/) |
| January 2017 | The generator is changed "to allow more different builds and less idiotic ships" (Developer) | [koonschi, January 2017](https://community.boxelware.com/index.php?/topic/462-patchnotes-january-14th-2017/) |
| March 2017 to February 2020 | The sticks. They spin when hit and are hard to hit again. NovaRemnant would call nearly "every single other randomly generated ship" beautiful. John Battlefield speaks of a ship 250 times as long as it's wide, TESL4 of "stick armadas" (Observed) | [Forum, March 2017](https://community.boxelware.com/index.php?/topic/2596-some-more-tweaks-to-the-ship-generator/), [Forum, February 2018](https://steamcommunity.com/app/445220/discussions/0/2860219962097280063/), [Forum, on the way to 1.0, February 2020](https://community.boxelware.com/index.php?/topic/5970-its-official-avorion-leaving-early-access-on-march-9th-2020/) |
| 13 February 2020 | The new generator comes to the test version, with styles for factions and for kinds of craft (Developer) | [koonschi, February 2020](https://community.boxelware.com/index.php?/topic/5993-beta-branch-patch-032-generator-improvements-endgame-content-and-tons-more/) |
| 21 February 2020 | "Slightly reduced randomness of new ship generator" (Developer) | [koonschi, 21 February 2020](https://community.boxelware.com/index.php?/topic/6010-beta-branch-patch-0321-patchnotes/) |
| 23 February 2020 | Headquarters and military stations no longer get cranes and containers "randomly generated all over the place" (Developer) | [koonschi, 23 February 2020](https://community.boxelware.com/index.php?/topic/6015-beta-branch-patch-0322-patchnotes/) |
| 1 March 2020 | "De-weirdified several ship styles", and a repair for "degenerated ships" (Developer) | [koonschi, 1 March 2020](https://community.boxelware.com/index.php?/topic/6050-beta-branch-patch-0331-patchnotes/) |
| 7 March 2020 | A repair for generated ships that couldn't turn properly (Developer) | [koonschi, 7 March 2020](https://community.boxelware.com/index.php?/topic/6097-beta-branch-update-0335-patchnotes/) |
| July 2021 | The developer schiebi: "We used to joke a lot about stickships", "but then we fixed them. If you encounter a generated stick ship in the future, please share it" (Developer) | [Discord Q&A, July 2021, transcript](https://community.boxelware.com/index.php?/topic/7367-transcript-from-dev-qa-on-discord-7292021/) |
| July 2022 | More parts for ships and stations, and better-looking bridges (Developer) | [koonschi, July 2022](https://community.boxelware.com/index.php?/topic/8886-update-22-into-the-rift-dlc-patch-notes/) |

As far as these posts show, the judges were people: testers, players and the team. We found no source that says that the program itself looks at a finished ship and throws it away.

One fault shows what a style has to survive. In the first test version FuryoftheStars found a faction whose freighters had engines. After a restart of the server its new freighters had none, and the engines never came back. It happened again in several new galaxies with the same seed ([forum, on a fault, February 2020](https://community.boxelware.com/index.php?/topic/5994-beta-032-ship-generator-bug/), Observed). A week earlier koonschi had named "factions saving their own styles" among the things that still needed work ([koonschi, 6 February 2020](https://community.boxelware.com/index.php?/topic/5970-its-official-avorion-leaving-early-access-on-march-9th-2020/)). That the two belong together is our guess.

## Where do the sticks come from?

This is the team's explanation: "We didn't have enough parts with multiple connector points and the generator selected end points way too often" ([cepheni, May 2022](https://community.boxelware.com/index.php?/topic/8795-stylegeneratorlua/)). That's two causes in one sentence. Which of them does the harm, and are more parts a cure for both? We built a toy to find out. It isn't the game, and its parts are plain cubes.

A ship starts with one cube that has an open connector on each of its six sides. In every step the program picks one open connector and hangs a cube on it. A new cube is one of three kinds. A **joint** has open connectors on its five other sides. A **bar** has one, straight on. A **cap** has none. The right and the left half are mirror images. The ship is finished at 40 cubes. If its longest side is at least four times as long as the next longest, we call it a stick. The table counts the sticks among 100 ships.

| Joints among 100 parts | A: any open connector, by lot | B: the same, but 40 of 100 parts are caps | C: every second time the place farthest from the first cube | D: every second time the end of the longest chain | Source |
| --- | --- | --- | --- | --- | --- |
| 0 | 0 | 78 | 29 | 29 | [our model](#how-our-numbers-were-made) |
| 2 | 0 | 52 | 31 | 25 | [our model](#how-our-numbers-were-made) |
| 5 | 0 | 29 | 35 | 20 | [our model](#how-our-numbers-were-made) |
| 10 | 0 | 11 | 41 | 15 | [our model](#how-our-numbers-were-made) |
| 20 | 0 | 2 | 50 | 8 | [our model](#how-our-numbers-were-made) |
| 40 | 0 | under 1 | 56 | 3 | [our model](#how-our-numbers-were-made) |

**What counts is how many connectors are open.** In column A there isn't a single joint in the first row, and still there are no sticks. The first cube has six open sides, and a lot treats them alike. In column B the caps close one side after another, until the ship can only grow where a connector is left. Here the team's first cause is at work alone, and more joints cure it. The first block matters as well. If it's open only at the front and the back, column A has 34 sticks at 5 joints, and under 1 at 40 ([our model](#how-our-numbers-were-made)).

**The second cause has two readings.** The team doesn't say what it means by an end point. If it's the end of the longest chain of parts (D), more joints help. Of the five connectors at the tip only one goes straight on, and a lot decides among them. (If the straight one is always preferred there, 3 sticks become 25.) If it's the place farthest out (C), more joints make it worse. That surprised us. The reason is one connector: a joint at the tip is also open straight on, and that place is again the farthest. When we took this one connector away from the joints, 56 sticks became 3 ([our model](#how-our-numbers-were-made)).

**Real pools have caps, too.** A nose or an engine may well end a branch. With 40 caps among 100 parts, joints help in case C as well: from 24 sticks at 5 joints to 3 at 40. Probably that's because a cap closes the tip ([our model](#how-our-numbers-were-made)). So the team's cure can have worked for both causes. cepheni doesn't say whether they changed the choice as well.

**A ship that grows by more parts gets worse, if the choice is to blame.** In case C with 5 joints there are 26 sticks among 100 ships of 20 cubes, 35 at 40 cubes and 85 at 160. In case D it stays between 16 and 24. In case B size helps in the end: 29 at 40 cubes, 30 at 80, 22 at 160 and 10 at 640 ([our model](#how-our-numbers-were-made)). Ships in Avorion get bigger towards the centre ([koonschi, October 2016](https://community.boxelware.com/index.php?/topic/349-patchnotes-october-15th-2016/)). If the old generator did that with more parts and looked for the farthest place, the largest ships were the worst. We found no source that says how it did it.

The next demo builds the same with loads that a pelican carries, flat and not in space. It shows the two causes side by side, tries one cure at a time on both, and lets the loads grow to 640 pieces. The numbers differ from those of the ships, and the directions are the same.

<div class="demo" data-demo="the-load-that-grew-into-a-pole" data-step="5" data-steps="3-7" markdown>

[Interactive demo: The load that grew into a pole, steps 3 to 7](../../demos/the-load-that-grew-into-a-pole.html#step=5&steps=3-7)

</div>

## What does a cure cost?

We took case C with 5 joints, which has 35 sticks in 100 ships, and changed one thing at a time. The third column gives the ship in the middle of the list: how many times its longest side is the next longest. The last column looks ahead to the next section: how often a viewer names the right faction out of eight if half of the parts are the same in all its ships.

| What is changed | Sticks in 100 | Longest side, ship in the middle | Starts for one ship | Right faction in 100 | Source |
| --- | --- | --- | --- | --- | --- |
| Nothing | 35 | 3.4 | 1 | 65 | [our model](#how-our-numbers-were-made) |
| 40 joints in place of 5 | 56 | 4.2 | 1 | 75 | [our model](#how-our-numbers-were-made) |
| The farthest place only every fourth time | 3 | 1.9 | 1 | 62 | [our model](#how-our-numbers-were-made) |
| Always by lot | 0 | 1.2 | 1 | 45 | [our model](#how-our-numbers-were-made) |
| Always the nearest place | 0 | 1.0 | 1 | 54 | [our model](#how-our-numbers-were-made) |
| Throw a finished stick away and start again | 0 | 2.8 | 1.5 | 65 | [our model](#how-our-numbers-were-made) |
| While building, refuse a place that would make a stick | 0 | 2.9 | 1 | 67 | [our model](#how-our-numbers-were-made) |
| The same, but refuse from twice as long on | 0 | 1.7 | 1 | 69 | [our model](#how-our-numbers-were-made) |

**Refusing beats throwing away, as long as another connector is open.** Both ways test the same thing. One does it after the last part, the other before each part. In case C the second needs no new starts. The first gets dear with size: 1.5 starts for a ship at 40 cubes, 2.2 at 80 and 6.9 at 160. In case B it's the other way round. There the caps leave few connectors, and if the last one is refused, the ship is stuck. With 5 joints refusing takes 1.5 starts and throwing away 1.4 at 40 cubes, and 2.9 against 1.4 at 160 ([our model](#how-our-numbers-were-made)). In Avorion the plan was the slowest part of a new ship in 2017 ([koonschi, August 2017](https://community.boxelware.com/index.php?/topic/3588-dev-progress-multithreading-update/)).

**Pure chance costs character, and so does the nearest place.** If the place is always drawn by lot, the ships all grow the same way to every side, and this viewer confuses more factions: 45 right answers in place of 65. With two of the better viewers of the next section the nearest place costs most. The one that slides the outlines falls from 86 to 62 there, and to 74 by lot. The one that lays first cube on first cube falls from 89 to 63, and to 76 by lot. A limit on the shape costs nothing with any of the three, and taking the farthest place less often hardly anything ([our model](#how-our-numbers-were-made)).

**Try a cure at full size, and on both causes.** The farthest place every fourth time leaves 3 sticks in 100 at 40 cubes, but 9 at 160 and about 60 at 640. And the nearest place cures only case C. In case B it makes more sticks, 36 in place of 29 at 40 cubes and 78 in place of 22 at 160, probably because the caps close the middle first and one long arm is left ([our model](#how-our-numbers-were-made)).

**Recognisable isn't the same as good.** More joints alone gave the best score in the last column and the most sticks ([our model](#how-our-numbers-were-made)).

All of this the program can know in time. While it builds, it has the open connectors, their distance and the size so far. Only the viewer's answer is out of its reach.

Where the limit is tested, what it costs, how the loads crowd under it and whether they all look the same afterwards can be tried in the demo:

<div class="demo" data-demo="the-load-that-grew-into-a-pole" data-step="8" data-steps="8-10" markdown>

[Interactive demo: The load that grew into a pole, steps 8 to 10](../../demos/the-load-that-grew-into-a-pole.html#step=8&steps=8-10)

</div>

## Can one tell the factions apart?

"Our goal is that players can recognize a faction by their ships", koonschi wrote in January 2020 ([koonschi, January 2020](https://community.boxelware.com/index.php?/topic/5937-new-ship-generator-teaser-trailer/)). A month later: "Factions can be recognized by their ships and stations now" ([koonschi, February 2020](https://community.boxelware.com/index.php?/topic/5993-beta-branch-patch-032-generator-improvements-endgame-content-and-tons-more/)). A week after that, the generator got a little less random ([koonschi, 21 February 2020](https://community.boxelware.com/index.php?/topic/6010-beta-branch-patch-0321-patchnotes/)). How much a style fixes and how much it leaves free, we found nowhere. So we asked our toy, this time with healthy ships (by lot, 40 joints). A viewer has seen three ships of each faction and is shown a new one. It compares outlines from above and from the side, all scaled to the same length, and names the faction of the most similar ship. The viewer is a small program. People see more, such as spikes and names, and they also forget.

| What the ships of a faction share | 2 factions | 4 | 8 | 16 | Source |
| --- | --- | --- | --- | --- | --- |
| Nothing (a guess) | 50 | 25 | 13 | 6 | [our model](#how-our-numbers-were-made) |
| The first 10 of 40 cubes | 68 | 44 | 28 | 17 | [our model](#how-our-numbers-were-made) |
| The first 20 | 85 | 70 | 56 | 43 | [our model](#how-our-numbers-were-made) |
| The first 30 | 97 | 91 | 86 | 79 | [our model](#how-our-numbers-were-made) |
| Three numbers: how gladly it grows in length, width and height | 77 | 55 | 35 | 22 | [our model](#how-our-numbers-were-made) |
| The three numbers and the first 20 cubes | 94 | 85 | 74 | 62 | [our model](#how-our-numbers-were-made) |
| One of eight colours, by lot, and nothing else | 94 | 83 | 66 | 44 | [our model](#how-our-numbers-were-made) |
| The colour and the first 20 cubes | 98 | 94 | 89 | 80 | [our model](#how-our-numbers-were-made) |

- **For this viewer half in common isn't enough.** With 8 factions it takes 30 of 40 cubes to be right 86 times in 100. For other viewers it is, as the next table shows ([our model](#how-our-numbers-were-made)).
- **Three numbers are worth less than half a ship, but they add to it.** With both, 56 becomes 74 ([our model](#how-our-numbers-were-made)).
- **To this viewer a colour is worth more than half a ship, up to 8 factions.** Colours by lot fail only because two factions may get the same. If neighbours are dealt different ones, that mistake is gone ([our model](#how-our-numbers-were-made)). Whether Avorion sees to that isn't told.
- **Fewer neighbours help, too.** With 4 factions in place of 8, the shared half gives 70 in place of 56 ([our model](#how-our-numbers-were-made)). In 2019 Boxelware cut the number of factions and gave each a much larger area. The reason was diplomacy, not looks ([koonschi, August 2019](https://community.boxelware.com/index.php?/topic/5574-beta-branch-patch-026/)).

**How much hangs on the viewer?** A lot. Our first viewer makes all ships equally long and lays box on box. If one ship has a cube more at the bow, everything that it shares with another is shifted. So we showed the same ships of 8 factions to three more viewers.

| Who looks | 10 of 40 cubes shared | 20 | 30 | Only the three numbers | 20 shared, but the new ship has 160 | Source |
| --- | --- | --- | --- | --- | --- | --- |
| The viewer above: all ships equally long, box on box | 28 | 56 | 86 | 35 | 23 | [our model](#how-our-numbers-were-made) |
| True size, slid until the outlines fit best | 38 | 80 | 99 | 37 | 28 | [our model](#how-our-numbers-were-made) |
| True size, first cube on first cube | 57 | 92 | 100 | 34 | 52 | [our model](#how-our-numbers-were-made) |
| The same, but asks what the three known ships have in common | 64 | 95 | 100 | not asked | 55 | [our model](#how-our-numbers-were-made) |

So half in common can be plenty or too little. A player doesn't know where a strange ship began to grow, but can slide and compare in the mind, and may look for what stays the same. Which of the four comes closest to a player, we don't know.

The next demo asks the same of hats. One program compares whole pictures, and one asks what the known hats of a village have in common. Rings that half of a hat shares help the first hardly at all, because everything that stays free drowns them. A ribbon helps both.

<div class="demo" data-demo="whose-hat-is-this" data-step="4" data-steps="3-6" markdown>

[Interactive demo: Whose hat is this?, steps 3 to 6](../../demos/whose-hat-is-this.html#step=4&steps=3-6)

</div>

**Bigger by adding or by scaling?** Say a viewer knows the ships of eight factions at 40 cubes, 20 of them shared, and meets one with 160. If it grew by more cubes, the shared part is only an eighth of it, and the right answers fall from 56 to 23, and with the best of our viewers from 95 to 55. If each cube was made larger instead, the outline is the same and nothing is lost ([our model](#how-our-numbers-were-made)). Avorion's blocks "can be arbitrarily scaled" ([Boxelware, avorion.net](https://www.avorion.net/)), so the second way is open to it. We found no source that says which way it takes.

## The galaxy around the ships

- **How many places.** A magazine speaks of "potentially generating 1 million sectors" ([Little, Magnetic Magazine, March 2023](https://magneticmag.com/2023/03/why-you-should-play-avorion-in-2023/)). We found no number by the makers.
- **Made on arrival.** Sectors "only get generated when you actually enter them, to save disk space" ([koonschi, April 2019](https://steamcommunity.com/app/445220/discussions/0/1679189548068216837/)). That can take several seconds ([koonschi, February 2017](https://steamcommunity.com/app/445220/discussions/6/135508662498433955/)). The wait before a jump is there "to mask sector loading and generation time" ([koonschi, May 2019](https://community.boxelware.com/index.php?/topic/5417-update-0222-reconstruction-tokens/)).
- **Half known, then mostly known.** In April 2019 the content of a sector was "half-random", above all its factories ([koonschi, April 2019](https://steamcommunity.com/app/445220/discussions/0/1679189548068216837/)). Since the end of 2019 most of it can be foretold, and goods get dear or cheap by what lies around ([koonschi, December 2019](https://community.boxelware.com/index.php?/topic/5873-update-0295-supply-amp-demand-economy-and-difficulty/)).
- **A ring that shuts off the middle.** Rifts cut the centre off from the rest ([Boxelware, press kit](https://www.avorion.net/press/sheet.php?p=avorion)). How far out they lie, the makers' pages that we read don't say. A player reports from sector 148, −36, "right outside the barrier" ([forum, on a fault, February 2020](https://community.boxelware.com/index.php?/topic/5994-beta-032-ship-generator-bug/), Observed). That's 152 sectors from the centre, if it lies at 0, 0 (our sum).
- **Gates and islands.** When factions got larger areas in 2019, gates got a longer reach too, so that no part of a faction is cut off as an island ([koonschi, August 2019](https://community.boxelware.com/index.php?/topic/5574-beta-branch-patch-026/)).
- **Danger by distance.** Since October 2016 the size of ships grows more evenly up to the barrier, faster in the outer regions and slower in the inner ones ([koonschi, October 2016](https://community.boxelware.com/index.php?/topic/349-patchnotes-october-15th-2016/)). In July 2017 big ships at the centre had to lose their "50+ turrets" ([koonschi, July 2017](https://community.boxelware.com/index.php?/topic/3482-alliances-update-full-patchnotes/)). Inside the barrier the alien Xsotan have followed the strength of the players' own ships since 2018 ([koonschi, July 2018](https://community.boxelware.com/index.php?/topic/4706-beta-branch-patch-018-patchnotes-combat-update-pt-ii/)).
- **What is kept.** A backup saves only what the players have. The rest of the galaxy "is almost completely reset" when one goes back to it ([koonschi, February 2020](https://community.boxelware.com/index.php?/topic/5993-beta-branch-patch-032-generator-improvements-endgame-content-and-tons-more/)). The blocks themselves are cheap to keep: 2 to 5 MB of 130 for a full sector in memory. Scripts took most of the rest ([koonschi, May 2017](https://community.boxelware.com/index.php?/topic/3176-dev-progress-ii-out-of-sector-updates-amp-server-performance/)).

**Turrets with drawn values.** Vis complained in January 2020 that one never gets enough random turrets of a kind for a fleet, and that "an update resets all the turret factories", so that a good design is lost ([forum, on update 0.29.5, January 2020](https://community.boxelware.com/index.php?/topic/5873-update-0295-supply-amp-demand-economy-and-difficulty/), Observed). In November 2019 the makers had already made turrets and upgrades less random ([koonschi, November 2019](https://community.boxelware.com/index.php?/topic/5831-beta-branch-patch-029-preliminary-notes/)). In February 2020 factories learned to copy a turret from a blueprint ([koonschi, 26 February 2020](https://community.boxelware.com/index.php?/topic/6023-beta-branch-patch-0330-patchnotes/)). In 2022 came the button for a new seed ([koonschi, July 2022](https://community.boxelware.com/index.php?/topic/8886-update-22-into-the-rift-dlc-patch-notes/)).

## What players may change

"Most aspects of the craft generator are now controllable via scripts", say the notes of February 2020 ([koonschi, February 2020](https://community.boxelware.com/index.php?/topic/5993-beta-branch-patch-032-generator-improvements-endgame-content-and-tons-more/)). The script that joins the parts stays closed ([cepheni, May 2022](https://community.boxelware.com/index.php?/topic/8795-stylegeneratorlua/)). Faction packs go another way: they give a faction ships and stations that people have built, with size and material adjusted by the game ([koonschi, February 2020](https://community.boxelware.com/index.php?/topic/5993-beta-branch-patch-032-generator-improvements-endgame-content-and-tons-more/)). deep, who tried one, saw turrets land on places that the builder hadn't meant for them ([forum, on faction packs, February 2020](https://community.boxelware.com/index.php?/topic/6017-faction-pack-feedback/), Observed). Players without a design of their own get five generated ones since 2020 ([koonschi, February 2020](https://community.boxelware.com/index.php?/topic/5993-beta-branch-patch-032-generator-improvements-endgame-content-and-tons-more/)).

## What players said

- **On the sticks.** Masyaka calls them ugly, unrealistic and hard to destroy. Doc Savage NDMF answers that they "aren't ugly nor unrealistic at all", and wants "a few more like these" ([forum, April 2017](https://community.boxelware.com/index.php?/topic/3074-problems-with-stick-like-ships/), Observed).
- **On the new ships.** Vis finds them "much better looking" and "would still never use any of them" ([forum, on the trailer, January 2020](https://community.boxelware.com/index.php?/topic/5937-new-ship-generator-teaser-trailer/)). Abrasyve went back to the old version, because battles stuttered, and blames the many blocks. TESL4 calls the update great and doubts that cause: many old ships had hundreds of small blocks lying over each other ([forum, on speed, February 2020](https://community.boxelware.com/index.php?/topic/6033-0322-performance-issues/), all Observed).
- **On the whole.** The reviewer of Magnetic Magazine calls repetitiveness the "biggest criticism" that the game gets, and thinks that it can be warranted ([Little, March 2023](https://magneticmag.com/2023/03/why-you-should-play-avorion-in-2023/)). PC Gamer praises above all that one can choose the shape of one's own ship ([Bolding, PC Gamer, April 2020](https://www.pcgamer.com/avorion-this-is-the-chunky-space-sandbox-i-didnt-know-i-wanted/)).

## What the sources don't say

We found nothing on the following: how many part templates there are; how many connectors a part has, and which one is taken next; when a ship is finished; what happens if a part would run into another; how turrets and lights get their places; what numbers make up a style, how many styles there are, and whether two neighbours can look alike; whether a larger ship has more parts or larger ones; whether the program tests what it has made; how asteroids get their shape. And all statements on this page about connectors in Avorion rest on a single post ([cepheni, May 2022](https://community.boxelware.com/index.php?/topic/8795-stylegeneratorlua/)).

## Versions

| Version | What changed in generation | Source |
| --- | --- | --- |
| 0.6 (April 2014) | Pirates, rich asteroid fields and wrecks lie in hidden sectors that the map doesn't mark (as announced in March) | [koonschi, March 2014](https://community.boxelware.com/index.php?/topic/157-upcoming-features-for-version-06/) |
| Beta (October 2016) | Shipyards take words as seeds. Ships grow more evenly towards the barrier | [koonschi, October 2016](https://community.boxelware.com/index.php?/topic/349-patchnotes-october-15th-2016/) |
| Before early access (January 2017) | More different ships, "less idiotic" ones | [koonschi, January 2017](https://community.boxelware.com/index.php?/topic/462-patchnotes-january-14th-2017/) |
| Multithreading Update (August 2017) | Pirates and other enemies are generated beside the running game | [koonschi, August 2017, patch notes](https://community.boxelware.com/index.php?/topic/3590-multithreading-update-patchnotes/) |
| 0.21 (February 2019) | Only the three latest materials of a region. Turrets and fighters are made by scripts that people can change | [koonschi, February 2019](https://community.boxelware.com/index.php?/topic/5275-beta-branch-patch-021-patchnotes/) |
| 0.26 (August 2019) | Fewer factions with larger areas, gates with a longer reach | [koonschi, August 2019](https://community.boxelware.com/index.php?/topic/5574-beta-branch-patch-026/) |
| 0.29 (November 2019) | The content of a sector can be foretold. Regions with their own kinds of goods | [koonschi, November 2019](https://community.boxelware.com/index.php?/topic/5831-beta-branch-patch-029-preliminary-notes/) |
| 0.32 (February 2020) | New generator for ships and stations with styles. Faction packs | [koonschi, February 2020](https://community.boxelware.com/index.php?/topic/5993-beta-branch-patch-032-generator-improvements-endgame-content-and-tons-more/), [koonschi, 25 February 2020](https://community.boxelware.com/index.php?/topic/6022-update-0322-generator-rework-amp-endgame-content-release-february-26th-2020/) |
| 1.1 (June 2020) | Whoever founds a station can get a plan in the style of the faction that sold it | [koonschi, June 2020](https://community.boxelware.com/index.php?/topic/6441-beta-branch-patch-11-patchnotes/) |
| 1.3 (October 2020) | Prettier asteroids, with shapes tuned so that they hold as much ore as before | [koonschi, October 2020](https://community.boxelware.com/index.php?/topic/6751-beta-branch-patch-13-preliminary-patchnotes/) |
| 2.0 (2021) | Inner and outer parts of a faction's area | [koonschi, July 2021](https://community.boxelware.com/index.php?/topic/7338-update-20-preliminary-patch-notes-summary/) |
| 2.2 (July 2022) | More parts, better bridges, better shapes for fields of asteroids, for new discoveries only | [koonschi, July 2022](https://community.boxelware.com/index.php?/topic/8886-update-22-into-the-rift-dlc-patch-notes/) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| If a model grows by parts at connectors, look at two things separately: how many connectors each part brings, and which one is used next. More parts mend the first and not always the second | [`MESH-34`](../../specific/meshes/README.md#MESH-34). Close to it: [`WALK-6`](../../general/agents.md#WALK-6), where the choice of the next cell sets the look of a maze, and [`GRAM-15`](../../general/grammars.md#GRAM-15) | [cepheni, May 2022](https://community.boxelware.com/index.php?/topic/8795-stylegeneratorlua/), [our model](#where-do-the-sticks-come-from) |
| Set a limit for the finished form, and test it before each part, not after the last | [`CHAR-30`](../../specific/characters/README.md#CHAR-30) | [koonschi, 1 March 2020](https://community.boxelware.com/index.php?/topic/6050-beta-branch-patch-0331-patchnotes/), [our model](#what-does-a-cure-cost) |
| Before you call a style done, let somebody name the maker of a ship that they haven't seen. Compare how alike the results are before and after each rule | [`TAX-71`](../../general/taxonomy.md#TAX-71) | [koonschi, January 2020](https://community.boxelware.com/index.php?/topic/5937-new-ship-generator-teaser-trailer/), [our model](#can-one-tell-the-factions-apart) |
| Give the values that make up a look a common parent, here the faction, and let each ship differ from it only a little | [`CHAR-32`](../../specific/characters/README.md#CHAR-32) | [koonschi, January 2020](https://community.boxelware.com/index.php?/topic/5937-new-ship-generator-teaser-trailer/) |
| Give each faction one sign that is seen at once, and see to it that neighbours don't get the same | [`TAX-100`](../../general/taxonomy.md#TAX-100) | [koonschi, January 2020](https://community.boxelware.com/index.php?/topic/5937-new-ship-generator-teaser-trailer/), [our model](#can-one-tell-the-factions-apart) |
| Restart the program in your test, and compare what the same seed gives before and after | [`SEED-41`](../../general/randomness.md#SEED-41) | [Forum, on a fault, February 2020](https://community.boxelware.com/index.php?/topic/5994-beta-032-ship-generator-bug/) |
| Bring new parts and styles only where nobody has been, and say so | [`TERR-43`](../../specific/terrain/README.md#TERR-43) | [koonschi, July 2022](https://community.boxelware.com/index.php?/topic/8886-update-22-into-the-rift-dlc-patch-notes/) |
| Work out what a place will hold without building it. Prices, maps and missions can then speak of it | [`TAX-98`](../../general/taxonomy.md#TAX-98) | [koonschi, December 2019](https://community.boxelware.com/index.php?/topic/5873-update-0295-supply-amp-demand-economy-and-difficulty/) |

## How our numbers were made

**Growing a ship.** The ship stands on a grid of cubes. The first cube lies in the middle plane and has open connectors on all six sides. The program builds only the right half. Each cube outside the middle plane has a twin on the left, and in the middle plane the left connector isn't listed, since it's the twin of the right one.

One step goes like this. First strike out all open connectors whose place is already filled. Then choose one of those left. In columns A and B each has the same chance. In C a coin decides each time: heads means the connector whose place is farthest from the first cube in a straight line, tails means by lot. In D heads means the connector with the most parts between it and the first cube. A lot decides among equals. Then put a cube there, and its twin, and draw its kind: a joint with the chance in the table, a cap with a chance of 0 (in column B 40 in 100), otherwise a bar. If the connector just used was the only open one, a cap becomes a bar. A bar that arrives in the middle plane from the right has no free side left.

The ship is done at 40 cubes, twins included. Because a step can add two, some have 41. If no connector is left before that, it is started again. That happened to at most 3 in 1,000 ships, in column B only. The sides are those of the smallest box around the ship. Each number of the first table rests on at least 40,000 ships.

**Does it hang on our settings?** We repeated columns B, C and D with 10, 20, 80 and 160 cubes, with 3 and 6 in place of four times, without the mirror, with a first cube open only at the front and the back, with bars three cubes long, with the end chosen every fourth time, three times in four and always, and with 20 and 60 caps. In all of them joints cured B and D: 10 sticks in 100 or fewer remained at 40 joints. In C they never did, as long as the end was chosen at least every second time: 18 or more remained. In three cases they helped a little (10 cubes, 27 to 21; the narrow first cube, 70 to 55; long bars, 42 to 31). A third reading, always the newest connector, behaves like D: 46 sticks at 5 joints, 5 at 40.

**The cures.** A place is refused if the box around the ship would grow by it, its longest side would then be over four cubes, and at least four times (or twice) the next longest. It stays open and may be used later. Thrown away is what is a stick when finished, and for the last column also a shared start that is one. The nearest place is found like the farthest, with a lot among equals.

**The viewer.** For each round we make new factions. A faction's shared start is grown once by the same rules, with its open connectors, and each ship goes on from there. After three ships of each faction come four new ones, each from a faction drawn by lot. For the three numbers each faction draws one for each axis between a quarter and four, evenly on a scale of ratios. An open connector is then chosen with a chance in proportion to the number of its axis, for forward and back, for the sides, or for up and down. Each faction draws one of eight colours by lot. The viewer sees two pictures of 16 by 16 pixels, from above and from the side. The longest side of the ship fills the picture, the box sits in the middle, and a pixel is filled if any part of a cube falls into it. The difference of two ships is the share of pixels that are filled in only one of them, among those filled in at least one, over both pictures. The viewer looks only at ships of the same colour, and a lot decides among equals. For each number we asked at least 20,000 times, so they can be off by one. With a coarser picture in shades of grey all numbers but those for growth stay within two points. If the viewer has seen only one ship of each faction, the shared half gives 43 in place of 56, with ten ships 67. The other three see each cube as one pixel. The second slides each of the two outlines by itself, by up to eight cubes each way. The fourth keeps only the pixels that all three known ships of a faction have. A new ship gets a point for each of them that it has, and loses three for each that it lacks. For the numbers of these three we asked at least 6,000 times, for the 99 only 2,800 times, so they can be off by two.

**Checks.** A second program in another language, which keeps no list of connectors and looks through all cubes for free sides in each step, gave the same within chance. For ships of 5, 6 and 7 cubes it also went through every way of growing in cases C and D and added up the chances exactly. The first program agreed there too. The colours can be worked out: with 8 factions and 8 colours it's 1 − (7/8)⁸ = 66 in 100. **An error of ours:** the first viewer took one point in the middle of each pixel. Thin ships fell between the points and left an empty picture. The second program stopped on that. With the new rule the factions of case C are easier to tell apart than we had first found (65 in place of 50). **A second error of ours:** until 28 December 2026 this page had only the first viewer. It said that half in common isn't enough, and that pure chance costs the most character. Neither holds in general. The program for the demo on hats, which was written separately, showed it and agrees with the second and third viewer. Until that day this page had also tried its cures only on case C. The second demo tried them on case B, where refusing and the nearest place do worse. A third program of ours gives the same numbers for the ships.

**What the toy can't show.** Real parts have shapes, sizes and jobs. Ours are cubes, so nothing here says how often noses or engines collide. The settings of the old generator aren't known. So the table doesn't say which column was Avorion, only what each cause does by itself.
