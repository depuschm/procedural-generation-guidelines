# KenKen: from a full grid to cages with one solution

KenKen is a number puzzle on a square grid. The player fills it so that every row and every column holds each number from 1 to the size of the grid once. Thick lines cut the grid into groups of cells, called cages. Each cage shows a target number and an operation: 6+ means that the numbers in the cage add up to six ([KenKen, FAQ](https://www.kenkenpuzzle.com/faq)). The teacher Tetsuya Miyamoto invented the puzzle for his classroom in Japan and made the first ones by hand ([Miyamoto, May 2016](https://www.youtube.com/watch?v=RD7cyxz_t94)). Since then it has spread to more than 200 publications. A program called the Kenerator makes the puzzles, apart from "a handful of hand-crafted originals" ([KenKen, Our Story](https://discover.kenkenpuzzle.com/about)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

It is worth studying for three reasons.

- **The numbers are the easy half.** A full grid is quickly made. The puzzle lies in the cages, and nothing guarantees that a cut leaves only one answer. Makers deal with that in different ways ([CanCan](https://wpm.github.io/CanCan/), [Haraguchi et al., 2012](https://barrel.repo.nii.ac.jp/records/4577), [Keen, source archive](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz)).
- **A program says how hard it is.** The publisher sets a level first. A part of the program then plays the puzzle, and what misses the level is thrown away ([KenKen, The Kenerator](https://www.kenkenpuzzle.com/about_kenerator)).
- **The inventor helped to design the program, and doesn't like what it makes.** Shown one of its puzzles, he says that he feels nothing ([The New Yorker, 2020](https://www.youtube.com/watch?v=PKWcc5uHkls)).

Other pages cover the neighbours. [SudokuWiki](../sudokuwiki/README.md) shows how a Sudoku is graded step by step, [Simon Tatham's collection](../simon-tathams-puzzles/README.md) how one author generates many kinds of puzzle, and [Knotwords](../knotwords/README.md) how a program learned from puzzles made by hand. In a Sudoku, some of the numbers stay as clues. In KenKen usually all of them go, and the cut itself is the clue.

**A note on evidence.** The Kenerator isn't public. What is known comes from a short page by its publisher and from remarks by Miyamoto (Developer). So this page puts beside it what others have published about puzzles of this kind: a generator with open source code by Simon Tatham, a research paper with two tests on students, and a teacher's own program. None of them says how the Kenerator works inside. The two talks and the film were read as machine-made captions, which glue words together, mishear some, and don't say who is speaking. The grid and the counts marked as this page's own were made for it. No published puzzle is shown.

## At a glance

| | | Source |
| --- | --- | --- |
| Makers | Tetsuya Miyamoto invented the puzzle. Robert Fuhrer met it on a trip to Japan in 2007 and set up the company that licenses it. David Levy, a chess master and expert in artificial intelligence, made the Kenerator with Miyamoto | [KenKen, Team](https://www.kenkenpuzzle.com/about_team) |
| Generates | Whole puzzles from 3 × 3 to 9 × 9: the numbers, the cages, the operations and the targets. Puzzles belong to the game scenarios layer of the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers) | [KenKen, What's KenKen?](https://www.kenkenpuzzle.com/about_what) |
| When | A printed puzzle is made ahead. No source found says whether the website makes a puzzle when a player asks for one or takes it from a stock. Tatham's Keen makes one for every new game | [KenKen, The Kenerator](https://www.kenkenpuzzle.com/about_kenerator), [Tatham, Common features](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/common.html#common-id) |
| Seed | None is mentioned for the Kenerator. In Keen, any text can be the seed | [KenKen, The Kenerator](https://www.kenkenpuzzle.com/about_kenerator), [Tatham, Common features](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/common.html#common-id) |
| Approach | Generate and test ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes)) with two tests: one solution, and the right level. The research paper builds the first test into the making instead | [KenKen, The Kenerator](https://www.kenkenpuzzle.com/about_kenerator), [Haraguchi et al., 2012](https://barrel.repo.nii.ac.jp/records/4577) |

## Adopted references

- `7` [How to Produce BlockSum Instances with Various Levels of Difficulty](https://barrel.repo.nii.ac.jp/records/4577) (Kazuya Haraguchi, Yasutaka Abe and Akira Maruoka, Journal of Information Processing, 2012; Developer of a research generator, independent of KenKen's publisher): the clearest account of the way from a full grid to cages, for the kind with sums only, with two tests on students. **Start here.**
- `6` [The Kenerator](https://www.kenkenpuzzle.com/about_kenerator) (KenKen Puzzle LLC, undated, read in December 2026; Developer): what the publisher sets, what is checked, and what is thrown away.
- `6` [Are KenKen Puzzles the Future of Logic-Based Games?](https://www.youtube.com/watch?v=PKWcc5uHkls) (The New Yorker, 30 December 2020, film, 25 minutes; Developer interviews): Miyamoto before a puzzle of his own and one from the program.
- `6` [Tetsuya Miyamoto: Creator of KenKen](https://www.youtube.com/watch?v=RD7cyxz_t94) (Google TechTalks, 16 May 2016, video, 34 minutes; Developer): how the puzzle grew, how the program came about, and a puzzle made by hand on stage.
- `6` [KenKen: Happiness Through Math](https://www.youtube.com/watch?v=gh4YV3VvmEE) (Tetsuya Miyamoto, Talks at Google, 28 July 2016, video, 41 minutes; Developer): much the same talk, with questions from the audience.
- `6` [Kenken For Teachers](https://mathcircle.berkeley.edu/sites/default/files/archivedocs/2009_2010/lectures/0910lecturespdf/kenken_tom_davis.pdf) (Tom Davis, 4 March 2010; Developer of a small generator): how pupils can make puzzles, and how the author's program does it.
- `6` [Keen](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/keen.html) (Simon Tatham, manual of version 20261129.8291b01; Developer): the settings and levels of a free program for the same puzzle.
- `5` [BlockSum is NP-Complete](https://barrel.repo.nii.ac.jp/records/4573) (Kazuya Haraguchi and Hirotaka Ono, IEICE Transactions, 2013; Analysis): a proof about the kind with sums only, and the question that it leaves open for generators.
- `5` [KenKen](https://www.grandmasterpuzzles.com/kenken.htm) (Thomas Snyder, from 2009; Analysis by a puzzle author): why a maker of puzzles set out to do better by hand.
- `5` [TomTom Rules and Info](https://www.gmpuzzles.com/blog/tomtom-rules-and-info/) (Grandmaster Puzzles; Analysis by puzzle authors): what a hand-made puzzle of this kind must offer to be published there.
- `4` [AWOKK, Day 4: My Puzzles](https://mathjokes4mathyfolks.wordpress.com/2016/09/22/awokk-day-4-my-puzzles/) (Patrick Vennebush, 22 September 2016; Observed): somebody who solves and makes such puzzles compares the two kinds.
- `4` [Our Story](https://discover.kenkenpuzzle.com/about) (KenKen, 2026; Developer): the publisher's newer account, with a claim about what solvers notice.
- `4` [FAQ](https://www.kenkenpuzzle.com/faq) (KenKen; Developer): the rules, one solution, and whether one has to guess.
- `4` [The Origin of the KenKen Puzzle](https://www.hey.gg/blog/kenken) (Robert Fuhrer, Hey, Good Game; Developer, interview retold): the order of events around the program.
- `4` [Have Ten Years Brought Us Closer?](https://rjlipton.com/2019/02/18/have-ten-years-brought-us-closer/) (Richard Lipton and Kenneth Regan, 18 February 2019; Analysis): quotes an article by Will Shortz in The New York Times on how the program knows its levels.
- `4` [Have fun and do basic math with KenKen puzzles](https://www.deseret.com/2015/4/28/20563639/have-fun-and-do-basic-math-with-kenken-puzzles/) (Taylor Hintz, Deseret News, 28 April 2015; Developer interview): from puzzles by hand to the program.
- `4` [エンジニアが型破りな発想をするためのヒントとは](https://deviceplus.jp/trend/etoj-kenken-puzzle-inventors-tips-for-engineers) (DevicePlus, 12 May 2017, in Japanese, translated there from English; Developer interview with Miyamoto): where the idea came from, and what helps when a puzzle won't come out.

## How it works

Two tables. The first follows the Kenerator as far as its publisher describes it. The second follows Keen, whose code anybody can read.

### The Kenerator

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Set the target.** A person sets the level, how many "freebies" there will be (cages of a single cell, which give their number away), the operations, the digits, and whether the signs are shown. Without signs a puzzle gets harder. A 6 × 6 puzzle normally uses 1 to 6, but could use six other digits from 1 to 9 | [Named settings](../../general/taxonomy.md#TAX-12) | Developer (undated page, read in 2026) | [KenKen, The Kenerator](https://www.kenkenpuzzle.com/about_kenerator) |
| 2 | **Make a candidate.** How the grid is filled and cut, the publisher doesn't say. Miyamoto says that Levy interviewed him at length and used the answers to design the program. Miyamoto himself starts from the full grid | Rules learned from an expert | Developer (2016) | [Miyamoto, May 2016](https://www.youtube.com/watch?v=RD7cyxz_t94), [Miyamoto, July 2016](https://www.youtube.com/watch?v=gh4YV3VvmEE) |
| 3 | **Check it.** Every cage must give its target, no number may come twice in a row or column, and there must be exactly one solution | [One solution](../../specific/puzzles/README.md#PUZZ-2) | Developer (undated page, read in 2026) | [KenKen, The Kenerator](https://www.kenkenpuzzle.com/about_kenerator) |
| 4 | **Play it.** A module "pretends that it is a user" and tries to solve the puzzle. It then gives the real level: easiest, easy, medium or hard | [A solver with human techniques](../../specific/puzzles/README.md#PUZZ-8) | Developer (undated page, read in 2026) | [KenKen, The Kenerator](https://www.kenkenpuzzle.com/about_kenerator) |
| 5 | **Keep it or start again.** If the real level is the one set in step 1, the puzzle goes on the "accepted" pile. If not, it's rejected, and the process begins anew | [Reject what misses the level](../../specific/puzzles/README.md#PUZZ-11) | Developer (undated page, read in 2026) | [KenKen, The Kenerator](https://www.kenkenpuzzle.com/about_kenerator) |
| 6 | **Hand it out.** Newspapers print the puzzles. On the website players choose their puzzles by type and level, and can pick the operations | [Difficulty that players choose](../../specific/game-design/README.md#DESIGN-39) | Developer (read in 2026) | [KenKen, How to play online](https://www.kenkenpuzzle.com/howto_online), [KenKen, FAQ](https://www.kenkenpuzzle.com/faq) |

### Keen, a generator that anyone can read

Keen belongs to [Simon Tatham's collection](../simon-tathams-puzzles/README.md). Its code calls it an implementation of the KenKen from The Times, and of a similar puzzle with products only by the Japanese publisher Nikoli. This is what the files keen.c and latin.c of version 20261129.8291b01 do. The licence is MIT.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Fill the grid row by row.** Each new row is a random one that clashes with none that is already there. A comment gives the theorem behind this: such a start can always be completed, so the program never has to go back | A Latin square, row by row | Developer (source code, `latin_generate`) | [Keen, source archive](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| 2 | **Cut pairs first.** Going through the grid, the program joins a free cell to a free neighbour in three of four cases. It wants many pairs, because only a cage of two cells can carry a minus or a division sign. Each cell left over then joins a neighbour's cage, up to six cells. If one can't, everything starts again. So Keen has no freebies | [Generate and test](../../general/taxonomy.md#generate-and-test) | Developer (source code, `new_game_desc`) | [Keen, source archive](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| 3 | **Mark the dull clues for pairs.** Sums that only one pair can give are avoided if possible. The largest possible difference is never used, and neither is a quotient above half the size of the grid, which is "not only too easy but also inelegant". Above the level Normal, products that only one pair can give are avoided as well | [Requirements and preferences kept apart](../../general/constraint-solving.md#CONS-4) | Developer (source code, `new_game_desc`) | [Keen, source archive](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| 4 | **Deal out the operations.** Division, minus, times and plus take turns, one cage each, so that their numbers come out about even. Cages of three or more cells get plus or times. Then the targets are worked out from the grid | Taking turns | Developer (source code, `new_game_desc`) | [Keen, source archive](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| 5 | **Test it at two levels.** The solver must finish at the chosen level and fail at the one below, if there is one. Otherwise everything starts again, with a new grid. At the top level, Unreasonable, some trial and error is needed, but there is still only one solution | [Up to a level, and not below it](../../specific/puzzles/README.md#PUZZ-11) | Developer (source code, `new_game_desc`; manual) | [Keen, source archive](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz), [Tatham, Keen](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/keen.html) |
| 6 | **Turn down what can't be done.** No 3 × 3 puzzle at the level Hard or above was found, and the generator would "spin forever" looking for one. So it makes a Normal one. The comment gives the test: every size at every level, stopped after 30 seconds | [A limit on tries](../../general/taxonomy.md#TAX-4) | Developer (source code, `new_game_desc`) | [Keen, source archive](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |

## Three ways to one solution

Every maker found here who tells the order begins with the full grid and cuts it afterwards. That gives one promise for free: there is a solution. It doesn't promise that there is only one. Here is a grid made for this page, with sums as clues.

```
the numbers     two solutions     one solution
4 3 2 1         A A B B           A A B B
3 4 1 2         C D D B           C D D B
1 2 3 4         C E E F           C E E F
2 1 4 3         G G G F           G G F F
```

With the cages in the middle, the 4 and the 1 in the second row can change places, if the 1 and the 4 in the last row do the same. Each pair lies inside one cage (D and G), so no sum changes, and no row or column is spoilt. In the cages on the right, one cell has moved from G to F. Now the swap would change two sums, and only one solution is left. This page checked both by going through all 576 grids of this size.

What do makers do about it? The sources show three ways.

- **Cut it all, test, throw it away.** Keen does this. So do CanCan, a program with public code, and kengen, which Tom Davis wrote to make puzzles for classes ([Keen, source archive](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz), [CanCan](https://wpm.github.io/CanCan/), [Davis, 2010](https://mathcircle.berkeley.edu/sites/default/files/archivedocs/2009_2010/lectures/0910lecturespdf/kenken_tom_davis.pdf)). The Kenerator starts again when the level is wrong. What it does with a puzzle that has two solutions, its page doesn't say ([KenKen, The Kenerator](https://www.kenkenpuzzle.com/about_kenerator)).
- **Let the cages grow, and test every step.** Haraguchi, Abe and Maruoka begin with every cell as a cage of its own, which gives everything away. Two neighbouring cages are joined if a solver with a given list of rules can still finish the puzzle. In the simpler of two versions, the puzzle is done when no join is possible any more. It never had a second solution on the way ([Haraguchi et al., 2012](https://barrel.repo.nii.ac.jp/records/4577)).
- **Solve it yourself, and mend it where you get stuck.** This is Davis's advice to people. Make the cages, then solve your own puzzle by logic. If no step is left, change the shape or the target of a cage that isn't settled yet ([Davis, 2010](https://mathcircle.berkeley.edu/sites/default/files/archivedocs/2009_2010/lectures/0910lecturespdf/kenken_tom_davis.pdf)).

How much does the first way throw away? This page counted it for 4 × 4 grids with a program of its own. Neighbouring cages were joined at random until a given number was left, with four cells at most in a cage and sums as clues, in 20,000 tries for each number. (Some tries for six and five cages got stuck earlier and weren't counted.) With twelve cages, about 87 of 100 cuts had one solution. With eight it was 43, with six 16, and with five 6. (With all four operations: 87, 45, 20 and 9.) The second way, joining only while one solution remained and without a limit on size, ended with five cages on average, and always with one solution. The same program found 1,691,690 ways to cut a 4 × 4 grid into connected cages, against 576 full grids. By this count, nearly all the variety of small puzzles comes from the cut. The counts say nothing about larger grids, or about how hard the puzzles are.

The demo does the same with a kitchen garden: pumpkins for numbers, hedges for borders, and one sign with the sum in each plot. It shows the swap that hides from the signs, and pulls hedges down at random or one at a time. Down to six plots, throwing bad cuts away takes fewer tests than going hedge by hedge. Below that it's the other way round. The gardens that go hedge by hedge to the end are often too hard: 44 of 100 can't be finished without trying numbers out.

<div class="demo" data-demo="how-many-beds-may-share-a-sign" data-step="5" data-steps="2-10" markdown>

[Interactive demo: How many beds may share a sign?, steps 2 to 10](../../demos/how-many-beds-may-share-a-sign.html#step=5&steps=2-10)

</div>

Tatham thought of something similar. A comment in Keen asks whether to join neighbouring cages step by step when a puzzle comes out too easy. The idea was left out for the moment, because it didn't seem to matter for the speed ([Keen, source archive](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz)).

**One solution isn't enough.** The authors of the paper first joined cages for as long as the solution stayed the only one. These puzzles were "too difficult for human solvers". So they stop earlier, where a list of rules that a person might use no longer leads to the end ([Haraguchi et al., 2012](https://barrel.repo.nii.ac.jp/records/4577)).

**Is the search itself hard?** Haraguchi and Ono proved that the question whether a given puzzle with sums has a solution is NP-complete, even if no cage has more than two cells. In plain words, no method is known that stays quick for grids of any size. A generator never asks this question, because it begins with a solution. It has to ask whether there is another. In 2013 the authors left open how hard that is ([Haraguchi and Ono, 2013](https://barrel.repo.nii.ac.jp/records/4573)). For the small grids of print and screen, this page doesn't expect it to matter: on a PC, the simpler version in the earlier paper took less than 0.1 seconds to cut a grid of up to 9 × 9 ([Haraguchi et al., 2012](https://barrel.repo.nii.ac.jp/records/4577)).

## Who decides how hard it is

In all four cases a person has ranked the ways of thinking, and a program applies the ranking. What it does with them differs.

| Program | What makes a puzzle hard | Tested with people? | Source |
| --- | --- | --- | --- |
| The Kenerator | "a wide variety of factors", which aren't named. By an article by Will Shortz, the program "knows every possible method for solving a KenKen", and Levy has rated them from easy to hard | No source found says so | [KenKen, The Kenerator](https://www.kenkenpuzzle.com/about_kenerator), [Lipton and Regan, quoting Shortz, 2019](https://rjlipton.com/2019/02/18/have-ten-years-brought-us-closer/) |
| Keen | The kind of thinking that it can't do without. Easy: which numbers a cage can hold. Normal: also where in the cage. Hard: which number a cage must take from its row or column. Extreme: longer chains of steps. Unreasonable: trying out | Nothing about it in keen.c or the manual | [Keen, source archive](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz), [Tatham, Keen](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/keen.html) |
| kengen | How many of the harder techniques are needed. A puzzle that needs a guess is thrown away if an easy one is wanted | Not said | [Davis, 2010](https://mathcircle.berkeley.edu/sites/default/files/archivedocs/2009_2010/lectures/0910lecturespdf/kenken_tom_davis.pdf) |
| Haraguchi, Abe and Maruoka | Which of nine rules the solver may use. The program looks for the hardest puzzle that these rules can still finish | Yes, twice, with 38 and 26 students | [Haraguchi et al., 2012](https://barrel.repo.nii.ac.jp/records/4577) |

The tests are small but clear. In the first, 38 students solved 4 × 4 puzzles for ten minutes. They fell into three groups with three lists of rules, and weren't told so. What counted was the number of cells filled in correctly, because that can be measured even if nobody finishes a puzzle. Of the 14 students with the simplest list, 13 got more than 160 cells right. Of the 24 others, 23 got 160 or fewer. The step from the middle list to the hardest was less clear, and both groups had their peak at 81 to 100 cells. In the second test, on paper, the program could use all nine rules. A version that went for the rules with the highest weight made harder puzzles than one that joined cages in any order ([Haraguchi et al., 2012](https://barrel.repo.nii.ac.jp/records/4577)).

Lipton and Regan, two computer scientists, were struck by the idea behind the Kenerator: a measure of difficulty that needs no testers. They guess that puzzles with more forced moves at the start count as easier, and wonder whether Levy's criteria work elsewhere ([Lipton and Regan, 2019](https://rjlipton.com/2019/02/18/have-ten-years-brought-us-closer/)). Whether the publisher has compared its levels with the times of its many players, no source found says.

**What to do with gifts.** A cage of one cell gives its number away. The Kenerator makes the number of such cells a setting. CanCan's author advises throwing out puzzles with too many of them, because these tend to be too easy. Keen allows none ([KenKen, The Kenerator](https://www.kenkenpuzzle.com/about_kenerator), [CanCan](https://wpm.github.io/CanCan/), [Keen, source archive](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz)).

## By hand, with a program to check

At Google in 2016, Miyamoto made a puzzle in front of the audience. He began with a full 4 × 4 grid. He drew one cage after another, wrote down each sum, and then deleted the numbers. The puzzle was his newborn baby, he said. He solved it with the audience. Then he entered it into a program that says whether there is only one solution. Nobody can buy it, he said: "it's only for me". A visitor made a puzzle too, and it had only one solution ([Miyamoto, May 2016](https://www.youtube.com/watch?v=RD7cyxz_t94)). So the split isn't between person and machine. Miyamoto cuts the cages, and a program checks them.

The levels were found by hand as well. Miyamoto began with 4 × 4 and sums only, went on to larger grids and more operations, and in the end took the signs away, which made pupils think harder ([Miyamoto, May 2016](https://www.youtube.com/watch?v=RD7cyxz_t94)). Two of these steps are settings of the Kenerator: which operations there are, and whether their signs are shown ([KenKen, The Kenerator](https://www.kenkenpuzzle.com/about_kenerator)).

How he chooses is harder to put into words. In the film a voice, by its words Levy's, says that it wanted to find out how Miyamoto thinks when he creates a puzzle. The answer is that it's a feeling, like with a picture. A picture is beautiful, and most people can't explain why ([The New Yorker, 2020](https://www.youtube.com/watch?v=PKWcc5uHkls)). The publisher names one thing that can be seen: "a certain amount of symmetry in many of the puzzles" ([KenKen, About the Creator](https://www.kenkenpuzzle.com/teachers_creator)). And in an interview of 2017 Miyamoto tells what he does when he is stuck while making a puzzle: he gives up, lies down on the sofa and sleeps, and the solution is there when he wakes ([DevicePlus, 2017](https://deviceplus.jp/trend/etoj-kenken-puzzle-inventors-tips-for-engineers)).

What the program brings is quantity. A newspaper wrote in 2015 that Miyamoto once made all the puzzles by hand, and now has the program to keep up with demand ([Deseret News, 2015](https://www.deseret.com/2015/4/28/20563639/have-fun-and-do-basic-math-with-kenken-puzzles/)). It also brings care. Solvers sometimes write in because they believe that they have found a fault, Miyamoto says, but no puzzle of the program has ever been found to have an error or a second solution ([Miyamoto, May 2016](https://www.youtube.com/watch?v=RD7cyxz_t94)). That is the makers' own statement. No test by others was found.

## What people miss in the generated ones

- **A story.** In the film Miyamoto is shown two puzzles, and one is his own. By the captions, he takes the other for a computer's work himself. He finds it uninteresting and feels nothing. One puzzle has a story, he says, and one "doesn't have any story". Will computers ever make puzzles more like his? "Impossible", because a "machine doesn't have heart" ([The New Yorker, 2020](https://www.youtube.com/watch?v=PKWcc5uHkls)).
- **Something to look at.** Another voice in the film is sure that it has never solved a puzzle by Miyamoto before, because it has "never seen anything this pretty looking" ([The New Yorker, 2020](https://www.youtube.com/watch?v=PKWcc5uHkls)).
- **A theme, and a harder nut.** The puzzle author Thomas Snyder found the puzzles in the first books "both too easy and too computer-generated". In March 2009 he published his own for three weeks: every cage gives ten, one huge cage runs diagonally through the centre, the values fall along a spiral ([Snyder, KenKen](https://www.grandmasterpuzzles.com/kenken.htm)). Out of this came a type of its own, TomTom. Its publisher asks authors for one solution that logic alone can reach, and generally for a theme from "symmetry, interesting cage shapes, or interesting clues" ([Grandmaster Puzzles, TomTom](https://www.gmpuzzles.com/blog/tomtom-rules-and-info/)).
- **Interest.** Patrick Vennebush, who solves and makes such puzzles, finds that generated ones, the Kenerator's included, range "from mundane to amusing" and are rarely truly interesting, while puzzles by people are more interesting and usually harder. In return, programs give a nearly endless supply ([Vennebush, 2016](https://mathjokes4mathyfolks.wordpress.com/2016/09/22/awokk-day-4-my-puzzles/)).

The publisher sees it differently: "Most solvers cannot tell the difference" ([KenKen, Our Story](https://discover.kenkenpuzzle.com/about)). No source found tells of a test. And most of the critics knew where the puzzles came from. So who is right can't be said from these sources.

One thing can be read off the lists, though. The settings that the publisher names are about level, numbers and signs. None is about symmetry, shapes or the order in which a puzzle opens up. The list begins with "for example", so there may be more ([KenKen, The Kenerator](https://www.kenkenpuzzle.com/about_kenerator)). What Snyder and his colleagues ask for, a program could partly offer: symmetry, for example, is a setting in some editors ([`PUZZ-36`](../../specific/puzzles/README.md#PUZZ-36)). Whether a puzzle tells a story is another matter. That is this page's reading.

## Where the accounts differ

| Question | Answers | Source |
| --- | --- | --- |
| When was it invented? | 2003, says Miyamoto in both talks of 2016. 2004, says the publisher, and so does Miyamoto in the film | [Miyamoto, May 2016](https://www.youtube.com/watch?v=RD7cyxz_t94), [KenKen, Cool Facts](https://www.kenkenpuzzle.com/about_facts), [The New Yorker, 2020](https://www.youtube.com/watch?v=PKWcc5uHkls) |
| How big was the first one? | 4 × 4 with sums only, in the talks of 2016. 5 × 5, in the interview of 2017 | [Miyamoto, May 2016](https://www.youtube.com/watch?v=RD7cyxz_t94), [DevicePlus, 2017](https://deviceplus.jp/trend/etoj-kenken-puzzle-inventors-tips-for-engineers) |
| How many levels are there? | Four on the page about the Kenerator. Five on two other pages, one of which lists only four names. The FAQ mentions an Expert level for paying members | [KenKen, The Kenerator](https://www.kenkenpuzzle.com/about_kenerator), [KenKen, What's KenKen?](https://www.kenkenpuzzle.com/about_what), [KenKen, How to play online](https://www.kenkenpuzzle.com/howto_online), [KenKen, FAQ](https://www.kenkenpuzzle.com/faq) |
| Are all puzzles from the program? | The older page says that it makes "every new puzzle". The newer one keeps a few by hand "for the devoted" | [KenKen, The Kenerator](https://www.kenkenpuzzle.com/about_kenerator), [KenKen, Our Story](https://discover.kenkenpuzzle.com/about) |
| Does one have to guess? | "There is no guesswork required", says the FAQ, and adds that trial and error can be handy in larger puzzles | [KenKen, FAQ](https://www.kenkenpuzzle.com/faq) |

**What the sources don't say.** How the Kenerator fills and cuts a grid, whether it changes a bad candidate or always starts anew, and how many it throws away. Which factors make up a level, and with what weight. Whether levels were ever compared with players. Whether anything in the program stands for symmetry or beauty. No account by Levy himself was found. Shortz's articles on the subject couldn't be opened for this page, so his words come from a quotation.

## Versions

| Version | What changed in generation | Source |
| --- | --- | --- |
| 2003 or 2004 | Puzzles by hand for a classroom, from 4 × 4 with sums only to 9 × 9 with four operations and without signs (Developer) | [Miyamoto, May 2016](https://www.youtube.com/watch?v=RD7cyxz_t94), [KenKen, Cool Facts](https://www.kenkenpuzzle.com/about_facts) |
| About 2008 | The Kenerator. By Fuhrer's account it came after the start in The Times in 2008, and before the start in The New York Times in February 2009 (Developer) | [Fuhrer, Hey, Good Game](https://www.hey.gg/blog/kenken) |
| 2010 | Tom Davis describes kengen, a program for classroom puzzles that isn't connected with the publisher (Developer) | [Davis, 2010](https://mathcircle.berkeley.edu/sites/default/files/archivedocs/2009_2010/lectures/0910lecturespdf/kenken_tom_davis.pdf) |
| 2012, research | Haraguchi, Abe and Maruoka let the cages grow under a list of rules, for the kind with sums only, and test the result with students (Developer) | [Haraguchi et al., 2012](https://barrel.repo.nii.ac.jp/records/4577) |
| 29 November 2026, Keen | The version read here, 20261129.8291b01, with five levels and a switch for products only (Developer) | [Tatham, Keen](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/keen.html) |

## Lessons

What other generators can learn from this one, and from its neighbours.

| Lesson | Related rules | Source |
| --- | --- | --- |
| Starting from the answer proves that there is a solution, not that there is only one. Let a program look for a second one each time, also in puzzles made by hand | [`PUZZ-1`](../../specific/puzzles/README.md#PUZZ-1), [`PUZZ-2`](../../specific/puzzles/README.md#PUZZ-2) | [Davis, 2010](https://mathcircle.berkeley.edu/sites/default/files/archivedocs/2009_2010/lectures/0910lecturespdf/kenken_tom_davis.pdf), [Miyamoto, May 2016](https://www.youtube.com/watch?v=RD7cyxz_t94) |
| Instead of drawing all clues at once and throwing the puzzle away, start with a puzzle that gives everything away and take away a little at a time, for as long as the solver finishes | [`PUZZ-5`](../../specific/puzzles/README.md#PUZZ-5), [`PUZZ-4`](../../specific/puzzles/README.md#PUZZ-4) | [Haraguchi et al., 2012](https://barrel.repo.nii.ac.jp/records/4577) |
| Stop where your players' methods end, not where the second solution begins. Puzzles taken to the last point with one solution were too hard for people | [`PUZZ-8`](../../specific/puzzles/README.md#PUZZ-8), [`PUZZ-11`](../../specific/puzzles/README.md#PUZZ-11) | [Haraguchi et al., 2012](https://barrel.repo.nii.ac.jp/records/4577) |
| To test levels with few people, give everybody the same time and count the cells they get right. That works even for puzzles that nobody finishes | [`PUZZ-12`](../../specific/puzzles/README.md#PUZZ-12) | [Haraguchi et al., 2012](https://barrel.repo.nii.ac.jp/records/4577) |
| Write your taste down where you can. List the clues that are dull or clumsy, and decide for each whether it is forbidden or only avoided | [`CONS-4`](../../general/constraint-solving.md#CONS-4) | [Keen, source archive](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| Decide what happens with clues that give a cell away: a number that people set, an upper limit, or none at all | [`PUZZ-40`](../../specific/puzzles/README.md#PUZZ-40) | [KenKen, The Kenerator](https://www.kenkenpuzzle.com/about_kenerator), [CanCan](https://wpm.github.io/CanCan/), [Keen, source archive](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| Try every combination of your settings under a time limit. If one has no result, give the nearest one that has | [`TAX-4`](../../general/taxonomy.md#TAX-4), [`TAX-57`](../../general/taxonomy.md#TAX-57) | [Keen, source archive](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| Before you claim that nobody notices the difference, or that everybody does, let people judge puzzles without knowing who made them | [`DESIGN-18`](../../specific/game-design/README.md#DESIGN-18), [`TAX-20`](../../general/taxonomy.md#TAX-20) | [KenKen, Our Story](https://discover.kenkenpuzzle.com/about), [The New Yorker, 2020](https://www.youtube.com/watch?v=PKWcc5uHkls) |

## Open-source implementations

- `7` [Simon Tatham's Portable Puzzle Collection, source archive](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) (Simon Tatham and others, MIT licence; Developer): keen.c holds the generator and the solver of Keen, and latin.c the filling of the grid. The link always leads to the newest version.
- `5` [CanCan](https://wpm.github.io/CanCan/) (wpm; Developer): a solver and generator of KenKen puzzles, with a short description of how the cages are cut and why some puzzles are filtered out.
