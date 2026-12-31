# MarioGAN: a level from 32 numbers

MarioGAN is a research project of 2018. A neural network learns from a single level of Super Mario Bros. to turn 32 numbers into a piece of a level, one screen wide. Then a search looks for numbers whose piece has what somebody wants, such as little ground or a lot of jumping. Vanessa Volz, Jacob Schrum, Jialin Liu, Simon M. Lucas, Adam Smith and Sebastian Risi presented it at the GECCO conference ([Volz et al., 2018](https://arxiv.org/abs/1805.00728)). It isn't a game, and Nintendo has no part in it.

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

The idea has two halves. The network is there so that nearly everything looks like the original. The search is there so that one gets what one asks for, without training again. The same authors, in changing groups, built on it until about 2021: people who breed levels by picking, whole levels in place of pieces, dungeons in the style of Zelda, and repairs for what the network breaks. So how far does each half carry?

- **Its pieces look right and are often broken.** The paper names the fault and gives no count. In 2025 Schrum and others trained such a network again and [counted](#what-breaks-and-what-was-done-about-it): about 22 of 100 pieces had a broken pipe, and only about 40 had a pipe at all.
- **The search for "many jumps" didn't count jumps.** The public program counted [the moments in which the jump key was held down without a direction](#the-jumps-that-werent). One of the authors mended it in July 2018, after the paper.
- **The search raised the average more than the best.** We counted in [the authors' own raw runs](#what-the-raw-runs-show). A run's best result had 40 such moments (the median). As many tries without a search give about 38.
- **Only the direction of the 32 numbers matters.** In the public program, [as we read it](#what-does-a-point-mean), all numbers times two give the same piece, but for a tile or two.
- **Is it the network or the search?** In [our toy](#is-it-the-network-or-the-search) it was neither. A check for broken pieces did most of the good, and strips pasted from the one level beat the network in most cases.

**Terms.** A *GAN* (generative adversarial network) is a pair of networks. The *generator* turns random numbers into content. The *critic* learns to tell it from the examples, and the generator learns from the critic. The list of random numbers is called a *latent vector*, and all possible lists together the *latent space*. This page says "the 32 numbers". An *evolution strategy* is a search that tries a handful of random variations, keeps the better ones, and goes on from there. *CMA-ES* is a well-known one that also learns in which directions it pays to vary. A *window* is a piece cut out of a level. *Broken* means that a thing made of several tiles lacks one of them, such as half a pipe.

**A note on evidence.** Nearly everything comes from the authors' own papers and code (Developer). "The paper" is the article of 2018. "The thesis" is Vanessa Volz's dissertation of 2019, which looks back at it. "The code" is the public repository at its last commit on the main branch, `80c3913` of February 2019 ([MarioGAN, README](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/README.md)). It has no licence file. So we describe it, quote no program text, and ran none of it. It also holds levels of the game, which we didn't open. We counted in the lists of numbers that the authors' search left there. *Our toy* marks a model of this page, with a world, levels and networks of our own.

Related pages: [MarioGPT](../mario-gpt/README.md) writes such levels tile by tile from a short request. [Keiki](../keiki/README.md) trains GANs on bullet patterns. [Infinite Mario Bros](../infinite-mario-bros/README.md) does the job by rules that a person wrote. [Picbreeder](../picbreeder/README.md) is the model for breeding by picking.

## At a glance

| | | Source |
| --- | --- | --- |
| Makers and date | Vanessa Volz (TU Dortmund), Jacob Schrum (Southwestern University), Jialin Liu and Simon M. Lucas (Queen Mary University of London), Adam Smith (University of California, Santa Cruz) and Sebastian Risi (IT University of Copenhagen). Paper of May 2018, which thanks a seminar at Schloss Dagstuhl. The public code begins in November 2017 (Developer) | [Volz et al., 2018](https://arxiv.org/abs/1805.00728), [MarioGAN, README](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/README.md) |
| Generates | Pieces of [platformer levels](../../specific/platformer-levels/README.md), 28 tiles wide and 14 high, which are game scenarios in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers) (the sorting is ours) (Developer) | [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |
| When | Before play. The paper reports no use in a finished game (Developer) | [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |
| Seed | The 32 numbers are the seed: the same numbers give the same piece from the same network. The training draws a random seed and prints it (Developer: source code) | [Volz et al., 2018](https://arxiv.org/abs/1805.00728), [main.py](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/pytorch/main.py) |
| Approach | [Machine learning](../../general/machine-learning.md) from one level, then a [search](../../general/search-based.md) of the network's inputs, scored by counting tiles or by a program that plays (Developer) | [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |
| Licence | None in the repository, only a wish to be cited. The later GameGAN is under the MIT licence (Developer) | [MarioGAN, README](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/README.md), [GameGAN, README](https://github.com/schrum2/GameGAN/blob/b66b4b2f5abe20ab23ce7b977ee62abb42d81466/README.md) |

## Adopted references

- `7` [Evolving Mario Levels in the Latent Space of a Deep Convolutional Generative Adversarial Network](https://arxiv.org/abs/1805.00728) (Vanessa Volz, Jacob Schrum, Jialin Liu, Simon M. Lucas, Adam Smith and Sebastian Risi, GECCO 2018; Developer): the network, the search, two kinds of wishes and what went wrong. **Start here.**
- `7` [Illuminating Mario Scenes in the Latent Space of a Generative Adversarial Network](https://arxiv.org/abs/2007.05674) (Matthew C. Fontaine, Ruilin Liu, Ahmed Khalifa, Jignesh Modi, Julian Togelius, Amy K. Hoover and Stefanos Nikolaidis, AAAI 2021; Developer of a further method): five ways to search the 32 numbers, random points among them, and two studies with people.
- `7` [Tile Pattern KL-Divergence for Analysing and Evolving Game Levels](https://arxiv.org/abs/1905.05077) (Simon M. Lucas and Vanessa Volz, GECCO 2019; Developer): the network with and without the search beside two methods that need no network, judged by likeness.
- `6` [Uncertainty handling in surrogate assisted optimisation of games](https://eldorado.tu-dortmund.de/items/0fc7628a-fd08-41c9-86f3-993d2a70c54d) (Vanessa Volz, dissertation, TU Dortmund, 2019; Developer): what was wrong with the first scores, one sign for a whole pipe, what one step in the numbers does, and what a try costs.
- `6` [Interactive Evolution and Exploration Within Latent Level-Design Space of Generative Adversarial Networks](https://arxiv.org/abs/2004.00151) (Jacob Schrum, Jake Gutierrez, Vanessa Volz, Jialin Liu, Simon M. Lucas and Sebastian Risi, GECCO 2020; Developer): people breed levels or move sliders, with what 22 of them said.
- `6` [CPPN2GAN: Combining Compositional Pattern Producing Networks and GANs for Large-scale Pattern Generation](https://arxiv.org/abs/2004.01703) (Jacob Schrum, Vanessa Volz and Sebastian Risi, GECCO 2020; Developer): a second small network that says which piece goes where.
- `6` [Hybrid Encoding For Generating Large Scale Game Level Patterns With Local Variations](https://arxiv.org/abs/2105.12960) (Jacob Schrum, Benjamin Capps, Kirby Steckel, Vanessa Volz and Sebastian Risi, 2021; Developer): the same with freedom for single pieces.
- `6` [Generative Adversarial Network Rooms in Generative Graph Grammar Dungeons for The Legend of Zelda](https://arxiv.org/abs/2001.05065) (Jake Gutierrez and Jacob Schrum, 2020; Developer): rooms by a network, the plan of the dungeon by rules, and 30 players.
- `6` [Using Multiple Generative Adversarial Networks to Build Better-Connected Levels for Mega Man](https://arxiv.org/abs/2102.00337) (Benjamin Capps and Jacob Schrum, GECCO 2021; Developer): a network of its own for each kind of piece, and 20 players.
- `6` [Illuminating the Space of Beatable Lode Runner Levels Produced By Various Generative Adversarial Networks](https://arxiv.org/abs/2101.07868) (Kirby Steckel and Jacob Schrum, 2021; Developer): six networks, trained on 5 to 150 levels.
- `6` [A Novel CNet-assisted Evolutionary Level Repairer and Its Applications to Super Mario Bros](https://arxiv.org/abs/2005.06148) (Tianye Shu, Ziqi Wang, Jialin Liu and Xin Yao, 2020; Developer): a second network that learns which tiles go together, and a search that mends.
- `6` [Text-to-Level Diffusion Models With Various Text Encoders for Super Mario Bros](https://arxiv.org/abs/2507.00184) (Jacob Schrum, Olivia Kilday, Emilio Salas, Bess Hagan and Reid Williams, 2025; Developer of a later method): the first count of broken pipes in such a network that we found.
- `5` [MarioEvalFunction.java](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/marioaiDagstuhl/src/cmatest/MarioEvalFunction.java) (commit `80c3913`; Developer: source code): how a list of numbers becomes a score.
- `5` [GBEA, documentation](https://www.gm.th-koeln.de/~naujoks/gbea/gamesbench_doc.html) (Vanessa Volz and others, from 2018; Developer): the scores that later took the place of the first ones, with links to the changed code.

## How it works

The demo shows the method with a level of its own and a network half as wide as the paper's. It goes from the 173 pictures to the search, and step 4 shows why pipes, or huts in the demo, come out broken:

<div class="demo" data-demo="thirty-two-numbers-make-a-level" data-step="1" data-steps="1-8" markdown>

[Interactive demo: thirty-two numbers make a level, steps 1 to 8](../../demos/thirty-two-numbers-make-a-level.html#step=1&steps=1-8)

</div>

In the table, steps 1 to 5 are done once. Steps 6 to 8 are repeated for each wish.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1. Read | One level is taken from the Video Game Level Corpus, where a level is a text with one letter for each tile. There are ten kinds. All enemies share one letter. A pipe has four: left and right, top and side | Level as a grid of signs | Developer (paper) | [Volz et al., 2018](https://arxiv.org/abs/1805.00728), [Summerville et al., 2016](https://arxiv.org/abs/1606.07487) |
| 2. Cut | A window of 28 × 14 tiles slides over the level, one column at a time. That gives 173 pictures. So the level is 200 columns wide (our sum) | [Overlapping pieces](../../general/machine-learning.md#ML-40) | Developer (paper) | [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |
| 3. Write | Each tile becomes ten numbers, a one for its kind and nine zeros. The picture is filled up with empty tiles to 32 × 32, because the network wants a multiple of 16 | One place for each kind | Developer (paper; code) | [Volz et al., 2018](https://arxiv.org/abs/1805.00728), [main.py](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/pytorch/main.py) |
| 4. Train | The generator starts from 32 random numbers and doubles the size three times, from 4 × 4 to 32 × 32. The critic goes the other way. Both learn in batches of 32, for 5,000 "iterations". In the code the critic usually gets up to five lessons before each one of the generator | [GAN](../../general/machine-learning.md), of the kind called WGAN | Developer (paper; code) | [Volz et al., 2018](https://arxiv.org/abs/1805.00728), [main.py](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/pytorch/main.py) |
| 5. Read back | The critic is thrown away. The generator's picture is cut to 28 × 14, and in each place the strongest of the ten kinds wins | The strongest vote | Developer (paper) | [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |
| 6. Wish | Somebody writes a score. It counts tiles, such as the share of ground, or it asks what a playing program did | [Evaluation function](../../general/search-based.md#SBS-1) | Developer (paper) | [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |
| 7. Search | CMA-ES tries 14 lists of numbers at a time, up to 1,000 in all. The next 14 are drawn around the better ones | [Evolution strategy](../../general/search-based.md) | Developer (paper) | [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |
| 8. Judge | For a playing score, Robin Baumgarten's A\* program plays the piece, ten times for each list, because its result varies | [Simulated player](../../specific/platformer-levels/README.md#PLAT-2) | Developer (paper) | [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |
| 9. Join | For a longer level, pieces are set side by side. The paper names no check of the seams | Concatenation | Developer (paper; thesis) | [Volz et al., 2018](https://arxiv.org/abs/1805.00728), [Volz, 2019](https://eldorado.tu-dortmund.de/items/0fc7628a-fd08-41c9-86f3-993d2a70c54d) |

The same list doesn't get the same score every time. The A\* program thinks for up to 38 milliseconds before each decision, by the clock ([AStarSimulator.java](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/marioaiDagstuhl/src/competition/icegic/robin/astar/AStarSimulator.java)). On a busy computer it sees less far ahead (our reading). Miguel González-Duque and colleagues, among them Risi, tried in 2022 to make it repeat itself and "were not able to" ([González-Duque et al., 2022](https://arxiv.org/abs/2206.00106)).

## What can be wished for

| Wish | How it's scored | What the paper reports | Source |
| --- | --- | --- | --- |
| A share of ground | Distance from the share. In the code this is the bottom row alone, 28 tiles | Met in 20 runs each for 0, 40, 60, 80 and 100%. At 20% the runs scatter | [Volz et al., 2018](https://arxiv.org/abs/1805.00728), [gan_optimize.py](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/pytorch/gan_optimize.py) |
| Harder from piece to piece | Two pieces with full ground, three with 70%, the last two with as many enemies as possible | One picture | [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |
| Many jumps, if it can be finished | The share of the way that the program gets, plus the number of its jumps if it gets to the end | The average rises over 1,000 tries. Some pieces can't be finished, "even late" ones among them | [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |
| Few jumps, if it can be finished | The same with the sign turned round | A picture with a single jump | [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |

Three remarks:

- **No ground at all can be had, too.** The paper calls "a traversable ground with some obstacles" the basic structure of a level. Still the search met a wish for none of it with hardly any scatter ([Volz et al., 2018](https://arxiv.org/abs/1805.00728), figure 5). What these pieces look like, and whether they can be finished, the paper doesn't say. So the network doesn't hold on to its example as firmly as one might think. In our toy we [asked how such pieces turn out](#what-a-rare-wish-costs).
- **One enemy outweighs half the ground.** In the second score an enemy more is worth 0.5, and ground that is wrong from end to end costs 1 at most ([Volz et al., 2018](https://arxiv.org/abs/1805.00728)). By this sum the search should give up ground for enemies whenever it can. The authors found the weight by trying ([Volz et al., 2018](https://arxiv.org/abs/1805.00728)).
- **The first wish wasn't tested against anything.** Nobody drew 1,000 random points to see how often one of them meets it by chance ([Volz et al., 2018](https://arxiv.org/abs/1805.00728)).

### The jumps that weren't

The paper takes "the number of jump actions performed by the agent" as a stand-in for difficulty, and calls that an assumption ([Volz et al., 2018](https://arxiv.org/abs/1805.00728)). Its figure 8 shows these numbers for the wish "many jumps". The average goes from about 25 at the start to about 37 at the end, and single pieces get above 50 (read from the picture, with the unfinished ones mixed in). A piece is 28 tiles wide, and the program puts 15 plain columns before and behind it ([LevelParser.java](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/marioaiDagstuhl/src/ch/idsia/mario/engine/level/LevelParser.java)). That would be more than one jump for each tile of the piece.

The code explains it. A counter goes up in every step of the game in which the jump key is held, so a long jump counts many times. And it goes up only if no direction is pressed at the same time: the loop looks at the keys in the order left, right, down, jump, and stops at the first one that is down ([MarioComponent.java](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/marioaiDagstuhl/src/ch/idsia/mario/engine/MarioComponent.java)). So what was counted, as we read it, is how long the program goes straight up. We suppose that it does so in front of a wall or under a ledge.

- **The numbers fit.** The playing program always plans two equal steps at a time ([AStarSimulator.java](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/marioaiDagstuhl/src/competition/icegic/robin/astar/AStarSimulator.java)). In the raw runs that lie in the repository, 88% and 100% of the counts are even (our own count, after [second set of runs, timeline0.txt](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/cmaes_java_experiment/timeline0.txt) and [first set of runs, timeline0.txt](https://github.com/CIGbalance/DagstuhlGAN/blob/bb946bbad80ede0f6403a1e1175fc1e8a8053dd4/cmaes_java_experiment/timeline0.txt)).
- **The authors found it, too.** A change of 9 July 2018, whose note speaks of a fix for the jump counting, counts the jump key whatever else is held ([MarioComponent.java, July 2018](https://github.com/CIGbalance/DagstuhlGAN/blob/6497e0bb78eca3de0f7a32c62d8f576b185107ae/marioaiDagstuhl/src/ch/idsia/mario/engine/MarioComponent.java)). It still counts steps and not jumps. It lies on a side branch for later work. The main branch still has the old loop ([MarioComponent.java](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/marioaiDagstuhl/src/ch/idsia/mario/engine/MarioComponent.java)).
- **In the thesis the count is gone.** It takes the share of time in the air instead, because "the jump action can be triggered without observable effect", and because jumps differ in length ([Volz, 2019](https://eldorado.tu-dortmund.de/items/0fc7628a-fd08-41c9-86f3-993d2a70c54d)).

The old loop stood in the code from 22 January 2018, and the paper is dated 2 May. So its jump figures were probably made with it. We found no source that says so. The method doesn't suffer: the search raised whatever it was given. But "many jumps" on the captions of the paper's pictures should be read as "a long time going straight up".

### What the raw runs show

The repository holds two sets of 100 runs for this wish, each a list of 1,008 tries with their 32 numbers and their score ([first set of runs, timeline0.txt](https://github.com/CIGbalance/DagstuhlGAN/blob/bb946bbad80ede0f6403a1e1175fc1e8a8053dd4/cmaes_java_experiment/timeline0.txt), [second set of runs, timeline0.txt](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/cmaes_java_experiment/timeline0.txt)). They aren't the runs of the paper, which had 40 runs, ten plays for each try and a wider start ([Volz et al., 2018](https://arxiv.org/abs/1805.00728)). Here each try was played once, and the start was narrow ([CMAMarioSolver.java](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/marioaiDagstuhl/src/cmatest/CMAMarioSolver.java)). But the network is the one that the authors published, and one can count in the lists what the paper doesn't say.

| Counted in | First set | Second set | Source |
| --- | --- | --- | --- |
| Pieces that the program didn't finish, among the first 14 tries of each run | 6.9% | 10.1% | our own count, after [first set of runs, timeline0.txt](https://github.com/CIGbalance/DagstuhlGAN/blob/bb946bbad80ede0f6403a1e1175fc1e8a8053dd4/cmaes_java_experiment/timeline0.txt), [second set of runs, timeline0.txt](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/cmaes_java_experiment/timeline0.txt) |
| The same among the last 14 | 2.8% | 3.5% | our own count, after [first set of runs, timeline0.txt](https://github.com/CIGbalance/DagstuhlGAN/blob/bb946bbad80ede0f6403a1e1175fc1e8a8053dd4/cmaes_java_experiment/timeline0.txt), [second set of runs, timeline0.txt](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/cmaes_java_experiment/timeline0.txt) |
| Average count of "jumps", first 14 tries | 0.4 | 22.1 | our own count, after [first set of runs, timeline0.txt](https://github.com/CIGbalance/DagstuhlGAN/blob/bb946bbad80ede0f6403a1e1175fc1e8a8053dd4/cmaes_java_experiment/timeline0.txt), [second set of runs, timeline0.txt](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/cmaes_java_experiment/timeline0.txt) |
| The same, last 14 | 1.7 | 31.0 | our own count, after [first set of runs, timeline0.txt](https://github.com/CIGbalance/DagstuhlGAN/blob/bb946bbad80ede0f6403a1e1175fc1e8a8053dd4/cmaes_java_experiment/timeline0.txt), [second set of runs, timeline0.txt](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/cmaes_java_experiment/timeline0.txt) |
| Best of a run, median of 100 runs | 8 | 40 | our own count, after [first set of runs, timeline0.txt](https://github.com/CIGbalance/DagstuhlGAN/blob/bb946bbad80ede0f6403a1e1175fc1e8a8053dd4/cmaes_java_experiment/timeline0.txt), [second set of runs, timeline0.txt](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/cmaes_java_experiment/timeline0.txt) |
| Best of as many tries without a search | 6 | 38 | our own count, after [first set of runs, timeline0.txt](https://github.com/CIGbalance/DagstuhlGAN/blob/bb946bbad80ede0f6403a1e1175fc1e8a8053dd4/cmaes_java_experiment/timeline0.txt), [second set of runs, timeline0.txt](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/cmaes_java_experiment/timeline0.txt) |
| The five tries whose numbers lie nearest to the best one, average | 1.6 | 29.2 | our own count, after [first set of runs, timeline0.txt](https://github.com/CIGbalance/DagstuhlGAN/blob/bb946bbad80ede0f6403a1e1175fc1e8a8053dd4/cmaes_java_experiment/timeline0.txt), [second set of runs, timeline0.txt](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/cmaes_java_experiment/timeline0.txt) |

- **Most pieces can be finished, with or without a search.** About one in twelve of the first tries can't, although the network never heard of that rule (our own count, after [first set of runs, timeline0.txt](https://github.com/CIGbalance/DagstuhlGAN/blob/bb946bbad80ede0f6403a1e1175fc1e8a8053dd4/cmaes_java_experiment/timeline0.txt), [second set of runs, timeline0.txt](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/cmaes_java_experiment/timeline0.txt)).
- **The search moves the crowd more than the record.** In the second set the average rises in 94 of 100 runs. For the best single piece it gains less: 40 against 38 in the middle run. A quarter of the runs get to 46 or more, and one to 112 (our own count, after [second set of runs, timeline0.txt](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/cmaes_java_experiment/timeline0.txt)).
- **Many jumps and dead ends aren't neighbours.** The paper supposes that pieces with a high count and pieces that can't be finished "are close in the search space". In the second set, of the ten tries nearest to a piece with a high count 3.0% can't be finished, and of those nearest to a piece with a low count 2.8%. Dead ends lie near each other instead: around one of them it's 17% ([Volz et al., 2018](https://arxiv.org/abs/1805.00728), and our own count, after [second set of runs, timeline0.txt](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/cmaes_java_experiment/timeline0.txt)).
- **The best one stands alone.** Its neighbours are no better than the average try, and in 53 of the 100 runs the best value turns up only once. Each try was played once, so the lists can't tell whether the program had a lucky moment or the piece really is that different. Somebody who takes the winner of such a search should play it again before believing in it ([`SBS-36`](../../general/search-based.md#SBS-36) has another reason not to take the very best). Manon Flageat and Antoine Cully built a search for such cases, so that "lucky or unstable individuals" don't push out better ones ([Flageat and Cully, 2020](https://arxiv.org/abs/2006.14253)).

How much of a best try is luck depends on the kind of luck. In the next demo a jerboa hops along a thousand paths of stones, once each, and tries on one path vary half as much again as the paths themselves. The winner is then worth 3.7 seconds of its lead of 11.5. A rare gust that helps makes it worse, and a rare fall that costs time hardly matters. So it's worth finding out whether a playing program strays through rare great moments or through rare failures.

<div class="demo" data-demo="the-luckiest-of-a-thousand" data-step="3" data-steps="2-9" markdown>

[Interactive demo: The luckiest of a thousand, steps 2 to 9](../../demos/the-luckiest-of-a-thousand.html#step=3&steps=2-9)

</div>

**How we counted.** A try counts as unfinished if its score is above −1. For the rest, the count is the score with its sign turned round, less 1. Unfinished tries count as 0 in the averages. "Without a search" is the best of 1,008 tries drawn from the 1,400 that open the 100 runs, before the search has learned anything: the average best is 5.99 and 37.4. These 1,400 lie in 100 clusters of 14. Distances between tries are taken after the numbers have been squeezed into the range from −1 to 1, as the program does. For the neighbours of high and low counts we took the second half of each run, and called the top quarter of its counts high and the bottom quarter low. Why the two sets differ so much in level we don't know. The counting loop and the network are the same, and the plots of the second set are dated 30 January 2018, five days after the first set was published.

## What does a point mean?

Nobody chose what the 32 numbers stand for. The paper asks one question about them: do small changes give small changes? It shows pictures. With up to 0.3 added to or taken from each number, the pieces "vary in interesting ways while still resembling the parent" ([Volz et al., 2018](https://arxiv.org/abs/1805.00728)). There's no measurement. The later sources give more:

- **For tiles, stairs. For play, spikes.** The thesis walks through the space in a straight line and looks at the scores. Those that count tiles move in steps, and on the whole up or down. Those that rest on a playing program show "extremely large and flat plateaus, very high spikes and almost no structure at all", since a single tile can decide whether a way is open ([Volz, 2019](https://eldorado.tu-dortmund.de/items/0fc7628a-fd08-41c9-86f3-993d2a70c54d)).
- **32 were too many for one level.** Several of them had "only minor effects" ([Volz, 2019](https://eldorado.tu-dortmund.de/items/0fc7628a-fd08-41c9-86f3-993d2a70c54d)). Later networks took 5, 10 or 30 ([Schrum et al., 2020](https://arxiv.org/abs/2004.00151), [Schrum, Volz and Risi, 2020](https://arxiv.org/abs/2004.01703)).
- **People couldn't name the sliders.** In the tool of 2020 they could turn each number. One called the effect "not explainable and quite random". A staircase may turn into pipes ([Schrum et al., 2020](https://arxiv.org/abs/2004.00151)).
- **Only the direction counts, not the length.** This is our reading of the code. Behind its first layer the generator evens out the strength of each signal over the piece, a step called batch normalisation. While a network learns, that is done with the pieces at hand. Afterwards one normally switches to fixed values from the training. The public program that serves the search never does ([generator_ws.py](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/pytorch/generator_ws.py), [dcgan.py](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/pytorch/models/dcgan.py)). With one piece at a time, whatever all 32 numbers are multiplied by is divided out again. We rebuilt the shape of the network with random weights to test it. Half or four times the numbers change 0 to 2 of 392 tiles, and other numbers change more than 200. So there are 31 sliders, not 32, and the walls at −1 and 1 between which the numbers are squeezed don't limit what can be reached (our own model, after [dcgan.py](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/pytorch/models/dcgan.py)).

For a map that one can see whole, González-Duque and colleagues made a network with two numbers only, by another method. Pieces that can't be finished lie together in patches there, so that one can walk around them. On a random walk 77% of the pieces could be finished, and on a walk that keeps away from the patches more than 99% ([González-Duque et al., 2022](https://arxiv.org/abs/2206.00106)).

## What breaks, and what was done about it

A generator of this kind decides every tile at the same moment. No tile knows what its neighbour became ([Shu et al., 2020](https://arxiv.org/abs/2005.06148)). The paper names the result, "incomplete pipes", and hopes for networks that write one sign after the other ([Volz et al., 2018](https://arxiv.org/abs/1805.00728)). Nobody counted at first.

| Who | What they did | What came of it | Source |
| --- | --- | --- | --- |
| Volz, 2019 | One sign for a whole pipe. The program draws it downwards until it meets the ground | Pipes "are always generated correctly" (Developer). The later networks for Mario use it | [Volz, 2019](https://eldorado.tu-dortmund.de/items/0fc7628a-fd08-41c9-86f3-993d2a70c54d), [Schrum et al., 2020](https://arxiv.org/abs/2004.00151), [Schrum, Volz and Risi, 2020](https://arxiv.org/abs/2004.01703) |
| Shu, Wang, Liu and Yao, 2020 | A small network learns from 17 levels which tile may stand among which eight neighbours. A search then changes the doubtful tiles, as few as possible | Shown on one piece by a GAN. On ten pieces that were destroyed on purpose, 36 of 320 wrong tiles stayed wrong, by the averages of their table (our sum; the paper says 6.7%) | [Shu et al., 2020](https://arxiv.org/abs/2005.06148) |
| Zhang and others, 2020, another team with the same network | A solver finds the fewest changes after which a level for a small Zelda game can be won | Before it 24.3% could be won, after it all | [Zhang et al., 2020](https://arxiv.org/abs/2010.06627) |
| Schrum and others, 2025 | They trained 30 such networks on all levels in place of one and counted, in pieces of 16 × 16 | A broken pipe in about 22 of 100 pieces, a pipe of any kind in about 40. About 86% could be finished (all read from a figure) | [Schrum et al., 2025](https://arxiv.org/abs/2507.00184) |

The last line needs a yardstick, and the authors give it. Of the real levels, cut into the same small pieces, only 93% can be finished, because the cut takes away a ledge that one would need ([Schrum et al., 2025](https://arxiv.org/abs/2507.00184)). A piece that can't be finished isn't always the network's fault.

Some faults aren't broken things. Players of 2020 met pieces that only a small Mario can pass, so they had to run into an enemy first ([Schrum et al., 2020](https://arxiv.org/abs/2004.00151)). For Zelda, enemies and items turned up where nobody can reach them ([Schrum et al., 2020](https://arxiv.org/abs/2004.00151), [Gutierrez and Schrum, 2020](https://arxiv.org/abs/2001.05065)).

## From a piece to a level

A piece is one screen wide. Several ways were tried to make a level of such pieces:

| Way | How | What was found | Source |
| --- | --- | --- | --- |
| Side by side, 2018 | One list of numbers for each piece, one after the other | Whether one can get across a seam "is not considered in the training phase" ([Volz, 2019](https://eldorado.tu-dortmund.de/items/0fc7628a-fd08-41c9-86f3-993d2a70c54d)) | [Volz et al., 2018](https://arxiv.org/abs/1805.00728), [Volz, 2019](https://eldorado.tu-dortmund.de/items/0fc7628a-fd08-41c9-86f3-993d2a70c54d) |
| A second network, 2020 | A small network of the kind that [Picbreeder](../picbreeder/README.md) breeds is asked at each place: which numbers belong here? It's bred in place of the numbers themselves | For levels of ten pieces it filled about 550 of 1,000 slots of an archive of different levels, against 280 for the numbers alone (read from a figure). But "CPPN2GAN results often contained repeated segments" | [Schrum, Volz and Risi, 2020](https://arxiv.org/abs/2004.01703) |
| Both, 2021 | Breed the second network first, and let the numbers of single pieces change later | For Mario about as good as before, for Zelda better by one of two ways to sort the results. The final archives held 97 to 99% Mario levels that a simple path finder can cross | [Schrum et al., 2021](https://arxiv.org/abs/2105.12960) |
| Rules for the plan | Rooms by the network, doors and keys by a grammar | See the [study with 30 players](#what-people-did-with-it) | [Gutierrez and Schrum, 2020](https://arxiv.org/abs/2001.05065) |
| A network for each kind of piece, 2021 | Mega Man climbs and falls, so there are seven networks: for corners, for climbs, for flat ground | Longer ways, and 18 of 20 players liked these levels better | [Capps and Schrum, 2021](https://arxiv.org/abs/2102.00337) |

The 97 to 99% are no success rate of the network. An archive keeps the best level of each kind, and a level without a way through scores nothing ([Schrum et al., 2021](https://arxiv.org/abs/2105.12960)). They say what is left after 100,000 tries for each run. And the path finder walks over tiles by simple rules, with enemies as plain obstacles ([Schrum, Volz and Risi, 2020](https://arxiv.org/abs/2004.01703)). It isn't the program that plays the game.

**More examples aren't always better.** For Lode Runner, a network that had learned from the first 20 levels filled the most slots of an archive with levels that can be won. The one with all 150 filled the fewest, and the one with 5 gave near copies ([Steckel and Schrum, 2021](https://arxiv.org/abs/2101.07868)). The authors add that the first levels of that game are alike in how hard they are, so that 20 levels drawn at random might have given another result.

## What people did with it

| Study | Who | Result | What to keep in mind | Source |
| --- | --- | --- | --- | --- |
| Breeding against sliders, 2020 | 22 people in China and Denmark, for Mario or Zelda, asked for the "coolest" level | 8 preferred picking and breeding, 13 moving the sliders. 14 of 22 found that both together gave better levels, 7 saw no difference, and 1 found them worse | "Sample sizes are too small to draw statistically significant conclusions". The first two parts changed places from person to person. Both together always came last, after ten minutes of practice (our remark) | [Schrum et al., 2020](https://arxiv.org/abs/2004.00151) |
| Zelda dungeons, 2020 | 30 people, each through three dungeons: an original one, one with original rooms in a new plan, one with the network's rooms | No clear difference in enjoyment. The network's rooms are less organised. 17 of 30 called them the most complex, 16 the most chaotic | The comparison with original rooms in a new plan is the right one. It shows what the network adds: new rooms, not more fun | [Gutierrez and Schrum, 2020](https://arxiv.org/abs/2001.05065) |
| Mega Man, 2021 | 20 people, mostly students | 18 found the levels by seven networks more fun, 2 those by one. 13 took the first for the work of a person, 4 the second | 14 finished the level by one network, 17 the other | [Capps and Schrum, 2021](https://arxiv.org/abs/2102.00337) |
| Videos of a playing program, 2021, another team | 91 people on difficulty, 86 on likeness | The more tiles high up and the more enemies, the harder a piece looks. The measure for likeness agrees with what people see | They watched and didn't play | [Fontaine et al., 2021](https://arxiv.org/abs/2007.05674) |

In the first study people said what they missed. Some wanted to change a single tile by hand. One found it "quite hard to go in a direction", such as more enemies ([Schrum et al., 2020](https://arxiv.org/abs/2004.00151)). We found no study in which somebody made levels for a real game with it.

## What was compared, and what wasn't

| Compared | By whom | Result | Source |
| --- | --- | --- | --- |
| The network with and without the search | Lucas and Volz, 2019, 100 levels each | No gain in likeness to the example. The search was after jumps, not likeness | [Lucas and Volz, 2019](https://arxiv.org/abs/1905.05077) |
| The network against a search on the tiles themselves | Lucas and Volz, 2019 | The search on tiles, which is told to be like the example, comes closer. It learns in less than a second, the network in minutes or hours | [Lucas and Volz, 2019](https://arxiv.org/abs/1905.05077) |
| Search against random points | Volz, 2019 | Random points are "among the worst-performing". But the results are "barely interpretable", since nobody knew the best possible values | [Volz, 2019](https://eldorado.tu-dortmund.de/items/0fc7628a-fd08-41c9-86f3-993d2a70c54d) |
| Search against random points | Fontaine and others, 2021 | Random points find a greater variety than CMA-ES (11.1 against 8.0% of an archive's slots). Of what CMA-ES finds, more can be finished (93 against 75%). Searches that ask for variety beat both, with 19 to 22% | [Fontaine et al., 2021](https://arxiv.org/abs/2007.05674) |
| The network against windows of the example | Nobody, as far as we found | – | [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |
| Any of them against a search on tiles for a wish | Nobody, as far as we found | – | [Volz et al., 2018](https://arxiv.org/abs/1805.00728), [Lucas and Volz, 2019](https://arxiv.org/abs/1905.05077) |

All in all, Lucas and Volz place all the methods that they compared, their own among them, at the stage of "interesting to play with" ([Lucas and Volz, 2019](https://arxiv.org/abs/1905.05077)).

## Is it the network or the search?

We found no source that sets the network and its search against ways that need no network, with the same wish and the same number of tries. So we built a small world and did that (our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728)). The world is ours. It has no tile and no level of the game.

**The world.** A side view of ten rows, seen through a window 16 columns wide. There's ground in the bottom row, with puddles in it. There are shelves in the air, and hens on the ground or on a shelf. A hut takes four signs: a left and a right half of the roof, and a left and a right wall. A level is 200 columns long, so it gives 185 windows. We made ten levels and trained one small network on each. At random, 51% of the pieces by these networks hold a broken hut, and 4% a hen in the air. Only 2% are exact copies of a window, but half of them differ from their nearest window in 4 of 160 tiles or fewer.

**The wishes** ask for a number of hens, of huts, or of ground tiles in the bottom row. A hut is counted by the left half of its roof, so without a check half a hut counts as well. For each there's one that the levels often show, one that they seldom show, and one that they never show.

| Way | What it does with 1,000 tries | What it needs | Source |
| --- | --- | --- | --- |
| Best window | Takes the window of the level that comes closest to the wish. No search | The level | our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |
| Random points | Draws lists of 32 numbers and keeps the best piece | The trained network | our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |
| CMA-ES | Searches among the 32 numbers, as the paper does | The trained network | our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |
| Tiles | Starts from a window drawn at random. Gives one tile another sign, and keeps the change if the score gets better | The level | our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |
| Strips | Starts in the same way. Writes four neighbouring columns from anywhere in the level over four of its own, and keeps the change if the score gets better. Lucas and Volz copy small patches of the example like this, to get closer to it | The level | our own model, after [Lucas and Volz, 2019](https://arxiv.org/abs/1905.05077) |

First each way was scored by the wish alone, as in the paper's search for ground. Then each hut tile without its partner, each hen in the air and a missing way through counted against a piece as well. We call that the *check*. A piece is *good* if it meets the wish and passes the check.

| Way | Wish met, no check | Broken huts, no check | Good, no check | Good, with the check | Source |
| --- | --- | --- | --- | --- | --- |
| Best window | 38% | 0% | 38% | 38% | our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |
| Random points | 65% | 53% | 24% | 55% | our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |
| CMA-ES | 87% | 52% | 29% | 64% | our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |
| Tiles | 100% | 64% | 12% | 67% | our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |
| Strips | 88% | 23% | 66% | 82% | our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |

Each number is an average over the nine wishes, with ten runs for each of the ten levels. With the check, the single wishes look like this:

| Good pieces, with the check | Windows that show it | Best window | Random points | CMA-ES | Tiles | Strips | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 hen | 41.6% | 100% | 100% | 100% | 100% | 100% | our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |
| 3 hens | 0.3% | 10% | 94% | 97% | 99% | 100% | our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |
| 6 hens | 0 | 0% | 7% | 43% | 96% | 25% | our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |
| 12 ground tiles | 4.4% | 70% | 100% | 100% | 100% | 100% | our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |
| 8 ground tiles | 0.1% | 20% | 60% | 91% | 99% | 100% | our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |
| 4 ground tiles | 0 | 0% | 3% | 28% | 65% | 85% | our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |
| 1 hut | 44.8% | 100% | 100% | 99% | 46% | 100% | our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |
| 3 huts | 1.5% | 40% | 28% | 14% | 1% | 99% | our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |
| 5 huts | 0 | 0% | 0% | 0% | 0% | 31% | our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |

- **It's the check that makes a piece good.** The search finds what it's asked for and nothing else. It brings the same share of broken huts as pieces drawn at random do (our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728)).
- **The search earns its keep where the level ends.** For what the level shows often, random points do as well. For six hens it's 43% against 7%, and for four ground tiles 28% against 3%. For three huts CMA-ES does worse than chance, 14% against 28%. Much depends on the level: on three of them none of ten searches found six hens, on another all ten did (our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728)).
- **Strips of the level do as well as the network or better, for eight of nine wishes.** They need no training. On average they were ahead on each of the ten levels. We had expected the network to win at least the rare wishes (our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728)).
- **Single tiles can't build a hut.** It takes at least four right tiles at once, and none of the steps on the way scores better. For six hens this way is the best of all (our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728)).
- **What nobody writes down gets lost, by all five ways.** The program that draws our levels leaves at least three plain columns between two things. No way was told. Of the pieces by CMA-ES with the check, 24% could have come from that program, of the strips 20%, and of the network's pieces at random 19%. So the network hadn't learned that habit well, either. It needn't be lost, though, as the paragraph below shows (our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728)).

A maker who wants to use one of these ways knows the wish, the level and the number of tries. The check is another matter. The level doesn't say how high one can jump, so somebody has to write it down. In the paper's world that is what the playing program is for, and nothing there looks for broken pipes.

**The level can say more than we asked it.** What a hut is, and even the unwritten habit, can be read from it. Paste strips only where every two neighbouring columns of the piece stand like that somewhere in the level, and no hut is ever broken: 94 of 100 pieces are good, without the check. Ask for every four, and 64 of 100 are good and keep the three plain columns. More than 67 can't be had, because three of the nine wishes have no room for those gaps. The price is that a piece holds longer copies, 11.4 of 16 columns in a row on average in place of 7.7 to 9. That's about as much as another level by the same program shares ([demo](../../demos/strips-and-a-check.html), 400 levels).

<div class="demo" data-demo="strips-and-a-check" data-step="9" data-steps="5-10" markdown>

[Interactive demo: Strips and a check, steps 5 to 10](../../demos/strips-and-a-check.html#step=9&steps=5-10)

</div>

### What a rare wish costs

Does more break when one asks for more than the level shows? We raised the number of hens, without the check. Then we repaired the result: every hut tile without its partner is taken away until none is left, and hens in the air drop to the ground.

| Hens asked for | Windows that show it | Wish met | Broken huts | Good | Good after the repair | Source |
| --- | --- | --- | --- | --- | --- | --- |
| 0 | 49% | 100% | 49% | 51% | 100% | our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |
| 2 | 9% | 100% | 54% | 41% | 94% | our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |
| 3 | 0.3% | 96% | 48% | 37% | 85% | our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |
| 4 | 0 | 95% | 53% | 36% | 90% | our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |
| 6 | 0 | 60% | 43% | 27% | 53% | our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |
| 8 | 0 | 21% | 44% | 8% | 15% | our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |

- **No, not more breaks. More wishes fail.** That surprised us. The share of broken huts doesn't rise with the wish. In our second program it even falls, from 63% to 29%. What the network can't draw, it doesn't draw. With little ground there are even fewer broken huts, since there's less room for them. But then two of three pieces have no way through (our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728)).
- **Repair keeps the wish, unless the wish is about the thing that breaks.** For three hens, 85% are good after the repair, against 97% with the check inside the search. For one hut it's 63%, and for three huts none at all. All of those with three had at least one broken hut. A repair that completes huts in place of taking them away saves 94% and 19%, but its walls cover hens (our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728)).
- **Repair of single tiles makes no way through.** For four ground tiles 8% are good after it, against 28% with the check inside the search (our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728)).
- **One sign for a hut does more than either.** Volz's way out for pipes works here, too. If only the left half of the roof is written down and a program draws the rest, 8% of the pieces drawn at random have a broken hut, in place of 51% for the same five levels. What is left are huts that overlap. The price is that huts get rare: 35% of the pieces show one, against 67% before and 60% in the levels (our own model, after [Volz, 2019](https://eldorado.tu-dortmund.de/items/0fc7628a-fd08-41c9-86f3-993d2a70c54d)).

<div class="demo" data-demo="strips-and-a-check" data-step="4" data-steps="2-4" markdown>

[Interactive demo: Strips and a check, steps 2 to 4](../../demos/strips-and-a-check.html#step=4&steps=2-4)

</div>

**What we changed, one thing at a time.** All with the check, for the six wishes that the levels show seldom or never, where CMA-ES gets 46% good pieces.

- The first step of the search, 0.18, 0.5 or 2 in place of 1: no change. But a start at a random point with a step of 0.18, much like the public program's, gets only 18% (our own model, after [CMAMarioSolver.java](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/marioaiDagstuhl/src/cmatest/CMAMarioSolver.java)).
- The number of tries, 100 or 5,000: random points 15% and 41%, CMA-ES 28% and 46%, tiles 6% and 66%, strips 49% and 76%. More than 1,000 tries hardly help CMA-ES (our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728)).
- The length of the training, 2,000 or 4,000 lessons in place of 6,000: 47% both times (our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728)).
- A change that leaves the score as it was is kept, too: strips rise from 73% to 98%, and tiles fall from 60% to 10%. Tiles then fill the sky with clutter that the check doesn't mind, about 100 tiles of it. But that isn't the main cause, as we first thought. A wrong sign costs as much as a missing hen, so a hen in the air is an equal score, and there's more air than ground. If a wrong sign counts double, more than half of what was lost comes back. A line against stray tiles alone brings nothing ([demo](../../demos/strips-and-a-check.html); our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728)).
- The width of a strip: 97% for two columns, 39% for eight (our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728)).

**What this can't say.** Our world has flat ground, and nothing in it is more than five columns wide. We thought that strips would fail with hills or long bridges. They don't, but the check does. On hills, strips pass as often as before, and nearly half of the pieces that pass when equal scores count have a cliff, which nobody had written down. One more line in the check mends it ([demo](../../demos/strips-and-a-check.html)). Our network is small and has no convolutions, unlike the paper's. A better one would break less. What we'd take from it is the question, not the numbers: before you train a network, try what strips of your levels and a check can do.

**Settings.** *Level:* 200 columns, ten rows. After six plain columns, one thing follows the other: a puddle with chance 0.25 (2 or 3 columns without ground), a hut with 0.3 (2 columns, 2 to 4 tiles high with its roof), a shelf with 0.25 (3 to 5 columns, 4 or 5 rows above the ground row, with a hen on it with chance 0.2) or a hen on the ground. After each come 3 to 6 plain columns. All choices are even. The last six columns are plain, and half a hut in front of them is taken away. *Check:* a roof half needs its other half beside it and its wall below. A wall needs its other half beside it, a wall or a roof above, and a wall or the ground below. What lies to the left or right of the window counts as right. The top and bottom rows are real edges. A hen needs ground, a shelf or a roof below. The walker is one tile high, starts on three plain columns in front of the piece and has to reach three behind it. In a step it goes one column to the side on the ground, or rises by one tile, up to four times in a row, or falls by one, and in the air it may go one column to the side at the same time. It doesn't cut corners: to rise, it needs free space above its head. It can stop rising whenever it likes, and it may leave the picture at the top, but not at the bottom. All signs but the sky are solid. *Score:* the distance from the wish, plus one for each hut tile and hen that fails, plus one if all that is zero and there's no way through. A search stops at zero. *Network:* 32 normal random numbers, layers of 128 and 256 with ReLU, then eight votes for each of the 160 tiles, made into shares by a softmax for the critic. The strongest vote wins. The critic has layers of 256 and 128 (leaky ReLU, 0.2). Start weights are normal with variance 2 divided by the number of inputs. Wasserstein loss, weights and offsets of the critic cut off at ±0.05, five lessons for the critic for each one of the generator, 32 windows at a time, RMSprop with memory 0.99, 6,000 lessons. The rate is 0.0005 for the first half and then falls evenly on a log scale to a tenth. *CMA-ES:* the standard one with 14 tries in a round and 7 parents, from the point zero with step 1. *Random starts and ties:* the best window is drawn evenly among equals, and in the searches the first best counts. A second program, with levels, networks and random numbers of its own, written in another language, puts the ways in the same order: 41, 53, 66, 67 and 83% good pieces with the check. A third, built from this text alone, gave 39, 52, 62, 71 and 82% on six levels. It differs most where the network has to leave its level: six hens by CMA-ES came out in 69% there and not in 43%, because it depends on the level (our own model, after [Volz et al., 2018](https://arxiv.org/abs/1805.00728)).

## What a second run would have to guess

| Point | In the paper | In the code | Source |
| --- | --- | --- | --- |
| Which level | Not named, only shown | A file with the 173 pictures | [Volz et al., 2018](https://arxiv.org/abs/1805.00728), [main.py](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/pytorch/main.py) |
| Length of the training | 5,000 "iterations" | The published network carries the number 5,000, which the program takes from the generator's lessons. As we read it, one round through the 173 pictures holds one such lesson under Python 2 and two under Python 3, because the two divide whole numbers differently. So it's 5,000 rounds or about 2,500. Schrum and others later trained for 5,000 rounds | [Volz et al., 2018](https://arxiv.org/abs/1805.00728), [main.py](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/pytorch/main.py), [Schrum et al., 2025](https://arxiv.org/abs/2507.00184) |
| Start of the search for jumps | A random point, with a spread of 2.0 | A random point with a spread of 0.18, or before that the point zero with 2.0. We found no version with the paper's pair | [Volz et al., 2018](https://arxiv.org/abs/1805.00728), [CMAMarioSolver.java](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/marioaiDagstuhl/src/cmatest/CMAMarioSolver.java) |
| Start for ground | A spread of 1.0 | 0.5 | [Volz et al., 2018](https://arxiv.org/abs/1805.00728), [gan_optimize.py](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/pytorch/gan_optimize.py) |
| Plays for each try | 10 | 1 | [Volz et al., 2018](https://arxiv.org/abs/1805.00728), [MarioEvalFunction.java](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/marioaiDagstuhl/src/cmatest/MarioEvalFunction.java) |
| What a jump is | "Jump actions" | See [above](#the-jumps-that-werent) | [Volz et al., 2018](https://arxiv.org/abs/1805.00728), [MarioComponent.java](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/marioaiDagstuhl/src/ch/idsia/mario/engine/MarioComponent.java) |
| How a number is squeezed | "A sigmoid function" | *x* / √(1 + *x*²) | [Volz et al., 2018](https://arxiv.org/abs/1805.00728), [MarioEvalFunction.java](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/marioaiDagstuhl/src/cmatest/MarioEvalFunction.java) |
| How long it takes | "Considerable time" | – The thesis has numbers for its own scores, with 30 plays for each try on an ordinary computer: mostly under 100 seconds, up to 350 | [Volz et al., 2018](https://arxiv.org/abs/1805.00728), [Volz, 2019](https://eldorado.tu-dortmund.de/items/0fc7628a-fd08-41c9-86f3-993d2a70c54d) |

**What the sources don't say.** How many pieces of the network of 2018 were broken. How near its pieces are to the 173 windows: the authors say that evolved levels "are not just replications" and show two pictures ([Volz et al., 2018](https://arxiv.org/abs/1805.00728)). Whether other trainings gave the same. And whether the wishes for ground were met with whole pipes and a way through.

## Versions

| Version | What changed | Source |
| --- | --- | --- |
| Code, November 2017 to January 2018 | The network by Risi, saved on 22 January, and the search | [main.py](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/pytorch/main.py), [CMAMarioSolver.java](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/marioaiDagstuhl/src/cmatest/CMAMarioSolver.java) |
| Paper, 2 May 2018 | One level, ten kinds of tile, 32 numbers | [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |
| Thesis, February 2019, and the benchmark GBEA | 12, 2 or 19 levels, 13 kinds of tile, one sign for a pipe, 5 to 40 numbers, and 14 scores in place of two | [Volz, 2019](https://eldorado.tu-dortmund.de/items/0fc7628a-fd08-41c9-86f3-993d2a70c54d), [GBEA, documentation](https://www.gm.th-koeln.de/~naujoks/gbea/gamesbench_doc.html) |
| GameGAN, 2020 | A tool with pictures to pick, sliders and a button to play, for Mario and Zelda | [Schrum et al., 2020](https://arxiv.org/abs/2004.00151), [GameGAN, README](https://github.com/schrum2/GameGAN/blob/b66b4b2f5abe20ab23ce7b977ee62abb42d81466/README.md) |
| CPPN2GAN, 2020, and the hybrid, 2021 | Whole levels in place of pieces | [Schrum, Volz and Risi, 2020](https://arxiv.org/abs/2004.01703), [Schrum et al., 2021](https://arxiv.org/abs/2105.12960) |

## Family

What came before and after, as far as sources say, with what each one changed in how it makes its content. The table is data from [lineage.csv](../lineage.csv), shown with the other families on [Families of games](../families.md):

<!-- lineage:super-mario-bros -->

| Game | Year | Descends from | What it changed in generation | Evidence | Source |
| --- | --- | --- | --- | --- | --- |
| Super Mario Bros. | 1985 | — | The first of this family, with levels made by hand | Wiki | [Wikipedia, Super Mario Bros.](https://en.wikipedia.org/wiki/Super_Mario_Bros.) |
| [Infinite Mario Bros](../infinite-mario-bros/README.md) | 2006 | Super Mario Bros. (clone) | New levels without end: segments of five kinds from left to right, drawn by weight, and a map for each of eight worlds | Developer (source code); Analysis | [LevelGenerator.java](https://raw.githubusercontent.com/josago/ATAA2014/0fb05f28d1a5e5462d3c8ebf0523f1846065589d/src/com/mojang/mario/level/LevelGenerator.java), [Shaker et al., 2011](https://julian.togelius.com/Shaker2011The.pdf) |
| MarioGAN | 2018 | Super Mario Bros. (based on) | A network learns from one level of Super Mario Bros. to turn 32 numbers into a piece of a level, and a search picks the numbers | Developer | [Volz et al., 2018](https://arxiv.org/abs/1805.00728) |
| [MarioGPT](../mario-gpt/README.md) | 2023 | Super Mario Bros. (based on) | A language model trained further on 37 levels of Super Mario Bros. and The Lost Levels, which writes new ones from a short request | Developer | [Sudhakaran et al., 2023](https://arxiv.org/abs/2302.05981) |

<!-- /lineage:super-mario-bros -->

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| A search gives what it's asked for and nothing else. Put whatever a piece must have into the score, or check for it afterwards | [`SBS-5`](../../general/search-based.md#SBS-5), [`ML-4`](../../general/machine-learning.md#ML-4) | [Volz et al., 2018](https://arxiv.org/abs/1805.00728), [Shu et al., 2020](https://arxiv.org/abs/2005.06148) |
| Look at what a score really counts before you trust its curve. More "jumps" than the piece has columns were a sign | [`SBS-1`](../../general/search-based.md#SBS-1), [`ML-38`](../../general/machine-learning.md#ML-38) | [MarioComponent.java](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/marioaiDagstuhl/src/ch/idsia/mario/engine/MarioComponent.java), [Volz, 2019](https://eldorado.tu-dortmund.de/items/0fc7628a-fd08-41c9-86f3-993d2a70c54d) |
| Give a thing made of several tiles one sign, and let a program draw the rest | [`ML-36`](../../general/machine-learning.md#ML-36) | [Volz, 2019](https://eldorado.tu-dortmund.de/items/0fc7628a-fd08-41c9-86f3-993d2a70c54d), [Schrum, Volz and Risi, 2020](https://arxiv.org/abs/2004.01703) |
| If the playing program's result varies, let it play each piece several times, and the winner once more | [`SBS-40`](../../general/search-based.md#SBS-40) | [Volz et al., 2018](https://arxiv.org/abs/1805.00728), [González-Duque et al., 2022](https://arxiv.org/abs/2206.00106), [Flageat and Cully, 2020](https://arxiv.org/abs/2006.14253) |
| Compare the network with something that needs no training, on the same measure | [`ML-41`](../../general/machine-learning.md#ML-41) | [Lucas and Volz, 2019](https://arxiv.org/abs/1905.05077) |
| If you want many different pieces, search for variety. A search for one goal found fewer kinds than chance did | [`SBS-6`](../../general/search-based.md#SBS-6) | [Fontaine et al., 2021](https://arxiv.org/abs/2007.05674) |
| Take as few numbers as the examples need. With one level, several of the 32 did next to nothing | [`SBS-2`](../../general/search-based.md#SBS-2) | [Volz, 2019](https://eldorado.tu-dortmund.de/items/0fc7628a-fd08-41c9-86f3-993d2a70c54d) |
| People who design with a network want sliders that mean something | [`ML-28`](../../general/machine-learning.md#ML-28) | [Schrum et al., 2020](https://arxiv.org/abs/2004.00151) |
| Pieces that are fine alone still have to fit where they meet. Check the whole level | [`TAX-19`](../../general/taxonomy.md#TAX-19), [`PLAT-2`](../../specific/platformer-levels/README.md#PLAT-2) | [Volz, 2019](https://eldorado.tu-dortmund.de/items/0fc7628a-fd08-41c9-86f3-993d2a70c54d) |
| Publish the raw runs, and make sure that the paper's settings are the program's | [`TAX-93`](../../general/taxonomy.md#TAX-93), [`ML-37`](../../general/machine-learning.md#ML-37) | [second set of runs, timeline0.txt](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/cmaes_java_experiment/timeline0.txt), [CMAMarioSolver.java](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/marioaiDagstuhl/src/cmatest/CMAMarioSolver.java) |

## Open-source implementations

- `5` [GameGAN](https://github.com/schrum2/GameGAN/blob/b66b4b2f5abe20ab23ce7b977ee62abb42d81466/README.md) (Jacob Schrum and others, Java and Python, MIT licence): the tool for breeding and exploring, with trained networks for Mario and Zelda. The README asks for Java 8.
- `5` [MarioGAN](https://github.com/CIGbalance/DagstuhlGAN/blob/80c3913ef6f8afe07e6c45d4e5843e0336173523/README.md) (Vanessa Volz and others; no licence, so ask before you use more than you read): the training program, the trained network, the search and the raw runs.

## Tutorials and further reading

- `6` [Deep Interactive Evolution](https://arxiv.org/abs/1801.08230) (Philip Bontrager, Wending Lin, Julian Togelius and Sebastian Risi, 2018; Developer): where the idea of searching a GAN's inputs with people comes from, on pictures of faces and shoes.
- `6` [Mario Plays on a Manifold: Generating Functional Content in Latent Space through Differential Geometry](https://arxiv.org/abs/2206.00106) (Miguel González-Duque, Rasmus Berg Palm, Søren Hauberg and Sebastian Risi, 2022; Developer): how to walk through such a space without stepping on pieces that can't be finished.
- `5` [DOOM Level Generation using Generative Adversarial Networks](https://arxiv.org/abs/1804.09154) (Edoardo Giacomello, Pier Luca Lanzi and Daniele Loiacono, 2018; Developer): another team that had the same thought in the same year, with floor plans and height maps.
