# Evolutionary Dungeon Designer: a dungeon drawn room by room beside a grid of other rooms

The Evolutionary Dungeon Designer, short EDD or EDDy, is a research tool for making dungeons such as those in action role-playing games. A person paints rooms tile by tile and joins them by doors. Beside the room the program shows a grid of other rooms that it has bred from it, one for each kind, such as very symmetric rooms with few parts. A button puts any of them in place of the drawing ([Alvarez et al., 2019](https://arxiv.org/abs/1906.05175)). It comes from Malmö University in Sweden. Alexander Baldwin, Steve Dahlskog, Jose Font and Johan Holmberg wrote the first papers in 2017 ([Baldwin et al., 2017](https://www.pcgworkshop.com/archive/baldwin2017patternbased.pdf)), and Alberto Alvarez is the first author of most later ones ([Game Lab, Malmö University](https://games.mau.se/research/eddy/)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

The question of this page: does a grid with a room of every kind give a person a real choice? In short:

- **The program reads rooms the way a designer talks about them.** It finds corridors, chambers, treasure chambers, guard chambers and ambushes, and scores a room by them. Since 2019 the goals of that score come from the person's own drawing ([Baldwin et al., 2017](https://www.pcgworkshop.com/archive/baldwin2017patternbased.pdf), [Alvarez et al., 2020](https://arxiv.org/abs/2003.03377)).
- **The grid was measured on rooms, not on people.** A grid with two axes reaches 36% of the space between all seven qualities that the tool knows, where the older search reached 22% ([Alvarez et al., 2020](https://arxiv.org/abs/2003.03377)). We found no study that shows people the grid and something plainer side by side.
- **A full grid isn't yet a choice.** In a grid printed by the authors 14 of 24 rooms have a neighbour that differs in at most 4 of 91 tiles ([our reading](#two-printed-grids)). In our model a nearly empty room fills 22 of 25 cells at once, with rooms that are 1.8 tiles apart ([our model](#how-different-are-the-rooms)).
- **The grid lags behind the pen.** In our model somebody draws a wall of four tiles after a while. At the next update only a few of the rooms on show have it, 3 to 11% depending on the axes ([our model](#the-grid-lags-behind-the-pen)).
- **People took what they could control.** 15 students made 105 rooms and took 43 suggestions ([Alvarez and Font, 2020](https://arxiv.org/abs/2003.03268)). Of eight people who tried a program that paints along with them, four liked the version best that only makes proposals ([Larsson et al., 2022](https://aeau.github.io/assets/papers/2022/larsson2022-aiide02.pdf)).

**Terms.** A *tile* is one square of a room. A *pattern* is a part of a room with a purpose, such as a chamber with guards. A *genetic algorithm* breeds candidates: it takes good ones, mixes them, changes a few tiles, and repeats that for many *generations*. *MAP-Elites* is a search that sorts its candidates into a grid by two or more qualities and keeps the best of each *cell*. The authors call their version *Interactive Constrained MAP-Elites*. An *axis* is one of the qualities. Tools in which person and program both make decisions are called *mixed-initiative*.

**A note on evidence.** Nearly everything here comes from the makers: papers from 2017 to 2022 and the page of their laboratory (Developer). The source code is public, but we found no licence with it. So we read only its README, the project file and the list of files, and didn't run the program. The paper that defines corridors, chambers and joints tile by tile could not be opened. Numbers marked as ours come from pictures in the papers that we read tile by tile, and from a small model of our own (Analysis). The section [What people did with it](#what-people-did-with-it) has what was measured on people. All else was measured on rooms.

Related pages: [Sentient Sketchbook](../sentient-sketchbook/README.md) does the same for strategy maps, with up to twelve suggestions and no grid. [Tanagra](../tanagra/README.md) fills in what a person leaves open. [Ropossum](../ropossum/README.md) breeds a puzzle around the pieces that a designer keeps. [Baba is Y'all](../baba-is-yall/README.md) collects levels by people and by a program in one shared grid. [Talakat](../talakat/README.md) brought the grid with two populations, on which this one is built ([Alvarez et al., 2019](https://arxiv.org/abs/1906.05175)). The method is explained in [search-based generation](../../general/search-based.md) and can be tried in the demo [Levels by search](../../demos/map-elites.html). For dungeons that games make by themselves see [dungeons and levels](../../specific/dungeons/README.md).

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Malmö University, with Julian Togelius of New York University from 2019 on. Papers from 2017, a doctoral thesis by Alberto Alvarez in 2022 (Developer) | [Game Lab, Malmö University](https://games.mau.se/research/eddy/), [Alvarez et al., 2019](https://arxiv.org/abs/1906.05175) |
| Generates | Rooms as suggestions, later also goals, quests and plots for the dungeon ([Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers): game space and game scenarios) (Developer; the sorting is ours) | [Alvarez et al., 2019](https://arxiv.org/abs/1906.05175), [Tolinsson et al., 2020](https://aeau.github.io/assets/papers/2020/tolFlod2020-chiplay01.pdf), [Alvarez et al., Questgram, 2021](https://aeau.github.io/assets/papers/2021/alvarez2021-fdg03.pdf) |
| Made by people | The dungeon's plan, every room as far as they like, the choice of axes, and the choice of a suggestion (Developer) | [Alvarez et al., 2019](https://arxiv.org/abs/1906.05175) |
| When | All the time while a person edits a room (Developer) | [Alvarez et al., 2020](https://arxiv.org/abs/2003.03377) |
| Seed | We found none named | [Alvarez et al., 2020](https://arxiv.org/abs/2003.03377) |
| Approach | [Search-based](../../general/search-based.md): a genetic algorithm with a population for rooms that work and one for rooms that don't. Since 2019 each cell of a grid has both (Developer) | [Baldwin et al., 2017](https://www.pcgworkshop.com/archive/baldwin2017patternbased.pdf), [Alvarez et al., 2019](https://arxiv.org/abs/1906.05175) |
| Open to the public | The Java source, version 3.0.0. Its default branch last changed on 8 March 2022. No file with a licence (Observed, December 2026) | [README at commit 5f8611f](https://github.com/mau-games/eddy/blob/5f8611f40e3841f3eef4f4ff57b7530172648201/README.md) |

## Adopted references

- `6` [Interactive Constrained MAP-Elites: Analysis and Evaluation of the Expressiveness of the Feature Dimensions](https://arxiv.org/abs/2003.03377) (Alberto Alvarez, Steve Dahlskog, Jose Font and Julian Togelius, *IEEE Transactions on Games*, 2020, preprint revised in 2021; Developer): the search, all seven axes as formulas, and what each pair of them covers. **Start here.**
- `6` [Towards Pattern-Based Mixed-Initiative Dungeon Generation](https://www.pcgworkshop.com/archive/baldwin2017patternbased.pdf) (Alexander Baldwin, Steve Dahlskog, Jose M. Font and Johan Holmberg, Foundations of Digital Games 2017; Developer): the patterns, how they become a score, and the first test with five people.
- `6` [Empowering Quality Diversity in Dungeon Design with Interactive Constrained MAP-Elites](https://arxiv.org/abs/1906.05175) (Alvarez, Dahlskog, Font and Togelius, IEEE CoG 2019; Developer): the first version of the grid, and four printed grids of rooms.
- `6` [Towards AI as a Creative Colleague in Game Level Design](https://aeau.github.io/assets/papers/2022/larsson2022-aiide02.pdf) (Tinea Larsson, Jose Font and Alberto Alvarez, AIIDE 2022; Developer): what eight people say when the program paints along with them, and may overrule them. **The best account of what goes wrong.**
- `5` [Assessing the Effects of Interacting with MAP-Elites](https://aeau.github.io/assets/papers/2021/alvarez2021-aiide01.pdf) (Alvarez, Font, Dahlskog and Togelius, AIIDE 2021; Developer): the grid while a room changes step by step, replayed from three recordings.
- `5` [Learning the Designer's Preferences to Drive Evolution](https://arxiv.org/abs/2003.03268) (Alvarez and Font, 2020; Developer): a network that learns from suggestions taken, and a frank list of why it had too little to learn from.
- `5` [Designer Modeling through Design Style Clustering](https://arxiv.org/abs/2004.01697) (Alvarez, Font and Togelius, *IEEE Transactions on Games*, 2022; Developer): the ways in which 40 people drew 180 rooms.
- `5` [Fostering Creativity in the Mixed-Initiative Evolutionary Dungeon Designer](https://aeau.github.io/assets/papers/2018/alvarez2018-fdg02.pdf) (Alvarez, Dahlskog, Font, Holmberg, Chelsi Nolasco and Axel Österman, FDG 2018; Developer): whole dungeons in place of single rooms, and five more testers.

## What a room is

A dungeon is a net of rooms. A room has between 3 × 3 and 20 × 20 tiles. A tile is floor, wall, treasure or enemy, and later also a boss. Doors stand on the border, and each joins one room to one other ([Alvarez et al., 2019](https://arxiv.org/abs/1906.05175), [Alvarez, Font and Togelius, 2022](https://arxiv.org/abs/2004.01697)). In 2018 the dungeon was still a square grid of 2 × 2 to 7 × 7 rooms, some of which could be switched off ([Alvarez et al., FDG 2018](https://aeau.github.io/assets/papers/2018/alvarez2018-fdg02.pdf)). Most tests use rooms of 13 × 7 tiles, the size of a room in The Binding of Isaac ([Alvarez et al., 2019](https://arxiv.org/abs/1906.05175)).

**What is guaranteed.** The person marks one room as the start. The dungeon counts as working if every tile that one can stand on can be reached from there. Rooms and doors that can't be reached are shown in red ([Alvarez et al., 2019](https://arxiv.org/abs/1906.05175)). The person may leave it so: some rooms from a later study have such places ([Larsson et al., 2022](https://aeau.github.io/assets/papers/2022/larsson2022-aiide02.pdf), figure 3). For its own rooms the program takes care of this. A room in which some place can't be reached from the doors goes into a second population. There it scores by how little is cut off, so that its children may mend it ([Alvarez et al., 2021](https://aeau.github.io/assets/papers/2021/alvarez2021-aiide01.pdf)). It isn't shown ([Alvarez et al., 2020](https://arxiv.org/abs/2003.03377)).

The first version asked for more: at least one treasure and one enemy, and a way from the entrance to every door, treasure and enemy ([Baldwin et al., 2017](https://www.pcgworkshop.com/archive/baldwin2017patternbased.pdf)). We found no check of whether a room can be won. Enemies and treasures were "generic place holders" in the first test, without strength or value. The level designers in it missed that: they "lacked information regarding the game type and game mechanics" ([Baldwin et al., 2017](https://www.pcgworkshop.com/archive/baldwin2017patternbased.pdf)).

## From patterns to a score

The program names the parts of a room and can show the names as an overlay ([Baldwin et al., 2017](https://www.pcgworkshop.com/archive/baldwin2017patternbased.pdf)):

| Part | What makes it one | Source |
| --- | --- | --- |
| Chamber, corridor, joint | Open ground, narrow ways, and the places where they meet. A chamber has at least 3 × 3 tiles | [Baldwin et al., 2017](https://www.pcgworkshop.com/archive/baldwin2017patternbased.pdf), [Alvarez et al., 2020](https://arxiv.org/abs/2003.03377) |
| Treasure chamber | A chamber with two treasures or more, and no enemy | [Baldwin et al., 2017](https://www.pcgworkshop.com/archive/baldwin2017patternbased.pdf) |
| Guard chamber | A chamber with two enemies or more, and no treasure | [Baldwin et al., 2017](https://www.pcgworkshop.com/archive/baldwin2017patternbased.pdf) |
| Ambush | A chamber with the main entrance and at least one enemy | [Baldwin et al., 2017](https://www.pcgworkshop.com/archive/baldwin2017patternbased.pdf) |
| Dead end | Parts that can be reached from the main path only through one single part. The main path is the shortest one that joins all doors | [Baldwin et al., 2017](https://www.pcgworkshop.com/archive/baldwin2017patternbased.pdf) |
| Guarded treasure | A treasure chamber in a dead end, with a guard chamber on every way out | [Baldwin et al., 2017](https://www.pcgworkshop.com/archive/baldwin2017patternbased.pdf) |

The joint is called *connector* in the papers. The first four larger patterns come from a collection by Dahlskog, Björk and Togelius. The guarded treasure is the tool's own ([Baldwin et al., 2017](https://www.pcgworkshop.com/archive/baldwin2017patternbased.pdf)).

**The score.** Half of it is for things, and half for space. Of the half for things, one fifth goes to the doors, two fifths to the enemies and two fifths to the treasures. Of the half for space, 3 parts in 10 go to the chambers and 7 to corridors and joints. These last weights were "determined through a process of experimentation" ([Baldwin et al., 2017](https://www.pcgworkshop.com/archive/baldwin2017patternbased.pdf)). Each part is best if a number meets its goal, such as two guards in a chamber or half of the floor in chambers. In 2017 the goals came from a file or from the share of patterns in the room ([Baldwin et al., 2017](https://www.pcgworkshop.com/archive/baldwin2017patternbased.pdf)). From 2019 on they always follow the person's room, and are taken anew after every change ([Alvarez et al., 2021](https://aeau.github.io/assets/papers/2021/alvarez2021-aiide01.pdf)).

So the score doesn't say that a room is good. It says that the room has about as many corridors, guards and treasures as the one on the drawing board (our reading of [Alvarez et al., 2020](https://arxiv.org/abs/2003.03377)).

A name helps only a little. By the formula of 2017, a chamber without one can reach nine tenths of its value, and one with a name all of it ([Baldwin et al., 2017](https://www.pcgworkshop.com/archive/baldwin2017patternbased.pdf)).

In the demo a small dragon draws its cellar, and the program names the parts by the rules of the table. At the end it breeds rooms for the drawing. The one with the most points often looks nothing like it, and a mirror image keeps all 100. How doors, geese and treasures are scored in detail is ours.

<div class="demo" data-demo="a-program-that-reads-your-room" data-step="1" data-steps="1-8" markdown>

[Interactive demo: A program that reads the dungeon room you drew, steps 1 to 8](../../demos/a-program-that-reads-your-room.html#step=1&steps=1-8)

</div>

## How it works

The tool of 2019 to 2021, in the order in which a person meets it.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Lay out the dungeon.** The person adds empty rooms, joins them by doors and marks the first one. Shortest, richest, safest and most dangerous ways between two tiles can be shown | A [graph](../../specific/dungeons/README.md) of rooms | Developer | [Alvarez et al., 2019](https://arxiv.org/abs/1906.05175) |
| 2 | **Paint a room.** Floor, wall, treasure and enemy, with a small or a larger brush. A lock keeps chosen tiles as they are in all suggestions | [Locks](../../general/search-based.md#SBS-30) | Developer | [Alvarez et al., 2019](https://arxiv.org/abs/1906.05175), [Alvarez et al., on aesthetics, 2018](https://aeau.github.io/assets/papers/2018/alvarez2018-fdg01.pdf) |
| 3 | **Name the parts.** The program finds the patterns and takes its goals from them | Patterns as goals | Developer | [Baldwin et al., 2017](https://www.pcgworkshop.com/archive/baldwin2017patternbased.pdf), [Alvarez et al., 2021](https://aeau.github.io/assets/papers/2021/alvarez2021-aiide01.pdf) |
| 4 | **Start the search.** 1,000 changed copies of the room are sorted into the cells of a grid by two qualities. In the tests a grid has 5 × 5 cells | [MAP-Elites](../../general/search-based.md#SBS-6) | Developer | [Alvarez et al., 2020](https://arxiv.org/abs/2003.03377) |
| 5 | **Keep two lists in each cell**, one for rooms that work and one for rooms that don't, with at most 25 rooms each | [Two populations](../../general/search-based.md#SBS-5) | Developer | [Alvarez et al., 2020](https://arxiv.org/abs/2003.03377) |
| 6 | **Breed.** In every generation five parents are taken from cells drawn at random, for each of the two kinds. A child gets a stretch of tiles from another parent, and with a chance of 30% one of its tiles is changed. It goes to the cell that fits it. Cells that are too full drop their lowest scores | Genetic algorithm | Developer | [Alvarez et al., 2020](https://arxiv.org/abs/2003.03377) |
| 7 | **Show.** Every 100 generations in the tests the best room of each cell appears. Then a changed copy of every room is added, and so is the person's room | A gallery sorted by kind | Developer | [Alvarez et al., 2020](https://arxiv.org/abs/2003.03377) |
| 8 | **Follow the person.** After a change to the room the score gets new goals. The search doesn't start again. "Restart" does that by hand | A search that never ends | Developer | [Alvarez et al., 2021](https://aeau.github.io/assets/papers/2021/alvarez2021-aiide01.pdf), [Alvarez et al., 2020](https://arxiv.org/abs/2003.03377) |
| 9 | **Change the axes.** The person picks two of seven qualities and how fine the grid is. The rooms are then sorted anew | [Axes chosen by people](../../general/search-based.md#SBS-7) | Developer | [Alvarez et al., 2020](https://arxiv.org/abs/2003.03377) |
| 10 | **Take a room.** It replaces the whole drawing, and the search goes on from there | All or nothing | Developer | [Alvarez et al., 2019](https://arxiv.org/abs/1906.05175) |

One sentence on speed is all that we found: the grid is filled "in a matter of seconds" ([Alvarez et al., 2019](https://arxiv.org/abs/1906.05175)).

**Before the grid.** The tool of 2017 offered six rooms to start with, and four new ones when a button was pressed. Two were bred from nothing and two from changed copies of the drawing, all towards the same mix of patterns ([Baldwin et al., 2017](https://www.pcgworkshop.com/archive/baldwin2017patternbased.pdf)). Its tests had 150 rooms, half of them for each kind, and 150 generations ([Baldwin et al., 2017](https://www.pcgworkshop.com/archive/baldwin2017patternbased.pdf)). In 2018 two boxes could be ticked: two of the four suggestions then aimed at symmetry, and two at likeness to the drawing ([Alvarez et al., FDG 2018](https://aeau.github.io/assets/papers/2018/alvarez2018-fdg02.pdf)). The grid replaced all this. Likeness and symmetry became axes ([Alvarez et al., 2019](https://arxiv.org/abs/1906.05175)).

### The seven axes

| Axis | What it counts | Source |
| --- | --- | --- |
| Symmetry | The share of walls that have a wall opposite, for the best of four mirrors | [Alvarez et al., 2020](https://arxiv.org/abs/2003.03377) |
| Similarity | The share of tiles that are the same as in the person's room | [Alvarez et al., 2020](https://arxiv.org/abs/2003.03377) |
| Number of spatial patterns | How many chambers, corridors, joints and single tiles the floor falls into | [Alvarez et al., 2020](https://arxiv.org/abs/2003.03377) |
| Number of larger patterns | How many treasure chambers, guard chambers and ambushes | [Alvarez et al., 2020](https://arxiv.org/abs/2003.03377) |
| Linearity | High if there are few ways from door to door | [Alvarez et al., 2020](https://arxiv.org/abs/2003.03377) |
| Inner similarity | How alike the clusters of enemies, treasures and walls are to those of the person's room, wherever they stand | [Alvarez et al., 2020](https://arxiv.org/abs/2003.03377) |
| Leniency | High if there are few enemies, much treasure and safe doors | [Alvarez et al., 2020](https://arxiv.org/abs/2003.03377) |

The first five are from 2019, the last two from 2020 ([Alvarez et al., 2019](https://arxiv.org/abs/1906.05175), [Alvarez et al., 2020](https://arxiv.org/abs/2003.03377)).

## What was measured on rooms

The authors ask how much of the space between the axes the search visits. They call it *coverage* ([Alvarez et al., 2020](https://arxiv.org/abs/2003.03377)). It can be counted for the two axes of the grid, or for all seven.

| Test | Result | Source |
| --- | --- | --- |
| Without a grid, 2017: 31 settings, 100 runs each, rooms of 12 × 12 tiles | A penalty for dead ends works. The share of the floor in dead ends falls from 38% to nearly none | [Baldwin et al., 2017](https://www.pcgworkshop.com/archive/baldwin2017patternbased.pdf) |
| Grid with two axes, 21 pairs, 5,000 generations | It covers 36% of the space of all seven axes on average, and 52% of its own two. Mean score 0.89 | [Alvarez et al., 2020](https://arxiv.org/abs/2003.03377) |
| Grid with all seven axes at once, 78,125 cells | It covers 52% of all seven. Mean score 0.78 | [Alvarez et al., 2020](https://arxiv.org/abs/2003.03377) |
| The older search with one score and no grid | It covers 22% of all seven. Mean score 0.92. It stopped finding new rooms after 13 generations | [Alvarez et al., 2020](https://arxiv.org/abs/2003.03377) |
| The person's room is an almost empty one or a more complex one | The mean score of new rooms stays between 0.92 and 0.94 | [Alvarez et al., 2020](https://arxiv.org/abs/2003.03377) |
| Three recorded drawings, made by the authors for the test, replayed with 100 generations for each step | The cells visited add up to 71% on average. New regions open when the drawing itself enters them | [Alvarez et al., 2021](https://aeau.github.io/assets/papers/2021/alvarez2021-aiide01.pdf) |

So a grid finds more kinds of rooms than the older search, at a small loss in score. That is a fair result, and MAP-Elites is made for it. Three limits:

- **The rival is the tool's own older search.** Random changes, or a search that starts anew, weren't tried. In 2021 the authors name a grid that doesn't adapt and other algorithms as the next things to compare ([Alvarez et al., 2021](https://aeau.github.io/assets/papers/2021/alvarez2021-aiide01.pdf)).
- **Coverage is counted on the axes.** Two rooms that differ in one tile count as two kinds if the tile moves them over a border. The authors say of rooms that differ in "one or a few steps" that they "could have a big impact on several dimensions" ([Alvarez, Font and Togelius, 2022](https://arxiv.org/abs/2004.01697)).
- **Some cells stay empty, or fill late.** With larger patterns and symmetry as axes, 8 of 25 cells were empty after 3,722 generations and one after 7,088 ([Alvarez et al., 2019](https://arxiv.org/abs/1906.05175)). In two printed grids of 15 cells with linearity as one axis, 5 and 4 are empty after more than 12,000 generations ([Alvarez et al., 2019](https://arxiv.org/abs/1906.05175), figures 7 and 8, our count).

We found no count of how different the shown rooms look. The 2019 paper says "No two rooms are the same" ([Alvarez et al., 2019](https://arxiv.org/abs/1906.05175)). So we counted.

## Is a full grid a choice?

### Two printed grids

The papers print whole grids. We read two of them tile by tile. Tiles hidden behind a printed score were left out, 3 to 6 in each pair.

| Printed grid | Rooms | To the most similar other room | Rooms with another within 4 tiles | The six best scores | The six farthest apart | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Number of spatial patterns and symmetry, after 2,090 generations | 25 | 11.1 tiles, middle value 8 | 3 of 25 | 5.5 | 30.7 | [Alvarez et al., 2019](https://arxiv.org/abs/1906.05175), figure 4, our reading |
| Number of larger patterns and symmetry, after 7,088 generations | 24 | 5.2 tiles, middle value 4 | 14 of 24 | 2.0 | 20.2 | [Alvarez et al., 2019](https://arxiv.org/abs/1906.05175), figure 6, our reading |

The last two columns ask how far each of six rooms is from the most similar of the other five.

A room has 91 tiles. In the second grid the rooms of a row often have the same walls, and differ in a guard or a gem that has moved into the next chamber. In 8 of 19 pairs that stand side by side no wall differs ([Alvarez et al., 2019](https://arxiv.org/abs/1906.05175), figure 6, our reading). That is what the axis asks for: one more treasure chamber needs one more gem. The first grid is more varied. Its axis counts the parts that walls make.

Both grids hold six rooms that are truly different. But somebody who takes the six best scores gets nearly the same room six times in the second grid, and close relatives in the first.

### How different are the rooms?

A person who works doesn't wait for 7,000 generations. So we built a small copy of the search, with the published numbers and simpler axes, and looked at the grid from its first update on. The axes are symmetry and the number of parts that walls make ([how it was made](#how-our-numbers-were-made)).

| What is on the drawing board | Generations | Cells filled, of 25 | From the drawing | To the most similar other shown room | Shown rooms with another within 4 tiles | Source |
| --- | --- | --- | --- | --- | --- | --- |
| The authors' nearly empty test room | 100 | 22 | 2.8 | 1.8 | 99% | [our model](#how-our-numbers-were-made) |
| The same | 5,000 | 25 | 5.2 | 2.6 | 94% | [our model](#how-our-numbers-were-made) |
| Drawings with some walls | 100 | 6.5 | 4.8 | 3.4 | 77% | [our model](#how-our-numbers-were-made) |
| The same | 1,000 | 25 | 13.0 | 4.7 | 55% | [our model](#how-our-numbers-were-made) |
| The same | 5,000 | 25 | 18.1 | 5.4 | 49% | [our model](#how-our-numbers-were-made) |

**This surprised us: the emptiest room fills the grid fastest.** One tile can turn a symmetric room into a crooked one if there are only two walls. So the grid is almost full at once, and every room in it is the same room with a speck or two. A count of full cells calls that variety. A person sees 22 pictures of one room.

With more walls the grid fills more slowly, and its rooms move away from the drawing. But neighbours stay close: after 1,000 generations two rooms side by side differ in 10 tiles on average, and more than half of all shown rooms have a near twin somewhere in the grid. The printed grid with larger patterns looks like ours, with 5.2 tiles to the nearest room against 5.0 in our model after 2,000 generations. The other one is more varied than ours, 11.1 against 5.2. Its real axis counts parts more finely, so our numbers for this pair may be too dark.

**What makes the difference?** We changed one thing at a time and let each way try about 2,000 rooms, as many as the search has tried at its first update. Then we took six rooms in three manners: the six with the best score, six that lie far apart among the best tenth of all rooms at hand, and six that lie far apart among the best rooms of the cells. The numbers are tiles to the most similar of the other five.

| Way | Cells filled | Six best scores | Far apart, from the best tenth | Far apart, one for each cell | Source |
| --- | --- | --- | --- | --- | --- |
| **The search as published**: grid, breeding, one tile at a time | 6.5 | 3.4 | 2.3 | 4.1 | [our model](#how-our-numbers-were-made) |
| The same, but larger changes | 16 | 8.1 | 8.5 | **18.1** | [our model](#how-our-numbers-were-made) |
| The same, but one list of 625 rooms in place of the grid | – | 2.0 | 2.6 | – | [our model](#how-our-numbers-were-made) |
| The same, but axes that mean nothing | 25 | 2.7 | 3.6 | 3.2 | [our model](#how-our-numbers-were-made) |
| No breeding: 2,000 changed copies, one tile each | 1.9 | 2.0 | 2.0 | 2.0 | [our model](#how-our-numbers-were-made) |
| No breeding, larger changes | 8.5 | 7.8 | **17.5** | 14.8 | [our model](#how-our-numbers-were-made) |
| The same with 110 copies | 5.4 | 9.1 | 10.6 | 13.6 | [our model](#how-our-numbers-were-made) |

- **The size of a change matters most.** If each change redraws 5 to 20% of the tiles in place of one tile, the same search fills 16 cells at its first update, and six far ones are 18 tiles apart. The price is a lower score, 0.61 in place of 0.93 ([our model](#how-our-numbers-were-made)).
- **Breeding adds less at first.** With larger changes but no search 8.5 cells are full in place of 16. Thinned out among the best tenth, these copies are 17.5 tiles apart, with a score of 0.83. But they are fewer kinds: the six lie in 2.7 cells on average, and not in six. Here the size of the change does the work, not the picking: six copies drawn by lot that differ from the drawing as much are 18.4 tiles apart ([our model](#how-our-numbers-were-made)).
- **The grid earns its place later.** After 1,000 generations its six best scores are 6.3 tiles apart. Without a grid they are 2.3 apart, and with axes that mean nothing 3.3. So the gain comes mostly from the axes, not from keeping 25 lists ([our model](#how-our-numbers-were-made)).
- **Picking matters at every age.** After 1,000 generations six rooms picked far apart are 12.7 tiles from each other, twice as much as the six best. It is a little better still to leave the drawing itself out of the comparison: in a repeat with another program the six were then 14.6 tiles apart in place of 13.7, and nearer to the drawing ([our model](#how-our-numbers-were-made)). Why that is so shows our [demo with six cakes](../../demos/six-cakes-that-look-the-same.html). In the first printed grid the six best scores are 5.5 tiles apart. The same grid holds six that are 30.7 apart ([Alvarez et al., 2019](https://arxiv.org/abs/1906.05175), figure 4, our reading).

**Do the axes matter?** Yes. After 1,000 generations, six rooms picked far apart, one for each cell:

| Axes | Cells filled, of 25 | Six far apart, tiles to the most similar | Source |
| --- | --- | --- | --- |
| Left and top (both ours) | 24 | 15.4 | [our model](#how-our-numbers-were-made) |
| Symmetry and left (one ours) | 23 | 15.1 | [our model](#how-our-numbers-were-made) |
| Symmetry and number of parts | 25 | 12.7 | [our model](#how-our-numbers-were-made) |
| Symmetry and likeness | 10 | 10.5 | [our model](#how-our-numbers-were-made) |
| Share of walls and left (both ours) | 12 | 10.1 | [our model](#how-our-numbers-were-made) |
| Likeness and number of parts | 10 | 9.0 | [our model](#how-our-numbers-were-made) |
| Symmetry and larger patterns | 11 | 8.4 | [our model](#how-our-numbers-were-made) |
| Number of parts and larger patterns | 9 | 7.8 | [our model](#how-our-numbers-were-made) |

Among the tool's own axes, symmetry with the number of parts does best. The authors count both among the four that explore most, and the number of larger patterns, too ([Alvarez et al., 2020](https://arxiv.org/abs/2003.03377)). In our model that last one fills few cells, and its rooms differ by a guard or a gem. The two axes at the top are ours. They ask only where the walls stand, left or right and top or bottom. A room with its walls on the left and one with its walls on the right must differ in their walls. A tool could offer such a pair at little cost (our suggestion; we found nobody who tried it).

**Is it our guess?** We varied the number of children, the chance of a change, the size of the first changes, the size of the grid and its lists, what happens to copies and to ties, and how parts are counted. As long as one tile changes at a time, the nearest other room on show stays 2.6 to 4.9 tiles away at the first update, and 3.3 to 6.9 after 1,000 generations. Larger changes help most, with 4.7 to 8.7 at the first update. A grid of 3 × 3 has rooms further apart, 5.4 tiles at first, but only three of them ([our model](#how-our-numbers-were-made)).

### The grid lags behind the pen

The search isn't started again when the person draws. Only its goals change ([Alvarez et al., 2021](https://aeau.github.io/assets/papers/2021/alvarez2021-aiide01.pdf)). The authors call this adapting, and found new rooms after every step of three recorded drawings ([Alvarez et al., 2021](https://aeau.github.io/assets/papers/2021/alvarez2021-aiide01.pdf)). They didn't ask whether those rooms hold what was drawn. So we did. Somebody paints a straight wall of four tiles on free floor. After the next 100 generations we look at the rooms on show:

| What the grid does | Shown rooms that have the whole wall | Rooms on show | Source |
| --- | --- | --- | --- |
| Goes on, after 100 generations of work | 19% | 12 | [our model](#how-our-numbers-were-made) |
| Goes on, after 1,000 generations of work | **3%** | 25 | [our model](#how-our-numbers-were-made) |
| The same, and the person waits 1,000 generations more | 8% | 25 | [our model](#how-our-numbers-were-made) |
| Starts again from the new drawing | 58% | 5 | [our model](#how-our-numbers-were-made) |
| Paints the wall into every room that it has, and goes on | **93%** | 18 | [our model](#how-our-numbers-were-made) |

With two other pairs of axes, likeness or larger patterns with symmetry, it is 11% in place of 3%. 1,000 fresh copies of the new drawing, added to the old grid, bring it from 3 to 6% ([our model](#how-our-numbers-were-made)).

A room that was bred from the old drawing has no reason to get the new wall. The score asks for the right share of open floor, not for this wall. So the grid keeps its old rooms, and the drawing itself is one voice among hundreds. In the tool a person can wait, draw a lock over the wall, or press "Restart" ([Alvarez et al., 2020](https://arxiv.org/abs/2003.03377)). The first costs time. What the second does with rooms that are already in the grid isn't told. The third throws away the rooms that somebody has just looked at. It shows 5 rooms at first, and all 25 cells are full again only after about 1,000 generations ([demo](../../demos/the-hedge-that-nobody-copied.html)).

**There is a simple way out, with a price.** Paint the same four tiles into every room of the grid, check that each still works, sort them anew, and go on. The program knows which tiles they are. After another 1,000 generations 64% of the rooms still have the wall, because the search may change those tiles again ([our model](#how-our-numbers-were-made)). A lock on them stops that.

The price is variety. At once about one shown room in ten no longer works, because the wall cuts something off. Three of four move to another cell, and the 25 pictures are only about ten kinds. With a lock 22 of the 25 cells are full after 1,000 generations, and all 22 rooms have the wall ([demo](../../demos/the-hedge-that-nobody-copied.html)).

The demo below plays this with a wombat that draws a garden and a bowerbird that breeds others beside it.

<div class="demo" data-demo="the-hedge-that-nobody-copied" data-step="3" data-steps="3-7" markdown>

[Interactive demo: The hedge that nobody copied, steps 3 to 7](../../demos/the-hedge-that-nobody-copied.html#step=3&steps=3-7)

</div>

This may explain what happened in 2022, when people saw their new walls painted over with floor ([Larsson et al., 2022](https://aeau.github.io/assets/papers/2022/larsson2022-aiide02.pdf)). If the 20 shown rooms most like the drawing vote on the four new tiles, 83 to 97% of these lose to floor or something else, depending on the axes ([our model](#how-our-numbers-were-made)). That is a guess about the real tool. It compares rooms on seven axes, and nobody tells how long the search ran between two turns. The complaint of 2017, that suggestions looked unrelated to the drawing, must have another cause. That tool had no grid, and bred its rooms afresh each time ([Baldwin et al., 2017](https://www.pcgworkshop.com/archive/baldwin2017patternbased.pdf)).

## What people did with it

All of these are studies by the makers. None has a group that worked without suggestions, or with random ones (our reading of the five papers). Sean Walton and two colleagues say the same of two of them, and miss a "rigorous qualitative analysis" ([Walton, Rahat and Stovold, 2021](https://arxiv.org/abs/2005.07478)).

| Study | Who | What they did | What came out | Source |
| --- | --- | --- | --- | --- |
| 2017, first tool with patterns | Five people from game companies: level design, programming, animation, user research | Three rooms each, 11 × 11 tiles, with an observer and an interview | Four of five called it interesting and time-saving. None used the overlay of patterns often. Three wanted the parts that they had drawn left alone. Two found that the suggestions "appeared to be unrelated to the edited room" | [Baldwin et al., 2017](https://www.pcgworkshop.com/archive/baldwin2017patternbased.pdf) |
| 2018, whole dungeons | Five people: three in user experience research, one of them also a data scientist, one new in game user research, one who coordinates e-sports events | A dungeon of 3 × 3 rooms in about ten minutes, then an interview | Suggestions "primarily acted as inspirations". The most common wish was more control over them | [Alvarez et al., FDG 2018](https://aeau.github.io/assets/papers/2018/alvarez2018-fdg02.pdf) |
| 2020, learning from choices | 15 students of game design | A dungeon each, as long as they liked | 105 rooms, 43 suggestions taken, mostly when the dungeon was nearly done | [Alvarez and Font, 2020](https://arxiv.org/abs/2003.03268) |
| 2021, quests | Two developers and four former students | A quest by hand, one by the program, and one together | The quest made by the program alone felt random. As a source of ideas the program was welcome, but people seldom took its proposals as they were | [Alvarez et al., Questgram, 2021](https://aeau.github.io/assets/papers/2021/alvarez2021-fdg03.pdf) |
| 2022, a program that paints too | One professional designer and seven students | Two rooms with each of three versions | See below | [Larsson et al., 2022](https://aeau.github.io/assets/papers/2022/larsson2022-aiide02.pdf) |

43 suggestions for 105 rooms is one for every two or three rooms (our division). In [Sentient Sketchbook](../sentient-sketchbook/README.md#do-people-use-them) five people took 22 for 24 maps. So a grid that is always there didn't bring more use, although other people and other tasks make this a rough comparison (our remark). The authors of the 2018 study sum up their testers: they would rather give up some variety than control. "Controllability is preferred than expressivity", because "the users continuously try to impose their vision" ([Alvarez et al., FDG 2018](https://aeau.github.io/assets/papers/2018/alvarez2018-fdg02.pdf)).

Its abstract speaks of professional game developers ([Alvarez et al., FDG 2018](https://aeau.github.io/assets/papers/2018/alvarez2018-fdg02.pdf)). By the descriptions in the paper none of the five was a level designer (our reading).

### When the program paints along

In the study of 2022 person and program take turns. In the first version the program only marks tiles that it would change, and the person clicks on those they want. In the second it paints them itself. In the third the person can't paint over what the program has painted ([Larsson et al., 2022](https://aeau.github.io/assets/papers/2022/larsson2022-aiide02.pdf)).

| | Proposes | Paints | Paints, and the person can't undo it | Source |
| --- | --- | --- | --- | --- |
| Tiles in the finished room that aren't the program's | 86% | 49% | 32% | [Larsson et al., 2022](https://aeau.github.io/assets/papers/2022/larsson2022-aiide02.pdf) |
| Tiles of the person that the program replaced, for each room | 3 | 25 | 19 | [Larsson et al., 2022](https://aeau.github.io/assets/papers/2022/larsson2022-aiide02.pdf) |
| Liked best by | 4 people | 2 people | 1 person | [Larsson et al., 2022](https://aeau.github.io/assets/papers/2022/larsson2022-aiide02.pdf) |

The eighth person liked the first and the third best, for different jobs. The third version was also "the most disliked" ([Larsson et al., 2022](https://aeau.github.io/assets/papers/2022/larsson2022-aiide02.pdf)). Five people called the program's behaviour random. Many were annoyed that it put floor over their walls, treasures and enemies. One tester lost a boss in the corner twice, and finished the room without one ([Larsson et al., 2022](https://aeau.github.io/assets/papers/2022/larsson2022-aiide02.pdf)).

Why floor? The program takes the 20 rooms of its grid that are nearest to the drawing on the seven axes. Around the place where the person has just painted, it uses the tile that is most common in those rooms ([Larsson et al., 2022](https://aeau.github.io/assets/papers/2022/larsson2022-aiide02.pdf)). The authors see one cause in this vote, because it counts a floor tile as much as a wall, and another in two of the axes, which may favour open rooms ([Larsson et al., 2022](https://aeau.github.io/assets/papers/2022/larsson2022-aiide02.pdf)). Our model points to a third: most of those rooms descend from the drawing as it was before the wall. Their age isn't the point. If only rooms may vote that were bred after the stroke, 96% of the wall is lost in place of 97% ([demo](../../demos/the-hedge-that-nobody-copied.html)). If 20 rooms of a grid that has run for a while vote on a new wall, 83 to 97% of its tiles become something else ([our model](#the-grid-lags-behind-the-pen)). A lock would have helped, and the authors name it as the next thing to try ([Larsson et al., 2022](https://aeau.github.io/assets/papers/2022/larsson2022-aiide02.pdf)).

The last three steps of the demo let twenty gardens vote, draw twelve small strokes while the helper works, and compare ten ways.

<div class="demo" data-demo="the-hedge-that-nobody-copied" data-step="8" data-steps="8-10" markdown>

[Interactive demo: The hedge that nobody copied, steps 8 to 10](../../demos/the-hedge-that-nobody-copied.html#step=8&steps=8-10)

</div>

## Learning a designer's taste

| Model | Learns from | What it does | Tried on | Source |
| --- | --- | --- | --- | --- |
| Preference model, 2020 | Each suggestion taken. All rooms in the grid get a mark: 1 for the one taken, 0.2 less for each cell further away. At most 625 rooms | A small network guesses the mark of new rooms. It can make up to half of the score, the more the surer it is | 15 students. With 43 suggestions taken there was too little "to be able to draw accurate conclusions from the study" | [Alvarez and Font, 2020](https://arxiv.org/abs/2003.03268) |
| Styles and *designer personas*, 2022 | Every step in the drawing of 180 rooms, 8,196 pictures in all | Sorts them into 12 kinds of rooms, and finds four common ways from kind to kind, such as walls first, then content | Recordings of 40 people: 15 students, and 25 researchers from industry and universities. Then three rooms drawn for the test: two fitted one of the ways, the third fitted two | [Alvarez, Font and Togelius, 2022](https://arxiv.org/abs/2004.01697) |

The authors list what went wrong with the first one, and the list is worth reading. People took suggestions as a step on the way, not because they liked them. Beginners changed their minds often. The marks change their meaning as soon as somebody picks other axes. And two rooms that differ in "a single different tile" can stand far apart in the grid, so that one gets a high mark and the other a low one ([Alvarez and Font, 2020](https://arxiv.org/abs/2003.03268)). That is the same trouble as with [full grids](#two-printed-grids).

The second model turns this round. It doesn't wait for a choice, and it keeps the map of styles still while the person moves over it ([Alvarez and Font, 2020](https://arxiv.org/abs/2003.03268), [Alvarez, Font and Togelius, 2022](https://arxiv.org/abs/2004.01697)). In 2022 its use inside the tool was still a plan ([Alvarez, Font and Togelius, 2022](https://arxiv.org/abs/2004.01697)). We found no test of it with people. The kinds and the ways got their names from the authors, who also chose 12 kinds over 9 although 9 scored better, because they wanted finer steps ([Alvarez, Font and Togelius, 2022](https://arxiv.org/abs/2004.01697)).

**Others tried the idea on more people.** A team around Roberto Gallotta built a generator of spaceships for the game Space Engineers. It is based on the same kind of grid, and learns from what a person picks. Players downloaded it, and 52 answers could be used. The learned version did no better than three plain ones, among them one that picks at random. The team's first explanation is that the ships "were not too different from each other". A player wrote of "a couple of variations of a fairly similar shape" ([Gallotta et al., 2023](https://arxiv.org/abs/2210.13839)). A tool by Sean Walton and two colleagues, which breeds suggestions without a grid, heard the same from some of its testers: "all too similar to each other" ([Walton, Rahat and Stovold, 2021](https://arxiv.org/abs/2005.07478)).

## What came of it

| Version or relative | What changed in generation | Source |
| --- | --- | --- |
| 2016, Evolutionary World Designer | The project before. It breeds the plan of a world and how many enemies and treasures each room holds, but no room from the inside (Developer) | [Baldwin et al., 2017](https://www.pcgworkshop.com/archive/baldwin2017patternbased.pdf) |
| 2017 | Rooms from patterns. First the small ones, then chambers with a purpose and a tool to paint with (Developer) | [Baldwin et al., 2017](https://www.pcgworkshop.com/archive/baldwin2017patternbased.pdf) |
| 2018 | Dungeons of up to 7 × 7 rooms. Locks, symmetry and likeness to the drawing (Developer) | [Alvarez et al., FDG 2018](https://aeau.github.io/assets/papers/2018/alvarez2018-fdg02.pdf), [Alvarez et al., on aesthetics, 2018](https://aeau.github.io/assets/papers/2018/alvarez2018-fdg01.pdf) |
| 2019 | A free net of rooms, and the grid that never stops (Developer) | [Alvarez et al., 2019](https://arxiv.org/abs/1906.05175) |
| 2020 | Seven axes, and the preference model. A goal for the dungeon, such as beating a boss, is placed by rules: first in dead ends, then far from the start (Developer) | [Alvarez et al., 2020](https://arxiv.org/abs/2003.03377), [Alvarez and Font, 2020](https://arxiv.org/abs/2003.03268), [Tolinsson et al., 2020](https://aeau.github.io/assets/papers/2020/tolFlod2020-chiplay01.pdf) |
| 2021, Questgram | Quests from a grammar, tied to what stands in the rooms. If a room changes so that a quest no longer works, the person is told (Developer) | [Alvarez et al., Questgram, 2021](https://aeau.github.io/assets/papers/2021/alvarez2021-fdg03.pdf) |
| 2022, Story Designer | Plots as nets of well-known story elements, bred in the same kind of grid. The dungeon limits which plots are possible. Tested without people (Developer) | [Alvarez et al., Story Designer, 2022](https://arxiv.org/abs/2210.09294), [Alvarez and Font, TropeTwist, 2022](https://arxiv.org/abs/2204.09672) |
| 2022, the last papers on rooms | Styles, and the program as a colleague (Developer) | [Alvarez, Font and Togelius, 2022](https://arxiv.org/abs/2004.01697), [Larsson et al., 2022](https://aeau.github.io/assets/papers/2022/larsson2022-aiide02.pdf) |
| 2023, spaceships | Other makers use the grid with people for another game (Developer of another tool) | [Gallotta et al., 2023](https://arxiv.org/abs/2210.13839) |

The papers name the Evolutionary World Designer as the start of this tool. They list Sentient Sketchbook as a related one, and take from its makers the idea of a model of the designer ([Baldwin et al., 2017](https://www.pcgworkshop.com/archive/baldwin2017patternbased.pdf), [Alvarez, Font and Togelius, 2022](https://arxiv.org/abs/2004.01697)). We found no published game that names the tool.

## Family

The grid with two populations comes from Talakat: the makers "took as a starting point" the version by Khalifa and others ([Alvarez et al., 2019](https://arxiv.org/abs/1906.05175)). The same grid was taken up for [Baba is Y'all](../baba-is-yall/README.md).

<!-- lineage:talakat -->

| Game | Year | Descends from | What it changed in generation | Evidence | Source |
| --- | --- | --- | --- | --- | --- |
| [Talakat](../talakat/README.md) | 2018 | — | The first of this family, a research project: fights against bosses that shoot patterns, bred in a map of different kinds of level with two groups in every cell, those that work and those that break a rule | Developer | [Khalifa et al., 2018](https://arxiv.org/abs/1806.04718) |
| Evolutionary Dungeon Designer | 2019 | Talakat (influence) | Takes over the map with two groups of rooms in each cell, and lets it run without end beside a person's drawing, with dimensions that the person chooses | Developer | [Alvarez et al., 2019](https://arxiv.org/abs/1906.05175) |
| [Baba is Y'all](../baba-is-yall/README.md) | 2020 | Talakat (influence) | Takes over the map with two groups of levels in each cell. Here people and a program fill it together, and nothing that hasn't been solved gets in | Developer | [Charity et al., 2020](https://arxiv.org/abs/2003.14294) |

<!-- /lineage:talakat -->

## Where the accounts differ

| Question | One account | Another account | Source |
| --- | --- | --- | --- |
| When does a room work? | It has at least one treasure and one enemy, and ways to all of them (2017) | Every place that one can stand on can be reached (2019 and 2021). An empty room is fine | [Baldwin et al., 2017](https://www.pcgworkshop.com/archive/baldwin2017patternbased.pdf), [Alvarez et al., 2019](https://arxiv.org/abs/1906.05175), [Alvarez et al., 2021](https://aeau.github.io/assets/papers/2021/alvarez2021-aiide01.pdf) |
| How good are the rooms of the grid? | 0.89 on average, in a table | Between 0.92 and 0.94, in the text on a figure of the same paper. The table may count otherwise. The paper doesn't say | [Alvarez et al., 2020](https://arxiv.org/abs/2003.03377) |
| How much does a grid cover while somebody draws? | 70.9% on average, in the text | The three averages in the table give 70.4% (our sum) | [Alvarez et al., 2021](https://aeau.github.io/assets/papers/2021/alvarez2021-aiide01.pdf) |
| Is that better than a grid left alone? | "A clear advantage" over the 52.4% of 2020 | The two aren't counted alike. The new figure adds up all the steps of a drawing, and is a share of "the maximum amount in our experiments" (our reading) | [Alvarez et al., 2021](https://aeau.github.io/assets/papers/2021/alvarez2021-aiide01.pdf), [Alvarez et al., 2020](https://arxiv.org/abs/2003.03377) |
| Which settings gave many chambers, and which few? | The text compares a setup "generating mainly chambers" with one with few | The captions of both figures print the same settings | [Baldwin et al., 2017](https://www.pcgworkshop.com/archive/baldwin2017patternbased.pdf), figures 14 and 16 |
| Who chooses the parents? | The search does. "The user does not directly evaluate individuals" (the makers) | "The user guides the selection of parents at every iteration" (the makers of the spaceship tool, on the same method) | [Alvarez et al., 2020](https://arxiv.org/abs/2003.03377), [Gallotta et al., 2023](https://arxiv.org/abs/2210.13839) |

## What the sources don't say

In what we could read, nobody says how many rooms the program makes in a second, how often people changed the axes, or whether anybody used the grid better than a plain list. Nobody says what happens in the grid when a tile is locked that the rooms already there don't have. And nobody compares the suggestions with random changes in front of people. For another tool that has been done, and evolved suggestions were changed far more than random ones ([Walton, Rahat and Stovold, 2021](https://arxiv.org/abs/2005.07478)).

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Describe what you generate in the words that designers use, and let the score follow what they have just drawn. Then a suggestion has the right mix of parts, if not the right look | [`SBS-1`](../../general/search-based.md#SBS-1) | [Baldwin et al., 2017](https://www.pcgworkshop.com/archive/baldwin2017patternbased.pdf), [Alvarez et al., 2020](https://arxiv.org/abs/2003.03377) |
| Check that every tile can be reached, in the whole dungeon and not only room by room. Keep rooms that fail in a list of their own, and don't show them | [`SBS-5`](../../general/search-based.md#SBS-5), [`DUNG-3`](../../specific/dungeons/README.md#DUNG-3) | [Alvarez et al., 2019](https://arxiv.org/abs/1906.05175), [Alvarez et al., 2021](https://aeau.github.io/assets/papers/2021/alvarez2021-aiide01.pdf) |
| A grid of kinds beats a single score when you need variety. But choose axes that count something large, such as the parts that walls make, and check the shown results in tiles, not only by the number of full cells | [`SBS-6`](../../general/search-based.md#SBS-6), [`SBS-7`](../../general/search-based.md#SBS-7), [`TAX-6`](../../general/taxonomy.md#TAX-6) | [Alvarez et al., 2020](https://arxiv.org/abs/2003.03377), [Alvarez, Font and Togelius, 2022](https://arxiv.org/abs/2004.01697), [our model](#how-different-are-the-rooms) |
| If a person has to choose, don't show the best six of the grid. Pick rooms that lie far apart, and change more than one tile at a time in the first seconds | [`SBS-39`](../../general/search-based.md#SBS-39) | [Alvarez et al., 2019](https://arxiv.org/abs/1906.05175), figure 6 (our reading), [Gallotta et al., 2023](https://arxiv.org/abs/2210.13839), [our model](#how-different-are-the-rooms) |
| Let people lock what they like. Three of five asked for it in 2017, and in 2022 people were most annoyed when their walls disappeared | [`SBS-30`](../../general/search-based.md#SBS-30), [`TAX-61`](../../general/taxonomy.md#TAX-61) | [Baldwin et al., 2017](https://www.pcgworkshop.com/archive/baldwin2017patternbased.pdf), [Alvarez et al., on aesthetics, 2018](https://aeau.github.io/assets/papers/2018/alvarez2018-fdg01.pdf), [Larsson et al., 2022](https://aeau.github.io/assets/papers/2022/larsson2022-aiide02.pdf) |
| If a search goes on while a person draws, carry each stroke into the candidates that you keep, or start again. A new goal alone changes them slowly | [`SBS-30`](../../general/search-based.md#SBS-30) | [Baldwin et al., 2017](https://www.pcgworkshop.com/archive/baldwin2017patternbased.pdf), [Larsson et al., 2022](https://aeau.github.io/assets/papers/2022/larsson2022-aiide02.pdf), [our model](#the-grid-lags-behind-the-pen) |
| Let the program propose, and let the person decide tile by tile. More say for the program gave more frustration in the one test of it | [`TAX-95`](../../general/taxonomy.md#TAX-95), [`TAX-61`](../../general/taxonomy.md#TAX-61) | [Larsson et al., 2022](https://aeau.github.io/assets/papers/2022/larsson2022-aiide02.pdf) |
| Count how often people take what the program offers before you build a model on it | [`TAX-25`](../../general/taxonomy.md#TAX-25), [`SBS-37`](../../general/search-based.md#SBS-37) | [Alvarez and Font, 2020](https://arxiv.org/abs/2003.03268) |

## How our numbers were made

The model is ours, not the tool's. It has the published size and steps of the search. The score and two of the axes are simpler than the real ones, because the paper with their details couldn't be opened.

**The drawings.** 13 × 7 tiles, with doors at the places of the authors' test rooms: in the top row the tenth tile, in the left column the fourth, in the bottom row the fifth. Three straight walls, lying or standing, each 2 to 5 tiles long and each with its mirror image on the other side. Then four treasures and three enemies on random floor tiles. If a door is covered or a floor tile is cut off, everything is drawn again. We also use the authors' two test rooms ([Alvarez et al., 2020](https://arxiv.org/abs/2003.03377), figure 2). Their *basic* room has two wall tiles, two treasures and one enemy, so it is nearly empty.

**A change.** One of the 88 tiles that aren't doors turns into one of the three other kinds, each with the same chance. A door is never drawn. *Larger changes* repeat this for 5 to 20% of the 88 tiles, one after the other, so that a tile can be hit twice. In the tables the published search changes one tile at a time, also in its first 1,000 copies. The paper gives one tile for the later changes, and doesn't say how much the first copies are changed. We varied that.

**Kinds of ground.** A tile belongs to a chamber if it lies in any 3 × 3 square without a wall. Chamber tiles that touch form one chamber. Of the other tiles, those with at most one open side, or with two that face each other, are corridor, and corridor tiles that touch form one corridor. All others are joints, and each counts by itself. The *number of parts* is the sum of all three, divided by 20. The larger patterns are treasure chambers, guard chambers and ambushes, divided by 8 as in the paper. For the ambush the main door is the one in the top row.

**The other axes.** Symmetry is the share of walls with a wall opposite, for the better of the two mirrors along the sides. We left out the slanting ones, which don't fit a room that isn't square. Without walls it is 1. Likeness is the share of equal tiles. *Share of walls* is their number divided by 44. *Left* and *top* are the shares of the walls in the left and the upper half, where the middle line counts half. *Meaningless* axes are two numbers worked out from all tiles, which change completely with each tile. A cell's borders are at 0.2, 0.4, 0.6 and 0.8, and a value on a border belongs to the lower cell.

**The score.** Half is for the ground: 1 minus the difference between the share of chamber tiles in the room and in the drawing, divided by the larger of the drawing's share and its rest. The other half goes with 2/5 each to the numbers of enemies and treasures, again compared with the drawing, and with 1/5 to the doors. A door counts by the way to the nearest enemy, up to ten steps, and this too is compared with the drawing. A room that is cut off somewhere scores by the share of floor that can be reached from the top door.

**After a stroke.** The new drawing goes into the grid at once. All rooms are scored against it and sorted anew, and then the search goes on. The shares in the table on the wall are worked out for each drawing first and then averaged.

**The search.** 1,000 changed copies are sorted in. In each generation, for each of the two kinds of rooms, five parents are found: draw a cell that isn't empty, draw a number between 1 and the number of its rooms, draw that many rooms from it, and take the best. Each parent and the next one, in a ring, give one child: the first room with a stretch from the second, between two random cuts, row after row. With a chance of 30% the child is changed. A room that is already in the cell is dropped. Then each cell keeps its best 25, and among equals the older ones. After every 100 generations the best room of each cell is shown, without the drawing itself. Then a changed copy of every room is added, and the drawing too. That makes about 1,900 rooms until the first update.

**Picking.** *Far apart* means: take the room that differs most from the drawing, then always the one whose nearest neighbour among those chosen, the drawing included, is furthest away. All distances count tiles that differ, of 91.

**What each way may know.** All of it is at hand in the tool: the drawing, the tiles that somebody has just painted, the rooms that the search has made, their scores and their cells. Nothing uses what people think of a room.

**Amount.** The rows for the published search, for larger changes and for crowds rest on 1,000 drawings each. The rows without a grid, with meaningless axes and with copies changed by one tile have 500, the pairs of axes 300, and 5,000 generations and the authors' test rooms 200. The wall has 600 drawings, and 400 for the two other pairs of axes. Each changed setting has 200.

**Checks.** A second program, written apart in another language and with another way to store rooms and to find connections, repeated the main rows of the tables with 60 to 300 drawings each. Its distances lie within 0.8 tiles of the first program's, and its shares for the wall within 6 points. A third program was written from this description alone and repeated the main rows with 200 to 500 drawings. Its distances lie within 1.4 tiles. 92 to 94% of its rooms had the wall when it was painted into every room. At first only 2 to 6% took it up in place of 3 to 11%. The cause was a gap in this description: it didn't say that the way from a door to the nearest enemy is compared with the drawing. Since that is mended, the program gives 2 to 11%, and a fourth one, written for the demo, 3 to 11%. The rows on copies drawn by lot and on leaving the drawing out come from this program alone. The printed grids were read by one program and checked by a second one and by eye.

**What it leaves out.** People, above all. A tile that opens a second way matters more than five that stand in a corner, and we count each as one. Rooms made by many small changes look untidy, whatever their distance. The real score is finer than ours, which may give the grid other favourites. And a person who sees 25 pictures at once may find a good one among near twins.

## Further reading

- `6` [Evaluating Mixed-Initiative Procedural Level Design Tools using a Triple-Blind Mixed-Method User Study](https://arxiv.org/abs/2005.07478) (Sean P. Walton, Alma A. M. Rahat and James Stovold, 2021): evolved against random suggestions, in front of people. The test that this tool never had.
- `5` [Preference-Learning Emitters for Mixed-Initiative Quality-Diversity Algorithms](https://arxiv.org/abs/2210.13839) (Roberto Gallotta, Kai Arulkumaran and L. B. Soros, 2023): the same kind of grid for spaceships, with 52 usable answers from players and an honest result.
- `5` [Towards Friendly Mixed Initiative Procedural Content Generation: Three Pillars of Industry](https://arxiv.org/abs/2005.09324) (Gorm Lai, William Latham and Frederic Fol Leymarie, 2020): the changes of this tool from 2017 to 2019, seen from outside.
- `4` [Story Designer: Towards a Mixed-Initiative Tool to Create Narrative Structures](https://arxiv.org/abs/2210.09294) (Alvarez, Font and Togelius, FDG 2022; Developer): the grid used for plots.
- `4` [To Make Sense of Procedurally Generated Dungeons](https://aeau.github.io/assets/papers/2020/tolFlod2020-chiplay01.pdf) (Simon Tolinsson, Alexander Flodhag, Alvarez and Font, CHI PLAY 2020; Developer): four pages on where to put the goal of a dungeon.
