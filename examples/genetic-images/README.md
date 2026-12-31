# Genetic Images: pictures bred from formulas

Genetic Images was an installation by Karl Sims, not a game. In the spring of 1993, 16 screens stood in an arc at the Centre Pompidou in Paris. Each showed a picture that a computer had worked out from a formula. Visitors chose pictures by standing on a sensor in front of them. The chosen ones stayed, and the others made room for their children ([Sims, Ars Electronica 1993](https://webarchive.ars.electronica.art/en/archives/festival_archive/festival_catalogs/festival_artikel.asp%3FiProjectID=8824.html), [Centre Pompidou](https://www.centrepompidou.fr/en/program/calendar/event/c7Go8Ay)). The method is two years older. In a paper of 1991 Sims bred plants, textures and moving pictures in the same way: a person picks, and a program changes what was picked ([Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

Whoever makes textures from formulas, or from a graph of nodes, meets the same questions. How does one change a formula at random without breaking it? How often does chance give something worth looking at? The paper answers the first. For the second this page adds a small model of its own. Five points make it worth reading:

- **The formula is bred, not the picture.** It can grow, shrink and be crossed with another one, and it is short enough to keep whole libraries ([Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf)).
- **A program judges before the person does.** Formulas that would take too long were replaced before anybody saw them ([Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf)).
- **More than a quarter of our random formulas show one flat tone.** Most of these can be found without drawing them, because nothing in them depends on the place ([below](#how-many-random-formulas-show-nothing), this page's own model, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf)).
- **One change in the formula isn't one step of the picture.** Sims makes changes rarer in longer formulas. In our model that calms the picture more than one may want: at 80 parts, between 30 and 52% of the children look like their parent ([below](#how-far-does-one-change-move-the-picture), this page's own model, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf)).
- **Our formulas didn't run away.** We had expected them to grow without end if nobody holds them back. They settled at about 23 parts ([below](#do-formulas-grow-by-themselves), this page's own model, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf)).

**Terms.** A formula is made of *parts*: functions, variables such as X and Y, and numbers. Its *length* here is the number of its parts. A *branch* is a part with everything inside it. A *mutation* is a random change. A *generation* is one round of showing, picking and making children. The paper calls the formula the *genotype* and the picture the *phenotype* ([Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf)).

**A note on evidence.** The method comes from Sims's paper of 1991, the installation from a text by Sims in the catalogue of Ars Electronica 1993, and the films from the texts that go with two prizes there, whose technical parts read as Sims's own (all Developer). Kevin Kelly visited Sims and tried the installation, and tells of it in the book *Out of Control* (Analysis, with quotations). Others who built the method again are named as such. Sims's own website showed a check for visitors when this page was written, so no page was read there. The paper was read in a copy that had been saved from there in November 2026. *This page's own* marks counts, sums and the [model](#how-the-model-was-made). No picture is shown.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Karl Sims, Thinking Machines Corporation. Paper in July 1991. Installation at the Centre Pompidou from 3 March to 2 May 1993, and at Ars Electronica in Linz in the same year (Developer, museum) | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), [Centre Pompidou](https://www.centrepompidou.fr/en/program/calendar/event/c7Go8Ay), [Sims, Ars Electronica 1993](https://webarchive.ars.electronica.art/en/archives/festival_archive/festival_catalogs/festival_artikel.asp%3FiProjectID=8824.html) |
| Generates | Pictures and solid [textures](../../specific/textures/README.md), [plants](../../specific/vegetation/README.md) and moving pictures | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf) |
| When | While a person watches. A formula like the printed ones can be bred from nothing "in timescales of only several minutes" (Developer) | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf) |
| Seed | The noise functions take their seed as a number in the formula, so a pattern stays the same in the children. No seed is named for the random changes (Developer) | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf) |
| Approach | [Search](../../general/search-based.md) with a person in place of a score, and a small automatic test in front of the person (Developer) | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf) |
| Machine | A Connection Machine CM-2, a computer that works on many data at once: one processor, real or simulated, for each point of the picture. The one in the installation had 32,768 processors (Developer) | [Sims, Prix Ars Electronica 1992](https://webarchive.ars.electronica.art/en/archives/prix_archive/prix_projekt.asp%3FiProjectID=2424.html), [Sims, Ars Electronica 1993](https://webarchive.ars.electronica.art/en/archives/festival_archive/festival_catalogs/festival_artikel.asp%3FiProjectID=8824.html) |

## Adopted references

- `8` [Artificial Evolution for Computer Graphics](https://www.karlsims.com/papers/SimsSiggraph91.pdf) (Karl Sims, SIGGRAPH 1991; Developer): the whole method in ten pages, with the kinds of mutation, two ways of mating, plants, textures and moving pictures, and the formulas behind most of its figures. **Start here.**
- `7` [Genetic Images](https://webarchive.ars.electronica.art/en/archives/festival_archive/festival_catalogs/festival_artikel.asp%3FiProjectID=8824.html) (Karl Sims, catalogue of Ars Electronica 1993; Developer): what visitors could do, what the computer remembered, and whether choosing is a creative act.
- `6` [On Understanding the Search Problem for Image Spaces](https://archive.bridgesmathart.org/1999/bridges1999-41.pdf) (Gary R. Greenfield, Bridges 1999; Developer of a later system): four months of searching among the neighbours of a single formula.
- `6` [Mathematical Building Blocks for Evolving Expressions](https://archive.bridgesmathart.org/2000/bridges2000-61.pdf) (Gary R. Greenfield, Bridges 2000; Developer of a later system): which functions Sims and the successors allowed, and what a good set needs.
- `6` [Evolver](https://cs.brown.edu/people/morgan/aa/paper/evolver-paper.htm) (Morgan McGuire, Brown University, 2000; Developer of a later system): the paper rebuilt in Java, with notes on what it leaves open.
- `6` [Towards Automated Artificial Evolution for Computer-generated Images](https://publications.ri.cmu.edu/storage/publications/pub_files/pub3/baluja_shumeet_1994_1/baluja_shumeet_1994_1.pdf) (Shumeet Baluja, Dean Pomerleau and Todd Jochem, 1994; Developer of a later system): a neural network learns one person's taste and picks in their place.
- `6` [Liquid Selves / Primordial Dance](https://webarchive.ars.electronica.art/en/archives/prix_archive/prix_projekt.asp%3FiProjectID=2424.html) (Prix Ars Electronica 1992; Developer): how two films were made from bred formulas.
- `6` [Panspermia](https://webarchive.ars.electronica.art/en/archives/prix_archive/prix_projekt.asp%3FiProjectID=2420.html) (Prix Ars Electronica 1991; Developer): the film with the bred plants.
- `6` [Out of Control, chapter 14](https://kk.org/mt-files/outofcontrol/ch14-b.html) (Kevin Kelly, online edition of the book; Analysis with quotations from Sims): a visit to Sims's desk, and in [a later part](https://kk.org/mt-files/outofcontrol/ch14-e.html) a try on the footpads in Linz.
- `5` [New Directions for Evolving Expressions](https://archive.bridgesmathart.org/1998/bridges1998-29.pdf) (Gary R. Greenfield, Bridges 1998; Developer of a later system): formulas with small numbers at every part, so that one can drift slowly.
- `5` [Karl Sims & Alexander Mordvintsev on Merging Technology and Biology](https://www.lerandom.art/editorial/karl-sims-alexander-mordvintsev-on-merging-technology-and-biology) (Peter Bauman, Le Random, November 2025; Developer interview): Sims on evolution and today's AI, and Mordvintsev on what came of the idea.
- `5` [Images évolutives : Karl Sims](https://www.centrepompidou.fr/en/program/calendar/event/c7Go8Ay) (Centre Pompidou, in French; museum): dates, the set-up and what the museum saw in it.

## How it works

The steps follow the picture part of the paper of 1991. All rows are Developer.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Write a picture as a formula.** It works out a colour for each place from the coordinates X and Y. Formulas are nested: `(* (abs X) (mod X Y))` multiplies two others. A plain list of settings has a fixed number of them. A formula can take in new functions and new numbers | Function of position ([`TEX-1`](../../specific/textures/README.md#TEX-1)) | Developer (paper) | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), sections 4 and 4.1 |
| 2 | **Choose what may stand in it.** The paper lists 36 functions (this page's count): arithmetic, larger and smaller, operations on single bits, waves, choices, colour conversion, noise, blur, slopes, fractals and warps. Its printed formulas use four more names that aren't in the list (this page's count) | A language for pictures | Developer (paper) | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), section 4.1 and appendix |
| 3 | **Work it out for all places at once.** Each function takes whole pictures or plain values, either one number or three for a colour, and gives back a picture. So it can also look at neighbouring points, as a blur must. Most functions accept any mixture | One processor for each point | Developer (paper, prize text) | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), sections 4.1 and 5, [Sims, Prix Ars Electronica 1992](https://webarchive.ars.electronica.art/en/archives/prix_archive/prix_projekt.asp%3FiProjectID=2424.html) |
| 4 | **Begin with simple random formulas.** Draw a function, then as many inputs as it needs. An input is a number, a triple of numbers, a variable or another formula. The chances aren't given | Random start | Developer (paper) | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), section 4.1 |
| 5 | **Show a grid and let the user pick.** There are 20 to 40 pictures, and one or two are chosen as parents. The user may aim at something, or follow whatever looks interesting | Interactive evolution ([`SBS-3`](../../general/search-based.md#SBS-3)) | Developer (paper) | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), sections 2.2 and 5 |
| 6 | **Change the children.** The program walks through the formula. Each part may be hit by one of seven [kinds of mutation](#the-seven-kinds-of-change) | Mutation of a tree | Developer (paper) | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), section 4.2 |
| 7 | **Hold the amount of change.** The longer the parent, the smaller the chance for each part, "so that some stability of the phenotypes is maintained" | Mutation scaled to length ([`SBS-22`](../../general/search-based.md#SBS-22)) | Developer (paper) | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), section 4.2 |
| 8 | **Hold the length.** It is "preferable" that a formula gets simpler slightly more often than it gets more complex. Longer formulas should come from choices and not from drift | Balance of growing and shrinking ([`SBS-27`](../../general/search-based.md#SBS-27)) | Developer (paper) | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), section 4.2 |
| 9 | **Throw out slow ones unseen.** The average time of each function was measured beforehand. The program adds these times up. If the sum is too large, it makes another child, until one is fast enough | Cheap test first ([`TAX-29`](../../general/taxonomy.md#TAX-29)) | Developer (paper) | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), section 4.2 |
| 10 | **Mate two formulas, if wished.** The first way walks through both at once and takes either version where they differ. It suits formulas that are already alike. The second puts a random branch of one in the place of a random part of the other. For the paper's pair of small formulas the first way can give 4 children and the second 61 | Crossing | Developer (paper) | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), section 4.3 |
| 11 | **Go round again**, "often at least 10 to 40 generations" for an interesting picture | People decide when to stop | Developer (paper) | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), section 5 |
| 12 | **Keep the formula.** It is all that needs saving. Old ones can be bred further or mated with new ones. One figure of the paper is called "extinct", because it was made before the tool for saving was finished | Library of recipes ([`TEX-11`](../../specific/textures/README.md#TEX-11)) | Developer (paper) | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), section 5 and appendix |

The demo rebuilds these steps with 25 functions of its own, and with a parent and 15 children on each screen ([Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf)):

<div class="demo" data-demo="evolved-images" data-step="5" data-steps="3-9" markdown>

[Interactive demo: images evolved from expressions, steps 3 to 9](../../demos/evolved-images.html#step=5&steps=3-9)

</div>

**How large were the formulas?** We counted the parts of the printed ones, with a triple of numbers as one part. The four abstract pictures whose formulas are printed have 34, 38, 38 and 77 parts (figures 10, 9, 13 and 12). The parent texture in figure 5 has 13 (this page's own count, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf)).

### The seven kinds of change

What should a change do? "Expressions should often be only slightly modified, but sometimes significantly adjusted in structure and size." Large changes are less likely to be improvements, the paper says, but without them a formula can't become more complex. Each kind has a frequency of its own, which can be adjusted. No number is given for any of them ([Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf)).

The last two columns come from [our model](#how-the-model-was-made). One change hits a random formula of about 20 parts. The first number is the middle one of all children: how far the brightness moves on average over the picture, in percent of the way from black to white. Two unrelated pictures lie 34% apart. "Looks the same" means less than 1%.

| Kind | What happens | Moves the picture by, in our model | Looks the same, in our model | Source |
| --- | --- | --- | --- | --- |
| 1 | A part becomes a new random formula. The paper expects "a fairly significant alteration" | 8% | 22% of children | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), section 4.2, and this page's own model |
| 2 | A number is raised or lowered a little | 2% | 45% | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), section 4.2, and this page's own model |
| 3 | A triple of numbers is changed, each number by itself | not in the model, which is grey | – | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), section 4.2 |
| 4 | A function becomes another one, and its inputs are made to fit | 9% | 19% | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), section 4.2, and this page's own model |
| 5 | A part is wrapped: it becomes the input of a new random function | 4% | 34% | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), section 4.2, and this page's own model |
| 6 | A part is unwrapped: one of its inputs takes its place | 6% | 29% | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), section 4.2, and this page's own model |
| 7 | A part becomes a copy of another part of the same formula | 6% | 27% | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), section 4.2, and this page's own model |

So the gentle kinds are often invisible, and no kind is always strong. The spread is wide: for kind 1, a tenth of the children move by 32% or more, about as far as to a stranger (this page's own model).

## Plants, stone, faces and films

The same loop of showing and picking was used for other things. What was bred and what was made by hand differs from one to the next.

| What | What was bred, and how | What was done by hand or by other programs | Source |
| --- | --- | --- | --- |
| Plants, as in the film *Panspermia* | A plant has 21 numbers, such as limits of branching and scale. Each is kept between 0 and 1. Commonly a child changes each one with a chance of 0.2, by up to 0.4 up or down. Two parents are mostly mixed by taking each number from one or the other. "Typically between 5 and 20 generations" are enough (Developer) | Bark and leaf surfaces and their colours, because a look at them took too long. Some leaf shapes were bred apart and then set on the tips (Developer) | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), sections 3.1 to 3.3 and 5 |
| *Panspermia*, the film | The shapes of the plants, chosen by what Sims calls "survival of the prettiest" (Developer) | Growth, swaying, galaxy, smoke and explosion come from rules and particles (Developer) | [Sims, Prix Ars Electronica 1991](https://webarchive.ars.electronica.art/en/archives/prix_archive/prix_projekt.asp%3FiProjectID=2420.html) |
| Marble and wood | Formulas of X, Y and Z, so that the texture fills space. They were shown on balls and planes, a parent beside 19 children. Blurs and warps, which need flat neighbours, were taken out (Developer) | The objects that wear them (Developer) | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), section 4.4 |
| Moving pictures | Five ways are proposed: time as one more variable; a blend of two related formulas; a film as an input; moving the coordinates; and changing numbers by hand (Developer) | In the last way, everything after the breeding (Developer) | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), section 4.5 |
| *Primordial Dance*, a film | Abstract pictures, joined by "genetic cross dissolves": the program finds where two formulas agree and blends the results only where they differ. The last sequence warps a human face (Developer) | The order of the pictures isn't explained (this page's reading) | [Sims, Prix Ars Electronica 1992](https://webarchive.ars.electronica.art/en/archives/prix_archive/prix_projekt.asp%3FiProjectID=2424.html), [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), section 4.5 |
| *Liquid Selves*, a film | Curved surfaces from formulas that were mutated, mated and picked, and formulas that warp a picture (Developer) | Particles, morphing between faces and masks, clouds, and heads modelled from polygons (Developer) | [Sims, Prix Ars Electronica 1992](https://webarchive.ars.electronica.art/en/archives/prix_archive/prix_projekt.asp%3FiProjectID=2424.html) |

The blend deserves a second look. If two formulas share a root and differ inside, the shared outer parts work on the mixture, and "interesting motions can occur". If the roots differ, an ordinary dissolve is all that comes out ([Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf)). McGuire built it again and calls the result "completely alien to our common experience with simple distortion or blending" ([McGuire, 2000](https://cs.brown.edu/people/morgan/aa/paper/evolver-paper.htm)).

**They can, but needn't.** A shared part makes something new only if it bends the mixture, such as a wave, a fold or a threshold. A part that only weighs, adds or turns hands the mixture on, and then the film is exactly the ordinary dissolve. In our [demo](../../demos/shine-through-or-change.html) with woven rugs that happened for 23 of 100 pairs of parent and child. And kinship isn't what helps: two unrelated rugs lost half of the double image once both got the same waves as their last step, while parent and child lost about a fifth on average. How often a film turns out plain depends on the mixture of steps.

<div class="demo" data-demo="shine-through-or-change" data-step="5" data-steps="2-7" markdown>

[Interactive demo: Shine through, or change, steps 2 to 7](../../demos/shine-through-or-change.html#step=5&steps=2-7)

</div>

## The installation

| Question | What the sources say | Source |
| --- | --- | --- |
| What stood there? | An arc of 16 video screens with a sensor in front of each, joined to a Connection Machine. John Watlington of the MIT Media Lab built the hardware that fed the screens and read the step pads (Developer) | [Sims, Ars Electronica 1993](https://webarchive.ars.electronica.art/en/archives/festival_archive/festival_catalogs/festival_artikel.asp%3FiProjectID=8824.html) |
| What did visitors do? | They stood in front of the pictures that they found "most aesthetically interesting". Those survived. The others were replaced by copies and combinations of the survivors, with changes (Developer) | [Sims, Ars Electronica 1993](https://webarchive.ars.electronica.art/en/archives/festival_archive/festival_catalogs/festival_artikel.asp%3FiProjectID=8824.html) |
| Could one lose a good picture? | Pictures chosen several times were remembered. On request they came back, so visitors could go on where those of earlier days had stopped, and combine the best of different lines. They could also start afresh from short random formulas (Developer) | [Sims, Ars Electronica 1993](https://webarchive.ars.electronica.art/en/archives/festival_archive/festival_catalogs/festival_artikel.asp%3FiProjectID=8824.html) |
| What was it like? | Kelly began in Linz with something like poppies. Of the next screens two showed "gray rubbish" and the others new flowers. "I quickly worked up a sweat running from pad to pad", Kelly writes. Then another visitor turned the evolution towards bright plaids (Analysis: visitor) | [Kelly, Out of Control](https://kk.org/mt-files/outofcontrol/ch14-e.html) |
| Is choosing creative? | Sims leaves it open. The computer supplies the variations, and the visitor only the preferences. But "after only five selections, the users choose one out of over a million possible paths". That is 16 to the power of 5, or 1,048,576, if one picture is chosen each time (Developer, this page's own sum) | [Sims, Ars Electronica 1993](https://webarchive.ars.electronica.art/en/archives/festival_archive/festival_catalogs/festival_artikel.asp%3FiProjectID=8824.html) |
| What came out? | The machine recorded every choice, writes Kelly, and Sims believed that what people like could be worked out from that and used for further breeding. We found no report that this was done (Analysis) | [Kelly, Out of Control](https://kk.org/mt-files/outofcontrol/ch14-e.html) |

A crowd isn't one person with a goal. As at Kelly's visit, somebody else may turn the line at any moment ([Kelly, Out of Control](https://kk.org/mt-files/outofcontrol/ch14-e.html)). The page on [Electric Sheep](../electric-sheep/README.md#what-the-numbers-can-show) shows how hard it is to read a taste from such votes.

## Where the accounts don't agree

| | One account | Another | Source |
| --- | --- | --- | --- |
| Screens in the installation | 16, says Sims, and the museum too | "an arc of 20 large monitors", writes Kelly, with 20 children. That is the number on Sims's desk in the same book | [Sims, Ars Electronica 1993](https://webarchive.ars.electronica.art/en/archives/festival_archive/festival_catalogs/festival_artikel.asp%3FiProjectID=8824.html), [Centre Pompidou](https://www.centrepompidou.fr/en/program/calendar/event/c7Go8Ay), [Kelly, Out of Control](https://kk.org/mt-files/outofcontrol/ch14-e.html) |
| Numbers in a plant | 21 in the paper | 20 in the text for the prize | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), [Sims, Prix Ars Electronica 1991](https://webarchive.ars.electronica.art/en/archives/prix_archive/prix_projekt.asp%3FiProjectID=2420.html) |
| Generations until a picture is interesting | "often at least 10 to 40", in the paper | Within ten, and often as few as five, writes Kelly | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), [Kelly, Out of Control](https://kk.org/mt-files/outofcontrol/ch14-b.html) |
| Where the colour comes from | The formulas give colours themselves, as the paper says. Greenfield calls that intrinsic colour in 1998 | In 2000 Greenfield describes the same system as one with extrinsic colour, taken from a table | [Greenfield, 1998](https://archive.bridgesmathart.org/1998/bridges1998-29.pdf), [Greenfield, 2000](https://archive.bridgesmathart.org/2000/bridges2000-61.pdf), [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf) |

## Trying it out

Three things stay open in the paper. How many random formulas are any good? How far does a change of the formula move the picture? And do formulas really grow if nobody holds them back? We wrote a small program that breeds grey pictures from 22 functions of our own making. All details are [below](#how-the-model-was-made). Its numbers say something about this model and only hint at Sims's program, whose functions and chances aren't published.

A picture is *flat* here if at least 98 of 100 points have nearly the same grey. It is *grain* if neighbouring points have little to do with each other. Every other one is *usable*, which doesn't mean beautiful.

### How many random formulas show nothing?

| What is changed | Flat | Flat because the formula names no place (share of all) | Grain | Different usable pictures on a first screen of 20 | Source |
| --- | --- | --- | --- | --- | --- |
| Our starting point: an input is another formula in one case of three, otherwise half numbers, half X or Y | 29% | 23% | 1% | 13.7 | this page's own model, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf) |
| No numbers at the ends, only X or Y | 6% | 0% | 1% | 16.8 | this page's own model, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf) |
| Three numbers for each X or Y | 53% | 47% | 1% | 9.2 | this page's own model, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf) |
| Numbers from −10 to 10 and not from −1 to 1 | 42% | 23% | 0% | 10.8 | this page's own model, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf) |
| Only arithmetic | 27% | 19% | 0% | 14.1 | this page's own model, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf) |
| No noise | 32% | 24% | 0% | 13.1 | this page's own model, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf) |
| No functions with a single input, such as sine | 21% | 14% | 1% | 15.1 | this page's own model, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf) |
| Four times as many functions with a single input | 39% | 35% | 1% | 11.5 | this page's own model, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf) |

Each row changes one thing against the first, for 20,000 formulas. Margaret Boden, quoted by Greenfield, wrote that Sims's results are always "viable", because every formula gives some picture or other ([Greenfield, 1998](https://archive.bridgesmathart.org/1998/bridges1998-29.pdf)). That is true, but many of these pictures are one grey.

**The usual fault can be read, not seen.** Eight of ten flat pictures come from formulas in which neither X nor Y nor a noise stands. `(sin (* 0.3 0.7))` is the same everywhere. A program can find this in the text before it draws anything. If it refuses such formulas, 8% of the pictures that it draws are flat instead of 29%, and it fills a screen with 20 different usable pictures after drawing 23 instead of 30 (this page's own model, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf)). McGuire's Evolver removes nearly uniform pictures, slow formulas and doubles before the user sees them ([McGuire, 2000](https://cs.brown.edu/people/morgan/aa/paper/evolver-paper.htm)).

**Depth helps, up to a point.** We had expected deep random formulas to go wrong more often. They are flat less often, because a place is more likely to stand somewhere in them. But grain grows. In these formulas every input is another function until the given depth is reached:

| Functions nested inside each other | 1 | 2 | 3 | 4 | 5 | 6 | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Middle length in parts | 3 | 6 | 11 | 20 | 34 | 57 | this page's own model, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf) |
| Flat | 35% | 23% | 16% | 11% | 8% | 6% | this page's own model, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf) |
| Grain | 0% | 1% | 2% | 4% | 6% | 10% | this page's own model, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf) |
| Usable | 64% | 75% | 82% | 85% | 85% | 84% | this page's own model, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf) |

**Functions with one input cost more than they give.** Greenfield warns that chains of them can fade to a constant, or cancel each other out, and fill a formula with "dead weight" ([Greenfield, 2000](https://archive.bridgesmathart.org/2000/bridges2000-61.pdf)). In our model they do harm, but mainly for another reason: a chain has a single end, and if that is a number, everything is flat. Chains of 10 such functions that begin with X were flat in 11% of cases. With the five functions that Greenfield keeps it was 0.1% (this page's own model, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf) and [Greenfield, 2000](https://archive.bridgesmathart.org/2000/bridges2000-61.pdf)).

The demo asks the same with a smaller machine, which has twelve kinds of blocks and one tone. A sloth sells its patterns as roller blinds, and 24 of 100 are blank. Three rules that only read the label find 94 of 100 blank ones. The blinds, the rules and the counts are the demo's own.

<div class="demo" data-demo="must-the-sloth-pull-them-all-down" data-step="5" data-steps="1-10" markdown>

[Interactive demo: must the sloth pull them all down, steps 1 to 10](../../demos/must-the-sloth-pull-them-all-down.html#step=5&steps=1-10)

</div>

### How far does one change move the picture?

"The overall mutation frequency is scaled inversely in proportion to the length of the parent expression", says the paper ([Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf)). McGuire found it unclear how the length is meant to be measured ([McGuire, 2000](https://cs.brown.edu/people/morgan/aa/paper/evolver-paper.htm)). We count parts, and give each part a chance of 1 divided by the length. That makes one change in most children, however long the formula is (1.2 to 1.5 on average). We compare it with a fixed chance of 1 in 20 for each part, which makes 1.3 changes at 20 parts and 4.3 at 160. In both, a child without any change is drawn again. With one change on average, about a third of all children would otherwise be exact copies.

We had expected the first way to keep the picture's step steady. It doesn't:

| Length of the parent | 5 | 10 | 20 | 40 | 80 | 160 | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **About one change per child**: middle move of the picture | 19.8% | 14.2% | 8.5% | 3.7% | 0.8% | 0.0% | this page's own model, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf) |
| A tenth of the children move by at least | 46% | 41% | 34% | 25% | 17% | 10% | this page's own model, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf) |
| Children that look the same as the parent | 10% | 14% | 20% | 34% | 52% | 68% | this page's own model, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf) |
| **1 in 20 for each part**: middle move | 17.3% | 12.2% | 8.5% | 5.9% | 5.5% | 5.7% | this page's own model, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf) |
| Children that look the same | 13% | 15% | 20% | 26% | 29% | 26% | this page's own model, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf) |
| **Bred parents, about one change**: middle move | 19.6% | 14.1% | 10.0% | 5.8% | 3.2% | 2.1% | this page's own model, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf) |
| Children that look the same | 9% | 13% | 16% | 25% | 30% | 40% | this page's own model, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf) |
| **Bred parents, 1 in 20**: middle move | 18.1% | 12.5% | 10.4% | 8.7% | 8.4% | 12.0% | this page's own model, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf) |
| Children that look the same | 10% | 14% | 16% | 17% | 12% | 5% | this page's own model, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf) |
| Idle parts on average, random parents | 10% | 26% | 37% | 51% | 70% | 80% | this page's own model, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf) |
| Idle parts on average, bred parents | 11% | 25% | 32% | 43% | 52% | 61% | this page's own model, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf) |

The first parents are random formulas of the given length. *Bred* ones come out of the [lines of descent](#do-formulas-grow-by-themselves) below, in which dull pictures were refused. For 160 parts there were only 35 of them.

**Why it calms down.** Long formulas carry *idle* branches: one could put a single number in their place, and nobody would see it. Greenfield speaks of "dormant areas" in a formula, and of many mutations as "superficial" ([Greenfield, 1999](https://archive.bridgesmathart.org/1999/bridges1999-41.pdf)). To test whether they are the cause, we made single changes and noted where they struck. In a working part, 10 to 13% of the changes stay invisible at every length from 10 to 160. In an idle one it is 42% at 10 parts, and 91% at 160. What changes with length is how often an idle part is struck: 28% of the time at 10 parts, 80% at 160. In working parts the middle move falls too, but more slowly, from 13 to 4% (this page's own model, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf)).

**Is that good or bad?** Both. Kelly describes what seems to be the same rule as a help for landing softly, and quotes Sims: otherwise "things can get crazy as you are trying to fine-tune an image". But Kelly also tells that Sims often hit a wall, where even drastic choices didn't move the picture any more ([Kelly, chapter 14](https://kk.org/mt-files/outofcontrol/ch14-e.html), [an earlier part](https://kk.org/mt-files/outofcontrol/ch14-d.html)). Our model offers one possible reason, not a proof. The printed formulas have the lengths, 34 to 77 parts, at which a quarter to a half of our children look like their parent.

**What a program can do about it.** Everything needed is at hand, since it draws the children anyway. It can compare each with its parent and draw again if they look the same. At 80 parts that costs 1.4 to 2.1 pictures for each one shown. Or it can raise the chance for each part if too many children are twins. How many parts are idle can be found out too, but takes about one more picture for every part (this page's own model, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf)).

### Do formulas grow by themselves?

Sims warns that random changes alone may let formulas drift "towards large and slow forms", and advises making a decrease slightly more likely than an increase ([Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf)). We gave wrapping and unwrapping, and all other kinds, the same chance. Then we followed lines of descent under four choosers, none of whom looks at the formula:

| Middle length after | 10 | 20 | 40 | 80 | 160 generations | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Nobody chooses: a random child goes on | 12 | 15 | 21 | 24 | 24 | this page's own model, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf) |
| Refuses what is flat, grain, or looks like the parent | 15 | 18 | 21 | 23 | 22 | this page's own model, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf) |
| Wants small steps: a visible change, but not a strange picture | 19 | 25 | 34 | 38 | 39 | this page's own model, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf) |
| Wants detail: always the child with the finest pattern | 26 | 36 | 62 | not run | not run | this page's own model, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf) |

**They settle.** Without a chooser the middle length was still 23 after 640 generations, and the average 47. One line in ten had more than 100 parts. The reason is simple. Wrapping adds about the same amount to every formula. The kinds that take something away cut a whole branch, and in a long formula a branch is longer. Even wrapping twice as often as unwrapping only moves the middle length to a little over 40, and no unwrapping at all to about 35. Without fresh formulas (kind 1) the average was still climbing at the end, so they do most of the holding (this page's own model, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf)).

**What sets the length is the size of a fresh piece.** If a new random formula is always a single function, the middle length stays at 8 or 9. If its inputs are formulas in half of all cases, it goes to between 100 and 140. A maker who wants shorter formulas should turn there first (this page's own model, after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf)).

**And who chooses.** The chooser who loves detail gets formulas three times as long as nobody. That is what Sims wants: "a larger size should be due to selection of improvements" ([Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf)). So our model supports the aim. It doesn't show that the advice is needed to reach it, at least with these kinds and chances.

### How the model was made

- **Picture.** 64 × 64 points, X and Y from −1 to 1. The value −1 is black and 1 is white, and what lies beyond is cut. There is no colour. The size matters little: with 128 points a side 32% were flat in place of 29% (after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf)).
- **Functions.** Eight for arithmetic: plus, minus, times, divided by, remainder, the smaller and the larger of two values, and the absolute value. Five curves: sine and cosine of π times the input, arctangent, logarithm and power, the last two of the absolute value and with exponents between −4 and 4. Three on bits: *and*, *or* and *exclusive or*, on the value turned into a whole number from 0 to 255. Two choices: one that takes its second input where the first is above 0 and else the third, and a mix of two by a third. Two noises, plain and warped. Two that look at neighbours: a square blur over 1 to 8 points to each side (eight times its number), and the steepness of the slope at each point. Dividing by less than a millionth gives 0, and results stay within a million (after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), section 4.1).
- **Noise.** Random values at the corners of a square grid, joined by the curve 3t² − 2t³. One number sets the spacing, at least 0.02, and one the pattern. The warped noise takes two inputs in place of X and Y. These numbers, and the width of the blur, are always plain numbers (after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), section 4.1).
- **Random formulas.** Every function has the same chance. An input is another formula with a chance of 1/3, and otherwise a number between −1 and 1 or a variable, with equal chance (after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), section 4.1; the chances are ours).
- **Changes.** The program goes through the parts from the outside in. If one is struck, it gets one of the kinds that fit it, all with the same chance, and its branch isn't visited again. A number moves by up to 0.4, the amount that the paper uses for plants. A fresh formula always begins with a function. A new function keeps the old inputs in their order, drops those it can't use, and draws missing ones. A wrapped part goes to a random input. A copy may come from any other part of the parent. If no part was struck, everything is drawn again (after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), sections 3.2 and 4.2).
- **Verdicts.** Flat: 98 of 100 points lie within 8 of 255 steps of grey from the middle one. Grain: between neighbours the average squared difference is more than half of what two points picked anywhere would have. The distance of two pictures is the average difference in brightness. Two unrelated usable pictures lie 34% apart in the middle case, and a tenth of all pairs under 19%. Idle: a branch that can be replaced by its own middle value, moving the picture by less than 1% (after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf)).
- **Parents.** For each length 500 random formulas within 10% of it, usable, and made with a chance of 1/2 for a nested input so that long ones turn up. Each had 20 children. The bred ones are 35 to 400 for each length, at most one from each line. The table of the seven kinds rests on 1,000 parents of 18 to 22 parts with 20 children for each kind (after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf)).
- **Choosers.** The second sees up to 20 children and takes the first that suits, or the last if none does. The third accepts moves from 1 to 19%, and keeps the parent if none suits. The fourth looks at 20 and takes the usable one with the highest value in the test for grain. There were 1,000, 1,200, 150 and 100 lines. The first starts from any random formula, the others from a usable one (after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf)).
- **What a program could know.** The length, whether a place is named, the verdicts, and the distance to the parent: all of them. Where a small step ends and a strange picture begins (19% here) is our choice. A maker would have to look at pairs of pictures to set it. That a fresh piece of a certain size leads to a certain length shows only by trying (after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf)).
- **Other settings.** With arithmetic alone and about one change per child, the middle move falls from 17% at 5 parts to 1% at 80. Without any numbers at the ends it falls from 20 to 1%. A measure that ignores brightness, one minus the correlation, falls from 0.57 to 0.02, and stays near 0.2 from 40 parts on with the fixed chance (after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf)).
- **Checks.** A second program in another language, written separately, gave the same verdict and distance for 3,000 formulas and one child of each. With its own random draws it found 28% flat, middle moves of 20, 8, 4 and 1% at 5, 20, 40 and 80 parts, and middle lengths of 20, 22, 32 and 65 after 40 generations for the four choosers. Its rows for the first screen lie within 1 point of the table, those for the kinds of change and for idle parts within 4. A third program was written from this description alone. It found 32% flat, middle moves of 19, 7 and 0.5% at 5, 20 and 80 parts, and a middle length of 20 parts after 160 generations without a chooser (after [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf)).

**What the model can't say.** A person has a goal, a memory and a taste, and none of our choosers does. In colour a change may show that doesn't show in grey. A pattern that moves a little to the side counts as a large change here, although the eye may take it for the same picture. And 22 functions of ours aren't the 36 of the paper.

## What came of it

| Who and when | What they took from Sims, and what they changed | Source |
| --- | --- | --- |
| Baluja, Pomerleau and Jochem, 1994 | Nine pictures on a screen, two parents, and one mutation for each child. A neural network learned from the marks that one person had given to 400 pictures, and then picked by itself. It threw out bad pictures well and was less sure about good ones. When the person marked some pictures twice, the marks weren't always the same (Developer) | [Baluja et al., 1994](https://publications.ri.cmu.edu/storage/publications/pub_files/pub3/baluja_shumeet_1994_1/baluja_shumeet_1994_1.pdf) |
| International Genetic Art II, 1994 to 1996 | A website by John Mount, Scott Neal Reilly and Michael Witbrock, on which all visitors voted on the same pictures. It was "inspired by the work of Scott Neal Reilly which itself drew inspiration from Karl Sims" (Developer) | [Mount, History](https://johnmount.github.io/mzlabs/GeneticArt/history.html) |
| Karl Sims, *Galápagos*, 1997 | The installation again, with animated creatures on 12 screens and a computer for each (Developer, museum page) | [ICC, Tokyo](https://www.ntticc.or.jp/en/archive/works/galapagos/) |
| Gary R. Greenfield, 1998 to 2000 | Two small numbers at every part, which can drift, so that a picture can move slowly while its formula stays. Later, small filters judge in place of a person (Developer) | [Greenfield, 1998](https://archive.bridgesmathart.org/1998/bridges1998-29.pdf), [Greenfield, 2000](https://archive.bridgesmathart.org/2000/bridges2000-61.pdf) |
| Electric Sheep, since 1999 | "The aesthetic selection used by Electric Sheep is inspired by Karl Sims", wrote Scott Draves. Its pictures come from functions that move a point, and many people vote. See [its page](../electric-sheep/README.md) (Developer) | [Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf) |
| Morgan McGuire, Evolver, 2000 | A rebuild in Java in which ready-made pictures, such as a slope from dark to light, take the place of X and Y, with a test against dull pictures and a console for the chance of each function (Developer) | [McGuire, 2000](https://cs.brown.edu/people/morgan/aa/paper/evolver-paper.htm) |
| Small networks that draw | Alexander Mordvintsev traces the use of functions from coordinates to colour back to Sims, and names Kenneth Stanley among those who developed it further. Stanley is one of the makers of [Picbreeder](../picbreeder/README.md) (Analysis: an artist's view) | [Le Random, 2025](https://www.lerandom.art/editorial/karl-sims-alexander-mordvintsev-on-merging-technology-and-biology) |

In 1994 Sims bred the [Evolved Virtual Creatures](../evolved-virtual-creatures/README.md), judged by a physics simulation and not by a person. We found no game whose makers name the paper of 1991 as the source of its textures.

## Family

What came before and after, as far as sources say, with what each one changed in how it makes its content. The table is data from [lineage.csv](../lineage.csv), shown with the other families on [Families of games](../families.md):

<!-- lineage:genetic-images -->

| Game | Year | Descends from | What it changed in generation | Evidence | Source |
| --- | --- | --- | --- | --- | --- |
| Genetic Images | 1993 | — | The first of this family, research of 1991 and an installation of 1993: pictures worked out from formulas that people breed by picking | Developer | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), [Sims, Ars Electronica 1993](https://webarchive.ars.electronica.art/en/archives/festival_archive/festival_catalogs/festival_artikel.asp%3FiProjectID=8824.html) |
| International Genetic Art II | 1994 | Genetic Images (influence) | A website where all visitors vote on the same pictures | Developer | [Mount, History](https://johnmount.github.io/mzlabs/GeneticArt/history.html) |
| [Electric Sheep](../electric-sheep/README.md) | 1999 | Genetic Images (influence) | Moving pictures from a few functions and a jumping point in place of formulas, and a crowd that votes at home | Developer | [Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf) |
| Evolver | 2000 | Genetic Images (based on) | Functions that take whole pictures, a test against dull and double pictures, and a console for the chance of each function | Developer | [McGuire, 2000](https://cs.brown.edu/people/morgan/aa/paper/evolver-paper.htm) |

<!-- /lineage:genetic-images -->

## What the sources don't say

- How large the pictures were, how a value became a brightness, and what the functions do exactly. For the time of a new screen of 20 there is only Kelly's word "milliseconds" ([Kelly, Out of Control](https://kk.org/mt-files/outofcontrol/ch14-b.html)). The paper leaves out the functions on purpose, because the ways of combining them matter more ([Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf)).
- The chance for each kind of mutation, for a mating, or for an input to be another formula ([Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf)).
- How the installation counted: how long one had to stand there, how many could be chosen, and what happened if nobody stood anywhere ([Sims, Ars Electronica 1993](https://webarchive.ars.electronica.art/en/archives/festival_archive/festival_catalogs/festival_artikel.asp%3FiProjectID=8824.html)).
- How many people took part. An article of 1994 in *Art New England* is said to count the choices and the pictures, but the copy that we know of lies on Sims's website, which couldn't be opened. The [museum's page](https://www.centrepompidou.fr/en/program/calendar/event/c7Go8Ay) gives no figures.
- What two later papers by Sims found. "Interactive Evolution of Dynamical Systems" ([listed here](https://www-users.york.ac.uk/~ss44/books/pages/s/KarlSims.htm)) and "Interactive Evolution of Equations for Procedural Models" of 1993 couldn't be opened. By their abstracts they breed rules for cellular automata, differential equations on a grid, and curved surfaces.

## Versions

| When | What changed in generation | Source |
| --- | --- | --- |
| 1990 | *Panspermia*: bred plants in a film, dated by the paper's list of references (Developer) | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf) |
| July 1991 | The paper: formulas in place of fixed lists of numbers, for pictures, solid textures and moving pictures (Developer) | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf) |
| 1992 | *Primordial Dance* and *Liquid Selves* win a Golden Nica together: blends along several formulas, and surfaces from formulas (Developer) | [Sims, Prix Ars Electronica 1992](https://webarchive.ars.electronica.art/en/archives/prix_archive/prix_projekt.asp%3FiProjectID=2424.html) |
| 3 March to 2 May 1993 | Genetic Images at the Centre Pompidou: 16 pictures, many choosers, a memory for favourites (Developer, museum) | [Centre Pompidou](https://www.centrepompidou.fr/en/program/calendar/event/c7Go8Ay), [Sims, Ars Electronica 1993](https://webarchive.ars.electronica.art/en/archives/festival_archive/festival_catalogs/festival_artikel.asp%3FiProjectID=8824.html) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Read a random formula before you draw it. If nothing in it depends on the place, refuse it. After that, test the picture for a single flat tone | [`TAX-29`](../../general/taxonomy.md#TAX-29), and [`TAX-4`](../../general/taxonomy.md#TAX-4) for the limit on tries | [McGuire, 2000](https://cs.brown.edu/people/morgan/aa/paper/evolver-paper.htm), and this page's own model |
| Measure each function's time once, add the times up for a formula, and never show one that would make people wait | [`TAX-29`](../../general/taxonomy.md#TAX-29) | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), section 4.2 |
| Measure a mutation on the finished result, not in the recipe. The same number of changes can change one picture beyond recognition and leave another as it was | [`SBS-22`](../../general/search-based.md#SBS-22) sets the rate in the recipe. For checking it on the result no rule yet | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), [Greenfield, 1999](https://archive.bridgesmathart.org/1999/bridges1999-41.pdf), and this page's own model |
| Don't waste a place on the screen on a child that nobody can tell from its parent or from another child. Make more than you show | [`SBS-39`](../../general/search-based.md#SBS-39) | [McGuire, 2000](https://cs.brown.edu/people/morgan/aa/paper/evolver-paper.htm), and this page's own model |
| Look at everything that adds and everything that cuts before you balance two of them. In our model the size of a fresh piece set the length, and wrapping against unwrapping mattered less | [`SBS-27`](../../general/search-based.md#SBS-27) | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), and this page's own model |
| Write the seed of each noise into the recipe as a number. The pattern then stays while everything round it changes | [`TEX-11`](../../specific/textures/README.md#TEX-11) uses one seed for the whole graph. For recipes that are bred no rule yet | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), section 4.1 |
| To lead from one generated picture to another, blend the recipes where they differ, and let the shared rest work on the mixture | [`TEX-48`](../../specific/textures/README.md#TEX-48) | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), section 4.5, [McGuire, 2000](https://cs.brown.edu/people/morgan/aa/paper/evolver-paper.htm) |
| Keep favourites with their recipes from the first day, and let the next person go on from them | [`SBS-10`](../../general/search-based.md#SBS-10), [`TAX-39`](../../general/taxonomy.md#TAX-39) | [Sims, 1991](https://www.karlsims.com/papers/SimsSiggraph91.pdf), appendix, [Sims, Ars Electronica 1993](https://webarchive.ars.electronica.art/en/archives/festival_archive/festival_catalogs/festival_artikel.asp%3FiProjectID=8824.html) |
| Before a program learns somebody's taste, let them mark a few results twice. That shows how exact the program can become at best | [`SBS-34`](../../general/search-based.md#SBS-34) says the same of votes | [Baluja et al., 1994](https://publications.ri.cmu.edu/storage/publications/pub_files/pub3/baluja_shumeet_1994_1/baluja_shumeet_1994_1.pdf) |

## Open-source implementations

- `5` [Gart](https://github.com/JohnMount/Gart/tree/ba0a855bfbc7883522971cb9a24c6cc539c982b4) (John Mount, GPL 2; Developer of a later system): the Java program behind the later Genetic Art pages, with example formulas. Its functions work on numbers with four components, three of which become red, green and blue.

## Tutorials and further reading

- `5` [A Tool for the Procedural Generation of Shaders using Interactive Evolutionary Algorithms](https://arxiv.org/abs/2312.17587) (Elio Sasso, Daniele Loiacono and Pier Luca Lanzi, 2023): breeding shader graphs inside the Unity editor. It doesn't name Sims, but it is the nearest thing to this method in a game maker's tool that we found.
