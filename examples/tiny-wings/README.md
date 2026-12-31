# Tiny Wings: a new look every day, and one number for each valley

Tiny Wings is a game for phones, played with one finger. A bird with wings that are too small slides over an endless row of hills. While the player touches the screen, the bird folds its wings and falls faster. Whoever touches on the way down and lets go on the way up gains speed and flies off the next summit. The way leads from island to island, and the night ends the try ([Pocket Gamer, tips, March 2011](https://www.pocketgamer.com/tiny-wings/touching-the-sky-tiny-wings-tips-and-hints/)). Andreas Illiger made it alone in seven months and released it in February 2011 ([AppAgent, 2012](https://appagent.com/blog/andreas-illiger-tiny-wings-success-was-scary/), [App Store, version history](https://apps.apple.com/us/app/tiny-wings/id417817520)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

The game is known for looking different every day. How the hills and patterns are made, Illiger doesn't explain in any source that we could read. But there is more to go on than words. The maker's own website has a small version that anybody can play in the browser. People have rebuilt the game in public. And the maker of the game that inspired it tells how the ground of a later one is made. In short:

- **The look was new each day. Were the hills?** The store text promises new graphics. A reviewer of 2011 found that only the textures changed and wished for new hills in "a separate mode". Fourteen years later such a mode came ([below](#what-changes-every-day)).
- **In the browser version, a valley seems to need only one number.** We measured 205 valleys on the screen. The two sides of a valley are equally wide, and the depth follows from the width ([below](#what-the-hills-of-the-browser-version-look-like)).
- **That one number keeps the days alike.** In [our toy](#how-uneven-would-the-days-be) valleys may differ a lot in size, as long as all are equally steep. If width and depth are drawn apart, some days become much harder than others. It isn't the count of numbers that does it: the depth has to grow with the width.
- **Steep is hard, although it gives more speed.** The best play gains a little from steeper valleys. Our simple test players lose ([below](#how-steep-and-which-curve)).

**Terms.** A *side* is the stretch from a summit to the next lowest point, or from there to the next summit. A *valley* has two sides. *Steepness* here means the depth of a valley divided by the width of one side. A *half cosine* is the piece of a wave from its crest to its trough. A *day* in our toy is one line of hills that everybody gets.

**A note on evidence.** Illiger speaks in store texts, release notes and two interviews (Developer, Official data). Reviewers and players say what they saw (Observed). A public rebuild by Sergey Tikhonov and two tutorials based on it show one way to make such hills (Analysis of a rebuild, not of the game). What we measured in the browser version is Observed, too: a program of ours played it and read the outline of the hills from the picture. We didn't look into any file of the game. What holds for the browser version of 2024 needn't hold for the app. *Our count* and *our toy* mark what we worked out ourselves. One interview of 2011, in German, seems to speak about generated graphics. Its site didn't answer us, and the magazine that printed it again bars AI assistants. So we haven't read it. A person should.

Related pages, and the comparison is ours: [Alto's Odyssey](../altos-odyssey/README.md) and [Canabalt](../canabalt/README.md) are endless ways as well, with things on them that can end the run. [Race the Sun](../race-the-sun/README.md) gives everybody one new world a day. [Flappy Bird](../flappy-bird/README.md) also draws one number for each obstacle, and there the drawn number hardly matters.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Andreas Illiger: design, program, pictures and music. iPhone on 18 February 2011. Version 2.0 ("Tiny Wings 2") on 11 July 2012 as a free update, with an edition for iPad. Tiny Wings+ in Apple Arcade since 2021. A small browser version, "Tiny Wings Origin", marked 2024 (Official data; press) | [App Store, version history](https://apps.apple.com/us/app/tiny-wings/id417817520), [Gameranx, 2013](https://gameranx.com/features/id/13442/article/angry-birds-tiny-wings-and-the-wide-world-of-mobile-development/), [Pocket Gamer, July 2012](https://www.pocketgamer.com/tiny-wings-hd/review/), [App Store, Tiny Wings+](https://apps.apple.com/us/app/tiny-wings/id1574882204), [Illiger's website](https://www.andreasilliger.com/) |
| Generates | "Procedural generated graphics", new each day. Since 2025 also "new islands and missions every day" in modes of their own. Game bits and game space in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers); the sorting is ours (Official data) | [App Store, Tiny Wings](https://apps.apple.com/us/app/tiny-wings/id417817520) |
| When | The look: once a day. The hills of the browser version: at each start (Official data; Observed, our count) | [App Store, Tiny Wings](https://apps.apple.com/us/app/tiny-wings/id417817520), [browser version](https://www.andreasilliger.com/) |
| Seed | None named. The date of the phone plays a part, see [below](#what-changes-every-day) (Official data) | [App Store, version 1.1.1](https://apps.apple.com/us/app/tiny-wings/id417817520) |
| Approach | Constructive, as far as one can see ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes)): no source mentions a test of the result | [Browser version](https://www.andreasilliger.com/) |
| Made by hand | The 15 levels of Flight School in 2012, called "hand-crafted" in the release note. Three later updates added five each (Official data) | [App Store, versions 2.0 to 2.3.2](https://apps.apple.com/us/app/tiny-wings/id417817520) |

## Adopted references

- `6` [How To Create A Game Like Tiny Wings, part 1](https://www.kodeco.com/2723-how-to-create-a-game-like-tiny-wings-with-cocos2d-2-x-part-1) (Ray Wenderlich, updated by Ali Hafizji, Kodeco, 18 May 2013; Analysis of a rebuild): hills from drawn points and half cosines, with a first try that fails. **Start here** to make such hills.
- `5` [Tiny Wings, App Store page and version history](https://apps.apple.com/us/app/tiny-wings/id417817520) (Andreas Illiger, 2011 to 2026; Official data): the maker's own words on the daily look, on levels made by hand and on the daily mode.
- `5` [Tiny Wings Origin](https://www.andreasilliger.com/) (Andreas Illiger, 2024; Developer: a playable version in the browser): the hills, patterns and movement to look at.
- `5` [Wavespark III: tawa suno wasoweli](https://www.lexaloffle.com/bbs/?pid=157143) (Nathan McCoy, Lexaloffle BBS, September 2024 with answers until 2025; Developer of the game that inspired Tiny Wings): the ground as a sum of sine waves, and a hole in the rules.
- `5` [Tiny Wings Remake, Terrain.mm](https://raw.githubusercontent.com/haqu/tiny-wings/7a66ec876ad8b36086d2702c7f1156293fa1ce38/tiny-wings/Game/Objects/Terrain.mm) (Sergey Tikhonov, 2011 to 2018, MIT licence; Analysis: source code of a rebuild): hills and stripes with all numbers. The movement is in [Hero.mm](https://raw.githubusercontent.com/haqu/tiny-wings/7a66ec876ad8b36086d2702c7f1156293fa1ce38/tiny-wings/Game/Objects/Hero.mm).
- `5` [How To Create Dynamic Textures with CCRenderTexture](https://www.kodeco.com/2724-how-to-create-dynamic-textures-with-ccrendertexture-in-cocos2d-2-x) (Ray Wenderlich, updated by Ali Hafizji, Kodeco, 17 May 2013; Analysis of a rebuild): stripes, shade, light edge and noise.
- `5` [Andreas Illiger](https://www.killscreen.com/one-andreas-illiger/) (Richard Clark, Kill Screen, 11 January 2012; Developer: interview by email): where the idea comes from.
- `4` [Andreas Illiger: "Tiny Wings success was scary."](https://appagent.com/blog/andreas-illiger-tiny-wings-success-was-scary/) (AppAgent, 2012; Developer: interview after the A MAZE awards in April): seven months of work, and for whom.
- `4` [App Store Classics: The sky's the limit with Tiny Wings](https://thenextweb.com/news/app-store-classics-the-skys-the-limit-with-tiny-wings) (Ian Chattam, The Next Web, 28 February 2011; Observed): what changed from day to day and what didn't.
- `4` [Tiny Wings: Top 10 tips](https://www.imore.com/tiny-wings-top-10-tips-tricks-and-cheats-help-you-fly-higher-and-nest-faster) (Allyson Kazmucha, iMore, as of 7 March 2018; Observed): hills that are made again after a few hours.
- `4` [Tiny Wings Review](https://www.pocketgamer.com/tiny-wings/review/) (Jon Jordan, Pocket Gamer, 24 February 2011; Observed), with the review of [the edition for iPad](https://www.pocketgamer.com/tiny-wings-hd/review/) (Mark Brown, 12 July 2012): generated islands and designed levels compared.

## Where the idea comes from

Illiger wanted a game about flying, the dream of a childhood, that makes people feel happy. "The core gameplay mechanic is inspired by a game called Wavespark by Nathan McCoy" ([Kill Screen, 2012](https://www.killscreen.com/one-andreas-illiger/)). McCoy dates the first Wavespark to February 2010 and also calls Tiny Wings "inspired by it" ([McCoy, November 2024](https://www.lexaloffle.com/bbs/?pid=157143)). How the first one made its waves, we found no source that says. For the third Wavespark, of 2024, McCoy tells it: the ground is "a deterministic composition of sine functions", with a list of changes on top, because the bird leaves craters ([McCoy, September 2024](https://www.lexaloffle.com/bbs/?pid=157143)).

Of programming Illiger says: "Coding is the part I like the least" ([Kill Screen, 2012](https://www.killscreen.com/one-andreas-illiger/)). Generated pictures fit a person who draws, composes and programs alone. That link is our reading. The two interviews that we could read don't ask about it.

## What changes every day?

| When | Who | What they say | Source |
| --- | --- | --- | --- |
| Store text, read in December 2026 | Illiger (Official data) | "Procedural generated graphics will make "tiny wings" look different every day you play" | [App Store, Tiny Wings](https://apps.apple.com/us/app/tiny-wings/id417817520) |
| February 2011 | Ian Chattam (Observed) | "Whilst the textures in Tiny Wings change, the shape of the terrain does not" | [The Next Web, 2011](https://thenextweb.com/news/app-store-classics-the-skys-the-limit-with-tiny-wings) |
| After March 2011 | Martin Gaston (Observed) | The colour schemes are renewed daily, so that one wants to see "what the next island looks like" | [VideoGamer, 2011](https://www.videogamer.com/reviews/tiny-wings-review/) |
| May 2013 | Ray Wenderlich and Ali Hafizji (Observed) | "The textures change every day" | [Kodeco, textures](https://www.kodeco.com/2724-how-to-create-dynamic-textures-with-ccrendertexture-in-cocos2d-2-x) |
| As of March 2018 | Allyson Kazmucha (Observed) | "Hills in Tiny Wings are randomly regenerated". Who is stuck should close the game and wait "a few hours" | [iMore](https://www.imore.com/tiny-wings-top-10-tips-tricks-and-cheats-help-you-fly-higher-and-nest-faster) |
| August 2020 | A player (Observed) | "The islands are always changing" | [App Store, reviews](https://apps.apple.com/us/app/tiny-wings/id417817520) |
| February 2025, version 2.5 | Illiger (Official data) | "Two new game modes: New islands and missions every day!", and "more diverse and interesting Islands" | [App Store, version 2.5](https://apps.apple.com/us/app/tiny-wings/id417817520) |

Nobody doubts the new look. On the hills they disagree. Chattam and Kazmucha write seven years apart, so both may be right for their time. But no release note between them tells of such a change. That the mode of 2025 is announced as something new speaks for Chattam (our reading). How the author of 2018 tested it isn't said.

**A reviewer guessed the trouble.** Chattam had hoped for new hills, as in [Canabalt](../canabalt/README.md), and saw why they were missing: "I guess this would be hard to implement and keep the difficulty curve even". Then follows the proposal: "perhaps a separate mode within the game would be the solution?" ([The Next Web, 2011](https://thenextweb.com/news/app-store-classics-the-skys-the-limit-with-tiny-wings)). In 2025 that is what came. Whether days with new hills can be kept even is the question of [our toy](#how-uneven-would-the-days-be).

**The date of the phone plays a part.** On 12 September 2011 version 1.1.1 wouldn't start. The remedy in the release note: "just change the date of your iPhone and start Tiny Wings once (or wait until tomorrow :)" ([App Store, version 1.1.1](https://apps.apple.com/us/app/tiny-wings/id417817520)). So at the start the game did something on a new date that it didn't do on a known one. What that was, the note doesn't say. Our guess is that it paints the pictures of the new day. We found no source that says whether two phones show the same colours on one day, or the same islands in the daily mode.

**What seems to stay.** The islands come as a numbered row, and each has a character. In 2011 each had "its own colour scheme and characteristics in terms of the patterns and shapes of the hills" ([Pocket Gamer, February 2011](https://www.pocketgamer.com/tiny-wings/review/)). In March 2011 a release note says "6th island is a little easier" ([App Store, version 1.1.0](https://apps.apple.com/us/app/tiny-wings/id417817520)). So one island could be tuned by itself. By a player's account "the landscapes get a little more random and harder" after the third ([iMore](https://www.imore.com/tiny-wings-top-10-tips-tricks-and-cheats-help-you-fly-higher-and-nest-faster)).

### Levels made by hand, beside the islands

When the game got a second mode in 2012, Illiger didn't generate it. Flight School has "15 hand-crafted levels that really "flow"" ([App Store, version 2.0](https://apps.apple.com/us/app/tiny-wings/id417817520)). There the player races against three other birds. A critic noticed the difference: the levels "feel distinctly more designed". One learns them by heart instead of reacting to the next hill, and they lack "the purity" of the endless way ([Pocket Gamer, July 2012](https://www.pocketgamer.com/tiny-wings-hd/review/)). Later levels hold things that a drawn line of hills wouldn't have by itself, such as tunnels through a large hill as a shortcut ([Pocket Gamer, August 2014](https://www.pocketgamer.com/tiny-wings-hd/tiny-wings-update-adds-five-new-tuna-islands-levels-and-devious-shortcut-tunnels/)).

## How a rebuild makes it

In June 2011 Sergey Tikhonov began to rebuild the key features in the open. The tutorials follow this project. It shows a way that works, not the way of the original.

| Step | What happens | Evidence | Source |
| --- | --- | --- | --- |
| 1 | **Set points for summits and valleys.** They go up and down in turn. Each side is 160 to 239 points wide and 60 to 119 high, both drawn apart. A point that would leave the picture is moved back to its edge. The way has 101 points and ends in a cliff | Analysis: source code (rebuild) | [Terrain.mm](https://raw.githubusercontent.com/haqu/tiny-wings/7a66ec876ad8b36086d2702c7f1156293fa1ce38/tiny-wings/Game/Objects/Terrain.mm) |
| 2 | **Join them by half cosines.** The line is level at every point, so the pieces meet without a bend. It is cut into short straight pieces for drawing and for the physics | Analysis: source code (rebuild) | [Terrain.mm](https://raw.githubusercontent.com/haqu/tiny-wings/7a66ec876ad8b36086d2702c7f1156293fa1ce38/tiny-wings/Game/Objects/Terrain.mm), [Kodeco, hills, page 2](https://www.kodeco.com/2723-how-to-create-a-game-like-tiny-wings-with-cocos2d-2-x-part-1/page/2) |
| 3 | **Paint stripes.** An even number from 4 to 30, slanted or level by the toss of a coin. Each colour is drawn anew until it is bright and strong enough: the three channels add up to 450 of 765 or more, and the highest lies at least 150 above the lowest. Nothing compares a stripe with its neighbour | Analysis: source code (rebuild) | [Terrain.mm](https://raw.githubusercontent.com/haqu/tiny-wings/7a66ec876ad8b36086d2702c7f1156293fa1ce38/tiny-wings/Game/Objects/Terrain.mm) |
| 4 | **Lay shade, light and noise over them.** Darker towards the bottom, a yellow light and a thin dark line along the top. The noise is a finished picture that ships with the program | Analysis: source code (rebuild) | [Terrain.mm](https://raw.githubusercontent.com/haqu/tiny-wings/7a66ec876ad8b36086d2702c7f1156293fa1ce38/tiny-wings/Game/Objects/Terrain.mm), [Kodeco, textures, page 2](https://www.kodeco.com/2724-how-to-create-dynamic-textures-with-ccrendertexture-in-cocos2d-2-x/page/2) |
| 5 | **Hang the picture from the line of the hills.** Its upper edge follows the ground, so the stripes bend with every hill. In the rebuild a stripe keeps its thickness. The tutorial stretches the picture down to the edge of the screen instead, so there the stripes get thinner in the valleys | Analysis: source code (rebuild), and of the tutorial | [Terrain.mm](https://raw.githubusercontent.com/haqu/tiny-wings/7a66ec876ad8b36086d2702c7f1156293fa1ce38/tiny-wings/Game/Objects/Terrain.mm), [Kodeco, hills, page 3](https://www.kodeco.com/2723-how-to-create-a-game-like-tiny-wings-with-cocos2d-2-x-part-1/page/3) |
| 6 | **Let the bird slide.** No friction, no bounce, a very light drag, never slower than 3 metres per second sideways. While the finger is down, an extra force pulls. With it the bird is 7.8 times as heavy (our sum) | Analysis: source code (rebuild) | [Hero.mm](https://raw.githubusercontent.com/haqu/tiny-wings/7a66ec876ad8b36086d2702c7f1156293fa1ce38/tiny-wings/Game/Objects/Hero.mm) |

**The first try is the useful one.** The tutorial begins with points at equal steps and any height that fits on the screen. Then it lets the reader see why that fails: "sometimes the hills are too big and sometimes they are too small" ([Kodeco, hills](https://www.kodeco.com/2723-how-to-create-a-game-like-tiny-wings-with-cocos2d-2-x-part-1)). The repair is step 1 with a smaller range of heights, 60 to 99. In passing: the tutorial's text gives the width as 160 plus 0 to 40, while its code adds up to 79 ([Kodeco, hills, page 2](https://www.kodeco.com/2723-how-to-create-a-game-like-tiny-wings-with-cocos2d-2-x-part-1/page/2)).

A press of the reset button in the rebuild draws new stripes and keeps the hills ([Terrain.mm](https://raw.githubusercontent.com/haqu/tiny-wings/7a66ec876ad8b36086d2702c7f1156293fa1ce38/tiny-wings/Game/Objects/Terrain.mm)), just as Chattam describes the original of that year.

The demo goes through steps 1 to 3 and 5 with pins, thread and cloth. It begins with two mornings that look like two different landscapes. Take the cloth off, and the hills are the same. It shows the rebuild's way, with the rebuild's numbers, and not the game's own.

<div class="demo" data-demo="the-same-hills-in-new-paint" data-step="1" data-steps="1-8" markdown>

[Interactive demo: How striped hills get a new look every morning, steps 1 to 8](../../demos/the-same-hills-in-new-paint.html#step=1&steps=1-8)

</div>

## What the hills of the browser version look like

"This is a barebone version of the game to give you a feel of it", says the website ([Illiger's website](https://www.andreasilliger.com/)). It has one landscape and ends after about a minute with "Day over". A program of ours started it 26 times in December 2026 and played it by sight: it pressed the space bar by what the picture showed. Then it read the edge of the hills from the pictures and joined them. The unit is one point of a picture 640 points wide and 400 high.

| What | What we saw | How sure | Source |
| --- | --- | --- | --- |
| Colours and stripes | The same at each start, also when the browser's clock stood on three other days | Four dates, looked at by eye | [Browser version](https://www.andreasilliger.com/), our count |
| Hills | New at each start, also twice on the same day. Only the first valley is always the same | Ten measured starts | [Browser version](https://www.andreasilliger.com/), our count |
| Curve of a side | A half cosine. On average the line lies 0.4% of the height away from it | 104 sides | [Browser version](https://www.andreasilliger.com/), our count |
| Width of a side | 160 to 258 points. The two sides of a valley are equal: they differ by 2 points on average, about as much as we can read | 205 valleys | [Browser version](https://www.andreasilliger.com/), our count |
| Depth of a valley | Half the width of a side, so wide valleys are deep and narrow ones flat. The steepness lies between 0.48 and 0.56 | 52 valleys near the start | [Browser version](https://www.andreasilliger.com/), our count |
| Later on | Of the first 26 valleys of each run hardly any is steeper than 0.53, 4 of 104. After them 13 of 49 are, up to 0.70 | 153 valleys in four longer runs | [Browser version](https://www.andreasilliger.com/), our count |
| Weight of the bird | It falls with 230 points per second and second. In fast dives it's about 1,540, or 6.7 times as much. In slower ones it was often less, down to 470 | 25 pieces of free flight, 20 of fast and 12 of slower dives | [Browser version](https://www.andreasilliger.com/), our count |

So a valley seems to be drawn with one number, its width, and the rest follows. The rebuild draws two, width and height ([Terrain.mm](https://raw.githubusercontent.com/haqu/tiny-wings/7a66ec876ad8b36086d2702c7f1156293fa1ce38/tiny-wings/Game/Objects/Terrain.mm)). There a side can be a gentle ramp, 60 points high and 239 wide, or a wall, 119 high and 160 wide. And if the browser version gets harder, it is by mixing in steeper valleys, not by larger ones. Whether the app does the same, we can't say.

## How uneven would the days be?

Suppose that the hills are new every day and the same for all. Then some days are easier than others, and a record says less. How bad is it, and what helps? Our toy tests eight ways to draw the hills.

**The bird.** The physics follow the rebuild, the numbers what we saw in the browser version. A point slides without friction. Lengths are the points of the picture above. Weight pulls with 230 points per second and second, and with 6.7 times as much while the button is down. The bird leaves the ground where the line bends away faster than it can fall. When it lands, it keeps the part of its speed that runs along the ground, and there is no bounce. If that part points backwards, it's lost. The bird never goes slower than 50 points per second, about the slowest that we saw. We count the seconds for a way of 10,000 points. That's about 24 valleys in the first five ways below, and about 16 with any height.

**The start.** Every way begins on a summit of its own line, at the lowest speed. The first five ways are drawn from a summit on; *each side for itself* begins in the middle of its band. For the last three we draw a longer line and cut off what lies before its first real summit. With any height that is the first drawn point that is higher than the point before it and the point after it. With sine waves and noise it is the first place where the line stops rising and begins to fall. The 10,000 points are counted from there.

**Three players.** Two of them look at the picture 60 times a second. They judge the place where the bird will be in 0.1 seconds if the button stays as it is. If it lands before that, the place of the landing counts. They don't foresee a take-off: on the ground they judge the line as if the bird stuck to it. The finger follows 0.1 seconds later, give or take a chance error with a spread (standard deviation) of 0.05 seconds. When people had to press a button at a moving line, their spread was 0.036 to 0.061 seconds ([Isaksen et al., 2015](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf)).

- *By the book*: press while the ground under the bird goes down, let go while it goes up. That is close to the first advice in a guide ([Pocket Gamer, tips, 2011](https://www.pocketgamer.com/tiny-wings/touching-the-sky-tiny-wings-tips-and-hints/)). Anybody can see that much.
- *Practised*: the same on the ground. In the air, press if a dive that begins now would end on ground that goes down ([our toy](#how-uneven-would-the-days-be)). A person can only estimate that. The toy knows it exactly.
- *Best play*: the shortest time that is possible at all, worked out backwards from the end for every place and speed ([our toy](#how-uneven-would-the-days-be)). It knows the whole way, so nobody can play like that. One limit: in each flight it may press once and then holds until it lands.

**Eight ways.** On average all of them climb as much, 1 up for 4 along. A valley side is 210 wide and 105 high on average. For each way we drew 400 days, let the two players play each day 40 times, and worked out the best play for 60 days. Among the first four ways, each step from one to the next changes one thing: the second number, or the range. The other four differ from them in several things at once.

| Way to draw the hills | By the book: seconds; days differ by | Practised: seconds; days differ by | Best play: seconds; days differ by | Source |
| --- | --- | --- | --- | --- |
| **One number, small range.** Width of a side 160 to 260, depth half of it, as we saw it | 47.8; 4.4% | 16.5; 1.4% | 10.5; 0.6% | [Browser version](https://www.andreasilliger.com/), our toy |
| **Two numbers, small range.** The depth is half of a *second* number between 160 and 260 | 45.6; 6.6% | 17.1; 3.6% | 10.6; 1.9% | [Browser version](https://www.andreasilliger.com/), our toy with one change |
| **One number, large range.** Width 60 to 360 | 35.4; 8.8% | 15.8; 3.5% | 10.4; 1.1% | [Browser version](https://www.andreasilliger.com/), our toy with one change |
| **Two numbers, large range** | 35.5; 11.9% | 17.9; 10.3% | 11.0; 6.7% | [Browser version](https://www.andreasilliger.com/), our toy with both changes |
| **Each side for itself.** Width 160 to 260, height 70 to 140, up and down in turn, kept in a band of 320 | 42.9; 7.5% | 17.3; 3.9% | 10.4; 3.9% | After the [rebuild](https://raw.githubusercontent.com/haqu/tiny-wings/7a66ec876ad8b36086d2702c7f1156293fa1ce38/tiny-wings/Game/Objects/Terrain.mm), other numbers, our toy |
| **Any height.** Points 210 apart, each at a height from 0 to 315 | 38.8; 14.7% | 25.0; 17.7% | 11.3; 15.4% | After the [tutorial's first try](https://www.kodeco.com/2723-how-to-create-a-game-like-tiny-wings-with-cocos2d-2-x-part-1), our toy |
| **Three sine waves.** Lengths 420, 307 and 575, the first twice as high as the others, each shifted by chance | 45.2; 6.7% | 18.6; 7.2% | 10.6; 8.8% | After an idea of [McCoy](https://www.lexaloffle.com/bbs/?pid=157143), our own waves, our toy |
| **Noise.** One octave of gradient noise with a drawn slope every 210 points | 41.5; 6.9% | 22.8; 5.1% | 10.7; 6.8% | [Gradient noise](../../general/noise.md#techniques), our toy |

"Days differ by" is the standard deviation of the days, in per cent of the average: about two of three days lie within it. What chance adds because we play each day only 40 times is taken out. Tries of the practised player on one and the same day differ by 12 to 17%. In every way but *any height* that's more than the days differ.

What we read from it:

- **Tie the depth to the width, and the days become alike.** For the practised player this cuts the difference between days from 3.6% to 1.4% with a small range, and from 10.3% to 3.5% with a large one. For the player by the book it takes away a quarter to a third ([our toy](#how-uneven-would-the-days-be), after the [browser version](https://www.andreasilliger.com/)). But the depth must *grow* with the width. If one number makes wide valleys shallow and narrow ones deep, the practised player's days differ by 13.5%, more than with two numbers. With the same depth for all widths it's 8.1% ([demo](../../demos/one-number-or-two.html), large range).
- **Or take the gain as variety.** For the practised player, valleys from 60 to 360 wide with one number are as even as valleys from 160 to 260 with two ([our toy](#how-uneven-would-the-days-be), same rows).
- **Any height at all gives the most uneven days, but not hopeless ones.** For all three players the days differ by about 15 to 18%, for the practised one twelve times as much as with one number and a small range. The practised player also needs half as long again. Yet the best play loses less than a second, and the player by the book is even faster than on most other ways ([our toy](#how-uneven-would-the-days-be), after the [tutorial's first try](https://www.kodeco.com/2723-how-to-create-a-game-like-tiny-wings-with-cocos2d-2-x-part-1)).
- **Going up and down in turn helps a part of the way.** We also tried valleys with two equal sides, 160 to 260 wide and of any depth up to 210. There the practised player needs 22.5 seconds in place of 25.0, and the days differ by 10.8% in place of 17.7%. That is still three times as much as with two numbers and a small range ([our toy](#how-uneven-would-the-days-be), with a changed width as well).
- **A smooth curve is no guarantee.** Three sine waves are as smooth as a line can be, and yet for the practised player their days differ by 7.2%, twice as much as valleys with two drawn numbers from a small range. Why, we don't know. The start isn't the reason, see below. Other lengths may do better ([our toy](#how-uneven-would-the-days-be), with waves of our own, not those of [McCoy](https://www.lexaloffle.com/bbs/?pid=157143)).
- **Would anybody notice?** With one number and a small range, hardly: the practised player's tries on one day differ eight times as much as the days ([our toy](#how-uneven-would-the-days-be)). A table of records over many days shows it sooner. We sorted the days by one half of the tries and looked for the best hundredth of the other half. If all days were alike, a tenth of these records would fall on the easiest tenth of the days. For the practised player it's 13% with one number and a small range, 35% with two numbers and a large one, and about 45% with any height ([our toy](#how-uneven-would-the-days-be), 1,500 days; for any height five such counts gave 39 to 49%).

The demo has an armadillo on a tea tray in place of the bird. You can ride yourself, compare ten days of both kinds, and tie the depth to the width in other ways:

<div class="demo" data-demo="one-number-or-two" data-step="5" data-steps="3-8" markdown>

[Interactive demo: One number or two, steps 3 to 8](../../demos/one-number-or-two.html#step=5&steps=3-8)

</div>

**How much does the start matter?** A lot, if it's a bad one. We tried others for any height, with the same rule for the rest of the line:

| Start, with any height | By the book: seconds; days differ by | Practised: seconds; days differ by | Best play: seconds; days differ by | Source |
| --- | --- | --- | --- | --- |
| **First real summit**, as above | 38.8; 14.7% | 25.0; 17.7% | 11.3; 15.4% | [Our toy](#how-uneven-would-the-days-be) |
| First real summit of about average height (236), so between 215 and 257 | 38.6; 15.3% | 24.8; 17.0% | 11.0; 8.7% | [Our toy](#how-uneven-would-the-days-be) |
| First real summit with a fall of at least 105 behind it | 38.5; 15.0% | 24.7; 17.8% | 10.8; 9.4% | [Our toy](#how-uneven-would-the-days-be) |
| The greatest height that can be drawn, 315 | 38.3; 15.2% | 24.4; 17.2% | 10.5; 8.5% | [Our toy](#how-uneven-would-the-days-be) |
| The lowest height that can be drawn, 0 | 46.6; 13.3% | 33.3; 14.7% | 19.3; 14.9% | [Our toy](#how-uneven-would-the-days-be) |

From the lowest point the bird has to crawl uphill first, and that costs all three about eight seconds. Among real summits the choice moves the times of the two test players by less than 3%, but those of the best play by up to 7%. And it nearly halves how much the days of the best play differ. A bird without speed needs a deep first valley. On the two slowest of the 60 days, with 19.1 and 18.4 seconds, the way began with a fall of 3 points or less and then a long climb. Sine waves and noise show the same: if each way begins with a fall of at least 105, the days of the best play differ by 3.7 and 3.8% in place of 8.8 and 6.8%. For the practised player it stays at 6.6 and 5.3%. So compare the best play between the ways with care. What we say about the two test players hardly hangs on the start.

### Which days are bad, and how can one tell?

It would be handy if a ruler could tell. We took the ways with the largest differences and compared simple numbers of each line with the times. The table shows how well the order of the days agrees, from 0 (not at all) to 1. Below 0 it would be turned round. (It's the rank correlation over 300 days.)

| What one knows about the day | Two numbers, large range: by the book; practised | Any height: by the book; practised | Source |
| --- | --- | --- | --- |
| How much the way climbs in all | 0.59; 0.34 | 0.48; 0.35 | [Our toy](#how-uneven-would-the-days-be), after the [browser version](https://www.andreasilliger.com/) |
| Number of valleys | 0.39; 0.38 | 0.12; -0.03 | [Our toy](#how-uneven-would-the-days-be), after the [browser version](https://www.andreasilliger.com/) |
| Its steepest place | 0.05; 0.09 | 0.29; 0.20 | [Our toy](#how-uneven-would-the-days-be), after the [browser version](https://www.andreasilliger.com/) |
| Its longest climb in one go | 0.19; 0.02 | 0.24; 0.18 | [Our toy](#how-uneven-would-the-days-be), after the [browser version](https://www.andreasilliger.com/) |
| How long the practised player needs, in the average of five tries | 0.36; 0.76 | 0.43; 0.89 | [Our toy](#how-uneven-would-the-days-be), after the [browser version](https://www.andreasilliger.com/) |
| How long the player by the book needs, in the average of five tries | 0.91; 0.39 | 0.92; 0.44 | [Our toy](#how-uneven-would-the-days-be), after the [browser version](https://www.andreasilliger.com/) |

The climb helps a little. For the practised player it's better to count the valleys that are deeper than 0.6 of a side: that agrees by 0.47, and the climb by 0.36 ([demo](../../demos/one-number-or-two.html), 3,000 days, two numbers, large range). The single worst place, which one would look at first, says little or nothing. Five tries by a clumsy test player say most, but only about players of the same kind. About the other kind they say hardly more than the climb does, or less. A maker can use that: draw ten lines, let a test player who plays like most people try each five times, and keep the line whose time is closest to the usual one. That brings the practised player's days from 10.3% to 5.9% with two numbers and a large range, and from 17.7% to 7.0% with any height. The same choice by the climb changes little (9.8% and 17.0%). But it only makes the days alike, not quicker: with any height the average stays at 25 seconds.

Another idea doesn't do it alone: draw a stock of 24 valleys once, and only shuffle it for each day. With two numbers and a large range the days still differ by 5 to 8%, tried with ten stocks, although nearly the whole stock comes up every day. So the order counts too, not only what there is.

<div class="demo" data-demo="one-number-or-two" data-step="9" data-steps="9-10" markdown>

[Interactive demo: One number or two, steps 9 to 10](../../demos/one-number-or-two.html#step=9&steps=9-10)

</div>

### How steep, and which curve?

One number for each valley, small range, and only the steepness or the curve changed:

| Change | By the book | Practised; tries on one day differ by | Best play | Source |
| --- | --- | --- | --- | --- |
| Steepness 0.3 | 23.4 s | 15.0 s; 7% | 11.3 s | [Our toy](#how-uneven-would-the-days-be), after the [browser version](https://www.andreasilliger.com/) |
| Steepness 0.4 | 29.4 s | 15.5 s; 10% | 10.7 s | [Our toy](#how-uneven-would-the-days-be), after the [browser version](https://www.andreasilliger.com/) |
| **Steepness 0.5**, as near the start of the browser version | 47.8 s | 16.5 s; 12% | 10.5 s | [Browser version](https://www.andreasilliger.com/), our toy |
| Steepness 0.6 | 51.7 s | 17.8 s; 14% | 10.5 s | [Our toy](#how-uneven-would-the-days-be), after the [browser version](https://www.andreasilliger.com/) |
| Steepness 0.7, as its steepest later on | 47.5 s | 20.1 s; 19% | 10.5 s | [Browser version](https://www.andreasilliger.com/), our toy |
| Steepness 0.5, two parabolas for each side | 51.7 s | 19.1 s; 10% | 10.9 s | [Our toy](#how-uneven-would-the-days-be), another curve |
| Steepness 0.5, straight ramps, the first and last quarter rounded | 44.9 s | 15.7 s; 13% | 10.1 s | [Our toy](#how-uneven-would-the-days-be), another curve |

- **Steeper hills hold more speed, and most players can't get at it.** We had expected that more fall would make all players faster. It makes only the best play faster, and hardly beyond 0.5. For the others a landing costs more. By the book the bird loses about a quarter of its speed at each landing with steepness 0.3, and two thirds with 0.7. The practised player loses 8% and 22% ([our toy](#how-uneven-would-the-days-be)). A guide of 2011 agrees: "a more gradual slope rather than a steeper hill" helps to land well ([Pocket Gamer, tips, 2011](https://www.pocketgamer.com/tiny-wings/touching-the-sky-tiny-wings-tips-and-hints/)).
- **So steepness is a good dial for difficulty.** Between 0.3 and 0.7 it costs the practised player a third more time, and the best play none. The browser version turns this dial later on, as we saw ([browser version](https://www.andreasilliger.com/)).
- **The curve changes the pace, not the evenness.** For the practised player the days differ by 1.4 to 1.9% with all three curves ([our toy](#how-uneven-would-the-days-be), another curve). One may choose it by its look.

**What the toy can't say.** We changed one setting at a time: a button that makes the bird only 2.7 times as heavy, a lowest speed of 100, a drag of 5% of the speed per second, a top speed of 800, a finger that errs by 0.02 or 0.1 seconds, players who look 0.2 seconds ahead, a way of 20,000 points. Under each of them days with one number stayed more alike than days with two numbers from the same range. That holds for a steepness of 0.5. On steeper hills with a small range it turns round for the player by the book: 6.9% with one number and 5.5% with two at 0.6, and 6.7 and 5.7% at 0.7 ([demo](../../demos/one-number-or-two.html)). It never did for the practised one. Any height stayed the most uneven of the five ways that we tried there (the first four and this one), and steepness 0.7 slower than 0.3 for both test players. With the top speed, steep valleys slow down the best play as well. The players are rules, not people. Our practised one is also faster than any run that we got out of the browser version. The practised one never learns and never plans two hills ahead. There are no coins, no boosts, no water between islands and no night. Coins that lure players off their way could make days more uneven. The one-number rule was seen in the browser version, and whether Illiger chose it for this reason, no source says.

## What the sources don't say

How the app draws its hills, and whether its islands ever changed before 2025. How colours and patterns are chosen, and how it's made sure that they go together. Whether all players share a day. How the daily mode of 2025 differs from the old islands, apart from its missions. What was tried before: Illiger says only that many versions were played in the mind, so that "there were only small changes eventually over 7 months" ([AppAgent, 2012](https://appagent.com/blog/andreas-illiger-tiny-wings-success-was-scary/)).

## Family

What came before and after, as far as sources say, with what each one changed in how it makes its content. The table is data from [lineage.csv](../lineage.csv), shown with the other families on [Families of games](../families.md):

<!-- lineage:wavespark -->

| Game | Year | Descends from | What it changed in generation | Evidence | Source |
| --- | --- | --- | --- | --- | --- |
| Wavespark | 2010 | — | The first of this family. How its ground was made, we found no source that says | Developer | [McCoy, 2024](https://www.lexaloffle.com/bbs/?pid=157143) |
| Tiny Wings | 2011 | Wavespark (influence) | Islands in a fixed order with colours and patterns that are new every day; since 2025 also new islands every day | Developer; Official data | [Kill Screen, 2012](https://www.killscreen.com/one-andreas-illiger/), [App Store, version history](https://apps.apple.com/us/app/tiny-wings/id417817520) |
| Wavespark III | 2024 | Wavespark (successor) | Ground from a sum of sine waves with a list of changes on top, because the bird leaves craters | Developer | [McCoy, 2024](https://www.lexaloffle.com/bbs/?pid=157143) |

<!-- /lineage:wavespark -->

## Versions

| Version | What changed in generation | Source |
| --- | --- | --- |
| 1.0 (18 February 2011) | New graphics every day; at least ten islands, by the note for 1.1.0 (Official data, Observed) | [App Store, version history](https://apps.apple.com/us/app/tiny-wings/id417817520), [The Next Web, 2011](https://thenextweb.com/news/app-store-classics-the-skys-the-limit-with-tiny-wings) |
| 1.1.0 (25 March 2011) | The sixth island a little easier; no more crash "when arriving the 10th island" (Official data) | [App Store, version history](https://apps.apple.com/us/app/tiny-wings/id417817520) |
| 1.1.1 and 1.1.2 (12 and 13 September 2011) | A start that failed until the date changed, repaired a day later (Official data) | [App Store, version history](https://apps.apple.com/us/app/tiny-wings/id417817520) |
| 2.0 (11 July 2012) | Flight School with 15 levels made by hand, night flights (Official data) | [App Store, version history](https://apps.apple.com/us/app/tiny-wings/id417817520) |
| 2.1, 2.2 and 2.3.2 (2014, 2016, 2021) | Five more levels each, those of 2014 with tunnels (Official data, press) | [App Store, version history](https://apps.apple.com/us/app/tiny-wings/id417817520), [Pocket Gamer, August 2014](https://www.pocketgamer.com/tiny-wings-hd/tiny-wings-update-adds-five-new-tuna-islands-levels-and-devious-shortcut-tunnels/) |
| 2.4.1 and 2.4.2 (December 2023, March 2024) | "Even more colorful". The movement had changed in the first of the two, which "was an accident", and came back in the second (Official data) | [App Store, version history](https://apps.apple.com/us/app/tiny-wings/id417817520) |
| Browser version (2024) | One landscape, fixed colours, new hills at each start (Observed, our count) | [Browser version](https://www.andreasilliger.com/) |
| 2.5 (20 February 2025) | Modes with new islands and missions every day; "more diverse and interesting Islands"; bubbles (Official data) | [App Store, version history](https://apps.apple.com/us/app/tiny-wings/id417817520) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Find the value that makes a piece hard, and draw the sizes so that it stays the same. Here it's the steepness: one number sets width and depth together. Then the sizes may vary far more | [`SEED-46`](../../general/randomness.md#SEED-46), [`TAX-19`](../../general/taxonomy.md#TAX-19) | [Browser version](https://www.andreasilliger.com/), measured by us, and our toy |
| Raise the difficulty by that same value, and leave the rest alone | [`PLAT-12`](../../specific/platformer-levels/README.md#PLAT-12) | [Browser version](https://www.andreasilliger.com/), measured by us, and our toy |
| Before you publish a new level every day, let a clumsy test player try it a few times, one that plays like your players. For players of that kind its time tells more about the day than anything that we could measure on the line. For others it tells hardly more than the climb | [`PLAT-13`](../../specific/platformer-levels/README.md#PLAT-13), [`SBS-12`](../../general/search-based.md#SBS-12) | Our toy, with hills after the [tutorial's first try](https://www.kodeco.com/2723-how-to-create-a-game-like-tiny-wings-with-cocos2d-2-x-part-1) |
| If players compare scores over many days, change the look every day and keep the shape, or give the changing shape a mode of its own | [`TAX-70`](../../general/taxonomy.md#TAX-70). [`SEED-13`](../../general/randomness.md#SEED-13) is about giving everybody the same day | [The Next Web, 2011](https://thenextweb.com/news/app-store-classics-the-skys-the-limit-with-tiny-wings), [App Store, version 2.5](https://apps.apple.com/us/app/tiny-wings/id417817520) |
| If something new happens on each date, test an update with a day that the old version has already begun. Players of version 1.1.1 had to change the date or wait a day | [`SEED-50`](../../general/randomness.md#SEED-50) | [App Store, versions 1.1.1 and 1.1.2](https://apps.apple.com/us/app/tiny-wings/id417817520) |
| Take the ranges in your text from the code. The tutorial says up to 40 points more, and its program adds up to 79. Whoever follows the words gets hills that vary less in width | [`TAX-16`](../../general/taxonomy.md#TAX-16) | [Kodeco, hills, page 2](https://www.kodeco.com/2723-how-to-create-a-game-like-tiny-wings-with-cocos2d-2-x-part-1/page/2) |

## Open-source implementations

- `5` [Tiny Wings Remake](https://raw.githubusercontent.com/haqu/tiny-wings/7a66ec876ad8b36086d2702c7f1156293fa1ce38/README.md) (Sergey Tikhonov, begun in June 2011, MIT licence): hills, stripes and a sliding bird for an iPhone of that time.
