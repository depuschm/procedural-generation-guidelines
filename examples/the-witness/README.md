# The Witness

The Witness is a puzzle game by Thekla, Inc., Jonathan Blow's studio. It came out on 26 January 2016 for Windows and the PlayStation 4, and later for the Xbox One, macOS and iOS. The player explores an island and solves more than 650 puzzles, most of them on grids shown on panels around the island ([Wikipedia, The Witness](https://en.wikipedia.org/wiki/The_Witness_%282016_video_game%29)). The vast majority were made by hand by Blow and his team ([Boris the Brave, 2026](https://www.boristhebrave.com/2026/11/13/procedural-puzzle-generation-in-the-witness/)). The exception is an optional section inside the mountain, which players call "the Challenge": about a dozen puzzles to solve in about seven minutes, while two pieces by Grieg play ([Wikipedia, The Witness](https://en.wikipedia.org/wiki/The_Witness_%282016_video_game%29)). It is the only timed section of the game. Its puzzles are generated at random, so that players can't simply memorise the answers ([Boris the Brave, 2026](https://www.boristhebrave.com/2026/11/13/procedural-puzzle-generation-in-the-witness/)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

Its generator is worth studying for three reasons. First, it is the simplest kind of generator that can guarantee a puzzle is solvable. It places random elements on a grid, asks a solver whether the result has a solution, and tries again if not. Second, it uses the same loop to make puzzles that have no solution, by inverting the test. Third, it shows the limits of this approach: there is little attempt to make the puzzles easy or hard, and the result falls short of the average hand-made puzzle in the game ([Boris the Brave, 2026](https://www.boristhebrave.com/2026/11/13/procedural-puzzle-generation-in-the-witness/)).

A note on evidence: no source written by Thekla about the generator was found. According to Boris the Brave, Blow showed the key code of the Challenge on a stream in 2025; Boris read it and summarised each puzzle's rules in November 2026 (Analysis). The basic facts about the game and the Challenge come from Wikipedia (Wiki). The code is from the version that Blow streamed. No source says whether it changed between the platforms.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Thekla, Inc. (Jonathan Blow). Windows and PlayStation 4 on 26 January 2016, Xbox One in September 2016, macOS and iOS in 2017 | [Wikipedia, The Witness](https://en.wikipedia.org/wiki/The_Witness_%282016_video_game%29) |
| Generates | The puzzles of the Challenge: line puzzles on grids, with their cut edges, dots, coloured squares, stars, shapes and triangles ([puzzles](../../specific/puzzles/README.md), game bits in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers)). The rest of the game's puzzles were made by hand | [Boris the Brave, 2026](https://www.boristhebrave.com/2026/11/13/procedural-puzzle-generation-in-the-witness/), [Wikipedia, The Witness](https://en.wikipedia.org/wiki/The_Witness_%282016_video_game%29) |
| When | During play, inside the Challenge. The puzzles are random so that players can't simply memorise the answers | [Boris the Brave, 2026](https://www.boristhebrave.com/2026/11/13/procedural-puzzle-generation-in-the-witness/) |
| Seed | No source describes a seed | [Boris the Brave, 2026](https://www.boristhebrave.com/2026/11/13/procedural-puzzle-generation-in-the-witness/) |
| Approach | Generate and test: a short random recipe for each puzzle, then a check for a solution, repeated until the check passes | [Boris the Brave, 2026](https://www.boristhebrave.com/2026/11/13/procedural-puzzle-generation-in-the-witness/), [taxonomy](../../general/taxonomy.md) |

## Adopted references

- `7` [Procedural Puzzle Generation in The Witness](https://www.boristhebrave.com/2026/11/13/procedural-puzzle-generation-in-the-witness/) (Boris the Brave, November 2026; Analysis of the code Blow showed on stream): the recipe of every puzzle in the Challenge, with a picture of each, and how the unsolvable ones are made. **Start here.**
- `5` [The Witness (2016 video game)](https://en.wikipedia.org/wiki/The_Witness_%282016_video_game%29) (Wikipedia; Wiki): the game, its release, its more than 650 puzzles, and the Challenge.

## How it works

The Challenge as Boris the Brave describes the streamed code. Each puzzle's name in the code starts with `lotus_`, the code name of the section.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | The loop. A simple random generator places a puzzle's elements, and the game checks whether the puzzle has a solution. If it doesn't, the game generates another. Nothing steers the puzzles toward a difficulty, as long as they can be solved, so a player may get one that is very hard or one that is very quick | [Puzzles: solvability](../../specific/puzzles/README.md#solvability-and-uniqueness) | Analysis | [Boris the Brave, 2026](https://www.boristhebrave.com/2026/11/13/procedural-puzzle-generation-in-the-witness/) |
| 2 | Mazes. A grid of a fixed size, 4 × 4 (nine squares) or 8 × 8, with a fixed number of edges cut at random: 9 in the small one, 57 in the large one. The picks can repeat, so a puzzle may have fewer distinct cuts than that number | [Randomness](../../general/randomness.md) | Analysis | [Boris the Brave, 2026](https://www.boristhebrave.com/2026/11/13/procedural-puzzle-generation-in-the-witness/) |
| 3 | Coloured squares. A 5 × 5 grid with seven white and four black squares placed at random, where picks can repeat. The line must separate the squares by colour | [Randomness](../../general/randomness.md) | Analysis, Wiki | [Boris the Brave, 2026](https://www.boristhebrave.com/2026/11/13/procedural-puzzle-generation-in-the-witness/), [Wikipedia, The Witness](https://en.wikipedia.org/wiki/The_Witness_%282016_video_game%29) |
| 4 | Dots, placed with a later section in mind. A 6 × 6 grid with 25 random cuts and two hexagonal dots that the line must touch, never next to the start or the end, because that would make the gates section later on too easy | [Puzzles](../../specific/puzzles/README.md) | Analysis | [Boris the Brave, 2026](https://www.boristhebrave.com/2026/11/13/procedural-puzzle-generation-in-the-witness/) |
| 5 | Mixed puzzles, tuned by hand. One has two stars at least three steps apart (by Manhattan distance), two random shapes and eight cuts. A comment in the code says that cuts and shapes alone were too boring, and too hard with three shapes. Others mix cuts with stars and dots, or put coloured dots on a 7 × 7 grid with two starting points in 180-degree symmetry | [Puzzles](../../specific/puzzles/README.md) | Analysis | [Boris the Brave, 2026](https://www.boristhebrave.com/2026/11/13/procedural-puzzle-generation-in-the-witness/) |
| 6 | Unsolvable puzzles on purpose. In a set of three panels (`onlyone`), two are always unsolvable. The same loop makes them by inverting its final test, keeping puzzles that have no solution. For a similar set in three colours, the game also rejects patterns that are too obviously unsolvable, even when it wants an unsolvable puzzle | [Puzzles: solvability](../../specific/puzzles/README.md#solvability-and-uniqueness) | Analysis | [Boris the Brave, 2026](https://www.boristhebrave.com/2026/11/13/procedural-puzzle-generation-in-the-witness/) |
| 7 | Triangles (`gates_decoy` in the code). A 5 × 5 grid with six or eight cells of triangles. Each cell holds one triangle with a chance of 50%, two with 35%, and three otherwise. Two picks can land on the same cell, so there may be fewer | [Randomness](../../general/randomness.md) | Analysis | [Boris the Brave, 2026](https://www.boristhebrave.com/2026/11/13/procedural-puzzle-generation-in-the-witness/) |
| 8 | Cylinders. A 6 × 7 grid that wraps around horizontally, always drawn with two paths half a turn apart. Two random choices decide whether both paths start at the bottom and whether they turn the same way. Eight dots, or three white and three black squares, are added | [Randomness](../../general/randomness.md) | Analysis | [Boris the Brave, 2026](https://www.boristhebrave.com/2026/11/13/procedural-puzzle-generation-in-the-witness/) |
| 9 | The result. Boris finds the generated puzzles worse than the average of the game, and says that players rush too much to notice. In his view, generating puzzles with real "aha" moments is still an unsolved problem | [Puzzles: difficulty](../../specific/puzzles/README.md#difficulty) | Analysis | [Boris the Brave, 2026](https://www.boristhebrave.com/2026/11/13/procedural-puzzle-generation-in-the-witness/) |

The demo below follows [Boris the Brave's account of the Challenge](https://www.boristhebrave.com/2026/11/13/procedural-puzzle-generation-in-the-witness/) with a line puzzle of its own: cut edges, knots that the line must pass through and numbered cells take the place of the game's symbols. It shows a recipe of random picks, a solver, the generate-and-test loop, how rare solvable candidates become as elements are added, a placement rule, decoys made by inverting the test and filtered for obvious ones, the lack of any steering towards a difficulty, and a new timed set on every attempt.

<div class="demo" data-demo="path-puzzles" data-step="4" data-steps="1-10" markdown>

[Interactive demo: path puzzles by generate and test, steps 1 to 10](../../demos/path-puzzles.html#step=4&steps=1-10)

</div>

## Versions

| Version | What changed in generation | Source |
| --- | --- | --- |
| Release (January 2016) | The Challenge with about a dozen generated puzzles, in a section timed to two pieces by Grieg | [Wikipedia, The Witness](https://en.wikipedia.org/wiki/The_Witness_%282016_video_game%29) |
| Other platforms (2016 and 2017) | Xbox One, NVIDIA Shield, macOS and iOS versions. No source describes a change to the Challenge | [Wikipedia, The Witness](https://en.wikipedia.org/wiki/The_Witness_%282016_video_game%29) |
| Stream (2025) | Blow shows the key code of the Challenge, which Boris the Brave summarises in November 2026 | [Boris the Brave, 2026](https://www.boristhebrave.com/2026/11/13/procedural-puzzle-generation-in-the-witness/) |

## Lessons

What other generators can learn from this one. Lessons that no rule covers yet name the page they belong to.

| Lesson | Related rules | Source |
| --- | --- | --- |
| Check every generated puzzle with a solver before the player sees it, even when the recipe is a few random picks | [`PUZZ-1`](../../specific/puzzles/README.md#PUZZ-1) | [Boris the Brave, 2026](https://www.boristhebrave.com/2026/11/13/procedural-puzzle-generation-in-the-witness/) |
| Generate puzzles anew where players would otherwise memorise the answers, such as a section they must retry against a clock | [`SEED-16`](../../general/randomness.md#SEED-16) | [Boris the Brave, 2026](https://www.boristhebrave.com/2026/11/13/procedural-puzzle-generation-in-the-witness/) |
| Make an unsolvable decoy with the same loop by inverting its test, and reject decoys whose failure shows at a glance | [Puzzles](../../specific/puzzles/README.md): no rule yet | [Boris the Brave, 2026](https://www.boristhebrave.com/2026/11/13/procedural-puzzle-generation-in-the-witness/) |
| Constrain random placement where it would weaken a later puzzle, such as dots next to the start or the end | [Puzzles](../../specific/puzzles/README.md): no rule yet | [Boris the Brave, 2026](https://www.boristhebrave.com/2026/11/13/procedural-puzzle-generation-in-the-witness/) |
| Expect solvable random puzzles to be plainer than hand-made ones, and use them where variety matters more than insight | [`DESIGN-3`](../../specific/game-design/README.md#DESIGN-3) | [Boris the Brave, 2026](https://www.boristhebrave.com/2026/11/13/procedural-puzzle-generation-in-the-witness/) |
