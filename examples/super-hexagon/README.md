# Super Hexagon: walls that you learn, in an order that you don't

Super Hexagon is an action game for two buttons. A small triangle sits at the edge of a hexagon in the middle of the screen. Walls close in from all sides, each with one gap or more, and the player turns the triangle left or right to be in a gap when the wall arrives ([VideoGamer review](https://www.videogamer.com/reviews/super-hexagon-review/)). Run into a wall and the try is over, often after a few seconds ([Cavanagh, MCV, September 2012](https://mcvuk.com/business-news/media-pr/super-hexagon-doesnt-hate-you-cavanagh-tells-mcv/)). Whoever lasts 60 seconds has beaten the level, and there are six of them ([Lewis, 2016](https://cs231n.stanford.edu/reports/2016/pdfs/115_Report.pdf)). Terry Cavanagh made the game, with music by Chipzel and the voice of Jenn Frank ([Road to the IGF, 2013](https://www.gamedeveloper.com/design/road-to-the-igf-em-super-hexagon-em-)). It came out for iPhone and iPad in early September 2012 and on Steam in November ([MCV, September 2012](https://mcvuk.com/business-news/media-pr/super-hexagon-doesnt-hate-you-cavanagh-tells-mcv/), [Steam](https://store.steampowered.com/app/221640/Super_Hexagon/)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

The walls come in groups that players know by name, such as Whirlpool or Ladder. The groups return again and again, and which one is next, nobody knows. That makes the game a clean case of an old mix: finished pieces in an order set by chance. Three questions follow. Who made the walls, and what picks the next ones? How is a game kept fair that ends after seconds? And what do players know after an hour, and what stays new?

- **The maker tells half of it.** Cavanagh says what the pieces are for. How the program picks the next one, he doesn't say in anything that we could read. [Players and reviewers](#what-decides-which-pattern-comes-next) say: chance.
- **He has published the code of the game before it.** The Super Gravitron, a part of VVVVVV, [mixes loose shots with finished patterns](#the-game-before-it) ([VVVVVV, Entity.cpp](https://github.com/TerryCavanagh/VVVVVV/blob/2a4e1c1b15576adf9c1e2944393a7842baba7be7/desktop_version/src/Entity.cpp)).
- **The weak spot is where two pieces meet.** In a [small model of ours](#known-pieces-unknown-joins) every piece can be passed, and still more than half of the long runs can't.
- **Another maker's answers can be read.** [Open Hexagon](#open-hexagon-another-makers-answer) is a separate game with public code ([Open Hexagon, README](https://github.com/vittorioromeo/SSVOpenHexagon/blob/1e2cba71242ab149d548abdb54d3bceb92c33922/README.md)).

**Terms.** The *hand* is the small triangle, or whoever turns it. A *lane* is one of the six directions from which walls come. A *pattern* is a group of walls that always comes in the same shape. A *join* is our word for the place where one pattern ends and the next begins.

**A note on evidence.** What Cavanagh thinks of the game comes from interviews of 2012 to 2023 (Developer). What the game does on the screen comes from reviewers and from players, who watched and played it (Observed). A student and a research group let programs play it, and one study let people practise on a copy (Analysis). Nothing here comes from the game's files. The code of VVVVVV and of Open Hexagon was published by their makers. It says how *those* games work, and proves nothing about Super Hexagon. *This page's own* marks our sums, readings and the model.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Terry Cavanagh alone, apart from music and voice. iPhone and iPad in early September 2012, Steam on 27 November 2012. It grew from Hexagon, made for a game jam in early 2012, and took about six months (Developer; Official data) | [Road to the IGF, 2013](https://www.gamedeveloper.com/design/road-to-the-igf-em-super-hexagon-em-), [Time Extension, 2023](https://www.timeextension.com/features/the-making-of-super-hexagon-the-game-terry-cavanagh-never-expected-anyone-else-to-get), [Steam](https://store.steampowered.com/app/221640/Super_Hexagon/) |
| Generates | The order of patterns and single walls, without end. These are game scenarios in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers), next to [bullet patterns](../../specific/bullet-patterns/README.md) (the sorting is ours) | [MCV, September 2012](https://mcvuk.com/business-news/media-pr/super-hexagon-doesnt-hate-you-cavanagh-tells-mcv/) |
| When | During play, anew in each try (Observed) | [VideoGamer review](https://www.videogamer.com/reviews/super-hexagon-review/) |
| Seed | We found none named. In Open Hexagon each try has one, and it's kept with the replay (Developer) | [Romeo, November 2021](https://vittorioromeo.com/index/blog/oh_secure_leaderboards.html) |
| Approach | Constructive ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes)): finished pieces, one after another. We found no source that mentions a test of the result | [MCV, September 2012](https://mcvuk.com/business-news/media-pr/super-hexagon-doesnt-hate-you-cavanagh-tells-mcv/) |
| Made beforehand | The patterns, which Cavanagh calls "set pieces". He tuned the game by playing it. Whether he drew each pattern by hand, he doesn't say (Developer) | [MCV, September 2012](https://mcvuk.com/business-news/media-pr/super-hexagon-doesnt-hate-you-cavanagh-tells-mcv/), [Engadget, September 2012](https://www.engadget.com/2012-09-21-terry-cavanagh-goes-inside-super-hexagon.html) |

## Adopted references

- `6` [Terry Cavanagh goes inside Super Hexagon](https://www.engadget.com/2012-09-21-terry-cavanagh-goes-inside-super-hexagon.html) (JC Fletcher, 21 September 2012; Developer: interview): how the second level differs, which walls belong to patterns and which don't, and why the music starts anywhere. **Start here.**
- `6` ["Super Hexagon doesn't hate you," Cavanagh tells MCV](https://mcvuk.com/business-news/media-pr/super-hexagon-doesnt-hate-you-cavanagh-tells-mcv/) (MCV, 7 September 2012; Developer: interview): the earlier games of the same line, the set pieces, and the state between relaxed and alert.
- `6` [VVVVVV, Entity.cpp](https://github.com/TerryCavanagh/VVVVVV/blob/2a4e1c1b15576adf9c1e2944393a7842baba7be7/desktop_version/src/Entity.cpp) (Terry Cavanagh and contributors, state of November 2026; Developer: source code, public [for others to learn from](https://github.com/TerryCavanagh/VVVVVV/blob/2a4e1c1b15576adf9c1e2944393a7842baba7be7/LICENSE.md)): the function `generateswnwave` picks what flies at the player in the Super Gravitron.
- `5` [The Making Of Super Hexagon](https://www.timeextension.com/features/the-making-of-super-hexagon-the-game-terry-cavanagh-never-expected-anyone-else-to-get) (Damien McFerran, Time Extension, 13 February 2023; Developer: interview): a day at a game jam, and levels that grew harder along with their maker.
- `5` [Road to the IGF: Super Hexagon](https://www.gamedeveloper.com/design/road-to-the-igf-em-super-hexagon-em-) (Frank Cifaldi, Gamasutra, now Game Developer, 6 March 2013; Developer: interview): who made it, with which tools and in what time.
- `5` [Super Hexagon 101: Know your Patterns](https://steamcommunity.com/sharedfiles/filedetails/?id=121153531) (JiminP, Steam guide, January 2013, changed until December 2013; Observed): the fullest list of the patterns by name, level by level, drawn from play and screenshots, with its gaps marked.
- `5` [Playing Super Hexagon with Convolutional Neural Networks](https://cs231n.stanford.edu/reports/2016/pdfs/115_Report.pdf) (Jason Lewis, Stanford, course report, 2016; Analysis): a program that knows no patterns and still beats two levels.
- `5` [Benchmarking End-to-End Behavioural Cloning on Video Games](https://arxiv.org/abs/2004.00981) (Anssi Kanervisto, Joonas Pussinen and Ville Hautamäki, 2020; Analysis): a program that copies recorded players, in twelve games, one of them this.
- `4` [Some Super Hexagon Tips & Tricks](https://steamcommunity.com/sharedfiles/filedetails/?id=127695229) (Sciyo, Steam guide, 2013; Observed): what a top player does, and what goes wrong at the upper and lower edge of the screen.
- `4` [Super Hexagon: The Essentials](https://steamcommunity.com/sharedfiles/filedetails/?id=232840798) (JaedanVO, Steam guide, 2014; Observed): thirteen tips, among them praise for the spinning.
- `4` [Hexagon](https://problemmachine.wordpress.com/2015/04/11/hexagon/) (Problem Machine, blog, 11 April 2015; Observed): the character of each level after 60 hours, and a complaint about fairness.
- `4` [Critical-GOTY 2012 pt.2](https://critical-gaming.com/blog/2013/1/18/critical-goty-2012-pt2.html) (Richard Terrell, Critical-Gaming, 18 January 2013; Observed): compared with the Super Gravitron, and why the critic calls it fair.
- `4` [Train, Watch, Play](https://essay.utwente.nl/fileshare/file/98089/Wessels_BA_Psychology_1.pdf) (Hannah Wessels, bachelor's thesis, University of Twente, January 2024; Analysis): 26 people practise or watch a copy of the game.

## How it works

No source gives the order in which the program works. The table follows a try as the player sees it.

| Step | What happens | Evidence | Source |
| --- | --- | --- | --- |
| 1 | **Choose a level.** Hexagon, Hexagoner and Hexagonest are open from the start. Beating one opens its *Hyper* version. The labels run from Hard to Hardestestest | Analysis, Observed | [Lewis, 2016](https://cs231n.stanford.edu/reports/2016/pdfs/115_Report.pdf), [Alexander, Game Developer, 2012](https://www.gamedeveloper.com/design/terry-cavanagh-and-the-heart-of-i-super-hexagon-i-) |
| 2 | **Start the music somewhere.** "The music starts in a random place", so that a new try doesn't feel like the beginning | Developer | [Engadget, September 2012](https://www.engadget.com/2012-09-21-terry-cavanagh-goes-inside-super-hexagon.html) |
| 3 | **Send single walls.** Cavanagh speaks of "regular waves that show up without patterns". A player lists them as *Solo*: one wall with one, two or three gaps | Developer, Observed | [Engadget, September 2012](https://www.engadget.com/2012-09-21-terry-cavanagh-goes-inside-super-hexagon.html), [JiminP's guide](https://steamcommunity.com/sharedfiles/filedetails/?id=121153531) |
| 4 | **Send patterns.** The game has "enough set pieces for you to start to recognise everything that can come up". Each level has its own mix: in Hexagoner "far, far more spirals" can come than in the others. What picks the next one is the [next section](#what-decides-which-pattern-comes-next) | Developer | [MCV, September 2012](https://mcvuk.com/business-news/media-pr/super-hexagon-doesnt-hate-you-cavanagh-tells-mcv/), [Engadget, September 2012](https://www.engadget.com/2012-09-21-terry-cavanagh-goes-inside-super-hexagon.html) |
| 5 | **Turn and pulse.** The whole field rotates, changes its direction, and beats in time with the music | Observed | [VideoGamer review](https://www.videogamer.com/reviews/super-hexagon-review/), [Terrell, 2013](https://critical-gaming.com/blog/2013/1/18/critical-goty-2012-pt2.html) |
| 6 | **Change the ring.** In the level Hexagon a wall with two gaps comes at around 20 seconds. One gap closes, and six lanes become five. Later there may be four | Observed | [JiminP's guide](https://steamcommunity.com/sharedfiles/filedetails/?id=121153531) |
| 7 | **Judge the touch.** Only a wall that hits head-on ends the try. Along its side the hand can slide | Observed | [App Store, 7 tips](https://apps.apple.com/lu/mac/story/id1467792429), [PC Gamer review](https://www.pcgamer.com/super-hexagon-review/) |
| 8 | **Go on after 60 seconds.** The level turns into its Hyper version, with other colours and more speed | Observed, Analysis | [JiminP's guide](https://steamcommunity.com/sharedfiles/filedetails/?id=121153531), [Lewis, 2016](https://cs231n.stanford.edu/reports/2016/pdfs/115_Report.pdf) |
| 9 | **Start again at once.** It takes "less than a second" | Observed | [VideoGamer review](https://www.videogamer.com/reviews/super-hexagon-review/) |

Does the game get faster within a level? The sources don't agree. One reviewer writes that it "only gets faster" ([VideoGamer review](https://www.videogamer.com/reviews/super-hexagon-review/)). Lewis dates the change to the 60th second ([Lewis, 2016](https://cs231n.stanford.edu/reports/2016/pdfs/115_Report.pdf)).

### What decides which pattern comes next?

| Who | What they say | How they know | Source |
| --- | --- | --- | --- |
| Cavanagh, 2012 | The jam games before it were "super fast, random, chaotic experiences", and this one is their culmination. In it everything that can come up can be recognised. He doesn't say how the next pattern is chosen | He made it | [MCV, September 2012](https://mcvuk.com/business-news/media-pr/super-hexagon-doesnt-hate-you-cavanagh-tells-mcv/) |
| A reviewer, 2012 | "Obstacles repeat but levels are randomised each time" | Played it | [VideoGamer review](https://www.videogamer.com/reviews/super-hexagon-review/) |
| Apple's editors | "recognisable patterns, served up at random" | The shop that sells it, not the maker | [App Store, 7 tips](https://apps.apple.com/lu/mac/story/id1467792429) |
| The player Tiyenti, 2018 | "the only RNG is the order of said patterns" (RNG: chance) | Played it | [Steam forum, 2018](https://steamcommunity.com/app/221640/discussions/0/1620600279665708925/) |
| The player OtterSpace, 2025 | The level "always spawns based on your cursor" | Played it. We found nobody who confirms this | [Steam forum, 2024 and 2025](https://steamcommunity.com/app/221640/discussions/0/4426562786227412149/) |
| The player JiminP, 2013 | One pattern, 3-Spin, always begins with its gap on the left. So not every pattern is turned at random (the second sentence is our reading) | Played it and took pictures | [JiminP's guide](https://steamcommunity.com/sharedfiles/filedetails/?id=121153531) |

So chance picks the order, by nearly all who watched. The maker is the only one who speaks first-hand, and he doesn't say with which odds, or whether the last pattern has a say in the next. Another player finds it "most annoying" when the hardest patterns come "multiple times in a row" ([Steam forum, 2018](https://steamcommunity.com/app/221640/discussions/0/1620600279665708925/)). That speaks against a rule that prevents repeats, and it's only one report.

## The game before it

Cavanagh twice names the Super Gravitron from VVVVVV as a forerunner ([MCV, September 2012](https://mcvuk.com/business-news/media-pr/super-hexagon-doesnt-hate-you-cavanagh-tells-mcv/), [Road to the IGF, 2013](https://www.gamedeveloper.com/design/road-to-the-igf-em-super-hexagon-em-)). There the player hangs between two lines, and things fly in from the left and the right at six heights. He made the source code of VVVVVV public in January 2020, for people to learn from ([VVVVVV, licence](https://github.com/TerryCavanagh/VVVVVV/blob/2a4e1c1b15576adf9c1e2944393a7842baba7be7/LICENSE.md)). The file has been changed by others since, but the older Flash version beside it draws in the same way. It shows how he solved the same task two years before Super Hexagon ([VVVVVV, Entity.cpp](https://github.com/TerryCavanagh/VVVVVV/blob/2a4e1c1b15576adf9c1e2944393a7842baba7be7/desktop_version/src/Entity.cpp), [entityclass.as](https://github.com/TerryCavanagh/VVVVVV/blob/2a4e1c1b15576adf9c1e2944393a7842baba7be7/mobile_version/src/entityclass.as)):

| Step | What the code does | Source |
| --- | --- | --- |
| 1 | Draw a number. In one case of four a pattern comes at once. In the other three *filler* comes first | [Entity.cpp](https://github.com/TerryCavanagh/VVVVVV/blob/2a4e1c1b15576adf9c1e2944393a7842baba7be7/desktop_version/src/Entity.cpp) |
| 2 | Filler is loose: seven single shots, each at a random height, or three pairs, mirrored above and below. There are four kinds | [Entity.cpp](https://github.com/TerryCavanagh/VVVVVV/blob/2a4e1c1b15576adf9c1e2944393a7842baba7be7/desktop_version/src/Entity.cpp) |
| 3 | After filler comes a pattern. In one case of four it's from the *complex* list, otherwise from the *simple* one. Together the lists hold eleven patterns, and all but one are the same each time | [Entity.cpp](https://github.com/TerryCavanagh/VVVVVV/blob/2a4e1c1b15576adf9c1e2944393a7842baba7be7/desktop_version/src/Entity.cpp) |
| 4 | Wait a fixed time that is written into the pattern, and begin again. Nothing is remembered | [Entity.cpp](https://github.com/TerryCavanagh/VVVVVV/blob/2a4e1c1b15576adf9c1e2944393a7842baba7be7/desktop_version/src/Entity.cpp) |

By our count, filler takes up 44% of the time, and in 13 of 100 cases a pattern is followed by the same pattern, with or without filler between them ([Entity.cpp](https://github.com/TerryCavanagh/VVVVVV/blob/2a4e1c1b15576adf9c1e2944393a7842baba7be7/desktop_version/src/Entity.cpp); this page's own sum).

The two parts sound like the two kinds of wall that Cavanagh describes in Super Hexagon: waves without patterns, and patterns. Whether the later game picks them in the same way, no source says.

The demo shows both games in a flea circus. Steps 1 to 3 show what is told of Super Hexagon, with walls of our own. Steps 4 to 6 run the rule from the table, and the patterns in it are ours. Step 7 sets this plain chance beside the shuffled list of [Open Hexagon](#open-hexagon-another-makers-answer). Step 8 asks how much of a minute is chance. It's about half, although it looks wild (our count).

<div class="demo" data-demo="what-comes-next-on-the-ring" data-step="6" data-steps="1-8" markdown>

[Interactive demo: How an endless game chooses what comes next, steps 1 to 8](../../demos/what-comes-next-on-the-ring.html#step=6&steps=1-8)

</div>

## Six levels

| Level | What sets it apart | Who says so | Source |
| --- | --- | --- | --- |
| Hexagon ("Hard") | The ring becomes a pentagon and a square. In a pentagon the two ways round aren't equally long, so the direction matters | Players | [JiminP's guide](https://steamcommunity.com/sharedfiles/filedetails/?id=121153531), [Problem Machine, 2015](https://problemmachine.wordpress.com/2015/04/11/hexagon/) |
| Hexagoner ("Harder") | "The whole mode is about training you to recognize the things that happen". Far more spirals | Cavanagh | [Engadget, September 2012](https://www.engadget.com/2012-09-21-terry-cavanagh-goes-inside-super-hexagon.html) |
| Hexagonest ("Hardest") | The hand turns faster. Now and then the whole field spins at very high speed | A player | [JiminP's guide](https://steamcommunity.com/sharedfiles/filedetails/?id=121153531) |
| The three Hyper levels | Patterns "similar" to the first three, says Lewis. JiminP finds some that come only here, and some that no longer come | Analysis, a player | [Lewis, 2016](https://cs231n.stanford.edu/reports/2016/pdfs/115_Report.pdf), [JiminP's guide](https://steamcommunity.com/sharedfiles/filedetails/?id=121153531) |
| After 60 seconds of Hyper Hexagonest | Black and white. The field hardly turns any more, and that makes it harder (see [below](#how-is-it-kept-fair)) | Three players | [JiminP's guide](https://steamcommunity.com/sharedfiles/filedetails/?id=121153531), [Sciyo's guide](https://steamcommunity.com/sharedfiles/filedetails/?id=127695229), [JaedanVO's guide](https://steamcommunity.com/sharedfiles/filedetails/?id=232840798) |

Cavanagh jokes that the first two levels "are just practice" ([Alexander, Game Developer, 2012](https://www.gamedeveloper.com/design/terry-cavanagh-and-the-heart-of-i-super-hexagon-i-)). JiminP disagrees with the order and calls the second level the easiest ([JiminP's guide](https://steamcommunity.com/sharedfiles/filedetails/?id=121153531)).

## How is it kept fair?

No source says that a program checks for a way through. What we found is a set of choices. Some help, and some don't.

- **It was tuned by hand, on one hand.** "I'd say a good half of the time spent making the game was playing it, making changes based on what felt good" ([Engadget, September 2012](https://www.engadget.com/2012-09-21-terry-cavanagh-goes-inside-super-hexagon.html)). As Cavanagh got better, so did the levels: "the harder sections of the game are tuned to my growing reflexes" ([Time Extension, 2023](https://www.timeextension.com/features/the-making-of-super-hexagon-the-game-terry-cavanagh-never-expected-anyone-else-to-get)). Testers found it far too hard at first and then finished it ([Engadget, September 2012](https://www.engadget.com/2012-09-21-terry-cavanagh-goes-inside-super-hexagon.html)).
- **The side of a wall forgives.** You crash "only if you smash into one head-on" ([App Store, 7 tips](https://apps.apple.com/lu/mac/story/id1467792429)). In spirals players use that and let the wall push them along ([App Store, 7 tips](https://apps.apple.com/lu/mac/story/id1467792429)).
- **Losing costs nothing.** The try is short, the next one starts at once, and the music goes on elsewhere, so that "it doesn't feel like a loss" ([Engadget, September 2012](https://www.engadget.com/2012-09-21-terry-cavanagh-goes-inside-super-hexagon.html)).
- **The turning field helps, too.** It looks like a trick to confuse people. But a screen is wider than it's high. On a screen of 16 by 9 the way from the edge to the middle is 1.8 times as long at the sides as at the top (our sum). A wall with its gap at the top or at the bottom therefore shows it later. While the field turns, no lane stays at the short sides. When it stops, in the last stage, three players name this as a main trouble ([JiminP's guide](https://steamcommunity.com/sharedfiles/filedetails/?id=121153531), [Sciyo's guide](https://steamcommunity.com/sharedfiles/filedetails/?id=127695229), [JaedanVO's guide](https://steamcommunity.com/sharedfiles/filedetails/?id=232840798)). Adrian Hon says it of the whole game: without the spin "it'd be difficult to spot approaching gaps" ([Hon, 2023](https://adrianhon.substack.com/p/super-hexagon)).
- **Changing the ring breaks a promise.** After 60 hours a player still calls the first level a "smug cheater". Everywhere else, a safe place stays safe until the next wall has passed. Here it can go because the shape changes ([Problem Machine, 2015](https://problemmachine.wordpress.com/2015/04/11/hexagon/)).
- **The joins are left to luck.** Easy patterns "can be turned hard", writes a player: you leave a spiral, and there is "a big wall with a small gap at the opposite direction" ([Steam forum, 2018](https://steamcommunity.com/app/221640/discussions/0/1620600279665708925/)). JiminP warns of the same thing after a single wall ([JiminP's guide](https://steamcommunity.com/sharedfiles/filedetails/?id=121153531)).

The last point is a question of numbers. So we built a model for it.

## Known pieces, unknown joins

**The model.** A ring has six lanes. We drew eight patterns of our own: a single door; across and back; stairs; a zigzag; a corkscrew; a comb with three gaps; stairs with two doors; half walls. Each may be turned to any lane and mirrored. All are equally likely, and nothing is remembered. After each pattern there is a pause of two beats. *Reach* is the number of lanes that the hand can turn in one beat, so faster walls mean less reach. All eight patterns can be passed down to a reach of 0.89. How many runs of 20 patterns have a way through?

| Reach | The best possible hand, which knows all that comes | A hand that rests in the middle of its gap and sees the next pattern only when the last wall is past | Source |
| --- | --- | --- | --- |
| 1.5 | 100% | 100% | this page's own model, on the trouble told in the [Steam forum, 2018](https://steamcommunity.com/app/221640/discussions/0/1620600279665708925/) |
| 1.33 | 100% | 100% | this page's own model, on the trouble told in the [Steam forum, 2018](https://steamcommunity.com/app/221640/discussions/0/1620600279665708925/) |
| 1.3 | 100% | 24% | this page's own model, on the trouble told in the [Steam forum, 2018](https://steamcommunity.com/app/221640/discussions/0/1620600279665708925/) |
| 1.15 | 98% | 24% | this page's own model, on the trouble told in the [Steam forum, 2018](https://steamcommunity.com/app/221640/discussions/0/1620600279665708925/) |
| 1.1 | 45% | 23% | this page's own model, on the trouble told in the [Steam forum, 2018](https://steamcommunity.com/app/221640/discussions/0/1620600279665708925/) |
| 1.0 | 45% | 14% | this page's own model, on the trouble told in the [Steam forum, 2018](https://steamcommunity.com/app/221640/discussions/0/1620600279665708925/) |
| 0.9 | 43% | 8% | this page's own model, on the trouble told in the [Steam forum, 2018](https://steamcommunity.com/app/221640/discussions/0/1620600279665708925/) |

The loss doesn't creep in. Most of it comes at one step, because the worst join is always the same: the next gap lies half a turn away. As soon as that can't be done, about one join in 24 fails for the best hand. That is rare, but a run of 20 patterns has 19 of them. For the resting hand the step comes earlier, just below 1.33. From there to 0.89 the walls can get half as fast again. In all that range each pattern can be passed, and most runs can't.

That the loss comes all at once has a second cause. Our patterns are turned by whole lanes, so all the worst joins are equally bad. If they may be turned by any angle, the loss for the best hand begins at the same reach and then creeps: 97% of the runs are left at 1.14, 83% at 1.1, 69% at 1.05, 58% at 1.0 and 47% at 0.95 (this page's own model, 1,500 runs for each figure).

The demo shows the same with a ladybird on the rim of a plate, eight places and patterns of its own.

<div class="demo" data-demo="a-ladybird-on-the-rim" data-step="4" data-steps="3-6" markdown>

[Interactive demo: A ladybird on the rim of a plate, steps 3 to 6](../../demos/a-ladybird-on-the-rim.html#step=4&steps=3-6)

</div>

What helps? All at a reach of 1.0, with the same patterns:

| Repair | Best hand | Resting hand | Pause on average | Source |
| --- | --- | --- | --- | --- |
| None | 45% | 14% | 2.00 beats | this page's own model, on the case in the [Steam forum, 2018](https://steamcommunity.com/app/221640/discussions/0/1620600279665708925/) |
| A longer pause everywhere, enough for half a turn from the middle of a gap | 100% | 99.7% | 2.65 | this page's own model. Compare the pauses in [Open Hexagon](https://github.com/vittorioromeo/SSVOpenHexagon/blob/1e2cba71242ab149d548abdb54d3bceb92c33922/_RELEASE/Packs/base/Scripts/commonpatterns.lua) |
| A pause measured from the last gap to the next, as long as the way needs | 94% | 14% | 2.01 | this page's own model. Compare one pattern in [Open Hexagon](https://github.com/vittorioromeo/SSVOpenHexagon/blob/1e2cba71242ab149d548abdb54d3bceb92c33922/_RELEASE/Packs/base/Scripts/commonpatterns.lua) |
| Turn the next pattern if it's too far, measured from gap to gap | 97% | 33% | 2.00 | this page's own model, on the case in the [Steam forum, 2018](https://steamcommunity.com/app/221640/discussions/0/1620600279665708925/) |
| A pause that grows until the next pattern can be passed from where the hand is | 100% | 100% | 2.01 and 2.05 | this page's own model, on the case in the [Steam forum, 2018](https://steamcommunity.com/app/221640/discussions/0/1620600279665708925/) |
| Turn the next pattern so that it can be passed from where the hand is | 100% | 100% | 2.00 | this page's own model, on the case in the [Steam forum, 2018](https://steamcommunity.com/app/221640/discussions/0/1620600279665708925/) |
| Draw another pattern until one can be passed from where the hand is | 100% | 100% | 2.00 | this page's own model, on the case in the [Steam forum, 2018](https://steamcommunity.com/app/221640/discussions/0/1620600279665708925/) |

- **Measure from the hand, or from the farthest place where it could be, and not from the nearest gap.** A gap can be wide, and there can be two of them. A rule that looks only at the way between two gaps misses that the hand sits in the other one, or in the middle. The hand has to be looked up when the last wall has passed. The farthest place needs no look, so every pair can be tested before play, but it changes more joins (this page's own model, after the case in the [Steam forum, 2018](https://steamcommunity.com/app/221640/discussions/0/1620600279665708925/)).
- **On a ring, turning is the cheapest of these repairs.** It costs no time. Every pattern keeps its share, and at a reach of 1.0 the next one is nearly as hard to guess as before: 6.52 of 6.58 bits. Drawing another pattern shifts the shares, from 12.5% each to 11.9% for those that begin with a single narrow gap and 13.1% for the rest. In a corridor with side walls a pattern can't be turned like this. [Race the Sun](../race-the-sun/README.md#is-there-always-a-way-through) has that case (this page's own model, after the case in the [Steam forum, 2018](https://steamcommunity.com/app/221640/discussions/0/1620600279665708925/)).
- **What stays new is the join.** Counting mirror images, the model has 12 patterns. A player has met all of them after about 44 draws. But there are 648 different joins, and to meet them all takes about 9,100 draws. At three seconds for a pattern that is two minutes against more than seven hours. After 100 patterns the next one is almost never new. The way into it still is in 78 of 100 cases (this page's own model; that players know the pieces and not the order is what the [Steam forum, 2018](https://steamcommunity.com/app/221640/discussions/0/1620600279665708925/) says).

The later steps of the demo measure from four places. A look at the ladybird that comes one place of walking time too early hardly helps: 43 of 100 rows with a longer pause and 52 with a turn, against 41 without any repair (the demo's own counts).

<div class="demo" data-demo="a-ladybird-on-the-rim" data-step="8" data-steps="7-10" markdown>

[Interactive demo: A ladybird on the rim of a plate, steps 7 to 10](../../demos/a-ladybird-on-the-rim.html#step=8&steps=7-10)

</div>

**What the model can't say.** Whether Super Hexagon has such joins, how long its pauses are, or what the hand can reach there. No source gives these numbers. Many of the 648 joins also feel alike, since only the way round differs. A real hand is late and misses, so it does worse than both of ours.

**Settings.** Times are in beats, and a beat has no fixed length. In the order above the patterns have 1, 3, 4, 5, 7, 4, 4 and 3 walls. A wall is 0.25 beats thick. Between two walls lie 2.6 beats in the second pattern, then 1.0, 0.6, none, 0.6, 0.9 and 1.2. The corkscrew has a gap of two lanes that moves on by one, and its walls are 1.2 beats thick, so that it has no break. The hand must keep 0.15 lanes away from the side of a wall. From gap to gap, half a turn is then 2.3 lanes, and from the middle 2.65. With two gaps in reach the resting hand takes either, at even odds. The shares are worked out exactly, for all 96 possible patterns at every step. A second program, written apart, draws at random, 5,000 to 20,000 runs for a figure, and agrees to within 1.1 points. A third one, written for a last check, drew 3,000 to 12,000 runs each for eight of the cells in the first table and for four in the second, and agrees within chance. All start with the hand anywhere. The pause of two beats is our choice: with a longer one, the step comes at a smaller reach.

## Open Hexagon: another maker's answer

Open Hexagon is by Vittorio Romeo. It "started as a clone of Super Hexagon", with Cavanagh's permission, and its levels are small scripts that anyone can write ([Romeo, devlog 0](https://vittorioromeo.com/index/blog/oh_leaderboard_devlog_0.html)). It has been on Steam since July 2020, where Cavanagh is quoted: "I fully support Open Hexagon!" ([Steam, Open Hexagon](https://store.steampowered.com/app/1358090/Open_Hexagon/)). The code is public under the Academic Free License 3.0, with a copyright note that begins in 2013 ([licence](https://github.com/vittorioromeo/SSVOpenHexagon/blob/1e2cba71242ab149d548abdb54d3bceb92c33922/LICENSE)). We read four of Romeo's own levels, at the difficulty 1 ([pointless](https://github.com/vittorioromeo/SSVOpenHexagon/blob/1e2cba71242ab149d548abdb54d3bceb92c33922/_RELEASE/Packs/cube/Scripts/Levels/pointless.lua), [flattering shape](https://github.com/vittorioromeo/SSVOpenHexagon/blob/1e2cba71242ab149d548abdb54d3bceb92c33922/_RELEASE/Packs/cube/Scripts/Levels/flatteringshape.lua), [second dimension](https://github.com/vittorioromeo/SSVOpenHexagon/blob/1e2cba71242ab149d548abdb54d3bceb92c33922/_RELEASE/Packs/cube/Scripts/Levels/seconddimension.lua), [apeirogon](https://github.com/vittorioromeo/SSVOpenHexagon/blob/1e2cba71242ab149d548abdb54d3bceb92c33922/_RELEASE/Packs/cube/Scripts/Levels/apeirogon.lua)). None of this shows how Super Hexagon works.

| Question | What the code does | Source |
| --- | --- | --- |
| Which pattern is next? | Each level has a list of 11 to 20 entries for 6 to 11 kinds of pattern, some of them more than once. The list is shuffled, played through and shuffled again. A comment gives the reason: shuffling "guarantees all the patterns will be called" | [pointless.lua](https://github.com/vittorioromeo/SSVOpenHexagon/blob/1e2cba71242ab149d548abdb54d3bceb92c33922/_RELEASE/Packs/cube/Scripts/Levels/pointless.lua), [seconddimension.lua](https://github.com/vittorioromeo/SSVOpenHexagon/blob/1e2cba71242ab149d548abdb54d3bceb92c33922/_RELEASE/Packs/cube/Scripts/Levels/seconddimension.lua) |
| Can the same one come twice? | Yes, but seldom: in 5% to 10% of the cases. With independent draws from the same list it would be 10% to 17% (our count) | [pointless.lua](https://github.com/vittorioromeo/SSVOpenHexagon/blob/1e2cba71242ab149d548abdb54d3bceb92c33922/_RELEASE/Packs/cube/Scripts/Levels/pointless.lua), [flatteringshape.lua](https://github.com/vittorioromeo/SSVOpenHexagon/blob/1e2cba71242ab149d548abdb54d3bceb92c33922/_RELEASE/Packs/cube/Scripts/Levels/flatteringshape.lua), [seconddimension.lua](https://github.com/vittorioromeo/SSVOpenHexagon/blob/1e2cba71242ab149d548abdb54d3bceb92c33922/_RELEASE/Packs/cube/Scripts/Levels/seconddimension.lua), [apeirogon.lua](https://github.com/vittorioromeo/SSVOpenHexagon/blob/1e2cba71242ab149d548abdb54d3bceb92c33922/_RELEASE/Packs/cube/Scripts/Levels/apeirogon.lua) |
| Where does it begin? | Nearly all patterns draw their first lane at random, and where it matters also the direction. They don't look at the last gap or at the hand | [commonpatterns.lua](https://github.com/vittorioromeo/SSVOpenHexagon/blob/1e2cba71242ab149d548abdb54d3bceb92c33922/_RELEASE/Packs/base/Scripts/commonpatterns.lua) |
| What saves the join? | A pause at the end of each pattern. It's mostly written in thicknesses of a wall, so it shrinks as the walls speed up. It's longer after a stair of single gaps than after an open spiral. At the top speed of each level about 20 to 28 frames are left after such a stair, of 60 in a second. Half a turn takes 19 (our sum, for six lanes) | [commonpatterns.lua](https://github.com/vittorioromeo/SSVOpenHexagon/blob/1e2cba71242ab149d548abdb54d3bceb92c33922/_RELEASE/Packs/base/Scripts/commonpatterns.lua), [common.lua](https://github.com/vittorioromeo/SSVOpenHexagon/blob/1e2cba71242ab149d548abdb54d3bceb92c33922/_RELEASE/Packs/base/Scripts/common.lua) |
| Does anything measure the way? | One of the patterns does. It draws a new lane for each wall, and waits longer the farther that lane is from the last one | [commonpatterns.lua](https://github.com/vittorioromeo/SSVOpenHexagon/blob/1e2cba71242ab149d548abdb54d3bceb92c33922/_RELEASE/Packs/base/Scripts/commonpatterns.lua) |
| When does the level change? | Every 15 seconds. No new pattern starts until all walls are gone. Only then do the speed of the walls and the number of lanes change. The turning of the field changes at once | [HGUpdate.cpp](https://github.com/vittorioromeo/SSVOpenHexagon/blob/1e2cba71242ab149d548abdb54d3bceb92c33922/src/SSVOpenHexagon/Core/HGUpdate.cpp), [HexagonGame.cpp](https://github.com/vittorioromeo/SSVOpenHexagon/blob/1e2cba71242ab149d548abdb54d3bceb92c33922/src/SSVOpenHexagon/Core/HexagonGame.cpp) |
| And when it gets too fast? | A third key throws the hand to the opposite side. In three of the four levels it comes into force when the walls reach a set speed | [pointless.lua](https://github.com/vittorioromeo/SSVOpenHexagon/blob/1e2cba71242ab149d548abdb54d3bceb92c33922/_RELEASE/Packs/cube/Scripts/Levels/pointless.lua), [common.lua](https://github.com/vittorioromeo/SSVOpenHexagon/blob/1e2cba71242ab149d548abdb54d3bceb92c33922/_RELEASE/Packs/base/Scripts/common.lua), [Steam, Open Hexagon](https://store.steampowered.com/app/1358090/Open_Hexagon/) |
| And a touch from the side? | The code looks for a place to push the hand to, and ends the try only if there is none | [CPlayer.cpp](https://github.com/vittorioromeo/SSVOpenHexagon/blob/1e2cba71242ab149d548abdb54d3bceb92c33922/src/SSVOpenHexagon/Components/CPlayer.cpp) |

The third key answers our model's worst case directly: half a turn no longer takes any time. That it was made for this, no source says.

## Does the music decide anything?

Not the walls, as far as we can tell. After each death the song goes on from another place ([Engadget, September 2012](https://www.engadget.com/2012-09-21-terry-cavanagh-goes-inside-super-hexagon.html), [PC Gamer review](https://www.pcgamer.com/super-hexagon-review/)), so a wall can't belong to a bar of the song (our reading). The pulse does seem to follow the sound: a player who cut off all sound outputs saw the middle stop beating ([Sciyo's guide](https://steamcommunity.com/sharedfiles/filedetails/?id=127695229)).

It worked in the other direction. Cavanagh had three tracks by Chipzel "playing on a loop for months" while he made the game ([Time Extension, 2023](https://www.timeextension.com/features/the-making-of-super-hexagon-the-game-terry-cavanagh-never-expected-anyone-else-to-get)), and her music "had a huge influence on the game's pacing" ([MCV, September 2012](https://mcvuk.com/business-news/media-pr/super-hexagon-doesnt-hate-you-cavanagh-tells-mcv/)). So the walls fit the music because the person who set their speed was hearing it (our reading). [Vib-Ribbon](../vib-ribbon/README.md) and [Beat Hazard](../beat-hazard/README.md) go the other way and make their obstacles from the sound.

Open Hexagon also starts its songs at one of several marked places, drawn at random, but the first time at the first of them ([MusicData.cpp](https://github.com/vittorioromeo/SSVOpenHexagon/blob/1e2cba71242ab149d548abdb54d3bceb92c33922/src/SSVOpenHexagon/Data/MusicData.cpp)). Its pulse is set by numbers in the level's script, which a comment works out from the tempo ([pointless.lua](https://github.com/vittorioromeo/SSVOpenHexagon/blob/1e2cba71242ab149d548abdb54d3bceb92c33922/_RELEASE/Packs/cube/Scripts/Levels/pointless.lua)).

## What do players learn?

Cavanagh wants the player's head to be "somewhere between this alert state where you're reacting to what's happening, and this zoned out state where you know what's happening because you recognize it" ([Engadget, September 2012](https://www.engadget.com/2012-09-21-terry-cavanagh-goes-inside-super-hexagon.html)). The sources show both halves.

- **At first, only reacting.** Lewis's program knows no patterns. It looks at the present picture, some 20 times a second, and turns to where the way is free. It finished the first level in 15 of 25 tries and the second at least once. In the third its best time was 41.63 seconds ([Lewis, 2016](https://cs231n.stanford.edu/reports/2016/pdfs/115_Report.pdf)). That fits JiminP, for whom knowing the patterns may not matter much in the first two levels, but does in Hexagonest ([JiminP's guide](https://steamcommunity.com/sharedfiles/filedetails/?id=121153531)). It fits Cavanagh less well, who built the second level to train recognition. A program doesn't get dizzy, though, and it had faults of its own: it sometimes took the end of a wall for the hand.
- **Then the size of a turn.** Another program learned by copying recorded players. It "moves in the correct direction, but often overshoots or undershoots", and lasted 4.6 seconds on average. Random keys lasted 3.3 seconds, and the people who had been recorded 112.5, all in the first level ([Kanervisto et al., 2020](https://arxiv.org/abs/2004.00981)).
- **Then the pieces.** A top player goes "through a pattern with your eyes closed as soon as you've seen it" ([Sciyo's guide](https://steamcommunity.com/sharedfiles/filedetails/?id=127695229)). Hon puts it at "a few hundred tries", less than an hour ([Hon, 2023](https://adrianhon.substack.com/p/super-hexagon)).
- **Seldom, all of it.** After 60 hours one player sees every wall and the whole way for maybe five seconds in every 15 minutes ([Problem Machine, 2015](https://problemmachine.wordpress.com/2015/04/11/hexagon/)).

**Playing teaches more than watching.** In a study at Twente 13 pairs used a copy of the game. One of each pair played for three more rounds of five minutes, and the other watched. The players' average try then lasted 9.1 seconds longer than at the start, that of the watchers 4.3. For the best try the study found no clear difference ([Wessels, 2024](https://essay.utwente.nl/fileshare/file/98089/Wessels_BA_Psychology_1.pdf)). The thesis doesn't say how the copy picks its walls. It comes from an earlier study, of which we could read only the summary. There short breaks helped, above all beginners ([Johanson et al., 2019](https://api.openalex.org/works/doi:10.1145/3311350.3347195)).

## Next to the bullet games

Other pages here show the same choice with bullets and rooms. What is made beforehand, and what is drawn?

| Game | Fixed | Drawn | Source |
| --- | --- | --- | --- |
| [Touhou](../touhou/README.md) | Stages, and what a boss does and when | Small things, such as the direction of a bullet | [ZUN, 4Gamer, in Japanese](https://www.4gamer.net/specials/shanghai_alice/zone_t.shtml) |
| [Star of Providence](../star-of-providence/README.md) | Rooms with their enemies | Which rooms come, and in what order | [Miller and Lorenz, 2017](https://www.gamedeveloper.com/design/mixing-bullet-hell-shmup-with-roguelike-in-team-d-13-s-i-monolith-i-) |
| [rRootage](../rrootage/README.md) | Files of patterns | Which file each group of guns gets, and how hard it is | [boss.cc](https://github.com/abagames/rrootage/blob/1a4e316f0791b16492597f502426352bcacd1f89/src/boss.cc) |
| [Talakat](../talakat/README.md) | The language and the test player | The whole pattern, by search | [Khalifa et al., 2018](https://arxiv.org/abs/1806.04718) |
| Super Hexagon | Patterns that come back in the same shape (Observed) | Their order (Observed) | [MCV, September 2012](https://mcvuk.com/business-news/media-pr/super-hexagon-doesnt-hate-you-cavanagh-tells-mcv/), [Steam forum, 2018](https://steamcommunity.com/app/221640/discussions/0/1620600279665708925/) |

ZUN, who makes Touhou, warns against chance at the top: if it picks the stages, the runs of two players are too different to compare their scores ([ZUN, 4Gamer](https://www.4gamer.net/specials/shanghai_alice/zone_t.shtml)). Super Hexagon draws at that level, and keeps score tables all the same ([Sciyo's guide](https://steamcommunity.com/sharedfiles/filedetails/?id=127695229)). A try of seconds may bear it better, because bad luck is over soon (our reading).

## What the sources don't say

How many patterns there are, with which odds they come, how long the pauses between them are, and whether the program looks at the last pattern. Whether Cavanagh drew each pattern by hand or wrote rules for them. How fast walls and hand are. Whether anything looks for joins that can't be passed. What changed between Hexagon and Super Hexagon in the patterns. An interview with Cavanagh on the site 148Apps, "An Imperfect Rhythm", may answer some of this. It doesn't open for us.

## Family

Cavanagh calls the game a culmination of earlier ones, and names the Super Gravitron among them ([Road to the IGF, 2013](https://www.gamedeveloper.com/design/road-to-the-igf-em-super-hexagon-em-)). The table is data from [lineage.csv](../lineage.csv), shown with the other families on [Families of games](../families.md):

<!-- lineage:super-gravitron -->

| Game | Year | Descends from | What it changed in generation | Evidence | Source |
| --- | --- | --- | --- | --- | --- |
| Super Gravitron (in VVVVVV) | 2010 | — | The first of this family: loose shots and eleven finished patterns in turn, drawn by weight, with nothing remembered | Developer (source code) | [VVVVVV, Entity.cpp](https://github.com/TerryCavanagh/VVVVVV/blob/2a4e1c1b15576adf9c1e2944393a7842baba7be7/desktop_version/src/Entity.cpp) |
| Super Hexagon | 2012 | Super Gravitron (in VVVVVV) (simplified from, by its maker's words) | The attacks become walls with gaps that close in on a ring; loose waves and set pieces, with another mix for each of six levels | Developer (interviews); Observed | [Road to the IGF, 2013](https://www.gamedeveloper.com/design/road-to-the-igf-em-super-hexagon-em-), [Engadget, September 2012](https://www.engadget.com/2012-09-21-terry-cavanagh-goes-inside-super-hexagon.html) |
| Open Hexagon | 2013 | Super Hexagon (began as a clone of) | Levels are scripts that players can write. The patterns are dealt from a shuffled list, one of them waits by the distance of its gaps, and a third key jumps to the opposite side | Developer (source code) | [Romeo, devlog 0](https://vittorioromeo.com/index/blog/oh_leaderboard_devlog_0.html), [pointless.lua](https://github.com/vittorioromeo/SSVOpenHexagon/blob/1e2cba71242ab149d548abdb54d3bceb92c33922/_RELEASE/Packs/cube/Scripts/Levels/pointless.lua), [commonpatterns.lua](https://github.com/vittorioromeo/SSVOpenHexagon/blob/1e2cba71242ab149d548abdb54d3bceb92c33922/_RELEASE/Packs/base/Scripts/commonpatterns.lua) |

<!-- /lineage:super-gravitron -->

## Versions

| Version | What changed in generation | Source |
| --- | --- | --- |
| Super Gravitron, in VVVVVV (2010) | Loose shots and finished patterns in turn, drawn by weight (Developer: source code) | [VVVVVV, Entity.cpp](https://github.com/TerryCavanagh/VVVVVV/blob/2a4e1c1b15576adf9c1e2944393a7842baba7be7/desktop_version/src/Entity.cpp) |
| Hexagon, early 2012 | Made for the Pirate Kart jam, in one day by Cavanagh's account; one level (Developer; Observed) | [Time Extension, 2023](https://www.timeextension.com/features/the-making-of-super-hexagon-the-game-terry-cavanagh-never-expected-anyone-else-to-get), [VideoGamer review](https://www.videogamer.com/reviews/super-hexagon-review/) |
| Super Hexagon, September 2012 | Six levels, more complex patterns, a ring that changes its shape (Observed) | [VideoGamer review](https://www.videogamer.com/reviews/super-hexagon-review/) |
| "Neo" update, May 2022 | A new technical base for the desktop version. The notes don't mention patterns (Developer) | [Steam, May 2022](https://store.steampowered.com/news/app/221640/view/3335491052047635738), [PC Gamer, 2022](https://www.pcgamer.com/10-years-on-super-hexagon-just-got-a-major-update/) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| If finished patterns come in a drawn order, treat each join as a pattern of its own. Work out the longest way from one to the next at your top speed. If it's too long, turn the next pattern, or wait as long as it takes from where the player is | [`TAX-19`](../../general/taxonomy.md#TAX-19) and [`PLAT-4`](../../specific/platformer-levels/README.md#PLAT-4) are near. [`BUL-20`](../../specific/bullet-patterns/README.md#BUL-20) | [Steam forum, 2018](https://steamcommunity.com/app/221640/discussions/0/1620600279665708925/), [Open Hexagon, commonpatterns.lua](https://github.com/vittorioromeo/SSVOpenHexagon/blob/1e2cba71242ab149d548abdb54d3bceb92c33922/_RELEASE/Packs/base/Scripts/commonpatterns.lua), and this page's own model |
| Keep the pieces fixed and draw their order, if people should get better *and* be surprised. In our model they learn a dozen pieces, and hundreds of joins stay new | [`TAX-77`](../../general/taxonomy.md#TAX-77), [`SEED-16`](../../general/randomness.md#SEED-16), [`BUL-10`](../../specific/bullet-patterns/README.md#BUL-10) | [MCV, September 2012](https://mcvuk.com/business-news/media-pr/super-hexagon-doesnt-hate-you-cavanagh-tells-mcv/), and this page's own model |
| Deal the patterns from a shuffled list if a hard one shouldn't come three times running. Look at the seam between two rounds of the list, where a repeat is still possible | [`SEED-14`](../../general/randomness.md#SEED-14), [`SEED-53`](../../general/randomness.md#SEED-53) | [Steam forum, 2018](https://steamcommunity.com/app/221640/discussions/0/1620600279665708925/), [Open Hexagon, pointless.lua](https://github.com/vittorioromeo/SSVOpenHexagon/blob/1e2cba71242ab149d548abdb54d3bceb92c33922/_RELEASE/Packs/cube/Scripts/Levels/pointless.lua) |
| Attacks from all sides aren't equal on a wide screen. Those from above and below are seen later. Let the view turn, or give them more time | [`BUL-17`](../../specific/bullet-patterns/README.md#BUL-17) says it of the view in first person | [JiminP's guide](https://steamcommunity.com/sharedfiles/filedetails/?id=121153531), [JaedanVO's guide](https://steamcommunity.com/sharedfiles/filedetails/?id=232840798), [Hon, 2023](https://adrianhon.substack.com/p/super-hexagon) |
| Change the shape or the speed of the field when nothing is on it. A place that was safe a moment ago should stay so until the next wall has passed | [`BUL-19`](../../specific/bullet-patterns/README.md#BUL-19). [`BUL-3`](../../specific/bullet-patterns/README.md#BUL-3) is near | [Problem Machine, 2015](https://problemmachine.wordpress.com/2015/04/11/hexagon/), [Open Hexagon, HGUpdate.cpp](https://github.com/vittorioromeo/SSVOpenHexagon/blob/1e2cba71242ab149d548abdb54d3bceb92c33922/src/SSVOpenHexagon/Core/HGUpdate.cpp) |
| If a try lasts seconds, don't begin the music at the beginning each time | [`AUDIO-53`](../../specific/sound-and-music/README.md#AUDIO-53) | [Engadget, September 2012](https://www.engadget.com/2012-09-21-terry-cavanagh-goes-inside-super-hexagon.html), [Open Hexagon, MusicData.cpp](https://github.com/vittorioromeo/SSVOpenHexagon/blob/1e2cba71242ab149d548abdb54d3bceb92c33922/src/SSVOpenHexagon/Data/MusicData.cpp) |
| Speed alone doesn't say how hard a pattern is. What counts is how far the player gets before the next wall. In Hexagonest the hand is faster too, and a player finds that harder, because it's easy to turn too far | [`BUL-6`](../../specific/bullet-patterns/README.md#BUL-6), [`PLAT-3`](../../specific/platformer-levels/README.md#PLAT-3) | [Problem Machine, 2015](https://problemmachine.wordpress.com/2015/04/11/hexagon/), and this page's own model |

## Open-source implementations

- `6` [Open Hexagon](https://github.com/vittorioromeo/SSVOpenHexagon/blob/1e2cba71242ab149d548abdb54d3bceb92c33922/_RELEASE/Packs/base/Scripts/commonpatterns.lua) (Vittorio Romeo and contributors, Academic Free License 3.0, state of April 2023; Developer): a game of the same kind whose levels are scripts. Read `commonpatterns.lua` for the patterns with their pauses, and [pointless.lua](https://github.com/vittorioromeo/SSVOpenHexagon/blob/1e2cba71242ab149d548abdb54d3bceb92c33922/_RELEASE/Packs/cube/Scripts/Levels/pointless.lua) for the shuffled list.
