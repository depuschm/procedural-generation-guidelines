# Slitherlink: one loop, four numbers, and a habit that gives it away

Slitherlink is a logic puzzle on a grid of dots. The player joins neighbouring dots until the lines make one closed loop. Some cells hold a number from 0 to 3. It says how many of the cell's four sides belong to the loop. The loop never crosses, touches or branches ([Nikoli](https://www.nikoli.co.jp/en/puzzles/slitherlink/)). The Japanese publisher Nikoli printed the first ones in June 1989, with a number in every cell. Soon most of the numbers went, and the puzzle got its present look ([Conceptis](https://www.conceptispuzzles.com/index.aspx?uri=puzzle/slitherlink/history), [Grandmaster Puzzles](https://www.gmpuzzles.com/blog/slitherlink-rules-and-info/)). Other names are Loopy, Fences and Loop the Loop.

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

A program makes one in three steps: draw a loop, write all the numbers, take numbers away while the answer stays the only one. Every step hides a question. Which loops look good, and which does a method never draw? Do the numbers lead back to this loop at all? How many can go, and who has to be able to solve the rest? This is what makes the answers worth a page:

- **A loop can be too good.** Loopy, in Simon Tatham's collection, makes its loop longer and longer, until no single change helps. Then it spoils it a little at random. A perfect loop would let players "make some illicit deductions", says a comment in the code ([loopgen.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz)). By our count a player who knew the habit would need 8 numbers instead of 11 on a board of 5 by 5 ([below](#a-habit-is-a-free-clue); this page's own count).
- **Each way of drawing has its own loops.** There are 1,222,363 loops on 5 by 5 cells ([Knuth, 2019](https://cs.stanford.edu/~knuth/fasc5c.ps.gz)). One published method can end at only 5,124 of them ([below](#six-ways-to-draw-a-loop); this page's own count, after [van der Knijff, 2021](https://www.cs.ru.nl/bachelors-theses/2021/Gerhard_van_der_Knijff___1006946___Solving_and_generating_puzzles_with_a_connectivity_constraint.pdf)).
- **All numbers together don't always fix the loop.** On 5 by 5 there are 93 pairs of loops with the same 25 numbers ([Knuth, 2019](https://cs.stanford.edu/~knuth/fasc5c.ps.gz)). It is proved for which sizes this can happen: on 10 by 10 it can, on 9 by 10 never ([below](#do-all-the-numbers-fix-the-loop); [Beluhov, 2023](https://arxiv.org/abs/2308.08798)).
- **More than half of the numbers can go.** What is left is 40 to 50% of the cells, with every solver that we tried ([below](#taking-numbers-away); this page's own count).
- **The order of taking away shows.** Go through the cells row by row from the top, and the first row ends up with no number at all ([below](#the-order-shows); this page's own count, after [Hutton, 2008](https://github.com/timhutton/slinker/blob/74a1e9f6484a02d01ab5854c049b56ff9eaa341c/src/SlinkerGrid.cpp)).
- **"Only one answer" isn't "solvable".** If a program checks only that there is one answer, Loopy's strongest solver can finish fewer than 1 in 100 of the puzzles of 7 by 7 ([below](#what-each-level-can-solve); this page's own count, after [van der Knijff, 2021](https://www.cs.ru.nl/bachelors-theses/2021/Gerhard_van_der_Knijff___1006946___Solving_and_generating_puzzles_with_a_connectivity_constraint.pdf)).
- **Nobody has published how long people need.** The best comparison that we found is between a solver's effort and the labels of publishers. The match is good for one series and weak for another ([below](#how-hard-is-it); [Alkhatib, 2026](https://doc.neuro.tu-berlin.de/bachelor/2026-BA-OmarAlkhatib.pdf)).

**Terms.** A board of 10 by 10 has 10 by 10 *cells* and 11 by 11 dots. A *side* is a piece between two neighbouring dots. It is either a line of the loop or empty. *Inside* and *outside* are the two parts into which the loop cuts the board. To *flip* a cell means to move it from one part to the other. The loop then runs round the other sides of the cell. A *full board* has a number in every cell. A *clump* is a block of 2 by 2 cells on the same side of the loop.

**A note on evidence.** The recipes are told by the people who wrote them, in public source code, theses, slides and posts (Developer). The counts of small boards come from Donald Knuth, Nikolai Beluhov and others who studied the puzzle (Analysis). Numbers marked as this page's *own* are explained [at the end](#how-our-counts-were-made). No published puzzle is shown here.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | The puzzle: Nikoli, 1989. The generators here: Loopy by Mike Pinna (2005), extended by Lambros Lambrou (2008) and others, in Simon Tatham's Portable Puzzle Collection; Slinker by Tim Hutton (2008); a student project at Carleton College (2016); a bachelor's thesis by Gerhard van der Knijff (2021); posts by Bailey Andrew (2022) and Anson Chan (2026) (Developer) | [Conceptis](https://www.conceptispuzzles.com/index.aspx?uri=puzzle/slitherlink/history), [loopy.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz), [Slinker](https://github.com/timhutton/slinker/blob/74a1e9f6484a02d01ab5854c049b56ff9eaa341c/README.md), [Carleton, slides](https://cs.carleton.edu/cs_comps/1516/slither/final-results/presentation.pdf), [van der Knijff, 2021](https://www.cs.ru.nl/bachelors-theses/2021/Gerhard_van_der_Knijff___1006946___Solving_and_generating_puzzles_with_a_connectivity_constraint.pdf), [Andrew, 2022](https://baileyandrew.github.io/Blog/000_Blog/2022mondec19.html), [Chan, 2026](https://dev.to/ansonchan/building-a-slitherlink-puzzle-engine-in-rust-webassembly-3ebc) |
| Generates | A closed loop and the numbers that lead to it and to no other ([puzzles](../../specific/puzzles/README.md); game scenarios in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers)) | [loopy.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| When | Loopy and Slinker: when the player asks for a puzzle. Chan: ahead of time, more than 3,000 puzzles for a database (Developer) | [Loopy, manual](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/loopy.html), [Slinker](https://github.com/timhutton/slinker/blob/74a1e9f6484a02d01ab5854c049b56ff9eaa341c/README.md), [Chan, 2026](https://dev.to/ansonchan/building-a-slitherlink-puzzle-engine-in-rust-webassembly-3ebc) |
| Seed | Loopy: yes, as in [the whole collection](../simon-tathams-puzzles/README.md) (Developer) | [Loopy, source](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| Approach | Solution first, then numbers removed against a solver; thrown away if the result misses its level ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes)) (Developer) | [loopy.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |

## Adopted references

- `7` [Simon Tatham's Portable Puzzle Collection, source archive](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) (files `loopgen.c` and `loopy.c`, version 20261129, by Mike Pinna, Lambros Lambrou, Simon Tatham and others, MIT licence; Developer): the whole generator, with comments on what makes a loop dull and what a solver misses. **Start here.**
- `7` [Slitherlink Signatures](https://arxiv.org/abs/2308.08798) (Nikolai Beluhov, 2023; Analysis): on which boards two loops can share all their numbers, with proofs.
- `7` [The Art of Computer Programming, volume 4, pre-fascicle 5C: Dancing Links](https://cs.stanford.edu/~knuth/fasc5c.ps.gz) (Donald Knuth, draft of September 2019 on the author's own site, PostScript; Analysis): exercises 410 to 420 and their answers, with complete counts for 5 by 5.
- `6` [Applications to Various Link Puzzles](https://orsj.org/wp-content/corsj/or57-11/or57_11_616.pdf) (Ryo Yoshinaka, Hiroaki Iwashita, Jun Kawahara, Toshiki Saitoh, Koji Tsuruma and Shin-ichi Minato, 2012, in Japanese, title translated; Developer): all puzzles for a given loop and a given pattern of cells, at once.
- `6` [Slinker](https://github.com/timhutton/slinker/blob/74a1e9f6484a02d01ab5854c049b56ff9eaa341c/src/SlinkerGrid.cpp) (Tim Hutton, 2008, GPL 3, last change 2019; Developer): three moves that grow a loop, with a setting for its feel, and two ways to find the numbers.
- `6` [Solving and generating puzzles with a connectivity constraint](https://www.cs.ru.nl/bachelors-theses/2021/Gerhard_van_der_Knijff___1006946___Solving_and_generating_puzzles_with_a_connectivity_constraint.pdf) (Gerhard van der Knijff, bachelor's thesis, Radboud University, 2021; Developer): the plainest recipe, with a general solver in place of a player.
- `6` [Comparative Evaluation of Constraint Programming and Deductive Search for Solving Slitherlink Puzzles with Difficulty Assessment](https://doc.neuro.tu-berlin.de/bachelor/2026-BA-OmarAlkhatib.pdf) (Omar Alkhatib, bachelor's thesis, TU Berlin, 2026; Analysis): a solver's effort against the labels of 2,613 published puzzles.
- `5` [Slithering the Link](https://cs.carleton.edu/cs_comps/1516/slither/final-results/presentation.pdf) (David Anderson, Dan Hamalainen, Edward Kwiatkowski, Valerie Lambert and Sam Spaeth, Carleton College, slides, 2016; Developer): loops, removal with a way back, and two levels made from how often a rule occurs.
- `5` [How to make a Slitherlink level generator](https://baileyandrew.github.io/Blog/000_Blog/2022mondec19.html) (Bailey Andrew, 2022; Developer): a loop by folding cells inwards, and a false start.
- `5` [Slitherlink Rules and Info](https://www.gmpuzzles.com/blog/slitherlink-rules-and-info/) (Grandmaster Puzzles, 2013; Developer): what a publisher of puzzles made by hand asks its authors for.
- `4` [Slitherlink, The Fiddler, 9 February 2024](https://bkgm.com/Fiddler/pdf/Slitherlink.pdf) (Tom Keith; Analysis): every puzzle on 3 by 3 cells, counted.

## How it works: Loopy

These steps follow the code of the version of November 2026, for its square grid. The same routine draws loops on 17 other tilings.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Colour one random cell white and the world outside the board black.** All other cells are grey. White will be the inside | Two seeds | Developer | [loopgen.c, `generate_loop`](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| 2 | **Grow both colours.** Toss a coin for white or black. Among the grey cells where this colour may go, take the one with the fewest neighbours of the same colour. A cell may take a colour if it touches that colour by a side, closes no ring with it and doesn't meet it at a bare corner. Go on until no cell is grey | [Growth along an edge](../../general/agents.md#techniques), as in some mazes, with a score that favours thin arms | Developer | [loopgen.c, `can_colour_face`, `face_score`](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| 3 | **Grow "tendrils" into the clumps.** Go through all cells in a shuffled order. Flip each cell that may flip and has exactly one neighbour of the other colour. Each flip makes the loop two sides longer. Repeat until nothing changes | [Climbing](../../general/search-based.md) to a local maximum | Developer | [loopgen.c, `generate_loop`](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| 4 | **Spoil it.** Go through all cells once more. Each one that may flip does so with a chance of 1 in 10 | [Noise against a pattern that players could learn](../../general/taxonomy.md#TAX-17) | Developer | [loopgen.c, `generate_loop`](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| 5 | **Write a number into every cell**: how many of its neighbours have the other colour | Clues from the answer | Developer | [loopy.c, `add_full_clues`](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| 6 | **Solve the full board** with a solver that is limited to the chosen level. If it gets stuck, go back to step 1 | [Generate and test](../../specific/puzzles/README.md#PUZZ-1) | Developer | [loopy.c, `new_game_desc`](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| 7 | **Take the numbers away**, once each, in a shuffled order. If the solver can't finish without a number, put it back | [Remove what isn't needed](../../specific/puzzles/README.md#PUZZ-5) | Developer | [loopy.c, `remove_clues`](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| 8 | **Throw the puzzle away if the level below can solve it, too**, and go back to step 1 | [Reject what is too easy](../../specific/puzzles/README.md#PUZZ-11) | Developer | [loopy.c, `new_game_desc`](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |

The solver never guesses and never assumes that there is only one answer. If it meets a side that would close a correct loop, it calls the board ambiguous, because a proof would have found that side before ([loopy.c, `loop_deductions`](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz)). So step 6 checks two things at once: that the numbers fix the loop, and that a player of this level can see it.

## Six ways to draw a loop

A loop is the border of a shape. The shape must hang together, it must have no hole, and it must not touch itself at a corner. All of these generators but Chan's work with the shape:

| Who | How | When it stops | Source |
| --- | --- | --- | --- |
| Loopy, 2005 to 2026 | Two colours grow against each other, then steps 3 and 4 above | When nothing is grey, and after the last round | [loopgen.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| Van der Knijff, 2021 | Start with one cell. Replace a side of the loop by the three other sides of the cell behind it | When no such step is possible | [thesis, section 5.1.3](https://www.cs.ru.nl/bachelors-theses/2021/Gerhard_van_der_Knijff___1006946___Solving_and_generating_puzzles_with_a_connectivity_constraint.pdf) |
| Carleton, 2016 | Start with one cell. Add a random neighbour of a random cell, unless one of the three cells behind it is taken. A neighbour that fails once is never tried again | When no cell has a neighbour left to try | [slides, "Making a Loop"](https://cs.carleton.edu/cs_comps/1516/slither/final-results/presentation.pdf) |
| Slinker, 2008 | Start with one cell. Flip random cells. Half of the tries go to cells with two lines that meet, 30% to cells with one line, 20% to cells with three | After 20 flips for each cell of the board | [SlinkerGrid.cpp, `FillGridWithRandomLoop`](https://github.com/timhutton/slinker/blob/74a1e9f6484a02d01ab5854c049b56ff9eaa341c/src/SlinkerGrid.cpp) |
| Andrew, 2022 | Start with the whole board. Fold cells inwards, more often those that add more line | When the loop is long enough for its area, or half of the cells are gone | [post](https://baileyandrew.github.io/Blog/000_Blog/2022mondec19.html) |
| Chan, 2026 | A random walk along the sides that goes back when it is stuck. The post gives no more detail | When the loop is closed | [post](https://dev.to/ansonchan/building-a-slitherlink-puzzle-engine-in-rust-webassembly-3ebc) |

Van der Knijff also tried to set a few random lines and to let a general solver join them. About 15% of the loop had to be given, it didn't always work, and the loop didn't always fill the board ([van der Knijff, 2021](https://www.cs.ru.nl/bachelors-theses/2021/Gerhard_van_der_Knijff___1006946___Solving_and_generating_puzzles_with_a_connectivity_constraint.pdf)).

How different are the results? We rebuilt five of the six ways from their descriptions. The first row is the measure: a loop drawn from the complete list of all loops, each as likely as any other. A program can do that by counting instead of listing, even at 10 by 10, where there are about 9.9 × 10^23.

| Way, 10 by 10 cells | Length | Clumps | Cells with a 0 | Different loops at 5 by 5 | Source |
| --- | --- | --- | --- | --- | --- |
| Even draw from all loops | 92 | 17 | 9.5% | all 1,222,363 | this page's own count, number of loops after [Knuth, 2019](https://cs.stanford.edu/~knuth/fasc5c.ps.gz) |
| Loopy | 111 | 5.9 | 2.5% | at least 130,150 | this page's own count, after [loopgen.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| Loopy without step 4 | 116 | 2.4 | 1.7% | at most 28,465 | this page's own count, after [loopgen.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| Van der Knijff | 117 | 1.1 | 1.5% | 5,124 | this page's own count, after [van der Knijff, 2021](https://www.cs.ru.nl/bachelors-theses/2021/Gerhard_van_der_Knijff___1006946___Solving_and_generating_puzzles_with_a_connectivity_constraint.pdf) |
| Carleton | 98 | 23 | 8.9% | at least 15,169 | this page's own count, after [Carleton, slides](https://cs.carleton.edu/cs_comps/1516/slither/final-results/presentation.pdf) |
| Slinker | 98 | 14 | 6.6% | all, in principle | this page's own count, after [Hutton, 2008](https://github.com/timhutton/slinker/blob/74a1e9f6484a02d01ab5854c049b56ff9eaa341c/src/SlinkerGrid.cpp) |
| Andrew, with the ratio of the post's example | 90 | 13 | 9.9% | not counted | this page's own count, after [Andrew, 2022](https://baileyandrew.github.io/Blog/000_Blog/2022mondec19.html) |

- **A fair draw isn't a good loop.** It has 17 clumps on a board of 10 by 10, and Loopy's loops have 6. Loopy's comments call clumps "not very satisfying to solve" ([loopgen.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz)). Andrew went by the look: "large slitherlinks look very crumpled" ([Andrew, 2022](https://baileyandrew.github.io/Blog/000_Blog/2022mondec19.html)). The Carleton recipe gives even more clumps, because it fills the board. 71% of its cells lie inside the loop (this page's own count).
- **Where a method stops decides what it can draw.** Van der Knijff's shapes are never two cells thick, and at 5 by 5 the smallest has nine cells. Every loop of the list that is as thin as that and can't grow is possible, and nothing else (this page's own count, after [van der Knijff, 2021](https://www.cs.ru.nl/bachelors-theses/2021/Gerhard_van_der_Knijff___1006946___Solving_and_generating_puzzles_with_a_connectivity_constraint.pdf)).
- **The Carleton rule could draw every loop, if it stopped earlier.** The project says that its method "is able to generate all valid loops", and can be changed "to generate more satisfying loops that fill up the puzzle" ([Carleton, abstract](https://cs.carleton.edu/cs_comps/1516/slither/final-results/abstract.html)). Both hold. If one may stop after any cell, the rule reaches all 1,222,363 loops of 5 by 5. On the slides it goes on until nothing fits, and 2 million draws gave 15,169 different loops (this page's own count).
- **Flips that go both ways leave nothing out.** From a single cell Slinker's three flips lead to every loop of 5 by 5. The shares are a dial for the look, and Hutton's comments describe it. With the first two flips only, the corridors are thin and the board is full. With equal shares there are "thick corridors" and empty areas ([Hutton, 2008](https://github.com/timhutton/slinker/blob/74a1e9f6484a02d01ab5854c049b56ff9eaa341c/src/SlinkerGrid.cpp); reach: this page's own count).

### A habit is a free clue

Two authors saw the same danger. Hutton calls the full board of thin corridors "usually unsatisfactory since predictable" ([Hutton, 2008](https://github.com/timhutton/slinker/blob/74a1e9f6484a02d01ab5854c049b56ff9eaa341c/src/SlinkerGrid.cpp)). And step 3 of Loopy ends in a loop that no flip of a single cell can lengthen. "Unfortunately, this allows a player to make some illicit deductions", says the comment. Step 4 is there to "combat this" ([loopgen.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz)).

How much would the habit give away? On 5 by 5 only 28,465 of the 1,222,363 loops can't be lengthened by a flip. A player who knows that the answer is one of them can rule out the other 98% before the first line. We took loops from step 3 and removed numbers at random for as long as there was one answer:

| Board | Numbers left, for a player who knows only the rules | For one who knows the habit, too | Source |
| --- | --- | --- | --- |
| 4 by 4 | 7.2 | 5.2 | this page's own count, after [loopgen.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| 5 by 5 | 10.6 | 8.0 | this page's own count, after [loopgen.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |

So the habit is worth about two or three numbers. Step 4 doesn't wipe it out on small boards. Of the finished loops 42% are still as long as they can be at 5 by 5, 23% at 7 by 7 and 7% at 10 by 10 (this page's own count, after [loopgen.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz)). But a player can no longer rely on it, and that is the point.

## Do all the numbers fix the loop?

The usual recipe starts with a full board and takes numbers away. That works only if the full board has one answer. "I used to believe, without giving it much thought, that the answer was also yes", writes the puzzle author Nikolai Beluhov ([Beluhov, 2014](https://nbpuzzles.wordpress.com/ambiguous-all-clued-slitherlink-grids/)). It isn't, not even on 2 by 2 cells. Leave out one corner cell of the four, or the opposite one: both shapes give the same four numbers.

| Board | Loops | Not fixed by their numbers | Share | Source |
| --- | --- | --- | --- | --- |
| 2 by 2 | 13 | 4 | 31% | this page's own count, after [Beluhov, 2014](https://nbpuzzles.wordpress.com/ambiguous-all-clued-slitherlink-grids/) |
| 3 by 3 | 213 | 6 | 2.8% | [Keith, 2024](https://bkgm.com/Fiddler/pdf/Slitherlink.pdf) |
| 4 by 4 | 9,349 | 56 | 0.60% | this page's own count, after [Beluhov, 2023](https://arxiv.org/abs/2308.08798) |
| 5 by 5 | 1,222,363 | 186 | 0.015% | [Knuth, 2019](https://cs.stanford.edu/~knuth/fasc5c.ps.gz) |
| 6 by 6 | 487,150,371 | 67,760 | 0.014% | this page's own count, after [Knuth, 2019](https://cs.stanford.edu/~knuth/fasc5c.ps.gz) |
| 4 by 5, 5 by 6, 4 by 7, 3 by 8 | up to 18,438,929 | none | 0 | this page's own count, after [Beluhov, 2023](https://arxiv.org/abs/2308.08798) |

The last row isn't luck. Beluhov proved which boards are safe. Add 1 to the width and 1 to the height, because the dots count and not the cells. If the two sums have no common divisor but 1, every loop on the board is fixed by its full set of numbers. A common divisor of 2 is safe as well, if neither sum can be divided by 4. On all other boards with at least 2 cells each way there are two loops with the same numbers ([Beluhov, 2023, theorem 4](https://arxiv.org/abs/2308.08798)). So 10 by 10 is unsafe (11 and 11), and 9 by 10 is safe (10 and 11). Every square board from 2 by 2 on is unsafe. Two loops with the same numbers always have the same length ([theorem 1](https://arxiv.org/abs/2308.08798)). More than two loops can share their numbers, too. Among the 487 million of 6 by 6 there are two groups of four, and one is the mirror image of the other (this page's own count; Beluhov found it as the smallest case, [2014](https://nbpuzzles.wordpress.com/ambiguous-all-clued-slitherlink-grids/)). On a board without an edge it can't happen at all, writes Beluhov. So the fault comes from the rim.

The danger is small, but it isn't the same for all generators. Twisted loops are hit more often:

| Way of drawing, 5 by 5 | One loop in ... isn't fixed by all its numbers | Source |
| --- | --- | --- |
| Even draw from all loops | 6,572 | [Knuth, 2019](https://cs.stanford.edu/~knuth/fasc5c.ps.gz) |
| Loopy | 1,450 | this page's own count of a million draws, after [loopgen.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| Loopy without step 4 | 740 | this page's own count of a million draws, after [loopgen.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| Van der Knijff | 1,050 | this page's own count of a million draws, after [van der Knijff, 2021](https://www.cs.ru.nl/bachelors-theses/2021/Gerhard_van_der_Knijff___1006946___Solving_and_generating_puzzles_with_a_connectivity_constraint.pdf) |

Who looks for it? Loopy solves the full board first and draws a new loop if it can't. Slinker does the same after the fact: if no number at all could be removed, "we've just hit on a rare case where even with all numbers there are no unique solutions", and it starts again ([Hutton, 2008](https://github.com/timhutton/slinker/blob/74a1e9f6484a02d01ab5854c049b56ff9eaa341c/src/SlinkerGrid.cpp)). The thesis from Nijmegen checks the full set for its second puzzle, Masyu. For Slitherlink it doesn't mention a check ([van der Knijff, 2021](https://www.cs.ru.nl/bachelors-theses/2021/Gerhard_van_der_Knijff___1006946___Solving_and_generating_puzzles_with_a_connectivity_constraint.pdf)). A fault of one in a thousand is easy to miss in tests ([`TAX-89`](../../general/taxonomy.md#TAX-89)).

## Taking numbers away

Most recipes take the numbers away one at a time and put back what was needed. They differ in the judge:

| Judge | Who | What it promises | Source |
| --- | --- | --- | --- |
| A solver that knows certain steps and never guesses | Loopy. Slinker, if guessing is switched off | One answer, and those steps are enough to find it | [loopy.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz), [SlinkerGrid.h](https://github.com/timhutton/slinker/blob/74a1e9f6484a02d01ab5854c049b56ff9eaa341c/src/SlinkerGrid.h) |
| A solver that knows some rules and may try one side out | Carleton | One answer, and trials of one step at a time are enough | [slides, "Time Complexity"](https://cs.carleton.edu/cs_comps/1516/slither/final-results/presentation.pdf) |
| A general solver that looks for a second answer | Van der Knijff | One answer | [van der Knijff, 2021](https://www.cs.ru.nl/bachelors-theses/2021/Gerhard_van_der_Knijff___1006946___Solving_and_generating_puzzles_with_a_connectivity_constraint.pdf) |

How many numbers are left? We ran Loopy's four levels as described in the code, and beside them a judge that asks only for one answer. All loops come from Loopy's way of drawing:

| Judge | 5 by 5 | 7 by 7 | 10 by 10 | Source |
| --- | --- | --- | --- | --- |
| Easy | 11.5 | 22.6 | 45.6 | this page's own count, after [loopy.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| Normal | 11.4 | 22.3 | 45.7 | this page's own count, after [loopy.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| Tricky | 11.9 | 22.7 | 45.6 | this page's own count, after [loopy.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| Hard | 12.2 | 22.9 | 45.8 | this page's own count, after [loopy.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| Only one answer | 10.8 (43%) | 20.4 (42%) | 41.3 (41%) | this page's own count, after [van der Knijff, 2021](https://www.cs.ru.nl/bachelors-theses/2021/Gerhard_van_der_Knijff___1006946___Solving_and_generating_puzzles_with_a_connectivity_constraint.pdf) |

- **A judge with human steps costs few numbers.** It leaves about one more at 5 by 5, two more at 7 by 7, and four more at 10 by 10. Hutton had seen this in 2008. Without trials the puzzles were "nicer", and needed no more numbers, "intriguingly" ([Hutton, README.txt](https://github.com/timhutton/slinker/blob/74a1e9f6484a02d01ab5854c049b56ff9eaa341c/README.txt)). In our count they need a few. Each level was counted only on boards that it can solve with all numbers, so Easy and Normal had other boards than the last row. For Tricky and Hard they are nearly the same.
- **The level can't be read from the number of clues.** Easy and Hard leave nearly the same share (this page's own count, after [loopy.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz)).
- **It isn't the smallest number.** A random order stops when no single number can go. For 400 loops of 5 by 5 we also worked out the best possible set: 8.7 numbers on average instead of 10.8. The smallest puzzles of 5 by 5 have three numbers (this page's own count, with the list of [Knuth, 2019](https://cs.stanford.edu/~knuth/fasc5c.ps.gz)).
- **Adding is the longer way round.** Write numbers of a loop at random places until there is one answer, and 16.8 stand on a board of 5 by 5. Take away what isn't needed, and 10.8 are left, as before (this page's own count, after `MakePuzzleByAddingClues` in [SlinkerGrid.cpp](https://github.com/timhutton/slinker/blob/74a1e9f6484a02d01ab5854c049b56ff9eaa341c/src/SlinkerGrid.cpp), which the program doesn't call).
- **Threes say much, twos little.** A 2 can be right in six ways, a 1 or a 3 in four, a 0 in one. Two sources point it out ([Yoshinaka et al., 2012](https://orsj.org/wp-content/corsj/or57-11/or57_11_616.pdf), [Harris, 2018](https://www.gamedeveloper.com/design/what-game-devs-can-learn-from-japan-s-most-interesting-puzzle-magazine)). A puzzle of 5 by 5 can do with four numbers if all are 3. If all are 2 it needs at least 11 ([Knuth, 2019, exercise 415](https://cs.stanford.edu/~knuth/fasc5c.ps.gz)). A random order uses this only a little. It keeps 48% of the threes and 37% of the twos at 10 by 10 (this page's own count).

The Carleton group ran into another problem. "It's too hard!", says a slide. So they made two smaller sets of rules: those with an occurrence rate above 5% for easy puzzles, above 1% for hard ones. They also kept the shares of 1s, 2s and 3s near a fixed ratio. And their removal has a way back. If nothing more can go and too many numbers are left, the last one that went returns, and the program tries others ([slides, "Removing Numbers"](https://cs.carleton.edu/cs_comps/1516/slither/final-results/presentation.pdf), [abstract](https://cs.carleton.edu/cs_comps/1516/slither/final-results/abstract.html)).

### The order shows

Loopy, Slinker and the thesis all shuffle the cells before they start. Hutton says why: "don't want to have all the numbers on one side" ([Hutton, 2008](https://github.com/timhutton/slinker/blob/74a1e9f6484a02d01ab5854c049b56ff9eaa341c/src/SlinkerGrid.cpp)). We tried what happens without the shuffle. The judge asks for one answer, and the cells are tried row by row, from the top:

| Row, 7 by 7 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shuffled | 3.2 | 2.9 | 2.8 | 2.8 | 2.8 | 2.9 | 3.1 | this page's own count of 500 puzzles, after [Hutton, 2008](https://github.com/timhutton/slinker/blob/74a1e9f6484a02d01ab5854c049b56ff9eaa341c/src/SlinkerGrid.cpp) |
| From the top | **0** | 4.3 | 2.9 | 2.4 | 2.7 | 3.1 | 4.9 | this page's own count of 500 puzzles, after [Hutton, 2008](https://github.com/timhutton/slinker/blob/74a1e9f6484a02d01ab5854c049b56ff9eaa341c/src/SlinkerGrid.cpp) |

The first row was empty in all 500 puzzles, and at 10 by 10 in all 200. The numbers below it nearly always fix the loop without its help. On 5 by 5 that is so for all but 288 of the 1,222,363 loops, and 186 of these aren't fixed by any numbers. Without the first two rows, only 1 in 150 is fixed (this page's own count, with the list of [Knuth, 2019](https://cs.stanford.edu/~knuth/fasc5c.ps.gz)). The second row gets what the first one lost: 4.3 numbers instead of 2.9. The total is the same in both orders, 20 numbers. So nobody would notice the fault from an average.

The order can also do good. Ask for the twos first, because they say least, then for the ones, the threes and the noughts, with each group shuffled. On 4 by 4 this leaves 6.3 numbers on average and not 7.0, and 5.9 is the fewest possible. For loops drawn Loopy's way on 5 by 5 it's 9.6 and not 10.7. The puzzles get easier as well. A solver that knows three plain rules and may try out one side finds 96 of 100 of them and not 71. Turned round, with the noughts first, the order makes both worse. The price is a new habit: hardly a 2 is left (this page's own count, with the list of [Knuth, 2019](https://cs.stanford.edu/~knuth/fasc5c.ps.gz)).

The demo shows this with a night watchman who walks a closed round between sheds. It also has the safe sizes, two judges with two promises, and a round to find yourself.

<div class="demo" data-demo="the-night-watchmans-round" data-step="7" data-steps="5-10" markdown>

[Interactive demo: The night watchman's round, steps 5 to 10](../../demos/the-night-watchmans-round.html#step=7&steps=5-10)

</div>

### Patterns

Puzzles made by hand often have their numbers in a symmetrical pattern. Grandmaster Puzzles asks its authors for "a symmetric layout of givens or an interesting visual theme in the absence of symmetry" ([Grandmaster Puzzles](https://www.gmpuzzles.com/blog/slitherlink-rules-and-info/)). Knuth calls symmetry an "oft-unwritten rule" of such puzzles ([Knuth, 2019, exercise 418](https://cs.stanford.edu/~knuth/fasc5c.ps.gz)). A removal in random order gives no pattern. There are two ways to get one:

- **Take the numbers away in pairs.** Knuth made a puzzle this way: opposite numbers went together, "more or less at random, until no redundant pairs remained" ([Knuth, 2019, answer 419](https://cs.stanford.edu/~knuth/fasc5c.ps.gz)). Jim Bumgardner of Krazydad changed Loopy's code of 2007 "to produce symmetrical puzzles, which I prefer" ([Bumgardner, 2007](https://blog.krazydad.com/2007/11/16/new-puzzles-coming/)). The price is small. In our count 12.2 numbers are left at 5 by 5 instead of 10.8, 23.3 at 7 by 7 instead of 20.4, and 46.8 at 10 by 10 instead of 41.3 (this page's own count, after [Knuth, 2019](https://cs.stanford.edu/~knuth/fasc5c.ps.gz)).
- **Choose the cells first.** Yoshinaka and the co-authors drew a pattern of 36 cells on a board of 8 by 8 and gave one loop. Their program found all 1,669,424 puzzles whose numbers stand on these cells and lead to this loop. Of these 1,850 have no number too many, and four have the fewest. That took two seconds. With all 64 cells allowed the program didn't finish in a day ([Yoshinaka et al., 2012](https://orsj.org/wp-content/corsj/or57-11/or57_11_616.pdf)). So the pattern helps the designer and the computer.

## What each level can solve

| Level in Loopy | What it knows | Solves the full board, 5 by 5 | 7 by 7 | 10 by 10 | Source |
| --- | --- | --- | --- | --- | --- |
| Easy | The rules for one cell and one dot. No loop may close too early | 27% | 45% | 71% | [loopy.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz); this page's own count |
| Normal | Also notes on two sides that meet: at most one is a line, at least one is a line | 27% | 45% | 72% | [loopy.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz); this page's own count |
| Tricky | Also passes these notes on through cells and dots, so that a 3 can act on another 3 across a diagonal of twos | 99.9% | 100% | 100% | [loopy.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz); this page's own count |
| Hard | Also remembers which sides are alike and which are opposite, wherever they are, and uses odd and even | 99.9% | 100% | 100% | [loopy.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz); this page's own count |

These shares depend on how the loops are drawn. On 5 by 5 a solver like Easy finds 25 of 100 boards with all their numbers if Loopy drew them, and 71 of 100 with loops drawn evenly from the complete list (this page's own count, with the list of [Knuth, 2019](https://cs.stanford.edu/~knuth/fasc5c.ps.gz)).

The code names what is missing. The solver doesn't use the fact that every cell is inside or outside ([loopy.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz)). Players do. Jonathan Olson's guide builds a good part of its method on colouring the two parts ([Olson](https://jonathanolson.net/slitherlink/)).

A level is hard to hit on a small board. Step 8 throws away what the level below can solve, too. Of the puzzles made for Hard that is 65% at 5 by 5, 41% at 7 by 7 and 12% at 10 by 10 (this page's own count, after [loopy.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz)).

What about puzzles that only have one answer? We made 2,500 of 7 by 7 with the general judge and gave them to Loopy's levels. Hard solves 0.7% of them, Easy none. If Hard may also try out one side at a time, both ways, and keep what this proves, it solves 79% (this page's own count, after [loopy.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz)). At 10 by 10 it is none of 200, and 43% with such trials. The others need more than that. The author of the thesis noticed it, too: for bigger puzzles "more and more backtracking is needed, and it becomes very difficult for a human to solve it" ([van der Knijff, 2021](https://www.cs.ru.nl/bachelors-theses/2021/Gerhard_van_der_Knijff___1006946___Solving_and_generating_puzzles_with_a_connectivity_constraint.pdf)).

One step goes the other way. A player may argue that there is only one answer, so a move that would leave two can't be right. Olson lists such patterns. They are "less pure", and they fail if the puzzle has two answers after all ([Olson](https://jonathanolson.net/slitherlink/)). A generator can't use them, because it has to find that out ([`PUZZ-29`](../../specific/puzzles/README.md#PUZZ-29)). There is a nice case for this. In 2008 a reader told Bumgardner that a puzzle had three answers. An early version of the program for a new tiling was to blame. The reader had found it only because they don't use this shortcut ([Bumgardner, 2008, comments](https://blog.krazydad.com/2008/02/04/puzzle-building-and-the-creative-mind/)).

It happens in published puzzles as well. Alkhatib's solvers found several answers for three of 396 puzzles from a series by Nikoli ([Alkhatib, 2026](https://doc.neuro.tu-berlin.de/bachelor/2026-BA-OmarAlkhatib.pdf)). The Carleton group marks two of the ten puzzles in its table, which came from three websites ([slides, table 3](https://cs.carleton.edu/cs_comps/1516/slither/final-results/presentation.pdf)). Neither says whether the puzzle or a copy of it was wrong.

## How hard is it?

| Who | What counts | Tested with people? | Source |
| --- | --- | --- | --- |
| Loopy | The hardest kind of step that is needed. The manual only says that the setting "controls the difficulty" | Not mentioned | [loopy.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz), [manual](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/loopy.html) |
| Carleton, 2016 | How rare the rules are that a solver may use | Not mentioned | [slides](https://cs.carleton.edu/cs_comps/1516/slither/final-results/presentation.pdf) |
| Chan, 2026 | Ten levels by the hardest technique. "Level 1 feels gentle; Level 8 will make you sweat" | The maker's impression | [post](https://dev.to/ansonchan/building-a-slitherlink-puzzle-engine-in-rust-webassembly-3ebc) |
| Kwon-Tom Loop, a website with a puzzle a day | Words from "easy" to "very hard", one for each weekday. The site takes the time of every player for a ranking | The page doesn't say how a puzzle gets its word | [FAQ](https://www.kwontomloop.com/faq.php) |
| Alkhatib, 2026 | The number of steps, with a weight of 1 for plain steps, 4 for those with one trial and 9 for those with two | Compared with the publishers' labels | [thesis, section 2.2.4](https://doc.neuro.tu-berlin.de/bachelor/2026-BA-OmarAlkhatib.pdf) |

Alkhatib's comparison is the only one that we found, and it is large. A solver built like a person went through published puzzles. Its scores were ranked beside the difficulty that the publisher gives. A value of 1 would mean the same order, 0 no link:

| Series | Puzzles | Agreement | Source |
| --- | --- | --- | --- |
| Nikoli, Fresh | 999 | 0.72 | [Alkhatib, 2026, table 3.4](https://doc.neuro.tu-berlin.de/bachelor/2026-BA-OmarAlkhatib.pdf) |
| Nikoli, Tokoton | 395 | 0.47 | [Alkhatib, 2026, table 3.4](https://doc.neuro.tu-berlin.de/bachelor/2026-BA-OmarAlkhatib.pdf) |
| Janko, a website | 1,219 | 0.32 | [Alkhatib, 2026, table 3.4](https://doc.neuro.tu-berlin.de/bachelor/2026-BA-OmarAlkhatib.pdf) |

The lowest value belongs to the only labels that are said to rest on solving times. The thesis draws the careful conclusion: the score "should not be understood as an objective measure of human puzzle difficulty". It names what a solver misses, such as searching with the eyes and the patterns that experts know ([Alkhatib, 2026](https://doc.neuro.tu-berlin.de/bachelor/2026-BA-OmarAlkhatib.pdf)). [`PUZZ-12`](../../specific/puzzles/README.md#PUZZ-12) asks for the missing test.

## Made by hand or by a program?

- **Nikoli.** The page on the puzzle praises its "countless theorems", the small patterns that a player discovers ([Nikoli](https://www.nikoli.co.jp/en/puzzles/slitherlink/)). It doesn't say how the puzzles are made. For Sudoku the publisher has explained at length why it works by hand: a computer's puzzle lacks "the sense of communication between solver and author" ([Kanamoto](https://www.nikoli.co.jp/en/puzzles/sudoku/why_hand_made/)). In 2026 its president, Yoshinao Anpuku, said of Sudoku that experienced players used to spot a program's puzzles at once, by a repetitive "flavour". Now "the difference is becoming harder to see" ([Malay Mail, 2026](https://www.malaymail.com/news/malaysia/2026/05/30/sudoku-pioneer-yoshinao-anpuku-sees-malaysian-players-gaining-skills-beyond-number-grids/221345)).
- **Grandmaster Puzzles.** Its authors work by the rules quoted above. There must be one answer "that can be reached by logic alone" ([Grandmaster Puzzles](https://www.gmpuzzles.com/blog/slitherlink-rules-and-info/)).
- **By hand, backwards.** John Harris describes how to do it. Draw a loop. Look for places where a trick that you know from solving fits, write in the numbers for it, and rub out the lines that they give. Go on until the loop is gone. Such a puzzle can be solved for certain, but if tricks do all of it, it "probably won't be very difficult". For a hard one, add a few numbers and test ([Harris, 2018](https://www.gamedeveloper.com/design/what-game-devs-can-learn-from-japan-s-most-interesting-puzzle-magazine)). This is the opposite of a program that removes. The author knows the solver's path from the start.
- **Krazydad.** Bumgardner says it plainly: "I don't make the puzzles by hand". The site has 2.2 million puzzles, and 300 a day would be needed for that ([Bumgardner, 2025, at 0:16](https://www.youtube.com/watch?v=qb4gT9z_Ryo)). The first Slitherlinks came from Loopy's code, changed for symmetry and "to minimize the number of clues per puzzle" ([Bumgardner, 2007](https://blog.krazydad.com/2007/11/16/new-puzzles-coming/)).

No source that we could read lets the same players solve both kinds.

## What the sources don't say

Nobody publishes how long people take, by puzzle and by kind of step. We found no study of the times that Kwon-Tom Loop measures. Nikoli doesn't say how its Slitherlinks are made or checked. No author that we read reports how many loops a generator throws away, or shows that players notice the habit from step 3 of Loopy. The comment names the danger and no case. How the published puzzles spread their numbers is known only from a chart by the Carleton group: a little under half of the cells, by our reading, and the slides don't say which puzzles they counted ([Carleton, slides](https://cs.carleton.edu/cs_comps/1516/slither/final-results/presentation.pdf)). And our own model says nothing about beauty. It counts clumps and corners. Whether a loop looks good is for a person to say.

## Versions

| When | What changed | Source |
| --- | --- | --- |
| June 1989 | First puzzles, in number 26 of the magazine, with a number in every cell. The accounts name the inventors differently: three authors, two of them by pen name, or the editor Nobuhiko Kanamoto with ideas from two readers | [Conceptis](https://www.conceptispuzzles.com/index.aspx?uri=puzzle/slitherlink/history), [Grandmaster Puzzles](https://www.gmpuzzles.com/blog/slitherlink-rules-and-info/), [Knuth, 2019](https://cs.stanford.edu/~knuth/fasc5c.ps.gz) |
| 2005, 2006 | Loopy, by Mike Pinna | [loopy.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| 2007 | Krazydad starts with a changed Loopy | [Bumgardner, 2007](https://blog.krazydad.com/2007/11/16/new-puzzles-coming/) |
| 2008 | Lambros Lambrou rewrites Loopy for many tilings. Tim Hutton publishes Slinker | [loopy.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz), [SlinkerGrid.cpp](https://github.com/timhutton/slinker/blob/74a1e9f6484a02d01ab5854c049b56ff9eaa341c/src/SlinkerGrid.cpp) |
| 2012 | Program for all puzzles of a loop and a pattern | [Yoshinaka et al., 2012](https://orsj.org/wp-content/corsj/or57-11/or57_11_616.pdf) |
| 2014, 2023 | Beluhov shows full boards with several answers, and later proves where they exist | [2014](https://nbpuzzles.wordpress.com/ambiguous-all-clued-slitherlink-grids/), [2023](https://arxiv.org/abs/2308.08798) |
| 2019 | Knuth's draft counts all loops of 5 by 5 | [Knuth, 2019](https://cs.stanford.edu/~knuth/fasc5c.ps.gz) |
| 2026 | A solver's effort is compared with publishers' labels | [Alkhatib, 2026](https://doc.neuro.tu-berlin.de/bachelor/2026-BA-OmarAlkhatib.pdf) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Don't let every answer be as good as it can be by your own measure. Players can use the habit as a clue. Spoil it with a few random changes, or leave room from the start | [`SBS-36`](../../general/search-based.md#SBS-36), [`TAX-17`](../../general/taxonomy.md#TAX-17) | [loopgen.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz), [Hutton, 2008](https://github.com/timhutton/slinker/blob/74a1e9f6484a02d01ab5854c049b56ff9eaa341c/src/SlinkerGrid.cpp) |
| Before you take clues away, check that all of them together fix the answer. It fails rarely enough to slip through tests | [`PUZZ-1`](../../specific/puzzles/README.md#PUZZ-1), [`TAX-89`](../../general/taxonomy.md#TAX-89) | [Beluhov, 2014](https://nbpuzzles.wordpress.com/ambiguous-all-clued-slitherlink-grids/), [Hutton, 2008](https://github.com/timhutton/slinker/blob/74a1e9f6484a02d01ab5854c049b56ff9eaa341c/src/SlinkerGrid.cpp) |
| Look whether a board of another size takes the problem away. One more row makes every full board of 10 by 10 safe | [Puzzles](../../specific/puzzles/README.md): no rule yet | [Beluhov, 2023](https://arxiv.org/abs/2308.08798) |
| Let the solver that stands for your players decide which clue may go, not one that only counts answers. It costs a few clues more, and the puzzles can be solved without trials | [`PUZZ-11`](../../specific/puzzles/README.md#PUZZ-11), [`PUZZ-50`](../../specific/puzzles/README.md#PUZZ-50) | [Hutton, README.txt](https://github.com/timhutton/slinker/blob/74a1e9f6484a02d01ab5854c049b56ff9eaa341c/README.txt), [van der Knijff, 2021](https://www.cs.ru.nl/bachelors-theses/2021/Gerhard_van_der_Knijff___1006946___Solving_and_generating_puzzles_with_a_connectivity_constraint.pdf) |
| Shuffle the order in which you take things away. The places that you ask first lose the most | [`PUZZ-54`](../../specific/puzzles/README.md#PUZZ-54) | [Hutton, 2008](https://github.com/timhutton/slinker/blob/74a1e9f6484a02d01ab5854c049b56ff9eaa341c/src/SlinkerGrid.cpp), [loopy.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| If the pattern of the clues should look designed, decide on it before you take clues away, or remove them in groups that keep it | [`PUZZ-36`](../../specific/puzzles/README.md#PUZZ-36), for symmetry | [Knuth, 2019](https://cs.stanford.edu/~knuth/fasc5c.ps.gz), [Yoshinaka et al., 2012](https://orsj.org/wp-content/corsj/or57-11/or57_11_616.pdf) |
| Compare what your generator draws with the complete list for a small size. It shows what the method can never make | [`SBS-35`](../../general/search-based.md#SBS-35), [`TAX-7`](../../general/taxonomy.md#TAX-7) | [Knuth, 2019](https://cs.stanford.edu/~knuth/fasc5c.ps.gz) |
| Don't sell the number of clues or the effort of a solver as difficulty | [`PUZZ-9`](../../specific/puzzles/README.md#PUZZ-9), [`PUZZ-12`](../../specific/puzzles/README.md#PUZZ-12) | [Alkhatib, 2026](https://doc.neuro.tu-berlin.de/bachelor/2026-BA-OmarAlkhatib.pdf) |

## How our counts were made

- **All loops.** The first program goes through the dots of a board and remembers how the open ends of the lines belong together. So it counts all loops, lists them for boards up to 6 by 6, and draws one at random with equal odds for every loop. It gives 213 and 1,222,363, as [Keith](https://bkgm.com/Fiddler/pdf/Slitherlink.pdf) and [Knuth](https://cs.stanford.edu/~knuth/fasc5c.ps.gz) do, and the same 3 and 93 pairs with the same numbers. A second program, written apart in another language, looks at all sets of cells up to 5 by 5 and tests each for holes and corners. It agrees in every number, also in the 5,124 and the 28,465. A third repeats Keith's 41,433 puzzles of 3 by 3 and the 5,299 that have no number too many ([Keith, 2024](https://bkgm.com/Fiddler/pdf/Slitherlink.pdf)).
- **Ways of drawing.** We wrote them from the descriptions, with random numbers of our own, and drew 10,000 loops of 10 by 10 for each way (1,000 for Slinker). The second program tries out with a flood fill whether a cell may flip, and gets its even draws from a long walk of single flips. For Loopy, van der Knijff and the even draw it differs by less than 1 in the length and by 0.1 in the clumps ([loopgen.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz)). On the Carleton slides it is open whether the rule looks at all cells of the loop or only at those in one of two lists. We took all.
- **Loopy's levels.** Our solver follows the description in the code, but goes on until none of its steps finds anything. No answer that it found was ever wrong. A second program for the levels, written again from the description, gave the same verdict on all 480 puzzles that we compared ([loopy.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz)).
- **One answer.** The judge tries the other value for each open side. For the 480 puzzles a general solver confirmed that there is one answer, and that no single number can go (after [van der Knijff, 2021](https://www.cs.ru.nl/bachelors-theses/2021/Gerhard_van_der_Knijff___1006946___Solving_and_generating_puzzles_with_a_connectivity_constraint.pdf)). At 10 by 10 our judge gave up on 86 of 20,200 questions and kept the number, so the true average may be a little smaller.
- **How many puzzles.** Numbers left: 5,000 puzzles for each judge at 5 by 5, 500 at 7 by 7 (2,500 for the last row), and 200 to 400 at 10 by 10. The averages of the last column are safe to about half a number. The best possible sets come from a complete search against all 1,222,363 loops (list after [Knuth, 2019](https://cs.stanford.edu/~knuth/fasc5c.ps.gz)).
- **Limits.** All loops for the counts of numbers come from Loopy's way of drawing. Others would give other averages. Boards of 20 by 20 weren't tried ([loopgen.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz)).

## Open-source implementations

- `7` [Simon Tatham's Portable Puzzle Collection, source archive](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) (C, MIT licence): `loopgen.c` draws the loop, `loopy.c` holds the levels and the removal.
- `6` [Slinker](https://github.com/timhutton/slinker/blob/74a1e9f6484a02d01ab5854c049b56ff9eaa341c/src/SlinkerGrid.cpp) (C++, GPL 3): growth by three flips, removal, and an unused way that adds numbers.

## Tutorials and further reading

- `5` [How Slitherlink Should be Solved](https://jonathanolson.net/slitherlink/) (Jonathan Olson; Analysis): patterns, notes on pairs of sides, colours and moves that rest on "only one answer". Good to know before you write a solver.
- `5` [What game devs can learn from Japan's most interesting puzzle magazine](https://www.gamedeveloper.com/design/what-game-devs-can-learn-from-japan-s-most-interesting-puzzle-magazine) (John Harris, Game Developer, 2018; Analysis): how to make such a puzzle by hand.
- `4` [Building a Slitherlink Puzzle Engine in Rust + WebAssembly](https://dev.to/ansonchan/building-a-slitherlink-puzzle-engine-in-rust-webassembly-3ebc) (Anson Chan, 2026; Developer): a pipeline that fills a database, with ten levels.

Other pages cover the neighbours: [nonograms](../nonograms/README.md), where no clue may be left out, [KenKen](../kenken/README.md), where the cut is the clue, and [Simon Tatham's collection](../simon-tathams-puzzles/README.md) as a whole.
