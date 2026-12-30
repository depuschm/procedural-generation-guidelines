# Physarum: road nets drawn by simulated slime mould

*Physarum polycephalum* is a slime mould: one giant cell that spreads over damp ground, finds food and joins it with a net of tubes. Since about 2010 a simple simulation of it has gone round among researchers, artists and programmers. Many small agents move over a grid. Each one smells the trail that all of them leave, turns towards the stronger side and leaves more of it, while the trail spreads and fades. Out come veins, nets, cells and waves. The rules are by Jeff Jones of the University of the West of England ([Jones, Applications, 2015](https://arxiv.org/abs/1511.05774)).

That tempts anybody who has to draw roads, rivers, caves or textures. But a generator needs answers that a moving picture doesn't. Does the net reach every place? When is it done? Does a seed give the same net on another computer? Jones asks "How do we know when the computation of the problems has finished?" and leaves it open how exact the method is ([Jones, Applications, 2015](https://arxiv.org/abs/1511.05774)). We looked for answers, and counted where we found none. In short:

- **The net needs a limit on the crowd.** With Jones's rule of one agent to a cell, all of our 100 maps were joined up, as long as the agents didn't smell too far ahead. With any number to a cell, as in the versions for graphics cards, none was. A ceiling on the smell saved them all again ([our model](#what-holds-a-net-together)).
- **It's never done, only slower and slower.** Loops go on closing, so a generator must choose when to stop ([Jones, Emergence, 2015](https://arxiv.org/abs/1503.06579), [our model](#when-is-the-net-done)).
- **The places decide more than the seed.** Two seeds on the same places gave nets that share most of their roads. But another kind of number in the computer changes a net as much as another seed does ([our model](#does-one-seed-give-one-net)).
- **Artists and astronomers use it, and small games about the mould.** We found no published game that is shown to draw its levels, roads or caves with it ([below](#who-uses-it)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

**A note on evidence.** The rules come from Jones's own papers and reports on arXiv (Developer). Jones's journal paper of 2010 with the whole map of patterns lies on sites that turn programs like ours away, so we haven't read it. What others changed comes from their papers, articles and films, and from public source code that we read and didn't run. *Our reading*, *our calculation* and *our model* mark [this page's own work](#how-our-numbers-were-made).

Related pages: [agents and random walks](../../general/agents.md) and [simulation](../../general/simulation.md) cover the techniques in general. [Cities](../../specific/cities/README.md) has other ways to lay roads.

## At a glance

| | | Source |
| --- | --- | --- |
| Who and when | Jeff Jones, University of the West of England, Bristol; two journal papers in 2010, one of them on arXiv since 2015 (Developer) | [Jones, Applications, 2015](https://arxiv.org/abs/1511.05774), [Elek et al., 2022](https://arxiv.org/abs/2204.01256) |
| Generates | A map of trails: veins, nets, spots, stripes. In the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers) that's a game's space or bits, depending on the use (our sorting; Developer) | [Jones, Mechanisms, 2015](https://arxiv.org/abs/1511.05869) |
| When | While it runs. The picture has no last frame (Developer) | [Jones, Emergence, 2015](https://arxiv.org/abs/1503.06579) |
| Seed | Agents start at random cells with random directions and draw lots when two ways smell alike (Developer) | [Jones, Emergence, 2015](https://arxiv.org/abs/1503.06579) |
| Approach | Constructive ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes)): a simulation of [agents](../../general/agents.md) that share one map. Nothing judges the result (our reading; Developer) | [Jones, Emergence, 2015](https://arxiv.org/abs/1503.06579) |
| Code | Jones's program isn't among what we found. Free versions by others are under GPL 3, MIT or Creative Commons BY-NC-SA ([below](#open-source-implementations)) | [Slime-Simulation, LICENSE](https://github.com/SebLague/Slime-Simulation/blob/6794cfdf584f71c657bd16366e31bf422be99ee6/LICENSE), [physarum, LICENSE.md](https://github.com/fogleman/physarum/blob/704dda780d899f2795a4c9419f2aa0b5618b5384/LICENSE.md), [Jenson, 36 Points](https://www.sagejenson.com/36points/) |

## Adopted references

- `8` [The Emergence and Dynamical Evolution of Complex Transport Networks from Simple Low-Level Behaviours](https://arxiv.org/abs/1503.06579) (Jeff Jones, on arXiv 2015; Developer): the rules, the numbers and what food does, with pictures of what goes wrong. **Start here.**
- `7` [Applications of Multi-Agent Slime Mould Computing](https://arxiv.org/abs/1511.05774) (Jeff Jones, 2015; Developer): the survey, with what the model is good for and which questions are open.
- `7` [Mechanisms Inducing Parallel Computation in a Model of Physarum polycephalum Transport Networks](https://arxiv.org/abs/1511.05869) (Jeff Jones, 2015; Developer): what each setting does to the net, one at a time.
- `7` [Algorithms for making interesting organic simulations](https://bleuje.com/physarum-explanation/) (Etienne Jacob; Developer of a version): the clearest way in for programmers, with moving pictures and the steps on a graphics card.
- `7` [Monte Carlo Physarum Machine](https://arxiv.org/abs/2204.01256) (Oskar Elek, Joseph N. Burchett, J. Xavier Prochaska and Angus G. Forbes, 2022; Developer): chance in place of the strongest side, in three dimensions, with a comparison of both.
- `6` [Road planning with slime mould](https://arxiv.org/abs/0912.3967) (Andrew Adamatzky and Jeff Jones, 2009; Developer): 25 dishes with living mould on a map of Britain, next to the agents on the same map.
- `6` [Coding Adventure: Ant and Slime Simulations](https://www.youtube.com/watch?v=X-iSQQgOd1A) (Sebastian Lague, 2021, video; Developer of a version): from the first moving dot to several kinds of agents.
- `6` [Creating Varied Terrain-Considerate Road Networks on Heightmaps with Directed Alternating Physarum](https://studenttheses.uu.nl/items/b50c1ec8-5391-4b6c-8c09-c756ae687388) (Jeroen Hijzelendoorn, Utrecht University, 2023; Developer): a master's thesis that tests such agents for paths in open worlds, failures included.

## What the living mould does

In 2009 Andrew Adamatzky and Jones laid oat flakes in the pattern of ten British cities and set the mould on London, 25 times. They found the links a fair match for the motorways, with one exception: only 3 of the 25 joined Manchester and Glasgow, as the M6 and M74 do. The mould went on after it had found all the food, and gave up tubes that it had made. "There is no such thing as a stationary configuration", they write ([Adamatzky and Jones, 2009](https://arxiv.org/abs/0912.3967)).

The well-known experiment on Tokyo is by Atsushi Tero and others (2010). We couldn't open that paper, and follow a thesis that describes it: 36 pieces of food for the cities round Tokyo, light where there are mountains, lakes and sea, because the mould avoids light. Compared with the railway, the mould came out a little better for its cost and a little weaker against broken links ([Almeida, 2023](https://arxiv.org/abs/2305.12244), section 2.3).

**The Tokyo model is another one.** Tero's group doesn't simulate wandering agents. It begins with a finished mesh of tubes, and a tube that carries more flow grows thicker, while one with little flow dies away ([Tero, Kobayashi and Nakagaki, 2007](https://eprints.lib.hokudai.ac.jp/repo/huscap/all/28041/JTB244-4.pdf)). Jones calls its results impressive, but writes that it "sidesteps the issues" of how a net begins and grows ([Jones, Applications, 2015](https://arxiv.org/abs/1511.05774)).

**What the agents leave out**, in the authors' own words: an agent stands for a small piece of the mould ([Jones, Mechanisms, 2015](https://arxiv.org/abs/1511.05869)). Growing and shrinking are "undoubtedly a gross simplification" ([Adamatzky and Jones, 2009](https://arxiv.org/abs/0912.3967)). The pulsing of the real tubes is missing unless one changes a rule ([Jones and Adamatzky, 2012](https://arxiv.org/abs/1212.0023)). And Jenson and Kit Kuksenok call their version a "speculative biological system that shares some, though not all, properties" with Jones's ([Jenson and Kuksenok, 2020](https://2020.xcoax.org/pdf/xCoAx2020-Jenson.pdf)).

## One step, rule by rule

The numbers are the basic settings of Jones's report ([Jones, Emergence, 2015](https://arxiv.org/abs/1503.06579)), unless the row says something else.

| Step | What happens | Evidence | Source |
| --- | --- | --- | --- |
| 1 | **Start.** A grid of 200 × 200 cells. Agents for 5% of the cells, 2,000, each on a free cell with a random direction | Developer | [Jones, Emergence, 2015](https://arxiv.org/abs/1503.06579) |
| 2 | **Take turns.** In each step every agent acts once, in random order, "to avoid any artifacts from sequential ordering" | Developer | [Jones, Mayne and Adamatzky, 2015](https://arxiv.org/abs/1511.05862), appendix 3 |
| 3 | **Go.** One cell forward, in any direction, not only eight. A cell holds one agent. If the way is blocked, the agent stays, leaves nothing and draws a new direction | Developer | [Jones, Emergence, 2015](https://arxiv.org/abs/1503.06579) |
| 4 | **Leave trail.** 5 units on the new cell, only after a move that worked | Developer | [Jones, Emergence, 2015](https://arxiv.org/abs/1503.06579) |
| 5 | **Smell** at three points 15 cells away: straight ahead, and 15 or 45 degrees to each side. Later work uses 7 or 9 cells, and at least 3 are needed | Developer | [Jones, Emergence, 2015](https://arxiv.org/abs/1503.06579), [Jones, Mayne and Adamatzky, 2015](https://arxiv.org/abs/1511.05862) |
| 6 | **Turn** by 45 degrees towards the stronger side, also if the way ahead smells just as strong. Straight on only if ahead is strongest or both sides are alike. If ahead is weakest, left or right by lot | Developer | [Jones, Emergence, 2015](https://arxiv.org/abs/1503.06579) |
| 7 | **Spread and fade.** After all agents, each cell takes the mean of its 3 × 3 block, less 10% | Developer | [Jones, Emergence, 2015](https://arxiv.org/abs/1503.06579) |
| 8 | **Feed.** The food's smell is added again at its places, in every step | Developer | [Jones, Emergence, 2015](https://arxiv.org/abs/1503.06579) |

Two papers differ in small things. In the report the agents go first and smell afterwards, in later texts it's the other way round. And in 2012 an agent whose way ahead smells weakest turns to the stronger side, not by lot ([Jones and Adamatzky, 2012](https://arxiv.org/abs/1212.0023)).

The agents only ask which side is *stronger*, never by how much. So doubling all amounts, of trail and of food, changes nothing. What counts is food compared with trail (our calculation).

## Which settings give which pattern

Jones sorts the patterns by two angles, that of the sensors and that of the turn, each from 0 to 180 degrees. The map shows what 181,440 agents make on 720 × 720 cells after 400 steps ([Jones, Applications, 2015](https://arxiv.org/abs/1511.05774), figure 3). The report and the survey name these points:

| Sensors, turn | What comes out | Source |
| --- | --- | --- |
| 22.5°, 45° | A net that never rests: new branches grow out of old roads | [Jones, Mechanisms, 2015](https://arxiv.org/abs/1511.05869) |
| 45°, 45° | A net that calms down. Without food and edges it becomes a honeycomb | [Jones, Emergence, 2015](https://arxiv.org/abs/1503.06579) |
| 60°, 60° | A net that loses its loops over time | [Jones, Mechanisms, 2015](https://arxiv.org/abs/1511.05869) |
| 90°, 45° | The net falls apart into islands | [Jones, Mechanisms, 2015](https://arxiv.org/abs/1511.05869) |

- **The distance of the sensors sets the scale.** Farther sensors give thicker roads, a coarser net and faster change. At 15 cells the roads ran between neighbouring places and not through them, at 5 they went through them ([Jones, Mechanisms, 2015](https://arxiv.org/abs/1511.05869)).
- **There are edges in this space.** With sensors 15 cells away, nets grew new branches at 15 degrees and calmed down at anything more ([Jones, Emergence, 2015](https://arxiv.org/abs/1503.06579)).
- **There is a rule of thumb, not a formula.** Elek and others smell at twice the angle of the turn and about ten times as far as one step. With a seventh of that distance their net fell into islands ([Elek et al., 2022](https://arxiv.org/abs/2204.01256)).

## Food, or a picture as a map

A place that must be on the net is a spot that keeps smelling. Agents gather there, the net catches on it like a soap film on a pin, and loops elsewhere close. For two to seven places the result looks close to the shortest possible net, a Steiner tree, which may branch between the places ([Jones, Emergence, 2015](https://arxiv.org/abs/1503.06579)). Four things can go wrong in that report: food too strong, and loops stay open; food too weak, and the net tears off; a narrow sensor angle or a trail that fades too fast, and the net never rests.

Jones tried three starts. A few agents everywhere. All agents at the places. Or a flood over more than 40% of the land, from which agents are taken away slowly, so that a sheet shrinks onto the places. The report ends with a warning: with few agents and many places, the shortest net "cannot always be guaranteed" ([Jones, Emergence, 2015](https://arxiv.org/abs/1503.06579)). Obstacles work the other way round. A cell may repel, or dampen what is smelled there ([Jones, Mechanisms, 2015](https://arxiv.org/abs/1511.05869)).

## What others changed

| Who | What | Evidence | Source |
| --- | --- | --- | --- |
| Sage Jenson, *36 Points*, 2019 to 2022 | The trail under an agent changes the agent: how far it smells, at which angle, how hard it turns, how long its step is. Each "point" is a set of 20 numbers. Agents may start again at a random place after a while | Analysis, by Jacob, who read the code | [Jacob, Organic simulations](https://bleuje.com/physarum-explanation/) |
| Sebastian Lague, 2021 | Several kinds of agents. The trail of another kind counts as negative, so they part. The strength of a turn is random | Developer | [Lague, 2021](https://www.youtube.com/watch?v=X-iSQQgOd1A), [SlimeSim.compute](https://github.com/SebLague/Slime-Simulation/blob/6794cfdf584f71c657bd16366e31bf422be99ee6/Assets/Scripts/Slime/SlimeSim.compute) |
| Michael Fogleman, 2020 | Two to five kinds with settings drawn at random, and a random table of who likes whose trail | Developer: source code | [run.go](https://github.com/fogleman/physarum/blob/704dda780d899f2795a4c9419f2aa0b5618b5384/pkg/physarum/run.go), [config.go](https://github.com/fogleman/physarum/blob/704dda780d899f2795a4c9419f2aa0b5618b5384/pkg/physarum/config.go) |
| Etienne Jacob, code of 2025 | 15 numbers for a look. Two looks at once, blended round a pen that a visitor steers. Trail grows with the root of the number of agents on a pixel | Developer | [Jacob, Organic simulations](https://bleuje.com/physarum-explanation/), [interactive-physarum, README](https://github.com/Bleuje/interactive-physarum/blob/08a46457506328884b7dc2fb166342cf64c440e7/README.md) |
| Elek, Burchett and others, from 2020 | Three dimensions, chance in place of the strongest side, and a second map that only records where agents were | Developer | [Elek et al., 2022](https://arxiv.org/abs/2204.01256) |

One change is common to at least four of the five, and only the last source gives a reason for it: **any number of agents may stand on one cell**. Elek and others allow it because their agents stand for a density of gas, not for a body, and because it saves work ([Elek et al., 2022](https://arxiv.org/abs/2204.01256), section 5.4). In the code of Lague, Fogleman and Jacob there is no test for a taken cell, either (our reading of [SlimeSim.compute](https://github.com/SebLague/Slime-Simulation/blob/6794cfdf584f71c657bd16366e31bf422be99ee6/Assets/Scripts/Slime/SlimeSim.compute), [model.go](https://github.com/fogleman/physarum/blob/704dda780d899f2795a4c9419f2aa0b5618b5384/pkg/physarum/model.go) and [computeshader_move.glsl](https://github.com/Bleuje/interactive-physarum/blob/08a46457506328884b7dc2fb166342cf64c440e7/bin/data/shaders/computeshader_move.glsl)). What does that do to a net? We count it [below](#what-holds-a-net-together).

## On a graphics card

| Agents | Map | Speed | Source |
| --- | --- | --- | --- |
| 5.8 million | 1,280 × 736 | 60 frames a second on an RTX 2060 | [Jacob, Organic simulations](https://bleuje.com/physarum-explanation/) |
| 13.1 million | 1,920 × 1,088 | "effortlessly" on an RTX 4060 | [Jacob, Organic simulations](https://bleuje.com/physarum-explanation/) |
| 10 million | 1,024³ | 150 to 200 milliseconds a step on a Titan X | [Elek et al., 2022](https://arxiv.org/abs/2204.01256) |
| 100 million | 1,024³ | 300 milliseconds a step on the same card | [Elek et al., 2022](https://arxiv.org/abs/2204.01256) |

All agents act at once there. If two of them read a cell, add their bit and write it back, one bit can get lost.

- **Counters.** Jacob lets each agent raise a counter on its pixel, in one safe operation. A second pass turns counters into trail, a third one blurs ([Jacob, Organic simulations](https://bleuje.com/physarum-explanation/)). No agent reads a map that is being written. So the order can't matter (our reading).
- **No protection.** The astronomers' program adds without a lock, and says so in the code, several times: "NOT ATOMIC!" ([cs_agents_propagate.hlsl](https://github.com/CreativeCodingLab/Polyphorm/blob/c9ea7fe69eb6d2a8bc068f1a8dc3470fcfd56082/shaders/cs_agents_propagate.hlsl)). Lague's agents read and write one and the same map in one pass ([SlimeSim.compute](https://github.com/SebLague/Slime-Simulation/blob/6794cfdf584f71c657bd16366e31bf422be99ee6/Assets/Scripts/Slime/SlimeSim.compute)), so a run needn't repeat (our reading).
- **The number of processor cores.** Fogleman's program runs on the processor. It cuts the agents into as many heaps as the computer has cores, and gives each heap random numbers of its own. So the same start would grow differently on another computer (our reading of [model.go](https://github.com/fogleman/physarum/blob/704dda780d899f2795a4c9419f2aa0b5618b5384/pkg/physarum/model.go)).

## Chance instead of the strongest side

Galaxies lie along threads of thin gas that can hardly be seen. NASA tells how Elek came across Jenson's pictures and built a model in three dimensions from the idea. The galaxies are the food, 37,000 of them, and the net of agents is a guess at where the gas is. The authors compared this map with the light of 350 quasars that shines through, and report hydrogen along the threads, also far from the galaxies ([NASA, 2020](https://science.nasa.gov/missions/hubble/slime-mold-simulations-used-to-map-dark-matter-holding-universe-together/), [Burchett et al., 2020](https://arxiv.org/abs/2003.04393)).

Jones's rule always takes the stronger side. In three dimensions this led to "overly condensed pathways and only moderately connected networks". So an agent now compares the way ahead with one other way and draws lots: the stronger the smell, the better the odds. With chance the net missed less than 0.1% of the points, with the strongest side 32% ([Elek et al., 2022](https://arxiv.org/abs/2204.01256), figure 7). The paper doesn't say whether the comparison kept Jones's rule of one agent to a cell. The public program has no such rule (our reading of [cs_agents_propagate.hlsl](https://github.com/CreativeCodingLab/Polyphorm/blob/c9ea7fe69eb6d2a8bc068f1a8dc3470fcfd56082/shaders/cs_agents_propagate.hlsl)).

## What holds a net together?

None of the sources that we read counts how often a net of agents reaches all its places. So we did. Twelve places lie at random on 200 × 200 cells, and 2,000 agents start anywhere. A road is a cell on which an agent stood in at least 10 of the last 100 steps. *Joined* means that roads lead from every place to every other. The 100 maps are the same in each row.

| Rules | Maps joined after 1,000 and 10,000 steps, of 100 | Places in the largest group at the end, of 12 | Source |
| --- | --- | --- | --- |
| **A.** Jones's rules: in random order, one agent to a cell | **100, 100** | 12.0 | [our model](#how-our-numbers-were-made), after [Jones, Emergence, 2015](https://arxiv.org/abs/1503.06579) |
| A, but always in the same order | 100, 100 | 12.0 | [our model](#how-our-numbers-were-made) |
| A, but all at once. If several want a cell, the lot decides | 100, 100 | 12.0 | [our model](#how-our-numbers-were-made) |
| A, but any number of agents to a cell | **0, 0** | 2.3 | [our model](#how-our-numbers-were-made) |
| **B.** Both changes: all at once and any number to a cell, as on graphics cards | **0, 0** | 2.4 | [our model](#how-our-numbers-were-made), after [Jacob, Organic simulations](https://bleuje.com/physarum-explanation/) |
| B, but a cell takes one deposit a step, however many stand there | 0, 0 | 4.0 | [our model](#how-our-numbers-were-made) |
| B, but the deposit grows with the root of the number of agents | 0, 0 | 2.8 | [our model](#how-our-numbers-were-made), after [Jacob, Organic simulations](https://bleuje.com/physarum-explanation/) |
| B, with ten times the food | 7, 0 | 6.2 | [our model](#how-our-numbers-were-made) |
| B, but in each step 1 agent in 100 starts anew elsewhere | 25, 24 | 10.4 | [our model](#how-our-numbers-were-made), after [Jacob, Organic simulations](https://bleuje.com/physarum-explanation/) |
| B, with chance in place of the strongest side | 28, 2 | 7.9 | [our model](#how-our-numbers-were-made), after [Elek et al., 2022](https://arxiv.org/abs/2204.01256) |
| B, but no trail smells stronger than one agent's deposit | 86, 92 | 11.9 | [our model](#how-our-numbers-were-made) |
| B, but none smells stronger than half a deposit | **100, 100** | 12.0 | [our model](#how-our-numbers-were-made) |

- **We had expected the order to matter. It didn't.** What matters is a rule that looks like a detail of the biology: one agent to a cell. Without it the crowd ends on a road between two or three places and runs to and fro ([our model](#how-our-numbers-were-made)).
- **Why?** A road with more agents gets more trail and draws still more agents. Jones describes this, too ([Jones, Emergence, 2015](https://arxiv.org/abs/1503.06579), section 3.1). If each agent needs room, a full road can grow wider but not much stronger, and the rest must go elsewhere (our reading). Even two to a cell is worse: 18 of 24 maps were joined after 3,000 steps, and 1 of 24 with three ([our model](#how-our-numbers-were-made)).
- **Chance helps, as the astronomers say, but not for long.** Our test is flat with 12 places, theirs in space with thousands of points. So this doesn't contradict them ([our model](#how-our-numbers-were-made)).
- **A ceiling is the cheap cure on a graphics card.** Before an agent compares, cut each of the three smells off at a fixed value. Then a crowded road and a thin one smell alike. In our runs it was low enough at a tenth of the number of agents per cell of the shortest tree, and a program knows both before it starts. With 1,000, 2,000 and 4,000 agents this held 23, 24 and 24 of 24 maps after 3,000 steps, but four times as much only 2, 3 and none. The price is a longer net, 1.4 times the shortest tree instead of 1.1 ([our model](#how-our-numbers-were-made)).
- **The ceiling needs Jones's rule for ties.** Under a ceiling the way ahead and one side often smell exactly alike. Jones's agents then turn to that side. We changed this alone and let them go straight on: after 3,000 steps 1 of 24 maps was joined in place of 24 ([our model](#how-our-numbers-were-made)). Lague's code turns on ties, too, and never lets a cell hold more trail than 1 ([SlimeSim.compute](https://github.com/SebLague/Slime-Simulation/blob/6794cfdf584f71c657bd16366e31bf422be99ee6/Assets/Scripts/Slime/SlimeSim.compute)). Whether that saves its nets we didn't count.
- **On a map four times as large** we tried seven of these rules, with 48 places, 8,000 agents, 10 maps and 3,000 steps. Jones's rules joined 10 of 10, also all at once. The ceiling joined 9 at a tenth and 4 at one deposit. B alone, one deposit a cell, new starts and chance joined none ([our model](#how-our-numbers-were-made)).
- **Jones's rules have limits, too.** We let agents smell 9 cells ahead. At 15, the distance in Jones's report, 95 of 100 maps were joined after 10,000 steps, and with 20 places only 30 of 60. Jones saw random disconnections with many places, too. But most of our roads weren't torn. They ran past a place, a few cells away: if a place counts as a disc of 8 cells' radius and not of 4, 59 of the 60 were joined ([our model](#how-our-numbers-were-made), [Jones, Emergence, 2015](https://arxiv.org/abs/1503.06579), section 4.4).
- **They need enough agents and food.** With 500 agents, about 1.2 for each cell of the shortest tree, 18 of 24 maps were joined after 3,000 steps, with 750 it was 99 of 100, with 1,000 all. With a tenth of our usual food it was 22 of 24, with a hundredth none ([our model](#how-our-numbers-were-made)).

## When is the net done?

| Steps, with Jones's rules | Length, shortest tree = 1: the middle map, and the 10th to the 90th of 100 | Loops | Way between two places, straight line = 1 | Source |
| --- | --- | --- | --- | --- |
| 300 | 3.32 (2.96 to 3.88) | 13.0 | 1.20 | [our model](#how-our-numbers-were-made) |
| 1,000 | 1.76 (1.59 to 2.02) | 4.7 | 1.14 | [our model](#how-our-numbers-were-made) |
| 3,000 | 1.24 (1.11 to 1.37) | 1.9 | 1.15 | [our model](#how-our-numbers-were-made) |
| 10,000 | 1.09 (0.97 to 1.22) | 1.0 | 1.17 | [our model](#how-our-numbers-were-made) |
| 30,000 | 1.07 (0.95 to 1.17) | 0.7 | 1.18 | [our model](#how-our-numbers-were-made) |
| *Drawn by a plain program:* shortest tree of straight roads | 1 | 0 | 1.47 | [our calculation](#how-our-numbers-were-made) |
| Shortest net that may branch between places (Steiner tree) | 0.96 | 0 | 1.39 | [our calculation](#how-our-numbers-were-made) |
| Relative neighbours: a road wherever no third place is nearer to both ends | 1.25 | 1.9 | 1.25 | [our calculation](#how-our-numbers-were-made), after [Jones, Applications, 2015](https://arxiv.org/abs/1511.05774) |

- **With few places the net comes close to the shortest one, as Jones writes.** After 30,000 steps it's about a tenth longer, and 35 of 100 nets have no loop left. At 3,000 steps it's as long as the graph of relative neighbours, which Jones names as the likeness of one of the nets ([our model](#how-our-numbers-were-made), [Jones, Mechanisms, 2015](https://arxiv.org/abs/1511.05869)).
- **With many places it doesn't.** On the map with 48 places the nets still had 9.7 loops after 10,000 steps and 8.4 after 30,000, at 1.23 times the shortest tree. Jones notes, too, that nets with many places don't settle into a shortest state ([our model](#how-our-numbers-were-made), [Jones, Emergence, 2015](https://arxiv.org/abs/1503.06579), note 2).
- **So don't wait for the end.** Decide how many loops you want, count them now and then, and stop there. Up to 3,000 steps, three times the time closes more than half of them, later fewer ([our model](#how-our-numbers-were-made)).
- **Loops can be kept.** With sensors at 22.5 degrees 4.6 loops were left after 10,000 steps, and as many when Jones's rules used chance. Both nets are more than twice as long as the shortest tree ([our model](#how-our-numbers-were-made)).
- **Blocked agents may leave trail.** In Jones's explanation loops close because the way along their inside is shorter and gathers more trail, while agents blocked inside a road leave none. We let the blocked ones leave trail, too, and the loops closed all the same, to 0.9 after 10,000 steps ([our model](#how-our-numbers-were-made), [Jones, Emergence, 2015](https://arxiv.org/abs/1503.06579), section 3.1).
- **What the agents add is the look.** A plain graph is there at once. The agents bend its roads and gather in squares at the junctions ([our model](#how-our-numbers-were-made)).

The demo lets you choose the moment. A woodlouse lays a toy railway along a net between eight crumbs. The walkers follow Jones's rules, on a small table of the demo's own, so its counts differ a little from those above. Steps 5 and 6 show what a crowd on one spot does to the net, and the ceiling that saves it.

<div class="demo" data-demo="when-do-you-stop-the-slime" data-step="7" data-steps="1-10" markdown>

[Interactive demo: when do you stop the slime, steps 1 to 10](../../demos/when-do-you-stop-the-slime.html#step=7&steps=1-10)

</div>

## Does one seed give one net?

We ran the first 40 maps again with Jones's rules and one difference each time, and measured how much road the two nets have in common, within 5 cells.

| Difference | In common after 1,000 and 10,000 steps | Source |
| --- | --- | --- |
| One agent turned by a billionth of a radian | 100%, 100% | [our model](#how-our-numbers-were-made) |
| One agent turned by a thousandth | 96%, 96% | [our model](#how-our-numbers-were-made) |
| Sines and cosines with 7 digits instead of 16 | 97%, 98% | [our model](#how-our-numbers-were-made) |
| Trail kept in 16-bit numbers, as in Jacob's code | 82%, 92% | [our model](#how-our-numbers-were-made), after [computeshader_deposit.glsl](https://github.com/Bleuje/physarum-36p/blob/cfd717ada475c4dc3b01e62cbe0860215fcfceba/bin/data/shaders/computeshader_deposit.glsl) |
| Agents always in the same order | 79%, 91% | [our model](#how-our-numbers-were-made) |
| All at once | 81%, 93% | [our model](#how-our-numbers-were-made) |
| Another seed: other starts, same places | 78%, 92% | [our model](#how-our-numbers-were-made) |
| *Compared with the net of other places* | 54%, 38% | [our model](#how-our-numbers-were-made) |

- **The same seed isn't enough for the same net.** With shorter sines no map was the same to the last cell, and with 16-bit trail the nets were as far apart as with another seed. To get one net on every computer, fix the order and the kind of number, or store the net ([our model](#how-our-numbers-were-made)).
- **Another seed doesn't change much.** The places decide. If players should get ten different maps, move the places or stop earlier ([our model](#how-our-numbers-were-made)).
- **The grid has a say.** We turned the places by 30 and 45 degrees and turned the nets back. They had 81% in common with the first ones after 3,000 steps. Another seed alone gives 89% ([our model](#how-our-numbers-were-made)).

## Who uses it?

- **Games about the mould itself.** *PHYSARUM: Slime Mold Simulator* (Ka Hin Yuen, 2021) is a sandbox with "millions of living particles" ([Steam, PHYSARUM](https://store.steampowered.com/app/1667120/)). *MoldLab* (Qsters, 2023) names Lague's film as its inspiration ([Steam, MoldLab](https://store.steampowered.com/app/2454710/)). In *The Largest Organism* (BINAN Games, October 2026) the player drops sugar, and "thousands of agents" form the net in each frame ([Steam, The Largest Organism](https://store.steampowered.com/app/5143760/)). All three are the makers' own words.
- **Paths for open worlds.** Hijzelendoorn wanted hiking trails between villages on a height map, and turned the mould itself down for two reasons. It joins all places "into one big network", so nobody can choose who is linked with whom. And it "does not actually produce an actual path", only a map of smells. The thesis lets agents walk between two chosen places instead, marks how far each has come, and sends a last agent along the best marks. Judged by its own six demands, it met one, smooth paths. Of 100 paths over 1,600 metres 77 were found, against 7 with an earlier version ([Hijzelendoorn, 2023](https://studenttheses.uu.nl/items/b50c1ec8-5391-4b6c-8c09-c756ae687388)).
- **Textures.** Two research papers run the agents on curved surfaces, so that the pattern fits a model without seams. The one of 2026 also steers them by painted maps. We could read only the abstracts ([Maggioli et al., 2022](https://diglib.eg.org/items/f98b4016-879f-4faf-9552-90d8d06534fd), [Layton, Samavati and Runions, 2026](https://diglib.eg.org/items/fc709f47-7fb8-4beb-8d6e-97066eb4bf7e)).

We found no source that shows a published game whose levels, roads or caves come from such agents.

## What the sources don't say

- **How sure the net is.** Jones shows failures, but had no counts, "due to difficulties" with deciding when to stop ([Jones, Emergence, 2015](https://arxiv.org/abs/1503.06579), note 2).
- **How to get roads out of it.** Jones names the steps, such as thresholds and thinning ([Jones, Applications, 2015](https://arxiv.org/abs/1511.05774)). Elek and others count a plain graph among the things that would still be "valuable" ([Elek et al., 2022](https://arxiv.org/abs/2204.01256)).
- **What the paper of 2010 adds.** Later texts say that it goes through all the patterns ([Jones, Applications, 2015](https://arxiv.org/abs/1511.05774)). We couldn't read it, nor Jenson's page of explanations.
- **Why the versions for pictures let agents share a cell.** Lague, Fogleman and Jacob don't say in what we read ([Lague, 2021](https://www.youtube.com/watch?v=X-iSQQgOd1A), [physarum](https://github.com/fogleman/physarum/blob/704dda780d899f2795a4c9419f2aa0b5618b5384/README.md), [Jacob, Organic simulations](https://bleuje.com/physarum-explanation/)).

## Versions

| When | What | Source |
| --- | --- | --- |
| 2009 and 2010 | Adamatzky and Jones compare the agents with living mould. Two journal papers by Jones follow in 2010 (Developer) | [Adamatzky and Jones, 2009](https://arxiv.org/abs/0912.3967), [Jones, Applications, 2015](https://arxiv.org/abs/1511.05774) |
| 2015 | The report, which is one of the two, the survey and the catalogue of mechanisms come to arXiv (Developer) | [Jones, Emergence, 2015](https://arxiv.org/abs/1503.06579), [Jones, Mechanisms, 2015](https://arxiv.org/abs/1511.05869) |
| 2019 | *36 Points*, and a live performance in Berlin with a pen that lays agents (Developer) | [Jenson, 36 Points](https://www.sagejenson.com/36points/), [Jenson and Kuksenok, 2020](https://2020.xcoax.org/pdf/xCoAx2020-Jenson.pdf) |
| 2020 and 2021 | The cosmic web, Fogleman's version in Go, Lague's film and code (Developer) | [Burchett et al., 2020](https://arxiv.org/abs/2003.04393), [physarum](https://github.com/fogleman/physarum/blob/704dda780d899f2795a4c9419f2aa0b5618b5384/README.md), [Lague, 2021](https://www.youtube.com/watch?v=X-iSQQgOd1A) |
| 2026 | A version in terms of rates, meant to give the same picture on finer and coarser grids (Developer, abstract only) | [Layton, Samavati and Runions, 2026](https://diglib.eg.org/items/fc709f47-7fb8-4beb-8d6e-97066eb4bf7e) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| If agents follow the trail that they leave, limit how strongly a crowd can draw more of them: give each agent room of its own, or cut the smell off at a ceiling. Otherwise one road can take all | [`WALK-14`](../../general/agents.md#WALK-14) | [Elek et al., 2022](https://arxiv.org/abs/2204.01256), [Hijzelendoorn, 2023](https://studenttheses.uu.nl/items/b50c1ec8-5391-4b6c-8c09-c756ae687388), [our model](#what-holds-a-net-together) |
| When a simulation moves to the graphics card, list the rules that you drop, and count over many maps what each one did | [`WALK-3`](../../general/agents.md#WALK-3) | [our model](#what-holds-a-net-together) |
| Check after the run whether all places are joined, and mend what isn't | [`SIM-10`](../../general/simulation.md#SIM-10), [`CAVE-6`](../../specific/caves/README.md#CAVE-6) | [Jones, Emergence, 2015](https://arxiv.org/abs/1503.06579), [our model](#what-holds-a-net-together) |
| Stop at a number of steps or loops that you chose. The net goes on changing for as long as it runs | [`SIM-2`](../../general/simulation.md#SIM-2) | [Jones, Emergence, 2015](https://arxiv.org/abs/1503.06579), [our model](#when-is-the-net-done) |
| Draw the order from the seed, let agents add into counters, and tie random numbers to the agent and not to the number of processor cores | [`WALK-9`](../../general/agents.md#WALK-9), [`SEED-19`](../../general/randomness.md#SEED-19) | [Jacob, Organic simulations](https://bleuje.com/physarum-explanation/), [model.go](https://github.com/fogleman/physarum/blob/704dda780d899f2795a4c9419f2aa0b5618b5384/pkg/physarum/model.go), [our model](#does-one-seed-give-one-net) |
| Turn the input and run again, to see whether the grid steers the result | [`SIM-28`](../../general/simulation.md#SIM-28) | [our model](#does-one-seed-give-one-net) |
| If it matters which places are linked, search the paths one by one, and use agents at most for the look | [`CITY-9`](../../specific/cities/README.md#CITY-9), [`CITY-18`](../../specific/cities/README.md#CITY-18) | [Hijzelendoorn, 2023](https://studenttheses.uu.nl/items/b50c1ec8-5391-4b6c-8c09-c756ae687388) |

## Open-source implementations

- `6` [Slime-Simulation](https://github.com/SebLague/Slime-Simulation/blob/6794cfdf584f71c657bd16366e31bf422be99ee6/README.md) (Sebastian Lague, 2021, Unity, GPL 3; Developer): short shaders, with several kinds of agents.
- `6` [interactive-physarum, README](https://github.com/Bleuje/interactive-physarum/blob/08a46457506328884b7dc2fb166342cf64c440e7/README.md) (Etienne Jacob, 2025, openFrameworks, Creative Commons BY-NC-SA 3.0; Developer): settings that follow the trail, for a gamepad.
- `5` [physarum](https://github.com/fogleman/physarum/blob/704dda780d899f2795a4c9419f2aa0b5618b5384/README.md) (Michael Fogleman, 2020, Go, MIT; Developer): runs on the processor and draws pictures from random settings.
- `4` [Polyphorm](https://github.com/CreativeCodingLab/Polyphorm/blob/c9ea7fe69eb6d2a8bc068f1a8dc3470fcfd56082/README.md) (Elek and others, copy of 2022, DirectX 11; Developer): the astronomers' program. We found no licence file in the public copy.

## How our numbers were made

**The world.** 200 × 200 cells, closed at the edge. Places are whole cells, at least 25 cells from each other and from the edge, drawn one by one and drawn again if one is too close. Agents start in the middle of random cells, in any direction, for A on different ones. For A and its variants we use sensors at 9 cells and 45 degrees, turns of 45 degrees, steps of one cell and a fade of 10%.

**A step of A.** The order is shuffled anew. Each agent in turn goes one cell width in its direction. If that leads off the map or into a cell that another agent holds, it stays, leaves nothing and gets a random direction. Otherwise it goes and adds 1 to its new cell, also if that's still the same cell. Then it smells, at once and with all that others have left so far, in the cells 9 widths ahead and at 45 degrees to each side. If one of these points lies off the map, it turns right by 45 degrees, which is Jones's cure for agents that stick in corners. Otherwise it follows step 6 [above](#one-step-rule-by-rule), ties included. After all agents, each cell takes the mean of its 3 × 3 block, with nothing beyond the edge, times 0.9. Then 1 is added to each of the 3 × 3 cells of a place. Trail is kept in 32-bit numbers.

**The other rules.** *All at once*: all go first, then all smell the map of the step before, then all deposits are added. An agent may only enter a cell that was empty before the step, and the first in the shuffled order gets it. *Root*: a cell on which *k* agents arrive gets the root of *k*. *Anew elsewhere*: after the moves and deposits, to any cell. *Chance*: an agent draws one side by lot and compares it with the way ahead. The odds are the two smells, each to the third power. *Ceiling*: the three smells are cut off before they are compared.

**Measures.** To the road cells we add a disc of 4 cells' radius round each place and fill gaps of under 25 cells. Cells that touch, also at corners, belong together. Pieces without a place are dropped. *Length* is that of the roads thinned to one cell, for joined nets only. On drawn shortest trees it comes out at 0.99. *Loops* are closed holes, on average. The *way between two places* runs inside the roads, in 16 directions, averaged over all 66 pairs and all maps. The plain graphs are drawn 5 cells wide and measured in the same way, and the table gives their exact lengths. The Steiner tree comes from adding, again and again, the point that saves most, so it may not be the very shortest. *In common* is the share of each net's cells that lie within 5 cells of the other net, averaged both ways.

**Does it hang on our settings?** With 24 maps and 3,000 steps each we changed one setting at a time: sensors at 5 or 15 cells or 22.5 degrees, sensors and turns of 60, a fade of 3 or 30%, half steps, 6 or 20 places, 500, 1,000 or 4,000 agents, food from a hundredth to ten times. Jones's rules joined at least 22 maps in 13 of these 15 cases, all but 500 agents and the weakest food. B joined none in 14 of them, and 5 maps with the fast fade. Other ways to count a road (3 or 30 steps in 100, 30 or 300 steps watched, discs of 2 or 8 cells' radius) changed one figure: with the strictest, A joined 22 of 24 after 1,000 steps.

**A second program**, written anew in JavaScript with maps, random numbers and measures of its own, gave the same picture on 40 maps. A joined all after 1,000, 3,000 and 10,000 steps, and so did A in a fixed order and all at once (20 maps, up to 3,000 steps). B joined none. Chance joined 28 and 8% after 1,000 and 3,000 steps, against 28 and 11% in the first program, and the ceiling of one deposit 85 and 95%, against 86 and 90%. With sensors at 15 cells and 20 places, 14 of 30 maps were joined after 3,000 steps, against 28 of 60. A's loops were 4.8, 1.7 and 1.0. Its lengths were 1.67, 1.16 and 1.03, which is 5 to 7% lower, because this program takes half the outline of the roads as their length. Measured by outline, the nets of the first program come to 1.59, 1.13 and 1.01. The other rows, the larger map and the section on seeds rest on the first program alone.

**A third program** was written from this page's text alone, on other maps (24, up to 3,000 steps). A joined all, also all at once, with 4.5 and 1.7 loops after 1,000 and 3,000 steps. A without the limit and B joined none. The ceiling joined 24 maps at half a deposit and 23 at one. On 12 more maps up to 10,000 steps, half a deposit joined 11. The figure for ties comes from this program.

**What the model leaves out.** The land is flat, all places are alike, and we asked nobody how the nets look. We tried the ceiling with three numbers of agents and two sizes of map only.
