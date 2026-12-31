# Worms: a landscape from one number

Worms is a series of turn-based games by Team17, most of them seen from the side. The first came out in 1995. Teams of worms take turns to shoot at each other, on a landscape above water that explosions eat away ([Team17's 100 Games, part 4](https://www.team17.com/news/team17s-100-games-part-four-1995-worms-alien-breed-3d-more), [GGGames, September 2009](https://www.gggames.se/worms-armageddon-review/)). A designer of the studio calls randomly generated landscapes "one of the cornerstones of Worms" ([Team17's 100 Games, part 13](https://www.team17.com/news/team17s-100-games-part-thirteen-2011-2012-worms-crazy-golf-worms-for-facebook-and-more)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

In short:

- **The first landscape was a bent sine wave.** Andy Davidson began with it on a Casio calculator, at school about 1990. In Worms the wave also turns back under itself, so that there are ledges to hide under ([Davidson, February 2025, video](https://www.youtube.com/watch?v=0abz1YdxCJQ)).
- **A number is a landscape, and so is a name.** The first game made four billion of them from whatever players typed ([Davidson, February 2025, video](https://www.youtube.com/watch?v=0abz1YdxCJQ)). But a code lasts only as long as the generator stays the same ([below](#what-a-seed-is-good-for)).
- **Since 2016 the land grows from painted pieces.** The studio wanted to get away from the "big squiggly blob thing with a repeating texture" ([GamesRadar, February 2021](https://www.gamesradar.com/annelid-antics-how-worms-made-an-art-of-refining-a-timeless-genre/), [Team17's 100 Games, part 17](https://www.team17.com/news/team17s-100-games-part-seventeen-2016-overcooked-worms-w-m-d-and-more)).
- **A place for every worm isn't a fair place.** Worms Armageddon looks for room and keeps things apart ([update notes 3.6.25.1a](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.6.25.1a_Beta_Update), [CyberShadow, January 2011](https://t17forum.worms2d.info/index.php/t-43180.html)). We found no source that says that any of the games checks what a start is worth.
- **Holes make a bad start count less, but don't wash it out.** In our model of random land one side has 66 to 70 wins in 100 from a typical start on islands. If the land didn't break, it would be 76 to 86. New places for all after 20 turns still leave half of that lead or more ([How long does a bad start last?](#how-long-does-a-bad-start-last)).
- **A program can make starts fairer if it plays like the players.** Ten trial matches on ten sets of places take up to two fifths off the lead. If another program plays than the one that judged, hardly anything is left of that ([Which cure helps?](#which-cure-helps)).

**A note on evidence.** Davidson explained the first generator in a podcast of 2025, and we quote its automatic captions. Team17 tells its own story in a series of articles from 2018 and 2019, and in interviews (Developer). Worms Armageddon is a case of its own. Since 2002 its updates have been written by independent programmers, Deadcode and later CyberShadow. By the players' wiki Deadcode was "recruited by Team17", and the copies sold today contain these updates ([knowledge base, updates](https://worms2d.info/Update)). We count their notes as Developer, too. The Worms Knowledge Base is a wiki by players (Wiki). What players write in forums is Observed. Nothing here comes from the games' files or from code that somebody has taken apart. *Our model* is a small program of our own.

Related pages: [Hedgewars](../hedgewars/README.md) is a free game of the same kind whose code can be read, with four generators and a search for places. [Rainbow Six Siege](../rainbow-six-siege/README.md) breaks walls in the same way on every player's computer. [Offworld Trading Company](../offworld-trading-company/README.md) lets players bid for uneven starts.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Team17, after an idea and a first version by Andy Davidson. Worms in 1995, Worms Armageddon in 1999, Worms 3D in 2003, Worms W.M.D in 2016 | [Team17's 100 Games, part 4](https://www.team17.com/news/team17s-100-games-part-four-1995-worms-alien-breed-3d-more), [Steam, Worms Armageddon](https://store.steampowered.com/app/217200/), [part 8](https://www.team17.com/news/team17s-100-games-part-eight-2002-2004-worms-3d-worms-blast-more), [Steam, Worms W.M.D](https://store.steampowered.com/app/327030/) |
| Generates | Side-view land with bridges and objects, and places for worms, mines and barrels: game space in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers). Missions use maps made by people | [Knowledge base, map files](https://worms2d.info/Monochrome_map_%28.bit%29), [GamesRadar, February 2021](https://www.gamesradar.com/annelid-antics-how-worms-made-an-art-of-refining-a-timeless-genre/) |
| When | Before a match, after a click or a typed text. Crates find their places during play | [Knowledge base, map editor](https://worms2d.info/Map_Editor_Guide), [update notes 3.5 Beta 1](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.5_Beta_1_Update) |
| Seed | A number or a text. In Worms Armageddon one number makes the land, and a second one the objects, bridges and places | [Knowledge base, map files](https://worms2d.info/Monochrome_map_%28.bit%29) |
| Approach | Constructive ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes)), with mixed authorship: players may redraw the result by hand (our sorting) | [Knowledge base, map editor](https://worms2d.info/Map_Editor_Guide) |

## Adopted references

- `6` [The Creation of Worms, Andy Davidson interview](https://www.youtube.com/watch?v=0abz1YdxCJQ) (Arcade Attack, February 2025, video; Developer): how the first game drew its land, and how a name became a number. **Start here.**
- `6` [Team17's 100 Games, part 17: Worms W.M.D](https://www.team17.com/news/team17s-100-games-part-seventeen-2016-overcooked-worms-w-m-d-and-more) (Team17, January 2019; Developer): John Eggett on how a landscape grows from painted pieces.
- `6` [Worms Armageddon update notes, version 3.6.25.1a](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.6.25.1a_Beta_Update) (Deadcode, April 2005; Developer): how the game looks for places, and what it does when there are none. The same site has the [notes of all versions](https://worms2d.info/ReadMe).
- `5` [Annelid antics: how Worms made an art of refining a timeless genre](https://www.gamesradar.com/annelid-antics-how-worms-made-an-art-of-refining-a-timeless-genre/) (Nick Thorpe, Retro Gamer, on GamesRadar, February 2021; Developer, interview): why the old generator was replaced.
- `5` [Team17's 100 Games, part 13: Worms for Facebook](https://www.team17.com/news/team17s-100-games-part-thirteen-2011-2012-worms-crazy-golf-worms-for-facebook-and-more) (Team17, January 2019; Developer): landscapes without a generator.
- `4` [Monochrome map](https://worms2d.info/Monochrome_map_%28.bit%29) (Worms Knowledge Base; Wiki): what a saved landscape of Worms Armageddon holds.
- `4` [Map Editor Guide](https://worms2d.info/Map_Editor_Guide) (Worms Knowledge Base; Wiki): all that a player can set.
- `4` [Cool maps codes](https://t17forum.worms2d.info/index.php/t-13494.html) (Team17's forum, November 2003, in an archive kept by players; Observed): people trade codes for landscapes in Worms 3D.

## From a wave to a landscape

The most exact words come from the author of the first game. By Davidson's account the land of an artillery game is basically a sine wave, and that of Worms "a very distorted sine wave". While the program draws it, "it changes its amplitude and also changes the direction it's going in". So the line can go round and come back under itself. Davidson thought this very important, since a worm that is attacked from above needs something to hide under. The artillery games that they had seen offered nothing of the kind ([Davidson, February 2025, video](https://www.youtube.com/watch?v=0abz1YdxCJQ)).

The next demo tries out what such a line can do, with rules of its own, since nobody has told the exact method. Used as a height, a sine never makes a roof. Used as a direction, it does. A roof begins at a swing of 90 degrees. Beyond 121 degrees the line meets itself, however long its waves are.

<div class="demo" data-demo="a-roof-for-the-hay" data-step="2" data-steps="1-4" markdown>

[Interactive demo: A roof for the hay, steps 1 to 4](../../demos/a-roof-for-the-hay.html#step=2&steps=1-4)

</div>

**From 65,000 landscapes to four billion.** Total Wormage, the version before Team17, was meant to have 65,000. Davidson noticed "by sheer chance" that landscapes came back sooner than that, and mended it. Then came a checksum, a sum that makes a number out of any text. So players could type a number or a name, and "that's when we got the levels up to four billion" ([Davidson, February 2025, video](https://www.youtube.com/watch?v=0abz1YdxCJQ)). The two figures fit numbers of 16 and of 32 bits (our reading).

**Is it still so in the later games?** Kevin Carthew of Team17 says that the system stayed "by and large, the same ever since the first Worms game", until 2016 ([GamesRadar, February 2021](https://www.gamesradar.com/annelid-antics-how-worms-made-an-art-of-refining-a-timeless-genre/)). There are two hints. Worms 2 (1997) had a separate program for its land, which took a "Land_base_line", a "Base_line_noise" and a "Noise_randomization" ([knowledge base, Worms 2's generator](https://worms2d.info/Landgen_usage_%28Worms_2%29)). As we read these names, there was still a line, and noise bent it. And since 2020 Worms Armageddon writes down each generated landscape as vector graphics, too, in a file called landgen.svg ([update notes 3.8](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.8_Update)). So there are lines or curves before there are dots (our reading). How exactly its numbers become land is "currently known only by Team17", says the wiki ([knowledge base, map files](https://worms2d.info/Monochrome_map_%28.bit%29)). [Hedgewars](../hedgewars/README.md#how-it-works), which we can read, cuts and pushes the edges of a sketch.

## How Worms Armageddon makes a landscape

The steps are for Worms Armageddon with its updates up to version 3.8.1. No source gives the full order. We put them in the order in which the parts need one another.

| Step | What happens | Evidence | Source |
| --- | --- | --- | --- |
| 1. A number | A click brings the next landscape, and a click with Shift the last one again. A typed text makes one, too. Since 2010 the row begins at another place each time the game starts | Developer, Wiki | [Update notes 3.6.30.0](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.6.30.0_Beta_Update), [3.6.31.0](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.6.31.0_Beta_Update), [knowledge base, map editor](https://worms2d.info/Map_Editor_Guide) |
| 2. One of eight kinds | Four islands, two of them split in two, and four caverns: closed, with two layers, open to the water, open at the sides. The same number gives another land in each kind | Wiki | [Knowledge base, map editor](https://worms2d.info/Map_Editor_Guide), [map files](https://worms2d.info/Monochrome_map_%28.bit%29) |
| 3. How much detail | A slider sets the least and the greatest complexity | Developer, Wiki | [Update notes 3.6.31.0](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.6.31.0_Beta_Update), [knowledge base, map editor](https://worms2d.info/Map_Editor_Guide) |
| 4. The outline | It becomes a picture of 1,920 × 696 dots, land or no land | Wiki | [Knowledge base, map files](https://worms2d.info/Monochrome_map_%28.bit%29) |
| 5. The dress | One of 29 themes gives a repeating texture and a fringe. The texture can eat into the land: in version 3.0 some of them thinned it, desert and jungle most of all | Developer, Observed | [Team17's 100 Games, part 17](https://www.team17.com/news/team17s-100-games-part-seventeen-2016-overcooked-worms-w-m-d-and-more), [update notes 3.6.26.4](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.6.26.4_Beta_Update), [GGGames, 2009](https://www.gggames.se/worms-armageddon-review/) |
| 6. Objects and bridges | A second number decides where they go, and two sliders how many. One can draw this number again and keep the land | Wiki | [Knowledge base, map files](https://worms2d.info/Monochrome_map_%28.bit%29), [map editor](https://worms2d.info/Map_Editor_Guide) |
| 7. Water and walls | The player sets how high the water stands, up to 99 dots, and whether there is a frame that nothing breaks. A picture with land in all of its top eight rows counts as a cavern, where strikes from the air can't be used | Wiki, Developer | [Knowledge base, map files](https://worms2d.info/Monochrome_map_%28.bit%29), [update notes 3.6.19.7](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.6.19.7_Beta_Update), [3.6.25.1a](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.6.25.1a_Beta_Update) |
| 8. A place for everybody | Worms, mines and barrels go to free squares, drawn by lot. If there are too few, the game makes some ([below](#a-place-for-every-worm)) | Developer | [Update notes 3.6.25.1a](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.6.25.1a_Beta_Update) |
| 9. The same on every computer | The host sends the map to the others. During play the computers compare check values | Developer | [Update notes 3.6.19.7](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.6.19.7_Beta_Update), [3.6.26.4](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.6.26.4_Beta_Update) |

The demo goes the whole way with one island: from a name that you type to a number, a wave that turns, dots, a texture with a fringe, objects from a second number, places found by blind tries, and a round hole wherever you tap. How exactly the letters are mixed and the wave is bent isn't told by any source we found, so both are the demo's own, like all sizes. Crabs live on it, and a spoon does the digging:

<div class="demo" data-demo="a-name-becomes-an-island" data-step="2" data-steps="1-7" markdown>

[Interactive demo: A name becomes an island, steps 1 to 7](../../demos/a-name-becomes-an-island.html#step=2&steps=1-7)

</div>

**How small a landscape is.** A saved one takes 40 bytes: the two numbers, the kind, the theme, water, borders, and how many objects and bridges. A landscape that somebody has painted over needs the whole picture as well, from less than 100 bytes to over 100 KB ([knowledge base, map files](https://worms2d.info/Monochrome_map_%28.bit%29)). The editor offers 2,147,483,648 landscapes of each of the eight kinds, 17,179,869,184 in all ([update notes 3.6.30.0](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.6.30.0_Beta_Update)).

## Four ways to make the land

| Game | How | Who says it | Source |
| --- | --- | --- | --- |
| The 2D games from 1995 on | A bent wave gives the outline. It becomes "a landscape mask with a fringe and repeating texture", and then "you plonk some objects down on top of it" | Davidson, 2025; John Eggett, lead designer of W.M.D, 2019; Kevin Carthew, 2021 | [Davidson, February 2025, video](https://www.youtube.com/watch?v=0abz1YdxCJQ), [Team17's 100 Games, part 17](https://www.team17.com/news/team17s-100-games-part-seventeen-2016-overcooked-worms-w-m-d-and-more), [GamesRadar, February 2021](https://www.gamesradar.com/annelid-antics-how-worms-made-an-art-of-refining-a-timeless-genre/) |
| Worms 3D (2003) | Large ready-made things on islands with bridges between them, by what players found | Players, 2003 | [Forum, codes for Worms 3D](https://t17forum.worms2d.info/index.php/t-13494.html) |
| Worms for Facebook (2012) | Four sections side by side. Each has several variants that fit the next section, and the program draws one for each | Jax Li, designer, 2019 | [Team17's 100 Games, part 13](https://www.team17.com/news/team17s-100-games-part-thirteen-2011-2012-worms-crazy-golf-worms-for-facebook-and-more) |
| Worms W.M.D (2016) | A template determines, by chance, the first pieces of land. Each piece has nodes. With some probability a node grows by picking another piece, "until we have a full landscape" | John Eggett, 2019 | [Team17's 100 Games, part 17](https://www.team17.com/news/team17s-100-games-part-seventeen-2016-overcooked-worms-w-m-d-and-more) |

**Why change what works?** "Why would you fix something that ain't broken?" was the producers' view, as Carthew tells it. The team wanted land that catches the eye ([GamesRadar, February 2021](https://www.gamesradar.com/annelid-antics-how-worms-made-an-art-of-refining-a-timeless-genre/)). Each theme then had about 100 painted things, and some took an artist four days ([Team17's 100 Games, part 17](https://www.team17.com/news/team17s-100-games-part-seventeen-2016-overcooked-worms-w-m-d-and-more)). The art director Nick Gomersall speaks of about 40 pieces for the very first theme ([GamesRadar, February 2021](https://www.gamesradar.com/annelid-antics-how-worms-made-an-art-of-refining-a-timeless-genre/)).

**What it brought and what it cost.** A player liked that "each theme has its own quirks instead of the same old curvy landscapes with different textures" ([Steam forum, February 2017](https://steamcommunity.com/app/327030/discussions/0/133257324790018224/)). Another complained that one meets "very same maps like once in 10 or 15" ([Steam forum, June 2021](https://steamcommunity.com/app/327030/discussions/0/3073125301387844895/)).

**Four sections were a way round a wall.** The Facebook game was made in Flash, where a landscape generator was "a big no-no", says Li without giving the reason ([Team17's 100 Games, part 13](https://www.team17.com/news/team17s-100-games-part-thirteen-2011-2012-worms-crazy-golf-worms-for-facebook-and-more)). Ten variants for each section would give 10,000 landscapes, but every one of them made of sections that come back (our sum).

**Did Worms 3D have random land?** Team17's own story says that its levels "had to be hand-designed", because land was dear. Every surface has many hidden faces, which are taken away as the ground is destroyed. The more land, the slower the game ([Team17's 100 Games, part 8](https://www.team17.com/news/team17s-100-games-part-eight-2002-2004-worms-3d-worms-blast-more)). But in November 2003 players traded codes for its landscape generator, numbers as well as words ([forum, codes for Worms 3D](https://t17forum.worms2d.info/index.php/t-13494.html)). The Steam page of Worms Ultimate Mayhem, a remake of the 3D games, also promises "randomly generated landscapes" ([Steam, Worms Ultimate Mayhem](https://store.steampowered.com/app/70600/)). Both can be true if the makers mean the missions (our reading).

## What a seed is good for

**Words work, too.** In the first game one pressed the space bar while a clock ran down from ten seconds, and typed a code ([Skeet, Worms FAQ, undated](https://jonskeet.uk/worms/faq.html)). In the Director's Cut of 1997 some words were commands. HELL or ARCTIC gave only land of that theme, CAVERN gave it a roof, HIGH raised the water, and 1471 brought the last land back, like the number that British telephones had for the last caller ([knowledge base, codes of the first games](https://worms2d.info/Cheats_%28first_generation%29), [Davidson, February 2025, video](https://www.youtube.com/watch?v=0abz1YdxCJQ)).

**The code can carry the settings.** In Worms 3D each click on "Height of Land" added 25 to the number on the screen, a player noticed in November 2003 ([forum, codes for Worms 3D](https://t17forum.worms2d.info/index.php/t-13494.html)). In Worms 2 the code had twelve digits: eight for the number and two each for the two kinds of noise ([knowledge base, Worms 2's generator](https://worms2d.info/Landgen_usage_%28Worms_2%29)). The seeds that players of W.M.D post have 14 digits ([Steam forum, fort seeds, 2016](https://steamcommunity.com/app/327030/discussions/0/343785574523003244/)).

**What it doesn't cover.** In Worms Armageddon the number for the land says nothing about objects and places. For those there is the second one ([knowledge base, map files](https://worms2d.info/Monochrome_map_%28.bit%29)).

**A code is good for one version.** After an update of W.M.D the theme Countryside lost its large buildings, and a player wrote that seeds from before it now gave different maps. Team17's support knew about the buildings and was "still working on the fix" ([Steam forum, March 2019](https://steamcommunity.com/app/327030/discussions/2/1768134097432716645/)). In 2022 another player typed a seed from an old guide, and two large buildings of an English landscape didn't appear ([Steam forum, March 2022](https://steamcommunity.com/app/327030/discussions/2/3183489348307617311/)). Of Worms 3D a player had read, but wasn't sure, that some European codes gave other maps in the American version ([forum, codes for Worms 3D, page 2](https://t17forum.worms2d.info/index.php/t-13494-p-2.html)).

Worms Armageddon went the other way. Its land is drawn by one rule and dressed by another, and the second rule changed in 2002. So a saved landscape says which rule it was made for: the old thinning "is attached to the map data now rather than being automatically matched to the game version" ([update notes 3.6.26.4](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.6.26.4_Beta_Update)). And when the button for typed texts came back in 2010, it made "exactly the same maps as it did before being removed" ([update notes 3.6.30.0](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.6.30.0_Beta_Update)).

**A seed that one can't keep is half a seed.** W.M.D takes a number, but by players' accounts one can neither paste it nor keep a list ([Steam forum, June 2021](https://steamcommunity.com/app/327030/discussions/0/3073125301387844895/)). They ask for a "seeds manager" ([Steam forum, August 2020](https://steamcommunity.com/app/327030/discussions/0/2916598577621782271/)) and for a way back, because it's "really easy to pass over a really good map seed by accident" ([Steam forum, May 2017](https://steamcommunity.com/app/327030/discussions/0/1326718197213900725/)). Worms Armageddon has had that since 2004 ([update notes 3.6.30.0](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.6.30.0_Beta_Update)).

### What went wrong with the numbers

| When | What happened | What was done | Source |
| --- | --- | --- | --- |
| 2004 to 2010 | The new way to go forwards and back could run in a circle, with only simple land or only one of the kinds | In July 2004 only land with the most detail was made. In 2010 the full range came back, in rows of 2,147,483,648 landscapes before anything repeats | [Update notes 3.6.30.0](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.6.30.0_Beta_Update), [3.6.20.1](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.6.20.1_Beta_Update) |
| October to November 2010 | After loading one map, clicks always gave the same row of landscapes | The row starts somewhere else each time a screen is opened. The seed is drawn anew at each start of the game, no longer kept between games | [Update notes 3.6.31.0](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.6.31.0_Beta_Update) |
| Until 2010 | Fast clicks on "draw holes" gave the same holes again, since the seed changed at most once a second | Mended | [Update notes 3.6.30.0](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.6.30.0_Beta_Update) |

## A place for every worm

Here the notes of the updates are exact ([update notes 3.6.25.1a](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.6.25.1a_Beta_Update), April 2005, on maps where the game may not make holes; the first steps are the same if it may):

1. The game looks for up to 32 places. For each it tries up to 500 random spots, until one is an empty square of 40 × 40 dots ([update notes 3.6.25.1a](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.6.25.1a_Beta_Update)).
2. If none is found, it carves *placement holes* out of the land and puts a small girder into each. That happens on a map that is all land, and on an empty one ([update notes 3.6.25.1a](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.6.25.1a_Beta_Update)).
3. If holes are switched off, the players must place their worms by hand ([update notes 3.6.25.1a](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.6.25.1a_Beta_Update)).
4. If a worm led by the computer takes part, it must be placed all the same. In a cavern without an empty spot of 9 × 16 dots it drowns ([update notes 3.6.25.1a](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.6.25.1a_Beta_Update)).

Two things are never put "too close to each other", says CyberShadow, and that can also be the reason why no place is left ([CyberShadow, January 2011](https://t17forum.worms2d.info/index.php/t-43180.html)). The number of holes can be set from 0 to 300 since 2007 ([update notes 3.6.28.0](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.6.28.0_Beta_Update), [3.7.0.0](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.7.0.0_Update)).

**Trying at random, or looking everywhere.** Crates once had 75 tries. In crowded land some never fell, even at a chance of 100%. Since 2002 the program looks at every dot of the map ([update notes 3.5 Beta 1](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.5_Beta_1_Update)). The price showed when maps grew: on large ones with many crates a turn can begin with "a long pause" ([update notes, known issues](https://worms2d.info/ReadMe)).

**Nobody checks who got the better place.** In the scheme called Armageddon the water rises from the first turn, and worms near the bottom may drown before they have moved, "a luck factor that can be considered unfair" ([knowledge base, Armageddon scheme](https://worms2d.info/Armageddon_%28scheme%29)). A player of Worms Revolution found their team in one heap: "Having your worms tnt distance from each other at the start of the game isn't even fun". Another answered that the lot is much faster than placing by hand, "and anybody can get a bad spawn" ([forum on Worms Revolution, November 2012](https://t17forum.worms2d.info/index.php/t-60143.html)). On one tiny land of Worms 3D the mines and barrels blew up at the start and killed everybody before the first turn ([forum, codes for Worms 3D](https://t17forum.worms2d.info/index.php/t-13494.html)). Since 2020 Worms Armageddon can also put allies together, which may make the search work on maps with forts ([update notes 3.8](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.8_Update)).

## What an explosion takes away

An explosion cuts land out, and a background of soil appears ([update notes 3.6.19.7](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.6.19.7_Beta_Update)). What is cut off doesn't seem to fall. A reviewer warns of "leftover particles of land after an explosion that can't easily be seen, but that can get in your way" ([GGGames, 2009](https://www.gggames.se/worms-armageddon-review/)). Objects were "actually part of the landscape" in the games before Worms Revolution, says its lead programmer. There they became bodies of their own that move and break ([Lindsey, July 2012](https://www.gamereactor.eu/worms-rev-developer-diary-2/)).

**Small dirt, large effect.** In Worms Armageddon flying "dirt particles affect the random number seed". A mod took the colours of the dirt, for hits on arrows and girders, from the land as it had been at the start. Where there had been none, no dirt flew, and the players' computers drifted apart ([update notes 3.8](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.8_Update)).

**Land that has been used can be used again.** Since version 3.8 one can save the map in the middle of a match, holes and all, to "play a brand new game on the land that remained" ([Team17 on Steam, July 2020](https://steamcommunity.com/games/217200/announcements/detail/4889171591903920897)).

## Drawn by lot or by hand

- **For duels, players want the lot.** A league for pairs wrote: "Maps must be random". Its players may open the map editor only for more objects and fewer girders, because that gives more variety and "reduces the bias towards the host preferences" ([rules of a two against two league](https://sites.google.com/view/2vs2-mini-league/information-rules)).
- **But not any lot.** The main form of the standard game in leagues asks for land that is usually complex, with many objects and hardly any bridges, "avoiding cheap kills", and as a rule for two caves and two islands in turn ([knowledge base, Intermediate](https://worms2d.info/Intermediate)). The Team17 scheme is mostly played in caverns with two layers, where crates tend to fall in the same places, and players fight over these ([knowledge base, Team17 scheme](https://worms2d.info/T17)).
- **Some start from the lot and go on by hand.** For the Quickdraw scheme one takes a random cavern and carves passages into it with a brush, in less than a minute ([knowledge base, Quickdraw](https://worms2d.info/Quickdraw)).
- **Others wrote generators of their own.** MapGEN, by a player called Plutonic, has made maps for single schemes since 2006. For duels with bazooka and grenade it keeps both sides "similar, though not identical in order to give some balance without it being boring" ([knowledge base, MapGEN](https://worms2d.info/Mapgen)).
- **Without an editor, players miss it.** W.M.D came out without one. For a reviewer, "pre-set schemes and a random level generator" were no substitute ([GameCloud, August 2016](https://gamecloud.net.au/review/worms-w-m-d)).

For missions the makers used pictures by artists, or black-and-white masks by designers "that looked like nothing, but would play in a very specific way" ([GamesRadar, February 2021](https://www.gamesradar.com/annelid-antics-how-worms-made-an-art-of-refining-a-timeless-genre/)). In W.M.D missions have set maps, and matches between players get random ones, says Danny ([Steam forum, August 2016](https://steamcommunity.com/app/327030/discussions/0/353916981472042532/)), who was then a community manager at Team17 ([Team17, May 2016](https://www.team17.com/news/new-worms-w-m-d-trailer-news)).

## How long does a bad start last?

"Placement of your team, which side attacks first, and the accuracy and actions of your opponents are largely luck based", writes a player in a review of Worms Armageddon ([HonestGamers, August 2008](https://www.honestgamers.com/7318/pc/worms-armageddon/review.html)). The sources say how a place is found. None that we read says what a place is worth, or whether it counts for less once the land is full of holes. We expected that holes wash a bad start out, and built a toy to see.

**The toy in short.** Two teams of four worms stand on side-view land of 192 × 70 cells above water, each on a place drawn by lot. In turn, one worm fires one shot. It hurts every worm within 8 cells, by up to 50 of its 100 points, and cuts a round hole with a radius of 5 cells. Worms above a hole drop, and in the water they are lost. There are four kinds of land: *hills* without overhangs, a *bent wave* after Davidson's words, *islands* from noise with overhangs, and *caverns* with a roof. And three programs play, since a result that holds for only one of them says more about the program than about the land:

- *Stubborn* draws an enemy by lot and fires at them as if no land were in the way. It knows only where everybody is ([our model](#how-our-numbers-were-made)).
- *Sharp* works out 205 shots and takes the one that hurts most. It knows the land, too ([our model](#how-our-numbers-were-made)).
- *Walker* may first walk up to 20 cells, and is Sharp in everything else ([our model](#how-our-numbers-were-made)).

All of them miss a little, by chance. The *lead* says how much a start decides. At a lead of 20 a typical start gives one side 70 wins in 100 and the other 30. At 0 it doesn't matter who stands where. The exact rules are [at the end](#how-our-numbers-were-made).

### What is a start by lot worth?

| Land | Worms that can hit nobody at first | Lead, Stubborn | Lead, Sharp | Lead, Walker | Source |
| --- | --- | --- | --- | --- | --- |
| Hills | 0% | 17 | 15 | 14 | [Our model](#how-our-numbers-were-made) |
| Bent wave | 4% | 21 | 18 | 15 | [Our model](#how-our-numbers-were-made) |
| Islands | 14% | 20 | 17 | 16 | [Our model](#how-our-numbers-were-made) |
| Caverns | 36% | 23 | 22 | 16 | [Our model](#how-our-numbers-were-made) |

- **A place for everybody leaves about two wins to one.** On islands that is as much as aiming twice as badly costs Stubborn. Sharp loses even more than a start is worth if it aims one and a half times as badly ([our model](#how-our-numbers-were-made)).
- **Who begins hardly counts.** With four worms each it's worth 0 to 3 wins in 100, and with a single worm at most 4 ([our model](#how-our-numbers-were-made)).
- **More worms don't even it out as we had thought.** With 1, 2, 4 and 8 worms for each side on islands, the lead is 20, 21, 20 and 21 for Stubborn, and 20, 19, 17 and 16 for Sharp ([our model](#how-our-numbers-were-made)).

### Do holes wash it out?

Here the same starts are played on land that breaks and on land that doesn't.

| Land and player | Lead if the land breaks | Lead if it doesn't | Turns in a match, breaking and not | Source |
| --- | --- | --- | --- | --- |
| Hills, Stubborn | 17 | 28 | 40, 74 | [Our model](#how-our-numbers-were-made) |
| Hills, Sharp | 15 | 21 | 40, 37 | [Our model](#how-our-numbers-were-made) |
| Hills, Walker | 14 | 14 | 35, 32 | [Our model](#how-our-numbers-were-made) |
| Bent wave, Stubborn | 21 | 33 | 55, 149 | [Our model](#how-our-numbers-were-made) |
| Bent wave, Sharp | 18 | 26 | 53, 95 | [Our model](#how-our-numbers-were-made) |
| Bent wave, Walker | 15 | 18 | 47, 60 | [Our model](#how-our-numbers-were-made) |
| Islands, Stubborn | 20 | 36 | 57, 195 | [Our model](#how-our-numbers-were-made) |
| Islands, Sharp | 17 | 31 | 60, 247 | [Our model](#how-our-numbers-were-made) |
| Islands, Walker | 16 | 26 | 46, 167 | [Our model](#how-our-numbers-were-made) |

**Holes make a start count less, most of all for those who can't walk away.** On open hills Walker finds itself another place, and holes change nothing for it. On hard islands some worms sit where no shot ever comes. There 30 to 48% of the matches didn't end within 400 turns, and the side with more points left was the winner. The cleanest case is Sharp on hills, where both matches take about as long: 21 without holes, 15 with them.

**But a bad start isn't washed out.** We put all living worms down again by lot after some turns, on the land as it was then, and with the points that they had left. What remains is the lead that the start had earned by that time.

| New places after | Stubborn, land breaks | Stubborn, it doesn't | Sharp, land breaks | Sharp, it doesn't | Source |
| --- | --- | --- | --- | --- | --- |
| 10 turns | 8 | 6 | 6 | 8 | [Our model](#how-our-numbers-were-made) |
| 20 turns | 12 | 12 | 9 | 12 | [Our model](#how-our-numbers-were-made) |
| 40 turns | 18 | 23 | 13 | 16 | [Our model](#how-our-numbers-were-made) |
| Never | 20 | 36 | 17 | 31 | [Our model](#how-our-numbers-were-made) |

This is on islands. By turn 20 a start has earned half of its whole lead or more on soft land, and it goes on earning as long as the match lasts. Up to there soft and hard land differ by 3 at most. After that soft land ends the match sooner. This was the opposite of what we had expected: longer fights bring a start out instead of washing it out. With 50, 100 and 200 points for each worm, on islands that break, Sharp's lead is 15, 17 and 24. Stubborn's hardly moves, with 21, 20 and 23. We think that a longer match leaves less to the luck of single shots.

**Holes can be too large.** Only the radius of the hole changes here. What a shot hurts stays the same.

| Radius of a hole | Islands, Stubborn | Islands, Sharp | Hills, Stubborn | Hills, Sharp | Worms of eight that drown, islands, Sharp | Source |
| --- | --- | --- | --- | --- | --- | --- |
| No hole | 36 | 31 | 28 | 21 | 0 | [Our model](#how-our-numbers-were-made) |
| 2.5 cells | 27 | 20 | 22 | 17 | 0.1 | [Our model](#how-our-numbers-were-made) |
| 5 cells | 20 | 17 | 17 | 15 | 0.9 | [Our model](#how-our-numbers-were-made) |
| 7.5 cells | 18 | 21 | 15 | 17 | 2.5 | [Our model](#how-our-numbers-were-made) |
| 10 cells | 20 | 23 | 17 | 20 | 4.5 | [Our model](#how-our-numbers-were-made) |

For Sharp the water seems to do it. If worms can stand on the water instead of drowning, the largest holes leave a lead of 14 instead of 23. But then a match lasts 148 turns instead of 30, and a quarter of them run out of time. For Stubborn the same change gives 18 instead of 20, which is within the error.

**A used map isn't a fairer one.** With 30 holes shot into the land before anybody stands on it, the leads stay within 2.4 of those on new land, on hills, islands and caverns, for Stubborn and Sharp alike ([our model](#how-our-numbers-were-made)).

### Which cure helps?

A program can draw ten sets of places for the same land and keep the evenest. All that this table needs is known before the match begins, except how the players will play.

| What decides among ten draws | Hills: Stubborn, Sharp | Bent wave: Stubborn, Sharp | Islands: Stubborn, Sharp, Walker | Caverns: Stubborn, Sharp | Source |
| --- | --- | --- | --- | --- | --- |
| Nothing, the first is taken | 17, 15 | 21, 18 | 20, 17, 16 | 23, 22 | [Our model](#how-our-numbers-were-made) |
| Nothing, but each team gets one half of the land | 19, 17 | 19, 19 | 19, 20, 19 | 23, 26 | [Our model](#how-our-numbers-were-made) |
| As many enemies in reach for both teams | 17, 15 | 21, 18 | 21, 18, 17 | 22, 22 | [Our model](#how-our-numbers-were-made) |
| The same height on average | 16, 14 | 18, 15 | 18, 15, – | 21, 17 | [Our model](#how-our-numbers-were-made) |
| Ten trial matches played by Stubborn | **12**, 15 | **13**, 18 | **12**, 18, 15 | **14**, 20 | [Our model](#how-our-numbers-were-made) |
| Ten trial matches played by Sharp | – | – | 21, **13**, – | – | [Our model](#how-our-numbers-were-made) |

- **A judge must play like the players.** Ten trial matches cut the lead by a quarter to two fifths if judge and player are the same program. Forty bring it down to 5 on islands and 6 on hills. If judge and player are two different programs, ten do next to nothing, and forty don't help Sharp on islands either, with 19. So a trial is worth as much as the program knows about the players ([our model](#how-our-numbers-were-made)).
- **Counting who can hit whom does nothing**, although it sounds like fairness. On hills everybody can hit nearly everybody from the start, and the lead is still 15 ([our model](#how-our-numbers-were-made)).
- **Height is a cheap hint**, worth 1 to 4 points of the lead ([our model](#how-our-numbers-were-made)).
- **Left against right isn't fairer than all mixed.** It changes two things at once: each team stands together, and has a side of its own ([our model](#how-our-numbers-were-made)).
- **It's much the same at other sizes.** With two and with eight worms a side on islands, trial matches by Stubborn bring its own lead from 21 to 13, and Sharp's only from 19 to 19 and from 16 to 15. With holes of 10 cells they bring Stubborn from 20 to 13 and Sharp from 23 to 21. There height helps Sharp more, down to 18 ([our model](#how-our-numbers-were-made)).
- **Two rounds with exchanged places** are fair by construction, if the same land is used twice and the sides take turns to begin. Each round alone is as uneven as before ([`DESIGN-27`](../../specific/game-design/README.md#DESIGN-27)).

The demo asks the same with a smaller toy. Two fennecs throw figs into each other's basket, and a camel picks the fairest of ten lands. Its ten trial games take away two thirds of the luck if the real players throw like the pretend ones, and next to none for players who throw steeply. For those the plain height is the better hint. The fennecs, the rules and the counts are the demo's own.

<div class="demo" data-demo="fair-for-whom" data-step="6" data-steps="1-10" markdown>

[Interactive demo: fair for whom, steps 1 to 10](../../demos/fair-for-whom.html#step=6&steps=1-10)

</div>

## What the sources don't say

How the 2D games after the first draw their outline, and how kind and complexity change it. How Worms 3D and Worms 4 put a landscape together. How often W.M.D shows the same piece twice. Whether any of the games throws a landscape away because it's bad or uneven. Why the number for W.M.D has 14 digits. Two more podcasts with Davidson have no text that we could open.

## Versions

| Version | What changed in generation | Source |
| --- | --- | --- |
| Worms (1995) | Land from a bent sine wave, and a number or a name to type | [Davidson, February 2025, video](https://www.youtube.com/watch?v=0abz1YdxCJQ) |
| The Director's Cut (1997, Amiga) | Caverns, backgrounds that show the inside of a building once it is blown up, and Graffiti mode, in which players draw with the mouse | [Team17's 100 Games, part 6](https://www.team17.com/news/team17s-100-games-part-six-1997-98-worms-the-directors-cut-nightlong-more) |
| Worms 2 (1997) | A program of its own for the land, with settings for two kinds of noise | [Knowledge base, Worms 2's generator](https://worms2d.info/Landgen_usage_%28Worms_2%29) |
| Armageddon 3.5 Beta 1 (August 2002) | Crates look at the whole map. Textures no longer thin the land | [Update notes 3.5 Beta 1](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.5_Beta_1_Update) |
| Worms 3D (2003) | Land in three dimensions from *squishy voxels*, with levels of more than 750 pieces | [Team17's 100 Games, part 8](https://www.team17.com/news/team17s-100-games-part-eight-2002-2004-worms-3d-worms-blast-more) |
| Armageddon 3.6.28.0 (June 2007) | Maps drawn by players may have other sizes, up to 48 worms, up to 300 holes for places | [Update notes 3.6.28.0](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.6.28.0_Beta_Update) |
| Armageddon 3.6.30.0 and 3.6.31.0 (2010) | All levels of detail again, rows that don't get stuck, a slider for complexity | [Update notes 3.6.30.0](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.6.30.0_Beta_Update), [3.6.31.0](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.6.31.0_Beta_Update) |
| Worms Reloaded (2010) | Tall landscapes, 13 themes and an editor with start positions | [Steam, Worms Reloaded](https://store.steampowered.com/app/22600/) |
| Worms Revolution (2012) | Land in 3D for a game in 2D, objects that move | [Lindsey, July 2012](https://www.gamereactor.eu/worms-rev-developer-diary-2/) |
| Worms W.M.D (2016) | Land that grows from painted pieces, with buildings that one can enter | [Team17's 100 Games, part 17](https://www.team17.com/news/team17s-100-games-part-seventeen-2016-overcooked-worms-w-m-d-and-more), [GameCloud, August 2016](https://gamecloud.net.au/review/worms-w-m-d) |
| Armageddon 3.8 (July 2020) | The outline as vector graphics, maps saved during a match, allies placed together | [Update notes 3.8](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.8_Update) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Write into a saved seed which rule it was made for, down to the rule that lays the texture. When the textures stopped thinning the land, some passages in older maps closed | [`SEED-8`](../../general/randomness.md#SEED-8) | [Update notes 3.5 Beta 1](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.5_Beta_1_Update), [3.6.26.4](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.6.26.4_Beta_Update) |
| If players can type a seed, let them also copy it, keep it in a list, and go back to the last one. Otherwise they lose the good ones | [`SEED-12`](../../general/randomness.md#SEED-12) | [Steam forum, August 2020](https://steamcommunity.com/app/327030/discussions/0/2916598577621782271/), [Steam forum, May 2017](https://steamcommunity.com/app/327030/discussions/0/1326718197213900725/) |
| Give the land one number and what stands on it another, so that people can keep a land that they like and draw the rest again | [`SEED-42`](../../general/randomness.md#SEED-42) | [Knowledge base, map files](https://worms2d.info/Monochrome_map_%28.bit%29) |
| Looking for a place, look at all of them. A limited number of blind tries fails in crowded land, where it's needed most. Then measure what the full look costs on your largest map | [`TAX-38`](../../general/taxonomy.md#TAX-38) | [Update notes 3.5 Beta 1](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.5_Beta_1_Update), [known issues](https://worms2d.info/ReadMe) |
| When there is no place, make one, or let people choose | [`TAX-62`](../../general/taxonomy.md#TAX-62) | [Update notes 3.6.25.1a](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.6.25.1a_Beta_Update) |
| If a repair takes something away from what players liked, bring it back as a setting | [`TAX-70`](../../general/taxonomy.md#TAX-70) | [Update notes 3.6.30.0](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.6.30.0_Beta_Update) |
| Large painted pieces look better than a pattern, and are known sooner | [`TAX-72`](../../general/taxonomy.md#TAX-72) | [Team17's 100 Games, part 17](https://www.team17.com/news/team17s-100-games-part-seventeen-2016-overcooked-worms-w-m-d-and-more), [Steam forum, June 2021](https://steamcommunity.com/app/327030/discussions/0/3073125301387844895/) |
| Let people change by hand what the generator made. Some rules of players begin with a random cavern and a brush | [`TAX-69`](../../general/taxonomy.md#TAX-69) | [Knowledge base, Quickdraw](https://worms2d.info/Quickdraw), [map editor](https://worms2d.info/Map_Editor_Guide) |
| Keep what only decorates out of the shared random numbers. Dirt that flew on one computer and not on another let their matches drift apart | [`SEED-28`](../../general/randomness.md#SEED-28) | [Update notes 3.8](https://worms2d.info/Worms_Armageddon_ReadMe_%28English%29/v3.8_Update) |
| Room and distance don't make a start fair, and neither does land that breaks. Exchange the sides. If you score starts instead, the comparison is only as good as the score, and trial matches only as good as the program that plays them | [`DESIGN-27`](../../specific/game-design/README.md#DESIGN-27), [`TERR-15`](../../specific/terrain/README.md#TERR-15) | [Our model](#how-our-numbers-were-made) |

## How our numbers were made

**The land.** It has 192 columns and 70 rows, counted from the bottom, with water over the lowest five. *Noise* is the sum of two layers, the first counted twice, divided by three. A layer has a random number between 0 and 1 at each point of a grid, with smooth steps between them (3*t*² − 2*t*³). The grids have points every 24 columns and 16 rows, and every 12 columns and 8 rows. *Edge* is 0 in the middle 70% of the width and rises evenly to 1 at both ends. *Hills*: a column is land up to 8 + 55 × *noise* − 45 × *edge* cells, with the first layer read in row 8 and the second in row 4 for all heights. *Islands*: a cell at the height *y* is land if *noise* > 0.2 + 0.6 × *y* / 70 + 0.5 × *edge*. *Caverns*: land if *noise* > 0.5, and always in the top four rows and the four outer columns on each side. *Bent wave*: a pen starts at the left at a height of 20 to 35 cells and moves half a cell at a time. Its direction is *A* × sin(*phase*) − 0.02 × (its height − its height at the start), in radians, where 0 points to the right. The phase starts at 0 and grows by π / *L* with each step. After each full swing *A* is drawn between 40 and 120 degrees and *L* between 50 and 110 steps, so each rise and each fall is 25 to 55 cells of line. At the left side the pen can't leave the map. All that the sky can reach from the top row, sideways and up and down, without crossing the line is air. The rest is land, up to a height of 8 + 62 × (1 − *edge*).

No swing here passes 120 degrees, and in 20,000 of these lands the line never met itself (counted for the demo above). The term that pulls the pen back to its first height has a side effect: nearly all ledges lie on the right-hand sides of hills ([demo](../../demos/a-roof-for-the-hay.html#step=8)).

**Places.** A worm stands in a cell above land. The three columns around it must be free for four cells upwards, and at least three rows must lie between it and the water. Land with fewer than 40 places is thrown away. Hills have 73 places on average, bent waves 67, islands 131 and caverns 122. Places are drawn one after another among those that are at least 6 cells from all worms, or among all if there are none. The worms go to the two teams in turn. *One half each*: the places are cut at the column where half of them lie to the left, and a lot decides who gets which side.

**A shot** starts 1.5 cells above the worm's foot. It moves in steps of 0.9 cells at the greatest speed, and falls so that its longest way on level ground is 160 cells. There are 41 angles, evenly from 60 degrees below level on the right over straight up to 60 degrees below level on the left, and 5 speeds, evenly from a third of the greatest to the greatest. The shot is over when it's in land, within 1 cell of the middle of a worm, out at the side, or in the water. There is nothing above the map to stop it. For its first 10 steps it doesn't hit the worm that fired it. The program adds an error with a normal spread of 4 degrees to the angle, and one of 5% to the speed.

**What it does.** First all cells within the radius of the hole become air, and land above stays where it is. Then each worm loses 50 × (1 − *distance* / 8) points, one's own as well. Then worms without land under them drop to the next land or into the water. A fall doesn't hurt, but who drops as low as the first row above the water is lost, even on land. Teams take turns, and in each team the worms do so in the order in which they were drawn. A match ends when a team has no worm left. After 400 turns the side with more points wins. If the points are equal, or both teams go at once, each has half a win.

**The players.** Stubborn takes the shot that would pass nearest to the enemy without land. Among equals it's always the first, angles from right to left, slow before fast. Sharp counts the points that a shot takes from enemies, at most what they have left, minus those that it takes from its own side. If no shot brings a gain, it takes one that harms nobody and ends nearest to an enemy, so it digs. If there is none, it shoots into the water or out at the side. It doesn't foresee its own error, holes, or worms that drop. Walker also looks at the places 4, 8, 12, 16 and 20 steps away on both sides. A step may climb two cells and drop any distance, but not into water, and needs two free cells one above the other. It stays if nothing is better. All know the true places and points. Nobody knows their own next error.

**The lead** is the square root of the mean of (*p* − 0.5)², where *p* is the share of a team's wins from one start, times 100. The part that comes only from the small number of matches is taken off. Each start is played 16 or 20 times, half of them with the other team first. Each number rests on 400 starts, and is good to about 1.6 (two standard errors). That a worm can hit nobody means that none of the 205 shots, without an error, ends within 4 cells of an enemy.

**The judges.** *Enemies in reach*: the number of pairs of a worm and an enemy that it can hit in that sense, compared between the teams. *Height*: the mean height of the four worms. *Trial matches*: ten, with both teams beginning five times. The set with the smallest difference wins, the first among equals. *New places after some turns*: all worms alive are put down again by the same rule on the land as it is. *A used map*: before the places are listed, 30 holes are cut at the top of the land, in columns drawn by lot, and in caverns on the ground below open cells drawn by lot.

**What else we varied**, on islands with places drawn by lot, one thing at a time. The least distance between worms, 0, 6 and 15 cells: Stubborn 24, 20 and 21, Sharp 20, 17 and 18. The error of the aim, a quarter, once and twice: 21, 20 and 20, and 23, 17 and 15. So the better Sharp aims, the more a start counts. How far a shot hurts, 5, 8 and 12 cells: 19, 20 and 24, and 21, 17 and 17.

**A second program**, in another language, keeps holes as a list, works out flights from a formula, and draws other random numbers. It repeated 33 settings, one of them twice, and 33 of the 34 leads lie within two standard errors of the first ones. The other one, ten trial matches by Stubborn for itself on islands, was 15 instead of 12, and 12 at the second try. For forty trials it gave 9 instead of 5, with only 120 starts and a standard error of 2.4. With new places at turn 0 the first program's leads are 0 to 3, all but one within one standard error of 0, as they should be.

**What the toy can't show.** It has no wind, no jumps, no ropes, no crates, no mines and one weapon. Real players also learn during a match. So the numbers compare ways and don't say how uneven a match of Worms is.
