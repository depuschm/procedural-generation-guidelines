<!-- rule-prefix: PLAT -->
# Platformer levels

Scope: side-view levels that the player runs and jumps through, built from the rhythm of the player's actions, from patterns, or from slices of existing levels. Levels belong to the game scenarios layer of the [Hendrikx pyramid](../../general/taxonomy.md): the way and order in which game events unfold. Side-view levels made of rooms on a grid or a graph, such as Spelunky's and Dead Cells', are covered in [dungeons and levels](../dungeons/README.md), and side-view worlds dug out of terrain, such as Terraria's, in [terrain](../terrain/README.md).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

## Adopted references

- `9` [Rhythm-Based Level Generation for 2D Platformers](https://expressiveintelligence.github.io/papers/smith-fdg-09.pdf) (Gillian Smith, Mike Treanor, Jim Whitehead and Michael Mateas, FDG 2009): Launchpad, the generator that first makes a rhythm of player actions and then geometry that fits it, with a grammar, a physics model, two critics and rules for coins. **Start here.**
- `8` [Constructive generation methods for dungeons and levels](https://www.pcgbook.com/chapter03.pdf) (Shaker, Liapis, Togelius, Lopes and Bidarra, *Procedural Content Generation in Games*, chapter 3, 2016): sections 3.6 to 3.8 cover platformer levels: platforms and gaps, Smith et al.'s rhythm-based generation and occupancy-regulated extension compared, a six-pass generator, and a lab exercise.
- `8` [The 2010 Mario AI Championship: Level Generation Track](https://julian.togelius.com/Shaker2011The.pdf) (Noor Shaker, Julian Togelius, Georgios N. Yannakakis and the entrants, IEEE TCIAIG, 2011): the first competition for level generators, its rules and judging, and six generators for Infinite Mario Bros, each described by its author.
- `8` [How to Make Insane, Procedural Platformer Levels](https://www.gamedeveloper.com/design/how-to-make-insane-procedural-platformer-levels) (Jordan Fisher, Game Developer, 10 May 2012, Developer): how Cloudberry Kingdom builds fast, hard levels by a depth-first search that adds one block at a time and asks a player AI whether the level can still be beaten. Written while the game was on Kickstarter; see [Cloudberry Kingdom](../../examples/cloudberry-kingdom/README.md).
- `7` [Expressive Design Tools: Procedural Content Generation for Game Designers](https://escholarship.org/content/qt0fn558gq/qt0fn558gq.pdf) (Gillian Smith, PhD dissertation, UC Santa Cruz, 2012): chapter 4 is the fullest open account of Launchpad, with its table of parameters and why it uses generate-and-test; chapter 5 covers Tanagra.
- `7` [A Multi-level Level Generator](https://julian.togelius.com/Dahlskog2014Multi.pdf) (Steve Dahlskog and Julian Togelius, CIG 2014): Super Mario Bros. levels described by patterns at three scales, vertical slices, designed features and sequences of features, and evolved towards them.
- `7` [Procedural Level Design for Platform Games](https://cdn.aaai.org/AIIDE/2006/AIIDE06-022.pdf) (Kate Compton and Michael Mateas, AIIDE 2006): the earliest model of platformer levels as a hierarchy of components, rhythmic patterns, cells and cell structures. Only the pattern builder was implemented.

## How it works

A platformer level is mostly a sequence of challenges to move through, so most generators decide the order and spacing of challenges first and the exact tiles second. Compton and Mateas proposed "a new four-layer hierarchy to represent platform game levels, with a focus on representing repetition, rhythm, and connectivity": components such as platforms and gaps, patterns that group them rhythmically, cells built from linear patterns, and cell structures such as branches, hubs and portals that make the level non-linear ([Compton and Mateas](https://cdn.aaai.org/AIIDE/2006/AIIDE06-022.pdf)). Smith, Cha and Whitehead split levels in a similar way, into cells, each "a section of linear gameplay", made of small rhythm groups of challenge, and noted that rest areas "are especially important in difficult levels" ([Smith, Cha and Whitehead](https://expressiveintelligence.github.io/papers/smith-sandbox-08.pdf)).

Launchpad turns this into a generator in two steps, "first generating rhythms, then generating geometry based on those rhythms". A rhythm is a list of moves and jumps with start and end times, regular, swung or random, 5 to 20 seconds long. Its moving, jumping and waiting states are the non-terminals of a grammar whose rules turn each state into geometry, constrained by a model of the avatar's physics so that every piece can be played. Rhythm groups are joined by small rest platforms. Because a grammar captures local constraints but not global ones, Launchpad builds 1000 candidate levels and keeps the one that two critics like best: one compares the level with a path the designer draws, the other with the mix of components the designer asked for ([Smith et al., 2009](https://expressiveintelligence.github.io/papers/smith-fdg-09.pdf); [Smith, 2012](https://escholarship.org/content/qt0fn558gq/qt0fn558gq.pdf)). The shipped game Sure Footing uses the same split: an action generator that "adopts the principle of procedural grammars from LaunchPad", and a geometry generator that maps each action to a hand-made chunk ([Thompson](https://www.gamedeveloper.com/design/keep-running-procedural-level-generation-in-sure-footing)).

The demo below follows Launchpad from rhythm to coins: 100 rhythms, a grammar over the moving, jumping and waiting states, 1,000 candidate levels and the two critics. Its physics numbers are its own, since Launchpad leaves them to the designer; it measures the average distance to the line, as the dissertation does; and it divides each critic's score by its median before adding them, where the papers add the raw values ([Smith, 2012](https://escholarship.org/content/qt0fn558gq/qt0fn558gq.pdf)).

<div class="demo" data-demo="rhythm-levels" data-step="5" data-steps="1-13" markdown>

[Interactive demo: rhythm-based platformer levels, steps 1 to 13](../../demos/rhythm-levels.html#step=5&steps=1-13)

</div>

Rhythm groups can also come from the score alone. Sorenson and Pasquier evolve a level as a list of platform offsets with a genetic algorithm. They rate each jump by its distance less the room to land at both ends, and add that challenge up over time, less a constant decay, as the player's anxiety. Fun as a match between challenge and a constant skill gives levels of nearly constant challenge; fun gained while anxiety climbs to an upper threshold and then while it falls to a lower one gives levels with clear rhythm groups ([Sorenson and Pasquier, The Evolution of Fun](https://computationalcreativity.net/iccc2010/papers/sorenson-pasquier.pdf)). Their entry to the 2010 Mario AI Championship found rhythm groups at periods of low challenge and scored each against an ideal amount of challenge ([Shaker et al., 2011](https://julian.togelius.com/Shaker2011The.pdf)). The demo below runs all three fitness functions on block levels; its search is far shorter than the paper's, and its thresholds and timing are its own.

<div class="demo" data-demo="challenge-rhythm" data-step="6" data-steps="1-7" markdown>

[Interactive demo: levels bred for a rhythm of challenge, steps 1 to 7](../../demos/challenge-rhythm.html#step=6&steps=1-7)

</div>

Sure Footing gives each of the two steps its own budget. The action budget is spent on a grammar's rules, each with a cost; the geometry budget buys dearer, harder variants of the hand-made chunk for each action; and a second pass puts coins and obstacles only on the platforms designers marked ([Dewsbury et al., 2016](https://pcgworkshop.com/archive/dewsbury2016scalable.pdf)). The demo below shows the chunks, the geometry budget and the second pass, with chunks and costs of its own; the whole generator is on the [Sure Footing](../../examples/sure-footing/README.md) page.

<div class="demo" data-demo="budget-sprints" data-step="6" data-steps="5-7" markdown>

[Interactive demo: sprints from two budgets, steps 5 to 7](../../demos/budget-sprints.html#step=6&steps=5-7)

</div>

Other generators get the order of challenges from data. Dahlskog and Togelius analysed Super Mario Bros. into 23 patterns, and then into patterns at three scales: single vertical slices, designed features such as gaps and valleys, and sequences of features, including ones where a feature "first appears in a simpler form and then in a more complex form" ([Dahlskog and Togelius, 2012](https://julian.togelius.com/Dahlskog2012Patterns.pdf); [2014](https://julian.togelius.com/Dahlskog2014Multi.pdf)). With Nelson, they rebuilt levels slice by slice from n-grams of the slices before ([Dahlskog, Togelius and Nelson](https://www.kmjn.org/publications/NgramLevels_MT14.pdf)), and Summerville and Mateas trained LSTM networks on single tiles read column by column ([Summerville and Mateas](https://arxiv.org/abs/1603.00930)). More on learned levels is in [machine learning](../../general/machine-learning.md).

<div class="demo" data-demo="ngram-levels" data-step="5" data-steps="1-11" markdown>

[Interactive demo: levels from n-grams of vertical slices, steps 1 to 11](../../demos/ngram-levels.html#step=5&steps=1-11)

</div>

Whatever builds the level, someone has to show that it can be finished. Launchpad gets this from its construction: it "can guarantee level playability by creating locally-playable components and connecting them with safe walking areas" ([Smith, 2012](https://escholarship.org/content/qt0fn558gq/qt0fn558gq.pdf)). Cloudberry Kingdom gets it from play: "The player AI directly proves the levels are possible by beating them" ([Fisher](https://www.gamedeveloper.com/design/how-to-make-insane-procedural-platformer-levels)). Occupancy-regulated extension, which attaches hand-made chunks where the player might stand, can reproduce a wide range of levels "but does not guarantee playability" ([Mawhorter and Mateas](https://www.cs.hmc.edu/~pmawhorter/research/papers/procedural_level_generation_using_occupancy_regulated_extension-Mawhorter_Mateas-2010.pdf)). Endless runners can size each piece from the player's speed: in Canabalt the largest gap is "roughly two thirds the horizontal speed of the player", so a player slowed by one crate still makes the jump ([Saltsman](https://www.gamedeveloper.com/design/tuning-canabalt)).

The demo below makes a run of rooftops that way, one building ahead of the runner: the gap, width and climb come from the speed, a countdown leaves 3 to 8 buildings between special ones ([`PLAT-4`](#PLAT-4)), and step 8 draws the furthest jumps at full speed and at 70% of it over the widest gap ([`PLAT-3`](#PLAT-3); [Saltsman](https://www.gamedeveloper.com/design/tuning-canabalt), [Canabalt port, Sequence.hx](https://raw.githubusercontent.com/ninjamuffin99/canabalt-hf/a1f44cc39275474b644cea63b30a553c71f235fc/source/Sequence.hx)).

<div class="demo" data-demo="rooftop-run" data-step="8" data-steps="3-8" markdown>

[Interactive demo: an endless run sized from speed, steps 3 to 8](../../demos/rooftop-run.html#step=8&steps=3-8)

</div>

The next demo grows a level by occupancy-regulated extension, with a library of chunks of its own: it chooses an anchor, tests every chunk against the level at each of the chunk's anchors, picks one that fits by weight and pastes it, adds a free anchor when nothing fits, then extends the ground, fixes tiles that don't exist and thins out bonuses and creatures. Its last step adds what the method lacks, a reach check of the demo's own that marks the anchors a simple runner can never get to ([Mawhorter and Mateas](https://www.cs.hmc.edu/~pmawhorter/research/papers/procedural_level_generation_using_occupancy_regulated_extension-Mawhorter_Mateas-2010.pdf)).

<div class="demo" data-demo="ore-levels" data-step="14" data-steps="1-14" markdown>

[Interactive demo: a level grown from where the player might stand, steps 1 to 14](../../demos/ore-levels.html#step=14&steps=1-14)

</div>

The demo after it gets its guarantee the way Cloudberry Kingdom does, from a player AI, with a runner, physics and heuristics of its own. A depth-first search adds one block at a time and keeps it only if the player AI can still reach it from the start; after ten failed blocks at a node it deletes the last block and backs up. The AI's own run is the proof that the level can be finished, and obstacles are added last, only where they keep clear of that run ([Fisher](https://www.gamedeveloper.com/design/how-to-make-insane-procedural-platformer-levels)).

<div class="demo" data-demo="player-ai-levels" data-step="7" data-steps="4-10" markdown>

[Interactive demo: a level searched block by block with a player AI, steps 4 to 10](../../demos/player-ai-levels.html#step=7&steps=4-10)

</div>

The 2010 Mario AI Championship compared six generators by asking players which of two levels was more fun. Ben Weber's multi-pass generator, which walks the level from left to right once for each kind of component, won by one vote, and the organisers noted that "the simplest solution won" ([Shaker et al., 2011](https://julian.togelius.com/Shaker2011The.pdf)).

## Techniques

| Technique | What it does | Good for | Source |
| --- | --- | --- | --- |
| Rhythm, then geometry | Generates the timing of the player's moves and jumps, turns each action into geometry with a grammar, and picks among candidates with critics | Levels with a clear beat, tuned with a few parameters | [Smith et al., 2009](https://expressiveintelligence.github.io/papers/smith-fdg-09.pdf) |
| Hierarchy of patterns and cells | Groups components into rhythmic patterns, patterns into cells, and cells into branches, hubs and other structures | Planning non-linear levels from linear pieces | [Compton and Mateas](https://cdn.aaai.org/AIIDE/2006/AIIDE06-022.pdf) |
| Multi-pass placement | Walks the level from left to right once for each component type, with events chosen by weighted probabilities | A simple, fast baseline | [Shaker et al., 2011](https://julian.togelius.com/Shaker2011The.pdf) |
| Chunks at anchors | Attaches hand-made chunks at positions the player might occupy | Variety that looks designed, with a separate check of playability | [Mawhorter and Mateas](https://www.cs.hmc.edu/~pmawhorter/research/papers/procedural_level_generation_using_occupancy_regulated_extension-Mawhorter_Mateas-2010.pdf) |
| Search with a player AI | Adds blocks one at a time in a depth-first search and keeps only those that the player AI can still get past | Hard levels that must always be possible | [Fisher](https://www.gamedeveloper.com/design/how-to-make-insane-procedural-platformer-levels) |
| Next piece from speed | Sizes the next gap and building from the player's current speed | Endless runners | [Saltsman](https://www.gamedeveloper.com/design/tuning-canabalt) |
| Actions to hand-made chunks | Generates a sequence of actions with a grammar, then maps each action to a hand-made chunk | Rhythm with a designed look | [Thompson](https://www.gamedeveloper.com/design/keep-running-procedural-level-generation-in-sure-footing) |
| Grammatical evolution | Evolves derivations of a design grammar of chunks, and removes overlapping chunks by a fixed priority | Search over a grammar | [Shaker et al., 2012](https://julian.togelius.com/Shaker2012Evolving.pdf) |
| Patterns as objectives | Evolves levels of vertical slices towards patterns at three scales | Copying the structure of a target level | [Dahlskog and Togelius, 2014](https://julian.togelius.com/Dahlskog2014Multi.pdf) |
| N-grams of slices | Builds a level slice by slice from the slices that followed the same context in example levels | A style learned from a few levels | [Dahlskog, Togelius and Nelson](https://www.kmjn.org/publications/NgramLevels_MT14.pdf) |
| Sequence models with paths | Reads levels tile by tile, column by column, with the path of a player written into the training data | Learned levels that can be finished | [Summerville and Mateas](https://arxiv.org/abs/1603.00930) |

## Key rules

Only rules the adopted references don't already cover, or choices between options they leave open.

- `8` `PLAT-1` **Generate the rhythm of the player's actions first, then the geometry that realises it.** Launchpad times moves and jumps before it places a platform, and Sure Footing's action generator feeds its geometry generator in the same way. ([Smith et al., 2009](https://expressiveintelligence.github.io/papers/smith-fdg-09.pdf), [Thompson](https://www.gamedeveloper.com/design/keep-running-procedural-level-generation-in-sure-footing))
- `8` `PLAT-2` **Show that every level can be finished, by construction from the avatar's physics or with a simulated player.** Launchpad joins locally playable pieces with safe walking areas, Cloudberry Kingdom has a player AI beat every level, and chunk assembly without such a check does not guarantee playability. ([Smith, 2012](https://escholarship.org/content/qt0fn558gq/qt0fn558gq.pdf), [Fisher](https://www.gamedeveloper.com/design/how-to-make-insane-procedural-platformer-levels), [Mawhorter and Mateas](https://www.cs.hmc.edu/~pmawhorter/research/papers/procedural_level_generation_using_occupancy_regulated_extension-Mawhorter_Mateas-2010.pdf))
- `7` `PLAT-3` **Size gaps and jumps from the avatar's movement, including its current speed.** Launchpad constrains its geometry with a physics model of the avatar, and Canabalt keeps the largest gap at about two thirds of the player's speed (a little over half in the port of its code), so a player who hits one crate can usually still clear it. ([Smith et al., 2009](https://expressiveintelligence.github.io/papers/smith-fdg-09.pdf), [Saltsman](https://www.gamedeveloper.com/design/tuning-canabalt), [Canabalt port, Sequence.hx](https://raw.githubusercontent.com/ninjamuffin99/canabalt-hf/a1f44cc39275474b644cea63b30a553c71f235fc/source/Sequence.hx))
- `7` `PLAT-4` **Put a rest between groups of challenges.** Launchpad joins rhythm groups with small rest platforms, Canabalt leaves about 10 seconds of normal buildings between special ones, and Sure Footing builds rest pieces between its sprints. ([Smith et al., 2009](https://expressiveintelligence.github.io/papers/smith-fdg-09.pdf), [Saltsman](https://www.gamedeveloper.com/design/tuning-canabalt), [Thompson](https://www.gamedeveloper.com/design/keep-running-procedural-level-generation-in-sure-footing))
- `7` `PLAT-5` **Judge whole levels as well as their parts, because grammars and Markov models only see local context.** Launchpad adds critics because "some design constraints are global", and Summerville and Mateas found that Markov chains give "good local coherence but poor global coherence". ([Smith et al., 2009](https://expressiveintelligence.github.io/papers/smith-fdg-09.pdf), [Summerville and Mateas](https://arxiv.org/abs/1603.00930))
- `6` `PLAT-6` **Say which definitions of linearity and leniency you use when you compare generators.** Smith and Whitehead's linearity is 0 for a highly linear level, while Horn et al. fit a line with R², so a level with many height differences has low linearity, and they note that their leniency differs from earlier work. ([Smith and Whitehead](https://www.pcgworkshop.com/archive/smith2010analyzing.pdf), [Horn et al.](http://www.fdg2014.org/papers/fdg2014_paper_14.pdf))
- `6` `PLAT-7` **Add obstacles and pickups only after the layout has passed its check, and only where they can't break it: off the path that the check proved, or on pieces that a designer allowed.** Cloudberry Kingdom adds obstacles once its player AI has beaten the skeleton of blocks, but none in the way of the AI's successful path; Sure Footing places coins and obstacles in a second process after the platforms, and designers mark which platforms it may consider. This is the platformer case of [`DUNG-4`](../dungeons/README.md#DUNG-4). ([Fisher, 2012](https://www.gamedeveloper.com/design/how-to-make-insane-procedural-platformer-levels), [Dewsbury et al., 2016](https://pcgworkshop.com/archive/dewsbury2016scalable.pdf))
- `5` `PLAT-8` **Start an endless level with a fixed, hand-made opening, and let the generator take over after it with its tightest constraints.** Every Canabalt run starts in the same office hallway, with the next building and the type of the first special building fixed in the code; every Sure Footing run starts on the same empty street in the same sector, and its running paces name actions that the generator can't use at the start. ([Sequence.hx](https://raw.githubusercontent.com/ninjamuffin99/canabalt-hf/a1f44cc39275474b644cea63b30a553c71f235fc/source/Sequence.hx), [Thompson](https://www.gamedeveloper.com/design/keep-running-procedural-level-generation-in-sure-footing))

## How to check

- `7` [Analyzing the Expressive Range of a Level Generator](https://www.pcgworkshop.com/archive/smith2010analyzing.pdf) (Gillian Smith and Jim Whitehead, PCG Workshop 2010): linearity and leniency plotted over 10,000 generated levels, which exposed a bias towards linear levels that a small tweak to Launchpad had caused. Checks `TAX-7` and `PLAT-6`.
- `7` [A Comparative Evaluation of Procedural Level Generators in the Mario AI Framework](http://www.fdg2014.org/papers/fdg2014_paper_14.pdf) (Britton Horn, Steve Dahlskog, Noor Shaker, Gillian Smith and Julian Togelius, FDG 2014): seven generators and the original levels compared with six measures, including leniency, linearity, density and pattern variation. Checks `PLAT-6`.
- `7` [Super Mario as a String](https://arxiv.org/abs/1603.00930) (Adam Summerville and Michael Mateas, 2016): the share of generated levels that a simulated agent can complete, measured for each way of reading the levels. Checks `PLAT-2`.

## Tools and libraries

- `6` [The VGLC: The Video Game Level Corpus](https://arxiv.org/abs/1606.07487) (Adam Summerville, Sam Snodgrass, Michael Mateas and Santiago Ontañón, PCG Workshop 2016): 428 levels from 12 games, including Super Mario Bros., as text with a legend for each tile, for training and comparing generators.

## Used in

| Example | How it generates this content | Source |
| --- | --- | --- |
| [Spelunky](../../examples/spelunky/README.md) | A solution path through a 4 × 4 grid of rooms, filled with hand-made room templates that have random chunks | [Yu, The Full Spelunky on Spelunky](https://makegames.tumblr.com/post/4061040007/the-full-spelunky-on-spelunky) |
| [Dead Cells](../../examples/dead-cells/README.md) | A hand-made graph of rooms for each biome, filled with hand-made rooms whose exits match | [Bénard, Building the Level Design of a procedurally generated Metroidvania](https://www.gamedeveloper.com/design/building-the-level-design-of-a-procedurally-generated-metroidvania-a-hybrid-approach-) |
| [Rogue Legacy](../../examples/rogue-legacy/README.md) | A castle grown door by door from hand-made rooms, zone by zone | [Rogue Legacy source code](https://github.com/flibitijibibo/RogueLegacy1) |
| [ANGELINA](../../examples/angelina/README.md), version 2 (2012) | Metroidvania levels of hand-made tiles, evolved together with powerups and kinds of enemy, and scored by how the area the player can reach grows as powerups are collected (Developer) | [Cook et al., 2012](https://www.possibilityspace.org/papers/evogames.pdf) |
| [Noita](../../examples/noita/README.md) | A hand-made map of biomes filled with herringbone Wang tiles, then simulated pixel by pixel | [Noita: a Game Based on Falling Sand Simulation](https://80.lv/articles/noita-a-game-based-on-falling-sand-simulation) |
| [Canabalt](../../examples/canabalt/README.md) | An endless run of buildings, each made when one leaves the screen, with its gap, width and height sized from the runner's current speed, and a special building every few buildings unless the numbers make it unfair (Developer, article and code) | [Saltsman, Tuning Canabalt](https://www.gamedeveloper.com/design/tuning-canabalt), [Canabalt port, Sequence.hx](https://raw.githubusercontent.com/ninjamuffin99/canabalt-hf/a1f44cc39275474b644cea63b30a553c71f235fc/source/Sequence.hx) |
| [Cloudberry Kingdom](../../examples/cloudberry-kingdom/README.md) | A depth-first search that adds one block at a time and keeps it only if a player AI can still reach it from the start, backing up from dead ends; obstacles are added last, off the AI's path, and thousands of parameters sit behind one difficulty rating (Developer, May 2012, before release) | [Fisher, How to Make Insane, Procedural Platformer Levels](https://www.gamedeveloper.com/design/how-to-make-insane-procedural-platformer-levels) |
| [Sure Footing](../../examples/sure-footing/README.md) | Endless sprints made in two phases, a grammar of actions under an action budget, then hand-made chunks tagged with actions and costs under a geometry budget, with a rest piece after each sprint and budgets that grow during a run (Developer, 2016 paper and 2018 article) | [Thompson, Keep Running](https://www.gamedeveloper.com/design/keep-running-procedural-level-generation-in-sure-footing), [Dewsbury et al., 2016](https://pcgworkshop.com/archive/dewsbury2016scalable.pdf) |
| [Infinite Mario Bros](../../examples/infinite-mario-bros/README.md) | Levels built left to right from five kinds of segment drawn by weights that follow the difficulty, with gaps of a fixed 2 or 3 tiles, no playability test, and a flat run to the exit (Developer: source code, 2006 release) | [LevelGenerator.java](https://raw.githubusercontent.com/josago/ATAA2014/0fb05f28d1a5e5462d3c8ebf0523f1846065589d/src/com/mojang/mario/level/LevelGenerator.java) |

## Tutorials and further reading

- `7` [Tuning Canabalt](https://www.gamedeveloper.com/design/tuning-canabalt) (Adam Saltsman, Game Developer, 29 September 2010, Developer): how the Flash version of Canabalt picks the next building from the player's speed, with the numbers for gaps, widths and the 3 to 8 normal buildings between special ones. The port of its code differs in some of these numbers; see [Canabalt](../../examples/canabalt/README.md).
- `7` [Keep Running: Procedural Level Generation in Sure Footing](https://www.gamedeveloper.com/design/keep-running-procedural-level-generation-in-sure-footing) (Tommy Thompson, Game Developer, 27 June 2018, Developer): sprints between rest pieces, built by action generators in Launchpad's style and geometry generators that use hand-made chunks, with budgets that raise the difficulty.
- `7` [Super Mario as a String: Platformer Level Generation Via LSTMs](https://arxiv.org/abs/1603.00930) (Adam Summerville and Michael Mateas, DiGRA/FDG 2016): eight ways of reading a level as a sequence, and why the player's path in the training data makes the levels playable.
- `7` [Linear levels through n-grams](https://www.kmjn.org/publications/NgramLevels_MT14.pdf) (Steve Dahlskog, Julian Togelius and Mark J. Nelson, MindTrek 2014): levels as sequences of vertical slices, rebuilt by n-gram models with back-off.
- `6` [A Framework for Analysis of 2D Platformer Levels](https://expressiveintelligence.github.io/papers/smith-sandbox-08.pdf) (Gillian Smith, Mee Cha and Jim Whitehead, Sandbox 2008): five kinds of component (platforms, obstacles, movement aids, collectibles and triggers), and levels split into cells and rhythm groups.
- `6` [Patterns and Procedural Content Generation: Revisiting Mario in World 1 Level 1](https://julian.togelius.com/Dahlskog2012Patterns.pdf) (Steve Dahlskog and Julian Togelius, DPG 2012): the 23 patterns found in Super Mario Bros., in five groups: enemies, gaps, valleys, multiple paths and stairs.
- `6` [Procedural Level Generation Using Occupancy-Regulated Extension](https://www.cs.hmc.edu/~pmawhorter/research/papers/procedural_level_generation_using_occupancy_regulated_extension-Mawhorter_Mateas-2010.pdf) (Peter Mawhorter and Michael Mateas, CIG 2010): hand-made chunks attached at anchors where the player might stand.
- `6` [Evolving Levels for Super Mario Bros Using Grammatical Evolution](https://julian.togelius.com/Shaker2012Evolving.pdf) (Noor Shaker, Miguel Nicolau, Georgios N. Yannakakis, Julian Togelius and Michael O'Neill, CIG 2012): levels as derivations of a design grammar of chunks, evolved and compared with other generators.
- `6` [PCG-Based Game Design: Creating Endless Web](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf) (Gillian Smith, Alexei Othenin-Girard, Jim Whitehead and Noah Wardrip-Fruin, FDG 2012): what Launchpad needed to become a game: "the original version of Launchpad was agnostic about the difficulty of challenges", so the game added a tier for each challenge.
