# Lenia: soft creatures from one smooth rule

In Conway's Game of Life a cell is dead or alive, and looks at eight neighbours. Lenia makes all of that smooth. A cell holds any number from 0 to 1, looks at a wide ring around it, and changes a little at a time. In such a world small soft bodies turn up that glide, spin, pulse and hold their shape. Bert Wang-Chak Chan found the first one in 2015, named it *Orbium*, and has counted more than 400 kinds since ([Chan, Lenia](https://chakazul.github.io/lenia.html), [Chan, 2019](https://arxiv.org/abs/1812.05433)).

Nobody draws these creatures. They come out of a few numbers and a starting pattern. That's tempting for a game or a moving texture. But how often does a random start give anything? What does a creature bear? What happens when many share a world? And is it the same world on another computer? Where we found no answer, we counted. In short:

- **Nearly all random starts die or run over.** Of 4,800 starts on a map of the two main numbers, 24 left a creature. At Orbium's own numbers 57 of 1,000 did, and each time it was Orbium ([our model](#what-comes-out-of-random-starts)).
- **Orbium bears a lot of change, but hardly a bite.** It lives on coarse grids, with rough numbers and with other step sizes. But it always survived a hole only if that took less than 4% of its weight, and never one of more than 16% ([our model](#what-does-an-orbium-bear)).
- **A world with many creatures doesn't stay that way.** With 8 Orbium in a room, 16 of 40 worlds were overrun within 300 units of time ([our model](#many-creatures-in-one-world)). Some later versions keep the amount of matter fixed ([Plantec et al., 2023](https://arxiv.org/abs/2212.07906)).
- **Rounding sends creatures elsewhere, whole numbers don't.** With decimal numbers, another precision or another order of adding is enough to change where they go, and sometimes how a meeting ends. A version in whole numbers came out the same to the last cell in two programming languages, and Orbium lives in it ([our model](#does-one-seed-give-one-world)).
- **We found no published game that uses it** for creatures, levels or textures ([below](#who-uses-it)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

**A note on evidence.** The rule, the kinds and the names come from Chan's papers and code (Developer). Later versions come from the papers of their makers (Developer). *Our reading*, *our calculation*, *our count* and *our model* mark [this page's own work](#how-our-numbers-were-made). We read public code and didn't run it.

Related pages: [cellular automata](../../general/cellular-automata.md) and [simulation](../../general/simulation.md) cover the techniques in general, [search-based generation](../../general/search-based.md) the ways to look for creatures. Neighbours are [Physarum](../physarum/README.md), [Avida](../avida/README.md), [Evolved Virtual Creatures](../evolved-virtual-creatures/README.md) and [Particle Life](../particle-life/README.md), which gets cells and swarms from coloured dots.

## At a glance

| | | Source |
| --- | --- | --- |
| Who and when | Bert Wang-Chak Chan, Hong Kong. First creature in April 2015, film and paper in 2018, in the journal *Complex Systems* in 2019 (Developer) | [Chan, Lenia](https://chakazul.github.io/lenia.html), [Complex Systems 28(3)](https://www.complex-systems.com/abstracts/v28_i03_a01/) |
| Generates | Moving patterns on a grid: single creatures, or a restless web over the whole world. In the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers) that's nearest to game bits (our sorting; Developer) | [Chan, 2019](https://arxiv.org/abs/1812.05433) |
| When | While it runs (Developer) | [Chan, 2019](https://arxiv.org/abs/1812.05433) |
| Seed | The starting pattern and the numbers of the rule. The rule itself never draws lots (Developer) | [Chan, 2019](https://arxiv.org/abs/1812.05433) |
| Approach | A simulation, with a search round it: a person or a program throws out what dies or spreads, and picks from the rest (Developer) | [Chan, 2020](https://arxiv.org/abs/2005.03742) |
| Code | Chan's programs in Python, JavaScript and Matlab, MIT licence (Developer) | [Lenia, LICENSE.md](https://github.com/Chakazul/Lenia/blob/adfc542939266de7f4bb7ebb552e8499701ee107/LICENSE.md) |

## Adopted references

- `9` [Lenia: Biology of Artificial Life](https://arxiv.org/abs/1812.05433) (Bert Wang-Chak Chan, 2018, third version 2019; Developer): the rule with pseudocode, the search, the map of kinds. **Start here.**
- `8` [Flow Lenia](https://arxiv.org/abs/2212.07906) (Erwan Plantec and others, 2022, second version 2023; Developer): matter that moves but is never made, and several rules in one world.
- `7` [Lenia and Expanded Universe](https://arxiv.org/abs/2005.03742) (Chan, 2020; Developer): more dimensions, rings and layers, and creatures that divide.
- `7` [Towards Large-Scale Simulations of Open-Ended Evolution in Continuous Cellular Automata](https://arxiv.org/abs/2304.05639) (Chan, 2023; Developer): a large world whose rules spread and change.
- `7` [Discovering Sensorimotor Agency in Cellular Automata using Diversity Search](https://arxiv.org/abs/2402.10236) (Gautier Hamon and others, 2024; Developer): creatures that pass obstacles, compared with random finds and Chan's.
- `7` [Intrinsically Motivated Discovery of Diverse Patterns in Self-Organizing Systems](https://arxiv.org/abs/1908.06663) (Chris Reinke, Mayalen Etcheverry and Pierre-Yves Oudeyer, 2020; Developer): how a program looks for new patterns, with shares of dead, spread and living ones.
- `7` [Toward Artificial Open-Ended Evolution within Lenia using Quality-Diversity](https://arxiv.org/abs/2406.04235) (Maxence Faldor and Antoine Cully, 2024; Developer): a search that keeps many different creatures at once.
- `6` [Particle Lenia and the energy-based formulation](https://google-research.github.io/self-organising-systems/particle-lenia/) (Alexander Mordvintsev, Eyvind Niklasson and Ettore Randazzo, 2022; Developer): the same idea with particles, and short code.
- `6` [Step Size is a Consequential Parameter in Continuous Cellular Automata](https://arxiv.org/abs/2205.12728) (Q. Tyrell Davis and Josh Bongard, 2022; Analysis): why the step in time belongs to the rule, in two pages.
- `6` [SmoothLife](https://arxiv.org/abs/1111.1567) (Stephan Rafler, 2011; Developer): the forerunner, in four pages.
- `6` [Lenia, the maker's page](https://chakazul.github.io/lenia.html) (Chan; Developer): films, talks, demos and a timeline.
- `5` [Existence of Life in Lenia](https://arxiv.org/abs/2203.14390) (Craig Calcaterra and Axel Boldt, 2022; Analysis): the mathematics of ever smaller steps.

## One step, with Orbium's numbers

The numbers are those that Chan's list of creatures stores for *Orbium unicaudatus* ([animals.json](https://github.com/Chakazul/Lenia/blob/adfc542939266de7f4bb7ebb552e8499701ee107/Python/animals.json)).

| Step | What happens | Source |
| --- | --- | --- |
| 1 | **Start.** A grid whose edges join up, so that what leaves on the right comes back on the left. Each cell holds a number from 0, empty, to 1, full. Orbium's stored pattern has 20 × 20 cells (Developer) | [Chan, 2019](https://arxiv.org/abs/1812.05433), [animals.json](https://github.com/Chakazul/Lenia/blob/adfc542939266de7f4bb7ebb552e8499701ee107/Python/animals.json) |
| 2 | **Look around.** Each cell takes a weighted mean of the cells up to 13 away. The weights form a soft ring: nothing in the middle, most at half the distance, nothing at the rim. That's 516 cells (Developer; the count is our calculation) | [Chan, 2019](https://arxiv.org/abs/1812.05433), [LeniaF.py](https://github.com/Chakazul/Lenia/blob/adfc542939266de7f4bb7ebb552e8499701ee107/Python/LeniaF.py) |
| 3 | **Grow or shrink.** A bell-shaped curve turns the mean into a number from −1 to 1. It's 1 where the mean is 0.15, the *growth centre*. How fast it falls off to the sides is set by the *growth width*, 0.015. So a cell grows if its mean lies between about 0.132 and 0.168, and shrinks if there is less or more around it (Developer; the limits are our calculation) | [Chan, 2019](https://arxiv.org/abs/1812.05433) |
| 4 | **Take a small step.** A tenth of that number is added to the cell. Ten steps make one unit of time (Developer) | [Chan, 2019](https://arxiv.org/abs/1812.05433) |
| 5 | **Clip.** What is below 0 becomes 0, what is above 1 becomes 1. All cells change at once (Developer) | [Chan, 2019](https://arxiv.org/abs/1812.05433) |

That is all. With a ring one cell wide, whole steps, only 0 and 1, and a hard-edged curve, the same rule is the Game of Life ([Chan, 2019](https://arxiv.org/abs/1812.05433)). In our runs an Orbium is about 19 cells across, weighs as much as 74 full cells, and glides 6 cells in ten steps ([our model](#how-our-numbers-were-made)).

Stephan Rafler had reached a similar world in 2011, SmoothLife, with four numbers for birth and death. Chan calls the two "independent developments" ([Rafler, 2011](https://arxiv.org/abs/1111.1567), [Chan, 2019](https://arxiv.org/abs/1812.05433)).

## How were 400 kinds found?

Mostly by hand and eye. A program shows the world, and a person changes it and keeps what survives, stays stable, looks good or is new. Chan names four ways ([Chan, 2019](https://arxiv.org/abs/1812.05433)):

- **Random starts.** Patches of random cells, again and again, until something forms. Orbium turned up by itself like this ([Chan, 2019](https://arxiv.org/abs/1812.05433)).
- **Turning the numbers** under a living creature, until it dies or becomes something else ([Chan, 2019](https://arxiv.org/abs/1812.05433)).
- **A program that walks through the numbers** and records where a creature lives. It found new kinds only now and then ([Chan, 2019](https://arxiv.org/abs/1812.05433)).
- **Cutting and pasting** creatures, and turning the numbers until the result holds ([Chan, 2019](https://arxiv.org/abs/1812.05433)).

**What is a kind?** Two creatures are one species if one can be changed smoothly into the other by turning the numbers. Species form genera and 18 families, with two-part names as in biology: the first says what it looks like, the second what it does. Chan leaves open whether that can be done "objectively and systematically" ([Chan, 2019](https://arxiv.org/abs/1812.05433)). The list in the Python program holds 548 patterns under 453 names (our count in [animals.json](https://github.com/Chakazul/Lenia/blob/adfc542939266de7f4bb7ebb552e8499701ee107/Python/animals.json)).

Later teams let programs search:

| Search | What came out | Source |
| --- | --- | --- |
| Rules and starts at random, 50,000 tries, judged after 200 steps | About 36% dead, 55% spread over the world, 9% single bodies, standing ones included (Developer; read off a chart) | [Reinke et al., 2020](https://arxiv.org/abs/1908.06663), figure 5 |
| As many tries, but each changes an earlier find, the nearest to a goal that the program sets itself | About 34% single bodies (Developer; same chart) | [Reinke et al., 2020](https://arxiv.org/abs/1908.06663), figure 5 |
| Rules with many rings at random, 117,000 tries | 30 creatures that move. About 1% leave any single body, and most of these stand still (Developer) | [Hamon et al., 2024](https://arxiv.org/abs/2402.10236) |
| Goals ever farther away, behind obstacles, and small corrections worked out by calculus. About as many runs | 486 moving creatures among 1,600 kept rules (Developer) | [Hamon et al., 2024](https://arxiv.org/abs/2402.10236) |
| Quality-diversity: a store of 32,768 creatures that differ, bred from variants of one known creature | New ones still came in after a million tries (Developer) | [Faldor and Cully, 2024](https://arxiv.org/abs/2406.04235) |

How the start is drawn matters, too. A grid of random cells is white noise, and mostly ends in a pattern over the whole world. So Reinke and others let a small random network paint the start ([Reinke et al., 2020](https://arxiv.org/abs/1908.06663)).

## What comes out of random starts?

These searches changed everything at once. We kept Orbium's ring and changed only the two growth numbers. Each start is a patch of 4 to 40 soft discs in the middle of an empty world of 128 × 128 cells, and runs for 200 units of time. *Overrun* means that the pattern has closed round the world. A *creature* is a separate body that is still there at the end.

| Growth width, at a growth centre of 0.15 | Dies out | Overrun | Creature left | Does a ready-made Orbium live there? | Source |
| --- | --- | --- | --- | --- | --- |
| 0.012 | 99.5% | 0% | 0.5% | no, it dies | [our model](#how-our-numbers-were-made) |
| 0.014 | 98% | 0% | 2% | yes | [our model](#how-our-numbers-were-made) |
| **0.015**, Orbium's own | 91% | 3% | **6%** | yes | [our model](#how-our-numbers-were-made) |
| 0.016 | 81% | 12.5% | 6.5% | yes | [our model](#how-our-numbers-were-made) |
| 0.018 | 54% | 43% | 3% | yes | [our model](#how-our-numbers-were-made) |
| 0.020 | 19% | 77% | 4% | yes | [our model](#how-our-numbers-were-made) |
| 0.022 | 4.5% | 95% | 0.5% | 1 of 8, the others spread | [our model](#how-our-numbers-were-made) |

- **Life is a narrow strip between death and overgrowth.** On a coarse map of 48 pairs, centres from 0.10 to 0.35 and widths from 0.01 to 0.06, 2,447 of 4,800 starts died and 2,329 ran over. A higher centre needs a greater width: at 0.20, 0.25 and 0.30 the best that we tried were 0.026, 0.034 and 0.040, with 11, 4 and 8 creatures in 200 starts ([our model](#how-our-numbers-were-made)). Chan's far finer map shows the same: a "desert", a "chaotic forest", and between them a "river" with the creatures ([Chan, 2019](https://arxiv.org/abs/1812.05433), figure 9).
- **Here the numbers choose the creature, and the seed only decides whether it comes.** All 57 worlds that left something at Orbium's numbers held Orbium, by weight and speed ([our model](#how-our-numbers-were-made)). So for ten kinds look for ten rules, not ten seeds (our reading). Some rules do hold several kinds. One of 2020, the "Aquarium", has gliding, turning and standing ones ([Chan, 2020](https://arxiv.org/abs/2005.03742)).
- **The start should have the grain of the creature.** White noise in a patch gave 16 creatures in 1,000 tries, soft discs 57. White noise over the whole world gave none in 100: each time a restless web filled the world ([our model](#how-our-numbers-were-made)).
- **You can steer.** If a pattern spreads, raise the centre or lower the width. If it fades, do the opposite. Chan did so by hand with many creatures, but adds that it isn't guaranteed to work ([Chan, 2023](https://arxiv.org/abs/2304.05639)).

The demo asks the same questions in a smaller and coarser pond, in whole numbers. Its jellies come from its own random starts and are Orbium by weight and speed. Of 1,000 starts 49 left one there.

<div class="demo" data-demo="the-jelly-nobody-drew" data-step="1" data-steps="1-5" markdown>

[Interactive demo: the jelly nobody drew, steps 1 to 5](../../demos/the-jelly-nobody-drew.html#step=1&steps=1-5)

</div>

## What does an Orbium bear?

Chan finds the creatures "surprisingly resilient" ([Chan, 2019](https://arxiv.org/abs/1812.05433)). Hamon and others call Orbium "fragile" ([Hamon et al., 2024](https://arxiv.org/abs/2402.10236)). Both are right, for different kinds of trouble:

| Change | What an Orbium does | Source |
| --- | --- | --- |
| **Growth width** at a centre of 0.15 | Lived from 0.014 to 0.020 in all 8 headings. Below 0.0134 none did, above 0.020 up to 5 of 8, and the rest died or spread | [our model](#how-our-numbers-were-made) |
| **Coarser grid** | With a ring radius of 11 cells or more all lived, up to the 26 that we tried. With 8 to 10 cells 58 of 72 did, with 7 none. Chan names 12 as the limit for good likeness | [our model](#how-our-numbers-were-made), [Chan, 2019](https://arxiv.org/abs/1812.05433) |
| **Step in time** | Steps of 1/8 of a unit down to 1/320 are fine. With 1/5 it was 21 of 24, with 1/4 it was 16, with 1/3 none | [our model](#how-our-numbers-were-made) |
| **Rounding** each cell after each step | 10 levels between empty and full are enough. With 8 levels 6 of 8 lived. With 5 all froze, because a step of at most a tenth is then too small to reach the next level | [our model](#how-our-numbers-were-made) |
| **A bite**: a round hole anywhere in the body | Under 4% of the weight gone, all 135 lived. From 4 to 8% it was 110 of 128, from 8 to 12% 17 of 81, from 12 to 16% 3 of 51. Above that, none of 205 | [our model](#how-our-numbers-were-made) |
| **Meeting another Orbium** | Of 200 meetings, 27 left two apart, 30 one joined body, 104 a single Orbium and 36 nothing. Two began to run over, and one was unclear | [our model](#how-our-numbers-were-made) |

- **What changes everywhere at once does little harm within wide limits, a local wound does** (our reading). If creatures should be shot at or bump into walls, search for ones that can. Hamon and others did, with obstacles, and 261 of their 486 moving creatures scored above 0.95 of 1 in their test of surviving them ([Hamon et al., 2024](https://arxiv.org/abs/2402.10236)).
- **Most others do worse at meetings.** In the first Lenia only Orbium's family, one of 18, survives them. The others lose their shape and die ([Chan, 2020](https://arxiv.org/abs/2005.03742)).
- **The step belongs to the rule.** Orbium doesn't mind, others do. Davis and Bongard show a glider that lives only with steps between about 0.25 and 0.98, and vanishes with smaller ones, too. Another pattern, in a relative of Lenia, hops, meanders or corkscrews, depending on the step alone ([Davis and Bongard, 2022](https://arxiv.org/abs/2205.12728)). So don't tie the step to the frame rate (our reading).

Finer numbers aren't always better. In step 9 of the demo 10 levels are enough with steps of a tenth, but with 16 levels only 9 of 48 jellies lived. A tenth is then 1.6 levels, and a cell that drains loses 2. With steps of an eighth, exactly 2 of 16 levels, all 48 did. Steps 6 and 7 have the bite and the meetings, and step 8 a room full of jellies.

<div class="demo" data-demo="the-jelly-nobody-drew" data-step="9" data-steps="6-10" markdown>

[Interactive demo: the jelly nobody drew, steps 6 to 10](../../demos/the-jelly-nobody-drew.html#step=9&steps=6-10)

</div>

## Does one seed give one world?

The rule draws no lots, so one start should give one world. But computers round. We ran the same starts with numbers of about 7 and about 16 digits (single and double precision), and summed the ring cell by cell or by a Fourier transform, a shortcut that gives the same sum up to rounding.

| Start | What differs in the end | Source |
| --- | --- | --- |
| One Orbium, 3,000 steps, 24 runs | It always lives, but elsewhere. 7 digits against 16: the middle run is 0.3 ring radii off, the worst 5.3, on a way of about 144. Two ways to sum, both with 16 digits: 0.2 and 3.6 | [our model](#how-our-numbers-were-made) |
| 60 random starts, 2,000 steps | The same result each time: 51 died, 3 ran over, 6 left creatures | [our model](#how-our-numbers-were-made) |
| 60 meetings of two Orbium, 1,000 steps | With 7 digits, 6 to 10 of the 60 ended in another way than with 16. With 16 digits, all 60 ended alike | [our model](#how-our-numbers-were-made) |
| A web over the whole world | Cells differ by more than half after about 100 to 140 steps with 7 digits, and after 760 with 16 in two ways of summing | [our model](#how-our-numbers-were-made) |

- **What a start gives is fairly steady, where it goes isn't.** That's fine for a picture, but not for a shared world or a replay ([our model](#how-our-numbers-were-made)).
- **Whole numbers cure it.** We stored each cell as a whole number from 0 to 65,535, gave the ring whole weights, and read the growth from a table. Orbium lived for 10,000 steps. A program in C and one in JavaScript agreed in every cell, for one Orbium after 1,000 steps and for two after 3,000 ([our model](#how-our-numbers-were-made)). The price is the plain sum, without the Fourier shortcut.
- **Or keep the creature.** Chan's list stores patterns, not seeds, each cell as one of 256 levels ([animals.json](https://github.com/Chakazul/Lenia/blob/adfc542939266de7f4bb7ebb552e8499701ee107/Python/animals.json), [LeniaF.py](https://github.com/Chakazul/Lenia/blob/adfc542939266de7f4bb7ebb552e8499701ee107/Python/LeniaF.py)).

## What does it cost?

| World | Time for one step | Source |
| --- | --- | --- |
| 128 × 128 cells, ring radius 13, one processor core | 0.4 ms with a Fourier transform, 0.7 ms with the plain sum | [our model](#how-our-numbers-were-made) |
| 256 × 256 cells, the same | 1.6 and 2.9 ms | [our model](#how-our-numbers-were-made) |
| 512 × 512 cells, the same | 13 and 32 ms | [our model](#how-our-numbers-were-made) |
| 128 × 128 cells, Flow Lenia with 10 rings, on a Tesla T4 graphics card | 0.26 ms (Developer) | [Plantec et al., 2023](https://arxiv.org/abs/2212.07906) |

The plain sum grows with the area of the ring: with a radius of 26 it took four times as long. The Fourier transform doesn't care about the ring. In our programs it wins from a radius of about 10. It also joins the edges of the world by itself ([our model](#how-our-numbers-were-made), [Chan, 2019](https://arxiv.org/abs/1812.05433)).

## Many creatures in one world

In Lenia matter comes from nothing and goes into nothing, so a creature can blow up or fade. And two kinds can share a world only if the same numbers suit both: a glider and a spinner "exist in universes with different laws of physics" ([Mordvintsev et al., 2022](https://google-research.github.io/self-organising-systems/particle-lenia/)).

How soon does a room go wrong? We put Orbium at random places and headings into a world of 256 × 256 cells, nearly 20 ring radii wide, 40 worlds in each row. After 300 units of time, 3,000 steps, or 50 seconds at 60 steps a second:

| Orbium at the start | Worlds overrun, of 40 | Worlds empty | In the other worlds | Source |
| --- | --- | --- | --- | --- |
| 2 | 4 | 6 | 1 or 2 left | [our model](#how-our-numbers-were-made) |
| 4 | 9 | 1 | at most 3 left | [our model](#how-our-numbers-were-made) |
| 8 | 16 | 0 | at most 3 left | [our model](#how-our-numbers-were-made) |
| 16 | **36** | 0 | at most 3 left | [our model](#how-our-numbers-were-made) |
| 8, with a gardener who takes out every body heavier than 2.3 Orbium | **0** | 9 | at most 3 left | [our model](#how-our-numbers-were-made) |

- **One bad clump is enough.** In 65 of the 160 worlds without a gardener a clump grew into the restless web and swallowed the rest ([our model](#how-our-numbers-were-made)).
- **A gardener stops the web, not the dying.** Once in ten steps, find the bodies, weigh them and delete the heavy ones. But the first Lenia has no births, so somebody must also put new creatures in ([our model](#how-our-numbers-were-made), [Chan, 2020](https://arxiv.org/abs/2005.03742)).
- **With births it isn't solved, either.** Creatures that divide "occupy all available space sooner or later" ([Chan, 2020](https://arxiv.org/abs/2005.03742)). In 2023 Chan let the rule itself spread and change from place to place, and choked what grew too large, as if it ran out of air. In the end the worlds still came to "total extinction, or domination by expanding patterns" ([Chan, 2023](https://arxiv.org/abs/2304.05639)).

**Keeping the mass.** Flow Lenia reads the growth curve as a wish, not as an order. Matter flows to where the curve is higher, and away from where too much lies already. The total never changes. So creatures hardly ever blow up or fade, and nearly all random rules give single bodies. Each bit of matter can also carry its own rule with it, so that different kinds meet. The authors ran 144 creatures with different rules for 200,000 steps in a world of 1,024 × 1,024 cells. The price: many of the creatures stand still or creep ([Plantec et al., 2023](https://arxiv.org/abs/2212.07906)). Chan, one of the authors, also warns that a fixed mass "may limit the creativity" of the system ([Chan, 2023](https://arxiv.org/abs/2304.05639)). Particle Lenia has a fixed number of particles instead, drawn to places with the right crowd around them ([Mordvintsev et al., 2022](https://google-research.github.io/self-organising-systems/particle-lenia/)).

## Versions

| Year | What changed | Source |
| --- | --- | --- |
| 2011 | **SmoothLife**, the forerunner (Developer) | [Rafler, 2011](https://arxiv.org/abs/1111.1567) |
| 2015 to 2019 | **Lenia**: one layer, one ring or several inside each other (Developer) | [Chan, Lenia](https://chakazul.github.io/lenia.html), [Chan, 2019](https://arxiv.org/abs/1812.05433) |
| 2020 | **Expanded Universe**: 3 and 4 dimensions, several rings with curves of their own, several layers that act on each other. Creatures divide, shed parts and have a core and a skin (Developer) | [Chan, 2020](https://arxiv.org/abs/2005.03742) |
| 2021 | **Asymptotic Lenia**, by Takako Kawaguchi and others with Chan: the curve gives the value that a cell moves towards, so nothing needs clipping. We couldn't open their paper. By a later one, such creatures can't quite die (Analysis) | [Chan, Lenia](https://chakazul.github.io/lenia.html), [Calcaterra and Boldt, 2022](https://arxiv.org/abs/2203.14390) |
| 2022 | **Flow Lenia** and **Particle Lenia**: the mass is kept (Developer) | [Plantec et al., 2023](https://arxiv.org/abs/2212.07906), [Mordvintsev et al., 2022](https://google-research.github.io/self-organising-systems/particle-lenia/) |
| 2024 | New ways to search: creatures trained to pass obstacles, and **Leniabreeder** with quality-diversity (Developer) | [Hamon et al., 2024](https://arxiv.org/abs/2402.10236), [Faldor and Cully, 2024](https://arxiv.org/abs/2406.04235) |

## Who uses it?

- **Games: none that we found.** On 30 December 2026 the search of the Steam shop gave no result for "Lenia" or "SmoothLife". It may miss a game that names them only in its description. And we couldn't open itch.io, where small experiments may lie ([Steam, search for Lenia](https://store.steampowered.com/search/?term=Lenia), [Steam, search for SmoothLife](https://store.steampowered.com/search/?term=SmoothLife)).
- **Inside other games.** Researchers, Chan among them, used a three-dimensional relative of Lenia to grow objects from blocks in Minecraft, for a contest in 2021 ([Etcheverry et al., 2021](https://mayalene.github.io/evocraftsearch/), [Chan, Lenia](https://chakazul.github.io/lenia.html)). Chan also lists a room in VRChat, made by somebody else ([Chan, Lenia](https://chakazul.github.io/lenia.html)).
- **Art.** Chan names a module for "virtual creatures" on the website Artbreeder, a part in the film *Thoughts on Life* and one in the art project *Codex Virtualis* by the group Interspecifics. Lenia won a contest for virtual creatures in 2018 ([Chan, Lenia](https://chakazul.github.io/lenia.html)).

All else that we found is research. We found no source on Lenia for textures, or on what players think of such creatures.

## What the sources don't say

- **How much work the 400 kinds were.** Hamon and others wanted to compare, and write that the "total experimental budget is unknown" ([Hamon et al., 2024](https://arxiv.org/abs/2402.10236)).
- **How often a meeting ends well.** Chan lists seven outcomes, from bouncing off to blowing up, but no shares ([Chan, 2019](https://arxiv.org/abs/1812.05433)).

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Before you judge beauty, throw out what is dead or has spread, and stop such runs early. That's most of them | [`SBS-23`](../../general/search-based.md#SBS-23), [`TAX-29`](../../general/taxonomy.md#TAX-29) | [Chan, 2020](https://arxiv.org/abs/2005.03742), [our model](#what-comes-out-of-random-starts) |
| If a rule keeps giving the same creature, more seeds don't bring variety. Search over rules, and keep the best of each kind | [`SBS-6`](../../general/search-based.md#SBS-6) | [Faldor and Cully, 2024](https://arxiv.org/abs/2406.04235), [our model](#what-comes-out-of-random-starts) |
| Give a simulation a start with the grain of what should grow, in an empty world, not white noise everywhere | [Cellular automata](../../general/cellular-automata.md): no rule yet | [Reinke et al., 2020](https://arxiv.org/abs/1908.06663), [our model](#what-comes-out-of-random-starts) |
| Store the creature with its numbers, not the seed that led to it | [`SBS-10`](../../general/search-based.md#SBS-10) | [animals.json](https://github.com/Chakazul/Lenia/blob/adfc542939266de7f4bb7ebb552e8499701ee107/Python/animals.json), [our model](#does-one-seed-give-one-world) |
| If several computers must show the same living world, run it in whole numbers | [`SEED-9`](../../general/randomness.md#SEED-9) | [our model](#does-one-seed-give-one-world) |
| Keep the step in time fixed. Another step can be another creature | [`SIM-14`](../../general/simulation.md#SIM-14) | [Davis and Bongard, 2022](https://arxiv.org/abs/2205.12728) |
| If a rule makes matter from nothing, something will fill the world. Keep the total fixed, or weigh the bodies and take out the heavy ones | [`CA-10`](../../general/cellular-automata.md#CA-10), [`ECO-3`](../../specific/ecosystems-and-economies/README.md#ECO-3) | [Plantec et al., 2023](https://arxiv.org/abs/2212.07906), [our model](#many-creatures-in-one-world) |
| Test a creature by what will happen to it in the game, such as bites, walls and meetings, not only alone | [Search-based generation](../../general/search-based.md): no rule yet | [Hamon et al., 2024](https://arxiv.org/abs/2402.10236), [our model](#what-does-an-orbium-bear) |

## Open-source implementations

- `7` [Lenia](https://github.com/Chakazul/Lenia/blob/adfc542939266de7f4bb7ebb552e8499701ee107/Python/LeniaF.py) (Bert Chan, copy of March 2022, Python and JavaScript, MIT; Developer): the maker's program with its list of creatures.
- `6` [Leniabreeder](https://github.com/maxencefaldor/Leniabreeder/blob/2d7bd133548359782741598b3a4f026d69d792a9/README.md) (Maxence Faldor, 2024, Python with JAX, MIT; Developer): quality-diversity search for creatures.
- `6` [sensorimotor-lenia-search](https://github.com/flowersteam/sensorimotor-lenia-search/blob/f29a064f8bc18877269df56661a290fc29e485bb/README.md) (Gautier Hamon and others, Python, MIT; Developer): the search with obstacles.
- `5` [FlowLenia](https://github.com/erwanplantec/FlowLenia/blob/dce428c6b0c5079a06e5606fb7b5ac1fe1323bc5/README.md) (Erwan Plantec, Python with JAX; Developer): the version that keeps the mass. We found no licence file.
- `4` [lenia-godot](https://github.com/phmatray/lenia-godot/blob/4b579c5d7ac7cad04630899ff65d315df0b8b748/README.md) (phmatray, Godot 4 and C#, MIT; Developer of a version): Lenia inside a game engine, with brushes.

## Tutorials and further reading

- `7` [From Conway to Lenia](https://github.com/OpenLenia/Lenia-Tutorial/blob/2642cf995b90f4f37788aba440450098e36aa798/README.md) (OpenLenia, 2021, MIT; Developer): a notebook that turns the Game of Life into Lenia step by step, with a few lines of Python for each step.

## How our numbers were made

**The world.** Orbium's numbers as above, with the polynomial forms of ring and curve that Chan's file names for it. Unless the text says otherwise: 128 × 128 cells, joined edges, ring radius 13, ten steps to a unit of time, numbers of about 7 digits, sums by our own Fourier transform. We took Orbium's starting pattern from Chan's list (MIT licence, © 2018 Bert Chan) and don't print it. For other headings and sizes we turned or scaled it and gave it at least 20 units to settle, except in the tests of growth width, rounding, precision, meetings and rooms, where the turned pattern goes in as it is.

**Random starts.** 4 to 40 discs in a square of 39 × 39 cells, each with a radius of 0.3 to 1.2 ring radii and a height of up to 1, falling smoothly to the rim, added up and cut off at 1. White noise: 40 × 40 cells, or all, each from 0 to 1. At the end, cells above 0.1 count, and gaps of under a ring radius are closed. If the result closes round the world, it's overrun. A world with a mean of over 0.1 that closes round the world after 500 steps or later was stopped there. That changed nothing in 40 starts that we also ran to the end. The coarse map has 100 starts for each pair, the table 200, and 1,000 for Orbium's own numbers. The first 100 or 200 starts are the same for each pair.

**What an Orbium bears.** 8 headings for growth width, rounding and grids finer than 13 cells, 24 for coarse grids and coarse steps, 12 for steps of 1/10 to 1/160, 6 for 1/320, each for 200 units. Bites: 600 holes with radii of 0.05 to 0.5 ring radii, centred on a random cell of the body, then 100 units. Meetings: two Orbium start 2.5 ring radii from a common point, their ways cross at 45 to 180 degrees and pass it at up to 0.75 on either side. We look after 35 units.

**Rooms.** Starts at least 2.6 ring radii apart. A world counts as overrun when it weighs as much as about 70 Orbium. *Left* counts separate bodies of about one Orbium's weight; joined pairs are extra. The gardener weighs every ten steps and deletes bodies above 1.0 in Lenia's unit of mass. That also hits three Orbium that fly close together.

**Rounding and order.** The same starts ran in seven ways: with 16 digits and with 7, each by Fourier transform and by adding cell by cell forwards and backwards, and once more with 7 digits and other settings of the compiler. The *middle run* is the median. Two endings count as alike if both are of the same kind (dead, overrun, still, moving) with the same number of bodies. The web is from 6 runs. In whole numbers, the ring's weights are rounded to 65,536ths, and the table of growth has one entry for each 65,536th of the mean. Both programs worked these out for themselves and got the same. A game would better ship them as data (our reading).

**Costs.** The best of five runs of our own programs in C, on one core of a server processor at 2.3 GHz. A good library may be faster.

**A second program**, written anew in Python with double precision, a library's Fourier transform, and random numbers and measures of its own, gave the same picture. At Orbium's numbers 15 of 200 random starts left an Orbium (first program 57 of 1,000), at a width of 0.020 83 of 100 ran over (77%). Orbium lived at widths from 0.0136 to 0.020. Under 4% bitten off, 68 of 68 lived; from 4 to 8% 49 of 57, from 8 to 12% 9 of 31, from 12 to 16% 3 of 16, above that none of 64. Of 100 meetings, 38 left the weight of two, 48 of one and 14 nothing (first program 28, 52 and 18%). Of 20 rooms with 8 Orbium 7 were overrun (16 of 40). The other rows rest on the first program alone.

**What the model leaves out.** We tried one ring and one creature of the 400. Other starts or rings may give other shares. What we say about Flow Lenia is its authors' account.
