# Ricochet Robots: four quarter boards, seventeen chips, and nobody who checks

Ricochet Robots is a board game for any number of people. Four robots stand on a board of 16 by 16 squares with a few walls. A robot that starts moving can't stop until it hits a wall or another robot. A chip is turned over, and it names a robot and a target. Everybody looks at the same board at the same time and searches, without touching anything, for the way with the fewest moves ([rules, 2013](https://www.riograndegames.com/wp-content/uploads/2013/02/RicochetRobots.pdf)). Alex Randolph designed the game, and Hans im Glück published it in 1999 as *Rasende Roboter* ([Luding](https://luding.org/cgi-bin/GameData.py/DEgameid/9519)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

The game is a generator made of cardboard. Four quarter boards, a shuffled heap of chips and the places where the robots happen to stand make a new puzzle in every round. Nobody has looked at that puzzle before, and nothing says whether it is too easy or too hard. Six things make it worth a page:

- **It never fails.** The first edition gives 96 boards and, by our sum, about a trillion rounds. A computer solved a trillion positions in 2011 ([Chen, Oon and Zhu](https://api.openalex.org/works/doi:10.3233/ICG-2011-34405)). We counted all of them again. Every one has a solution ([below](#all-positions); from the boards in [DriftingDroids](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/src/driftingdroids/model/Board.java)).
- **Most rounds need five to eight moves.** Two authors of solvers and our own counts agree on this. The longest of all needs 25 ([below](#how-long-is-a-round); [Fogleman, 2012](https://speakerdeck.com/fogleman/ricochet-robots-solver-algorithms), [Scherer, 2021](https://github.com/Lireer/ricochet-robot-solver/blob/f67f810e4825b2bd101744c649d7db63997ba623/evaluation.md), [Chen and others, quoted by Henke](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/fotos/hardest_ricochet_robots_problem_25moves.txt)).
- **The rules do what a filter would do.** One rule forbids answers that are too short. Another lets the table throw a round away that is too long ([below](#too-short-too-long); [rules, 2013](https://www.riograndegames.com/wp-content/uploads/2013/02/RicochetRobots.pdf)).
- **The rounds get harder as the game goes on.** The robots end up in corners, and from there the ways are longer. In our model the shortest way grows from 6.2 moves in the first round to 7.3 from the sixth on. The published counts put the robots down at random, so they measure only the first round ([below](#where-the-robots-stand); this page's own model, after a remark by [Scherer, 2021](https://github.com/Lireer/ricochet-robot-solver/blob/f67f810e4825b2bd101744c649d7db63997ba623/evaluation.md)).
- **The corner behind each target does most of the work.** In our model, targets on open squares turn a middling round of 6 moves into one of 11 ([below](#what-the-corners-do); this page's own model, after [Hůla et al., 2023](https://people.ciirc.cvut.cz/~janotmik/ICAART-23.pdf)).
- **Ninety-six boards are few.** On a website for the game, the best players began to know them by heart and asked for random ones ([below](#learned-by-heart); [forum, April 2005](https://www.ricochetrobots.com/phorum/read.php?f=4&i=521&t=521)).

**Terms.** A *move* takes one robot in one direction until something stops it. A *round* is one chip, with the board and the places of the robots. A *section* is a quarter of the board, printed on both sides. A *corner* is a pair of walls that meet at a right angle. The *vortex* is the target that any robot may reach. A solution is *alone* if only the robot on the chip moves.

**A note on evidence.** We found no words by Alex Randolph on how the boards were drawn. The rules are the publisher's own. The rest comes from people who wrote programs for the game, from players, and from this page's *own* counts, which are explained [at the end](#how-our-counts-were-made). The printed boards were read by a program from an open-source project and only measured. None of them is shown or described here.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Alex Randolph, with graphics by Franz Vohwinkel. Hans im Glück, 1999. Later editions by Rio Grande Games, Abacusspiele and Z-Man Games (Developer, Wiki, Analysis) | [Luding](https://luding.org/cgi-bin/GameData.py/DEgameid/9519), [rules, 2013](https://www.riograndegames.com/wp-content/uploads/2013/02/RicochetRobots.pdf), [iSlaytheDragon, 2014](https://islaythedragon.com/game-reviews/bouncin-off-the-walls-a-review-of-ricochet-robots/) |
| Generates | A board at the start of a game, and one puzzle in each round ([puzzles](../../specific/puzzles/README.md); game scenarios in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers)) | [rules, 2013](https://www.riograndegames.com/wp-content/uploads/2013/02/RicochetRobots.pdf) |
| When | At the table. Each round starts where the last one ended (Developer) | [rules, 2013](https://www.riograndegames.com/wp-content/uploads/2013/02/RicochetRobots.pdf) |
| Seed | None on the table. Fogleman's program takes one: `python main.py [seed]` (Developer of the program) | [Fogleman, 2011](https://fogleman.tumblr.com/post/10962311432/ricochet-robot) |
| Approach | Printed pieces, joined and drawn at random. The rules name no test ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes)) (Developer) | [rules, 2013](https://www.riograndegames.com/wp-content/uploads/2013/02/RicochetRobots.pdf) |
| Size | 96 boards in the first edition, 1,536 in that of 2013 (Developer, Wiki) | [Luding](https://luding.org/cgi-bin/GameData.py/DEgameid/9519), [rules, 2013](https://www.riograndegames.com/wp-content/uploads/2013/02/RicochetRobots.pdf) |

## Adopted references

- `6` [Ricochet Robots, rules](https://www.riograndegames.com/wp-content/uploads/2013/02/RicochetRobots.pdf) (Alex Randolph, Abacusspiele, 2013, translated by Jay M. Tummelson, PDF at Rio Grande Games; Developer): two pages with everything that chance and the players do. **Start here.**
- `6` [Fast Heuristic for Ricochet Robots](https://people.ciirc.cvut.cz/~janotmik/ICAART-23.pdf) (Jan Hůla, David Adamczyk and Mikoláš Janota, ICAART 2023, author's copy; Developer of the generator): a recipe for random boards, and what a million of their solutions look like.
- `6` [Umělá inteligence pro hru Ricochet robots](https://dspace.cuni.cz/bitstream/handle/20.500.11956/213693/130476726.pdf?sequence=1&isAllowed=y) (Daniel Heřt, bachelor's thesis, Charles University, 2026, in Czech; Developer of the generator): chapter 4 explains a generator of boards step by step, with its tests and what they don't promise.
- `5` [Ricochet Robots: Solver Algorithms](https://speakerdeck.com/fogleman/ricochet-robots-solver-algorithms) (Michael Fogleman, slides, November 2012; Analysis): how to solve a round fast, and a chart of the number of moves.
- `5` [Performance evaluation](https://github.com/Lireer/ricochet-robot-solver/blob/f67f810e4825b2bd101744c649d7db63997ba623/evaluation.md) of ricochet-robot-solver (Carl Scherer, 2021; Analysis): 13.7 million solved rounds on the standard boards, with the number of robots that move.
- `5` [Speed Board Suggestion](https://www.ricochetrobots.com/phorum/read.php?f=4&i=521&t=521) (forum of ricochetrobots.com, April 2005; players and the developer of the site): why players wanted random boards, two sets of rules for them, and the first faults.
- `5` [smack42/DriftingDroids](https://github.com/smack42/DriftingDroids) (Michael Henke, since 2011, GPL-3.0; Analysis): solver, trainer and the printed sides as data.
- `4` [Ricochet Robots is Solved](https://api.openalex.org/works/doi:10.3233/ICG-2011-34405) (Yibo Chen, Wee-Chong Oon and Wenbin Zhu, ICGA Journal 34(4), 2011; Analysis): only the abstract could be read. All positions, solved backwards.
- `4` [Ricochet Robots: A transverse ASP benchmark](https://www.tnt.uni-hannover.de/papers/data/1384/13-LPNMR-gejokaobsascsc13a.pdf) (Martin Gebser and six co-authors, LPNMR 2013; Analysis): one printed board, solved for every target square, and rounds played one after another.

## How it works: from the box to the next round

The demo puts such a board together, on four boards of its own. In step 3 you play a round. Step 5 deals a hundred rounds that nobody has checked and solves them all, and step 8 shows why that works:

<div class="demo" data-demo="a-new-puzzle-every-round" data-step="3" data-steps="1-9" markdown>

[Interactive demo: a new puzzle every round, steps 1 to 9](../../demos/a-new-puzzle-every-round.html#step=3&steps=1-9)

</div>

The steps in the table follow the rules of 2013.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **The pieces come printed.** Every side holds four targets, one in each colour and with each symbol. Each stands in a corner. The four corners open in four different directions. Two single walls stand on the outer edges. One section also holds the vortex, in a fifth corner | Ready-made pieces, all built to one plan | Analysis: this page's own count of all sides without diagonal barriers | [Board.java](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/src/driftingdroids/model/Board.java) |
| 2 | **Build the board.** Take one section of each of four colour marks, either side up, in any order around the middle. The marks make sure that every target is there exactly once | [Joined pieces](../../general/taxonomy.md#TAX-19) | Developer | [rules, 2013](https://www.riograndegames.com/wp-content/uploads/2013/02/RicochetRobots.pdf) |
| 3 | **Put the robots down**, on any four squares without a target | Free choice | Developer | [rules, 2013](https://www.riograndegames.com/wp-content/uploads/2013/02/RicochetRobots.pdf) |
| 4 | **Shuffle the 17 chips** face down, one for each target | [A draw without replacement](../../general/randomness.md#shares) | Developer | [rules, 2013](https://www.riograndegames.com/wp-content/uploads/2013/02/RicochetRobots.pdf) |
| 5 | **Turn over one chip.** Its colour names the robot, its symbol the target. For the vortex any robot will do | One draw for each round | Developer | [rules, 2013](https://www.riograndegames.com/wp-content/uploads/2013/02/RicochetRobots.pdf) |
| 6 | **Everybody searches at once.** Other robots may be moved to serve as obstacles, and their moves count. The first bid starts a timer of about a minute, in which others can bid less | One puzzle for the whole table | Developer | [rules, 2013](https://www.riograndegames.com/wp-content/uploads/2013/02/RicochetRobots.pdf) |
| 7 | **Refuse a direct way.** On its way the robot must turn at least once by a right angle. If it could go straight to the target, "it has to take another route" | A lower limit, set by a rule of play | Developer | [rules, 2013](https://www.riograndegames.com/wp-content/uploads/2013/02/RicochetRobots.pdf) |
| 8 | **Give up on a round.** If nobody has bid after 4 or 5 minutes, the rules recommend to start the timer. If it runs out, the chip goes back, all are shuffled, and another is drawn | An upper limit, set by the table's patience | Developer | [rules, 2013](https://www.riograndegames.com/wp-content/uploads/2013/02/RicochetRobots.pdf) |
| 9 | **Show the way.** The lowest bidder moves the robots, and the next one tries if that fails. In the edition of 2013 a chip that nobody wins is shuffled back in. In 1999 it left the game, says a review | Proof by playing | Developer, Analysis (review of 1999) | [rules, 2013](https://www.riograndegames.com/wp-content/uploads/2013/02/RicochetRobots.pdf), [Schlee and Keirat](http://ftp.informatik.rwth-aachen.de/keirat/txt/R/Rasenrob.html) |
| 10 | **Leave the robots where they are.** The next round starts from there. The game ends when someone has 8, 6 or 5 chips, with two, three or four players. With more players, all chips are played | The end of one puzzle is the start of the next | Developer | [rules, 2013](https://www.riograndegames.com/wp-content/uploads/2013/02/RicochetRobots.pdf) |

Chance decides three things: the board, the chip, and at the start the robots. After that the robots' places come from the players' own solutions. All players have the same puzzle, so nobody is dealt a worse one. A German review puts it so: the target is drawn by chance, "aber alle spielen ja unter den exakt gleichen Voraussetzungen" (but all play under exactly the same conditions) ([Buhlmann, Cliquenabend](https://www.cliquenabend.de/spiele/164000-Ricochet-Robots-aka-Rasende-Roboter.html)).

## How many boards are there?

| Edition | Sections | Printed sides | Boards | Source |
| --- | --- | --- | --- | --- |
| 1999, Hans im Glück | 4 | 8, two of each colour mark | 96 | [Luding](https://luding.org/cgi-bin/GameData.py/DEgameid/9519) |
| 2003, second edition, "blue box" | 4 new ones, some sides with diagonal barriers | 8 | not said. Ours: 96 again | [DriftingDroids, changes](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/CHANGES.txt), [Spieletest](https://www.spieletest.at/gesellschaftsspiel/570/Ricochet-Robots) |
| 2013, Abacusspiele | 8, the old and the new ones | 16, four of each colour mark | 1,536 | [rules, 2013](https://www.riograndegames.com/wp-content/uploads/2013/02/RicochetRobots.pdf) |

Both numbers follow from one sum. With two sides for each colour mark there are 2 × 2 × 2 × 2 ways to choose the sides, and 6 orders around the middle. That makes 96. With four sides it is 256 × 6 = 1,536. A board that is only turned counts as the same one. We put all 96 together and turned them, and no two are alike (this page's own count, after [Board.java](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/src/driftingdroids/model/Board.java)). The rules ask beginners to leave out the coloured barriers, which let their own robot through and turn others aside. By our sum 486 of the 1,536 boards have none.

Someone who builds the board at random has an even chance of a repeat within 12 games with the first edition, and within 47 with that of 2013 (this page's own sum, after [rules, 2013](https://www.riograndegames.com/wp-content/uploads/2013/02/RicochetRobots.pdf)).

What a player sees again is more than that. There are 96 boards, but only 8 printed sides. Each side lies on the table in every second game. We come back to this [below](#learned-by-heart).

## How long is a round?

Here is what is known about the shortest solution of a random round:

| Who | What was solved | Average | 0 or 1 move | Fewer than 10 | Most moves found | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Publisher, 2013 | no numbers, a sentence | | | "Most situations" | "20 or more", "sometimes" | [rules, 2013](https://www.riograndegames.com/wp-content/uploads/2013/02/RicochetRobots.pdf) |
| Fogleman, 2011 and 2012 | "thousands of random games", about 39,000 by the chart | about 6.0 | about 4% | about 93% | 21 in "millions of games", later 22 | [Fogleman, 2011](https://fogleman.tumblr.com/post/10962311432/ricochet-robot), [slides, 2012](https://speakerdeck.com/fogleman/ricochet-robots-solver-algorithms) |
| Scherer, 2021 | "about 13.7 million" rounds on all boards from the standard quarters | 5.85 | 5.5% | 93.5% | 22, in two rounds | [evaluation.md](https://github.com/Lireer/ricochet-robot-solver/blob/f67f810e4825b2bd101744c649d7db63997ba623/evaluation.md), [its figure](https://github.com/Lireer/ricochet-robot-solver/blob/f67f810e4825b2bd101744c649d7db63997ba623/images/optimal_move_distribution.svg) |
| This page, a sample | 60,000 rounds on the 96 boards of 1999 | 6.04 | 5.4% | 92.1% | 19 | this page's own count, after [Board.java](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/src/driftingdroids/model/Board.java) |
| This page, complete | every position of all 96 boards, 1.02 trillion | 6.03 | 5.4% | 92.2% | 25 | this page's own count, after [Board.java](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/src/driftingdroids/model/Board.java) |

The averages for Fogleman, and the shares for Fogleman and Scherer, are ours. We measured the bars in their charts. Scherer's bars add up to 1 and give the average and the spread that the text names. In every row the robots stand at random, and a direct way is allowed.

Scherer's rounds are a little shorter than Fogleman's and ours. That is more than chance. If we add a third side for each colour mark, which came with a later edition, our average falls to 5.89. So Scherer may have had other boards. The page doesn't say which edition it means.

So the publisher's sentence is right about the middle and generous about the end. By our complete count only one round in about 80,000 needs 20 moves or more. What looks like 20 at the table often has a shorter way that nobody saw, we suspect. A reviewer writes that most solutions "have required at least 8 moves, and upwards of 15" ([iSlaytheDragon, 2014](https://islaythedragon.com/game-reviews/bouncin-off-the-walls-a-review-of-ricochet-robots/)). By our count the best way has 8 moves or more in 27% of all rounds.

### Not all targets are alike

Scherer notes that some pairs of board and target need 3.3 moves on average and others up to 12 ([evaluation.md](https://github.com/Lireer/ricochet-robot-solver/blob/f67f810e4825b2bd101744c649d7db63997ba623/evaluation.md)). Our complete count shows much the same: from 3.4 to 11.8. The averages of whole boards lie close together, between 5.6 and 6.4. The choice of the board hardly matters. The chip does (this page's own count, after [Board.java](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/src/driftingdroids/model/Board.java)).

In Scherer's figure the solver's way moves one robot in 35% of the rounds, two in 52%, three in 12% and all four in less than 1% ([figure](https://github.com/Lireer/ricochet-robot-solver/blob/f67f810e4825b2bd101744c649d7db63997ba623/images/optimal_move_distribution.svg)).

### Too short, too long

A generator on a computer would throw bad results away. A table can't do that, because nobody knows the shortest solution. So the rules deal with both ends during play.

**Too short.** The robot on the chip must turn at least once ([rules, 2013](https://www.riograndegames.com/wp-content/uploads/2013/02/RicochetRobots.pdf)). In 5.6% of our 60,000 random rounds this forbids the shortest way. Most of these would have needed a single move. With the rule there is no round of 0 or 1, and the average rises only from 6.04 to 6.16. Short rounds remain: 15% need two or three moves (this page's own count, after [Board.java](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/src/driftingdroids/model/Board.java)). Programs take different roads here:

- DriftingDroids tests each new round for a way of no move or one. A chip that gives such a round is put at the end of the heap, and the next one is drawn. If the robots are to be placed at random, they are placed again until the test is passed ([Board.java](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/src/driftingdroids/model/Board.java)).
- Heřt's game asks for two moves of the robot instead of a turn. The thesis itself says that this isn't fully the same as the original rule ([Heřt, 2026, section 1.2](https://dspace.cuni.cz/bitstream/handle/20.500.11956/213693/130476726.pdf?sequence=1&isAllowed=y)).
- The two solvers whose charts we measured count direct ways like any others, which explains the bar at 1 ([Fogleman, slides, 2012](https://speakerdeck.com/fogleman/ricochet-robots-solver-algorithms), [Scherer, 2021](https://github.com/Lireer/ricochet-robot-solver/blob/f67f810e4825b2bd101744c649d7db63997ba623/images/optimal_move_distribution.svg)).

**Too long.** The rules admit that rounds of 20 moves happen. They "are interesting as solitaire problems, but in a game, they hamper the game flow" ([rules, 2013](https://www.riograndegames.com/wp-content/uploads/2013/02/RicochetRobots.pdf)). So after some minutes without a bid the chip goes back. This is a test, too. It asks the only solver at hand, the people at the table.

## All positions

In December 2011 three researchers announced that the game is "strongly solved". That means that the best solution is known for every position. Their program worked backwards from the targets through "all one trillion" positions, in about a week on one computer ([Chen, Oon and Zhu, abstract](https://api.openalex.org/works/doi:10.3233/ICG-2011-34405)). We could read only the abstract, and it doesn't say which boards these were. A sum gives a hint. The three robots that aren't on the chip are interchangeable. Then one board and one coloured target have 656,239,500 positions, and the 96 boards of the first edition with all 17 targets have 1.02 trillion (this page's own sum, after [rules, 2013](https://www.riograndegames.com/wp-content/uploads/2013/02/RicochetRobots.pdf)).

In a forum they also named the longest round, says the author of DriftingDroids, who copied the message: "The maximum number of moves for any Ricochet Robots problem is 25" ([Henke, note on the hardest problem](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/fotos/hardest_ricochet_robots_problem_25moves.txt)). We couldn't open the forum itself. So we checked:

- Our solver needs 25 moves for the position that Henke gives, and 24 for an older record ([note on the 24 moves](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/fotos/hard_ricochet_robots_problem_24moves.txt); this page's own count).
- Both belong to the same board and the same target. We solved this target for all 656 million positions. Exactly two of them need 25 moves (this page's own count, after [Board.java](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/src/driftingdroids/model/Board.java)).
- We did the same for all 17 targets of all 96 boards. Nothing needs more than 25 moves, so the message is right for the first edition. The longest round takes between 16 and 25 moves, depending on the board. Only 18 of the 96 boards have one of more than 20 (this page's own count, after [Board.java](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/src/driftingdroids/model/Board.java)).
- Three boards reach 25: the one from the message, and two that differ from it only by one section turned over. The target is the same on all three. In the whole trillion, 29 positions need 25 moves (this page's own count, after [Board.java](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/src/driftingdroids/model/Board.java)).

Other walls allow more. One author of a solver reports a round of 27 moves, apparently from the boards of a puzzle site that is gone ([comment, 2023](https://news.ycombinator.com/item?id=37423811)). The author of an early solver showed a "non-standard board" with one of 81 ([forum, May 2007](https://www.ricochetrobots.com/phorum/read.php?f=4&i=1127&t=1127)).

Every one of the 1.02 trillion positions has a solution, by our count, too. A proof gives a hint why. On an empty rectangle three robots are enough to reach any square. Engels and Kamphans proved this in 2005 ([technical report, lemma 1](https://tizian.cs.uni-bonn.de/publications/ek-rrgin-05.pdf)). They also showed that with walls of any shape it can be very hard to find out whether a square can be reached. Fogleman had found no unsolvable position in 2011, after millions of games ([Fogleman, 2011](https://fogleman.tumblr.com/post/10962311432/ricochet-robot)).

## Where the robots stand

Every count above puts the robots down at random in each round. In the game this is true only once. Scherer suspected that this makes a difference, since robots "usually start from corners during a normal game" ([evaluation.md](https://github.com/Lireer/ricochet-robot-solver/blob/f67f810e4825b2bd101744c649d7db63997ba623/evaluation.md)). We played 2,400 whole games on random boards. In one version the robots stay where the last solution left them. In the other they are put down anew in each round, with the same boards and chips. A robot stands in a corner here if at least two sides of its square have a wall:

| Round | Average | 2 or 3 moves | More than 10 | Robots that stand in a corner | Source |
| --- | --- | --- | --- | --- | --- |
| First | 6.2 moves | 15% | 4% | 11% | this page's own model, after [Board.java](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/src/driftingdroids/model/Board.java) |
| Second | 6.5 | 13% | 6% | 42% | this page's own model, after [Board.java](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/src/driftingdroids/model/Board.java) |
| Third | 6.9 | 10% | 8% | 62% | this page's own model, after [Board.java](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/src/driftingdroids/model/Board.java) |
| Fourth | 7.0 | 9% | 8% | 73% | this page's own model, after [Board.java](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/src/driftingdroids/model/Board.java) |
| Sixth to seventeenth | **7.3** | 8% | **11%** | 82% | this page's own model, after [Board.java](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/src/driftingdroids/model/Board.java) |
| Robots put down anew, all rounds | 6.1 | 15% | 4% | 11% | this page's own model, after [Board.java](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/src/driftingdroids/model/Board.java) |

Scherer's suspicion was right. The game gets harder as it goes on, without any rule that says so. A robot that has moved stands beside something that stopped it, and most often in a corner. From there it can leave in only two directions. That is a part of the reason, and by the demo below about half of it. After about five rounds the change is complete. Short rounds are half as frequent then, and rounds of more than ten moves three times (this page's own model, after [Board.java](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/src/driftingdroids/model/Board.java)). People don't always find the shortest way, but that doesn't change it. With three needless moves after each round the later rounds are just as long.

So the averages in the table [above](#how-long-is-a-round), ours included, hold for the first round of a game. A whole game is a little harder than all of them say. No source that we could read gives numbers for this. The card game [SET](../set-card-game/README.md#why-the-table-gets-poorer) shows the same in another way. It isn't a law, though. It comes with targets in corners. We played 60 games of eight rounds on boards of our own with the targets on open squares. The first round took 10.9 moves on average, and rounds five to eight took 10.8. A quarter of these rounds weren't solved within 13 moves and count as 14 (this page's own model, after [Hůla et al., 2023](https://people.ciirc.cvut.cz/~janotmik/ICAART-23.pdf)).

The demo plays the same thing with three stones on a frozen pond, small enough for exact numbers. It also shows how one could have noticed it from random starts, and compares ten ways to go on between two rounds.

<div class="demo" data-demo="where-the-stones-come-to-rest" data-step="5" data-steps="4-10" markdown>

[Interactive demo: Where the stones come to rest, steps 4 to 10](../../demos/where-the-stones-come-to-rest.html#step=5&steps=4-10)

</div>

Gebser and co-authors did something similar on one printed board. They let a solver work through a long row of targets, each from the end of the last, and it was much faster than with fixed starts. They suspected that the regular order of their targets was the reason ([Gebser et al., 2013](https://www.tnt.uni-hannover.de/papers/data/1384/13-LPNMR-gejokaobsascsc13a.pdf)).

## What the corners do

What is it in the printed boards that makes the rounds come out so well? We made boards of our own and changed one thing at a time. All have a block in the middle and 16 or 17 targets. The *middle round* is the one with as many shorter rounds as longer ones:

| Boards | Walls | Middle round | 2 or 3 moves | More than 10 | Robot on the chip alone | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Printed, first edition | 42 | 6 moves | 15% | 4% | 34% | this page's own model, after [Board.java](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/src/driftingdroids/model/Board.java) |
| Our own: same parts, corners at random places, not touching | 42 | 6 | 14% | 5% | 37% | this page's own model, after [Board.java](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/src/driftingdroids/model/Board.java) |
| The same without the walls on the outer edge | 34 | 6 | 11% | 2% | 14% | this page's own model, after [Board.java](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/src/driftingdroids/model/Board.java) |
| The same with twice as many of them | 50 | 7 | 13% | 9% | 40% | this page's own model, after [Board.java](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/src/driftingdroids/model/Board.java) |
| The same with 16 more corners that hold no target | 74 | 7 | 10% | 17% | 37% | this page's own model, after [Board.java](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/src/driftingdroids/model/Board.java) |
| Hůla and others' recipe, with our block | 48 | 7 | 13% | 12% | 35% | this page's own model, after [Hůla et al., 2023](https://people.ciirc.cvut.cz/~janotmik/ICAART-23.pdf) |
| Our own, but the targets stand on open squares | 42 | **11** | 0.4% | **55%** | 1% | this page's own model, after [Board.java](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/src/driftingdroids/model/Board.java) |
| Single walls instead of corners, targets on open squares | 42 | 11 | 0.4% | 52% | 1% | this page's own model, after [Board.java](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/src/driftingdroids/model/Board.java) |
| No walls at all but the block, targets anywhere | 0 | 10 | 5% | 43% | 3% | this page's own model, after [rules, 2013](https://www.riograndegames.com/wp-content/uploads/2013/02/RicochetRobots.pdf) |

Three things can be read from it:

- **The target needs a place to stop.** A corner stops a robot from two sides. On an open square another robot must stand in the right place first. That nearly doubles the length and leaves almost nothing for one robot alone. How the walls are arranged elsewhere hardly matters: scattered single walls give the same numbers as corners (this page's own model, after [Hůla et al., 2023](https://people.ciirc.cvut.cz/~janotmik/ICAART-23.pdf)).
- **The small walls on the edge open ways for one robot.** Without them the robot on the chip gets home alone in 14% of the rounds, with them in 37%. They are only 8 of the 42 walls (this page's own model, after [Board.java](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/src/driftingdroids/model/Board.java)).
- **More walls make longer rounds, not shorter ones,** as long as every target has its corner. A robot stops more often, so it gets less far with one move (this page's own model, after [Board.java](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/src/driftingdroids/model/Board.java)).

By these numbers the printed boards aren't special. Corners thrown down at random, with the same parts, give nearly the same rounds, with a few more long ones. It is the list of parts that counts, more than their places.

## Boards from programs

| Who | What stays as in print | What is drawn | What is tested | Source |
| --- | --- | --- | --- | --- |
| Players of ricochetrobots.com, April 2005, a proposal | As many walls in each quarter as in the original, in pairs that form corners | Where each corner goes | How many walls may meet in a point, and that the board stays in one piece. If ten tries in a row fail, start again | [forum](https://www.ricochetrobots.com/phorum/read.php?f=4&i=521&t=521) |
| "Mack", who runs that site, April 2005 | Not said | "All the walls" | Nothing at first. Then came boards whose target was walled in on all four sides, and a repair within days | [forum, May 2005](https://www.ricochetrobots.com/phorum/read.php?f=4&i=586&t=586), [April 2005](https://www.ricochetrobots.com/phorum/read.php?f=4&i=561&t=561) |
| Hůla and others, 2023 | Corners with targets | One of eight corners in each of 16 blocks of 2 by 2, four walls on each edge, the robots and the target | Nothing. The solver stops after 60 seconds | [Hůla et al., 2023](https://people.ciirc.cvut.cz/~janotmik/ICAART-23.pdf) |
| Heřt, 2026 | Block in the middle, 16 coloured targets in corners, four in each quarter, and the vortex | Three more walls in each quarter, a square that stops every robot, a one-way wall, then the targets | Two free squares before both open sides of each target, and every square connected with every other. Up to 50 attempts | [Heřt, 2026, chapter 4](https://dspace.cuni.cz/bitstream/handle/20.500.11956/213693/130476726.pdf?sequence=1&isAllowed=y) |

Hůla and co-authors wanted to avoid "ad-hoc decisions" and followed a pattern that they saw in "publicly available games". Lanes without any wall run between their blocks from edge to edge ([Hůla et al., 2023](https://people.ciirc.cvut.cz/~janotmik/ICAART-23.pdf)). The printed boards of 1999 don't have this pattern. Only half of their 34 corners would lie in such blocks. Outside the block in the middle, a printed board has between 1 and 6 rows and columns without a wall. Theirs have at least 8. They also have 16 walls on the edge, twice as many as in print, and three times as many rounds of more than ten moves (this page's own count, after [Board.java](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/src/driftingdroids/model/Board.java)). Even so, their boards agree with the printed ones in one respect. In their million rounds the robot on the chip needed no help in about 33% ([Hůla et al., 2023](https://people.ciirc.cvut.cz/~janotmik/ICAART-23.pdf)). Scherer's 35% on printed boards is close to that ([figure](https://github.com/Lireer/ricochet-robot-solver/blob/f67f810e4825b2bd101744c649d7db63997ba623/images/optimal_move_distribution.svg)).

Read to the letter, their recipe has a gap. Two neighbouring walls on the edge and a corner behind them can close a square on all four sides. In our model this happens on four of ten boards, and a robot that starts in such a square can never leave it. The paper doesn't say whether these boards were kept out (this page's own model, after [Hůla et al., 2023](https://people.ciirc.cvut.cz/~janotmik/ICAART-23.pdf)). Our own rule, that corners must not touch other walls, avoids it. We solved one target on each of 15 such boards completely, and every position has a solution (this page's own count, after [Board.java](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/src/driftingdroids/model/Board.java)).

Heřt is the one who says what a test doesn't show. The check for connected squares looks at neighbours, not at robots that slide. It guarantees neither that a target can be reached nor how hard it is ([Heřt, 2026, section 4.5](https://dspace.cuni.cz/bitstream/handle/20.500.11956/213693/130476726.pdf?sequence=1&isAllowed=y)). On 100 such boards, one solver found the shortest way for 1,628 of 1,700 rounds. They had 5.6 moves on average. The other 72 hit a limit of the program, and they were probably the long ones ([Heřt, 2026, chapter 9](https://dspace.cuni.cz/bitstream/handle/20.500.11956/213693/130476726.pdf?sequence=1&isAllowed=y)).

## Learned by heart

The site ricochetrobots.com, run by someone who signs as Mack, has had daily puzzles since December 2003 at the latest ([early high scores](https://www.ricochetrobots.com/AllTimeHighScoresBeforeRandomBoards.html)). One of them is the "speed board". There you solve as many rounds as you can in two minutes ([forum, July 2005](https://www.ricochetrobots.com/phorum/read.php?f=4&i=667&t=667)). At first it used the printed boards. In the spring of 2005 the best players had a problem with it:

- "I am beginning to memorize all the boards, and that kinda defies the whole RR idea", wrote one of them. The same post asks for "a brand new random board" each time, and notes that only the seed has to be sent ([forum, April 2005](https://www.ricochetrobots.com/phorum/read.php?f=4&i=521&t=521)).
- "It's pattern recognition, rather than problem solving", wrote another ([forum, March 2005](https://www.ricochetrobots.com/phorum/read.php?f=4&i=469&t=469)).

Five days after the request a first version of random boards was there for testing. In May the speed board changed over to them ([forum, April 2005](https://www.ricochetrobots.com/phorum/read.php?f=4&i=521&t=521), [May 2005](https://www.ricochetrobots.com/phorum/read.php?f=4&i=586&t=586)). The players didn't agree about the result:

| Opinion | Reason given | Source |
| --- | --- | --- |
| For | Old boards make you look for a way that you have seen before. Now "one has to explore every single possibility" | [forum, May 2005](https://www.ricochetrobots.com/phorum/read.php?f=4&i=586&t=586) |
| For, though it hurt | "I only hate them because I suck at them". This player had been good on the old boards and fell in the ranking | [forum, May 2005](https://www.ricochetrobots.com/phorum/read.php?f=4&i=586&t=586) |
| Against | It is "a simply new game", and no practice for the original one | [forum, May 2005](https://www.ricochetrobots.com/phorum/read.php?f=4&i=586&t=586) |

Two remarks by others touch on this. Gebser and co-authors note that people get better during a game, "because they gather knowledge about the board at hand" ([Gebser et al., 2013](https://www.tnt.uni-hannover.de/papers/data/1384/13-LPNMR-gejokaobsascsc13a.pdf)). A reviewer doesn't worry: a solution can be quite different if a robot stands one square further on, so nobody can "solve" a board once and for all ([iSlaytheDragon, 2014](https://islaythedragon.com/game-reviews/bouncin-off-the-walls-a-review-of-ricochet-robots/)). Both can be true. What the players learned wasn't solutions, but the ways into each target, and those are printed on 8 sides.

The demo tries this with four mats that are printed on both sides, and a skunk that walks across them to its supper. The 96 yards last long, but all eight sides have been seen by evening 5 on average. From then on most yards are new only where two mats meet. The mats, the skunk and the counts are the demo's own.

<div class="demo" data-demo="the-skunk-knows-this-corner" data-step="5" data-steps="1-10" markdown>

[Interactive demo: the skunk knows this corner, steps 1 to 10](../../demos/the-skunk-knows-this-corner.html#step=5&steps=1-10)

</div>

## How people find solutions

One study is about people who play the game. It is by Butko, Lehmann and Ramenzoni, 2005, and several of the papers here cite it, for example [Hůla et al., 2023](https://people.ciirc.cvut.cz/~janotmik/ICAART-23.pdf). Its address didn't answer, so we can't report it. What is left are players' own accounts:

- **Backwards.** "I generally solve the puzzle 'backwards', looking at how the robot can approach the goal", writes Kevin Cox, who also wrote a solver ([comment, 2023](https://news.ycombinator.com/item?id=37423811)). The review at Cliquenabend gives the same advice, and to try the robot on the chip alone first ([Buhlmann](https://www.cliquenabend.de/spiele/164000-Ricochet-Robots-aka-Rasende-Roboter.html)). By Scherer's figure that is enough in about a third of the rounds ([figure](https://github.com/Lireer/ricochet-robot-solver/blob/f67f810e4825b2bd101744c649d7db63997ba623/images/optimal_move_distribution.svg)).
- **Fast, but not the best.** A strong player solved 23 speed boards in two minutes, "roughly every 5 seconds", with about 8 moves on average ([forum, March 2005](https://www.ricochetrobots.com/phorum/read.php?f=4&i=469&t=469)). The best way in a random round has about 6 ([above](#how-long-is-a-round)).
- **One round can stop everybody.** On one day 33 people solved exactly 11 speed boards. "Number 12 was the killer" ([forum, July 2005](https://www.ricochetrobots.com/phorum/read.php?f=4&i=667&t=667)).
- **Easy rounds have a use.** Everybody has the same puzzle, but not the same practice. Cox lets a new player win ties. Nearly every game has some easy rounds, and this way the new player gets a few chips ([comment, 2023](https://news.ycombinator.com/item?id=37423811)). By our model a game of 17 chips has one or two rounds of two or three moves (this page's own model, after [Board.java](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/src/driftingdroids/model/Board.java)).
- **Length isn't difficulty.** For the site's hard daily puzzle, one player found the best solution in 68 seconds and the next one took 28 minutes ([forum, February 2015](https://www.ricochetrobots.com/phorum/read.php?f=4&i=2745&t=2745)). The fastest times on its list are under 5 seconds for solutions of 17 moves ([high scores](https://www.ricochetrobots.com/php/all_time_high_scores.php)). A long way can be easy to see if one robot goes most of it: a solution of 16 moves ended with a "12 move straight shot" ([forum, May 2005](https://www.ricochetrobots.com/phorum/read.php?f=4&i=640&t=640)).

None of this is an experiment. The list holds the best results of twenty years of daily puzzles.

## What the sources don't say

No source that we could read says how Randolph drew the sides, whether they were tested with a computer, or why there are eight. We don't know who chose the walls of the later sections. The abstract of 2011 doesn't give the distribution of all solutions, and doesn't name the edition. How the random boards of ricochetrobots.com are made today isn't documented. We found no study of how long people take for rounds of a known length. And our numbers hold for boards without diagonal barriers. For the others we found none.

## Versions

| When | What changed | Source |
| --- | --- | --- |
| 1999 | *Rasende Roboter*: 4 sections, 96 boards, 17 chips, 4 robots. A chip that nobody wins leaves the game | [Luding](https://luding.org/cgi-bin/GameData.py/DEgameid/9519), [Schlee and Keirat](http://ftp.informatik.rwth-aachen.de/keirat/txt/R/Rasenrob.html) |
| 2003 | Second edition: 4 new sections with diagonal barriers on some sides, and a black robot that is only an obstacle, except for the vortex | [DriftingDroids, changes](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/CHANGES.txt), [Spieletest](https://www.spieletest.at/gesellschaftsspiel/570/Ricochet-Robots), [rules, 2013](https://www.riograndegames.com/wp-content/uploads/2013/02/RicochetRobots.pdf) |
| 2005 | ricochetrobots.com replaces the printed boards of its speed board with random ones | [forum](https://www.ricochetrobots.com/phorum/read.php?f=4&i=586&t=586) |
| 2011 | All positions solved | [Chen, Oon and Zhu, abstract](https://api.openalex.org/works/doi:10.3233/ICG-2011-34405) |
| 2013 | Edition with 8 sections and 1,536 boards. A chip that nobody wins goes back into the heap | [rules, 2013](https://www.riograndegames.com/wp-content/uploads/2013/02/RicochetRobots.pdf) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| If nobody can test a result before it is played, write the test into the rules: say what happens when it is too easy, and what when nobody finds a way | [`PUZZ-11`](../../specific/puzzles/README.md#PUZZ-11), [`TAX-4`](../../general/taxonomy.md#TAX-4) | [rules, 2013](https://www.riograndegames.com/wp-content/uploads/2013/02/RicochetRobots.pdf) |
| Put a goal where a piece can come to rest. If things slide until something stops them, give every goal a wall on two sides | [`PUZZ-47`](../../specific/puzzles/README.md#PUZZ-47) | [Hůla et al., 2023](https://people.ciirc.cvut.cz/~janotmik/ICAART-23.pdf), [Heřt, 2026](https://dspace.cuni.cz/bitstream/handle/20.500.11956/213693/130476726.pdf?sequence=1&isAllowed=y) |
| Let all versions of a piece carry the same required things. Then every way to join them is complete, and nobody has to check | [`TAX-19`](../../general/taxonomy.md#TAX-19), [`ITEM-5`](../../specific/items/README.md#ITEM-5) | [rules, 2013](https://www.riograndegames.com/wp-content/uploads/2013/02/RicochetRobots.pdf) |
| Count what players see again, not how many combinations there are. 96 boards were 8 things to learn | [`SEED-16`](../../general/randomness.md#SEED-16), [`TAX-6`](../../general/taxonomy.md#TAX-6) | [forum, April 2005](https://www.ricochetrobots.com/phorum/read.php?f=4&i=521&t=521), [Gebser et al., 2013](https://www.tnt.uni-hannover.de/papers/data/1384/13-LPNMR-gejokaobsascsc13a.pdf) |
| When you replace known places with random ones, expect some of your best players to mind. Keep the old ones for them | [`TAX-77`](../../general/taxonomy.md#TAX-77), [`TAX-70`](../../general/taxonomy.md#TAX-70) | [forum, May 2005](https://www.ricochetrobots.com/phorum/read.php?f=4&i=586&t=586) |
| Measure a generator in the states that play leaves behind, too, not only from random starts | [`PUZZ-48`](../../specific/puzzles/README.md#PUZZ-48) | [Scherer, 2021](https://github.com/Lireer/ricochet-robot-solver/blob/f67f810e4825b2bd101744c649d7db63997ba623/evaluation.md), [Gebser et al., 2013](https://www.tnt.uni-hannover.de/papers/data/1384/13-LPNMR-gejokaobsascsc13a.pdf) |
| Say what your test doesn't prove. Connected squares don't mean that a sliding robot gets there | [`PUZZ-1`](../../specific/puzzles/README.md#PUZZ-1), [`DUNG-3`](../../specific/dungeons/README.md#DUNG-3) | [Heřt, 2026](https://dspace.cuni.cz/bitstream/handle/20.500.11956/213693/130476726.pdf?sequence=1&isAllowed=y), [forum, April 2005](https://www.ricochetrobots.com/phorum/read.php?f=4&i=561&t=561) |
| In a row of puzzles against the clock, give players a way past the one that they can't solve | [`PUZZ-49`](../../specific/puzzles/README.md#PUZZ-49) | [rules, 2013](https://www.riograndegames.com/wp-content/uploads/2013/02/RicochetRobots.pdf), [forum, July 2005](https://www.ricochetrobots.com/phorum/read.php?f=4&i=667&t=667) |

## How our counts were made

- **The printed sides** were read by a program from the source of DriftingDroids, which is under the GPL. As a check we compared four of the eight sides of 1999 with a board that the makers of the solver clingo give under the MIT licence. All 42 walls agree ([Board.java](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/src/driftingdroids/model/Board.java), [clingo, board.lp](https://github.com/potassco/clingo/blob/21894154b673ec1b0f1f04fe487847537a6d86c7/examples/clingo/robots/board.lp)). Sides with diagonal barriers were left out, because the solver behind that file doesn't handle them.
- **Single rounds** were solved by a search that goes one move deeper each time, as in [Fogleman's slides](https://speakerdeck.com/fogleman/ricochet-robots-solver-algorithms). It drops a line when the robot on the chip couldn't get home in time even if it might stop anywhere. The robots of the 60,000 rounds stand on any four squares, as in Fogleman's and Scherer's counts. In all other models they don't start on targets.
- **All positions** of one board and target were solved backwards. For each place of the three helpers, one row of 256 bits says from which squares the robot on the chip gets home in so many moves. One target takes about ten seconds, and all 96 boards took two hours on two cores of a shared machine. The result was compared with the sample. The two records and six positions drawn at random were solved once more with the search above, and all eight agree. A third program, written apart for a review of this page, counted six pairs of a board and a target again, among them the three with 25 moves. Its numbers are the same for every length (method after [Chen, Oon and Zhu, abstract](https://api.openalex.org/works/doi:10.3233/ICG-2011-34405)).
- **Games** use the rule that the robot must turn. Of several shortest solutions a random one is played. People don't always play the shortest, so their robots may end elsewhere ([rules, 2013](https://www.riograndegames.com/wp-content/uploads/2013/02/RicochetRobots.pdf)).
- **Our own boards** have four corners in each quarter and five in one, all at random squares that don't touch the edge, the block or another corner, and two walls on the edge of each quarter. Each row stands for 1,500 to 60,000 rounds. The search stopped after 14 moves, or after 11 or 12 for the last three rows. Rounds that weren't solved by then count as more than ten (after [Board.java](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/src/driftingdroids/model/Board.java)).
- **A second program**, written apart in another language, with its own boards and a plain search forwards, gave the same picture. Of 2,000 printed rounds, 5.4% needed 0 or 1 move and 34% one robot alone. Open targets left four of five rounds unsolved after eight moves, corners one of six. In 60 whole games, 17% of the rounds from the second on needed more than nine moves, against 7% with robots put down anew (this page's own check, after [Board.java](https://github.com/smack42/DriftingDroids/blob/1a0864ca3b2e1206f9f22c7fe93c58a972c09984/src/driftingdroids/model/Board.java)).

## Open-source implementations

- `5` [smack42/DriftingDroids](https://github.com/smack42/DriftingDroids) (Java, GPL-3.0): the printed sides as data, an exact solver, an editor for own boards.
- `4` [kevincox/ricochetrobots](https://gitlab.com/kevincox/ricochetrobots) (Rust, Apache 2.0): a fast solver for the browser, also with diagonal barriers. Its author describes it in [a post](https://kevincox.ca/2023/09/02/ricochet-robots-solver/).
- `4` [potassco/clingo, robots example](https://github.com/potassco/clingo/tree/21894154b673ec1b0f1f04fe487847537a6d86c7/examples/clingo/robots) (MIT): the game in a few lines of logic, with one printed board.
