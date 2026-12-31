# Structure Synth: 3D shapes from a few rules that call themselves

Structure Synth isn't a game but a free program for Windows, Mac and Linux that builds 3D shapes from a short script. A rule in the script places boxes, spheres and other rules, each moved, turned, scaled and coloured. A rule may call itself, and it may have several definitions, of which one is drawn by lot. Mikael Hvidtfeldt Christensen wrote it from July 2007 to November 2010 ([Structure Synth, home page](https://structuresynth.sourceforge.net/index.php), [Structure Synth, changelog](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/changelog.txt)).

Anyone who grows trees, ruins or ornaments in 3D from rules meets the same questions. Which ending gives results of an even size? What is left if a limit cuts the work short? Does a seed still give the same shape in ten years? The program's code, its author's posts and its users' questions answer some of them, and we counted the rest. In short:

- **The usual limits don't give an even size.** With a limit on depth, the largest tenth of the seeds has over twelve times as many boxes as the smallest tenth. A limit on the number of *forks* on each path brings that down to 1.4 times ([our model](#which-ending-gives-an-even-size)).
- **A limit on the number of objects is looser than it sounds.** The program checks it only between two rounds, and calls that are still waiting count, too. A sponge of 8,000 boxes with a limit of 8,000 would come out empty (our reading of [Builder.cpp](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/StructureSynth/Model/Builder.cpp)).
- **Round by round isn't from coarse to fine.** If a shape is broken off after a quarter of its boxes, that order leaves no more of it than work by lot. Largest first leaves clearly more, if parts shrink as they grow out ([our model](#what-does-a-cut-leave)).
- **One seed, two shapes.** Since 2022 the copy that MeshLab builds in draws its random numbers in another way, so old seeds give new shapes (our reading of [Random.h in the copy for MeshLab](https://github.com/alemuntoni/StructureSynth/blob/e64dd6ccbb28cf8dd836e15e4f83419e3a13dfef/SyntopiaCore/Math/Random.h) and [MeshLab, ssynth.cmake](https://github.com/cnr-isti-vclab/meshlab/blob/71e7b0b53cd98f520f84cb17b31bac6f1ef947cc/src/external/ssynth.cmake)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

**A note on evidence.** What the program does comes from the author's reference, posts and paper, and from the source code of version 1.5.0, read as text (Developer). SourceForge closes its code pages to programs like ours. So we read the public copy that Alessandro Muntoni keeps for MeshLab, in its first state of 2022, before any change ([StructureSynth, README of the copy](https://github.com/alemuntoni/StructureSynth/blob/e64dd6ccbb28cf8dd836e15e4f83419e3a13dfef/README.md)). We didn't run the program. *Our reading*, *our count* and *our model* mark [this page's own work](#how-our-numbers-were-made).

Related pages: [Context Free](../context-free/README.md) is the 2D program from which this one descends. [Sapling Tree Gen](../sapling-tree-gen/README.md) and [SpeedTree](../speedtree/README.md) grow trees level by level. [Evolved Virtual Creatures](../evolved-virtual-creatures/README.md) builds bodies from a graph that points to itself.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Mikael Hvidtfeldt Christensen. First code 10 July 2007, version 0.5.0 on 21 September 2007, last version 1.5.0 in November 2010 (Developer) | [Structure Synth, home page](https://structuresynth.sourceforge.net/index.php) |
| Generates | Boxes, spheres, grids, lines, dots, triangles and strips of mesh in space. In the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers) that's game bits (our sorting; Developer) | [Structure Synth, reference](https://structuresynth.sourceforge.net/reference.php) |
| When | When somebody presses "play", in a desktop program with an editor and a 3D view (Developer) | [Christensen, Scripting, 2010](https://blog.hvidtfeldts.net/index.php/2010/11/scripting-in-structure-synth/) |
| Seed | A whole number from 1 to 32,768. By default each new build takes the next one (Developer) | [MainWindow.cpp](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/StructureSynth/GUI/MainWindow.cpp) |
| Approach | Constructive ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes)): a [grammar with weights](../../general/grammars.md) is expanded once, and nothing judges the result (our reading; Developer) | [Builder.cpp](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/StructureSynth/Model/Builder.cpp) |
| Licence | GPL, and since April 2009 also LGPL, which lets closed programs use it (Developer) | [Christensen, 0.9.5, 2009](https://blog.hvidtfeldts.net/index.php/2009/04/structure-synth-095-haiku-released/), [LICENSE.README](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/LICENSE.README) |

## Adopted references

- `7` [Structure Synth, reference](https://structuresynth.sourceforge.net/reference.php) (Christensen, 2010; Developer): the whole language on one page, with a list of what differs from Context Free. **Start here.**
- `6` [Structural Synthesis using a Context Free Design Grammar Approach](https://hvidtfeldts.net/Structure-Synth-GA2009.pdf) (Mikael Hvidtfeldt Christensen, 2009; Developer): where the idea comes from, how the rules are worked off, and why a limited language can be worth it.
- `6` [Grammars for Generative Art (Part II)](https://blog.hvidtfeldts.net/index.php/2008/12/grammars-for-generative-art-part-ii/) (Christensen, 2008; Developer): L-systems, Context Free and this program side by side.
- `6` [Random Colors, Color Pools, and Dual Mersenne Twister Goodness](https://blog.hvidtfeldts.net/index.php/2009/04/random-colors-color-pools-and-dual-mersenne-twister-goodness/) (Christensen, 2009; Developer): why shapes and colours got a row of random numbers each.
- `6` [Builder.cpp](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/StructureSynth/Model/Builder.cpp) (Christensen, 2010; Developer: source code): the loop that builds a shape, in both orders, with every way to end.
- `5` [Creating a Raytracer for Structure Synth (Part II)](https://blog.hvidtfeldts.net/index.php/2010/12/creating-a-raytracer-for-structure-synth-part-ii/) (Christensen, 2010; Developer): what was tried and dropped on the way to soft shadows, and why an even grid suits such shapes badly.
- `5` [Structure Synth, changelog](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/changelog.txt) (Christensen, 2007 to 2010; Developer): dated notes on 40 months of work, with hours.
- `5` [Printing the unprintable](https://myplasticfuture.com/2013/11/24/printing-the-unprintable/) (g.wygonik, 2013; Observed): the long way from a script to a candle holder that one can touch.

## How a script becomes a shape

The steps follow version 1.5.0 in the order in which the code runs.

The demo builds up such a script line by line: a rule that calls itself, moves that count from the last box, copies, chance, and limits. In step 3 one degree more turns a ring into something else, and in step 8 the limit leaves nothing at all.

<div class="demo" data-demo="three-lines-become-a-sculpture" data-step="5" data-steps="1-9" markdown>

[Interactive demo: Three lines become a sculpture, steps 1 to 9](../../demos/three-lines-become-a-sculpture.html#step=5&steps=1-9)

</div>

| Step | What happens | Evidence | Source |
| --- | --- | --- | --- |
| 1 | **Replace text.** Named numbers are put in for their names. `random[1,3]` becomes one number, once, before anything is built | Developer | [Preprocessor.cpp](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/StructureSynth/Parser/Preprocessor.cpp), [Christensen, 1.5.0, 2010](https://blog.hvidtfeldts.net/index.php/2010/11/structure-synth-1-5-0-hinxton-released/) |
| 2 | **Read the rules.** Definitions with the same name become one rule with several ways to go on. Everything outside a rule becomes a hidden first rule | Developer | [RuleSet.cpp](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/StructureSynth/Model/RuleSet.cpp), [Christensen, paper, 2009](https://hvidtfeldts.net/Structure-Synth-GA2009.pdf) |
| 3 | **Start a list of waiting calls** with that first rule. Each call carries a state: a 4 × 4 matrix for place, turn and size, a colour, and counters for rules with a limit of their own | Developer | [State.h](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/StructureSynth/Model/State.h), [Builder.cpp](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/StructureSynth/Model/Builder.cpp) |
| 4 | **Work in rounds.** All calls of the list are worked off in order. What they call goes on the list for the next round | Developer | [Builder.cpp](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/StructureSynth/Model/Builder.cpp) |
| 5 | **Draw a definition.** If a rule has several, the weights are added up and one number picks. Without a weight, a definition counts 1 | Developer | [AmbiguousRule.cpp](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/StructureSynth/Model/AmbiguousRule.cpp), [Structure Synth, reference](https://structuresynth.sourceforge.net/reference.php) |
| 6 | **Look whether the rule has retired.** `maxdepth` on a rule counts how often it was used on the way from the start to this call. Once it's used up, the path ends, or a rule named for this purpose steps in | Developer | [CustomRule.cpp](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/StructureSynth/Model/CustomRule.cpp) |
| 7 | **Place the parts.** Each line of the rule starts again from the state of the call, not from the line before. `10 * { x 2 }` makes ten calls, each a step further. Three such loops in a row fill a cube with 1,000 boxes | Developer | [Action.cpp](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/StructureSynth/Model/Action.cpp), [Structure Synth, tutorial](https://structuresynth.sourceforge.net/learn.php) |
| 8 | **Multiply.** Moves, turns and scalings are multiplied onto the matrix, always in the local frame. Turns and scalings are about the centre of the box. So a step of 1 is one box wide, however small the box has become | Developer | [Transformation.cpp](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/StructureSynth/Model/Transformation.cpp), [Structure Synth, reference](https://structuresynth.sourceforge.net/reference.php) |
| 9 | **Colour.** Hue is added and goes round the circle. Saturation, brightness and opacity are multiplied and stay between 0 and 1. `color random` draws from a pool: any hue, any mix, any grey, a list, or the pixels of a picture | Developer | [Transformation.cpp](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/StructureSynth/Model/Transformation.cpp), [Structure Synth, reference](https://structuresynth.sourceforge.net/reference.php) |
| 10 | **Stop** when the list is empty or a limit is reached (next section) | Developer | [Builder.cpp](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/StructureSynth/Model/Builder.cpp) |
| 11 | **Hand over** every box and sphere to the 3D view, to a text template or to an OBJ file ([below](#from-the-script-to-a-picture-or-a-thing)) | Developer | [Christensen, 1.5.0, 2010](https://blog.hvidtfeldts.net/index.php/2010/11/structure-synth-1-5-0-hinxton-released/) |

The goal was to bring Context Free "into 3D" ([Christensen, July 2007](https://blog.hvidtfeldts.net/index.php/2007/07/generative-art/)). Chris Coyne's language CFDG gave the syntax, and the program Context Free by Mark Lentczner and John Horigan gave the look of the window ([Structure Synth, home page](https://structuresynth.sourceforge.net/index.php)). The language is called EisenScript, after the film director Eisenstein. Christensen chose a name of its own to be free to leave the pure grammar, for "more control over the graphical output" ([Christensen, Grammars II, 2008](https://blog.hvidtfeldts.net/index.php/2008/12/grammars-for-generative-art-part-ii/)). Rules that retire are such a step. Other limits were meant to stay, because they force people to explore: "it should not be possible to anticipate how a given structure turns out by looking at the rules" ([Christensen, paper, 2009](https://hvidtfeldts.net/Structure-Synth-GA2009.pdf)).

## In which order, and when it ends

Context Free ends when a shape gets too small to see. Christensen calls that "a very elegant solution", but in 3D the user can walk up to anything ([Structure Synth, reference](https://structuresynth.sourceforge.net/reference.php)). So there are other endings:

| Ending | What it does | Usual value | Source |
| --- | --- | --- | --- |
| `set maxdepth` | Stops everything after so many rounds | 1,000 | [Structure Synth, reference](https://structuresynth.sourceforge.net/reference.php), [Builder.cpp](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/StructureSynth/Model/Builder.cpp) |
| `set maxobjects` | Stops everything when so many objects are drawn *or so many calls are waiting* | 100,000 | [Builder.cpp](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/StructureSynth/Model/Builder.cpp) |
| `set minsize`, `set maxsize` | Ends a single path when the diagonal of its box is too short or too long | Off | [Structure Synth, reference](https://structuresynth.sourceforge.net/reference.php) |
| `maxdepth` on a rule | Ends a path, or swaps in another rule | Off | [CustomRule.cpp](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/StructureSynth/Model/CustomRule.cpp) |

**The rounds.** A round is worked off to its end before the program looks at its limits (our reading of [Builder.cpp](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/StructureSynth/Model/Builder.cpp)). The reference says that building ends "After [integer] objects have been created" ([Structure Synth, reference](https://structuresynth.sourceforge.net/reference.php)). In fact up to a whole round may come on top. The tree in Christensen's paper has no ending of its own. In our stand-in the limit of 100,000 always stops it, at 100,001 to 101,969 boxes ([our count](#how-our-numbers-were-made)).

**The waiting calls.** They probably count since March 2009, when Christensen repaired a fault: a rule that draws nothing could fill the memory ([Structure Synth, changelog](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/changelog.txt); the link is ours). This bites scripts that divide first and draw last. The example [Menger.es](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/Examples/Menger.es) cuts a cube three times into 20 smaller ones. Before the first box is drawn, 8,000 calls are waiting. With a limit of 8,000 the program would stop there, with nothing to show. With 8,001 it would finish. Nabla, the script behind the paper's figure 6, would end at about 4,300 objects if one asked for 10,000 ([our count](#how-our-numbers-were-made) after [Nabla.es](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/Examples/Nabla.es)).

**Who knows about the end?** Only a rule with a limit of its own can put something else in its place, such as a leaf or a cap. The other endings just stop. A user asked in 2009 for a smallest size that hands over to another rule. Christensen would "rather not bloat the language", and a day later promised to keep it in mind ([Forum, minsize, 2009](https://sourceforge.net/p/structuresynth/discussion/721981/thread/d5756760/)). In 1.5.0 it isn't there (our reading of [Builder.cpp](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/StructureSynth/Model/Builder.cpp)).

Since version 1.0 there is also a second order, "Optional (and experimental!)": each path is followed to its end before the next one starts. It's meant for solids that a renderer cuts out of each other ([Christensen, 1.0, 2009](https://blog.hvidtfeldts.net/index.php/2009/07/structure-synth-10-potemkin-released/)).

## What the seed decides

The first versions used the standard random numbers of the C language, one row for shapes and colours. That had two faults. Another colour scheme changed the shape, because it used up more or fewer numbers: "This is not acceptable". And the same seed gave other shapes on other systems. Since version 0.9.5 of April 2009 the program brings two generators along, one for shapes and one for colours ([Christensen, Random Colors, 2009](https://blog.hvidtfeldts.net/index.php/2009/04/random-colors-color-pools-and-dual-mersenne-twister-goodness/)). For old scripts, `set rng old` brings the former numbers back ([Builder.cpp](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/StructureSynth/Model/Builder.cpp)).

- **All branches share one row.** One more fork anywhere shifts every later choice in the whole shape (our reading). The page on [Context Free](../context-free/README.md#does-the-order-of-drawing-change-the-picture) shows the other way. The reference speaks of a row for each branch ([Structure Synth, reference](https://structuresynth.sourceforge.net/reference.php)). In the code that's only true after `set seed initial` ([Builder.cpp](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/StructureSynth/Model/Builder.cpp)).
- **This command makes twins.** All parts that a call makes from then on start from the same number. So a shape can be random and still repeat itself on every scale ([Christensen, paper, 2009](https://hvidtfeldts.net/Structure-Synth-GA2009.pdf)).
- **Colours can't be rolled alone.** In 2011 a user wanted the same shape in new colours at each click. The answer: "you cannot set the color seed individually", so change the scheme ([Christensen, Random Colors, 2009](https://blog.hvidtfeldts.net/index.php/2009/04/random-colors-color-pools-and-dual-mersenne-twister-goodness/), comments). Both rows start from the one seed ([RandomStreams.h](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/StructureSynth/Model/RandomStreams.h)).
- **The copy in MeshLab went its own way.** In 2010 Christensen expected its shapes to be "100% compatible" ([Christensen, MeshLab, 2010](https://blog.hvidtfeldts.net/index.php/2010/10/meshlab-with-structure-synth-integration/)). In 2022 Muntoni replaced the bundled random generator by the one of the C++ library ([StructureSynth, README of the copy](https://github.com/alemuntoni/StructureSynth/blob/e64dd6ccbb28cf8dd836e15e4f83419e3a13dfef/README.md)). The basic generator is the same, but a choice now takes two of its numbers in place of one. In our stand-in, none of 200 seeds gave the paper's tree the same first 20 choices ([our count](#how-our-numbers-were-made) after [Random.h in the copy for MeshLab](https://github.com/alemuntoni/StructureSynth/blob/e64dd6ccbb28cf8dd836e15e4f83419e3a13dfef/SyntopiaCore/Math/Random.h)).

## From the script to a picture or a thing

**Templates.** Each renderer describes scenes in its own language, and Christensen didn't want to support "every single one" of their settings. So a template holds one piece of text for a box, one for a sphere and so on, and the program fills in the numbers ([Christensen, templates, February 2008](https://blog.hvidtfeldts.net/index.php/2008/02/structure-synth-rendering-templates/)). That served Sunflow, POV-Ray, RenderMan and Blender ([Christensen, Template Export GUI, 2009](https://blog.hvidtfeldts.net/index.php/2009/07/template-export-gui/), comments).

**A raytracer inside** came in 2010, because templates "can be difficult to use" ([Christensen, raytracer, 2010](https://blog.hvidtfeldts.net/index.php/2010/09/creating-a-raytracer-for-structure-synth/)). To find what a ray hits, it sorts the boxes into an even grid: "a very bad choice", Christensen wrote. Such shapes have parts of very different sizes, and one large ground plate leaves most of the rest in a single cell ([Christensen, raytracer II, 2010](https://blog.hvidtfeldts.net/index.php/2010/12/creating-a-raytracer-for-structure-synth-part-ii/)). JavaScript for films came in the same version. It changes a named number, builds again and saves a picture, 1,000 times in the example ([Christensen, Scripting, 2010](https://blog.hvidtfeldts.net/index.php/2010/11/scripting-in-structure-synth/)).

**OBJ files** came in 1.5.0, too. A box has eight corners and six sides, a sphere 100 faces unless one sets another number ([ObjRenderer.cpp](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/StructureSynth/Model/Rendering/ObjRenderer.cpp), [MainWindow.cpp](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/StructureSynth/GUI/MainWindow.cpp)). Boxes that overlap aren't joined. A 3D printer minds that:

- In 2013 g.wygonik made a candle holder of "over 100 individual 3D boxes". Repair services failed. A tool that lays a new skin over everything worked, by way of a file of 530 MB ([g.wygonik, 2013](https://myplasticfuture.com/2013/11/24/printing-the-unprintable/)).
- In 2017 the maker of the channel Maker's Muse showed "tons of intersecting cubes" on a printer. One slicing program coped with them. Parts that float free can't be printed at all ([Maker's Muse, 2017](https://www.youtube.com/watch?v=1VHV--A9xCc)).

**Will it hold together?** One can know before building. If a rule has one definition, draws a box and calls itself, every box stands to the next one as the first to the second, only smaller. So one test of two neighbours is enough for the whole chain. With several definitions that all draw a box, it's one test for each call in the script. In a straight row whose boxes shrink by the factor *s*, a step of up to (1 + *s*) / 2 box widths leaves no gap (our calculation). For *s* = 0.95 that's 0.975. The step that comes to mind first, one whole width, leaves every box floating.

## Which ending gives an even size?

We found no source that says how much the size of such a shape varies from seed to seed. So we took a simple rule that branches. Each open end places a box. Then, with a chance of 1 in 20, it forks into two ends. Otherwise it goes on as one. Each box is 0.97 times as wide as the last. The rows differ in the ending, and two of them also in how the next fork is drawn.

| An end stops | What it must know | Boxes on average | Smallest tenth has at most, largest tenth at least | Boxes on the longest path | Widest end | Source |
| --- | --- | --- | --- | --- | --- | --- |
| After 81 boxes on its path (`set maxdepth`) | Its depth | 1,021 | 177 and 2,222 | 81 | 0.09 | [our model](#how-our-numbers-were-made), after [Builder.cpp](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/StructureSynth/Model/Builder.cpp) |
| When all ends together have 1,000, seen between rounds (`set maxobjects`) | The count of the whole shape | 1,025 | 1,004 and 1,046 | 66 to 123 | 0.02 to 0.14 | [our model](#how-our-numbers-were-made), after [Builder.cpp](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/StructureSynth/Model/Builder.cpp) |
| At the sixth fork on its path (`maxdepth` on the definition that forks) | Its forks | 1,260 | 1,066 and 1,462 | 158 to 272 | 0.06 to 0.37 | [our model](#how-our-numbers-were-made), after [CustomRule.cpp](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/StructureSynth/Model/CustomRule.cpp) |
| After 103 boxes, forks after 10 to 30 boxes, drawn evenly | Its depth and the next fork | 814 | 540 and 1,141 | 103 | 0.04 | [our model](#how-our-numbers-were-made) |
| At the sixth fork, forks after 10 to 30 boxes | Its forks and the next one | 1,260 | 1,198 and 1,322 | 131 to 156 | 0.04 to 0.08 | [our model](#how-our-numbers-were-made) |
| When its own share of 1,000 boxes is used up; a fork divides the share at random | Its share | 1,000 | 1,000 | 152 to 264 | 0.09 to 0.54 | [our model](#how-our-numbers-were-made) |

- **The first forks decide.** A shape that forks early has two ends for the whole rest of its life. A limit on depth leaves that in, and a larger limit doesn't help: the ratio is 5 at 100 boxes, 13 at 1,000 and 17 at 10,000. Rarer or more frequent forks change that little, and even with a fork after every second box it's still 5.6 ([our model](#how-our-numbers-were-made)). The first fork alone makes 38% of the variance here. The spread climbs with the size and stays below √((1 – *p*) / (1 + *p*)) of the average, where *p* is the chance to fork ([demo](../../demos/a-hundred-corals-of-one-age.html#step=6)).
- **A limit on objects moves the spread elsewhere.** The number is even, but one seed ends as a short bush with blunt ends and another as a long thin one ([our model](#how-our-numbers-were-made)).
- **Counting forks works, and it's in the language.** Every path has the same number of forks, so every shape has the same number of ends, here 32. The rule knows when it retires and can put a tip there. The larger the shape, the better this works: with two forks and 140 boxes the ratio is 2.6, with eight forks and 10,000 boxes it's 1.1. On the tree from Christensen's paper, the tenths lie at 2,485 and 15,451 boxes with 230 rounds, and at 5,642 and 7,126 with five forks on each path ([our model](#how-our-numbers-were-made), after [Christensen, paper, 2009](https://hvidtfeldts.net/Structure-Synth-GA2009.pdf)). But it evens out the number only. The longest paths in the table differ about as much as with a limit on all boxes, and so do the heights in the demo below. What evens those out is a distance between forks that is drawn from a range ([demo](../../demos/a-hundred-corals-of-one-age.html#step=7)).
- **So does size, if each fork costs some.** If only forks make the branches thinner, a smallest width is a limit on forks. With each branch 0.707 times as wide after a fork, a smallest width of 0.13 gives the same numbers as the third row, and all ends are equally thin. If only the steps make the boxes smaller, it's a limit on depth again, and with both it lies between ([our model](#how-our-numbers-were-made)).
- **No limit helps against early death.** If a rule can also end, the share of seeds that never grow up is the weight of ending divided by the weight of forking: with 1 to 5 it's one seed in five. Two starts side by side make it one in 25 ([our calculation](#how-our-numbers-were-made)).
- **Or keep rolling.** With the limit on depth it takes 5.5 seeds on average to get between 800 and 1,250 boxes. That's what the button for the next seed is for ([our model](#how-our-numbers-were-made), [MainWindow.cpp](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/StructureSynth/GUI/MainWindow.cpp)). Something that can count all open ends while a shape grows can do better: let the chance to fork follow a plan. In the demo a limit on length then leaves ±2% in number in place of ±82%, for the price of one coral ([demo](../../demos/a-hundred-corals-of-one-age.html#step=8&know=1)).

The next demo lets corals grow by one rule and stops them in ten ways. One age and one number are two wishes, and a limit usually grants one of them.

<div class="demo" data-demo="a-hundred-corals-of-one-age" data-step="5" data-steps="2-8" markdown>

[Interactive demo: A hundred corals of one age, steps 2 to 8](../../demos/a-hundred-corals-of-one-age.html#step=5&steps=2-8)

</div>

## What does a cut leave?

Here a limit strikes after a quarter of the boxes, and only the order of work changes. Every call has random numbers of its own, so the finished shape is the same in each order. Two viewers judge. One compares outlines from three sides: how much is there? The other looks for the farthest missing place, in percent of the shape's longest side.

| Order of work | Even forks | A stem with thin twigs | Thick stubs and long thin arms | A cube divided three times | Source |
| --- | --- | --- | --- | --- | --- |
| Round by round, as in Structure Synth | 41%, 42 | 44%, 40 | 54%, 27 | 35%, 77 | [our model](#how-our-numbers-were-made), after [Builder.cpp](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/StructureSynth/Model/Builder.cpp) |
| Each path to its end | 33%, 56 | 40%, 35 | 50%, 33 | 35%, 77 | [our model](#how-our-numbers-were-made), after [Builder.cpp](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/StructureSynth/Model/Builder.cpp) |
| By lot | 41%, 42 | 44%, 41 | 54%, 28 | 64%, 35 | [our model](#how-our-numbers-were-made) |
| Largest box first, as in Context Free | **51%, 24** | **61%, 7** | 60%, 28 | 35%, 77 | [our model](#how-our-numbers-were-made), after [Context Free, ChangeLog](https://github.com/MtnViewJohn/context-free/blob/82ffed9493f585109fa0595c3ffc35d33367b708/ChangeLog) |
| Largest first, and a plain box for every waiting call | 51%, 24 | 59%, 8 | 60%, 28 | **99%, 1** | [our model](#how-our-numbers-were-made) |

- **We had expected rounds to go from coarse to fine. They don't.** They did as well as working by lot. A thick stem and a thin twig have the same turn if they are equally many steps from the start ([our model](#how-our-numbers-were-made)).
- **Largest first is better as long as width tells how much is still to come.** If nothing shrinks, it's the same as round by round. With thick stubs and long thin arms the gain is gone for the second viewer, and four arms in five haven't been begun, against three in ten. If one takes the call first from which the longest piece is still to come, the farthest gap there shrinks to 24, but only 49% of the outline is left. No order pleased both viewers there ([our model](#how-our-numbers-were-made)).
- **If the boxes come only at the end, no order helps.** Then draw a stand-in for each call that is still waiting. The program knows their places and sizes ([our model](#how-our-numbers-were-made)).
- **A smallest size can be chosen in advance.** If a rule always calls itself alike, what an end would still have grown is a small copy of the whole, as many times smaller as its box is narrower. For the stem with twigs a smallest width of 0.2 left the farthest missing place at 21% of the longest side, 0.1 at 10% and 0.05 at 5%. So pick the share that nobody will miss ([our model](#how-our-numbers-were-made)).

The demo asks the same in the flat, with a gecko that paints a tree until a bell rings. After a quarter of the work, largest first has 55% of the tree there on average, round by round 48% and by lot 47%. If the gecko keeps time for a leaf on every open end, largest first gets to 79%. The tree, the lanterns and the counts are the demo's own.

<div class="demo" data-demo="the-curtain-is-going-up" data-step="4" data-steps="1-10" markdown>

[Interactive demo: the curtain is going up, steps 1 to 10](../../demos/the-curtain-is-going-up.html#step=4&steps=1-10)

</div>

## Where will a chain end?

A rule that only calls itself, moved, turned and shrunk a little, winds round an axis towards one point. That point can be worked out from the matrix before a single box is placed. It's the only place that the matrix doesn't move. Take the first rule of the [Structure Synth, tutorial](https://structuresynth.sourceforge.net/learn.php): 0.9 along x, 6 degrees about z, 6 about y, size 0.99. The chain turns by 8.5 degrees at each step, about an axis 6.1 box widths from the first box, and ends 6.9 widths from the start (our calculation). What do small changes do?

| Change | Moves box 10 by | Box 100 by | The end by | Source |
| --- | --- | --- | --- | --- |
| 7 degrees about z in place of 6 | 0.6 | 2.5 | 0.3 | [our calculation](#how-our-numbers-were-made), after [Structure Synth, tutorial](https://structuresynth.sourceforge.net/learn.php) |
| 1 instead of 0.9 along x | 0.9 | 0.9 | 0.8 | [our calculation](#how-our-numbers-were-made), after [Structure Synth, tutorial](https://structuresynth.sourceforge.net/learn.php) |
| 1 degree about x added | 0.3 | 6.4 | More than 10 | [our calculation](#how-our-numbers-were-made), after [Structure Synth, tutorial](https://structuresynth.sourceforge.net/learn.php) |

The change that shows least at first does most in the end, and the whole chain is only 11 widths across. Moves *around* the axis cancel out from turn to turn, but the small part of each step *along* the axis adds up, here to a hundred times one step. The turn about x tips the axis a little towards the direction of the steps. So part of the surprise that Christensen wants from the rules can be foreseen, as long as chance has no say.

## What users found hard, and what came of it

| When | Wish or trouble | Answer or outcome | Source |
| --- | --- | --- | --- |
| 2009 | Cut one solid out of another | Christensen didn't know "the right algorithms", and thought of doing it in the renderer. The second order of work in version 1.0 serves that | [Forum, negative spaces, 2009](https://sourceforge.net/p/structuresynth/discussion/721981/thread/422357b9/), [Christensen, 1.0, 2009](https://blog.hvidtfeldts.net/index.php/2009/07/structure-synth-10-potemkin-released/) |
| 2009 | Let the program change scripts, show nine results and go on from the best | Christensen would "really like to build" it. In 1.5.0 it isn't there | [Forum, scripts inside, 2009](https://sourceforge.net/p/structuresynth/discussion/721981/thread/eb1bd4d5/) |
| 2010 | Turning before stretching gives another shape than stretching before turning. A fault? | No: "Think of the operators as a sequence of transformations" | [Forum, rotation, 2010](https://sourceforge.net/p/structuresynth/discussion/721981/thread/74d0abd6/) |
| 2010 | A new random number at each call | "rather large changes", because a script is translated once, before it runs. The node in Sverchok now takes formulas and rules with parameters | [Christensen, 1.5.0, 2010](https://blog.hvidtfeldts.net/index.php/2010/11/structure-synth-1-5-0-hinxton-released/), [Sverchok, EisenScript](https://nortikin.github.io/sverchok/docs/nodes/script/eisenscript.html) |
| 2010 and 2011 | Run without a window | JavaScript came, a command line didn't. By August 2011 Christensen's spare time went into Fragmentarium | [Forum, command line, 2010](https://sourceforge.net/p/structuresynth/discussion/721981/thread/bbe0db44/) |

## What others built from it

| Who and when | What | Source |
| --- | --- | --- |
| David Bucciarelli, 2008 | A template for LuxRender and an importer for Blender (Developer) | [Christensen, third party, 2008](https://blog.hvidtfeldts.net/index.php/2008/06/third-party-structure-synth-export/) |
| Vux, 2008; Keim and Ezziolai, 2009 | Plug-ins for vvvv and Art of Illusion, and a version in Flash (Developer) | [Christensen, vvvv, 2008](https://blog.hvidtfeldts.net/index.php/2008/10/structure-synth-in-vvvv/), [Christensen, findings, 2009](https://blog.hvidtfeldts.net/index.php/2009/05/structure-synth-findings/) |
| MeshLab, since 2010 | The original code as a filter that makes a mesh from a script (Developer) | [Christensen, MeshLab, 2010](https://blog.hvidtfeldts.net/index.php/2010/10/meshlab-with-structure-synth-integration/), [MeshLab, ssynth.cmake](https://github.com/cnr-isti-vclab/meshlab/blob/71e7b0b53cd98f520f84cb17b31bac6f1ef947cc/src/external/ssynth.cmake) |
| Satoshi Okami, 2013 to 2020 | The language in JavaScript, for browsers, under the MIT licence (Developer of the port) | [Okami, EisenScript documentation](https://after12am.github.io/eisenscript-docs/build/docs/getting-started-introduction/) |
| Sverchok and ossia score | Nodes in Blender and in a program for stage shows. The second is a port of the original code (Official data) | [Sverchok, EisenScript](https://nortikin.github.io/sverchok/docs/nodes/script/eisenscript.html), [ossia score, Structure Synth](https://ossia.io/score-docs/processes/structure-synth.html) |
| Sebastiaan Zwiers, November 2026 | A new version for browsers, made with the help of an AI assistant. It brings the scripts of 1.5.0 along (Developer of the port) | [Forum, web version, 2026](https://sourceforge.net/p/structuresynth/discussion/721983/thread/a9293a8e2c/), [Structure Synth Web](https://bazz123.github.io/structure-synth-web/) |

As for pictures, Christensen's shapes were on the cover of Communications of the ACM in April 2009 ([Christensen, CACM, 2009](https://blog.hvidtfeldts.net/index.php/2009/03/communications-of-the-acm/)). A small city by Mark Schafer is among the sample scenes of the textbook renderer pbrt ([pbrt, scenes for version 2](https://pbrt.org/scenes-v2)). We found no source for a building or a game that used the program.

## What the sources don't say

- **Why the usual limits are 1,000 rounds and 100,000 objects.** The code sets them without a comment ([Builder.cpp](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/StructureSynth/Model/Builder.cpp)).
- **Whether Christensen ever compared orders of work.** The paper explains what working in rounds means and what it makes possible: a rule that calls itself first still gets to its second line ([Christensen, paper, 2009](https://hvidtfeldts.net/Structure-Synth-GA2009.pdf)).
- **What still "has issues" in the second order.** The [Structure Synth, changelog](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/changelog.txt) says so for `maxdepth`. By our reading of [Builder.cpp](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/StructureSynth/Model/Builder.cpp), a path that meets a size limit isn't taken off the list there, so the two don't go together. We haven't tried it.

## Family

Context Free came first, and Structure Synth took its kind of rules into 3D. The table is data from [lineage.csv](../lineage.csv), shown with the other families on [Families of games](../families.md):

<!-- lineage:context-free -->

| Game | Year | Descends from | What it changed in generation | Evidence | Source |
| --- | --- | --- | --- | --- | --- |
| [Context Free](../context-free/README.md) | 2005 | — | The first of this family: a grammar of shapes in 2D. A shape that gets too small to see ends its path | Official data: project wiki | [wiki, About](https://github.com/MtnViewJohn/context-free/wiki/About) |
| Structure Synth | 2007 | Context Free (influence) | The same kind of rules in 3D, with limits on depth, number and size in place of the stop at invisible shapes, and rules that retire | Developer | [Structure Synth, home page](https://structuresynth.sourceforge.net/index.php), [Structure Synth, reference](https://structuresynth.sourceforge.net/reference.php) |

<!-- /lineage:context-free -->

## Versions

| Version | What changed in generation | Source |
| --- | --- | --- |
| 0.5.0, September 2007 | First release: weights, rules that retire, a limit on objects (Developer) | [Structure Synth, changelog](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/changelog.txt) |
| 0.8.0, June 2008, and 0.9.0, January 2009 | Templates for renderers and a seed in the window, then triangles and named numbers (Developer) | [Structure Synth, changelog](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/changelog.txt) |
| 0.9.5, April 2009 | New random numbers in two rows, colour pools, size limits, `set seed initial`, a repair for rules that fill the memory (Developer) | [Christensen, 0.9.5, 2009](https://blog.hvidtfeldts.net/index.php/2009/04/structure-synth-095-haiku-released/), [Structure Synth, changelog](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/changelog.txt) |
| 1.0, July 2009 | The second order of work, after 235 hours of work in all (Developer) | [Christensen, 1.0, 2009](https://blog.hvidtfeldts.net/index.php/2009/07/structure-synth-10-potemkin-released/), [Structure Synth, changelog](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/changelog.txt) |
| 1.5.0, November 2010 | Raytracer, JavaScript, OBJ files, `random[a,b]` (Developer) | [Christensen, 1.5.0, 2010](https://blog.hvidtfeldts.net/index.php/2010/11/structure-synth-1-5-0-hinxton-released/) |
| 1.5.1, November 2022 | The copy for MeshLab, with other random numbers. Not by Christensen (Developer of the copy) | [StructureSynth, README of the copy](https://github.com/alemuntoni/StructureSynth/blob/e64dd6ccbb28cf8dd836e15e4f83419e3a13dfef/README.md) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Limit what makes a shape grow. If forks do, count the forks on each path. A limit on depth keeps the work finite, but leaves the size to chance | [`GRAM-1`](../../general/grammars.md#GRAM-1) | [CustomRule.cpp](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/StructureSynth/Model/CustomRule.cpp), [our model](#which-ending-gives-an-even-size) |
| Draw the distance to the next fork from a range. A small chance at every step gives far more uneven results | [`SEED-47`](../../general/randomness.md#SEED-47) is near | [our model](#which-ending-gives-an-even-size) |
| If the work may be cut short, take the largest call first, provided that size tells how much is still to come. If parts are drawn only at the end, draw a stand-in for each call that waits | [`GRAM-14`](../../general/grammars.md#GRAM-14) | [Builder.cpp](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/StructureSynth/Model/Builder.cpp), [our model](#what-does-a-cut-leave) |
| Keep your random generator *and* the step from its bits to a choice. Swapping either one changes every old seed | [`SEED-7`](../../general/randomness.md#SEED-7). A stored result would have shown it: [`SEED-41`](../../general/randomness.md#SEED-41) | [Christensen, Random Colors, 2009](https://blog.hvidtfeldts.net/index.php/2009/04/random-colors-color-pools-and-dual-mersenne-twister-goodness/), [Random.h in the copy for MeshLab](https://github.com/alemuntoni/StructureSynth/blob/e64dd6ccbb28cf8dd836e15e4f83419e3a13dfef/SyntopiaCore/Math/Random.h) |
| Give shape and colour a row of random numbers each, and a seed each, so that people can roll one of them alone | [`SEED-42`](../../general/randomness.md#SEED-42) | [Christensen, Random Colors, 2009](https://blog.hvidtfeldts.net/index.php/2009/04/random-colors-color-pools-and-dual-mersenne-twister-goodness/) |
| Before you translate rules once into fast code, decide what must still be drawn at each call. It's hard to add later | [`TAX-58`](../../general/taxonomy.md#TAX-58) | [Christensen, 1.5.0, 2010](https://blog.hvidtfeldts.net/index.php/2010/11/structure-synth-1-5-0-hinxton-released/), [Sverchok, EisenScript](https://nortikin.github.io/sverchok/docs/nodes/script/eisenscript.html) |
| Parts that overlap make a picture, not a solid. If the shape is to be printed or cut, plan for joining it, and test each kind of joint once | [`MESH-8`](../../specific/meshes/README.md#MESH-8), [`MESH-18`](../../specific/meshes/README.md#MESH-18) | [g.wygonik, 2013](https://myplasticfuture.com/2013/11/24/printing-the-unprintable/), [Maker's Muse, 2017](https://www.youtube.com/watch?v=1VHV--A9xCc) |

## Open-source implementations

- `5` [Sverchok, EisenScript](https://nortikin.github.io/sverchok/docs/nodes/script/eisenscript.html) (the Sverchok team, version 1.4.0; Official data): the language as a node in Blender, with formulas, parameters and inputs from other nodes. Its limits are lower: 8 rounds and 1,000 objects.
- `4` [StructureSynth, README of the copy](https://github.com/alemuntoni/StructureSynth/blob/e64dd6ccbb28cf8dd836e15e4f83419e3a13dfef/README.md) (Alessandro Muntoni, 2022; Developer of the copy): the original program as a library in C++, with the changes listed.

## How our numbers were made

**A stand-in for the program.** It follows the loop of [Builder.cpp](https://github.com/alemuntoni/StructureSynth/blob/ba8bc542984694166bed40b248b0dce64cd5da91/StructureSynth/Model/Builder.cpp) with rules typed in by hand. It counts and doesn't draw. The first round only calls what stands outside the rules. A box is a call of its own and is counted one round after the rule that names it. Each round draws one random number that isn't used, each choice one more, and equal totals go to the earlier definition. Seeds count up from 1: 400 for the tree at the usual limits, 2,000 for its other rows and for Nabla, which keeps its own limit of 30 rounds. The tree has two starts and four definitions. Three with weight 100 place a box and go on, one with weight 6 forks without a box. "Five forks" lets this one be used five times on a path, and puts one box where it's drawn a sixth time. A second program in another language gave the same number for each of 60 seeds. For the copy in MeshLab, a choice takes two numbers, as in GCC's library.

**The even size.** The start is one end of width 1. An end places its box first and draws afterwards. "Seen between rounds" stops when the boxes or the open ends have reached 1,000. Drawn stretches have 10 to 30 boxes, all lengths alike, also before the first fork. A share of boxes loses one for each box, a fork needs two left, and the rest is divided at an even random point, at least one for each side. The numbers of boxes are exact in all rows but the second: we worked out the whole distribution without random numbers, and 20,000 simulated seeds agreed. Paths and widths come from these seeds, from the 10th to the 90th in 100. A second program gave paths within 3 boxes. The widest end is the widest last box in a shape. For early death, an end draws once after each box: stop, fork or go on.

**The cut.** *Even forks*: the rule above, but only forks shrink the width, by 0.707. Six forks at most. The branches stand out by 25 degrees to both sides. *Stem with twigs*: 0.98 at each step, and with a chance of 0.15 a twig 0.45 times as wide at 60 degrees that follows the same rule. It ends below a width of 0.05. *Stubs and arms*: a stem of 60 boxes at 0.98, and with a chance of 0.15 a side branch at 70 degrees, half of them stubs (0.8 as wide, 5 boxes) and half arms (0.2 as wide, 80 boxes that don't shrink). *Cube*: 16 of 27 parts are kept, drawn anew each time, and only the last level has boxes. In the first three, each step is 0.4 times the two widths together, along the axis of the box, which tilts by up to 6 degrees two ways. Shapes under 200 boxes were left out. The cut may fall in the middle of a round, which Structure Synth would finish first. There are 400 shapes of each kind (100 cubes) with about 2,500, 2,500, 460 and 4,096 boxes. "By lot" draws one of all waiting calls at each turn. Ties go to the call that has waited longest. "Each path to its end" follows the order in the rule, so the stem comes first. The outline is the part that both pictures have in common, of all that either has, on 48 × 48 fields that fit the whole shape. A box is drawn upright, and fills each field whose middle it covers, and in any case the one with its own centre. The farthest missing place is measured from the centre of every box of the whole shape to the nearest box that is there, less half its width.

**Does it hang on our settings?** Tilts of 0 to 15 degrees, pictures of 24 or 96 fields, cuts at 10% and 50%, twigs from 0.3 to 0.75 and shapes from 600 to 23,000 boxes left "round by round" and "by lot" within 3 points of each other in the first two shapes, and largest first ahead of both. In the smallest shape, cut at a tenth, it was hardly ahead. A second program, which sorts the finished boxes, agrees within 2 points. The figures for a smallest width are from 16 shapes of about 47,000 boxes, grown down to a width of 0.01, and two programs give them.

**The chain.** Turns and scalings are about the centre of the box, and distances are between centres. One program solves for the fixed point, another walks 3,000 steps. Both agree. Turning the other way changes the last row from 10.5 to 10.4. Rounding in single precision costs less than a thousandth of a box width in 1,000 steps.

**What the model leaves out.** An "even size" is a number of boxes, not a look. Whether people notice a cut, we didn't test.
