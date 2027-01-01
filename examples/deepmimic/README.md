# DeepMimic: a simulated body that learns a recorded move by practice

DeepMimic isn't a game but a method from research. A body of stiff parts stands in a physics program, and a recorded clip shows it a move, such as a backflip. The body practises for some 550 hours of its own time (our sum), and gets points for each moment in which it looks like the clip. What it ends up with isn't a recording. It steers its own joints, so it can be pushed, stumble and go on. Xue Bin Peng, Pieter Abbeel, Sergey Levine and Michiel van de Panne published it in 2018 ([Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717)).

In short:

- **Two rules of practice carry it.** Each try starts at a random moment of the clip, and ends when the body falls ([below](#two-rules-for-practice)).
- **The points can't tell a flip from a hop.** Without the random start, the body only hops backwards. It still gets 0.73 of 1, against 0.79 for the version that flips ([Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717)).
- **In our toy, a stricter end brought the flip, not the random start.** If a try ends as soon as the body strays from the clip, all runs learn to flip. If it ends only after a fall, none does ([below](#our-toy-what-makes-it-jump-over)). Whether the method of 2018 had such an end itself, its paper and a later one by its first author tell differently ([below](#two-rules-for-practice)).
- **One skill, one body, one training.** Another clip or body means days of practice again ([below](#what-it-costs-and-where-it-stops)).
- **We found no released game whose makers say that they used it.** Its successor taught the machines of [ARC Raiders](../arc-raiders/README.md) to walk ([below](#is-it-in-a-game)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

**Terms.** *Reinforcement learning* means learning by trying, with points for what works. A *try* is one stretch of practice (an episode in the papers). A *round* is one run through the clip. *Motion capture* is recorded movement of real people. A *network* here turns what the body feels into what its joints should do.

**A note on evidence.** "Developer" marks the authors' own paper, blog and code. We read the code of 27 November 2025 as text and didn't run it ([DeepMimic, README](https://github.com/xbpeng/DeepMimic/blob/1f915c52fcd4b95b5f5f15b759ae91bd81e9a801/README.md)). Most numbers of the paper come from a single training run for each skill, as it says itself ([Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717)). "Analysis" marks others who rebuilt or compared it. *Our sum*, *our reading* and *our toy* are this page's own.

Related pages: [Euphoria](../euphoria/README.md) moves falling bodies by behaviours that people wrote. [Evolved Virtual Creatures](../evolved-virtual-creatures/README.md) breeds movement without an example. [GT Sophy](../gt-sophy/README.md) shows how much work lies in the points.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Xue Bin Peng, Pieter Abbeel and Sergey Levine (University of California, Berkeley) and Michiel van de Panne (University of British Columbia). First version 8 April 2018, SIGGRAPH August 2018, code in October 2018 (Developer) | [Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717), [DeepMimic, README](https://github.com/xbpeng/DeepMimic/blob/1f915c52fcd4b95b5f5f15b759ae91bd81e9a801/README.md) |
| Generates | The movement of a simulated body ([game bits](../../general/taxonomy.md#what-is-generated-the-six-layers); our sorting; Developer) | [Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717) |
| When | Learned beforehand, in days. The finished network then decides 30 times a second (Developer) | [Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717) |
| Seed | Chance picks the start of each try and adds noise to each decision (Developer) | [Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717) |
| Approach | [Generate-and-test](../../general/taxonomy.md#how-a-generator-behaves-seven-axes) while it learns, and no test at all afterwards (our reading; Developer) | [Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717) |
| Licence | Code: MIT, which allows any use. The clips have terms of their own ([below](#where-the-clips-come-from)) (Developer) | [DeepMimic, LICENSE](https://github.com/xbpeng/DeepMimic/blob/1f915c52fcd4b95b5f5f15b759ae91bd81e9a801/LICENSE) |

## Adopted references

- `9` [DeepMimic: Example-Guided Deep Reinforcement Learning of Physics-Based Character Skills](https://arxiv.org/abs/1804.02717) (Xue Bin Peng, Pieter Abbeel, Sergey Levine and Michiel van de Panne, SIGGRAPH 2018; Developer): the whole method, with tests of its parts and a frank list of limits. **Start here.**
- `7` [Towards a Virtual Stuntman](https://bair.berkeley.edu/blog/2018/04/10/virtual-stuntman/) (Peng, April 2018; Developer): the same in short, with moving pictures of the hop.
- `7` [MimicKit: A Reinforcement Learning Framework for Motion Imitation and Control](https://arxiv.org/abs/2510.13794) (Peng, 2025; Developer): today's version of the method beside two of its successors.
- `7` [Learning and Exploring Motor Skills with Spacetime Bounds](https://arxiv.org/abs/2103.16807) (Li-Ke Ma, Zeshi Yang, Xin Tong, Baining Guo and KangKang Yin, 2021; Analysis): what happens if a try ends as soon as the body leaves a corridor around the clip.
- `7` [DReCon](https://theorangeduck.com/media/uploads/other_stuff/DReCon.pdf) (Kevin Bergamin, Simon Clavet, Daniel Holden and James Richard Forbes, 2019; Developer of a successor): researchers at Ubisoft make such a body follow a gamepad.
- `6` [Marathon Environments](https://arxiv.org/abs/1902.09097) (Joe Booth and Jackson Booth, 2019; Analysis): a rebuild in Unity, and two ways in which its backflip failed.

## How it works

The steps follow the paper. Steps 2 to 8 repeat.

| Step | What happens | Evidence | Source |
| --- | --- | --- | --- |
| 1 | **Take a clip.** It lasts 0.7 to 4.4 seconds in the paper's list, comes from motion capture or from an animator's key poses, and is fitted to the body by hand | Developer | [Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717) |
| 2 | **Put the body into the clip.** Each try begins at a random moment, with the pose and the speed that the clip has there. So a body that can't jump yet already meets the middle of a flip | Developer | [Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717) |
| 3 | **Feel.** The human body gets 197 numbers: where each of its 13 parts is, how it's turned and how it moves, seen from the pelvis, and a clock that runs from 0 to 1 along the clip. The pose that the clip wants isn't among them (our reading) | Developer | [Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717) |
| 4 | **Decide,** 30 times a second. A network of two layers, with 1,024 and 512 units, gives 36 numbers: the angle that each joint should aim for. During practice, noise is added | Developer | [Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717) |
| 5 | **Push.** At each joint a motor like a [spring with a damper](../../specific/animation/README.md#ANIM-13) pulls towards that angle. The physics program Bullet works out what comes of it, 1,200 times a second. People set the strength of each spring | Developer | [Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717) |
| 6 | **Give points.** At most 1 for each decision: 65% for the angles of the joints, 10% for their speed, 15% for the places of hands and feet, 10% for the body's centre of mass. Each part sinks quickly as the error grows | Developer | [Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717) |
| 7 | **End the try** when a part such as the head or the torso touches the ground. The rest of the try is worth nothing. Without a fall it ends after a fixed time | Developer | [Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717) |
| 8 | **Learn.** After every 4,096 decisions, those that led to more points than expected become more likely. The method is called PPO, and a second network learns what to expect | Developer | [Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717) |

What came before? Networks that learned to walk for points alone moved oddly. Controllers written by hand needed somebody's insight for each new skill. An older system, SAMCON, could do acrobatics from clips, but the authors call it complex. The parts of their own "have been known for some time", they write, and only the combination is new ([Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717)).

**Why not just play the clip?** We found nothing about it in the paper, so the demo tries it with a flat ostrich of our own, with weight and a spring in each of six joints. Springs that pull towards the poses of a recorded walk let it fall after 0.8 seconds, although its joints are only 3° off on average. A small network that looks 30 times a second walks. It doesn't ask for the angles of the recording: its requests are 12° off on average, and the body then comes within 2°. Steps 4 to 6 follow the table above, in small and with a simpler way of training. The experiments and all counts are ours.

<div class="demo" data-demo="the-recording-that-falls-over" data-step="1" data-steps="1-8" markdown>

[Interactive demo: The recording that falls over, steps 1 to 8](../../demos/the-recording-that-falls-over.html#step=1&steps=1-8)

</div>

**The public code does it a little differently,** and did so from its first version in October 2018 (our reading):

- **There are five kinds of points.** The fifth is for the pelvis: where it is, how it's turned and how it moves. The shares are 50% angles, 5% speed, 15% hands and feet, 20% pelvis and 10% centre of mass ([SceneImitate.cpp](https://github.com/xbpeng/DeepMimic/blob/1f915c52fcd4b95b5f5f15b759ae91bd81e9a801/DeepMimicCore/scenes/SceneImitate.cpp)).
- **The tries grow.** At first a try lasts half a second at most. The limit rises to 20 seconds over the first 32 million decisions, very slowly in the beginning: after 8 million it's still below 0.6 seconds ([backflip settings](https://github.com/xbpeng/DeepMimic/blob/1f915c52fcd4b95b5f5f15b759ae91bd81e9a801/args/train_humanoid3d_backflip_args.txt), [RLSceneSimChar.cpp](https://github.com/xbpeng/DeepMimic/blob/1f915c52fcd4b95b5f5f15b759ae91bd81e9a801/DeepMimicCore/scenes/RLSceneSimChar.cpp)). We found no word of it in the paper. Others speak of tries that are "heuristically scheduled to run longer and longer" ([Ma et al., 2021](https://arxiv.org/abs/2103.16807)).
- **It has a switch for a stricter end.** When it's on, a try also ends if the pelvis is turned more than 90 degrees away from the clip. It's off by default, and off in the settings for the backflip and the cartwheel, the only two that name it ([SceneImitate.cpp](https://github.com/xbpeng/DeepMimic/blob/1f915c52fcd4b95b5f5f15b759ae91bd81e9a801/DeepMimicCore/scenes/SceneImitate.cpp), [backflip settings](https://github.com/xbpeng/DeepMimic/blob/1f915c52fcd4b95b5f5f15b759ae91bd81e9a801/args/train_humanoid3d_backflip_args.txt)).

## Two rules for practice

The authors call the random start and the end after a fall "critical for achieving highly dynamic skills". They left each out in turn. All versions were then judged from the start of the clip and without an early end. The best value is 1 ([Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717)):

| Version | Backflip | Sideflip | Spinkick | Walk | Source |
| --- | --- | --- | --- | --- | --- |
| Both rules | 0.791 | 0.823 | 0.848 | 0.980 | [Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717), table 5 |
| No random start | 0.730 | 0.717 | 0.858 | 0.981 | [Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717), table 5 |
| No end after a fall | 0.379 | 0.355 | 0.358 | 0.974 | [Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717), table 5 |

- **Without the end after a fall,** the body falls and then "mimes the motions as it lies on the ground" ([Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717)). The numbers show it at once.
- **Without the random start, the numbers hide the fault.** The spinkick even comes out a little higher. Only somebody who looks sees that the backflip has become "a small backwards hop while remaining upright" ([Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717)). Such a body has the right pose at the beginning and at the end, and loses points only in between.
- **A walk needs neither rule.** Leaving out both at once isn't reported ([Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717)).
- **What ends a try? The sources disagree.** The paper of 2018 names contact with the ground and the end of time, and nothing else ([Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717)). In 2025 Peng writes that the same method used "pose error termination", which ends a try if the pose "deviates significantly from the reference", and that this tends to give better and more even results ([Peng, MimicKit, 2025](https://arxiv.org/abs/2510.13794)). We can't tell which of the two holds for the table above.

A second paper by three of the four, with two others, tested the start again on clips taken from videos. There, a backflip learned from a fixed start got only 0.086, against 0.602 with random starts ([Peng et al., SFV, 2018](https://arxiv.org/abs/1810.03599)). So the same change costs less than a tenth of the points in one paper and most of them in the other. We found no explanation.

The authors' reason for the random start: a flip pays only after a good landing. "If the policy cannot land successfully, jumping will actually result in worse returns" ([Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717)). The trick works in other fields, too. A program that learned the game Montezuma's Revenge began its tries near the end of a person's recording, and moved back step by step ([Salimans and Chen, 2018](https://arxiv.org/abs/1812.03381)).

## Our toy: what makes it jump over?

What gets a body over the hop? We built the smallest one that can do a flip: a weight on a leg, with one motor to bend the leg and one to lean the body. If nobody steers, it topples. It learns from clips of two seconds that it's able to follow, by the method of the paper in small ([details](#how-our-numbers-were-made)). One judge adds up the points. The other counts full turns that end on the feet.

| A try starts | A try ends early | Points | Learned the flip | After how many decisions | Source |
| --- | --- | --- | --- | --- | --- |
| At a random moment | Never | 0.78 | 0 of 20 runs | | [our toy](#how-our-numbers-were-made) |
| At a random moment | After a fall, as in the paper | 0.79 | 0 of 20 | | [our toy](#how-our-numbers-were-made), after [Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717) |
| At a random moment | After a fall or off the clip | 0.97 | **20 of 20** | 350,000 (300,000 to 525,000) | [our toy](#how-our-numbers-were-made), after [Ma et al., 2021](https://arxiv.org/abs/2103.16807) |
| At the beginning | Never | 0.79 | 0 of 20 | | [our toy](#how-our-numbers-were-made) |
| At the beginning | After a fall | 0.79 | 0 of 20 | | [our toy](#how-our-numbers-were-made), after [Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717) |
| At the beginning | After a fall or off the clip | 0.97 | **20 of 20** | 350,000 (250,000 to 525,000) | [our toy](#how-our-numbers-were-made), after [Ma et al., 2021](https://arxiv.org/abs/2103.16807) |

All 80 failures are the paper's hop: up and down again, upright. *Off the clip* means that the lean is wrong by more than 1 radian (57 degrees), or the height by more than half a metre. We call that the strict end. A program knows both at every moment, because it gives the points.

- **The hop is a comfortable place.** Just standing there already gets 0.55, and the clip with the turning taken out 0.77. The way from there to the flip leads through half turns that end in a fall ([our toy](#how-our-numbers-were-made)).
- **The random start taught the second half of the flip, and nothing used it.** We put the finished bodies into the clip at every other moment. After random starts and an end after a fall, 17 of 20 finish the flip if they join in just before take-off or later. After fixed starts that takes half a second more. From the beginning they all hop ([our toy](#how-our-numbers-were-made)).
- **The paper found more.** There, a random start and an end after a fall were enough for a backflip ([Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717)). We changed one thing after another and didn't find the cause (next table). Our body is far simpler, and practised less. But perhaps there's no contradiction: if the authors also ended tries on a wrong pose, as Peng wrote in 2025, paper and toy agree ([Peng, MimicKit, 2025](https://arxiv.org/abs/2510.13794)).
- **For easy clips the rules don't matter.** A sway and a plain hop were learned in all 120 runs, after about 120,000 decisions ([our toy](#how-our-numbers-were-made)).

The demo asks the same question with a still smaller body: a jerboa with four numbers in place of a network, which practises in the browser. It comes out the same. Without the strict end none of 800 learns the flip, with it all 400 do. The demo also shows the valley between the hop and the flip, and one more way out that we didn't try here: starts that begin near the end of the clip and move back.

<div class="demo" data-demo="the-hop-that-was-good-enough" data-step="5" data-steps="1-10" markdown>

[Interactive demo: the hop that was good enough, steps 1 to 10](../../demos/the-hop-that-was-good-enough.html#step=5&steps=1-10)

</div>

**Which other cures work?** We changed one thing at a time, and kept the random start and the end after a fall:

| Change | Learned the flip | Source |
| --- | --- | --- |
| Four times the practice, also with steps of learning a fifth as large | 0 of 13 | [our toy](#how-our-numbers-were-made) |
| A body that survives a landing nearly on its side | 0 of 24 | [our toy](#how-our-numbers-were-made) |
| Half the noise, or twice as much | 0 of 24 | [our toy](#how-our-numbers-were-made) |
| Later points count for more | 0 of 12 | [our toy](#how-our-numbers-were-made) |
| Tries that grow from half a second to 8, as in the public code, or last half a second or one second all along | 0 of 30 | [our toy](#how-our-numbers-were-made), after [RLSceneSimChar.cpp](https://github.com/xbpeng/DeepMimic/blob/1f915c52fcd4b95b5f5f15b759ae91bd81e9a801/DeepMimicCore/scenes/RLSceneSimChar.cpp) |
| No start before the push from the ground | 0 of 10 | [our toy](#how-our-numbers-were-made) |
| Extra points for the right turning momentum | 0 of 22 | [our toy](#how-our-numbers-were-made), after [Booth and Ivanov, 2020](https://arxiv.org/abs/2006.07508) |
| End when a decision gets fewer than 0.3 points | **11 of 12** | [our toy](#how-our-numbers-were-made), after [Booth and Ivanov, 2020](https://arxiv.org/abs/2006.07508), [Babadi et al., 2019](https://arxiv.org/abs/1907.11842) |
| End off the clip by 0.5, 1 or 2 radians (0.25, 0.5 or 1 metre) | **11 of 12, 20 of 20, 12 of 12** | [our toy](#how-our-numbers-were-made), after [Ma et al., 2021](https://arxiv.org/abs/2103.16807) |
| End off the clip by 3 radians (1.5 metres) | 0 of 12 | [our toy](#how-our-numbers-were-made), after [Ma et al., 2021](https://arxiv.org/abs/2103.16807) |

- **Only an end that rules out the hop worked,** whether it's written by the pose or by the points. Booth and Ivanov thank the turning momentum for their backflip. But they also ended tries at few points ([Booth and Ivanov, 2020](https://arxiv.org/abs/2006.07508)), and in our toy that part did the work alone.
- **A limit that's too wide can make the body timid.** At 3 radians with a fixed start, 8 of 12 bodies no longer left the ground ([our toy](#how-our-numbers-were-made)). The rebuild in Unity met something similar ([Booth and Booth, 2019](https://arxiv.org/abs/1902.09097)).
- **The strict end needs noise, and here the judges disagree.** With half the noise it got fewer points than the end after a fall (0.54 against 0.76 in the middle), but 6 of 12 flips against none. With a quarter of the noise nobody flipped. With twice as much all did, and sooner ([our toy](#how-our-numbers-were-made)).
- **A drawn flip works, too.** We kept eight poses of the clip and joined them by straight lines, which no body can follow exactly. With the strict end, 12 of 12 runs learned it with random starts, and 10 of 12 from the beginning, for at most 0.89 points ([our toy](#how-our-numbers-were-made)).

**Does it matter where the hard part lies?** We put the flip before or after a sway, in clips of 4 and 8 seconds, with the strict end. All 96 runs learned it, from the beginning about as fast as with random starts. But after fixed starts, 7 of 48 bodies added small hops where the clip only sways. After random starts none did.

### Does noise make it firm?

The authors suspect so. We trained the sway with a quarter of the usual noise, half of it, all of it and twice as much, 12 runs each. Then we shoved each body forwards and backwards, harder and harder until it fell. All four groups stood the same on average: a shove that sets a standing body moving at 3.1 metres a second. A body with a weaker foot stood 1.2, again whatever the noise.

So in our toy the motors decide, not the noise. Both bodies came close to what simply bracing can hold (94% and 85%). Shoves during practice changed nothing for the sway either, and helped the flip a little (2.2 in place of 2.0). A body with arms and steps has more ways to save itself, so theirs may differ.

## From one clip to a character

**A goal on top.** The body also gets a direction to walk in or a target to hit. In all tests, 70% of the points are for the clip and 30% for the goal ([Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717)). Each half alone goes wrong:

| Trained for | Kick hits the target | Ball hits the target | What it looks like | Source |
| --- | --- | --- | --- | --- |
| Clip and goal | 99% | 75% | Like the clip, bent towards the goal | [Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717), table 4 |
| Clip only | 19% | 5% | Like the clip | [Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717), table 4 |
| Goal only | 55% | 93% | Instead of throwing the ball, it runs to the target with it | [Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717), table 4, figure 8 |

The researchers behind a later system at Ubisoft expect such goals to "invariably compete with tracking", and put the goal into the clip instead ([Ubisoft La Forge, DReCon, 2019](https://www.ubisoft.com/en-us/studio/laforge/news/VjEIwquaIyEZZSw5RZI0V/drecon-datadriven-responsive-control-of-physicsbased-characters)).

**Several clips.** The paper tries three ways:

- **Points for the clip that fits best** at each moment. Five clips of walking and turning became one walk that can be steered. The clips should be alike, or only some of them may be learned ([Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717)).
- **A switch for the player.** One network learns four flips, or four jumps, and a number tells it which one to do now ([Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717)).
- **A network for each skill.** Each has also learned to forecast its own points. At the end of a round, the skills with the best forecast for the present pose are the likeliest to come next. When the body fell, this picked the right way to get up ([Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717)).

**Other bodies.** For a robot of 169.8 kg the authors copied the angles of the joints from the human body of 45 kg, and trained anew. The human's networks, put into the robot, had got 0.01 of 1. A T-Rex and a dragon learned to walk from clips that an artist had drawn, because nobody can record them ([Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717)). The blog adds a lion ([Peng, BAIR blog, 2018](https://bair.berkeley.edu/blog/2018/04/10/virtual-stuntman/)).

**Other ground.** With a map of heights as a further input, one clip of a straight run became a run over gaps, steps and walls. A robot learned to climb stairs from a clip on flat ground, with "an awkward gait" ([Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717)).

### Where the clips come from

The authors took them from two public collections, of Carnegie Mellon University and Simon Fraser University, and thank two researchers and the company Ziva Dynamics for more ([Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717)). For a game, their terms matter:

- **The Simon Fraser collection is free for research,** but "cannot be used for commercial products or resale, unfortunately" ([SFU Motion Capture Database](https://mocap.cs.sfu.ca/)).
- **The public code brings clips by Sony Interactive Entertainment along,** since 2021 and for a later method. Their licence bars commercial use, too ([licence of the Sony clips](https://github.com/xbpeng/DeepMimic/blob/1f915c52fcd4b95b5f5f15b759ae91bd81e9a801/data/motions/sie/LICENSE)).
- **Which clip comes from which collection** we didn't find in the paper or the README ([DeepMimic, README](https://github.com/xbpeng/DeepMimic/blob/1f915c52fcd4b95b5f5f15b759ae91bd81e9a801/README.md)).

**Does a drawn clip do as well?** The two that the paper shows walk (0.979 and 0.990 of 1). It shows no drawn flip. Others gave the method a jog drawn from a few poses, and it couldn't reproduce it. Who is paid for likeness, they argue, has to copy the faults as well ([Ma et al., 2021](https://arxiv.org/abs/2103.16807)).

## What it costs, and where it stops

| Question | Answer | Evidence | Source |
| --- | --- | --- | --- |
| How much practice? | About 60 million decisions for a skill. That's 23 days and nights of the body's time (our sum). The 24 human skills took from 41 to 191 million | Developer | [Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717) |
| How long on a computer? | About two days on a machine with 8 cores, without a graphics card. The README says about a day with 16 processes | Developer | [Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717), [DeepMimic, README](https://github.com/xbpeng/DeepMimic/blob/1f915c52fcd4b95b5f5f15b759ae91bd81e9a801/README.md) |
| How hard may one push? | For 0.2 seconds at the pelvis: 240 newtons from behind while walking, 720 while running, 440 in a backflip, but from the side only 100. That changes the speed of a body of 45 kg by 1.1, 3.2, 2.0 and 0.4 m/s (our sum) | Developer | [Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717), table 6 |
| Were pushes practised? | No. The authors "suspect" that the noise in practice made the bodies so firm. [Our toy](#does-noise-make-it-firm) doesn't bear it out | Developer | [Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717) |

The authors name these limits: the clock runs evenly, so the body can't slow down to recover. Large collections of clips are untested. The strength of the springs takes insight for each new body. Learning takes days for each skill. And the measure of likeness is made by hand, "with some care" ([Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717)).

## What others found when they rebuilt it

| Who | What they found | Source |
| --- | --- | --- |
| Joe Booth and Jackson Booth, 2019, in Unity | One backflip stopped half-way, too low to land on its feet. So they also ended a try when the body was too far from the clip. Another body broke off the flip, landed on arms and legs and stood up, which avoids an early end. The flip came with a newer version of Unity's physics, after 50 million steps | [Booth and Booth, 2019](https://arxiv.org/abs/1902.09097) |
| Joe Booth and Vladimir Ivanov, 2020, in Unity | The same hop as in the paper: "It would make a jump and lift its leg only." They did without random starts. The body got points for spinning as much as the clip. Their tries, too, end when the points sink too low | [Booth and Ivanov, 2020](https://arxiv.org/abs/2006.07508) |
| Li-Ke Ma and others, 2021 | A corridor around the clip, and no points for likeness at all. Easy moves such as walking took a sixth of the practice, jump and backflip more than before. A break dance with two full turns came only with the corridor. Random starts, they write, don't work well for hard skills or poor clips | [Ma et al., 2021](https://arxiv.org/abs/2103.16807) |

## What came later

| Work | What it changed | Source |
| --- | --- | --- |
| SFV, 2018 | Clips from YouTube videos, read by programs that guess poses. From which poses the tries start is learned, too | [Peng et al., SFV, 2018](https://arxiv.org/abs/1810.03599) |
| DReCon, Ubisoft and McGill, 2019 | The clip is put together while playing, by [motion matching](../the-last-of-us-part-ii/README.md), from what the player's stick asks. The network only corrects it. One body costs about a third of a millisecond | [Bergamin et al., paper, 2019](https://theorangeduck.com/media/uploads/other_stuff/DReCon.pdf) |
| AMP, 2021 | A second network judges whether a movement could come from the clips, in place of the measure made by hand. No clock and no fixed order | [Peng et al., AMP, 2021](https://arxiv.org/abs/2104.02180) |
| PHC, Meta and Carnegie Mellon, 2023 | One controller for some ten thousand clips. By its authors' count it follows 98.9% of them, and gets up again after a fall | [Luo et al., PHC, 2023](https://arxiv.org/abs/2305.06456) |
| ADD, 2025, two of its six authors at Sony PlayStation | A learned judge of the differences to the clip, so that nobody has to weigh the kinds of points | [Zhang et al., ADD, 2025](https://arxiv.org/abs/2505.04961) |

## Is it in a game?

We found no released game whose makers say that they used DeepMimic. Two voices from the industry:

- **Ubisoft, 2021.** Levi Fussell, Kevin Bergamin and Daniel Holden write that learning by trial depends on settings, on the design of the points "and even the random seed". For games that makes it "a risky choice in a production setting" ([Fussell et al., 2021](https://theorangeduck.com/media/uploads/other_stuff/SuperTrack.pdf)).
- **Embark, 2022.** Riley Miladi trained creatures without any clip. Where would it stop? At "stylized animation", and at games that need exact moves, such as fighting games ([Miladi, talk, 2022](https://www.youtube.com/watch?v=V-PIu3DgNME), machine-made captions).

Embark's game [ARC Raiders](../arc-raiders/README.md) came out in 2025. Its machines learned to walk with an animator's clip as the model, and the makers' talk names AMP as one of two papers behind that ([4Gamer, 2026](https://www.4gamer.net/games/609/G060942/20260312064/), in Japanese).

## What the sources don't say

- **Whether the backflip of 2018 was trained with an end on a wrong pose,** and with which limit ([Peng, MimicKit, 2025](https://arxiv.org/abs/2510.13794)).
- **How much the growing tries do.** The code has them, and we found nothing on them in the paper ([backflip settings](https://github.com/xbpeng/DeepMimic/blob/1f915c52fcd4b95b5f5f15b759ae91bd81e9a801/args/train_humanoid3d_backflip_args.txt)). In our toy they brought no flip. With the strict end and a fixed start they did harm, and only 7 of 10 runs learned it: a body that starts at the beginning and is stopped after half a second never sees the flip.
- **Which other weights the authors tried,** for the kinds of points and for clip and goal ([Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717)).

## Versions

| Version | What changed | Source |
| --- | --- | --- |
| Paper, 8 April and 27 July 2018 | First and third version on arXiv. We read the third | [Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717) |
| Code, 14 October 2018 | The human body, its clips and finished networks | [DeepMimic, first README](https://github.com/xbpeng/DeepMimic/blob/3ca04d38285ec3556dc0423f466477e96d934787/README.md) |
| Code, 6 April 2021 | AMP beside the old method | [DeepMimic, README with AMP](https://github.com/xbpeng/DeepMimic/blob/60ebe88b27634ab697d5d3b4d80f2bfd7cd9b23a/README.md) |
| MimicKit, October 2025 | Replaces the old code, which is now called deprecated. Thousands of bodies practise at once on a graphics card. The usual settings show the network the next poses in place of the clock, and end a try when a part of the body is a metre off | [Peng, MimicKit, 2025](https://arxiv.org/abs/2510.13794), [MimicKit, humanoid settings](https://github.com/xbpeng/MimicKit/blob/f4f3203cea51336572c70b9b126fcf899878858a/data/envs/deepmimic_humanoid_env.yaml) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| End a practice run when the learner has strayed too far from the example, not only when it has failed. A comfortable half-way solution then stops paying. Set the limit tight enough to rule that solution out | [`ML-42`](../../general/machine-learning.md#ML-42). [`BHV-4`](../../specific/behaviour/README.md#BHV-4) is near | [Ma et al., 2021](https://arxiv.org/abs/2103.16807), [Booth and Booth, 2019](https://arxiv.org/abs/1902.09097), [MimicKit, humanoid settings](https://github.com/xbpeng/MimicKit/blob/f4f3203cea51336572c70b9b126fcf899878858a/data/envs/deepmimic_humanoid_env.yaml), [our toy](#our-toy-what-makes-it-jump-over) |
| Let some practice begin in the middle of the example, so that the learner meets the late parts early. Don't expect it to join the parts by itself | [`ML-42`](../../general/machine-learning.md#ML-42). [`ML-24`](../../general/machine-learning.md#ML-24) speaks of easy and hard levels | [Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717), [Salimans and Chen, 2018](https://arxiv.org/abs/1812.03381), [our toy](#our-toy-what-makes-it-jump-over) |
| Before you trust a score, let it judge something that plainly lacks the point, such as the flip without the turn. If that scores well, count the turn itself | [`ML-38`](../../general/machine-learning.md#ML-38), [`BHV-4`](../../specific/behaviour/README.md#BHV-4) | [Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717), [our toy](#our-toy-what-makes-it-jump-over) |
| Let an example say *how*, and a few points say *what*. With the example alone the ball missed. With the goal alone nobody threw it | [`ANIM-38`](../../specific/animation/README.md#ANIM-38) | [Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717) |
| Write down where each clip comes from and what its terms allow, before anything learns from it | [`ML-1`](../../general/machine-learning.md#ML-1) | [SFU Motion Capture Database](https://mocap.cs.sfu.ca/), [licence of the Sony clips](https://github.com/xbpeng/DeepMimic/blob/1f915c52fcd4b95b5f5f15b759ae91bd81e9a801/data/motions/sie/LICENSE) |
| If you have a network for each skill, let each one forecast how well it would do from here, and choose by that | [`BHV-25`](../../specific/behaviour/README.md#BHV-25) | [Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717) |
| Count the cost for each skill and body before you begin, and ask whether a recording would do | [`BHV-10`](../../specific/behaviour/README.md#BHV-10), [`ANIM-14`](../../specific/animation/README.md#ANIM-14) | [Peng et al., paper, 2018](https://arxiv.org/abs/1804.02717), [Fussell et al., 2021](https://theorangeduck.com/media/uploads/other_stuff/SuperTrack.pdf) |

## Open-source implementations

- `6` [MimicKit, README](https://github.com/xbpeng/MimicKit/blob/f4f3203cea51336572c70b9b126fcf899878858a/README.md) (Peng, December 2026; Developer): today's code for this method, AMP, ADD and others, under the Apache 2.0 licence. It needs a physics program for graphics cards.
- `5` [DeepMimic, README](https://github.com/xbpeng/DeepMimic/blob/1f915c52fcd4b95b5f5f15b759ae91bd81e9a801/README.md) (Peng, 2018 to 2025; Developer): the original in C++ and Python, called deprecated by its author, with finished networks.

## How our numbers were made

**The body.** One weight on a leg, moving up and down and turning in a plane, with five numbers: height, vertical speed, lean, turning momentum and leg length (0.4 to 1 m). The momentum is per kilogram: spin times the square of the leg length. On the ground the height is the leg length. The leg pushes up with 300 × (wanted length − length) − 20 × speed, at least 0 and at most 40 m/s². The foot turns the body with 15 × (wanted lean) − 3 × spin, at most 10 either way, and gravity adds 9.81 × height × sine of the lean, so an unsteered body topples. Above 1 m it takes off with its full leg. In the air the momentum stays, and the leg changes by at most 5 m/s. It lands when the height is down to the leg length, whatever the angle. It has fallen when it lands more than 0.7 radians from upright, or leans by more than 1 on the ground. Then it lies at a height of 0.2 m and an angle of 90 degrees, and can only move its leg. Physics runs 240 times a second, a decision falls 30 times. The two decision numbers set the wanted length, 0.9 + 0.3 × number, held between 0.3 and 1.1 (in the air between 0.4 and 1), and the wanted lean, 0.6 × number, held between −1 and 1.

**The clips** have 60 decisions, start and end at rest, and come from the same body with a stiffer foot: 60 × (wanted lean − lean) − 12 × spin. The learning body can follow them: a search over its commands gets 0.99 points for the flip and 1.00 for the others. Wanted length and lean are 0.9 and 0, except here. *Sway*, for 45 decisions, with t rising from 0 to 1: 0.9 − 0.25 × sin²(2πt) and 0.4 × sin(2πt). *Hop*, only the length: 0.45 from decision 6, 0.89 from 14, 0.83 from 21, 1.14 from 27, 0.9 from 35. *Flip*: 0.45 and −0.38 from 6, 1.03 and 1.07 from 14, 0.29 and 0 from 21, 1.09 and 0 from 40, 0.9 and 0 from 45. It leaves the ground during decision 23 and lands during 44. The *drawn* flip keeps the poses at 0, 6, 15, 22, 33, 43, 48 and 60 and joins height, leg and angle by straight lines.

**Points,** at most 1 for a decision, after the paper: 0.65 × exp(−2 × (error of the angle² + (4 × error of the leg)²)), 0.1 × exp(−0.1 × (error of the spin² + error of the vertical speed²)), 0.15 × exp(−40 × error of the foot's height²), 0.1 × exp(−10 × error of the height²). Angles are compared round the circle, so after a full turn upright is upright.

**The learner** is PPO as in the paper, with a discount of 0.95 for later points, batches of 4,096 decisions and parts of 256. Ours are two layers of 32 units, five passes over each batch, and the step rule Adam from 0.001 falling to 0.0001. It sees the state, whether it flies or lies, and the clock as sine and cosine of four frequencies. Noise with a spread of 0.2 is added to both decision numbers. A try lasts 8 seconds (four rounds) unless it's ended. At its end by time the forecast of the second network stands in for the rest. After an early end the rest is 0.

**The judges** see the network without noise, from the start of the clip, for 8 seconds and without an early end. One takes the average points. The other counts a round of the flip if it holds one full turn and no fall, a round of the hop if it holds one landing, and a round of the sway if the body leans at least half as far as the clip to each side. *Learned* means that all rounds count at the end of practice, and *after* is the first of 40 looks from which on they always did.

**The changes.** Practice lasts 1 million decisions, but 400,000 for the sway and hop of the 120 runs, 1.2 million for the long clips (with a clock of 8 or 16 frequencies), and 600,000 or, with the weak foot, 800,000 for shoves at the sway. *Growing tries* last 0.5 + 7.5 × (practice so far / half the practice)⁴ seconds, at most 8. *Later points count for more*: a discount of 0.99. *Extra points*: 20% × exp(−2 × error of the momentum²) or 40% × exp(−0.2 × error of the momentum²), with the other points reduced to fit. The *body that survives* falls only at 1.5 radians from upright in landing, or 1.57 on the ground (or at 1.2 and 1.4, with the same result). The weak foot turns with at most 4, and its sway clip was made anew.

**Shoves** change the momentum at once, at 0, ¼, ½ and ¾ of the second round, in steps of 0.1. The body stands if it hasn't fallen by the end of the third round. The page gives the momentum divided by the standing height of 0.87 m, averaged over the eight cases. *Bracing* means one unchanging command until the body stops, the best of 189. *During practice* they come at each decision with a chance of 1 in 60, up to 1 either way.

**Repeats.** Each run has its own random numbers, the same ones in each row. Points and times are the middle of the runs, with the earliest and latest time in brackets.

**Does it hang on our settings?** With twice as many physics steps, none of 16 runs learned the flip with an end after a fall only, and all 16 with the strict end. A learning body with the stiffer foot, which stands without steering, gave 0 of 24 and 24 of 24. A second program, written apart from the first, solves the physics in 12 steps for a decision by another rule (midpoint). It gave 0 of 10 with an end after a fall and 10 of 10 with the strict end. The changes that it repeated, with three runs each, went the same way, and the shoves came out at the same 3.1 and 1.2 metres a second. A third program was written from this page's text alone, with its own scaling of what the body feels and its own first weights. It gave 0 of 10 with an end after a fall. With the strict end, all 8 runs with random starts learned the flip, and 10 of 12 from the beginning. So here a random start isn't needed, but it makes success surer.

**What the toy can't say.** It shows what can happen, not what a body of 13 parts will do with a real person's clip.
