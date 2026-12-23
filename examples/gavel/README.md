# GAVEL: board games changed by a language model

GAVEL (Games via Evolution and Language Models) isn't a game but a research program of 2024 that makes new rules for board games. A game is a short text. The program cuts one piece out of that text, and a language model writes another in its place. Then the program plays the new game against itself, and keeps it if it is the best of its kind so far. The authors are Graham Todd, Alexander Padula, Matthew Stephenson, Éric Piette, Dennis Soemers and Julian Togelius ([Todd et al., 2024](https://arxiv.org/abs/2407.09388)).

Each half does what the other can't. The model has read 574 known games, so its changes mostly fit the language, but nothing tells it whether a game is any good. The search can tell broken games from working ones, but it has to get its changes from somewhere. For a game maker the most useful part is where the automatic tests stop. A third of the games that passed had the full mark (this page's calculation), and people had to pick the good ones ([Todd et al., 2024](https://arxiv.org/abs/2407.09388)).

Neighbouring pages: [Yavalath](../yavalath/README.md) is the best-known game of Ludi, an earlier search over rules without a language model, and one of the games that GAVEL starts from. [Ludii's reconstructions](../ludii-reconstructions/README.md) use the same rule language for lost games. [METAGAME](../metagame/README.md) draws rules from a grammar, [GVGAI](../gvgai/README.md) searches rules for small arcade games, and [MarioGPT](../mario-gpt/README.md) lets a language model rewrite levels. [Game rules and whole games](../../specific/game-design/README.md) compares the methods.

**Terms.** A ludeme is a building block of rules in the language of Ludii, a free system that plays board games: "step", "hop", "board". A fill is a new piece of text that the model writes into a gap. The grid is the store of kept games, called the archive in the paper; each of its squares holds one game. A concept is a yes-or-no fact that Ludii finds out about a game, such as whether it has captures. MCTS (Monte Carlo tree search) is a player that tries many random continuations and prefers the moves that went well. The mark is the paper's fitness.

**What this page rests on.** All sources are by the makers. The steps follow the second version of the paper and the public code at commit `1a849c3` of 30 October 2024. The repository also holds the saved grids of the paper's runs. This page read them as data and ran none of GAVEL's code. "This page's calculation" marks a number worked out from them, and "this page's reading" a conclusion that no source states. The averages worked out from the saved grids at round 500 equal those in the paper's table. Where paper and code differ, [a table below](#where-the-paper-and-the-public-code-differ) says so.

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

## At a glance

| | | Source |
| --- | --- | --- |
| Makers and dates | Six researchers at New York University, ETH Zurich, Flinders University, UCLouvain and Maastricht University. Paper on arXiv in July 2024 and at the NeurIPS conference in the same year (Developer) | [Todd et al., 2024](https://arxiv.org/abs/2407.09388), [NeurIPS version](https://proceedings.neurips.cc/paper_files/paper/2024/file/c7b04e4e13bb77996d3ae2ff667231ac-Paper-Conference.pdf) |
| Generates | The rules of whole board games: board, pieces, start, moves and endings ([game rules and whole games](../../specific/game-design/README.md), the game design layer of the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers)) (Developer) | [Todd et al., 2024](https://arxiv.org/abs/2407.09388) |
| When | Before anybody plays, in runs of about 48 hours on one graphics card (Developer) | [Todd et al., 2024](https://arxiv.org/abs/2407.09388) |
| Seed | One for each run (1, 2 and 3), for the picks and the model. The code passes none to the test games, whose players think by the clock, so a run can't be repeated exactly (this page's reading). Instead the grid is saved every 20 rounds, and each game in it carries all its ancestors (Developer: source code) | [evolution.py](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/evolution.py), [java_api.py](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/java_api.py) |
| Approach | [Search-based](../../general/search-based.md), with MAP-Elites, a search that keeps the best result of every kind; the changes come from a [trained model](../../general/machine-learning.md) (Developer) | [Todd et al., 2024](https://arxiv.org/abs/2407.09388) |
| Data-driven | Learns from 574 games in Ludii's language and starts from 14 others (Developer) | [Todd et al., 2024](https://arxiv.org/abs/2407.09388), [training games](https://huggingface.co/datasets/LudiiLMs/code-llama-13b-fitm-mask-heldout-1-epoch-base-data) |
| Licence | The paper is under CC BY 4.0. The repository names no licence for GAVEL's own code (this page's reading). The copy of Ludii in it is under CC BY-NC-ND 4.0, and so are the known games, by the paper (Developer) | [Todd et al., 2024](https://arxiv.org/abs/2407.09388), [README](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/README.md), [Ludii's LICENSE](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/ludii_fork/LICENSE) |

## Adopted references

- `7` [GAVEL: Generating Games Via Evolution and Language Models](https://arxiv.org/abs/2407.09388) (Graham Todd, Alexander G. Padula, Matthew Stephenson, Éric Piette, Dennis J.N.J. Soemers and Julian Togelius, arXiv, version 2 of 3 December 2024; Developer): the whole method, the results, the limits and the three published games. **Start here.**
- `7` [evolution.py](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/evolution.py) (GAVEL, commit 1a849c3, 2024; Developer, source code): the search itself, one step in one function, with all settings and their defaults.
- `6` [fitness_helpers.py](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/fitness_helpers.py) (GAVEL, commit 1a849c3, 2024; Developer, source code): how the test results become one mark, with every limit as a named number.
- `6` [Ludax: A GPU-Accelerated Description Language for Board Games](https://arxiv.org/abs/2506.22609) (Graham Todd, Alexander G. Padula, Dennis J.N.J. Soemers, Sam Earle and Julian Togelius, arXiv, version 2 of March 2026; Developer): a later system that plays board games faster. Its appendix G uses GAVEL's measures on games that models wrote without a search.
- `5` [YavaGo](https://ludii.games/details.php?keyword=YavaGo) (Ludii portal, 10 July 2024; Developer): one of the three published games, with rules in plain words and a playable version.

## How it works

### A game with a gap

This small game is this page's own, in the style of Ludii's language, and was never run. Two players take turns to add a piece to a square board, and a line of four wins.

```text
(game "GAME_NAME"
  (players 2)
  (equipment {
    (board (square 7))
    (piece "PIECE_ALPHA" Each)
  })
  (rules
    (play (move Add (to (sites Empty))))
    (end <gap>)))
```

Everything is a pair of brackets, and brackets hold brackets. So a program can cut out any pair and still know where the hole is. In the gap stood `(if (is Line 4) (result Mover Win))`. A model that has seen many games may put it back, or write `(if (is Line 4) (result Next Win))`. Now the line of four loses, and the rest of the game is untouched.

This is why GAVEL's model fills gaps and doesn't rewrite games. It sees the text on both sides of the hole, it changes one thing at a time, and it needs no collection of recorded changes to learn from ([Todd et al., 2024](https://arxiv.org/abs/2407.09388)).

The demo does this in small, with acorns, chestnuts and thirty games of its own. Counts of the words around a gap stand in for the language model. It also compares changing one bracket with writing a whole game, which the paper doesn't measure.

<div class="demo" data-demo="one-bracket-at-a-time" data-step="2" data-steps="1-5" markdown>

[Interactive demo: one bracket at a time, steps 1 to 5](../../demos/one-bracket-at-a-time.html#step=2&steps=1-5)

</div>

### Step by step

Steps 1 to 5 happen once. Steps 6 to 10 are one round of the search, and a run of the paper has 500 rounds.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1. Games become plain text | Ludii's library had 1,182 games. Shorthands inside a game's text are replaced by the rules that they stand for. The names of the game and its pieces give way to neutral labels. The authors do both to make the texts more general | [Rules as data](../../specific/game-design/README.md) | Developer: paper. Developer: source code | [Todd et al., 2024](https://arxiv.org/abs/2407.09388), [ludii_datasets.py](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/ludii_datasets.py) |
| 2. Some games are left out | Out go a few puzzles and experiments, all Mancala games, because they are so unlike the rest, and every game longer than 1,024 tokens (pieces of words). Of the remaining 588 games, 14 are held back and 574 are for training | Choosing training data | Developer: paper | [Todd et al., 2024](https://arxiv.org/abs/2407.09388) |
| 3. The model learns to fill gaps | Each pair of brackets in each game is cut out once, except the pair around the whole game. That gives 49,968 examples of text before, text after and missing piece. CodeLlama-13b, a model already trained on program code, learns from them in a single pass: about 40 hours on one graphics card | [Machine learning](../../general/machine-learning.md) | Developer: paper. Developer: source code | [Todd et al., 2024](https://arxiv.org/abs/2407.09388), [utils.py](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/utils.py) |
| 4. A map of all games | Ludii answers 510 yes-or-no questions about every game in the library. A statistical method (principal component analysis) presses the 510 answers into two numbers that keep about 28% of the differences. Each number, from -5 to 5, is cut into 40 parts: a grid of 1,600 squares | [MAP-Elites](../../general/search-based.md#how-it-works) | Developer: paper | [Todd et al., 2024](https://arxiv.org/abs/2407.09388), [archives.py](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/archives.py) |
| 5. The first games | The 14 games that the model has never seen are tested like any newcomer and put on the grid; in the saved runs 12 of them got a square. Among the 14 are Hex, Gomoku, Reversi, Havannah, Breakthrough and Yavalath | Start from known games | Developer: paper. Developer: saved results | [Todd et al., 2024](https://arxiv.org/abs/2407.09388), [config.py](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/config.py), [first grid of run 2](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_2_05_18_24/archive_0.pkl) |
| 6. Pick | Three games are drawn from the grid, each with the same chance, whatever its mark | Random choice | Developer: source code, with the runs' settings | [archives.py](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/archives.py), [run_args.json](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_2_05_18_24/run_args.json) |
| 7. Change | In each game one pair of brackets is chosen at random and cut out. The model fills the gap three times, at a sampling temperature of 1 and with the 50 likeliest tokens at each point to choose from. That makes nine new texts. No step joins two parents: a rule from another game comes in only because the model has learned it (this page's reading) | Mutation by a model | Developer: source code. Developer: paper | [mutators.py](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/mutators.py), [Todd et al., 2024](https://arxiv.org/abs/2407.09388) |
| 8. Drop what isn't new | Texts equal to their parent, or to another of the same round, are dropped before any test. In the three saved runs only 1,784, 1,796 and 1,950 of 4,500 texts were left (this page's calculation) | Cheapest test first | Developer: source code. Developer: saved results | [evolution.py](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/evolution.py), run statistics [1](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_1_05_18_24/run_stats.json), [2](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_2_05_18_24/run_stats.json), [3](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_3_05_18_24/run_stats.json) |
| 9. Test | Four tests follow, from cheap to expensive, and end in one mark: -3, -2 or -1 for a game that fails, 0.01 to 1 for one that passes. [The table below](#the-four-tests) has the details | [Simulated players](../../specific/game-design/README.md#evaluation) | Developer: paper. Developer: source code | [Todd et al., 2024](https://arxiv.org/abs/2407.09388), [fitness_helpers.py](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/fitness_helpers.py) |
| 10. Keep or throw away | The game's 510 answers give its square. If the square is empty, the game moves in, even with -2 or -1. If not, it must have a higher mark than the game that is there. A text that doesn't compile has no answers and so no square | [MAP-Elites](../../general/search-based.md#how-it-works) | Developer: paper. Developer: source code | [Todd et al., 2024](https://arxiv.org/abs/2407.09388), [archives.py](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/archives.py) |
| 11. A shortlist | A script goes through the last grid of a run. For each starting game it lists the descendants that passed, best mark first, if their text differs by more than 15% from every known game and is neither under half nor over twice as long as the starting game. It also writes out what changed. The paper doesn't mention the script | Distance to known games | Developer: source code | [select_games_for_evaluation.py](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/select_games_for_evaluation.py) |
| 12. People play | "Expert evaluators" who know Ludii's library quickly play promising games and judge whether they are new and where their rules may come from. Three games were published | [People](../../specific/game-design/README.md#people) | Developer: paper | [Todd et al., 2024](https://arxiv.org/abs/2407.09388) |

### The four tests

| Test | What it asks | Work | What happens on failure | Source |
| --- | --- | --- | --- | --- |
| Compile | Does Ludii accept the text? | No play at all | -3. In the saved runs 21% to 23% of the new texts got this mark (this page's calculation). The code also gives it to a game that crashes the next two tests or needs more than 300 seconds for them | [Todd et al., 2024](https://arxiv.org/abs/2407.09388), [fitness_helpers.py](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/fitness_helpers.py), run statistics [1](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_1_05_18_24/run_stats.json), [2](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_2_05_18_24/run_stats.json), [3](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_3_05_18_24/run_stats.json) |
| Random players | Can it be played? Does one side win far too often even by chance? Is there anything to choose? | 100 games of random moves | -2 if play breaks down or ends in under two turns on average. -1 if the two sides' shares of wins differ by more than 0.5, or if fewer than half of the positions allow more than one move | [Todd et al., 2024](https://arxiv.org/abs/2407.09388), [java_api.py](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/java_api.py), [StandardEvaluationEndpoint.java](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/ludii_fork/Generation/src/approaches/symbolic/api/evaluation/StandardEvaluationEndpoint.java) |
| MCTS against itself | Balance: do both sides win equally often? Decisiveness: how few draws? Completion: how many games end? Agency: how often is there more than one move? Coverage: how much of the board gets used? | 10 games with a quarter of a second for each move. After 50 moves for each player a game is stopped and called a draw. At most about four minutes of thinking (this page's calculation) | In the code, -1 if under 20% of the games end, if they last under three turns, or if choice or coverage is under 10% | [Todd et al., 2024](https://arxiv.org/abs/2407.09388), [fitness_helpers.py](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/fitness_helpers.py) |
| MCTS against random | Strategic depth: does thinking help? | 10 games with the same clock. MCTS sits in each seat equally often | None. Its share of wins goes into the mark | [Todd et al., 2024](https://arxiv.org/abs/2407.09388), [FastTraceEndpoint.java](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/ludii_fork/Generation/src/approaches/symbolic/api/evaluation/FastTraceEndpoint.java) |

The mark is the harmonic mean of the measures, a kind of average that one low value pulls down hard. The authors chose it so that a game can't make up for one bad failure with good values elsewhere. No measure counts as less than 0.01 ([Todd et al., 2024](https://arxiv.org/abs/2407.09388)).

The limit of 50 moves has a price, and the authors name it: it "necessarily excludes many potentially interesting games". They accept it to keep the tests affordable ([Todd et al., 2024](https://arxiv.org/abs/2407.09388)).

The second half of the demo runs such tests on its own games: the four gates and their cost, the harmonic mean, how rough a mark from ten games is, and a small grid whose games can be played.

<div class="demo" data-demo="one-bracket-at-a-time" data-step="6" data-steps="6-10" markdown>

[Interactive demo: one bracket at a time, steps 6 to 10](../../demos/one-bracket-at-a-time.html#step=6&steps=6-10)

</div>

### What the two axes mean

The paper doesn't name the axes. The code holds the saved numbers behind them, so one can look up which concepts pull a game which way. The names in this table are this page's reading.

| Axis | One end | Other end | Where the starting games lie, of 40 | Source |
| --- | --- | --- | --- | --- |
| First, 16% of the differences | Tracks, counted pieces and sowing, as in race games and Mancala | Pieces that step or slide over a tiled board and capture | 20 (Gomoku, Reversi) to 29 (Breakthrough) | [Saved axes](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/caches/boolean_concepts_pca_2.pkl), [java_helpers.py](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/java_helpers.py), [first grid of run 2](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_2_05_18_24/archive_0.pkl) |
| Second, 11% of the differences | Rules with memory and conditions: pieces with states, extra moves, "if" and "not" | Pieces added to a board, and lines that win | 22 (Tablut) to 36 (Yavalath) | [Saved axes](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/caches/boolean_concepts_pca_2.pkl), [java_helpers.py](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/java_helpers.py), [first grid of run 2](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_2_05_18_24/archive_0.pkl) |

So the grid keeps room for Mancala games, although the model never learned from one. At round 500 all games of the three runs lay between square 12 and 36 on the first axis and between 13 and 36 on the second (this page's calculation from the saved grids of runs [1](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_1_05_18_24/archive_500.pkl), [2](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_2_05_18_24/archive_500.pkl) and [3](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_3_05_18_24/archive_500.pkl)).

Why only two axes? The authors placed the known games on grids of different shapes before they ran any search. With about 1,500 squares, the 574 training games filled 215 squares of a flat grid but only 101 of a grid with three axes. A method made for many dimensions did worse still. They took the smallest grid that gave each of the 14 starting games a square of its own, by the paper's count ([Todd et al., 2024](https://arxiv.org/abs/2407.09388), appendix D).

### What came out

Averages of three runs at round 500. "Passing" means a mark above 0. A new square is one that no game in Ludii's data fills. The sum of marks is the paper's QD score, with 2 added to each mark so that none is negative.

| Method | Passing games | Mark above 0.5 | Passing, in new squares | Sum of marks | Source |
| --- | --- | --- | --- | --- | --- |
| GAVEL | 117.67 | 106.67 | 26.67 | 395.62 | [Todd et al., 2024](https://arxiv.org/abs/2407.09388), table 1 |
| GAVEL, but the place of the change is chosen by which ludemes led to success before | 96.67 | 88.33 | 19.67 | 341.17 | [Todd et al., 2024](https://arxiv.org/abs/2407.09388), table 1 |
| The same model without a search: 4,500 single changes to the starting games | 89.00 | 83.00 | 14.67 | 296.92 | [Todd et al., 2024](https://arxiv.org/abs/2407.09388), table 1 |
| GPT-4o without extra training: 4,500 times, it reads the 14 starting games and writes a changed one | 84.67 | 80.67 | 16.67 | 268.16 | [Todd et al., 2024](https://arxiv.org/abs/2407.09388), table 1 |

GAVEL's lead in the sum of marks is statistically significant against all three. With only three runs, its lead in new squares over the last two isn't. The clever choice of where to change didn't pay: picking the place at random gave the higher sum ([Todd et al., 2024](https://arxiv.org/abs/2407.09388)).

Three games were published on Ludii's portal, dated 10 July 2024:

| Game | Starts from | What is different | Source |
| --- | --- | --- | --- |
| Havabu | Havannah, a game of connecting sides and corners | A square board, and nobody may place next to the piece that was placed last. Who can't move loses. The authors trace the limit on placing to Tabu Y, another game in the library | [Todd et al., 2024](https://arxiv.org/abs/2407.09388), [Havabu](https://ludii.games/details.php?keyword=Havabu) |
| YavaGo | Yavalath, where four in a row wins and three loses | Five wins and four loses, and surrounded pieces are taken off, as in Go | [Todd et al., 2024](https://arxiv.org/abs/2407.09388), [YavaGo](https://ludii.games/details.php?keyword=YavaGo) |
| HopThrough | Breakthrough and Knightthrough, races to the other side | Pieces move only by hopping over another piece, and nothing is captured | [Todd et al., 2024](https://arxiv.org/abs/2407.09388), [HopThrough](https://ludii.games/details.php?keyword=HopThrough) |

### One family line: from Yavalath to YavaGo

YavaGo is in the saved grid of run 2 with all its ancestors. Rounds count from 0. The descriptions are this page's reading of the saved texts, all from [the grid of round 400](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_2_05_18_24/archive_400.pkl).

| Round | What the change did | Mark | Source |
| --- | --- | --- | --- |
| Start | Yavalath | 0.88 | [Grid of round 400](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_2_05_18_24/archive_400.pkl) |
| 21 | Five in a row wins instead of four; three still loses | 0.88 | [Grid of round 400](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_2_05_18_24/archive_400.pkl) |
| 71 | A long new rule that counts groups, keeps a score and gives extra moves | -1 | [Grid of round 400](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_2_05_18_24/archive_400.pkl) |
| 95 | One condition inside that rule | 0.88 | [Grid of round 400](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_2_05_18_24/archive_400.pkl) |
| 135 | Four in a row loses instead of three | 0.94 | [Grid of round 400](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_2_05_18_24/archive_400.pkl) |
| 188 | The right to swap sides at the start gives way to a ban on repeated positions | 0.95 | [Grid of round 400](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_2_05_18_24/archive_400.pkl) |
| 211 | The whole counting rule gives way to the capture of Go | 0.88 | [Grid of round 400](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_2_05_18_24/archive_400.pkl) |
| 399 | The same ending in other words: five in a row no longer makes the mover win, it makes the next player lose | 0.95 | [Grid of round 400](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_2_05_18_24/archive_400.pkl) |

Two things stand out. The line went through a game that had failed, which was kept because no better game held its square. And the last change does nothing in a game for two (this page's reading). It took its parent's square because ten new test games happened to go better.

Neither is an accident of this line. At round 500 the three grids held 353 passing games, and 345 of them had come from a change. Of these, 131 had an ancestor, after the starting game, that had failed a test (this page's calculation from the saved grids of runs [1](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_1_05_18_24/archive_500.pkl), [2](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_2_05_18_24/archive_500.pkl) and [3](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_3_05_18_24/archive_500.pkl)).

### What the authors say about originality

The model must be able to surprise. It was trained to put back exactly what was cut out, and the authors see the problem: if it does so perfectly, nothing changes. In a test with 300 fills each, at the settings of the runs, 21% of the fills in games from the training set were new, against 49% in the games it had never seen. New and valid were 18% against 43%. This is why the search starts from games that were held back. They add that many of the unchanged fills are short pieces for which the language may allow only one text ([Todd et al., 2024](https://arxiv.org/abs/2407.09388), section 4.1 and appendix C).

The price is family likeness. All results descend from the same 14 games and "will share many features with one another as a result of their common origins" ([Todd et al., 2024](https://arxiv.org/abs/2407.09388), section 7). What the paper claims for its best games is that they combine known rules in new ways, not that they hold a new kind of rule (this page's reading). The portal says openly what Havabu "appears to be primarily": a mix of Havannah and Tabu Y, "with novel elements" ([Havabu](https://ludii.games/details.php?keyword=Havabu)).

### What went wrong

- **Rules that nobody uses.** The authors call it "a common failure mode": the model adds dice to the equipment, but no rule ever throws them. Ludii can't tell which rules took effect in a game, so the tests don't notice. The authors hesitate to punish such games, because they may be stepping stones ([Todd et al., 2024](https://arxiv.org/abs/2407.09388), section 7).
- **Dead rules close to the published games.** Neither HopThrough nor Havabu is in the saved grids word for word, but close relatives are. The one of HopThrough also ends when a player has no pieces left, which can't happen without captures. The one of Havabu offers a move with neutral pieces, and there are none. The published games lack both. The paper doesn't say whether somebody tidied them up (this page's reading of [the relative of HopThrough](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_2_05_18_24/best_games/game_3.lud) and [the relative of Havabu](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_2_05_18_24/havannah_samples/game_2.lud)).
- **Good old games fail.** Tablut and Ard-Ri, two traditional board games, get -1 at the start of all three runs, already from the random players. Gomoku fails once: in ten games its pieces touched 9.8% of the board, and the code wants 10% (this page's reading of the first grids of runs [1](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_1_05_18_24/archive_0.pkl), [2](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_2_05_18_24/archive_0.pkl) and [3](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_3_05_18_24/archive_0.pkl)).
- **Marks from ten games are rough.** The same Yavalath got 0.95, 0.88 and 0.77 at the start of the three runs. If no game is drawn, one other result moves the balance by 0.2 (this page's calculation, first grids of runs [1](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_1_05_18_24/archive_0.pkl), [2](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_2_05_18_24/archive_0.pkl) and [3](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_3_05_18_24/archive_0.pkl)).
- **The scale ends too soon.** Of the 353 passing games, 117 had the full mark of 1. Nothing can replace them, and the mark can't say which is best (this page's calculation from the saved grids of runs [1](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_1_05_18_24/archive_500.pkl), [2](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_2_05_18_24/archive_500.pkl) and [3](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_3_05_18_24/archive_500.pkl)).

The authors draw the same line. Passing the tests alone "is far from sufficient evidence for a game being interesting". They see the best use in work together with designers, who can find the small changes that turn an idea into a good game ([Todd et al., 2024](https://arxiv.org/abs/2407.09388), sections 7 and 8).

### Where the paper and the public code differ

| Subject | In the paper | In the public code and the saved results | Source |
| --- | --- | --- | --- |
| Coverage of the board | One of six values in the mark | Left out of the mark, and only a limit of 10%. All 353 passing games at round 500 have exactly the mark that the other five values give (this page's calculation) | [fitness_helpers.py](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/fitness_helpers.py), [Todd et al., 2024](https://arxiv.org/abs/2407.09388) |
| Places to change | Several random brackets in each picked game | One bracket in each picked game, filled three times | [mutators.py](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/mutators.py), [evolution.py](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/evolution.py), [Todd et al., 2024](https://arxiv.org/abs/2407.09388) |
| Limits after the MCTS games | None named | Four, see [the tests](#the-four-tests) | [fitness_helpers.py](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/fitness_helpers.py), [Todd et al., 2024](https://arxiv.org/abs/2407.09388) |
| Games that fail with random players | Not tested further | They skip the games of MCTS against itself, but the ten games against a random player are still played | [fitness_helpers.py](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/fitness_helpers.py), [java_api.py](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/java_api.py), [Todd et al., 2024](https://arxiv.org/abs/2407.09388) |
| Games on the first grid | 14. A grid of about 1,500 squares gives each a square of its own | 12 in each of the three runs. Hex and Shobu are missing. Hex falls in the same square as Havannah; no source explains Shobu | [First grid of run 2](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_2_05_18_24/archive_0.pkl), [first grid of another run](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_ucb_ludeme_seed_2_05_18_24/archive_0.pkl), [Todd et al., 2024](https://arxiv.org/abs/2407.09388) |

**What the sources don't say.** They don't say who the expert evaluators were, how many games they played or how they chose the three. The official version of the paper says that it involved no research with human subjects ([NeurIPS version](https://proceedings.neurips.cc/paper_files/paper/2024/file/c7b04e4e13bb77996d3ae2ff667231ac-Paper-Conference.pdf), checklist). So there is no count of how people liked the games. No source found gives the cost of each test on its own, or reports a match of one of the three games between people.

## Versions

| Version | What changed in generation | Source |
| --- | --- | --- |
| Runs of 18 May 2024 (date in the folder names) | Three runs of GAVEL and three with the other way to choose the place. They were set to 1,000 rounds and ended earlier; the paper reports round 500 (Developer: saved results) | [run_args.json](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_2_05_18_24/run_args.json), [Todd et al., 2024](https://arxiv.org/abs/2407.09388) |
| Paper, version 1, 12 July 2024 | The method, the two ways to choose a place, and the three games (Developer) | [Version 1](https://arxiv.org/abs/2407.09388v1) |
| Commit `1a849c3`, 30 October 2024 | The code that this page read, the newest on 23 December 2026 (Developer: source code) | [README](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/README.md) |
| Paper, version 2, 3 December 2024 | Adds the comparisons with the model alone and with GPT-4o, and the tests on training games and on the shape of the grid (Developer) | [Todd et al., 2024](https://arxiv.org/abs/2407.09388) |
| Ludax, 2025, version 2 of March 2026 | Not a new GAVEL, but a faster system with a smaller range of board games, by four of the same authors and a fifth. In a first test, two language models wrote 100 games each, from a grammar and examples in the prompt and without a search. 95% and 82% were playable, and the median marks were 0.59 and 0.49, with slightly changed measures (Developer) | [Ludax](https://arxiv.org/abs/2506.22609), appendix G |

## Lessons

What other generators can learn from this one. Lessons that no rule covers yet name the page they belong to.

| Lesson | Related rules | Source |
| --- | --- | --- |
| Let a model fill one gap instead of writing the whole again. It sees both sides, the rest stays as it was, and you need only finished works to train it | [`ML-26`](../../general/machine-learning.md#ML-26) | [Todd et al., 2024](https://arxiv.org/abs/2407.09388) |
| Hold some works back from training and let the model change those. Count how many of its results are new and how many are valid, because one can rise while the other falls | [`ML-34`](../../general/machine-learning.md#ML-34), [`ML-2`](../../general/machine-learning.md#ML-2) | [Todd et al., 2024](https://arxiv.org/abs/2407.09388), appendix C |
| Before a long search, put the works you know on its map. If many of them share a square, the map can't tell them apart | [`SBS-7`](../../general/search-based.md#SBS-7) | [Todd et al., 2024](https://arxiv.org/abs/2407.09388), appendix D |
| Run your tests on works that you know are good. If a classic fails, you learn which kinds of game the generator will never show you | [`DESIGN-38`](../../specific/game-design/README.md#DESIGN-38) | First grids of runs [1](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_1_05_18_24/archive_0.pkl), [2](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_2_05_18_24/archive_0.pkl) and [3](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_3_05_18_24/archive_0.pkl) |
| If one bad failure should sink a candidate, join the measures by a harmonic mean, not by an ordinary average | [Search-based generation](../../general/search-based.md): no rule yet | [Todd et al., 2024](https://arxiv.org/abs/2407.09388) |
| Give a failed candidate a place as long as nobody else wants it. More than a third of the passing games here had a failed ancestor. No source ran the search without failed games, so this shows that it happens, not that it helps | [`SBS-26`](../../general/search-based.md#SBS-26) | [archives.py](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/archives.py), saved grids of runs [1](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_1_05_18_24/archive_500.pkl), [2](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_2_05_18_24/archive_500.pkl) and [3](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_3_05_18_24/archive_500.pkl) |
| Treat a mark from ten games as rough. Play more before a small lead decides, and let people choose among the best: YavaGo was only third on its shortlist | [`DESIGN-28`](../../specific/game-design/README.md#DESIGN-28), [`DESIGN-16`](../../specific/game-design/README.md#DESIGN-16) | [Shortlist entry of YavaGo](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_2_05_18_24/yavalath_samples/game_2.lud), first grids of runs [1](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_1_05_18_24/archive_0.pkl), [2](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_2_05_18_24/archive_0.pkl) and [3](https://github.com/gdrtodd/gavel/blob/1a849c3ba00c3ecb1194c202451a617ef0556b60/exp_outputs/main_experiment_seed_3_05_18_24/archive_0.pkl) |
| Look for parts that nothing uses before you show a result to people. A test by play alone doesn't see them | [`DESIGN-9`](../../specific/game-design/README.md#DESIGN-9) | [Todd et al., 2024](https://arxiv.org/abs/2407.09388), section 7 |
