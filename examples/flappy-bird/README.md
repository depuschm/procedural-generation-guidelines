# Flappy Bird: one number for each pipe

Flappy Bird is a game for phones, played with one finger. A bird flies to the right and falls. Each tap makes it flap and rise a little. Pairs of pipes come towards it, one from above and one from below, with a gap between them. Whoever gets through a gap has a point, and whoever touches a pipe or the ground starts again ([Isaksen, Gopstein and Nealen, 2015](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf)). Dong Nguyen made it alone and released it in May 2013 ([PocketGamer.biz, 2017](https://www.pocketgamer.biz/the-story-of-flappy-bird/), [Game Developer, 2014](https://www.gamedeveloper.com/design/lessons-learned-from-flappy-bird)). In early 2014 it topped the charts, and in February Nguyen took it down ([MacRumors, February 2014](https://www.macrumors.com/2014/02/11/flappy-bird-pulled-addictive-product/)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

It's hard to think of a smaller generator. For each pair of pipes it draws one number, the height of the gap. Everything else stays the same until the bird crashes ([Isaksen et al., 2015](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf)). So the game is a good place for a question that larger games hide: if so little is drawn, where does the difficulty come from? Researchers took the game as a test case, and one of its copies left a public log of half a million tries.

- **Difficulty here is one number.** It's the chance to crash at the next pipe. [Researchers estimated it](#how-was-the-difficulty-measured) for many variants with a simulated player that taps a little too early or too late ([Isaksen et al., 2015](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf)).
- **In one copy, the drawn number does little.** We worked out its drawn heights from the log. [How far one gap lies from the last](#what-does-the-drawn-number-do) tells almost nothing about how many people crash ([FlapMMO log](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140302_flappylog.csv), our count).
- **The survival curve of a crowd misleads.** Whoever has passed ten pipes seems to have an easier game. [Mostly it's another group of people](#what-does-the-curve-of-a-crowd-show) ([FlapMMO log](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140302_flappylog.csv), our count, after a start by [Huet, 2014](https://ahstat.github.io/Flap-mmo/)).
- **We found no list of the original's numbers.** The researchers measured them from video, but we can only read a few off two of their pictures ([Isaksen et al., 2015](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf)).

**Terms.** The *gap* is the opening between the two pipes of a pair, and *pipe* means such a pair. The *constants* are the settings that stay the same during a try: size of the gap, distance of the pipes, speed, gravity, strength of a flap. A *try* runs from the start to the crash. Papers call it a play or a play session. The *hazard* is the chance to crash at the next pipe for somebody who has come that far. One *flap height* is how high a single flap lifts the bird.

**A note on evidence.** Nguyen speaks for the original, through reporters (Developer). Observers have filmed the original and measured it (Observed). All larger numbers come from copies with constants of their own: a version built for research, the website flappybird.io, and FlapMMO, in which many people fly at the same time (Analysis). What holds for a copy needn't hold for the original. Nothing here comes from the game's files or from code taken out of it. *Our count* and *this page's own* mark what we worked out ourselves.

Related pages, and the comparison is ours: [Canabalt](../canabalt/README.md) gets faster, so its program must size each gap from the speed. [Super Hexagon](../super-hexagon/README.md#known-pieces-unknown-joins) draws the order of finished patterns, and there the way from one to the next can be too long. [Talakat](../talakat/README.md) tests bullet patterns with a program that has clumsy hands, an idea by some of the same researchers.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Dong Nguyen, working alone as .Gears. iPhone on 24 May 2013, later also Android; taken down in February 2014 (Developer, reported; press) | [PocketGamer.biz, 2017](https://www.pocketgamer.biz/the-story-of-flappy-bird/), [Game Developer, 2014](https://www.gamedeveloper.com/design/lessons-learned-from-flappy-bird) |
| Generates | The height of the gap in each pair of pipes, without end. Game space in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers); the sorting is ours | [Isaksen et al., 2015](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf) |
| When | During play (Observed). Whether each try gets new heights in the original, we found no source that says. In FlapMMO everybody had the same ones for hours (our count) | [Piper et al., 2017](https://pab47.github.io/papers/Piper2017_FlappyBird.pdf), [FlapMMO log](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140213_flappylog.csv) |
| Seed | None named for the original | [Isaksen et al., 2015](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf) |
| Approach | Constructive ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes)): one draw for each pipe, no test of the result. The researchers draw evenly between two limits (Analysis) | [Isaksen et al., 2015](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf) |
| Set by hand | All constants. They don't change during a try (Analysis) | [Isaksen et al., 2015](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf) |

## Adopted references

- `7` [Exploring Game Space Using Survival Analysis](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf) (Aaron Isaksen, Dan Gopstein and Andy Nealen, FDG 2015; Analysis): nine constants, a simulated player with human errors, a number for difficulty, a search for new variants, and a test with 20 people. **Start here.**
- `7` [Comparing Player Skill, Game Variants, and Learning Rates Using Survival Analysis](https://cdn.aaai.org/ojs/12846/12846-52-16362-1-2-20201228.pdf) (Aaron Isaksen and Andy Nealen, AIIDE workshop on player modeling, 2015; Analysis): hazard explained for designers, and the scores of 175 million tries on flappybird.io.
- `6` [Description and modeling of FlapMMO score data](https://ahstat.github.io/Flap-mmo/) (Alexis Huet, 11 March 2014; Analysis): who plays on, who stops, and one fixed chance to crash for each player.
- `6` [Modelling Error Rates in Temporal Pointing](https://aaltodoc.aalto.fi/items/835a0748-b86c-4592-ab67-ea03029972c7) (Byungjoo Lee and Antti Oulasvirta, CHI 2016; Analysis): a tap seen as hitting a window in time. Its second experiment is a copy of Flappy Bird with ten people.
- `6` [Designing Engaging Games Using Bayesian Optimization](https://bayesopt.github.io/papers/2015/khajah.pdf) (Mohammad Khajah, Brett D. Roads, Robert V. Lindsey, Yun-En Liu and Michael C. Mozer, workshop on Bayesian optimization, 2015; Analysis): gap, distance and a hidden help, tried on 1,159 people who were free to stop.
- `6` [The story of the creation and aftermath of mobile gaming sensation Flappy Bird](https://www.pocketgamer.biz/the-story-of-flappy-bird/) (PocketGamer.biz, 20 April 2017; Developer: report of Nguyen's talk at RovioCon): the maker's aims, and why the tap had to answer fast.
- `5` [Analysis of 419,000 FlapMMO attempts](https://t3hz0r.com/post/analysis-flapmmo-attempts/) (Connor Sauve, 14 February 2014; Analysis): how the log was made, and pipes that stand out in it.
- `5` [On Quitting: Performance and Practice in Online Game Play](https://arxiv.org/abs/1703.04696) (Tushar Agarwal, Keith Burghardt and Kristina Lerman, 2017; Analysis): 850,000 players of another small game, Axon, sorted by skill before anything is compared.
- `5` [How to Beat Flappy Bird](https://pab47.github.io/papers/Piper2017_FlappyBird.pdf) (Matthew Piper, Pranav A. Bhounsule and Krystel K. Castillo-Villar, ASME DSCC 2017; Analysis): three programs, two of which plan ahead, and how far they get.
- `5` [Flappy Bird Physics Is Real Life?](https://fnoschese.wordpress.com/2014/01/30/flappy-bird-when-reality-seems-unrealistic/) (Frank Noschese, 30 January 2014; Observed): a physics teacher films the original and measures its fall and its flap.
- `5` [Computer-Aided Game Design](https://ijcai.org/proceedings/2016/0573.pdf) (Aaron Isaksen, IJCAI doctoral abstract, 2016; Analysis): two pages that sum up the whole line of work.
- `4` [Deep Reinforcement Learning for Flappy Bird](https://cs229.stanford.edu/proj2015/362_report.pdf) (Kevin Chen, Stanford course report, 2015; Analysis): a network that masters one setting and fails at the next.

## How it works

The demo runs the version that the researchers built, with a paper lantern in place of the bird. You fly first. Then you see the one number that chance draws for each gate, a program with a clumsy hand that measures how hard the game is, and which settings can be played at all:

<div class="demo" data-demo="one-number-for-each-gate" data-step="1" data-steps="1-8" markdown>

[Interactive demo: one number for each gate, steps 1 to 8](../../demos/one-number-for-each-gate.html#step=1&steps=1-8)

</div>

The steps in the table follow the same version, because the paper describes all its parts. Where somebody has looked at the original, the row says so.

| Step | What happens | Evidence | Source |
| --- | --- | --- | --- |
| 1 | **Fix the constants.** Isaksen and colleagues count nine: distance of the pipes, size of the gap, width of the pipes, range of the gap's height, gravity, speed of a flap, speed of the bird, height of the world, size of the bird | Analysis | [Isaksen et al., 2015](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf) |
| 2 | **Draw the height of each gap.** Every height between two limits is equally likely, and the paper names no link between one draw and the next. For the original, Piper and colleagues only say that "the gap location changes randomly" | Analysis, Observed | [Isaksen et al., 2015](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf), [Piper et al., 2017](https://pab47.github.io/papers/Piper2017_FlappyBird.pdf) |
| 3 | **Let the bird fall.** Gravity adds the same speed in every frame. In the original, Noschese measured a constant fall. If the bird is as long as a robin, 24 cm, it falls as things do on Earth | Analysis, Observed | [Isaksen et al., 2015](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf), [Noschese, 2014](https://fnoschese.wordpress.com/2014/01/30/flappy-bird-when-reality-seems-unrealistic/) |
| 4 | **Flap at each tap.** A tap doesn't add speed. It *sets* the upward speed to a fixed value, however fast the bird was falling. Noschese measured that in the original, too, and it's the part that isn't like real life. So every flap draws the same arc, and one tap in time wipes out any fall | Analysis, Observed | [Isaksen et al., 2015](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf), [Noschese, 2014](https://fnoschese.wordpress.com/2014/01/30/flappy-bird-when-reality-seems-unrealistic/) |
| 5 | **Test the touch.** A pipe or the ground ends the try | Analysis | [Isaksen et al., 2015](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf) |
| 6 | **Count the point** when the bird is at the middle of the pipe | Analysis | [Isaksen et al., 2015](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf) |
| 7 | **Change nothing.** The game "does not change as the player progresses". A reporter tells the same of the maker's plan: no new elements on the way | Analysis; Developer, second-hand | [Isaksen et al., 2015](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf), [International Business Times, 2014](https://www.ibtimes.com.au/flappy-bird-creator-dong-nguyens-philosophy-design-simplicity-1334702) |

A try that goes well is therefore a row of equal tests. For a player who never gets better or tired, the tenth pipe is as hard as the second. The survival curve, which shows how many are still flying after each pipe, then falls by the same share each time ([Isaksen et al., 2015](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf)).

### What do we know about the original's constants?

Isaksen's group filmed the original and took its sizes and speeds from the pictures. The paper names the method and thanks the colleague who did it, but prints no list ([Isaksen et al., 2015](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf)). Two of its plots mark the place of the original. The first two rows of the table are what we read off there, so they are rough, and the units have no name in the paper.

| What | Value for the original | How they know | Source |
| --- | --- | --- | --- |
| Flap and gravity | About 98 and 325. From flap back to the same height that takes about 0.6 seconds (our sum, if the unit of time is a second) | Measured from video; read off figure 7 by us | [Isaksen et al., 2015](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf) |
| Range of the drawn heights | About 25 units, or 1.7 flap heights (our sum) | Measured from video; read off figure 8 by us | [Isaksen et al., 2015](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf) |
| Speed after a tap | The same each time | Measured from video | [Noschese, 2014](https://fnoschese.wordpress.com/2014/01/30/flappy-bird-when-reality-seems-unrealistic/) |
| Delay between tap and flap | Under 17 milliseconds. The maker had found over 100 in console games and thought that too slow | Nguyen, in a talk | [PocketGamer.biz, 2017](https://www.pocketgamer.biz/the-story-of-flappy-bird/) |
| Size of the gap, distance of the pipes, odds of the heights | Not found in any source that we could read | | [Isaksen et al., 2015](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf) (the method, without the values) |

## How was the difficulty measured?

**A player that errs.** The group's program knows what to do: flap when the bird sinks to a line in the lower half of the gap. Then it gets a human hand. Each flap is moved by a chance error in time, some earlier, some later. How large must the error be? The group asked people to tap when a moving line met a mark. The spread was 36 milliseconds with slow lines and 61 with fast ones. The program may not tap faster than people could, 7.7 times a second. Reaction time, 288 milliseconds on average, mattered little, except at very high speeds ([Isaksen et al., 2015](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf)).

**One number.** The program plays a variant again and again, each time on newly drawn pipes and for at most 20 of them. How fast the scores thin out gives the difficulty *d*, from 0 to 1. That is the chance to crash at one pipe. About 20,000 tries are enough to know it to within 0.005 in 95 of 100 cases, and they took a fifth of a second ([Isaksen et al., 2015](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf)). The method is called survival analysis. It comes from medical trials and insurance, and here the score takes the place of a lifetime ([Isaksen, 2016](https://ijcai.org/proceedings/2016/0573.pdf)).

**What moves the number.** With each constant changed alone or in pairs, the simulation says ([Isaksen et al., 2015](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf)):

- **The gap** counts for everybody, but not alike. For the most precise simulated hand in the plot, *d* drops from nearly 1 to nearly 0 between a gap of 21 and one of 25. For the clumsiest it's still about 0.3 at 33 ([figure 6](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf), read off by us).
- **Gravity and flap** only work as a pair. Too much of one, and the bird always ends on the floor or at the ceiling. In between lies a narrow band of games that can be played. The faster both are, the harder ([figure 7](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf)).
- **Speed and range of the heights** share one budget, time. A fast bird needs gaps at similar heights, or it can't get from a high one to a low one ([figure 8](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf)). At the original's speed the plot has playable games up to a range about a quarter to a third larger. Up to that edge the dots, which show the difficulty, hardly change (our reading of the plot).

**Did people agree?** Twenty people compared seven pairs of variants that differed only in gravity and flap. In 109 of 140 answers they called harder what the program had called harder, and in 111 of 140 cases they also scored worse there. In one pair most people judged against the program, although their own scores agreed with it ([table 2](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf)).

**The same idea from another lab.** Lee and Oulasvirta see each tap as a shot at a window in time. The constants give the width of the window and the pause before it. In their copy the windows were 21 to 239 milliseconds wide. Ten people played for an hour each, and a formula with two values for the hand fitted the shares of crashes well (R² 0.87). Players tended to tap early, perhaps to stay clear of the lower pipe ([Lee and Oulasvirta, 2016](https://aaltodoc.aalto.fi/items/835a0748-b86c-4592-ab67-ea03029972c7)). The heights of the gaps were drawn at random in this experiment, and the formula doesn't contain them. That it works so well without them is a first hint (our reading).

## What does the drawn number do?

A report of Nguyen's talk says that the game was "made for skill, with no luck involved" ([PocketGamer.biz, 2017](https://www.pocketgamer.biz/the-story-of-flappy-bird/)). An earlier one, of an interview, says that Nguyen called the games beatable, whatever fans claimed ([Gameranx, 2014](https://gameranx.com/updates/id/20188/article/flappy-bird-developer-knows-he-got-lucky/)). But one number is drawn for each pipe. Is that luck? The makers of Crossy Road admired this game because its score tells exactly how good somebody is. A listener told them that their own score "lies", because every run deals other rows ([Crossy Road](../crossy-road/README.md#a-score-that-nobody-can-compare)).

FlapMMO can answer it for one copy. In that browser game hundreds of people flew at once and saw each other. Connor Sauve logged the flaps of other players for more than four hours on 13 February 2014, and Alexis Huet did it again on 2 March. The two files are public ([Sauve, 2014](https://t3hz0r.com/post/analysis-flapmmo-attempts/), [Huet, 2014](https://ahstat.github.io/Flap-mmo/), [data and code](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/README.md)). They hold 419,766 and 121,034 tries.

**How we read the heights.** The log says in which frame each flap came, nothing more. If every flap sets the same speed, as in the original, the times alone give the path of the bird. And whoever flew past a pipe must have been inside its gap. So the paths of all who passed show where the gap was. It fits: in each gap the paths lie within about 1.1 flap heights. One value had to be chosen, the time of one arc, 41 frames or 0.68 seconds. With any other, the course would climb or sink without end.

What came out ([log of 13 February](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140213_flappylog.csv), [log of 2 March](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140302_flappylog.csv), our count):

- **Everybody flew the same course.** On 13 February it changed once, after a quarter of an hour, and then stayed for four and a half hours ([FlapMMO log](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140213_flappylog.csv)). On 2 March it changed six times in six and a half hours. With each change all player numbers in the log are new, too ([FlapMMO log](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140302_flappylog.csv)).
- **The heights look evenly drawn.** The 92 that we read lie within a range of 2.4 flap heights, in all parts about equally often, and we found no link between neighbours ([FlapMMO log](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140302_flappylog.csv)).
- **There's time.** A new pipe comes every 147 frames, 2.45 seconds. The largest step between two gaps was 2.1 flap heights. To fall that far takes half a second ([FlapMMO log](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140302_flappylog.csv), our sum).

And the crashes? The table takes the seven courses of 2 March and compares the same pipe number in each. So the crowd at pipe 4, say, is set against the crowd at pipe 4 of another course. The rows add up 46 pipes, from the second to the eighth, each with at least 300 tries. The number after ± is the standard error.

| The next gap lies | Pipes | Crashes, in percentage points against the average of that pipe number | Source |
| --- | --- | --- | --- |
| higher, by 0.6 flap heights or more | 15 | 1.3 points fewer (± 1.0) | [FlapMMO log](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140302_flappylog.csv), our count |
| a little higher | 10 | 0.7 points fewer (± 0.6) | [FlapMMO log](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140302_flappylog.csv), our count |
| a little lower | 6 | 1.5 points fewer (± 1.2) | [FlapMMO log](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140302_flappylog.csv), our count |
| lower, by 0.6 to 1 | 11 | 2.9 points more (± 1.2) | [FlapMMO log](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140302_flappylog.csv), our count |
| lower, by more than 1 | 4 | 0.8 points more (± 2.3) | [FlapMMO log](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140302_flappylog.csv), our count |

- **The size of the step alone says nothing.** Its correlation with the crashes is 0.06 in one of our programs and -0.03 in the other ([FlapMMO log](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140302_flappylog.csv), our count).
- **The direction says a little.** A larger drop is worse than a climb. It shows most at the second pipe, where the crowd is still large: 36% crash there after the largest climb, 50% after the largest drop ([FlapMMO log](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140302_flappylog.csv), our count).
- **Single pipes do differ,** by 3.7 points as a rule, of which chance alone would make 1.3. What makes a pipe bad, we mostly don't know. Sauve suggests that the rhythm of the flaps counts, and how it falls on the distance of the pipes ([Sauve, 2014](https://t3hz0r.com/post/analysis-flapmmo-attempts/)).
- **Some let go before a drop.** Sauve noticed that many had made their last flap between two pipes, just after 15 seconds, and guessed at "a large elevation change". It fits: the next gap was 0.8 flap heights lower. Before most pipes fewer than 1 in 100 make their last flap in such a place. Before some drops it's 2 to 4 in 100, and before a climb it's never more than 1 ([Sauve, 2014](https://t3hz0r.com/post/analysis-flapmmo-attempts/), [FlapMMO log](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140213_flappylog.csv), our count).

Compare that with the people. At the first pipe, the best fifth crashed in 27% of their tries and the weakest in 72% (next section). In this copy, then, the hand and the constants make the difficulty, and the draw adds a few points of luck. **This can't hold for every setting.** The researchers' plot shows where it ends: when the bird is so fast that the time between two pipes isn't enough for the largest step ([Isaksen et al., 2015, figure 8](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf)). FlapMMO is far from that edge.

What does the draw do, if not difficulty? Our reading: it keeps the player from tapping a fixed beat. In a test by Kevin Chen, a program that flapped at a steady pace got scores of over 1,000 in the easiest setting, but passed only half a pipe on average in the hardest ([Chen, 2015](https://cs229.stanford.edu/proj2015/362_report.pdf)).

## What does the curve of a crowd show?

Isaksen and Nealen got the scores of flappybird.io, a copy on the web by Max McDonnell: over 175 million tries from March to June 2014. The game doesn't change on the way, so each pipe should take the same share. It doesn't. The hazard is about a half after the first point, and less than a tenth after 40 ([Isaksen and Nealen, 2015](https://cdn.aaai.org/ojs/12846/12846-52-16362-1-2-20201228.pdf), figure 7, read off by us). They built a simulated crowd that learns from try to try, found the same form of curve, and took it as evidence of learning. From month to month the hazard at high scores fell further. For that they name two possible reasons: people practise, and frustrated weak players leave ([Isaksen and Nealen, 2015](https://cdn.aaai.org/ojs/12846/12846-52-16362-1-2-20201228.pdf)).

There's a third way to get such a curve. Mix people who differ and never learn. The weak ones crash early, the strong ones are left, and the crowd seems to improve from pipe to pipe. Scores alone can't tell the two apart. FlapMMO's log can, because each try carries a number that stands for its player ([Sauve, 2014](https://t3hz0r.com/post/analysis-flapmmo-attempts/)). Alexis Huet had already found that one fixed chance to crash fits the scores of nearly every single player ([Huet, 2014](https://ahstat.github.io/Flap-mmo/)).

We sorted the 1,189 visits of 2 March with at least 30 tries into fifths, by their first, third, fifth try and so on. Then we looked only at the tries in between. (A *visit* is one player number in the log. No number lasts beyond a change of the course, so one person can be behind several.) Chance to crash, in per cent:

| Group | Pipe 1 | 2 | 3 | 4 | 5 | 6 | 7 | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| All together | 47 | 42 | 41 | 35 | 30 | 35 | 26 | [FlapMMO log](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140302_flappylog.csv), our count |
| Best fifth | 27 | 28 | 29 | 25 | 20 | 28 | 20 | [FlapMMO log](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140302_flappylog.csv), our count |
| Second | 37 | 38 | 39 | 34 | 34 | 40 | 31 | [FlapMMO log](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140302_flappylog.csv), our count |
| Middle | 47 | 46 | 48 | 48 | 41 | 48 | 39 | [FlapMMO log](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140302_flappylog.csv), our count |
| Fourth | 56 | 51 | 54 | 48 | 46 | 49 | too few | [FlapMMO log](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140302_flappylog.csv), our count |
| Weakest | 72 | 63 | 64 | 55 | too few | too few | too few | [FlapMMO log](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140302_flappylog.csv), our count |

The first row falls by almost half. The rows under it fall much less. Part of what is left comes from easy and hard pipes, which all rows share, and part from the differences that remain inside a fifth. So most of the fall is a change of people, not of the game and not of anybody's skill.

Three more tests point the same way ([13 February](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140213_flappylog.csv) and [2 March](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140302_flappylog.csv), our count):

| Crowd | Pipe 1 | 2 | 3 | 4 | 5 | 6 | 7 | Source |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 13 February, all 390,216 tries that came as far as a pipe | 64 | 49 | 50 | 46 | 39 | 41 | 37 | [FlapMMO log](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140213_flappylog.csv), our count |
| The first try of each visit only | 72 | 56 | 52 | 43 | 44 | 40 | 36 | [FlapMMO log](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140213_flappylog.csv), our count |
| An invented crowd: all alike, and better with each try as the real one was on average | 57 | 57 | 56 | 55 | 54 | 53 | 53 | [FlapMMO log](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140213_flappylog.csv), this page's own model |
| Another invented crowd: each visit keeps one chance of its own, and nobody learns | 61 | 55 | 51 | 47 | 44 | 41 | 39 | [FlapMMO log](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140213_flappylog.csv), this page's own model |
| 2 March, all 111,560 tries | 49 | 42 | 42 | 35 | 31 | 35 | 26 | [FlapMMO log](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140302_flappylog.csv), our count |
| The first try of each visit only | 57 | 46 | 40 | 28 | 28 | 27 | 23 | [FlapMMO log](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140302_flappylog.csv), our count |
| The invented crowd that is all alike and learns | 42 | 42 | 42 | 42 | 42 | 42 | 41 | [FlapMMO log](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140302_flappylog.csv), this page's own model |
| The invented crowd that differs and doesn't learn | 48 | 43 | 39 | 36 | 34 | 31 | 30 | [FlapMMO log](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140302_flappylog.csv), this page's own model |

In first tries nobody has practised yet during the visit, and the curve falls as steeply. In the invented crowd, everybody has the same chance to crash. It depends only on the number of the try, and is the average of the real crowd at that number. That gives hardly any fall, because the progress in the log was small. Learning alone can bend a curve just as well. Take equals whose chance to crash sinks from 80% to 20% while they practise, and people who never change and have the same chances spread among them. Both crowds give exactly the same curve, from 50% at the first obstacle to 24% at the eighth (our count, [demo](../../demos/the-puddles-that-seem-to-shrink.html)). So nobody can tell them apart by scores alone. The other invented crowd turns our case round. All its pipes are alike, nobody learns, and each visit keeps one chance to crash, taken from its own tries. (How far these chances spread was fitted to the log. The fall from pipe to pipe wasn't.) Its curve comes close to the real one on both days. So people who differ are enough to make such a curve. That doesn't prove that the curve of flappybird.io has the same cause. Its data have no player numbers, as far as the paper says, so there the question stays open.

The demo has 300 ducklings and a row of equal puddles. It lets one crowd differ and the other learn, asks you to guess which is which, and then adds the names.

<div class="demo" data-demo="the-puddles-that-seem-to-shrink" data-step="4" data-steps="2-8" markdown>

[Interactive demo: The puddles that seem to shrink, steps 2 to 8](../../demos/the-puddles-that-seem-to-shrink.html#step=4&steps=2-8)

</div>

**The first pipe is a case of its own.** On flappybird.io it's easier than the others, because there's time to get ready and the point counts at the middle of the pipe ([Isaksen and Nealen, 2015](https://cdn.aaai.org/ojs/12846/12846-52-16362-1-2-20201228.pdf)). In FlapMMO it's the hardest for the crowd on both days, and on 13 February also within each fifth ([our count](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140213_flappylog.csv)). A start isn't a small detail.

## Who learns, who stays, who stops?

- **People do learn.** 733 visits of 13 February have at least 100 tries. In their first try 19% of them passed the first pipe, in tries 6 to 10 it was 30%, and in tries 76 to 100 it was 39%. The average score rose from 0.3 to 0.9. The rise isn't only a matter of who stops when. For visits with at least 30 tries, with the last try left out, the average score still grows from the first half to the second, from 0.62 to 0.77 pipes on 13 February and from 1.25 to 1.41 on 2 March ([FlapMMO log](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140213_flappylog.csv), our count). Sauve's plot, sorted by nickname, has the same form: fast at first, then flat ([Sauve, 2014](https://t3hz0r.com/post/analysis-flapmmo-attempts/)).
- **Those who stay weren't better at the start.** Among visits that ended after 5 to 10 tries, 22% of the first five tries passed a pipe. Among those that went on for more than 100, it was 24% ([FlapMMO log](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140213_flappylog.csv), our count). So within these hours the weak didn't leave first. Over months, as on flappybird.io, it may be different.
- **Most stop early.** Half of the visits have ten tries or fewer, and the more tries somebody has made, the likelier the next one ([Huet, 2014](https://ahstat.github.io/Flap-mmo/)).
- **People stop after a success.** Huet found that good tries are followed by a stop more often than bad ones ([Huet, 2014](https://ahstat.github.io/Flap-mmo/)). By our count 3.9% stopped after a score of 0, and 10.8% after 9 or more. Between the 11th and the 30th try, 9.8% stopped after a new record and 3.9% after any other try ([FlapMMO log](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140213_flappylog.csv), tries of the last 30 minutes left out). In the other game, Axon, the players also tended to leave after a sudden high score ([Agarwal et al., 2017](https://arxiv.org/abs/1703.04696)).
- **A record isn't a measure of skill.** For the same 733 visits the best score grew from 3.5 after 20 tries to 6.3 after 100. If the tries of each visit are put in a random order, so that learning can't show, it still grows from 4.2 to 6.3 ([FlapMMO log](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140213_flappylog.csv), our count). More tickets, more luck.

Agarwal and colleagues warn of the trap behind the last section: what one sees in a pooled crowd "may be quite different" from what goes on in its groups. They sort by skill first ([Agarwal et al., 2017](https://arxiv.org/abs/1703.04696)).

## How were new variants found?

If difficulty is one number, many games share it. The group used that in three ways ([Isaksen et al., 2015](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf)):

- **Aim at a difficulty.** A search changes the constants until the simulated player reaches the wished value. For *d* = 0.3 it tried 280 points ([Isaksen et al., 2015, figure 9](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf)).
- **Go far away.** With all constants free, the search came back with a wide, flat bird that floats, falls slowly and wants short bursts of taps. The authors call it "Frisbee Bird", and hadn't expected it. For the picture they changed its values a little by hand ([Isaksen et al., 2015](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf)).
- **Spread out.** Later they looked for a set of playable games that lie as far apart as possible, and got four "interesting and unique variants without any human input" ([Isaksen, 2016](https://ijcai.org/proceedings/2016/0573.pdf)). The paper on it, "Discovering Unique Game Variants", didn't open for us, nor did the journal article that sums everything up ([Isaksen et al., 2018](https://api.openalex.org/works/doi:10.1109/tciaig.2017.2750181), abstract only).

**The number can't see the difference.** Two variants with the same *d* have the same survival curve, by definition. Frisbee Bird shows that the hand can tell them apart at once. How far apart two games lie was measured in the constants, not in what people notice. The test with 20 people asked only which game is harder.

**A program notices it, too.** Chen trained a network on three settings of a copy. The one that had learned only the hard setting passed 72 pipes there on average, and 1.5 in the easy one ([Chen, 2015](https://cs229.stanford.edu/proj2015/362_report.pdf)). For it, another constant was another game. Programs that calculate their path get through nearly any course. The best one of Piper and colleagues passed 500 pipes in each of ten tries and was then stopped. The authors themselves got 0 to 6 in the same copy ([Piper et al., 2017](https://pab47.github.io/papers/Piper2017_FlappyBird.pdf)). The course can be flown, then. It's the hand that fails.

## What is the difficulty good for?

The researchers note that a slightly wider gap or thinner pipes would have made the game "much easier", but perhaps "less rewarding" ([Isaksen et al., 2015](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf)). A reporter objected to the whole idea of a better Flappy Bird: what made it famous was "how infuriatingly hard the game was" ([Technical.ly, 2016](https://technical.ly/uncategorized/nyu-game-center-flappy-bird-case-study)).

Khajah and colleagues tried it on people. 958 were paid for one minute with a copy, each with another gap, distance and amount of *hidden help*, a force that steers the bird a little towards the gap at each flap. Then they could go on without pay. A second round with 201 people gave nearly the same best setting. What counted was how long people thought that others would go on. Without the help, neither the gap nor the distance made much of a difference. With some help the time grew, and with so much that one could see it, it fell again. The authors think that people must believe in their own skill ([Khajah et al., 2015](https://bayesopt.github.io/papers/2015/khajah.pdf)). These are people on a job website. In the second round one in five played on at all, and the average was 10 seconds. That says little about somebody who fights for a record for days.

The maker had other aims, by the report of 2017: a game that starts at once, takes a minute, is funny and is about skill ([PocketGamer.biz, 2017](https://www.pocketgamer.biz/the-story-of-flappy-bird/)). In 2014 Nguyen told Forbes that it was "designed to play in a few minutes when you are relaxed" ([MacRumors, 2014](https://www.macrumors.com/2014/02/11/flappy-bird-pulled-addictive-product/)). For the next game, Swing Copters, Nguyen did what the researchers describe: when it proved too hard, an update made the movements "more subtle" ([Pocket Gamer, August 2014](https://www.pocketgamer.com/swing-copters/swing-copters-isnt-quite-as-hard-now-with-its-latest-update/)).

## What the sources don't say

How large the original's gap is, how far apart its pipes stand, and between which limits and with which odds it draws the heights. Whether two tries get the same pipes, and whether anything tests them. How Nguyen found the constants, and what was tried before. One second-hand report says that gravity was made so strong that the slightest wrong tap kills ([International Business Times, 2014](https://www.ibtimes.com.au/flappy-bird-creator-dong-nguyens-philosophy-design-simplicity-1334702)). It retells an interview in Rolling Stone, whose site isn't open to us. Why the first paper on flappybird.io speaks of 175 million tries and the later one of 106 million ([abstract, 2018](https://api.openalex.org/works/doi:10.1109/tciaig.2017.2750181)), we can't say either. Both count tries, and neither says how many people are behind them. Nguyen's own figure is of another kind: 20 billion games in February 2014, worked out from the advertisements shown ([PocketGamer.biz, 2017](https://www.pocketgamer.biz/the-story-of-flappy-bird/)).

**What our count can't show.** FlapMMO has its own constants, so its hazards aren't those of Flappy Bird. A visit isn't a person, and people who stay on one course for an hour may learn its pipes by heart. As no number outlasts a course, we can't tell how much of the progress is that. The heights rest on the assumption that all flaps are equal, and they are good to about 0.2 flap heights. A crash is put down to the pipe in whose stretch the last flap came, a rule taken from Huet's code ([main.R](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/main.R)). Tries that ended before the first pipe, 7% to 8%, are left out of the tables of hazards. The pipes that came before also change a little who arrives at the next one. Two programs, written apart, gave the same shares. So did a third, written for a last check, for the shares and crashes in the tables, the steps between the gaps, the records and the stops.

## Versions

| Version | What changed in generation | Source |
| --- | --- | --- |
| Flappy Bird, May 2013 to February 2014 | A drawn height for each pipe (Observed). We found no source that tells of a later change to it | [Game Developer, 2014](https://www.gamedeveloper.com/design/lessons-learned-from-flappy-bird), [Piper et al., 2017](https://pab47.github.io/papers/Piper2017_FlappyBird.pdf) |
| FlapMMO, February 2014 (a copy by others) | One course for all players at the same time, kept for hours (our count) | [Sauve, 2014](https://t3hz0r.com/post/analysis-flapmmo-attempts/), [FlapMMO log](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/data/1csv/20140213_flappylog.csv) |
| flappybird.io, March 2014 (a copy by Max McDonnell) | Constants not named; an easier first pipe (Analysis) | [Isaksen and Nealen, 2015](https://cdn.aaai.org/ojs/12846/12846-52-16362-1-2-20201228.pdf) |
| Research version, 2015 | All constants free, heights evenly drawn, a new course for every try (Analysis) | [Isaksen et al., 2015](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Measure an endless game by the chance to fail at the next obstacle. The average and the record hide it, and the record grows with the number of tries alone | [`DESIGN-48`](../../specific/game-design/README.md#DESIGN-48) | [Isaksen et al., 2015](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf), [Huet, 2014](https://ahstat.github.io/Flap-mmo/), and our count |
| If a game seems to get easier the further people come, sort them by skill before you believe it. Sort by some of their tries, and look at the others | [`DESIGN-49`](../../specific/game-design/README.md#DESIGN-49) | [Huet, 2014](https://ahstat.github.io/Flap-mmo/), [Agarwal et al., 2017](https://arxiv.org/abs/1703.04696), and our count |
| To see what the drawn numbers do, let many people play the same draw. To see what the constants do, draw anew for each try, or the traits of one course end up in the result | [`TAX-57`](../../general/taxonomy.md#TAX-57), [`DESIGN-47`](../../specific/game-design/README.md#DESIGN-47) | [Isaksen et al., 2015](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf), [Sauve, 2014](https://t3hz0r.com/post/analysis-flapmmo-attempts/), and our count |
| Work out how long the largest step between two draws takes, and compare it with the time that you give. Far below it, the draw is variety. Close to it, the draw is difficulty | [`PLAT-3`](../../specific/platformer-levels/README.md#PLAT-3), [`BUL-20`](../../specific/bullet-patterns/README.md#BUL-20) | [Isaksen et al., 2015, figure 8](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf), and our count |
| A simple test player with a human error in time is enough to rank variants of a game of one button. Check the ranking with people. They agreed in 78% of the answers, not in all | [`PLAT-13`](../../specific/platformer-levels/README.md#PLAT-13), [`DESIGN-10`](../../specific/game-design/README.md#DESIGN-10), [`DESIGN-19`](../../specific/game-design/README.md#DESIGN-19) | [Isaksen et al., 2015](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf) |
| Equal difficulty isn't equal play. When a search looks for new variants, let it measure both, how hard and how far away | [`TAX-6`](../../general/taxonomy.md#TAX-6), [`DESIGN-24`](../../specific/game-design/README.md#DESIGN-24) | [Isaksen et al., 2015](http://www.fdg2015.org/papers/fdg2015_paper_02.pdf), [Isaksen, 2016](https://ijcai.org/proceedings/2016/0573.pdf) |
| Expect people to stop after a success, not after a failure. A stop doesn't show that the last obstacle was too hard | [`DESIGN-50`](../../specific/game-design/README.md#DESIGN-50) | [Huet, 2014](https://ahstat.github.io/Flap-mmo/), [Agarwal et al., 2017](https://arxiv.org/abs/1703.04696), and our count |
| Consider a small help in the movement before you make the course easier. In one study it did more for people's interest than a wider gap or more distance, as long as they didn't see it | [`PLAT-11`](../../specific/platformer-levels/README.md#PLAT-11), [`PLAT-25`](../../specific/platformer-levels/README.md#PLAT-25) | [Khajah et al., 2015](https://bayesopt.github.io/papers/2015/khajah.pdf) |

## Open-source implementations

- `6` [FlapMMO code and data](https://github.com/ahstat/flapmmo/blob/6f6af046021b9ad5ec584e24a92fc32d178ec9bd/README.md) (Alexis Huet with data by Connor Sauve, 2014, cleaned in 2017; no licence named): both logs as text files, with the frame of every flap, and a script in R for the first plots. Enough to repeat every count on this page.
