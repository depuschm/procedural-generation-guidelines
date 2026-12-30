# Electric Sheep: moving pictures bred by votes

Electric Sheep is a free screen saver, not a game. When a computer goes to sleep, it shows slow, glowing shapes that turn and melt into each other. Each of these short films is called a *sheep*. Many computers draw them together, frame by frame, and the people who watch can vote for the ones they like. The votes decide which sheep have children ([Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf), [Electric Sheep, FAQ](https://electricsheep.org/faq/)). Scott Draves wrote the first version in 1999 ([Draves, History](https://scottdraves.com/history.html)). The pictures are *fractal flames*, which Draves had invented in 1991, and whose method he later wrote down with Erik Reckase ([Draves and Reckase, 2008](https://flam3.com/flame_draves.pdf)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

Draves names Karl Sims's [pictures bred from formulas](../genetic-images/README.md) as the inspiration for letting people choose ([Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf)).

A maker of games can learn two things here. One is how a few hundred numbers become a rich picture, and how a program throws away the dull ones. The other is what happens when a crowd steers a generator. Five points make the page worth reading:

- **The logarithm makes the picture.** On a straight scale, two thirds of the pixels that the program hits would stay black in our own measurement of small pictures, and more in large ones. On a logarithmic one none do ([Draves and Reckase, 2008](https://flam3.com/flame_draves.pdf), and this page's own model).
- **A simple test throws away the bad throws.** In 2004 it refused 43% of the random sheep ([Draves, 2007](https://draves.org/aoae07/draves-aoae07.pdf)). By our reading only one of the three limits in today's program does any real work, and the test looks at a single moment of a moving picture ([flam3-genome.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/flam3-genome.c)).
- **One step seems to have stopped working in 2010.** A pair of brackets moved. By our reading, the program that picks the best of 100 colourings has never found a better one since ([palettes.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/palettes.c), [palettes.c before 18 November 2010](https://github.com/scottdraves/flam3/blob/ac95d6e4736aaf8a5b19f11004621e858e16e3a8/src/palettes.c)).
- **Votes amplify what people make.** Sheep designed by hand got twice the average rating, bred ones nearly the average, and random ones a sixth of it (this page's own count, after [165.xml](https://draves.org/evomusart05/165.xml)).
- **A rating says little about the genome.** In the author's own data, 107 sheep are exact copies of a parent. The originals had a highest rating of 22.6 on average, the copies 1.1 ([below](#do-children-take-after-their-parents), this page's own count, after [165.xml](https://draves.org/evomusart05/165.xml)).

**Terms.** A *genome* is the list of numbers that makes one sheep. A *function* here is a rule that moves a point of the plane to another place; the programs call it an *xform*. *Variations* are the ready-made bends that a function mixes. A *flock* is the set of sheep that are alive, and a *generation* is everything between two resets of the server, not one round of breeding ([Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf)).

**A note on evidence.** The paper of 2005 and the chapter of 2007 describe the server, with numbers from 2004 (Developer). The program that draws flames, flam3, is under the GNU GPL, version 3 or later, and the screen saver under version 2 or later. We read both as text, at fixed commits of September and April 2026, ran nothing and copied nothing (Developer: code; what it does is this page's reading). The server isn't in these repositories. But the [page of the paper](https://draves.org/evomusart05/) offers the "raw XML database" of the flock of 2004 (Developer: data). *This page's own* marks counts in it, sums, and [models](#how-the-models-were-made), all with code of our own. Names of designers in the file were used only to tell posted sheep from others. The page shows no sheep: the [archive](https://electricsheep.com/archives/) has them.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Scott Draves, since 1999, with many volunteers. Erik Reckase has looked after the flame program with him since 2005 (Developer) | [Draves, History](https://scottdraves.com/history.html), [Electric Sheep, credits](https://electricsheep.org/credits/), [Draves and Reckase, 2008](https://flam3.com/flame_draves.pdf) |
| Generates | Pictures and short looping films ([textures](../../specific/textures/README.md), [animation](../../specific/animation/README.md)) | [Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf) |
| When | All the time, on the computers of the people who watch. Each frame goes to another computer | [Draves, 2007](https://draves.org/aoae07/draves-aoae07.pdf) |
| Seed | None that is shown. A sheep is kept as its genome, in a text file, so it can be drawn again at any size (Developer) | [Draves, 2007](https://draves.org/aoae07/draves-aoae07.pdf), [parser.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/parser.c) |
| Approach | Search with people as judges ([search-based](../../general/search-based.md)), fed by random genomes that pass a [test](../../general/taxonomy.md#TAX-4) and by designs made by hand | [Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf) |
| Today | The old site calls Infinidream the "Next Generation Electric Sheep". The repository of the screen saver has been "an archive only" since April 2026 (Developer) | [electricsheep.org](https://electricsheep.org/), [electricsheep, readme](https://github.com/scottdraves/electricsheep/blob/d63a51aee34b642eea3a9d5e300af84ebd0fa91f/readme.txt) |

## Adopted references

- `9` [The Fractal Flame Algorithm](https://flam3.com/flame_draves.pdf) (Scott Draves and Erik Reckase, September 2003, last revised November 2008; Developer): the whole method, from the functions to the logarithm, colour, symmetry, smoothing and motion blur, with the formulas of 49 variations. **Start here.**
- `8` [Evolution and Collective Intelligence of the Electric Sheep](https://draves.org/aoae07/draves-aoae07.pdf) (Scott Draves, chapter in *The Art of Artificial Evolution*, 2007, author's copy; Developer): the server, the genetic code, what had changed since 2005 and why, and the first results of picking by hand.
- `8` [The Electric Sheep Screen-Saver: A Case Study in Aesthetic Evolution](https://draves.org/evomusart05/evomusart05draves.pdf) (Scott Draves, EvoMUSART 2005, author's copy; Developer): the rules of the flock in 2004, and what 90 days of votes say about it.
- `7` [The Aesthetics and Fractal Dimension of Electric Sheep](https://sprott.physics.wisc.edu/pubs/paper303.htm) (Scott Draves, Ralph Abraham, Pablo Viotti, Frederick David Abraham and Julian Clinton Sprott, 2008; Developer): how thin or full the liked sheep are, for 6,396 sheep of one generation. The page has the abstract and leads to the publisher. The full paper stood on the same site until December 2026 and was read there.
- `7` [Database of generation 165](https://draves.org/evomusart05/165.xml) (Scott Draves, 13 October 2004, 5.9 megabytes of XML; Developer: data): all sheep of five months with parents, times, ratings and genomes. The counts on this page come from it.
- `7` [flam3-genome.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/flam3-genome.c) (flam3, commit 1cdfc77 of 11 September 2026, GPL 3 or later; Developer: source code): the test for new genomes, their framing, and the loops and transitions.
- `7` [flam3.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/flam3.c) (the same commit; Developer: source code): random genomes, seven kinds of mutation and three of crossover.
- `6` [Logarithmic Mating](https://draves.org/blog/archives/000301.html) (Scott Draves, 24 June 2005; Developer): one short post on why a few favourites had most of the children.
- `6` [History](https://scottdraves.com/history.html) (Scott Draves, 2008 to 2009; Developer): the story in the first person, with a frank word on what voters like.
- `6` [Experimental Study of Inequality and Unpredictability in an Artificial Cultural Market](https://www.princeton.edu/~mjs3/salganik_dodds_watts06_full.pdf) (Matthew J. Salganik, Peter Sheridan Dodds and Duncan J. Watts, *Science*, 2006, author's copy; Analysis): eight separate crowds and the same 48 songs, to see how much of a success is luck.

## How it works

Steps 1 to 9 are the way from numbers to a film, 10 to 15 the way of a flock. The rows on the flock hold for generation 165, in 2004, unless they say otherwise.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **A genome is a handful of functions.** A random one has two to six. Each function turns, stretches and shifts the plane by six numbers, and then bends it by one or more variations, such as a sine, a swirl or a turning inside out. There were 18 variations in 2004 and there are 99 in today's code | A picture as a set of functions, from Barnsley's iterated function systems | Developer (papers, code) | [Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf), [flam3.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/flam3.c), [Draves and Reckase, 2008](https://flam3.com/flame_draves.pdf) |
| 2 | **Let one point jump.** Start anywhere, pick a function at random, move the point, and mark where it lands. Repeat this many millions of times. The first jumps aren't drawn, until the point has settled. The marks gather on one shape | The chaos game | Developer (paper) | [Draves and Reckase, 2008](https://flam3.com/flame_draves.pdf) |
| 3 | **Survive the bad cases.** Nothing makes sure that the functions shrink the plane. If a point flies off beyond ten billion or stops being a number, the code puts it back at a random spot near the middle | A guard in place of a proof | Developer (code) | [variations.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/variations.c) |
| 4 | **Colour by origin.** The point carries a third number. Every function pulls it halfway towards its own colour, so the last jump counts most. The number is looked up in a palette. So each part of the shape keeps its colour while it moves | A third coordinate as colour | Developer (paper) | [Draves and Reckase, 2008](https://flam3.com/flame_draves.pdf) |
| 5 | **Count, then take the logarithm.** Each pixel counts its hits and adds up their colours. All its values are then scaled by the same factor, log of the hits divided by the hits ([below](#why-the-logarithm)) | Tone mapping | Developer (paper) | [Draves and Reckase, 2008](https://flam3.com/flame_draves.pdf) |
| 6 | **Smooth where there is little.** Every pixel is blurred by a kernel whose width falls as its count rises. Dense parts stay sharp, and thin ones lose their grain | Density estimation | Developer (paper) | [Draves and Reckase, 2008](https://flam3.com/flame_draves.pdf) |
| 7 | **Turn it.** Over 128 frames the matrix of each function makes one full turn. After that everything is back where it began, so the film loops without a seam. Played at 23 frames a second, it takes 5.5 seconds | A loop by construction | Developer (papers) | [Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf), [Draves, 2007](https://draves.org/aoae07/draves-aoae07.pdf) |
| 8 | **Lead over to the next one.** A transition is another 128 frames, in which one genome is slowly changed into the other. Three of them are made for every new sheep, so three quarters of all frames belong to transitions (this page's own sum) | Interpolating the recipe, not the pictures | Developer (papers) | [Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf), [Draves, 2007](https://draves.org/aoae07/draves-aoae07.pdf) |
| 9 | **Share out the frames.** Each frame goes to another computer. When all have come back, the server joins them to a film, and the sheep is born | Rendering by volunteers | Developer (paper) | [Draves, 2007](https://draves.org/aoae07/draves-aoae07.pdf) |
| 10 | **Fill the queue.** If fewer than 12 sheep are waiting, the server makes new ones: by plan a quarter random, the rest half mutants and half crossings. Designs posted by people join the same queue, and their pictures aren't tested | Four sources | Developer (paper) | [Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf) |
| 11 | **Send out the favourites first.** The program on each computer fetches the sheep with the best rating before the others. That is still so in the last version | Ranking what people see | Developer (paper, code) | [Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf), [SheepDownloader.cpp](https://github.com/scottdraves/electricsheep/blob/d63a51aee34b642eea3a9d5e300af84ebd0fa91f/client_generic/ContentDownloader/SheepDownloader.cpp) |
| 12 | **Vote.** The up arrow adds one to the rating of the sheep on the screen, and the down arrow takes one away. From July 2004 a user had ten votes a day. By 2009 it was four | People as the score | Developer (paper, post) | [Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf), [Survey results, 15 March 2009](https://draves.org/blog/archives/000617.html) |
| 13 | **Forget.** Every day all ratings are divided by four and rounded down. A rating of 3 is gone by the next day | Ageing scores | Developer (paper) | [Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf) |
| 14 | **Pick parents** at random, by rating. A sheep without a vote has no chance. At first the chance grew in step with the rating, and since June 2005 with log2(1 + rating) ([below](#winner-takes-all)) | Weighted choice | Developer (papers, post) | [Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf), [Draves, 2007](https://draves.org/aoae07/draves-aoae07.pdf), [Draves, 24 June 2005](https://draves.org/blog/archives/000301.html) |
| 15 | **Make room.** There is space for 28 sheep. Each birth removes the one with the lowest rating, and among equals the oldest | Steady state: one in, one out | Developer (paper) | [Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf) |

## Why the logarithm

A jumping point hits some pixels a few times and others many thousand times. The authors found that these counts follow a power law, and that with a straight scale "most of the image is very dark, and information is lost". The logarithm lets the eye tell 3,000 hits from 5,000 in one place and 30 from 50 in another ([Draves and Reckase, 2008](https://flam3.com/flame_draves.pdf)).

How much is lost? We drew 100 random flames of our own at 400 × 400 pixels with 100 jumps for each pixel. The densest pixel had 830 times as many hits as the middle one (the median of the 100 pictures). What a screen with 256 steps of brightness would show of the pixels that were hit:

| Scale | Pixels that were hit and stay black | Source |
| --- | --- | --- |
| Straight, up to the densest pixel | 67% on average | this page's own model, after [Draves and Reckase, 2008](https://flam3.com/flame_draves.pdf) |
| Straight, and the densest 1% may burn out | 29% | this page's own model, after [Draves and Reckase, 2008](https://flam3.com/flame_draves.pdf) |
| Logarithm | 0% | this page's own model, after [Draves and Reckase, 2008](https://flam3.com/flame_draves.pdf) |

The share isn't a constant. It differs much from flame to flame, and it grows with the picture. For the first garden of the demo below it is 32% at 100 × 100 pixels, 69% at 400 × 400 and 87% at 1,600 × 1,600, with equally many jumps for each pixel. More jumps don't help.

People who plot large sets of points meet the same trouble. The makers of Datashader, a plotting tool, warn that thinly scattered points can be "missed entirely". They try a logarithm first, and then prefer to give each grey about the same number of pixels ([Datashader, Plotting Pitfalls](https://datashader.org/user_guide/Plotting_Pitfalls.html)).

<div class="demo" data-demo="one-firefly-a-whole-picture" data-step="5" data-steps="4-7" markdown>

[Interactive demo: One firefly, a whole picture, steps 4 to 7](../../demos/one-firefly-a-whole-picture.html#step=5&steps=4-7)

</div>

Two details are easy to miss:

- **Scale the colour by the brightness, not each channel by itself.** The logarithm of red, green and blue taken one by one "grossly alters the colors". The factor comes from the count, and all three get the same ([Draves and Reckase, 2008](https://flam3.com/flame_draves.pdf)).
- **It looks solid, and isn't.** Where a branch with 1,000 hits crosses one with 100, the sum is hardly brighter than the first alone. So the denser branch seems to lie in front. The authors call this "a 3D illusion" ([Draves and Reckase, 2008](https://flam3.com/flame_draves.pdf)).

## Is it any good? The test for new genomes

Chance fills most of the list. For a random sheep of 2004, all six numbers of each matrix came from the even range between −1 and 1, and each function got one variation at full strength ([Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf)). The authors don't promise that such a set works. Their advice is to "simply accept that some parameter sets result in better images than others, and some result in degenerate images" ([Draves and Reckase, 2008](https://flam3.com/flame_draves.pdf)).

So the server looked at a small picture of each new genome and tried again if it was "too dark or too bright". In a test run it took 177 tries to get 100 random genomes that passed, so 43% were refused. Mutants and crossings went through the same test. Posted designs didn't ([Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf)).

Today's program shows what such a test looks like. It draws 128 × 128 pixels with one jump for each pixel, and refuses the picture in three cases: if its average is under 20 on the scale to 255, if fewer than 1% of the pixels are pure black, or if more than 5% are pure white. It tries ten times. After that it prints a warning and takes the last one, good or bad ([flam3-genome.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/flam3-genome.c)). The README promises 50 tries, but the code says 10 ([flam3, README](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/README.txt), [flam3-genome.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/flam3-genome.c)).

We built a small copy of this test with code of our own, and gave it random genomes. One thing is changed at a time:

| Random genomes | Refused | Source |
| --- | --- | --- |
| Draves's own test run, 2004 | 43% | [Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf) |
| Recipe of 2004, 18 variations | 56% | this page's own model, after [Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf) and [flam3-genome.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/flam3-genome.c) |
| The same, and a quarter of them made symmetric | 49% | this page's own model, after [flam3.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/flam3.c) and [flam3-genome.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/flam3-genome.c) |
| Recipe of 2004 with 2, 3, 4 and 6 functions | 84%, 63%, 40%, 19% | this page's own model, after [Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf) and [flam3-genome.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/flam3-genome.c) |
| Today's recipe, limited to the same 18 variations | 76% | this page's own model, after [flam3.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/flam3.c) and [flam3-genome.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/flam3-genome.c) |

The model comes near the count of 2004, whose limits we don't know. What it shows about the test:

- **Only one limit does the work.** With one jump for each pixel, about 37% of the pixels stay black even if the jumps are spread evenly over the whole square. So the limit for too little black can't be broken, by our reading. Too much white refused fewer than one genome in a thousand, except with very bright palettes. What the test really asks is whether enough of the middle is lit ([flam3-genome.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/flam3-genome.c), and this page's own sum).
- **It judges the palette as much as the shape.** With palettes of brightness 0.25, 0.38, 0.5 and 0.75, it refuses 76, 41, 29 and 23% of the symmetric recipe. Those that come with the program have 0.38 on average (this page's own model and count, after [flam3-genome.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/flam3-genome.c) and [flam3-palettes.xml](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/flam3-palettes.xml)).
- **It looks at one moment.** The test draws the first frame. In our model 31% of the genomes that pass have a moment later in their loop at which they would fail, and 10% of all their frames would. In the demo's gardens it is 47%. With four looks, spread over the turn, 20% still slip through, and with nine 8%. More than half of these dark moments come from the camera, which stands still while the picture shrinks or moves away. A second look at the same frame changed the verdict in only 1.6% (this page's own model, after [flam3-genome.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/flam3-genome.c)).
- **It looks at another view.** The program first frames the new genome, with the thinnest 1% cut off on each side. Then it sets the camera of the test back to the square from −1 to 1, and writes the framed version to the file. In our model with today's recipe, 23% of the genomes that pass would fail in the view in which they are stored (this page's reading of [flam3-genome.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/flam3-genome.c), and own model).
- **Ten tries are few for a strict test.** With 76% refused, all ten fail in 6% of cases, with 43% in 1 of 4,600 (this page's own sum, after [flam3-genome.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/flam3-genome.c)).

<div class="demo" data-demo="one-firefly-a-whole-picture" data-step="10" data-steps="9-10" markdown>

[Interactive demo: One firefly, a whole picture, steps 9 to 10](../../demos/one-firefly-a-whole-picture.html#step=10&steps=9-10)

</div>

None of this makes it a bad test. It is cheap, and it removes empty pictures. Beauty is left to the voters.

### The step that can't say yes

The same program has a second judge. *Improve colours* gives the functions new colours 100 times, draws each version small, and keeps the one that uses most of 1,000 cells of the colour space ([palettes.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/palettes.c)). The changelog names it in November 2005 ([flam3, README](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/README.txt)).

The score is a share: cells used, divided by 1,000. Until November 2010 the code turned the first number into a decimal and then divided. A [commit of 18 November 2010](https://github.com/scottdraves/flam3/commit/26f5c53f097f58cbd11e00c30c31e1dfec3ece7b) put a bracket round the division. It was about something else. Since then two whole numbers are divided first, and whole numbers drop the rest: 412 cells out of 1,000 give 0. Every colouring scores 0, none beats the first, and the first one is kept ([palettes.c before 18 November 2010](https://github.com/scottdraves/flam3/blob/ac95d6e4736aaf8a5b19f11004621e858e16e3a8/src/palettes.c), [palettes.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/palettes.c)).

This is our reading of the code, and we haven't found a word about it anywhere. If it's right, the step has done nothing in all four versions that are tagged in the repository, 3.0.1 to 3.1.1. Nothing crashes and nothing looks wrong ([flam3-genome.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/flam3-genome.c), [flam3.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/flam3.c), [palettes.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/palettes.c)). Whether the server used this step after 2010 we don't know.

## A film that ends where it began

The rotation needs no new numbers, works for every genome, and returns by itself. It also sets limits:

- **One motion for all.** In 2004 all functions of all sheep turned once per loop at the same speed, 2.8 degrees a frame. What differs is what the turn does to the shape (this page's own sum, after [Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf)). Since March 2009 a designer can let other numbers swing as well. They swing a whole number of times per loop and are back at zero at its end, so the film still closes. Random genomes don't use it ([flam3, README](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/README.txt), [interpolation.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/interpolation.c), [flam3.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/flam3.c)).
- **Some parts must stand still.** Functions that only make a symmetry don't turn. Neither does the final function, which works like a lens over the finished picture ([flam3.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/flam3.c), [flam3, README](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/README.txt)).
- **Two sheep must fit together.** In a transition, function 1 of one sheep becomes function 1 of the other, and so on. If one has more functions, the other gets extra ones that start with a weight of nothing ([Draves and Reckase, 2008](https://flam3.com/flame_draves.pdf)). Both keep turning, and an easing curve avoids a jerk where film and transition meet ([Draves, 2007](https://draves.org/aoae07/draves-aoae07.pdf), [interpolation.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/interpolation.c)).

No source speaks of a test for the transitions. In our model with straight lines, 23% of their frames would fail the test that both ends passed, and 81% of the transitions have at least one such frame (this page's own model, after [Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf) and [flam3-genome.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/flam3-genome.c)). A dim moment between two bright pictures can be welcome, of course.

How many frames must one test? In the [demo](../../demos/shine-through-or-change.html) below, with woven rugs in place of sheep, one frame halfway finds 84 of 100 dull films. Two, at a third and at two thirds, find only 58, because most films are dullest in the middle. Seven find 96. The demo also lets a number travel, as the sheep do, and shows one that must not: a number that is only a name for a pattern.

<div class="demo" data-demo="shine-through-or-change" data-step="9" data-steps="8-9" markdown>

[Interactive demo: Shine through, or change, steps 8 to 9](../../demos/shine-through-or-change.html#step=9&steps=8-9)

</div>

## What the numbers can show

Draves asked whether the votes improve the flock ([Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf)). The database of that time is public: one [file](https://draves.org/evomusart05/165.xml) with 6,401 sheep from 13 May to 13 October 2004, each with its parents, times, rating and genome. We counted in it. Like the paper, we start at 13 July, when the limit on votes came in. Of the 3,977 sheep since then, 3,474 were born, which means drawn. The *peak* of a sheep is the highest rating that it ever had.

| Where a sheep came from | Share of the sheep born | Share of all peaks | Peak per sheep, average = 1 | Ever voted up | Source |
| --- | --- | --- | --- | --- | --- |
| Posted by people | 24% | 48% | 2.0 | 29% | this page's own count, after [165.xml](https://draves.org/evomusart05/165.xml) |
| Mutation or crossing | 54% | 49% | 0.9 | 19% | this page's own count, after [165.xml](https://draves.org/evomusart05/165.xml) |
| Random | 22% | 4% | 0.16 | 8% | this page's own count, after [165.xml](https://draves.org/evomusart05/165.xml) |

The shares agree with the paper's, which are 48, 48 and 3.8%. Its conclusion: the genetic algorithm "is not competitive with the human designs", but it "does serve to effectively elaborate and amplify human designs" ([Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf)). The family trees support this. Of 1,873 bred sheep, only 14 have no posted ancestor (this page's own count, after [165.xml](https://draves.org/evomusart05/165.xml)).

Draves also gives an *amplification factor*, all ratings divided by those of the posted sheep: 1 + 52/48 = 2.08 ([Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf)). It grows with the number of sheep that the server makes. If people had liked all sheep equally, it would have been 1 + 76/24, or 4.2. The peak per sheep is the better measure: the bred ones reach 46% of the posted ones (this page's own sums, after [165.xml](https://draves.org/evomusart05/165.xml)).

### Do children take after their parents?

"Instead of fitness increasing along lineages, we find it dying out": a parent had a rating of 6.7 on average, and the best of its children 3.8. People may lose interest, Draves writes, because a line changes too slowly ([Draves, 2007](https://draves.org/aoae07/draves-aoae07.pdf)). We count 7.0 and 3.8. But parents are picked *because* they had many votes, and that alone makes them look better than their children. When we dealt out the peaks of the bred sheep again at random, within each week, the best child still had 3.5 (3.2 to 3.8). So the fall says nothing about the children (this page's own count, after [165.xml](https://draves.org/evomusart05/165.xml)).

Do the children of the most liked parents at least do better than those of the others? No, if anything a little worse. But that doesn't prove that nothing is passed on. We ran a [model of the flock](#how-the-models-were-made) twice, once without any likeness and once with children exactly as good as their parents. In brackets the range of 95 of 100 runs:

| | The real flock | Model: nothing is passed on | Model: everything is passed on | Source |
| --- | --- | --- | --- | --- |
| Rank correlation between the peaks of a child and its parents | −0.06 | −0.04 (−0.10 to 0.00) | −0.06 (−0.23 to 0.13) | own count, after [165.xml](https://draves.org/evomusart05/165.xml); own model, after [Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf) |
| Ever voted up, if the parents' peak was 1 to 3 | 27% | 22% (16 to 29) | 42% (26 to 62) | own count, after [165.xml](https://draves.org/evomusart05/165.xml); own model, after [Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf) |
| The same, if it was 16 or more | 17% | 19% (16 to 22) | 33% (28 to 43) | own count, after [165.xml](https://draves.org/evomusart05/165.xml); own model, after [Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf) |
| Rating of a parent's best child | 3.8 | 3.4 (2.7 to 4.1) | 1.5 (0.8 to 2.8) | own count, after [165.xml](https://draves.org/evomusart05/165.xml); own model, after [Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf) |
| Brothers and sisters both voted up, compared with chance | 0.7 times | 0.9 times (0.7 to 1.1) | 1.4 times (0.8 to 2.0) | own count, after [165.xml](https://draves.org/evomusart05/165.xml); own model, after [Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf) |

The first row is the obvious one to look at, and it can't tell. Even perfect heirs show no likeness there, perhaps because relatives live at the same time and compete for the same few votes. The other rows speak for the first model, and a likeness of 0.3 or 0.5 fits worse as well. That is a hint and not a proof, since the models leave much out.

**The copies need no model.** Of the 2,604 bred sheep in the whole file that were born, 107 are exact copies of a parent, number for number. The originals had a peak of 22.6 on average, the copies 1.1. Of the copies 23% were ever voted up, and of the other bred sheep 22%. The middle copy was born two days after its original (this page's own count, after [165.xml](https://draves.org/evomusart05/165.xml)). The paper says it in words: "sheep with identical genomes regularly receive completely different ratings" ([Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf)). So among sheep that had pleased people, a high rating was mostly not a property of the genome. Luck may be the reason, or viewers who had just seen the picture. The file can't separate the two.

New is better than nearly the same, it seems. In the whole file 25% of the crossings were ever voted up, and 18% of the mutants. Three mutants in ten kept all functions of their parent. If only their colours were new, 12% found a vote (this page's own count, after [165.xml](https://draves.org/evomusart05/165.xml)).

The paper names more things that blur the picture. Favourites are downloaded first and so collect more votes, "a snowball effect". Designers may have voted for their own sheep, and the administrator voted "without limit" ([Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf)). An experiment with songs shows how strong a snowball can be. In eight separate crowds, people could see how often their own crowd had downloaded each song. The best songs seldom did badly and the worst seldom did well, "but any other result was possible" ([Salganik et al., 2006](https://www.princeton.edu/~mjs3/salganik_dodds_watts06_full.pdf)).

### Winner takes all

On 24 June 2005 Draves announced a new way to draw the parents. Until then each vote had been "a lottery ticket for reproduction". That seemed fair, but the rating also decides how long a sheep lives. So it counted twice, and the number of children grew with the square of the rating. The logarithm "should correct this" ([Draves, 24 June 2005](https://draves.org/blog/archives/000301.html)). The flock of 2004 looked like this:

| Peak | Sheep | Life on average | Children on average | Children per day of life | Source |
| --- | --- | --- | --- | --- | --- |
| Never above 0 | 2,816 | 21 hours | almost none | almost none | this page's own count, after [165.xml](https://draves.org/evomusart05/165.xml) |
| 1 | 281 | 26 hours | 0.6 | 0.6 | this page's own count, after [165.xml](https://draves.org/evomusart05/165.xml) |
| 2 to 3 | 183 | 37 hours | 1.9 | 1.3 | this page's own count, after [165.xml](https://draves.org/evomusart05/165.xml) |
| 4 to 7 | 94 | 49 hours | 3.2 | 1.7 | this page's own count, after [165.xml](https://draves.org/evomusart05/165.xml) |
| 8 to 15 | 52 | 73 hours | 10 | 3.6 | this page's own count, after [165.xml](https://draves.org/evomusart05/165.xml) |
| 16 to 31 | 37 | 5 days | 29 | 5.8 | this page's own count, after [165.xml](https://draves.org/evomusart05/165.xml) |
| 32 and more | 11 | 5 days | 30 | 6.5 | this page's own count, after [165.xml](https://draves.org/evomusart05/165.xml) |

Draves was right that a vote is paid twice: a liked sheep lives longer, *and* it has more children on each day. But together the two don't make a square. The children grow with the peak to the power of 1.1 (1.05 to 1.24), so twice the peak gave about 2.2 times the children. The daily division by four is the likely reason, since a high rating is gone after a few days. What was extreme is the ratings themselves: one sheep in a hundred had 49% of all places as a parent (this page's own count, after [165.xml](https://draves.org/evomusart05/165.xml)).

We found no numbers on what the logarithm did. In our model without likeness it brings the power down from 1.2 to 1.0, and the share of the top 1% from 46 to 34%. Draves was not sure about the cure either: "for all I know the run-away reproduction resulted from unrelated design flaw, and my solution was just a hack" ([Draves, 12 March 2006](https://draves.org/blog/archives/000374.html)).

## What voters like, and what Draves likes

- **Not too thin and not too full.** The *fractal dimension* says how much of the plane a shape fills: 1 for a line, 2 for an area. The average of all sheep, weighted by rating, was 1.53, and that of the designs made by hand 1.49. Random genomes pile up at 2. If one looks at the average rating at each dimension, the peak is between 1.6 and 1.7 ([Draves et al., 2008](https://sprott.physics.wisc.edu/pubs/paper303.htm)).
- **Bright, colourful and fast.** In the History, Draves calls it the "Las Vegas Effect": "the brightest, most colorful and fastest sheep get the most votes" ([Draves, History](https://scottdraves.com/history.html)).
- **A second choice by one person.** For *Dreams in High Fidelity*, a version for large screens, Draves picks favourites from the archives. The work "consists not of popular sheep, but those that satisfied me, the artist" ([Draves, History](https://scottdraves.com/history.html)).
- **A person before the voters.** By early 2007 the server made 256 children a day, but drew only one frame of each, for about the cost of two sheep. A person, "the shepherd", picked the best 40 or so. The longest line grew from 13 to 30, by "early indications" ([Draves, 2007](https://draves.org/aoae07/draves-aoae07.pdf)). Other things had changed as well, so the gain can't be put down to the picking alone (this page's reading).

## Where the accounts don't agree

The [database](https://draves.org/evomusart05/165.xml) settles all three (this page's own count).

| | One account | Another | What the file says | Source |
| --- | --- | --- | --- | --- |
| Sheep alive in 2004 | 28 | "about 40" | Both: 28 in August, 43 in the second half of September (middle values). Early in September no sheep was removed for some days, and 188 were alive | [Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf), [Draves et al., 2008](https://sprott.physics.wisc.edu/pubs/paper303.htm), [165.xml](https://draves.org/evomusart05/165.xml) |
| How often one is born | 45 a day (this page's own sum from 4,100 sheep) | "every fifteen minutes or so", which would be 96 a day | 43 a day were made and 37 drawn, one every 39 minutes | [Draves, 2007](https://draves.org/aoae07/draves-aoae07.pdf), [Draves et al., 2008](https://sprott.physics.wisc.edu/pubs/paper303.htm), [165.xml](https://draves.org/evomusart05/165.xml) |
| Random ones among those that the server makes | By plan a quarter | 42% in the paper's own data, and half in the later study | 24% of those drawn since 28 July, as planned, and 57% before. The higher shares also count random sheep that were never drawn | [Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf), [Draves et al., 2008](https://sprott.physics.wisc.edu/pubs/paper303.htm), [165.xml](https://draves.org/evomusart05/165.xml) |

The random sheep that were never drawn are a small riddle. There were 900 of them among 2,583. All but three have a symmetry of nine or more arms, and of the 1,683 that were drawn only six do. Where a time of death is given, it lies within two seconds of their making. It looks like a rule against costly pictures, but no source speaks of one (this page's own count, after [165.xml](https://draves.org/evomusart05/165.xml)).

## What the sources don't say

- How the limits of the test were chosen, and whether the server used the ones in today's [code](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/flam3-genome.c).
- What was changed on 28 July 2004, when the share of random sheep fell. The [paper](https://draves.org/evomusart05/evomusart05draves.pdf) says that the algorithm "remained fixed with one exception", the limit on votes.
- Why the server made exact copies, and who had seen the original. The [database](https://draves.org/evomusart05/165.xml) doesn't tell.
- What happened in the flocks after 2007. The [archive](https://electricsheep.com/archives/) lists generations 242 to 247, but we found no paper about them.

## Family

The table is data from [lineage.csv](../lineage.csv), shown with the other families on [Families of games](../families.md):

<!-- lineage:genetic-images -->

| Game | Year | Descends from | What it changed in generation | Evidence | Source |
| --- | --- | --- | --- | --- | --- |
| [Genetic Images](../genetic-images/README.md) | 1993 | — | The first of this family, research of 1991 and an installation of 1993: pictures worked out from formulas that people breed by picking | Developer | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), [Sims, Ars Electronica 1993](https://webarchive.ars.electronica.art/en/archives/festival_archive/festival_catalogs/festival_artikel.asp%3FiProjectID=8824.html) |
| International Genetic Art II | 1994 | Genetic Images (influence) | A website where all visitors vote on the same pictures | Developer | [Mount, History](https://johnmount.github.io/mzlabs/GeneticArt/history.html) |
| Electric Sheep | 1999 | Genetic Images (influence) | Moving pictures from a few functions and a jumping point in place of formulas, and a crowd that votes at home | Developer | [Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf) |
| Evolver | 2000 | Genetic Images (based on) | Functions that take whole pictures, a test against dull and double pictures, and a console for the chance of each function | Developer | [McGuire, 2000](https://cs.brown.edu/people/morgan/aa/paper/evolver-paper.htm) |

<!-- /lineage:genetic-images -->

## Versions

| When | What changed in generation | Source |
| --- | --- | --- |
| Summer of 1991 and 1992 | The first flames with bends, logarithm and colour by origin, released as free software a year later (Developer) | [Draves and Reckase, 2008](https://flam3.com/flame_draves.pdf) |
| 1999 | The first Electric Sheep, a "totally primitive" version in which all computers draw together (Developer) | [Draves, History](https://scottdraves.com/history.html) |
| February 2004 | The server notes the parents of each sheep (Developer) | [Draves, February 2004](https://draves.org/blog/archives/000044.html) |
| March 2004 | People can post designs from the editor Apophysis (Developer) | [Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf) |
| July 2004 | At most ten votes per user and day, after some voted many times in a row (Developer) | [Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf) |
| 28 July 2004 | Fewer random sheep: from 57 to 24% of those that the server made and drew (Developer: data, this page's own count) | [165.xml](https://draves.org/evomusart05/165.xml) |
| June 2005 | Parents are drawn by the logarithm of the rating (Developer) | [Draves, 24 June 2005](https://draves.org/blog/archives/000301.html) |
| By early 2007 | Old favourites replace most random sheep: dead ones of the same generation with a peak of 2 or more, and of earlier ones with 4 or more. Crossing is favoured over mutation. A sheep lives for seven days at most. Up to 31 variations, with 40 planned (Developer) | [Draves, 2007](https://draves.org/aoae07/draves-aoae07.pdf) |
| March 2009 | Other numbers than the matrices can swing during the loop (Developer) | [flam3, README](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/README.txt) |
| 2008 to 2022 | Generations 242 to 247, with dates from June 2008 to April 2022. The later Gold Sheep have a wide picture, 16:9 in place of 4:3 (Developer) | [Electric Sheep Archive](https://electricsheep.com/archives/), [Electric Sheep, FAQ](https://electricsheep.org/faq/) |
| November 2010 | The search for better colours stops working (this page's reading) | [palettes.c before 18 November 2010](https://github.com/scottdraves/flam3/blob/ac95d6e4736aaf8a5b19f11004621e858e16e3a8/src/palettes.c) |

## How the models were made

- **Flames.** The 18 variations with the formulas of the paper's appendix, matrices and shares as in steps 1 and 3, colours 0 and 1 by turns, 128 × 128 pixels from −1 to 1, one jump for each pixel, and the limits of today's code. The palettes are soft gradients of our own with a mean brightness of 0.38 and a spread of 0.13. With the 701 palettes of the program, read as numbers for this comparison only, 55 and 48% were refused in place of 56 and 49%. Each row rests on 6,000 to 10,000 genomes ([Draves and Reckase, 2008](https://flam3.com/flame_draves.pdf) and [flam3-genome.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/flam3-genome.c) give the rules).
- **Loops and transitions.** For each recipe 1,000 genomes that passed, at 31 more angles, and 500 transitions between two of them at 31 moments, with matrices, weights and palettes changed in a straight line and eased at both ends ([flam3-genome.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/flam3-genome.c), [interpolation.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/interpolation.c)).
- **The counts.** A sheep is posted if a designer is named, bred if it has parents, and random otherwise. A peak below 0 counts as 0. Deaths are recorded only since 19 July, so the numbers of living sheep start in August. The power comes from a fit for counts (Poisson) over the sheep with a peak of 1 or more, and its range from 100 resamples ([165.xml](https://draves.org/evomusart05/165.xml)).
- **The flock.** The rules of the paper with the rates of the file: 31 places, 37.3 births a day, the three sources in the counted shares, one or two parents with equal chance ([Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf), [165.xml](https://draves.org/evomusart05/165.xml)). A sheep's quality has a spread of 2 on a logarithmic scale. Its appeal is this quality times a factor for its source (posted 1.6, bred 0.65, random 0.1), fades with a time of 0.8 days, and grows by 12% for each point of rating. There are 49 votes a day. A search chose these numbers so that the peaks and the shares of the sources come out as counted. Nothing else was fitted. To the flock with full likeness one change was made: a child gets the mean quality of its parents. The factor for bred sheep was then set to 0.033, so that their share of the peaks stays the same. Each version ran 300 times for 100 days, of which the first seven don't count, and the middle value is given.
- **How well it fits.** Without likeness the model also comes near what it wasn't told: 6.5 for a parent (7.0 in the file), a power of 1.2 (1.1), 46% for the top 1% (49), 118 hours for the greatest favourites (121), a longest line of 10 (13). Four new searches with full likeness gave other settings. In two of them the correlation again ran from below 0 to above 0, in the other two it was between 0.03 and 0.18. In all four, brothers and sisters were more alike than in the file, and parents had a higher peak. The paper counts 111 votes a day, more than twice as many as the model needs ([Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf)).
- **Checks.** Both programs were written a second time in Python. The flock gave 6.5, 3.4 and 45% without likeness, and 4.7, 1.4 and 42% with it, against 6.5, 3.4, 46 and 4.7, 1.5, 41. For the flames, 17.4% of the pixels were lit against 18.3%, within chance for 400 genomes. No code of Electric Sheep is in them ([Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf), [Draves and Reckase, 2008](https://flam3.com/flame_draves.pdf)).

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| If a picture is made of counts, show it on a logarithmic scale, or give every grey the same number of pixels. Take one factor from the count and use it for all colour channels | [`TEX-41`](../../specific/textures/README.md#TEX-41) | [Draves and Reckase, 2008](https://flam3.com/flame_draves.pdf), [Datashader, Plotting Pitfalls](https://datashader.org/user_guide/Plotting_Pitfalls.html) |
| Test a thing that moves at several moments, and in the view in which it will be shown. In our model, loops that passed at their first frame still had 10% of frames that would fail | [`TEX-20`](../../specific/textures/README.md#TEX-20) for the view, [`DUNG-3`](../../specific/dungeons/README.md#DUNG-3) for testing what you deliver. For moments no rule yet | [flam3-genome.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/flam3-genome.c), [Draves, 2007](https://draves.org/aoae07/draves-aoae07.pdf), and this page's own model |
| Give a program that judges two things that it must tell apart, one good and one bad, and check after each change that it still does. A judge that always gives the same mark makes no error message | [`DESIGN-38`](../../specific/game-design/README.md#DESIGN-38), [`TAX-57`](../../general/taxonomy.md#TAX-57) | [palettes.c before 18 November 2010](https://github.com/scottdraves/flam3/blob/ac95d6e4736aaf8a5b19f11004621e858e16e3a8/src/palettes.c), [palettes.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/palettes.c) |
| Write down for each limit of a test which candidate it would catch, and what happens when the tries run out. A limit that nothing can break only looks like care | [`TAX-4`](../../general/taxonomy.md#TAX-4) for the tries, [`TAX-57`](../../general/taxonomy.md#TAX-57) comes near for the limits | [flam3-genome.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/flam3-genome.c), and this page's own sum |
| Hide a few exact copies among the candidates. If the copy of a favourite gets no votes, the votes measure luck or novelty, not the thing | [`SBS-34`](../../general/search-based.md#SBS-34) | [Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf), [165.xml](https://draves.org/evomusart05/165.xml), and this page's own count |
| Before you read anything from votes, deal them out again at random and count once more. What stays the same isn't a finding | [`SBS-34`](../../general/search-based.md#SBS-34). Compare [`TAX-20`](../../general/taxonomy.md#TAX-20) for random content as a lower bound, [`SBS-21`](../../general/search-based.md#SBS-21) for several runs | [165.xml](https://draves.org/evomusart05/165.xml), [Salganik et al., 2006](https://www.princeton.edu/~mjs3/salganik_dodds_watts06_full.pdf), and this page's own count |
| Look for every place where a score counts. Here it bought children and a longer life. Let scores fade, and count what a point really buys before you repair it | [Search-based generation](../../general/search-based.md): no rule yet | [Draves, 24 June 2005](https://draves.org/blog/archives/000301.html), [165.xml](https://draves.org/evomusart05/165.xml), and this page's own count |
| Don't let the rating decide what people see, or divide the votes by how often a thing was shown | [Search-based generation](../../general/search-based.md): no rule yet | [Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf), [Salganik et al., 2006](https://www.princeton.edu/~mjs3/salganik_dodds_watts06_full.pdf) |
| Feed the search with things that people made. They were liked best. Nearly all bred sheep go back to them, and did far better than random ones | [`BUL-10`](../../specific/bullet-patterns/README.md#BUL-10) says so for bullet patterns | [Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf), [165.xml](https://draves.org/evomusart05/165.xml) |
| Choose a motion that comes back by itself, such as a full turn, and let everything else swing a whole number of times. Then every random picture loops without a seam | [`TEX-5`](../../specific/textures/README.md#TEX-5) says the same of tiles | [Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf), [interpolation.c](https://github.com/scottdraves/flam3/blob/1cdfc77275821182ad3c057e629c75a240dd52d3/interpolation.c) |
| Store parents, times and votes with every result from the first day on, and publish the file. Here it answered questions that the papers leave open | [`SBS-10`](../../general/search-based.md#SBS-10), [`TAX-39`](../../general/taxonomy.md#TAX-39) | [Draves, February 2004](https://draves.org/blog/archives/000044.html), [165.xml](https://draves.org/evomusart05/165.xml) |

## Open-source implementations

- `7` [flam3](https://github.com/scottdraves/flam3/tree/1cdfc77275821182ad3c057e629c75a240dd52d3) (Scott Draves, Erik Reckase and others, GPL 3 or later, version 3.1.1 with later repairs; Developer: source code): the flame program in C. `flam3-genome` makes, mutates and crosses genomes, `flam3-render` draws pictures, and `flam3-animate` draws films.
- `5` [electricsheep](https://github.com/scottdraves/electricsheep/tree/d63a51aee34b642eea3a9d5e300af84ebd0fa91f) (Scott Draves and others, GPL 2 or later, archived; Developer: source code): the screen saver without the server. Its [playlist](https://github.com/scottdraves/electricsheep/blob/d63a51aee34b642eea3a9d5e300af84ebd0fa91f/client_generic/Runtime/Scripts/playlist.lua) walks from loop to transition to loop, and leaves out sheep from which no way leads on.

## Tutorials and further reading

- `6` [Playing with fire: the fractal flame algorithm](https://speice.io/2024/11/playing-with-fire/) (Bradlee Speice, December 2024; Analysis): the paper rebuilt in the browser in several parts, with short code and pictures that can be changed. The part on [tone mapping and colour](https://speice.io/2024/11/playing-with-fire-log-density/) shows the same flame with and without the logarithm.
- `6` [Plotting Pitfalls](https://datashader.org/user_guide/Plotting_Pitfalls.html) (Datashader documentation; Official data): six ways in which a picture of many points can mislead, with the logarithm and histogram equalisation as remedies.
