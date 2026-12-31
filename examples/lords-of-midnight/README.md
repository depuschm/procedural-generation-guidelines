# The Lords of Midnight and Midwinter: 32,000 views from a small map, then a fractal island

The Lords of Midnight is a mix of war game and adventure for the ZX Spectrum, a home computer with 48 kilobytes of memory. Mike Singleton wrote it alone, and Beyond published it in 1984 ([Maher, 2014](https://www.filfre.net/2014/01/mike-singleton-and-the-lords-of-midnight/)). The player leads a handful of lords through a land of snow, looks out through their eyes, wins allies and fights the armies of the Witchking Doomdark ([reviews, 1984](https://spectrumcomputing.co.uk/zxsr.php?id=6604)). The sequel, Doomdark's Revenge, followed within the year ([Maher, 2014](https://www.filfre.net/2014/01/mike-singleton-and-the-lords-of-midnight/)). In Midwinter, for the Atari ST, Singleton and the team of Maelstrom Games let the player ski and glide over an island in a new ice age ([Moss, 2018](https://lifeandtimes.games/episodes/files/9.html)). Its sequel Flames of Freedom, also called Midwinter II, has 42 islands ([The One, December 1990](https://archive.org/stream/The_One_Issue_027/The_One_Issue_027_djvu.txt)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

**The land of the first game isn't generated.** Singleton drew its map by hand ([Maher, 2014](https://www.filfre.net/2014/01/mike-singleton-and-the-lords-of-midnight/), [Sinclair User Annual, 1984](https://oldwww.nvg.ntnu.no/sinclair/industry/programmers/mikesingleton_sua84.htm)). The game still belongs in this collection, because of what it does with that map: no picture of the land is stored, and every view is put together by rules in the moment when the player looks ([Micro Adventurer, August 1984](https://spectrumcomputing.co.uk/zxsr.php?id=6604), [Your Spectrum, June 1984](https://spectrumcomputing.co.uk/zxsr.php?id=6604)). The games are worth studying for four reasons.

- **A small map gives many pictures.** About 4,000 places, seen in eight directions, make about 32,000 views. The program that draws them takes less than one kilobyte, and the drawings it uses take about 17 ([Sinclair User Annual, 1984](https://oldwww.nvg.ntnu.no/sinclair/industry/programmers/mikesingleton_sua84.htm)).
- **Everything in the picture counts.** Singleton found that the pictures in other adventures "look very nice but don't tell you very much" ([Sinclair User Annual, 1984](https://oldwww.nvg.ntnu.no/sinclair/industry/programmers/mikesingleton_sua84.htm)). Here a tower on the horizon is a tower that one can walk to ([Moss, 2018](https://lifeandtimes.games/episodes/files/9.html)).
- **The sequel shows what independent characters cost.** Its lords move about, make alliances and break them on their own. Later Singleton thought that this had made planning too hard, because the player hears too little of it ([Maher, 2014](https://www.filfre.net/2014/01/mike-singleton-and-the-lords-of-midnight/)).
- **Midwinter turned from drawn land to computed land.** People fixed its shape after sea charts of the Azores, and the land was "fractal generated" ([ACE, January 1990](https://archive.org/stream/ace-magazine-pdfs/AcePdf028_djvu.txt)). How exactly the two were joined, no source found explains.

A note on evidence. Singleton died in 2012 ([Maher, 2014](https://www.filfre.net/2014/01/mike-singleton-and-the-lords-of-midnight/)). This page rests on interviews from 1984 to 1990, on later articles that quote Singleton, on reviews of the time and on what players report. Nothing comes from the games' files. One article explains in detail how the program finds the squares in view and places them on the screen. It prints reconstructed program code beside the explanation, so this page neither uses nor links it.

Related pages: [Elite](../elite/README.md), from the same year, is the game that Jimmy Maher compares with this one. Both had to make much from little memory ([Maher, 2014](https://www.filfre.net/2014/01/mike-singleton-and-the-lords-of-midnight/)). But Elite computes its places, and The Lords of Midnight only its pictures. [The Sentinel](../the-sentinel/README.md) also shows a land of squares from the inside, and makes that land from a number. [Rescue on Fractalus!](../rescue-on-fractalus/README.md) made fractal mountains during flight, five years before Midwinter.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Mike Singleton: The Lords of Midnight and Doomdark's Revenge, ZX Spectrum, 1984, published by Beyond. Maelstrom Games: Midwinter, Atari ST, 1989, then Amiga and PC, and Flames of Freedom, 1991 | [Maher, 2014](https://www.filfre.net/2014/01/mike-singleton-and-the-lords-of-midnight/), [SF Encyclopedia](https://sf-encyclopedia.com/entry/midwinter) |
| Generates | The first two games: views, lines of text, and what the computer's characters do. Midwinter: the detail of the ground. Between game bits and game space in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers) (this page's sorting) | [Sinclair User Annual, 1984](https://oldwww.nvg.ntnu.no/sinclair/industry/programmers/mikesingleton_sua84.htm), [The CRPG Addict, 2021](https://crpgaddict.blogspot.com/2021/09/game-432-lords-of-midnight-1984.html), [ACE, January 1990](https://archive.org/stream/ace-magazine-pdfs/AcePdf028_djvu.txt) |
| Made by hand | The map and the names of the first game, the drawings of its mountains and towers, and the coarse shape of Midwinter's island | [Maher, 2014](https://www.filfre.net/2014/01/mike-singleton-and-the-lords-of-midnight/), [Sinclair User Annual, 1984](https://oldwww.nvg.ntnu.no/sinclair/industry/programmers/mikesingleton_sua84.htm), [ACE, January 1990](https://archive.org/stream/ace-magazine-pdfs/AcePdf028_djvu.txt) |
| When | The views during play, each time the player looks or moves | [Your Spectrum, June 1984](https://spectrumcomputing.co.uk/zxsr.php?id=6604) |
| Seed | None is known for the first game, whose things seem to lie in the same places each time. In Midwinter chance decides where the player and the enemy begin | [The CRPG Addict, 2021](https://crpgaddict.blogspot.com/2021/09/game-432-lords-of-midnight-1984.html), [Compute!, April 1992](https://www.atarimagazines.com/compute/issue139/116_Midwinter.php) |
| Approach | Constructive: ready-made drawings, put together by rules ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes), the term is this page's) | [Sinclair User Annual, 1984](https://oldwww.nvg.ntnu.no/sinclair/industry/programmers/mikesingleton_sua84.htm) |
| Size | Midnight: about 4,000 places. Icemark, the land of the sequel: 6,144. Midwinter's island: 160,000 square miles | [Sinclair User Annual, 1984](https://oldwww.nvg.ntnu.no/sinclair/industry/programmers/mikesingleton_sua84.htm), [Personal Computer Games, February 1985](https://spectrumcomputing.co.uk/zxsr.php?id=6201), [box of Midwinter](https://elisoftware.org/wiki/Midwinter_%28PC,_5_1/4%22_Disk%29_Microprose_-_1989_USA,_Canada_Release) |

## Adopted references

- `6` [Lord of Midnight](https://oldwww.nvg.ntnu.no/sinclair/industry/programmers/mikesingleton_sua84.htm) (second Sinclair User Annual, 1984, on Planet Sinclair; Developer interview): Singleton on functional pictures, memory, the map and the sequel's five races. **Start here.**
- `6` [Mike Singleton and The Lords of Midnight](https://www.filfre.net/2014/01/mike-singleton-and-the-lords-of-midnight/) (Jimmy Maher, The Digital Antiquarian, January 2014; Analysis with quotations from Singleton): how the idea, the map and the story came one after the other, and what Singleton thought of the sequel later.
- `6` [The One, issue 27, Midwinter II: work in progress](https://archive.org/stream/The_One_Issue_027/The_One_Issue_027_djvu.txt) (Gordon Houghton, December 1990, scanned text; Developer interview): the tool for the 42 islands, and why one island had been too big.
- `5` [ACE, issue 28, Midwinter](https://archive.org/stream/ace-magazine-pdfs/AcePdf028_djvu.txt) (January 1990, pages 104 and 105, scanned text; Developer, reported): sea charts, control points and the size of the generated land.
- `4` [Doomdark's Revenge, reviews](https://spectrumcomputing.co.uk/zxsr.php?id=6201) (magazines of 1985, typed out by ZXSR for Spectrum Computing; Observed): how its characters behave in play.
- `4` [The Lords of Midnight, reviews](https://spectrumcomputing.co.uk/zxsr.php?id=6604) (magazines of 1984 and 1985, typed out by ZXSR for Spectrum Computing; Observed): what the views show, and how a day ends.
- `4` [Game 432: The Lords of Midnight](https://crpgaddict.blogspot.com/2021/09/game-432-lords-of-midnight-1984.html) (Chester Bolingbroke, The CRPG Addict, September 2021; Observed): a count of the squares, and what stays the same from game to game.
- `4` [The Lords of Midnight](https://superchartisland.com/the-lords-of-midnight/) (Super Chart Island, June 2025; Observed): the wording of the game's short texts.
- `4` [Midwinter](https://lifeandtimes.games/episodes/files/9.html) (Richard Moss, The Life & Times of Video Games, episode 9, March 2018, partial transcript; Analysis): the mountain of 96 faces from which Midwinter began.
- `3` [MapCreator, read me](https://aminet.net/dev/amos/mapcreator.readme) (Chris Coulson, 1990s; Analysis): a small program after a description by Singleton that this page couldn't find.

## How it works

The table follows one view of The Lords of Midnight from the drawn map to the end of the day. The makers never published such a list, so the order is this page's.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Draw the land by hand.** Singleton made a large map with felt-tip pens, with its place names and main features, and wrote the story to it. Only then did the programming begin | [What is made by hand](../../specific/game-design/README.md#DESIGN-3) | Developer | [Maher, 2014](https://www.filfre.net/2014/01/mike-singleton-and-the-lords-of-midnight/), [Sinclair User Annual, 1984](https://oldwww.nvg.ntnu.no/sinclair/industry/programmers/mikesingleton_sua84.htm) |
| 2 | **Store it as squares.** Each place is one square of a board. Singleton planned 64 × 64 of them | [Data apart from the drawing](../../general/taxonomy.md#TAX-84) | Developer | [Maher, 2014](https://www.filfre.net/2014/01/mike-singleton-and-the-lords-of-midnight/) |
| 3 | **Find where the lord stands and looks.** The program knows the square and the direction, one of eight, and puts the whole scene together in perspective from them | [Doing only what is seen](../../specific/meshes/README.md#MESH-31) | Observed (a preview of the time, after the publisher's description) | [Your Spectrum, June 1984](https://spectrumcomputing.co.uk/zxsr.php?id=6604) |
| 4 | **Take the drawing in the right size.** Each kind of thing, such as forest, tower or mountain, lies ready in several sizes. Singleton gives two reasons. Routines that shrink a drawing are awkward to have, and very small drawings "look bad" when a routine makes them. It is also why the pictures come up so fast | [Detail by distance](../../specific/vegetation/README.md#VEG-5) | Developer | [Sinclair User Annual, 1984](https://oldwww.nvg.ntnu.no/sinclair/industry/programmers/mikesingleton_sua84.htm) |
| 5 | **Draw from back to front.** The farthest things come first, and nearer ones cover them. The whole takes a split second. (The preview in Your Spectrum has it the other way round, from front to back.) | Painter's order: far things first | Observed | [Micro Adventurer, August 1984](https://spectrumcomputing.co.uk/zxsr.php?id=6604), [Your Spectrum, June 1984](https://spectrumcomputing.co.uk/zxsr.php?id=6604) |
| 6 | **Add life and time of day.** Whoever stands in the next square in that direction appears large and in colour, a friend, an enemy or a wolf. Land is blue on white by day. At night black takes the place of white | [Changing a known place](../../specific/platformer-levels/README.md#PLAT-28) | Observed | [Micro Adventurer, August 1984](https://spectrumcomputing.co.uk/zxsr.php?id=6604), [Super Chart Island, 2025](https://superchartisland.com/the-lords-of-midnight/) |
| 7 | **Say it in words.** A short text names the place and the direction. A lord's state is a word from a scale, from "utterly invigorated" to "utterly tired", and courage goes from "utterly bold" to "utterly terrified" | [Text from templates](../../specific/dialogue-and-text/README.md#DIAL-9) | Observed | [C&VG, August 1984](https://spectrumcomputing.co.uk/zxsr.php?id=6604), [The CRPG Addict, 2021](https://crpgaddict.blogspot.com/2021/09/game-432-lords-of-midnight-1984.html) |
| 8 | **End the day.** When all lords have used up their hours, the player presses a key for night. Doomdark's armies move, and battles and sieges are decided | [Behaviour during play](../../specific/behaviour/README.md) | Observed | [Micro Adventurer, August 1984](https://spectrumcomputing.co.uk/zxsr.php?id=6604) |
| 9 | **Report the night.** Fixed sentences take in the names of places and lords, as in "The bloody sword of battle brings death in the domain of Blood and of Marakith". Then dawn comes, and every view is drawn anew | [Filling in templates](../../general/grammars.md) | Observed (that the sentences are templates is this page's reading) | [Super Chart Island, 2025](https://superchartisland.com/the-lords-of-midnight/) |

The demo follows steps 1 to 5 of the table on a small map of its own, 20 by 20 squares. Stand on any square, turn, walk, and watch the land being put together from the farthest things to the nearest. How far one sees, and where things end up on the screen, are guesses there, because the sources don't tell:

<div class="demo" data-demo="a-view-from-every-square" data-step="4" data-steps="1-8" markdown>

[Interactive demo: how a small map turns into thousands of landscapes, steps 1 to 8](../../demos/a-view-from-every-square.html#step=4&steps=1-8)

</div>

The drawing method came first, and the game was made around it. In September 1983 Singleton offered it to Terry Pratt of Beyond. The plan was to "first implement the technique and then, providing it worked, we'd go ahead with the full game" ([Maher, 2014](https://www.filfre.net/2014/01/mike-singleton-and-the-lords-of-midnight/)).

The pictures and texts were also to make a story. A command of the game prints every screen. Beyond promised that a fantasy writer would turn the printed history of the first player to win into a novel. The first history came after two weeks, but no publisher was found ([Maher, 2014](https://www.filfre.net/2014/01/mike-singleton-and-the-lords-of-midnight/)).

What the sources used here don't say: how the program finds the squares in view and their places on the screen, how Doomdark chooses where an army goes, and how a battle is worked out. A player of 2021 found it often unclear why a fight was won or lost ([The CRPG Addict, 2021](https://crpgaddict.blogspot.com/2021/09/game-432-lords-of-midnight-1984.html)).

### How many views are there?

Most reviews gave the number 32,000. It is a rounded one.

| Count | How it comes about | Evidence | Source |
| --- | --- | --- | --- |
| 32,000 views from 4,000 places | Named in the interview of 1984 | Developer | [Sinclair User Annual, 1984](https://oldwww.nvg.ntnu.no/sinclair/industry/programmers/mikesingleton_sua84.htm) |
| 32,768 views from 4,096 places | 64 × 64 squares, eight directions each. Maher writes "over 32,000" | Analysis (the product is this page's) | [Maher, 2014](https://www.filfre.net/2014/01/mike-singleton-and-the-lords-of-midnight/) |
| 31,232 views from 3,904 places | 61 × 64 squares can be entered, says a player who mapped the land. Frozen waste lies around them | Observed (the product also in Super Chart Island) | [The CRPG Addict, 2021](https://crpgaddict.blogspot.com/2021/09/game-432-lords-of-midnight-1984.html), [Super Chart Island, 2025](https://superchartisland.com/the-lords-of-midnight/) |
| 49,152 views from 6,144 places | Doomdark's Revenge. The reviews say 48,000 | Observed (the product is this page's) | [Personal Computer Games, February 1985](https://spectrumcomputing.co.uk/zxsr.php?id=6201) |

If the 48 kilobytes of the Spectrum were shared out among 32,768 stored pictures, each would get one and a half bytes (this page's calculation). So the pictures can't be stored, they have to be worked out. A magazine reported the claim that all are "different in some respect" ([Sinclair User, September 1984](https://spectrumcomputing.co.uk/zxsr.php?id=6604)). No source found has checked it. On the other hand, armies and the time of day change the picture at one and the same place, and the count leaves that out.

How much of the game is generated is easily overstated. Maher writes that Singleton, like the makers of Elite, was forced by the small memory "to generate most of their content procedurally" ([Maher, 2014](https://www.filfre.net/2014/01/mike-singleton-and-the-lords-of-midnight/)). That fits the pictures and the texts. It doesn't fit the land, by Maher's own account.

### Drawn, stored or worked out?

| Part | How it was made | Evidence | Source |
| --- | --- | --- | --- |
| Map of Midnight | By hand, before the program | Developer | [Maher, 2014](https://www.filfre.net/2014/01/mike-singleton-and-the-lords-of-midnight/), [Sinclair User Annual, 1984](https://oldwww.nvg.ntnu.no/sinclair/industry/programmers/mikesingleton_sua84.htm) |
| Names in Midnight | By hand, from a few endings with different syllables in front, "until you come up with something that sounds good" | Developer | [Maher, 2014](https://www.filfre.net/2014/01/mike-singleton-and-the-lords-of-midnight/) |
| Mountains, towers, forests | Drawn beforehand, each in several sizes, about 17 kilobytes in all | Developer | [Sinclair User Annual, 1984](https://oldwww.nvg.ntnu.no/sinclair/industry/programmers/mikesingleton_sua84.htm) |
| Views | Put together by rules during play | Developer | [Sinclair User Annual, 1984](https://oldwww.nvg.ntnu.no/sinclair/industry/programmers/mikesingleton_sua84.htm) |
| Lords, swords and hiding places | In the same places in every game, as far as a player of 2021 could see, who had first expected them to be shuffled | Observed | [The CRPG Addict, 2021](https://crpgaddict.blogspot.com/2021/09/game-432-lords-of-midnight-1984.html) |
| Map and names of Icemark, the land of Doomdark's Revenge | Not known. Singleton only says that there was a way to store such data in less space | Developer | [Sinclair User Annual, 1984](https://oldwww.nvg.ntnu.no/sinclair/industry/programmers/mikesingleton_sua84.htm) |
| Lords of Doomdark's Revenge | Each has traits, a liege and a foe, and acts without the player. By which rules isn't described | Observed; Developer | [Micro Adventurer, January 1985](https://spectrumcomputing.co.uk/zxsr.php?id=6201), [Sinclair User Annual, 1984](https://oldwww.nvg.ntnu.no/sinclair/industry/programmers/mikesingleton_sua84.htm) |
| Midwinter's island | Coarse shape by people, detail by fractals (the division is this page's reading, see below) | Developer (reported) | [ACE, January 1990](https://archive.org/stream/ace-magazine-pdfs/AcePdf028_djvu.txt) |
| The 42 islands of Flames of Freedom | By people, in a tool made for it, with fractals | Developer | [The One, December 1990](https://archive.org/stream/The_One_Issue_027/The_One_Issue_027_djvu.txt) |

### Doomdark's Revenge: lords with plans of their own

In the first game a lord whom one meets joins or doesn't join, and that is all ([Personal Computer News, January 1985](https://spectrumcomputing.co.uk/zxsr.php?id=6201)). The sequel has 128 characters instead of 32, in five peoples who "are independent and may fight each other" ([Sinclair User Annual, 1984](https://oldwww.nvg.ntnu.no/sinclair/industry/programmers/mikesingleton_sua84.htm)). The reviews of 1985 tell what that means in play.

- **Each lord has a make-up.** There are 11 traits, says one review, and they influence what a lord does and what that lord thinks of the player ([Personal Computer Games, February 1985](https://spectrumcomputing.co.uk/zxsr.php?id=6201)). Each has a liege and a foe ([Micro Adventurer, January 1985](https://spectrumcomputing.co.uk/zxsr.php?id=6201)).
- **They go about their own business.** Another review finds every character "trogging around the place bent on his own little scheme" ([Your Computer, January 1985](https://spectrumcomputing.co.uk/zxsr.php?id=6201)). They move at night, like the armies of the enemy ([Crash, February 1985](https://spectrumcomputing.co.uk/zxsr.php?id=6201)). In the remake a player saw them look for their liege or settle scores with a foe ([Scent of a Gamer, 2014](https://scentofagamer.wordpress.com/2014/03/08/cgrddr/)).
- **Friendship has a price.** An alliance with one group makes enemies of that group's enemies. How others see the player changes with every alliance and every fight ([Sinclair Programs, February 1985](https://spectrumcomputing.co.uk/zxsr.php?id=6201)).
- **Allies can be lost again.** The enemy, Shareth, also recruits, and supporters "may change sides, fight among themselves, refuse to cooperate" ([Personal Computer News, January 1985](https://spectrumcomputing.co.uk/zxsr.php?id=6201)).
- **No two games are alike.** The course varies "tremendously each time you play it", and victory is far harder ([Personal Computer Games, February 1985](https://spectrumcomputing.co.uk/zxsr.php?id=6201)).

The landscape got rules as well. The weather follows a cycle of 96 days ([Personal Computer Games, February 1985](https://spectrumcomputing.co.uk/zxsr.php?id=6201)). Mist drifts over the land, can hide a fortress that is one step away ([Sinclair Programs, February 1985](https://spectrumcomputing.co.uk/zxsr.php?id=6201)), and drains courage ([Micro Adventurer, January 1985](https://spectrumcomputing.co.uk/zxsr.php?id=6201)).

Most players today prefer the first game, writes Maher, though a substantial minority doesn't. Singleton came to agree with the majority. The lords' alliances and quests "made things too unpredictable for the sort of strategic planning a player could do in *Lords*". What might have helped, Singleton thought, was a report to the player "in the form of news or intelligence information", on what went on "in the (largely unseen) background" ([Maher, 2014](https://www.filfre.net/2014/01/mike-singleton-and-the-lords-of-midnight/)). A review of the time had asked for the same in small: an overall report on the battles ([Micro Adventurer, January 1985](https://spectrumcomputing.co.uk/zxsr.php?id=6201)).

How much news would it take? In the demo, animals around a misty lake make and drop friends, and a rare seedling goes from garden to garden. A plan needs two facts: who has the seedling, and who is that one's best friend. Without news 38 of 100 plans are right.

<div class="demo" data-demo="news-from-the-other-shore" data-step="3" data-steps="1-6" markdown>

[Interactive demo: News from the other shore, steps 1 to 6](../../demos/news-from-the-other-shore.html#step=3&steps=1-6)

</div>

### Midwinter: an island from sea charts and fractals

Midwinter began with a trial. In 1988 the team had a mountain of 96 flat faces on the screen of an Atari ST, and could move around it smoothly ([Moss, 2018](https://lifeandtimes.games/episodes/files/9.html)). Drawings in fixed sizes can't do this, because a skier needs ground under the feet at every point (this page's reasoning).

The best account of the ground is a preview in the magazine ACE, with a list of figures ([ACE, January 1990](https://archive.org/stream/ace-magazine-pdfs/AcePdf028_djvu.txt)):

| Part | What ACE reports | Source |
| --- | --- | --- |
| Coarse shape | The topography "was fixed after the game design team checked out Admiralty charts for the Azores area". In the story the island came out of the water when the sea fell | [ACE, January 1990](https://archive.org/stream/ace-magazine-pdfs/AcePdf028_djvu.txt) |
| Data | "10000 control points", "fractal generated, equivalent to 40Mbytes of data" | [ACE, January 1990](https://archive.org/stream/ace-magazine-pdfs/AcePdf028_djvu.txt) |
| Result | 20 million triangles, 3,000 different place names, 400 miles of land | [ACE, January 1990](https://archive.org/stream/ace-magazine-pdfs/AcePdf028_djvu.txt) |
| On the screen | Up to 400 triangles in a picture, and a view of up to two miles | [ACE, January 1990](https://archive.org/stream/ace-magazine-pdfs/AcePdf028_djvu.txt) |

This page reads it like this: people fixed 10,000 points, and a fractal rule filled in what lies between them. ACE doesn't say it so plainly. The words could also mean that the points themselves came from the rule. By this page's calculation, there is one point for every 16 square miles, or one every four miles if they are spread evenly, and 2,000 triangles for each point. A skier who sees two miles far would then see hardly anything but the work of the rule.

There are two more traces. A small program from the 1990s for the Amiga shows "the map creation/zoom technique described by Mike Singleton for use in his game Midwinter". Its maps come "entirely from a seed value" and end up as 128 × 128 coloured points that look like a picture from a satellite ([MapCreator, read me](https://aminet.net/dev/amos/mapcreator.readme)). So Singleton did explain the method somewhere. The explanation wasn't found. And a blog on old games lists Pete Barnett as the one who designed the "map fractals", without saying where it has this from ([Lilura1, 2022](https://lilura1.blogspot.com/2022/02/Midwinter-IBM-PC-Maelstrom-Games-Mike-Singleton.html)). The word "zoom" fits the game's map, which could be enlarged up to 32 times ([The One, December 1990](https://archive.org/stream/The_One_Issue_027/The_One_Issue_027_djvu.txt)).

Is the island the same in every game? No source used here says that it changes, and a player of 2018 wishes for a generated one in a remake ([The Late Night Session, 2018](https://thelatenightsession.com/2018/05/12/greatest-games-midwinter/)). What varies is the start. Chance decides where the player and the enemy stand. Whoever starts in a very remote area has "little chance of winning" ([Compute!, April 1992](https://www.atarimagazines.com/compute/issue139/116_Midwinter.php)).

### Flames of Freedom: 42 islands instead of one

For the sequel the team changed the plan, not only the size. "One of the problems in Midwinter is that the island itself is too big", said the producer, Hugh Batterbury, and a few hours of play could be "more of a hassle than an intrigue". Many islands promised more variety and more land in all ([The One, December 1990](https://archive.org/stream/The_One_Issue_027/The_One_Issue_027_djvu.txt)). They are graded: a small one is meant for half an hour, a large one for a whole night ([The One, December 1990](https://archive.org/stream/The_One_Issue_027/The_One_Issue_027_djvu.txt)).

The One described how they were made, a few months before the game came out ([The One, December 1990](https://archive.org/stream/The_One_Issue_027/The_One_Issue_027_djvu.txt)):

- **A tool for the map.** Maelstrom wrote its own landscape creator. It was "written in a couple of days, used for a couple of days", and then put away ([The One, December 1990](https://archive.org/stream/The_One_Issue_027/The_One_Issue_027_djvu.txt)).
- **A real place as a start.** Agora, the player's island, is based on the Cape Verde islands ([The One, December 1990](https://archive.org/stream/The_One_Issue_027/The_One_Issue_027_djvu.txt)).
- **The same fractals, made smaller and faster.** They had to cover more land, 250,000 instead of 160,000 square miles, in less memory ([The One, December 1990](https://archive.org/stream/The_One_Issue_027/The_One_Issue_027_djvu.txt)).

What the sources don't say about both games: what the fractal rule is, whether the finished ground lay on the disk or was worked out during play, how the villages and mines got their places, and who thought of 3,000 names.

## Family

What came before and after, as far as sources say, as data from [lineage.csv](../lineage.csv), shown with the other families on [Families of games](../families.md):

<!-- lineage:the-lords-of-midnight -->

| Game | Year | Descends from | What it changed in generation | Evidence | Source |
| --- | --- | --- | --- | --- | --- |
| Doomdark's Revenge | 1984 | The Lords of Midnight (sequel) | The same kind of views of 6,144 places, now with mist, and 128 characters who travel, ally and betray on their own | Developer | [Sinclair User Annual, 1984](https://oldwww.nvg.ntnu.no/sinclair/industry/programmers/mikesingleton_sua84.htm), [Personal Computer Games, February 1985](https://spectrumcomputing.co.uk/zxsr.php?id=6201) |
| The Lords of Midnight | 1984 | — | The first of this family: a map drawn by hand, and about 32,000 views of it put together by rules from drawings in several sizes | Developer | [Sinclair User Annual, 1984](https://oldwww.nvg.ntnu.no/sinclair/industry/programmers/mikesingleton_sua84.htm) |
| Midwinter | 1989 | The Lords of Midnight (influence) | Computed ground in place of drawings: an island after sea charts of the Azores, with control points and fractal detail | Developer (reported) | [ACE, January 1990](https://archive.org/stream/ace-magazine-pdfs/AcePdf028_djvu.txt), [SF Encyclopedia](https://sf-encyclopedia.com/entry/midwinter) |
| Flames of Freedom (Midwinter II) | 1991 | Midwinter (sequel) | 42 islands from a landscape tool written for the purpose, with smaller and faster fractals | Developer | [The One, December 1990](https://archive.org/stream/The_One_Issue_027/The_One_Issue_027_djvu.txt) |

<!-- /lineage:the-lords-of-midnight -->

## Versions

| Version | What applies to it | Source |
| --- | --- | --- |
| The Lords of Midnight (ZX Spectrum, 1984) | The steps above | [Sinclair User Annual, 1984](https://oldwww.nvg.ntnu.no/sinclair/industry/programmers/mikesingleton_sua84.htm) |
| Its versions for the Commodore 64 and the Amstrad CPC | Conversions. The one for the Commodore 64 is otherwise faithful but much slower, writes Maher in a comment | [Maher, 2014](https://www.filfre.net/2014/01/mike-singleton-and-the-lords-of-midnight/) |
| Doomdark's Revenge (ZX Spectrum, 1984) | The same kind of views with 6,144 places, and with mist and tunnels | [Personal Computer Games, February 1985](https://spectrumcomputing.co.uk/zxsr.php?id=6201), [Sinclair Programs, February 1985](https://spectrumcomputing.co.uk/zxsr.php?id=6201) |
| Midwinter (Atari ST, 1989; Amiga and PC, 1990) | Computed ground in place of drawings. The year is the one that most sources give. ACE was still waiting for the finished game in January 1990 | [SF Encyclopedia](https://sf-encyclopedia.com/entry/midwinter), [ACE, January 1990](https://archive.org/stream/ace-magazine-pdfs/AcePdf028_djvu.txt) |
| Flames of Freedom (1991) | 42 islands. The details here come from an article of December 1990, before the game was finished | [SF Encyclopedia](https://sf-encyclopedia.com/entry/midwinter), [The One, December 1990](https://archive.org/stream/The_One_Issue_027/The_One_Issue_027_djvu.txt) |
| Lords of Midnight: The Citadel (1995) | A third part under another concept, which few people praise. How it makes its land wasn't looked at | [Maher, 2014](https://www.filfre.net/2014/01/mike-singleton-and-the-lords-of-midnight/) |
| The remakes by Chris Wild (from 2012) | The first two games for phones and computers, with a map inside the game that the first ones left out | [Data Driven Gamer, 2022](https://datadrivengamer.blogspot.com/2022/02/the-lords-of-midnight-won.html) |

## Lessons

| Lesson | Related rule | Source |
| --- | --- | --- |
| Choose which part a rule should make. Singleton drew the land, about 4,000 squares, by hand, and left only the 32,000 pictures of it to the program | [`DESIGN-3`](../../specific/game-design/README.md#DESIGN-3), [`TAX-84`](../../general/taxonomy.md#TAX-84) | [Sinclair User Annual, 1984](https://oldwww.nvg.ntnu.no/sinclair/industry/programmers/mikesingleton_sua84.htm), [Maher, 2014](https://www.filfre.net/2014/01/mike-singleton-and-the-lords-of-midnight/) |
| If shrinking a small drawing spoils it or takes too long, store the drawing in a few sizes and pick one by distance | [Textures](../../specific/textures/README.md): no rule yet | [Sinclair User Annual, 1984](https://oldwww.nvg.ntnu.no/sinclair/industry/programmers/mikesingleton_sua84.htm) |
| Let everything in a generated picture stand for something in the game, so that players can act on what they see | [Game design](../../specific/game-design/README.md): no rule yet | [Sinclair User Annual, 1984](https://oldwww.nvg.ntnu.no/sinclair/industry/programmers/mikesingleton_sua84.htm), [Moss, 2018](https://lifeandtimes.games/episodes/files/9.html) |
| If characters act where the player can't see them, bring the player news of it. Without it, planning in such a world gets much harder | [`BHV-53`](../../specific/behaviour/README.md#BHV-53). [`BHV-33`](../../specific/behaviour/README.md#BHV-33) | [Maher, 2014](https://www.filfre.net/2014/01/mike-singleton-and-the-lords-of-midnight/), [Micro Adventurer, January 1985](https://spectrumcomputing.co.uk/zxsr.php?id=6201) |
| Decide whether players come to plan or to be surprised, before you let the world act by itself. In the first game knowledge of the map grows from try to try. In the second no two games are alike | [`TAX-77`](../../general/taxonomy.md#TAX-77), [`BHV-1`](../../specific/behaviour/README.md#BHV-1) | [The CRPG Addict, 2021](https://crpgaddict.blogspot.com/2021/09/game-432-lords-of-midnight-1984.html), [Personal Computer Games, February 1985](https://spectrumcomputing.co.uk/zxsr.php?id=6201), [Maher, 2014](https://www.filfre.net/2014/01/mike-singleton-and-the-lords-of-midnight/) |
| Fix the coarse shape of the land yourself, from a real place if you like, and let a rule fill in the detail | [`TERR-36`](../../specific/terrain/README.md#TERR-36), [`TERR-22`](../../specific/terrain/README.md#TERR-22), [`NOISE-14`](../../general/noise.md#NOISE-14) | [ACE, January 1990](https://archive.org/stream/ace-magazine-pdfs/AcePdf028_djvu.txt), [The One, December 1990](https://archive.org/stream/The_One_Issue_027/The_One_Issue_027_djvu.txt) |
| A tool may serve for one job only. Maelstrom needed about two days to write its map tool, and used it for about two days | [`TAX-82`](../../general/taxonomy.md#TAX-82) | [The One, December 1990](https://archive.org/stream/The_One_Issue_027/The_One_Issue_027_djvu.txt) |
| Don't take the size of the world for its worth. Several places of different size let players choose how long they want to play | [`TAX-83`](../../general/taxonomy.md#TAX-83) | [The One, December 1990](https://archive.org/stream/The_One_Issue_027/The_One_Issue_027_djvu.txt) |
| If chance picks the start, take the hopeless places out of the draw | [`TAX-1`](../../general/taxonomy.md#TAX-1) | [Compute!, April 1992](https://www.atarimagazines.com/compute/issue139/116_Midwinter.php) |
