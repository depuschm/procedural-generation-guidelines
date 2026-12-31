# Keiki: a bullet pattern as a table of numbers

Keiki is a small research platform for bullet hell games, the kind of shooter in which the player slips through hundreds of slow bullets. Ziqi Wang, Jialin Liu and Georgios N. Yannakakis presented it in 2021, in a paper of four pages ([Wang et al., 2021](https://arxiv.org/abs/2107.02991)). It holds a plain game, a way to write a bullet pattern down as rows of numbers, and three neural networks that learn from such rows. The first author had written the examples: 34 patterns, "mainly imitations" of patterns found in [Touhou](../touhou/README.md) games ([Wang et al., 2021](https://arxiv.org/abs/2107.02991)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

A bullet pattern is a thing in time. What is fired now has to fit what was fired before, and at the end somebody has to get through. So Keiki is a good case for anybody who wants a network to learn a kind of content from a few examples. How does one write such a thing as numbers? What gets lost? How is the result judged if nobody plays it?

- **A row says what was fired, not why.** A typical example fires in about 26 different directions, but the turn from one shot of a gun to its next takes only two values. The network gets [the 26 directions](#the-trace-of-a-program) and has to find the turn by itself.
- **The three measures can't see order.** We [shuffled the rows](#what-can-the-three-measures-see) of the examples, so that the same shots came in a senseless order. The measures found no difference.
- **One curve in the paper runs along a ceiling.** The measure of the rate of fire can't rise above 0.356. A network that reaches it [fires all its shots at the same moment](#a-ceiling-in-the-figure).
- **In the public code, the judge of that network never gets a lesson,** [as we read it](#a-judge-without-lessons).
- **Nobody checked whether a player can survive.** Our own search [found a way through](#can-a-player-survive-it) examples and fakes alike, for a player who knows everything in advance. The better question is how much room the way leaves.

**Terms.** *Danmaku* ("bullet curtain") is the Japanese word for such patterns, and the paper's. A *frame* is one step of the game, a sixtieth of a second. A *GAN* (generative adversarial network) is a pair of networks: a *generator* turns random numbers into content, and a *judge*, in the papers a discriminator, learns to tell it from the examples. *Mode collapse* means that the generator gives nearly the same result again and again. The *spread* of some numbers is their standard deviation.

**A note on evidence.** "The paper" is the article of 2021. "The code" is the public repository at its last commit, of 5 July 2021 ([Keiki, README](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/README.md)). It has no licence, so we describe it, quote no line of it, and ran none of it. The patterns in it are after somebody else's game, so this page says only how many, how long and how fast they are. No generated pattern and no trained network has been published. *Our own* marks counts and models of this page. For these we wrote programs that turn the published rows into bullets.

Related pages: [Bullet patterns and attacks](../../specific/bullet-patterns/README.md) compares hand-made parts, search and learning. [Talakat](../talakat/README.md) is the search that Keiki sets itself beside. [RoboRosewater](../roborosewater/README.md) asks how a card must be written down for a network. [Machine learning](../../general/machine-learning.md) has the rules on training content.

## At a glance

| | | Source |
| --- | --- | --- |
| Makers and date | Ziqi Wang and Jialin Liu (Southern University of Science and Technology, Shenzhen) and Georgios N. Yannakakis (University of Malta). Paper of July 2021, accepted by the IEEE Conference on Games (Developer) | [Wang et al., 2021](https://arxiv.org/abs/2107.02991) |
| Generates | [Bullet patterns](../../specific/bullet-patterns/README.md), which are game scenarios in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers) (the sorting is ours). One result is 64 rows of 15 numbers (Developer) | [Wang et al., 2021](https://arxiv.org/abs/2107.02991), [bullet_creation.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/logic/runtime/bullet_creation.py) |
| When | Before play. The game loads finished tables from a folder (Developer) | [Keiki, README](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/README.md) |
| Seed | None. As we read the code, it never sets the seed of its random numbers | [TimeGAN, train.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/generator/TimeGAN/train.py) |
| Approach | [Machine learning](../../general/machine-learning.md) from 34 examples, with three kinds of GAN, and no test of a single result (Developer) | [Wang et al., 2021](https://arxiv.org/abs/2107.02991) |
| Licence | None in the repository. The README asks for a citation (Developer) | [Keiki, README](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/README.md) |

## Adopted references

- `7` [Learning Texture Manifolds with the Periodic Spatial GAN](https://arxiv.org/abs/1705.06566) (Urs Bergmann, Nikolay Jetchev and Roland Vollgraf, 2017; Developer of the method): one of Keiki's networks. It was made for textures that repeat, and can learn from pieces of a single picture.
- `7` [Talakat: Bullet Hell Generation through Constrained Map-Elites](https://arxiv.org/abs/1806.04718) (Ahmed Khalifa, Scott Lee, Andy Nealen and Julian Togelius, GECCO 2018; Developer of another system): the same kind of content by search, with a simulated player as the test.
- `7` [Time-series Generative Adversarial Networks](https://papers.nips.cc/paper_files/paper/2019/hash/c9efe5f26cd17ba6216bbe2a7d26d490-Abstract.html) (Jinsung Yoon, Daniel Jarrett and Mihaela van der Schaar, NeurIPS 2019; Developer of the method): another of the networks, and two tests for sequences that Keiki didn't take over.
- `7` [Training Generative Adversarial Networks with Limited Data](https://arxiv.org/abs/2006.06676) (Tero Karras, Miika Aittala, Janne Hellsten, Samuli Laine, Jaakko Lehtinen and Timo Aila, 2020; Developer of the method): what goes wrong with few examples, and what noise on the examples does.
- `6` [C-RNN-GAN: Continuous recurrent neural networks with adversarial training](https://arxiv.org/abs/1611.09904) (Olof Mogren, 2016; Developer of the method): music as rows that carry the time since the last tone. Keiki takes this idea from it.
- `6` [Keiki: Towards Realistic Danmaku Generation via Sequential GANs](https://arxiv.org/abs/2107.02991) (Ziqi Wang, Jialin Liu and Georgios N. Yannakakis, IEEE CoG 2021; Developer): the idea, the three networks, the three measures and one figure of results. The authors call their experiments preliminary. **Start here.**
- `5` [bullet_creation.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/logic/runtime/bullet_creation.py) (Wang, 2021; Developer: source code): what the 15 numbers of a row are, and their ranges. The [page on the interface](https://raw.githubusercontent.com/wiki/PneuC/Keiki/API-Docs.md) that the README promises still reads "Coming Soon".

## How it works

The steps from an example to a judged result. What the paper leaves open is filled in from the code.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1. Write | A person writes a pattern as a small program: a rule that says when to fire what, and its settings. There are 34, with about 30 lines of code each (our own count) | Content as a program | Developer (paper; code) | [Wang et al., 2021](https://arxiv.org/abs/2107.02991), [data_make.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/data_make.py) |
| 2. Record | The program runs without a screen. Each time it fires, one row is written: 15 numbers for a whole ring, fan or line of bullets, with the time since the last row | One event, one row | Developer (paper; code) | [Wang et al., 2021](https://arxiv.org/abs/2107.02991), [bullet_creation.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/logic/runtime/bullet_creation.py) |
| 3. Squeeze | Every number is moved into the range from 0 to 1. Most use only the part from 0.2 to 0.8 | Scaling | Developer (code) | [bullet_creation.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/logic/runtime/bullet_creation.py) |
| 4. Cut | A network sees the first 64 rows | Fixed length | Developer (paper; code) | [Wang et al., 2021](https://arxiv.org/abs/2107.02991), [dataset.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/generator/dataset.py) |
| 5. Vary | Each time an example is used, its program runs again with settings that are a little off: each gets noise of 5% of its value. So the rows still fit each other (our reading) | Noise in the settings, not in the rows | Developer (paper; code) | [Wang et al., 2021](https://arxiv.org/abs/2107.02991), [dataset.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/generator/dataset.py) |
| 6. Draw noise | 64 random numbers stand for a whole pattern. For two of the networks, waves are added whose length and start follow from these numbers. Nothing is drawn later, so one draw decides the whole pattern (our reading) | Periodic noise | Developer (paper; code) | [Wang et al., 2021](https://arxiv.org/abs/2107.02991), [PeriodicSpatialGAN, models.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/generator/PeriodicSpatialGAN/models.py) |
| 7. Train | Three networks learn in batches of 12, in 5,000 rounds over all examples. The one for time series is prepared for another 5,500 | [GAN](../../general/machine-learning.md) | Developer (paper; code) | [Wang et al., 2021](https://arxiv.org/abs/2107.02991), [TimeGAN, train.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/generator/TimeGAN/train.py) |
| 8. Read back | A result becomes shots again. Kinds and numbers of bullets are rounded, and offsets that are too small are set to zero | Repair by rounding | Developer (code) | [cm_danmaku.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/logic/danmaku/cm_danmaku.py), [bullet_creation.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/logic/runtime/bullet_creation.py) |
| 9. Play | The game fires row after row. A pattern ends three seconds after its last row | – | Developer (code) | [cm_danmaku.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/logic/danmaku/cm_danmaku.py) |
| 10. Measure | Three numbers for each result, 30 results at a time, are compared with those of the examples | [Expressive range](../../general/taxonomy.md) | Developer (paper) | [Wang et al., 2021](https://arxiv.org/abs/2107.02991) |

## What does a row hold?

The paper prints no list of the 15 numbers. This is what the code writes:

| Numbers | What they say | Range | Source |
| --- | --- | --- | --- |
| Kind, colour | One of 15 pictures of bullets, which also sets their size, and one of 6 colours | each a step on one scale from 0 to 1 | [bullet_creation.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/logic/runtime/bullet_creation.py) |
| Two for the place | Distance and direction from the boss | 0 to 250 pixels | [bullet_creation.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/logic/runtime/bullet_creation.py) |
| Direction | Where the first bullet flies, or the middle of the fan | 0 to 360 degrees | [bullet_creation.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/logic/runtime/bullet_creation.py) |
| Speed, extra speed at the start, braking | A bullet can start fast and settle at its own speed | up to 7 and 20 pixels a frame | [bullet_creation.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/logic/runtime/bullet_creation.py) |
| Number of bullets, angle of the fan, radius, length of a line, twist | The shape of one shot: a ring, a fan, or a straight or bent line | up to 60 bullets | [bullet_creation.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/logic/runtime/bullet_creation.py) |
| Aim | Not aimed, aimed at the player, or aimed at the place where the player was up to 100 frames ago | below 0.15, below 0.25, above | [bullet_creation.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/logic/runtime/bullet_creation.py) |
| Wait | Frames since the last row. Zero means "together with it" | 0 to 150 frames | [bullet_creation.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/logic/runtime/bullet_creation.py) |

The wait is the idea that Keiki takes from music. In C-RNN-GAN each tone carries the time since the last one, and a chord is a few tones with no time between them ([Mogren, 2016](https://arxiv.org/abs/1611.09904)). In Keiki's examples, 48% of the rows fire in the same frame as the row before (our own count, after [data_make.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/data_make.py)).

**What a row can't say:**

- **Nothing happens to a bullet once it flies,** apart from its braking. It can't turn, split or fire bullets of its own. In BulletML, the language that Kenta Cho wrote for such patterns, a bullet can change its direction and its speed and can fire ([BulletML reference](https://www.asahi-net.or.jp/~cs8k-cyu/bulletml/bulletml_ref_e.html), [`BUL-9`](../../specific/bullet-patterns/README.md#BUL-9)).
- **The game answers in one way only.** Aim is the only link to the player. A movement of the boss stands in the code, but only as a comment ([basis.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/logic/danmaku/basis.py)).
- **There's no "and so on".** A pattern stops after its 64 rows. For the examples the last row comes after 1 to 15 seconds, with a median of 3.6 (our own count, after [data_make.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/data_make.py)).

### The trace of a program

A spiral is one gun that turns by the same angle after each shot. BulletML can say just that: a direction may be given relative to the last shot ([BulletML reference](https://www.asahi-net.or.jp/~cs8k-cyu/bulletml/bulletml_ref_e.html)). In Keiki's rows the same gun writes a new direction each time, counted from straight down. The rule is gone and only its trace is left.

How much of a trace is it? In the first 64 rows, an example fires in 1 to 64 different directions, with a median of 26. But compare each shot with an earlier one, a fixed number of rows back, and 20 of the 34 examples get along with one or two different turns (our own count, after [data_make.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/data_make.py)). In the same way, only 7 of the 15 numbers change within an example, on average. Leave out where, in which direction and when, and half of the examples have at most four different rows.

So a network that gets such a table has to find out by itself how many guns are at work, which rows belong to which of them, and that each gun adds the same angle every time. A language says all this for free. What the table gives in return is that every pattern has the same size, and that small steps in the numbers are small steps in the pattern. That is what a GAN needs.

The demo writes such a table with a clockwork dandelion. Its rule, "10° farther each time", becomes 64 rows with 36 different directions. Then the rule or the finished table is changed by 5%. With the changed rule the seeds fly farther astray, and still they make a spiral. With the changed table they don't. The dandelion and the comparison are ours.

<div class="demo" data-demo="a-spiral-written-as-a-table" data-step="4" data-steps="1-7" markdown>

[Interactive demo: A spiral written as a table, steps 1 to 7](../../demos/a-spiral-written-as-a-table.html#step=4&steps=1-7)

</div>

**Two places where the last sentence isn't true:**

- **The circle is cut open.** 359 degrees and 1 degree are neighbours, but they stand at opposite ends of the scale. Where the cut lies between two examples, what stands halfway between them is wrong: the middle of 359 and 1 is 180. In 29 of the 34 examples the direction jumps by more than half a turn at least once from one row to the next (our own count, after [data_make.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/data_make.py)). Yi Zhou and colleagues show that networks learn turns badly in such a form, with up to 6 to 14 times the average error in one of their tests, which was about turns in space. For an angle in the plane, its sine and cosine together make a form without a cut ([Zhou et al., 2018](https://arxiv.org/abs/1812.07035)).
- **Kinds stand in a line.** The middle between kind 1 and kind 9 is kind 5, which has nothing to do with either. The code can also write kind and colour as a list of yes and no, with one place for each kind. None of the three training programs uses that ([dataset.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/generator/dataset.py), [TimeGAN, train.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/generator/TimeGAN/train.py)).

How much does the cut cost? The [demo](../../demos/which-way-does-the-lamp-turn.html) lets a small network guess where a lighthouse lamp flashes next. With plain numbers it's 41 degrees off on average, with sine and cosine 0.8. The cut also spoils lamps that never pass it: they are 37 degrees off, but only 0.7 if no lamp in the training passes north. Most of the harm lies in what the network must say, not in what it reads.

<div class="demo" data-demo="which-way-does-the-lamp-turn" data-step="3" data-steps="2-5" markdown>

[Interactive demo: Which way does the lamp turn next?, steps 2 to 5](../../demos/which-way-does-the-lamp-turn.html#step=3&steps=2-5)

</div>

Would the turn since the last row be a better number? For one lamp that turns evenly it's the best, 0.15 degrees off. With two lamps in one list it's 39 degrees off, because the turn from one lamp to the other has a cut of its own. It works again, with 0.13 degrees, once somebody writes down whose flash it is. Keiki's rows don't say which gun they belong to.

<div class="demo" data-demo="which-way-does-the-lamp-turn" data-step="8" data-steps="7-9" markdown>

[Interactive demo: Which way does the lamp turn next?, steps 7 to 9](../../demos/which-way-does-the-lamp-turn.html#step=8&steps=7-9)

</div>

[`ML-36`](../../general/machine-learning.md#ML-36) says to try two ways of writing before a long training. The paper doesn't say whether the authors did.

### Beside a search and a language

| | BulletML | Talakat | Keiki |  Source |
| --- | --- | --- | --- | --- |
| A pattern is | A tree of orders | A list of guns and a timetable | A table of shots | [BulletML reference](https://www.asahi-net.or.jp/~cs8k-cyu/bulletml/bulletml_ref_e.html), [Khalifa et al., 2018](https://arxiv.org/abs/1806.04718), [Wang et al., 2021](https://arxiv.org/abs/2107.02991) |
| Spiral | One turn, repeated | An angle that moves by a set step between two limits | A new direction in each row | [BulletML reference](https://www.asahi-net.or.jp/~cs8k-cyu/bulletml/bulletml_ref_e.html), [Khalifa et al., 2018](https://arxiv.org/abs/1806.04718), [bullet_creation.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/logic/runtime/bullet_creation.py) |
| Bullets that fire | Yes | Yes, guns can make guns | No | [BulletML reference](https://www.asahi-net.or.jp/~cs8k-cyu/bulletml/bulletml_ref_e.html), [Khalifa et al., 2018](https://arxiv.org/abs/1806.04718), [bullet_creation.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/logic/runtime/bullet_creation.py) |
| Aimed shots | Yes | No | Yes, also at an earlier place | [BulletML reference](https://www.asahi-net.or.jp/~cs8k-cyu/bulletml/bulletml_ref_e.html), [Khalifa et al., 2018](https://arxiv.org/abs/1806.04718), [bullet_creation.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/logic/runtime/bullet_creation.py) |
| Chance in the pattern | Yes, in any number | No | Only in the noise at the start | [BulletML reference](https://www.asahi-net.or.jp/~cs8k-cyu/bulletml/bulletml_ref_e.html), [Khalifa et al., 2018](https://arxiv.org/abs/1806.04718), [Wang et al., 2021](https://arxiv.org/abs/2107.02991) |
| Made for (our reading) | People | A search | A network | [BulletML reference](https://www.asahi-net.or.jp/~cs8k-cyu/bulletml/bulletml_ref_e.html), [Khalifa et al., 2018](https://arxiv.org/abs/1806.04718), [Wang et al., 2021](https://arxiv.org/abs/2107.02991) |

The authors think that patterns found by search "often look non-realistic", judging by four pictures of each kind ([Wang et al., 2021](https://arxiv.org/abs/2107.02991)). Talakat's authors asked for something else. Their search looks for fights that a simulated player survives, and names pretty patterns as work for later ([Khalifa et al., 2018](https://arxiv.org/abs/1806.04718)).

## Three networks, three ways to fail

| Network | What it was made for | What the paper reports | Source |
| --- | --- | --- | --- |
| Time-series GAN | Sequences. It learns step by step what follows what, and works on a compressed form of the rows | The most varied results and the most restless training. The authors guess that so complex a network needs more examples | [Wang et al., 2021](https://arxiv.org/abs/2107.02991), [Yoon et al., 2019](https://papers.nips.cc/paper_files/paper/2019/hash/c9efe5f26cd17ba6216bbe2a7d26d490-Abstract.html) |
| Periodic spatial GAN | Textures that repeat, such as honeycombs. It gets waves as part of its noise | Steadier, but each run gives one kind of pattern, or a few. It can write tables of any length | [Wang et al., 2021](https://arxiv.org/abs/2107.02991), [Bergmann et al., 2017](https://arxiv.org/abs/1705.06566) |
| Plain GAN (deep convolutional) | Pictures. It has no notion of a sequence and serves as the comparison | Farthest from the examples, and nearly the same pattern each time | [Wang et al., 2021](https://arxiv.org/abs/2107.02991) |

The paper's verdict rests on one figure, which shows the three measures during training, and on four pictures for each network ([Wang et al., 2021](https://arxiv.org/abs/2107.02991)). We read the figure once more, with the code beside it.

### A ceiling in the figure

The measure of the rate of fire is the number of shots divided by the length of the pattern ([Wang et al., 2021](https://arxiv.org/abs/2107.02991)). The code counts the length as all waits together, plus 180 frames, in which the last bullets can fly off ([game.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/game.py), [cm_danmaku.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/logic/danmaku/cm_danmaku.py)). With 64 shots it can't get higher than 64/180, or 0.356. That value means that there's no wait at all, and everything goes off in the same frame. The examples lie at 0.153 on average.

In the paper's figure, the curve of the time-series GAN lies at 0.35 again and again. It stays there from about round 660 to 860, and just below it from about 2,700 to 3,000 ([Wang et al., 2021](https://arxiv.org/abs/2107.02991), figure 2, top; read from the picture). In these stretches the network has lost all sense of time, and each of its patterns is one big bang.

The opposite can be seen in the middle of the figure. From about round 2,900 to 4,250, the momentum of the periodic GAN lies almost exactly on the line of the examples, with hardly any spread ([Wang et al., 2021](https://arxiv.org/abs/2107.02991), figure 2, middle). It seems to give nearly the same pattern again and again, and this one happens to have the average momentum (our reading). So a curve that lies on the line isn't a sign of quality by itself.

### A judge without lessons

In a GAN the generator learns from its judge, and the judge learns from both. The code of the time-series GAN works out three marks for its judge: how it did on the examples and on two kinds of results. It adds them up for the printout. But as we read the file, it never sends them back into the judge, as the two other programs do with theirs ([TimeGAN, train.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/generator/TimeGAN/train.py), [DCGAN, train.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/generator/DCGAN/train.py), [PeriodicSpatialGAN, train.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/generator/PeriodicSpatialGAN/train.py)). So this judge never learns to tell examples from results.

What is left that could teach the generator? One more rule, which the paper doesn't mention. For each place in the compressed table, the results should have the same average and the same spread as the examples ([TimeGAN, train.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/generator/TimeGAN/train.py)). The authors of the original method have the same rule in their program, and their main text doesn't mention it either ([Yoon, timegan.py](https://github.com/jsyoon0823/TimeGAN/blob/8f6181cb9b9d2fa0c930cd902411d9ac8a308e07/timegan.py), [Yoon et al., 2019](https://papers.nips.cc/paper_files/paper/2019/hash/c9efe5f26cd17ba6216bbe2a7d26d490-Abstract.html)). There, though, the judge does learn. The rule asks nothing about which number goes with which.

This is a reading of the public code. We don't know whether the figure was made with this version. Its settings were different, at least: the figure has a point every 20 rounds, and the programs save every 100 ([Wang et al., 2021](https://arxiv.org/abs/2107.02991), [TimeGAN, train.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/generator/TimeGAN/train.py)). But it matters for the paper's main result. The time-series GAN is called the most varied because its measures have the widest spread ([Wang et al., 2021](https://arxiv.org/abs/2107.02991)). In the public code, a wide spread is what this network, and only this one, is told to have. The program of the periodic GAN holds the same rule, with a comment that it is there against mode collapse, and doesn't use it ([PeriodicSpatialGAN, train.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/generator/PeriodicSpatialGAN/train.py)).

The three also got unequal amounts of practice. For every lesson of the judge, the generator of the plain GAN gets ten, that of the periodic GAN two, and that of the time-series GAN one ([DCGAN, train.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/generator/DCGAN/train.py), [PeriodicSpatialGAN, train.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/generator/PeriodicSpatialGAN/train.py), [TimeGAN, train.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/generator/TimeGAN/train.py)). The paper speaks of a "preliminary hyper-parameter tuning" and doesn't give these numbers ([Wang et al., 2021](https://arxiv.org/abs/2107.02991)). Which part of the differences comes from the kind of network and which from such settings can't be told.

## What can the three measures see?

The paper's measures, as the code works them out ([game.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/game.py)):

- **Rate of fire**: shots divided by length ([Wang et al., 2021](https://arxiv.org/abs/2107.02991)).
- **Momentum**: the weight of every bullet times its speed, added up over the screen, and averaged over time. A big bullet weighs 4 or 16 times as much as a middle one. Bullets within 16 pixels of the edge are left out ([game.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/game.py), [bullet_enums.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/logic/objects/bullet_enums.py)).
- **Coverage**: the share of all squares of 8 × 8 pixels that a bullet touches at any time during the pattern ([Wang et al., 2021](https://arxiv.org/abs/2107.02991)). The smallest kind of bullet isn't counted ([game.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/game.py)).

The authors say that these numbers "may not suffice" to tell a good pattern from a bad one, but that they can show how alike examples and results are ([Wang et al., 2021](https://arxiv.org/abs/2107.02991)). Can they? We rebuilt the measures. On the first 64 rows of the 34 published examples they give 0.153, 1,155 and 0.829, which is where the black lines in the paper's figure lie, as far as a picture can be read. Then we made fakes out of the same rows:

| What was measured | Rate of fire | Momentum | Coverage | Rows that go on as they began | Source |
| --- | --- | --- | --- | --- | --- |
| The 34 examples | 0.153 ± 0.051 | 1,155 ± 626 | 0.83 ± 0.16 | 73% | our own model, after [Wang et al., 2021](https://arxiv.org/abs/2107.02991) |
| The rows of an example, shuffled | 0.154 ± 0.052 | 1,175 ± 650 | 0.83 ± 0.16 | 4% | our own model, after [Wang et al., 2021](https://arxiv.org/abs/2107.02991) |
| An example with an error of 1% in every number | 0.153 ± 0.052 | 1,156 ± 642 | 0.89 ± 0.12 | 0% | our own model, after [Wang et al., 2021](https://arxiv.org/abs/2107.02991) |
| Average of two examples | 0.201 ± 0.063 | 1,388 ± 673 | 0.93 ± 0.09 | 18% | our own model, after [Wang et al., 2021](https://arxiv.org/abs/2107.02991) |
| Half and half: the beginning of one, then the middle of another | 0.144 ± 0.039 | 1,204 ± 457 | 0.92 ± 0.09 | 50% | our own model, after [Wang et al., 2021](https://arxiv.org/abs/2107.02991) |
| Each shot from any example | 0.135 ± 0.018 | 1,266 ± 206 | 0.99 ± 0.01 | 0% | our own model, after [Wang et al., 2021](https://arxiv.org/abs/2107.02991) |
| Each number from any example, out of its own column | 0.136 ± 0.019 | 1,422 ± 408 | 0.99 ± 0.01 | 0% | our own model, after [Wang et al., 2021](https://arxiv.org/abs/2107.02991) |
| For comparison: time-series GAN, periodic GAN, plain GAN | 0.19, 0.13, 0.09 | 1,900, 1,100, 450 | 0.95, 0.90, 0.68 | – | averages over the last 1,000 rounds, read from the picture, [Wang et al., 2021](https://arxiv.org/abs/2107.02991), figure 2 |

The first three columns give the average of a group, with its spread behind the ±.

- **Shuffled rows pass every time.** That isn't luck. The sum of all waits stays the same, so the rate of fire does, too. And each shot flies along its lines whether it's fired early or late, so the same squares are touched and the same momentum is added up. Only shots near the end can be cut off, because the clock stops three seconds after the last one. If it ran until the last bullet is gone, all three numbers would be exactly the same. Against its own original, a shuffled example differs by 0.2% in momentum and by 0.001 in coverage on average (our own model, after [Wang et al., 2021](https://arxiv.org/abs/2107.02991)). So the order of the shots, which makes the pattern, is just what these measures leave out.
- **A copier would be perfect.** A program that gives back the 34 examples, each equally often, hits every average and every spread exactly. The widest spread, which the paper takes as a sign of variety, says that the results differ from each other. It doesn't say that they're new (our own reading, after [Wang et al., 2021](https://arxiv.org/abs/2107.02991)). A later survey, with the first author among its writers, puts it carefully: a larger spread "possibly" means more diversity ([Li et al., 2024](https://arxiv.org/abs/2404.15192)).
- **What they do see is soup.** If every shot is drawn from another example, each result is a little of everything, and all are alike. The averages of the first two measures stay near, but the spread of the rate of fire falls to about a third. That is why one should always print the spread (our own model, after [Wang et al., 2021](https://arxiv.org/abs/2107.02991)).
- **Coverage notices fewer repeated lines, and not disorder.** An error of 1% in each number, too small for the other two, lifts it from 0.83 to 0.89. Most of that comes from the direction. With the error in that column alone it's 0.88, and in any other single column 0.85 at most (our own model, after [Wang et al., 2021](https://arxiv.org/abs/2107.02991)). Many examples shoot along the same lines again and again and leave the rest of the screen empty. With a little noise every shot takes a line of its own. Perfect order does the same. If each row of an example points a quarter of a degree farther round than the row before it did, the rows still go on as they began. Yet coverage rises to 0.90, and no higher if these rows are then shuffled (our own model, after [Wang et al., 2021](https://arxiv.org/abs/2107.02991)). The two better networks also lie above the examples for most of the training ([Wang et al., 2021](https://arxiv.org/abs/2107.02991), figure 2, bottom). Whether for this reason, we can't say.

**What would have seen it?** The last column is the simplest test that we could think of. A pattern goes on as it began: each row can be foretold from two earlier rows of the same gun by taking the same step again. In the second half of an example that works for 73% of the rows, and after shuffling for 4%. The authors of the time-series GAN have two better tests in their paper. One trains a new judge that has to tell real sequences from made ones. The other learns from made sequences to foretell the next step, and is tried on real ones ([Yoon et al., 2019](https://papers.nips.cc/paper_files/paper/2019/hash/c9efe5f26cd17ba6216bbe2a7d26d490-Abstract.html)). Mogren counted how often short runs of tones come back in the music ([Mogren, 2016](https://arxiv.org/abs/1611.09904)). All three look at order.

This is how a test should be tested, too. Martin Heusel and colleagues spoiled pictures more and more, with noise, blur and swirls, to see whether a new measure for pictures rose along with the damage. It did ([Heusel et al., 2017](https://arxiv.org/abs/1706.08500)).

In the demo a gardener judges the plans of a lawn sprinkler by three such meters. You can shuffle a plan, look for the worst order that still passes, and try a fourth meter, which has gaps of its own.

<div class="demo" data-demo="the-sprinkler-that-fools-three-meters" data-step="3" data-steps="2-7" markdown>

[Interactive demo: The sprinkler that fools three meters, steps 2 to 7](../../demos/the-sprinkler-that-fools-three-meters.html#step=3&steps=2-7)

</div>

**Settings.** The boss stands 72 pixels above the middle of a field of 384 × 448, and the player stands still 172 pixels below the middle. A bullet starts with its speed plus its extra speed, and its speed *v* changes in each frame by braking × (speed / *v* − 1), in steps short enough that *v* changes by a third at most. It's dropped when it's 8, 16 or 32 pixels outside, by its size. The kinds weigh 1 (tiny), 4 (middle), 16 (big) and 64 (giant), and cover no square, one, 2 × 2 and 6 × 6. A pattern lasts until 180 frames after its last shot, and is looked at for 1,000 frames at most, 91 of them before the first shot. "Noise" multiplies each of the 64 × 15 numbers by 1 + 0.01 *z*, where *z* comes from a bell curve that is cut off at 3. For the rows that point farther round, row *r* of an example gets *r* × *s* degrees more in its direction, where *s* lies between 1/8 and 3/8, drawn once for each example, to the left or the right (272 tables). With steps of up to three degrees coverage is 0.91. "Average" takes the middle of two tables, number by number, for all 561 pairs. "Half and half" takes rows 1 to 32 of one example and 33 to 64 of another, for all 1,122 ordered pairs. For "shots" each row is drawn from all 34 × 64, and for "numbers" each number from its column. The other groups have 3,000 tables each. The last column: for a distance *k* from 1 to 16, row *t* is foretold as row *t* − *k* plus the difference between rows *t* − *k* and *t* − 2*k*. It counts if all 15 numbers are right to within 0.005, going round the circle for angles. We take the best *k* for each table, and rows 33 to 64. The gap between examples and shuffled rows stays as wide with a limit of 0.002 or 0.02. Only the 0% for the error of 1% hangs on it: at 0.02 it's 39%. Two programs in different languages, with random numbers of their own, agree to within 0.002 in the rate of fire, 3% in momentum and 0.002 in coverage. For the same table they give the same result. A third, written for a last check, repeats the examples and five of the fakes. The examples come out the same, and the fakes within 2% but for chance. We also made 34 patterns of our own. Each has one or two guns that fire a ring of 3 to 24 bullets every 4 to 30 frames, at 1.2 to 3.5 pixels a frame, and turn by a fixed angle of up to 25 degrees. There, too, the shuffled ones couldn't be told from the originals.

## Is anything new made?

The paper doesn't say how near a result is to its nearest example. Nobody outside can look, since we found no results in the repository ([Keiki, README](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/README.md)). So the question stays open, and it's the first one to ask of a model that learned from 34 examples ([`ML-2`](../../general/machine-learning.md#ML-2)).

**Is 34 a small number?** It depends on what one counts.

- **For a judge it's very small.** With few examples, the judge learns them by heart, its answers become useless to the generator, and training falls apart. Karras and colleagues present it as progress that "only a few thousand" pictures are now enough ([Karras et al., 2020](https://arxiv.org/abs/2006.06676)).
- **For game content it's usual.** Volz and colleagues trained a GAN on a single level of Super Mario Bros. They slid a window over it, one column at a time, and got 173 training pictures ([Volz et al., 2018](https://arxiv.org/abs/1805.00728)). The periodic GAN learned from single pictures in the same way, by cutting pieces at random places ([Bergmann et al., 2017](https://arxiv.org/abs/1705.06566)).
- **Keiki uses only the beginning.** Each example is always its first 64 rows ([dataset.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/generator/dataset.py)). The published tables have 500 rows each. With a window that slides like the one over Mario, they would have given 14,858 pieces in place of 34. And the examples are programs that could run on (our own count, after [data_make.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/data_make.py)).

What Keiki does with its few examples is good, though. Noise goes into the settings of the program and not into the rows ([dataset.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/generator/dataset.py)). A gun then turns by 10.4 degrees in place of 10, but it does so every time. We tried both ways on 34 patterns of our own (see the settings above). With settings that are off by 5%, 95% of the rows go on as they began, as many as before. With 1% of noise in the finished numbers, none do (our own model, after [dataset.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/generator/dataset.py)). And a generator learns such noise along with the rest. Karras and colleagues give this very example: noise on the training pictures "leads to noisy results, even if there is none in the dataset" ([Karras et al., 2020](https://arxiv.org/abs/2006.06676)).

That points to a comparison that is missing. The authors own the 34 programs. The simplest generator is to run one of them with settings that are farther off, say by 20%. With our own patterns, 95% of the rows still go on as they began, and the three measures stay where they were (our own model, after [Wang et al., 2021](https://arxiv.org/abs/2107.02991)). A network has to beat that before it's worth its trouble. The paper doesn't try it ([Wang et al., 2021](https://arxiv.org/abs/2107.02991)). It's a common gap. When 7 published networks for recommending things to people were built again, 6 could often be beaten by simple methods ([Ferrari Dacrema et al., 2019](https://arxiv.org/abs/1907.06902)).

## Can a player survive it?

Nobody has shown it. The paper says that a simulated player exists, that the game is too slow for it, and that a test of whether results can be played should come later ([Wang et al., 2021](https://arxiv.org/abs/2107.02991)). In the code there is such a player, which looks ahead and decides anew every three frames, and a function that lets it play and says whether it was hit. No other part of the code calls that function ([A_star_agent.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/agents/A_star_agent.py), [game.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/game.py)).

So we asked the question for the examples and for fakes. 16 of the 34 examples have aimed shots in their first 64 rows. Their bullets depend on where the player has been, and there a complete search is out of reach. The other 18 can be searched completely: we follow all places that a player could be in, frame by frame, and cross out every place where a bullet hits.

| Made from the 18 examples without aim | A way exists at 1 pixel a frame | At 3.5 pixels a frame, with 8 pixels to spare | with 12 | with 16 | with 24 | Source |
| --- | --- | --- | --- | --- | --- | --- |
| The 18 examples | 100% | 100% | 100% | 83% | 39% | our own model, after [Wang et al., 2021](https://arxiv.org/abs/2107.02991) |
| Rows shuffled | 100% | 92% | 84% | 72% | 36% | our own model, after [Wang et al., 2021](https://arxiv.org/abs/2107.02991) |
| Error of 1% in every number | 100% | 93% | 88% | 79% | 40% | our own model, after [Wang et al., 2021](https://arxiv.org/abs/2107.02991) |
| Average of two | 100% | 92% | 73% | 50% | 21% | our own model, after [Wang et al., 2021](https://arxiv.org/abs/2107.02991) |
| Half and half | 100% | 100% | 100% | 66% | 19% | our own model, after [Wang et al., 2021](https://arxiv.org/abs/2107.02991) |
| Each shot from any example | 100% | 98% | 82% | 6% | 0% | our own model, after [Wang et al., 2021](https://arxiv.org/abs/2107.02991) |
| Each number from any example | 98.5% | 88% | 56% | 8% | 0% | our own model, after [Wang et al., 2021](https://arxiv.org/abs/2107.02991) |

- **A way through is nearly always there.** At 1 pixel a frame, about a quarter of the speed that the game allows ([player.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/logic/objects/player.py)), 3 of our 1,218 tables were closed on our grid, all from the last row. At 2 pixels a frame none was. This is the best that any player could do, somebody who has seen the whole pattern before it starts.
- **So "can it be survived?" is too weak a question here.** We asked how much larger every bullet could be, on all sides, until the last way closes for a player with 3.5 pixels a frame. All 18 examples leave 12 pixels. After shuffling 84% do, though the shots are the same. Of the averages of two examples 73% do, and of the tables made from single numbers 56%. (All our own model, after [Wang et al., 2021](https://arxiv.org/abs/2107.02991).)
- **Coverage does say something about it.** The paper reads high coverage as more difficult ([Wang et al., 2021](https://arxiv.org/abs/2107.02991)). In our tables, more coverage does go with less room. The rank correlation is −0.7 over all tables, and −0.5 among the 18 examples. But the scale ends too early. 7 of the 34 examples already touch 99.5% of the squares or more. Among the tables of the search that do, 540 of them, the room still runs from under 4 pixels to 32. Talakat's authors looked at a similar number and found that it "does not appear to be a good analog for difficulty" ([Khalifa et al., 2018](https://arxiv.org/abs/1806.04718), [`BUL-6`](../../specific/bullet-patterns/README.md#BUL-6)).

**What this can't say.** How hard any of these patterns is for a person, who sees a bullet only when it's fired. And nothing about what the networks made, because it isn't public.

**Settings.** The player starts at the place given above when the first shot goes off, and may move in any direction, up to 180 pixels to each side, 208 down and 192 up from the middle. The player's own radius is 2 pixels, and the bullets have those of the game, from 2.4 to 15 ([bullet_creation.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/logic/runtime/bullet_creation.py)). Within 30 pixels of the boss the player is hit, too. In each frame the player moves, then the hits are checked, then the bullets move. We keep a grid of places half a pixel apart, and a step reaches every point of it within the player's speed. The end is 180 frames after the last shot. Each kind of fake has 200 tables. A second program, written in another language, gave the same answer, to the frame, in all 144 cases that we compared. A third, written for a last check, finds the same shares for the 18 examples. For 72 new tables each of three kinds of fakes its shares differ from the table by 8 points at most, which is chance.

The demo asks both questions of a brook full of pumpkins. All of its 9,000 brooks with 30 pumpkins have a way, but the room goes from under 1 cm to 50. Then the duckling swims in mist. If it sees one second ahead, a brook must leave about 17 cm for nine of ten to get through. The brook and its rules are the demo's own.

<div class="demo" data-demo="how-much-room-for-the-duckling" data-step="7" data-steps="1-10" markdown>

[Interactive demo: how much room for the duckling, steps 1 to 10](../../demos/how-much-room-for-the-duckling.html#step=7&steps=1-10)

</div>

## Where the paper and the code differ

| Point | In the paper | In the code | Source |
| --- | --- | --- | --- |
| Length of a pattern | "Duration" | All waits, plus 180 frames | [Wang et al., 2021](https://arxiv.org/abs/2107.02991), [game.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/game.py), [cm_danmaku.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/logic/danmaku/cm_danmaku.py) |
| Momentum | All bullets on the screen | Not those near the edge | [Wang et al., 2021](https://arxiv.org/abs/2107.02991), [game.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/game.py) |
| Coverage | Touched by "any bullet" | Not by the smallest kind | [Wang et al., 2021](https://arxiv.org/abs/2107.02991), [game.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/game.py) |
| Rules for the time-series GAN | Three: rebuild the rows, foretell the next step, deceive the judge | A fourth, for average and spread. The judge gets no lessons | [Wang et al., 2021](https://arxiv.org/abs/2107.02991), [TimeGAN, train.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/generator/TimeGAN/train.py) |
| Length of its noise | 10 steps, for both networks with waves | 64 steps, one for each row. 10 are used for the periodic GAN, which makes 64 rows out of them | [Wang et al., 2021](https://arxiv.org/abs/2107.02991), [TimeGAN, train.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/generator/TimeGAN/train.py), [PeriodicSpatialGAN, train.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/generator/PeriodicSpatialGAN/train.py) |
| Samples during training | 30 results every 20 rounds | By default 50, 30 and 50 results every 100 rounds | [Wang et al., 2021](https://arxiv.org/abs/2107.02991), [TimeGAN, train.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/generator/TimeGAN/train.py), [PeriodicSpatialGAN, train.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/generator/PeriodicSpatialGAN/train.py), [DCGAN, train.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/generator/DCGAN/train.py) |
| A round | An "iteration" | Once through all 34 examples, in three batches | [Wang et al., 2021](https://arxiv.org/abs/2107.02991), [DCGAN, train.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/generator/DCGAN/train.py) |

None of this changes the idea of the paper. But somebody who rebuilds it from the text alone gets other curves. Without the 180 frames, for one, the examples' rate of fire would be 0.317 and not 0.153 (our own count, after [data_make.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/data_make.py)).

## What came after

We found four works that cite the paper by the end of 2026, by the index [OpenAlex](https://api.openalex.org/works?filter=cites:W3183037216), and no later network for bullet patterns. Two of the four are surveys with Wang and Liu among the authors. One describes Keiki as the platform that turns patterns into vectors, "convenient" for machine learning, beside Talakat for search by grammar ([Hu et al., 2023](https://arxiv.org/abs/2304.13269)). The other uses it as an example of measuring variety by the spread ([Li et al., 2024](https://arxiv.org/abs/2404.15192)).

Wang and Liu went on with other means. In a paper of 2024 with two more authors, a generator for Super Mario levels learns by trial and reward. It loses points for each piece that a simulated player can't get through, and variety is a goal of the training itself, not something read off afterwards ([Wang et al., 2024](https://proceedings.iclr.cc/paper_files/paper/2024/hash/816f1378f10d0358197fdab27f80c8bd-Abstract-Conference.html)). Both were open ends in 2021. That one led to the other is our reading, not the authors' words.

**What the sources don't say.** How often each network was trained, and whether a second run looked the same. How the four pictures of each network were chosen. How long the training took. What the distances between examples and results are, although the paper names a way to measure them. And whether anybody has played the results.

## Versions

| Version | What changed | Source |
| --- | --- | --- |
| Code, 30 May to 3 June 2021 | The platform, the 34 examples and the three training programs. The batch size of the plain GAN then goes from 8 to 12, the paper's number | [DCGAN, train.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/generator/DCGAN/train.py), [Keiki, README](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/README.md) |
| README, 5 July 2021 | The last change so far | [Keiki, README](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/README.md) |
| Paper, 7 July 2021 | The only version on arXiv | [Wang et al., 2021](https://arxiv.org/abs/2107.02991) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Test your measures on content that you have spoiled on purpose. Shuffle it, mix two pieces, draw every number for itself. If the spoiled content passes, the measures don't look at what you care about | [`ML-38`](../../general/machine-learning.md#ML-38); the other way round it's [`DESIGN-38`](../../specific/game-design/README.md#DESIGN-38) | [Wang et al., 2021](https://arxiv.org/abs/2107.02991), [Heusel et al., 2017](https://arxiv.org/abs/1706.08500) |
| Write a sequence down as what changes: the turn since this gun's last shot, not the direction. And don't cut a circle open | [`ML-36`](../../general/machine-learning.md#ML-36) | [bullet_creation.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/logic/runtime/bullet_creation.py), [Zhou et al., 2018](https://arxiv.org/abs/1812.07035) |
| Cut many overlapping pieces from a few long examples, and not only the beginning | [`ML-40`](../../general/machine-learning.md#ML-40) | [Volz et al., 2018](https://arxiv.org/abs/1805.00728), [Bergmann et al., 2017](https://arxiv.org/abs/1705.06566) |
| If your examples come from programs, vary the settings of the programs. Noise in the finished numbers breaks the pattern, and the model learns the noise | [`ML-39`](../../general/machine-learning.md#ML-39); compare [`ML-29`](../../general/machine-learning.md#ML-29) | [dataset.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/generator/dataset.py), [Karras et al., 2020](https://arxiv.org/abs/2006.06676) |
| Compare a learned generator with the simplest one that you could have built from the same material, such as the examples with looser settings | [`ML-41`](../../general/machine-learning.md#ML-41) | [Wang et al., 2021](https://arxiv.org/abs/2107.02991), [Ferrari Dacrema et al., 2019](https://arxiv.org/abs/1907.06902) |
| Say how near each result is to its nearest example. A wide spread shows that results differ, not that they are new | [`ML-2`](../../general/machine-learning.md#ML-2), [`ML-34`](../../general/machine-learning.md#ML-34) | [Wang et al., 2021](https://arxiv.org/abs/2107.02991), [Li et al., 2024](https://arxiv.org/abs/2404.15192) |
| Work out the highest and lowest value that a measure can take, and look for curves that stick to it | [`ML-38`](../../general/machine-learning.md#ML-38); compare [`TAX-7`](../../general/taxonomy.md#TAX-7) | [Wang et al., 2021](https://arxiv.org/abs/2107.02991), [game.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/game.py) |
| Publish raw results and the trained model with the code, and make your own figure again from the public version. Here the line of the examples can be made again, and the curves of the networks can't be compared with anything | [`TAX-93`](../../general/taxonomy.md#TAX-93), [`ML-37`](../../general/machine-learning.md#ML-37) | [Keiki, README](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/README.md), [game.py](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/game.py) |
| Don't ask only whether a way through exists. Ask how much room it leaves | [`BUL-3`](../../specific/bullet-patterns/README.md#BUL-3), [`BUL-6`](../../specific/bullet-patterns/README.md#BUL-6) | our own model, after [Wang et al., 2021](https://arxiv.org/abs/2107.02991) and [Khalifa et al., 2018](https://arxiv.org/abs/1806.04718) |

## Open-source implementations

- `5` [Keiki](https://github.com/PneuC/Keiki/blob/9774c801e3d928d928cff40bbf197a8a421e939a/README.md) (Ziqi Wang, Python; no licence, so ask before you use more than you read): the game, the 34 programs, the tables made from them, and the three training programs. The README names the versions that it was tested with.

## Tutorials and further reading

- `7` [Evolving Mario Levels in the Latent Space of a Deep Convolutional Generative Adversarial Network](https://arxiv.org/abs/1805.00728) (Vanessa Volz, Jacob Schrum, Jialin Liu, Simon M. Lucas, Adam Smith and Sebastian Risi, 2018): how 173 training pictures come out of one level.
- `7` [On the Continuity of Rotation Representations in Neural Networks](https://arxiv.org/abs/1812.07035) (Yi Zhou, Connelly Barnes, Jingwan Lu, Jimei Yang and Hao Li, 2018): why some ways of writing a turn are hard to learn, and which are better.
- `6` [Measuring Diversity of Game Scenarios](https://arxiv.org/abs/2404.15192) (Yuchen Li, Ziqi Wang, Qingquan Zhang, Bo Yuan and Jialin Liu, 2024): a survey of ways to say how different generated levels are, with what each one misses.
