# Rescue on Fractalus!: mountains made while the player flies

Rescue on Fractalus! is an action game by Lucasfilm Games for the Atari 800, a home computer, and the Atari 5200, a console. The player flies a small craft over a hostile planet, seen from the cockpit. Pilots who were shot down wait there. The player lands beside them, lets them in and brings them to a mother ship ([Fox, project page](https://www.electriceggplant.com/rescue.html)). The game was finished in May 1984 ([Langston, 2005](https://www.langston.com/LFGames/index.php)). Most players could buy it only in 1985, because Atari was sold and a new publisher had to be found ([Retro Gamer 44](https://www.electriceggplant.com/media/RG44_RescueOnFractalus.pdf)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

The mountains of that planet are fractals: shapes that look much the same from far away and from close up ([Antic, August 1984](https://www.atarimagazines.com/v3n4/lucasfilm.html)). On the computers used for films at that time, one picture of such a land took hours ([Fox, Don't Die](https://nodontdie.com/interviews/david-fox)). Here a processor that runs at 1.79 megahertz made about 8 to 10 pictures a second in the first trial ([Electron Dance](https://www.electrondance.com/tomorrows-promise/), [Retro Gamer 44](https://www.electriceggplant.com/media/RG44_RescueOnFractalus.pdf)). The game is worth studying for three reasons.

- **The land came first, and the game was built around it.** Loren Carpenter wrote the landscape as an answer to a question over a desk. David Fox then designed a game that could make use of it ([Zzap!64, February 1986](https://archive.org/stream/zzapp_64_issue_010_600dpi/Zzap640010Hi_djvu.txt), [Fox, Halcyon Days](https://dadgum.com/halcyon/BOOK/FOX.HTM)).
- **A rule of play gives the computer a rest.** It can't make new land and move people at once. So the player must switch off the engines before a pilot comes out ([Fox, ANTIC 37](https://www.savetz.com/antic-interviews/transcripts/i037/i037-transcript.html)).
- **One generator served three games.** In the first the land is new each time, in the second it can be learned, and in the third it is turned over and becomes a cave ([box of 1985](https://elisoftware.org/wiki/Rescue_On_Fractalus!_%28C64_and_Atari_8-Bit,_5_1/4%22_Disk%29_Epyx_-_1985_USA,_Canada_Release), [Zzap!64, February 1986](https://archive.org/stream/zzapp_64_issue_010_600dpi/Zzap640010Hi_djvu.txt), [Fox, Electron Dance](https://www.electrondance.com/changing-lives-david-fox-part-1/)).

A note on evidence. The makers have talked about this game for forty years, and they say much about why and little about how. Most accounts are by David Fox, who led the project. Charlie Kellner, Noah Falstein and Peter Langston add to them. Carpenter, who wrote the landscape routines, isn't among the voices used here. No source used for this page describes the program step by step, and this page takes nothing from the game's files. Where something isn't known, the page says so. Several interviews are read as text that a machine wrote from the sound, so names are spelled wrong in them.

Related pages: [Ballblazer](../ballblazer/README.md) was made by the same group at the same time. The music that improvises itself, "Song of the Grid", belongs to that game and not to this one ([Langston, 2005](https://www.langston.com/LFGames/index.php)). No source found speaks of generated music in Rescue on Fractalus!. In Koronis Rift, before it came out, a reporter heard "a randomly generated snare drum" ([Antic, December 1985](https://www.atarimagazines.com/v4n8/Lucasfilm.php)). [The Sentinel](../the-sentinel/README.md), two years later, also shows generated land from the inside, but makes all of it before play and keeps it in 1,024 bytes. In [Tears of the Kingdom](../tears-of-the-kingdom/README.md) a second world began as the first one turned over, as in The Eidolon below.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Lucasfilm Games. Atari 5200 in 1984, Atari 800 in 1985 from Epyx, then Commodore 64, Apple II, Amstrad and ZX Spectrum | [Retro Gamer 44](https://www.electriceggplant.com/media/RG44_RescueOnFractalus.pdf), [Fox, Halcyon Days](https://dadgum.com/halcyon/BOOK/FOX.HTM) |
| Who made what | David Fox: idea, rules, instruments. Loren Carpenter, on loan from the film graphics group: the landscape. Charlie Kellner: flight, sound, animation and faster arithmetic. Peter Langston: night flying and part of the music. Gary Winnick: drawings | [Fox, project page](https://www.electriceggplant.com/rescue.html), [Fox, Halcyon Days](https://dadgum.com/halcyon/BOOK/FOX.HTM), [Retro Gamer 44](https://www.electriceggplant.com/media/RG44_RescueOnFractalus.pdf) |
| Generates | The mountains and canyons. Game space in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers) (this page's sorting) | [Antic, August 1984](https://www.atarimagazines.com/v3n4/lucasfilm.html) |
| When | During flight, as the player comes by. It stops after a landing | [Langston, ANTIC 126](https://www.savetz.com/antic-interviews/transcripts/i126/i126-transcript.html), [Fox, ANTIC 37](https://www.savetz.com/antic-interviews/transcripts/i037/i037-transcript.html) |
| Seed | Not known. The box says that the land changes with every game | [box of 1985](https://elisoftware.org/wiki/Rescue_On_Fractalus!_%28C64_and_Atari_8-Bit,_5_1/4%22_Disk%29_Epyx_-_1985_USA,_Canada_Release) |
| Approach | Constructive and online: a rule fills in the detail while the game runs ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes), the terms are this page's) | [Antic, August 1984](https://www.atarimagazines.com/v3n4/lucasfilm.html), [Langston, ANTIC 126](https://www.savetz.com/antic-interviews/transcripts/i126/i126-transcript.html) |
| Speed | About 8 to 10 pictures a second in the first trial. Six or seven were thought to be the least | [Retro Gamer 44](https://www.electriceggplant.com/media/RG44_RescueOnFractalus.pdf), [Fox, ANTIC 37](https://www.savetz.com/antic-interviews/transcripts/i037/i037-transcript.html) |
| Memory | Cartridge: 16 kilobytes. Version on disk: a computer with 48 kilobytes | [Fox, SlashFilm](https://www.slashfilm.com/550105/video-game-jump-scare-george-lucas/), [Compute!, September 1985](https://www.atarimagazines.com/compute/issue64/review_rescue.php) |

## Adopted references

- `6` [Zzap!64, issue 10, "The Lucasfilm Interview", part 1](https://archive.org/stream/zzapp_64_issue_010_600dpi/Zzap640010Hi_djvu.txt) (February 1986, pages 95 to 98, scanned text; Developer interview): Fox, Kellner and Falstein on one generator in three games. **Start here.**
- `6` [ANTIC Interview 37, David Fox](https://www.savetz.com/antic-interviews/transcripts/i037/i037-transcript.html) (interview of March 2015, transcript made by a machine; Developer interview): speed, memory, and why land and people never move at once.
- `6` [The Making of Rescue on Fractalus!](https://www.electriceggplant.com/media/RG44_RescueOnFractalus.pdf) (Mike Bevan, Retro Gamer 44, 2007, on Fox's own website; Developer interview): the first trial, the team and the leak, told by Fox, Kellner, Langston and Winnick.
- `6` [David Fox](https://dadgum.com/halcyon/BOOK/FOX.HTM) (James Hague's book Halcyon Days, 1997; Developer interview): who wrote which part, and what speed cost in memory.
- `5` [ANTIC Interview 126, Peter Langston](https://www.savetz.com/antic-interviews/transcripts/i126/i126-transcript.html) (interview of January 2016, transcript made by a machine; Developer interview): how the landscape routines shrank until they fitted.
- `5` [How George Lucas Helped Create The First Video Game Jump Scare](https://www.slashfilm.com/550105/video-game-jump-scare-george-lucas/) (Alex Riviello, SlashFilm, March 2017; Developer interview): what the cartridge left no room for.
- `5` [The Influence of the UNIX Operating System on the Development of Two Video Games](https://www.langston.com/Papers/vidgam.pdf) (Peter S. Langston, 1985; Developer): the tools, the simulation on a large machine, and the advice to try the hardest part first.
- `5` [David Fox](https://nodontdie.com/interviews/david-fox) (David Wolinsky, Don't Die, November 2017; Developer interview): the first question to Carpenter and the answer.
- `5` [Changing Lives: David Fox, part 1](https://www.electrondance.com/changing-lives-david-fox-part-1/) (Joel Goodwin, Electron Dance, August 2011; Developer interview): what became of the technique.
- `4` [Lucasfilm & Atari: Creative partners](https://www.atarimagazines.com/v3n4/lucasfilm.html) (Michael Ciraolo, Antic, August 1984; Developer interview): why the team liked fractals, and a count of possible scenes.
- `4` [New Lucasfilm Games](https://www.atarimagazines.com/v4n8/Lucasfilm.php) (Jack Powell, Antic, December 1985; Developer interview): a look at Koronis Rift and The Eidolon before they came out.
- `4` [Fractal Mountains](https://web.cs.wpi.edu/~matt/courses/cs563/talks/frac_mnt.html) (Markus Altmann, notes for a course at Worcester Polytechnic Institute, 1995; Analysis): the method that Carpenter and two others published in 1982, in short.

## How it works

The makers never published the steps of their program. This table puts together what they and the reviews of the time say about the Atari version. The order is this page's, not theirs.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Choose a level.** The first 16 can be chosen at the start. Each sets a number of pilots to save. Higher levels have more guns, which fire more often and hit better. No source says that the level changes the shape of the land | [Difficulty from one value](../../specific/platformer-levels/README.md#PLAT-12) | Observed (reviews) | [Page 6, 1986](https://www.page6.org/archive/issue_19/page_37.htm), [Data Driven Gamer, 2021](https://datadrivengamer.blogspot.com/2021/11/games-296-297-ballblazer-rescue-on.html) |
| 2 | **Take a new planet.** The land is another one in every game, says the box. How the game picks it isn't known | [A new world for each attempt](../../general/randomness.md#SEED-16) | Official data (the box) | [box of 1985](https://elisoftware.org/wiki/Rescue_On_Fractalus!_%28C64_and_Atari_8-Bit,_5_1/4%22_Disk%29_Epyx_-_1985_USA,_Canada_Release) |
| 3 | **Fill in the land by a rule.** The makers don't describe each detail. A fractal rule fills any stretch that they name with a shape that looks natural | [Noise and other fractals](../../general/noise.md) | Developer (reported by Antic) | [Antic, August 1984](https://www.atarimagazines.com/v3n4/lucasfilm.html) |
| 4 | **Give the same land again.** Falstein calls the results "reproducable landscapes that were full 3D". How the program makes sure of it isn't said | [Randomness tied to a place](../../general/randomness.md#SEED-5) | Developer | [Zzap!64, February 1986](https://archive.org/stream/zzapp_64_issue_010_600dpi/Zzap640010Hi_djvu.txt) |
| 5 | **Do it on the way.** The canyons are "made on the fly" as the player goes by. Nearly all of this, says Fox, is work for the processor and not for the Atari's graphics chips | [Generating during play](../../general/taxonomy.md#TAX-3) | Developer | [Langston, ANTIC 126](https://www.savetz.com/antic-interviews/transcripts/i126/i126-transcript.html), [Fox, ANTIC 37](https://www.savetz.com/antic-interviews/transcripts/i037/i037-transcript.html) |
| 6 | **Turn it into a picture.** Carpenter's routines also do the arithmetic that shows the land in depth. The parts that cost most time are written out in full instead of running in loops, which is faster and takes more memory | [A budget for what runs during play](../../general/taxonomy.md#TAX-3) | Developer | [Fox, Halcyon Days](https://dadgum.com/halcyon/BOOK/FOX.HTM), [Retro Gamer 44](https://www.electriceggplant.com/media/RG44_RescueOnFractalus.pdf) |
| 7 | **Set guns and pilots on the land.** The guns stand on mountain tops and came in late in the work on the game. The pilots wait in their wrecks, and a scanner shows where. How the places are found isn't known | [Objects on finished ground](../../specific/terrain/README.md#TERR-9) | Developer (guns); Observed (the rest) | [Retro Gamer 44](https://www.electriceggplant.com/media/RG44_RescueOnFractalus.pdf), [Compute!, September 1985](https://www.atarimagazines.com/compute/issue64/review_rescue.php), [Data Driven Gamer, 2021](https://datadrivengamer.blogspot.com/2021/11/games-296-297-ballblazer-rescue-on.html) |
| 8 | **Measure the land for the player.** Two instruments show the height, and another shows how much room is left between the wing tips and the canyon walls. So the land isn't only a picture: the game knows where it is | [Handing on the heights](../../specific/terrain/README.md#TERR-12) | Observed (review; the conclusion is this page's) | [Compute!, September 1985](https://www.atarimagazines.com/compute/issue64/review_rescue.php) |
| 9 | **Land, and stop making land.** The engines must be off before a pilot comes out. The last picture of the mountains stays, and the processor now moves the running figure. On higher levels it may be an alien in disguise, and a formula decides how often | [Rules that take work off the generator](../../general/taxonomy.md#TAX-34) | Developer | [Fox, ANTIC 37](https://www.savetz.com/antic-interviews/transcripts/i037/i037-transcript.html), [Fox, INSERT COIN 2021](https://www.youtube.com/watch?v=xA2trdZzuy4) |
| 10 | **Let night fall.** The planet turns once in nine minutes. On higher levels the player then sees next to nothing and flies by instruments. So flying gets harder without any new kind of land | [Light that changes a known place](../../specific/platformer-levels/README.md#PLAT-28) | Developer (reported by Antic); Observed | [Antic, August 1984](https://www.atarimagazines.com/v3n4/lucasfilm.html), [Data Driven Gamer, 2021](https://datadrivengamer.blogspot.com/2021/11/games-296-297-ballblazer-rescue-on.html) |
| 11 | **Go up a level.** There is no end. The program counts to 99 levels, and Fox knows of nobody who got that far. The team didn't know what winning would be, and the cartridge had no room for it | [When content runs out](../../general/taxonomy.md#TAX-79) | Developer | [Fox, SlashFilm](https://www.slashfilm.com/550105/video-game-jump-scare-george-lucas/) |

What the sources don't say: how the first few points of a planet are chosen, how often the rule is repeated, how far the player can see, and whether the planet has an edge or begins again somewhere. They don't say either how the program finds out whether the craft touches a mountain.

### How a rule can fill in mountains

In 1980 Carpenter had shown a film of a flight through fractal mountains, and in 1982 a method appeared in a paper by Fournier, Fussell and Carpenter ([Electron Dance](https://www.electrondance.com/tomorrows-promise/), [Fractal Mountains](https://web.cs.wpi.edu/~matt/courses/cs563/talks/frac_mnt.html)). A set of course notes sums it up. Begin with a large triangle. Find the middle of each side and push it up or down by a random amount. Join the three middles, and there are four smaller triangles. Do the same with each of them, but with smaller pushes, until the land is fine enough ([Fractal Mountains](https://web.cs.wpi.edu/~matt/courses/cs563/talks/frac_mnt.html)).

Two things must be right, or the land tears. A triangle has to come out the same whichever way round it is worked on. And two triangles that share a side have to push its middle in the same way. So the random number must depend on the place of the point ([Fractal Mountains](https://web.cs.wpi.edu/~matt/courses/cs563/talks/frac_mnt.html)). A game that makes its land again and again during a flight needs this too, or the mountains would change their shape. That last sentence is this page's reasoning. The notes describe the method in general, and no source used here says how much of it is in the game.

### What is computed, what is stored, what repeats

| Question | What is known | Evidence | Source |
| --- | --- | --- | --- |
| Is there a finished map in the game? | No source speaks of one. The land is made by a rule during the flight, "instead of describing every terrain detail" | Developer (reported) | [Antic, August 1984](https://www.atarimagazines.com/v3n4/lucasfilm.html), [Langston, ANTIC 126](https://www.savetz.com/antic-interviews/transcripts/i126/i126-transcript.html) |
| What is stored, then? | The program and the drawings of people and aliens, squeezed into the 16 kilobytes of the cartridge. An artist drew these figures, and they move like a cartoon | Developer | [Fox, ANTIC 37](https://www.savetz.com/antic-interviews/transcripts/i037/i037-transcript.html), [Fox, Halcyon Days](https://dadgum.com/halcyon/BOOK/FOX.HTM) |
| Is a planet the same in the next game? | In Rescue on Fractalus! not: "it changes every time you play the game". In Koronis Rift, from the same routines, it seems so, because players can learn the paths | Official data (the box); Developer (the conclusion is this page's) | [box of 1985](https://elisoftware.org/wiki/Rescue_On_Fractalus!_%28C64_and_Atari_8-Bit,_5_1/4%22_Disk%29_Epyx_-_1985_USA,_Canada_Release), [Zzap!64, February 1986](https://archive.org/stream/zzapp_64_issue_010_600dpi/Zzap640010Hi_djvu.txt) |
| How many planets are there? | After a talk with the team Antic wrote of "256 to the 256th power different scenes". That number has 617 digits. It is also the number of ways to fill 256 places with one byte each (both by this page's calculation). Whether the game keeps such a list isn't said | Developer (reported) | [Antic, August 1984](https://www.atarimagazines.com/v3n4/lucasfilm.html) |
| Does the planet repeat under way? | Not known from these sources. A player of 2021 speaks of "endless crags" | Observed | [Data Driven Gamer, 2021](https://datadrivengamer.blogspot.com/2021/11/games-296-297-ballblazer-rescue-on.html) |

### Fast enough to feel like flying

The first question was whether it could be done at all. Carpenter laughed when Fox asked, and then thought again: "Well, maybe there is a way to do something" ([Fox, Don't Die](https://nodontdie.com/interviews/david-fox)). With a borrowed Atari Carpenter learned its machine language at home and came back with a land that one could fly through ([Retro Gamer 44](https://www.electriceggplant.com/media/RG44_RescueOnFractalus.pdf)).

Then began the work on speed. Flight simulators of the time showed three or four pictures a second, Fox remembers. The team felt that six or seven were the least at which "you still feel like you're flying" ([Fox, ANTIC 37](https://www.savetz.com/antic-interviews/transcripts/i037/i037-transcript.html)). Speed could be bought with memory, but there was little of it. Carpenter and Kellner tested which routines mattered most for the picture rate and made a compromise ([Fox, Halcyon Days](https://dadgum.com/halcyon/BOOK/FOX.HTM)). Langston remembers the other side. Carpenter came back with a version half as big as the day before, then with one two thirds as big, and it still didn't fit ([Langston, ANTIC 126](https://www.savetz.com/antic-interviews/transcripts/i126/i126-transcript.html)).

Because the processor did nearly everything, the game is only as fast as the processor. The Commodore 64's runs at about 1 megahertz, so the mountains move more slowly there than on the Atari ([Fox, ANTIC 37](https://www.savetz.com/antic-interviews/transcripts/i037/i037-transcript.html)).

The demo takes a paper boat past paper hills, with a clerk who can do 12,000 sums a second. Every hill is a line cut in the middle and pushed, again and again. How often may it be cut if six pictures a second are to be left? The ways to save work in the demo are common ones. No source says that the game used them.

<div class="demo" data-demo="six-pictures-a-second" data-step="2" data-steps="1-5" markdown>

[Interactive demo: Six pictures a second, steps 1 to 5](../../demos/six-pictures-a-second.html#step=2&steps=1-5)

</div>

### A game built around its land

In 1986 Fox said that the team "came up with the graphics idea first" and that "the game came out of the graphics routine" ([Zzap!64, February 1986](https://archive.org/stream/zzapp_64_issue_010_600dpi/Zzap640010Hi_djvu.txt)). What did the game then need from the land?

- **Something for a pursuer to crash into.** At first the player had no weapon. The idea was to fly at a mountain, turn away at the last moment, and let the pursuer hit it ([Fox, SlashFilm](https://www.slashfilm.com/550105/video-game-jump-scare-george-lucas/)). George Lucas tried the game for 20 to 30 minutes and missed the fire button, and so it got one ([Fox, Electron Dance](https://www.electrondance.com/changing-lives-david-fox-part-1/), [Fox, Halcyon Days](https://dadgum.com/halcyon/BOOK/FOX.HTM)).
- **Not much more than an obstacle.** That is Falstein's view. In this game "you don't really care about the fact that they're real landscapes", because the mountains are only in the way ([Zzap!64, February 1986](https://archive.org/stream/zzapp_64_issue_010_600dpi/Zzap640010Hi_djvu.txt)).
- **A pause.** While the craft stands on the ground no new land is made, and the pilot comes running into view ([Fox, ANTIC 37](https://www.savetz.com/antic-interviews/transcripts/i037/i037-transcript.html)).

What does the pause bring? In the demo a duck on the bank waves, first while the boat drifts, then while it is tied to a jetty. Of 100 other shores, 26 keep six pictures in every second if far hills get fewer cuts, and 91 if the boat also stops. The stop alone isn't enough on any of the 40 shores in the last step of the demo.

<div class="demo" data-demo="six-pictures-a-second" data-step="7" data-steps="6-8" markdown>

[Interactive demo: Six pictures a second, steps 6 to 8](../../demos/six-pictures-a-second.html#step=7&steps=6-8)

</div>

The feel of flying was tried out before the land could be drawn. Langston made a trial on a much larger computer that shows only lines. There the team tuned the flight and tested ideas while the drawing routines for the Atari were still being worked out ([Langston, 1985](https://www.langston.com/Papers/vidgam.pdf), [Fox, Electron Dance](https://www.electrondance.com/changing-lives-david-fox-part-1/)).

### One generator, three games

| Game | What the land is for | What was changed | Evidence | Source |
| --- | --- | --- | --- | --- |
| Rescue on Fractalus! (1984) | An obstacle. New in every game | The start of the line | Developer; Official data | [Zzap!64, February 1986](https://archive.org/stream/zzapp_64_issue_010_600dpi/Zzap640010Hi_djvu.txt), [box of 1985](https://elisoftware.org/wiki/Rescue_On_Fractalus!_%28C64_and_Atari_8-Bit,_5_1/4%22_Disk%29_Epyx_-_1985_USA,_Canada_Release) |
| Koronis Rift (1985) | A place to find one's way in, from a car on the ground. Whoever knows the best path can finish in about 45 minutes. A beginner may need weeks | Higher mountains. On the Atari they fade into mist, with shades that the Commodore 64 can't match. Aric Wilmunder and Ron Gilbert were responsible for the terrain routines | Developer | [Zzap!64, February 1986](https://archive.org/stream/zzapp_64_issue_010_600dpi/Zzap640010Hi_djvu.txt), [Antic, December 1985](https://www.atarimagazines.com/v4n8/Lucasfilm.php), [Wilmunder, 2023](https://renoproject.org/aric-wilmunder-interview/) |
| The Eidolon (1985) | Walls and ceilings: a maze of caves in which monsters wait | The mountains are turned over. The generator is the old one, but the routines that drive it differ a lot | Developer | [Zzap!64, February 1986](https://archive.org/stream/zzapp_64_issue_010_600dpi/Zzap640010Hi_djvu.txt), [Fox, Electron Dance](https://www.electrondance.com/changing-lives-david-fox-part-1/) |

Falstein thought highly of the landscape routines and wanted a game that used them more directly. It should be one "that put you right in the middle of it", in which players have to find a way around the mountains and must know what lies behind them ([Zzap!64, February 1986](https://archive.org/stream/zzapp_64_issue_010_600dpi/Zzap640010Hi_djvu.txt)).

Kellner needed closed space for The Eidolon, "rather than an open plain with mountains". The code that tells the generator what to do had to change a lot. But "the fractal generator itself is exactly the same", and it was "more adaptable than we thought" ([Zzap!64, February 1986](https://archive.org/stream/zzapp_64_issue_010_600dpi/Zzap640010Hi_djvu.txt)). For Koronis Rift the team also kept the drawing apart from the rest. The programs for the Atari and for the Commodore 64 were the same in very large parts, and only the lowest level, which sets the points on the screen, was written twice ([Zzap!64, March 1986](https://archive.org/stream/zzapp_64_issue_011_600dpi/Zzap640011Hi_djvu.txt)).

After that the line ended. The group turned to adventure games and to military simulations, which "didn't need fractals in the same way" ([Fox, Electron Dance](https://www.electrondance.com/changing-lives-david-fox-part-1/)).

### What players saw

A player who tried the Atari version in 2021 praises the look and finds the land hard to read: the lines of the ground "are difficult to make coherent sense of". The scanner is the better guide, and crashing is almost harder than not crashing ([Data Driven Gamer, 2021](https://datadrivengamer.blogspot.com/2021/11/games-296-297-ballblazer-rescue-on.html)). For a game in which one only flies over the land, the same player finds that good enough. In the caves of The Eidolon it isn't: there "the spatial demands are much higher than what can be visually communicated". In the dark last level the fireballs that float in the passages helped that player to find the way ([Data Driven Gamer, 2025](https://datadrivengamer.blogspot.com/2025/09/game-456-eidolon.html)).

On the ZX Spectrum the mist didn't work so well. A reviewer of 1986 saw mountains "appearing from nowhere" ([Crash, October 1986](https://spectrumcomputing.co.uk/zxsr.php?id=4111)).

### Where the accounts differ

| Question | Accounts | Source |
| --- | --- | --- |
| How long did Carpenter need for the first trial? | Two days; about three days; "in a few days"; several weeks | [Fox, Don't Die](https://nodontdie.com/interviews/david-fox); [Fox, INSERT COIN 2021](https://www.youtube.com/watch?v=xA2trdZzuy4); [Retro Gamer 44](https://www.electriceggplant.com/media/RG44_RescueOnFractalus.pdf); [Fox, Halcyon Days](https://dadgum.com/halcyon/BOOK/FOX.HTM) |
| Was the design cut to fit? | No, Fox said in the 1990s, only the program had to be made smaller. In 2017 Fox told of other planets, more weapons and an ending that had no room | [Fox, Halcyon Days](https://dadgum.com/halcyon/BOOK/FOX.HTM); [Fox, SlashFilm](https://www.slashfilm.com/550105/video-game-jump-scare-george-lucas/) |
| When does the first alien come to the door? | Not before level 8, says Fox. Goodwin remembers some on the early levels, with green helmets as a sign | [Fox, ANTIC 37](https://www.savetz.com/antic-interviews/transcripts/i037/i037-transcript.html); [Electron Dance](https://www.electrondance.com/tomorrows-promise/) |
| How many levels has The Eidolon? | Ten in a preview, seven in a review of the Commodore 64 version, eight for a player of 2025 | [Antic, December 1985](https://www.atarimagazines.com/v4n8/Lucasfilm.php); [Zzap!64, February 1986](https://archive.org/stream/zzapp_64_issue_010_600dpi/Zzap640010Hi_djvu.txt); [Data Driven Gamer, 2025](https://datadrivengamer.blogspot.com/2025/09/game-456-eidolon.html) |

## Family

What came before and after, as far as sources say, as data from [lineage.csv](../lineage.csv), shown with the other families on [Families of games](../families.md):

<!-- lineage:rescue-on-fractalus -->

| Game | Year | Descends from | What it changed in generation | Evidence | Source |
| --- | --- | --- | --- | --- | --- |
| Rescue on Fractalus! | 1984 | — | The first of the family: fractal mountains made while the player flies over them, new in each game, with moving figures only when no land is made | Developer (interviews) | [Zzap!64, February 1986](https://archive.org/stream/zzapp_64_issue_010_600dpi/Zzap640010Hi_djvu.txt), [Fox, ANTIC 37](https://www.savetz.com/antic-interviews/transcripts/i037/i037-transcript.html) |
| Koronis Rift | 1985 | Rescue on Fractalus! (based on) | The same landscape routines used for a place to find a way through and to learn, seen from a car on the ground; higher mountains that fade into mist on the Atari | Developer (interviews) | [Zzap!64, February 1986](https://archive.org/stream/zzapp_64_issue_010_600dpi/Zzap640010Hi_djvu.txt), [Antic, December 1985](https://www.atarimagazines.com/v4n8/Lucasfilm.php) |
| The Eidolon | 1985 | Rescue on Fractalus! (based on) | The mountains turned over into the walls and ceilings of a maze of caves: the generator unchanged, the routines that drive it largely new | Developer (interviews) | [Zzap!64, February 1986](https://archive.org/stream/zzapp_64_issue_010_600dpi/Zzap640010Hi_djvu.txt), [Fox, Electron Dance](https://www.electrondance.com/changing-lives-david-fox-part-1/) |

<!-- /lineage:rescue-on-fractalus -->

## Versions

| Version | What applies to it | Source |
| --- | --- | --- |
| First trial (autumn of 1982) | A land to fly through, made at random, 8 to 10 pictures a second. No game yet | [Retro Gamer 44](https://www.electriceggplant.com/media/RG44_RescueOnFractalus.pdf), [Fox, SlashFilm](https://www.slashfilm.com/550105/video-game-jump-scare-george-lucas/) |
| Test versions (autumn of 1983) | Leaked from Atari as "Rescue Mission" and "Behind Jaggi Lines". Close to the final game, says Fox | [Retro Gamer 44](https://www.electriceggplant.com/media/RG44_RescueOnFractalus.pdf) |
| Atari 5200 (1984) | A cartridge of 16 kilobytes | [Retro Gamer 44](https://www.electriceggplant.com/media/RG44_RescueOnFractalus.pdf), [Fox, SlashFilm](https://www.slashfilm.com/550105/video-game-jump-scare-george-lucas/) |
| Atari 800 (1985) | On disk, from Epyx. The steps above | [Compute!, September 1985](https://www.atarimagazines.com/compute/issue64/review_rescue.php), [Retro Gamer 44](https://www.electriceggplant.com/media/RG44_RescueOnFractalus.pdf) |
| Commodore 64 and Apple II (1985) | Conversions. Slower on the Commodore 64 | [Compute!, September 1985](https://www.atarimagazines.com/compute/issue64/review_rescue.php), [Fox, ANTIC 37](https://www.savetz.com/antic-interviews/transcripts/i037/i037-transcript.html) |
| ZX Spectrum (1986) | Converted by Dalali for Activision. The mist works less well | [Crash and others, 1986](https://spectrumcomputing.co.uk/zxsr.php?id=4111) |

## Lessons

| Lesson | Related rule | Source |
| --- | --- | --- |
| Find out first whether the riskiest part works at all, on the machine that players have. Langston's group tried the hardest part first and so could drop hopeless ideas early | [`TAX-24`](../../general/taxonomy.md#TAX-24) | [Langston, 1985](https://www.langston.com/Papers/vidgam.pdf) |
| If land is made during play, name the slowest speed that still feels right before you write it. Here it was six or seven pictures a second, and much of the work went into reaching it | [`TAX-3`](../../general/taxonomy.md#TAX-3) | [Fox, ANTIC 37](https://www.savetz.com/antic-interviews/transcripts/i037/i037-transcript.html) |
| Look for a moment in play when the world may stand still, and do the other costly work there. Let the story give the reason, as the switched-off engines do here | [`TAX-34`](../../general/taxonomy.md#TAX-34) | [Fox, ANTIC 37](https://www.savetz.com/antic-interviews/transcripts/i037/i037-transcript.html) |
| Keep three things apart: the generator, the code that decides what it is asked for, and the code that draws the result. Then the mountains of one game can become the caves of another | [`TAX-84`](../../general/taxonomy.md#TAX-84) | [Zzap!64, February 1986](https://archive.org/stream/zzapp_64_issue_010_600dpi/Zzap640010Hi_djvu.txt), [Zzap!64, March 1986](https://archive.org/stream/zzapp_64_issue_011_600dpi/Zzap640011Hi_djvu.txt) |
| Decide whether the land should surprise or be learned. The same routines can do both: a new planet each time, or one planet whose best path is worth knowing | [`TAX-77`](../../general/taxonomy.md#TAX-77), [`SEED-16`](../../general/randomness.md#SEED-16) | [box of 1985](https://elisoftware.org/wiki/Rescue_On_Fractalus!_%28C64_and_Atari_8-Bit,_5_1/4%22_Disk%29_Epyx_-_1985_USA,_Canada_Release), [Zzap!64, February 1986](https://archive.org/stream/zzapp_64_issue_010_600dpi/Zzap640010Hi_djvu.txt) |
| Ask whether the game uses what the generator is good at. Falstein found that real, three-dimensional land was only an obstacle in the first game, and built the second one around finding a way through it | [Taxonomy](../../general/taxonomy.md): no rule yet | [Zzap!64, February 1986](https://archive.org/stream/zzapp_64_issue_010_600dpi/Zzap640010Hi_djvu.txt) |
| A number of possible lands with 617 digits says nothing about what players see. The land has to be readable as well | [`TAX-6`](../../general/taxonomy.md#TAX-6) | [Antic, August 1984](https://www.atarimagazines.com/v3n4/lucasfilm.html), [Data Driven Gamer, 2021](https://datadrivengamer.blogspot.com/2021/11/games-296-297-ballblazer-rescue-on.html) |
| If players must find their way through walls that all look alike, give them things to go by. In the last level of The Eidolon the floating fireballs did that for one player | [`DUNG-48`](../../specific/dungeons/README.md#DUNG-48) | [Data Driven Gamer, 2025](https://datadrivengamer.blogspot.com/2025/09/game-456-eidolon.html) |

## Open-source implementations

- `4` [AVA Fractalus](https://github.com/Harlock123/AVAFractalus/blob/30d42fc041219e4d725945fcc2d55c6422bde646/README.md) (Lonnie Watson, MIT licence, C#, pinned to October 2026): a new game in the same style, not a copy of the old program. It has a way of its own: [a height map of 256 by 256 points](https://github.com/Harlock123/AVAFractalus/blob/30d42fc041219e4d725945fcc2d55c6422bde646/src/AVAFractalus/Engine/Planet.cs) is made for each planet and kept in memory, its edges join, and one ray is sent out for each column of the screen.
