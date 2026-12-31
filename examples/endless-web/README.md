# Endless Web: a level generator that the player steers

Endless Web is a platformer, a side-view game about running and jumping, set in a dream that never ends. A program builds the land while one runs through it. In most games such a program works out of sight. Here the player turns its settings, and has to find six settings behind which somebody is trapped in a nightmare ([Smith, Othenin-Girard, Whitehead and Wardrip-Fruin, 2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf)). Gillian Smith, Alexei Othenin-Girard, Jim Whitehead and Noah Wardrip-Fruin made it with a team of students at the University of California, Santa Cruz.

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

The question of this page: how do you hand a generator to a player, and what must you keep for yourself? In short:

- **The player holds the mix, the game holds the pace.** One turns up enemies, gaps or springs. How long and how dense a stretch of land gets isn't one's to choose ([2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf)).
- **The goals lie inside the space, not at its ends.** Each needs three settings at given heights. Before that, players only pushed one setting after another to its limit ([2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf)).
- **Chance alone was a bad guide.** The doors that change a setting were first placed at random, and one player felt "at the mercy of a random number generator" ([2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf)). By [our count](#how-long-until-the-right-door-comes) the makers' repair cuts the way to the nearest dreamer from 38 stretches of land to about 25.
- **The repair is also kind to a wrong guess.** The game leans towards the door that it thinks one needs. With a die, a wrong guess would cost four stretches more for a single door. With the makers' set of doors it costs a third of one ([our count](#when-the-game-guesses-wrong)).
- **A change is hard to feel.** The makers weren't sure that one notices it once every setting is high. In [our toy](#when-can-one-feel-a-change) it's their choice of the best of 50 versions that makes a change visible. The same choice can also make a rare thing disappear.

**Terms.** A *stretch* is one piece of generated land, which the makers call a segment. A *fear* is one of the six settings. Each is a kind of thing in the level and stands for a feeling: enemies (conflict), dangers on platforms (betrayal), springs (entering the unknown), gaps (failure), moving platforms (losing control), and stompers, which come down from above (stress). A *tier* is one of its three levels of difficulty. Enemies, for example, first only walk, then jump out at the player, and then throw things ([2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf)). A *door* is what the makers call a tuning portal, the special object that changes a fear and takes one to new land. The *Web* is the game's map of its own settings. A *dreamer* is a goal.

**A note on evidence.** We haven't played the game. Nearly everything comes from papers that its makers wrote (Developer), above all one of 2012. Two papers of 2016 by Michael Cook and others look at it from outside, and one of them has the sharpest picture of the Web (Analysis). Gillian Smith's dissertation of 2012 probably says more ([platformer levels](../../specific/platformer-levels/README.md#adopted-references) lists it), but its server answered us with a check for visitors, so we left it. We found no review and no recording of play. Numbers of our own are marked.

Related pages: [Platformer levels](../../specific/platformer-levels/README.md#how-it-works) explains Launchpad, the generator inside the game, and the demo [Rhythm-based platformer levels](../../demos/rhythm-levels.html) rebuilds it. [Tanagra](../tanagra/README.md), by some of the same people, shares a level between a designer and a program. In [Galactic Arms Race](../galactic-arms-race/README.md) players steer a generator without being told.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Center for Games and Playable Media, University of California, Santa Cruz. Paper of May 2012. In October 2013 a second paper gives an address for the download, for Windows and Mac (Developer) | [Smith et al., 2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf), [Smith et al., 2013](https://cdn.aaai.org/ojs/12661/12661-52-16178-1-2-20201228.pdf) |
| Generates | Stretches of a platformer level ([Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers): game scenarios). It also picks tiles and music from what artists made (Developer) | [Smith et al., 2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf) |
| When | During play, on a server. A new stretch is needed "once every 5-20 seconds" (Developer) | [Smith et al., 2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf) |
| Seed | None is kept. The makers name it as a way to bring back old land, and delete the land instead (Developer) | [Smith et al., 2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf) |
| Approach | A grammar that builds, and a [choice of the best of 50](../../general/taxonomy.md#how-a-generator-behaves-seven-axes), with settings that the player changes (Developer) | [Smith et al., 2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf) |

## Adopted references

- `7` [PCG-Based Game Design: Creating Endless Web](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf) (Gillian Smith, Alexei Othenin-Girard, Jim Whitehead and Noah Wardrip-Fruin, FDG 2012; Developer): the game, the changes to its generator, and what went wrong on the way. **Start here.**
- `7` [PCG-based Game Design: Enabling New Play Experiences through Procedural Content Generation](https://www.pcgworkshop.com/archive/smith2011pcgbased.pdf) (Gillian Smith, Elaine Gan, Alexei Othenin-Girard and Jim Whitehead, PCG Workshop 2011; Developer): Rathenn, the earlier version, with ladders in six colours and without a goal.
- `6` [Towards Procedural Generation As Gameplay: CLAY and Tombs of Tomeria](https://www.pcgworkshop.com/archive/cook2016procedural.pdf) (Michael Cook and Simon Colton, 2016; Developer of two later games): what came of the idea when others took it up.
- `6` [PCG-Based Game Design Patterns](https://arxiv.org/abs/1610.03138) (Michael Cook, Mirjam Eladhari, Andy Nealen, Mike Treanor, Eddy Boxerman, Alex Jaffe, Paul Sottosanti and Steve Swink, 2016; Analysis): four ways to build a game on a generator, and a sharp picture of the Web.
- `5` [Endless Web](https://cdn.aaai.org/ojs/12661/12661-52-16178-1-2-20201228.pdf) (the makers of 2012, AIIDE 2013; Developer): one page for people who want to play it.
- `5` [The Saturday Paper: Dream Design](https://www.gamedeveloper.com/design/the-saturday-paper-dream-design) (Michael Cook, Game Developer, 26 October 2013; Analysis): the paper of 2012 retold for game designers.
- `4` [Take Back Control: Effects of Player Influence on Procedural Level Generation](https://api.openalex.org/works/doi:10.1145/3341215.3356288) (Julian Frommel, Dietmar Puschmann, Katja Rogers and Michael Weber, 2019; Developer of another game; the record at OpenAlex, abstract only): a test with people of how much control they want.

## How it works

The table follows one round, from door to door, as the makers describe it in 2012.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Learn by hand-made land.** A tutorial made by people teaches running and jumping. It can't be left without taking one door. Then a small goal follows: a teacher, who waits at what the makers call a minor setting. Only a part of the Web can be seen so far | A hand-made start | Developer | [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf) |
| 2 | **Offer one door after each stretch.** Which of the six comes is drawn. All six come before one comes again. A door that brings the player nearer to a goal is likelier when that goal is close, for example two doors away. Once a door is used, all six are back in the draw | A [shuffled set](../../general/randomness.md#SEED-14) with weights | Developer | [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf) |
| 3 | **Let the player choose more or less.** Before going through, one hits a box that sets the direction. Or one runs past, and the next door comes | One setting at a time | Developer | [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf) |
| 4 | **Hide the wait in the door.** Each door is a movement, such as falling through a tube. For more or fewer enemies one kills one that glows, and rises in a beam of light. The beam goes on until the server has answered, so nobody sees land being built | A passage of any length | Developer | [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf) |
| 5 | **Ask for land.** The request holds how often each kind of thing should come and at which tier (the player's part), and how long and how dense the stretch should be (the game's part). The game raises its part slowly, with each dreamer that is found | Settings with two owners | Developer | [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf) |
| 6 | **Make 50 stretches and keep one.** Each starts as a rhythm of actions and becomes platforms and dangers after that. The one that comes nearest to the wanted mix is sent back | [Rhythm first](../../specific/platformer-levels/README.md#PLAT-1), then the best of many | Developer | [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf) |
| 7 | **Dress it.** Every kind of thing has seven looks, one for each dreamer and one for a dream at peace. The nearer a dreamer, the more of that dreamer's look. The background takes the colour of the strongest fears. Each choice adds a track to the music, so a hard setting sounds more chaotic | Pictures and sound as a compass | Developer | [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf) |
| 8 | **Let the player run on, left or right.** New land comes in front, for ever, with the settings as they are. What has left the screen is deleted, so somebody who turns round finds other land | Endless land without memory | Developer | [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf) |
| 9 | **At the right setting, show a level made by people.** There are six of them, one for each dreamer. They may do what the program can't, such as platforms that overlap. A found dreamer's look gives way to the dream at peace | Hand-made places in generated land | Developer | [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf) |
| 10 | **If no answer comes, say so in the story.** The player lands on a stretch made by people that tells of a lost connection to the dream. The game saves itself at every door | A fallback made by hand | Developer | [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf) |

The demo follows this round with a fox, six harmless things and six friends. You take the doors, the land behind them follows, and each friend waits where three dials stand just right. Step 6 compares the makers' rule for the doors with a die. No source says how much one door changes, so in the demo each dial has only four positions. Its ways are therefore shorter than the ones that we count [below](#how-long-until-the-right-door-comes) for the game:

<div class="demo" data-demo="every-door-turns-a-dial" data-step="2" data-steps="1-8" markdown>

[Interactive demo: Every door turns a dial, steps 1 to 8](../../demos/every-door-turns-a-dial.html#step=2&steps=1-8)

</div>

**What happens to the land that is already there when a setting changes?** As we read it, nothing. The door carries the player off to a new part of the world ([2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf)). So a change needn't be mixed into anything half-built (our remark). How many stretches lie ready in front, no source says.

### Who holds which setting

| Setting | Who holds it | Why | Source |
| --- | --- | --- | --- |
| How often each of the six kinds comes, and at which tier | The player, through the doors | Easy to see, and few side effects. The makers tried all settings with sliders first, in a version for themselves | [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf) |
| Length of a stretch and density of its actions | The game, by the number of dreamers found | It decides how hard the game is over all. The numbers only shift the odds, so an early stretch can still be a hard one | [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf) |
| How fast one runs and how high one jumps | Nobody. It stays as it is | One would notice it, but too much depends on it. In the earlier version players could change it | [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf), [2011](https://www.pcgworkshop.com/archive/smith2011pcgbased.pdf) |
| Which door comes next | The game, by lot, with a promise | See [below](#how-long-until-the-right-door-comes) | [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf) |

**What was promised?** That the land can be crossed: Launchpad knows the speed, the height of the jump and the size of every piece. The six special powers that one can find make the way easier and are never needed, because the generator doesn't know about them. And that every door comes round ([2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf)).

The demo gives one setting, the height of the hills, to a tortoise that wants its hat back. If it may turn the dial anywhere, it gets the hat in all of 100 lands and never climbs a step. Posts at certain places, small pulls and posts that rest bring the climbing back, and with it places from which no way leads on. The tortoise, the hills and the counts are the demo's own.

<div class="demo" data-demo="the-hill-did-the-climbing" data-step="3" data-steps="1-10" markdown>

[Interactive demo: the hill did the climbing, steps 1 to 10](../../demos/the-hill-did-the-climbing.html#step=3&steps=1-10)

</div>

### How big is the space?

The text speaks of three tiers for each fear. The Web shows more. On the picture that two papers show ([2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf), [Cook et al., 2016](https://arxiv.org/abs/1610.03138)) every fear is a line from the centre outwards, and everything on it stands at one of nine even distances. That is our measurement. Dreamers stand at 3, 6 or 9, so these seem to be the tiers. Powers stand at 4 and 7. The player's own marks stand at 4, 4, 5, 5, 7 and 9. So a tier seems to be three steps long, and one door seems to be one step.

If that is right, and all six fears start at 0:

- There are 10 × 10 × 10 × 10 × 10 × 10, a million settings. A dreamer asks for three of the six fears, so one setting in a thousand is right for a given dreamer ([our count](#how-our-numbers-were-made)).
- The nearest dreamer, the nightmare of Creepy Crawlies, is 12 doors away. By the text it needs the fear of losing control and stress at tier 1 and conflict at tier 2 ([2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf)), which on the map is 3, 3 and 6. The farthest dreamer is 24 doors away ([our count](#how-our-numbers-were-made)).
- All six can be reached with 63 doors in the best order. The worst order takes 102. Always going to the nearest one next takes 63 or 66, depending on how one breaks a tie ([our count](#how-our-numbers-were-made)). So there is something to plan, though a player who just goes for the nearest does as well or nearly so.

## From a toy to a game

The paper of 2012 speaks of an earlier version, and names the paper of 2011 for it. There the game is called Rathenn, and it's quite another one ([2011](https://www.pcgworkshop.com/archive/smith2011pcgbased.pdf)):

| | Rathenn, June 2011 | Endless Web, May 2012 | Source |
| --- | --- | --- | --- |
| What can be changed | Three pairs of opposites: more enemies or more gaps, more waiting or more jumping, faster and higher or slower and lower | Six fears, each up or down by itself | [2011](https://www.pcgworkshop.com/archive/smith2011pcgbased.pdf), [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf) |
| How | Ladders in six colours at the end of a stretch. Three are there each time, one of each pair. Which of the two depends on the coins that one has picked up | One door, and a box for up or down | [2011](https://www.pcgworkshop.com/archive/smith2011pcgbased.pdf), [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf) |
| What for | No goal, "open-ended" | Six dreamers and six powers | [2011](https://www.pcgworkshop.com/archive/smith2011pcgbased.pdf), [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf) |
| Difficulty | Not in the generator | Three tiers for each fear, and a pace that grows | [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf) |
| Going back | Possible. The ways not taken stay visible, faded, behind the level | Not to the same land, which is deleted. A fear can be turned down again | [2011](https://www.pcgworkshop.com/archive/smith2011pcgbased.pdf), [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf) |
| Where am I? | The background shifts towards the colour chosen | The Web, a small copy of it on the screen, colours, looks and music | [2011](https://www.pcgworkshop.com/archive/smith2011pcgbased.pdf), [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf) |

The makers called Rathenn "fairly successful" as a prototype and wanted more tests ([2011](https://www.pcgworkshop.com/archive/smith2011pcgbased.pdf)). What the tests brought was less friendly: "There was not enough variety in the levels being created, and there was no clear difficulty progression" ([2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf)). The tiers answered both. They tripled the number of pieces to choose from, and with them a fear had a way up.

One idea of 2011 didn't come back. The makers wanted to look into a world with places that one can't cross until a thing has been found that changes the jump. In the finished game every stretch can be crossed as it is ([2011](https://www.pcgworkshop.com/archive/smith2011pcgbased.pdf), [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf)).

### What had to be mended

| What went wrong | What the makers did | Source |
| --- | --- | --- |
| Doors came at random, and players couldn't find the one they needed | All six before any comes twice, and the needed one a little sooner | [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf) |
| Each dreamer waited at the end of one fear. So people pushed one fear to its limit, then the next | Goals at combinations, and the special powers at places of their own | [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf) |
| Some doors were gaps to fall into. In a platformer falling means dying | Tubes instead. In tests before and after, tubes confused people less | [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf) |
| People took the Web for a map of places, and climbed in order to move "up" on it | The game never calls it a map, and explains it on its own screen | [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf) |
| A wish for many springs left the generator little to vary | A looser rhythm: the time in the air no longer counts | [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf) |
| New pictures had other sizes, and the check of what one can cross broke | Conditions between the sizes were written down, such as that no enemy is taller than a jump | [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf) |

The story grew out of these limits, too. In a dream nobody wonders that the way back looks different. And the nightmares came in after the artists had drawn 26 ideas for what spikes could be, from broken hearts to teeth ([2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf)).

## How long until the right door comes?

The makers tell their rule and not its effect. So we played it through, with a player who knows the Web and wants the nearest dreamer: 12 doors, 3 for each of two fears and 6 for a third. We count the stretches that this player has to run. How much the game leans isn't known. We took five times as likely, once the goal is two doors away.

| Rule for the next door | Stretches, on average | 19 of 20 players need at most | Longest possible | Source |
| --- | --- | --- | --- | --- |
| A die, as in the first version | 38 | 61 | no limit | [our count](#how-our-numbers-were-made) |
| All six once, in mixed order, then all six again | 34 | 36 | 36 | [our count](#how-our-numbers-were-made) |
| All six are back after each use | 28 | 36 | 63 | [our count](#how-our-numbers-were-made) |
| The same, leaning over the last two doors (the makers' rule, as we read it) | 25 | 32 | 63 | [our count](#how-our-numbers-were-made) |
| The same, leaning all the way | 17 | 21 | 63 | [our count](#how-our-numbers-were-made) |

At 5 to 20 seconds for a stretch, 25 of them are two to eight minutes.

**The small rule does more than the clever one.** That all six come back after each use saves 6 stretches of 34. The leaning saves 3 more, because it begins so late. It's easy to overlook why the first matters. This goal needs the same door six times. Without the refill a door that has just been used comes back after six stretches on average, and with it after three and a half.

**It depends on where the goals lie.** For a goal that asks for one step in each of three fears, the refill is a loss: 7.6 stretches in place of 5.3. In the space that the Web shows, with its long lines, the makers' choice is the right one ([our count](#how-our-numbers-were-made)).

**More fears make it worse, and two doors at a time make it better.** With nine fears in place of six the third rule takes 40 stretches, and with twelve 52. If two different doors stood at the end of each stretch, 28 would become 17. The makers wanted one, so that exploring feels natural and the player can keep moving ([2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf)). It has its price ([our count](#how-our-numbers-were-made)).

**What is the map worth?** Somebody who uses every door that comes, up or down by lot, needs about 2,100 stretches for the same dreamer. That is hours. Somebody who can't see the map, and only feels after each door whether it got warmer or colder, needs 33. That's only a fifth more than the 28 with the map (both without leaning). In the game the looks could tell something like this, since they gather round the nearest dreamer. So they may carry more of the search than one would think ([our count](#how-our-numbers-were-made)).

### When the game guesses wrong

The game doesn't know which dreamer one is after. It helps towards the nearest goal ([2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf)). What if somebody wants another one? Say that a single door is missing:

| | A die | All six before any comes twice | Source |
| --- | --- | --- | --- |
| No leaning | 6 stretches | 3.5 | [our count](#how-our-numbers-were-made) |
| The game leans towards the right door, five times as likely | 2 | 1.8 | [our count](#how-our-numbers-were-made) |
| It leans towards a wrong one | 10 | 3.8, and never more than 6 | [our count](#how-our-numbers-were-made) |

In a set, a door that comes too early is out of the way. With a die it can come again and again. So a guess about what players want is cheap to make when a promise stands under it ([our count](#how-our-numbers-were-made)). The makers name both halves: the player is sure to find the wanted door, and likelier to see the needed one ([2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf)).

## When can one feel a change?

The makers wanted people to understand the generator, though it's never seen at work. So the choices need "a clear and predictable effect on the world". In tests this went well at the low tiers, when each kind of thing was new. For high tiers, or with all fears at the same height, they write that it's "currently unclear", because all kinds are then about equally likely ([2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf)).

We built a toy for this question. A stretch has eight things on it. A fear at 9 comes four times as often as one at 0. These two numbers are our guess, since the papers give none. A player goes through one door and then compares: as many stretches after it as before it, and which kind has grown most? The table gives the number of stretches after which 80 of 100 such players name the right fear. Behind it, in brackets, are the values for stretches with 4 to 16 things. A blind guess is right 17 times in 100.

| What the player did | Wanted share of that kind | Each stretch as it's drawn | The nearest of 50 | The nearest of 50, counted together with those before | Source |
| --- | --- | --- | --- | --- | --- |
| All at 0, one goes up three steps | 17% → 29% | 11 (6 to 21) | 2 (1 to 14) | 2 (1 to 3) | [our toy](#how-our-numbers-were-made) |
| All at 0, one goes up one step | 17% → 21% | 73 (37 to 144) | 6 (6 to 14) | 5 (3 to 8) | [our toy](#how-our-numbers-were-made) |
| All at 6, one goes up one step | 17% → 18% | about 600 (300 to over 900) | 8 (7 to 25) | 14 (8 to 26) | [our toy](#how-our-numbers-were-made) |
| Five at 9, the sixth goes from 0 to 3 | 5% → 9% | 61 (31 to 123) | 2 (2 to 10, or never) | 4 (3 to 10) | [our toy](#how-our-numbers-were-made) |
| Five at 9, the sixth goes from 0 to 1 | 5% → 6% | about 500 (250 to over 900) | 11 (11 to over 150, or never) | 14 (7 to 27) | [our toy](#how-our-numbers-were-made) |

For plain draws there is a rule of thumb. Take the step as a share, so 0.04 for 4 points, and divide 1 by its square. That is about how many things somebody must look at before the change, and again after it. For the nearest of 50 the rule doesn't hold: there the wait hardly depends on the size of the step ([demo](../../demos/i-turned-the-knob.html)).

<div class="demo" data-demo="i-turned-the-knob" data-step="4" data-steps="3-8" markdown>

[Interactive demo: I turned the knob. Did anything happen?, steps 3 to 8](../../demos/i-turned-the-knob.html#step=4&steps=3-8)

</div>

**The odds alone would hardly be felt.** Launchpad's makers saw this in 2009. Weights only show over many pieces, "just as in a series of 10 coin flips" one can't count on five heads. So a critic chose the level whose mix came nearest to the wish ([Smith, Treanor, Whitehead and Mateas, 2009](https://expressiveintelligence.github.io/papers/smith-fdg-09.pdf)). Endless Web does it with 50 candidates, so that players feel in control ([2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf)). In our toy that is most of the effect.

**But the nearest of 50 rounds.** Among eight things, one is 12.5% and two are 25%, and there is nothing in between. With all fears at 6, one step up asks for 18% and shows 23% on average. That's why it's felt so soon. In the other direction it's worse. A kind at 0 beside five at 9 should come about three times in eight stretches. It was missing from 99 of 100. With plain draws it's missing from 68. In stretches of four things it practically never came, not even three steps higher. Then a player uses a door, and nothing happens ([our toy](#how-our-numbers-were-made)). We don't know whether the game does this. It would show in a count over many stretches.

**A cheap cure** is to judge each new stretch together with those since the last door, not alone. Then rounding errors cancel out, and every kind comes as often as asked. The last column shows this. It's slower where the rounding had exaggerated, and it always got there, after 27 stretches at the latest ([our toy](#how-our-numbers-were-made)). Right after a change it's a little worse than judging each stretch alone. After two stretches 30 of 100 players name the right fear, against 55, because the second stretch pays back what the first one had too much of ([demo](../../demos/i-turned-the-knob.html)).

**And people don't wait.** With the makers' rule a door is used about every second stretch. After two stretches only about half of our players would name the right fear, for one step with the nearest of 50 ([our count](#how-our-numbers-were-made)). The next change comes before the last one was felt. So a map that says it in plain signs isn't only for beginners (our conclusion).

<div class="demo" data-demo="i-turned-the-knob" data-step="9" data-steps="9-10" markdown>

[Interactive demo: I turned the knob. Did anything happen?, steps 9 to 10](../../demos/i-turned-the-knob.html#step=9&steps=9-10)

</div>

The toy leaves out what may help most: at a new tier a new kind of enemy appears. One look is enough for that, and no counting (our remark).

## Where the accounts differ

| Question | One account | Another account | Source |
| --- | --- | --- | --- |
| How does one choose more or less? | By hitting a box before the door (Developer) | Killing the special enemy opens "a portal with two exits", one for more and one for less (Analysis). We can't tell whether the game had changed by 2013 | [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf), [Cook, 2013](https://www.gamedeveloper.com/design/the-saturday-paper-dream-design) |
| Would anything be left without the generator? | No. It should be a game "that could not exist without procedural content generation" (Developer) | A textbook names it as progress, but finds that core parts of such games "could function without PCG" (Analysis) | [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf), [PCG book, chapter 1](https://www.pcgbook.com/chapter01.pdf) |
| Could one have it in October 2013? | Yes, from an address in the paper (Developer) | "hopefully being released very soon", in an article written after the conference at which that paper was shown (Analysis) | [2013](https://cdn.aaai.org/ojs/12661/12661-52-16178-1-2-20201228.pdf), [Cook, 2013](https://www.gamedeveloper.com/design/the-saturday-paper-dream-design) |

**What does "PCG-based" mean?** PCG stands for procedural content generation. For the makers a game is PCG-based if the generator is so closely tied to its rules and its mood that all plans of the players turn on it. [Civilization](../civilization/README.md) isn't, they argue, since most plans there have little to do with the map. [Minecraft](../minecraft/README.md) isn't, since the player can't influence the generator. Galactic Arms Race is, but keeps its generator out of sight ([2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf)). In 2011 they had drawn the line elsewhere, and counted [Canabalt](../canabalt/README.md) in, because nobody can learn its jumps by heart ([2011](https://www.pcgworkshop.com/archive/smith2011pcgbased.pdf)).

## What came later

Michael Cook and seven others wrote in 2016 that this was the earliest example they knew of a game built to give players control over a generator, and "perhaps the best-known" ([Cook et al., 2016](https://arxiv.org/abs/1610.03138)). In the same year Cook and Simon Colton described two games of their own, and called Endless Web "a major inspiration" for them ([Cook and Colton, 2016](https://www.pcgworkshop.com/archive/cook2016procedural.pdf)). They ran into the same questions and answered them differently:

| | Endless Web | CLAY, 2015 | Tombs of Tomeria, 2016 | Source |
| --- | --- | --- | --- | --- |
| Where one can change something | At doors, one after each stretch | Anywhere, at any time | At levers in the level | [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf), [Cook and Colton, 2016](https://www.pcgworkshop.com/archive/cook2016procedural.pdf) |
| What happens to the place | One leaves it for new land | The same place gets denser or emptier | The same, walls slide in and out | [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf), [Cook and Colton, 2016](https://www.pcgworkshop.com/archive/cook2016procedural.pdf) |
| Seeing the effect beforehand | No, only up or down | Yes, a preview. Its slowness kept some people from trying things out | Not in an early version, which made it hard to decide. A preview is an idea in the paper | [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf), [Cook and Colton, 2016](https://www.pcgworkshop.com/archive/cook2016procedural.pdf), [Cook et al., 2016](https://arxiv.org/abs/1610.03138) |
| Is there a way? | Built in, for every stretch | The player plans it with the preview. No test is described | All 42 states of a level are worked out before play, and a search looks for the way | [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf), [Cook and Colton, 2016](https://www.pcgworkshop.com/archive/cook2016procedural.pdf) |
| What went wrong | Players lost their way among the settings | Too much power: one could make the game trivial. And it was hard to convey what one was doing | One can fall into a pit and not get out | [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf), [Cook and Colton, 2016](https://www.pcgworkshop.com/archive/cook2016procedural.pdf) |

**Do people like to steer?** In a small study of 2019 people played a dungeon game with 22 settings, and had none, a few or many of them in hand. Many settings gave them a clearly stronger feeling of deciding for themselves. The authors call it preliminary, and add that challenge still has to be told apart from it ([Frommel et al., 2019, abstract](https://api.openalex.org/works/doi:10.1145/3341215.3356288)). Endless Web hands out six out of many. Whether that is the right number, nobody has tested, as far as we found.

## Versions

| Version | What changed in generation | Source |
| --- | --- | --- |
| Rathenn, June 2011 | Launchpad with probabilities that the player shifts by coloured ladders. Without goals. It could be played online at that time (Developer) | [2011](https://www.pcgworkshop.com/archive/smith2011pcgbased.pdf) |
| Endless Web, May 2012 | Tiers, doors, goals at combinations, a looser rhythm, repaired sizes, 50 candidates for each stretch (Developer) | [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf) |
| Endless Web, October 2013 | A download that needs "an active Internet connection at all times during play" (Developer). On 28 December 2026 the name of the server in that address no longer existed (our test) | [2013](https://cdn.aaai.org/ojs/12661/12661-52-16178-1-2-20201228.pdf) |

## Family

What came before and after, as far as sources say, with what each one changed in how it makes its content. The table is data from [lineage.csv](../lineage.csv), shown with the other families on [Families of games](../families.md):

<!-- lineage:canabalt -->

| Game | Year | Descends from | What it changed in generation | Evidence | Source |
| --- | --- | --- | --- | --- | --- |
| [Canabalt](../canabalt/README.md) | 2009 | — | One of two sources of this family: an endless run over buildings, each worked out from the speed of the runner and the building before it | Developer (source code) | [PlayState.hx](https://raw.githubusercontent.com/ninjamuffin99/canabalt-hf/a1f44cc39275474b644cea63b30a553c71f235fc/source/PlayState.hx) |
| Launchpad | 2009 | — | The other source of this family, a research project: first a rhythm of actions, then the geometry that asks for it | Developer (paper) | [Smith et al., FDG 2009](https://expressiveintelligence.github.io/papers/smith-fdg-09.pdf) |
| Rathenn | 2011 | Launchpad (based on) | Launchpad during play: coloured ladders at the end of each stretch shift its probabilities, and the ways not taken stay visible. No goal | Developer (paper) | [Smith et al., 2011](https://www.pcgworkshop.com/archive/smith2011pcgbased.pdf) |
| Endless Web | 2012 | Rathenn, Launchpad (successor) | Six settings with three levels of difficulty each, goals at combinations of them, doors dealt from a set, and the nearest of 50 stretches | Developer (paper) | [Smith et al., 2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf) |
| CLAY | 2015 | Endless Web (influence) | Another generator, a cellular automaton: the player changes the density of the level that they stand in, with a preview | Developer (paper) | [Cook and Colton, 2016](https://www.pcgworkshop.com/archive/cook2016procedural.pdf) |
| Tombs of Tomeria | 2016 | CLAY, Endless Web (successor) | The same settings, but only at levers in the level and by fixed steps, with all 42 states worked out before play | Developer (paper) | [Cook and Colton, 2016](https://www.pcgworkshop.com/archive/cook2016procedural.pdf) |
| [Sure Footing](../sure-footing/README.md) | 2018 | Canabalt, Launchpad (influence) | Launchpad's two steps with a budget for each: a grammar writes a sprint as a row of actions, then a search picks a piece of level for every action. From Canabalt comes the direction of play | Developer | [Thompson, 2018](https://www.gamedeveloper.com/design/keep-running-procedural-level-generation-in-sure-footing), [Dewsbury et al., 2016](https://pcgworkshop.com/archive/dewsbury2016scalable.pdf) |

<!-- /lineage:canabalt -->

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Before you hand settings to players, divide them: theirs, yours, and those that nobody may touch. Then limit where, how often and by how much they can be turned | [`TAX-99`](../../general/taxonomy.md#TAX-99) | [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf), [Cook and Colton, 2016](https://www.pcgworkshop.com/archive/cook2016procedural.pdf) |
| If the way on depends on a draw, deal from a set and fill it up again when something was used. Check this against your own goals, because for goals close by it's a loss (the second sentence is ours) | [`SEED-14`](../../general/randomness.md#SEED-14), [`QUEST-37`](../../specific/quests/README.md#QUEST-37) | [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf), [our count](#how-long-until-the-right-door-comes) |
| Let the game guess what a player needs, but put a promise under the guess. Then a wrong one costs little | [`ITEM-19`](../../specific/items/README.md#ITEM-19), [`SEED-47`](../../general/randomness.md#SEED-47) | [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf), [our count](#when-the-game-guesses-wrong) |
| Work out how long it takes until a player can feel a change, and give a sign that doesn't need counting | [`BHV-54`](../../specific/behaviour/README.md#BHV-54), [`TAX-66`](../../general/taxonomy.md#TAX-66) | [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf), [our toy](#when-can-one-feel-a-change) |
| If you keep the best of many results, look at what never gets through. Small shares are rounded away unless you count over several results (ours) | [`SBS-12`](../../general/search-based.md#SBS-12), [`SEED-24`](../../general/randomness.md#SEED-24) | [2009](https://expressiveintelligence.github.io/papers/smith-fdg-09.pdf), [our toy](#when-can-one-feel-a-change) |
| Try every setting with a slider and a level that can be played at once, before you decide which ones players get | [`TAX-57`](../../general/taxonomy.md#TAX-57) | [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf) |
| When artists change the size of a thing, the check of the way through must know it | [`PLAT-3`](../../specific/platformer-levels/README.md#PLAT-3) | [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf) |
| A generator on a server can be mended and measured from afar, and the game lives only as long as the server. Ship a fallback that can go on alone (the second sentence is ours) | [`TAX-56`](../../general/taxonomy.md#TAX-56) | [2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf), [2013](https://cdn.aaai.org/ojs/12661/12661-52-16178-1-2-20201228.pdf) |

## What the sources don't say

In what we could read, nobody says how many people tested the game, or who they were, or how many ever finished it. We found no word on how much one door changes the odds, how many things a stretch has, how strongly the choice of doors leans, or what the server learned about its players, although the makers name this as a reason for having one ([2012](https://expressiveintelligence.github.io/papers/smith-fdg12.pdf)). We also found no later game by the same four people that lets players steer a generator in this way.

## How our numbers were made

**The Web.** We measured the picture in the paper of 2016 ([Cook et al., 2016](https://arxiv.org/abs/1610.03138), figure 1): the distance of each symbol from the crossing of the lines, divided by a ninth of the longest. Six dreamers with three symbols each, six powers with two each and the player's six marks make 36 distances. Each lies within 0.15 of a whole number. The dreamers stand at 3, 3 and 6; 3, 3 and 9; 3, 6 and 9 (two of them); 6, 6 and 9; and 6, 9 and 9. Each power stands at 7 on one line and at 4 on another. A way costs one door for each step on each fear, and fears that a dreamer doesn't ask for stay as they are. We tried all 720 orders.

**The doors.** Six fears from 0 to 9, all at 0. (In the game the tutorial has used one door by then.) The goal is 3, 3 and 6 on three of them, and the others don't count. One runs a stretch, then a door stands there. If it brings the goal nearer, the player takes it by one step in the right direction, or else runs on. We count stretches until the last step, the first one included. *A die*: each door equally likely each time. *All six once*: a mixed set of six, and when it's empty all six again, whether doors were used or not. *Back after each use*: the set is full again as soon as a door has been used. *Leaning*: while two doors or fewer are missing (or all the time), each door that still helps weighs five times as much as another one in the draw from the set. With two or ten in place of five, the fourth row gives 26 and 24. The player by lot uses every door, up or down with equal chance, and at 0 or 9 the only way that's open. The player who feels warmer and colder raises each fear until it gets colder, then takes one step back, and leaves a fear alone that does nothing. For both we took the set that fills up after each use, without leaning. All this is worked out exactly and not by trying. A second program, written apart, played it 100,000 times for each rule and came within 0.1 stretches of every average in the table. For the player by lot it gave 2,117 where the exact value is 2,116.

**The toy.** A stretch has eight things of six kinds. Each thing is drawn by itself, with odds of 3 + the height of its fear. So a door shifts how often a kind comes, and tiers aren't told apart. *The nearest of 50*: 50 stretches are drawn, and the one with the smallest chi-square is kept, the sum over the kinds of (count − wanted)² ÷ wanted. That was Launchpad's measure in 2009, and the paper of 2012 doesn't say whether it was kept. On a tie the first one stays. *Counted together*: the same, with the sums since the last door in place of the single stretch. The player sees k stretches before the door and k after it, takes the difference for each kind and names the largest, by lot on a tie. This needs no knowledge of the odds. The number in the table is the first k from which on at least 80 of 100 are right. It rests on 8,000 to 20,000 players for each case, and on 3,000 in the last column, 20,000 for its lowest cell. The second program built every stretch thing by thing. Its values are the same or differ by one or two, and "about 600" and "about 500" were beyond its reach. With a plain sum of differences in place of chi-square the picture stays. With 10 candidates the mix is truer and takes longer to feel (19 stretches in the second row). With 1,000 it's felt sooner (4) and is coarser.

If each step multiplied the odds and didn't add to them, so that three steps double them, one step up would show as well at 6 as at 0 (7 stretches in the fourth column). The price is that a kind at 0 beside five at 9 would never come at all with the nearest of 50.
