# Boggle: what sixteen dice promise, and what they don't

Boggle is a word game. Sixteen dice with letters on their faces are shaken in a covered tray until they lie in a square of 4 by 4. For three minutes everybody writes down words. The letters of a word must touch each other, sideways, up and down or diagonally, and no die may be used twice in a word. Whatever two players have both found is crossed out ([Hasbro, 2005](https://instructions.hasbro.com/en-ca/instruction/boggle-game)). Allan Turoff invented the game, and Parker Brothers published it in 1972 ([Toy Tales](https://toytales.ca/boggle-from-parker-brothers-1972/)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

The dice are the whole generator. They have 96 faces, no memory and no test at the end. That makes them a good place to ask what a generator should promise. Five things make it worth a page:

- **The boards are very unequal.** Half of them have between 62 and 126 words. One in nine has fewer than 45. The board that is worth the most points has 1,045 (this page's own count, with the dice listed by [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html); the last number: [Vanderkam, 2025](https://arxiv.org/pdf/2507.02117)).
- **The dice promise less than one would think.** A roll without a single vowel is possible. The dice sold since 1987 do no better than a bag with 96 letter tiles, and the older ones do a little worse ([below](#what-the-dice-do); this page's own model, after [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html)).
- **The letters were changed in 1987, and no source says why.** The newer dice give more words ([below](#the-other-dice); [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html)).
- **The best board is known, with a proof.** Climbing had found it by 2009. The proof came in 2025 and took 23,000 hours of computing time ([below](#the-best-board); [Vanderkam, 2025](https://arxiv.org/pdf/2507.02117)).
- **Programs can test a board before they show it.** The makers of *Wordament* wrote down their rules. The makers of *Lexica* let a program look for better letters, and threw the result away again ([below](#what-programs-do-about-dull-boards); [Cahill et al., 2013](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/20130260849), [Lexica, January 2024](https://github.com/lexica/lexica/commit/96468004951a6c05f841063b65597c2d9d365981)).

**Terms.** A *board* is the 16 letters that lie on top, each in its place. *Q* stands on its die together with *u* and counts as two letters. The *older dice* are those of 1976 to 1986, the *newer dice* those from 1987 on. A *dull* board has fewer than 45 words. That limit is Lexica's, not Boggle's. A *dead* letter is one that no word on the board uses.

**A note on evidence.** The publisher's rule sheet says how to play and nothing about the letters. Nobody who made the dice is quoted in any source that we could read. What is known about the boards comes from people who counted them with programs. We counted again, with two programs of our own and the word list ENABLE, which is in the public domain ([SCOWL, Copyright](https://raw.githubusercontent.com/en-wl/wordlist/master/scowl/Copyright)). *This page's own* marks these numbers, and [the last section](#how-our-counts-were-made) says how they were made. A count of words is a count of what a computer finds. No source says how many of them people find.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Allan Turoff, Parker Brothers (now Hasbro), 1972. Sold again in a new box in 1976 (Analysis) | [Toy Tales](https://toytales.ca/boggle-from-parker-brothers-1972/), [Vanderkam, 2025](https://arxiv.org/pdf/2507.02117) |
| Generates | A square of 16 letters in which to look for words ([puzzles](../../specific/puzzles/README.md); game scenarios in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers)) | [Hasbro, 2005](https://instructions.hasbro.com/en-ca/instruction/boggle-game) |
| When | At the start of each round of three minutes | [Hasbro, 2005](https://instructions.hasbro.com/en-ca/instruction/boggle-game) |
| Seed | None on the table. Scheibelhut's program for the browser has one, which players can pass on (Developer of the program) | [Scheibelhut, About](https://scheibo.github.io/boggle/about/) |
| Approach | One random step, and no test ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes)). The programs described below test and draw again | [Hasbro, 2005](https://instructions.hasbro.com/en-ca/instruction/boggle-game), [Game.java](https://github.com/lexica/lexica/blob/ed02c52b883b0699c74a1b7437accc100bb6327c/app/src/main/java/com/serwylo/lexica/game/Game.java) |
| Size | About one in 12 of all ways to fill the 16 places with letters can be rolled. There are 5.5 × 10²¹ ways, turned and mirrored boards counted once (Analysis) | [Vanderkam, 2025](https://arxiv.org/pdf/2507.02117) |

## Adopted references

- `7` [A Computational Proof of the Highest-Scoring Boggle Board](https://arxiv.org/pdf/2507.02117) (Dan Vanderkam, June 2025; Developer of the search): how to find the best board by climbing, and how to prove it with upper limits for whole groups of boards. **Start here.**
- `6` [The Boggle cube redesign and its effect on the difficulty of Boggle](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html) (Bananagrammer, October 2013; Analysis): both sets of dice side by side, and 10,000 simulated boards with each.
- `6` [Deriving word-commonness for word-games](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/20130260849) (Jason Cahill, John Thornton and Elissa Cahill, Microsoft, US patent application 2013/0260849 A1, filed in March 2012; Developer): in paragraphs 66 to 92, how to fill a letter grid at random and which rules it may have to pass.
- `6` [Lexica, how its random boards are made](https://github.com/lexica/lexica/blob/ed02c52b883b0699c74a1b7437accc100bb6327c/assets/dictionaries/README.md) (Lexica, commit of December 2026, GPL 3; Developer): letters drawn by weights that fall with each use. The history of the project shows what was tried before.
- `5` [A Computer Analysis of Boggle](https://cs.uwaterloo.ca/~csk/publications/Papers/kaplan_2001.pdf) (Craig S. Kaplan, 2001; Analysis): a million boards of the larger game with 25 dice.
- `5` [In Defense of New Boggle](https://lukasschwab.me/blog/gen/boggle-experiments.html) (Lukas Schwab, January 2025; Analysis): which words each set of dice can spell, and how many different ones turn up in ten games.
- `5` [Some Boggle Statistics](https://www.danvk.org/wp/2007-02-11/some-boggle-statistics/index.html) (Dan Vanderkam, February 2007; Analysis): the averages of five million boards.
- `5` [Q&A: The minds behind Wordament](https://blogs.windows.com/windowsexperience/2012/03/05/qa-the-minds-behind-wordament/) (Windows Experience Blog, March 2012; Developer): why its makers leave nothing to chance.
- `5` [Procedural Generation of Word Game Boards](https://www.gamedeveloper.com/design/procedural-generation-of-word-game-boards) (Rob Targosz, April 2014; Developer): three attempts at boards for another word game, and what testers made of them.

## How it works

The steps are those of the game with 16 dice.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Somebody writes 96 letters on 16 dice.** Common letters stand on more faces than rare ones. In the newer set E has 11 faces, and J, K, X, Z and Qu have one each. This is the only step in which a person decides anything about the boards | [A share for each kind](../../general/randomness.md#SEED-54) | Analysis (the letters were copied from the dice) | [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html) |
| 2 | **The players shake the tray.** Chance decides twice: which die falls into which place, and which of its six faces lies on top | Uniform random draws | Official data (rule sheet) | [Hasbro, 2005](https://instructions.hasbro.com/en-ca/instruction/boggle-game) |
| 3 | **They look for words for three minutes.** Words have three letters or more | | Official data (rule sheet) | [Hasbro, 2005](https://instructions.hasbro.com/en-ca/instruction/boggle-game) |
| 4 | **They compare.** A word that two players have is worth nothing. The others bring 1 point for three or four letters, then 2, 3 and 5, and 11 points from eight letters on | | Official data (rule sheet) | [Hasbro, 2005](https://instructions.hasbro.com/en-ca/instruction/boggle-game) |
| 5 | **They shake again.** In a "tournament" game the first to reach a total wins, "50 points, 100 points, whatever was decided before playing". This is all that the sheet offers against a dull board: another one follows | Many draws instead of one | Official data (rule sheet) | [Hasbro, 2005](https://instructions.hasbro.com/en-ca/instruction/boggle-game) |

The sheet doesn't say what to do with a board on which nobody finds anything. It does show a sample board and says that there are "more than 70" words in it. We found 205 with ENABLE. Only one roll in 28 has as many. So whoever learns the game from the sheet learns it on an unusually rich board (this page's own count, after [Hasbro, 2005](https://instructions.hasbro.com/en-ca/instruction/boggle-game)).

## How unequal the boards are

We rolled each set of dice five million times on the computer:

| Of 100 boards | Words, newer dice | Points, newer dice | Words, older dice | Source |
| --- | --- | --- | --- | --- |
| the poorest has at most | 18 | 19 | 16 | this page's own count, after [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html) |
| the poorest 25 have at most | 62 | 77 | 57 | this page's own count, after [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html) |
| the middle one has | 90 | 120 | 83 | this page's own count, after [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html) |
| the richest 25 have at least | 126 | 182 | 116 | this page's own count, after [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html) |
| the richest has at least | 249 | 452 | 231 | this page's own count, after [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html) |
| the average is | 98.5 | 140.9 | 90.6 | this page's own count, after [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html) |
| the most that is possible | 1,158 | 3,625 | 1,158 | [hybrid-boggle, README](https://github.com/danvk/hybrid-boggle/blob/1058995d74cc4dc0b35aaa477f29bb1ecd0c721b/README.md), [Vanderkam, 2025](https://arxiv.org/pdf/2507.02117) |

- **The averages agree with others.** Vanderkam found 98.53 words and 140.97 points in five million boards in 2007, without saying with which dice. With the newer dice we get the same. The paper of 2025 has "closer to 120 points" ([Vanderkam, 2007](https://www.danvk.org/wp/2007-02-11/some-boggle-statistics/index.html), [Vanderkam, 2025](https://arxiv.org/pdf/2507.02117)). Bananagrammer has 104 words and 150 points, with another word list ([Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html)).
- **Some boards have no word at all.** That happens about once in 5,400 rolls with the newer dice (this page's own count, after [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html)). Kaplan had one such board among a million of the game with 25 dice. With a longer word list even that one had 18 points ([Kaplan, 2001](https://cs.uwaterloo.ca/~csk/publications/Papers/kaplan_2001.pdf)).
- **Luck never comes near the top.** The best of our five million rolls was worth 1,443 points with the newer dice, and 1,643 with the older ones. That is less than half of what is possible (this page's own count, after [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html)).
- **Both throws of chance matter alike.** We rolled 10,000 sets of 16 letters and laid each one out in 60 ways. About half of all the difference between boards comes from which letters lie on top, and half from where they lie (this page's own model, after [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html)).

For the people at one table this isn't unfair, because all of them look at the same board. It only makes some rounds dull.

## What the dice do

Why dice, and not a bag of letter tiles? Nobody who made them says so in a source that we could read. So we tried other ways to draw 16 letters. The first row draws from the alphabet, where every letter is equally likely. All others use the 96 letters of the newer dice.

| Way to draw | Words on average | Dull boards | No word at all | No vowel | Source |
| --- | --- | --- | --- | --- | --- |
| Any letter, all equally likely | 34.5 | 72.2% | 1 in 48 | 1 in 30 | this page's own model. It gives 41 points, [Vanderkam, 2025](https://arxiv.org/pdf/2507.02117) has about 42 |
| Each place drawn alone, from the 96 letters | 90.8 | 15.5% | 1 in 2,800 | 1 in 845 | this page's own model, after [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html) |
| A bag with 96 tiles, 16 taken out | 98.6 | 11.2% | 1 in 7,600 | 1 in 1,807 | this page's own model, after [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html) |
| **The newer dice** | **98.5** | **11.3%** | 1 in 5,400 | 1 in 1,814 | this page's own model, after [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html) |
| 200 sets of dice with the same letters put together at random | 98.6 (96.2 to 101.2) | 11.2% (9.6 to 12.5%) | 1 in 6,900 | | this page's own model, after [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html) |
| The same, with the vowels spread evenly over all dice | 97.2 | 12.3% | 1 in 3,600 | 1 in 876 | this page's own model, after [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html) |
| The same, with all vowels on six of the dice | 107.2 | 6.5% | none in 2.5 million | impossible | this page's own model, after [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html) |

Most of the work is done by the shares: how many of the 96 faces have an E, and how many a Z. They turn 34 words into 91. Dice add something to that, because a letter that has been drawn can't come from the same die again. A board with four equal letters is rarer with dice (16%) than if each place is drawn alone (26%). But a bag does the same (this page's own model, after [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html)).

What dice can do and a bag can't is to promise and to forbid. A die with nothing but vowels would always give one, but neither set has such a die. Two letters that share a die, and have no other, never meet. In the newer set F and K are such a pair, and so are B and J ([Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html)).

### Spread evenly, and boards get less even

The surprise is in the last two rows. Vowels decide much: a board with two of them is dull in half of all cases, one with six in one case out of 18 (this page's own count, after [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html)). Whoever wants every board to have enough vowels may be tempted to give every die the same number. For the number of vowels that is the worst way.

A die with two vowels shows one in a third of all throws. Sixteen such dice are sixteen separate chances, and sometimes few of them come true. A die with six vowels always shows one, and a die without any never does. They bring no chance into the total at all. There is a general law behind it. If the average stays the same, the total varies most when all chances are equal ([Tang and Tang, 2019](https://arxiv.org/pdf/1908.10024)).

The older dice come close to that worst case. Fourteen of them have exactly two vowels, one has three and one four. Of the 1,404 ways to put 35 vowels on 16 dice only two make their number less steady. It looks like a plan, though no source says that it was one. Its boards have fewer words than those of a bag with the same 96 letters, 90.6 against 93.0. We put these letters together at random 200 times, and every one of these sets gave more words than the real one. If only the vowels are spread evenly and all else is left to chance, the average is 91.6, so the vowels explain more than half of the loss. The newer dice have between none and four vowels each. They do as well as the average of 200 random sets, and that is no accident: dice that are filled by lot are on average the same as a bag (this page's own model, after [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html)).

The harm is small: with the newer letters, spreading the vowels evenly costs 1.4 words on average. The gain on the other side is larger. If all vowels stand on six dice, little more than half as many boards are dull, with the same letters. It has a price that our table doesn't show. Every board then has five or six vowels, and players will soon know it. The demo shows both with seeds in boxes: exact chances for every way to pack them, a proof with two boxes, and what certainty costs.

<div class="demo" data-demo="six-seeds-in-every-box" data-step="3" data-steps="2-6" markdown>

[Interactive demo: Six seeds in every box, steps 2 to 6](../../demos/six-seeds-in-every-box.html#step=3&steps=2-6)

</div>

## The other dice

From 1987 on, Boggle was sold with other letters on the dice ([Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html)). Two people have compared the sets, and we did it a third time:

| | Older dice | Newer dice | Source |
| --- | --- | --- | --- |
| Vowels among the 96 faces | 35 | 33 | counted from [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html) |
| Faces with T, and with H | 5 and 3 | 9 and 5 | [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html) |
| Words and points, by Bananagrammer | 93 and 128 | 104 and 150 | [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html) |
| Words and points, by us | 90.6 and 125.0 | 98.5 and 140.9 | this page's own count, after [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html) |
| Dull boards | 13.9% | 11.3% | this page's own count, after [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html) |
| Words that the dice can spell at all, of a Scrabble list | 276,339 | 14,536 fewer | [Schwab, 2025](https://lukasschwab.me/blog/gen/boggle-experiments.html) |
| The same, of the 171,094 words of ENABLE that fit the game | 170,084 | 161,361 | this page's own count, after [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html) |
| Ways to fill 16 places with letters that can be rolled | 26.6% | 8.5% | this page's own count; the second is Vanderkam's 1 in 12 ([Vanderkam, 2025](https://arxiv.org/pdf/2507.02117)) |
| Different words in ten boards | 820 | 871 | this page's own count, after [Schwab, 2025](https://lukasschwab.me/blog/gen/boggle-experiments.html) |

So the newer dice give more words from fewer possible boards. Two changes add up. With a bag of tiles in place of the dice, the newer letters bring 5.6 words more than the older ones. The rest of the 7.9 comes from the way in which the older letters are put together on their dice (this page's own model, after [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html)).

**Is that better?** The two comparisons come to opposite views. Bananagrammer likes it hard and bought an old copy ([Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html)). Schwab looks for variety, counted the different words in ten games, found both sets similar with the newer one a little ahead, and sees no reason to prefer the older ([Schwab, 2025](https://lukasschwab.me/blog/gen/boggle-experiments.html)). We get the same order.

**Why were they changed?**

| Reason that is given | By whom | What speaks for or against it | Source |
| --- | --- | --- | --- |
| To come closer to English | Bananagrammer | T and H got more faces, which fits. But A lost faces and O won one, which doesn't | [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html) |
| To make rare letters rarer and words easier to find | Bananagrammer: "It has been suggested" | There are more words. Nobody is named who wanted that | [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html) |
| To make one swear word impossible, by putting F and K on one die | Dan Lewis, as told by Schwab | Schwab doubts it. Only 1,572 of about 14,700 lost words have both letters. By our count with ENABLE it is one in ten as well | [Schwab, 2025](https://lukasschwab.me/blog/gen/boggle-experiments.html) |

All three are guesses from outside. Schwab found nothing "from the designers themselves" ([Schwab, 2025](https://lukasschwab.me/blog/gen/boggle-experiments.html)), and neither did we.

## The best board

| When | Who | What they found | Source |
| --- | --- | --- | --- |
| 1982 | Alan Frank and a partner, in the magazine Word Ways | A board with 2,047 points and 769 words, called the highest-scoring one | [Vanderkam, April 2025](https://www.danvk.org/2025/04/23/boggle-solved.html) |
| 2009 | Dan Vanderkam, by simulated annealing | The board with 3,625 points. Five years later: "I haven't been able to prove it" | [Vanderkam, 2009](https://www.danvk.org/wp/2009-02-19/sky-high-boggle-scores-with-simulated-annealing/index.html), [Vanderkam, 2014](https://www.danvk.org/wp/2014-01-25/what-up-with-boggle/index.html) |
| 2025 | Dan Vanderkam, by complete search | The proof: no board has more points with the word list ENABLE2K | [Vanderkam, 2025](https://arxiv.org/pdf/2507.02117) |
| by December 2026 | The same | The board with the most words, 1,158, is proved as well. It isn't the same board | [hybrid-boggle, README](https://github.com/danvk/hybrid-boggle/blob/1058995d74cc4dc0b35aaa477f29bb1ecd0c721b/README.md) |

Read row by row, the letters of the best board are PERS, LATG, SINE, TERS. It is full of endings such as -ING, -ER, -ED and -S. Both sets of dice can show it ([Vanderkam, April 2025](https://www.danvk.org/2025/04/23/boggle-solved.html)). The chance is about 1 in 7 × 10¹⁸ with the newer dice and 1 in 3 × 10¹⁹ with the older ones (this page's own count, close to [Vanderkam's estimate](https://www.danvk.org/2025/04/23/boggle-solved.html) of 1 in 10¹⁹).

**How it was found.** Change one letter or swap two, and keep what scores more. Vanderkam keeps the best 500 boards at a time and looks at all boards that are one change away. In 95 of 100 runs this ends at the same board ([Vanderkam, 2025](https://arxiv.org/pdf/2507.02117)). The number of boards that are kept matters much. We ran the same climb with smaller pools:

| Boards kept at a time | Runs | Boards tested in each run | Result of the middle run | Runs that end at the best board | Source |
| --- | --- | --- | --- | --- | --- |
| 1 | 300 | 8,400 | 2,672 points | 2 | this page's own model, after [Vanderkam, 2025](https://arxiv.org/pdf/2507.02117) |
| 10 | 40 | 79,000 | 3,488 points | 4 | this page's own model, after [Vanderkam, 2025](https://arxiv.org/pdf/2507.02117) |
| 50 | 40 | 369,000 | 3,625 points | 21 | this page's own model, after [Vanderkam, 2025](https://arxiv.org/pdf/2507.02117) |
| 500 | 100 | | | 95 | [Vanderkam, 2025](https://arxiv.org/pdf/2507.02117) |

The demo shows the whole way with everyday words of our own: how a program finds all words of a board at once, how a climb with a single board gets stuck, and how Vanderkam's method of 2009, simulated annealing, gets away again by sometimes keeping a poorer board. It counts words instead of points. In our runs annealing was no better than climbing again from new rolls with as many tries.

<div class="demo" data-demo="sixteen-dice-full-of-words" data-step="8" data-steps="2-8" markdown>

[Interactive demo: Sixteen dice full of words, steps 2 to 8](../../demos/sixteen-dice-full-of-words.html#step=8&steps=2-8)

</div>

**How it was proved.** Testing one board after the other would take about 900 million years. So the letters are sorted into two or three groups, and each place gets a group instead of a letter. That leaves about a million classes of boards. For each class the program works out a limit that no board in it can pass. If the limit is below 3,500 points, all boards of the class are done with. If not, one place is split up into its letters, and the program looks again. At the end 32 boards with 3,500 points or more were left. Climbing had found every one of them before. The run with ENABLE2K took 23,000 hours of computing time ([Vanderkam, 2025](https://arxiv.org/pdf/2507.02117)). On boards small enough for testing every one, the method gives the same best boards ([Vanderkam, April 2025](https://www.danvk.org/2025/04/23/boggle-solved.html)).

**Why climbing works here.** Vanderkam's answer is that boards that differ in one letter have similar scores, so the best board stands among other good ones. "There's nowhere for a great board to 'hide'" ([Vanderkam, 2025](https://arxiv.org/pdf/2507.02117)). We looked at the 512 boards that are one change away from the best. The best of them has 3,488 points, 96% of the summit (this page's own count, after [Vanderkam, 2025](https://arxiv.org/pdf/2507.02117)). The hardest puzzle of [Rush Hour](../rush-hour/README.md#what-a-climb-misses) is a contrast. There every neighbour is far below the summit, and our climbs never found it.

It also depends on the score. Let the points double with each letter, and one long word can make up a third of the total. Then climbing fails: 50 runs got no further than 28,542 points, while a search through all boards with a word of 17 letters found one with 44,726 ([Vanderkam, 2025](https://arxiv.org/pdf/2507.02117)).

Another word list has another best board, and for the larger games of 5 by 5 and 6 by 6 none is proved ([Vanderkam, 2025](https://arxiv.org/pdf/2507.02117)).

## What programs do about dull boards

A program knows all words before the players see the board. So it can do what dice can't, and refuse a board.

| Game | Where the letters come from | What is tested | Source |
| --- | --- | --- | --- |
| **Scheibelhut's Boggle**, for the browser | The real dice, as a choice of three sets | Nothing. The seed, the dice, the word list and the shortest word allowed are in a code that players can share (Developer) | [Scheibelhut, About](https://scheibo.github.io/boggle/about/), [game.ts](https://github.com/scheibo/boggle/blob/ae9cef375f9f3d0be1f8ba03c0d93732fdb43b33/src/game.ts) |
| **Lexica**, for Android, tested since 2020 | Weights for each letter, which fall with each use | Fewer than 45 words: draw again, five times at most, and keep the best (Developer) | [Lexica, dictionaries/README](https://github.com/lexica/lexica/blob/ed02c52b883b0699c74a1b7437accc100bb6327c/assets/dictionaries/README.md), [Game.java](https://github.com/lexica/lexica/blob/ed02c52b883b0699c74a1b7437accc100bb6327c/app/src/main/java/com/serwylo/lexica/game/Game.java) |
| **Wordament**, for Windows Phone, 2011 | "Made by machine" | About 25 rules. Every letter must be used at least three times, apart from boards with a theme, and there must be over 100 common words (Developer, as told in 2012) | [Wordament, 2012](https://blogs.windows.com/windowsexperience/2012/03/05/qa-the-minds-behind-wordament/) |
| **Word Portal**, 2014, with 25 letters and rules of its own | At first by the frequency of letters in English. In the end from a common word ending and common words around it | At least 200 words, one of them with nine letters or more. The best boards were then chosen by hand (Developer) | [Targosz, 2014](https://www.gamedeveloper.com/design/procedural-generation-of-word-game-boards) |

### Lexica: a search that found the same words

Lexica took over fixed weights from an older game, Lexic, without a way to make new ones ([Lexica, dictionaries/README](https://github.com/lexica/lexica/blob/ed02c52b883b0699c74a1b7437accc100bb6327c/assets/dictionaries/README.md)). In 2018 Peter Serwylo let a genetic algorithm look for better ones. It bred tables of weights, drew 100 boards with each, and preferred tables with many words and little spread ([GeneticAlgorithm.java](https://github.com/lexica/lexica/blob/b7b1ccdd4bb99167bf9c0b7430c5bca62b9d9268/libraries/language-analysis/src/main/java/com/serwylo/lexica/language/GeneticAlgorithm.java)). American English got a table with 163 words on average ([Lexica, April 2018](https://github.com/lexica/lexica/commit/5503e93bc2940126d690d7772fea6d0bc03fe426)).

Then Sjoerd Langkemper counted how many Dutch words hold each letter and used these numbers instead. The searched table "favoured a subset of letters, resulting in finding the same words in each game" ([Lexica, December 2021](https://github.com/lexica/lexica/commit/a208ca2f58097b43cf3c593f9b3f8abc3fdb06a7)). In French the letter F "never seemed to show up". The new weights "generate less words per board, but hopefully a better selection" ([Lexica, January 2024](https://github.com/lexica/lexica/commit/097e0a181a44d8dba0a529a37c8cc7a12a4212a5)). A day later Serwylo removed the search: "Not sure why I ever did this instead of just using letter frequencies" ([Lexica, January 2024](https://github.com/lexica/lexica/commit/96468004951a6c05f841063b65597c2d9d365981)).

The searched table for American English is still in use ([letters_en_us.txt](https://github.com/lexica/lexica/blob/ed02c52b883b0699c74a1b7437accc100bb6327c/app/src/main/res/raw/letters_en_us.txt)). So we could test what Langkemper says on another language:

| Letters | Words on average | Dull boards | Boards with a C, with an M | Words that two boards share | Source |
| --- | --- | --- | --- | --- | --- |
| Found by the search | 168.0 | 0.6% | 3%, 3% | 11.9 | this page's own model, after [letters_en_us.txt](https://github.com/lexica/lexica/blob/ed02c52b883b0699c74a1b7437accc100bb6327c/app/src/main/res/raw/letters_en_us.txt) |
| Counted in ENABLE, as Lexica counts now | 130.5 | 3.7% | 65%, 56% | 4.2 | this page's own model, after [FrequencyCounter.kt](https://github.com/lexica/lexica/blob/ed02c52b883b0699c74a1b7437accc100bb6327c/libraries/language-analysis/src/main/java/com/serwylo/lexica/language/FrequencyCounter.kt) |
| Boggle, newer dice | 98.5 | 11.3% | 31%, 31% | 3.1 | this page's own model, after [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html) |

Langkemper's observation holds for English, too. The search got what it was asked for, more words and few dull boards. It paid with two letters that hardly ever appear, while Z lies on 22% of its boards. Nobody had asked it to look at that. Two of its boards share almost three times as many words as two boards with counted letters. More words on each board explain only a part of this. If we refuse all boards with fewer than 100 words, the counted letters give 159 on average, and two boards still share only 6.1 (this page's own model, after [FrequencyCounter.kt](https://github.com/lexica/lexica/blob/ed02c52b883b0699c74a1b7437accc100bb6327c/libraries/language-analysis/src/main/java/com/serwylo/lexica/language/FrequencyCounter.kt)).

The table also shows that Boggle's dice are far from the most words that a choice of letters can give. Letters counted in a word list give a third more.

### Wordament: rules for one board, and rules between boards

In Wordament everybody in the world plays the same board at the same time, for two minutes. "We build and curate all of our boards, so there's no randomness," said Jason Cahill in 2012. "They're made by machine with a heavy duty set of rules" ([Wordament, 2012](https://blogs.windows.com/windowsexperience/2012/03/05/qa-the-minds-behind-wordament/)). A patent application by Jason Cahill, John Thornton and Elissa Cahill, filed in the same month, describes such a machine. It draws letters at random from a pool, tests the board and rejects what fails. The application gives its rules as examples and doesn't name the game ([Cahill et al., 2013](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/20130260849)). We tried some of them on a million boards from the newer dice:

| Rule | Example in the application | Boggle boards that pass | Source |
| --- | --- | --- | --- |
| Enough words | at least 100 | 42.6% | [Cahill et al., 2013](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/20130260849), paragraph 82; this page's own count |
| Not too many words | at most 300 | 99.8% | [Cahill et al., 2013](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/20130260849), paragraph 82; this page's own count |
| Every letter is of use | in three words or more | 37.3% | [Cahill et al., 2013](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/20130260849), paragraph 78; this page's own count |
| All three together | | 24.7% | this page's own count, after [Cahill et al., 2013](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/20130260849) |
| Little in common with the board before | at most 10 shared words | 93.4% | [Cahill et al., 2013](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/20130260849), paragraph 87; this page's own count |

- **The strictest rule is about single letters.** In 40% of all rolls there is at least one dead letter, which no word uses (this page's own count, after [Cahill et al., 2013](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/20130260849)). A count of words for the whole board doesn't show that.
- **Some rules look at other boards.** A new board may be compared with those that came just before, and wait or go if they share too much. The rule is there "to limit repetition among game interfaces and to increase variety" ([Cahill et al., 2013](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/20130260849), paragraph 86). A filter for rich boards makes this more necessary. With at least 100 words on each, two Boggle boards share 6.4 words on average instead of 3.1 (this page's own model, after [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html)).
- **Only known words count.** The first version didn't tell common words from obscure ones. "If you see a list of words that you don't recognize, and you didn't find, you're kind of like, 'What is this game?'" ([Wordament, 2012](https://blogs.windows.com/windowsexperience/2012/03/05/qa-the-minds-behind-wordament/)). Our counts use all words of ENABLE, so they are kinder to a board than Wordament's rules.

### Word Portal: a full list isn't an easy board

Rob Targosz's word game started with letters drawn by their frequency in English, and rejected boards with fewer than 200 words from a list of 5,000 common ones. Testers still found some boards too hard. A second generator built the boards around common words. That was no better, and players "rarely found the first word added to the board". Boards made by hand did better, together with a change of the rules that left the letters in place. The final generator came from advice by Jason Cahill of Wordament: look at what you do when you make your best boards by hand, and write that down as code ([Targosz, 2014](https://www.gamedeveloper.com/design/procedural-generation-of-word-game-boards)).

## What the sources don't say

- Who chose the letters, by which method, and who changed them. The rule sheet of 2005 is silent on it ([Hasbro, 2005](https://instructions.hasbro.com/en-ca/instruction/boggle-game)), and so is everybody who compared the dice ([Schwab, 2025](https://lukasschwab.me/blog/gen/boggle-experiments.html)).
- How the letters were first shared out in 1972. The older set is dated to 1976 to 1986 ([Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html)).
- Which boards organised competitions use. The only "tournament" in our sources is the game to 50 or 100 points on the rule sheet ([Hasbro, 2005](https://instructions.hasbro.com/en-ca/instruction/boggle-game)).
- How the licensed Boggle programs for phones and computers make their boards. We found no account by their makers. The four games above are relatives or clones ([Scheibelhut, About](https://scheibo.github.io/boggle/about/)).
- How many words people find, and from which number on they call a board good. Lexica asks for 45, Cahill for 100, Targosz for 200. Only Targosz says where the number is from: "not sure where 200 came from, it just seemed like a reasonable cut-off" ([Targosz, 2014](https://www.gamedeveloper.com/design/procedural-generation-of-word-game-boards)).

## Versions

| When | What changed for the boards | Source |
| --- | --- | --- |
| 1970 | Turoff offers the game to Parker Brothers as Find-A-Word. They decline | [Toy Tales](https://toytales.ca/boggle-from-parker-brothers-1972/) |
| 1972 | Parker Brothers publishes it as Boggle, with 16 dice | [Toy Tales](https://toytales.ca/boggle-from-parker-brothers-1972/) |
| 1976 | Sold again in a new box. The older dice are known from these years | [Toy Tales](https://toytales.ca/boggle-from-parker-brothers-1972/), [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html) |
| 1987 | The game with 16 dice gets other letters | [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html) |
| by 2001 | A larger game has 25 dice, and words need four letters | [Kaplan, 2001](https://cs.uwaterloo.ca/~csk/publications/Papers/kaplan_2001.pdf) |
| 2011, 2012 | Wordament. Patent application for its kind of board test | [Wordament, 2012](https://blogs.windows.com/windowsexperience/2012/03/05/qa-the-minds-behind-wordament/), [Cahill et al., 2013](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/20130260849) |
| 2018 to 2024 | Lexica searches for letter weights, then goes back to counting | [Lexica, April 2018](https://github.com/lexica/lexica/commit/5503e93bc2940126d690d7772fea6d0bc03fe426), [Lexica, January 2024](https://github.com/lexica/lexica/commit/96468004951a6c05f841063b65597c2d9d365981) |
| 2025 | The best board is proved | [Vanderkam, 2025](https://arxiv.org/pdf/2507.02117) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Say what your draw promises, and work out how often it breaks the promise. Dice look as if they make sure of vowels, and don't | [`SEED-47`](../../general/randomness.md#SEED-47), [`SEED-54`](../../general/randomness.md#SEED-54) | [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html) |
| To keep a total steady, put what you count together on a few dice. If every die has the same chance, the total varies most | [`SEED-56`](../../general/randomness.md#SEED-56) | [Tang and Tang, 2019](https://arxiv.org/pdf/1908.10024), [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html) |
| Draw without putting back if repeats are what makes results dull. A bag does as well here as dice | [`SEED-14`](../../general/randomness.md#SEED-14) | [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html) |
| Improve what you draw from before you make the test stricter | [`TAX-44`](../../general/taxonomy.md#TAX-44) | [Targosz, 2014](https://www.gamedeveloper.com/design/procedural-generation-of-word-game-boards) |
| Limit the tries, and keep the best one that you had | [`TAX-4`](../../general/taxonomy.md#TAX-4) | [Lexica, September 2020](https://github.com/lexica/lexica/commit/80e19a229145d75a6dc629c6462e780f66af9f0a) |
| If a program looks for settings that score well, measure how alike the results have become. A high average can hide it | [`TAX-71`](../../general/taxonomy.md#TAX-71), [`TAX-7`](../../general/taxonomy.md#TAX-7) | [Lexica, December 2021](https://github.com/lexica/lexica/commit/a208ca2f58097b43cf3c593f9b3f8abc3fdb06a7) |
| If results come one after another, compare each new one with the last few | [`SEED-55`](../../general/randomness.md#SEED-55) | [Cahill et al., 2013](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/20130260849) |
| Test the parts, too. A rich board can have a letter that is of no use | [`PUZZ-5`](../../specific/puzzles/README.md#PUZZ-5) | [Wordament, 2012](https://blogs.windows.com/windowsexperience/2012/03/05/qa-the-minds-behind-wordament/) |
| Judge a board by the words that players know, and accept all others | [`PUZZ-46`](../../specific/puzzles/README.md#PUZZ-46) | [Wordament, 2012](https://blogs.windows.com/windowsexperience/2012/03/05/qa-the-minds-behind-wordament/) |
| Climbing finds the top if neighbours score alike. Keep many candidates, and don't take the best you have for the best there is | [`SBS-2`](../../general/search-based.md#SBS-2), [`SBS-21`](../../general/search-based.md#SBS-21), [`SBS-35`](../../general/search-based.md#SBS-35) | [Vanderkam, 2025](https://arxiv.org/pdf/2507.02117) |

## How our counts were made

- **Words.** ENABLE2K has 173,528 entries. We took those with 3 to 17 letters in which every Q is followed by U and that fit on 16 dice, which leaves 171,094. The list is part of [hybrid-boggle](https://github.com/danvk/hybrid-boggle/blob/1058995d74cc4dc0b35aaa477f29bb1ecd0c721b/wordlists/README.md). The points are those of the [rule sheet](https://instructions.hasbro.com/en-ca/instruction/boggle-game).
- **A check.** Both of our programs give the best board 1,045 words and 3,625 points, the board with the most words 1,158, and the boards with the longest words 2,149 and 1,391 points, as [Vanderkam](https://github.com/danvk/hybrid-boggle/blob/1058995d74cc4dc0b35aaa477f29bb1ecd0c721b/README.md) does.
- **The two programs.** The first goes through a tree of all words, letter by letter. The second takes each word and looks for it on the board, which is how [Kaplan, 2001](https://cs.uwaterloo.ca/~csk/publications/Papers/kaplan_2001.pdf) did it. It was written apart, in another language and with other random numbers. It repeated eight ways of drawing with 200,000 boards each. Seven averages agree to 0.2 words. The eighth way, with the vowels on six dice, used an arrangement of its own, and its average lies within the range of the first program. A third small program repeated the count of the words that each set can spell, and the odds of the best board.
- **The dice** are the two lists of [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html). Scheibelhut's program has [the same](https://github.com/scheibo/boggle/blob/ae9cef375f9f3d0be1f8ba03c0d93732fdb43b33/src/game.ts). Vanderkam's code lists [two of the newer dice differently](https://github.com/danvk/hybrid-boggle/blob/1058995d74cc4dc0b35aaa477f29bb1ecd0c721b/boggle/dice.py), by one letter each. With that list the average is 1.1 words higher.
- **Vowels** are A, E, I, O and U. Qu doesn't count as one, nor does Y. The chances of a board without vowels are worked out exactly for the dice, the bag and the single draws (after [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html)).
- **Numbers of boards.** Five million for each set of dice, two million for each other way of drawing, 50,000 for each of the random sets of dice, 200,000 for the words that boards share. The averages of the large runs are good to 0.1 words (after [Bananagrammer, 2013](https://www.bananagrammer.com/2013/10/the-boggle-cube-redesign-and-its-effect.html)).
- **Another word list** moves the numbers, not the order. With YAWL, which is longer and also in the public domain, the newer dice have 130.3 words and the older 119.3 ([YAWL](https://raw.githubusercontent.com/elasticdog/yawl/master/README.md)).

## Open-source implementations

- `6` [hybrid-boggle](https://github.com/danvk/hybrid-boggle/blob/1058995d74cc4dc0b35aaa477f29bb1ecd0c721b/README.md) (Dan Vanderkam, C++ and Python, Apache 2.0): solver, climber and the complete search, with word lists and results.
- `5` [Lexica](https://github.com/lexica/lexica/blob/ed02c52b883b0699c74a1b7437accc100bb6327c/README.md) (Kotlin and Java, GPL 3): a word game for Android in many languages. Its history is as useful as its code.
- `4` [scheibo/boggle](https://github.com/scheibo/boggle/blob/ae9cef375f9f3d0be1f8ba03c0d93732fdb43b33/README.md) (Kirk Scheibelhut, TypeScript, MIT): rolls the real dice from a seed.

This repository's demo [A die or a bag](../../demos/die-or-bag.html) shows the difference between drawing alone and drawing from a bag, step by step, on a smaller example.
