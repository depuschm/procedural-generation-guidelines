# Subversion: a city down to the lift buttons, and no game in it

**Subversion was never released.** It was going to be a game about break-ins: the player, as a voice from the base, leads a team of agents into a guarded building, with hacking, tricks and tools ([GamesRadar, April 2010](https://www.gamesradar.com/first-look-at-subversion/)). Introversion Software, a small British studio, worked on it from 2002, with long breaks ([Delay, part 2, December 2006](https://forums.introversion.co.uk/viewtopic.php?t=40368)). The work that is known best began in December 2006: a program that lays out a city by itself, street by street, and then starts on the insides of the houses ([Delay, part 1, December 2006](https://forums.introversion.co.uk/viewtopic.php?t=40363), [Delay, part 6, May 2007](https://forums.introversion.co.uk/viewtopic.php?t=40530), [Delay, part 12, December 2008](https://forums.introversion.co.uk/viewtopic.php?t=41634)). In October 2011 the studio put the project on hold and went over to Prison Architect ([PC Gamer, 17 October 2011](https://www.pcgamer.com/introversion-submitting-new-game-to-igf-subversion-on-hold/)). What follows is about prototypes. Nobody could ever buy or play this game as it was meant.

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

Chris Delay, who designed and programmed it, told of the work as it went on, and years later of its end. So one can follow what is easy to generate in a city, where it gets hard, and why a good generator didn't become a game. In short:

- **One idea for all sizes.** In 2007 Delay used the same routine for streets, plots and office walls. Only the rule changed that leads a line ([below](#one-routine-from-the-street-to-the-office)).
- **The city worked, the rooms didn't.** Streets, blocks, towers, stairs and lift shafts came out of the program. Offices with a use never did well enough. The levels that we saw in play had been built by hand ([below](#where-it-stopped)).
- **Three endings to one story.** In 2011 Delay said that a core game was missing, in 2012 that players could walk past everything, in 2021 that such rooms can't be generated ([below](#why-there-was-no-game)).
- **The plan alone isn't the hard part.** Delay couldn't make a floor both a believable office and a good place for a heist. In [our toy offices](#can-an-office-also-be-a-fortress) two to five more doors do that for the plan. They do nothing against a hole in the wall.

**Terms.** A *block* is the land between streets, a *plot* (or lot) is a part of it for one house. A *façade* is the outside of a house. *Polygons* are the flat faces that a computer draws. The *core game* is what players do again and again, and what must be fun by itself.

**A note on evidence.** The main source is Delay's development diary "It's all in your head", of which we could read parts 1 to 13, from December 2006 to January 2009 (Developer). The studio's forum stopped answering us after that. So we haven't read the later parts, of 2009 and 2010, nor the post of October 2011, which we know only from PC Gamer's quotations. For the later years there are two talks (2010, 2012), a look back in 2021 with old versions running on screen, and interviews (Developer). The videos were read as machine-made captions. From outside come two papers by researchers of Imperial College London who worked with the program (2010), a preview, a visitor's account of the talk of 2012, and what readers noticed in the pictures (Observed). *Our own* marks sums and models of this page. In 2021 the studio offered an old version with some levels to people who give to a charity ([Delay and Morris, September 2021](https://www.youtube.com/watch?v=1giu6sMnAxY)). We didn't open it.

Related pages: [cities](../../specific/cities/README.md) explains how roads are grown in general. [City Sample](../city-sample/README.md) is a finished city of that kind. [Shadows of Doubt](../shadows-of-doubt/README.md), [Invisible, Inc.](../invisible-inc/README.md), [Monaco 2](../monaco-2/README.md) and [Heat Signature](../heat-signature/README.md) are released games in which people break into generated buildings. [Limit Theory](../limit-theory/README.md) is another generator whose game was never finished.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Introversion Software: Chris Delay (design, most of the programming), Mark Morris and others. First begun on 29 July 2002, laid aside for Darwinia and again for Defcon, taken up in December 2006, on hold from 17 October 2011. Never released (Developer) | [Delay, part 2, December 2006](https://forums.introversion.co.uk/viewtopic.php?t=40368), [Delay, part 1, December 2006](https://forums.introversion.co.uk/viewtopic.php?t=40363), [PC Gamer, 17 October 2011](https://www.pcgamer.com/introversion-submitting-new-game-to-igf-subversion-on-hold/), [Delay and Morris, Rezzed, July 2012](https://www.youtube.com/watch?v=UyKtNERXtdU) |
| Generates | A city: ground, highways, streets, blocks and buildings, and in each building floors, columns, stairs and a lift shaft. In the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers) that is game systems and the beginning of game space (Developer; the layers are ours) | [Delay, part 6, May 2007](https://forums.introversion.co.uk/viewtopic.php?t=40530), [Delay, part 12, December 2008](https://forums.introversion.co.uk/viewtopic.php?t=41634) |
| When | The city from start to end in a minute or two (2007). The inside of a building when somebody clicks on it (2008) (Developer) | [Delay, part 7, December 2007](https://forums.introversion.co.uk/viewtopic.php?t=40929), [Delay, part 12, December 2008](https://forums.introversion.co.uk/viewtopic.php?t=41634) |
| Seed | A new run gives another city. We found no word on seeds in the sources that we could read | [Delay and Morris, September 2021](https://www.youtube.com/watch?v=1giu6sMnAxY) |
| Approach | Constructive, from large to small. Each step reads what the steps before it have made. People can step in anywhere (Developer) | [Delay, part 6, May 2007](https://forums.introversion.co.uk/viewtopic.php?t=40530) |
| Built on | The paper by Parish and Müller of 2001, with extensions (Developer) | [Delay, part 6, May 2007](https://forums.introversion.co.uk/viewtopic.php?t=40530), [Delay, part 7, December 2007](https://forums.introversion.co.uk/viewtopic.php?t=40929), [Parish and Müller, 2001](https://cgl.ethz.ch/Downloads/Publications/Papers/2001/p_Par01.pdf) |

## Adopted references

- `7` [Fail Masterclass #9 - Subversion](https://www.youtube.com/watch?v=1giu6sMnAxY) (Chris Delay and Mark Morris, Introversion Software, 8 September 2021, video, 60 minutes; Developer; read as machine-made captions): the city generator of 2006 and 2007, a tower of 2009 and the bank level running on screen, and why the rooms couldn't be generated. **Start here.**
- `7` [It's all in your head, Part 6](https://forums.introversion.co.uk/viewtopic.php?t=40530) (Chris Delay, 18 May 2007; Developer): the city generator step by step. **Start here for the method.**
- `7` [It's all in your head, Part 12](https://forums.introversion.co.uk/viewtopic.php?t=41634) (Chris Delay, 23 December 2008; Developer): one system for city and buildings, which adds detail where it is wanted.
- `7` [Evolving 3D Buildings for the Prototype Video Game Subversion](http://ccg.doc.gold.ac.uk/wp-content/uploads/2016/10/martin_evogames10.pdf) (Andrew Martin, Andrew Lim, Simon Colton and Cameron Browne, Imperial College London, 2010, authors' copy; Analysis): how a building was written down, and an experiment in breeding buildings.
- `6` [It's all in your head, Part 4](https://forums.introversion.co.uk/viewtopic.php?t=40397) (Chris Delay, 15 January 2007; Developer): the streets' routine used for offices, and why the result didn't please.
- `6` [Introversion on Subversion and Prison Architect](https://www.youtube.com/watch?v=UyKtNERXtdU) (Chris Delay and Mark Morris, Rezzed, July 2012, video, 46 minutes; Developer; read as machine-made captions): a museum robbed on stage with one shot, and how a level editor became the next game.
- `6` [Introversion's Chris Delay on shifting from Subversion to Prison Architect](https://www.pcgamer.com/introversions-chris-delay-on-shifting-from-subversion-to-prison-architect-i-wanted-to-build-alcatraz/) (PC Gamer, 27 October 2011; Developer: interview): the end, ten days after it was announced.
- `6` [It's all in your head, Part 3](https://forums.introversion.co.uk/viewtopic.php?t=40383) (Chris Delay, 2 January 2007; Developer): the first roads after one week.
- `6` [It's all in your head, Part 13](https://forums.introversion.co.uk/viewtopic.php?t=41639) (Chris Delay, 3 January 2009; Developer): a sliding door made of motors and sensors, and what a player could do to it.
- `5` [Subversion tech demo (June 2010)](https://www.youtube.com/watch?v=q4uchwc8Aok) (Chris Delay at World of Love, London, video, 27 minutes, put online by a viewer; Developer; read as machine-made captions): the bank level played from start to end.
- `5` [First look at Subversion](https://www.gamesradar.com/first-look-at-subversion/) (GamesRadar, 9 April 2010; Developer: interview): what the city was for, and how guards were to react.
- `5` [Architects of Their Own Demise](https://rinsewashrepeat.wordpress.com/2012/07/08/architects-of-their-own-demise-introversion-talk-prison-architect-subversion-cancellation/) (Matt Parker, 8 July 2012; Observed): the talk of 2012, told by a visitor.
- `4` [Procedural Destruction and the Algorithmic Fiction of the City](https://bldgblog.com/2009/08/procedural-destruction-and-the-algorithmic-fiction-of-the-city/) (Jim Rossignol, BLDGBLOG, 28 August 2009; Developer: a few quotations): Delay on layers, and what a critic saw in them.

## How it works

The diary describes the city generator in May 2007, and later parts say what was added. The table follows the order of May 2007 and goes on with the inside. It shows the program as it was until January 2009.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Shape the ground.** A height map with a river. In May 2007 Delay painted it. Since December 2007 every step could run without a person | [Heightmaps](../../specific/terrain/README.md) | Developer (May and December 2007) | [Delay, part 6, May 2007](https://forums.introversion.co.uk/viewtopic.php?t=40530), [Delay, part 7, December 2007](https://forums.introversion.co.uk/viewtopic.php?t=40929) |
| 2 | **Say where people live.** A map of density. Dense places get the most roads and the highest buildings | [One map for all steps](../../specific/cities/README.md#CITY-2) | Developer (May 2007) | [Delay, part 6, May 2007](https://forums.introversion.co.uk/viewtopic.php?t=40530) |
| 3 | **Find the centres.** The program looks for the high points of that map | Peaks of a map | Developer (May 2007) | [Delay, part 6, May 2007](https://forums.introversion.co.uk/viewtopic.php?t=40530) |
| 4 | **Grow highways.** They read the ground, the density and the centres. Near a centre they form fairly strict patterns. They go round high hills if they can, follow a river as a coast road, and become a bridge where enough people live | [Major roads first](../../specific/cities/README.md#CITY-4) | Developer (May 2007) | [Delay, part 6, May 2007](https://forums.introversion.co.uk/viewtopic.php?t=40530) |
| 5 | **Grow streets.** Short local roads join each area to the nearest highway, in the centre as a grid | [Road growth](../../specific/cities/README.md#techniques) | Developer (May 2007) | [Delay, part 6, May 2007](https://forums.introversion.co.uk/viewtopic.php?t=40530) |
| 6 | **Find the blocks.** A block is a piece of land with roads all round it and none through it. The ground below it is flattened a little | [Blocks from roads](../../specific/cities/README.md#CITY-1) | Developer (May 2007) | [Delay, part 6, May 2007](https://forums.introversion.co.uk/viewtopic.php?t=40530) |
| 7 | **Cut plots.** In May 2007 this step was still missing. In 2021 Delay names it among the things that were added | [Lots](../../specific/cities/README.md#CITY-11) | Developer (May 2007, September 2021) | [Delay, part 6, May 2007](https://forums.introversion.co.uk/viewtopic.php?t=40530), [Delay and Morris, September 2021](https://www.youtube.com/watch?v=1giu6sMnAxY) |
| 8 | **Put up buildings.** First only boxes, sized by density. From January 2008 towers that grow narrower with height, "based on the traditional tapered Manhattan skyscraper", with windows | [Buildings from lots](../../specific/cities/README.md#CITY-13) | Developer (December 2007 to February 2008) | [Delay, part 7, December 2007](https://forums.introversion.co.uk/viewtopic.php?t=40929), [Delay, part 8, January 2008](https://forums.introversion.co.uk/viewtopic.php?t=41027), [Delay, part 9, February 2008](https://forums.introversion.co.uk/viewtopic.php?t=41061) |
| 9 | **Go on where detail is wanted.** All things in the world hang in one tree. The program looks for unfinished nodes, say a park with an outline and nothing in it. It searches its rules for one that fits, runs it, and hangs the results below: trees, a lake, paths. Each of these can be worked out later in the same way, and detail far from the camera can be dropped again | [From coarse to fine](../../general/grammars.md#GRAM-2) | Developer (December 2008) | [Delay, part 12, December 2008](https://forums.introversion.co.uk/viewtopic.php?t=41634) |
| 10 | **Fill a tower.** A click on a building builds its shell and its inside: floors, columns, a stairwell, a lift shaft | The same system, one size down | Developer (December 2008) | [Delay, part 12, December 2008](https://forums.introversion.co.uk/viewtopic.php?t=41634) |
| 11 | **Make things work.** Lifts and sliding doors aren't pictures. They consist of motors, sensors, emitters and a small computer with a script, joined by wires | Simulated machines | Developer (February 2008 to January 2009) | [Delay, part 9, February 2008](https://forums.introversion.co.uk/viewtopic.php?t=41061), [Delay, part 11, May 2008](https://forums.introversion.co.uk/viewtopic.php?t=41265), [Delay, part 13, January 2009](https://forums.introversion.co.uk/viewtopic.php?t=41639) |

Between steps 9 and 10 "the real magic has happened", Delay wrote in 2008: "the insides of the building now use the same Geometry Generator system as the city" ([Delay, part 12, December 2008](https://forums.introversion.co.uk/viewtopic.php?t=41634)). In 2021 Delay tells what this was meant to lead to. People in their offices would have looked out of the window on the generated skyline ([Delay and Morris, September 2021](https://www.youtube.com/watch?v=1giu6sMnAxY)).

### One routine, from the street to the office

The first roads needed one week and "a few incredibly simple rules". Small changes gave quite different towns. Roads that like to run north to south or east to west make a grid as in Manhattan. Roads that like to circle a centre make a star ([Delay, part 3, 2 January 2007](https://forums.introversion.co.uk/viewtopic.php?t=40383)).

Two weeks later Delay noticed that a floor plan is the same problem at another size. Streets enclose blocks as walls enclose rooms ([Delay, part 4, 15 January 2007](https://forums.introversion.co.uk/viewtopic.php?t=40397)).

| What is drawn | The lines are | What leads a line | What is searched for afterwards | Source |
| --- | --- | --- | --- | --- |
| A city | Streets | They reach towards the people, and often follow angles and patterns that hold for the whole city | Blocks | [Delay, part 4, 15 January 2007](https://forums.introversion.co.uk/viewtopic.php?t=40397) |
| A block | Borders of plots | They keep mostly to right angles with the streets nearby | Plots, one house on each | [Delay, part 4, 15 January 2007](https://forums.introversion.co.uk/viewtopic.php?t=40397) |
| An office floor | Walls | They divide the space "into manageable rooms" | Rooms | [Delay, part 4, 15 January 2007](https://forums.introversion.co.uk/viewtopic.php?t=40397) |

It was an elegant thought, and Delay already saw it reach "down to the desks and chairs within a room". But the same post says that the offices didn't look right, "since there is too much randomness" in them. The reason that Delay gives is worth remembering. Streets come from the habits of many people. Walls are placed by somebody with a purpose ([Delay, part 4, 15 January 2007](https://forums.introversion.co.uk/viewtopic.php?t=40397)).

Readers saw more in the pictures and the video. On the same day three of them missed corridors: people would have to walk from room to room. One added that the program put a door in the middle of the wall between any two neighbours. This reader also had a proposal. Don't cut the space at random. Give rooms with a purpose a place first, large offices at the corners and washrooms in the middle, let them grow until they touch, and lay corridors between them ([readers in the thread of part 4, 15 January 2007](https://forums.introversion.co.uk/viewtopic.php?t=40397)). The [cities page](../../specific/cities/README.md#CITY-14) tells how later programs plan houses in much the same way. Whether Delay tried it, we found no source for.

Three months later a second reason was found. Delay had tried to invent the way to store a building and the program that fills it at the same time, and each needed the other first. So the storage came first, with an editor, and with imported maps of Doom to test it ([Delay, part 5, April 2007](https://forums.introversion.co.uk/viewtopic.php?t=40480)). These maps brought up a problem that the plain test rooms hadn't: many see-through walls were drawn far too slowly ([Delay, part 5, April 2007](https://forums.introversion.co.uk/viewtopic.php?t=40480)).

The demo runs one such rule at three sizes, in a town of its own. As streets the lines reach every block. As walls, with a door between any two neighbours, they shut rooms in: only 30 of 100 tortoises get to the kitchen without crossing somebody else's room. Giving the rooms a use first doesn't change that, and corridors do.

<div class="demo" data-demo="nobody-walks-on-a-wall" data-step="3" data-steps="1-5" markdown>

[Interactive demo: nobody walks on a wall, steps 1 to 5](../../demos/nobody-walks-on-a-wall.html#step=3&steps=1-5)

</div>

### What is in the file of a building

Researchers of Imperial College London, where the studio had begun, wrote a tool for the program, and their paper says how a building was written down ([Martin et al., 2010](http://ccg.doc.gold.ac.uk/wp-content/uploads/2016/10/martin_evogames10.pdf), [Delay, part 6, May 2007](https://forums.introversion.co.uk/viewtopic.php?t=40530)). It was a text file that people can read. It has a base shape, such as a circle, a square, a rectangle or a list of corners. Then come commands that pull this shape upwards, turn it, or draw it in, so that walls lean. A building can also carry another file on top of it. So a round hall with a square tower is two files. The program reads them into a tree, and the tree becomes triangles ([Martin et al., 2010](http://ccg.doc.gold.ac.uk/wp-content/uploads/2016/10/martin_evogames10.pdf)).

A tree can be bred. The team made a tool in which one clicks on the buildings that one likes, and the next ones mix their parts. Ten people judged children beside their parents. Each of the 20 sheets showed two parents and 16 children ([Martin et al., 2010](http://ccg.doc.gold.ac.uk/wp-content/uploads/2016/10/martin_evogames10.pdf)).

- **Breeding works about half the time.** Around 50% of the children were found neither too close to their parents nor too far from them. Drawn by pure chance it was 31.9%, and 67.4% were too far ([Martin et al., 2010](http://ccg.doc.gold.ac.uk/wp-content/uploads/2016/10/martin_evogames10.pdf)).
- **Small steps did better.** For each kind of change, five changes for each child gave more good ones than twenty ([Martin et al., 2010](http://ccg.doc.gold.ac.uk/wp-content/uploads/2016/10/martin_evogames10.pdf)).
- **Nobody asked what a building is for.** The files describe the outer shape. Themes such as a company tower or a home were still to come ([Martin et al., 2010](http://ccg.doc.gold.ac.uk/wp-content/uploads/2016/10/martin_evogames10.pdf)).

This was an experiment, and the paper leaves open whether the tool would come into the game ([Martin et al., 2010](http://ccg.doc.gold.ac.uk/wp-content/uploads/2016/10/martin_evogames10.pdf)). In a second study the group bred the look of the city, by colours that somebody asks for ([Howlett et al., 2010](http://ccg.doc.gold.ac.uk/wp-content/uploads/2016/10/howlett_aisb10.pdf)).

## Where it stopped

| Part of the inside | How far it came | Evidence | Source |
| --- | --- | --- | --- |
| Floors, columns, stairs, lift shaft | Generated. Delay began with the lift shaft because it is "the simplest type of “room”": in the middle, and at the same place on each floor | Developer (February and December 2008) | [Delay, part 9, February 2008](https://forums.introversion.co.uk/viewtopic.php?t=41061), [Delay, part 12, December 2008](https://forums.introversion.co.uk/viewtopic.php?t=41634) |
| Rooms | Tried in January 2007, without corridors, and Delay didn't like the result. A later demo divided floors into rooms, too. We found neither in a level that was shown in play | Developer (January 2007, September 2021), Observed (January 2007) | [Delay, part 4, 15 January 2007](https://forums.introversion.co.uk/viewtopic.php?t=40397), [readers in the thread of part 4, 15 January 2007](https://forums.introversion.co.uk/viewtopic.php?t=40397), [Delay and Morris, September 2021](https://www.youtube.com/watch?v=1giu6sMnAxY) |
| Desks and chairs | An idea in 2007. In 2021 Delay still thinks that rules for them are possible: a desk, a chair at the desk, a computer on it. That would look like an office, and wouldn't be a place to play in | Developer (January 2007, September 2021) | [Delay, part 4, 15 January 2007](https://forums.introversion.co.uk/viewtopic.php?t=40397), [Delay and Morris, September 2021](https://www.youtube.com/watch?v=1giu6sMnAxY) |
| Lifts and doors as machines | They worked in a test house. In the generated tower some parts still stood "in crazy locations" | Developer (January 2009) | [Delay, part 13, January 2009](https://forums.introversion.co.uk/viewtopic.php?t=41639) |
| Cameras, alarms, wires, guards | In levels made by hand: an office floor, a bank, a museum with a diamond, a small prison | Developer (June 2010, July 2012, September 2021) | [Delay, World of Love, June 2010](https://www.youtube.com/watch?v=q4uchwc8Aok), [Delay and Morris, Rezzed, July 2012](https://www.youtube.com/watch?v=UyKtNERXtdU), [Delay and Morris, September 2021](https://www.youtube.com/watch?v=1giu6sMnAxY) |

The turn came early. In May 2008 Delay wrote that "you can’t really beat hand-made locations". The important places would nearly all be made by hand, and generated ones would fill the space around them ([Delay, part 11, May 2008](https://forums.introversion.co.uk/viewtopic.php?t=41265)). By the account of 2021 the studio gave up on useful generated interiors around 2009 and began to build levels ([Delay and Morris, September 2021](https://www.youtube.com/watch?v=1giu6sMnAxY)). The city stayed as the map on which a player would choose the next target ([GamesRadar, April 2010](https://www.gamesradar.com/first-look-at-subversion/)).

**The paper had said it.** Parish and Müller wrote in 2001 about their own buildings that their use "can not be represented using only these simple rules". They called it a limit of the system ([Parish and Müller, 2001](https://cgl.ethz.ch/Downloads/Publications/Papers/2001/p_Par01.pdf)). In 2021 Delay remembers the paper as mostly about roads, and plots and buildings as additions of Introversion ([Delay and Morris, September 2021](https://www.youtube.com/watch?v=1giu6sMnAxY)). The paper has both of them, too ([Parish and Müller, 2001](https://cgl.ethz.ch/Downloads/Publications/Papers/2001/p_Par01.pdf)). What it doesn't have is an inside.

## What does it cost to build a city?

| When | What it made | How long, how much | Source |
| --- | --- | --- | --- |
| 2001, the paper | About 13,000 buildings of Manhattan, simple blocks with pictures on them | Streets in less than ten seconds, plots and buildings in about ten minutes | [Parish and Müller, 2001](https://cgl.ethz.ch/Downloads/Publications/Papers/2001/p_Par01.pdf) |
| May 2007 | Two square kilometres | About two minutes | [Delay, part 6, May 2007](https://forums.introversion.co.uk/viewtopic.php?t=40530) |
| December 2007 | A "10Km square area", more than 30,000 buildings, all of them boxes | "a minute or two", sometimes several. Whether ten square kilometres are meant or ten by ten, the post doesn't say | [Delay, part 7, December 2007](https://forums.introversion.co.uk/viewtopic.php?t=40929) |
| January 2008 | 30,000 to 50,000 buildings with façades | Almost 700,000 polygons in each picture, which brought a good computer to its knees | [Delay, part 8, January 2008](https://forums.introversion.co.uk/viewtopic.php?t=41027) |
| December 2008 | More than a million polygons, on two processor cores while the city is already on screen | Up to 10,000 polygons a second, so a couple of minutes | [Delay, part 12, December 2008](https://forums.introversion.co.uk/viewtopic.php?t=41634) |

Now the insides. If one tower needs a thousand polygons for floors, stairs and doors, at Delay's speed it is there in a tenth of a second. All 50,000 buildings would take 83 minutes. With ten thousand polygons each, one takes a second and all take 14 hours (our own sum; the speed is from [Delay, part 12, December 2008](https://forums.introversion.co.uk/viewtopic.php?t=41634), the size of an inside is our guess). A thief needs one building at a time. So building on a click was right by a factor of 50,000, and the cost of computing wasn't what stopped the insides.

What it cost in people's time is another matter. The bank took Delay about three months, for "one little level" ([Delay and Morris, September 2021](https://www.youtube.com/watch?v=1giu6sMnAxY)). With a hand like that, a city of 50,000 buildings is out of the question, and so is a long campaign.

## Why there was no game

The reasons change with the years. This table shows who said what when.

| When | What was said | Source |
| --- | --- | --- |
| January 2008 | Some in the studio, Morris above all, are "nervous there is no game to show". Delay can see the game clearly, only far away | [Delay, part 8, January 2008](https://forums.introversion.co.uk/viewtopic.php?t=41027) |
| January 2009 | Delay explains why a door needs real sensors: if the parts are true, players will find ways in that nobody planned | [Delay, part 13, January 2009](https://forums.introversion.co.uk/viewtopic.php?t=41639) |
| October 2011 | "We couldn't even remember what sort of game it was supposed to be anymore." Never again so much technology without "a solid core game in place first" | [PC Gamer, 17 October 2011](https://www.pcgamer.com/introversion-submitting-new-game-to-igf-subversion-on-hold/) |
| October 2011 | The studio had hoped "that a game would emerge" from a good enough simulation, and so had kept adding to it | [PC Gamer, 27 October 2011](https://www.pcgamer.com/introversions-chris-delay-on-shifting-from-subversion-to-prison-architect-i-wanted-to-build-alcatraz/) |
| July 2012 | Months of work on guards and alarms are "very very bypassable". On stage Delay shoots the one guard, turns the lasers off at two boxes and takes the diamond. A visitor puts it at about 30 seconds | [Delay and Morris, Rezzed, July 2012](https://www.youtube.com/watch?v=UyKtNERXtdU), [Parker, July 2012](https://rinsewashrepeat.wordpress.com/2012/07/08/architects-of-their-own-demise-introversion-talk-prison-architect-subversion-cancellation/) |
| September 2021 | A place can be generated to look real, or be planned as a level, with a safe start and a hard end. Both at once: "I think it was unsolvable" | [Delay and Morris, September 2021](https://www.youtube.com/watch?v=1giu6sMnAxY) |

These don't exclude each other. But they aim at different things, and it helps to keep them apart.

- **No core game** has nothing to do with generating. The hand-made bank had the same gap. After three weeks the first version of Prison Architect, with hardly any technology, had what Subversion had looked for in about two years ([Delay and Morris, Rezzed, July 2012](https://www.youtube.com/watch?v=UyKtNERXtdU)). That is the subject of [`TAX-24`](../../general/taxonomy.md#TAX-24).
- **Too easy to pass** doesn't either. The museum was made by hand. If one gun opens everything, the rest of the work isn't seen. Delay could have taken the guns away, but that felt like taking something from players only to make the level work ([Delay and Morris, Rezzed, July 2012](https://www.youtube.com/watch?v=UyKtNERXtdU)).
- **Rooms that nobody planned** is the only reason that is about the generator. We test a part of it [below](#can-an-office-also-be-a-fortress).

**True machines ask for perfect plans.** Delay gives one more reason in 2021, and it's the one that a maker of generators should note. If the cameras hang on real wires, "one incorrectly wired cable" in the camera room can stop the whole level ([Delay and Morris, September 2021](https://www.youtube.com/watch?v=1giu6sMnAxY)). How strict is that? Say a level has 200 connections, and a program gets each one right 99 times out of 100. Then 13 of 100 levels work. For 95 of 100 each connection must be right 99.97% of the time (our own sum, for faults that fall by chance). The richer the simulation, the less a generator may err.

## Can an office also be a fortress?

An office floor is believable if people can get to their desks. A floor is good for a heist if several locks lie between the street and the prize. Delay found it "basically impossible" to square a place that looks real with one that plays well ([Delay and Morris, September 2021](https://www.youtube.com/watch?v=1giu6sMnAxY)). For furniture, people and stories we can't test that. For the plan we can.

**The toy.** A floor of 48 by 30 metres is cut in two, and each part again, until no room is larger than 40 square metres. Delay's routine of 2007 let walls grow and looked for the rooms afterwards ([Delay, part 4, 15 January 2007](https://forums.introversion.co.uk/viewtopic.php?t=40397)). Cutting is simpler, and gives a plan of the same kind: walls that divide the space, set by chance. The first cuts can leave a corridor instead of a wall. We drew 100,000 floors for each row.

First the doors, on a floor without corridors as in 2007. By a reader's account of that year's pictures, any two neighbouring rooms had a door between them ([readers in the thread of part 4, 15 January 2007](https://forums.introversion.co.uk/viewtopic.php?t=40397)). We compare this with two rules that need fewer doors.

| Rule for the doors | Rooms that can't be reached | Rooms that one reaches only through somebody else's room | Doors before the farthest room, on average | Source |
| --- | --- | --- | --- | --- |
| Each room gets one door, anywhere in its walls | 82% | 13% | 5 | our own model, plan after [Delay, part 4, 15 January 2007](https://forums.introversion.co.uk/viewtopic.php?t=40397) |
| One door in every cut | 0% | 95% | 21 | our own model, plan after [Delay, part 4, 15 January 2007](https://forums.introversion.co.uk/viewtopic.php?t=40397) |
| A door between any two neighbours, as readers saw in 2007. No rule can give shorter ways | 0% | 91% | 9 | our own model, plan after [Delay, part 4, 15 January 2007](https://forums.introversion.co.uk/viewtopic.php?t=40397), doors after [readers in the thread of part 4, 15 January 2007](https://forums.introversion.co.uk/viewtopic.php?t=40397) |

- **One door each isn't enough.** Rooms pair up, and the pairs are cut off from the rest. If the door belongs to the cut and not to the room, everything can be reached, always. The reason is simple: each cut joins the two halves that it makes. Dungeons made by splitting are joined like this, too (our own model, plan after [Delay, part 4, 15 January 2007](https://forums.introversion.co.uk/viewtopic.php?t=40397); [PCG book, chapter 3](https://www.pcgbook.com/chapter03.pdf)).
- **Walls alone make no office.** Even with a door in every wall nine out of ten people walk through another room to get to theirs. So better doors wouldn't have helped the offices of 2007. They needed corridors (our own model, plan after [Delay, part 4, 15 January 2007](https://forums.introversion.co.uk/viewtopic.php?t=40397), doors after [readers in the thread of part 4, 15 January 2007](https://forums.introversion.co.uk/viewtopic.php?t=40397)).

Now corridors. Each room keeps only one door, the one with the shortest way out. Then we ask for three locks in a row before the prize, and nobody's room on the way.

| Corridors | Share of the floor | Rooms reached only through somebody else's room | Extra doors for three locks in a row | Walls between the street and the best prize | Source |
| --- | --- | --- | --- | --- | --- |
| One, along the building | 7% | 62% | 2 | 2 | our own model, plan after [Delay, part 4, 15 January 2007](https://forums.introversion.co.uk/viewtopic.php?t=40397) |
| With side corridors in both halves | 11% | 47% | 2 | 2 | our own model, plan after [Delay, part 4, 15 January 2007](https://forums.introversion.co.uk/viewtopic.php?t=40397) |
| Once more in every part | 18% | 19% | 2 | 2 | our own model, plan after [Delay, part 4, 15 January 2007](https://forums.introversion.co.uk/viewtopic.php?t=40397) |
| And once more, now in rings | 30% | 2% | 4.4 | 2 | our own model, plan after [Delay, part 4, 15 January 2007](https://forums.introversion.co.uk/viewtopic.php?t=40397) |

- **The better the office, the worse the fortress.** With enough corridors nearly every room opens onto one. So each is a single lock away from the public. Before we add doors, no room in this table has more than one lock before it, unless the way leads through other rooms (our own model, plan after [Delay, part 4, 15 January 2007](https://forums.introversion.co.uk/viewtopic.php?t=40397)).
- **But the repair is cheap.** Draw two lines across the building and hang a door wherever a corridor crosses them. That makes an open part, a part for staff and a part behind that. On every one of the 400,000 floors this gave at least one room behind three locks, and nobody had to walk through more rooms than before (our own model, plan after [Delay, part 4, 15 January 2007](https://forums.introversion.co.uk/viewtopic.php?t=40397)).
- **Rings cost more doors and give a choice.** In the last row corridors mostly join in rings, and each line is crossed in 2.2 places on average. Leave a single one of these doors out, and on nine floors of ten nothing lies behind three locks any more. Close them all, and a thief can choose where to try ([`DUNG-7`](../../specific/dungeons/README.md#DUNG-7); our own model, plan after [Delay, part 4, 15 January 2007](https://forums.introversion.co.uk/viewtopic.php?t=40397)).
- **Explosives undo it.** Whoever can blow a hole needs to pass two walls, however many locks there are. In 2011 Delay expected that most players would break their friend out of the prison with a hole in the wall. On stage in 2012 it took a drill and two locks ([PC Gamer, 27 October 2011](https://www.pcgamer.com/introversions-chris-delay-on-shifting-from-subversion-to-prison-architect-i-wanted-to-build-alcatraz/), [Delay and Morris, Rezzed, July 2012](https://www.youtube.com/watch?v=UyKtNERXtdU)). That can't be mended in the plan. It has to be decided in the rules of the game.

**What this can't say.** The toy has no desks, no wires, no guards and one floor. It shows that zones with locks can be put on a believable plan after the fact, not that the result is a good level. The bank had more than locks: queues, tellers, a reason for each room. "There's a human design to this space", as Delay says in 2021 ([Delay and Morris, September 2021](https://www.youtube.com/watch?v=1giu6sMnAxY)).

**Settings.** All lengths are whole metres. The first cut runs along the building, all others across the longer side of the part (at equal sides a coin decides). A part of 40 square metres or less is a room. The place of a cut is drawn evenly between one third and two thirds of what is left to share, at least 3 metres from both ends. Cuts at the first one, two, three or four levels leave a corridor 2 metres wide, and the others a wall. Corridors that touch are open to each other. The entrance is at the left end of the first corridor. Without corridors it's in the room above the left end of the first wall, and this room counts as a lobby. "One door each" draws the place evenly from all metres of a room's inner walls. In the second table each room has one door, to a neighbour from which the way out passes the fewest rooms, drawn among equal ones and at a drawn metre of the shared wall. The two lines stand at one third and two thirds of the length. Each may move by up to 4 metres to where corridors cross it on the fewest metres. Doors at a crossing count once for each corridor. The entrance of the house counts as no lock, but as the first of the two walls. The best prize is the room behind three locks with the most walls between it and the street, on the way through the fewest walls. A second program, written apart from the first, gave the same shares within half a point on 3,000 floors for each row. So did a third, written for a last check from this text alone, on 20,000 floors. We also changed the size of the floor (30 by 20, 60 by 40), of the largest room (25, 80 square metres), the width of the corridors (1, 3 metres) and the place of the cuts (anywhere). The numbers move: with small rooms on a large floor 41% still pass through another room at three levels of corridors. The picture stays. Without corridors it is always more than 60%. Three locks always cost 2 to 5 extra doors on average. Only on the smallest floor with the largest rooms, about eight in all, one or two floors in a hundred had no room behind three locks.

The demo turns the question round: how many doors let a thief choose between two ways? With two corridors none of its floors has a second way. Two new doors in the best walls are enough on 59 of 100, and three on 97. Its last steps have the saw, against which no door helps, and a floor to try.

<div class="demo" data-demo="nobody-walks-on-a-wall" data-step="7" data-steps="6-10" markdown>

[Interactive demo: nobody walks on a wall, steps 6 to 10](../../demos/nobody-walks-on-a-wall.html#step=7&steps=6-10)

</div>

## How others solved it

Four released games send thieves or detectives into generated buildings. None of them generates all of it from nothing. Each gave up a different part of what Subversion wanted (the comparison is ours).

| Game | What people make | What the program does | What was given up | Source |
| --- | --- | --- | --- | --- |
| [Invisible, Inc.](../invisible-inc/README.md) (2015) | Special rooms, rules of play | A maze of blocks, doors, locks only where a good way remains, guards kept apart | Rooms that are good by themselves. The whole floor is the puzzle | [Lantz, GDC 2015](https://www.youtube.com/watch?v=-8ZkIKPIDdY) |
| [Heat Signature](../heat-signature/README.md) (2017) | Tools, guards, conditions | A chain of plain areas, each with a key, guards and a locked door | Interesting plans. The tools make the difference | [Francis, 2023](https://www.youtube.com/watch?v=3vSCncV5hkI) |
| [Shadows of Doubt](../shadows-of-doubt/README.md) (early access 2023) | Floor plans, divided into flats and offices | The rooms in each of them | Floor plans from nothing | [Jefferies, DevBlog 13, 2019](https://colepowered.com/shadows-of-doubt-devblog-13-creating-procedural-interiors/) |
| [Monaco 2](../monaco-2/README.md) (2025) | Every room | Joins the rooms, region by region | New rooms. The same ones come back in other buildings | [Schatz, dev log 2, June 2022](https://www.youtube.com/watch?v=yLRqsAjL-dk) |

So "unsolvable" was too strong as a word for the whole problem, and right for the version that Delay had set: everything true to life, everything from the program, and a designed level besides (our reading).

## What lives on

- **The editor.** To build the prison level faster, Delay made a tool for drawing rooms on a grid. It was more fun than the level. In Prison Architect the way to draw a building is "exactly the same" ([Delay and Morris, Rezzed, July 2012](https://www.youtube.com/watch?v=UyKtNERXtdU), [PC Gamer, 27 October 2011](https://www.pcgamer.com/introversions-chris-delay-on-shifting-from-subversion-to-prison-architect-i-wanted-to-build-alcatraz/)).
- **The people.** The routines for guards and bank customers went into the new game. In a prison they get used, because nobody can shoot past them ([Delay and Morris, Rezzed, July 2012](https://www.youtube.com/watch?v=UyKtNERXtdU)).
- **The grid.** Subversion's rooms could have any angle, and a grid had to be laid over them to find out where people can walk. The two didn't fit well. Prison Architect uses the grid for the whole world ([Delay and Morris, September 2021](https://www.youtube.com/watch?v=1giu6sMnAxY)).
- **Not the city.** The idea for Prison Architect "didn't have any procedural generation". The world is empty at the start, and the players build the content ([Delay and Morris, September 2021](https://www.youtube.com/watch?v=1giu6sMnAxY)).
- **Other people's cities.** The author of an explanation of growing roads that our page on [cities](../../specific/cities/README.md) uses wanted to write a generator after seeing Subversion's ([tmwhere, Procedural City Generation](https://www.tmwhere.com/city_generation.html)). AdvertCity's cities are now and then compared with Subversion's, and its makers wrote down how the two differ ([VoxelStorm, June 2015](http://voxelstorm.com/devblog/procedural-city-generation-in-advertcity/)).

What we found no source for: how many streets or plots failed a test, and whether there were tests; how plots without a street were treated; whether a generated floor ever got corridors, or was ever played; and what Delay tried between 2009 and 2010, which the parts of the diary that we couldn't read may tell.

## Versions

| When | What changed | What became of it | Source |
| --- | --- | --- | --- |
| July to December 2002 | A first prototype, without a generated city | Laid aside for Darwinia | [Delay, part 2, December 2006](https://forums.introversion.co.uk/viewtopic.php?t=40368), [Delay and Morris, Rezzed, July 2012](https://www.youtube.com/watch?v=UyKtNERXtdU) |
| January 2007 | Roads from a few rules, after one week | Written again properly by May | [Delay, part 3, 2 January 2007](https://forums.introversion.co.uk/viewtopic.php?t=40383), [Delay, part 6, May 2007](https://forums.introversion.co.uk/viewtopic.php?t=40530) |
| January 2007 | Offices with the routine for roads | They had no corridors, and didn't look like offices | [Delay, part 4, 15 January 2007](https://forums.introversion.co.uk/viewtopic.php?t=40397), [readers in the thread of part 4, 15 January 2007](https://forums.introversion.co.uk/viewtopic.php?t=40397) |
| April 2007 | A format for buildings, an editor, Doom's maps as a test | A place to work on rooms, too slow to draw many walls | [Delay, part 5, April 2007](https://forums.introversion.co.uk/viewtopic.php?t=40480) |
| May 2007 | The whole city, shown live to about 150 students | Lots and façades still missing | [Delay, part 6, May 2007](https://forums.introversion.co.uk/viewtopic.php?t=40530) |
| December 2007 | Each step runs by itself. More than 30,000 buildings | Good from far away, "rows and rows of blank buildings" in the street | [Delay, part 7, December 2007](https://forums.introversion.co.uk/viewtopic.php?t=40929) |
| February 2008 | A lift as a machine of buttons, sensors, doors and a computer | Taken out, and put back in January 2009 | [Delay, part 9, February 2008](https://forums.introversion.co.uk/viewtopic.php?t=41061), [Delay, part 12, December 2008](https://forums.introversion.co.uk/viewtopic.php?t=41634), [Delay, part 13, January 2009](https://forums.introversion.co.uk/viewtopic.php?t=41639) |
| March 2008 | Buildings from squares, large and small, so that anyone can edit them and walls can break | Dropped in May: a world of blocks. The idea comes back in the prison editor (our link) | [Delay, part 10, March 2008](https://forums.introversion.co.uk/viewtopic.php?t=41163), [Delay, part 11, May 2008](https://forums.introversion.co.uk/viewtopic.php?t=41265), [Delay and Morris, Rezzed, July 2012](https://www.youtube.com/watch?v=UyKtNERXtdU) |
| December 2008 | One system for city and inside, with detail on demand | Used in the towers that Delay shows in 2021 in a version of 2009 | [Delay, part 12, December 2008](https://forums.introversion.co.uk/viewtopic.php?t=41634), [Delay and Morris, September 2021](https://www.youtube.com/watch?v=1giu6sMnAxY) |
| 2010 | The bank, by hand, shown in London in June | The level that worked best | [Delay, World of Love, June 2010](https://www.youtube.com/watch?v=q4uchwc8Aok), [Delay and Morris, September 2021](https://www.youtube.com/watch?v=1giu6sMnAxY) |
| August 2010 | The idea for Prison Architect, on a trip to Alcatraz | Released instead | [PC Gamer, 17 October 2011](https://www.pcgamer.com/introversion-submitting-new-game-to-igf-subversion-on-hold/), [Delay and Morris, Rezzed, July 2012](https://www.youtube.com/watch?v=UyKtNERXtdU) |
| October 2011 | Subversion on hold | "Certainly the game we've talked about in our blog will never be released" | [PC Gamer, 17 October 2011](https://www.pcgamer.com/introversion-submitting-new-game-to-igf-subversion-on-hold/), [PC Gamer, 27 October 2011](https://www.pcgamer.com/introversions-chris-delay-on-shifting-from-subversion-to-prison-architect-i-wanted-to-build-alcatraz/) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Look for the game with the smallest version that can hold one. Two years of simulation hadn't shown it, three weeks of clicking walls had | [`TAX-24`](../../general/taxonomy.md#TAX-24) | [Delay and Morris, Rezzed, July 2012](https://www.youtube.com/watch?v=UyKtNERXtdU), [PC Gamer, 27 October 2011](https://www.pcgamer.com/introversions-chris-delay-on-shifting-from-subversion-to-prison-architect-i-wanted-to-build-alcatraz/) |
| Ask of each size who made the original. Habits of many people can be drawn with a few rules and chance. What somebody planned needs its purpose first, then the walls | [`CITY-14`](../../specific/cities/README.md#CITY-14), [`CITY-1`](../../specific/cities/README.md#CITY-1) | [Delay, part 4, 15 January 2007](https://forums.introversion.co.uk/viewtopic.php?t=40397), [Delay and Morris, September 2021](https://www.youtube.com/watch?v=1giu6sMnAxY) |
| Decide how a thing is stored before you write the program that fills it, and test the storage with real content from elsewhere | [`TAX-92`](../../general/taxonomy.md#TAX-92) (compare) | [Delay, part 5, April 2007](https://forums.introversion.co.uk/viewtopic.php?t=40480) |
| Put the door in the cut, not in the room. Then every room can be reached without a test | [`DUNG-1`](../../specific/dungeons/README.md#DUNG-1) | our own model, plan after [Delay, part 4, 15 January 2007](https://forums.introversion.co.uk/viewtopic.php?t=40397) |
| Security can come after the plan: a few lines across the floor, and a door at every crossing. Count the crossings: one without a door opens the whole wing | [`DUNG-6`](../../specific/dungeons/README.md#DUNG-6), [`DUNG-7`](../../specific/dungeons/README.md#DUNG-7) | our own model, problem after [Delay and Morris, September 2021](https://www.youtube.com/watch?v=1giu6sMnAxY) |
| Find the cheapest way through a level before you build the clever ones. What the cheapest way skips, most players won't see | [`PUZZ-2`](../../specific/puzzles/README.md#PUZZ-2), [`DESIGN-42`](../../specific/game-design/README.md#DESIGN-42) | [Delay and Morris, Rezzed, July 2012](https://www.youtube.com/watch?v=UyKtNERXtdU), [Parker, July 2012](https://rinsewashrepeat.wordpress.com/2012/07/08/architects-of-their-own-demise-introversion-talk-prison-architect-subversion-cancellation/) |
| Every part that is simulated must also be generated without a fault. Simulate what players touch, and fake the rest | [`SIM-8`](../../general/simulation.md#SIM-8) | [Delay and Morris, September 2021](https://www.youtube.com/watch?v=1giu6sMnAxY), [Delay, part 13, January 2009](https://forums.introversion.co.uk/viewtopic.php?t=41639) |
| Work out the inside of a place when somebody goes there | [`TAX-98`](../../general/taxonomy.md#TAX-98), [`CHAR-4`](../../specific/characters/README.md#CHAR-4) | [Delay, part 12, December 2008](https://forums.introversion.co.uk/viewtopic.php?t=41634) |
| Watch what you do for fun while you should be doing something else. It may be the game | [Game design](../../specific/game-design/README.md): no rule yet | [Delay and Morris, Rezzed, July 2012](https://www.youtube.com/watch?v=UyKtNERXtdU), [PC Gamer, 27 October 2011](https://www.pcgamer.com/introversions-chris-delay-on-shifting-from-subversion-to-prison-architect-i-wanted-to-build-alcatraz/) |

## Tutorials and further reading

- `6` [Procedural City Generation](https://www.tmwhere.com/city_generation.html) (Tobias Mansfield-Williams; Analysis): the paper's road growth in plain words and with code, written after seeing Subversion.
- `5` [Evolving Pixel Shaders for the Prototype Video Game Subversion](http://ccg.doc.gold.ac.uk/wp-content/uploads/2016/10/howlett_aisb10.pdf) (Andrew Howlett, Simon Colton and Cameron Browne, 2010, authors' copy; Analysis): breeding the look of the generated city.
- `4` [Procedural City Generation in AdvertCity](http://voxelstorm.com/devblog/procedural-city-generation-in-advertcity/) (VoxelStorm, 8 June 2015; Developer of another game): what a later maker took from the same paper, and what not.
