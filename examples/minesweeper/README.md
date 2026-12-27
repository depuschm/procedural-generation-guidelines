# Minesweeper: random mines and a fair chance

Minesweeper is a puzzle for one player on a computer. A grid of covered cells hides a known number of mines. Opening a safe cell shows how many of its eight neighbours are mines. The player has to open every safe cell without hitting a mine. Robert Donner wrote the Windows version in 1990, after a game by Curt Johnson ([Moore, interview, 2024](https://www.hey.gg/blog/minesweepergame)). Simon Tatham's Mines is a free version of the same game with a promise: no board ever needs a guess ([Tatham, Mines, manual](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/mines.html)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

The generator seems trivial. Put mines into random cells and count the neighbours. But three things can go wrong. The first click can end the game. The same board can come back. And a player who makes no mistake can still lose, because two cells look alike and one of them is a mine. Each fault has a history, and each repair leaves marks of its own:

- **The boards came back.** On two of the three levels of the old Windows game the boards ran in rings. On Intermediate players found just over 24,000 boards ([Moore, interview, 2024](https://www.hey.gg/blog/minesweepergame)), where about 10^47 are possible. We rebuilt the rings from a plain loop and a public random number generator. They have 12,096 and 12,064 boards, and the most famous board lies in one of them ([below](#the-boards-that-came-back); this page's own model).
- **A list of records found the fault.** It came out when players sent in pictures of their best games, and two pictures showed the same board ([Moore, interview, 2024](https://www.hey.gg/blog/minesweepergame)).
- **A safe first click isn't a fair start.** If only the clicked cell is safe, 2 to 5% of Expert boards can be won without a guess. If its neighbours are safe too, it's 10 to 16% ([below](#the-first-click); this page's own count, close to [MinesweeperHQ, 2026](https://minesweeperhq.com/minesweeper-odds/)).
- **The mine that was moved out of the way made a bad corner.** After a first click on a mine, Windows put the mine into the top left corner ([Bright, Bugs & Oddities](https://www.curtisbright.com/msx/v0/minesweeperbugs.html)). On Expert this raises the chance of a mine there from 21% to 37% ([below](#the-first-click); this page's own calculation).
- **"Needs no guess" depends on who solves it.** For the same Expert boards, published counts say 4.5%, 10%, 11.5%, 14% and 16%. Most of the difference is one question: does the solver use the number of mines that are left? ([below](#five-answers-to-one-question); this page's own comparison, with [MinesweeperHQ](https://minesweeperhq.com/minesweeper-odds/) and [Kunz, 2024](https://doc.neuro.tu-berlin.de/bachelor/2024-BA-BenediktKunz.pdf))
- **A board without guessing is cheap at the usual sizes.** Throw boards away, and about seven tries give one for Expert. Or mend one board and move two or three of its 99 mines. Only on crowded boards the way matters, because mended boards come out easier ([below](#boards-without-guessing); this page's own model, after [mines.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) and [Kunz, 2024](https://doc.neuro.tu-berlin.de/bachelor/2024-BA-BenediktKunz.pdf)).
- **Players don't agree that luck should go.** Some call it a bug. Others find a board without it "sterile" ([below](#what-players-think); [Hacker News, 2025](https://news.ycombinator.com/item?id=44480852)).

**Terms.** *Beginner* has 10 mines on 8 by 8 cells, or on 9 by 9 since Windows XP. *Intermediate* has 40 on 16 by 16, *Expert* 99 on 30 by 16 ([Moore, interview, 2024](https://www.hey.gg/blog/minesweepergame), [Minesweeper Board Museum](https://mzrg.com/js/mbm/)). An *opening* is a patch of cells with no mine beside them. A click anywhere in it opens all of it with its border. A *ring* is a row of boards that comes back to its start. Players say cycle. The *clicks* of a board are the smallest number of left clicks that win it without flags. Players call this number 3BV ([Minesweeper Board Museum](https://mzrg.com/js/mbm/)). A *guess* is a click when no covered cell can be proved safe.

**A note on evidence.** Tatham explains Mines himself, in a post, a manual and public source code. For the Windows game we found no word by Microsoft on how the mines are placed. What is known comes from players: from Damien Moore, who has kept the ranking list since 2000, and from Curtis Bright, whose copy of the game, Minesweeper X, dates from 2003. We didn't open the program, and we cite nobody who prints its code. The shares of boards without a guess come from a thesis, two papers and four websites with games of their own. Numbers marked as this page's *own* are explained [at the end](#how-our-counts-were-made).

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Windows Minesweeper: Robert Donner and Curt Johnson, Microsoft, 1990. Mines: Simon Tatham, in the Portable Puzzle Collection (MIT licence), read here in version 20261129 (Developer) | [PC Gamer on Orland's book](https://www.pcgamer.com/that-time-bill-gates-got-so-obsessed-with-minesweeper-high-scores-that-microsoft-staff-had-to-conjure-up-one-he-couldnt-beat/), [Bright](https://www.curtisbright.com/msx/v0/minesweeper.html), [Tatham, source archive](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| Generates | The places of the mines on a grid. The numbers follow from them ([puzzles](../../specific/puzzles/README.md); game scenarios in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers)) | [Tatham, Mines, manual](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/mines.html) |
| When | Windows: before the first click, as the moved mine shows (Analysis). Mines: at the first click, because it depends on this cell whether the board can be solved (Developer) | [Bright](https://www.curtisbright.com/msx/v0/minesweeperbugs.html), [Tatham, 2019](https://www.chiark.greenend.org.uk/~sgtatham/quasiblog/mines-solver/) |
| Seed | Windows: one that the player never sees. Odd and even seeds lead to different boards (Analysis). Mines: a number of 15 digits that players can share, together with the cell of the first click (Developer) | [Moore, interview, 2024](https://www.hey.gg/blog/minesweepergame), [Tatham, midend.c and mines.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| Approach | Windows: place and never test. Mines: test with a solver and mend ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes)) | [Bright](https://www.curtisbright.com/msx/v0/minesweeperbugs.html), [Tatham, 2019](https://www.chiark.greenend.org.uk/~sgtatham/quasiblog/mines-solver/) |

## Adopted references

- `7` [Writing a soluble-grid generator for Mines](https://www.chiark.greenend.org.uk/~sgtatham/quasiblog/mines-solver/) (Simon Tatham, August 2019; Developer): why no rule on forbidden patterns, how a solver and a program that moves mines take turns, and how far the density can go. **Start here.**
- `7` [Simon Tatham's Portable Puzzle Collection, source archive](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) (file `mines.c`, version 20261129, MIT licence; Developer): the whole generator, with comments on what it does badly.
- `6` [A Boom of Nostalgia With minesweepergame.com](https://www.hey.gg/blog/minesweepergame) (interview with Damien Moore, Hey, Good Game, April 2024; Analysis): how players discovered that boards repeat, and what it did to the game, by the keeper of the world ranking.
- `6` [Approaches to creating solvable Minesweeper instances](https://doc.neuro.tu-berlin.de/bachelor/2024-BA-BenediktKunz.pdf) (Benedikt Simon Kunz, bachelor's thesis, TU Berlin, 2024; Developer): two ways to make boards without a guess, with times, tries and pictures of how the share falls with density and size.
- `6` [A Phase Transition in Minesweeper](https://arxiv.org/abs/2008.04116) (Ross Dempsey and Charles Guinn, 2020; Analysis): above a certain density logic hardly gets anywhere, and the hardest deductions lie at the edge.
- `6` [Phase transition for Minesweeper](https://arxiv.org/abs/2506.01634) (Baptiste Louf, 2025; Analysis): a proof that on a large enough board of any fixed density a guess is as good as certain.
- `5` [Minesweeper Bugs & Oddities](https://www.curtisbright.com/msx/v0/minesweeperbugs.html) (Curtis Bright, archived beside a program of January 2004; Analysis): the moved mine and its corner, repeated boards, and other faults that a careful player found.
- `5` [Is Minesweeper Luck? Guess & Win Odds Data](https://minesweeperhq.com/minesweeper-odds/) (MinesweeperHQ, December 2026; Analysis): 1.7 million simulated games by the first click and the level, with data to download (CC BY 4.0).
- `5` [Minesweeper by the Numbers](https://play-minesweeper.games/stats/) (Play Minesweeper, October 2026; Analysis): 12 million boards, two rules for the first click, and how the clicks of a board spread (CC BY 4.0).
- `5` [KDE, Bug 92095: intelligent startup, no need for random clicking](https://bugs.kde.org/show_bug.cgi?id=92095) (Oswald Buddenhagen and Dmitry Suzdalev, 2004 to 2008; Developer): a developer refuses a request as too easy, builds it, and changes their mind.
- `4` [Minesweeper and Random Number Generation](https://xona.com/2004/07/27b.html) (Jason Doucette, July 2004; Analysis): four screenshots of one board, and an explanation that, by our model, misses the point.

## How it works: the Windows game

These steps come from outside. Players watched the game and worked out what it does. We found no account by its makers. Step 1 is our own reading, and the next section says how well it fits.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Draw a column and a row** for each mine from one random number generator that goes on from game to game. If the cell has a mine already, draw again | [A simple generator with one number of memory](../../general/randomness.md) | This page's model, after what players found | [Moore, interview, 2024](https://www.hey.gg/blog/minesweepergame), [Board Museum, The Dreamboard](https://mzrg.com/js/mbm/dreamboard.html) |
| 2 | **Start.** The board exists before the first click, and nothing tests it. No source describes a test | No test | Analysis | [Bright, Bugs & Oddities](https://www.curtisbright.com/msx/v0/minesweeperbugs.html) |
| 3 | **If the first click hits a mine, move this mine** to the top left corner. If the corner is taken, try the next cell in the row, and so on | A repair at the first move | Analysis | [Bright, Bugs & Oddities](https://www.curtisbright.com/msx/v0/minesweeperbugs.html) |
| 4 | **Count the neighbours** and open the patch if the number is 0 | Flood fill | Analysis | [Berry, 2012](https://datagenetics.com/blog/june12012/) |

Step 3 isn't in every Windows version. Nick Berry writes that the version in Windows 7, which came from another company, "has different starting logic" ([Berry, 2012](https://datagenetics.com/blog/june12012/)). We found no source by Microsoft that says how it works.

## The boards that came back

Damien Moore opened a ranking list for fast games in April 2000. Soon players had to send screenshots. A player from Germany set a record of 15 seconds on Intermediate, and a player from Denmark wrote that they had played the same board some months before. A few months later the German player beat the record, again on this board ([Moore, interview, 2024](https://www.hey.gg/blog/minesweepergame)). Others had it, too. Jason Doucette showed four screenshots of it in 2004, with 12, 15, 18 and 20 seconds ([Doucette, 2004](https://xona.com/2004/07/27b.html)). It got a name, the Dreamboard, because it's so easy.

What the players then worked out, as Moore tells it: on Beginner and Intermediate the boards run in rings. Intermediate has two rings of about 12,000 boards. One belongs to odd seeds and the other to even ones. Each ring is made of eight smaller parts of about 1,500 boards ([Moore, interview, 2024](https://www.hey.gg/blog/minesweepergame)). The Minesweeper Board Museum shows seven more boards that are the Dreamboard, shifted ([The Dreamboard](https://mzrg.com/js/mbm/dreamboard.html)).

### Why it happens

No source that we could read explains it fully, so we tried the simplest loop that we could think of. It takes the random numbers of the C library of Microsoft's compilers, whose two constants are public ([pysol_cards, random.py](https://raw.githubusercontent.com/shlomif/pysol_cards/9355e1e2bd3228e2a76b292c301493a1dfdea77c/code/pysol_cards/random.py)). It uses one number for the column and the next for the row, each time as the remainder by the width or the height. Nothing in it is tuned. The result:

| Board | Boards that are possible | Boards in the two rings, even and odd seeds | Source |
| --- | --- | --- | --- |
| Beginner, 8 by 8, 10 mines | 151,473,214,816 | 24,320 and 24,304 | [Bright](https://www.curtisbright.com/msx/v0/minesweeperbugs.html) for the first number; this page's own model |
| Intermediate, 16 by 16, 40 mines | about 1.05 × 10^47 | 12,096 and 12,064 | [Bright](https://www.curtisbright.com/msx/v0/minesweeperbugs.html) for the first number; this page's own model |
| Beginner since Windows XP, 9 by 9, 10 mines | about 1.88 × 10^12 | 101,266,740 and 101,264,864 | [Moore](https://www.hey.gg/blog/minesweepergame) for the size; this page's own model |
| Expert, 30 by 16, 99 mines | about 5.6 × 10^104 | 9,697,175 and 9,696,077 | [Bright](https://www.curtisbright.com/msx/v0/minesweeperbugs.html) for the first number; this page's own model |

This fits all that Moore tells. There are two rings, one for odd and one for even seeds. Together they have 24,160 boards on Intermediate, "just over 24,000". Expert has rings too, but they're so long that nobody can notice. And it fits exactly. The Board Museum offers the Dreamboard and its seven shifted copies as files. All eight are in the ring for even seeds, mine for mine, and each is 1,512 boards after the one before ([The Dreamboard](https://mzrg.com/js/mbm/dreamboard.html); this page's own check).

The reason lies in the remainder. A generator of this simple kind remembers one number. In binary, the lowest digits of this number repeat much sooner than the rest. The remainder by 16 looks only at such low digits. So after 524,288 pairs of draws every column and row comes again in the same order. A board uses about 43 pairs. That leaves room for some 12,100 boards. After an eighth of the way the draws come once more, but ten columns and two rows further on. This is why the Dreamboard has shifted copies. What leaves the board on one side comes in on the other.

The demo shows the same with molehills on a lawn and a number of six digits, small enough to count every start. You can turn the ring by hand, and move a later night until it covers an earlier one.

<div class="demo" data-demo="a-garden-that-comes-back" data-step="5" data-steps="3-7" markdown>

[Interactive demo: A garden that comes back, steps 3 to 7](../../demos/a-garden-that-comes-back.html#step=5&steps=3-7)

</div>

The remainder by 30 or by 9 depends on the high digits as well. That is all that saved Expert. And it saved it only in part. Its 16 rows, and whether a column is odd or even, still come in the same order after 524,288 pairs, which is about 4,700 boards. The same loop with the high digits instead of the low ones, a change in one line, gives rings of 24.7 million boards on Intermediate (this page's own model).

Doucette's explanation of 2004 shows how easy it is to look at the wrong place. The author tested the generator of a Microsoft compiler, found 2,147,483,648 different seeds, and supposed that there are as many boards. "The real problem is the seed", says the article. Of the generator: "It is good enough" ([Doucette, 2004](https://xona.com/2004/07/27b.html)). By our model it's the other way round. There are plenty of seeds. But whatever the seed, the boards run into the same two rings after 97 games on average, and never leave them. A new seed for every game wouldn't have helped either. The low digits allow 1,048,576 starts and 885,448 different boards, so by chance alone half of the players would see a board again within some 1,030 games. In sessions of 100 it takes about 2,200 (this page's own model).

### What it means for players

| Question | Answer of our model for Intermediate | Source |
| --- | --- | --- |
| When does a session reach a ring? | After 97 games on average, 418 at most | this page's own model, after [Moore, 2024](https://www.hey.gg/blog/minesweepergame) |
| How soon does one player see a board again? | In sessions of 100 games: after about 2,200 games (half of the players sooner, half later). With truly random boards: practically never | this page's own model, after [Moore, 2024](https://www.hey.gg/blog/minesweepergame) |
| How soon have two players seen the same board? | After about 1,500 games each | this page's own model, after [Moore, 2024](https://www.hey.gg/blog/minesweepergame) |
| Two players keep only their easiest board of 50,000 games, in sessions of 500. Is it the same one? | In about one pair of five | this page's own model, after [Doucette, 2004](https://xona.com/2004/07/27b.html) |
| How often does the Dreamboard come? | About once in 24,000 games of a long session. In every second session it can't come at all, because it's only in the ring for even seeds | this page's own model, after [The Dreamboard](https://mzrg.com/js/mbm/dreamboard.html) |

The fourth line may explain why a ranking list found the fault. A single player hardly remembers one board among thousands. But a list keeps the best game of each, and the best games are the easiest boards. If the boards come from a small ring, everybody's best game comes from the same few. In the demo ten neighbours watch 28 nights each. Their first lawns hold a double in 5 of 100 cases, and their best lawns in 98.

<div class="demo" data-demo="a-garden-that-comes-back" data-step="9" data-steps="9-9" markdown>

[Interactive demo: A garden that comes back, steps 9 to 9](../../demos/a-garden-that-comes-back.html#step=9&steps=9-9)

</div>

Then players turned the fault into a method. Videos showed that the game before the Dreamboard was always the same. So people clicked through as many as 10,000 games to reach it, and played the Dreamboard from memory. One of them built a program to practise on it. In the end "all the top intermediate records were memorized games". A whole row of top players gave up around 2003 and 2004 ([Moore, interview, 2024](https://www.hey.gg/blog/minesweepergame)). The list of accepted world records that the Board Museum shows today has only the two oldest Intermediate records on the Dreamboard, 15 and 12 seconds from the year 2000 ([World Records](https://mzrg.com/js/mbm/records.html)). The 10 seconds that Bright's page of January 2004 calls the current record on this board isn't on it ([Bright, Minesweeper 0.34](https://www.curtisbright.com/msx/v0/minesweeper.html)).

The repair came from the players. A group wrote copies of the game with better chance, a count of the clicks and videos built in. The first was Minesweeper Clone in 2004. Today the ranking accepts three such programs and no version by Microsoft ([Moore, interview, 2024](https://www.hey.gg/blog/minesweepergame)).

## The first click

A first click can't be a decision, because nothing is known yet. On Expert one in five would hit a mine. So versions protect it, but in different ways:

| Rule | Who | What it does to the board | Source |
| --- | --- | --- | --- |
| Nothing | KMines, a game of the KDE project, until August 2007 | "blowing up on the first click is an outright bug", a user wrote | [KDE, Bug 92095](https://bugs.kde.org/show_bug.cgi?id=92095) |
| Move the mine to the first free cell from the top left | The old Windows game | "slightly biased boards" | [Bright, Bugs & Oddities](https://www.curtisbright.com/msx/v0/minesweeperbugs.html) |
| Move the mine to a random cell | Curtis Bright's copy | No bias. The result is the same as if the cell had been left out from the start | [Bright, Bugs & Oddities](https://www.curtisbright.com/msx/v0/minesweeperbugs.html) |
| Keep the neighbours free as well | KMines since August 2007, Tatham's Mines, and most games today by the account of one of them | The mines are packed a little closer elsewhere | [KDE, Bug 92095](https://bugs.kde.org/show_bug.cgi?id=92095), [mines.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz), [MinesweeperHQ](https://minesweeperhq.com/minesweeper-odds/) |
| Choose the first cell for the player | Explainable Minesweeper. Also the mode without guessing at Minesweeper Online, by its help text, which a user quotes | The board can be made and tested in advance | [Sublevel Games, 2025](https://sublevelgames.com/blogs/2025-07-06-making-explainable-minesweeper/), [Hacker News, 2025](https://news.ycombinator.com/item?id=44480852) |

How much of the luck goes away? We played random boards with a solver that finds everything that can be proved. It never guesses in the first two columns of numbers. In the last one it guesses if it must, and takes the cell with the smallest chance of a mine:

| Level and rule | Won without a guess, first click in the centre | First click in a corner | Won with guesses, centre | Source |
| --- | --- | --- | --- | --- |
| Beginner, 9 by 9, only the click is safe | 30% | 55% | 86% | this page's own count, after [Play Minesweeper, 2026](https://play-minesweeper.games/stats/) |
| Beginner, neighbours safe as well | 91% | 82% | 96% | this page's own count, after [MinesweeperHQ, 2026](https://minesweeperhq.com/minesweeper-odds/) |
| Intermediate, only the click is safe | 18% | 35% | 70% | this page's own count, after [Play Minesweeper, 2026](https://play-minesweeper.games/stats/) |
| Intermediate, neighbours safe as well | 71% | 58% | 87% | this page's own count, after [MinesweeperHQ, 2026](https://minesweeperhq.com/minesweeper-odds/) |
| Expert, only the click is safe | 2.4% | 5.2% | 35% | this page's own count, after [Play Minesweeper, 2026](https://play-minesweeper.games/stats/) |
| Expert, neighbours safe as well | 16% | 10% | 50% | this page's own count, after [MinesweeperHQ, 2026](https://minesweeperhq.com/minesweeper-odds/) |

The rule decides more than the player does. It even turns the best advice round. With the old rule, "Always click on a corner" is right, because a corner has only three neighbours and opens a patch most often ([Berry, 2012](https://datagenetics.com/blog/june12012/)). With the new one the centre is better. It protects nine cells and not four. Play Minesweeper found the same change of sides on all three levels ([2026](https://play-minesweeper.games/stats/)).

KMines has the story behind the last rule in one bug report. In 2004 a user asked that the first click always open a patch, to avoid "the silly random clicking necessary every time to start a game for real". In August 2007 the developer Dmitry Suzdalev made the first click safe and left it there. A patch "would be too easy IMO", they wrote. Some two and a half hours later they had built it all the same. "I got convinced after I implemented this feature and tried it" ([KDE, Bug 92095](https://bugs.kde.org/show_bug.cgi?id=92095)).

### The corner

The moved mine looks harmless. Doucette thought so: the program "merely moves the mine", and this can be ignored ([Doucette, 2004](https://xona.com/2004/07/27b.html)). Bright saw the catch. The corner gets the mines of all the games in which the first click would have hit one:

| Board | A mine in the top left corner | In most other cells | A careful player who tries this corner first wins | The same player, bottom right corner first | Source |
| --- | --- | --- | --- | --- | --- |
| 8 by 8, 10 mines | 29.0% | 16% | 69% | 74% | this page's own calculation, after [Bright](https://www.curtisbright.com/msx/v0/minesweeperbugs.html) |
| 9 by 9, 10 mines | 23.3% | 12% | 79% | 86% | this page's own calculation, after [Bright](https://www.curtisbright.com/msx/v0/minesweeperbugs.html) |
| Intermediate | 28.9% | 16% | 66% | 70% | this page's own calculation, after [Bright](https://www.curtisbright.com/msx/v0/minesweeperbugs.html) |
| Expert | 37.0% | 21% | 31% | 35% | this page's own calculation, after [Bright](https://www.curtisbright.com/msx/v0/minesweeperbugs.html) |

The player in this table takes the smallest risk each time, doesn't know about the rule, and has a favourite corner for cells that look equally safe. The first click is in the centre. Choosing the wrong corner costs 4 to 7 games in 100. If the mine goes to a random cell instead, both corners are equally good.

The moved mine shows in the records as well. Bright collected games that one click had won, although the program didn't notice it. All of them had a mine in the top left corner ([Bright, Bugs & Oddities](https://www.curtisbright.com/msx/v0/minesweeperbugs.html)). In our rings for 8 by 8 there isn't a single board that one click could win as it was dealt. Six can be won this way, and only because the click hits a mine, which then goes to the corner (this page's own model).

## How often does chance decide?

### By density and size

Each number is the share of random boards that can be won without a guess. The first click is in the centre, and its neighbours are free:

| Share of mines | 9 by 9 | 16 by 16 | 30 by 16 | 32 by 32 | 64 by 64 | Source |
| --- | --- | --- | --- | --- | --- | --- |
| about 5% | 99.8% | 99.6% | 99.4% | 99% | 99% | this page's own count, after [Kunz, 2024, figures 4.1 and 4.3](https://doc.neuro.tu-berlin.de/bachelor/2024-BA-BenediktKunz.pdf) |
| about 10% | 96% | 94% | 93% | 91% | 87% | this page's own count, after [Kunz, 2024, figures 4.1 and 4.3](https://doc.neuro.tu-berlin.de/bachelor/2024-BA-BenediktKunz.pdf) |
| about 15% | 80% | 77% | 70% | 63% | 47% | this page's own count, after [Kunz, 2024, figures 4.1 and 4.3](https://doc.neuro.tu-berlin.de/bachelor/2024-BA-BenediktKunz.pdf) |
| about 20% | 46% | 32% | 21% | 16% | 3.8% | this page's own count, after [Kunz, 2024, figures 4.1 and 4.3](https://doc.neuro.tu-berlin.de/bachelor/2024-BA-BenediktKunz.pdf) |
| about 25% | 14% | 2.2% | 0.3% | 0.1% | not tried | this page's own count, after [Kunz, 2024, figures 4.1 and 4.3](https://doc.neuro.tu-berlin.de/bachelor/2024-BA-BenediktKunz.pdf) |
| about 30% | 2.2% | none of 10,000 | none of 10,000 | none of 1,000 | not tried | this page's own count, after [Kunz, 2024, figures 4.1 and 4.3](https://doc.neuro.tu-berlin.de/bachelor/2024-BA-BenediktKunz.pdf) |

Two papers explain the table. Dempsey and Guinn measured how many mines logic can find on boards of 20, 40 and 80 cells a side. The share falls to nothing roughly between 20% and 30% mines, and the fall is steeper on larger boards. The deductions that need the most numbers at once lie in the same band ([2020](https://arxiv.org/abs/2008.04116)). Louf proved what this means in the long run. The density that a board can bear gets smaller as the board grows, in step with the sixth root of its area. The smallest trap needs only six mines, and a large board has room for one somewhere ([2025](https://arxiv.org/abs/2506.01634)). So no fixed density is fair at every size. A game that lets players choose a larger grid should lower the share of mines, or test its boards.

More mines aren't always worse. We listed all 65,536 boards of 5 by 5 cells with a safe centre. With 4 mines 74% need no guess, with 8 mines 50%, and with 12 mines 66% again. In all, 35,976 of the boards need no guess. Louf makes the same point in the proof: a mine more can make a board solvable ([2025](https://arxiv.org/abs/2506.01634); this page's own count).

On these small boards one can also work out the best that anybody could do. With 4 mines and a safe centre, a perfect player wins 86% of the 5 by 5 boards. The other 14% are nobody's fault (this page's own count).

### Five answers to one question

How many Expert boards need no guess? The sources disagree, although they mean the same boards: 30 by 16, 99 mines, a first click with free neighbours.

| Who | What the solver can do | Beginner | Intermediate | Expert | Source |
| --- | --- | --- | --- | --- | --- |
| Play Minesweeper, a million boards each | One number at a time, and one number inside another. The number of mines left when the numbers say nothing more | 81.3% | 54.2% | 4.5% | [Play Minesweeper, October 2026](https://play-minesweeper.games/stats/) |
| Kunz, 1,000 finished boards each, first click at random | All numbers together. The number of mines only at the very end | 1 in 1.21 (83%) | 1 in 1.61 (62%) | 1 in 9.75 (10%) | [Kunz, 2024, section 4.4](https://doc.neuro.tu-berlin.de/bachelor/2024-BA-BenediktKunz.pdf) |
| mossmoss.net, 10,000 boards each | Each group of numbers by itself, and the number of mines. The page calls it "exact" | 83.8% | 61.1% | 11.5% | [mossmoss.net, October 2026](https://mossmoss.net/guides/minesweeper-guess-statistics/) |
| Playgridia, 4,000 boards each | "every local constraint" | 89.9% | 68.7% | 14.1% | [Playgridia, November 2026](https://playgridia.com/en/blog/is-minesweeper-luck) |
| MinesweeperHQ, 100,000 to 500,000 boards each | All numbers together with the number of mines left | 90.7% | 70.6% | 15.9% | [MinesweeperHQ, data of October 2026](https://minesweeperhq.com/minesweeper-odds/) |
| This page, 1,500,000 boards for Beginner and 400,000 for the others | The same | 90.6% | 70.7% | 15.9% | this page's own count, after [MinesweeperHQ](https://minesweeperhq.com/minesweeper-odds/) |
| This page, the same solver without the number of mines until the end | All numbers together | 83.8% | 60.9% | 11.1% | this page's own count, after [Kunz, 2024](https://doc.neuro.tu-berlin.de/bachelor/2024-BA-BenediktKunz.pdf) |

The last two rows settle it. We took one solver and changed one thing. If it looks at the number of mines left only when it's zero or when every covered cell is a mine, it gives the numbers of mossmoss.net, and with a random first click those of Kunz (84%, 61% and 11%). If it uses the number in every step, it gives those of MinesweeperHQ. So 7 to 10 boards of 100 on the two smaller levels are fair or unfair depending on whether the player counts. The game shows the number of mines all the time. It's fair to expect that people use it, but a game should say so.

Damien Moore gave a different answer from memory: Beginner "almost always", Intermediate "as high as 80%", Expert "around 36%" without any luck ([Moore, interview, 2024](https://www.hey.gg/blog/minesweepergame)). No count that we found comes near the last number. It looks like another one. Two of the best published programs win 74 and 78% of the Intermediate games and 39 and 40% of the Expert ones, with guesses, when only the first click is safe ([figures collected by Lordeiro et al., 2021](https://arxiv.org/abs/2007.12824)). That the two were mixed up is our guess.

A game with a guess in it isn't lost. MinesweeperHQ's player, who always takes the smallest risk, still wins 51% of the Expert games ([data of October 2026](https://minesweeperhq.com/minesweeper-odds/)), and ours 50%. The guesses are seldom the famous coin toss. On Expert 16% of them are an exact 50 to 50, and the first one has a risk of 18% on average ([MinesweeperHQ](https://minesweeperhq.com/minesweeper-odds/)).

## Boards without guessing

### How Tatham's Mines does it

Tatham was asked whether there is a rule for boards that can be solved, such as a list of forbidden patterns. Their answer: a careful rule would forbid far too much, and it would be "an extra hidden clue to the mine positions for anyone who knows how the generator is working" ([Tatham, 2019](https://www.chiark.greenend.org.uk/~sgtatham/quasiblog/mines-solver/)). So the program plays, and moves mines where it gets stuck:

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Wait for the first click.** Until then the game only stores the state of its random numbers | [Hidden things made after the first move](../../specific/puzzles/README.md#PUZZ-7) | Developer | [mines.c, 2026, `open_square`](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| 2 | **Place the mines at random**, but not on the clicked cell or its neighbours | A random draw from a list | Developer | [mines.c, 2026, `minegen`](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| 3 | **Solve like a player.** Each number gives a set of covered cells and its mines. Compare sets that overlap, and make smaller sets from the difference. The number of mines left comes last, and only if ten sets or fewer remain | [A solver as a test](../../specific/puzzles/README.md#PUZZ-1) | Developer | [mines.c, 2026, `minesolve`](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| 4 | **If it's stuck, pick one set at random** and make it all mines or all clear | [Repair where the solver is stuck](../../specific/puzzles/README.md#PUZZ-4) | Developer | [mines.c, 2026, `minesolve`](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| 5 | **Swap to keep the number of mines.** Take the other cells first from the covered ones that touch an opened cell, then from the other covered ones, and only then from those that are known already. Each group is shuffled. The start and its neighbours stay free | A swap in order of harm | Developer | [mines.c, 2026, `mineperturb`](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| 6 | **Go on solving.** Give up if as many swaps as the shorter side is long have opened nothing new | [A limit on tries](../../general/taxonomy.md#TAX-4) | Developer | [mines.c, 2026, `mineperturb`](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| 7 | **Solve the changed board again from the start**, because a swap may have spoilt an earlier step. Only a run without any swap counts | A test after the repair | Developer | [Tatham, 2019](https://www.chiark.greenend.org.uk/~sgtatham/quasiblog/mines-solver/), [mines.c, 2026, `minegen`](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| 8 | **Otherwise deal a new board.** After 100 failures the program may also swap within the whole closed area. The comment warns that such boards "tend to be a bit boring, with mines packed densely into far corners" | A fallback | Developer | [mines.c, 2026, `mineperturb`](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |

The post and the code differ in one point. In the post the program starts afresh as soon as a run needs more changes than the one before. The code of 2026 has this comparison, too. But by our reading it never stores the number of the last run, so the comparison never happens. In our model it makes no difference that we could measure ([Tatham, 2019](https://www.chiark.greenend.org.uk/~sgtatham/quasiblog/mines-solver/); [mines.c, 2026, `minegen`](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz)).

### Four ways, and what they cost

| Way | Who | What speaks against it | Source |
| --- | --- | --- | --- |
| Throw the board away and deal again | Kunz's first method, and the websites Play Minesweeper and mossmoss.net | Good boards get rare when mines are dense | [Kunz, 2024, section 3.4](https://doc.neuro.tu-berlin.de/bachelor/2024-BA-BenediktKunz.pdf), [Play Minesweeper](https://play-minesweeper.games/stats/), [mossmoss.net](https://mossmoss.net/guides/minesweeper-guess-statistics/) |
| Mend it | Tatham's Mines | Easy boards come up more often than they should, by our model | [Tatham, 2019](https://www.chiark.greenend.org.uk/~sgtatham/quasiblog/mines-solver/) |
| Add one mine at a time and keep it only if the board stays solvable | Kunz's second method, proposed for KMines as well | At least one run of the solver for each mine | [Kunz, 2024, section 3.4](https://doc.neuro.tu-berlin.de/bachelor/2024-BA-BenediktKunz.pdf), [KDE, Bug 92097, comment 12](https://bugs.kde.org/show_bug.cgi?id=92097) |
| Change the board while it's played, or help the player who is stuck | The first wish for KMines in 2004: make "either click the correct one". Magnus Hovland Hoff's version has a button that opens a cell if nothing can be proved, and ends the game if something can | The player can't tell whether they were right or lucky | [KDE, Bug 92097](https://bugs.kde.org/show_bug.cgi?id=92097), [Hoff, 2015](https://magnushoff.com/articles/minesweeper/), [O'Dwyer, 2025](https://quuxplusone.github.io/blog/2025/07/06/explainable-puzzles/) |

Kunz compared the first and the third and was "very surprised". Throwing away was faster at all three usual sizes, with 1.2, 1.6 and 9.8 tries on average. Only with 170 mines on 30 by 16 cells, which is one of Tatham's settings, did it come to nothing ([Kunz, 2024, sections 4.4 and 5.3](https://doc.neuro.tu-berlin.de/bachelor/2024-BA-BenediktKunz.pdf)). We rebuilt all three with one solver, after Tatham's:

| Board | Thrown away: boards dealt for a good one | Mended: boards dealt, and mines that left their place | Clicks on average: random, thrown away, mended, added one by one | Source |
| --- | --- | --- | --- | --- |
| Beginner, 9 by 9, 10 mines | 1.1 | 1.0, and 0.1 of 10 | 14.3, 14.2, 14.1, 14.3 | this page's own model, after [mines.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) and [Kunz](https://doc.neuro.tu-berlin.de/bachelor/2024-BA-BenediktKunz.pdf) |
| Intermediate, 40 mines | 1.4 | 1.0, and 0.4 of 40 | 63.3, 63.5, 62.3, 63.2 | this page's own model, after [mines.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) and [Kunz](https://doc.neuro.tu-berlin.de/bachelor/2024-BA-BenediktKunz.pdf) |
| Expert, 99 mines | 6.6 | 1.03, and 2.4 of 99 | 170, 171, 166, 172 | this page's own model, after [mines.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) and [Kunz](https://doc.neuro.tu-berlin.de/bachelor/2024-BA-BenediktKunz.pdf) |
| 16 by 16, 60 mines | 16 | 1.1, and 3.7 of 60 | 101, 101, 94, 103 | this page's own model, after [mines.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) and [Kunz](https://doc.neuro.tu-berlin.de/bachelor/2024-BA-BenediktKunz.pdf) |
| 9 by 9, 24 mines | 47 | 1.5, and 4.0 of 24 | 32.9, 30.1, 26.3, 31.8 | this page's own model, after [mines.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) and [Kunz](https://doc.neuro.tu-berlin.de/bachelor/2024-BA-BenediktKunz.pdf) |
| 9 by 9, 28 mines | 566 | 2.7, and 5.3 of 28 | 34.4, 30.6, 27.0, 32.5 | this page's own model, after [mines.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) and [Kunz](https://doc.neuro.tu-berlin.de/bachelor/2024-BA-BenediktKunz.pdf) |
| 9 by 9, 35 mines (a setting of Tatham's Mines) | about 59,000 | 17, and 7.2 of 35 | 33.3, not known, 26.7, 30.9 | this page's own model, after [mines.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) and [Kunz](https://doc.neuro.tu-berlin.de/bachelor/2024-BA-BenediktKunz.pdf) |
| 16 by 16, 99 mines (a setting of Tatham's Mines) | not tried | 31, and 22 of 99 | 127, not known, 104, 126 | this page's own model, after [mines.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) and [Kunz](https://doc.neuro.tu-berlin.de/bachelor/2024-BA-BenediktKunz.pdf) |

The first column depends on the solver. One that never uses the number of mines left deals 91 boards for a good one with 24 mines on 9 by 9, not 47, and 10 on Expert, not 7.

At the usual sizes all ways lead to nearly the same boards. On Expert mending moves two or three mines, and the result needs 3% fewer clicks. On crowded boards the ways part. Only throwing away gives every good board the same chance. Compared with these, the mended boards are easier and lumpier. They need 7% fewer clicks with 60 mines on 16 by 16, and 12% fewer with 24 or 28 mines on 9 by 9. They also have more openings. Boards with mines added one by one lean the other way, by 2 to 6%. If a game must keep an even draw, it has to pay with tries. One developer who threw boards away reports about 250,000 tries for each board of 9 by 9 with 33 mines ([Sublevel Games, 2025](https://sublevelgames.com/blogs/2025-07-06-making-explainable-minesweeper/)). With a free centre to start from we needed 16,000.

There is also a mark that no method avoids. Among random boards with 28 mines, a cell at the rim is a mine in 39% of the cases, like any other cell outside the start. Among the good ones, drawn evenly, it's 47%, and 33% for the cells between the rim and the start. Mended boards and those with added mines have 42% and 36%. So the promise itself does this. A player who knows that no guess is needed knows something about the mines before the first number (this page's own model). Tatham feared such a hidden clue from a rule on forbidden patterns ([Tatham, 2019](https://www.chiark.greenend.org.uk/~sgtatham/quasiblog/mines-solver/)). A smaller one comes with every fair board. With 60 mines on 16 by 16 it's one point at the rim, and at the usual densities a fraction of a point.

### Is a promise enough?

A player who gets stuck can't tell a hard step from a broken promise. The sources are full of such cases:

- **The first players at Microsoft.** One claimed that Expert couldn't be finished. Donner used to ask for a screenshot, "and then I had to point out their logic mistake" ([PC Gamer on Orland's book](https://www.pcgamer.com/that-time-bill-gates-got-so-obsessed-with-minesweeper-high-scores-that-microsoft-staff-had-to-conjure-up-one-he-couldnt-beat/)).
- **A report to KMines.** A user sent a picture of a position that needed a guess. Another one showed why two of its cells were safe ([KDE, Bug 92097, comments 3 and 5](https://bugs.kde.org/show_bug.cgi?id=92097)).
- **An article on this very subject.** The author of Explainable Minesweeper began it with a position that seemed to need luck. Readers solved it, and the author added a correction ([Sublevel Games, 2025](https://sublevelgames.com/blogs/2025-07-06-making-explainable-minesweeper/), [Hacker News, 2025](https://news.ycombinator.com/item?id=44480852)).
- **Tatham's method itself.** A user of an app that builds on it met "numerous" positions where only a guess seemed to help, and doubted that the method works ([KDE, Bug 92097, comment 15](https://bugs.kde.org/show_bug.cgi?id=92097)).

The answer of two makers is to show the reason. Explainable Minesweeper has a button that names the next step in words ([Sublevel Games, 2025](https://sublevelgames.com/blogs/2025-07-06-making-explainable-minesweeper/)). Kunz's thesis works out the cell that can be proved with the fewest numbers, and shows those numbers ([Kunz, 2024, section 3.5](https://doc.neuro.tu-berlin.de/bachelor/2024-BA-BenediktKunz.pdf)).

## What makes a board easy

The clicks of a board say how much work it is, not how hard it is to think. For Expert, one board in ten needs 146 clicks or fewer, and one in ten 195 or more ([MinesweeperHQ](https://minesweeperhq.com/minesweeper-odds/), [Play Minesweeper](https://play-minesweeper.games/stats/)). So at the same speed one player needs a third more time than the other, by luck alone. Boards without a guess need nearly the same number, 169.5 instead of 170.4 on average ([Play Minesweeper](https://play-minesweeper.games/stats/)). Fast players know this and compare clicks per second instead of seconds ([Minesweeper.now](https://minesweeper.now/blog/what-is-3bv-in-minesweeper-understanding-efficiency-in-speedrunning)).

An even draw deals very easy boards now and then, and people will find them. In 1990 Bill Gates held the best Beginner time at Microsoft, five seconds. The product manager Bruce Ryan let a macro click one corner and start a new game, over and over, until one click cleared the board, in one second ([PC Gamer on Orland's book](https://www.pcgamer.com/that-time-bill-gates-got-so-obsessed-with-minesweeper-high-scores-that-microsoft-staff-had-to-conjure-up-one-he-couldnt-beat/)). In our count of 4 million random boards of 8 by 8, about one in 200,000 can be won with one click (this page's own count).

May a generator refuse such boards? On ranking lists people do it afterwards. They "generally don't accept" games with fewer than 30 clicks on Intermediate or 100 on Expert ([Board Museum, Other Curiosities](https://mzrg.com/js/mbm/other.html)). The Dreamboard has exactly 30. In our two rings only six of the 24,160 boards need fewer, and the least is 27 (this page's own model). If a game draws the line itself, it should throw the whole board away and deal again. Then all other boards keep an equal chance ([`SEED-21`](../../general/randomness.md#SEED-21)).

## What players think

| For luck | Against it | Source |
| --- | --- | --- |
| "This situation is simply a part of the game", the developer of KMines answered in 2007. The wish is still open | The first report asks that the game rearrange its mines when only chance is left. Another user wants "options to eliminate luck or guesswork if desired" | [KDE, Bug 92097](https://bugs.kde.org/show_bug.cgi?id=92097) |
| "this is not a purely logic game: the player has to make guesses as well" (GNOME, 2012) | A daily player is bothered by it and finds the best solution "to make it *optional*" | [GNOME, Bug 643351](https://bugzilla.gnome.org/show_bug.cgi?id=643351) |
| Without guesses "there's a kind of sterile feeling to it" | "Because I know there's a logical solution, I'm able to find patterns that I never found in the original" | [Hacker News, 2025](https://news.ycombinator.com/item?id=44480852) |
| The uncertainty "adds a tiny bit of thrill to the game", says Moore, although a last toss of a coin has cost them records | A situation without a logical way forward "completely ruins the fun" | [Moore, 2024](https://www.hey.gg/blog/minesweepergame), [Hoff, 2015](https://magnushoff.com/articles/minesweeper/) |

These are single voices, not a survey. But they agree on one thing: both sides can live with a switch. Tatham's Mines has one. "Ensure solubility" is on by default, and "If you prefer the riskier grids generated by other implementations, you can switch off this option" ([Mines, manual](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/mines.html)).

## What the sources don't say

Microsoft hasn't explained in any source that we could read how its versions place the mines, why Windows XP changed Beginner to 9 by 9, or when the rings disappeared. In our model the new size ends them on this level, but nobody says that this was the reason. Our loop reproduces the published boards, but we don't know the program's code, and the loop says nothing about versions after XP. The largest collection on the subject, Moore's own website with its articles on the rings, didn't open for us, so this page rests on the interview instead. No source compares boards with and without guesses by asking the same players to play both. And nobody says how many games a day people played when the rings were found, so our model can only try several lengths.

## Versions

| When | What changed | Source |
| --- | --- | --- |
| 1990 | Minesweeper spreads on Microsoft's own network and then appears in the Windows Entertainment Pack | [PC Gamer on Orland's book](https://www.pcgamer.com/that-time-bill-gates-got-so-obsessed-with-minesweeper-high-scores-that-microsoft-staff-had-to-conjure-up-one-he-couldnt-beat/) |
| 2000 | Moore's ranking list opens in April. The Dreamboard is noticed in the same year | [Moore, interview, 2024](https://www.hey.gg/blog/minesweepergame), [World Records](https://mzrg.com/js/mbm/records.html) |
| Windows XP | Beginner grows from 8 by 8 to 9 by 9 | [Moore, interview, 2024](https://www.hey.gg/blog/minesweepergame) |
| 2003 and 2004 | Copies by players. As Moore tells it, Minesweeper Clone came first, in 2004, then Minesweeper X and Arbiter. Bright, who made Minesweeper X, dates its first version to January 2003 | [Moore, interview, 2024](https://www.hey.gg/blog/minesweepergame), [Bright, Minesweeper X](https://www.curtisbright.com/msx/) |
| Windows Vista | Another company makes the game for Microsoft, and it counts the share of games won | [Moore, interview, 2024](https://www.hey.gg/blog/minesweepergame) |
| August 2007 | KMines makes its board at the first click and keeps the neighbours free | [KDE, Bug 92095](https://bugs.kde.org/show_bug.cgi?id=92095) |
| August 2019 | Tatham explains the generator of Mines | [Tatham, 2019](https://www.chiark.greenend.org.uk/~sgtatham/quasiblog/mines-solver/) |
| July 2024 | Kunz's thesis on boards without a guess | [Kunz, 2024](https://doc.neuro.tu-berlin.de/bachelor/2024-BA-BenediktKunz.pdf) |
| November 2026 | The version of `mines.c` that this page describes. It has 21 kinds of grid, among them hexagons and Penrose tilings | [mines.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Let a program play the results one after another until they repeat. The number of seeds says little. On Intermediate a million starts led to 24,160 boards | [`SEED-31`](../../general/randomness.md#SEED-31), [`SEED-20`](../../general/randomness.md#SEED-20) | [Moore, interview, 2024](https://www.hey.gg/blog/minesweepergame), [Doucette, 2004](https://xona.com/2004/07/27b.html) |
| Don't take the plain remainder of a simple generator, least of all by a power of two. It looks only at the digits that repeat first | [`SEED-18`](../../general/randomness.md#SEED-18), [`SEED-6`](../../general/randomness.md#SEED-6) | [The Dreamboard](https://mzrg.com/js/mbm/dreamboard.html), [pysol_cards, random.py](https://raw.githubusercontent.com/shlomif/pysol_cards/9355e1e2bd3228e2a76b292c301493a1dfdea77c/code/pysol_cards/random.py) |
| Collect the best results of your players and look for doubles. Records gather at the rim of what a generator makes, and show faults that no single player sees | [`SEED-20`](../../general/randomness.md#SEED-20), [`TAX-17`](../../general/taxonomy.md#TAX-17) | [Moore, interview, 2024](https://www.hey.gg/blog/minesweepergame), [Doucette, 2004](https://xona.com/2004/07/27b.html) |
| If you repair a result by moving something, draw its new place at random. A fixed place collects all the repairs, and players learn it | [`SEED-57`](../../general/randomness.md#SEED-57), [`SEED-21`](../../general/randomness.md#SEED-21), [`TAX-88`](../../general/taxonomy.md#TAX-88) | [Bright, Bugs & Oddities](https://www.curtisbright.com/msx/v0/minesweeperbugs.html), [mines.c, 2026, `mineperturb`](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) |
| Give the first move enough to go on. A first click that is only safe leads straight to a guess | [`PUZZ-53`](../../specific/puzzles/README.md#PUZZ-53), [`PUZZ-7`](../../specific/puzzles/README.md#PUZZ-7) | [KDE, Bug 92095](https://bugs.kde.org/show_bug.cgi?id=92095), [Play Minesweeper, 2026](https://play-minesweeper.games/stats/) |
| Say what the solver behind your promise uses. Whether it counts the mines that are left changes the verdict on 5 to 10 boards of 100 | [`PUZZ-50`](../../specific/puzzles/README.md#PUZZ-50), [`PUZZ-8`](../../specific/puzzles/README.md#PUZZ-8) | [Kunz, 2024](https://doc.neuro.tu-berlin.de/bachelor/2024-BA-BenediktKunz.pdf), [MinesweeperHQ, 2026](https://minesweeperhq.com/minesweeper-odds/) |
| Throw bad boards away as long as a few tries are enough, and start mending when they aren't. Measure the share first | [`PUZZ-4`](../../specific/puzzles/README.md#PUZZ-4), [`PUZZ-51`](../../specific/puzzles/README.md#PUZZ-51), [`TAX-4`](../../general/taxonomy.md#TAX-4) | [Kunz, 2024](https://doc.neuro.tu-berlin.de/bachelor/2024-BA-BenediktKunz.pdf), [Tatham, 2019](https://www.chiark.greenend.org.uk/~sgtatham/quasiblog/mines-solver/) |
| When a puzzle promises to be fair, show a player who is stuck the next step that can be proved. Otherwise they blame the generator |[`PUZZ-52`](../../specific/puzzles/README.md#PUZZ-52) | [KDE, Bug 92097](https://bugs.kde.org/show_bug.cgi?id=92097), [Sublevel Games, 2025](https://sublevelgames.com/blogs/2025-07-06-making-explainable-minesweeper/), [Kunz, 2024, section 3.5](https://doc.neuro.tu-berlin.de/bachelor/2024-BA-BenediktKunz.pdf) |
| Make luck a switch, not a verdict. Some players want it gone and others miss it | [`TAX-70`](../../general/taxonomy.md#TAX-70), [`TAX-11`](../../general/taxonomy.md#TAX-11) | [GNOME, Bug 643351](https://bugzilla.gnome.org/show_bug.cgi?id=643351), [Mines, manual](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/doc/mines.html) |
| Where people compare times, measure how much work each level is, and don't rank the ones below a limit | [`PUZZ-22`](../../specific/puzzles/README.md#PUZZ-22) | [Board Museum, Other Curiosities](https://mzrg.com/js/mbm/other.html), [PC Gamer on Orland's book](https://www.pcgamer.com/that-time-bill-gates-got-so-obsessed-with-minesweeper-high-scores-that-microsoft-staff-had-to-conjure-up-one-he-couldnt-beat/) |

## How our counts were made

- **The rings.** Seed the generator, then draw column and row for each mine as described above, and never seed again. For 8 by 8 and 16 by 16 we followed every one of the 524,288 or 1,048,576 states that matter, for the others the full 32-bit state. A second program in another language gave the same four numbers. We tried two other loops as well. One draw per cell gives rings of 389,092 and 386,500 boards, and the high digits give millions, so neither fits what players found (after [Moore, 2024](https://www.hey.gg/blog/minesweepergame) and [pysol_cards](https://raw.githubusercontent.com/shlomif/pysol_cards/9355e1e2bd3228e2a76b292c301493a1dfdea77c/code/pysol_cards/random.py)).
- **The Dreamboard.** We compared all 24,160 boards with the eight files of the Board Museum, and Bright's own file with the first of them. All agree mine for mine ([The Dreamboard](https://mzrg.com/js/mbm/dreamboard.html), [Bright](https://www.curtisbright.com/msx/v0/minesweeper.html)).
- **Sessions.** Each session starts at a random state, as if the program had been started anew. Nobody knows how long real sessions were, so we tried 20 to 1,000 games. Then a board comes again after 1,900 to 4,400 games. The comparison of two best boards assumes that the easiest board gives the best time, that every game is won, and that boards below 30 clicks don't count (after [Doucette, 2004](https://xona.com/2004/07/27b.html) and [Other Curiosities](https://mzrg.com/js/mbm/other.html)).
- **What can be proved.** The solver lists all layouts of the cells next to a number, group by group, joins the groups by their number of mines, and gives the exact chance for every covered cell. A second program with a general logic solver replayed 4,600 of the boards, from 9 by 9 to 30 by 16. Each time it opened the same number of cells. The smallest risk was the same in all 2,823 positions where both stopped (after [MinesweeperHQ](https://minesweeperhq.com/minesweeper-odds/) and [Dempsey and Guinn](https://arxiv.org/abs/2008.04116)).
- **Small boards.** For 4 by 4 and 5 by 5 we kept the list of all boards that look the same to the player, with no solver at all. For 4 by 4 the solver gives the same counts for every number of mines (after [Louf, 2025](https://arxiv.org/abs/2506.01634)).
- **Sizes of the samples.** First click: at least 200,000 boards for each entry on the smaller levels and 100,000 on Expert. Density: 10,000 for each entry, and 1,000 from 32 by 32 on. The corner: 100,000, and 25,000 on Expert. The corner of the first table is the bottom right one, so the moved mine plays no part in it (after [Play Minesweeper](https://play-minesweeper.games/stats/)).
- **Mending.** We rebuilt steps 2 to 8 from their description, with random numbers of our own: 20,000, 10,000 and 5,000 boards for the usual levels, 5,000, 2,000 and 10,000 for 24, 28 and 35 mines on 9 by 9, and 2,000 and 1,000 for 60 and 99 mines on 16 by 16. A second program in another language, with another order of the rules, agrees within chance (Expert: 1.03 boards dealt, 2.2 mines moved, 165 clicks on 400 boards; 24 mines on 9 by 9: 38% of the rim mined in the even sample and 26.3 clicks for mended boards). The tries for 33 and 35 mines count boards that complete logic can solve. Our solver isn't Tatham's line by line, so the numbers of the real program may differ a little (after [mines.c, 2026](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz)).
- **What the model can't show.** Players who know the old corner rule could use it, and ours doesn't. A player who weighs how much a cell will reveal wins a few more games than one who takes the smallest risk. On all boards of 4 by 4 with 5 mines and a safe first click in the centre the best possible play wins 48%, and the smallest risk 43% ([MinesweeperHQ](https://minesweeperhq.com/minesweeper-odds/) says the same of its own player).

## Open-source implementations

- `7` [Simon Tatham's Portable Puzzle Collection, source archive](https://www.chiark.greenend.org.uk/~sgtatham/puzzles/puzzles.tar.gz) (C, MIT licence): `mines.c` with the solver, the swaps and 21 kinds of grid.
