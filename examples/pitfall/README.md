# Pitfall! and River Raid: worlds from a scrambled counter

Pitfall! and River Raid are two games that Activision published in 1982 for the Atari 2600, an early games console ([Activision, 2019](https://blog.activision.com/activision/2019-04/RetroVision-Feature-Part-1-Happy-37th-Birthday-Pitfall-Harry), [Shaw, 2011](https://www.vintagecomputing.com/index.php/archives/800)). In Pitfall!, by David Crane, a man called Harry runs through a jungle that is seen from the side. He jumps over logs and holes and swings on vines, and he has 20 minutes to find 32 treasures. In River Raid, by Carol Shaw, a jet flies up a river that is seen from above. It must not touch the banks, it shoots ships and bridges, and it fills its tank by flying over fuel depots.

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

Neither world is stored in its game. A cartridge held 4 kilobytes for everything, program and pictures included ([Crane, GDC 2011](https://www.youtube.com/watch?v=MBT1OK6VAIU), [Shaw, 2011](https://www.vintagecomputing.com/index.php/archives/800)). So both games work out their world during play from numbers that look random and come in the same order every time. They are worth studying for three reasons.

- **One number from 1 to 255 is the whole plan of a screen.** Pitfall! gets from each number to the next, and also back again. So Harry can walk both ways, and the game needs no list of screens ([Crane, GDC 2011](https://www.youtube.com/watch?v=MBT1OK6VAIU), [Evoniuk](https://evoniuk.github.io/posts/pitfall.html)).
- **The maker couldn't edit a screen, so he chose where to begin.** Crane looked at all 255 screens and put the start where the first ones teach the game ([Crane, GDC 2011](https://www.youtube.com/watch?v=MBT1OK6VAIU)).
- **River Raid takes the idea to a path that gets harder.** A number picks how wide the next piece of river is, and a separate limit says how narrow it may get ([Shaw, 2011](https://www.vintagecomputing.com/index.php/archives/800)).

[Elite](../elite/README.md) did something similar for a galaxy in 1984, and [Canabalt](../canabalt/README.md) builds its endless city only when it is needed. The comparison is ours.

A note on evidence. Crane has told the story several times, most fully in a talk of 2011. Shaw explains the river in an interview of the same year. Both speak from memory, 29 years after the games. Neither program was ever published. A printed listing of River Raid lies in a box at a museum of play ([The Strong, 2022](https://www.museumofplay.org/app/uploads/2022/01/Finding-Aid-to-the-Carol-Shaw-papers_013122.pdf)). What each part of Pitfall!'s number does comes from people who studied the game from outside (Analysis). This page read their articles, not the program. Where it says "our count", a small script of ours walked through all the numbers by the rule that Evoniuk's article states, and counted.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Activision, for the Atari 2600, 1982. Pitfall! by David Crane, River Raid by Carol Shaw. For Pitfall! Activision names 20 April, Game Informer September | [Activision, 2019](https://blog.activision.com/activision/2019-04/RetroVision-Feature-Part-1-Happy-37th-Birthday-Pitfall-Harry), [Game Informer, 2013](https://gameinformer.com/b/features/archive/2013/08/02/the-pitfalls-of-atari-development-a-retrospective-on-the-industry-s-first-platformer), [The Strong, 2022](https://www.museumofplay.org/app/uploads/2022/01/Finding-Aid-to-the-Carol-Shaw-papers_013122.pdf) |
| Generates | Pitfall!: the pits, objects, treasures and trees of 255 screens. River Raid: the banks and islands of a river, and what floats on it ([side-view and scrolling levels](../../specific/platformer-levels/README.md), game scenarios in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers)) (Developer) | [Crane, GDC 2011](https://www.youtube.com/watch?v=MBT1OK6VAIU), [Shaw, 2011](https://www.vintagecomputing.com/index.php/archives/800) |
| When | During play. Pitfall!: one screen at a time, when Harry leaves the one before. River Raid: piece by piece, as the river is needed (Developer, Analysis) | [Crane, GDC 2011](https://www.youtube.com/watch?v=MBT1OK6VAIU), [Lord Tom, 2013](https://www.vgmaps.com/forums/index.php?topic=1904.0) |
| Seed | One fixed number, the same for every player. In Pitfall! it is 196 (Analysis). For River Raid no source used here gives it | [Evoniuk](https://evoniuk.github.io/posts/pitfall.html), [Daly, 2026](https://devnonsense.com/posts/pitfall-lfsr-math/), [Shaw, 2011](https://www.vintagecomputing.com/index.php/archives/800) |
| Size | Pitfall!: 255 screens in a circle (Developer). River Raid: no end, but the game stops at a million points, after at most 2,000 bridges (Analysis) | [Crane, GDC 2011](https://www.youtube.com/watch?v=MBT1OK6VAIU), [Lord Tom, 2013](https://www.vgmaps.com/forums/index.php?topic=1904.0) |
| Approach | Constructive ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes)): numbers are read as plans, and no source mentions a test by program. Crane chose the start by hand (Developer) | [Crane, GDC 2011](https://www.youtube.com/watch?v=MBT1OK6VAIU), [Shaw, 2011](https://www.vintagecomputing.com/index.php/archives/800) |
| Room it takes | All screens of Pitfall! took "about 14 bytes", said Crane in 2009, and the counter "16 17 bytes", in 2011 (Developer) | [Crane, Replay interview](https://www.gamedeveloper.com/design/the-replay-interviews-david-crane), [Crane, GDC 2011](https://www.youtube.com/watch?v=MBT1OK6VAIU) |

## Adopted references

- `7` [Pitfall Classic Postmortem With David Crane Panel at GDC 2011](https://www.youtube.com/watch?v=MBT1OK6VAIU) (David Crane, GameSpot's recording, one hour; Developer): the counter that runs both ways, the bits, the choice of the start and the tunnel. **Start here.** The conference's own copy is on the [GDC Vault](https://www.gdcvault.com/play/1014632/Classic-Game-Postmortem).
- `6` [VC&G Interview: Carol Shaw, Atari's First Female Video Game Developer](https://www.vintagecomputing.com/index.php/archives/800) (Benj Edwards, October 2011; Developer: interview): the pieces of the river, the fixed start number and the limits for each level. **Start here** for River Raid.
- `6` [How Pitfall Builds its World](https://evoniuk.github.io/posts/pitfall.html) (Jack Evoniuk, undated; Analysis): what each bit does and both rules of the counter. Evoniuk took the rules from a program recovered from the cartridge, and the meaning of the bits from comparing the numbers with a map of the screens.
- `6` [lfsr math in pitfall!](https://devnonsense.com/posts/pitfall-lfsr-math/) (Will Daly, August 2026; Analysis): a proof that every counter of this kind that runs through all its numbers can also run backwards, written after a talk by Crane.
- `6` [PRGE 2015: David Crane](https://www.youtube.com/watch?v=nbinkHyWde8) (Portland Retro Gaming Expo, October 2015; Developer): how Grand Prix, an earlier game of Crane's, used the same kind of counter for traffic.
- `6` [Secrets of Linear Feedback Shift Registers](https://case.edu/artsci/math/singer/publish/LFSR.pdf) (David A. Singer, Case Western Reserve University; paper): the mathematics, for readers who know some algebra.
- `5` [The Replay Interviews: David Crane](https://www.gamedeveloper.com/design/the-replay-interviews-david-crane) (Tristan Donovan, interview of July 2009, published 2011; Developer): one exact sentence on the screens.
- `5` [Using Bit-Wise Operations To Create A Repeatable Sequence Of Procedurally Generated Levels](https://www.gamedeveloper.com/programming/using-bit-wise-operations-to-create-a-repeatable-sequence-of-procedurally-generated-levels) (Steve Fulton, September 2012; Developer of Neon Bricks 4K): what Crane told Fulton in 2001, and what Fulton made of it.
- `5` [Go-Explore: a New Approach for Hard-Exploration Problems](https://arxiv.org/abs/1901.10995) (Adrien Ecoffet and others, 2019; Observed): a learning program that visited all 255 rooms, and an appendix on rooms that look the same.
- `4` [Beyond the Atari: A Pitfall! Simulator for the ZX81](https://www.reids4fun.com/555/beyond-the-atari-a-pitfall-simulator-for-the-zx81) (Steven Reid, October 2023; Analysis): the jungle rebuilt on a small home computer, and faults found in earlier descriptions.
- `4` [Atari 2600 River Raid](https://www.vgmaps.com/forums/index.php?topic=1904.0) (Lord Tom, VGMaps forum, February 2013; Analysis): the maker of a map of the first 600 sections on how the river comes in blocks.

## How it works

### The counter

An ordinary counter goes 1, 2, 3. This one has the same numbers, but in an order that looks mixed. Crane calls it a polynomial counter ([Crane, GDC 2011](https://www.youtube.com/watch?v=MBT1OK6VAIU)). Another name is linear feedback shift register ([Evoniuk](https://evoniuk.github.io/posts/pitfall.html)). It is a row of places that each hold a 0 or a 1. At each step all of them move one place to the left. The first one falls out. The free place at the end gets a new 0 or 1, worked out from some of the old ones.

Here is a tiny one with three places, made up for this page. Its new place is 1 if exactly one of the two left places was 1. From 001 it goes to 010, 101, 011, 111, 110, 100, and then to 001 again. Read as ordinary numbers that is 1, 2, 5, 3, 7, 6, 4. All seven come once.

Three facts hold for every counter of this kind.

- **With n places there are at most 2ⁿ − 1 numbers.** From all zeros only zeros follow, so zero has to be left out. Eight places give 255 ([Singer](https://case.edu/artsci/math/singer/publish/LFSR.pdf), [Stroud, Auburn University, 2004](https://eng.auburn.edu/~nelson/courses/elec4200/ClassMaterial/lfsrs.pdf)).
- **Not every rule runs through all of them.** Of the 256 rules for eight places that Daly tried by program, 16 do ([Daly, 2026](https://devnonsense.com/posts/pitfall-lfsr-math/)).
- **Each one that does can also run backwards.** The new place still holds a trace of the one that fell out, so that one can be worked out again ([Daly, 2026](https://devnonsense.com/posts/pitfall-lfsr-math/)).

The demo builds such a counter with five lamps. A hedgehog walks along a canal of 31 locks, in both directions. The canal and its rule are the demo's own, not the game's.

<div class="demo" data-demo="a-canal-walked-both-ways" data-step="2" data-steps="1-5" markdown>

[Interactive demo: A canal that can be walked both ways, steps 1 to 5](../../demos/a-canal-walked-both-ways.html#step=2&steps=1-5)

</div>

### Pitfall!: from one number to a jungle

The steps describe the cartridge of 1982. No article says which of its versions was studied.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **The first screen is a fixed number: 196**, or 11000100 as a row of eight places (eight bits, one byte) | [Seeds](../../general/randomness.md#seeding) | Analysis; that he picked the start, Developer | [Evoniuk](https://evoniuk.github.io/posts/pitfall.html), [Daly, 2026](https://devnonsense.com/posts/pitfall-lfsr-math/), [Crane, GDC 2011](https://www.youtube.com/watch?v=MBT1OK6VAIU) |
| 2 | **The number is read as a plan.** Three bits say what lies on the path. Three say what is in the middle: holes, water or tar, with or without a vine. [The next table](#how-one-number-becomes-a-screen) has the details | [Bits of their own for each choice](../../general/randomness.md#SEED-36) | Developer, Analysis | [Crane, GDC 2011](https://www.youtube.com/watch?v=MBT1OK6VAIU), [Evoniuk](https://evoniuk.github.io/posts/pitfall.html) |
| 3 | **The trees show that Harry has moved.** The last two bits pick one of four patterns of trees. They change nothing in the play. Crane wanted them so that "it told your mind that gee I must be on a different screen" | Decoration from spare bits | Developer, Analysis | [Crane, GDC 2011](https://www.youtube.com/watch?v=MBT1OK6VAIU), [Evoniuk](https://evoniuk.github.io/posts/pitfall.html) |
| 4 | **Harry runs off on the right: the counter goes one step forward.** The new bit on the right is 1 if an odd number of four of the old bits were 1: the first, third, fourth and fifth from the left | [A generator with a state](../../general/randomness.md#techniques) | Developer (that it steps), Analysis (the rule) | [Crane, GDC 2011](https://www.youtube.com/watch?v=MBT1OK6VAIU), [Evoniuk](https://evoniuk.github.io/posts/pitfall.html) |
| 5 | **Harry runs off on the left: one step back.** The bits move to the right, and the lost one comes back from four others. Crane calls the counter "reversible" and adds: "It was hard to do." Only the number of the present screen has to be kept | A step that can be undone | Developer, Analysis | [Crane, GDC 2011](https://www.youtube.com/watch?v=MBT1OK6VAIU), [Evoniuk](https://evoniuk.github.io/posts/pitfall.html), [Daly, 2026](https://devnonsense.com/posts/pitfall-lfsr-math/) |
| 6 | **In the tunnel, one screen counts for three.** The game just steps the counter three times, so the way below is a shortcut. To keep people from running the whole game there, Crane made the scorpions hard to jump over and "threw some brick walls in" | A shortcut through the row | Developer | [Crane, GDC 2011](https://www.youtube.com/watch?v=MBT1OK6VAIU) |
| 7 | **After 255 screens the start comes round again.** Crane calls it a "circular world" | The full cycle | Developer | [Crane, GDC 2011](https://www.youtube.com/watch?v=MBT1OK6VAIU) |
| 8 | **It's the same jungle for everybody, however they play.** Only the way that Harry has gone moves the counter. Players drew maps of it. Hundreds or thousands sent theirs in, says Crane, and Activision put out one, too | [One seed for all](../../general/randomness.md#SEED-13) | Developer | [Crane, GDC 2011](https://www.youtube.com/watch?v=MBT1OK6VAIU) |

A stored list of 255 bytes would have done the same job. It would have taken about 6% of the cartridge (our sum), in a program where the makers fought for single bytes ([Crane, GDC 2011](https://www.youtube.com/watch?v=MBT1OK6VAIU), [Daly, 2026](https://devnonsense.com/posts/pitfall-lfsr-math/)).

### How one number becomes a screen

The table follows Evoniuk, who found the meaning of the bits by comparing numbers and screens. The bits are counted from the right. One warning: Reid rebuilt the jungle from this article, found its rules "not 100% accurate", and put them right with the help of films of the game. Reid doesn't list the faults ([Reid, 2023](https://www.reids4fun.com/555/beyond-the-atari-a-pitfall-simulator-for-the-zx81)).

| Bits | What they choose | Evidence | Source |
| --- | --- | --- | --- |
| First to third | What lies on the path: one, two or three rolling logs, one or three logs that lie still, a fire or a snake. On a treasure screen they choose the treasure: money bag, silver bar, gold bar or ring. On a crocodile screen nothing lies there, and they only decide whether there is a vine | Analysis; three bits for the path, Developer | [Evoniuk](https://evoniuk.github.io/posts/pitfall.html), [Crane, GDC 2011](https://www.youtube.com/watch?v=MBT1OK6VAIU) |
| Fourth to sixth | The middle, one of eight kinds: one hole, three holes, crocodiles, three that open and close (a tar pit with a vine, a tar pit with a treasure, quicksand), and two that Evoniuk lists as "zero holes in the ground" | Analysis; three bits for the middle, Developer | [Evoniuk](https://evoniuk.github.io/posts/pitfall.html), [Crane, GDC 2011](https://www.youtube.com/watch?v=MBT1OK6VAIU) |
| The two "zero holes" kinds | Probably the tar pit and the pool that stay open and have a vine. A description from play has both, and the learning program met "a blue pool, a swinging vine, three rolling logs, and a scorpion". That they belong to these two numbers is our reading | Observed; the link is this page's reading | [AtariProtos](https://www.atariprotos.com/2600/software/pitfall/pitfall.htm), [Go-Explore, appendix A.12](https://arxiv.org/abs/1901.10995) |
| Seventh and eighth | The pattern of the trees. The eighth also says on which side of the tunnel a brick wall stands, if there is one | Analysis | [Evoniuk](https://evoniuk.github.io/posts/pitfall.html) |

### How the start was chosen

"Here I am the game designer and this 8-bit thing is defining the world", says Crane. A single pit can't be moved (our reading). So he "had to look at all 255 screens" for the place "where's the good gameplay", and set the counter to begin there. The plan was "to teach people the skills they need to learn for later screens on easier screens": run, jump, jump while running, jump from a standing start. Somebody who began on the back of the middle alligator "wouldn't have enjoyed the game" ([Crane, GDC 2011](https://www.youtube.com/watch?v=MBT1OK6VAIU)).

This is what the rule gives around the start. The numbers and screens are our count by Evoniuk's tables, with the reading of the pits above.

| Screen | Number | What is there | Source |
| --- | --- | --- | --- |
| Start | 196 | One hole, one log that lies still | [Evoniuk](https://evoniuk.github.io/posts/pitfall.html) |
| 1 to the right | 137 | Three holes, two rolling logs | [Evoniuk](https://evoniuk.github.io/posts/pitfall.html) |
| 2 to the right | 18 | A pit that stays open, with a vine, and two rolling logs | [Evoniuk](https://evoniuk.github.io/posts/pitfall.html) |
| 3 to the right | 37 | Crocodiles, no vine | [Evoniuk](https://evoniuk.github.io/posts/pitfall.html) |
| 4 to the right | 75 | Three holes, three rolling logs | [Evoniuk](https://evoniuk.github.io/posts/pitfall.html) |
| 5 to the right | 151 | A pit that stays open, with a vine, and a snake | [Evoniuk](https://evoniuk.github.io/posts/pitfall.html) |
| 6 to the right | 46 | A tar pit that opens and closes, and the first treasure, a gold bar | [Evoniuk](https://evoniuk.github.io/posts/pitfall.html) |
| 1 to the left | 226 | Crocodiles with a vine | [Evoniuk](https://evoniuk.github.io/posts/pitfall.html) |
| 2 to the left | 113 | A tar pit that opens and closes, with a vine, and two rolling logs | [Evoniuk](https://evoniuk.github.io/posts/pitfall.html) |
| 3 to the left | 56 | Quicksand that opens and closes, one rolling log | [Evoniuk](https://evoniuk.github.io/posts/pitfall.html) |

So the start has two sides. To the right come logs and holes first, which fits Crane's plan. The lesson is short, though: crocodiles already wait on the fourth screen. To the left they come at once. That is our reading of the table.

### What a full round promises

Every number from 1 to 255 comes exactly once. So the counter works like a shuffled pack of cards, but no list has to be kept. How often each thing comes is fixed before anybody chooses a start.

| What | How often in 255 screens | Evidence | Source |
| --- | --- | --- | --- |
| Each kind of middle | 32 times, and the single hole 31 times. Three of the eight bits are set, and the other five can be anything, which makes 32 numbers. The missing zero would have been a single hole | Our count from the published rule | [Evoniuk](https://evoniuk.github.io/posts/pitfall.html) |
| Treasures | 32, eight of each kind. Activision gives the same number for all of them together | Our count, Official data | [Evoniuk](https://evoniuk.github.io/posts/pitfall.html), [Activision, 2019](https://blog.activision.com/activision/2019-04/RetroVision-Feature-Part-1-Happy-37th-Birthday-Pitfall-Harry) |
| From one treasure to the next | 2 to 23 screens. That is more even than chance: in shuffled rows of 255 the longest way is 31 on average | Our count | [Evoniuk](https://evoniuk.github.io/posts/pitfall.html) |
| Crocodiles | 32 screens, half of them with a vine | Our count | [Evoniuk](https://evoniuk.github.io/posts/pitfall.html) |
| Screens that hold the same things | Each pair of middle and object comes four times, and one pair three times. Only the trees and the side of the wall differ. "Many rooms located in different parts of the game" hold "the exact same objects and hazards", the makers of the learning program found | Our count, Observed (2019) | [Evoniuk](https://evoniuk.github.io/posts/pitfall.html), [Go-Explore, appendix A.12](https://arxiv.org/abs/1901.10995) |

The row has a hidden order, too. The bits move by one place with each step. After three steps, the three bits that chose the object choose the middle. So the object on a screen tells what pit comes three screens to the right. Three logs that lie still always mean a treasure there: 24 of the 32 treasures are announced like this, and 4 more by a silver bar, though only every second silver bar does that. For the last 4 the sign stays hidden, because on a crocodile screen no object is shown (our count from [Evoniuk](https://evoniuk.github.io/posts/pitfall.html)). The trees give something away as well. One of their two bits also says on which side the wall in the tunnel stands. So two of the four patterns go with a wall on the left, and two with one on the right. No source says that Crane planned any of this or that players used it.

In the demo the thing on the path gives away the gate two locks further on. Reading other lamps for each choice doesn't cure it. The signs only move. What helps is to mix the number once more before it is read, and that keeps the full round and the way back.

<div class="demo" data-demo="a-canal-walked-both-ways" data-step="7" data-steps="6-8" markdown>

[Interactive demo: A canal that can be walked both ways, steps 6 to 8](../../demos/a-canal-walked-both-ways.html#step=7&steps=6-8)

</div>

### What the counter couldn't do

- **Change one screen.** The number decides everything, so Crane could only pick the start and the way the bits are read, and another way of reading changes many screens at once (our reading of [Crane, GDC 2011](https://www.youtube.com/watch?v=MBT1OK6VAIU)).
- **Favour anything.** Each kind of middle comes 32 times, wanted or not (our count from [Evoniuk](https://evoniuk.github.io/posts/pitfall.html)). River Raid has limits beside its numbers for this ([Shaw, 2011](https://www.vintagecomputing.com/index.php/archives/800)).
- **Make 255 different places.** The numbers differ, but the same things come back up to four times ([Go-Explore, appendix A.12](https://arxiv.org/abs/1901.10995)).
- **Go straight to a far screen.** The rule knows only the next one and the one before. Even the tunnel takes its three steps one after another ([Crane, GDC 2011](https://www.youtube.com/watch?v=MBT1OK6VAIU)). Somebody who used only the tunnel would pass 85 of the 255 screens, because three divides 255 (our count).
- **Go on for ever.** With eight bits the round is over after 255 ([Singer](https://case.edu/artsci/math/singer/publish/LFSR.pdf)). That suits a circle. River Raid's row lasts much longer: Shaw says that it takes a long time to repeat ([Shaw, 2011](https://www.vintagecomputing.com/index.php/archives/800)).

### River Raid: a river from short pieces

Shaw describes the river in a few answers (2011). The rest is what players saw.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **The right half is the mirror image of the left.** The console can repeat half of the background that way. Shaw was doodling on graph paper and saw that a mirrored drawing "looks like a river with islands in the middle of it" | [Mirrored halves](../../specific/textures/README.md#TEX-39) | Developer (2011) | [Shaw, 2011](https://www.vintagecomputing.com/index.php/archives/800) |
| 2 | **The river comes in pieces of 32 lines.** What the cartridge stores are pictures of the "transitions between a river of a certain width going to the next width". A map maker adds that each block has room for one object | Short pieces with matching ends | Developer (2011), Analysis (2013) | [Shaw, 2011](https://www.vintagecomputing.com/index.php/archives/800), [Lord Tom, 2013](https://www.vgmaps.com/forums/index.php?topic=1904.0) |
| 3 | **A number that looks random picks the next width.** "You do a couple of shifts and an add or something", says Shaw, "and that decides what the next part of the river is going to look like" | [A generator with a state](../../general/randomness.md#techniques) | Developer (2011) | [Shaw, 2011](https://www.vintagecomputing.com/index.php/archives/800) |
| 4 | **The start number never changes**, so the river is the same in every game. "But you could go a long time playing before you would repeat something" | [One seed for all](../../general/randomness.md#SEED-13) | Developer (2011) | [Shaw, 2011](https://www.vintagecomputing.com/index.php/archives/800) |
| 5 | **The level sets limits.** It allows the river to become narrower, and it makes fuel rarer among the things to shoot at. The numbers stay as they are: "I didn't change the random number, but I guess there were just restrictions on how narrow I would allow it to get." Shaw doesn't remember the details | [Difficulty as one setting](../../specific/platformer-levels/README.md#PLAT-12) | Developer (2011) | [Shaw, 2011](https://www.vintagecomputing.com/index.php/archives/800) |
| 6 | **A bridge closes each section.** Who loses a plane starts again at the last bridge destroyed. Between them the river at times splits around large islands | Sections with a restart point | Observed (1983, undated) | [Creative Computing Video & Arcade Games, 1983](https://www.atarimagazines.com/cva/v1n2/riverraid.php), [AtariProtos](https://www.atariprotos.com/2600/software/riverraid/riverraid.htm) |
| 7 | **No source knows of an end.** One player let a changed version without collisions run for several hours, a report of 2001 says. The map maker thinks 600 sections enough, because the game ends at a million points, and each bridge brings 500 | [An endless level](../../specific/platformer-levels/README.md#PLAT-18) | Observed (2001), Analysis (2013) | [Usenet, 2001](https://groups.google.com/g/rec.games.video.atari/c/O-zFrtHI3ME), [Lord Tom, 2013](https://www.vgmaps.com/forums/index.php?topic=1904.0) |

Is this the same kind of counter as in Pitfall!? It is often said ([Klimek, 2025](https://klimek.link/projects/river-raid/), who doesn't say how it is known). Shaw's "shifts and an add" could as well describe another simple generator. So this page leaves it open. Shaw is sure of one thing: the idea of such numbers came "from somebody else", where it "had been used to generate the placement of objects but not to generate the landscape" ([Shaw, 2011](https://www.vintagecomputing.com/index.php/archives/800)).

### What moves the counter

Such counters were in use before Pitfall!, for chance events and for traffic. The comparison shows why the jungle can be learned for good, and the traffic only up to the first crash.

| Where | When does the counter move? | What comes of it | Evidence | Source |
| --- | --- | --- | --- | --- |
| Chance events | All the time. The game takes the number that happens to be there | A different result at each moment | Developer (2011) | [Crane, GDC 2011](https://www.youtube.com/watch?v=MBT1OK6VAIU) |
| Grand Prix, a race | Along the road, at "probably every bush". The number gives the lane and colour of the next car, or an oil slick | Who drives the same way twice meets the same cars. After a crash "all bets are off" | Developer (2015) | [Crane, PRGE 2015](https://www.youtube.com/watch?v=nbinkHyWde8) |
| Pitfall! | Once for each screen, and back again | The same screen at the same place, whatever happened on the way | Developer (2011) | [Crane, GDC 2011](https://www.youtube.com/watch?v=MBT1OK6VAIU) |

### Where the numbers don't agree

| Question | Answers | Source |
| --- | --- | --- |
| How many screens has Pitfall!? | 255, say Crane in 2009 and 2011, both analyses and the learning program that visited every room. Activision's anniversary post says up to 256, and so does Fulton, from memory of a talk with Crane. Game Informer has 250, and another interview with Crane "over 200". Eight bits without the zero make 255 | [Crane, Replay interview](https://www.gamedeveloper.com/design/the-replay-interviews-david-crane), [Go-Explore, 2019](https://arxiv.org/abs/1901.10995), [Activision, 2019](https://blog.activision.com/activision/2019-04/RetroVision-Feature-Part-1-Happy-37th-Birthday-Pitfall-Harry), [Fulton, 2012](https://www.gamedeveloper.com/programming/using-bit-wise-operations-to-create-a-repeatable-sequence-of-procedurally-generated-levels), [Game Informer, 2013](https://gameinformer.com/b/features/archive/2013/08/02/the-pitfalls-of-atari-development-a-retrospective-on-the-industry-s-first-platformer), [RetroGamesMaster](https://www.retrogamesmaster.co.uk/david-crane-interview/) |
| Which number comes first? | "113 or wherever it is", says Crane from memory. 196, say the analyses. By the published rule, 113 is the screen two to the left of the start (our count) | [Crane, GDC 2011](https://www.youtube.com/watch?v=MBT1OK6VAIU), [Evoniuk](https://evoniuk.github.io/posts/pitfall.html), [Daly, 2026](https://devnonsense.com/posts/pitfall-lfsr-math/) |
| How much room does it take? | About 14 bytes for all the screens, said Crane in 2009. 16 or 17 for the counter alone, in 2011. A listener at that talk remembered 50 for all the data of the levels. No source counts the bytes one by one | [Crane, Replay interview](https://www.gamedeveloper.com/design/the-replay-interviews-david-crane), [Crane, GDC 2011](https://www.youtube.com/watch?v=MBT1OK6VAIU) |
| Is every screen different? | Crane wanted a world "where every screen is unique". The numbers are. But the same things come up to four times, with other trees | [Crane, GDC 2011](https://www.youtube.com/watch?v=MBT1OK6VAIU), [Go-Explore, appendix A.12](https://arxiv.org/abs/1901.10995) |

### What later makers did with the idea

The last four name their model. The first is a later game of Crane's own, and the comparison with Pitfall! is ours.

| Game | What it took over | What it changed | Evidence | Source |
| --- | --- | --- | --- | --- |
| Little Computer People, by Crane, for home computers | One number that decides everything | The number is the serial number on each floppy disk. It sets which person lives in the house on the screen: one of 256 names, how tidy the person is, which clothes. Nobody knew beforehand whom they had bought | Developer (2012) | [Crane and Kitchen, PRGE 2012](https://www.youtube.com/watch?v=9n_08iimYs8) |
| Neon Bricks 4K, by Steve Fulton, for a contest with 4 kilobytes | "Going with David Crane's idea": numbers in a fixed order, bits that say what stands where | The number of the level takes the place of the counter. Random bricks alone looked "predictably lame", so a quarter of the wall is mirrored into the other three. That gave 20 levels | Developer (2012) | [Fulton, 2012](https://www.gamedeveloper.com/programming/using-bit-wise-operations-to-create-a-repeatable-sequence-of-procedurally-generated-levels) |
| Tiny River Raid, by Liquidream, a remake on a screen of 10 × 11 pixels | The same start number each time a level is made | "In theory, the game is endless" | Developer (2017) | [Liquidream, 2017](https://www.lexaloffle.com/bbs/?pid=36300) |
| Pitfall! Simulator, by Steven Reid, for the ZX81 | The counter in both directions | A jungle to walk through without dangers. As a teenager Reid had drawn fixed rooms for such a game, saw that they would fill the memory, and gave up | Developer (2023) | [Reid, 2023](https://www.reids4fun.com/555/beyond-the-atari-a-pitfall-simulator-for-the-zx81) |
| A River Raid for the browser, by Marcin Klimek (prototype) | The wish for a river without end | Tiles chosen row by row gave banks that jump and no lane to fly through, because "each row sees only the row above it". Planning the path first and drawing the banks after it worked | Developer (2025) | [Klimek, 2025](https://klimek.link/projects/river-raid/) |

What the sources don't say: how River Raid gets its next number and where it begins, how many widths there are, how the islands and the things on the water are chosen, and whether Shaw tried several start numbers. For Pitfall! they don't say how often Crane changed the reading of the bits before the start was chosen, how the game remembers which treasures are gone, or how the versions for other machines do all this. Two books may answer some of it. This page couldn't read them: Racing the Beam has a chapter on Pitfall! ([Montfort and Bogost, 2009](https://nickm.com/books/racing_the_beam/)), and John Aycock's Retrogame Archeology was the only technical study of early generators that its author knew of in 2018 ([Aycock and Copplestone, 2018](https://arxiv.org/abs/1811.02035)).

## Versions

| Version | What changed in generation | Source |
| --- | --- | --- |
| Pitfall! prototypes | One has fewer enemies, and Harry falls through the crocodiles. Two have no walls in the tunnels; Activision's words leave open whether these are early or changed later. It dates the first to 1981, while Game Informer has Crane start on the game in early 1982 (Official data, Developer) | [Activision, 2019, part 2](https://blog.activision.com/activision/2019-04/RetroVision-Feature-Part-2-Pitfall-Prototypes), [Game Informer, 2013](https://gameinformer.com/b/features/archive/2013/08/02/the-pitfalls-of-atari-development-a-retrospective-on-the-industry-s-first-platformer) |
| Pitfall! (1982) | The jungle described above. Activision calls its version of 1985 identical, and its version for European television sets different in colour (Official data) | [Activision, 2019, part 2](https://blog.activision.com/activision/2019-04/RetroVision-Feature-Part-2-Pitfall-Prototypes) |
| River Raid (Atari 2600, 1982) | The river described above. The founders of Activision asked for more work on it, and Al Miller found more bytes to save. At some point the wild colours for each level gave way to green banks (Developer) | [Shaw, 2011](https://www.vintagecomputing.com/index.php/archives/800) |
| River Raid (Atari 800 and 5200, 1983) | The plan was a river that keeps branching, with another course on the left than on the right. There was no time for it. The background was moved to and fro a little, so that the halves no longer mirror each other exactly. Tanks and balloons were added (Developer) | [Shaw, 2011](https://www.vintagecomputing.com/index.php/archives/800) |
| River Raid (Intellivision) | Peter Kaminski made it from Shaw's program. What changed in the river isn't said (Developer) | [Shaw, 2011](https://www.vintagecomputing.com/index.php/archives/800) |

## Lessons

What other generators can learn from these two.

| Lesson | Related rules | Source |
| --- | --- | --- |
| If every kind of thing must come a fixed number of times, run through all plans once in a mixed order. A counter does it without a stored list, but then the shares can't be tuned | [`SEED-14`](../../general/randomness.md#SEED-14) | [Crane, GDC 2011](https://www.youtube.com/watch?v=MBT1OK6VAIU), [Evoniuk](https://evoniuk.github.io/posts/pitfall.html) |
| If players may turn back, use a step that can be undone. Then nothing behind them has to be saved, and nothing has to be made again from the start. The other way is to work out each place from its position | [`SEED-52`](../../general/randomness.md#SEED-52), [`SEED-5`](../../general/randomness.md#SEED-5) | [Crane, GDC 2011](https://www.youtube.com/watch?v=MBT1OK6VAIU), [Daly, 2026](https://devnonsense.com/posts/pitfall-lfsr-math/) |
| If you can't edit what comes out, look at all of it and choose where players begin. 255 screens are few enough for that | [`TAX-5`](../../general/taxonomy.md#TAX-5), [`PLAT-8`](../../specific/platformer-levels/README.md#PLAT-8) | [Crane, GDC 2011](https://www.youtube.com/watch?v=MBT1OK6VAIU) |
| Decide what moves your generator on. If it is the place, players can learn the world and draw maps. If it is time, or how somebody plays, one crash changes all that follows | [`SEED-5`](../../general/randomness.md#SEED-5), [`SEED-27`](../../general/randomness.md#SEED-27) | [Crane, PRGE 2015](https://www.youtube.com/watch?v=nbinkHyWde8), [Crane, GDC 2011](https://www.youtube.com/watch?v=MBT1OK6VAIU) |
| Make a course harder with limits from outside, and leave the random numbers alone. The course stays the same for everybody, and the limits can still be tuned | [`PLAT-12`](../../specific/platformer-levels/README.md#PLAT-12) | [Shaw, 2011](https://www.vintagecomputing.com/index.php/archives/800) |
| Another number isn't yet another place. If screens can hold the same things, change something that players see but needn't deal with, as the trees do here. It helps, but it isn't always enough: the learning program did badly on its own, its makers believe, because so many situations in Pitfall! look almost the same | [`TAX-6`](../../general/taxonomy.md#TAX-6) | [Crane, GDC 2011](https://www.youtube.com/watch?v=MBT1OK6VAIU), [Go-Explore, 2019](https://arxiv.org/abs/1901.10995) |
| Look at neighbours in the row, not only at single results. If fixed bits of a moving row choose fixed things, one screen gives away another. And a bit that is used twice ties two things together, as the trees and the wall here (our count) | [`SEED-20`](../../general/randomness.md#SEED-20), [`SEED-36`](../../general/randomness.md#SEED-36), [`TAX-17`](../../general/taxonomy.md#TAX-17) | [Evoniuk](https://evoniuk.github.io/posts/pitfall.html) |
| Let a program walk a small generator round once before you build on it, and count how many numbers come. Of 256 rules for eight bits only 16 are complete. [Entombed](../entombed/README.md), another Atari game of 1982, has a fault in its generator: from no start did the authors of a study get more than 1,200 different numbers, where a sound one would give all 65,536. Players wouldn't notice, they add | [`SEED-31`](../../general/randomness.md#SEED-31), [`SEED-6`](../../general/randomness.md#SEED-6) | [Daly, 2026](https://devnonsense.com/posts/pitfall-lfsr-math/), [Aycock and Copplestone, 2018](https://arxiv.org/abs/1811.02035) |
| Give random bits a form. Mirrored halves turned scattered blocks into a river and into walls worth playing | [`TEX-39`](../../specific/textures/README.md#TEX-39) | [Shaw, 2011](https://www.vintagecomputing.com/index.php/archives/800), [Fulton, 2012](https://www.gamedeveloper.com/programming/using-bit-wise-operations-to-create-a-repeatable-sequence-of-procedurally-generated-levels) |
