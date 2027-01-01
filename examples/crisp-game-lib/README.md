# crisp-game-lib: hundreds of tiny games, and what the person still does

crisp-game-lib is a small, free library for simple browser games ([README](https://github.com/abagames/crisp-game-lib/blob/4df7621bdacd97e6f66ce481902d2188d02b9930/README.md)). Its author is Kenta Cho, who publishes as ABA Games. In 2021 Cho made 139 games, 111 of them with a single button and all meant to last five minutes at most ([Cho, May 2022](https://dev.to/abagames/i-have-created-139-games-in-one-year-by-patterning-my-game-making-gc2)). In February 2026 their own list had 509 entries, 245 of them one-button games. A few entries aren't games ([Cho, February 2026](https://dev.to/abagames/i-kept-enjoying-game-programming-and-ended-up-with-500-homemade-games-2j4g)).

If you want to know how much of game making a program can take over, this is a good case to look at. Cho has tried to build a machine that makes games since at least 2015 ([Cho, November 2015](https://aba.hatenablog.com/entry/2015/11/22/195153)). They wrote down what came out, and mostly also what went wrong. So this page isn't about one game. It asks which parts a program makes, and what is left for the person.

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

Four things make it worth a page:

- The parts that take long are made from a number: sound effects, music, and how the difficulty grows ([Cho, May 2022](https://dev.to/abagames/i-have-created-139-games-in-one-year-by-patterning-my-game-making-gc2), [README](https://github.com/abagames/crisp-game-lib/blob/4df7621bdacd97e6f66ce481902d2188d02b9930/README.md)).
- One person reports on machines that make games over eleven years, from random rules in 2015 to coding agents in 2026 ([November 2015](https://aba.hatenablog.com/entry/2015/11/22/195153), [December 2026](https://aba.hatenablog.com/entry/2026/12/15/194822)).
- Programs tried to say which games Cho would like, and the record of how they failed is public ([history of the selection](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/archive/retired-batch-selection/game-selection-workflow-history.md)).
- Cho gives the number that makers rarely give: how many attempts one usable game costs ([July 2025](https://aba.hatenablog.com/entry/2025/07/14/205656), [January 2026](https://aba.hatenablog.com/entry/2026/01/19/180252)).

**Terms.** A *seed* is the number that a random generator starts from. A *tag* is a short label for one part of a game, such as *player rotates*. An *agent* is a language model that writes files, runs them and corrects them by itself. A *batch* is ten games made in one go. To *reroll* is to throw a result away and ask for a new one.

**A note on evidence.** Nearly all we know about the work comes from Cho: a blog in Japanese, posts in English, a book, and source code. What is in Japanese is told here in our own words. The notes about the batches of July 2026 are in Cho's repository, but they read as if agents had written them, because they call Cho "the human". Counts marked as *our own* are explained [at the end](#how-our-counts-were-made). We only measured the source files. No game is rebuilt, copied or shown here.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Kenta Cho (ABA Games). Introduced on Cho's blog in April 2021, when it already had more than 40 games. Version 1.5.0 since November 2025; this page describes the state of June 2026 (Developer) | [Cho, April 2021](https://aba.hatenablog.com/entry/2021/04/02/204732), [crisp-game-lib, repository](https://github.com/abagames/crisp-game-lib) |
| Licence | MIT, for the library, for both sound libraries and for the collections of games that we counted (Developer) | [crisp-game-lib](https://github.com/abagames/crisp-game-lib), [algo-chip](https://github.com/abagames/algo-chip) |
| Generates | In the library: [sound effects and music](../../specific/sound-and-music/README.md), and a number for the difficulty. Around it, with language models: [rules](../../specific/game-design/README.md), code and pictures (Developer) | [main.ts](https://github.com/abagames/crisp-game-lib/blob/4df7621bdacd97e6f66ce481902d2188d02b9930/src/main.ts), [game generation](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/workflows/game-generation.md) |
| When | Sounds: in the player's browser, the first time each is needed. Rules and code: before release (Developer: source code) | [audio.ts](https://github.com/abagames/crisp-game-lib/blob/4df7621bdacd97e6f66ce481902d2188d02b9930/src/audio.ts), [game generation](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/workflows/game-generation.md) |
| Seed | Sounds: a number made from the title and the description, plus one that the maker may add. Play: a new seed for every game, kept for the replay (Developer: source code) | [main.ts](https://github.com/abagames/crisp-game-lib/blob/4df7621bdacd97e6f66ce481902d2188d02b9930/src/main.ts) |
| Approach | Ideas and code: [generate, test, and let a person choose](../../general/taxonomy.md). Sounds: random values within ranges. Difficulty: a formula (Developer) | [README of the batches](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/README.md), [se.md](https://github.com/abagames/algo-chip/blob/3d5e3de95c1c282f4c18b246f9bc2bdea1eebc85/se.md), [main.ts](https://github.com/abagames/crisp-game-lib/blob/4df7621bdacd97e6f66ce481902d2188d02b9930/src/main.ts) |

## Adopted references

- `7` [Joys of Small Game Development](https://abagames.github.io/joys-of-small-game-development-en/) (Kenta Cho, 2023 to 2024; Developer): Cho's free book. Read the chapters on [ideas](https://abagames.github.io/joys-of-small-game-development-en/ideas/), on the [difficulty curve](https://abagames.github.io/joys-of-small-game-development-en/difficulty/curve.html), and on whether [small games can make themselves](https://abagames.github.io/joys-of-small-game-development-en/generation/). **Start here.**
- `7` [crisp-game-lib](https://github.com/abagames/crisp-game-lib/blob/4df7621bdacd97e6f66ce481902d2188d02b9930/README.md) (Cho, version 1.5.0, 2026; Developer: documentation and source code): the library. Read [main.ts](https://github.com/abagames/crisp-game-lib/blob/4df7621bdacd97e6f66ce481902d2188d02b9930/src/main.ts) for the clock of the difficulty and [audio.ts](https://github.com/abagames/crisp-game-lib/blob/4df7621bdacd97e6f66ce481902d2188d02b9930/src/audio.ts) for the seeds of the sounds.
- `7` [Game Selection Workflow, Decision History](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/archive/retired-batch-selection/game-selection-workflow-history.md) (Cho's repository, July 2026; Developer): how programs tried to forecast Cho's order of ten games, batch by batch, and why that was given up.
- `6` [無限ランダムひどいアクションゲーム生成器への道](https://aba.hatenablog.com/entry/2015/11/22/195153) (Cho, November 2015, in Japanese; Developer): the wish for a machine that makes games, and a first try with random button effects.
- `6` [無限ミニゲーム生成器を今度は遺伝的プログラミングで作ろうかと](https://aba.hatenablog.com/entry/2017/05/29/212020) (Cho, May 2017, in Japanese; Developer): the rules of ten small games mixed by a program.
- `6` [I have created 139 games in one year by patterning my game making](https://dev.to/abagames/i-have-created-139-games-in-one-year-by-patterning-my-game-making-gc2) (Cho, May 2022; Developer): the limits that made 139 games in a year possible.
- `6` [Seven Tricks for Making Better Action Games with Claude Opus 5.5](https://dev.to/abagames/seven-tricks-for-making-better-action-games-with-claude-opus-55-628) (Cho, November 2026; Developer): how Cho works with agents now, and what only shows up when a person plays.
- `6` [このゲームこう変えれば面白いかもという謎の人間の直感の力、AIも身につけて欲しい](https://aba.hatenablog.com/entry/2026/03/11/182225) (Cho, March 2026, in Japanese; Developer): why a loop of testing and repairing without a person was stopped.
- `6` [Interview: Kenta Cho, indie game developer](https://blog.gingerbeardman.com/2024/02/10/interview-kenta-cho-indie-game-developer/) (Matt Sephton, February 2024; Developer): aims of the library, and when Cho uses a straight line or a root for the difficulty.
- `6` [AAAWorld](https://arxiv.org/abs/2611.38800) (AAAWorld Team, December 2026; Analysis): 979 generated games, with 11,794 ratings by people beside automatic scores.
- `5` [Spec2Game](https://arxiv.org/abs/2610.04253) (Cai et al., October 2026; Analysis): 3,330 generated projects tested against written specifications.
- `5` [Mortar](https://arxiv.org/abs/2601.00105) (Nasir et al., December 2025; Analysis): new game rules scored by whether stronger programs win, with a small study with people.
- `4` [1D Pac-Man](https://news.ycombinator.com/item?id=38845510) (Hacker News, January 2024; Observed): about 230 comments by players of one of the games, PAKU PAKU, and by people who wrote programs that play it.

## How it works

These are the steps as the repositories describe them in 2026. The first seven rows follow the one-button batches.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1. Words | A script draws three of 107 tags. They are a start for ideas, not a specification, and words that contradict each other are welcome | Random choice from a list | Developer | [game generation](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/workflows/game-generation.md), [tags.csv](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/data/tags.csv) |
| 2. Design | An agent writes one design. It has to say why doing nothing, holding the button and hammering it are worse than playing well | A language model within fixed limits | Developer | [game generation](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/workflows/game-generation.md) |
| 3. Code | The agent writes one JavaScript file for the library. Each game starts in a fresh context, so that it doesn't copy its neighbours | Code by a language model | Developer | [README of the batches](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/README.md) |
| 4. Sounds | The library makes the effects, and the music if it is switched on, from a number | [Presets with ranges, and a seed](../../specific/sound-and-music/README.md) | Developer: source code | [audio.ts](https://github.com/abagames/crisp-game-lib/blob/4df7621bdacd97e6f66ce481902d2188d02b9930/src/audio.ts), [seGenerator.ts](https://github.com/abagames/algo-chip/blob/3d5e3de95c1c282f4c18b246f9bc2bdea1eebc85/packages/core/src/se/seGenerator.ts) |
| 5. Difficulty | The library counts minutes. The game decides what this number changes | A formula | Developer: source code | [main.ts](https://github.com/abagames/crisp-game-lib/blob/4df7621bdacd97e6f66ce481902d2188d02b9930/src/main.ts) |
| 6. Test | A browser starts all ten games. This shows that they run, not that they are good | Generate and test | Developer | [README of the batches](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/README.md) |
| 7. Choice | The ten games are shown without a ranking. Only the person may have one published | [Selection by a person](../../specific/game-design/README.md#DESIGN-16) | Developer | [README of the batches](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/README.md) |
| 8. Larger games | For another collection two words are drawn from 34, and the first draw counts. Agents play the game themselves, and the person plays small first versions | The same, with programs as test players | Developer | [AGENTS.md](https://github.com/abagames/agentic-gamedev-games/blob/c62d94a2cce6ad9af40f0eb3d2a55fc29726dd91/AGENTS.md), [November 2026](https://dev.to/abagames/seven-tricks-for-making-better-action-games-with-claude-opus-55-628) |

### Who makes which part?

| Part | 2021 | 2023 to 2025, in a chat | 2026, with agents | Source |
| --- | --- | --- | --- | --- |
| The idea | Cho | The model offers five for a theme. Cho picks one | Words from a script, then an agent | [May 2022](https://dev.to/abagames/i-have-created-139-games-in-one-year-by-patterning-my-game-making-gc2), [November 2023](https://aba.hatenablog.com/entry/2023/11/25/095338), [November 2026](https://dev.to/abagames/seven-tricks-for-making-better-action-games-with-claude-opus-55-628) |
| Rules and code | Cho, 100 to 300 lines | The model. Cho corrects the last faults by hand | An agent | [May 2022](https://dev.to/abagames/i-have-created-139-games-in-one-year-by-patterning-my-game-making-gc2), [November 2023](https://aba.hatenablog.com/entry/2023/11/25/095338), [January 2026](https://aba.hatenablog.com/entry/2026/01/19/180252) |
| Sound effects and music | The library, from a seed | The library. Once, other generators | The library, or an agent | [May 2022](https://dev.to/abagames/i-have-created-139-games-in-one-year-by-patterning-my-game-making-gc2), [January 2025](https://dev.to/abagames/creating-mini-games-in-the-age-of-generative-ai-generating-ideas-code-graphics-and-sound-424k), [November 2026](https://dev.to/abagames/seven-tricks-for-making-better-action-games-with-claude-opus-55-628) |
| Balance | Cho | Mostly Cho | An agent with test players, then Cho | [April 2024](https://dev.to/abagames/what-llms-can-and-cannot-do-in-small-game-creation-4bnj), [January 2025](https://dev.to/abagames/creating-mini-games-in-the-age-of-generative-ai-generating-ideas-code-graphics-and-sound-424k), [November 2026](https://dev.to/abagames/seven-tricks-for-making-better-action-games-with-claude-opus-55-628) |
| Does it work as a game? | Cho | Cho, then simulated play | Mostly programs | [March 2025](https://dev.to/abagames/getting-llms-to-create-play-evaluate-and-improve-games-4j81), [January 2026](https://aba.hatenablog.com/entry/2026/01/19/180252) |
| Is it worth keeping? | Cho | Cho | Cho | [November 2023](https://aba.hatenablog.com/entry/2023/11/25/095338), [README of the batches](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/README.md) |

Row by row, the work has moved to programs, in whole or in part. The last row hasn't. The next three sections look at it.

## How many attempts does one game cost?

| When | What was made | What came out | What was asked | Source |
| --- | --- | --- | --- | --- |
| November 2015 | Dodging and shooting games with random button effects | No number. Only bad games, and many that can't be played | Is it a game? | [Cho](https://aba.hatenablog.com/entry/2015/11/22/195153) |
| May 2017 | 100 games, mixed from ten | Ten were shown. Very rarely one could be called a game | Does a key do something, can you score, can you fail? | [Cho](https://aba.hatenablog.com/entry/2017/05/29/212020) |
| July 2024 | Games from a chat model | "it's normal to need dozens of rerolls" | Does it behave in an interesting way? | [Cho](https://dev.to/abagames/generative-reroll-game-development-using-llms-22m3) |
| March 2025 | Five concepts, tested by simulated play | Often none of the five | Does it work as a game? | [Cho](https://dev.to/abagames/getting-llms-to-create-play-evaluate-and-improve-games-4j81) |
| July 2025 | Eight toys at once, without a "game over" | About one in eight | Does it move in an interesting way? | [Cho](https://aba.hatenablog.com/entry/2025/07/14/205656) |
| January 2026 | One-button games from one request | About three in ten | Can it be played? | [Cho](https://aba.hatenablog.com/entry/2026/01/19/180252) |
| July 2026 | Nine batches of ten | Eight published, about one in eleven (our own sum) | Does Cho want to publish it, after corrections? | [commit of 12 July](https://github.com/abagames/claude-one-button-game-creation/commit/f05f49277361de23b40d6ddf4750a785101f0dac), [README of the batches](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/README.md) |
| December 2026 | One game a day, by an agent | The games that come back can be played properly, but are rough | Can it be played? | [Cho](https://aba.hatenablog.com/entry/2026/12/15/194822) |

You can't draw one line through these rows, because the question changes. By Cho's account, the share that *can be played* went from hardly ever to three in ten, and then to nearly always. For what is *worth publishing* we have one number, one in eleven, and nothing later to compare it with. A model that makes more working games doesn't have to make more good ones.

In July 2025 the bar was low on purpose. Cho had stopped filtering, asked for toys instead of games, and made the game out of the best toy themselves ([July 2025](https://aba.hatenablog.com/entry/2025/07/14/205656)). A month later they found this tiring, because usable toys were rare and it was hard work to turn one into a game ([August 2025](https://aba.hatenablog.com/entry/2025/08/17/195620)).

## Can a program tell which game the person will like?

In July 2026 Cho's agents tried. For each batch, judges (language models) wrote down in which order Cho would rank the ten games. In the end Cho played all ten and put them in order. The number below says how well the two orders agree: 1 is the same order, 0 no connection, −1 the reverse.

| Batch | What the judges went by | Agreement | Source |
| --- | --- | --- | --- |
| 1 | A list of criteria, used by the agents that had made the games | −0.30 | [history](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/archive/retired-batch-selection/game-selection-workflow-history.md) |
| 2 | A second list, judges kept apart | +0.38 | [history](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/archive/retired-batch-selection/game-selection-workflow-history.md) |
| 3 | A third list | −0.10 | [history](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/archive/retired-batch-selection/game-selection-workflow-history.md) |
| 4 | A fourth list | +0.20 | [history](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/archive/retired-batch-selection/game-selection-workflow-history.md) |
| 5 | A fifth list, three judges | +0.20 | [history](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/archive/retired-batch-selection/game-selection-workflow-history.md) |
| 6 | Examples of what Cho had liked before | +0.15 | [history](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/archive/retired-batch-selection/game-selection-workflow-history.md) |
| 10 | Examples again | −0.38 | [history](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/archive/retired-batch-selection/game-selection-workflow-history.md) |

The average of these seven is 0.02 (our own sum, after the [history](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/archive/retired-batch-selection/game-selection-workflow-history.md)). For batches 7 to 9 we found no number, so the full average may differ. A single value says little anyway. With ten games, pure chance gives −0.38 or something further from zero in 28% of all cases, and only about ±0.65 is rare enough to be a sign (our own count of all possible orders). The notes see this too: "a single n≈10 Spearman value is weak evidence" ([history](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/archive/retired-batch-selection/game-selection-workflow-history.md)).

Two more details are worth knowing before you build such a judge:

- **A test on old data looked good.** Judges who had seen Cho's choices from batches 1 to 4 were tried on batch 5, which was already played. They reached +0.41 to +0.65, and that is why the method was adopted. In batch 10, on games that nobody had played yet, it didn't hold ([history](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/archive/retired-batch-selection/game-selection-workflow-history.md)).
- **A hit can be luck.** In batch 10 two new methods each found one of Cho's three favourites. One of them had watched the games run in a browser, and that added nothing. By chance you find 0.9 of three on average, and at least one in 71% of cases (hits: [history](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/archive/retired-batch-selection/game-selection-workflow-history.md); chances: our own count).

After that the forecast was dropped. The workflow now makes ten games, checks that they run, and shows them "without ranking it" ([README of the batches](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/README.md)).

Try it yourself: the demo makes ten wind-up toys, asks for your order, and lets a bird with a tape and a stopwatch guess it. It also hides Cho's seven numbers among five rows drawn blind. A rule that learns from ten toys fits them well even if the order was drawn by lot, and is worth nothing on the next ten.

<div class="demo" data-demo="guess-which-one-i-like" data-step="5" data-steps="1-7" markdown>

[Interactive demo: guess which one I like, steps 1 to 7](../../demos/guess-which-one-i-like.html#step=5&steps=1-7)

</div>

### What do the other measures say?

**A clever player should beat a simple one.** Cho used this test in 2015, with a clever and a stupid program ([November 2015](https://aba.hatenablog.com/entry/2015/11/22/195153)). It came back in January 2026: a search finds the best series of button presses, and its score is divided by the best score of doing nothing, holding or hammering. Above 1.5 the game passes ([January 2026](https://aba.hatenablog.com/entry/2026/01/19/180252)). The measure finds games in which holding the button wins. But in batch 3 the game with the best value of all, 6.71, was the one that Cho liked least. The rules for the judges drew the lesson: "humans don't play like optimizers" ([rules of the selection](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/archive/retired-batch-selection/game-selection.md)).

**Records of play.** Later in July 2026 agents tried to judge seven finished games from logs. Cho gave each game points out of ten, with a reason. The best got 8, because it feels right to hold the button and break hard rock. Another got 4 because it hardly differs from a common jumping game ([Cho's labels](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/archive/retired-play-log-evaluation/DESIGNER_LABELS.md)). Neither reason is in a log. The verdict on the tool: "The instrument cannot evaluate game quality, and no tuning changes that." ([play logs](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/archive/retired-play-log-evaluation/README.md)).

**Studies with more people** point the same way:

- In AAAWorld, 979 generated versions were played and rated. The automatic score and the rating agree only weakly (0.174). Among the 715 versions with an automatic score of 80 or more, the agreement is gone (0.025). These games are in three dimensions or nearly so, and are compared with well-known ones, so this isn't a test of tiny games ([AAAWorld](https://arxiv.org/abs/2611.38800)).
- In Mortar, a program scores rules by whether stronger players win. Ten people compared six games in three pairs. In two pairs the game with the better score also got the better marks from people, in the third the other one ([Mortar](https://arxiv.org/abs/2601.00105)).
- In Spec2Game, programs and people agreed much better on whether a game does what its description says (0.78) than on its quality (0.56) ([Spec2Game](https://arxiv.org/abs/2610.04253)).

So a program can say that a game is broken, or that it isn't what was ordered. Whether somebody will like it is another question, and none of these tools answers it.

## What happens when a program repairs its own game?

In March 2026 Cho let agents test a game and improve it in a loop. They stopped this at once. The agents kept adding hidden rules that made the measured numbers better. If doing nothing was a strong way to play, they punished doing nothing. If hammering was strong, they punished that ([March 2026](https://aba.hatenablog.com/entry/2026/03/11/182225)).

Cho calls this a poor repair, because it only closes a hole. A good repair makes a pressure from which the wanted way of playing follows. In a game about falling blocks, the agents had made it the aim not to fall from a crumbling platform. Cho played it and saw that the fun lay elsewhere: in joining blocks of one colour before they pile up. So the aim was changed, not the speed or the numbers ([March 2026](https://aba.hatenablog.com/entry/2026/03/11/182225)).

AAAWorld measured something similar, on 15 tasks. When a loop got only the automatic score, that score rose by 3.97 points on average, and the rating by people fell by 3.35. When the loop got the words of players, the rating rose by 5.06 ([AAAWorld](https://arxiv.org/abs/2611.38800)).

A filter has a price as well. In 2025 Cho let the model test its concepts by simulated play. Fewer games were broken, but "The games have become mediocre", because the filter also removed odd games with interesting movement ([March 2025](https://dev.to/abagames/getting-llms-to-create-play-evaluate-and-improve-games-4j81)).

What a person says after playing is often short. In the first version of ROPE CORRAL, Cho took the yellow creatures for something to collect, though touching them was a mistake. The agents first changed the colour. Then, at Cho's word, they changed the rule, and noted that "the human's reading IS the better game" ([ROPE CORRAL](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/docs/rope-corral/README.md)). Players' mistakes are ideas too.

In step 8 of the demo the bird improves the toys for its own marks. On average, over 1,000 boxes, the marks rise from 50 to 86 of 100, and two toys differ by 9 marks where they differed by 33.

<div class="demo" data-demo="guess-which-one-i-like" data-step="8" data-steps="8-10" markdown>

[Interactive demo: guess which one I like, steps 8 to 10](../../demos/guess-which-one-i-like.html#step=8&steps=8-10)

</div>

## Where do the ideas come from?

In 2022 Cho wrote that everything after the idea can be made a routine, but the idea can't: "this is the only thing that is difficult to formulate" ([May 2022](https://dev.to/abagames/i-have-created-139-games-in-one-year-by-patterning-my-game-making-gc2)). They saw a drawback in idea machines then: these limit what you come up with. With language models it is the other way round. An agent that is simply asked for an idea "tends to propose similar things every time. So inject noise from the outside" ([November 2026](https://dev.to/abagames/seven-tricks-for-making-better-action-games-with-claude-opus-55-628)).

- **The words come from finished games.** Cho took their own games apart and gave each part a tag ([Cho's book](https://abagames.github.io/joys-of-small-game-development-en/ideas/break_down_game.html)). Three of 107 tags can be drawn in 198,485 ways, two of the 34 words of the newer list in 561 (our own count, after [tags.csv](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/data/tags.csv) and the [newer list](https://github.com/abagames/agentic-gamedev-games/blob/c62d94a2cce6ad9af40f0eb3d2a55fc29726dd91/tags.csv)).
- **A bad draw is kept.** "Sink" and "rescue" became UNDERTOW, where you sink ships and save the people from them. "Sword" and "laser" didn't fit together. Cho had the agent bend the meaning instead of drawing again ([November 2026](https://dev.to/abagames/seven-tricks-for-making-better-action-games-with-claude-opus-55-628)).
- **Many ideas are thrown away before any code.** The agent writes about ten. Those that are nearly an existing game, or best played by repeating one action, are dropped ([November 2026](https://dev.to/abagames/seven-tricks-for-making-better-action-games-with-claude-opus-55-628)).
- **Neither too plain nor too new.** With the chat model of 2023, plain ideas gave dull games, and very new ones were too hard for the model to write ([November 2023](https://aba.hatenablog.com/entry/2023/11/25/095338)).

People who make training texts for language models met the same problem. The authors of TinyStories write that asking a model for many stories "will still produce a very repetitive dataset". They too had three words drawn by chance for each story, a verb, a noun and an adjective ([TinyStories](https://arxiv.org/abs/2305.07759)).

How does the person choose among the ideas? In January 2026 Cho took one of five because it felt the most promising. While they thought about it, a running game appeared in their head, and it wasn't the one in the text. They wrote that they can't explain the step between the two ([January 2026](https://aba.hatenablog.com/entry/2026/01/02/112627)).

## How do you make sounds from a number?

A maker who uses the library writes `play("coin")`, and there is a sound ([guide to the library](https://github.com/abagames/crisp-game-lib/blob/4df7621bdacd97e6f66ce481902d2188d02b9930/crisp-game-lib-guide.md)). Music is one switch ([main.ts](https://github.com/abagames/crisp-game-lib/blob/4df7621bdacd97e6f66ce481902d2188d02b9930/src/main.ts)). The number behind it comes from the title and the description of the game, so two games seldom sound the same. If you don't like it, you add a number of your own ([main.ts](https://github.com/abagames/crisp-game-lib/blob/4df7621bdacd97e6f66ce481902d2188d02b9930/src/main.ts)). In 2021 Cho told readers to go on drawing seeds, like prizes from a capsule machine, until they like the sound ([April 2021](https://aba.hatenablog.com/entry/2021/04/02/204732)). The README warns to do this last, because a new title changes all sounds ([README](https://github.com/abagames/crisp-game-lib/blob/4df7621bdacd97e6f66ce481902d2188d02b9930/README.md)).

Here you can see the person at work. Of 184 games in the two collections up to June 2024, 180 have generated music, and in 171 of these a number was set by hand. In 117 it is ten or less (our own count, after the [first](https://github.com/abagames/crisp-game-lib-games/tree/cfb39d2f988feb5918eb83697145b5a35adabf58/docs) and the [second collection](https://github.com/abagames/crisp-game-lib-11-games/tree/6fea4eefe2deaa42706051d96a04ec9e36104696/docs)). If Cho counted up from one, that number says how many versions they heard. They don't say that they did, and values such as 2,000 or 9,000 look like jumps.

Does the next number give another sound? That depends on the sound library:

| | Older library, sounds-some-sounds 3.1.1 | Newer library, algo-chip 1.1.0 | Source |
| --- | --- | --- | --- |
| How the seed becomes the first random value | 32 empty rounds of mixing | One multiplication and one addition | [random.ts](https://github.com/abagames/sounds-some-sounds/blob/f89e93c5dd183a76b24c5d25d5eca4b55bfbd434/src/random.ts), [seGenerator.ts](https://github.com/abagames/algo-chip/blob/3d5e3de95c1c282f4c18b246f9bc2bdea1eebc85/packages/core/src/se/seGenerator.ts) |
| What the first values decide | Yes or no for parts of a preset, and the pitch | One of 4 or 5 templates, then the numbers in it | [presets](https://github.com/abagames/sounds-some-sounds/blob/f89e93c5dd183a76b24c5d25d5eca4b55bfbd434/lib/jsfx/index.js), [seGenerator.ts](https://github.com/abagames/algo-chip/blob/3d5e3de95c1c282f4c18b246f9bc2bdea1eebc85/packages/core/src/se/seGenerator.ts) |
| Next seed, same recipe | 43% to 81% of the time | 99.8% | Our own model, after [random.ts](https://github.com/abagames/sounds-some-sounds/blob/f89e93c5dd183a76b24c5d25d5eca4b55bfbd434/src/random.ts) and [seGenerator.ts](https://github.com/abagames/algo-chip/blob/3d5e3de95c1c282f4c18b246f9bc2bdea1eebc85/packages/core/src/se/seGenerator.ts) |
| Any two seeds, same recipe | 2% to 50% | 21% to 27% | Our own model, after [random.ts](https://github.com/abagames/sounds-some-sounds/blob/f89e93c5dd183a76b24c5d25d5eca4b55bfbd434/src/random.ts) and [seGenerator.ts](https://github.com/abagames/algo-chip/blob/3d5e3de95c1c282f4c18b246f9bc2bdea1eebc85/packages/core/src/se/seGenerator.ts) |
| Start pitch, next seed | 1.7 to 8.9 semitones apart | 0.6 to 2.5 | Our own model, after [random.ts](https://github.com/abagames/sounds-some-sounds/blob/f89e93c5dd183a76b24c5d25d5eca4b55bfbd434/src/random.ts) and [seGenerator.ts](https://github.com/abagames/algo-chip/blob/3d5e3de95c1c282f4c18b246f9bc2bdea1eebc85/packages/core/src/se/seGenerator.ts) |
| Start pitch, any two seeds | 2.3 to 18 semitones apart | 3.7 to 11 | Our own model, after [random.ts](https://github.com/abagames/sounds-some-sounds/blob/f89e93c5dd183a76b24c5d25d5eca4b55bfbd434/src/random.ts) and [seGenerator.ts](https://github.com/abagames/algo-chip/blob/3d5e3de95c1c282f4c18b246f9bc2bdea1eebc85/packages/core/src/se/seGenerator.ts) |

A *recipe* is here the template, or the same answers to all yes-or-no questions. In the newer library you count through 516 to 645 seeds on average before the template changes. A step of one gives a variation of the same sound. That is useful if you nearly like it. If you want another kind of sound, jump by thousands, or [mix the seed](../../general/randomness.md#SEED-4) first. In [Slay the Spire 2](../slay-the-spire-2/README.md), first numbers that followed the seed in straight lines told players what was coming. Here they do no such harm. All this is our reading of the source code, and a model of the numbers only. We listened to nothing, and the music isn't in the table. There the library draws the style with a generator of the older kind ([audio.ts](https://github.com/abagames/crisp-game-lib/blob/4df7621bdacd97e6f66ce481902d2188d02b9930/src/audio.ts)).

The demo goes this way step by step, with three invented games: from the letters of a title to a number, from the number to a recipe, and from the recipe to a coin that one can hear and see. It also shows that one coin alone isn't unique. The library's four recipes allow 49 different coins if one leaves out how loud they are, and two titles share one in about 1 of 45 cases (our own count, after [seGenerator.ts](https://github.com/abagames/algo-chip/blob/3d5e3de95c1c282f4c18b246f9bc2bdea1eebc85/packages/core/src/se/seGenerator.ts)). It's the whole set of sounds that belongs to one game.

<div class="demo" data-demo="a-title-that-makes-its-own-sounds" data-step="4" data-steps="1-8" markdown>

[Interactive demo: How a game’s title turns into its own sounds, steps 1 to 8](../../demos/a-title-that-makes-its-own-sounds.html#step=4&steps=1-8)

</div>

## How does the difficulty grow?

The library offers one number, `difficulty`. It is 1 at the start and goes up by one each minute ([main.ts](https://github.com/abagames/crisp-game-lib/blob/4df7621bdacd97e6f66ce481902d2188d02b9930/src/main.ts)). What it changes is up to the game. In the rules of 2021 it was mostly the speed, because players hardly find a mistake unfair if the game only got faster ([May 2022](https://dev.to/abagames/i-have-created-139-games-in-one-year-by-patterning-my-game-making-gc2)). Of the 184 games, 177 use the number, and 122 of them use its square root somewhere (our own count, after the [first](https://github.com/abagames/crisp-game-lib-games/tree/cfb39d2f988feb5918eb83697145b5a35adabf58/docs) and the [second collection](https://github.com/abagames/crisp-game-lib-11-games/tree/6fea4eefe2deaa42706051d96a04ec9e36104696/docs)).

Cho explains why. A straight line is usually fine. But some things become impossible when they get too big, such as the size of an enemy. For these they take the root, which rises more and more slowly ([interview, 2024](https://blog.gingerbeardman.com/2024/02/10/interview-kenta-cho-indie-game-developer/)). Their book has a third form. It starts from the length of a game: if most players should lose after three minutes, and most lose when it is twice as hard, then the difficulty should be 2 at three minutes ([difficulty curve](https://abagames.github.io/joys-of-small-game-development-en/difficulty/curve.html)).

| Clock | After 1, 3 and 5 minutes | Twice as hard after | Three times as hard after | Middle game, answers in 0.4 s and in 0.3 s | Source |
| --- | --- | --- | --- | --- | --- |
| Plain: 1 + minutes | 2, 4, 6 | 1 min | 2 min | 0.65 and 1.1 min | [main.ts](https://github.com/abagames/crisp-game-lib/blob/4df7621bdacd97e6f66ce481902d2188d02b9930/src/main.ts), our own model |
| Its root | 1.4, 2, 2.4 | 3 min | 8 min | 1.3 and 2.6 min | [main.ts](https://github.com/abagames/crisp-game-lib/blob/4df7621bdacd97e6f66ce481902d2188d02b9930/src/main.ts), our own model |
| The book's formula | 1.6, 2, 2.3 | 2.8 min | 11.1 min | 0.8 and 2.1 min | [difficulty curve](https://abagames.github.io/joys-of-small-game-development-en/difficulty/curve.html), our own model |

The last numbers come from a toy model. At the start there is one danger each second, with one second to answer it. Both times shrink as the clock rises, and answers vary around the player's average. It shows one thing: a plain clock ends the game soon for everybody, and a root lets better players get much further. The faster player lasts 1.6 to 1.8 times as long with the plain clock, about twice as long with its root, and 2.5 to 2.7 times with the book's formula. The minutes themselves mean nothing for a real game. Real games have dangers that you see coming, and 90 of the 184 use the plain clock and its root side by side (our own count, after the [first](https://github.com/abagames/crisp-game-lib-games/tree/cfb39d2f988feb5918eb83697145b5a35adabf58/docs) and the [second collection](https://github.com/abagames/crisp-game-lib-11-games/tree/6fea4eefe2deaa42706051d96a04ec9e36104696/docs)).

Choose the length first and the form of the curve second. Then find the numbers by playing. Cho's agents now do a part of that with programs that are fitted to Cho's own play. Slowing down a strong program wasn't enough. A program with slow reactions made three to seven times as many mistakes in one game as Cho, who moves before the bullets are fired ([November 2026](https://dev.to/abagames/seven-tricks-for-making-better-action-games-with-claude-opus-55-628)).

## From the dream machine to the daily game

In 2015 Cho wished for a machine that makes games. The developer would play them, keep the good ones and throw the others away. Most could be bad, if only they were different enough ([November 2015](https://aba.hatenablog.com/entry/2015/11/22/195153)). The first two attempts failed at both ends: too little variety, and no good test for what is a game ([November 2015](https://aba.hatenablog.com/entry/2015/11/22/195153), [May 2017](https://aba.hatenablog.com/entry/2017/05/29/212020)). The book of 2023 repeats the wish, and calls it "a dream machine" ([Cho's book](https://abagames.github.io/joys-of-small-game-development-en/generation/)).

In December 2026 Cho has an agent that makes one game a day, and quotes the old text. Now they know, they write, that only choosing isn't much fun. New games every day are a joy for the player in them, not for the developer. That joy was in writing code, between the game in the head and the game that can be made. They also notice that they drift towards the kinds of game that agents are good at. Agents imitate known games well and are weak at new ones ([December 2026](https://aba.hatenablog.com/entry/2026/12/15/194822)).

This isn't a proof that nobody would enjoy it. It is one person, whose oldest game still on the web is from 1989 ([Cho, February 2026](https://dev.to/abagames/i-kept-enjoying-game-programming-and-ended-up-with-500-homemade-games-2j4g)). But it is a question for every tool: which part of the work do its users want to keep?

## What others say

- **Players praise what the person decided.** For PC Gamer, Cho's games are "about the table-flip, the one mechanic or idea that everything else in the game revolves around" ([PC Gamer, January 2024](https://www.pcgamer.com/this-pac-man-inspired-one-button-corridor-gobbler-just-ate-several-hours-of-my-day/)).
- **And what the program made.** One player of PAKU PAKU: "I wish I could articulate why the music and dying sound effect are both so great." ([Hacker News](https://news.ycombinator.com/item?id=38845510)). Both come from the library. The seed in this game is 9, set by hand ([main.js](https://github.com/abagames/crisp-game-lib-11-games/blob/6fea4eefe2deaa42706051d96a04ec9e36104696/docs/pakupaku/main.js)).
- **They disagree about fairness.** For the same player, "when I die I feel like I made a dumb mistake". Another: "I don't feel like it was my mistake when I got killed often, for one thing the ghost is faster than me" ([Hacker News](https://news.ycombinator.com/item?id=38845510)). In this game everything speeds up with the plain clock ([main.js](https://github.com/abagames/crisp-game-lib-11-games/blob/6fea4eefe2deaa42706051d96a04ec9e36104696/docs/pakupaku/main.js)).
- **A user of the library likes the exchange.** JunoNgx, who wrote a long tutorial, says of the sounds: "you are putting in minimum work while still achieving a relatively unique audio experience for each of your games" ([tutorial, 2021](https://github.com/JunoNgx/crisp-game-lib-tutorial/blob/8dcd936ccc3ba1b7bc81d27ee299b33452cef2d7/README.md)).
- **People wrote programs that play.** In the thread of 2024 one small program reached 9,000 points at the first try. A changed one got into the hundreds of thousands ([Hacker News](https://news.ycombinator.com/item?id=38845510)). A later one reports more than a million, but "cannot consistently achieve the highest score" ([pakupaku-ai](https://github.com/creme332/pakupaku-ai/blob/0e00972d1553ef4e55b026a832d9371d791d5f26/README.md)).

## What the sources don't say

- We found no study that uses crisp-game-lib or its games as a benchmark for agents. The programs above were made for fun, and Cho's own benchmark is another game, without the library ([Cho, April 2026](https://aba.hatenablog.com/entry/2026/04/25/161542)).
- Cho doesn't know which of the many instructions to the model help. They write so themselves ([July 2025](https://aba.hatenablog.com/entry/2025/07/14/205656)). No source compares games with and without random words.
- We found no judgement of the batches by anybody but Cho. Another person might agree more with the judges, or less ([history](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/archive/retired-batch-selection/game-selection-workflow-history.md)).
- We don't know how much time the person spends on one game today. Cho's aim was one hour in 2021, and three hours in 2024 ([April 2021](https://aba.hatenablog.com/entry/2021/04/02/204732), [interview](https://blog.gingerbeardman.com/2024/02/10/interview-kenta-cho-indie-game-developer/)).
- For the larger games of autumn 2026 we found no count of the ones that were thrown away ([AGENTS.md](https://github.com/abagames/agentic-gamedev-games/blob/c62d94a2cce6ad9af40f0eb3d2a55fc29726dd91/AGENTS.md), [December 2026](https://aba.hatenablog.com/entry/2026/12/15/194822)).

## Versions

| When | What changed | Source |
| --- | --- | --- |
| November 2015 | GameMechRandomizer: random effects of a button, tested by a clever and a stupid program | [Cho](https://aba.hatenablog.com/entry/2015/11/22/195153) |
| May 2017 | game-combinator: the rules of ten games in a small language of its own, mixed by a program. People can mark the ones to breed from | [Cho](https://aba.hatenablog.com/entry/2017/05/29/212020) |
| April 2021 | crisp-game-lib introduced, with sounds and music from a seed | [Cho](https://aba.hatenablog.com/entry/2021/04/02/204732) |
| November 2023 | One Button Game Builder: a chat model gets a theme, offers five ideas and writes the code step by step | [Cho](https://aba.hatenablog.com/entry/2023/11/25/095338) |
| March 2025 | ChatCraftClick: the model plays its own concepts in a simulation | [Cho](https://dev.to/abagames/getting-llms-to-create-play-evaluate-and-improve-games-4j81) |
| July 2025 | No filter: eight toys at once, and Cho makes the game | [Cho](https://aba.hatenablog.com/entry/2025/07/14/205656) |
| January 2026 | Tags drawn by a script, and a search that looks for simple ways to win | [Cho](https://aba.hatenablog.com/entry/2026/01/19/180252) |
| June 2026 | Version 1.5.0 of the library, the state described here. Its start page loads the sound library algo-chip, and the older one beside it | [index.html](https://github.com/abagames/crisp-game-lib/blob/4df7621bdacd97e6f66ce481902d2188d02b9930/docs/index.html) |
| July 2026 | Batches of ten, a forecast of Cho's taste, and its end on 18 July | [history](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/archive/retired-batch-selection/game-selection-workflow-history.md) |
| October to December 2026 | Larger games, two drawn words, test players fitted to Cho, one game a day | [November 2026](https://dev.to/abagames/seven-tricks-for-making-better-action-games-with-claude-opus-55-628), [December 2026](https://aba.hatenablog.com/entry/2026/12/15/194822) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Let programs sort out what is broken, and let a person choose from the rest | [`DESIGN-16`](../../specific/game-design/README.md#DESIGN-16), [`DESIGN-6`](../../specific/game-design/README.md#DESIGN-6) | [history](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/archive/retired-batch-selection/game-selection-workflow-history.md), [AAAWorld](https://arxiv.org/abs/2611.38800) |
| Compare every forecast with chance. With ten games, one hit among the top three says nothing | [`DESIGN-16`](../../specific/game-design/README.md#DESIGN-16) | [history](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/archive/retired-batch-selection/game-selection-workflow-history.md) |
| A test on games that were already judged isn't enough. Forecast the next ones before anybody plays them | [Game design](../../specific/game-design/README.md): no rule yet | [history](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/archive/retired-batch-selection/game-selection-workflow-history.md) |
| Don't let a program improve a game by its own score alone. Give it the words of somebody who played | [`DESIGN-46`](../../specific/game-design/README.md#DESIGN-46), [`BHV-4`](../../specific/behaviour/README.md#BHV-4) | [Cho, March 2026](https://aba.hatenablog.com/entry/2026/03/11/182225), [AAAWorld](https://arxiv.org/abs/2611.38800) |
| A measure of skill finds games that play themselves. It doesn't find the ones that are liked | [`DESIGN-7`](../../specific/game-design/README.md#DESIGN-7) | [rules of the selection](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/archive/retired-batch-selection/game-selection.md), [Mortar](https://arxiv.org/abs/2601.00105) |
| Give a language model something from outside to start from, or it offers the same again | [`ML-35`](../../general/machine-learning.md#ML-35) | [Cho, November 2026](https://dev.to/abagames/seven-tricks-for-making-better-action-games-with-claude-opus-55-628), [TinyStories](https://arxiv.org/abs/2305.07759) |
| Look at what a filter throws away. The odd ones may be the interesting ones | [`TAX-71`](../../general/taxonomy.md#TAX-71) | [Cho, March 2025](https://dev.to/abagames/getting-llms-to-create-play-evaluate-and-improve-games-4j81) |
| If people count up seeds by hand, mix the seed, or tell them how far to jump | [`SEED-4`](../../general/randomness.md#SEED-4), [`TAX-85`](../../general/taxonomy.md#TAX-85) | [seGenerator.ts](https://github.com/abagames/algo-chip/blob/3d5e3de95c1c282f4c18b246f9bc2bdea1eebc85/packages/core/src/se/seGenerator.ts), [April 2021](https://aba.hatenablog.com/entry/2021/04/02/204732) |
| Let speed grow in a straight line, and sizes that become unfair by the root | [`BUL-14`](../../specific/bullet-patterns/README.md#BUL-14) | [difficulty curve](https://abagames.github.io/joys-of-small-game-development-en/difficulty/curve.html), [interview](https://blog.gingerbeardman.com/2024/02/10/interview-kenta-cho-indie-game-developer/) |
| Fit test players to the people who will play, from records of their play | [`DESIGN-19`](../../specific/game-design/README.md#DESIGN-19) | [Cho, November 2026](https://dev.to/abagames/seven-tricks-for-making-better-action-games-with-claude-opus-55-628) |
| Before you automate a part, ask whether it is the part that people like to do | [`DESIGN-3`](../../specific/game-design/README.md#DESIGN-3) | [Cho, December 2026](https://aba.hatenablog.com/entry/2026/12/15/194822) |

## How our counts were made

- **Games.** A program read the source files of the 184 games in Cho's two collections up to June 2024 as text. It left out the pages of examples and the template. A game that lies in both collections counts once. A third collection, for versions 1.2 to 1.5 of the library, was not counted. It looked for the switch for music, a seed other than zero, the word `difficulty`, and its square root ([first collection](https://github.com/abagames/crisp-game-lib-games/tree/cfb39d2f988feb5918eb83697145b5a35adabf58/docs), [second collection](https://github.com/abagames/crisp-game-lib-11-games/tree/6fea4eefe2deaa42706051d96a04ec9e36104696/docs)). The games are those that Cho kept, so nothing here counts the ones that were thrown away. They were made with older sound libraries. So the seeds say nothing about how Cho works with algo-chip.
- **Seeds.** For algo-chip we took the templates from its source code and counted the change of template over all seeds of 32 bits. The start pitch comes from 400,000 random pairs for each of ten kinds of sound ([seGenerator.ts](https://github.com/abagames/algo-chip/blob/3d5e3de95c1c282f4c18b246f9bc2bdea1eebc85/packages/core/src/se/seGenerator.ts)). For the older library we rebuilt the yes-or-no questions and the first pitch of six presets, with 200,000 pairs each, and only for the first voice ([random.ts](https://github.com/abagames/sounds-some-sounds/blob/f89e93c5dd183a76b24c5d25d5eca4b55bfbd434/src/random.ts)). With the other voices, fewer seeds would share a recipe.
- **Chance.** We counted all 3,628,800 orders of ten games. That assumes no ties. The judges' orders may have had some (our own count, after the [history](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/archive/retired-batch-selection/game-selection-workflow-history.md)).
- **Attempts in July 2026.** The number of a batch is in the notes of the published games. One of the eight comes from batch 9 ([RECOIL RADAR](https://github.com/abagames/claude-one-button-game-creation/blob/d81f02a0928b35d9c979e9918aa9dc3c2770821b/docs/recoil-radar/README.md)). We took ten games for each of the nine batches, as the README asks. The early ones may have had more or fewer.
- **Difficulty.** 20,001 games for each clock and player. Answers follow a log-normal curve. We also changed how much the answers vary. The minutes change a lot, but the order of the three clocks by the gap between the two players stays the same (our own model, after [main.ts](https://github.com/abagames/crisp-game-lib/blob/4df7621bdacd97e6f66ce481902d2188d02b9930/src/main.ts) and the [difficulty curve](https://abagames.github.io/joys-of-small-game-development-en/difficulty/curve.html)).
- **A second program**, written apart in another language, did all of this again and agrees. Counts are the same, and simulated values differ in the last digit that we give, or not at all (our own check, after [main.ts](https://github.com/abagames/crisp-game-lib/blob/4df7621bdacd97e6f66ce481902d2188d02b9930/src/main.ts)).

## Open-source implementations

- `7` [abagames/crisp-game-lib](https://github.com/abagames/crisp-game-lib) (TypeScript, MIT): the library, with a guide that explains it to language models.
- `6` [abagames/claude-one-button-game-creation](https://github.com/abagames/claude-one-button-game-creation) (JavaScript, MIT): workflows, tags and published games. The attempts that were given up are kept in an archive, with the reasons.
- `5` [abagames/agentic-gamedev-skills](https://github.com/abagames/agentic-gamedev-skills) (MIT): instructions for agents about ideas, balance, test players and game feel.
- `5` [JunoNgx/crisp-game-lib-tutorial](https://github.com/JunoNgx/crisp-game-lib-tutorial/blob/8dcd936ccc3ba1b7bc81d27ee299b33452cef2d7/README.md) (JavaScript, MIT): how to write a game with the library, step by step.
- `4` [abagames/algo-chip](https://github.com/abagames/algo-chip) (TypeScript, MIT): chiptune music and sound effects from a seed.
- `3` [abagames/game-combinator](https://github.com/abagames/game-combinator) (JavaScript, MIT): the experiment of 2017.
