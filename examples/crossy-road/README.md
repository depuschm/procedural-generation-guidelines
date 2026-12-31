# Crossy Road: a crossing without another side

Crossy Road is a free game for phones and tablets from 2014. A chicken hops forward one row at a time, over grass, roads, railway tracks and rivers. Cars, trains and water end the run, and every new row is a point ([Pocket Gamer.biz, 2015](https://www.pocketgamer.biz/making-of-crossy-road/), [iMore](https://www.imore.com/review-i-should-hate-crossy-road-i-love-it)). Matt Hall and Andy Sum, two Australians, made it in twelve weeks with the artist Ben Weatherall ([slides of 2015, slides 4 and 7](https://media.gdcvault.com/gdc2015/presentations/Hall_Matthew_Crossy_Road_Whale.pdf)). The model was Frogger, an arcade game from 1981 ([Pocket Gamer.biz, 2015](https://www.pocketgamer.biz/making-of-crossy-road/)). But here nobody arrives, for "there is no other side" ([iTWire, 2014](https://www.youtube.com/watch?v=VKp2keQmyLs)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

A game without another side needs a program that keeps making rows. Sum counts its "procedural level generation" among the pivotal moments of the work, as an interviewer puts it ([Pocket Gamer.biz, 2015](https://www.pocketgamer.biz/making-of-crossy-road/)). How it works, the makers don't explain in any source that we could read. Their talks are mostly about sharing, prizes and advertising. The game is still worth a page, for what surrounds the generator:

- **Players have found its regularities.** A lane keeps one direction and one speed, and a lane without cars is a warning ([Without the Sarcasm, 2015](https://www.withoutthesarcasm.com/posts/5-essential-tips-for-crossy-road/), [Beesley, video, 2025](https://open.video/@guinnessworldrecords_com/v/joshua-speaks-about-his-crossy-road-high-score)).
- **The studio has told what went wrong with new worlds.** Twice it gave the same rows a new look, and years later it had to repair the signs that got lost ([Hipster Whale, June 2025](https://www.crossyroad.com/updates/crossy-clean-up), [July 2026](https://www.crossyroad.com/updates/dino-world-makeover)).
- **It shows a price of random levels.** A listener told the makers after a talk that scores can't be compared ([Casual Connect, 2015](https://www.youtube.com/watch?v=cPYNdi2JC-E)).
- **Two later games went other ways.** Pac-Man 256 needed something to drive the player on, and Crossy Road Castle deals out rooms ([IndieSider, 2015](https://www.youtube.com/watch?v=xSJTsxPVSYA), [Pure Nintendo, 2024](https://purenintendo.com/review-crossy-road-castle-nintendo-switch/)).

**Where the facts come from.** From talks and interviews by the makers, posts on the studio's sites and its answers to common questions (Developer, Official data). How lanes, logs and prizes behave was mostly told by players, among them the holder of the world record (Observed). Nothing comes from the games' files, and copies of the game that others have programmed say nothing about the original.

Related pages, and the comparison is ours: [Canabalt](../canabalt/README.md) sizes each piece from the runner's speed, and its code is open. [Race the Sun](../race-the-sun/README.md) gives everybody the same world for a day. [Alto's Adventure](../altos-odyssey/README.md) has goals that must wait for the right piece of land.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Hipster Whale (Matt Hall, Andy Sum), 20 November 2014 on iOS, 7 January 2015 on Google Play | [Slides of 2015, slides 35 and 48](https://media.gdcvault.com/gdc2015/presentations/Hall_Matthew_Crossy_Road_Whale.pdf) |
| Generates | Rows of land with what stands or moves on them: "trains logs cars lily pads". Game space in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers); the sorting is this page's | [Casual Connect, 2015](https://www.youtube.com/watch?v=cPYNdi2JC-E) |
| When | New for each run. How many rows are made ahead, no source says | [App Store story](https://apps.apple.com/ca/story/id1457977602), [iMore](https://www.imore.com/review-i-should-hate-crossy-road-i-love-it) |
| Seed | No source names one | [Casual Connect, 2015](https://www.youtube.com/watch?v=cPYNdi2JC-E) (the question about comparing scores) |
| Approach | Made during play, without an end ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes)). Whether rows are drawn one by one or in groups, no source says | [Pocket Gamer.biz, 2015](https://www.pocketgamer.biz/making-of-crossy-road/) |
| Made by hand | The characters, 50 at the release and over 300 today, and 28 worlds | [Slides of 2015, slide 23](https://media.gdcvault.com/gdc2015/presentations/Hall_Matthew_Crossy_Road_Whale.pdf), [App Store](https://apps.apple.com/us/app/crossy-road/id924373886) |

## Adopted references

- `6` [The Road to Crossy Road](https://www.youtube.com/watch?v=cPYNdi2JC-E) (Matt Hall and Andy Sum, Casual Connect Amsterdam, video of 23 minutes, March 2015; Developer): the generated game of 2011, the way to the controls, the prize machine, and a question from the audience about scores. Read here as an automatic transcript. **Start here.**
- `6` [Dinosaur World Makeover](https://www.crossyroad.com/updates/dino-world-makeover) (Hipster Whale, 31 July 2026; Developer): how a hard world becomes a fair one.
- `6` [Crossy Clean-Up: A reef-freshed Crossy Road experience](https://www.crossyroad.com/updates/crossy-clean-up) (Hipster Whale, 4 June 2025; Developer): four complaints about Ocean World, each with its remedy.
- `6` [Why did the chicken... the making of Crossy Road](https://www.pocketgamer.biz/making-of-crossy-road/) (Chloi Rad, Pocket Gamer.biz, 18 February 2015; Developer interview): the pivotal moments, the eagle, and a world that gets faster.
- `5` [Crossy Road: A Whale of a Time](https://media.gdcvault.com/gdc2015/presentations/Hall_Matthew_Crossy_Road_Whale.pdf) (Matt Hall and Andy Sum, GDC 2015, 71 slides; Developer): pictures of the prototypes, and what the makers refused to do. The [recording](https://gdcvault.com/play/1021897/Crossy-Road-A-Whale-of) is marked as free content.
- `5` [How Hipster Whale reinvented free-to-play](https://www.thumbsticks.com/crossy-road-how-hipster-whale-reinvented-free-to-play/) (Daniel New, Thumbsticks, 31 March 2015; Developer, a report of the GDC talk with long quotations): the controls and the levels built around them.
- `5` [iTWire interviews Crossy Road co-creators](https://www.youtube.com/watch?v=VKp2keQmyLs) (Alex Zaharov-Reutt, December 2014; Developer interview): why logs were the hard part.
- `5` [IndieSider #29: PAC-MAN 256](https://www.youtube.com/watch?v=xSJTsxPVSYA) (Gamebits, 2 September 2015; Developer interview with Seon Rosenblum of 3 Sprockets): what may chase a player through a maze without end.
- `4` [Crossy Road Support](https://www.hipsterwhale.com/crossy-road-support) (Hipster Whale; Official data): the rule of the prize machine.
- `4` [How To Play Better At Crossy Road](https://www.youtube.com/watch?v=KwFkmSKc6Nw) (Photics TV, 24 August 2024; Observed): nine columns, safe rows, and the price of another draw.
- `4` [5 Essential Tips for Crossy Road](https://www.withoutthesarcasm.com/posts/5-essential-tips-for-crossy-road/) (Without the Sarcasm, 30 March 2015; Observed): what is always the same within a lane.
- `4` [Games design student 'beats' Crossy Road](https://www.guinnessworldrecords.com/news/2025/3/games-design-student-beats-crossy-road-with-highest-possible-score) (Guinness World Records, March 2025; Observed): how Joshua Beesley reads the traffic, and where the score ends.

## How it works

The table goes from a new row to the end of the run. No source gives the order in which the program works.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Rows appear ahead of the player.** They are grass, road, rails or river. All cross the screen from side to side, in nine columns, as one player counted | [Generation during play](../../general/taxonomy.md#how-a-generator-behaves-seven-axes) | Developer (2015), Observed (2024) | [Casual Connect, 2015](https://www.youtube.com/watch?v=cPYNdi2JC-E), [App Store, 5 tips](https://apps.apple.com/ca/mac/story/id1505864249), [Photics TV, 2024](https://www.youtube.com/watch?v=KwFkmSKc6Nw) |
| 2 | **Grass gets things that don't move.** Trees and rocks stand in the way, and one plans a path around them. Grass is also the place to rest | Fixed obstacles | Observed (App Store editors) | [App Store, 5 tips](https://apps.apple.com/ca/mac/story/id1505864249) |
| 3 | **A road lane gets one kind of traffic.** All cars in it drive the same way at the same speed. If one is fast, all are. The record holder counts the cycles of neighbouring lanes to foresee when gaps line up | [Rules that players can learn](../../general/taxonomy.md#TAX-66) | Observed (2015, 2025) | [Without the Sarcasm, 2015](https://www.withoutthesarcasm.com/posts/5-essential-tips-for-crossy-road/), [Beesley, video, 2025](https://open.video/@guinnessworldrecords_com/v/joshua-speaks-about-his-crossy-road-high-score) |
| 4 | **Some lanes look safe and aren't.** Rails lie empty until a red light flashes and a train shoots through. A road lane with no cars at all means that a police car is about to come | [Threats announced before they come](../../specific/quests/README.md#QUEST-19) | Observed (2025) | [App Store, 5 tips](https://apps.apple.com/ca/mac/story/id1505864249), [Beesley, video, 2025](https://open.video/@guinnessworldrecords_com/v/joshua-speaks-about-his-crossy-road-high-score) |
| 5 | **A river gets logs or lily pads.** Logs, too, keep one direction and one speed. Who rides one too long is carried off the screen | Moving ground | Observed (2015) | [Without the Sarcasm, 2015](https://www.withoutthesarcasm.com/posts/5-essential-tips-for-crossy-road/), [App Store story](https://apps.apple.com/ca/story/id1457977602) |
| 6 | **The hop helps on logs.** They were "really difficult to code", because a moving log leaves the grid, and for weeks the character fell through. Now the game snaps the hop to the right place. Players notice it: one jumps a little diagonally, even over a gap of one square | [Help in the movement](../../specific/platformer-levels/README.md#PLAT-25) | Developer (2014), Observed (2015) | [iTWire, 2014](https://www.youtube.com/watch?v=VKp2keQmyLs), [Without the Sarcasm, 2015](https://www.withoutthesarcasm.com/posts/5-essential-tips-for-crossy-road/) |
| 7 | **Coins tempt the player off the way.** Sum told an audience in Korea that they add a reward for risk. Players are advised to take only those on their way, since many lie in odd places | Bait | Developer (reported in Korean, 2015), Observed (2021) | [Inven, 2015](https://www.inven.co.kr/webzine/news/?news=132757&site=mobilegame), [Pocket Gamer, 2021](https://www.pocketgamer.com/crossy-road/high-score-world-record/) |
| 8 | **An eagle takes those who wait.** The picture moves on by itself. Who falls behind, by standing still or by going back too far, is carried off by the eagle. A step forward buys time, but only up to a point | A limit on waiting | Developer interview, in the reporter's words (2015), Observed (2015) | [Pocket Gamer.biz, 2015](https://www.pocketgamer.biz/making-of-crossy-road/), [App Store story](https://apps.apple.com/ca/story/id1457977602), [Without the Sarcasm, 2015](https://www.withoutthesarcasm.com/posts/5-essential-tips-for-crossy-road/) |
| 9 | **The world speeds up.** At high scores it "is moving a lot faster" | Speed as difficulty | Developer (2015) | [Pocket Gamer.biz, 2015](https://www.pocketgamer.biz/making-of-crossy-road/) |

### Is there always a way?

None of the makers' accounts that we could read says so, and none mentions a check. We can only sort the question, and the sorting is ours.

Trees and rocks don't move. A row closed by them would stay closed and end every run, so something must leave a hole. Cars and logs do move. A gap opens by itself sooner or later, but it may open too late, because the eagle doesn't wait. A run could therefore fail in two ways: no path, or no path in time.

What the player has against this is freedom. One can hop forward, back and to both sides ([Pocket Gamer, 2021](https://www.pocketgamer.com/crossy-road/high-score-world-record/)). Shortly before 9,000 points Beesley had miscounted the cars. They didn't line up, and only a hop back onto a log saved the run ([video, 2025](https://open.video/@guinnessworldrecords_com/v/joshua-speaks-about-his-crossy-road-high-score)). Whether hopeless places exist, we can't say. The forums and wikis where players would report them weren't open to us.

The demo asks the question of a toy of its own, a bakery at night with a mouse and a cat. There both kinds of failure happen, and one more: rows that move can meet so badly that no gap ever fits. A search that follows every way at once finds such floors before anybody steps on them. Its counts say nothing about Crossy Road.

<div class="demo" data-demo="the-cat-doesnt-wait" data-step="7" data-steps="1-10" markdown>

[Interactive demo: the cat doesn't wait, steps 1 to 10](../../demos/the-cat-doesnt-wait.html#step=7&steps=1-10)

</div>

### How does it get harder?

Through speed, says Sum, and a guide for players agrees: the levels get "a tad faster" as the score grows ([Pocket Gamer.biz, 2015](https://www.pocketgamer.biz/making-of-crossy-road/), [Pocket Gamer, 2021](https://www.pocketgamer.com/crossy-road/high-score-world-record/)). So at least one number rises. Whether the mix changes too, with more roads or fewer safe rows, nobody tells. The slides of 2015 put "Procedural generation, difficulty curves" on one line and leave it at that ([slide 19](https://media.gdcvault.com/gdc2015/presentations/Hall_Matthew_Crossy_Road_Whale.pdf)). In Korea Sum said that they had put much time into the difficulty, and that a car should be able to catch you at any moment ([Inven, 2015, in Korean](https://www.inven.co.kr/webzine/news/?news=132757&site=mobilegame)). The makers also measured how long people played and where they got stuck ([GameAnalytics](https://www.gameanalytics.com/blog/shooting-for-the-stars-how-the-devs-behind-crossy-road-and-shooty-skies-became-mobile-masters)).

Does the speed have a limit? Two long runs give a hint, no more. One reached 5,457 points in 39 minutes. The video of another, with 9,999 points, lasts about 72 minutes ([Pocket Gamer, 2021](https://www.pocketgamer.com/crossy-road/high-score-world-record/), [Guinness World Records, 2025](https://www.youtube.com/watch?v=nhfveOrXd6Y)). Both come to about 2.3 rows a second (our sum). A world that got faster without end would hardly let a person keep one pace for so long.

An end exists all the same, in the counter. At 9,999 it stops, while the game goes on ([Guinness World Records, 2025](https://www.guinnessworldrecords.com/news/2025/3/games-design-student-beats-crossy-road-with-highest-possible-score)).

## The hand decides what the land may ask

The makers tried three ways to steer, and the land had to follow. With one tap for "forward", as in Flappy Bird, one never felt "fully in control". Swiping was better. So they "designed the levels around swiping but it was really tiring", says Hall ([Thumbsticks, 2015](https://www.thumbsticks.com/crossy-road-how-hipster-whale-reinvented-free-to-play/), [Casual Connect, 2015](https://www.youtube.com/watch?v=cPYNdi2JC-E)). The answer was a mixture: "Tapping most of the time, and swiping when needed" ([slides 20 and 21](https://media.gdcvault.com/gdc2015/presentations/Hall_Matthew_Crossy_Road_Whale.pdf)).

That is also a demand on the generator, though the makers don't put it so. Most rows must let the player simply hop on. Too many trees, and the game becomes one of swiping again.

The camera was the other argument. Hall wanted to turn it, because the blocky figures look better at an angle. Sum feared for the precision, and wanted "really obvious hit boxes and sharp edges", so that one can judge each hop. Then Hall showed it, and it looked "100 times better" ([Pocket Gamer.biz, 2015](https://www.pocketgamer.biz/making-of-crossy-road/)).

## New worlds, lost signs

In the beginning the characters changed only looks and sounds. "Every character plays the same", says a slide of 2015 ([slide 67](https://media.gdcvault.com/gdc2015/presentations/Hall_Matthew_Crossy_Road_Whale.pdf), [Pocket Gamer.biz, 2015](https://www.pocketgamer.biz/making-of-crossy-road/)). Later many brought a world of their own, in which other things do the work of cars, trains and logs. In Ocean World "swift sharks take the place of trains", and jellyfish serve as logs ([Hipster Whale, June 2025](https://www.crossyroad.com/updates/crossy-clean-up)). The rows still worked. The signs didn't. The studio has listed what players told it:

| World | What players couldn't see | What was changed | Source |
| --- | --- | --- | --- |
| Ocean World (2018, redone June 2025) | Whether something was "a harmless decoration" or could hurt. The whole world was very dark | New colours, light, corals and creatures | [Hipster Whale, June 2025](https://www.crossyroad.com/updates/crossy-clean-up) |
| Ocean World | That a shark was coming. Small fish that flee were the warning, and not everybody understood it | More warning | [Hipster Whale, June 2025](https://www.crossyroad.com/updates/crossy-clean-up) |
| Ocean World | Where a ride on a jellyfish ends at the edge of the screen, "meaning a lot of unexpected deaths" | Bubbles and a clearer edge | [Hipster Whale, June 2025](https://www.crossyroad.com/updates/crossy-clean-up) |
| Dinosaur World (September 2016, redone August 2026) | Which lane is which, and which one a warning belongs to | Edges with more contrast. The warning is easier to see and shows its lane | [Hipster Whale, July 2026](https://www.crossyroad.com/updates/dino-world-makeover) |
| Dinosaur World | Which lane a herd is in, and how much room it takes | Herds with "more consistent movement and shapes" | [Hipster Whale, July 2026](https://www.crossyroad.com/updates/dino-world-makeover) |

A challenge is welcome, writes the studio, "but we wanted that challenge to feel fair!" ([Hipster Whale, July 2026](https://www.crossyroad.com/updates/dino-world-makeover)). The repairs came after seven and almost ten years.

**Do all characters still play the same?** An experienced player says no. In the cheerleader's world a human pyramid makes three rows safe. In another there are no logs, so one gets on faster ([Photics TV, 2024](https://www.youtube.com/watch?v=KwFkmSKc6Nw)). Some worlds change the rules on purpose. With Pac-Man one eats dots. They first lay everywhere, which felt "kind of weird", and were then narrowed down to "a nice path" ([Macworld, 2016](https://www.macworld.com/article/227286/crossy-overs-how-pac-man-psy-and-more-made-their-way-into-crossy-road.html)). For Disney Crossy Road Hall said: "In each world you play, we change the Crossy Road rules." Mickey's was the usual game, and Toy Story's had long shop corridors with bouncing balls ([Press Start, 2016](https://press-start.com.au/features/2016/04/08/disney-crossy-road-evolution-australian-mobile-giant/)).

## A score that nobody can compare

Hall and Sum admired Flappy Bird for its "purity". A score told exactly how good somebody was ([Thumbsticks, 2015](https://www.thumbsticks.com/crossy-road-how-hipster-whale-reinvented-free-to-play/)). But Crossy Road deals other rows in every run. After the talk in Amsterdam a listener from Unity told them so. The score "lies", because "every level is procedurally generated", so one can't know whether one was really better than one's friends. The listener asked for races against ghosts. The makers answered that they had talked about this since the very beginning, and had cut a lot to get the game done ([Casual Connect, 2015](https://www.youtube.com/watch?v=cPYNdi2JC-E)).

Today the game has a daily level called Pecking Order, with tables for that day ([Hipster Whale, support](https://www.hipsterwhale.com/crossy-road-support)). One plays it with a character that the game sets ([App Store story](https://apps.apple.com/ca/story/id1457977602)). Whether all players also get the same rows that day, no source that we could read says.

## The prize machine

New characters come from a machine that is fed with coins. The model was the collection of figures in Zelda: The Minish Cap, on which one of the makers had spent hours ([Casual Connect, 2015](https://www.youtube.com/watch?v=cPYNdi2JC-E)). The support page explains the rule openly ([Hipster Whale, support](https://www.hipsterwhale.com/crossy-road-support)):

- **Duplicates stay in.** Every character can come at each draw, also one that the player has. The more one owns, the less likely a new one is ([Hipster Whale, support](https://www.hipsterwhale.com/crossy-road-support)).
- **Bad luck ends.** An algorithm makes sure "that you will eventually win a new figurine even if you have been really unlucky". After how many draws, the page doesn't say ([Hipster Whale, support](https://www.hipsterwhale.com/crossy-road-support)).
- **Another draw costs more.** A draw is 100 coins. If nothing new comes, the next costs 200 and the third 500, and the chance is said to double each time ([Photics TV, 2024](https://www.youtube.com/watch?v=KwFkmSKc6Nw), Observed).
- **Nothing depends on it.** In 2015 every character could also be bought for 0.99 dollars, and there was a free gift every six hours ([slide 31](https://media.gdcvault.com/gdc2015/presentations/Hall_Matthew_Crossy_Road_Whale.pdf), [Pocket Gamer.biz, 2015](https://www.pocketgamer.biz/making-of-crossy-road/)).

Why such a machine needs a brake against bad luck shows in a small sum of our own. Take 50 figures with equal chances. The first 25 need about 34 draws, and all 50 need about 225. The very last one alone takes 50 on average. A player's review shows how that feels: a duplicate means that "you just wasted 100 coins" ([App Store, review of November 2023](https://apps.apple.com/us/app/crossy-road/id924373886)).

## Two later games

### Pac-Man 256: what drives the player on?

Pac-Man 256 came out in August 2015, made with 3 Sprockets for Bandai Namco. It's "the maze that never ends" ([App Store](https://apps.apple.com/us/app/pac-man-256-arcade-run/id1002340615)). It shares "almost no code" with Crossy Road ([Hall, 2015](https://www.digitallydownloaded.net/2015/08/interview-the-aussies-that-re-invented-pac-man.html)). How the maze is put together, by a program alone or from pieces drawn by hand, no source that we could read tells. A critic calls it procedurally generated ([Source Gaming, 2022](https://sourcegaming.info/2022/06/04/beat-the-backlog-pac-man-256/)).

What the makers do tell is the search for a drive. In the original, a maze is over when all dots are eaten ([Source Gaming, 2022](https://sourcegaming.info/2022/06/04/beat-the-backlog-pac-man-256/)). An endless one has no such end, so what was "the drive to push people up the level"? The team tried hunger bars and other things, says Seon Rosenblum. Then Hall, on the way home of almost two hours, thought of the broken level 256 of the original as the pursuer. It "could have been anything other than a glitch". What counts is that "you're being chased by something", as in every endless runner ([IndieSider, 2015](https://www.youtube.com/watch?v=xSJTsxPVSYA)). The threat works without striking much: a critic found that the wall "will rarely kill you" ([Source Gaming, 2022](https://sourcegaming.info/2022/06/04/beat-the-backlog-pac-man-256/)).

The second key was "simplified ghost AI" ([Hall, 2015](https://www.digitallydownloaded.net/2015/08/interview-the-aussies-that-re-invented-pac-man.html)). Each ghost has one habit. The pink one waits until it sees Pac-Man and then runs straight on ([Source Gaming, 2022](https://sourcegaming.info/2022/06/04/beat-the-backlog-pac-man-256/)). It's "100% predictable", so one can lure it away ([IndieSider, 2015](https://www.youtube.com/watch?v=xSJTsxPVSYA)). The maze can't be learned, but its inhabitants can. That didn't rule out bad luck. Things can stand "in a way that simply traps you" ([Source Gaming, 2022](https://sourcegaming.info/2022/06/04/beat-the-backlog-pac-man-256/)).

### Crossy Road Castle: dealt or generated?

In Castle, from 2020, one to four players climb a tower of small rooms, each with an entrance and an exit. A machine for lost hearts comes every ten rooms, a boss every thirty ([Pure Nintendo, 2024](https://purenintendo.com/review-crossy-road-castle-nintendo-switch/), [WayTooManyGames, 2024](https://waytoomany.games/2024/09/23/review-crossy-road-castle-nintendo-switch/)). Each room has a rating of its difficulty, which gives the points ([Hipster Whale, support](https://www.hipsterwhale.com/crossy-road-castle-support)). What "generated" means here depends on whom one asks:

| Who | What they say | Source |
| --- | --- | --- |
| The studio, press kit | "procedurally generated levels and variations" | [Press kit](https://www.crossyroadcastle.com/press-kit) |
| The studio, on one new tower (May 2025) | "hundreds of new levels" in the store, "thousands of new level combinations" in its own post | [App Store, 11.0](https://apps.apple.com/us/app/crossy-road-castle/id1478978570), [Hipster Whale, May 2025](https://www.crossyroadcastle.com/news/eagles-fiendish-fortress-tower-update) |
| The studio, on its mode for races against the clock (August 2025) | "Rooms can be set to fixed or randomised" | [Hipster Whale, August 2025](https://www.crossyroadcastle.com/news/speedrun-mode-unlocked) |
| Apple's editors | "Each randomly generated room" | [App Store story](https://apps.apple.com/us/iphone/story/id1505864260) |
| A critic (2024) | The levels aren't generated, they are dealt out at random. One recognises some layouts, and that is welcome | [Pure Nintendo, 2024](https://purenintendo.com/review-crossy-road-castle-nintendo-switch/) |
| A critic (2024) | The order is random after the first time through. At a fair they were told of about 80,000 levels "that could be generated" | [WayTooManyGames, 2024](https://waytoomany.games/2024/09/23/review-crossy-road-castle-nintendo-switch/) |
| A critic (2024) | The same levels return in another order, and the difficulty "swings wildly from one random level to the next" | [Pixelkin, 2024](https://pixelkin.org/2024/09/10/crossy-road-castle-review/) |

Our reading: a stock of finished rooms with variations, dealt in a random order around fixed rests and bosses. That people drew the rooms is likely, but no source says it outright.

## What the sources don't say

By which chances rows follow each other. How many roads may lie side by side. How speeds, gaps and logs are drawn. Whether a path is checked. Why the makers wanted a generator at all: Sum calls it pivotal without a reason. The idea was older, though. In 2011 Sum had made an endless Frogger, called Chicken Dash, with generated trains, logs, cars and lily pads. It "wasn't very good at all" ([Casual Connect, 2015](https://www.youtube.com/watch?v=cPYNdi2JC-E)). Slide 12 of the GDC talk shows it, and one recognises the later game ([slides of 2015](https://media.gdcvault.com/gdc2015/presentations/Hall_Matthew_Crossy_Road_Whale.pdf)). So the generator alone didn't make the difference (our conclusion).

Numbers do circulate on the web, such as rows in blocks of ten. We found no maker behind them and left them out.

## Versions

| Version | What changed in generation | Source |
| --- | --- | --- |
| Chicken Dash (2011, never released) | An endless Frogger seen from above, with buttons on the screen (Developer) | [Casual Connect, 2015](https://www.youtube.com/watch?v=cPYNdi2JC-E), [slide 12](https://media.gdcvault.com/gdc2015/presentations/Hall_Matthew_Crossy_Road_Whale.pdf), [Thumbsticks, 2015](https://www.thumbsticks.com/crossy-road-how-hipster-whale-reinvented-free-to-play/) |
| Prototype (2014) | Boxes instead of cars, then one tap, then swipes with levels to match, then both (Developer) | [Slides 14, 17, 20 and 21](https://media.gdcvault.com/gdc2015/presentations/Hall_Matthew_Crossy_Road_Whale.pdf), [Thumbsticks, 2015](https://www.thumbsticks.com/crossy-road-how-hipster-whale-reinvented-free-to-play/) |
| Crossy Road (November 2014) | The generator of the steps above, with 50 characters. No way to go on after a crash (Developer) | [Slides 23 and 68](https://media.gdcvault.com/gdc2015/presentations/Hall_Matthew_Crossy_Road_Whale.pdf) |
| Modes for single characters (2015 and 2016) | A dance floor for the singer PSY, dots and ghosts for Pac-Man (Developer interview) | [Macworld, 2016](https://www.macworld.com/article/227286/crossy-overs-how-pac-man-psy-and-more-made-their-way-into-crossy-road.html) |
| Disney Crossy Road (April 2016) | Nine worlds, each with rules of its own (Developer). It is no longer offered | [Press Start, 2016](https://press-start.com.au/features/2016/04/08/disney-crossy-road-evolution-australian-mobile-giant/), [Hipster Whale, support](https://www.hipsterwhale.com/crossy-road-support) |
| March 2025 | For an event with Subway Surfers, the first chance ever to go on after a crash (Official data) | [Hipster Whale, March 2025](https://www.crossyroad.com/updates/subwaysurferscrossyroad) |
| June 2025 and August 2026 | Ocean World and Dinosaur World get clearer signs (Developer) | [Hipster Whale, June 2025](https://www.crossyroad.com/updates/crossy-clean-up), [July 2026](https://www.crossyroad.com/updates/dino-world-makeover) |
| Crashy Cart (November and December 2025) | A mode for two weeks: five lanes along the way instead of across it, "faster and faster the further you go" (Official data) | [Hipster Whale, November 2025](https://www.crossyroad.com/updates/crashy-cart) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| **When you dress a generator in a new look, carry every sign over.** List what the old look told the player: what is scenery, what kills, which lane a warning belongs to, where a ride ends. Test each one in the new look before release | [`QUEST-19`](../../specific/quests/README.md#QUEST-19) | [Hipster Whale, June 2025](https://www.crossyroad.com/updates/crossy-clean-up), [July 2026](https://www.crossyroad.com/updates/dino-world-makeover) |
| **Keep each lane regular, and let the chance lie in which lanes meet.** One direction and one speed in each lane make a new road readable at a glance, and good players can plan | [`TAX-66`](../../general/taxonomy.md#TAX-66) | [Without the Sarcasm, 2015](https://www.withoutthesarcasm.com/posts/5-essential-tips-for-crossy-road/), [Beesley, video, 2025](https://open.video/@guinnessworldrecords_com/v/joshua-speaks-about-his-crossy-road-high-score) |
| **Count which input the land asks for, and how often.** Levels built around swiping gave control and tired the hand. The mixture that shipped uses the light input most of the time | [Platformer levels](../../specific/platformer-levels/README.md): no rule yet | [Thumbsticks, 2015](https://www.thumbsticks.com/crossy-road-how-hipster-whale-reinvented-free-to-play/), [slides 20 and 21](https://media.gdcvault.com/gdc2015/presentations/Hall_Matthew_Crossy_Road_Whale.pdf) |
| **An endless level needs something that drives the player on, and it is worth trying several.** Otherwise the safest way to play is to wait for the perfect gap. The pursuer needn't strike often | [`DESIGN-31`](../../specific/game-design/README.md#DESIGN-31) | [Pocket Gamer.biz, 2015](https://www.pocketgamer.biz/making-of-crossy-road/), [IndieSider, 2015](https://www.youtube.com/watch?v=xSJTsxPVSYA) |
| **Let the hop aim a little.** Where moving ground leaves the grid, take the nearest sensible place instead of the exact one | [`PLAT-25`](../../specific/platformer-levels/README.md#PLAT-25), [`PLAT-11`](../../specific/platformer-levels/README.md#PLAT-11) | [iTWire, 2014](https://www.youtube.com/watch?v=VKp2keQmyLs), [Without the Sarcasm, 2015](https://www.withoutthesarcasm.com/posts/5-essential-tips-for-crossy-road/) |
| **If scores are the point, decide early how two people get the same level.** The players will ask | [`SEED-13`](../../general/randomness.md#SEED-13) | [Casual Connect, 2015](https://www.youtube.com/watch?v=cPYNdi2JC-E) |
| **In a place that can't be learned, give the enemies habits that can** | [`BHV-1`](../../specific/behaviour/README.md#BHV-1) | [IndieSider, 2015](https://www.youtube.com/watch?v=xSJTsxPVSYA), [Digitally Downloaded, 2015](https://www.digitallydownloaded.net/2015/08/interview-the-aussies-that-re-invented-pac-man.html) |
| **Put a brake on bad luck in a prize machine, and tell the players that it's there** | [`ITEM-10`](../../specific/items/README.md#ITEM-10), [`SEED-49`](../../general/randomness.md#SEED-49) | [Hipster Whale, support](https://www.hipsterwhale.com/crossy-road-support) |
