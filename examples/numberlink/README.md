# Numberlink: two puzzles under one name, and the line that lies beside itself

Numberlink is a logic puzzle on a grid. Some cells hold a mark, and each mark is there twice. The player joins equal marks with lines that run from cell to cell and never cross. The app [Flow Free](https://www.bigduckgames.com/flowfree) made it famous, with coloured dots for marks and the rule that the lines must cover the whole board. The Japanese publisher [Nikoli](https://www.nikoli.co.jp/en/puzzles/numberlink/) prints it with numbers. Another name is Arukone ([Janko](https://www.janko.at/Raetsel/Arukone/index.htm)). The idea is older. In 1897 Sam Loyd asked how neighbours can walk to their own gates without crossing paths ([Adcock et al., 2014](https://arxiv.org/abs/1410.5845)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

A program can fill a board with lines in a moment. It writes down the ends, rubs out the lines, and has a puzzle. But almost no such puzzle has only one answer. This is what the sources and our own counts say about it:

- **There are two puzzles under one name.** In one the lines must use every cell. In the other they needn't. The rule looks harmless and changes much: what counts as one solution, and what players find hard ([below](#must-the-lines-use-every-cell); [Janko](https://www.janko.at/Raetsel/Arukone/index.htm)).
- **A random full board is a bad start.** Of the boards of 5 by 5 with five lines, 15% have ends that can be joined in only one way. Of those of 8 by 8 with eight lines we drew 200,000, and 8 were like that ([below](#when-is-there-only-one-solution); this page's own count, after [Yoshinaka et al., 2012](https://orsj.org/wp-content/corsj/or57-11/or57_11_616.pdf)).
- **One habit makes the difference: no line may lie beside itself.** Keep this, and with the same numbers of lines 97% of the boards of 5 by 5 have one solution, and 72% of those of 8 by 8 ([below](#a-line-that-lies-beside-itself); this page's own count, after [gen.py, 2019](https://github.com/thomasahle/numberlink/blob/541c30cf23db90d6c1b874c8ab6d1b8d8054a401/gen/gen.py)).
- **We found no word by the makers of Flow Free on how their levels are made.** But in 2012 they said what every level has: a solution in which no line doubles back. They didn't say that there is only one ([Big Duck Games, 22 August 2012](https://bigduckgames.wordpress.com/2012/07/28/whats-new-in-flow-free-v1-2/#comment-184)).
- **For people, size counts most, and more colours make a board easier.** 86 players rated 40 levels of Flow Free, and no other number followed their ratings as closely as the size. On the colours the study and the makers of the game agree ([below](#what-makes-it-hard-for-people); [van Kreveld et al., 2015](https://ics-websites.science.uu.nl/docs/vakken/mscip/assignments/CIG2015-AutomatedPuzzleDifficultyEstimation.pdf), [Big Duck Games, 2016](https://bigduckgames.wordpress.com/2016/10/12/flow-free-hexes/#comment-2305)).
- **We found no sure way to solve it by reasoning.** One maker of a generator couldn't put it into words, and an expert's guide teaches how to guess well ([Puzzle Madness](https://puzzlemadness.co.uk/howwemakenumberlink/), [Mebane, 2010](https://mellowmelon.wordpress.com/2010/07/24/numberlink-primer/)).

**Terms.** A *line* joins the two *ends* with the same mark. A board is *full* if the lines use every cell. A line *lies beside itself* if two of its cells are neighbours but don't follow each other on the line. The sources say that it touches itself or doubles back. A *tidy* board is full, and none of its lines lies beside itself. A *pair* is the two ends of one line, so a board has as many pairs as lines.

**A note on evidence.** The recipes are told by the people who wrote them, in posts, a thesis, a paper and public source code (Developer). One study asked players (Analysis). What solvers say about their own thinking is one person's account. Counts marked as this page's *own* are explained [at the end](#how-our-counts-were-made). No published puzzle is shown here.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | The generators here: an experiment by Simon Tatham (2005), two programs by Thomas Dybdahl Ahle (2012 and 2019), the website Puzzle Madness (no date), a bachelor's thesis by Joshua Lelipaly (2025) and one for training video models by Tinghui Zhu and seven others (2026) (Developer) | [path.c](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz), [gen.go](https://github.com/thomasahle/numberlink/blob/541c30cf23db90d6c1b874c8ab6d1b8d8054a401/gen.go), [gen.py](https://github.com/thomasahle/numberlink/blob/541c30cf23db90d6c1b874c8ab6d1b8d8054a401/gen/gen.py), [Puzzle Madness](https://puzzlemadness.co.uk/howwemakenumberlink/), [Lelipaly, 2025](https://theses.liacs.nl/pdf/2025-2026-LelipalyJJoshua.pdf), [Zhu et al., 2026](https://arxiv.org/abs/2605.15458) |
| Generates | The places of the marks on an empty grid ([puzzles](../../specific/puzzles/README.md); game scenarios in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers)) | [Puzzle Madness](https://puzzlemadness.co.uk/howwemakenumberlink/) |
| When | Ahle's programs are started by hand, and the newer one may take "a while" for boards higher than 20 cells. Puzzle Madness doesn't say when its program runs (Developer) | [Ahle, README](https://github.com/thomasahle/numberlink/blob/541c30cf23db90d6c1b874c8ab6d1b8d8054a401/README.md), [Puzzle Madness](https://puzzlemadness.co.uk/howwemakenumberlink/) |
| Seed | Lelipaly: size, number of pairs and seed go in. Tatham's test program has a fixed one. Ahle's take the clock or none (Developer) | [Lelipaly, 2025, figure 10](https://theses.liacs.nl/pdf/2025-2026-LelipalyJJoshua.pdf), [path.c](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz), [gen.go](https://github.com/thomasahle/numberlink/blob/541c30cf23db90d6c1b874c8ab6d1b8d8054a401/gen.go) |
| Approach | Mostly solution first, then the lines are rubbed out. Only Lelipaly puts the ends first and asks a solver ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes)) (Developer) | [Puzzle Madness](https://puzzlemadness.co.uk/howwemakenumberlink/), [Lelipaly, 2025, section 4](https://theses.liacs.nl/pdf/2025-2026-LelipalyJJoshua.pdf) |
| Licences | Ahle's programs: Affero GPL 3. Tatham's collection: MIT | [Ahle, README](https://github.com/thomasahle/numberlink/blob/541c30cf23db90d6c1b874c8ab6d1b8d8054a401/README.md), [source archive](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |

## Adopted references

- `7` [Automated Puzzle Difficulty Estimation](https://ics-websites.science.uu.nl/docs/vakken/mscip/assignments/CIG2015-AutomatedPuzzleDifficultyEstimation.pdf) (Marc van Kreveld, Maarten Löffler and Paul Mutser, Utrecht, 2015, copy on the university's site; Analysis): how hard 86 people found 40 levels of Flow Free, and which numbers of a level go with it. **Start here for difficulty.**
- `7` [How we make Numberlink puzzles](https://puzzlemadness.co.uk/howwemakenumberlink/) (Puzzle Madness, no date; Developer): the whole recipe of a website in eight steps and three checks, with the reasons for some of them. **Start here for making.**
- `7` [Simon Tatham's Portable Puzzle Collection, source archive](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) (file `unfinished/path.c`, notes of 2005 and 2020, version 20261129, MIT licence; Developer): why a generator that works wasn't good enough, and what a solver with human steps would need.
- `6` [Applications to Various Link Puzzles](https://orsj.org/wp-content/corsj/or57-11/or57_11_616.pdf) (Ryo Yoshinaka, Hiroaki Iwashita, Jun Kawahara, Toshiki Saitoh, Koji Tsuruma and Shin-ichi Minato, 2012, in Japanese, title translated; Developer): every good puzzle of a small board, listed at once.
- `6` [Numberlink, README](https://github.com/thomasahle/numberlink/blob/541c30cf23db90d6c1b874c8ab6d1b8d8054a401/README.md) (Thomas Dybdahl Ahle, 2012 to 2026, Affero GPL 3; Developer): two generators, a fast solver, and the law of the corners on which it rests.
- `6` [A Numberlink Solving Primer](https://mellowmelon.wordpress.com/2010/07/24/numberlink-primer/) (Palmer Mebane, 2010; Analysis): how an expert and author of puzzles solves them, and why proof isn't the way.
- `6` [Zig-Zag Numberlink is NP-Complete](https://arxiv.org/abs/1410.5845) (Aaron Adcock, Erik D. Demaine, Martin L. Demaine, Michael P. O'Brien, Felix Reidl, Fernando Sánchez Villaamil and Blair D. Sullivan, 2014; Analysis): the kinds of rules, the history back to 1897, and a proof that the full version is hard for computers.
- `5` [How to solve and generate Numberlink puzzles using SAT](https://theses.liacs.nl/pdf/2025-2026-LelipalyJJoshua.pdf) (Joshua J. Lelipaly, bachelor's thesis, Leiden, 2025; Developer): ends at random, a general solver, and two quick tests before it.
- `5` [Arukone](https://www.janko.at/Raetsel/Arukone/index.htm) (Otto Janko's website, in German; Analysis): 590 puzzles ordered by the time that they take, and a clear text on the rule of full boards.
- `5` [What's new in Flow Free v1.2, comment of 22 August 2012](https://bigduckgames.wordpress.com/2012/07/28/whats-new-in-flow-free-v1-2/#comment-184) (Big Duck Games; Developer): one answer to a player, on what every level has.
- `4` [Video Models Can Reason with Verifiable Rewards](https://arxiv.org/abs/2605.15458) (Tinghui Zhu, Sheng Zhang, James Y. Huang, Selena Song, Xiaofei Wen, Yuankai Li, Hoifung Poon and Muhao Chen, 2026; Developer): appendix A.2 cuts one long walk into lines.

## How it works: Puzzle Madness

This is the only complete recipe in plain words that we found, told by a website that offers the puzzles. The text has no date. The program is in C++ and has just over 1,600 lines, against 1,000 to 1,250 for most other puzzles of the site.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Begin with an empty grid** and lay one random line with at most six turns. The maker found that six "gave the puzzles with the attributes I wanted" | A first obstacle | Developer | [Puzzle Madness, steps 1 and 2](https://puzzlemadness.co.uk/howwemakenumberlink/) |
| 2 | **Join two free cells by a shortest way.** The first is a dead end, if there is one. The second is any cell that can be reached | [Fill the tightest place first](../../general/constraint-solving.md#CONS-13) | Developer | [step 3](https://puzzlemadness.co.uk/howwemakenumberlink/) |
| 3 | **Mend small holes.** If three free cells or fewer are cut off, lengthen lines into them | [Repair instead of a new start](../../general/machine-learning.md#ML-5) | Developer | [step 4](https://puzzlemadness.co.uk/howwemakenumberlink/) |
| 4 | **Repeat steps 2 and 3** until the grid is full | A loop | Developer | [step 5](https://puzzlemadness.co.uk/howwemakenumberlink/) |
| 5 | **Join lines whose ends are neighbours**, which happens often | Longer lines | Developer | [step 6](https://puzzlemadness.co.uk/howwemakenumberlink/) |
| 6 | **Throw the board away if a line has only two cells** | [Generate and test](../../specific/puzzles/README.md#PUZZ-4) | Developer | [step 7](https://puzzlemadness.co.uk/howwemakenumberlink/) |
| 7 | **Number the lines again, and test**: no ring, neither too many lines nor too few, only one solution | [The cheap tests first](../../general/taxonomy.md#TAX-29) | Developer | [last steps](https://puzzlemadness.co.uk/howwemakenumberlink/) |

The limits for the number of lines can't be meant as they are printed: 0.85 to 1.15 times the number of cells. With at least three cells to a line, there are at most a third as many lines as cells. A factor must be missing (this page's reading; [Puzzle Madness](https://puzzlemadness.co.uk/howwemakenumberlink/)).

The last test is a search with steps back, "heavily inspired" by the solver of Thomas Dybdahl Ahle. It goes on after the first solution, because the maker wants all puzzles "to have a unique solution". Whether the program refuses lines that lie beside themselves isn't said. The recipe wasn't planned. "We didn't sit down and design this 'algorithm', it evolved." The makers looked at what came out, named what they didn't like, and changed the program until it was gone ([Puzzle Madness](https://puzzlemadness.co.uk/howwemakenumberlink/)).

## Six ways to make a board

| Who | How | What it favours | Looks for a second solution? | Source |
| --- | --- | --- | --- | --- |
| Tatham, 2005 | Add a line between two free cells that lie far apart. If none fits, lengthen a line by one cell and push the others aside | Lengthening only when it must gives too many short lines. Lengthening whenever it can gives very few lines, "staggeringly interwoven", and always a second solution that leaves cells empty | No. It would need a solver "somehow!" | [path.c](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| Ahle, 2012 | Cover the board with dominoes and shuffle them by turning pairs. Then join lines at their ends at random, but only if the new line doesn't lie beside itself | Tidy boards, with many lines of two cells | No | [gen.go](https://github.com/thomasahle/numberlink/blob/541c30cf23db90d6c1b874c8ab6d1b8d8054a401/gen.go) |
| Ahle, 2019 | Draw one path along the left side, one along the right, and small rings between them. These are the places where lines turn or end. Stop when the board is tidy and has a wished number of lines | Tidy boards, and no two equal marks side by side | No. The README says that the program can't tell | [gen.py](https://github.com/thomasahle/numberlink/blob/541c30cf23db90d6c1b874c8ab6d1b8d8054a401/gen/gen.py), [README](https://github.com/thomasahle/numberlink/blob/541c30cf23db90d6c1b874c8ab6d1b8d8054a401/README.md) |
| Puzzle Madness | Shortest ways, holes mended, neighbours joined (above) | A mix of short and long lines, and none of two cells | Yes | [Puzzle Madness](https://puzzlemadness.co.uk/howwemakenumberlink/) |
| Lelipaly, 2025 | Put the pairs on random cells and let a solver look for any solution. If there is none, draw again | Few pairs, because it is slow with many. With eight pairs on 10 by 10 cells it takes more than ten seconds | No. The thesis names it as future work | [Lelipaly, 2025, sections 4, 6 and 8](https://theses.liacs.nl/pdf/2025-2026-LelipalyJJoshua.pdf) |
| Zhu et al., 2026 | Lay one path through all cells and cut it at random into lines of at least two cells | A certain solution, for 10,000 boards of 5 by 5 to 8 by 8 | Not mentioned | [Zhu et al., 2026, appendix A.2](https://arxiv.org/abs/2605.15458) |

A seventh way makes no choice at all. Yoshinaka and five others list *every* good puzzle of a board. They follow all ways to draw lines at once, keep the pairs of ends that have come up, and strike out those that come up twice. "Good" means that there is one solution, even if cells may stay empty, and that it uses all cells. A board of 5 by 6 has 784,030,205 good puzzles, counting turned and mirrored ones separately. The program needed 3,553 seconds. For 6 by 6 it didn't finish in a day, but it showed that three pairs are the fewest, and that 304 good puzzles have three ([Yoshinaka et al., 2012](https://orsj.org/wp-content/corsj/or57-11/or57_11_616.pdf)).

## Must the lines use every cell?

| Who | The rule | Source |
| --- | --- | --- |
| Nikoli | Not among the rules on its page | [Nikoli](https://www.nikoli.co.jp/en/puzzles/numberlink/) |
| Janko's Arukone | "Not every cell is necessarily passed through by a line" | [Janko, rules](https://www.janko.at/Raetsel/Arukone/Regeln.htm) |
| Janko's Arukone² | Every cell | [Janko, Arukone²](https://www.janko.at/Raetsel/Arukone-2/index.htm) |
| Flow Free | Players must "cover the entire board" | [Big Duck Games](https://www.bigduckgames.com/flowfree) |
| Puzzle Baron, a website | Every square, and no line may "double back on itself" | [Puzzle Baron](https://numberlinks.puzzlebaron.com/) |

Behind Nikoli's rules there is a custom. All squares will be used, writes the puzzle author Palmer Mebane, but this is "merely an unwritten requirement for any that nikoli publish" ([Mebane, 2010](https://mellowmelon.wordpress.com/2010/07/24/numberlink-primer/)). Janko explains where it comes from: if a puzzle leaves cells empty, it mostly has several solutions, and puzzle makers want one. Then the page warns of a mistake. Many authors add the rule and think that it only helps the solver. But it can turn the puzzle into another one. Without the rule the question is how the lines can pass each other at all. With it, that may be very easy, and the work is to make the lines longer by detours until no cell is left ([Janko, in German](https://www.janko.at/Raetsel/Arukone/index.htm)). The smallest case has 2 by 2 cells and two equal marks side by side. Without the rule the line is two cells long. With it, the line must run round the other two cells and come back beside its own beginning.

Two others describe the same thing. Van Kreveld and co-authors saw levels of Flow Free in which all pairs can be joined and holes remain, and filling them "is also not always a simple task" ([van Kreveld et al., 2015](https://ics-websites.science.uu.nl/docs/vakken/mscip/assignments/CIG2015-AutomatedPuzzleDifficultyEstimation.pdf)). And it is one of the reasons why Tatham's generator never became a game. Its boards with few lines "invariably" had a second solution that left many squares unfilled ([path.c](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz)).

How much does the rule carry? We listed every full board up to 5 by 5:

| Board | Full boards | Different puzzles | One solution, if every cell must be used | One solution, even if cells may stay empty | Source |
| --- | --- | --- | --- | --- | --- |
| 3 by 3 | 242 | 196 | 150 | 86 | this page's own count, after [Yoshinaka et al., 2012](https://orsj.org/wp-content/corsj/or57-11/or57_11_616.pdf) |
| 4 by 4 | 99,636 | 70,938 | 51,836 | 16,410 | this page's own count, after [Yoshinaka et al., 2012](https://orsj.org/wp-content/corsj/or57-11/or57_11_616.pdf) |
| 4 by 5 | 2,993,923 | 1,890,450 | 1,246,273 | 338,460 | this page's own count, after [Yoshinaka et al., 2012](https://orsj.org/wp-content/corsj/or57-11/or57_11_616.pdf) |
| 5 by 5 | 232,227,462 | 125,226,998 | 72,013,056 | 16,027,290 | this page's own count, after [Yoshinaka et al., 2012](https://orsj.org/wp-content/corsj/or57-11/or57_11_616.pdf) |
| 5 by 6 | 18,761,103,861 | not counted | not counted | 784,030,205 | [Yoshinaka et al., 2012](https://orsj.org/wp-content/corsj/or57-11/or57_11_616.pdf); this page's own count |

The demo lets you lay the lines yourself, first with cells that may stay empty and then without.

<div class="demo" data-demo="thirsty-beds" data-step="2" data-steps="1-4" markdown>

[Interactive demo: Thirsty beds, steps 1 to 4](../../demos/thirsty-beds.html#step=2&steps=1-4)

</div>

So on 5 by 5 more than three of four puzzles with one solution owe it to the rule. Take the rule away, and they have several. The other way round a single solution doesn't force the lines to use every cell, at least not on tiny boards. On 4 by 5 there are 110,469 puzzles with exactly one solution in which no two equal marks are neighbours. Only 20,797 of them use every cell (this page's own count, after [Janko](https://www.janko.at/Raetsel/Arukone/index.htm)).

## When is there only one solution?

It depends on the number of lines. These are all boards of 5 by 5. "Tidy" means that no line lies beside itself:

| Lines | Full boards | One solution, if every cell must be used | Tidy boards | One solution among the tidy ones | Source |
| --- | --- | --- | --- | --- | --- |
| 3 | 2,438,836 | 1.7% | 0.08% | 48% | this page's own count, after [Yoshinaka et al., 2012](https://orsj.org/wp-content/corsj/or57-11/or57_11_616.pdf) |
| 4 | 13,709,316 | 6.7% | 0.36% | 87% | this page's own count, after [Yoshinaka et al., 2012](https://orsj.org/wp-content/corsj/or57-11/or57_11_616.pdf) |
| 5 | 40,090,890 | 14.7% | 1.1% | 97.0% | this page's own count, after [Yoshinaka et al., 2012](https://orsj.org/wp-content/corsj/or57-11/or57_11_616.pdf) |
| 6 | 65,829,488 | 25.0% | 3.0% | 99.3% | this page's own count, after [Yoshinaka et al., 2012](https://orsj.org/wp-content/corsj/or57-11/or57_11_616.pdf) |
| 7 | 62,668,048 | 36.9% | 7.0% | 99.9% | this page's own count, after [Yoshinaka et al., 2012](https://orsj.org/wp-content/corsj/or57-11/or57_11_616.pdf) |
| 8 | 34,618,916 | 49.9% | 14.9% | 99.99% | this page's own count, after [Yoshinaka et al., 2012](https://orsj.org/wp-content/corsj/or57-11/or57_11_616.pdf) |

More lines help. But they are also shorter, and short lines leave little to find. With eight lines on 25 cells, a line has three cells on average.

Larger boards can't be listed, but one can draw from all of them so that each is equally likely. We gave each board as many lines as it has rows:

| Board, lines | One solution, any full board | One solution, tidy boards | The same, even if cells may stay empty | Source |
| --- | --- | --- | --- | --- |
| 5 by 5, 5 | 14.7% | 97.0% | 96.4% | this page's own count, after [Yoshinaka et al., 2012](https://orsj.org/wp-content/corsj/or57-11/or57_11_616.pdf) |
| 6 by 6, 6 | 2.3% | 90% | 89% | this page's own count, after [Yoshinaka et al., 2012](https://orsj.org/wp-content/corsj/or57-11/or57_11_616.pdf) |
| 7 by 7, 7 | 0.2% | 82% | 79% | this page's own count, after [Yoshinaka et al., 2012](https://orsj.org/wp-content/corsj/or57-11/or57_11_616.pdf) |
| 8 by 8, 8 | 8 of 200,000 | 72% | 68% | this page's own count, after [Yoshinaka et al., 2012](https://orsj.org/wp-content/corsj/or57-11/or57_11_616.pdf) |

The first column falls so fast that drawing at random and testing comes to nothing from about 7 by 7 on. The second falls slowly. What counts for it is mostly how long the lines are, and hardly how large the board is. With about five cells to a line, 95 to 97% of the tidy boards of all four sizes have one solution (the count of the demo [below](#what-each-way-favours)). Full boards of any kind lose with the size as well, because each line more is one more chance to lie beside itself. On 7 by 7, tidy boards have one solution in 97% of cases with ten lines, in 47% with five, and in 3% with three (this page's own count, after [gen.py](https://github.com/thomasahle/numberlink/blob/541c30cf23db90d6c1b874c8ab6d1b8d8054a401/gen/gen.py)).

## A line that lies beside itself

Why does this one habit matter so much? Think of a line that comes back and runs beside itself. It could jump across at the place where it touches, and leave the detour out. If cells may stay empty, that is a second solution at once. So every puzzle that has one solution without the rule of full boards is tidy. Mebane says it from the solver's side: "if the path bent back on itself prematurely, you would be able to shortcut it and get alternate solutions" ([Mebane, 2010](https://mellowmelon.wordpress.com/2010/07/24/numberlink-primer/)).

The other direction isn't certain, but on small boards it is nearly so. In all boards of 5 by 5 there are 16,074,198 tidy ones, and 99.7% have a single solution, whether cells may stay empty or not. On 5 by 6 it is again 99.7%, of 786,387,909 (this page's own count, after [Yoshinaka et al., 2012](https://orsj.org/wp-content/corsj/or57-11/or57_11_616.pdf)). Ahle built on this without saying how good it is. The solver "will assume the puzzle has just one solution" with a tidy board, and the comment in the generator calls such puzzles "pseudo-unique" ([README](https://github.com/thomasahle/numberlink/blob/541c30cf23db90d6c1b874c8ab6d1b8d8054a401/README.md), [gen.py](https://github.com/thomasahle/numberlink/blob/541c30cf23db90d6c1b874c8ab6d1b8d8054a401/gen/gen.py)).

A tidy board also has a law of its own. Two authors describe it, one for solving by hand and one for a program:

- **Turns stand in diagonal rows, and each row begins at an end.** In a corner of the board without a mark, the line must turn. In the cell diagonally inside it, the next line must turn as well, and so on, "until you hit a number" ([Mebane, 2010](https://mellowmelon.wordpress.com/2010/07/24/numberlink-primer/)).
- **So a tidy board is known from its ends and the lengths of these rows.** Ahle calls them spikes. Each end has at most two of them, and never in opposite directions. This is "the most important part of what makes Numberlink fast" ([Ahle, README](https://github.com/thomasahle/numberlink/blob/541c30cf23db90d6c1b874c8ab6d1b8d8054a401/README.md)).

The reason is short. If the cell inside a turn were joined to one of its two neighbours on the line, it would belong to that line and lie beside it. So it can only be an end, or turn the same way. In all 16,074,198 tidy boards of 5 by 5 no turn breaks the law (this page's own count, after [Ahle, README](https://github.com/thomasahle/numberlink/blob/541c30cf23db90d6c1b874c8ab6d1b8d8054a401/README.md)). It also says why few lines and one solution don't go together easily. Three lines have six ends, so at most twelve rows hold all the turns of the board.

There is a middle way between the two rules. Write into the rules that no line may lie beside itself, as [Puzzle Baron](https://numberlinks.puzzlebaron.com/) does, a site where one can play boards from Ahle's program ([Ahle, README](https://github.com/thomasahle/numberlink/blob/541c30cf23db90d6c1b874c8ab6d1b8d8054a401/README.md)). Then the many solutions with a detour don't count any more. Of the tidy boards that we drew on 5 by 5 to 8 by 8, with as many lines as rows, about 99% have only one solution under this rule. The rule helps only together with full boards, though. If cells may stay empty, it changes nothing for a tidy board, because a second solution that lies beside itself always hides another one that doesn't. And on a full board that was made anyhow the two rules together usually leave no solution at all. With five lines on 5 by 5 that is so in 99 of 100 (our count, [demo](../../demos/thirsty-beds.html)). With three lines on 7 by 7, tidy boards still have one solution in 97% of cases (this page's own count, after [Puzzle Baron](https://numberlinks.puzzlebaron.com/)).

## What each way favours

Four of the ways side by side, at 8 by 8 cells. The first two rows are the measure: a draw from all full boards, and one from all tidy boards. Ahle's dominoes choose their number of lines themselves:

| Way | Lines | Lines of two cells | Longest line | Turns per 100 cells | Tidy | One solution, full boards only | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Any full board | 8 | 13% | 18.6 | 45 | none of 200,000 | 8 of 200,000 | this page's own count, after [Yoshinaka et al., 2012](https://orsj.org/wp-content/corsj/or57-11/or57_11_616.pdf) |
| Any tidy board | 8 | 10% | 18.1 | 26 | all | 72% | this page's own count, after [Yoshinaka et al., 2012](https://orsj.org/wp-content/corsj/or57-11/or57_11_616.pdf) |
| One walk, cut into lines | 8 | 13% | 19.1 | 34 | 29 of 200,000 | 171 of 200,000 | this page's own count, after [Zhu et al., 2026](https://arxiv.org/abs/2605.15458) |
| Dominoes, joined | 11.1 | 41% | 18.2 | 25 | all | 71% | this page's own count, after [gen.go, 2012](https://github.com/thomasahle/numberlink/blob/541c30cf23db90d6c1b874c8ab6d1b8d8054a401/gen.go) |

The demo takes the rules of the puzzle apart in an elephant's garden, and then sets ten ways to make a board side by side, on 5 by 5 with five lines.

<div class="demo" data-demo="thirsty-beds" data-step="9" data-steps="5-10" markdown>

[Interactive demo: Thirsty beds, steps 5 to 10](../../demos/thirsty-beds.html#step=9&steps=5-10)

</div>

- **One walk, cut into lines, is hardly better than any full board.** Its lines turn less often, but nearly every board has one that lies beside itself, and then a second solution isn't far (this page's own count, after [Zhu et al., 2026](https://arxiv.org/abs/2605.15458)). For training a model this needn't be a fault. The test there looks at ends, connection and full use, and not at one given answer ([Zhu et al., 2026, appendix](https://arxiv.org/abs/2605.15458)). The walk also leaves out most good puzzles. On 5 by 5 with five lines only 28 of 100 can come from it at all, because each line must begin beside the end of another (our count, [demo](../../demos/thirsty-beds.html)).
- **Dominoes that find no partner stay dominoes.** So 4 of 10 lines join two neighbours, and a player sees them at once. Ahle's newer program refuses such pairs ([gen.py](https://github.com/thomasahle/numberlink/blob/541c30cf23db90d6c1b874c8ab6d1b8d8054a401/gen/gen.py)), and Puzzle Madness throws the whole board away ([Puzzle Madness](https://puzzlemadness.co.uk/howwemakenumberlink/)). All lines have an even number of cells, too, but for one on an odd board, since dominoes are only put together ([demo](../../demos/thirsty-beds.html)).
- **Ends at random are rarely solvable, but fair.** Six pairs on random cells of 6 by 6 can be joined in 1 of about 560 tries. Of those that can, 17% have one solution, against 2.3% of all full boards with six lines. The reason is what is drawn. A puzzle with a thousand solutions is a thousand boards, but only one set of ends (this page's own count, after [Lelipaly, 2025](https://theses.liacs.nl/pdf/2025-2026-LelipalyJJoshua.pdf)).

### A test on two colours

A quick test can save the solver most of the work. Lelipaly tried two. Looking for marks that are walled in didn't pay. Comparing odd and even did: the shortest ways between the pairs, added up, must fit the number of cells. That rules out half of all tries, and it made the generator about twice as fast on small boards ([Lelipaly, 2025, sections 4.2 and 6.2](https://theses.liacs.nl/pdf/2025-2026-LelipalyJJoshua.pdf)).

The same idea carries further. Colour the cells like a chessboard. Every line changes colour with each step, a fact that [Adcock et al., 2014](https://arxiv.org/abs/1410.5845) use in their proof. So on a full board with an even number of cells, as many ends lie on black as on white. With six pairs on 6 by 6, the odd-and-even test lets 50% of the tries through, and the count of colours 27%. No solvable board failed it in our tries (this page's own count, after [Lelipaly, 2025](https://theses.liacs.nl/pdf/2025-2026-LelipalyJJoshua.pdf)).

## What makes it hard for people

**The one study.** Van Kreveld, Löffler and Mutser rebuilt Flow Free for the browser. 86 people solved levels in random order, after ten for practice, and rated each from 1 to 10. The authors compared the ratings of 40 levels with four numbers. A value of 1 would mean that both rise together exactly, 0 that they have nothing to do with each other:

| Number | Agreement with the rating | With the time taken | Weight in the formula | Source |
| --- | --- | --- | --- | --- |
| Cells of the board | 0.601 | 0.135 | +0.088 for each cell | [van Kreveld et al., 2015, figure 4 and section VI](https://ics-websites.science.uu.nl/docs/vakken/mscip/assignments/CIG2015-AutomatedPuzzleDifficultyEstimation.pdf) |
| Turns in the solution | 0.540 | 0.118 | +0.040 for each turn | [van Kreveld et al., 2015, figure 4 and section VI](https://ics-websites.science.uu.nl/docs/vakken/mscip/assignments/CIG2015-AutomatedPuzzleDifficultyEstimation.pdf) |
| Colours | 0.471 | 0.097 | −0.30 for each colour | [van Kreveld et al., 2015, figure 4 and section VI](https://ics-websites.science.uu.nl/docs/vakken/mscip/assignments/CIG2015-AutomatedPuzzleDifficultyEstimation.pdf) |
| Average distance of the ends | 0.446 | 0.094 | −0.40 for each cell of distance | [van Kreveld et al., 2015, figure 4 and section VI](https://ics-websites.science.uu.nl/docs/vakken/mscip/assignments/CIG2015-AutomatedPuzzleDifficultyEstimation.pdf) |

Look at the third row. Levels with more colours are rated harder, yet each colour takes 0.3 points off. Both can be true if larger boards have more colours: then the colours only stand for the size (this page's reading). The makers of the game say so, too. "Increasing the number of paths by itself actually tends to result in easier levels", they answered in 2016 to a player who asked for more than 16 ([Big Duck Games, 15 November 2016](https://bigduckgames.wordpress.com/2016/10/12/flow-free-hexes/#comment-2305)). The formula missed the ratings of levels that it hadn't seen by 0.41 points on average. The authors add a warning: the four numbers depend on each other, so the weights "do not have a clear meaning". The time that people took hardly followed any of the four. The authors put that down to players, some of whom are much faster than others ([van Kreveld et al., 2015](https://ics-websites.science.uu.nl/docs/vakken/mscip/assignments/CIG2015-AutomatedPuzzleDifficultyEstimation.pdf)). The printed formula has no constant, so nobody can work out a rating from it.

**A website that sorts by time.** Janko orders 590 Numberlinks by the time that they take on average, and lists them by size as well. The page doesn't say who was timed. We put the two lists together. The order by size and the order by time agree with 0.88, for the 587 puzzles whose size is given. But size isn't all. The 221 puzzles of 10 by 10 lie between place 4 and place 387 of the 590 (this page's own count, on the lists of [Janko](https://www.janko.at/Raetsel/Arukone/index.htm)). The site itself warns that its word for difficulty misleads a little, because large puzzles mostly take longer in any case ([Janko, on difficulty, in German](https://www.janko.at/Raetsel/index.htm)).

**What solvers say.** Mebane wrote a guide in 2010. It calls Numberlink "not the usual nikoli logic puzzle". Don't try to prove anything, it says. Use what you know about good puzzles, namely that every square is used and that there is one solution, and take "some leaps of faith". The hardest part is almost always the first line. The hardest puzzles to break into have no marks at the edge, and the crazy paths should be the last ones that you find ([Mebane, 2010](https://mellowmelon.wordpress.com/2010/07/24/numberlink-primer/)). On one tactic three voices agree that have nothing to do with each other: begin at the rim. Mebane says so, Mike Newman of Big Duck Games gives it as a tip ("start from the outside"), and the author of a solver built it in ([Mebane, 2010](https://mellowmelon.wordpress.com/2010/07/24/numberlink-primer/), [Flow Free FAQ, 2012](https://www.bigduckgames.com/blog/2012/7/13/flow-free-faq), [Zucker, 2016, comments](https://mzucker.github.io/2016/08/28/flow-solver.html)).

**What programmers say.** Puzzle Madness writes a solver for each kind of puzzle that goes about it as a person would. For this one the maker couldn't: "how does a human person solve a Numberlink puzzle? I'm not sure!" ([Puzzle Madness](https://puzzlemadness.co.uk/howwemakenumberlink/)). Tatham's note of 2020 describes the step that a person sees at a glance. A line round the left of a group of marks would cut two equal ends apart, so it must go round the right, whatever its exact way. Then the note asks how a computer could see that, and sketches an answer from topology. "But I don't know whether all of this actually works" ([path.c](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz)). So a program can count solutions here, but we found none that grades by steps of thought, as for [Sudoku](../../specific/puzzles/README.md#PUZZ-8) or [Slitherlink](../slitherlink/README.md#what-each-level-can-solve).

## What is known about Flow Free

| What | Who says it | Source |
| --- | --- | --- |
| Players must "cover the entire board" | The studio, on its page (Developer) | [Big Duck Games](https://www.bigduckgames.com/flowfree) |
| Many boards can only be joined by using all the space. On some, the dots can be joined and space is left. "Even on these boards there is always a solution that doesn't require 'doubling over' a path". The game allows doubling over | The studio, in answer to a player, August 2012 (Developer) | [comment](https://bigduckgames.wordpress.com/2012/07/28/whats-new-in-flow-free-v1-2/#comment-184) |
| "There is a solution to every puzzle" | Mike Newman, July 2012 (Developer) | [Flow Free FAQ](https://www.bigduckgames.com/blog/2012/7/13/flow-free-faq) |
| More lines by themselves tend to make a level easier | The studio, in answer to a player, November 2016 (Developer) | [comment](https://bigduckgames.wordpress.com/2016/10/12/flow-free-hexes/#comment-2305) |
| The puzzles of two sequels are "carefully crafted". Nothing on who or what crafts them | The studio, on its pages (Developer) | [Hexes](https://www.bigduckgames.com/hexes), [Warps](https://www.bigduckgames.com/warps) |
| 300 free levels in June 2012, "over 2,000" now. Packs from 5 by 5 to 14 by 14 by July 2012 | The studio (Developer) | [29 June 2012](https://bigduckgames.wordpress.com/2012/06/29/flow-free-the-1-game-on-ios-is-now-available-for-android/), [28 July 2012](https://bigduckgames.wordpress.com/2012/07/28/whats-new-in-flow-free-v1-2/#comment-184), [page of today](https://www.bigduckgames.com/flowfree) |
| The makers rate their levels by size alone | Van Kreveld and co-authors, 2015 (Analysis) | [van Kreveld et al., 2015](https://ics-websites.science.uu.nl/docs/vakken/mscip/assignments/CIG2015-AutomatedPuzzleDifficultyEstimation.pdf) |
| At least one level of 11 by 11 had several solutions. A player and the author of a solver each found others, with lines that lie beside themselves | Comments under a post of 2016 (Observed) | [Zucker, 2016, comments](https://mzucker.github.io/2016/08/28/flow-solver.html) |
| Every puzzle has an "elegant" solution without such lines, but players often finish with another | A reader, from experience (Observed) | [Zucker, 2016, comments](https://mzucker.github.io/2016/08/28/flow-solver.html) |

Put together: a level of Flow Free has a tidy solution, says the studio. Players found that it doesn't always have only one. So the promise is weaker than the custom among puzzle makers, by which a puzzle has one solution ([Janko](https://www.janko.at/Raetsel/Arukone/index.htm)). How the levels are made we found nowhere. We read the studio's pages, its blog from 2011 to 2017 and its answers to players below the posts. They say that new levels came, and not from where.

## Made by hand

Mebane's guide goes through four sample puzzles from Nikoli, each with its author's name ([Mebane, 2010](https://mellowmelon.wordpress.com/2010/07/24/numberlink-primer/)). It leaves the proof of the single solution to them: "Let the constructor (and, depending on your source, nikoli's editors) deal with those painstaking details". In the comments Mebane says how one might check a puzzle. For some there is a bit of logic, such as counting entrances and exits, but many need "plenty of trial and error". So people who make them by hand, too, find it hard to be sure of the one solution. Nikoli's page gives the rules and an example, and no word on how the puzzles are made ([Nikoli](https://www.nikoli.co.jp/en/puzzles/numberlink/)).

## What the sources don't say

We found no maker of Flow Free levels, person or program, that is named or described. We found no study that lets the same people solve puzzles from two generators, and none on the number of solutions and the fun. The study from Utrecht asked for ratings and doesn't print its levels' sizes in the paper. No generator that we read measures how hard its puzzles are for people. Puzzle Madness doesn't say how many boards it throws away. And our own counts say nothing about beauty: a tidy board with one solution can still be dull.

## Versions

| When | What | Source |
| --- | --- | --- |
| 1897 | Sam Loyd's "The Puzzled Neighbors", in a newspaper column. The rules don't ask for full use of the space | [Adcock et al., 2014](https://arxiv.org/abs/1410.5845) |
| 1931 or 1932 | Henry Dudeney prints one of 8 by 8 with five pairs in a book. The two sources give different years | [Adcock et al., 2014](https://arxiv.org/abs/1410.5845), [Janko](https://www.janko.at/Raetsel/Arukone/index.htm) |
| 1989 | "Numberlink 1", a book by Nikoli, as the paper from 2012 lists it | [Yoshinaka et al., 2012, reference 7](https://orsj.org/wp-content/corsj/or57-11/or57_11_616.pdf) |
| July 2005 | Tatham's generator, never made into a game. Notes on a solver follow in May 2020 | [path.c](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| June 2012 | Flow Free is out, and is the number one free game for the iPad in the United States | [Big Duck Games, 13 June 2012](https://bigduckgames.wordpress.com/2012/06/13/flow-free-1-on-ipad-13-2/) |
| December 2012 | Ahle's first generator, with dominoes. The second comes in November 2019 | [gen.go](https://github.com/thomasahle/numberlink/blob/541c30cf23db90d6c1b874c8ab6d1b8d8054a401/gen.go), [gen.py](https://github.com/thomasahle/numberlink/blob/541c30cf23db90d6c1b874c8ab6d1b8d8054a401/gen/gen.py) |
| 2014 | Proof that the full version is NP-complete: no known method solves all large boards quickly | [Adcock et al., 2014](https://arxiv.org/abs/1410.5845) |
| 2015 | Players rate levels of Flow Free in Utrecht | [van Kreveld et al., 2015](https://ics-websites.science.uu.nl/docs/vakken/mscip/assignments/CIG2015-AutomatedPuzzleDifficultyEstimation.pdf) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| When you add a rule that only seems to help the player, take it out again and count the solutions. If it carries the single solution, it has changed the puzzle | [`PUZZ-2`](../../specific/puzzles/README.md#PUZZ-2) in part, [`PUZZ-58`](../../specific/puzzles/README.md#PUZZ-58) | [Janko](https://www.janko.at/Raetsel/Arukone/index.htm), [van Kreveld et al., 2015](https://ics-websites.science.uu.nl/docs/vakken/mscip/assignments/CIG2015-AutomatedPuzzleDifficultyEstimation.pdf) |
| Ask what every puzzle with one solution must look like, and allow nothing else while you build. Then the solver has far less to throw away | [`PUZZ-59`](../../specific/puzzles/README.md#PUZZ-59) | [gen.py](https://github.com/thomasahle/numberlink/blob/541c30cf23db90d6c1b874c8ab6d1b8d8054a401/gen/gen.py), [Mebane, 2010](https://mellowmelon.wordpress.com/2010/07/24/numberlink-primer/) |
| Say what you promise. That a tidy solution always exists is a fair promise, but it doesn't mean that there is only one solution | [`PUZZ-50`](../../specific/puzzles/README.md#PUZZ-50) | [Big Duck Games, 2012](https://bigduckgames.wordpress.com/2012/07/28/whats-new-in-flow-free-v1-2/#comment-184), [Puzzle Baron](https://numberlinks.puzzlebaron.com/) |
| Before you call a solver, look for a count that every solvable board must meet. Two colours on a chessboard are often enough to find one | [`CONS-19`](../../general/constraint-solving.md#CONS-19), [`TAX-29`](../../general/taxonomy.md#TAX-29) | [Lelipaly, 2025](https://theses.liacs.nl/pdf/2025-2026-LelipalyJJoshua.pdf) |
| A solution to begin with isn't a puzzle yet. Compare the way you fill the board with an even draw from all boards of a small size | [`PUZZ-1`](../../specific/puzzles/README.md#PUZZ-1), [`SBS-35`](../../general/search-based.md#SBS-35) | [Zhu et al., 2026](https://arxiv.org/abs/2605.15458), [Yoshinaka et al., 2012](https://orsj.org/wp-content/corsj/or57-11/or57_11_616.pdf) |
| If players can't say how they solve it, don't sell a grade by reasoning. Ask players, and start with the size | [`PUZZ-12`](../../specific/puzzles/README.md#PUZZ-12), [`PUZZ-9`](../../specific/puzzles/README.md#PUZZ-9) | [van Kreveld et al., 2015](https://ics-websites.science.uu.nl/docs/vakken/mscip/assignments/CIG2015-AutomatedPuzzleDifficultyEstimation.pdf), [Puzzle Madness](https://puzzlemadness.co.uk/howwemakenumberlink/) |
| Don't read a weight in a formula as a cause. More colours went with harder levels and still made a level easier at the same size | [`PUZZ-12`](../../specific/puzzles/README.md#PUZZ-12) | [van Kreveld et al., 2015](https://ics-websites.science.uu.nl/docs/vakken/mscip/assignments/CIG2015-AutomatedPuzzleDifficultyEstimation.pdf) |

## How our counts were made

- **Complete counts.** The first program goes through a board cell by cell, lists every way to fill it with lines of two or more cells, and sorts the boards by their pairs of ends. The number of boards agrees with a second count that only adds up and lists nothing. For each tidy board a search looks for a second solution in which cells may stay empty. A second program, written apart in another language, works on any net of points and lists all sets of lines. It gives the same numbers for 3 by 3 and 4 by 4, for each number of lines. A third repeats three numbers of [Yoshinaka et al., 2012](https://orsj.org/wp-content/corsj/or57-11/or57_11_616.pdf) exactly: 557,907 good puzzles on a block of 3 by 3 by 2 cells, 304 with three pairs on 6 by 6, and 784,030,205 on 5 by 6. A fourth, written for a last check, gives the same number of boards and puzzles for 4 by 4 and 4 by 5, and the same shares for 5 by 5 with five, eight and nine lines.
- **Janko's lists.** The page prints the numbers of its puzzles twice, once by size and once by time. We ranked both and compared the ranks. For 37 puzzles the site gives only a rounded number of cells, and we took that ([Janko](https://www.janko.at/Raetsel/Arukone/index.htm)).
- **Draws from all boards.** The program first works out in how many ways each half-filled board can be finished, and then draws with these numbers, so every board with the given number of lines is equally likely. For tidy boards it draws in the same way from those without a small U, and throws away those in which a line comes back to itself on a longer way ([Yoshinaka et al., 2012](https://orsj.org/wp-content/corsj/or57-11/or57_11_616.pdf)). At 5 by 5 the shares agree with the complete count. At 6 by 6 the fourth program drew boards in its own way and found 2.3% of 4,000 full boards and 91% of 1,500 tidy ones. There were 40,000 boards for each size, 200,000 for any full board of 8 by 8, 20,000 for the tidy ones of 8 by 8, and 10,000 for each other number of lines at 7 by 7.
- **The other ways.** We wrote them from the descriptions, with random numbers of our own, and took nothing over. The number of pieces for the walk isn't given in [Zhu et al., 2026](https://arxiv.org/abs/2605.15458). We used as many as rows, and drew the cuts so that every division into parts of two cells or more is equally likely. Dominoes follow the comment at the top of [gen.go](https://github.com/thomasahle/numberlink/blob/541c30cf23db90d6c1b874c8ab6d1b8d8054a401/gen.go). A second program for both, with a judge that draws one line after the other, gives the same shares at 5 by 5, within the play of chance. We didn't rebuild Puzzle Madness's recipe for a table, because the text leaves several choices open, nor Tatham's and Ahle's second one.
- **Limits.** We counted solutions, not fun. As many lines as rows is our choice. Flow Free has "anywhere from 5 to 16 colors" on 5 by 5 to 14 by 14 ([Zucker, 2016](https://mzucker.github.io/2016/08/28/flow-solver.html)). Our tables end at 8 by 8.

## Open-source implementations

- `6` [Numberlink](https://github.com/thomasahle/numberlink/blob/541c30cf23db90d6c1b874c8ab6d1b8d8054a401/README.md) (Go and Python, Affero GPL 3): both generators of Ahle, and a solver for tidy boards of 40 by 40. It can't check whether a solution is the only one.
- `5` [Flow Free solver](https://mzucker.github.io/2016/08/28/flow-solver.html) (Matt Zucker, 2016; Developer): how to cut a search short: dead ends, cut-off colours, narrow places. The post tells the whole way, with a table of what each version needed.

## Tutorials and further reading

- `4` [Puzzle Complexity](https://webspace.science.uu.nl/~loffl001/puzzles/html/puzzlecomplexity.html) (Maarten Löffler, Utrecht; Analysis): the study from Utrecht in short, for readers without time for the paper.

Other pages cover the neighbours: [Slitherlink](../slitherlink/README.md), where one closed loop needs clues, [nonograms](../nonograms/README.md), where a picture decides, [Linjat](../linjat/README.md), where straight lines grow from numbers, and [Simon Tatham's collection](../simon-tathams-puzzles/README.md), which has no Numberlink among its finished games.
