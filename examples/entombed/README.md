# Entombed: a maze without end from 32 answers

Entombed is a maze game that US Games published in 1982 for the Atari 2600, an early games console ([Aycock and Copplestone, 2018](https://arxiv.org/abs/1811.02035)). The player leads an archaeologist down through a maze that scrolls up the screen, among zombies. Whoever is pushed to the top edge or touches a zombie loses a life. The mazes aren't stored. The game makes them row by row while it's played, on a machine with 128 bytes of memory.

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

Each new block of the maze is looked up in a table with 32 entries. In 2018 two researchers printed this table and couldn't explain it. It became known as a mystery, with a story about a drunk programmer. In 2022 one of the two inventors told how it was made. The generator is worth studying for these reasons:

- **The mystery has a short answer.** Two rules about neighbours, two exceptions and chance give all 32 entries. An outside explanation of 2021 and the makers' own rules of 1981 agree entry by entry ([below](#two-explanations-of-one-table); this page's own check of [Mächler and Naccache, 2021](https://arxiv.org/abs/2104.09982) and [Newell, Aycock and Biittner, 2022](https://intarch.ac.uk/journal/issue59/3/full-text.html)).
- **The table can promise a way, and the game doesn't use it.** The same table keeps every maze open if it's told that there is wall outside the maze. The shipped game assumes an opening to the left, and draws the corner above it by chance. Then only 1 maze in 8 has a way through ([below](#is-there-always-a-way); this page's own count, after [Mächler and Naccache, 2021](https://arxiv.org/abs/2104.09982)).
- **Two exceptions carry the promise.** With the rules alone fewer than 1 maze in 200 stays open. The makers added them by hand, and for the one that matters most nobody wrote down why ([below](#which-entries-carry-the-promise); this page's own count, [Newell, Aycock and Biittner, 2022](https://intarch.ac.uk/journal/issue59/3/full-text.html)).
- **The mirror costs more than it seems.** The right half of the screen mirrors the left one, so only half the width can hold a way. Without the mirror 86% of such mazes would have one ([below](#width-mirror-and-direction); this page's own count, after [Newell, Aycock and Biittner, 2022](https://intarch.ac.uk/journal/issue59/3/full-text.html)).
- **The tool in the player's hand fills the gap.** Players collect pieces that let them break walls. By our model an average maze asks for two broken walls at least ([below](#what-the-tool-says); [Aycock and Copplestone, 2018](https://arxiv.org/abs/1811.02035)).
- **A better guarantee needs hardly more memory.** One more bit would keep every maze open, whatever the table says. Eller's method needs a byte or three, and promises something else ([below](#against-a-method-with-a-guarantee); this page's own model, [Buck, 2010](https://weblog.jamisbuck.org/2010/12/29/maze-generation-eller-s-algorithm)).

**Terms.** A *block* is one cell of the maze, wall or open. A *row* has 16 blocks between the outer walls. Eight are made, and eight are their mirror image. A *run* is a stretch of open blocks side by side in one row. A *way* leads from the top of the maze to its bottom, through open blocks, in any of the four directions. The *ends* are the blocks that the program assumes outside the maze, where it can't look. A block "by chance" is wall or open with equal odds. We write wall as `#`, open as `.` and chance as `?`.

**A note on evidence.** John Aycock and Tara Copplestone took the game's program apart in 2018 and compared their reconstruction with 300,000 rows from the running game. Leon Mächler and David Naccache worked from the printed table alone. Paul Allen Newell invented the method with Duncan Muirhead. He is an author of the article of 2022, which rests on 487 old files, printouts and other finds. He also told the story in 2008, 2021 and 2024. Steve Sidley, who wrote the game around the maze, gave interviews in 2016 and for the radio. We opened no copy of the game or its program. Numbers marked as this page's *own* come from small programs of ours, built from the published descriptions ([at the end](#how-our-counts-were-made)).

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Western Technologies for US Games, 1982. Maze by Paul Allen Newell and Duncan Muirhead (1981), game by Steve Sidley, design by Tom Sloper after an idea by Jeff Corsiglia (Developer, Analysis) | [Aycock and Copplestone, 2018, table 2](https://arxiv.org/abs/1811.02035), [Newell, Aycock and Biittner, 2022](https://intarch.ac.uk/journal/issue59/3/full-text.html) |
| Generates | Rows of a maze ([dungeons and levels](../../specific/dungeons/README.md); game spaces in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers)) | [Aycock and Copplestone, 2018](https://arxiv.org/abs/1811.02035) |
| When | During play, each time a new row appears at the bottom of the screen (Analysis) | [Aycock and Copplestone, 2018](https://arxiv.org/abs/1811.02035) |
| Seed | One byte, used twice, so there are 256 starts. The game shows no number. No source says where the byte comes from (Analysis) | [Aycock and Copplestone, 2018, appendix C](https://arxiv.org/abs/1811.02035) |
| Memory | 128 bytes for everything in the machine, 4 kilobytes for the program on the cartridge. The table takes 32 bytes of the cartridge (Analysis) | [Aycock and Copplestone, 2018](https://arxiv.org/abs/1811.02035) |
| Approach | Constructive, from neighbours only, with two small checks afterwards. Nothing tests whether there is a way ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes)) (Analysis) | [Aycock and Copplestone, 2018](https://arxiv.org/abs/1811.02035), [Newell, Aycock and Biittner, 2022](https://intarch.ac.uk/journal/issue59/3/full-text.html) |

## Adopted references

- `8` [Still Entombed After All These Years: The continuing twists and turns of a maze game](https://intarch.ac.uk/journal/issue59/3/full-text.html) (Paul Allen Newell, John Aycock and Katie M. Biittner, Internet Archaeology 59, 2022, CC BY 3.0; Developer and Analysis): the rules behind the table in the inventor's words, the easy and the hard setting, the versions of 1981 and 1982, and a worked example. **Start here.**
- `7` [Entombed: An archaeological examination of an Atari 2600 game](https://arxiv.org/abs/1811.02035) (John Aycock and Tara Copplestone, 2018, CC BY 4.0; Analysis): the table, the window that slides over the row, the two checks, the faulty random numbers, and who did what.
- `6` [Explaining the Entombed Algorithm](https://arxiv.org/abs/2104.09982) (Leon Mächler and David Naccache, 2021; Analysis): three simple conditions that explain the table, what the ends do, and the same idea in three dimensions.
- `6` [Maze Generation: Eller's Algorithm](https://weblog.jamisbuck.org/2010/12/29/maze-generation-eller-s-algorithm) (Jamis Buck, December 2010; Analysis): a method that also makes a maze row by row, and guarantees that all of it hangs together.
- `5` [The Endless Maze algorithm](https://www.gamesthatwerent.com/2024/01/the-endless-maze-algorithm/) (Frank Gasking, Games That Weren't, January 2024; Developer: Newell quoted): what Newell found when he built the maze again without the limits of 1981.
- `5` [DP Interviews: Paul Allen Newell](https://www.digitpress.com/library/interviews/interview_paul_allen_newell.html) (Scott Stilphen, Digital Press, 2008; Developer): the story as he told it before anybody asked about the table.
- `5` [Unearthing Entombed](https://www.wnycstudios.org/podcasts/tnyradiohour/segments/unearthing-entombed) (Alex Barron and Simon Parkin, The New Yorker Radio Hour, January 2021, with transcript; Developer: Newell and Sidley quoted): how the legend of the drunk programmer fell apart.

## How it works

The steps describe the game of 1982, as Aycock and Copplestone read it from the program.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Ask for a row.** The maze moves up, and a row is missing at the bottom. A complete maze has 60 rows. One row fits into 8 bits, because the outer walls never change, each block is twice as wide as the smallest dot, and the right half is a mirror image | [Only the part on the screen exists](../../specific/platformer-levels/README.md#PLAT-18) | Analysis | [2018, 3.2 and appendix B](https://arxiv.org/abs/1811.02035) |
| 2 | **Set the ends.** The two blocks to the left of the row are taken as wall and open. The block to the upper left of the row and the one to its upper right are drawn by chance | [What lies beyond the edge](../../general/cellular-automata.md#CA-2) | Analysis | [2018, 3.2](https://arxiv.org/abs/1811.02035) |
| 3 | **Look at five blocks.** Two to the left of the new block, three above it: upper left, above, upper right. The article compares the window to a piece from Tetris | A rule that sees only neighbours | Analysis | [2018, figure 6](https://arxiv.org/abs/1811.02035), [2022, 3](https://intarch.ac.uk/journal/issue59/3/full-text.html) |
| 4 | **Look up the answer.** The five blocks are read as a number from 0 to 31. The table says wall, open or chance. For chance, the random number generator decides | [Rules turned into a table beforehand](../../general/taxonomy.md#TAX-58) | Analysis | [2018, table 1](https://arxiv.org/abs/1811.02035) |
| 5 | **Go on to the right.** The new block becomes a neighbour of the next one. After eight blocks the row is complete | [The order is part of the rule](../../general/cellular-automata.md#CA-11) | Analysis | [2018, figure 7](https://arxiv.org/abs/1811.02035) |
| 6 | **First check.** If the leftmost blocks of the last eleven rows are all open, the new row is opened from end to end. This breaks up a long shaft along the outer wall. (It doesn't happen if one of these rows has a left half without any wall) | Repair of a known pattern | Analysis | [2018, 3.2 and appendix B](https://arxiv.org/abs/1811.02035) |
| 7 | **Second check.** If the blocks next to the middle are the same in the last seven rows and in the ninth-last one, the inner half of the new row is opened, with a similar condition. Both checks can only open blocks, never close them | Repair of a known pattern | Analysis | [2018, 3.2 and appendix B](https://arxiv.org/abs/1811.02035) |
| 8 | **Show the row and its mirror image.** What leaves the screen at the top is gone. Nobody asks whether there is a way | [Mirrored halves](../../specific/dungeons/README.md#DUNG-46) | Analysis | [2018, 3](https://arxiv.org/abs/1811.02035) |
| 9 | **Let the player change it.** With a "make-break" the player can remove a piece of wall or add one, always in both halves. A piece to pick up adds three | [A rule of play helps the generator](../../general/taxonomy.md#TAX-34) | Analysis, Observed | [2018, 3](https://arxiv.org/abs/1811.02035), [Trionfo and Federico, 2011](https://www.orphanedgames.com/articles/Entombed_Review/Entombed%20%28Atari%202600%29.html) |

So the program remembers very little. To make a row it needs the row above, the last two blocks and the random numbers. The checks look back over eleven rows, and that is how many are on the screen (our count in the [article's figure 2](https://intarch.ac.uk/journal/issue59/3/full-text.html)). A whole maze of 60 rows would take 60 bytes, nearly half of all the memory in the machine (our sum).

### The table

This is the table as Aycock and Copplestone printed it, laid out anew. Each line stands for the two blocks to the left, each column for the three blocks above. The two entries in bold are the exceptions, which the next section explains.

| Two to the left | `...` | `..#` | `.#.` | `.##` | `#..` | `#.#` | `##.` | `###` | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `..` | `#` | `#` | `#` | `?` | **`.`** | `.` | `?` | `?` | [2018, table 1, CC BY 4.0](https://arxiv.org/abs/1811.02035) |
| `.#` | `#` | `#` | `#` | `#` | `?` | `.` | `.` | `.` | [2018, table 1, CC BY 4.0](https://arxiv.org/abs/1811.02035) |
| `#.` | `#` | `#` | `#` | `?` | `.` | `.` | `.` | `.` | [2018, table 1, CC BY 4.0](https://arxiv.org/abs/1811.02035) |
| `##` | `?` | **`.`** | `#` | `?` | `?` | `.` | `.` | `.` | [2018, table 1, CC BY 4.0](https://arxiv.org/abs/1811.02035) |

Read it like this. To the left of the new block is a wall, and before it another wall (`##`). Above it is an opening with a wall on each side (`#.#`). The table says open, so the passage goes on. In all, 11 entries say wall, 13 say open and 8 leave it to chance.

## Two explanations of one table

The authors of 2018 looked for a pattern with the usual tool for such tables and found "no obvious patterns". They concluded that the values "were manually chosen, or manually tuned, by the maze algorithm designer" ([2018](https://arxiv.org/abs/1811.02035)). Sidley couldn't help either: "It was a mystery to me too" ([2018, 3.4](https://arxiv.org/abs/1811.02035)). For a while the question even stood in Wikipedia's list of unsolved problems in computer science ([2021](https://arxiv.org/abs/2104.09982)).

Two answers followed. One came from outside, the other from Newell's box of papers.

| Question | From outside, 2021 | From the maker, 2022 | Source |
| --- | --- | --- | --- |
| How is it known? | Worked out from the printed table | Newell's documentation of October 1981 | [2021](https://arxiv.org/abs/2104.09982), [2022](https://intarch.ac.uk/journal/issue59/3/full-text.html) |
| No loners | No wall and no path may "start or end with thickness one" | If the block to the left, or the one above, differs from all its known neighbours, the new block takes its side. This decides 14 entries | [2021](https://arxiv.org/abs/2104.09982), [2022](https://intarch.ac.uk/journal/issue59/3/full-text.html); the counts are this page's own |
| No lumps | "No 2 × 2 squares of the same type" | If the blocks to the left, upper left and above are all the same, the new block is the opposite. This decides 8 entries | [2021](https://arxiv.org/abs/2104.09982), [2022](https://intarch.ac.uk/journal/issue59/3/full-text.html); the counts are this page's own |
| The rest | Chance, if neither value breaks a condition | Chance, if no rule speaks | [2021](https://arxiv.org/abs/2104.09982), [2022](https://intarch.ac.uk/journal/issue59/3/full-text.html) |
| The two exceptions | "Every path in any given line must be connected to a path in the next line" | One was added because Newell saw "undesirable mazes". The other was "changed early on", and "the rationale for this modification was never captured" | [2021](https://arxiv.org/abs/2104.09982), [2022](https://intarch.ac.uk/journal/issue59/3/full-text.html) |

We let a program build the table in both ways. Both give all 32 entries of the printed table. The first two lines even decide the same entries in the same way. So the outsiders had found the makers' own rules from the result alone, a year before these were published. (The makers had one rule more, on crowded places. By our check it never decides anything that the second line wouldn't decide in the same way.)

The demo builds the table step by step, with a hedge maze: first the rule against loners, then the one against lumps, then the two changes by hand.

<div class="demo" data-demo="a-hedge-from-five-neighbours" data-step="4" data-steps="1-4" markdown>

[Interactive demo: A hedge from five neighbours, steps 1 to 4](../../demos/a-hedge-from-five-neighbours.html#step=4&steps=1-4)

</div>

The third condition is what differs. Mächler and Naccache needed it to explain two entries that the other two leave open. For Newell these were repairs. Our reading: both are right. The next section shows that the repairs do what the condition asks for.

The article of 2022 draws a harder line. It calls the table "a red herring", and says that nobody could have found the design from what is left in the game without guessing ([2022](https://intarch.ac.uk/journal/issue59/3/full-text.html)). That holds for the reasons, not for the rules. A table shows what is done. It doesn't show which entry follows from an idea and which one is a patch.

## Is there always a way?

Newell said in 2008 that he and Muirhead had wondered about "an endless maze that always had a solution" ([2008](https://www.digitpress.com/library/interviews/interview_paul_allen_newell.html)). A picture of the game in the study of 2018 shows a maze without one ([2018, figure 5](https://arxiv.org/abs/1811.02035)). The article of 2022 solves the contradiction: the method has two settings. "Easy" gives mazes that can be passed. "Hard" doesn't, and only this one is in the game. The lines for the easy one were still there in a late printout, switched off. Two changed bytes would bring it back ([2022](https://intarch.ac.uk/journal/issue59/3/full-text.html)).

Read together, the papers say that the two settings differ only in the ends. Mächler and Naccache found that wall on both sides would keep all paths connected ([2021](https://arxiv.org/abs/2104.09982)). The article confirms that this is the easy setting ([2022](https://intarch.ac.uk/journal/issue59/3/full-text.html)). We counted how many mazes of 60 rows have a way. In this table the block to the upper left stays a matter of chance, as in the game:

| Assumed to the left of the row | Assumed to the upper right | Mazes with a way | Source |
| --- | --- | --- | --- |
| Wall, open | Chance | **10.9%.** With the two checks 12.6%. This is the game | this page's own count, after [2018](https://arxiv.org/abs/1811.02035) |
| Wall, open | Wall | 19.7% | this page's own count, after [2021](https://arxiv.org/abs/2104.09982) |
| Wall, wall | Chance | 99.0% | this page's own count, after [2021](https://arxiv.org/abs/2104.09982) |
| Wall, wall | Wall | **100%.** This is "easy" | this page's own count, after [2021](https://arxiv.org/abs/2104.09982) and [2022](https://intarch.ac.uk/journal/issue59/3/full-text.html) |

The reason is easy to see. If the program believes that the passage goes on to the left of the maze, it may close it below. But there is only the outer wall. So a dead end arises ([2021](https://arxiv.org/abs/2104.09982)). In our model 11 of 100 runs have no opening below them. Four in five of these closed runs touch the outer wall, the rest touch the middle, and there is none anywhere else.

The assumed opening alone doesn't do it. The corner above it counts as much. If the game kept its opening to the left and always took this corner as wall, every maze of 60 rows would have a way. If it always took the corner as open, it would be 96%. Only the drawn corner brings 11%. As we read it, the imagined passage beside the row then doesn't fit the imagined block above it (this page's own count, after [2021](https://arxiv.org/abs/2104.09982)).

For the easy setting 100% is more than a count. We followed every state that the window can be in while it slides along a row, whatever the row above looks like and however wide it is. In none of them can a run end without an opening below. So there is a way from every open block of every row, and it never has to go up again. Mächler and Naccache argue the same with their conditions ([2021](https://arxiv.org/abs/2104.09982)).

The promise has a price: the mazes get dull. The shortest way through one of them is only 6 steps longer than straight down, on average. In the few open mazes of the game it's 21. The longest straight stretch covers 39 of 60 rows, and in 72% of the mazes it runs along the left wall (this page's own count). That fits the first check, the one against long shafts. In 300,000 rows it acted 10,015 times with the easy setting ([2022](https://intarch.ac.uk/journal/issue59/3/full-text.html)) and 10 times in the game ([2018](https://arxiv.org/abs/1811.02035)). Two changes to the table would mend it. If `..` under `##.` and `#.` under `.##` say open and not chance, both rules still hold, the promise stays, and the way is 20 steps longer than straight down (this page's own count).

With the shipped setting the chance gets smaller with every row:

| Rows | 10 | 20 | 30 | 60 | 120 | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Mazes that still have a way | 90% | 65% | 42% | 11% | 0.7% | this page's own calculation, without the two checks, after [2018](https://arxiv.org/abs/1811.02035) |

After the first rows, about one row in 23 closes the last way. So a longer maze doesn't get harder by degrees. Sooner or later it's shut.

### Which entries carry the promise

Seven of the 32. They are the four entries under a gap of one block (`#.#` above), the two for `#..` with an open block to the left, and `..#` with two walls to the left. All seven say open. Keep these and leave the other 25 to chance, and with easy ends every maze still has a way. Change any one of the seven, and the promise is gone (this page's own proof by program, after [2021](https://arxiv.org/abs/2104.09982)). If the whole table were free, six fixed answers would be enough, in only one way.

The two exceptions are among them. This is what they do:

| Table | Way with the shipped ends | Way with easy ends | Source |
| --- | --- | --- | --- |
| The rules alone | 0.06% | 0.4% | this page's own count, after [2022](https://intarch.ac.uk/journal/issue59/3/full-text.html) |
| With the first exception, `..` and `#..` | 0.1% | 0.7% | this page's own count, after [2022](https://intarch.ac.uk/journal/issue59/3/full-text.html) |
| With the second, `##` and `..#` | 5.8% | 99.4% | this page's own count, after [2022](https://intarch.ac.uk/journal/issue59/3/full-text.html) |
| With both: the table of the game | 10.9% | 100% | this page's own count, after [2022](https://intarch.ac.uk/journal/issue59/3/full-text.html) |

The next steps of the demo show what each assumption beyond the edge does, draw the proof as a picture, and let you change any answer.

<div class="demo" data-demo="a-hedge-from-five-neighbours" data-step="6" data-steps="5-10" markdown>

[Interactive demo: A hedge from five neighbours, steps 5 to 10](../../demos/a-hedge-from-five-neighbours.html#step=6&steps=5-10)

</div>

The second one, whose reason was lost, does nearly all of the work. The authors of 2022 found with their reconstruction that it prevents "islands" of open blocks with walls all round ([2022](https://intarch.ac.uk/journal/issue59/3/full-text.html)). It also shows why a table without its reasons is risky. Whoever tidies up such an entry because it breaks the pattern destroys the maze.

Some reports took the table for a miracle. It "only generates solvable mazes, but if any bits are changed, the puzzles become inescapable", wrote Hackaday ([2019](https://hackaday.com/2019/09/30/emtombed-secrets-partially-unearthed-as-researchers-dissect-clever-maze-generating-algorithm/)). Neither half holds. We tried all 64 ways to change one entry. With the shipped ends 32 of them give more mazes with a way, and 32 give fewer. The best change lets four mazes of five through (`.#` and `..#`, from wall to open). With easy ends 50 of the 64 changes keep every maze open.

### Width, mirror and direction

The first maze of 1981 was 16 blocks wide and had no mirror ([2022](https://intarch.ac.uk/journal/issue59/3/full-text.html), [Newell, 2024](https://www.gamesthatwerent.com/2024/01/the-endless-maze-algorithm/)). The game has the same width on the screen, but only 8 blocks are made. In a mirrored maze a way that crosses the middle can be folded back. So there is a way only if there is one in the half. The same table, with the same shipped ends:

| Maze | Mazes of 60 rows with a way | Source |
| --- | --- | --- |
| 8 blocks and a mirror, as in the game | 11% | this page's own count, after [2018](https://arxiv.org/abs/1811.02035) |
| 8 blocks, each row from the left or from the right by chance | 49% | this page's own count, after [2022](https://intarch.ac.uk/journal/issue59/3/full-text.html) |
| 8 blocks, with one more exception that opens `..` and `.#.` | 26% | this page's own count, after [2022](https://intarch.ac.uk/journal/issue59/3/full-text.html) |
| 8 blocks, both changes | 56% | this page's own count, after [2022](https://intarch.ac.uk/journal/issue59/3/full-text.html) |
| 16 blocks, no mirror | 86% | this page's own count, after [2022](https://intarch.ac.uk/journal/issue59/3/full-text.html) |
| 16 blocks, no mirror, both changes | 99.7% | this page's own count, after [2022](https://intarch.ac.uk/journal/issue59/3/full-text.html) |
| 32 blocks, no mirror | about 20 of a million mazes were shut | this page's own count, after [Newell, 2024](https://www.gamesthatwerent.com/2024/01/the-endless-maze-algorithm/) |

The change of direction and the extra exception are ideas from the article of 2022. Its authors saw that the maze tends to push passages to the left, where they end. A reader of the first study, Iikka Keranen, had noticed it too ([2022](https://intarch.ac.uk/journal/issue59/3/full-text.html), [2024](https://www.gamesthatwerent.com/2024/01/the-endless-maze-algorithm/)). The article says that both changes seem to help. In our model the direction helps more.

The width shows how hard such a fault is to find by looking. After the article Newell built the maze again, without the limits of the old machine. "I was able to determine that the original algorithm was close but not perfect," he says. He changed it, but was "unable to prove success in an algorithmic fashion" and let a program look over a long run instead ([2024](https://www.gamesthatwerent.com/2024/01/the-endless-maze-algorithm/)). A long run can mislead here. At 32 blocks a thousand clean mazes in a row are the normal case, even with the shipped ends. For rules that see only neighbours there is a shorter and safer way: go through the few states of the window. By our proof the game's table needs no change if the ends are walls. We can't tell which version of the rules Newell had tested.

### What the tool says

Early on, players of Newell's unreleased game could only add walls. Breaking them came later, for a game of cat and mouse for two ([2022](https://intarch.ac.uk/journal/issue59/3/full-text.html)). In Entombed the same tool has another job. Without it, a shut maze "would spell certain doom" ([2018](https://arxiv.org/abs/1811.02035)). So how often is it needed? This is the smallest number of walls that must go, if the player knew the whole maze:

| Walls to break in 60 rows | None | 1 | 2 | 3 | 4 or more | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Share of mazes | 13% | 25% | 27% | 19% | 17% | this page's own count, with the two checks, after [2018](https://arxiv.org/abs/1811.02035) |

On average it's 2.1. Two reviewers report that each piece they pick up adds three breaks, and that a complete maze brings five points ([Trionfo and Federico, 2011](https://www.orphanedgames.com/articles/Entombed_Review/Entombed%20%28Atari%202600%29.html)). One player always ends at "about thirty points" ([Ranking Every Game, 2021](https://rankingeverygame.blogspot.com/2021/02/atari-2600-10-entombed.html)). That would be six mazes, and by our model some 13 walls to break. So the pieces aren't a bonus, as we read it. The generator leaves ways shut, and the tool turns this into a question of saving and spending. Derek Yu says something similar of Spelunky: walls that can be destroyed make level generation easier, because the program may leave areas walled off ([Yu, 2016](https://www.gamedeveloper.com/design/explorer-gmk-an-excerpt-from-the-spelunky-book)).

We don't know whether anybody at the time counted like this. The article only says that leaving out the easy setting was "a deliberate design decision" ([2022](https://intarch.ac.uk/journal/issue59/3/full-text.html)).

## Against a method with a guarantee

Eller's method makes a maze row by row as well. Buck explains it. Each cell of the present row carries a mark that says to which group of joined cells it belongs. Neighbours are joined at random, but only if their marks differ. Then each group gets at least one opening downwards. The result is a *perfect* maze, with exactly one way between any two places ([2010](https://weblog.jamisbuck.org/2010/12/29/maze-generation-eller-s-algorithm)). By a coincidence that the study of 2018 points out, Eller's method dates from 1982, the year of the game ([2018](https://arxiv.org/abs/1811.02035)). The authors of 2022 looked at Eller's own notes, because some readers thought that Entombed was a version of it. They disagree: Eller's marks sum up where a passage comes from, while Entombed sees three blocks of the row above ([2022](https://intarch.ac.uk/journal/issue59/3/full-text.html)).

| | Entombed, as shipped | Entombed, easy ends | Eller's method, same width | Source |
| --- | --- | --- | --- | --- |
| Kept from the row above | 8 blocks: 1 byte | 8 blocks: 1 byte | The marks of 4 cells: 1 byte, or 4 bits at the least. Without the mirror 8 cells: 3 bytes, or 11 bits | [2018](https://arxiv.org/abs/1811.02035), [Buck, 2010](https://weblog.jamisbuck.org/2010/12/29/maze-generation-eller-s-algorithm); the sums are this page's own |
| The promise | None | From every open block there is a way on, and it never leads up | All places are joined, by exactly one way | [2021](https://arxiv.org/abs/2104.09982), [Buck, 2010](https://weblog.jamisbuck.org/2010/12/29/maze-generation-eller-s-algorithm) |
| Mazes with a way | 13% | 100% | 100% | this page's own count, after [Buck, 2010](https://weblog.jamisbuck.org/2010/12/29/maze-generation-eller-s-algorithm) |
| Mazes with a way that never leads up | 12% | 100% | 76%, and 55% at double width | this page's own count, after [Buck, 2010](https://weblog.jamisbuck.org/2010/12/29/maze-generation-eller-s-algorithm) |
| Somebody stands on any open block. Can they get 60 rows further without going up? | 7% | 100% | 59%, and 28% at double width | this page's own count, after [Buck, 2010](https://weblog.jamisbuck.org/2010/12/29/maze-generation-eller-s-algorithm) |
| The same, if they may go up as far as the eleven rows on the screen | 8% | 100% | More than 99%, and about 97% at double width | this page's own count, after [Buck, 2010](https://weblog.jamisbuck.org/2010/12/29/maze-generation-eller-s-algorithm) |

Memory doesn't decide between them. The difference is a few bytes. We can't say whether Eller's method would have fitted into the time and the 4 kilobytes, and no source says that anybody thought of it. The more useful difference is the promise. Eller's maze always has a way, but it may lead back up. In a maze that scrolls off the screen, whoever takes the wrong branch must turn round. The easy setting of Entombed promises less about the maze as a whole. Parts of it may never meet. But nobody is ever caught.

There is a third way, and it costs one bit. While the row is made, the program remembers whether the present run has an opening yet. If the run ends without one, the block is opened, whatever the table says. In our model this keeps every maze open, with the shipped ends and even with a table that leaves all 32 entries to chance. With the game's table it opens about one block in every second row. For the easy ends the seven fixed answers do the same without that bit.

## The random numbers

The generator of random numbers holds a number of 16 bits. Each step should multiply it by five and add one. This would bring all 65,536 values before the first one returns. But the processor works on 8 bits at a time. The last addition relies on a carry that the instruction before it never sets, so an old carry is added instead ([2018, 3.3](https://arxiv.org/abs/1811.02035)). Half of all steps are still right. The authors found 50.3%, and so did we.

They also report that no start gave more than 1,200 different numbers ([2018, 3.3](https://arxiv.org/abs/1811.02035)). We followed all 65,536 starts to the end, and there is more to say. **They all run into the same ring of 768 numbers**, after at most 451 steps. For the 256 starts that the game can have it's at most 433 (this page's own calculation). A row takes about four random numbers by our count, so one maze uses up a third of the ring.

What does it do to the mazes? That depends on something the papers don't say: which of the 16 bits decides. If nothing else drew numbers, this would come out:

| The bit that decides | Different mazes with the fault | Without the fault | Source |
| --- | --- | --- | --- |
| The lowest of all | 2 | 2 | this page's own model, after [2018](https://arxiv.org/abs/1811.02035) |
| The highest of the low byte | 251 | 251 | this page's own model, after [2018](https://arxiv.org/abs/1811.02035) |
| The lowest of the high byte | 764 | 508 | this page's own model, after [2018](https://arxiv.org/abs/1811.02035) |
| The highest of all | 764 | 64,830 | this page's own model, after [2018](https://arxiv.org/abs/1811.02035) |

The table itself allows about 8 × 10^72 different mazes of 60 rows (this page's own count). A number of 16 bits can't choose among more than 65,536 of them, fault or not. The low bits of such a generator repeat early even if it's sound. So the wrong bit can cost more than the fault, and for one of the bits the fault even helps.

In the game other parts take numbers from the same generator as well ([2018, 3.2](https://arxiv.org/abs/1811.02035)). That disturbs the order, so we can't say how many mazes a player could meet. "An Entombed player would definitely not notice any effects from the bug", say the authors, and our counts don't speak against it: with the high bits, 5% to 15% of the mazes have a way, much as with good random numbers. The fault had another use. It worked like a fingerprint. The authors searched 533 games for the console and found the same faulty lines in five others, among them Towering Inferno and Q\*bert. So the code had been passed on ([2018, 3.3](https://arxiv.org/abs/1811.02035)). The page on [Pitfall! and River Raid](../pitfall/README.md) shows a counter of the same year that comes round to every number from 1 to 255.

## Who invented it, and how

Two people were there. Newell speaks at length, in 2008, 2021, 2022 and 2024. Of Muirhead no source that we could read has a word of his own. Sidley was hired later. He speaks first-hand about writing the game, but about that evening he repeats what he was told.

| Question | Answers | Source |
| --- | --- | --- |
| Was the inventor drunk? | Sidley was told that the idea came to a man who was "drunk and whacked out of his brain" and who couldn't remember afterwards how it worked. On the radio it was tequila in a Mexican bar. Newell: "a couple of beers" with Muirhead, notes on napkins, and he drove home | [2018, 3.4](https://arxiv.org/abs/1811.02035), [radio, 2021](https://www.wnycstudios.org/podcasts/tnyradiohour/segments/unearthing-entombed), [2022](https://intarch.ac.uk/journal/issue59/3/full-text.html) |
| Then where does the story come from? | Newell and Muirhead thought that the method was theirs and not the company's. So they handed over the program without an explanation. "I think what may have happened" is that one of them used forgetting as an excuse, says Newell. That is his guess, not a memory. Sidley finds it convincing: "it fits like a glove" | [radio, 2021](https://www.wnycstudios.org/podcasts/tnyradiohour/segments/unearthing-entombed), [2022](https://intarch.ac.uk/journal/issue59/3/full-text.html) |
| What was the question that evening? | In 2008: "we weren't thinking of a game per se", it was a puzzle. In 2021 and 2022: Newell needed endless floors for his game Towering Inferno | [2008](https://www.digitpress.com/library/interviews/interview_paul_allen_newell.html), [radio, 2021](https://www.wnycstudios.org/podcasts/tnyradiohour/segments/unearthing-entombed), [2022](https://intarch.ac.uk/journal/issue59/3/full-text.html) |
| When was it? | Newell recalls July or early August 1981. The oldest dated files of the maze are from August 1981 | [2022](https://intarch.ac.uk/journal/issue59/3/full-text.html) |
| Did Sidley learn how it works? | Newell in 2008: he "quickly versed Steve in 6502 and the nature of the maze algorithm". The article of 2022: Sidley got only what he needed to use it. Sidley: "I just used it" | [2008](https://www.digitpress.com/library/interviews/interview_paul_allen_newell.html), [2022](https://intarch.ac.uk/journal/issue59/3/full-text.html), [2018, 3.4](https://arxiv.org/abs/1811.02035) |
| Which setting is in the game? | In 2008 Newell guessed at "an easier default setting". The printout shows the hard one, and our counts agree with it. With the easy one no maze would ever be shut | [2008](https://www.digitpress.com/library/interviews/interview_paul_allen_newell.html), [2022](https://intarch.ac.uk/journal/issue59/3/full-text.html) |

One slip in the papers matters for anybody who builds the maze again. Mächler and Naccache give the two blocks to the left as open and wall. Both other papers say wall and open. Turned round, 47% of the mazes would have a way instead of 11% (this page's own count). And they write that paths without connection appear "from time to time" ([2021](https://arxiv.org/abs/2104.09982)). By our count seven mazes in eight are shut somewhere.

## Family

The article of 2022 tells which programs took over the code of the maze ([Newell, Aycock and Biittner, 2022](https://intarch.ac.uk/journal/issue59/3/full-text.html)). The table is data from [lineage.csv](../lineage.csv), shown with the other families on [Families of games](../families.md).

<!-- lineage:amaze -->

| Game | Year | Descends from | What it changed in generation | Evidence | Source |
| --- | --- | --- | --- | --- | --- |
| Amaze (Minotaur) | 1981 | — | The first of the family, never released: a maze of 16 blocks without a mirror, made row by row from five neighbours, that scrolls both ways, in 42 variants | Developer | [Newell, Aycock and Biittner, 2022](https://intarch.ac.uk/journal/issue59/3/full-text.html), [Gasking, 2024](https://www.gamesthatwerent.com/2024/01/the-endless-maze-algorithm/) |
| Entombed | 1982 | Amaze (Minotaur) (based on) | Half the width and a mirror, one direction, only the hard setting, and pieces to pick up that break walls | Developer; Analysis | [Newell, Aycock and Biittner, 2022](https://intarch.ac.uk/journal/issue59/3/full-text.html), [Aycock and Copplestone, 2018](https://arxiv.org/abs/1811.02035) |
| Towering Inferno | 1982 | Amaze (Minotaur) (based on) | A variant of the maze code for the floors of a burning tower; in 2008 Newell said that it spread the flames | Developer | [Newell, Aycock and Biittner, 2022](https://intarch.ac.uk/journal/issue59/3/full-text.html), [Newell, 2008](https://www.digitpress.com/library/interviews/interview_paul_allen_newell.html) |

<!-- /lineage:amaze -->

## Versions

The names in capitals are file names. The order comes from the study of the files.

| When | What changed in the maze | Source |
| --- | --- | --- |
| Summer 1981 | First versions. The maze can scroll in both directions, and new rows are made at the top or the bottom, so going back brings another maze | [2022](https://intarch.ac.uk/journal/issue59/3/full-text.html), [2008](https://www.digitpress.com/library/interviews/interview_paul_allen_newell.html) |
| By October 1981, up to MAZV | An unreleased game with 42 variants, called Amaze or Minotaur, 16 blocks wide. Players can add walls and later also break them. The answers still come from a chain of comparisons | [2022](https://intarch.ac.uk/journal/issue59/3/full-text.html), [2024](https://www.gamesthatwerent.com/2024/01/the-endless-maze-algorithm/) |
| MINOTR3 | The chain becomes the table of 32 entries. A first form of the first check | [2022](https://intarch.ac.uk/journal/issue59/3/full-text.html) |
| MINOTR4 to 6 | The easy setting, the second check, and the table in its final, packed form | [2022](https://intarch.ac.uk/journal/issue59/3/full-text.html) |
| MINOTR7, 1982 | A demonstration for Sidley. A switch on the console changes between hard and easy | [2022](https://intarch.ac.uk/journal/issue59/3/full-text.html) |
| 1982, Entombed | Eight blocks and a mirror, the hard setting only, zombies, and pieces to pick up | [2022](https://intarch.ac.uk/journal/issue59/3/full-text.html), [2018](https://arxiv.org/abs/1811.02035) |
| 2022 | A reconstruction with 32 by 32 blocks, a direction drawn for each row, and one more exception | [2022](https://intarch.ac.uk/journal/issue59/3/full-text.html) |
| By 2024 | Newell's own new version, 32 blocks wide. He thinks that it is endless and "always passable" | [2024](https://www.gamesthatwerent.com/2024/01/the-endless-maze-algorithm/) |

## What the sources don't say

No source says for certain why the maze was mirrored. In 2008 Newell thought that the simpler maze had saved time for drawing ([2008](https://www.digitpress.com/library/interviews/interview_paul_allen_newell.html)). None says why an assumed opening on the left was chosen for "hard", which bit of the random number decides, or what counts as a good maze apart from being passable. Newell said in 2008 that they could prove a point where the maze became unsolvable, and another where it was only an obstacle course ([2008](https://www.digitpress.com/library/interviews/interview_paul_allen_newell.html)). The proof isn't in any text that we could read. Nobody has asked players how the shut mazes felt. The authors have put some of the old files on the web. We didn't open them. Sidley's interview of 2016 is on a website that doesn't admit programs like ours, so we quote it from the study of 2018.

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Decide on purpose what your rule sees beyond the edge. Here two assumed blocks make the difference between a way for all and a way for one in eight | [`CA-2`](../../general/cellular-automata.md#CA-2) | [2021](https://arxiv.org/abs/2104.09982), [2022](https://intarch.ac.uk/journal/issue59/3/full-text.html) |
| If a rule sees only neighbours, prove what it promises by going through its few states. That covers all widths and lengths. A long clean run doesn't | [`CA-14`](../../general/cellular-automata.md#CA-14), [`TAX-89`](../../general/taxonomy.md#TAX-89), [`DUNG-1`](../../specific/dungeons/README.md#DUNG-1) | [2021](https://arxiv.org/abs/2104.09982), [Newell, 2024](https://www.gamesthatwerent.com/2024/01/the-endless-maze-algorithm/) |
| Write down for each entry of a table which idea or which bad result it comes from. The entry that mattered most here was the one whose reason was lost | [`CA-9`](../../general/cellular-automata.md#CA-9) | [2022](https://intarch.ac.uk/journal/issue59/3/full-text.html), [2018](https://arxiv.org/abs/1811.02035) |
| If you mirror a level, plan its ways for one half. The mirror fills the screen, but adds no way | [`DUNG-46`](../../specific/dungeons/README.md#DUNG-46) | [2018](https://arxiv.org/abs/1811.02035), [2022](https://intarch.ac.uk/journal/issue59/3/full-text.html) |
| Choose the promise that fits the play. In a maze that scrolls away, a way on from every place is worth more than one way for the whole maze | [`DUNG-27`](../../specific/dungeons/README.md#DUNG-27), [`WALK-8`](../../general/agents.md#WALK-8) | [2021](https://arxiv.org/abs/2104.09982), [Buck, 2010](https://weblog.jamisbuck.org/2010/12/29/maze-generation-eller-s-algorithm) |
| If the generator can't promise a way, give players a tool for the bad places, and count how often they need it before you decide how many to hand out | [`TAX-34`](../../general/taxonomy.md#TAX-34), [`PUZZ-49`](../../specific/puzzles/README.md#PUZZ-49) | [2018](https://arxiv.org/abs/1811.02035), [Yu, 2016](https://www.gamedeveloper.com/design/explorer-gmk-an-excerpt-from-the-spelunky-book) |
| Watch for a lean. If every row is made from the left, the faults gather there. Drawing the direction for each row raised the share of open mazes from 11% to 49% in our model | [`CA-11`](../../general/cellular-automata.md#CA-11) | [2022](https://intarch.ac.uk/journal/issue59/3/full-text.html), [2024](https://www.gamesthatwerent.com/2024/01/the-endless-maze-algorithm/) |
| Follow a small random number generator to its ring, and take the high bits. Here all starts end among the same 768 numbers | [`SEED-31`](../../general/randomness.md#SEED-31), [`SEED-18`](../../general/randomness.md#SEED-18), [`SEED-6`](../../general/randomness.md#SEED-6) | [2018](https://arxiv.org/abs/1811.02035) |

## How our counts were made

- **The table.** One program built it from the rules in the article of 2022, one from the conditions of 2021, and both were compared with the printed table. The two exceptions are 00100 and 11001 if the five blocks are written as a number, wall as 1, first the two to the left (after [2022](https://intarch.ac.uk/journal/issue59/3/full-text.html), [2021](https://arxiv.org/abs/2104.09982), [2018, table 1](https://arxiv.org/abs/1811.02035)).
- **The share of mazes with a way.** A maze starts under an open row and has 60 rows. For 8 blocks the shares are exact. The program follows all possible rows together with the question which runs are joined to the top. The figures with the two checks, for 16 and 32 blocks and for a drawn direction come from 40,000 to 400,000 random mazes each. A second program in another language, with the table built from the rules and another way to test, agreed within chance on 18 settings. For one to four rows it went through all choices and got the same six decimals (after [2018](https://arxiv.org/abs/1811.02035), [2022](https://intarch.ac.uk/journal/issue59/3/full-text.html)).
- **How well the model fits the game.** In 300,000 rows of the real game the first check acted 10 times and the second 4,324 times. Our model gives 42 and 3,250 with good random numbers. With the easy setting the authors found 10,015 for the first. We get about 9,650. They say that the second came "about 2.3 times as much". Our 8,350 or so fits this if it means 2.3 times as often as in the shipped game. The game's own random numbers may explain the rest ([2018, 3.2](https://arxiv.org/abs/1811.02035), [2022](https://intarch.ac.uk/journal/issue59/3/full-text.html)).
- **The promise.** The program walks through all combinations of the last two blocks, the blocks above and the question whether the present run has an opening yet. The second program tried every row above, every width up to 9 and every choice instead, and found the same seven entries (after [2021](https://arxiv.org/abs/2104.09982)).
- **What the model can't show.** It has no time, no zombies and no second player. In the game the maze pushes the player on, so a way that exists may still be missed. The number of walls to break is a lower limit, because nobody sees the maze in advance. We assume equal odds for "chance", which the faulty generator keeps only roughly (after [2018](https://arxiv.org/abs/1811.02035)).
- **Eller's method.** Cells and walls are one block wide each, so 4 cells take 7 blocks and 8 cells 15. Neighbours are joined and openings are made with odds of one half, and a group without an opening gets one at random. We ran 30 rows of cells, which are 60 rows of blocks, 40,000 to 200,000 times, and for the start on any open block 2,500 to 120,000 longer mazes. Such a start may lie in a row of cells or in an opening between two rows. We listed all patterns of joined cells that can occur: 14 for 4 cells and 1,430 for 8 (after [Buck, 2010](https://weblog.jamisbuck.org/2010/12/29/maze-generation-eller-s-algorithm)).
- **The random numbers.** We rebuilt the step from its description twice, once byte by byte and once as one sum. Both give 32,970 right steps of 65,536, one ring of 768 and at most 1,200 new numbers from any start of the game. Both ways give the same numbers of mazes. For the mazes we took one step for each block by chance and each end by chance, and began at every number of the ring, or at all 65,536 without the fault (after [2018, 3.3 and appendix C](https://arxiv.org/abs/1811.02035)).
