# Tanagra: a platformer level made by a person and a program together

Tanagra is a research tool for drawing levels of a platformer, a side-view game about running and jumping. A person and a program work on the same level at the same time. The person puts down a few platforms and sets the pace. The program fills in the rest so that the level can be finished, or says that there is no such level ([Smith, Whitehead and Mateas, June 2010, abstract](https://api.openalex.org/works/doi:10.1145/1822348.1822376)). Gillian Smith, Jim Whitehead and Michael Mateas made it at the University of California, Santa Cruz ([demonstration paper, 2010](https://cdn.aaai.org/ojs/12379/12379-52-15907-1-2-20201228.pdf)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

The question of this page: how do two such different partners share one level, and what happens when they can't agree? In short:

- **What the person pins stays.** The program may move everything else, and tries to move as little as possible ([PCG book, chapter 11](https://www.pcgbook.com/chapter11.pdf)).
- **The program's half is split again.** One part chooses what the player does in each stretch of the level. Another part works out the exact places ([demonstration paper, 2010](https://cdn.aaai.org/ojs/12379/12379-52-15907-1-2-20201228.pdf)). If no places fit, the first part has to choose something else ([Karth and Adam M. Smith, 2017](https://adamsmith.as/papers/wfc_is_constraint_solving_in_the_wild.pdf)).
- **That second try carries most of the weight.** In our small model of such a level, with three platforms fixed at random, 12% of the requests could be met by moving things alone. 69% could be met if the actions might change as well ([our model](#how-our-numbers-were-made)).
- **The promise is narrow.** The level can be finished. Whether it is any good stays with the person ([PCG book, chapter 11](https://www.pcgbook.com/chapter11.pdf)).
- **A "no" came without a reason,** as far as we could read. In our model two of the wishes were enough to explain three out of four dead ends, so a tool could name them ([our model](#how-our-numbers-were-made)).
- **We don't know whether it helped anybody.** We found no test of Tanagra with people. Tests of later tools point in both directions ([Guzdial et al., 2019](https://arxiv.org/abs/1901.06417), [Guzdial, Sturtevant and Yang, 2021](https://arxiv.org/abs/2110.04147)).

**Terms.** A *beat* is a stretch of the level in which the player does one thing, such as jumping over a gap. A *pattern* is a small arrangement of platforms, gaps and enemies that asks for this action. A platform is *pinned* when the program may no longer move it. A *constraint* is a condition that must hold, and a *solver* is a program that looks for values which meet all of them. Tools in which person and program both make decisions are called *mixed-initiative*.

**A note on evidence.** The makers speak first-hand in a short paper of 2010, in the abstracts of two longer papers of 2010 and 2011, in a paper of 2011 that Michael Mateas wrote with Adam M. Smith, and in three later texts that Gillian Smith wrote or co-wrote. The two longer papers themselves couldn't be opened: the publishers' sites and the university's servers refuse programs or don't answer, and the address of the author's own copy no longer exists. The same goes for Gillian Smith's dissertation of 2012, which has a chapter on Tanagra ([platformer levels](../../specific/platformer-levels/README.md#adopted-references) lists it). Some of what we call missing below may stand there, and first-hand text of only a few pages carries this page. Our best witness is Adam M. Smith, who worked in the same laboratory but isn't one of the makers. Two of their texts tell what one sees on the screen: the paper with Mateas ([2011](https://adamsmith.as/papers/caricatures.pdf)) and a dissertation ([2012](https://adamsmith.as/papers/amsmith_dissertation_-_mechanizing_exploratory_game_design.pdf)). They are also one of the two authors of [Karth and Adam M. Smith, 2017](https://adamsmith.as/papers/wfc_is_constraint_solving_in_the_wild.pdf), so these three aren't independent of each other. How the tool repairs a level and gives up (steps 8 and 9 below) rests on the dissertation alone. The others, as far as we can tell, write about the papers. Two people here are called Smith, so this page always gives the first name. Numbers of our own are marked.

Related pages: [Ropossum](../ropossum/README.md) breeds the rest of a level around the pieces that a designer keeps. [Baba is Y'all](../baba-is-yall/README.md) lets people and a search improve each other's levels. [Germinate](../gemini-germinate/README.md) asks a solver for whole small games. [Platformer levels](../../specific/platformer-levels/README.md) explains Launchpad, an earlier generator by the same group, and the demo [Rhythm-based platformer levels](../../demos/rhythm-levels.html) rebuilds it.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Gillian Smith, Jim Whitehead and Michael Mateas, Expressive Intelligence Studio, University of California, Santa Cruz. Shown at two conferences in 2010, journal article in 2011. The makers call it a prototype (Developer) | [demonstration paper, 2010](https://cdn.aaai.org/ojs/12379/12379-52-15907-1-2-20201228.pdf), [abstract, 2010](https://api.openalex.org/works/doi:10.1145/1822348.1822376), [abstract, 2011](https://api.openalex.org/works/doi:10.1109/tciaig.2011.2159716) |
| Generates | The platforms, gaps, enemies, stompers and springs of one level ([Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers): game scenarios) (Developer) | [demonstration paper, 2010](https://cdn.aaai.org/ojs/12379/12379-52-15907-1-2-20201228.pdf) |
| When | While a person is designing. The generator keeps running and reacts to each change (Developer) | [abstract, 2010](https://api.openalex.org/works/doi:10.1145/1822348.1822376), [demonstration paper, 2010](https://cdn.aaai.org/ojs/12379/12379-52-15907-1-2-20201228.pdf) |
| Seed | We found none named | [demonstration paper, 2010](https://cdn.aaai.org/ojs/12379/12379-52-15907-1-2-20201228.pdf) |
| Approach | [Mixed authorship](../../general/taxonomy.md#how-a-generator-behaves-seven-axes): a planner that reacts to the person, with a [constraint solver](../../general/constraint-solving.md) under it (Developer) | [demonstration paper, 2010](https://cdn.aaai.org/ojs/12379/12379-52-15907-1-2-20201228.pdf) |
| For whom | Not quite settled. The user is "assumed to be a level designer" in 2011 (Developer), and in one place of the dissertation "assumed to be a novice" (Analysis) | [Adam M. Smith and Mateas, 2011](https://adamsmith.as/papers/caricatures.pdf), [Adam M. Smith, 2012](https://adamsmith.as/papers/amsmith_dissertation_-_mechanizing_exploratory_game_design.pdf) |

## Adopted references

- `7` [Tanagra: An Intelligent Level Design Assistant for 2D Platformers](https://cdn.aaai.org/ojs/12379/12379-52-15907-1-2-20201228.pdf) (Gillian Smith, Jim Whitehead and Michael Mateas, AIIDE 2010; Developer): two pages with the patterns, the two halves of the program and a drawing of how they talk to each other. **Start here.**
- `7` [Mixed-initiative content creation](https://www.pcgbook.com/chapter11.pdf) (Antonios Liapis, Gillian Smith and Noor Shaker, *Procedural Content Generation in Games*, chapter 11, 2016; Developer for this tool): pinning, the fewest moves, what later versions added, and the questions that every such tool has to answer.
- `6` [Computational Caricatures: Probing the Game Design Process with AI](https://adamsmith.as/papers/caricatures.pdf) (Adam M. Smith and Michael Mateas, 2011; Developer, since Mateas is one of the makers): what Tanagra looks like in use, what it leaves out, and what it asks of its users.
- `6` [Mechanizing Exploratory Game Design](https://adamsmith.as/papers/amsmith_dissertation_-_mechanizing_exploratory_game_design.pdf) (Adam M. Smith, dissertation, University of California, Santa Cruz, 2012; Analysis by a colleague): how Tanagra repairs a level, and a rebuilt core in another technique with a frank comparison (section 10.5.3).
- `6` [Friend, Collaborator, Student, Manager: How Design of an AI-Driven Game Level Editor Affects Creators](https://arxiv.org/abs/1901.06417) (Matthew Guzdial, Nicholas Liao, Jonathan Chen, Shao-Yu Chen, Shukan Shah, Vishwa Shah, Joshua Reno, Gillian Smith and Mark O. Riedl, CHI 2019; Developer of another tool): two studies with people who share a platformer level with a program. Tanagra's first author is among the writers.
- `6` [The Impact of Visualizing Design Gradients for Human Designers](https://arxiv.org/abs/2110.04147) (Matthew Guzdial, Nathan Sturtevant and Carolyn Yang, 2021; Developer of another tool): the same editor with and without a constant display of advice. Easier with it, and liked better without.
- `6` [Procedural Content Generation: An Overview](https://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter40_Procedural_Content_Generation_An_Overview.pdf) (Gillian Smith, *Game AI Pro 2*, chapter 40, 2015; Developer): the trouble with generators in layers, with Tanagra as the example of a mixture.
- `5` [Lode Encoder: AI-constrained co-creativity](https://arxiv.org/abs/2308.01312) (Debosmita Bhaumik, Ahmed Khalifa and Julian Togelius, IEEE Conference on Games 2021; Developer of another tool): the opposite division of work, and what happens without a promise that levels can be finished.
- `4` [Tanagra: a mixed-initiative level design tool](https://api.openalex.org/works/doi:10.1145/1822348.1822376) (Gillian Smith, Jim Whitehead and Michael Mateas, FDG 2010; Developer; the record at OpenAlex, with the abstract only, stored word by word): the main conference paper.
- `4` [Tanagra: Reactive Planning and Constraint Solving for Mixed-Initiative Level Design](https://api.openalex.org/works/doi:10.1109/tciaig.2011.2159716) (the same authors, IEEE TCIAIG 3(3), 2011; Developer; the record at OpenAlex, abstract only): the journal article.

## How it works

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Begin with an empty canvas.** The person paints platforms, or presses a button that fills the canvas at once. Both can be done alone: a level all by hand, or one all by the program | Either partner may start | Developer | [Adam M. Smith and Mateas, 2011](https://adamsmith.as/papers/caricatures.pdf) |
| 2 | **Fix what matters.** The person can pin a platform at an exact place. That adds its position as one more condition. They can also change the pace without touching a platform: add a beat, take one out, or make one longer or shorter. In the latest version one can say for each beat which patterns one likes or dislikes. A paper from another university adds that one can ask for an enemy in a certain beat | [Fixed choices first](../../general/constraint-solving.md#CONS-5) | Developer (the enemy: Analysis) | [PCG book, chapter 11](https://www.pcgbook.com/chapter11.pdf), [demonstration paper, 2010](https://cdn.aaai.org/ojs/12379/12379-52-15907-1-2-20201228.pdf), [Bauer et al., 2013](https://grail.cs.washington.edu/wp-content/uploads/2015/08/bauer2013aro.pdf) |
| 3 | **Notice the change.** All parts share one memory. The planner watches it and reacts to what the person did. It is written in ABL, the language in which the characters of [Façade](../facade/README.md) were written | A planner that reacts instead of following a finished plan | Developer | [demonstration paper, 2010](https://cdn.aaai.org/ojs/12379/12379-52-15907-1-2-20201228.pdf) |
| 4 | **Give every open beat something to do.** There are five patterns for one beat: a long platform, a gap between two platforms, an enemy on a platform, a stomper on a platform, and a spring that throws the player over a gap. Two patterns span several beats: staircases, and pits or mesas. Those are made of the small ones, with a condition on top, such as steps of equal height | [Actions before places](../../specific/platformer-levels/README.md#PLAT-1) | Developer | [demonstration paper, 2010](https://cdn.aaai.org/ojs/12379/12379-52-15907-1-2-20201228.pdf) |
| 5 | **Write down the conditions.** Positions and sizes are left open as unknowns. A simple model of how the player's figure moves limits the gaps. A pattern must be as long as its beat lasts. A gap can't be zero wide and zero high at the same time | [Hard requirements as constraints](../../general/constraint-solving.md#CONS-4) | Developer | [demonstration paper, 2010](https://cdn.aaai.org/ojs/12379/12379-52-15907-1-2-20201228.pdf) |
| 6 | **Let the solver find numbers.** Choco, an open-source Java library, looks for values that meet all conditions and hands them back, and the planner goes on with the rest of the level | [Constraint solving](../../general/constraint-solving.md) | Developer | [demonstration paper, 2010](https://cdn.aaai.org/ojs/12379/12379-52-15907-1-2-20201228.pdf) |
| 7 | **If no numbers fit, change the actions.** The solver only says that its question has no answer. The planner then has to ask another one, for example with another action in one of the beats | [Going back](../../general/constraint-solving.md#CONS-6) | Analysis | [Karth and Adam M. Smith, 2017](https://adamsmith.as/papers/wfc_is_constraint_solving_in_the_wild.pdf) |
| 8 | **Repair near the change first.** If a new platform breaks the level, the program first looks for a shift close by. Then it looks further away with ever larger changes, and may give up a staircase or a pit for it | A search that widens | Analysis (seen in use) | [Adam M. Smith, 2012](https://adamsmith.as/papers/amsmith_dissertation_-_mechanizing_exploratory_game_design.pdf) |
| 9 | **Show the search.** Platforms come and go on the canvas while the program looks | The search as a message | Analysis (seen in use) | [Adam M. Smith, 2012](https://adamsmith.as/papers/amsmith_dissertation_-_mechanizing_exploratory_game_design.pdf) |
| 10 | **Finish or give up.** The person gets a level, or learns that there is none. Then they judge, pin what they like, and ask again | The person decides | Developer (abstract), Analysis | [abstract, 2010](https://api.openalex.org/works/doi:10.1145/1822348.1822376), [Adam M. Smith, 2012](https://adamsmith.as/papers/amsmith_dissertation_-_mechanizing_exploratory_game_design.pdf) |

In a usual demonstration the person drew only "a few sparse platforms", asked for the large gaps to be filled, and tidied up at the end. Nearly all sizes and places came from the machine ([Adam M. Smith and Mateas, 2011](https://adamsmith.as/papers/caricatures.pdf)). No source follows one request from start to end, so the order of steps 7 to 9 is ours.

The demo has two such partners, with a wall, a cat and rules of its own. You hang a few shelves and screw them on, and a beaver hangs the rest so that the cat gets across. With three shelves fixed, 21 of 100 walls can be finished by moving alone, and 63 if the actions may change as well.

<div class="demo" data-demo="shelves-for-an-old-cat" data-step="5" data-steps="1-6" markdown>

[Interactive demo: shelves for an old cat, steps 1 to 6](../../demos/shelves-for-an-old-cat.html#step=5&steps=1-6)

</div>

## What it promises

**The level can be finished.** The makers write that the generator "will never produce an unplayable level" ([demonstration paper, 2010](https://cdn.aaai.org/ojs/12379/12379-52-15907-1-2-20201228.pdf)). Nobody plays the level to find that out. The promise comes from the conditions: each platform's right end lies to the right of its left end, and each gap is within the reach of a jump ([Adam M. Smith, 2012](https://adamsmith.as/papers/amsmith_dissertation_-_mechanizing_exploratory_game_design.pdf)). So it is as good as the model of the jump, and no better (our remark).

**It says nothing about fun.** The textbook puts the division like this. The program is faster at making many versions. People are better at having ideas and at judging. With the promise in place, the first tests with players no longer have to ask whether a place can be reached, and can ask whether the level is fun ([PCG book, chapter 11](https://www.pcgbook.com/chapter11.pdf)).

**It only holds for what the program knows.** The same chapter says of all such tools that whatever a person can make with them must be something that the program could make alone ([PCG book, chapter 11](https://www.pcgbook.com/chapter11.pdf)). In Tanagra that leaves much out. Another textbook notes that it is "limited to linear levels", and another group that it is made for ways from left to right ([AI and Games, 2nd edition, p. 273](https://gameaibook.org/), [Bauer et al., 2013](https://grail.cs.washington.edu/wp-content/uploads/2015/08/bauer2013aro.pdf)). The paper of 2011 lists what a real editor would need: flying enemies, optional paths, background pictures, tiles of one's own, and a way to use a level in a game. "Tanagra lacks a “save” button". That isn't meant as a reproach. The authors, one of the makers among them, call the tool a caricature. It exaggerates one idea so that people can see it ([Adam M. Smith and Mateas, 2011](https://adamsmith.as/papers/caricatures.pdf)).

## When nothing fits

A person who pins freely will sooner or later ask for something impossible. Tools of this kind have found different answers:

| Tool | What it does | Evidence | Source |
| --- | --- | --- | --- |
| Tanagra | Keeps the person's platforms and tries everything else, near before far. If it "cannot quickly find a repair", it gives up | Analysis (seen in use) | [Adam M. Smith, 2012](https://adamsmith.as/papers/amsmith_dissertation_-_mechanizing_exploratory_game_design.pdf) |
| Adam M. Smith's rebuilt core, 2012 | Puts a level that can be finished above nearly everything. The person's wishes may be broken, but as few as possible, and an action counts for more than an exact place. Only a pattern that the person insists on is never broken. The example with ten beats took less than half a second | Developer (of the rebuilt core) | [Adam M. Smith, 2012](https://adamsmith.as/papers/amsmith_dissertation_-_mechanizing_exploratory_game_design.pdf) |
| A tool for the order of levels in the puzzle game Refraction, 2013 | Leaves the person's plan as it is and marks in red which rule it breaks | Developer | [Butler et al., 2013](https://adamsmith.as/papers/uist2013_progression.pdf) |
| Germinate, 2020 | Says that there is no result, and not why. That was the most common complaint of its four testers. Michael Mateas is among its authors, too | Developer | [Kreminski et al., 2020](https://mkremins.github.io/publications/Germinate_AIIDE2020.pdf) |
| Lode Encoder, 2021 | Makes no promise that a level can be finished. People had to find the last missing tile of a ladder themselves, until a wand was added that copies the commonest tile next to it | Developer | [Bhaumik et al., 2021](https://arxiv.org/abs/2308.01312) |

**Is a "no" a proof?** The two accounts of Tanagra differ here. By the makers' abstract the person learns "that there is no level that meets their requirements" ([abstract, 2010](https://api.openalex.org/works/doi:10.1145/1822348.1822376)). By the witness's account the program stops when it hasn't found one quickly ([Adam M. Smith, 2012](https://adamsmith.as/papers/amsmith_dissertation_-_mechanizing_exploratory_game_design.pdf)). Both can be true of different cases. For the person it matters. The first means that a wish has to go, and the second means that another try may help (our reading). Other tools keep the two apart. MiniZinc, a language for such problems, has one message for a problem without a solution and another for a search that ended without knowing ([MiniZinc handbook](https://docs.minizinc.dev/en/stable/command_line.html)).

**Watching instead of reading.** We found no word that Tanagra names the wishes that clash. It has something else. Because the search runs in the open, "observing it struggle" can show a person where the trouble lies ([Adam M. Smith, 2012](https://adamsmith.as/papers/amsmith_dissertation_-_mechanizing_exploratory_game_design.pdf)). The rebuilt core finds better repairs but works in silence. Its maker sees that as a loss ([Adam M. Smith, 2012](https://adamsmith.as/papers/amsmith_dissertation_-_mechanizing_exploratory_game_design.pdf)). Whether a computer can explain itself is one of the textbook's open questions for such tools ([PCG book, chapter 11](https://www.pcgbook.com/chapter11.pdf)).

### What the second half is worth

How often does nothing fit, and what helps? We found no numbers, so we built a small model. It has ten beats of ten columns, and each beat has one of Tanagra's five patterns for a single beat, which we call its action. Heights go from 0 to 20. The limits follow Adam M. Smith's rebuilt core: a jump is at most 4 wide and 4 high, and a spring reaches 8 up or down. Then somebody pins platforms at random places.

| Pinned platforms | A level exists, all ten actions stay as they were | A level exists, actions may change | Source |
| --- | --- | --- | --- |
| 1 | 89% | 100% | [our model](#how-our-numbers-were-made) |
| 2 | 42% | 89% | [our model](#how-our-numbers-were-made) |
| 3 | 12% | 69% | [our model](#how-our-numbers-were-made) |
| 4 | 3% | 46% | [our model](#how-our-numbers-were-made) |
| 5 | under 1% | 27% | [our model](#how-our-numbers-were-made) |
| 6 | under 1% | 13% | [our model](#how-our-numbers-were-made) |

A solver that can only shift platforms soon runs out of room. One reason is that a beat with an enemy or a stomper is flat and gains no height. It isn't the only one: with just three flat beats in ten, still only about 22% of the requests with three pins can be met. The part that may turn one action into another makes the difference. The price is the person's rhythm, and it's small. With three pins, one changed action out of ten was enough in 27% of the requests, and two in another 21%. Only one request in ten needed more. In 30% nothing helped ([our model](#how-our-numbers-were-made)). A person who set the pace with care should still be told which beats were changed (our conclusion).

People don't pin at random. If all heights are drawn from the lowest nine instead of all 21, 28% of the requests with three pins can be met as they are, and 92% if actions may change. The gap stays ([our model](#how-our-numbers-were-made)).

### Two wishes are mostly enough to explain a "no"

Now let the person ask for three platforms and also for a certain action in three of the beats. 47% of these requests have no level. For each of them we looked for the smallest group of wishes that can't be met together:

| Smallest group that clashes | Share of the impossible requests | Source |
| --- | --- | --- |
| Two wishes | 76% | [our model](#how-our-numbers-were-made) |
| Three | 20% | [our model](#how-our-numbers-were-made) |
| Four or more | 4% | [our model](#how-our-numbers-were-made) |

In 63% of all cases the group is two pinned platforms, nearly always neighbours, that are too far apart in height. In 19% it is two platforms and an action for a beat between them, mostly a flat one ([our model](#how-our-numbers-were-made)). There is a simple reason. In a level that runs in one line, a pinned platform cuts the problem in two, and what lies to its left hardly affects what lies to its right (our reading). We didn't try levels with branches.

This makes a good message possible. If the person only hears "no" and drops one of the six wishes at random, that helps in 34% of the cases. If the tool names a smallest group and the person drops one wish of it, it helps in 88% ([our model](#how-our-numbers-were-made)). The makers of Germinate found that hard to do for their games, because many conditions can fail at the same time ([Kreminski et al., 2020](https://mkremins.github.io/publications/Germinate_AIIDE2020.pdf)). In a level that runs in one line it's easy, at least in our model.

What a named reason is worth can be tried in step 7 of the demo. After a bare "no", taking out one of six wishes at random helps in 34 of 100 cases, and taking out one of those that clash in 88. Tanagra itself, as far as we found, gives no reason.

<div class="demo" data-demo="shelves-for-an-old-cat" data-step="7" data-steps="7-10" markdown>

[Interactive demo: shelves for an old cat, steps 7 to 10](../../demos/shelves-for-an-old-cat.html#step=7&steps=7-10)

</div>

A second demo leaves Tanagra behind and follows only the question. A goose seats seven animals at a picnic, and six of them have a wish. It shows how a program can find the smallest group that clashes, by taking one wish away at a time and asking again. The picnic and its numbers are the demo's own. There three wishes clash more often than two, because a guest has two sides and the pond two cushions.

<div class="demo" data-demo="which-two-of-the-six" data-step="4" data-steps="2-10" markdown>

[Interactive demo: which two of the six, steps 2 to 10](../../demos/which-two-of-the-six.html#step=4&steps=2-10)

</div>

## Where the accounts differ

Several later texts describe Tanagra in a sentence or two, and they don't agree. The makers' own short paper decides most of it.

| Question | One account | Another account | Source |
| --- | --- | --- | --- |
| What keeps a level playable? | Conditions that the solver has to meet (Developer) | "AI agents" that test the level (Analysis, in a paper on another generator). Perhaps a misreading: ABL is a language for agents, but here it runs the design, not a player (our guess) | [demonstration paper, 2010](https://cdn.aaai.org/ojs/12379/12379-52-15907-1-2-20201228.pdf), [Khalifa et al., 2018](https://arxiv.org/abs/1806.04718) |
| Which half does it? | The planner writes the conditions and the solver meets them (Developer) | The planner "satisfies all constraints of playability" (Analysis) | [demonstration paper, 2010](https://cdn.aaai.org/ojs/12379/12379-52-15907-1-2-20201228.pdf), [Liapis, 2014](https://antoniosliapis.com/papers/searching_for_sentient_design_tools_for_game_development.pdf) |
| Which kind of solver? | Choco, for conditions on numbers (Developer) | One textbook names Tanagra among tools with methods "such as answer set programming" (Analysis). Adam M. Smith's rebuilt core used that | [demonstration paper, 2010](https://cdn.aaai.org/ojs/12379/12379-52-15907-1-2-20201228.pdf), [AI and Games, 2nd edition, p. 247](https://gameaibook.org/), [Adam M. Smith, 2012](https://adamsmith.as/papers/amsmith_dissertation_-_mechanizing_exploratory_game_design.pdf) |
| Who leads? | The person: "in general, the computer is never allowed to override a decision made by the human" (Developer, on all such tools) | The program: "a bias towards giving the computer initiative in design" (Analysis). It changes the level "without asking for the user permission" (Analysis) | [PCG book, chapter 11](https://www.pcgbook.com/chapter11.pdf), [Adam M. Smith, 2012](https://adamsmith.as/papers/amsmith_dissertation_-_mechanizing_exploratory_game_design.pdf), [Bhaumik et al., 2021](https://arxiv.org/abs/2308.01312) |

The last row isn't a contradiction. The person has the last word on every platform they touch, and the program has the first word on all others. With few pins that is most of the level.

**Whose level is it, then?** The textbook warns that every such tool pushes an agenda, even without meaning to, because somebody chose what it can make ([PCG book, chapter 11](https://www.pcgbook.com/chapter11.pdf)). The paper of 2011 asks what Tanagra leaves open. Should it always be the person who clears up an impossible design? Who says when a level is finished ([Adam M. Smith and Mateas, 2011](https://adamsmith.as/papers/caricatures.pdf))? A paper on what the games industry needs praises one side of the sharing: Tanagra lets people edit in one place while the level around it adapts. That keeps both partners at work, the authors argue, where a plain right to overrule the program would not ([Lai et al., 2020](https://arxiv.org/abs/2005.09324)).

## Did it help anybody?

**We found no test of Tanagra with people.** The abstracts of both long papers announce another kind of test, of the generator's *expressive range* ([2010](https://api.openalex.org/works/doi:10.1145/1822348.1822376), [2011](https://api.openalex.org/works/doi:10.1109/tciaig.2011.2159716)). One lets a generator make many levels, measures each, and draws a map of what comes out often, seldom or never. A textbook chapter that Gillian Smith co-wrote explains the method, and also its limit. A claim that players enjoy the results more needs a test that includes players ([PCG book, chapter 12](https://www.pcgbook.com/chapter12.pdf)). The results for Tanagra we couldn't read. The paper of 2011 speaks of watching Tanagra with "a human user (level designer or otherwise)", but reports no study ([Adam M. Smith and Mateas, 2011](https://adamsmith.as/papers/caricatures.pdf)). We found no game with a level from it.

This wasn't unusual. In 2021 three researchers wrote that most of the work on generated levels that they had looked at included no study with users ([Walton, Rahat and Stovold, 2021](https://arxiv.org/abs/2005.07478)). By now there are enough to compare. None of these tools is Tanagra, and most make suggestions instead of filling gaps:

| Tool | Who tried it | What came out | Source |
| --- | --- | --- | --- |
| [Sentient Sketchbook](../sentient-sketchbook/README.md), 2013: suggests other versions of a strategy map | 5 people from the industry, 24 sessions | Suggestions were taken 22 times, and in 9 sessions not at all, partly because people had a map in mind already. One wish was to be "able to lock some features", which is what a pin does (Developer) | [Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf) |
| Morai Maker, 2019: takes turns with the person on a Mario-like level. First study | 84 people, mostly students, two of three programs each | No program was clearly the best partner. People deleted 60% of what the programs added (Developer) | [Guzdial et al., 2019](https://arxiv.org/abs/1901.06417) |
| Morai Maker, second study, with a program that learns during the session | 14 people who had published games | 9 would rather use the tool with the program, 2 without, the rest didn't mind. They deleted 45%. Half felt that it worked with them (Developer) | [Guzdial et al., 2019](https://arxiv.org/abs/1901.06417) |
| RL Brush, 2020: suggests tiles for a box-pushing puzzle | 39 complete sessions on a website | 9 of the 17 sessions in which people took a suggestion gave a level that could be solved, and 2 of the 22 others. People chose for themselves whether to use them, so patience may explain a part (our remark). The authors can't say which way people preferred (Developer) | [Delarosa et al., 2020](https://arxiv.org/abs/2008.02778) |
| Lode Encoder, 2021: people may only paint with what the program suggests | 100 people, 132 sessions in 18 days | 24 of 84 tested levels could be finished. In an earlier version with ordinary editing, most people took a suggestion at the start and then went on alone (Developer) | [Bhaumik et al., 2021](https://arxiv.org/abs/2308.01312) |
| A tool that draws small dungeons, 2021 | 24 people. By lot, 14 got suggestions fitted to their own levels, and 10 got random ones | The first group changed the suggestions far more, 13.0 against 2.8 edits for each level that they marked as liked (records of 19 people). Just as many in the other group called their suggestions useful (Developer) | [Walton, Rahat and Stovold, 2021](https://arxiv.org/abs/2005.07478) |
| An editor for a puzzle about a growing bird, 2021, with and without a constant display of what each change would do | 34 people, each with both versions | 27 found it easier with the display, and 28 preferred it without. The solver on a button was liked (Developer) | [Guzdial, Sturtevant and Yang, 2021](https://arxiv.org/abs/2110.04147) |

What does this say about Tanagra? Three guesses, no more. Its firmest part, the check, is the part that people liked elsewhere. Pins answer a wish that users of another tool had. And it acts after every change without being asked, as the display in the last study did. Somebody would have to try it (all three are our reading).

Gillian Smith came back to the question as one of the authors of Morai Maker. That program learned from examples instead of being given conditions. Designers saw it as a friend, a collaborator, a student or a manager, and often in more than one of these roles. The paper's advice is to say more clearly what the program can and can't do ([Guzdial et al., 2019](https://arxiv.org/abs/1901.06417)). For Tanagra that would have been easy: it can promise a way through, and nothing else (our remark).

## Versions

| Version | What changed in generation | Source |
| --- | --- | --- |
| June 2010, prototype | Exact places and pace from the person, the rest from the program, or a no (Developer) | [abstract, 2010](https://api.openalex.org/works/doi:10.1145/1822348.1822376) |
| 2010, demonstration | Five patterns for one beat and two for several. Platforms changed by the person are drawn darker (Developer) | [demonstration paper, 2010](https://cdn.aaai.org/ojs/12379/12379-52-15907-1-2-20201228.pdf) |
| 2011, journal article | Many different levels in quick succession for the same wishes. The textbook shows this version: pins, the fewest moves, and beats that can be added, removed and stretched (Developer) | [abstract, 2011](https://api.openalex.org/works/doi:10.1109/tciaig.2011.2159716), [PCG book, chapter 11](https://www.pcgbook.com/chapter11.pdf) |
| Later | One can see better what is pinned. The latest version adds a like and a dislike for each pattern in each beat (Developer; no dates given) | [PCG book, chapter 11](https://www.pcgbook.com/chapter11.pdf) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Give people something they can fix, and never touch it. Then let the program take the fewest steps around it | [`TAX-61`](../../general/taxonomy.md#TAX-61), [`CONS-5`](../../general/constraint-solving.md#CONS-5), [`SBS-30`](../../general/search-based.md#SBS-30) | [PCG book, chapter 11](https://www.pcgbook.com/chapter11.pdf), [Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf) |
| If one part of a generator chooses what stands where and another works out the numbers, the second needs a way to send the first back. Layers that can't talk to each other have to start again | [`CONS-17`](../../general/constraint-solving.md#CONS-17), [`CONS-6`](../../general/constraint-solving.md#CONS-6) | [Gillian Smith, 2015](https://www.gameaipro.com/GameAIPro2/GameAIPro2_Chapter40_Procedural_Content_Generation_An_Overview.pdf), [Karth and Adam M. Smith, 2017](https://adamsmith.as/papers/wfc_is_constraint_solving_in_the_wild.pdf) |
| Decide what gives way first: a place, an action or a larger pattern. Tell the person what gave way (the last step is ours) | [`TAX-62`](../../general/taxonomy.md#TAX-62) | [Adam M. Smith, 2012](https://adamsmith.as/papers/amsmith_dissertation_-_mechanizing_exploratory_game_design.pdf) |
| When nothing fits, name a small group of wishes that clash. In a level that runs in one line it's nearly always two or three | [`CONS-14`](../../general/constraint-solving.md#CONS-14) | [Kreminski et al., 2020](https://mkremins.github.io/publications/Germinate_AIIDE2020.pdf), [our model](#two-wishes-are-mostly-enough-to-explain-a-no) |
| Say whether "no" means proved or only not found in time | [`CONS-21`](../../general/constraint-solving.md#CONS-21) | [Adam M. Smith, 2012](https://adamsmith.as/papers/amsmith_dissertation_-_mechanizing_exploratory_game_design.pdf), [MiniZinc handbook](https://docs.minizinc.dev/en/stable/command_line.html) |
| Let people control the pace itself, not only the things that make it. It was easy here because the generator thinks in beats | [`PLAT-1`](../../specific/platformer-levels/README.md#PLAT-1) | [PCG book, chapter 11](https://www.pcgbook.com/chapter11.pdf) |
| Let people ask for advice, and let them hide it. Advice that comes with every edit can make the work easier and still be unwelcome | [`TAX-95`](../../general/taxonomy.md#TAX-95) | [Guzdial, Sturtevant and Yang, 2021](https://arxiv.org/abs/2110.04147), [Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf) |
| A map of what a generator can make doesn't show that the tool helps. Give some people the same tool with the clever part replaced by chance | [`TAX-20`](../../general/taxonomy.md#TAX-20), [`TAX-25`](../../general/taxonomy.md#TAX-25), [`TAX-7`](../../general/taxonomy.md#TAX-7) | [PCG book, chapter 12](https://www.pcgbook.com/chapter12.pdf), [Walton, Rahat and Stovold, 2021](https://arxiv.org/abs/2005.07478) |

## What the sources don't say

In what we could read, nobody says how long an answer took in seconds, how many levels the makers generated to measure the range or what the map looked like, what the limits of a jump were, whether a repair ever annoyed anybody, or whether the program can still be had. The makers' short paper points to a web page for details, on one of the university's servers that we can't reach ([demonstration paper, 2010](https://cdn.aaai.org/ojs/12379/12379-52-15907-1-2-20201228.pdf)).

## How our numbers were made

The model is ours, not Tanagra's. A level is a row of ten beats, each ten columns long, on heights 0 to 20. Running, an enemy and a stomper need flat ground. A jump is a gap of 0 to 4 columns with a step of up to 4, and never both zero. A spring is a gap of 4 to 6 columns with a step of up to 8, up or down. Each side of a gap keeps two columns of ground within its beat. The limits are those of Adam M. Smith's rebuilt core, cut where a beat is too short ([Adam M. Smith, 2012](https://adamsmith.as/papers/amsmith_dissertation_-_mechanizing_exploratory_game_design.pdf)). A pin is a platform of four columns at a random place and height, with at least one free column to the next pin. "All ten actions stay" means a row of ten actions drawn at random, each of the five equally likely.

A program tries every shape of every beat, so its "no" is a proof. The first table rests on 20,000 requests for each number of pins, the second on 4,000 impossible ones. A second program, written apart, gave the same answer for all 621 single requests that we compared. With requests of its own it came within two points of the shares above. With shorter or longer beats, higher or lower jumps, and more or fewer flat beats the picture stays: changing an action or two opens far more requests than moving things does, two wishes explain 61 to 87% of the dead ends, and dropping a wish of the named group helps in 74 to 95% of them, against 27 to 39% for any wish at random.

The model leaves out a lot: patterns over several beats, changes to the length of a beat, likes and dislikes, a search that stops early, and above all people. They wouldn't pin at random, and they would learn.

## Further reading

- `6` [Evaluating Mixed-Initiative Procedural Level Design Tools using a Triple-Blind Mixed-Method User Study](https://arxiv.org/abs/2005.07478) (Sean P. Walton, Alma A. M. Rahat and James Stovold, 2021): how to find out what the clever part of a tool adds, with a control group that gets random suggestions.
- `5` [Towards Friendly Mixed Initiative Procedural Content Generation: Three Pillars of Industry](https://arxiv.org/abs/2005.09324) (Gorm Lai, William Latham and Frederic Fol Leymarie, 2020): what a studio needs from such a tool: control, quick answers, and files that fit in.
- `5` [Mixed-Initiative Creative Interfaces](https://eprints.whiterose.ac.uk/id/eprint/112515/7/ea628_deterding_1_.pdf) (Sebastian Deterding, Jonathan Hook, Rebecca Fiebrink, Gillian Smith and others, 2017): the wider idea beyond games, with Tanagra as one of the pictures.
- `5` [Mixed-Initiative Level Design with RL Brush](https://arxiv.org/abs/2008.02778) (Omar Delarosa, Hang Dong, Mindy Ruan, Ahmed Khalifa and Julian Togelius, 2020): a program that suggests one tile at a time.
