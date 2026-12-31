# Particle Life: creatures from a table of likes

Particle Life is a small simulation of coloured dots. A table says for each pair of colours how much one likes or avoids the other. Nothing else is planned. Fill the table with random numbers, and out come round cells with a skin, worms, and swarms that chase each other. Jeffrey Ventrella had the idea and called it Clusters. The short form that most people know comes from later versions by Code Parade, Tom Mohr and Hunar Ahmad ([Ventrella, Intro to Clusters](https://ventrella.com/Clusters/intro.html), [Mohr, About this project](https://particle-life.com/about/project.html)).

To somebody who builds a generator that sounds like a bargain: 36 random numbers, and a world of creatures that nobody drew. But what does the table decide? How many tables are duds? Does the same seed give the same creatures? The makers say little about this, and a paper of November 2026 notes that neither Clusters nor Particle Life has a peer-reviewed description ([Zhechev, 2026](https://arxiv.org/abs/2611.32844)). So we built a small model and counted. In short:

- **Movement comes from likes that aren't returned.** We drew 200 random tables in which the two colours of each pair feel the same for each other. All of them came to rest. Of 200 uneven tables, none did within 200 seconds ([our model](#what-does-the-table-do)).
- **The unevenness works like a slider.** With a tenth of it 32 of 40 worlds stood still. Turn it up, and first the cells stir, then they travel ([our model](#what-does-the-table-do)).
- **The table decides the kind, the start only the details.** With another start, 86 of 100 tables did the same sort of thing again. But two kinds of number in the computer give two different pictures after about a minute ([our model](#does-one-seed-give-one-world)).
- **The bill grows while it runs.** Dots gather, so each one has more and more neighbours to ask ([our model](#what-does-it-cost)).
- **We found no published game that uses it for its creatures or effects**, only sandboxes in which Particle Life itself is the toy ([below](#who-uses-it)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

**A note on evidence.** The makers' own pages, films and source code are marked Developer. We read the code and didn't run it. The numbers of the rule are those of Tom Mohr's app, version 1.3.1 of December 2025. *Our reading*, *our calculation* and *our model* mark [this page's own work](#how-our-numbers-were-made).

Related pages: [agents](../../general/agents.md), [simulation](../../general/simulation.md), and [behaviour](../../specific/behaviour/README.md) for flocks and shoals. [Physarum](../physarum/README.md) is another crowd of simple agents, and [Lenia](../lenia/README.md) a relative that works on a grid.

## At a glance

| | | Source |
| --- | --- | --- |
| Who and when | Jeffrey Ventrella, shown "around 2016" as Clusters. Code Parade 2018, Tom Mohr and Hunar Ahmad 2022 (Developer) | [Ventrella, Intro to Clusters](https://ventrella.com/Clusters/intro.html), [versions](#who-had-the-idea-and-when) |
| Generates | Moving groups of dots. In the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers) that's a game's bits: behaviour and effects (our sorting; Developer) | [Mohr, film of 2022](https://www.youtube.com/watch?v=p4YirERTVF0) |
| When | While it runs, step by step (Developer) | [Physics.java](https://github.com/tom-mohr/particle-life-app/blob/3ba0c4e0055971301e6a9c36073ebbe6b8c3eda4/src/main/java/com/particle_life/backend/Physics.java) |
| Seed | None in the versions of Ventrella, Code Parade and Mohr. Two web versions take one from the address (Developer: source code) | [particle_life.html](https://github.com/hunar4321/particle-life/blob/256278714c4f6a1ce900d24faafcc101769c54c2/particle_life.html), [lisyarus, simulator](https://lisyarus.github.io/webgpu/particle-life.html) |
| Approach | Constructive ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes)): a simulation of [agents](../../general/agents.md) with random settings. People pick what they like by eye (our reading; Developer) | [Ahmad, README](https://github.com/hunar4321/particle-life/blob/256278714c4f6a1ce900d24faafcc101769c54c2/README.md) |
| Licence of the code | MIT (Code Parade, Ahmad), GPL 3 (Mohr). We found no licence in Ventrella's download (Developer) | [Code Parade, LICENSE](https://github.com/HackerPoet/Particle-Life/blob/fe41df1776d483163bc32d2212997b1b97bd3ca7/LICENSE), [Mohr, LICENSE.md](https://github.com/tom-mohr/particle-life-app/blob/3ba0c4e0055971301e6a9c36073ebbe6b8c3eda4/LICENSE.md), [Ventrella, Clusters](https://ventrella.com/Clusters/) |

## Adopted references

- `8` [Intro to Clusters](https://ventrella.com/Clusters/intro.html) (Jeffrey Ventrella, 2024 and 2025; Developer): the idea from the first springs to six colours, with small moving examples, and the shape of the forces. **Start here.**
- `7` [The code behind Particle Life](https://www.youtube.com/watch?v=scvuli-zcRc) (Tom Mohr, 2023, video; Developer): the whole rule as a formula and as a short program, with friction, the time step and what goes wrong.
- `7` [Field Life: Particle Life as Interacting Chemical Fields](https://arxiv.org/abs/2611.32844) (Iliya Zhechev, 2026; Developer of a relative): the table on a grid instead of dots. The only source we found that draws random rules, counts how many pass a test, and tries even tables on purpose.
- `7` [Particle Life simulation in browser using WebGPU](https://lisyarus.github.io/blog/posts/particle-life-simulation-in-browser-using-webgpu.html) (lisyarus, 2025; Developer of a version): boxes on a graphics card, step by step.
- `6` [Automating the Search for Artificial Life with Foundation Models](https://arxiv.org/abs/2412.17799) (Akarsh Kumar and others, 2024; Developer of the search): finds tables from a few words, with a model that knows pictures and texts.
- `6` [Guiding Designs of Self-Organizing Swarms](https://arxiv.org/abs/1308.3400) (Hiroki Sayama, 2013; Developer of a relative): how people breed swarms by eye, and what helps them.

## One step, rule by rule

The numbers are the basic settings of Mohr's app 1.3.1. The *reach* is the distance beyond which a dot notices nobody. All rows are Developer: source code.

| Step | What happens | Source |
| --- | --- | --- |
| 1 | **Start.** 10,000 dots at rest, each with one of 6 colours by lot, scattered round the middle. The table has 6 × 6 numbers, each drawn evenly between −1 and 1 | [Physics.java](https://github.com/tom-mohr/particle-life-app/blob/3ba0c4e0055971301e6a9c36073ebbe6b8c3eda4/src/main/java/com/particle_life/backend/Physics.java), [PhysicsSettings.java](https://github.com/tom-mohr/particle-life-app/blob/3ba0c4e0055971301e6a9c36073ebbe6b8c3eda4/src/main/java/com/particle_life/backend/PhysicsSettings.java), [DefaultMatrix.java](https://github.com/tom-mohr/particle-life-app/blob/3ba0c4e0055971301e6a9c36073ebbe6b8c3eda4/src/main/java/com/particle_life/backend/DefaultMatrix.java), [AppSettings.java](https://github.com/tom-mohr/particle-life-app/blob/3ba0c4e0055971301e6a9c36073ebbe6b8c3eda4/src/main/java/com/particle_life/app/AppSettings.java) |
| 2 | **Look round.** Each dot finds the others within reach, 0.02 of the world's width | [Physics.java](https://github.com/tom-mohr/particle-life-app/blob/3ba0c4e0055971301e6a9c36073ebbe6b8c3eda4/src/main/java/com/particle_life/backend/Physics.java) |
| 3 | **Keep apart.** A neighbour nearer than 0.3 of the reach pushes, whatever its colour: with strength 1 at distance zero, falling to 0 at 0.3. This is the core that keeps dots from piling up on one point | [Main.java](https://github.com/tom-mohr/particle-life-app/blob/3ba0c4e0055971301e6a9c36073ebbe6b8c3eda4/src/main/java/com/particle_life/app/Main.java) |
| 4 | **Ask the table.** From 0.3 to 1 the table decides: the row is the dot's own colour, the column that of the neighbour. The pull grows from 0 at 0.3 to the full number at 0.65 and falls back to 0 at the edge of the reach. A negative number pushes | [Main.java](https://github.com/tom-mohr/particle-life-app/blob/3ba0c4e0055971301e6a9c36073ebbe6b8c3eda4/src/main/java/com/particle_life/app/Main.java) |
| 5 | **Brake and speed up.** The old speed is cut to 85% for each sixtieth of a second. Then the sum of all pushes and pulls is added | [Physics.java](https://github.com/tom-mohr/particle-life-app/blob/3ba0c4e0055971301e6a9c36073ebbe6b8c3eda4/src/main/java/com/particle_life/backend/Physics.java) |
| 6 | **Go.** When all dots have their new speeds, all move, by 0.02 seconds of time. Who leaves the square world on one side comes in on the other | [Physics.java](https://github.com/tom-mohr/particle-life-app/blob/3ba0c4e0055971301e6a9c36073ebbe6b8c3eda4/src/main/java/com/particle_life/backend/Physics.java), [PhysicsSettings.java](https://github.com/tom-mohr/particle-life-app/blob/3ba0c4e0055971301e6a9c36073ebbe6b8c3eda4/src/main/java/com/particle_life/backend/PhysicsSettings.java) |

Spread evenly, a dot has 12.6 others within reach, and one of them in its core. A single neighbour that pulls with full strength brings a dot to 0.11 reaches a second, so it needs nine seconds for one reach (our calculation).

**Why the friction?** If red chases green and green runs from red, the pair gets faster and faster, because nothing in the rule keeps count of energy. Friction takes the extra speed away. It also lets the dots settle, says Code Parade ([Code Parade, film](https://www.youtube.com/watch?v=Z_zmZ23grXE), [Mohr, film of 2023](https://www.youtube.com/watch?v=scvuli-zcRc)).

## How the versions differ

Mohr says that "the exact shape of the function is not really important", as long as there's a push for all near by and a part that follows the table ([Mohr, film of 2023](https://www.youtube.com/watch?v=scvuli-zcRc)). The code of five versions bears that out (Developer: source code).

| Version | Pull | Core | Speed kept in each step | Edge | Order | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Ventrella, code of December 2025 | Two ranges and two strengths for each pair, flat or fading. A kind may answer up to 5 steps late | Drawn for each pair | 60 to 90%, drawn for each kind | Walls | One dot after another | [Ventrella, Clusters](https://ventrella.com/Clusters/) (its download) |
| Code Parade, 2018 | A tent, or flat. Ranges drawn for each pair. A colour always repels itself | Drawn for each pair | 80 to 100%, by preset | Walls, or wraps | All speeds, then all moves | [Universe.cpp](https://github.com/HackerPoet/Particle-Life/blob/fe41df1776d483163bc32d2212997b1b97bd3ca7/Universe.cpp), [Main.cpp](https://github.com/HackerPoet/Particle-Life/blob/fe41df1776d483163bc32d2212997b1b97bd3ca7/Main.cpp) |
| Ahmad, C++, 2024 | The same at every distance within a range | None | 50%, after each pair of colours | Walls that push | 16 pairs of colours in turn, with a move after each | [ofApp.cpp](https://github.com/hunar4321/particle-life/blob/256278714c4f6a1ce900d24faafcc101769c54c2/particle_life/src/ofApp.cpp) |
| Mohr, 1.3.1, 2025 | A tent, one reach for all | 0.3 of the reach | 82% | Wraps, or walls | All speeds, then all moves | [Main.java](https://github.com/tom-mohr/particle-life-app/blob/3ba0c4e0055971301e6a9c36073ebbe6b8c3eda4/src/main/java/com/particle_life/app/Main.java), [Physics.java](https://github.com/tom-mohr/particle-life-app/blob/3ba0c4e0055971301e6a9c36073ebbe6b8c3eda4/src/main/java/com/particle_life/backend/Physics.java) |
| lisyarus, 2025 | Falls in a straight line, with a range for each pair | Drawn for each pair | Follows the frame time | Wraps, or walls | All speeds, then all moves | [lisyarus, 2025](https://lisyarus.github.io/blog/posts/particle-life-simulation-in-browser-using-webgpu.html), [lisyarus, simulator](https://lisyarus.github.io/webgpu/particle-life.html) |

So even the core can go. Ahmad left it out to save computing time, and the film shows cells, worms and "teleporting" blobs all the same ([Ahmad, README](https://github.com/hunar4321/particle-life/blob/256278714c4f6a1ce900d24faafcc101769c54c2/README.md), [Ahmad, film](https://www.youtube.com/watch?v=0Kx4Y9TVMGg)).

**A picture that looks alive proves little.** In Ahmad's public C++ code three of the sixteen numbers do nothing. What red feels for green, white and yellow is read from the slider for red and red (our reading of [ofApp.cpp](https://github.com/hunar4321/particle-life/blob/256278714c4f6a1ce900d24faafcc101769c54c2/particle_life/src/ofApp.cpp)). Whoever watches can't tell.

## Who had the idea, and when?

| When | What | Source |
| --- | --- | --- |
| 1990s | At the MIT Media Lab Ventrella makes a small simulation in which one can set how two particles attract and repel each other (Developer) | [Ventrella, Intro to Clusters](https://ventrella.com/Clusters/intro.html) |
| Around 2016 | Ventrella shows Clusters on social media. Mohr gives the year as 2017 (Developer) | [Ventrella, Intro to Clusters](https://ventrella.com/Clusters/intro.html), [Mohr, film of 2022](https://www.youtube.com/watch?v=p4YirERTVF0) |
| October 2018 | Code Parade publishes code called Particle Life. The film names Clusters as the inspiration. There was no source code to be had, "so I kind of just made everything up the way I wanted it" (Developer) | [Code Parade, first code](https://github.com/HackerPoet/Particle-Life/commit/c40be9f5d33e0690d6954a68e6652b8fe5a7ec33), [Code Parade, film](https://www.youtube.com/watch?v=Z_zmZ23grXE) |
| 2018 to 2022 | Mohr begins in 2018, says Ventrella. Code is public from February 2022, the film comes in December. Mohr names Ventrella as the inventor, and simpler rules and the first use of boxes as the own part (Developer) | [Ventrella, Intro to Clusters](https://ventrella.com/Clusters/intro.html), [Mohr, first code](https://github.com/tom-mohr/particle-life-app/commit/09d72b9545127db6d0f6b67669c80afe887b77d4), [Mohr, About this project](https://particle-life.com/about/project.html) |
| August 2022 | Ahmad, on the channel Brainxyz, writes the short version from scratch in a film. The text names Clusters, whose code Ahmad didn't have either (Developer) | [Ahmad, README](https://github.com/hunar4321/particle-life/blob/256278714c4f6a1ce900d24faafcc101769c54c2/README.md), [Ahmad, film](https://www.youtube.com/watch?v=0Kx4Y9TVMGg) |

So two of the best-known versions were rebuilt from the look alone. The oldest use of the name that we found is Code Parade's, and nobody tells who chose it. Mohr lists Code Parade and Ahmad as other versions, not as sources ([Mohr, Other implementations](https://particle-life.com/about/implementations.html)).

## What does the table do?

Ventrella calls it a broken law. By Newton's third law two things pull each other with the same strength. Here a green dot may love a yellow one that is afraid of green ([Ventrella, Intro to Clusters](https://ventrella.com/Clusters/intro.html)). What if one keeps the law? Zhechev tried it on the grid. With an even table seven travelling bodies all stopped within 150 steps. Particle Life does the same, Zhechev writes, and gives the reason: with an even table there's an energy that can only go down, with an uneven one there's none ([Zhechev, 2026](https://arxiv.org/abs/2611.32844)). We found no count for the dots, so here is ours. We ran Mohr's rules for 200 seconds of simulated time, which is 10,000 steps, with 1,600 dots.

| Table | At rest | Stirs in place | Travels | One clump | Middle speed, reaches a second | Source |
| --- | --- | --- | --- | --- | --- | --- |
| 200 even tables: each pair likes or avoids each other equally | **200** | 0 | 0 | 0 | 0.001 | [our model](#how-our-numbers-were-made) |
| 200 uneven tables, every number drawn alone | **0** | 48 | 125 | 27 | 0.18 | [our model](#how-our-numbers-were-made) |
| 40 of them, with the uneven part cut to a twentieth | 40 | 0 | 0 | 0 | 0.003 | [our model](#how-our-numbers-were-made) |
| cut to a tenth | 32 | 8 | 0 | 0 | 0.005 | [our model](#how-our-numbers-were-made) |
| cut to a quarter | 15 | 17 | 8 | 0 | 0.02 | [our model](#how-our-numbers-were-made) |
| cut to a half | 5 | 13 | 21 | 1 | 0.06 | [our model](#how-our-numbers-were-made) |
| the same 40, uncut | 0 | 9 | 27 | 4 | 0.21 | [our model](#how-our-numbers-were-made) |

*At rest* means a mean speed under a hundredth of a reach a second. *Travels* means that at least a tenth of the dots got farther than one reach in the last ten seconds. *One clump* means that more than half of all dots hang together. The rest *stirs in place*.

- **There's no overlap.** The quickest even table ended at 0.004 reaches a second, the slowest uneven one at 0.010 ([our model](#how-our-numbers-were-made)).
- **A slider for liveliness.** Split the table into its even part, the mean of what two colours feel for each other, and the rest. Multiply only the rest, and the even part stays as it was ([our model](#how-our-numbers-were-made)).
- **Even tables aren't useless.** They end as still pictures of round cells and striped worms. Of the twelve pictures in lisyarus's gallery seven are made with even tables ([lisyarus, 2025](https://lisyarus.github.io/blog/posts/particle-life-simulation-in-browser-using-webgpu.html), [our model](#how-our-numbers-were-made)).
- **It takes time.** After 60 seconds one of the 200 uneven tables had more than half of its dots in one clump, after 200 seconds 27. We let 30 of them run for 1,000 seconds, and none came to rest ([our model](#how-our-numbers-were-made)).

The demo makes a garden party of it, with four kinds of hat in place of six colours and 320 guests in place of 1,600 dots. Its counts are its own and come out much the same: with every like returned 199 of 200 tables stand still after two minutes and the last one after three, and as drawn 5 of 200 do. Later steps show the slider, other starts, twins that part, and the growing bill.

<div class="demo" data-demo="the-bowler-would-rather-not" data-step="4" data-steps="1-10" markdown>

[Interactive demo: the bowler would rather not, steps 1 to 10](../../demos/the-bowler-would-rather-not.html#step=4&steps=1-10)

</div>

**There are other ways to keep dots moving.** Particle Lenia has only one kind. Its dots needn't settle, because each lowers its own energy and not that of all ([Mordvintsev et al., 2022](https://google-research.github.io/self-organising-systems/particle-lenia/)). In the Primordial Particle System one kind runs at a fixed speed and turns by how many others are near ([Schmickl and Stefanec, 2015](https://arxiv.org/abs/1512.04478)). And Boids, the flocks of 1986, also see where their neighbours are heading ([Reynolds, Boids](https://www.red3d.com/cwr/boids/)).

## Can a program pick the good ones?

"Interesting" is "easier to say than to define", writes Ahmad, and adds that an automatic search would need such a definition ([Ahmad, README](https://github.com/hunar4321/particle-life/blob/256278714c4f6a1ce900d24faafcc101769c54c2/README.md)). Others tried:

- **Let people choose.** In Sayama's Swarm Chemistry, a relative without a table, a person picks one or two of a few swarms on the screen, and the program breeds the next ones from them ([Sayama, 2013](https://arxiv.org/abs/1308.3400)). Ventrella's code of 2025 has a similar mode, which the page doesn't show ([Ventrella, Clusters](https://ventrella.com/Clusters/), our reading of its download).
- **Measure the drift.** The same code holds a draft of a score, also switched off: how far floating markers have been carried from their start ([Ventrella, Clusters](https://ventrella.com/Clusters/), our reading of its download).
- **Three tests.** Does the picture still change, has it pieces larger than specks, and do they travel? Of Zhechev's 48 random rules 44 passed. The 120 published ones were picked by eye ([Zhechev, 2026](https://arxiv.org/abs/2611.32844)).
- **Ask a model that knows pictures.** Kumar and others give a few words, such as "a caterpillar", and search for a table whose picture fits. The caterpillar came only with 1,000 dots or more ([Kumar et al., 2024](https://arxiv.org/abs/2412.17799)).
- **Tune the dice instead of the table.** Code Parade's keys don't load finished tables. Each is a mix for drawing one: how many colours, how much liking on average, how much friction. The mixes have names such as Gliders or Small Clusters ([Main.cpp](https://github.com/HackerPoet/Particle-Life/blob/fe41df1776d483163bc32d2212997b1b97bd3ca7/Main.cpp)).

What does our count add? With six colours hardly a table is dead: in 152 of 200 at least a tenth of the dots were on the way. lisyarus, too, finds that "pretty much any random system" looks interesting ([lisyarus, 2025](https://lisyarus.github.io/blog/posts/particle-life-simulation-in-browser-using-webgpu.html)). So a filter has to look for sameness rather than for life (our reading).

- **Two cheap numbers sort them.** The share of dots that got farther than one reach in ten seconds, and the share in the largest clump. Which mix of the two looks best, we asked nobody ([our model](#how-our-numbers-were-made)).
- **The table alone doesn't tell.** How uneven it is says nothing about the speed in the end, once it is as uneven as a random one (rank correlation −0.04). The best of our simple sums was how much the colours like their own kind, with 0.33 ([our model](#how-our-numbers-were-made)).
- **A short run does.** We took the 50 tables with the most travellers after 60 seconds. All 50 still travelled after 200, and 46 were in the livelier half. After 20 seconds it's too early, with 37 of 50 ([our model](#how-our-numbers-were-made)).

## What else decides?

One change at a time, on the same 40 uneven tables. For another number of colours they're drawn in the same way.

| Setting | At rest | Stirs in place | Travels | One clump | Middle speed | Source |
| --- | --- | --- | --- | --- | --- | --- |
| *As above: 6 colours, 4 dots to a square one reach wide* | 0 | 9 | 27 | 4 | 0.21 | [our model](#how-our-numbers-were-made) |
| 2 colours | **25** | 10 | 2 | 3 | 0.004 | [our model](#how-our-numbers-were-made) |
| 3 colours | **13** | 17 | 4 | 6 | 0.02 | [our model](#how-our-numbers-were-made) |
| 12 colours | 0 | 2 | 35 | 3 | 0.38 | [our model](#how-our-numbers-were-made) |
| Half as many dots | 0 | 21 | 18 | 1 | 0.05 | [our model](#how-our-numbers-were-made) |
| Twice as many dots | 0 | 10 | 22 | 8 | 1.2 | [our model](#how-our-numbers-were-made) |
| More friction: 70% of the speed kept, not 85% | 3 | 17 | 20 | 0 | 0.04 | [our model](#how-our-numbers-were-made) |
| Less friction: 95% kept | 0 | 6 | 29 | 5 | 0.86 | [our model](#how-our-numbers-were-made) |
| Smaller core: 0.15 of the reach, not 0.3 | 1 | 13 | 25 | 1 | 0.14 | [our model](#how-our-numbers-were-made) |
| Larger core: 0.5 | 0 | 17 | 23 | 0 | 0.06 | [our model](#how-our-numbers-were-made) |

- **Few colours make duds.** Two colours have only one pair. Our two programs together drew 70 such tables. In 35 of them one colour liked the other and was avoided, and 21 of these kept moving. In the other 35 both liked or both avoided each other, and only 2 kept moving, where one liked at least twice as strongly. Six colours have 15 pairs, so there's nearly always a chase somewhere ([our model](#how-our-numbers-were-made)).
- **More colours, more bustle,** as lisyarus saw, too ([lisyarus, 2025](https://lisyarus.github.io/blog/posts/particle-life-simulation-in-browser-using-webgpu.html)).
- **Reach and number of dots are one knob.** What counts is how many neighbours a dot has. Twice the reach means four times as many (our calculation from [Physics.java](https://github.com/tom-mohr/particle-life-app/blob/3ba0c4e0055971301e6a9c36073ebbe6b8c3eda4/src/main/java/com/particle_life/backend/Physics.java)).
- **A single number can carry a creature.** Kumar and others moved the settings of their caterpillar one by one. The most important was what green and yellow feel for each other ([Kumar et al., 2024](https://arxiv.org/abs/2412.17799)).

## What does it cost?

Each dot must know who is near. Asking everybody costs the square of the number: 10,000 dots make 100 million questions in each step.

| Version | Dots | How it finds neighbours | Source |
| --- | --- | --- | --- |
| Ventrella, code of December 2025 | Up to 2,000 | Asks everybody | [Ventrella, Clusters](https://ventrella.com/Clusters/) (its download) |
| Code Parade, 2018 | 300 to 600, by preset | Asks everybody, ten steps for each picture | [Main.cpp](https://github.com/HackerPoet/Particle-Life/blob/fe41df1776d483163bc32d2212997b1b97bd3ca7/Main.cpp), [Universe.cpp](https://github.com/HackerPoet/Particle-Life/blob/fe41df1776d483163bc32d2212997b1b97bd3ca7/Universe.cpp) |
| Ahmad, C++, 2024 | 4,000 at the start, sliders up to 40,000 | Asks everybody, "the biggest bottleneck" | [ofApp.h](https://github.com/hunar4321/particle-life/blob/256278714c4f6a1ce900d24faafcc101769c54c2/particle_life/src/ofApp.h), [ofApp.cpp](https://github.com/hunar4321/particle-life/blob/256278714c4f6a1ce900d24faafcc101769c54c2/particle_life/src/ofApp.cpp), [Ahmad, README](https://github.com/hunar4321/particle-life/blob/256278714c4f6a1ce900d24faafcc101769c54c2/README.md) |
| Mohr, 1.3.1, 2025 | 10,000 at the start. The film of 2022 shows 100,000 "in real-time" | Boxes one reach wide, 12 threads | [Physics.java](https://github.com/tom-mohr/particle-life-app/blob/3ba0c4e0055971301e6a9c36073ebbe6b8c3eda4/src/main/java/com/particle_life/backend/Physics.java), [Mohr, film of 2022](https://www.youtube.com/watch?v=p4YirERTVF0) |
| lisyarus, 2025 | 4,096 in the first version on the processor. 65,536 at the start on the graphics card, slider up to about a million | Asked everybody at first, then boxes | [lisyarus, 2025](https://lisyarus.github.io/blog/posts/particle-life-simulation-in-browser-using-webgpu.html), [lisyarus, simulator](https://lisyarus.github.io/webgpu/particle-life.html) |

With boxes as wide as the reach, a dot asks only those in its own box and the eight around it. Mohr says that this matters more than a fast language or any other trick ([Mohr, film of 2023](https://www.youtube.com/watch?v=scvuli-zcRc)). The demo counts the questions for skaters on a frozen lake:

<div class="demo" data-demo="who-skates-next-to-whom" data-step="4" data-steps="2-5" markdown>

[Interactive demo: Who skates next to whom?, steps 2 to 5](../../demos/who-skates-next-to-whom.html#step=4&steps=2-5)

</div>

**But the saving melts away.** Spread evenly at Mohr's density, a dot asks 36 others. With even tables that stayed so. With uneven ones the middle table needed 122 after 200 seconds, and one table in ten more than 510, because the dots had gathered in a few boxes. In our small world of 1,600 dots the boxes saved a factor of 44 at the start, and for those tables 3 at the end ([our model](#how-our-numbers-were-made)).

## Does one seed give one world?

In Mohr's app the table and the places come from the computer's own dice, without a seed. A save holds every dot, the table and the settings ([DefaultMatrix.java](https://github.com/tom-mohr/particle-life-app/blob/3ba0c4e0055971301e6a9c36073ebbe6b8c3eda4/src/main/java/com/particle_life/backend/DefaultMatrix.java), [ParticlesIO.java](https://github.com/tom-mohr/particle-life-app/blob/3ba0c4e0055971301e6a9c36073ebbe6b8c3eda4/src/main/java/com/particle_life/app/io/ParticlesIO.java)). lisyarus's links carry a seed, but only the table comes from it. The places are drawn anew, and a step is as long as the last picture took, up to a fortieth of a second ([lisyarus, simulator](https://lisyarus.github.io/webgpu/particle-life.html)). In Ahmad's web version the seed gives table and places, but the world is as large as the browser's window ([particle_life.html](https://github.com/hunar4321/particle-life/blob/256278714c4f6a1ce900d24faafcc101769c54c2/particle_life.html)). So neither link brings back the same world for certain (our reading).

What if one does it right, with a seed and a fixed step? We ran 40 uneven tables twice, with one small difference. How many dots ended more than a tenth of a reach away from where they were in the first run? The numbers are for the middle one of the 40.

| Difference | After 40 seconds | After 80 | After 160 | Source |
| --- | --- | --- | --- | --- |
| Dots listed, and so their pulls added up, in another order | 0% | 0% | 72% | [our model](#how-our-numbers-were-made) |
| One dot starts a billionth of a reach farther right | 0% | 0% | 92% | [our model](#how-our-numbers-were-made) |
| Numbers with 7 digits instead of 16 | 4% | 88% | 100% | [our model](#how-our-numbers-were-made) |
| Steps half as long | 70% | 98% | 100% | [our model](#how-our-numbers-were-made) |

- **Threads needn't do harm.** In Mohr's app each thread writes only to its own dots, and nobody moves until all speeds are known. So it doesn't matter who finishes first (our reading of [Physics.java](https://github.com/tom-mohr/particle-life-app/blob/3ba0c4e0055971301e6a9c36073ebbe6b8c3eda4/src/main/java/com/particle_life/backend/Physics.java)). The order in which the pulls on one dot are added does matter, because each sum is rounded ([our model](#how-our-numbers-were-made)).
- **The frame time does.** The app has a box "Auto" that makes each step as long as the last one took, up to a twentieth of a second. It's off by default ([Main.java](https://github.com/tom-mohr/particle-life-app/blob/3ba0c4e0055971301e6a9c36073ebbe6b8c3eda4/src/main/java/com/particle_life/app/Main.java), [Loop.java](https://github.com/tom-mohr/particle-life-app/blob/3ba0c4e0055971301e6a9c36073ebbe6b8c3eda4/src/main/java/com/particle_life/backend/Loop.java)). Two runs then part at once (our reading).
- **The kind of picture stays.** We gave 100 tables another start. 86 of them fell into the same of our four classes, and the order of the tables by the share of dots in clumps was almost the same (rank correlation 0.97). Numbers with 7 digits changed no more than another start did ([our model](#how-our-numbers-were-made)).

## When the step is too long

Sometimes a tight clump starts to shake and shoots about. "It's just an artifact", says Mohr: in one step the dots jump right across the middle of their clump, and in the next one back ([Mohr, film of 2023](https://www.youtube.com/watch?v=scvuli-zcRc)). The danger grows with the force, and more force is the easiest way to see results sooner.

An even table shows whether the step is short enough, because it has to come to rest. We raised the force of Mohr's rule and kept the step of 0.02 seconds. With 30 times the force 29 of 30 even worlds came to rest. With 100 times 26 of 30 went on moving, and with 200 times all did, at 3.5 reaches a second. With 400 times the force and a step a tenth as long they calmed down again, to 0.007 ([our model](#how-our-numbers-were-made)).

## Who uses it?

- **Sandboxes that are sold as games.** *Artificial Life Simulator* (Cikoria Studio, 2024) lets players set the forces between up to eight colours, in 2D or 3D, and calls itself "heavily inspired" by Clusters and Boids ([Steam, Artificial Life Simulator](https://store.steampowered.com/app/2805670/)). In *Physics of life simulator* (QIPAWORLD, 2025) one chooses for each kind of ball whom it attracts and repels ([Steam, Physics of life simulator](https://store.steampowered.com/app/1872280/)). Both are the makers' own words.
- **Art.** In 2017 Ventrella and Leap Motion made a version for virtual reality in which hands stir the dots, later with Canton Becker the generated pictures *Circus of Life* ([Ventrella, Intro to Clusters](https://ventrella.com/Clusters/intro.html)). ciphrd took the idea down to imaginary atoms in *Atomic Clusters* ([ciphrd, 2020](https://ciphrd.com/articles/atomic-clusters-a-molecular-particle-based-simulation/)).
- **Teaching.** Ahmad wrote the short version "solely as an educational material for non-programmers", and Mohr's second film is a lesson in programming ([Ahmad, README](https://github.com/hunar4321/particle-life/blob/256278714c4f6a1ce900d24faafcc101769c54c2/README.md), [Mohr, film of 2023](https://www.youtube.com/watch?v=scvuli-zcRc)).

We searched for a published game whose creatures, enemies or effects come from such a table, and found none.

## What the sources don't say

- **How many random tables are worth keeping.** Zhechev counts it for the grid, with limits set by hand. For the dots we found no number but our own ([Zhechev, 2026](https://arxiv.org/abs/2611.32844)).
- **How to get one certain creature.** Kumar and others come nearest with their search by words. Nobody describes how to draw a creature first and then find its table ([Kumar et al., 2024](https://arxiv.org/abs/2412.17799)).

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| If a crowd should never settle, let some likes go unreturned. How much of that you allow is the slider for how lively it gets | [Behaviour](../../specific/behaviour/README.md): no rule yet | [Zhechev, 2026](https://arxiv.org/abs/2611.32844), [our model](#what-does-the-table-do) |
| Test a simulation with a case whose end you know. An even table must come to rest. If it doesn't, the step is too long, or the program doesn't read the table as you think | [Simulation](../../general/simulation.md): no rule yet; [`SIM-28`](../../general/simulation.md#SIM-28) drops something round on a grid for a similar reason | [Mohr, film of 2023](https://www.youtube.com/watch?v=scvuli-zcRc), [ofApp.cpp](https://github.com/hunar4321/particle-life/blob/256278714c4f6a1ce900d24faafcc101769c54c2/particle_life/src/ofApp.cpp), [our model](#when-the-step-is-too-long) |
| Count over many random tables how many rest, travel or end in one clump, and count again after each change of a setting | [`WALK-3`](../../general/agents.md#WALK-3), [`TAX-7`](../../general/taxonomy.md#TAX-7) | [Zhechev, 2026](https://arxiv.org/abs/2611.32844), [our model](#what-else-decides) |
| Sort out with a short run, choose from the rest by eye, and keep the chosen tables with all their settings | [`TAX-29`](../../general/taxonomy.md#TAX-29), [`TAX-5`](../../general/taxonomy.md#TAX-5), [`SBS-10`](../../general/search-based.md#SBS-10) | [Main.cpp](https://github.com/HackerPoet/Particle-Life/blob/fe41df1776d483163bc32d2212997b1b97bd3ca7/Main.cpp), [Ahmad, README](https://github.com/hunar4321/particle-life/blob/256278714c4f6a1ce900d24faafcc101769c54c2/README.md), [our model](#can-a-program-pick-the-good-ones) |
| If exactly this swarm must come back, save every dot. The seed is enough only where every computer adds in the same order and with the same kind of number | [`SEED-43`](../../general/randomness.md#SEED-43), [`SEED-9`](../../general/randomness.md#SEED-9) | [ParticlesIO.java](https://github.com/tom-mohr/particle-life-app/blob/3ba0c4e0055971301e6a9c36073ebbe6b8c3eda4/src/main/java/com/particle_life/app/io/ParticlesIO.java), [our model](#does-one-seed-give-one-world) |
| Don't tie the step to the frame rate, and work out all speeds before anybody moves | [`SIM-14`](../../general/simulation.md#SIM-14), [`SIM-1`](../../general/simulation.md#SIM-1) | [Loop.java](https://github.com/tom-mohr/particle-life-app/blob/3ba0c4e0055971301e6a9c36073ebbe6b8c3eda4/src/main/java/com/particle_life/backend/Loop.java), [our model](#does-one-seed-give-one-world) |
| Sort the dots into boxes, and measure the cost when they have gathered, not at the start | [`BHV-51`](../../specific/behaviour/README.md#BHV-51) for the boxes; measuring late: no rule yet | [Mohr, film of 2023](https://www.youtube.com/watch?v=scvuli-zcRc), [our model](#what-does-it-cost) |
| Let the world run before players see it. After 20 seconds none of our 200 uneven tables had more than 6% of its dots in one clump | [`SIM-15`](../../general/simulation.md#SIM-15) | [our model](#what-does-the-table-do) |

## Open-source implementations

- `7` [particle-life-app](https://github.com/tom-mohr/particle-life-app/blob/3ba0c4e0055971301e6a9c36073ebbe6b8c3eda4/README.md) (Tom Mohr, version 1.3.1 of December 2025, Java, GPL 3; Developer): boxes, threads, saves, and ready recipes for tables such as "chains" and "snakes".
- `6` [Ahmad, README](https://github.com/hunar4321/particle-life/blob/256278714c4f6a1ce900d24faafcc101769c54c2/README.md) of particle-life (code of August 2024, C++, JavaScript and Python, MIT; Developer): the shortest version, about 70 lines in the README, and a folder of saved models.
- `5` [Particle-Life](https://github.com/HackerPoet/Particle-Life/blob/fe41df1776d483163bc32d2212997b1b97bd3ca7/README.md) (Code Parade, 2018, C++, MIT; Developer): two short files, with ten mixes for drawing tables.
- `5` [ParticleLife.js](https://github.com/google/swissgl/blob/90ad5a7ebe81afcd7376e783683354dfedf64f3e/demo/ParticleLife.js) (Alexander Mordvintsev, in SwissGL, WebGL, Apache 2.0; Developer): the whole model in one shader, with a snake of 300 dots. It names Mohr's film as its inspiration.

## How our numbers were made

**The model.** Mohr's rule and numbers of version 1.3.1, written anew from the steps [above](#one-step-rule-by-rule), with all lengths in reaches. That's allowed, because the app multiplies each pull by the reach. We kept its 4 dots to a square one reach wide, but made the world 20 reaches wide instead of 50, so it has 1,600 dots. It wraps. The dots start at rest, drawn evenly over the whole world, not round the middle. Numbers have 16 digits, except where a row says 7.

**Tables.** Uneven: all 36 numbers drawn evenly between −1 and 1. Even: drawn in the same way, then the upper half replaced by a mirror of the lower, as in the app's own setting "symmetry".

**Measures.** All are taken over the last ten seconds of a run. *Speed* is the mean over all dots and steps. *Farther than one reach* counts the straight line from where a dot was ten seconds before. A *clump* is a chain of dots with gaps under 0.35 reaches, and it counts from 10 dots. *Questions* are the dots found in the nine boxes, the asking one included. The limits between our four classes are chosen by hand. For *7 digits* we used 32-bit numbers in the same program.

**Does it hang on the step?** We ran 30 tables of each sort again with steps a quarter as long. All even ones came to rest. Of the uneven ones 29 didn't. The last lay just under our limit, at 0.0095 reaches a second. The quickest even one had 0.003.

**A second program** was written anew in JavaScript, with tables, random numbers and measures of its own. After 200 seconds all of 40 even tables were at rest, at 0.003 reaches a second or less. Of 40 uneven ones none was: 15 stirred, 19 travelled and 6 had one clump. With two colours 22 of 30 came to rest. With twelve 29 of 30 travelled, and with half as many dots 14 stirred, 14 travelled and 2 had one clump. Then we gave its 30 tables with two colours to the first program, with other starts. 29 fell into the same class. The slider, the other settings, the long runs, the cost and the sections on seeds and steps rest on the first program alone.

**What the model leaves out.** We tried one rule, that of Mohr, in one small world, and changed one setting at a time. In a larger world it may take longer until half of all dots are in one clump. Nobody judged the pictures.
