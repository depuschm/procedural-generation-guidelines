# Nonograms: a picture, its numbers, and no second picture

A nonogram is a logic puzzle whose solution is a picture in black and white. The player gets an empty grid with numbers beside each row and above each column. They give the lengths of the black runs in that line, in order, and say nothing about the gaps between them. Other names are Picross, griddlers, hanjie and paint by numbers ([Wolter, survey](https://webpbn.com/survey/)). Non Ishida published three such puzzles in Japan in 1988, and Tetsuya Nishio had the same idea at about the same time ([Dalgety, history](https://www.puzzlemuseum.com/griddler/gridhist.htm)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

For a generator this looks easy. Every picture has its numbers, and a program counts them at once. The trouble starts on the way back, because several pictures can share the same numbers. So a program has to answer three questions. Is there only one solution? Does it look like something? Is it as hard as it should be? Seven things make the answers worth a page:

- **One solution is common in small random pictures and rare in large ones.** Of all pictures of 5 by 5 cells, 75% have numbers that fit no other picture ([Henstra, 2011](https://liacs.leidenuniv.nl/assets/Masterscripties/2011-04SjoerdHenstra.pdf)). Of 5,000 random pictures of 30 by 30, it was 2.5% ([Wolter, survey](https://webpbn.com/survey/)).
- **The share of black cells decides.** In our count of random pictures of 20 by 20, 15% have one solution if half of the cells are black, and 67% if 60% are. At 40% there is almost none ([below](#black-cells-help); this page's own count, after [Foote and Krizanc, 2025](https://arxiv.org/abs/2507.07283)).
- **So does order.** Simon Tatham's generator smooths its random numbers once before it makes them black or white. At 30 by 30 one try in nine then gives a puzzle. Without the smoothing we got none in 20,000 tries ([below](#order-helps-too); this page's own count, after [pattern.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz)).
- **The next good picture is near.** No picture of 5 by 5 is more than three cells away from one with a single solution. Our photos of 30 by 30 needed 4 or 5 changed cells of 900, on average ([below](#how-far-is-the-next-puzzle); this page's own count, after [Batenburg et al., 2009](https://liacs.leidenuniv.nl/~kosterswa/constru.pdf)).
- **"One solution" and "solvable" are two promises.** At 5 by 5 they differ by 333,064 pictures, and two makers draw the line in two places ([below](#what-one-line-at-a-time-cant-see); [Riley, July 2025](https://weekly.pixelogic.app/p/pixelogic-weekly-14)).
- **No number for the difficulty has been shown to match people.** The one study with players that we found compared three such numbers with the opinions of 67 students, and found no link ([below](#how-hard-is-it); [He et al., 2026](https://arxiv.org/abs/2608.23300)).
- **The makers of the best-known series draw by hand.** A tool shows them where a picture fails, and the last word is a person's ([below](#drawn-or-generated); [Famitsu, 2025, in Japanese](https://www.famitsu.com/article/202511/58391)).

**Terms.** A *line* is a row or a column. The numbers beside it are its *clues*. A puzzle is solvable *by lines* if it is enough to look at one line at a time, again and again. A *sweep* is one look at all rows or at all columns. A cell is *open* if line logic can't decide it. The *share of black* is the part of the cells that are black.

**A note on evidence.** The recipes are told by the people who wrote them, in papers, in a thesis and in public source code. What the makers of commercial games say comes from interviews and blog posts. Counts marked as this page's *own* are explained [at the end](#how-our-counts-were-made). No puzzle and no picture from any of these games is shown here.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | The puzzle: Non Ishida, 1988, and on their own Tetsuya Nishio. The generators here: Pattern in Simon Tatham's Portable Puzzle Collection, the programs of a group in Leiden and Antwerp (Joost Batenburg, Sjoerd Henstra, Walter Kosters and Willem Jan Palenstijn, 2008 to 2015), and one from Paris (Milo Roucairol and Tristan Cazenave, 2024) (Developer) | [Dalgety, history](https://www.puzzlemuseum.com/griddler/gridhist.htm), [Pattern, manual](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/pattern.html), [Batenburg et al., 2009](https://liacs.leidenuniv.nl/~kosterswa/constru.pdf), [Roucairol and Cazenave](https://www.lamsade.dauphine.fr/~cazenave/papers/Nonogram2024.pdf) |
| Generates | A picture whose numbers have one solution ([puzzles](../../specific/puzzles/README.md); game scenarios in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers)) | [Batenburg and Kosters, 2012](https://liacs.leidenuniv.nl/~kosterswa/nvti2012.pdf) |
| When | Tatham: when the player starts a game. Leiden: after somebody uploads a picture. Commercial series: before release, by people (Developer) | [Pattern, manual](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/pattern.html), [Leiden, web page](https://liacs.leidenuniv.nl/~kosterswa/nono/sjoerd/indexeng.html), [Famitsu, 2025](https://www.famitsu.com/article/202511/58391) |
| Seed | Tatham: yes, as in the whole collection. Leiden: an option, otherwise the clock (Developer) | [pattern.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz), [Henstra, 2011, section 3.6](https://liacs.leidenuniv.nl/assets/Masterscripties/2011-04SjoerdHenstra.pdf) |
| Approach | Tatham: generate and test. Leiden: repair until the test is passed. Paris: a search that raises a score ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes)) (Developer) | [pattern.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz), [Batenburg et al., 2009](https://liacs.leidenuniv.nl/~kosterswa/constru.pdf), [Roucairol and Cazenave](https://www.lamsade.dauphine.fr/~cazenave/papers/Nonogram2024.pdf) |

## Adopted references

- `7` [Constructing Simple Nonograms of Varying Difficulty](https://liacs.leidenuniv.nl/~kosterswa/constru.pdf) (K. Joost Batenburg, Sjoerd Henstra, Walter A. Kosters and Willem Jan Palenstijn, 2009, authors' copy; Developer): the recipe from a photo to several puzzles, a measure of difficulty, and how large it can get. **Start here.**
- `7` [From Image to Nonogram: Construction, Quality and Switching Graphs](https://liacs.leidenuniv.nl/assets/Masterscripties/2011-04SjoerdHenstra.pdf) (Sjoerd Henstra, master's thesis, Leiden, 2011; Developer): the same recipe with all options and their defaults, results on one photo, and a complete count of small puzzles with several solutions.
- `7` [Survey of Paint-by-Number Puzzle Solvers](https://webpbn.com/survey/) (Jan Wolter, webpbn.com, tests of 2009 and later; Developer of a solver, Analysis): solvers compared on 2,491 drawn and 5,000 random puzzles, and why checking a puzzle is harder than solving it.
- `7` [Simon Tatham's Portable Puzzle Collection, source archive](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) (file `pattern.c`, version 20261129, MIT licence; Developer): a complete generator without pictures, with comments on its limits, and a second program for drawn pictures.
- `6` [Nonograms](https://liacs.leidenuniv.nl/~kosterswa/nvti2012.pdf) (K. Joost Batenburg and Walter A. Kosters, 2012, authors' copy; Developer): an overview with random pictures at each share of black, solved by three solvers of rising strength.
- `6` [Evaluating SAT Solver Metrics as Predictors of Human-Perceived Nonogram Difficulty](https://arxiv.org/abs/2608.23300) (Changdao He, Yibing Ju, Jonathan Calver and Alice Gao, preprint, August 2026; Analysis): 67 people, six generated puzzles, and no link between a solver's effort and what they found hard.
- `6` [Nonogram: Complexity of Inference and Phase Transition Behavior](https://arxiv.org/abs/2507.07283) (Aaron Foote and Danny Krizanc, 2025; Analysis): how suddenly random pictures become solvable when more cells are black.
- `6` [Interview with Makoto Nakayama and Norichika Meguro of Jupiter](https://www.famitsu.com/article/202511/58391) (Famitsu, November 2025, in Japanese; Developer): how the makers of Picross draw their puzzles, and what their tool does.
- `5` [Generating Difficult and Fun Nonograms](https://www.lamsade.dauphine.fr/~cazenave/papers/Nonogram2024.pdf) (Milo Roucairol and Tristan Cazenave, 2024, author's copy; Developer): search instead of repair, with scores for difficulty and fun that no player has tested.
- `5` [Analysis of nonsimple Nonograms](https://theses.liacs.nl/pdf/2019-2020-BorsPP.pdf) (Philippe Bors, bachelor's thesis, Leiden, 2020; Analysis): every puzzle up to 5 by 6 by its difficulty, also those that lines alone can't solve.

## How it works: from a photo to a puzzle

This is the recipe from Leiden, after the paper of 2009 and the thesis of 2011. Both give the same loop. The thesis adds the options.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Make the photo small and grey.** In the thesis a portrait of 55 by 70 pixels becomes a grid of 20 by 25 | Averaging | Developer | [Henstra, 2011, section 3.7](https://liacs.leidenuniv.nl/assets/Masterscripties/2011-04SjoerdHenstra.pdf) |
| 2 | **Make it black and white.** Start with a low limit and raise it until a chosen share of the cells is darker. The paper aims at 35%, the web page advises 30 to 40% | A threshold | Developer | [Batenburg et al., 2009, section 5](https://liacs.leidenuniv.nl/~kosterswa/constru.pdf), [Leiden, web page](https://liacs.leidenuniv.nl/~kosterswa/nono/sjoerd/indexeng.html) |
| 3 | **Change the style, if wanted.** Keep only the outlines, lay a chequered pattern over the black areas, or keep a random part of them | Filters | Developer | [Henstra, 2011, section 3.6](https://liacs.leidenuniv.nl/assets/Masterscripties/2011-04SjoerdHenstra.pdf) |
| 4 | **Put one black cell into each empty row and column**, as an option. Otherwise such a line stays empty for good, because the loop touches only open cells | A small seed for later steps | Developer | [Henstra, 2011, section 3.5](https://liacs.leidenuniv.nl/assets/Masterscripties/2011-04SjoerdHenstra.pdf) |
| 5 | **Solve it by lines.** Sweep over all rows, then all columns, until nothing new comes out. What is left are the open cells | [A solver as a test](../../specific/puzzles/README.md#PUZZ-1) | Developer | [Batenburg et al., 2009, sections 2 and 5](https://liacs.leidenuniv.nl/~kosterswa/constru.pdf) |
| 6 | **Try each open white cell in black.** Solve again each time. The score is 8 times the number of cells that stay open, plus the grey value of the cell in the photo. A third part counts how often the cell was black in earlier puzzles. The cell with the lowest score turns black. Back to step 5 | [Repair where the solver is stuck](../../general/machine-learning.md#ML-5) | Developer | [Batenburg et al., 2009, figure 8](https://liacs.leidenuniv.nl/~kosterswa/constru.pdf) |
| 7 | **Stop when no cell is open.** The loop must end, because every round adds a black cell, and an all-black picture has one solution | An end that is certain | Developer | [Batenburg et al., 2009, section 5](https://liacs.leidenuniv.nl/~kosterswa/constru.pdf) |
| 8 | **Count the sweeps.** Their number is the difficulty | [A solver's effort as a grade](../../specific/puzzles/README.md#PUZZ-8) | Developer | [Batenburg et al., 2009, figure 2](https://liacs.leidenuniv.nl/~kosterswa/constru.pdf) |
| 9 | **Go on blackening**, 60 cells more in the paper, and keep every picture on the way that still passes. Most of them are easier | Variants from one start | Developer | [Batenburg et al., 2009, figure 9](https://liacs.leidenuniv.nl/~kosterswa/constru.pdf) |
| 10 | **Begin again with a penalty** for cells that were black before. So one photo gives several puzzles | [Distance to earlier results](../../general/randomness.md#SEED-55) | Developer | [Batenburg et al., 2009, section 5](https://liacs.leidenuniv.nl/~kosterswa/constru.pdf) |

The grey is what gives room. A cell in a middle grey can be black or white, and nobody will miss it. Only black cells are added, never taken away, so every repair makes the picture a little darker. The authors warn that if the program looks only at the photo and not at the open cells, the result "will usually be quite dark" ([Batenburg et al., 2009](https://liacs.leidenuniv.nl/~kosterswa/constru.pdf)). The thesis says plainly that not every photo works: "Not all images can be turned into uniquely solvable Nonograms that are recognizable as being based on the images used" ([Henstra, 2011, chapter 5](https://liacs.leidenuniv.nl/assets/Masterscripties/2011-04SjoerdHenstra.pdf)). And later puzzles from the same photo look less like it, because the penalty of step 10 pushes them away ([Henstra, 2011, section 3.7](https://liacs.leidenuniv.nl/assets/Masterscripties/2011-04SjoerdHenstra.pdf)).

## The other way: no picture at all

Pattern, in Simon Tatham's collection, makes a new puzzle whenever somebody starts a game, at 10 by 10 up to 30 by 30 in its menu. It has no picture to protect, so it can throw things away:

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Give each square a random number** between 0 and 1 | [White noise](../../general/noise.md) | Developer | [pattern.c, 2026, `generate`](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| 2 | **Replace each number by the average** of the square and its neighbours, once. The comment says why: a random "splattering" should get "_some_ reasonably thick areas of white and black" | [A cellular automaton](../../general/cellular-automata.md) of one step | Developer | [pattern.c, 2026, `generate`](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| 3 | **Make the higher half black.** If the number of squares is odd, chance decides about the one in the middle | A threshold by rank | Developer | [pattern.c, 2026, `generate`](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| 4 | **Throw it away if a whole row or column has one colour**, because the game would be "a bit too easy" | [A limit on what is given away](../../specific/puzzles/README.md#PUZZ-40) | Developer | [pattern.c, 2026, `generate_soluble`](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| 5 | **Solve it by lines**, first where most squares have changed. If a square stays open, go back to step 1 | [Generate and test](../../specific/puzzles/README.md#PUZZ-4) | Developer | [pattern.c, 2026, `solve_puzzle`](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| 6 | **Count the runs.** The numbers are the puzzle | Clues from the answer | Developer | [pattern.c, 2026, `new_game_desc`](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |

Tatham's documentation explains why this puzzle can't be made like a Sudoku, by taking clues away: "clues can never be left out, so the only way to affect the set of clues is by altering the solution" ([Tatham, Puzzle generation](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/devel/writing.html#writing-generation)). His comment calls the method "brute-force". It "isn't too onerous on a modern PC provided you keep grid size below around 30", and he asks for better algorithms ([pattern.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz)).

The same file holds a second program, `patternpicture`. It takes a drawn picture. If the numbers have more than one solution, or if lines aren't enough, it leaves some squares filled in from the start. Tatham calls these "inelegant" and uses them as a pointer: they show "which parts of the image are giving rise to ambiguities", and the artist changes the picture there and tries again ([pattern.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz)).

So there are four answers to a picture that fails:

| Answer | Who does it | What it costs | Source |
| --- | --- | --- | --- |
| Throw it away and draw another | Pattern | Time, more and more with the size. Nobody can choose the picture | [pattern.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| Change a few cells | The Leiden programs by themselves. Jupiter's artists by hand | A little of the likeness | [Batenburg et al., 2009](https://liacs.leidenuniv.nl/~kosterswa/constru.pdf), [Famitsu, 2025](https://www.famitsu.com/article/202511/58391) |
| Give some cells away | `patternpicture`, as a hint for the artist | The puzzle looks unfinished | [pattern.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| Turn whole rectangles over and keep what scores better | The Paris program, up to 60 seconds for one puzzle | The picture, unless its cells are locked | [Roucairol and Cazenave, sections 3 and 4](https://www.lamsade.dauphine.fr/~cazenave/papers/Nonogram2024.pdf) |

## How rare is one solution?

Small sizes have been counted completely, several times and by different people:

| Size | Pictures | With one solution | Solvable by lines | Source |
| --- | --- | --- | --- | --- |
| 2 by 2 | 16 | 14 (87.5%) | 14 | [OEIS A242876](https://oeis.org/A242876), [A391619](https://oeis.org/A391619) |
| 3 by 3 | 512 | 384 (75.0%) | 384 | [OEIS A242876](https://oeis.org/A242876), [Bors, 2020](https://theses.liacs.nl/pdf/2019-2020-BorsPP.pdf) |
| 4 by 4 | 65,536 | 52,362 (79.9%) | 51,234 (78.2%) | [Henstra, 2011](https://liacs.leidenuniv.nl/assets/Masterscripties/2011-04SjoerdHenstra.pdf), [Bors, 2020](https://theses.liacs.nl/pdf/2019-2020-BorsPP.pdf) |
| 5 by 5 | 33,554,432 | 25,309,575 (75.4%) | 24,976,511 (74.4%) | [Henstra, 2011](https://liacs.leidenuniv.nl/assets/Masterscripties/2011-04SjoerdHenstra.pdf), [Bors, 2020](https://theses.liacs.nl/pdf/2019-2020-BorsPP.pdf), [Riley, July 2025](https://weekly.pixelogic.app/p/pixelogic-weekly-14) |
| 6 by 6 | 68,719,476,736 | 49,745,060,669 (72.4%) | 48,625,108,931 (70.8%) | [OEIS A242876](https://oeis.org/A242876), [A391619](https://oeis.org/A391619) |

The last row has a history. A paper of 2012 from Leiden gave 49,745,060,370 for 6 by 6. The number in the encyclopedia of integer sequences was corrected in June 2025, and is 299 larger ([OEIS A242876](https://oeis.org/A242876)). Two theses from Leiden had stopped short of the whole: one took a sample of 1% ([Bors, 2020](https://theses.liacs.nl/pdf/2019-2020-BorsPP.pdf)), the other looked at 30 billion pictures and began with the emptiest ([Wensveen, 2022](https://theses.liacs.nl/pdf/2021-2022-WensveenR.pdf)). So we counted all 68.7 billion pictures again, twice, with two programs that work in different ways. Both give the corrected number, to the last digit. The first also gives the number for lines ([A391619](https://oeis.org/A391619)).

The table looks harmless: three of four pictures are fine. But the share falls with the size. Jan Wolter, who runs a website where people post puzzles, compared 5,000 random pictures of 30 by 30, half black, with 2,491 puzzles that people had posted by October 2009:

| | Random, 30 by 30 | Drawn by people | Our random ones | Source |
| --- | --- | --- | --- | --- |
| Several solutions | 97.5% | 2.6% | 97.7% | [Wolter, survey, section 4](https://webpbn.com/survey/); last column: this page's own count |
| One solution, but not by lines | 2.1% | 15.6% | 1.97% | [Wolter, survey, section 4](https://webpbn.com/survey/); last column: this page's own count |
| One solution, by lines | 0.4% | 81.8% | 0.35% | [Wolter, survey, section 4](https://webpbn.com/survey/); last column: this page's own count |

Our column has 100,000 pictures and gives the same result. In 0.12% of them our program gave up before it knew the answer; they stand under "several". The drawn puzzles aren't a sample of what people draw. The site's program checks each one and "discourages users from posting puzzles that it cannot solve" ([Wolter, survey, section 3](https://webpbn.com/survey/)). What Wolter's table compares is chance with a drawing that somebody has corrected.

### Black cells help

Wolter's random pictures are half black. That choice matters more than the size. Our own count, with 4,000 random pictures for each field:

| Share of black | 10 by 10 | 20 by 20 | 30 by 30 | Source |
| --- | --- | --- | --- | --- |
| 30% | 2.2% (1.0%) | 0 | 0 | this page's own count, after [Batenburg and Kosters, 2012](https://liacs.leidenuniv.nl/~kosterswa/nvti2012.pdf) |
| 40% | 16% (12%) | 0.1% (0) | 0 | this page's own count, after [Batenburg and Kosters, 2012](https://liacs.leidenuniv.nl/~kosterswa/nvti2012.pdf) |
| 50% | 54% (51%) | 15% (9%) | 2.1% (0.2%) | this page's own count, after [Batenburg and Kosters, 2012](https://liacs.leidenuniv.nl/~kosterswa/nvti2012.pdf) |
| 60% | 84% (84%) | 67% (66%) | 48% (47%) | this page's own count, after [Batenburg and Kosters, 2012](https://liacs.leidenuniv.nl/~kosterswa/nvti2012.pdf) |
| 70% | 97% (97%) | 94% (94%) | 91% (91%) | this page's own count, after [Batenburg and Kosters, 2012](https://liacs.leidenuniv.nl/~kosterswa/nvti2012.pdf) |

The first number is the share with one solution. The one in brackets is the share that lines can solve. A 0 means none of the 4,000. The reason is simple. Long runs have little room to move. A clue of 7 in a row of 10 fixes four cells at once, a clue of 1 fixes none.

Foote and Krizanc looked at a neighbouring question: which part of the black cells can be deduced at all, by any logic? They tried sizes from 15 to 25 and see a threshold between 39% and 42% black. Below it almost nothing can be deduced, above it almost everything, and the jump is sharper for larger sizes ([Foote and Krizanc, 2025](https://arxiv.org/abs/2507.07283)). Any logic is more than one line at a time, and the difference is large. We looked at 100 random pictures of 20 by 20 with 45% black. Logic could settle 81% of their cells, and line logic found 20%. With 50% black it was 96% and 66% (this page's own count, after [Foote and Krizanc, 2025](https://arxiv.org/abs/2507.07283)). So there is a band just below half black where logic can go far and a solver that sees one line at a time gives up early.

The makers of Picross know the lower end from practice. Their game with Hello Kitty looked like one for small children, and fans called it hardcore. Hello Kitty has few lines, Meguro explains, so there are few black cells on a white canvas, and that makes it fiendishly hard. When they tried to make it easier, the licence holder said that it no longer looked like Hello Kitty ([Famitsu, 2025, in Japanese](https://www.famitsu.com/article/202511/58391)).

We could check this on drawings that nobody made for a puzzle. GNU Unifont, a free font, has about 1,700 little pictures of animals, faces, tools and signs in a grid of 16 by 16. We cut off the empty margins and took the 1,506 that are at least 8 by 8. Of these, 41% have numbers that fit no other picture, and 35% can be solved by lines. The share of black decides here, too:

| Share of black | Little pictures | One solution | By lines | Source |
| --- | --- | --- | --- | --- |
| Under 30% | 357 | 5% | 4% | this page's own count, on [GNU Unifont 15.1.01](https://ftp.gnu.org/gnu/unifont/unifont-15.1.01/) |
| 30 to 40% | 485 | 25% | 17% | this page's own count, on [GNU Unifont 15.1.01](https://ftp.gnu.org/gnu/unifont/unifont-15.1.01/) |
| 40 to 50% | 337 | 63% | 53% | this page's own count, on [GNU Unifont 15.1.01](https://ftp.gnu.org/gnu/unifont/unifont-15.1.01/) |
| 50 to 60% | 201 | 77% | 70% | this page's own count, on [GNU Unifont 15.1.01](https://ftp.gnu.org/gnu/unifont/unifont-15.1.01/) |
| 60% and more | 126 | 93% | 90% | this page's own count, on [GNU Unifont 15.1.01](https://ftp.gnu.org/gnu/unifont/unifont-15.1.01/) |

### Order helps, too

A drawing isn't noise. Its black cells hang together, and so the runs are longer. If we shuffle the cells of the same 1,506 pictures, only 21% keep a single solution (this page's own count, on [GNU Unifont 15.1.01](https://ftp.gnu.org/gnu/unifont/unifont-15.1.01/)). Tatham's averaging does the opposite. It turns noise into blots. His comment speaks only of the look, but without this step the generator would stand still at the sizes in its menu. Every picture here is exactly half black, and the numbers are the share of tries that pass both of Tatham's tests:

| Size | Pure noise | Averaged once, as in Pattern | Averaged twice | Source |
| --- | --- | --- | --- | --- |
| 10 by 10 | 51% | 47% | 30% | this page's own count, after [pattern.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| 15 by 15 | 25% | 55% | 49% | this page's own count, after [pattern.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| 20 by 20 | 6.9% | 43% | 58% | this page's own count, after [pattern.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| 25 by 25 | 0.5% | 26% | 54% | this page's own count, after [pattern.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| 30 by 30 | none of 20,000 | 11% | 44% | this page's own count, after [pattern.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| 40 by 40 | none of 5,000 | 0.4% | not tried | this page's own count, after [pattern.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |

Averaging twice would keep the generator fast for longer. Its price is seen in the small grids. The blots grow so large that whole lines have one colour, and the test for "a bit too easy" throws them out: 68% of the grids of 10 by 10. The puzzles also get easier, with 15 sweeps instead of 26 at 30 by 30 (this page's own count, after [pattern.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz)).

## How far is the next puzzle?

A picture that fails can be repaired. By how much must it change? For 5 by 5 we worked it out for all 33.5 million pictures:

| Cells to change until there is one solution | Any change | Only white to black, as in Leiden | Only black to white | Source |
| --- | --- | --- | --- | --- |
| 0 | 25,309,575 | 25,309,575 | 25,309,575 | this page's own count, after [Henstra, 2011](https://liacs.leidenuniv.nl/assets/Masterscripties/2011-04SjoerdHenstra.pdf) |
| 1 | 7,997,900 | 7,965,929 | 6,809,320 | this page's own count, after [Batenburg et al., 2009](https://liacs.leidenuniv.nl/~kosterswa/constru.pdf) |
| 2 | 246,537 | 277,890 | 1,262,462 | this page's own count, after [Batenburg et al., 2009](https://liacs.leidenuniv.nl/~kosterswa/constru.pdf) |
| 3 | 420 | 1,038 | 162,994 | this page's own count, after [Batenburg et al., 2009](https://liacs.leidenuniv.nl/~kosterswa/constru.pdf) |
| 4 to 6 | none | none | 10,081 | this page's own count, after [Batenburg et al., 2009](https://liacs.leidenuniv.nl/~kosterswa/constru.pdf) |

Of the 8.2 million pictures that fail, 97% are one cell away from success. The decision in Leiden to add black cells and never take one away costs almost nothing. The opposite rule would cost a lot.

Bigger pictures need more, but not many. We ran the recipe on 200 crops of five free photographs, with 35% black at the start:

| Size | Solvable by lines at once | Cells changed in the others, on average (half of them need at most) | Sweeps of the result | Source |
| --- | --- | --- | --- | --- |
| 15 by 15 | 53% | 1.8 (1) | 9 | this page's own model, after [Batenburg et al., 2009](https://liacs.leidenuniv.nl/~kosterswa/constru.pdf), photos from [scikit-image](https://scikit-image.org/docs/stable/api/skimage.data.html) |
| 20 by 20 | 47% | 2.8 (2) | 11 | this page's own model, after [Batenburg et al., 2009](https://liacs.leidenuniv.nl/~kosterswa/constru.pdf), photos from [scikit-image](https://scikit-image.org/docs/stable/api/skimage.data.html) |
| 30 by 30 | 31% | 4.5 (3) | 17 | this page's own model, after [Batenburg et al., 2009](https://liacs.leidenuniv.nl/~kosterswa/constru.pdf), photos from [scikit-image](https://scikit-image.org/docs/stable/api/skimage.data.html) |
| 40 by 40 | 18% | 9.3 (3) | 23 | this page's own model, after [Batenburg et al., 2009](https://liacs.leidenuniv.nl/~kosterswa/constru.pdf), photos from [scikit-image](https://scikit-image.org/docs/stable/api/skimage.data.html) |

"Simple thresholding of greylevel images usually does not yield puzzles that can be solved by hand", wrote Batenburg and Kosters ([2008](https://liacs.leidenuniv.nl/~kosterswa/bnaic08JoostWalter.pdf)). With these photos that is true from about 20 by 20 on. Three things came out besides:

- **Raising the limit further is the worse repair.** The web page offers it as the quick way. For 83% of our photos of 30 by 30 that fail, another limit gives a puzzle. But it changes 66 cells on average, not 4 or 5 ([Leiden, web page](https://liacs.leidenuniv.nl/~kosterswa/nono/sjoerd/indexeng.html); this page's own model).
- **Taking black cells away as well saves few cells, but much of the look.** With both directions allowed it was 4.1 cells instead of 4.5. But we also measured how far the grey of each changed cell is from the limit. On the crops of 15 by 15 this price falls from 25 to 13 grey steps, and to 9 if every cell in a row or column that is stuck may change, settled ones too (this page's own model, after [Batenburg et al., 2009](https://liacs.leidenuniv.nl/~kosterswa/constru.pdf)).
- **Thin drawings are harder to repair than photos.** For the 978 little pictures of Unifont that lines can't solve, a complete search finds one or two cells that do the job in 39% of the cases. For the others the best that we found was between 3 and 25 cells. They have few black cells and no grey ([GNU Unifont 15.1.01](https://ftp.gnu.org/gnu/unifont/unifont-15.1.01/); this page's own count).

The demo does it with a quilt. It tries each single change, runs the loop from Leiden beside your own repair, and compares ten ways. On its pictures the loop needs hardly more patches than the best possible repair, but pays more than three times the lowest price.

<div class="demo" data-demo="a-quilt-with-only-one-answer" data-step="7" data-steps="6-10" markdown>

[Interactive demo: A quilt with only one answer, steps 6 to 10](../../demos/a-quilt-with-only-one-answer.html#step=7&steps=6-10)

</div>

## What one line at a time can't see

Tatham's solver and the first one from Leiden look at one line at a time. So they refuse some pictures that have only one solution. Tatham shows one of 4 by 4 in a comment. Bella Image had found it in the middle of the 1990s. To solve it, you suppose that one corner is white and follow what this means for two rows, until they contradict each other ([pattern.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz)).

The first steps of the same demo show both cases side by side: two quilts on which every line is stuck, one with a single answer and one with two.

<div class="demo" data-demo="a-quilt-with-only-one-answer" data-step="5" data-steps="1-5" markdown>

[Interactive demo: A quilt with only one answer, steps 1 to 5](../../demos/a-quilt-with-only-one-answer.html#step=5&steps=1-5)

</div>

How many such puzzles are there? None up to 3 by 3, 1.3% of those with one solution at 5 by 5, and 2.3% at 6 by 6 ([OEIS A242876](https://oeis.org/A242876) and [A391619](https://oeis.org/A391619)). On Wolter's site it was 16% of the drawn puzzles with one solution, and of the random ones at 30 by 30 more than 80% ([Wolter, survey, section 4](https://webpbn.com/survey/)). The group in Leiden wrote that "nearly all" puzzles in collections can be solved by lines ([Batenburg et al., 2009](https://liacs.leidenuniv.nl/~kosterswa/constru.pdf)). On webpbn.com, where anybody can post, it was four of five.

Is a puzzle fair if lines aren't enough? In May 2025 Joel Riley put every 5 by 5 puzzle on a website, 24,976,511 of them. Readers of Hacker News answered that there are 25,309,575 ([thread, 2025](https://news.ycombinator.com/item?id=44140918)). Both numbers are right. Riley counts what lines can solve, and says why: guessing and going back would be "a very frustrating experience for a human player in most cases" ([thread, 2025](https://news.ycombinator.com/item?id=44140918)). One reader draws the line elsewhere: if you can follow the consequences in your head, "I call it 'thinking' instead of 'backtracking'" ([thread, 2025](https://news.ycombinator.com/item?id=44140918)). James Dalgety, who brought the puzzle to a British newspaper, takes the strict side: the puzzles should always be solvable "by simple logic". The program by Dalgety and Bill Stanton of 1990 was made to use only human logic. Its method was still the one that checked the newspaper's puzzles when other programs could solve much more ([Dalgety, history](https://www.puzzlemuseum.com/griddler/gridhist.htm)).

The programs also miss what people see. Wolter collected some of it:

| What people use | Example | Can a line solver do it? | Source |
| --- | --- | --- | --- |
| Two lines at the edge | A long run in the last row allows only few places, because the row above it has small numbers | No | [Wolter, solving techniques](https://webpbn.com/solving.html) |
| Mirror symmetry of the clues | If the clues read the same from both sides and there is only one solution, the picture must be its own mirror image. Wolter calls this "a bit of a cheat" | No | [Wolter, solving techniques](https://webpbn.com/solving.html) |
| Counting over the whole grid | Nine runs of 3 fill 19 rows exactly, so every row has a part of one. Then the first run is fixed, and the rest falls like dominoes | No. Such puzzles are easy "for any human who has gotten the key insight", at any size, and cost solvers more and more time | [Wolter, n-Dom puzzles](https://webpbn.com/survey/dom.html) |
| Knowing what it will be | A guess from the half-finished picture | No. Dalgety lists puzzles that need it among those that "cannot be solved honestly by logic" | [Dalgety, history](https://www.puzzlemuseum.com/griddler/gridhist.htm) |

Checking is also more work than solving. A solver may stop at the first solution. A checker has to prove that there is no second one. Wolter gives a hint that few programs use: the checker knows the drawing. If the first solution that it finds isn't the drawing, there are two, and the search is over ([Wolter, survey, section 1.2](https://webpbn.com/survey/)). Our own program works this way. It takes the drawing as given, and looks for another picture in which one of the open cells is different.

## How hard is it?

Everybody measures something else:

| Who | What counts | Tested with people? | Source |
| --- | --- | --- | --- |
| Batenburg et al., 2009 | The number of sweeps, rows first | No. "Rather subjective", say the authors | [paper, section 3](https://liacs.leidenuniv.nl/~kosterswa/constru.pdf) |
| Bors, 2020 | The mean of both starts. For harder puzzles, how many cells must be given away until lines are enough | No | [thesis, chapter 4](https://theses.liacs.nl/pdf/2019-2020-BorsPP.pdf) |
| Riley, Pixelogic, 2025 | "how many runs it takes for our solver". Authors should aim at 4 or more | By experience with "tens of thousands" of puzzles from players | [Pixelogic Weekly 4](https://weekly.pixelogic.app/p/pixelogic-weekly-4) |
| Roucairol and Cazenave, 2024 | Steps, plus 10 for every time the next move lies far away, plus 50 times the root of the number of guesses | No. Ratings by players would be ideal, "which we do not have" | [paper, section 4](https://www.lamsade.dauphine.fr/~cazenave/papers/Nonogram2024.pdf) |
| PixlBit, 2016 | The time that two of the makers needed, somewhere in the middle | With two people, one of them very good | [DiMola in the comments, Nintendo Life](https://www.nintendolife.com/news/2016/04/interview_solving_the_puzzle_of_pixlcross_on_wii_u) |
| He et al., 2026 | Decisions, deductions and dead ends of a general solver | With 67 students and six puzzles: no link with their ratings, and none with their times, pauses or errors | [preprint](https://arxiv.org/abs/2608.23300) |

The group in Paris also objects to the sweeps. A picture that needs many of them isn't difficult, they write, but tedious ([Roucairol and Cazenave, section 4.3](https://www.lamsade.dauphine.fr/~cazenave/papers/Nonogram2024.pdf)). The study of 2026 is small, as its authors say themselves. Its six puzzles were random, of 10 by 10 and half black. But it points the same way. People named a line that could be filled in at once as their way in, and chains of small conclusions made a puzzle feel easy, while guessing and too many possibilities made it feel hard ([He et al., 2026](https://arxiv.org/abs/2608.23300)).

What the sweeps do show is how unsteady the matter is:

- **One cell can change everything.** The authors saw that the difficulty "can vary wildly, by changing just a single pixel" ([Batenburg et al., 2009](https://liacs.leidenuniv.nl/~kosterswa/constru.pdf)). At 5 by 5 one more black cell changes the number of sweeps by 0.6 on average. In the extreme case it falls from 17, the highest value at this size, to 3 (this page's own count, after [Batenburg et al., 2009](https://liacs.leidenuniv.nl/~kosterswa/constru.pdf)).
- **More black is easier, most of the time.** The thesis found this for its photo ([Henstra, 2011, section 3.7](https://liacs.leidenuniv.nl/assets/Masterscripties/2011-04SjoerdHenstra.pdf)). In our model of step 9 the sweeps fall from 17 to 14 while 40 more cells of 900 turn black, and one step in ten makes the puzzle harder (this page's own model, after [Batenburg et al., 2009](https://liacs.leidenuniv.nl/~kosterswa/constru.pdf)).
- **So difficulty can be steered without losing much of the picture.** We let a short search change at most 8 of the 400 cells of a photo of 20 by 20. From 11 sweeps on average it got down to 7 and up to 24 (this page's own model, after [Batenburg et al., 2009](https://liacs.leidenuniv.nl/~kosterswa/constru.pdf)). Henstra named this as work for the future: "there may be ways to direct the difficulty of a Nonogram as it is being constructed" ([Henstra, 2011, section 5.1](https://liacs.leidenuniv.nl/assets/Masterscripties/2011-04SjoerdHenstra.pdf)).
- **Colours make it easier, most of the time.** The row can say red or white and the column green or white, so the cell is white ([Wolter, solving techniques](https://webpbn.com/solving.html)). In Wolter's collection most puzzles with several colours were easier for the solvers than black and white ones ([survey, section 3](https://webpbn.com/survey/)).
- **There is no natural end.** A picture of 18 by 18 with 115 sweeps exists, and one can build such pictures for larger grids whose number of sweeps grows with half the number of cells. The highest value of all pictures of 6 by 6 is 26 ([Batenburg et al., 2009, section 4](https://liacs.leidenuniv.nl/~kosterswa/constru.pdf)).

## Three warnings about symmetry

Three makers warn of symmetrical pictures, each for another reason. Riley: a symmetrical puzzle can be "too easy for players that catch on" ([Pixelogic Weekly 4](https://weekly.pixelogic.app/p/pixelogic-weekly-4)). Łukasz Krasniewski, who makes the related game Voxelgram: "Symmetry leads to boring puzzles" ([interview](https://www.thegeeklygrind.com/all-posts/voxelgram-2-interview)). And a designer of Murder by Numbers: "Anything symmetrical would create a vast amount of solutions" ([Mediatonic, 2020](https://www.mediatonicgames.com/blog/designing-nonograms-for-murder-by-numbers)).

The third can be counted. For random pictures it doesn't hold as a rule for all symmetries:

| Pictures | One solution, 5 by 5 (all pictures) | If not, how many on average | One solution, 20 by 20 (by lines) | Source |
| --- | --- | --- | --- | --- |
| Left and right alike | **91%** | 5.4 | **75%** (64%) | this page's own count, after [Mediatonic, 2020](https://www.mediatonicgames.com/blog/designing-nonograms-for-murder-by-numbers) |
| Without symmetry | 75% | 2.9 | 48% (45%) | this page's own count, after [Mediatonic, 2020](https://www.mediatonicgames.com/blog/designing-nonograms-for-murder-by-numbers) |
| The same after a half turn | 61% | 4.6 | 57% (47%) | this page's own count, after [Mediatonic, 2020](https://www.mediatonicgames.com/blog/designing-nonograms-for-murder-by-numbers) |
| Mirrored at the diagonal | 56% | 5.5 | 33% (25%) | this page's own count, after [Mediatonic, 2020](https://www.mediatonicgames.com/blog/designing-nonograms-for-murder-by-numbers) |

The pictures of 20 by 20 are random ones, half black and averaged once, as in Pattern. Then one half is copied onto the other. Only the mirror at the diagonal is worse at both sizes. It stays the worst if the chance is mirrored before the averaging, with 42% instead of 33%. Pictures with the same left and right half fail less often than others. Of the 462 mirrored pictures in Unifont 50% have one solution, and of the others 38% (this page's own count, on [GNU Unifont 15.1.01](https://ftp.gnu.org/gnu/unifont/unifont-15.1.01/)). But when a small symmetrical picture fails, it fails with more solutions, 5 instead of 3 on average. That may be what the designer saw. We didn't have their pictures, so we can't tell.

## Drawn or generated?

We found no maker of a commercial game who leaves the picture to chance. What they describe is a tool that checks:

- **Jupiter, the maker of Picross.** The puzzles are drawn almost entirely in the company, by graphic artists and not by puzzle authors. The artist sets dots on an empty canvas, and the numbers appear at the edge. Since they have this tool, puzzles with two solutions no longer happen. A puzzle that can't be solved by logic, only by a guess, is no good, says Meguro, and that makes the work hard. At the time of Picross S one puzzle took about an hour, with its colours. For the games with licensed characters it is four or five a day. One designer drew most of the 190 or so pictures of a game ([Famitsu, 2025, in Japanese](https://www.famitsu.com/article/202511/58391)).
- **Why not a program?** Asked about AI, they answer that the pictures look nice, but that nobody knows whether they are fun to solve. For the moment it takes a person's hand ([Famitsu, 2025, in Japanese](https://www.famitsu.com/article/202511/58391)).
- **PixlBit, PixlCross, 2016.** Chessa drew the puzzles, and Nick DiMola wrote the solver after "we ran into the next issue – solvability". It was "one of the most brutal months of development". In the end the tool also had buttons to invert, trim and move a picture ([Nintendo Life, 2016](https://www.nintendolife.com/news/2016/04/interview_solving_the_puzzle_of_pixlcross_on_wii_u)).
- **Mediatonic, Murder by Numbers, 2020.** The designer had laughed at such pictures before, because they "look NOTHING like the object they are meant to be". Then they learned why: "Every time I was happy with the 'pixel art' I had created—I would go to test it and it wouldn't work" ([Mediatonic, 2020](https://www.mediatonicgames.com/blog/designing-nonograms-for-murder-by-numbers)).
- **Alblune, Squeakross, 2024.** The nearest thing to a generator: a tool that makes the puzzle from a 3D model of a piece of furniture "instead of a pixel art image". The interview doesn't say how the result is corrected ([GameGrin, 2024](https://www.gamegrin.com/articles/developer-interview-squeakross-home-squeak-home)).
- **Procedural Level, Voxelgram.** In this relative of the puzzle, clues may be left out. The models are made by hand, and the clues by a program: it starts with all of them and takes some away for as long as its solver finishes. That takes seconds instead of hours ([interview](https://www.thegeeklygrind.com/all-posts/voxelgram-2-interview)).

What do players say about puzzles without a picture? The opinions go both ways, and they come from single people:

| For a picture | Against | Source |
| --- | --- | --- |
| "good nonograms are not just those that have a unique solution and require no guessing, but also create a compelling image", says Riley, who also publishes puzzles by players | | [Hacker News, 2025](https://news.ycombinator.com/item?id=44140918) |
| A player in the study missed the "free hint" that a picture gives while you solve it: "these ones were more random" | The same hint is the reason why one user of Pattern likes puzzles without a picture. It "prevents you from guessing the colour of squares based on the picture" | [He et al., 2026](https://arxiv.org/abs/2608.23300), [Pattern, manual](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/pattern.html) |
| | "You never run out of them", says Tatham | [Pattern, manual](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/pattern.html) |

So the picture isn't only the reward. It is also a clue that no solver takes into account.

## What the sources don't say

No source that we could read compares drawn and generated nonograms with the same players. Nobody publishes how the tool at Jupiter checks a picture, by lines or in another way. The paper of 2009 gives the numbers of sweeps for its pictures, but not how many cells were changed, and nobody was asked whether they were recognised. The group in Paris names a formula for fun, and says that it fails on puzzles that they find fun themselves. How the website in Leiden works today couldn't be tried: it says that it is out of order. And our own model doesn't show whether a changed picture still looks right. It only counts the cells.

## Versions

| When | What changed | Source |
| --- | --- | --- |
| 1988 | First puzzles in Japan | [Dalgety, history](https://www.puzzlemuseum.com/griddler/gridhist.htm) |
| 1990 | James Dalgety and Bill Stanton write what may be the first solver, to check puzzles for the Sunday Telegraph | [Dalgety, history](https://www.puzzlemuseum.com/griddler/gridhist.htm) |
| 1995 | *Mario's Picross* by Jupiter for the Game Boy | [Famitsu, 2025, in Japanese](https://www.famitsu.com/article/202511/58391) |
| 2008 | The group in Leiden shows its generator, with a camera to make puzzles of the visitors | [Batenburg and Kosters, 2008](https://liacs.leidenuniv.nl/~kosterswa/bnaic08JoostWalter.pdf) |
| 2009 | Paper on the recipe and the measure of difficulty | [Batenburg et al., 2009](https://liacs.leidenuniv.nl/~kosterswa/constru.pdf) |
| 2011 | Henstra's thesis, with a new version of the program and complete counts up to 5 by 5 | [Henstra, 2011](https://liacs.leidenuniv.nl/assets/Masterscripties/2011-04SjoerdHenstra.pdf) |
| 2024 | Generator by search from Paris | [Roucairol and Cazenave](https://www.lamsade.dauphine.fr/~cazenave/papers/Nonogram2024.pdf) |
| 2025 | The number of 6 by 6 puzzles with one solution is corrected | [OEIS A242876](https://oeis.org/A242876) |
| 2026 | First study with players that we found | [He et al., 2026](https://arxiv.org/abs/2608.23300) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Say which promise you make: one solution, or one solution that a named kind of step finds. The two differ, and players notice | [`PUZZ-50`](../../specific/puzzles/README.md#PUZZ-50), [`PUZZ-2`](../../specific/puzzles/README.md#PUZZ-2), [`PUZZ-8`](../../specific/puzzles/README.md#PUZZ-8) | [Riley, July 2025](https://weekly.pixelogic.app/p/pixelogic-weekly-14), [pattern.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| If the answer must look like something, don't throw it away when it fails. Change the few cells where the solver is stuck, and weigh each change by what it does to the look | [`PUZZ-51`](../../specific/puzzles/README.md#PUZZ-51), [`ML-5`](../../general/machine-learning.md#ML-5), [`PUZZ-4`](../../specific/puzzles/README.md#PUZZ-4) | [Batenburg et al., 2009](https://liacs.leidenuniv.nl/~kosterswa/constru.pdf), [Famitsu, 2025](https://www.famitsu.com/article/202511/58391) |
| Show the artist where it fails, not only that it fails | [`TAX-67`](../../general/taxonomy.md#TAX-67) | [pattern.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz), [Mediatonic, 2020](https://www.mediatonicgames.com/blog/designing-nonograms-for-murder-by-numbers) |
| If random candidates rarely pass, change the source of chance before you try more often. At 30 by 30, one round of averaging took Pattern's generator from none in 20,000 tries to one in nine | [`TAX-44`](../../general/taxonomy.md#TAX-44), [`TAX-4`](../../general/taxonomy.md#TAX-4) | [pattern.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz), [Foote and Krizanc, 2025](https://arxiv.org/abs/2507.07283) |
| Keep out what gives itself away: rows and columns that are empty or full | [`PUZZ-40`](../../specific/puzzles/README.md#PUZZ-40) | [pattern.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz), [Pixelogic Weekly 4](https://weekly.pixelogic.app/p/pixelogic-weekly-4) |
| Don't call a solver's effort difficulty before people have solved the puzzles | [`PUZZ-12`](../../specific/puzzles/README.md#PUZZ-12), [`PUZZ-9`](../../specific/puzzles/README.md#PUZZ-9) | [He et al., 2026](https://arxiv.org/abs/2608.23300), [Roucairol and Cazenave](https://www.lamsade.dauphine.fr/~cazenave/papers/Nonogram2024.pdf) |
| To prove that there is one solution, start from the one that you know and look for a second | [`PUZZ-29`](../../specific/puzzles/README.md#PUZZ-29) | [Wolter, survey](https://webpbn.com/survey/) |
| Compare a complete count with another one. A published number for 6 by 6 was wrong by 299 of 50 billion | [`SBS-35`](../../general/search-based.md#SBS-35) | [OEIS A242876](https://oeis.org/A242876) |

## How our counts were made

- **All small pictures.** The first program goes through every picture up to 6 by 6. It solves each by lines, as in Leiden, and by trial if lines aren't enough. For 5 by 5 it gives the same number of pictures as the thesis of [Bors, 2020](https://theses.liacs.nl/pdf/2019-2020-BorsPP.pdf) for each of the 27 grades of difficulty. For 6 by 6 it gives the average of 4.51 sweeps and the highest value of 26 that the paper names ([Batenburg et al., 2009](https://liacs.leidenuniv.nl/~kosterswa/constru.pdf)). A second program, written apart in another language, uses no solver at all. It puts every picture under its list of clues, and counts the lists that hold only one ([OEIS A242876](https://oeis.org/A242876)).
- **Random pictures.** Each cell is black with the given chance, on its own. The search for a second solution stops after 3,000 steps. That happened with at most 0.2% of the pictures behind each number in the tables. They count as "several solutions" (after [Wolter, survey](https://webpbn.com/survey/)).
- **Pattern.** We rebuilt steps 1 to 5 from the description above, with random numbers of our own and 20,000 tries for each size. For the column "pure noise" step 2 is left out, for the last column it's done twice (after [pattern.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz)).
- **Little pictures.** We took the signs for weather, tools, animals, faces, vehicles and food from the font, cut off the empty margins, and left out what is smaller than 8 by 8. All pictures with one or two changed cells were tried. Beyond that we took the best of three greedy searches, so the true number may be smaller ([GNU Unifont 15.1.01](https://ftp.gnu.org/gnu/unifont/unifont-15.1.01/)).
- **Photos.** Five free photographs came with scikit-image: a portrait, a cat, a cup of coffee, coins, and the start of a rocket. From each we cut 40 squares at random places and made them small by averaging. Then we ran steps 2, 5, 6 and 9 with the paper's weights of 8 and 1. Cells of the same grey turn black together. That detail matters: a third program, written for a review of this page, got 4.3 changed cells at 30 by 30 this way, and 5.3 when exactly 35% of the cells may be black. Five photos say little about photos in general, and the shares would differ with others ([scikit-image, data](https://scikit-image.org/docs/stable/api/skimage.data.html)).
- **Which cells are certain at all.** A general solver was asked for every cell whether it could have the other colour (after [Foote and Krizanc, 2025](https://arxiv.org/abs/2507.07283)).
- **A third program** went through all pictures of 5 by 5 once more and got the same numbers in every row of the three tables on this size. It also repeated the counts for Unifont, for the averaging at 10, 20 and 30 cells a side, and for noise at 20 by 20, with differences of one or two in a hundred at most (this page's own check, after [Henstra, 2011](https://liacs.leidenuniv.nl/assets/Masterscripties/2011-04SjoerdHenstra.pdf)).
- **A check of the bigger pictures.** The second set of programs has its own line logic and hands the question of a second solution to a general solver, as in [He et al., 2026](https://arxiv.org/abs/2608.23300). For 2,020 random, smoothed and repaired pictures of 20 or 30 cells a side it gave the same answers as the first: one solution or several, the number of open cells, and the number of sweeps.

## Open-source implementations

- `7` [Simon Tatham's Portable Puzzle Collection, source archive](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) (C, MIT licence): `pattern.c` with the generator, a solver by lines and the program for drawn pictures.
