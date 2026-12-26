# Rush Hour: half a million traffic jams, and forty on cards

Rush Hour is a sliding puzzle for one person. Cars and trucks stand on a board of 6 by 6 squares, and each can only drive forwards and backwards. The player shifts them about until the red car can leave through a gap on the right. Nob Yoshigahara invented it in the 1970s, and it has been sold in the United States since 1996 ([Fogleman, 2018](https://www.michaelfogleman.com/rush/)). Its publisher, Binary Arts, took the name ThinkFun in 2004 ([Ritchie, 2011](https://www.gamedeveloper.com/business/fun-thoughts-on-the-future)). The puzzles, called challenges, are printed on a deck of 40 cards ([Stamp et al., 2001](https://www.cs.sjsu.edu/~stamp/cv/papers/rh.pdf)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

The rules fit into two sentences, and the board is just small enough for a computer to look at every jam there is. Several people have done that. So what a generator finds can be compared with all there is to find. Four things make it worth a page:

- **Nearly everything is dull.** There are 40 billion ways to fill the board. A strict filter leaves 476,118 puzzles, and half of these are solved in 11 moves or fewer ([van Assema, 2014](https://staff.fnwi.uva.nl/b.bredeweg/pdf/BSc/20132014/VanAssema.pdf), [Fogleman, 2018](https://www.michaelfogleman.com/rush/)).
- **The hardest puzzle needs 51 moves, and it had been printed all along.** Two complete searches found it, in 2014 and 2018. By our reading it had been card 40 of the first deck, by 2001 at the latest ([below](#the-hardest-one-was-on-a-card); [Stamp et al., 2001](https://www.cs.sjsu.edu/~stamp/cv/papers/rh.pdf)).
- **A search that climbs from board to board misses the top.** Fogleman was "unsatisfied with the results" of his and then listed everything ([Fogleman, 2018](https://www.michaelfogleman.com/rush/)). Our model shows [why](#what-a-climb-misses).
- **The makers and an outsider want the same things.** 38 of the 40 cards of a later deck pass every test of Fogleman's program (this page's own count, after [fogleman/rush, cmd/forty](https://github.com/fogleman/rush/blob/3e3b8396891d1802b30cb3129ae31fdedb319480/cmd/forty/main.go)).

**Terms.** A *vehicle* is a car, two squares long, or a truck, three squares long. A *move* slides one vehicle as far as the player likes. A *step* slides it by one square. A *cluster* is a set of positions that can all be reached from one another. The *farthest* position of a cluster is the one that needs most moves to a solution. A *family* is all boards with the same cars and trucks, in the same order, in each row and column. Sliding never leads out of a family, but one family can hold several clusters. A vehicle is *idle* if the puzzle gets no shorter without it.

**A note on evidence.** Only a few sentences by the makers could be found. Most of this page rests on people who studied the puzzle from outside and wrote about their own programs. Fogleman's code is public under the MIT licence and was read as text at commit 3e3b839 of June 2024. *This page's own* marks counts and models with [code of our own](#how-our-counts-were-made). The printed cards were only measured. None of them is shown or described here.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Nob Yoshigahara, with collaborators for the challenges. Binary Arts, now ThinkFun, 1996 (Developer, Analysis) | [ThinkFun, 2010](https://www.prnewswire.com/news-releases/thinkfun-launches-universal-rush-hour-app-for-ipadtm-90347174.html), [Fogleman, 2018](https://www.michaelfogleman.com/rush/) |
| Generates | Starting positions for a sliding puzzle ([puzzles](../../specific/puzzles/README.md); game scenarios in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers)) | [Fogleman, 2018](https://www.michaelfogleman.com/rush/) |
| When | Long before play. The results are printed, or shipped as a list (Developer) | [ThinkFun, 2010](https://www.prnewswire.com/news-releases/thinkfun-launches-universal-rush-hour-app-for-ipadtm-90347174.html), [Fogleman, 2018](https://www.michaelfogleman.com/rush/) |
| Seed | None. A complete list needs no chance (Developer: code) | [enumerator.cpp](https://github.com/fogleman/rush/blob/3e3b8396891d1802b30cb3129ae31fdedb319480/cpp/src/enumerator.cpp) |
| Approach | Complete search, then a filter. Others change boards step by step, or draw at random and test ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes)) (Developer) | [Fogleman, 2018](https://www.michaelfogleman.com/rush/), [de Batz de Trenquelleon et al.](https://www.lamsade.dauphine.fr/~cazenave/papers/RushHour.pdf) |
| Size | 27 billion boards by Fogleman's rules, 476,118 puzzles, 3 hours and 10 minutes on a desktop computer (Developer) | [Fogleman, 2018](https://www.michaelfogleman.com/rush/) |

## Adopted references

- `7` [On the Hardness of 6x6 Rush Hour](https://staff.fnwi.uva.nl/b.bredeweg/pdf/BSc/20132014/VanAssema.pdf) (Jelle van Assema, bachelor's thesis, University of Amsterdam, 2014, supervised by Daan van den Berg; Developer of the search): the first complete count that we could read, why it differs from an earlier one, and doubts about the number of moves as a measure.
- `7` [What Determines Difficulty of Transport Puzzles?](https://www.fi.muni.cz/~xpelanek/publications/flairs-transport.pdf) (Petr Jarušek and Radek Pelánek, FLAIRS 2011, authors' copy; Analysis): how long people take for 45 Rush Hour puzzles, and which numbers predict it.
- `6` [Solving Rush Hour, the Puzzle](https://www.michaelfogleman.com/rush/) (Michael Fogleman, July 2018; Developer of the search): how to list all puzzles, what makes one interesting, the hardest ones, and the whole list to download. **Start here.**
- `6` [Rush Hour and Dijkstra's Algorithm](https://www.cs.sjsu.edu/~stamp/cv/papers/rh.pdf) (Mark Stamp, Brad Engel, McIntosh Ewell and Victor Morrow, Graph Theory Notes of New York 40, 2001, author's copy; Analysis): the first deck, solved and measured.
- `5` [fogleman/rush](https://github.com/fogleman/rush) (Michael Fogleman, 2018, MIT licence; Developer: source code): generator, solver and complete search. Its history shows what he tried first.
- `5` [ThinkFun Launches Universal Rush Hour App For iPad](https://www.prnewswire.com/news-releases/thinkfun-launches-universal-rush-hour-app-for-ipadtm-90347174.html) (ThinkFun, press release, 9 April 2010; Developer): who made the printed challenges, and a program that made tens of thousands of new ones.
- `5` [Procedural Generation of Rush Hour Levels](https://www.lamsade.dauphine.fr/~cazenave/papers/RushHour.pdf) (Gaspard de Batz de Trenquelleon, Ahmed Choukarah, Milo Roucairol, Maël Addoum and Tristan Cazenave, 2022 or later, author's copy; Developer): random boards, a solver, and networks that guess its answer.
- `5` [GP-Rush](https://www.moshesipper.com/pubs/gp_rush.pdf) (Ami Hauptman, Achiya Elyasaf, Moshe Sipper and Assaf Karmon, GECCO 2009, author's draft; Developer): solvers bred by evolution, and hard boards of 8 by 8 bred to test them.
- `4` [The puzzle maker](http://www.jewishworldreview.com/0903/puzzle_maker.asp) (Contra Costa Times, 2003, at Jewish World Review; Analysis, a press portrait): Harry Nelson, who helped to design Rush Hour, and how he picks puzzles.

## Five ways to make a challenge

| Way | Who | What is known about it | Source |
| --- | --- | --- | --- |
| **By people**, 1996 | "Nob and his collaborators supplied the Rush Hour challenges". ThinkFun's designers created the grades from beginner to expert | Not how they were found. One collaborator was Harry Nelson of Livermore, a mathematician who had also worked on a computer chess champion (Developer, press) | [ThinkFun, 2010](https://www.prnewswire.com/news-releases/thinkfun-launches-universal-rush-hour-app-for-ipadtm-90347174.html), [Contra Costa Times, 2003](http://www.jewishworldreview.com/0903/puzzle_maker.asp), [ScienceWiz](https://sciencewiz.com/authors/) |
| **By a program for the publisher**, by 2010 | "A master computer programmer", without a name | It made "literally tens of thousands" of challenges and rated them "by difficulty and other measures". The app had 2,500 (Developer) | [ThinkFun, 2010](https://www.prnewswire.com/news-releases/thinkfun-launches-universal-rush-hour-app-for-ipadtm-90347174.html) |
| **Drawn at random and solved** | A group in Paris | A solver sorts random boards by the number of moves. Two networks learn to give its answer faster (Developer) | [de Batz de Trenquelleon et al.](https://www.lamsade.dauphine.fr/~cazenave/papers/RushHour.pdf) |
| **Small changes** | Hauptman and others, 2009. Fogleman, June 2018 | Change boards a little, again and again, and go on with the harder ones (Developer) | [Hauptman et al., 2009](https://www.moshesipper.com/pubs/gp_rush.pdf), [generator.go](https://github.com/fogleman/rush/blob/3e3b8396891d1802b30cb3129ae31fdedb319480/generator.go) |
| **Listing everything** | Collette, Raskin and Servais, 2007. Van Assema, 2014. Fogleman, July 2018 | Look at every board, and filter afterwards (Developer) | [van Assema, 2014](https://staff.fnwi.uva.nl/b.bredeweg/pdf/BSc/20132014/VanAssema.pdf), [Fogleman, 2018](https://www.michaelfogleman.com/rush/) |

The press release also says why there was a program. Rush Hour "was late to the mobile app market", said Bill Ritchie, the head of ThinkFun, and they "needed to do something special" ([ThinkFun, 2010](https://www.prnewswire.com/news-releases/thinkfun-launches-universal-rush-hour-app-for-ipadtm-90347174.html)). Ed Pegg Jr., who runs a puzzle site, describes the other half of the work. Nelson "can go through hundreds of puzzles - some of them poor, similar or too hard - and select an ideal set" ([Contra Costa Times, 2003](http://www.jewishworldreview.com/0903/puzzle_maker.asp)).

## How it works: listing every puzzle

The steps follow Fogleman's program of July 2018.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **List what can stand in one line.** A row or a column holds nothing, one vehicle or two. That makes 22 ways. Lines without a free square are left out, because nothing in them can ever move. The red car has its row for itself: 5 ways | Small parts first | Developer (article, code) | [Fogleman, 2018](https://www.michaelfogleman.com/rush/), [enumerator.cpp](https://github.com/fogleman/rush/blob/3e3b8396891d1802b30cb3129ae31fdedb319480/cpp/src/enumerator.cpp) |
| 2 | **Fill the rows, then the columns.** The board is a number with one bit for each square, so one operation shows whether two vehicles overlap. As soon as they do, the whole branch is dropped | [Try every candidate](../../general/search-based.md#SBS-13) | Developer (article, code) | [Fogleman, 2018](https://www.michaelfogleman.com/rush/), [enumerator.cpp](https://github.com/fogleman/rush/blob/3e3b8396891d1802b30cb3129ae31fdedb319480/cpp/src/enumerator.cpp) |
| 3 | **Skip a board if a vehicle could still slide up or left.** Its cluster will come up again from a board where nothing can. Of 27 billion boards 244 million remain | One stand-in for many | Developer (article, code) | [Fogleman, 2018](https://www.michaelfogleman.com/rush/), [config.h](https://github.com/fogleman/rush/blob/3e3b8396891d1802b30cb3129ae31fdedb319480/cpp/src/config.h) |
| 4 | **Flood the cluster.** All positions that play can reach are collected. If one of them comes earlier in the order of boards, this cluster belongs to that one, and the work stops. So nothing has to be remembered between clusters | [One puzzle for each cluster](../../specific/puzzles/README.md#PUZZ-14) | Developer (article, code) | [Fogleman, 2018](https://www.michaelfogleman.com/rush/), [cluster.cpp](https://github.com/fogleman/rush/blob/3e3b8396891d1802b30cb3129ae31fdedb319480/cpp/src/cluster.cpp) |
| 5 | **Drop it if the red car never gets out** | [A solver as proof](../../specific/puzzles/README.md#PUZZ-1) | Developer (article, code) | [cluster.cpp](https://github.com/fogleman/rush/blob/3e3b8396891d1802b30cb3129ae31fdedb319480/cpp/src/cluster.cpp) |
| 6 | **Search back from all solved positions at once.** This gives every position its distance in moves. The farthest one becomes the puzzle. If several are equally far, the first in the order is taken | Breadth-first search | Developer (article, code) | [Fogleman, 2018](https://www.michaelfogleman.com/rush/), [cluster.cpp](https://github.com/fogleman/rush/blob/3e3b8396891d1802b30cb3129ae31fdedb319480/cpp/src/cluster.cpp) |
| 7 | **Take each vehicle away in turn.** If the puzzle then needs as many moves as before, the vehicle was idle, and the whole puzzle is thrown out | [No idle pieces](../../specific/puzzles/README.md#PUZZ-5) | Developer (article, code) | [Fogleman, 2018](https://www.michaelfogleman.com/rush/), [cluster.cpp](https://github.com/fogleman/rush/blob/3e3b8396891d1802b30cb3129ae31fdedb319480/cpp/src/cluster.cpp) |
| 8 | **Write one line:** the number of moves, the board, and the size of the cluster | [Ship it as data](../../specific/puzzles/README.md#PUZZ-13) | Developer (article) | [Fogleman, 2018](https://www.michaelfogleman.com/rush/) |

The demo below does the same on a board of 4 by 4, with pieces of its own, where every position can be drawn:

<div class="demo" data-demo="car-puzzle-states" data-step="5" data-steps="2-8" markdown>

[Interactive demo: sliding-car puzzles from their whole state space, steps 2 to 8](../../demos/car-puzzle-states.html#step=5&steps=2-8)

</div>

It took 3 hours and 10 minutes with four cores. A board with walls, squares that nothing can use, is a different game with far more boards. For up to two walls Fogleman rented a machine with 72 cores, for 16 hours and 50 minutes and about 50 dollars ([Fogleman, 2018](https://www.michaelfogleman.com/rush/)).

Van Assema goes another way. He sorts all boards into families. For each family he makes all solved positions and searches back from them. That took about 100 hours in Java and kept 3 GB of results ([van Assema, 2014](https://staff.fnwi.uva.nl/b.bredeweg/pdf/BSc/20132014/VanAssema.pdf)).

## Do the counts agree?

Two complete searches should give the same numbers. The first two didn't. Van Assema wanted to repeat the count of Collette, Raskin and Servais and found 5.7% more solvable boards. He suspects that they had missed some solved positions to start from, and with them whole clusters ([van Assema, 2014](https://staff.fnwi.uva.nl/b.bredeweg/pdf/BSc/20132014/VanAssema.pdf)). We counted again, with a program of our own:

| What is counted | Collette et al., 2007 | Van Assema, 2014 | Fogleman, 2018 | This page | Source |
| --- | --- | --- | --- | --- | --- |
| Boards | 36 billion | 40,148,868,698 | | 40,148,868,698 | [van Assema, 2014](https://staff.fnwi.uva.nl/b.bredeweg/pdf/BSc/20132014/VanAssema.pdf) |
| Solved boards | 10 billion | 10,275,383,941 | | 10,275,383,941 | [van Assema, 2014](https://staff.fnwi.uva.nl/b.bredeweg/pdf/BSc/20132014/VanAssema.pdf) |
| Families with a solution | | 68,478,733 | | 68,478,733 | [van Assema, 2014](https://staff.fnwi.uva.nl/b.bredeweg/pdf/BSc/20132014/VanAssema.pdf) |
| Solvable boards | 29.8 billion | 31,501,642,578 | | 31,501,652,578 | [van Assema, 2014](https://staff.fnwi.uva.nl/b.bredeweg/pdf/BSc/20132014/VanAssema.pdf) |
| Boards by Fogleman's rules | | | 27,103,652,325 | 27,103,652,326 | [Fogleman, 2018](https://www.michaelfogleman.com/rush/) |
| Most moves | | 51 | 51 | 51 | [van Assema, 2014](https://staff.fnwi.uva.nl/b.bredeweg/pdf/BSc/20132014/VanAssema.pdf), [Fogleman, 2018](https://www.michaelfogleman.com/rush/) |
| Most steps | 93 | | | 93 | [Hauptman et al., 2009](https://www.moshesipper.com/pubs/gp_rush.pdf) |

Van Assema was right. Two of his numbers need no search, only patience in adding up, and ours are the same to the last digit. So is the number of families that have a solution, 68,478,733. The number of solvable boards differs in one digit, 642 against 652 near the end. That looks like a slip in copying. Two programs of ours that work in different ways agree on ours wherever we compared them. Fogleman's number is one smaller than ours, on boards of 4 by 4 and 5 by 5 as well. Perhaps his count begins with 0.

The paper by Collette and others couldn't be opened. Its numbers come from the two texts that cite it.

### Moves or steps

What is the hardest puzzle? That depends on what counts as one move. Collette and others counted steps, which seemed "an unnatural way of thinking about it" to Fogleman ([Fogleman, 2018](https://www.michaelfogleman.com/rush/)). Van Assema gives the reason. If steps count, a red car with a free road ahead makes a harder puzzle the farther it stands from the gap, though everybody sees the solution at once ([van Assema, 2014](https://staff.fnwi.uva.nl/b.bredeweg/pdf/BSc/20132014/VanAssema.pdf)). The two ways of counting have different champions:

| Cluster | Moves | Steps | Source |
| --- | --- | --- | --- |
| 4,780 positions | **51** | 83 | [van Assema, 2014](https://staff.fnwi.uva.nl/b.bredeweg/pdf/BSc/20132014/VanAssema.pdf) |
| 24,132 positions | 49 | **93** | [van Assema, 2014](https://staff.fnwi.uva.nl/b.bredeweg/pdf/BSc/20132014/VanAssema.pdf), [Hauptman et al., 2009](https://www.moshesipper.com/pubs/gp_rush.pdf) |

It matters lower down, too. We took 1,500 puzzles at random from Fogleman's list and compared each with each. In 10% of the pairs, the one that needs more moves needs fewer steps (this page's own count, after [Fogleman, 2018](https://www.michaelfogleman.com/rush/)). For the first deck the publisher had decided. The solution on the back of each card has the fewest moves, but not always the fewest steps ([Stamp et al., 2001](https://www.cs.sjsu.edu/~stamp/cv/papers/rh.pdf)). The app of 2010 tracks "the distance that players move" and compares it with "the shortest path possible" ([ThinkFun, 2010](https://www.prnewswire.com/news-releases/thinkfun-launches-universal-rush-hour-app-for-ipadtm-90347174.html)).

### The hardest one was on a card

Stamp and three co-authors solved the 40 cards of the first deck by computer, mostly at a summer camp for school students. Card 40 needs 51 moves, and 4,780 positions can be reached from it ([Stamp et al., 2001](https://www.cs.sjsu.edu/~stamp/cv/papers/rh.pdf)). Van Assema found one cluster, and only one, where a position is 51 moves away. It has 4,780 positions ([van Assema, 2014](https://staff.fnwi.uva.nl/b.bredeweg/pdf/BSc/20132014/VanAssema.pdf)). Fogleman's hardest puzzle without walls has the same two numbers ([Fogleman, 2018](https://www.michaelfogleman.com/rush/)). So the last card of the first deck was the hardest puzzle that the board allows. None of the three texts says this. It follows when they are put side by side.

In 2001 there was no public proof of it. The four authors still name the search for the hardest position as a task for others ([Stamp et al., 2001](https://www.cs.sjsu.edu/~stamp/cv/papers/rh.pdf)). How the makers came upon it, no source that we could read tells.

## What a climb misses

Fogleman's public code keeps the history of a week. On the evening of 23 June 2018 he added a program that changes a board at random and keeps only what makes the puzzle longer ([generator.go, 23 June 2018](https://github.com/fogleman/rush/blob/b041271a4f6b9c7e85ace34f4794c2641d20bf3d/generator.go)). 47 minutes later it was simulated annealing, which accepts a worse board now and then, less and less often as time goes on ([generator.go, 23 June 2018, later](https://github.com/fogleman/rush/blob/decd57769e87f09ab7c7ee8dab4aa15461ef3372/generator.go)). On the 24th he added a last step, which slides the vehicles of the best board to the farthest position ([generator.go, 24 June 2018](https://github.com/fogleman/rush/blob/e623ad31ac42d93918fa3c5dafb091278bee6e8f/generator.go)). On the 26th he added the 40 cards of the deck that he had bought. On the 27th he began to list everything ([fogleman/rush, history](https://github.com/fogleman/rush)).

What did the climb miss? We tried it on a board of 5 by 5, where the complete list takes seconds. The hardest puzzle there needs 20 moves. There are two, mirror images of each other. Then we let four kinds of search loose, 100 times each:

| Search | Boards tested in each run | Result of the middle run | Best run | Runs that found 20 | Source |
| --- | --- | --- | --- | --- | --- |
| Boards drawn at random, the best one kept | 100,000 | 15 moves | 20 moves | 1 of 100 | this page's own model, after [generator.go](https://github.com/fogleman/rush/blob/3e3b8396891d1802b30cb3129ae31fdedb319480/generator.go) |
| Climb that keeps only what is better | 100,000 | 4 | 4 | none | this page's own model, after [generator.go, 23 June 2018](https://github.com/fogleman/rush/blob/b041271a4f6b9c7e85ace34f4794c2641d20bf3d/generator.go) |
| Climb that also keeps what is equally good | 100,000 | 11 | 20 | 3 of 100 | this page's own model, after [model.go](https://github.com/fogleman/rush/blob/3e3b8396891d1802b30cb3129ae31fdedb319480/model.go) |
| Annealing | 100,000 | 16 | 20 | 23 of 100 | this page's own model, after [generator.go](https://github.com/fogleman/rush/blob/3e3b8396891d1802b30cb3129ae31fdedb319480/generator.go) |
| Complete list | all 62,106 clusters | **20** | **20** | always | this page's own count, after [Fogleman, 2018](https://www.michaelfogleman.com/rush/) |

And on the real board, 40 times each:

| Search | Boards tested in each run | Result of the middle run | Best run | Source |
| --- | --- | --- | --- | --- |
| Boards drawn at random, the best one kept | 100,000 | 28 moves | 36 moves | this page's own model, after [generator.go](https://github.com/fogleman/rush/blob/3e3b8396891d1802b30cb3129ae31fdedb319480/generator.go) |
| Climb that keeps only what is better | 100,000 | 23 | 37 | this page's own model, after [generator.go, 23 June 2018](https://github.com/fogleman/rush/blob/b041271a4f6b9c7e85ace34f4794c2641d20bf3d/generator.go) |
| Climb that also keeps what is equally good | 100,000 | 25 | 40 | this page's own model, after [model.go](https://github.com/fogleman/rush/blob/3e3b8396891d1802b30cb3129ae31fdedb319480/model.go) |
| Annealing | 100,000 | 42 | 49 | this page's own model, after [generator.go](https://github.com/fogleman/rush/blob/3e3b8396891d1802b30cb3129ae31fdedb319480/generator.go) |
| Annealing, at most eight vehicles | 100,000 | 27 | 33 | this page's own model, after [model.go](https://github.com/fogleman/rush/blob/3e3b8396891d1802b30cb3129ae31fdedb319480/model.go) |
| Complete list | all clusters, once | **51** | **51** | this page's own count, after [Fogleman, 2018](https://www.michaelfogleman.com/rush/) |

A plain climb is no better than drawing boards at random and keeping the best. Annealing does far better. It often ends above 40 moves, where the whole board has only 144 clusters. Three things are missing all the same:

- **The top.** None of our runs on the real board ended at the puzzle with 51 moves, or at the one with 50. On the small board 27 of the 400 runs found one of the two puzzles with 20 moves, and 23 of these were annealing (this page's own model, after [generator.go](https://github.com/fogleman/rush/blob/3e3b8396891d1802b30cb3129ae31fdedb319480/generator.go)).
- **The variety.** Eight of the 40 annealing runs ended at the same puzzle with 49 moves. All 40 together found 16 clusters of 40 moves or more (this page's own model, after [generator.go](https://github.com/fogleman/rush/blob/3e3b8396891d1802b30cb3129ae31fdedb319480/generator.go)).
- **The knowledge.** Whoever has 49 on the screen can't tell whether there is more to find. Fogleman gives no other reason than that he was "unsatisfied with the results" ([Fogleman, 2018](https://www.michaelfogleman.com/rush/)).

**Why the top is hard to reach.** We took the hardest puzzle, as it stands in Fogleman's list, and changed one vehicle in every possible way. Taking one away leaves 42 moves at best. No vehicle can be added without closing the way for good. A vehicle put in the place of another gives 29 at best. So there is no slope that leads up to the summit. The puzzle with 50 moves lies differently. With one vehicle less it still needs 49 moves. The last step is a jump of nine moves or more, and it needs the right vehicle in the right place (this page's own count, after [Fogleman, 2018](https://www.michaelfogleman.com/rush/)).

**What helps a climb.** Patience doesn't. On the small board a climb that keeps equal boards ends in one of 68 dead ends, so ten times as many tests find no more. Two things do help. One is to start again often. The other is to rate each board by the farthest position that it can reach, and not as it stands. With 10,000 tests a run, the top is found in 3 of 100 runs without help, in 55 with a new start every 200 tests, in 30 with the farthest position, and in all 100 with both. On the real board both together do better than annealing: of 18 runs with 100,000 tests, 11 ended at 49 moves and three at 50. None found the 51. Such a test costs more, because it walks through the whole cluster (this page's own model, after [model.go](https://github.com/fogleman/rush/blob/3e3b8396891d1802b30cb3129ae31fdedb319480/model.go)).

<div class="demo" data-demo="the-lonely-summit" data-step="8" data-steps="4-10" markdown>

[Interactive demo: The lonely summit, steps 4 to 10](../../demos/the-lonely-summit.html#step=8&steps=4-10)

</div>

**Limits decide, too.** Since 27 June 2018 the generator in Fogleman's code adds no vehicle when there are eight ([model.go](https://github.com/fogleman/rush/blob/3e3b8396891d1802b30cb3129ae31fdedb319480/model.go)). In his own list, no puzzle with eight vehicles or fewer needs more than 33 moves. All puzzles of 40 moves or more have between 10 and 14 (this page's own count, after [Fogleman, 2018](https://www.michaelfogleman.com/rush/)). With this limit our annealing reached 33 in 17 of 40 runs, and never more. The limit came when he was already writing the complete search, so it doesn't explain why the annealing had disappointed him. We made the same mistake. Until 26 December 2026 the climbs of this page had room for nine vehicles on the small board. None found 20 moves, and the page blamed the search. But both puzzles with 20 moves have ten vehicles, and nine allow 18 moves at most (this page's own count, after [Fogleman, 2018](https://www.michaelfogleman.com/rush/)).

**An unfinished list** has a similar risk. In 2013 Ghaith Tarawneh let some computers list puzzles for four days. He found one that takes 50 steps and "appears to be the most difficult standard rush hour puzzle ever published" ([gtarawneh/rushhour](https://github.com/gtarawneh/rushhour/blob/611856914ee37cddd0c9117f1f37a3ed1fd1a13a/README.md)). He doesn't say how he counts. Fogleman's list has exactly one puzzle with 50 moves, and one with 51.

## What "interesting" means

| Who | What is wanted | Source |
| --- | --- | --- |
| Fogleman | No line that is full, nothing beside the red car, one puzzle for each cluster, the farthest position, no idle vehicle. Hard means many moves | [Fogleman, 2018](https://www.michaelfogleman.com/rush/) |
| Van Assema | Many moves at first. In the end he finds that this "was lacking" and names three more things: how many positions can be reached, how many choices each step on the way offers, and how thickly solutions lie | [van Assema, 2014](https://staff.fnwi.uva.nl/b.bredeweg/pdf/BSc/20132014/VanAssema.pdf) |
| Group in Paris | "the interest of a level according to the number of moves", in four grades | [de Batz de Trenquelleon et al.](https://www.lamsade.dauphine.fr/~cazenave/papers/RushHour.pdf) |
| Hauptman and others | How many boards their solver has to look at | [Hauptman et al., 2009](https://www.moshesipper.com/pubs/gp_rush.pdf) |
| ThinkFun's program | "Difficulty and other measures", which aren't named | [ThinkFun, 2010](https://www.prnewswire.com/news-releases/thinkfun-launches-universal-rush-hour-app-for-ipadtm-90347174.html) |

### What the filter leaves out

By Fogleman's rules his list should hold every cluster that has a puzzle without idle vehicles. It holds fewer, by our reading of the code. When several positions are equally far, step 6 takes the first, and step 7 looks only at that one ([cluster.cpp](https://github.com/fogleman/rush/blob/3e3b8396891d1802b30cb3129ae31fdedb319480/cpp/src/cluster.cpp)). But a vehicle can be idle from one start and needed from another. On a board of 5 by 5 it keeps 1,730 puzzles, but 1,891 clusters have a farthest position without an idle vehicle. On 6 by 6 we looked at a random twentieth of all families. There the list has 28,959 puzzles, and 33,163 clusters qualify, about 15% more. The missing ones are mostly short puzzles. This changes none of the records.

### The cards, seen by the program

Fogleman's code holds the 40 cards of the "regular edition", as he found them in his box ([cmd/forty](https://github.com/fogleman/rush/blob/3e3b8396891d1802b30cb3129ae31fdedb319480/cmd/forty/main.go)). It isn't the deck of 2001. That deck's card 40 has become card 38 here, with another start. We measured all 40:

| Cards | Fewest moves | Median | Most moves | Source |
| --- | --- | --- | --- | --- |
| 1 to 10 | 9 | 15 | 16 | this page's own count, after [cmd/forty](https://github.com/fogleman/rush/blob/3e3b8396891d1802b30cb3129ae31fdedb319480/cmd/forty/main.go) |
| 11 to 20 | 15 | 29 | 41 | this page's own count, after [cmd/forty](https://github.com/fogleman/rush/blob/3e3b8396891d1802b30cb3129ae31fdedb319480/cmd/forty/main.go) |
| 21 to 30 | 23 | 33 | 45 | this page's own count, after [cmd/forty](https://github.com/fogleman/rush/blob/3e3b8396891d1802b30cb3129ae31fdedb319480/cmd/forty/main.go) |
| 31 to 40 | 28 | 42.5 | 51 | this page's own count, after [cmd/forty](https://github.com/fogleman/rush/blob/3e3b8396891d1802b30cb3129ae31fdedb319480/cmd/forty/main.go) |

- **All 40 start at the farthest position of their cluster.** In the middle case, only one unsolved position in 800 is that far away. Forty hits can't be luck. Whoever made this deck looked for the farthest position each time (this page's own count, after [cmd/forty](https://github.com/fogleman/rush/blob/3e3b8396891d1802b30cb3129ae31fdedb319480/cmd/forty/main.go)).
- **38 of them have no idle vehicle**, and these 38 are in Fogleman's list. The other two have one each (this page's own count, after [cmd/forty](https://github.com/fogleman/rush/blob/3e3b8396891d1802b30cb3129ae31fdedb319480/cmd/forty/main.go)).
- **They come from the far end.** 22 of the 40 need 30 moves or more. In the whole list that is one puzzle in 276 (this page's own count, after [Fogleman, 2018](https://www.michaelfogleman.com/rush/)).
- **The order isn't only the number of moves.** It follows it closely, with a rank correlation of 0.81, where 1 would be the same order. But card 19 needs 41 moves and card 36 only 28. Something else had a say, a person or one of those "other measures" (this page's own count, after [cmd/forty](https://github.com/fogleman/rush/blob/3e3b8396891d1802b30cb3129ae31fdedb319480/cmd/forty/main.go)).

That looks like the work of a program with somebody choosing from its results. It would fit the press release. But no source says how this deck was made, or when.

## Is a long puzzle a hard one?

In general, no. For Sokoban, a puzzle about pushing boxes, the length of the solution says little about how long people take ([`PUZZ-9`](../../specific/puzzles/README.md#PUZZ-9)). Rush Hour is an exception. Jarušek and Pelánek watched people solve 45 puzzles on the web, most of them from the standard set. The median time went from 15 seconds for the easiest to 11 minutes for the hardest. The length of the shortest solution put the puzzles almost in the order of these times, with a rank correlation of 0.90. For Sokoban the same test gave 0.41 ([Jarušek and Pelánek, 2011](https://www.fi.muni.cz/~xpelanek/publications/flairs-transport.pdf)). The paper doesn't say whether it counts moves or steps. A reason may be that every move can be taken back. That is one of the authors' guesses.

Stamp and his co-authors came to the same view after a look at size, dead ends and ways to win. The fewest moves appear "to be the only reliable indicator of difficulty" ([Stamp et al., 2001](https://www.cs.sjsu.edu/~stamp/cv/papers/rh.pdf)). Van Assema shows where it ends. He prints two puzzles of 31 moves, one "fairly easy" and one "relatively hard". In the easy one there is hardly ever a choice, so the player is led through a tunnel ([van Assema, 2014](https://staff.fnwi.uva.nl/b.bredeweg/pdf/BSc/20132014/VanAssema.pdf)). Fogleman saw such shapes in his drawings of clusters and wondered whether bottlenecks could tell how hard a puzzle is ([Fogleman, 2018](https://www.michaelfogleman.com/rush/)).

So the number of moves is a good first sorting, and a person is still needed. For a later puzzle, for which he listed seven million boards, Fogleman writes: "The hard part, for me, is curating a set of puzzles that gradually takes the player through the learning curve in a fun way" ([Fogleman, projects](https://www.michaelfogleman.com/)).

## A network in place of the solver

A solver is quick with a board that has a solution. For one that has none, it must visit the whole cluster. The group in Paris therefore trained a network to say at a glance whether a board can be solved. On 6 by 6 it was nearly always right, on 7 by 7, with 2,300 boards to learn from, in 88.6% of cases ([de Batz de Trenquelleon et al.](https://www.lamsade.dauphine.fr/~cazenave/papers/RushHour.pdf)).

One doubt remains. The solvable boards came from Fogleman's list, and the unsolvable ones were drawn at random by the authors ([de Batz de Trenquelleon et al.](https://www.lamsade.dauphine.fr/~cazenave/papers/RushHour.pdf)). The two sorts differ in more than the answer, since the boards of the list have no idle vehicles and start at the farthest position. The network may have learned to tell them apart by that. The paper doesn't test it on random boards of both sorts, as far as we can see.

## What the sources don't say

No source that we could read says how the first 40 challenges were found, and whether a computer helped. The press release doesn't name the programmer of 2010, or the measures that the program used. We don't know when the deck that Fogleman owned was printed, or whether the program made it. For no deck did we find an account of how the order was fixed.

## Versions

| When | What happened | Source |
| --- | --- | --- |
| 1996 | Binary Arts sells Rush Hour with 40 cards. The challenges come from Nob Yoshigahara and his collaborators | [Fogleman, 2018](https://www.michaelfogleman.com/rush/), [ThinkFun, 2010](https://www.prnewswire.com/news-releases/thinkfun-launches-universal-rush-hour-app-for-ipadtm-90347174.html) |
| 2001 | Stamp and his co-authors solve and measure the first deck. Three more packs of 40 cards exist by then | [Stamp et al., 2001](https://www.cs.sjsu.edu/~stamp/cv/papers/rh.pdf), [San José State University](https://scholarworks.sjsu.edu/computer_sci_pub/3/) |
| 2005 | Tromp and Cilibrasi list all boards of a relative whose cars fill one square, with one free square. The hardest on 6 by 6 needs 732 moves | [Tromp and Cilibrasi, 2005](https://arxiv.org/abs/cs/0502068) |
| 2007 | Collette, Raskin and Servais publish a count of all solvable boards, sorted by steps | [van Assema, 2014](https://staff.fnwi.uva.nl/b.bredeweg/pdf/BSc/20132014/VanAssema.pdf), [Hauptman et al., 2009](https://www.moshesipper.com/pubs/gp_rush.pdf) |
| 2010 | ThinkFun's app has 2,500 challenges. A program had made tens of thousands | [ThinkFun, 2010](https://www.prnewswire.com/news-releases/thinkfun-launches-universal-rush-hour-app-for-ipadtm-90347174.html) |
| 2014 | Van Assema counts again, by moves, and finds 51 | [van Assema, 2014](https://staff.fnwi.uva.nl/b.bredeweg/pdf/BSc/20132014/VanAssema.pdf) |
| 2018 | Fogleman publishes the list of all interesting puzzles, with up to two walls | [Fogleman, 2018](https://www.michaelfogleman.com/rush/) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| If the space is small, list all of it. Then you know what the best is, and how rare | [`SBS-13`](../../general/search-based.md#SBS-13), [`PUZZ-13`](../../specific/puzzles/README.md#PUZZ-13) | [Fogleman, 2018](https://www.michaelfogleman.com/rush/), [van Assema, 2014](https://staff.fnwi.uva.nl/b.bredeweg/pdf/BSc/20132014/VanAssema.pdf) |
| Check a list that claims to be complete by counting the same thing in another way. A missing part doesn't show in the results | [`SBS-35`](../../general/search-based.md#SBS-35) | [van Assema, 2014](https://staff.fnwi.uva.nl/b.bredeweg/pdf/BSc/20132014/VanAssema.pdf) |
| Before you blame a search for what it doesn't find, look whether your own limits forbid it. A complete list of a small case shows that | [`SBS-35`](../../general/search-based.md#SBS-35) | this page's own count, after [model.go](https://github.com/fogleman/rush/blob/3e3b8396891d1802b30cb3129ae31fdedb319480/model.go) |
| Say what counts as one move before you call a puzzle the hardest. Take what players would count | [`PUZZ-45`](../../specific/puzzles/README.md#PUZZ-45) | [van Assema, 2014](https://staff.fnwi.uva.nl/b.bredeweg/pdf/BSc/20132014/VanAssema.pdf), [Fogleman, 2018](https://www.michaelfogleman.com/rush/), [Stamp et al., 2001](https://www.cs.sjsu.edu/~stamp/cv/papers/rh.pdf) |
| If every move can be taken back, start at the farthest position. Any other start is a puzzle that somebody has already begun to solve | [`PUZZ-44`](../../specific/puzzles/README.md#PUZZ-44) | [Fogleman, 2018](https://www.michaelfogleman.com/rush/), [van Assema, 2014](https://staff.fnwi.uva.nl/b.bredeweg/pdf/BSc/20132014/VanAssema.pdf) |
| Take out what is idle, and test it from the start that players will get | [`PUZZ-5`](../../specific/puzzles/README.md#PUZZ-5) | [Fogleman, 2018](https://www.michaelfogleman.com/rush/) |
| A search that never accepts a worse candidate stays on the first hill. Let it go down sometimes, start it many times, and don't take its best for the best there is | [`SBS-26`](../../general/search-based.md#SBS-26), [`SBS-21`](../../general/search-based.md#SBS-21) | [Fogleman, 2018](https://www.michaelfogleman.com/rush/), [generator.go](https://github.com/fogleman/rush/blob/b041271a4f6b9c7e85ace34f4794c2641d20bf3d/generator.go) |
| Test a measure of difficulty with people, for your own puzzle. What fails for one kind can work for another | [`PUZZ-12`](../../specific/puzzles/README.md#PUZZ-12), [`PUZZ-9`](../../specific/puzzles/README.md#PUZZ-9) | [Jarušek and Pelánek, 2011](https://www.fi.muni.cz/~xpelanek/publications/flairs-transport.pdf) |
| Let the program find, and let a person choose and order | [`TAX-30`](../../general/taxonomy.md#TAX-30), [`PUZZ-14`](../../specific/puzzles/README.md#PUZZ-14) | [Contra Costa Times, 2003](http://www.jewishworldreview.com/0903/puzzle_maker.asp), [Fogleman, projects](https://www.michaelfogleman.com/) |

## How our counts were made

- **Boards and solved boards** need no search. As in his count, no other vehicle stands to the right of the red car in its row. For every way to fill the six rows, a program looks up how many ways are left for each column, multiplies the six numbers, and adds everything up. That takes seconds (compared with [van Assema, 2014](https://staff.fnwi.uva.nl/b.bredeweg/pdf/BSc/20132014/VanAssema.pdf)).
- **Solvable boards** were counted without a list of single positions. While the rows stand still, the columns don't touch each other. So all ways in which one column can stand and slide are treated as one, and a flood goes over these groups (compared with [van Assema, 2014](https://staff.fnwi.uva.nl/b.bredeweg/pdf/BSc/20132014/VanAssema.pdf)).
- **The most moves.** The same groups give an upper limit for each family. Only 4,022 families could need 40 moves or more. These were searched position by position. There is one cluster with 51 moves, one with 50 and four with 49, also if full lines and other cars in the red car's row are allowed (compared with [van Assema, 2014](https://staff.fnwi.uva.nl/b.bredeweg/pdf/BSc/20132014/VanAssema.pdf)). By steps the same method leaves 70 families, and one position with 93.
- **Interesting puzzles.** Our filter finds 32 on 4 by 4 and 1,730 on 5 by 5, as Fogleman does. On 6 by 6 it was run on a random twentieth of the families and kept the same 28,959 puzzles, by number and by length, as his list has there. A second program in Python agrees on 5 by 5, also on what the filter leaves out (compared with [Fogleman, 2018](https://www.michaelfogleman.com/rush/)).
- **The climbs** follow the description in Fogleman's code: add a vehicle, take one away, replace one, or slide one, the last four times as often. Annealing cools from 20 to 0.5, as there. Ours count moves only, have no time limit and no walls, and allow 14 vehicles. At the end each result is slid to the farthest position ([generator.go](https://github.com/fogleman/rush/blob/3e3b8396891d1802b30cb3129ae31fdedb319480/generator.go), [model.go](https://github.com/fogleman/rush/blob/3e3b8396891d1802b30cb3129ae31fdedb319480/model.go)).
- **The cards** were read from Fogleman's file by a program that prints only numbers. We trust that he copied them without a mistake. All 40 can be solved ([cmd/forty](https://github.com/fogleman/rush/blob/3e3b8396891d1802b30cb3129ae31fdedb319480/cmd/forty/main.go)).

## Open-source implementations

- `5` [fogleman/rush](https://github.com/fogleman/rush) (Go and C++, MIT licence): solver, generator, pictures, the complete search, and a player for the browser.
- `3` [gtarawneh/rushhour](https://github.com/gtarawneh/rushhour/blob/611856914ee37cddd0c9117f1f37a3ed1fd1a13a/README.md) (C#, 2013, no licence named): an older solver and an unfinished list. Only its description was read.
