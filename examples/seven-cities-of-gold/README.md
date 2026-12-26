# The Seven Cities of Gold: a new continent on a blank disk

The Seven Cities of Gold is a game about discovery for home computers. The player is a Spanish explorer who leaves for the west in 1492 with a few ships, finds land, walks through it as long as the food lasts, trades with the peoples who live there or attacks them, and brings gold and maps home ([Keizer, 1985](https://archive.org/stream/1985-01-computegazette/Compute_Gazette_Issue_19_1985_Jan_djvu.txt), [Bunten Berry, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html)). Ozark Softscape, four people in Little Rock, Arkansas, made it, and Electronic Arts published it in 1984 ([Maher, 2013](https://www.filfre.net/2013/08/seven-cities-of-gold/)). Danielle Bunten Berry led the design. The game credits her as Dan Bunten, so the sources of those years use that name.

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

One can explore the real Americas. Or one puts in a blank disk, and a part of the program called the World Maker writes a continent onto it that nobody has seen before ([Bunten Berry, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html), [C64-Wiki](https://www.c64-wiki.com/wiki/Seven_Cities_of_Gold)). It is worth studying for four reasons.

- **The made-up land is there because players know the real one.** Nobody can discover America if they know where Mexico lies ([Bunten Berry, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html)).
- **It has rules of origin.** Mountains rise where plates of the earth's crust meet, and cultures spread outwards from great centres. So things have neighbours that suit them ([manual, quoted by Maher](https://www.filfre.net/2013/08/seven-cities-of-gold/)).
- **It came out wrong for a long time.** All continents looked like peanuts. In the end the fault lay in the random numbers and not in the rules for land ([Maher, 2013](https://www.filfre.net/2013/08/seven-cities-of-gold/)).
- **Later designers remember it.** Sid Meier and Soren Johnson both name it among the games that shaped them ([Meier, 2012](https://www.pcgamer.com/industry-legends-share-their-gaming-inspirations/), [Johnson, 2008](https://www.gamesradar.com/civilized-conversation-with-soren-johnson/)).

**A note on evidence.** Three texts from 1984 and 1985 carry most of this page: designer's notes and two interviews, all by or with Bunten Berry. Two paragraphs of the manual describe the World Maker. They are read here only as Jimmy Maher quotes them. The program itself was written by Jim Rushing, and no account in Rushing's own words was found. The sources say what the World Maker follows and what comes out. They don't give its rules. This page takes nothing from the game's files, nor from anybody who took the program apart. The designer's notes come from Computer Gaming World and are read in a copy on a fan's website.

Related pages: [Civilization](../civilization/README.md) is Meier's own game with made-up continents, seven years later. [Around The World](../around-the-world/README.md) moves plates, too, and its maker writes down every step. [Starflight](../starflight/README.md), from the same publisher in 1986, had 800 planets, far too many to store, and [Dwarf Fortress](../dwarf-fortress/README.md) lets whole peoples live through a history. [Curious Expedition](../curious-expedition/README.md) sends explorers into unknown land today.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Ozark Softscape. First for the Atari home computers, 1984, from Electronic Arts, then for the Commodore 64, the Apple II and others | [Maher, 2013](https://www.filfre.net/2013/08/seven-cities-of-gold/) |
| Who made what | Danielle Bunten Berry: design, with her brother Bill Bunten, who was also the main play tester. Jim Rushing: the World Maker. Alan Watson: pictures and movement. Joe Ybarra: producer | [Antic, 1985](https://www.atarimagazines.com/v3n9/profiles.php), [Bunten Berry, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html), [Maher, 2013](https://www.filfre.net/2013/08/seven-cities-of-gold/) |
| Generates | The shape of the land, mountains, rivers and other ground, and the peoples who live there. Game space and game systems in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers) (this page's sorting) | [Bunten Berry, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html) |
| Not generated | The map of the real Americas with its peoples, for which the designer and her brother read almost a dozen books, and the pictures, which Watson drew | [Bunten Berry, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html) |
| When | On the player's own computer, before the voyage, and only when the player asks. It takes minutes (see [below](#how-long-did-it-take)) | [Carlisle, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html) |
| Seed | No source names one. The finished world lies on a disk, and one can copy the disk for friends | [Carlisle, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html) |
| Approach | Constructive: each world is built once by rules ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes), the term is this page's). No source speaks of a test that throws bad worlds away | [Bunten Berry, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html) |
| Size | 102,400 points of map, each with one of 25 kinds of ground. About 2,800 screens | [Bunten Berry, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html), [Carlisle, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html) |
| Memory | A disk of 90 kilobytes on the Atari, and 48 kilobytes in the computer | [Bunten Berry, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html), [Watson, 2015](https://nodontdie.com/interviews/alan-watson) |

## Adopted references

- `7` [Seven Cities of Gold: Feature and Designer's Notes](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html) (Sandra Carlisle, June 1984, and Danielle Bunten Berry, October 1984, both in Computer Gaming World, copied on RetroReviews.org; Observed by a play tester, then Developer): what the World Maker follows, what it can produce, and how the map fits on a disk. **Start here.**
- `6` [Interviewing Dan Bunten](https://www.atarimagazines.com/v3n9/profiles.php) (Arthur Leyenberger, Antic, January 1985; Developer interview): why it is about discovery, lands more advanced than Europe, and what players said when they used force.
- `6` [Inside View: The Designers Behind M.U.L.E.](https://archive.org/stream/computes-gazette-issue-012-june-1984/Compute%21%27s%20Gazette%20Issue%20012%20%28June%201984%29_djvu.txt) (Kathy Yakal, Compute!'s Gazette, June 1984, pages 28 to 34, scanned text; Developer interview): the reason for the World Maker, and the four months that it took.
- `5` [Seven Cities of Gold](https://www.filfre.net/2013/08/seven-cities-of-gold/) (Jimmy Maher, The Digital Antiquarian, August 2013; Analysis, with quotations from the manual and the makers): the manual's words on plates and cultures, and the story of the peanut.
- `5` [The Designer's Designer](https://www.filfre.net/2018/11/the-designers-designer/) (Jimmy Maher, November 2018; Analysis, with quotations): Heart of Africa, what its designer thought of its chance, and the edition of 1993.
- `5` [Danielle Berry](https://dadgum.com/halcyon/BOOK/BERRY.HTM) (James Hague, Halcyon Days, 1997; Developer interview): getting lost in the woods, and a world larger than the memory.
- `5` [Alan Watson](https://nodontdie.com/interviews/alan-watson) (David Wolinsky, Don't Die, December 2015; Developer interview): 48 kilobytes, and news that travels between villages.
- `5` [Unexpected Feelings: Counterfactual History in The Seven Cities of Gold](https://dl.digra.org/index.php/dl/article/download/2543/2536/2572) (Diego Calderara, DiGRA 2025, extended abstract; Analysis): what the made-up land gave to players, and where the game fails its own aim.
- `4` [Seven Cities of Gold](https://archive.org/stream/1985-01-computegazette/Compute_Gazette_Issue_19_1985_Jan_djvu.txt) (Gregg Keizer, Compute!'s Gazette, January 1985, from page 98, scanned text; Observed): a review that explains the two models.
- `4` [CIVilized conversation with Soren Johnson](https://www.gamesradar.com/civilized-conversation-with-soren-johnson/) (Kieron Gillen, GamesRadar, February 2008; interview with another developer): what it was like to wait for a continent.
- `4` [Industry legends share their gaming inspirations](https://www.pcgamer.com/industry-legends-share-their-gaming-inspirations/) (Owen Hill, PC Gamer, March 2012; report of a talk): Sid Meier on the game.
- `4` [Videogame Classics: Seven Cities of Gold](https://www.gamedeveloper.com/design/videogame-classics-seven-cities-of-gold) (DanielThomas MacInnes, September 2010; Observed, with a Developer comment): a player's view, and the designer's on what she was proud of.
- `4` [Heart of Africa](https://www.atarimagazines.com/compute/issue71/review_heart_of_africa.php) (Neil Randall, Compute!, April 1986; Observed): what is lost when the land is the same each time.
- `4` [The Seven Cities of Gold: Not won!](https://datadrivengamer.blogspot.com/2022/03/the-seven-cities-of-gold-not-won.html) (Ahab, Data Driven Gamer, March 2022; Observed): a thorough player gives up twice.
- `4` [Finding Aid to the Dan Bunten (Dani Bunten Berry) Papers](https://www.museumofplay.org/app/uploads/2021/09/Finding-Aid-to-the-Dan-Bunten-Dani-Bunten-Berry-papers_091018.pdf) (The Strong National Museum of Play, 2013): which papers exist, and which stay closed until 2060.
- `4` [Seven Cities of Gold](https://www.c64-wiki.com/wiki/Seven_Cities_of_Gold) (C64-Wiki; Wiki): the Commodore 64 version.
- `3` [Seven Cities of Gold: Commemorative Edition](https://www.gog.com/en/game/seven_cities_of_gold_ce) (GOG, store page with reviews by buyers; Observed): the version of 1993.
- `3` [Ozark Softscape: Creators of MULE](https://www.oocities.org/conspiracyprime/e2_ozark.htm) (Karl Mamer, written between 2003 and 2008, from the author's old home page; Analysis): the peanuts, before Maher told of them.

## How it works

The table follows a made-up world from the blank disk to the voyage, in the versions of 1984. The order of steps 2 to 6 is this page's. Of it, the makers only say that the land is made first and "then populated" ([Bunten Berry, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html)).

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Ask for a world and put in a blank disk.** To play, one first makes a map disk. It gets either the real Americas or a made-up land | [Generated ahead or in play](../../general/taxonomy.md#TAX-3) | Observed; Wiki | [Keizer, 1985](https://archive.org/stream/1985-01-computegazette/Compute_Gazette_Issue_19_1985_Jan_djvu.txt), [C64-Wiki](https://www.c64-wiki.com/wiki/Seven_Cities_of_Gold) |
| 2 | **Lay out the land.** A model of moving plates is "consulted for each creation". What comes out goes from chains of islands to large double continents joined by an isthmus, a narrow bridge of land | [Simulation](../../general/simulation.md) | Developer (manual, designer's notes) | [Maher, 2013](https://www.filfre.net/2013/08/seven-cities-of-gold/), [Bunten Berry, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html) |
| 3 | **Raise mountains where plates bump into each other.** Secondary ranges may be added, like the Allegheny Mountains on the real map | [A cause for each feature](../../general/simulation.md#SIM-6) | Developer (manual) | [Maher, 2013](https://www.filfre.net/2013/08/seven-cities-of-gold/) |
| 4 | **Add river valleys and the rest of the ground** "according to geologic rules". A play tester lists swamps, plains, forests and rivers. Which rule makes a swamp or a forest, nobody says | [Land from several passes](../../specific/terrain/README.md) | Developer; Observed | [Bunten Berry, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html), [Carlisle, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html) |
| 5 | **Decide how far culture reaches in this world.** Its influence may vary. Now and then a continent has no people on the level of the Incas, and others are "highly civilized from coast to coast". The peoples can be as advanced as the Japanese of that age | [Rare extremes](../../general/taxonomy.md#TAX-23) | Developer (manual, designer's notes) | [Maher, 2013](https://www.filfre.net/2013/08/seven-cities-of-gold/), [Bunten Berry, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html) |
| 6 | **Settle the land from the centres outwards.** The influence of the great civilizations spreads. So pueblo towns generally stand between city-states and simple farmers. There are six levels in all | [Places that fit their neighbours](../../specific/cities/README.md) | Developer (manual, designer's notes) | [Maher, 2013](https://www.filfre.net/2013/08/seven-cities-of-gold/), [Bunten Berry, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html) |
| 7 | **Pack the map and write it to the disk.** "Through a combination of techniques" 102,400 points fit. The techniques aren't named | [Store the result](../../general/randomness.md#SEED-43) | Developer | [Bunten Berry, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html) |
| 8 | **Read the next piece while the player goes on.** Ozark changed the routines for the disk on the Atari and the Commodore 64 so that both happen at once. The Apple was fast enough without this | [Ready before the player arrives](../../general/taxonomy.md#TAX-3) | Developer | [Bunten Berry, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html) |
| 9 | **Show very little of it.** The player looks through a window of three and a half inches at a world that would measure 12 by 20 feet. "You will never have a sense of knowing everything" | [Known and unknown land](../../specific/terrain/README.md) | Developer | [Antic, 1985](https://www.atarimagazines.com/v3n9/profiles.php) |
| 10 | **Let the player draw the map by walking.** Beginners see the villages. On the two higher levels, one has to stop and look for a place that blinks | [Difficulty that players choose](../../specific/game-design/README.md#DESIGN-39) | Observed | [Keizer, 1985](https://archive.org/stream/1985-01-computegazette/Compute_Gazette_Issue_19_1985_Jan_djvu.txt), [Carlisle, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html) |
| 11 | **Let news travel.** The villages tell each other how the strangers behaved. How far and how fast depends on the size of the village | [News that spreads and fades](../../specific/characters/README.md#CHAR-11) | Developer | [Watson, 2015](https://nodontdie.com/interviews/alan-watson) |
| 12 | **Keep the world.** The explored map is saved in the pub back in Spain | [Store the result](../../general/randomness.md#SEED-43) | Observed | [Trunzo, 1984](https://www.atarimagazines.com/compute/issue52/323_1_REVIEWS_THE_SEVEN_CITIES_OF_GOLD.php) |

What the sources don't say: how many plates there are, how they move, and how land follows from them; whether climate plays a part; how many centres of culture a world gets, and how the level at a place is worked out; how gold, mines and lost cities find their places in a made-up world; whether bad worlds are thrown away; and where the random numbers start.

### Why a game about discovery needed land that nobody knows

Shortly before, Bunten Berry had gone backpacking alone and got lost. "In Arkansas you're never more than a day's walk from a major road", she said later, and still it was "a very viscerally intense feeling". She wanted that feeling in the game, so its new world was not to be "the North and South America we already knew" ([Halcyon Days, 1997](https://dadgum.com/halcyon/BOOK/BERRY.HTM)).

In 1984 she put it more plainly: "Most of us know too much about geography to be able to experience that feeling" ([Compute!'s Gazette, June 1984](https://archive.org/stream/computes-gazette-issue-012-june-1984/Compute%21%27s%20Gazette%20Issue%20012%20%28June%201984%29_djvu.txt)). On a real map players see through the game at once. They would "head straight for the Aztecs in Mexico or the Incas in Peru". In a made-up land one knows neither where the high cultures are nor who they are ([Bunten Berry, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html)).

The reviews bear her out. Carlisle sailed about in the real Caribbean, thought that the islands looked familiar, checked an atlas and named three of them ([Carlisle, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html)). In 2022 a blogger who wanted to try the famous world generator recognised Hispaniola and Cuba after the first voyage and saw that it hadn't been running at all ([Data Driven Gamer, 9 March 2022](https://datadrivengamer.blogspot.com/2022/03/the-seven-cities-of-gold-master-of-none.html)).

The other side was heard, too. Keizer thought that knowing the map didn't really harm the game, because dealing with the people is its heart ([Keizer, 1985](https://archive.org/stream/1985-01-computegazette/Compute_Gazette_Issue_19_1985_Jan_djvu.txt)).

### Two models instead of scattered pieces

"This sophisticated algorithm does not merely drop mountains, rivers, villages, etc. just anywhere on the land", wrote the play tester ([Carlisle, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html)). What does it do instead? It asks two models, one for the earth and one for the people.

**The earth.** The crust of the earth consists of plates that move. Where two of them push against each other, the ground folds up into mountains. A generator that knows this puts its mountains in long ranges along a border, and not in heaps here and there. (Noise can make long ranges too, if it is folded into ridges. What it lacks is the border, as the demo [Mountains where plates meet](../../demos/mountains-where-plates-meet.html#step=8) counts.) That is all that the quoted part of the manual promises ([Maher, 2013](https://www.filfre.net/2013/08/seven-cities-of-gold/)). It says that a model is "consulted". How much was really calculated is open.

Makers of games still work with this idea. In a post of 2023, Thomas ten Cate grows plates from continents and gives each a speed and a direction. Where two pieces of continent are "on a collision course", a curve in the shape of a mountain is added to the height, with noise to roughen it ([Ten Cate, 2023](https://frozenfractal.com/blog/2023/11/13/around-the-world-2-plate-tectonics/), see [Around The World](../around-the-world/README.md)). [Civilization VII](../civilization/README.md) starts from plates as well. Meier's first Civilization of 1991 did without: it stacked short random walks (see [its page](../civilization/README.md)). No source says that any of them took the idea from the World Maker.

**The people.** The second model spreads influence outwards from great civilizations. So a middle level, such as the pueblo towns, generally comes between city-states and simple farmers ([Maher, 2013](https://www.filfre.net/2013/08/seven-cities-of-gold/)). Keizer explains what this prevents: early cultures as "neighbors to huge city-states" ([Keizer, 1985](https://archive.org/stream/1985-01-computegazette/Compute_Gazette_Issue_19_1985_Jan_djvu.txt)). For the player it is a clue. Whoever meets a richer village than the last one may be on the way to a city (this page's reasoning).

Johnson, who later led the work on Civilization IV, remembers the effect: "it wasn't just randomly scattered. It looked intelligent" ([Johnson, 2008](https://www.gamesradar.com/civilized-conversation-with-soren-johnson/)).

### The peanut

Rushing worked on the World Maker for about four months ([Compute!'s Gazette, June 1984](https://archive.org/stream/computes-gazette-issue-012-june-1984/Compute%21%27s%20Gazette%20Issue%20012%20%28June%201984%29_djvu.txt)). The coding of the whole game took six ([Antic, 1985](https://www.atarimagazines.com/v3n9/profiles.php)). The first versions always gave the same result, a continent "shaped like a giant peanut". In the end Rushing found a fault in the program's own source of random numbers ([Maher, 2013](https://www.filfre.net/2013/08/seven-cities-of-gold/)). Karl Mamer had told of the peanuts some years earlier, but without the reason ([Mamer, 2003 to 2008](https://www.oocities.org/conspiracyprime/e2_ozark.htm)). Neither writer says where the story comes from, and neither says what kind of fault it was.

A computer has no real chance. It works out a row of numbers that only looks like chance. If this row is poor, for example because it always starts alike, then every rule that asks it gets the same answers. The land then comes out alike, however good the rules for land are (this page's reasoning). From outside it looks as if the shape were the problem. That makes such a fault hard to find.

The demo tells it with biscuits. In a bakery with a broken machine for random numbers, two biscuits have 73% of their dough in common on average, against 38% with a good machine. None of the 125 settings of the rule for shape puts that right. A machine whose numbers soon repeat gives a few shapes again and again, not a single one. Which fault it was in the game, nobody has said.

<div class="demo" data-demo="every-biscuit-looks-the-same" data-step="1" data-steps="1-5" markdown>

[Interactive demo: Every biscuit looks the same, steps 1 to 5](../../demos/every-biscuit-looks-the-same.html#step=1&steps=1-5)

</div>

Then came the day of the first believable new world. The designer called Ybarra at Electronic Arts, who told Maher about it many years later: "The energy and excitement was terrific" ([Maher, 2013](https://www.filfre.net/2013/08/seven-cities-of-gold/)).

She stayed critical of how games use chance. In 1997 she complained that many designers used "very primitive techniques to create randomness". In the real world, she said, values that crowd around an average are far more common than values that are all equally likely ([Halcyon Days, 1997](https://dadgum.com/halcyon/BOOK/BERRY.HTM)).

### A world larger than the memory

The size came first. What struck her most about the New World was how large it was, and players were to feel it. This decision brought two tasks: to store enough data for such a world, and to get it back without stopping the game. "Our first decision painted us into a corner", she wrote. The only way out was to invent the technology ([Bunten Berry, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html)).

The sums can be checked (this page's calculation, with her numbers). A map of 102,400 points needs 102,400 bytes if each point gets a byte. The Atari's disk holds 90 kilobytes, which is 92,160 bytes. So it doesn't fit. But 25 kinds of ground don't need a whole byte. Five bits can tell 32 kinds apart, and then the map takes 64,000 bytes. Carlisle writes that the map of the Americas took "approximately 65K of disk memory" ([Carlisle, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html)). The makers name no method. The sum only shows that no miracle was needed.

With about 2,800 screens ([Carlisle, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html)), one screen shows about 37 points of the map (this page's calculation). It would take more than eight hours to cross every piece of land without stopping ([Carlisle, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html)). The computer never holds more than a part. The rest lies on the disk and is fetched on the way, "spooling the floppy", as she called it ([Halcyon Days, 1997](https://dadgum.com/halcyon/BOOK/BERRY.HTM)). The play tester of the Atari version hardly ever noticed the drive ([Carlisle, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html)).

### How long did it take?

The accounts differ, and they don't all time the same thing.

| Who | Time | What was timed | Source |
| --- | --- | --- | --- |
| Jimmy Maher, 2013 | "a solid ten minutes" | Each made-up map, on the Atari | [Maher, 2013](https://www.filfre.net/2013/08/seven-cities-of-gold/) |
| Sandra Carlisle, June 1984 | About 15 minutes | A made-up map, on the Atari, by a play tester | [Carlisle, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html) |
| C64-Wiki | About 20 minutes | A made-up map, on the Commodore 64 | [C64-Wiki](https://www.c64-wiki.com/wiki/Seven_Cities_of_Gold) |
| Soren Johnson, 2008 | Four or five minutes | A made-up continent, from memory. The computer isn't named | [Johnson, 2008](https://www.gamesradar.com/civilized-conversation-with-soren-johnson/) |

With 102,400 points, ten minutes are about 170 points in a second, and fifteen are about 114 (this page's calculation). Different computers, and perhaps the time to prepare the disk, may explain part of the spread.

The wait even did some good. "It took so long your imagination was thinking... Wow! What's going on inside my computer?", says Johnson. Then came a huge world to explore ([Johnson, 2008](https://www.gamesradar.com/civilized-conversation-with-soren-johnson/)).

### Peoples on a ladder

The game puts the peoples of the Americas on six levels, from "small tribes of poor hunter/gathers to the cities of the Incas" ([Bunten Berry, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html)). The level shows. Small hunting tribes live in tents, Aztecs and Incas among stepped pyramids, and the great cities have the most gold ([Carlisle, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html), [C64-Wiki](https://www.c64-wiki.com/wiki/Seven_Cities_of_Gold)). In a made-up land, the World Maker decides who lives where.

These are assumptions of a model and not findings about history. That all peoples stand on one ladder, that culture flows outwards from a few great centres, and that some of them are "primitive" is how a game and its reviewers spoke in 1984. This page reports it, because it decides what the generator makes.

One idea goes against the usual story. If the land could be different, so could the state of its peoples. Bunten Berry had Japan and China in mind. There the conquerors would not have had a chance: "They would have been lucky to get enough food to go back home" ([Antic, 1985](https://www.atarimagazines.com/v3n9/profiles.php)). So a made-up world may contain peoples who are more advanced than the visitors. No source found tells whether a player ever met them.

**What she wanted.** The publisher advertised "A Second Chance to Get the New World Right" ([quoted by Calderara, 2025](https://dl.digra.org/index.php/dl/article/download/2543/2536/2572)). Players should decide for themselves, without a sermon, how they deal with the people. She called the conquest "efficient, inexpensive, and so tantalizing that it's tough to avoid it", and thought that trade was still the best way ([Compute!'s Gazette, June 1984](https://archive.org/stream/computes-gazette-issue-012-june-1984/Compute%21%27s%20Gazette%20Issue%20012%20%28June%201984%29_djvu.txt)). The king scolds a cruel player and asks for more gold in the same breath. She took this double standard from history ([Antic, 1985](https://www.atarimagazines.com/v3n9/profiles.php)).

**What came out.** Calderara compared the design with reviews, tests and memories of players. Exploring worked, and the made-up continents helped. Dealing with the people "failed to provide a meaningful choice": peaceful play is "slow and unrewarding, while violence is fast and efficient". The abstract also speaks of glaring problems in how the game shows indigenous people ([Calderara, 2025](https://dl.digra.org/index.php/dl/article/download/2543/2536/2572)). The blogger of 2022 agrees about the choice: for a player who only counts gains, nothing spoke against conquest ([Data Driven Gamer, 12 March 2022](https://datadrivengamer.blogspot.com/2022/03/the-seven-cities-of-gold-not-won.html)). Part of it is a matter of touch. Villagers crowd around the visitor, and whoever bumps into one kills that person. The designer herself said that this looked "like an arcade game that doesn't quite work" ([Antic, 1985](https://www.atarimagazines.com/v3n9/profiles.php)).

A new map changes nothing in this. The land is unknown, but the player still arrives as a conqueror, with the same means and the same reward (this page's reading).

### What people thought of the made-up worlds

**Reviewers liked them.** Keizer advised trying them after the real map, and counted "hundreds if not thousands" of worlds ([Keizer, 1985](https://archive.org/stream/1985-01-computegazette/Compute_Gazette_Issue_19_1985_Jan_djvu.txt)). Randall missed them in the next game: "Discoveries are less exciting when you know about them beforehand" ([Randall, 1986](https://www.atarimagazines.com/compute/issue71/review_heart_of_africa.php)).

**Designers disagree.** Meier says that the game opened his eyes. It showed him that a game "can place a whole world inside your computer that's just waiting to be explored" ([Geryk, 2014](https://www.wargamespace.com/2014/05/05/in-search-of-old-new-worlds/)). He made Floyd of the Jungle before he played it, and Pirates!, Railroad Tycoon and Civilization afterwards ([Meier, 2012](https://www.pcgamer.com/industry-legends-share-their-gaming-inspirations/)). None of these remarks is about the generator in particular. Johnson's is: a game that made a new world each time stood out in a time of repetitive arcade games ([Johnson, 2008](https://www.gamesradar.com/civilized-conversation-with-soren-johnson/)). Maher goes further and says that such worlds, made by chance and yet believable, "became a staple of grand strategy games to come" ([Maher, 2013](https://www.filfre.net/2013/08/seven-cities-of-gold/)). Brian Reynolds, who designed Colonization, a game about the same age, didn't like it: "It all felt like empty forests" ([Maher, 2020](https://www.filfre.net/2020/12/ethics-in-strategy-gaming-part-2-colonization/)).

**Land alone doesn't carry a game.** Maher enjoyed filling in the map until it wore off, and then wished for goals. A comment below the article adds that the ground gets "very samey" ([Maher, 2013, with comments](https://www.filfre.net/2013/08/seven-cities-of-gold/)). The blogger found that the game "needed more to see and more to do". A second try two years later, on a made-up map, led through a slice of "a megacontinent full of Aztecs and Pueblos" and ended with lost ships once more ([Data Driven Gamer, 12 March 2022, with comments](https://datadrivengamer.blogspot.com/2022/03/the-seven-cities-of-gold-not-won.html)).

**And the designer?** Her next game, Heart of Africa, shows the real Africa, and chance seems to move only what is hidden in it (see [below](#where-the-accounts-differ)). She was later unhappy with the outcome: "the attempt to make a replayable adventure game made for a shallow product". Her guess at the reason: if the parts can be shifted about at random, they aren't "substantive enough to make for a compelling game" ([Maher, 2018](https://www.filfre.net/2018/11/the-designers-designer/)). She said this about an adventure with a treasure to find. About the made-up continents she was proud: they made exploring "a challenge fraught with peril and surprises" ([MacInnes, 2010](https://www.gamedeveloper.com/design/videogame-classics-seven-cities-of-gold)).

### Where the accounts differ

| Question | Accounts | Source |
| --- | --- | --- |
| How many levels of culture are there? | Six, says the designer. The C64-Wiki lists five kinds of settlement, with an extra for capitals | [Bunten Berry, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html); [C64-Wiki](https://www.c64-wiki.com/wiki/Seven_Cities_of_Gold) |
| Are there lost cities in a made-up land? | The play tester mentions a lost village only for the real map. A reader of Maher's found cities of gold in both kinds of world. A buyer at GOG remembers that there were always two | [Carlisle, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html); [Maher, 2013, comment of May 2022](https://www.filfre.net/2013/08/seven-cities-of-gold/); [GOG, review of September 2014](https://www.gog.com/en/game/seven_cities_of_gold_ce) |
| Does Heart of Africa have random maps? | Yes, writes Maher. "Only One World To Explore", wrote a reviewer in 1986, who found real rivers and towns. GOG's description says that the tomb and other valuables change their places with each new game. Probably only the hiding places move (this page's reading) | [Maher, 2018](https://www.filfre.net/2018/11/the-designers-designer/); [Randall, 1986](https://www.atarimagazines.com/compute/issue71/review_heart_of_africa.php); [GOG Dreamlist](https://www.gog.com/dreamlist/game/heart-of-africa-1985) |
| Who made the edition of 1993? | GOG names Ozark Softscape. Maher writes that Bunten Berry had "little to nothing to do with the project". A buyer says that it was designed by Sega, without a source | [GOG](https://www.gog.com/en/game/seven_cities_of_gold_ce); [Maher, 2018](https://www.filfre.net/2018/11/the-designers-designer/) |

### Papers that may tell more

Much could still be learned. The Strong, a museum of play in Rochester, keeps papers of the designer, given by her children. Among them are scripts for this game from about 1983 and 1984. Two folders on a second Seven Cities of Gold, agreements and a first concept of 1991 and 1992, stay closed until 2060. The list names nothing on the World Maker ([The Strong, finding aid](https://www.museumofplay.org/app/uploads/2021/09/Finding-Aid-to-the-Dan-Bunten-Dani-Bunten-Berry-papers_091018.pdf)).

## Family

What came before and after, as far as sources say, as data from [lineage.csv](../lineage.csv), shown with the other families on [Families of games](../families.md):

<!-- lineage:seven-cities-of-gold -->

| Game | Year | Descends from | What it changed in generation | Evidence | Source |
| --- | --- | --- | --- | --- | --- |
| The Seven Cities of Gold | 1984 | — | The first of this family: a real map of the Americas and a World Maker that writes a new continent to a blank disk, with mountains where plates meet and peoples whose influence spreads out from great civilizations | Developer | [Bunten Berry, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html), [Maher, 2013](https://www.filfre.net/2013/08/seven-cities-of-gold/) |
| Heart of Africa | 1985 | The Seven Cities of Gold (successor) | One map, the real Africa; the tomb and other valuables lie in a new place in each game | Observed; Analysis | [Randall, 1986](https://www.atarimagazines.com/compute/issue71/review_heart_of_africa.php), [Maher, 2018](https://www.filfre.net/2018/11/the-designers-designer/), [GOG Dreamlist](https://www.gog.com/dreamlist/game/heart-of-africa-1985) |
| Seven Cities of Gold: Commemorative Edition | 1993 | The Seven Cities of Gold (remake) | The real map or a random one again; a buyer who knew the original finds the new generator less logical | Observed | [GOG](https://www.gog.com/en/game/seven_cities_of_gold_ce), [Compute!, December 1993](https://www.atarimagazines.com/compute/issue159/112_Beta_games.php) |

<!-- /lineage:seven-cities-of-gold -->

## Versions

| Version | What is known about its worlds | Source |
| --- | --- | --- |
| Atari home computers (1984) | The original | [Maher, 2013](https://www.filfre.net/2013/08/seven-cities-of-gold/) |
| Commodore 64 (1984) | Has the World Maker, and reads the disk during play like the Atari version | [Compute!'s Gazette, 1985](https://archive.org/stream/1985-01-computegazette/Compute_Gazette_Issue_19_1985_Jan_djvu.txt), [Bunten Berry, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html), [C64-Wiki](https://www.c64-wiki.com/wiki/Seven_Cities_of_Gold) |
| Apple II (1984) | Written with Mark Botner, a student, in the summer of 1984. The disk was fast enough without the special routines | [Maher, 2013](https://www.filfre.net/2013/08/seven-cities-of-gold/), [Bunten Berry, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html) |
| IBM PC (1985), Macintosh and Amiga (1986) | Made by Electronic Arts, not by Ozark. No source found describes their World Maker | [Baker, 2022](https://nodicenoglory.com/retrospective-of-the-seven-cities-of-gold-video-game/), [Halcyon Days, 1997](https://dadgum.com/halcyon/BOOK/BERRY.HTM) |
| Heart of Africa (1985) | The next game by Ozark, set in 1890: the real Africa, with a hidden tomb that has a new place each time | [Randall, 1986](https://www.atarimagazines.com/compute/issue71/review_heart_of_africa.php), [Maher, 2018](https://www.filfre.net/2018/11/the-designers-designer/), [GOG Dreamlist](https://www.gog.com/dreamlist/game/heart-of-africa-1985) |
| Commemorative Edition (PC, 1993) | Better pictures and sound, goals set by the crown, and again either the real map or a random one. A buyer who knew the original finds the new generator worse: it used to place mountains and rivers logically, and now rivers run "through the deserts". Some real rivers cross deserts, too, so this proves little. No other source judges it | [GOG](https://www.gog.com/en/game/seven_cities_of_gold_ce), [Compute!, December 1993](https://www.atarimagazines.com/compute/issue159/112_Beta_games.php), [Maher, 2018](https://www.filfre.net/2018/11/the-designers-designer/) |

## Lessons

| Lesson | Related rule | Source |
| --- | --- | --- |
| If your game is about finding out, ask what players already know. For a famous place, offer an invented one beside it, and keep the real one for those who want to learn or to start gently | [`TAX-27`](../../general/taxonomy.md#TAX-27), [`SEED-16`](../../general/randomness.md#SEED-16) | [Compute!'s Gazette, June 1984](https://archive.org/stream/computes-gazette-issue-012-june-1984/Compute%21%27s%20Gazette%20Issue%20012%20%28June%201984%29_djvu.txt), [Keizer, 1985](https://archive.org/stream/1985-01-computegazette/Compute_Gazette_Issue_19_1985_Jan_djvu.txt) |
| Give invented land a cause, even a simple one. Ranges that follow a border between plates look as if they belonged there. One player still remembered in 2008 how sensible such a world looked | [`SIM-6`](../../general/simulation.md#SIM-6), [`SIM-7`](../../general/simulation.md#SIM-7) | [Maher, 2013](https://www.filfre.net/2013/08/seven-cities-of-gold/), [Johnson, 2008](https://www.gamesradar.com/civilized-conversation-with-soren-johnson/) |
| Let the rank of a settlement follow from how far it is from a few centres. Then neighbours fit each other, and nobody has to check pairs. The makers used it for cultures, and it may serve for wealth, danger or language, too (this page's extension) | [`CITY-25`](../../specific/cities/README.md#CITY-25) | [Maher, 2013](https://www.filfre.net/2013/08/seven-cities-of-gold/), [Keizer, 1985](https://archive.org/stream/1985-01-computegazette/Compute_Gazette_Issue_19_1985_Jan_djvu.txt) |
| Leave room for worlds at both ends of the scale, here a land without any great culture and one that is full of them. Tell players that both exist, so that they don't take an empty land for a fault | [`TAX-23`](../../general/taxonomy.md#TAX-23), [`TAX-11`](../../general/taxonomy.md#TAX-11) | [Maher, 2013](https://www.filfre.net/2013/08/seven-cities-of-gold/) |
| If all results have the same shape, find out whether the rules or the random numbers are at fault before you change either: test the numbers by themselves, and put numbers that you know are good into the rules. Here the rules weren't to blame | [`SEED-22`](../../general/randomness.md#SEED-22) | [Maher, 2013](https://www.filfre.net/2013/08/seven-cities-of-gold/) |
| A good world may take a quarter of an hour if it is made once, before play, and then kept. What must be fast is reading it back | [`TAX-3`](../../general/taxonomy.md#TAX-3), [`SEED-43`](../../general/randomness.md#SEED-43) | [Carlisle, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html), [Bunten Berry, 1984](http://www.retroreviews.org/Computer%20Games/SevenCitiesOfGold.html) |
| New land makes finding new again, but not the rest of the game. Put into it something worth finding and something to do | [`TAX-6`](../../general/taxonomy.md#TAX-6), [`TAX-83`](../../general/taxonomy.md#TAX-83) | [Maher, 2013](https://www.filfre.net/2013/08/seven-cities-of-gold/), [Reynolds, in Maher, 2020](https://www.filfre.net/2020/12/ethics-in-strategy-gaming-part-2-colonization/), [Data Driven Gamer, 12 March 2022](https://datadrivengamer.blogspot.com/2022/03/the-seven-cities-of-gold-not-won.html) |
| Look at what pays in your game, and compare it with what you want to say. Here peace was meant to be the better way, and force was the quicker one. A scolding that costs nothing changes little | [`DESIGN-31`](../../specific/game-design/README.md#DESIGN-31), [`DESIGN-21`](../../specific/game-design/README.md#DESIGN-21) | [Calderara, 2025](https://dl.digra.org/index.php/dl/article/download/2543/2536/2572), [Antic, 1985](https://www.atarimagazines.com/v3n9/profiles.php) |
| In a story, don't make every piece exchangeable. Pieces that can lie anywhere carry little meaning, said the designer about her own next game | [`QUEST-11`](../../specific/quests/README.md#QUEST-11) | [Maher, 2018](https://www.filfre.net/2018/11/the-designers-designer/) |
