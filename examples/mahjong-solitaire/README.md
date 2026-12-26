# Mahjong solitaire: dealt backwards so that it can be cleared

Mahjong solitaire is a puzzle for one player with the 144 tiles of the Chinese game Mahjong. They lie in a heap of several layers. Two tiles that match may be taken away if both are free: nothing lies on them, and their left or their right side is open. Whoever clears the heap wins ([de Bondt, 2012](https://arxiv.org/abs/1203.6559), [xmahjongg manual](https://lcdf.org/xmahjongg/man.html)). Brodie Lockard wrote a version for the PLATO network in 1981. As Shanghai, sold by Activision from 1986, it became a hit ([Tedium, 2017](https://tedium.co/2017/11/15/mahjong-shanghai-brodie-lockard/)). Around 2000 the manual of another version counted "like 300 shareware versions available for Windows" ([xmahjongg manual](https://lcdf.org/xmahjongg/man.html)). This page is about the way in which such programs deal the tiles. It rests above all on three with public source code: GNOME Mahjongg, KMahjongg and xmahjongg.

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

It is the textbook case of a puzzle that is built from its solution, and it is worth a page for what the textbook leaves out:

- **The way back can end in a dead end.** One programmer explained in a comment why it couldn't, and took it back three days later ([15 August 2003](https://gitlab.gnome.org/Archive/gnome-games-collection/-/blob/a094abb9c6dc39f3191f5d9aa8cde596eb4af5c2/mahjongg/solubility.c), [18 August 2003](https://gitlab.gnome.org/Archive/gnome-games-collection/-/blob/884f9568d7341fddfee30ab5ecb616dca7f466e9/mahjongg/solubility.c)).
- **The same promise can give very different games.** GNOME Mahjongg and KMahjongg each once had a change to their dealing that made players say the boards couldn't be won any more ([KDE bug 184592](https://bugs.kde.org/show_bug.cgi?id=184592), [GNOME issue 57](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/issues/57)). In one of the two cases every board still had a solution. In a small model of ours, a careless player clears 42% of the boards from one way of dealing and 10% from another, though all of them can be solved.
- **"Can be solved" isn't "can be won".** The player sees only the upper tiles. A study of random deals puts 97% within reach of somebody who may look under the tiles ([de Bondt, 2020](https://arxiv.org/abs/2010.09014)). The best strategy in another study, played by a computer, cleared 24% ([Narkiewicz, 2025](https://mahjong-pro.com/mahjong-solitaire-strategy-guide/)).

**Terms.** A *layout* is the shape of the heap, for example the *turtle*, the usual one, with five layers. A *kind* is a set of four tiles that match each other. There are 36 kinds, because the four flowers count as one and the four seasons as another. A *free* tile is one that may be taken. *Looking under the tiles* means that a player or a program knows every tile from the start. The papers call it peeking.

**A note on evidence.** The source code was read as text in clones, at a fixed commit for each program, and nothing was run or copied (Developer). GNOME Mahjongg is under the GNU GPL, version 3 or later, and KMahjongg and xmahjongg are under version 2 or later. What the code does is this page's reading, and reasons are given only where a comment, a release note or a bug report gives them. The odds come from two papers, and from one article on the site of such a game (Analysis). *This page's own* marks sums and a [small model](#a-small-model), which was checked against the published odds. No source that we could read says how Lockard's program or Shanghai dealt.

## At a glance

| | | Source |
| --- | --- | --- |
| Programs and release | PLATO version by Brodie Lockard (1981), Shanghai by Activision (1986) (Analysis: a journalist's account). GNOME Mahjongg (deals with a solution since 1998), KMahjongg (1997, with a solution since 2001), xmahjongg 3 (with a solution as the default since 1998) (Developer) | [Tedium, 2017](https://tedium.co/2017/11/15/mahjong-shanghai-brodie-lockard/), [solubility.c, 1998](https://gitlab.gnome.org/Archive/gnome-games-collection/-/blob/21dd51184a030c432ea678b39da2f0a6b772eca3/mahjongg/solubility.c), [main.cpp](https://invent.kde.org/games/kmahjongg/-/blob/00ad1685a979fe2b385db6f5e3fde5ca49a3c8c6/src/main.cpp), [KDE bug 21436](https://bugs.kde.org/show_bug.cgi?id=21436), [xmahjongg changes](https://lcdf.org/xmahjongg/changes.html) |
| Generates | One board: which tile lies on which place of a given layout ([puzzles](../../specific/puzzles/README.md); game scenarios in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers)). The layouts are made by hand | [game.vala, 2026](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/blob/dc80b06fae6547766ca8090680b70b6918485347/src/game.vala) |
| When | At the start of a game, and in GNOME Mahjongg again for the rest of the tiles when the player is stuck | [game.vala, 2026](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/blob/dc80b06fae6547766ca8090680b70b6918485347/src/game.vala) |
| Seed | KMahjongg shows a game number and lets the player type one. xmahjongg takes a number when it is started. GNOME Mahjongg keeps its number to itself | [gameview.cpp, 2026](https://invent.kde.org/games/kmahjongg/-/blob/00ad1685a979fe2b385db6f5e3fde5ca49a3c8c6/src/gameview.cpp), [xmahjongg manual](https://lcdf.org/xmahjongg/man.html) |
| Approach | Constructive, from a solution, with a way out of dead ends: going back, or starting again ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes)) | [solubility.c, 24 August 2003](https://gitlab.gnome.org/Archive/gnome-games-collection/-/blob/c9e46723849dbb395c9806fe706894b7d1525356/mahjongg/solubility.c) |

## Adopted references

- `7` [game.vala](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/blob/dc80b06fae6547766ca8090680b70b6918485347/src/game.vala) (GNOME Mahjongg, commit dc80b06 of 26 December 2026, after version 51.2, GPL 3 or later; Developer: source code): a complete dealer that takes pairs off a board of blank tiles, goes back when it is stuck, and deals the rest again in the same way. **Start here.**
- `7` [solubility.c, 24 August 2003](https://gitlab.gnome.org/Archive/gnome-games-collection/-/blob/c9e46723849dbb395c9806fe706894b7d1525356/mahjongg/solubility.c) (Callum McKenzie, gnome-games, GPL 2 or later; Developer: source code): the first version with backtracking. The comment at its head explains why it is needed.
- `7` [Solving Mahjong Solitaire boards with peeking](https://arxiv.org/abs/1203.6559) (Michiel de Bondt, 2012; Analysis): a fast solver for known tiles, a cheap test that settles many hopeless boards, and the share of random boards that can't be cleared for 23 layouts.
- `6` [Mahjong Solitaire Strategy Guide](https://mahjong-pro.com/mahjong-solitaire-strategy-guide/) (Adam Narkiewicz, 6 September 2025; Analysis, by the person who oversees development for a site with such a game): how often random play and five strategies win random deals of the turtle, each with its number of boards.
- `6` [Solving Shisen-Sho boards](https://arxiv.org/abs/2010.09014) (Michiel de Bondt, 2020; Analysis): the odds again with up to 2 billion boards for one layout, for flat rectangles of every size up to 32 × 32, and for layouts turned by 90 degrees.
- `6` [Generating and Solving Sigmar's Garden Puzzles](https://theses.liacs.nl/pdf/2024-2025-RuigrokMMax.pdf) (Max Ruigrok, bachelor thesis, Leiden University, July 2025; Analysis): a generator for a related game that never has to go back, and a remark that its puzzles are easier than the original's.
- `6` [gamedata.cpp](https://invent.kde.org/games/kmahjongg/-/blob/00ad1685a979fe2b385db6f5e3fde5ca49a3c8c6/src/gamedata.cpp) (KMahjongg, commit 00ad168 of 26 December 2026, GPL 2 or later; Developer: source code): a dealer that builds the heap from the table up, one that deals at random, and a shuffle that only swaps tiles.
- `5` [xmahjongg 3.7, source code](https://lcdf.org/xmahjongg/xmahjongg-3.7.tar.gz) (Eddie Kohler, 8 March 2005, GPL 2 or later; Developer: source code): src/solvable.cc drops tiles two at a time and says why, and src/game.cc puts the mode into the board's number.
- `5` [Bug 184592](https://bugs.kde.org/show_bug.cgi?id=184592) (KDE, February and March 2009; Developer and Observed): players notice from the difficulty that the dealing is broken, and find the proof with a game number.
- `4` [wrong distribution of chips](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/issues/57) (GNOME Mahjongg, issue 57; Observed): the same thing in GNOME, sixteen years later.
- `4` [Bug 732225](https://bugzilla.gnome.org/show_bug.cgi?id=732225) (GNOME, June to August 2014; Developer): what to do when a shuffle leaves the player stuck again.
- `4` [Most free mahjong games can deal you a board you can't finish. I built mine backwards.](https://dev.to/dev_nash/most-free-mahjong-games-can-deal-you-a-board-you-cant-finish-i-built-mine-backwards-1cia) (DevNash, DEV Community, 27 July 2026; Developer): a small game of 2026 with the same method, and what its promise covers.

## How it works

The steps follow a new game in GNOME Mahjongg, as the code of December 2026 has it.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Take a layout.** There are ten, each with 144 places. For every place the program notes which others lie on it and beside it | Hand-made shapes | Developer (code; the count is this page's own) | [game.vala, 2026](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/blob/dc80b06fae6547766ca8090680b70b6918485347/src/game.vala) |
| 2 | **Draw a number**, from 0 up to about 2.1 billion. It starts a random number generator that belongs to this game alone. When the player asks to start again, the old number is used | [Seeds](../../general/randomness.md#SEED-1) | Developer (code) | [game.vala, 2026](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/blob/dc80b06fae6547766ca8090680b70b6918485347/src/game.vala) |
| 3 | **Shuffle 72 pairs.** Each of the 36 kinds gives two pairs | [Drawing from a shuffled list](../../general/randomness.md#SEED-14) | Developer (code) | [game.vala, 2026](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/blob/dc80b06fae6547766ca8090680b70b6918485347/src/game.vala) |
| 4 | **Lay out the board with blank tiles, and play it.** The program lists every pair of free tiles. Blank tiles all match. It picks one pair at random and takes it away, and so on | [Reverse play](../../specific/puzzles/README.md#techniques) | Developer (code) | [game.vala, 2026](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/blob/dc80b06fae6547766ca8090680b70b6918485347/src/game.vala) |
| 5 | **Go back from a dead end.** If tiles are left but no two are free, the last pair is put back, and the next pair of the list is tried | Backtracking | Developer (code) | [game.vala, 2026](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/blob/dc80b06fae6547766ca8090680b70b6918485347/src/game.vala) |
| 6 | **Give the tiles their faces.** When the board is empty, the first two places that were cleared get the first pair of the shuffled list, the next two the second, and so on. So the order in which the blank tiles went is a solution | [Built from a solution](../../specific/puzzles/README.md#PUZZ-1) | Developer (code) | [game.vala, 2026](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/blob/dc80b06fae6547766ca8090680b70b6918485347/src/game.vala) |
| 7 | **If there is no way at all**, take any two tiles, free or not. Then no tile stays blank, but the board may have no solution | [A fallback](../../general/taxonomy.md#TAX-4) | Developer (code) | [game.vala, 2026](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/blob/dc80b06fae6547766ca8090680b70b6918485347/src/game.vala) |
| 8 | **Show the board.** The player sees how many pairs are open | A count as a help | Developer (code) | [game.vala, 2026](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/blob/dc80b06fae6547766ca8090680b70b6918485347/src/game.vala) |
| 9 | **When no pair is open, offer to undo or to shuffle.** A shuffle takes the tiles that are left and runs steps 3 to 7 on their places. It costs 60 seconds on the clock. If fewer than two tiles are free, no shuffle is offered | [The same generator as a repair](#stuck-undo-hints-and-shuffling) | Developer (code) | [game.vala, 2026](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/blob/dc80b06fae6547766ca8090680b70b6918485347/src/game.vala) |

Why does step 6 hold whatever the player does? Because only the pairing matters. If the right tiles go together, a pair that goes early can never block another one. Narkiewicz gives the argument in plain words. It also yields two moves that are always safe: take all four tiles of a kind when all four are free, and take the last two of a kind as soon as both are ([Narkiewicz, 2025](https://mahjong-pro.com/mahjong-solitaire-strategy-guide/)). xmahjongg has a button that makes exactly such moves ([xmahjongg manual](https://lcdf.org/xmahjongg/man.html)).

### Building a board is easier than judging one

To find out whether a given board can be cleared is hard. With all tiles known the problem is NP-complete, so no fast method is known, or expected, that would work for heaps of any size ([de Bondt, 2012](https://arxiv.org/abs/1203.6559)). To make one that can be cleared is easy. In xmahjongg's source Eddie Kohler tells of a long search for a function that would judge a board. It wasn't needed. To create one is much easier, "it's the reverse of solving the board: just drop down tiles two at a time!" ([xmahjongg 3.7, src/solvable.cc](https://lcdf.org/xmahjongg/xmahjongg-3.7.tar.gz)).

The programs that we could read keep the same promise in different ways:

| Program | How it deals | When it is stuck | Source |
| --- | --- | --- | --- |
| GNOME Mahjongg, 1998 to 2003 (Michael Meeks) | **From the table up.** A place is ready when the places under it are filled and one of its neighbours to the left or right is, or when it's the first of its row. Pairs go to ready places. Of two that are drawn, the higher one is taken | Start again | [solubility.c, 1998](https://gitlab.gnome.org/Archive/gnome-games-collection/-/blob/21dd51184a030c432ea678b39da2f0a6b772eca3/mahjongg/solubility.c) |
| KMahjongg, since 2001 (Michael Haertjens) | The same way, "based on algorithm by Michael Meeks in GNOME mahjongg", as its credits say | Up to 64 tries, then an error message | [main.cpp](https://invent.kde.org/games/kmahjongg/-/blob/00ad1685a979fe2b385db6f5e3fde5ca49a3c8c6/src/main.cpp), [gamedata.cpp](https://invent.kde.org/games/kmahjongg/-/blob/00ad1685a979fe2b385db6f5e3fde5ca49a3c8c6/src/gamedata.cpp), [gameview.cpp](https://invent.kde.org/games/kmahjongg/-/blob/00ad1685a979fe2b385db6f5e3fde5ca49a3c8c6/src/gameview.cpp) |
| xmahjongg 3 (Eddie Kohler) | From the table up, with rules of its own for rows, and no liking for high places | Try again until it works. No limit | [xmahjongg 3.7, src/solvable.cc](https://lcdf.org/xmahjongg/xmahjongg-3.7.tar.gz) |
| GNOME Mahjongg, since August 2003 (Callum McKenzie; later rewritten) | **From the full board down**, as in the steps above | Go back a move | [solubility.c, 24 August 2003](https://gitlab.gnome.org/Archive/gnome-games-collection/-/blob/c9e46723849dbb395c9806fe706894b7d1525356/mahjongg/solubility.c) |
| DevNash's web game, 2026 | From the full board down | Up to 60 tries, then a board that may have no solution. This "has never fired" | [DevNash, 2026](https://dev.to/dev_nash/most-free-mahjong-games-can-deal-you-a-board-you-cant-finish-i-built-mine-backwards-1cia) |
| Taipei, Windows Entertainment Pack 1 | Not told. Microsoft's support pages said: "There is a solution to every game" | Not told | [Microsoft, Q66354](https://jeffpar.github.io/kbarchive/kb/066/Q66354/) |
| KMahjongg with "Generate solvable games" switched off, xmahjongg with `--any-boards` | At random. No promise. KMahjongg tries not to lay a pair into one row of one layer | Can't happen | [gamedata.cpp](https://invent.kde.org/games/kmahjongg/-/blob/00ad1685a979fe2b385db6f5e3fde5ca49a3c8c6/src/gamedata.cpp), [xmahjongg manual](https://lcdf.org/xmahjongg/man.html) |

### The proof that lasted three days

In August 2003 Callum McKenzie replaced the old dealer of GNOME Mahjongg. The new one took pairs off the full board. A comment explained why it could never get into a corner: "there is always a leftmost and rightmost tile", so two tiles are always free ([solubility.c, 15 August 2003](https://gitlab.gnome.org/Archive/gnome-games-collection/-/blob/a094abb9c6dc39f3191f5d9aa8cde596eb4af5c2/mahjongg/solubility.c)).

Three days later the comment was gone. The method, it now said, "can hit a deadlock where there are no more tiles to remove", and then the program started again from scratch ([solubility.c, 18 August 2003](https://gitlab.gnome.org/Archive/gnome-games-collection/-/blob/884f9568d7341fddfee30ab5ecb616dca7f466e9/mahjongg/solubility.c)). Six days after that it went back move by move instead. McKenzie expected that "only a few levels of backtracking should be necessary" ([solubility.c, 24 August 2003](https://gitlab.gnome.org/Archive/gnome-games-collection/-/blob/c9e46723849dbb395c9806fe706894b7d1525356/mahjongg/solubility.c)).

The first argument is right for a single layer, and in a heap it's right for the topmost layer. The dead ends are towers. If the top layer has two tiles or more, its leftmost and its rightmost one are free. So a walk can only be stuck when the highest tile stands alone and covers or shuts in all the rest (this page's reasoning, after the comments of [15](https://gitlab.gnome.org/Archive/gnome-games-collection/-/blob/a094abb9c6dc39f3191f5d9aa8cde596eb4af5c2/mahjongg/solubility.c) and [18 August 2003](https://gitlab.gnome.org/Archive/gnome-games-collection/-/blob/884f9568d7341fddfee30ab5ecb616dca7f466e9/mahjongg/solubility.c)). In our model 6.6% of the walks on the turtle got stuck, 99% of them with just two tiles left, one on top of the other. On twelve separate stacks of four tiles it was 35.5%. Dead ends that come at the very end are a good reason to go back a move and not to begin again.

## What the promise is worth

**With all tiles known.** De Bondt's solver went through 2 billion random deals of the turtle. 2.959% of them can't be cleared, not even with all tiles known ([de Bondt, 2020](https://arxiv.org/abs/2010.09014)). So dealing at random and hoping would fail in one game out of 34, and a program could also deal at random and test. The solver needs less than a second for a typical board, by its author's account of 2012 ([de Bondt, 2012](https://arxiv.org/abs/1203.6559)).

**With hidden tiles.** Here even perfect play may lose. Jarno Elonen shows it with a few tiles: there is "no way to know" which of two tiles to take "without peeking into the tall stack" ([Elonen, 2003 to 2004](https://elonen.iki.fi/code/misc-notes/no-alg-mahj-solit/)). Narkiewicz let a computer play random deals of the turtle ([Narkiewicz, 2025](https://mahjong-pro.com/mahjong-solitaire-strategy-guide/)):

| Player | Wins | Boards | Source |
| --- | --- | --- | --- |
| Takes any open pair | 5.92% | 1 million, 1,000 games on each | [Narkiewicz, 2025](https://mahjong-pro.com/mahjong-solitaire-strategy-guide/) |
| Keeps as many pairs open as possible, the best of five simple strategies | 13.7% | 1 million | [Narkiewicz, 2025](https://mahjong-pro.com/mahjong-solitaire-strategy-guide/) |
| All five strategies combined | 16.8% | 1 million | [Narkiewicz, 2025](https://mahjong-pro.com/mahjong-solitaire-strategy-guide/) |
| The same, looking five moves ahead | 24.1% | 1 million | [Narkiewicz, 2025](https://mahjong-pro.com/mahjong-solitaire-strategy-guide/) |
| Random play, a billion games on each board, any win counts | 96.3% | 10,000 | [Narkiewicz, 2025](https://mahjong-pro.com/mahjong-solitaire-strategy-guide/) |

The article doesn't say whether the program that looks ahead may see the tiles that turn up on the way. Between the 24% and the 97% lies what hidden tiles cost, and perhaps something that better play could win back. A promise that every board has a solution closes only the last 3%. DevNash puts it in one line: "Every board is solvable" is not "you cannot lose" ([DevNash, 2026](https://dev.to/dev_nash/most-free-mahjong-games-can-deal-you-a-board-you-cant-finish-i-built-mine-backwards-1cia)). KMahjongg can even show it to you. In its demo mode the computer takes open pairs at random, and the program has a message for the case that it loses its own game ([gamedata.cpp](https://invent.kde.org/games/kmahjongg/-/blob/00ad1685a979fe2b385db6f5e3fde5ca49a3c8c6/src/gamedata.cpp), [gameview.cpp](https://invent.kde.org/games/kmahjongg/-/blob/00ad1685a979fe2b385db6f5e3fde5ca49a3c8c6/src/gameview.cpp)).

DevNash also asks whether players can notice the promise at all: whoever never gets stuck "cannot tell it apart from luck" ([DevNash, 2026](https://dev.to/dev_nash/most-free-mahjong-games-can-deal-you-a-board-you-cant-finish-i-built-mine-backwards-1cia)). Two bug reports suggest that they notice something else.

## Same promise, other game

**KMahjongg, 2009.** In February a player called version 0.8 "by far the most difficult computer-based Mahjongg solitaire game I have ever played". Another reckoned that they cleared 50 to 75% of GNOME's boards and "at best 20%" of KMahjongg's. A maintainer answered that the code for dealing hadn't changed for years. It had. A clean-up in January had moved the list of tiles by one place, so that, by our reading, about every second "pair" was made of two different kinds. In March the change was taken back ([KDE bug 184592](https://bugs.kde.org/show_bug.cgi?id=184592), [GameData.cpp, January 2009](https://invent.kde.org/games/kmahjongg/-/blob/b297debe0ba9078f62177fa978dc57e63c72866f/GameData.cpp)).

**GNOME Mahjongg, 2024.** A user complained that a new game took too long to start ([issue 24](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/issues/24)). A change of May 2024 that names this complaint cut the search for pairs short. For each free blank tile the program noted only the first partner that it found, because one seemed enough. Version 47.0 brought this in September 2024. Then a player wrote that "most of the generated distributions of chips are now unsolvable" ([issue 57](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/issues/57)). By our reading that wasn't so, since each board still came from a solution. But the search always went through the tiles in the same order. The first partner was nearly always the same tile, the first free one of the lowest layer, and every pair that was taken had that tile in it ([game.vala, 47.1](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/blob/901b685678a4f60891dee0c345106f1b21513557/src/game.vala)). The solution was there, but players were unlikely to come upon it. Version 47.2 of February 2025 "Fixed a regression making games needlessly difficult to solve" ([NEWS](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/blob/dc80b06fae6547766ca8090680b70b6918485347/NEWS)). The next version got its speed from remembering the neighbours of each tile instead ([game.vala, 48.0](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/blob/a888428e9b9ee4f46bb6d4423d149741ea6df920/src/game.vala)).

### A small model

How much can the way of dealing matter, if the promise stays the same? We wrote a program with our own code for four ways to deal with a solution, and two without. It deals on the turtle, whose shape is common to many programs, and on a small heap of our own with 48 tiles (4 rows of 8, on them 2 rows of 6, on them a single row of 4). Two players try every board. Neither may undo or look under tiles:

- The **careless** one draws a kind of which at least two tiles are free, and takes two of them at random. This is Narkiewicz's method ([Narkiewicz, 2025](https://mahjong-pro.com/mahjong-solitaire-strategy-guide/)).
- The **careful** one makes the always safe moves first. Otherwise they take the pair after which most pairs are open, counting only faces that they can see. Ties go to the pair that leaves more tiles free, then to the higher tiles, then to chance. The order follows the advice in the same article ([Narkiewicz, 2025](https://mahjong-pro.com/mahjong-solitaire-strategy-guide/)).

Each row stands for 20,000 boards. On each, the careless player had 200 games and the careful one 20. The first three columns of numbers are for the turtle.

| Way to deal | Careless wins | Careful wins | Open pairs at the start | Small heap: careless, careful | Source |
| --- | --- | --- | --- | --- | --- |
| At random | 5.8% | 12.9% | 12.5 | 27%, 40% | this page's own model; the method of [xmahjongg's `--any-boards`](https://lcdf.org/xmahjongg/man.html) |
| At random, and thrown away if a solver finds no solution | 6.1% | 13.6% | 12.5 | 31%, 45% | this page's own model; the solver uses the relaxed test of [de Bondt, 2012](https://arxiv.org/abs/1203.6559) |
| Pairs off the full board, any two free tiles | 42.0% | 57.8% | 18.1 | 60%, 76% | this page's own model, after [game.vala, 2026](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/blob/dc80b06fae6547766ca8090680b70b6918485347/src/game.vala) |
| Pairs off the full board, one of them always the first free tile of the list | 10.0% | 27.3% | 12.8 | 47%, 65% | this page's own model, after [game.vala, 47.1](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/blob/901b685678a4f60891dee0c345106f1b21513557/src/game.vala) |
| From the table up, higher places preferred | 10.4% | 22.8% | 13.3 | 39%, 56% | this page's own model, after [gamedata.cpp](https://invent.kde.org/games/kmahjongg/-/blob/00ad1685a979fe2b385db6f5e3fde5ca49a3c8c6/src/gamedata.cpp) |
| The same, with the list of pairs moved on by one | 7.5% | 16.4% | 12.9 | not tried | this page's own model, after [GameData.cpp, January 2009](https://invent.kde.org/games/kmahjongg/-/blob/b297debe0ba9078f62177fa978dc57e63c72866f/GameData.cpp) |

Five things can be read from it. All are statements about the model:

- **A solution alone changes little.** To throw away the 3% that can't be cleared raises the careless player's share from 5.8% to 6.1% (this page's own; the share of 3% as in [de Bondt, 2020](https://arxiv.org/abs/2010.09014)).
- **GNOME's way deals easy boards.** The careless player clears them about seven times as often as boards that were drawn at random and have a solution. We think that this is because the dealer plays much as a careless player does. What it finds is easy to find again. At the start more pairs lie open, too (this page's own, after [game.vala, 2026](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/blob/dc80b06fae6547766ca8090680b70b6918485347/src/game.vala)).
- **The shortcut of version 47 undid that.** From 42% it fell to 10%, with a solution in every single board. The player who thought most boards unsolvable had seen a real change ([GNOME issue 57](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/issues/57)).
- **The direction matters as well.** Built from the table up, boards are about as hard as with the shortcut. That fits the player who found GNOME's boards so much easier than KMahjongg's, although the fault of 2009 played a part in that, too. Even with the shifted list, 98.5% of the boards in the model could be cleared ([KDE bug 184592](https://bugs.kde.org/show_bug.cgi?id=184592)).
- **No way is even.** All ways but the second favour some of the boards that can be solved. If you want each of them equally often, you have to deal at random and test (this page's own; [`SEED-21`](../../general/randomness.md#SEED-21) gives the reason, and [de Bondt's solver](https://www.math.ru.nl/~debondt/mjsolver.html) could do the test).

The demo asks the same of 48 crates on a quay. Four ways of building the heap all leave a solution, and a careless dock hand wins 38, 21, 41 and 26 of 100 games. A dial shows a reason: the closer together the two crates of a pair come open, the easier the heap. Changing only this takes the wins from 23 to 57 of 100. For a little heap of 12 crates it shows all 5,775 ways to paint the signs, and how often each builder makes each of them. All counts are the demo's own.

<div class="demo" data-demo="stacked-on-the-quay" data-step="5" data-steps="2-7" markdown>

[Interactive demo: Stacked on the quay, steps 2 to 7](../../demos/stacked-on-the-quay.html#step=5&steps=2-7)

</div>

Building from the table up also gets stuck more often. On the turtle 66.8% of the tries failed in the model, against 6.6% from the top down, so it took three tries for a board on average (50,000 boards each; the programs' own rates may differ).

**Checks and settings.** The tiles are 36 kinds of four. The random numbers are our own (xoroshiro128+, fixed seeds), the program is in C++ and ran for about 15 minutes on two cores. Three published numbers served as a test. Of 40,000 random turtles 3.00% can't be cleared (± 0.17; de Bondt has 2.959%). In a longer run of 200,000 boards the careless player won 5.89% (± 0.04; Narkiewicz has 5.92%). Flat boards of 12 × 12 and of 9 rows of 16 can be cleared in 96% and 3% of the cases, as in de Bondt's figure. A second, slow program in Python, written from the rules alone, agreed within chance on the turtle, and on a board of 24 tiles that it searched completely ([de Bondt, 2020](https://arxiv.org/abs/2010.09014), [Narkiewicz, 2025](https://mahjong-pro.com/mahjong-solitaire-strategy-guide/)). It is a model of the methods, not of the programs: their lists, their random numbers and their extra rules aren't in it.

## Stuck: undo, hints and shuffling

- **Undo** turns a game of hidden tiles into one of known tiles. Narkiewicz calls it the ultimate strategy: take the heap apart from several sides, write down what lies where, undo everything, and then solve the puzzle ([Narkiewicz, 2025](https://mahjong-pro.com/mahjong-solitaire-strategy-guide/)).
- **A hint** in GNOME Mahjongg and xmahjongg shows a pair that is open now. By our reading of the code it isn't taken from the solution, so it can lead astray. In GNOME's game it costs 30 seconds. xmahjongg keeps the solution and can play it from the start on request ([game.vala, 2026](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/blob/dc80b06fae6547766ca8090680b70b6918485347/src/game.vala), [xmahjongg manual](https://lcdf.org/xmahjongg/man.html)).
- **A shuffle** deals the tiles that are left once more. Whether it helps depends on the way in which it's done, and GNOME's game has done it in both ways ([ChangeLog, 2003](https://gitlab.gnome.org/Archive/gnome-games-collection/-/blob/fccf5ae7f80811f3ccf03625470402d83128f59d/mahjongg/ChangeLog), [game.vala, 48.0](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/blob/a888428e9b9ee4f46bb6d4423d149741ea6df920/src/game.vala)).

In December 2003 McKenzie let the shuffle use the same routine as the deal, instead of swapping tiles at random ([ChangeLog, 2003](https://gitlab.gnome.org/Archive/gnome-games-collection/-/blob/fccf5ae7f80811f3ccf03625470402d83128f59d/mahjongg/ChangeLog)). When the game was rewritten in another language in 2011, the shuffle was left out, and a window told players who were stuck that "Each puzzle has at least one solution" ([mahjongg.vala, 2011](https://gitlab.gnome.org/Archive/gnome-games-collection/-/blob/15ed6a32a5c99b238deb076eef8be75093138a79/mahjongg/src/mahjongg.vala)). The shuffle came back in 2014, as a plain swap ([NEWS](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/blob/dc80b06fae6547766ca8090680b70b6918485347/NEWS)). Soon a player reported that sometimes no pair was open after a shuffle either. The developers discussed how to find out whether any order of the tiles could be solved, and suspected a problem that no program can decide quickly. In the end the game shuffled until at least one pair was open ([GNOME bug 732225](https://bugzilla.gnome.org/show_bug.cgi?id=732225)). In April 2025, with version 48.1, the solution of 2003 returned: deal the rest in the same way as a new board, and nothing has to be decided ([NEWS](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/blob/dc80b06fae6547766ca8090680b70b6918485347/NEWS)). DevNash's game does the same, so that "running out of moves is a message and a button, never a loss" ([DevNash, 2026](https://dev.to/dev_nash/most-free-mahjong-games-can-deal-you-a-board-you-cant-finish-i-built-mine-backwards-1cia)). KMahjongg still swaps tiles at random. A report from 2008 that this can leave a board without a solution is open ([gamedata.cpp](https://invent.kde.org/games/kmahjongg/-/blob/00ad1685a979fe2b385db6f5e3fde5ca49a3c8c6/src/gamedata.cpp), [KDE bug 156022](https://bugs.kde.org/show_bug.cgi?id=156022)).

What does it change? In the model the careless player went on after each shuffle, on 20,000 turtles dealt GNOME's way:

| When stuck | Shuffles for each board, on average | Boards that no shuffle could save | Source |
| --- | --- | --- | --- |
| Swap the tiles that are left | 2.26 | 8.9% | this page's own model, after [gamedata.cpp](https://invent.kde.org/games/kmahjongg/-/blob/00ad1685a979fe2b385db6f5e3fde5ca49a3c8c6/src/gamedata.cpp) |
| Deal them again from a solution | 0.59 | 3.6% | this page's own model, after [game.vala, 2026](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/blob/dc80b06fae6547766ca8090680b70b6918485347/src/game.vala) |

What no shuffle can save is a tower: the places themselves are the trouble, and not the tiles on them. DevNash writes that every position can be recovered. By our reading, a tower is the exception there, too. GNOME's NEWS is more careful, and says that boards "remain solvable when possible" ([NEWS](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/blob/dc80b06fae6547766ca8090680b70b6918485347/NEWS)). Undo still helps there, but in GNOME's game not back past a shuffle, which clears the list of moves ([game.vala, 2026](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/blob/dc80b06fae6547766ca8090680b70b6918485347/src/game.vala)).

In the demo's quay, a swap opens a way out of 15 of 100 stuck games, and a new deal out of 84. The other 16 have a tower that holds more than half of the crates that are left. Going back always helps, but in the middle case the mistake lies nine moves behind.

<div class="demo" data-demo="stacked-on-the-quay" data-step="8" data-steps="8-10" markdown>

[Interactive demo: Stacked on the quay, steps 8 to 10](../../demos/stacked-on-the-quay.html#step=8&steps=8-10)

</div>

## Numbers and what they name

A number for each deal lets people play the same board and talk about it. In 2009 it helped the bug hunt in KMahjongg: a tester named game 1,354,255,047, on which a tile was sometimes missing, and others could try it ([KDE bug 184592](https://bugs.kde.org/show_bug.cgi?id=184592)).

But a number names a board only together with everything else that shapes it. KMahjongg's code uses the same number for every layout, and with the option for solvable games on or off, and each time another board comes out. The number doesn't say which one is meant ([gameview.cpp](https://invent.kde.org/games/kmahjongg/-/blob/00ad1685a979fe2b385db6f5e3fde5ca49a3c8c6/src/gameview.cpp)). xmahjongg does better on one point. One bit of its board number says whether the board has to be solvable, and the program obeys the number ([xmahjongg 3.7, src/game.cc](https://lcdf.org/xmahjongg/xmahjongg-3.7.tar.gz)).

Does a number last? For KMahjongg we wouldn't count on it. In July 2020 the program changed to another library's random numbers, which first shipped in version 20.12. Since then the same number should give another board than before. No source says so, and we didn't try it ([gamedata.cpp](https://invent.kde.org/games/kmahjongg/-/blob/00ad1685a979fe2b385db6f5e3fde5ca49a3c8c6/src/gamedata.cpp), and the project's history). GNOME Mahjongg guards its deals with a test since 2025: for one fixed number, the tests compare all 144 tiles of two layouts with a stored list. Its players never see the number, and a saved game holds the tile on every place, so an old save doesn't depend on the dealer at all ([test-game.vala](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/blob/dc80b06fae6547766ca8090680b70b6918485347/tests/test-game.vala), [game-save.vala](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/blob/dc80b06fae6547766ca8090680b70b6918485347/src/game-save.vala)). The solution of [Microsoft FreeCell](../freecell/README.md), one fixed shuffle for good, was open to these programs too. Taipei had 32,767 numbered games that a player could call up again ([Microsoft, Q66354](https://jeffpar.github.io/kbarchive/kb/066/Q66354/)).

## What the shape does to the odds

People draw the layouts, and the shape alone can spoil a board. De Bondt counted the random boards that can't be cleared, with all tiles known, for the layouts that come with xmahjongg. All have 144 tiles:

| Layout | Can't be cleared | Turned by 90 degrees | Source |
| --- | --- | --- | --- |
| Theater | 0.62% | 0.74% | [de Bondt's solver page](https://www.math.ru.nl/~debondt/mjsolver.html) |
| Default (turtle) | 2.95% | 1.75% | [de Bondt's solver page](https://www.math.ru.nl/~debondt/mjsolver.html) |
| Bridge | 32% | 76% | [de Bondt's solver page](https://www.math.ru.nl/~debondt/mjsolver.html) |
| Ox | 47% | 1.5% | [de Bondt's solver page](https://www.math.ru.nl/~debondt/mjsolver.html) |
| Papillon | 100% of 100,000 boards | 1.8% | [de Bondt's solver page](https://www.math.ru.nl/~debondt/mjsolver.html) |
| Hourglass | 100% of 100,000 boards | 27% | [de Bondt's solver page](https://www.math.ru.nl/~debondt/mjsolver.html) |

In the larger run, 16 of 20 million boards of the papillon could be cleared, and none of the hourglass ([de Bondt, 2020](https://arxiv.org/abs/2010.09014)). The last column shows that it isn't only a matter of height. Tiles block each other from the left and right, but not from the front and back, so long rows do harm, and long columns don't. The flat rectangles say it most plainly. 144 tiles in one layer can nearly always be cleared if they form 16 rows of 9 (100% after rounding). As 12 rows of 12 it's 96%, and as 9 rows of 16 it's 3% ([de Bondt, 2020](https://arxiv.org/abs/2010.09014); which side of the figure means the rows is our reading, and our model confirms it).

For a random deal such a layout is useless. A deal from a solution doesn't mind: xmahjongg offers the hourglass, and with a solution by default ([xmahjongg manual](https://lcdf.org/xmahjongg/man.html)). So the promise hides a trouble of the shape. Whether such boards are any fun is another question.

## The same idea elsewhere

- **Sigmar's Garden**, a solitaire inside Opus Magnum, puts pairs on a board of hexagons. A piece is free if three neighbouring cells in a row are empty. Ruigrok fills the empty board in the order in which the pieces will be taken off, and checks for each cell only its neighbours. That takes less than half a thousandth of a second. Generators that go back when they are stuck become too slow, by the thesis's account, on boards three times as large. How the game itself deals isn't public ([Ruigrok, 2025](https://theses.liacs.nl/pdf/2024-2025-RuigrokMMax.pdf)). Why no dead ends? On one flat layer there are always two free cells at opposite ends. McKenzie's argument of 2003 is right here (this page's reasoning).
- The thesis has the same surprise as the two bug reports. Its puzzles "were less difficult than the puzzles provided by the original game", and it suspects that the game has further rules against puzzles that are too easy. Only five puzzles of each shape came from the game ([Ruigrok, 2025](https://theses.liacs.nl/pdf/2024-2025-RuigrokMMax.pdf)).
- **Shisen-Sho** lays the tiles flat. A pair may go if a line with at most three straight parts joins it. De Bondt counted how often random boards can be cleared for this game as well ([de Bondt, 2020](https://arxiv.org/abs/2010.09014)).
- **On this site**: [Simon Tatham's puzzles](../simon-tathams-puzzles/README.md) has the general list of ways to a puzzle that can be solved, with Same Game as another one whose way back can run dry. [Microsoft FreeCell](../freecell/README.md) deals at random and tests nothing. [Spilled Mushrooms](../spilled-mushrooms/README.md) shows a game in which dealing backwards fails, because its moves change one another.

## What the sources don't say

- How Lockard's program, Shanghai or Taipei dealt. [Tedium's article](https://tedium.co/2017/11/15/mahjong-shanghai-brodie-lockard/) and [Microsoft's support page](https://jeffpar.github.io/kbarchive/kb/066/Q66354/) don't tell, and we found no other account that we could read.
- How often people clear these boards. The numbers for players are guesses by single persons in [a bug report](https://bugs.kde.org/show_bug.cgi?id=184592).
- What share a human without undo can reach at best. The 24.1% belong to a program ([Narkiewicz, 2025](https://mahjong-pro.com/mahjong-solitaire-strategy-guide/)).

## Family

Of the programs on this page, one names another as the source of its way of dealing ([main.cpp](https://invent.kde.org/games/kmahjongg/-/blob/00ad1685a979fe2b385db6f5e3fde5ca49a3c8c6/src/main.cpp)). The table is data from [lineage.csv](../lineage.csv), shown with the other families on [Families of games](../families.md):

<!-- lineage:mahjong-solitaire -->

| Game | Year | Descends from | What it changed in generation | Evidence | Source |
| --- | --- | --- | --- | --- | --- |
| GNOME Mahjongg | 1998 | — | The first of this family: boards built from the table up by Michael Meeks, so that each has a solution | Developer (source code) | [solubility.c, 1998](https://gitlab.gnome.org/Archive/gnome-games-collection/-/blob/21dd51184a030c432ea678b39da2f0a6b772eca3/mahjongg/solubility.c) |
| KMahjongg 0.7.3 | 2001 | GNOME Mahjongg (based on) | The same way of dealing as an option in a program of 1997 that had dealt at random | Developer (credits) | [main.cpp](https://invent.kde.org/games/kmahjongg/-/blob/00ad1685a979fe2b385db6f5e3fde5ca49a3c8c6/src/main.cpp), [KDE bug 21436](https://bugs.kde.org/show_bug.cgi?id=21436) |

<!-- /lineage:mahjong-solitaire -->

## Versions

| Version | What changed in dealing | Source |
| --- | --- | --- |
| GNOME Mahjongg, 1998 | Meeks's dealer from the table up. Since August it favours higher places (Developer) | [solubility.c, 1998](https://gitlab.gnome.org/Archive/gnome-games-collection/-/blob/21dd51184a030c432ea678b39da2f0a6b772eca3/mahjongg/solubility.c) |
| xmahjongg 3.0b7, 26 September 1998 | Boards with a solution become the default (Developer) | [xmahjongg changes](https://lcdf.org/xmahjongg/changes.html) |
| KMahjongg 0.7.3, September 2001 | A player had asked in March for an option to avoid games without a solution. It takes over Meeks's method (Developer) | [KDE bug 21436](https://bugs.kde.org/show_bug.cgi?id=21436), [main.cpp](https://invent.kde.org/games/kmahjongg/-/blob/00ad1685a979fe2b385db6f5e3fde5ca49a3c8c6/src/main.cpp), [ChangeLog](https://invent.kde.org/games/kmahjongg/-/blob/00ad1685a979fe2b385db6f5e3fde5ca49a3c8c6/ChangeLog) |
| GNOME Mahjongg, August 2003 | McKenzie's dealer from the full board down: at first without a way out, then with new tries, then with backtracking (Developer) | [solubility.c, 24 August 2003](https://gitlab.gnome.org/Archive/gnome-games-collection/-/blob/c9e46723849dbb395c9806fe706894b7d1525356/mahjongg/solubility.c) |
| GNOME Mahjongg, December 2003 | A shuffle that ends in a board with a solution (Developer) | [ChangeLog, 2003](https://gitlab.gnome.org/Archive/gnome-games-collection/-/blob/fccf5ae7f80811f3ccf03625470402d83128f59d/mahjongg/ChangeLog) |
| KMahjongg, January to March 2009 | A clean-up moves the list of tiles by one place, and is taken back (Developer) | [KDE bug 184592](https://bugs.kde.org/show_bug.cgi?id=184592) |
| GNOME Mahjongg 3.11.90, February 2014 | The shuffle returns as a plain swap. From August it's repeated until a pair is open (Developer) | [NEWS](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/blob/dc80b06fae6547766ca8090680b70b6918485347/NEWS), [GNOME bug 732225](https://bugzilla.gnome.org/show_bug.cgi?id=732225) |
| KMahjongg 20.12, 2020 | Other random numbers behind the game numbers (Developer) | [gamedata.cpp](https://invent.kde.org/games/kmahjongg/-/blob/00ad1685a979fe2b385db6f5e3fde5ca49a3c8c6/src/gamedata.cpp) |
| GNOME Mahjongg 47.0, September 2024 | Only one partner for each free tile (Developer) | [game.vala, 47.1](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/blob/901b685678a4f60891dee0c345106f1b21513557/src/game.vala) |
| GNOME Mahjongg 47.2, February 2025 | All partners again (Developer) | [NEWS](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/blob/dc80b06fae6547766ca8090680b70b6918485347/NEWS) |
| GNOME Mahjongg 48.1, April 2025 | The shuffle deals from a solution again. A game that is started again after a shuffle gets its first board back (Developer) | [NEWS](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/blob/dc80b06fae6547766ca8090680b70b6918485347/NEWS) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| If it's hard to judge a puzzle, build it instead, from the last move to the first. Then there is nothing to judge | [`PUZZ-1`](../../specific/puzzles/README.md#PUZZ-1), [`PUZZ-3`](../../specific/puzzles/README.md#PUZZ-3) | [xmahjongg 3.7, src/solvable.cc](https://lcdf.org/xmahjongg/xmahjongg-3.7.tar.gz) |
| A solution says nothing about difficulty. Let a plain test player play a few thousand boards, and compare its wins before and after each change to the generator, also after one that should only make it faster | [`PUZZ-42`](../../specific/puzzles/README.md#PUZZ-42), [`PUZZ-3`](../../specific/puzzles/README.md#PUZZ-3), [`PUZZ-27`](../../specific/puzzles/README.md#PUZZ-27), [`SEED-41`](../../general/randomness.md#SEED-41) | [GNOME issue 57](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/issues/57), [KDE bug 184592](https://bugs.kde.org/show_bug.cgi?id=184592) |
| When players say that a generated puzzle can't be solved, look at the difficulty too. They may be wrong about the solution and right that something changed | [`PUZZ-12`](../../specific/puzzles/README.md#PUZZ-12) | [GNOME issue 57](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/issues/57), [NEWS](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/blob/dc80b06fae6547766ca8090680b70b6918485347/NEWS) |
| Building from the end isn't an even draw. It favours some of the boards that can be solved, and how you choose the steps decides which. If each should be equally likely, draw at random and test | [`PUZZ-21`](../../specific/puzzles/README.md#PUZZ-21), [`SEED-21`](../../general/randomness.md#SEED-21) | [game.vala, 47.1](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/blob/901b685678a4f60891dee0c345106f1b21513557/src/game.vala), and this page's own model |
| Find out what the dead ends of your generator look like. If they come at the very end, go back a step and don't begin again. And decide what the player gets if there is no way at all | [`CONS-6`](../../general/constraint-solving.md#CONS-6), [`TAX-4`](../../general/taxonomy.md#TAX-4) | [solubility.c, 24 August 2003](https://gitlab.gnome.org/Archive/gnome-games-collection/-/blob/c9e46723849dbb395c9806fe706894b7d1525356/mahjongg/solubility.c) |
| If players may shuffle when they are stuck, deal the rest with the routine that made the board, not with a plain swap. Say so when nothing can help | [`PUZZ-43`](../../specific/puzzles/README.md#PUZZ-43). For the price, compare [`SEED-49`](../../general/randomness.md#SEED-49) | [NEWS](https://gitlab.gnome.org/GNOME/gnome-mahjongg/-/blob/dc80b06fae6547766ca8090680b70b6918485347/NEWS), [DevNash, 2026](https://dev.to/dev_nash/most-free-mahjong-games-can-deal-you-a-board-you-cant-finish-i-built-mine-backwards-1cia) |
| Say what your promise covers. Where something is hidden, a puzzle with a solution can be lost without a mistake, so give players undo or another way out | [`PUZZ-1`](../../specific/puzzles/README.md#PUZZ-1), [`PUZZ-7`](../../specific/puzzles/README.md#PUZZ-7) | [Elonen](https://elonen.iki.fi/code/misc-notes/no-alg-mahj-solit/), [Narkiewicz, 2025](https://mahjong-pro.com/mahjong-solitaire-strategy-guide/) |
| Put every choice that shapes the board into its number, such as the layout and the mode, or show them beside it | [`PUZZ-15`](../../specific/puzzles/README.md#PUZZ-15), [`SEED-8`](../../general/randomness.md#SEED-8). For bug reports, [`TAX-81`](../../general/taxonomy.md#TAX-81) | [xmahjongg 3.7, src/game.cc](https://lcdf.org/xmahjongg/xmahjongg-3.7.tar.gz), [KDE bug 184592](https://bugs.kde.org/show_bug.cgi?id=184592) |
| Test each shape by itself. With the same rules and the same pieces, one may work nearly always and another never | [`TAX-57`](../../general/taxonomy.md#TAX-57) | [de Bondt's solver page](https://www.math.ru.nl/~debondt/mjsolver.html) |
| Before a solver searches, let it play by rules that are too kind. If the board can't be cleared even then, the answer is no, and it costs next to nothing | [`CONS-19`](../../general/constraint-solving.md#CONS-19) | [de Bondt, 2012](https://arxiv.org/abs/1203.6559) |

## Open-source implementations

- `6` [mah](https://github.com/ffalt/mah/blob/f3b213158d299639e4bbf1bc6cbe79a3380de2bd/src/app/model/builder/solvable.ts) (ffalt, MIT licence, commit f3b2131 of 22 December 2026; Developer: source code): a web version with both ways to deal, solvable and random. Its dealer takes pairs off the full board, starts again up to 2,000 times when it is stuck, and has a random board as its last resort. The project also holds a [port of de Bondt's solver](https://github.com/ffalt/mah/blob/f3b213158d299639e4bbf1bc6cbe79a3380de2bd/src/app/model/solver/README.md) in TypeScript.
- `5` [Solitaire Mahjongg solver](https://www.math.ru.nl/~debondt/mjsolver.html) (Michiel de Bondt, MIT licence; Analysis): the solver behind the two papers, with its source, a version of xmahjongg that uses it, and the odds of 23 layouts, also turned by 90 degrees.
