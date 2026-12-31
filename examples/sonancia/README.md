# Sonancia: a haunted mansion built to a curve of tension

Sonancia is a small horror game that builds itself. Players look for a statue in a dark mansion full of monsters, without any weapon, so they hide or run. Before they start, a program has laid out the rooms, doors, monsters and lamps so that the way to the statue follows a drawn curve of tension, and has then given every room a sound that is as tense as the room. Phil Lopes, Antonios Liapis and Georgios N. Yannakakis made it at the University of Malta, in papers from 2015 to 2017 and in Lopes's doctoral thesis of 2017 ([Lopes et al., AIIDE 2015](https://cdn.aaai.org/ojs/12778/12778-52-16295-1-2-20201228.pdf), [Lopes et al., ICCC 2016](https://antoniosliapis.com/papers/framing_tension_for_game_generation.pdf), [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf)). It is a prototype for research.

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

Horror games often follow a planned course of tension that ends in a peak ([Lopes et al., AIIDE 2015](https://cdn.aaai.org/ojs/12778/12778-52-16295-1-2-20201228.pdf)). Sonancia takes such a curve at its word and searches for the building that fits it. That makes it a good case for a plain question: does the curve that was drawn reach the person who plays?

- **The levels fit the curve well, on one way through the house.** The mark for the curve looks only at the shortest way from the start to the goal. In four published examples each room is off by [0.2 to 0.4](#how-close-do-the-levels-come), on a curve that runs from 0 to 2.
- **People felt a little of it.** In a test with players, what they said about their tension agreed with the program's numbers in 55 of 100 pairs of moments, where chance gives 50. Learned sounds, random sounds and no sounds at all [came out much alike](#did-people-feel-it), and the thesis calls what the skin sensor showed preliminary.
- **What nobody plans does the damage.** In [our toy mansion](#if-players-stray) a visitor without a map gets three times as far from the curve as one who takes the shortest way. Two thirds of the difference go away if the side rooms stay empty.
- **The order of the sounds is rougher than it looks.** 403 answers put 40 sounds in order. By [our estimate](#how-sure-is-the-order) two sounds that stand three places apart are in the right order only 63 times in 100.

**Terms.** The *tension curve* says how tense each room on the way should be. The *shortest way* is the authors' critical path, the way from the start to the goal through the fewest rooms. *Side rooms* are all rooms off it. *Genetic search* keeps a crowd of candidates, changes the better ones at random and drops the rest. *Skin conductance* rises when somebody sweats, and serves as a sign of excitement. A *walk* is the list of rooms in the order in which somebody enters them.

**A note on evidence.** Nearly all of it is Developer: papers and a thesis by the people who built the system. The page keeps three things apart. What was measured on *levels* is a score that the program gives itself. What was measured on *people* are answers about pairs of sounds, and one test with players. *Our own* marks readings from pictures, sums and toy models of this page. We found no source code and couldn't open the game itself.

Related pages: [Left 4 Dead](../left-4-dead/README.md) paces its attacks during play, and Sonancia's makers name its tension model as a source of ideas ([Lopes et al., AIIDE 2015](https://cdn.aaai.org/ojs/12778/12778-52-16295-1-2-20201228.pdf)). [Alien: Isolation](../alien-isolation/README.md) sends one creature nearer or away, by an estimate of how tense the player is. [Façade](../facade/README.md) picks scenes to fit a curve. [NieR:Automata](../nier-automata/README.md) moves between versions of a piece of music without a seam. [Lichess puzzles](../lichess-puzzles/README.md) gives each puzzle a rating from people's tries. [Search-based generation](../../general/search-based.md) has the rules on scores.

## At a glance

| | | Source |
| --- | --- | --- |
| Makers and date | Phil Lopes, Antonios Liapis and Georgios N. Yannakakis, Institute of Digital Games, University of Malta. First version 2015, thesis 2017 (Developer) | [Lopes et al., workshop 2015](https://antoniosliapis.com/papers/sonancia_sonification_of_procedurally_generated_game_levels.pdf), [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf) |
| Generates | The rooms and doors of a mansion, the place of the goal, monsters and lamps, and the choice of a background sound for each room. Levels and sounds are game space and game bits in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers) (Developer; the sorting is ours) | [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf) |
| Made by people | The curve, if the designer wants to draw it, all the sounds, and the pieces of wall and floor (Developer) | [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf) |
| When | Before play. Only the volume of the sounds changes while somebody walks (Developer) | [Lopes et al., AIIDE 2015](https://cdn.aaai.org/ojs/12778/12778-52-16295-1-2-20201228.pdf), [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf) |
| Seed | We found no word on seeds. The search draws at random, so each run gives another mansion (Developer; the reading is ours) | [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf) |
| Approach | [Search](../../general/search-based.md) for the level, sorting for the sounds, and [machine learning](../../general/machine-learning.md) from people's answers for the order of the sounds (Developer) | [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf) |
| Open to the public | The papers and the thesis can be read freely, and one video can be seen. The game's download, the other videos and the data [didn't open for us](#what-came-of-it) | [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf), [Sonancia, video, August 2017](https://www.youtube.com/watch?v=9cS8LUBA2LY) |

## Adopted references

- `7` [Generating Multifaceted Content in Games: A study on Levels and Sound](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf) (Phil Lopes, doctoral thesis, University of Malta, 2017; Developer): the whole system in its last form, tests of the generator, the learning of tense sounds, and the test with players. **Start here.** Chapter 4 is the system, chapter 7 the players.
- `7` [Modelling Affect for Horror Soundscapes](https://antoniosliapis.com/papers/modelling_affect_for_horror_soundscapes.pdf) (Phil Lopes, Antonios Liapis and Georgios N. Yannakakis, IEEE Transactions on Affective Computing, online 2017, printed 2019; Developer): how over a thousand answers became an order of sounds, and how well a program can guess it.
- `7` [Targeting Horror via Level and Soundscape Generation](https://cdn.aaai.org/ojs/12778/12778-52-16295-1-2-20201228.pdf) (Lopes, Liapis and Yannakakis, AIIDE 2015; Developer): the first version with monsters and a curve, and an honest list of what is missing. **The shortest way in.**
- `6` [Framing Tension for Game Generation](https://antoniosliapis.com/papers/framing_tension_for_game_generation.pdf) (Lopes, Liapis and Yannakakis, ICCC 2016; Developer): the program draws its own curve from a wish such as a cliffhanger, and four mansions made from such curves.
- `6` [RankTrace: Relative and Unbounded Affect Annotation](https://antoniosliapis.com/papers/ranktrace_relative_and_unbounded_affect_annotation.pdf) (Lopes, Yannakakis and Liapis, ACII 2017; Developer): a wheel for saying how tense one was, tested with players of Sonancia.
- `5` [Orchestrating Game Generation](https://antoniosliapis.com/papers/orchestrating_game_generation.pdf) (Antonios Liapis, Georgios N. Yannakakis, Mark J. Nelson, Mike Preuss and Rafael Bidarra, IEEE Transactions on Games, 2019; Developer): Sonancia beside other systems that make several parts of a game that must fit each other.
- `5` [Sonancia: a Multi-Faceted Generator for Horror](https://antoniosliapis.com/papers/sonancia_a_multi-faceted_generator_for_horror.pdf) (Lopes, Liapis and Yannakakis, CIG 2016, two pages; Developer): the playable version, with short sounds that go off once.
- `5` [Sonancia: Sonification of Procedurally Generated Game Levels](https://antoniosliapis.com/papers/sonancia_sonification_of_procedurally_generated_game_levels.pdf) (Lopes, Liapis and Yannakakis, workshop at ICCC 2015; Developer): the first prototype, without monsters.
- `5` [Towards General Models of Player Affect](https://antoniosliapis.com/papers/towards_general_models_of_player_affect.pdf) (Elizabeth Camilleri, Georgios N. Yannakakis and Antonios Liapis, ACII 2017; Developer): a program guesses from play and skin whether tension rises next, in Sonancia and two other games.

## How it works

The steps of the version in the thesis of 2017, in the order in which the program takes them. Steps 2 to 7 happen for each new mansion, before anybody plays.

The demo runs steps 2 to 6 of the table, with ghosts for the monsters and a biscuit tin for the statue. Draw a line of your own, and watch the houses breed until one fits it:

<div class="demo" data-demo="a-house-that-follows-your-fear" data-step="1" data-steps="1-8" markdown>

[Interactive demo: a house that follows your fear, steps 1 to 8](../../demos/a-house-that-follows-your-fear.html#step=1&steps=1-8)

</div>

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1. Rank the sounds | Done once. People compare pairs of sounds. A program learns from the answers and puts the whole library in order, from calm to tense ([below](#how-tense-is-a-sound)) | [Learning](../../general/machine-learning.md) from pairs | Developer (2017) | [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf) |
| 2. Draw the curve | One value from 0 to 3 for each room on the way. The designer picks one of three ready shapes or hands in a file. Or the program breeds a curve itself, from a wish such as "I want an experience with a cliffhanger." | Curve as input; [search](../../general/search-based.md) | Developer (2016 and 2017) | [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf), [Lopes et al., ICCC 2016](https://antoniosliapis.com/papers/framing_tension_for_game_generation.pdf) |
| 3. Write mansions as numbers | A grid of tiles, usually 14 × 14. Each tile holds the number of its room. A list says which rooms have a door between them, another which room holds a monster, a lamp or the goal. A room can hold one of each kind | Tiles and lists | Developer (2015 and 2017) | [Lopes et al., AIIDE 2015](https://cdn.aaai.org/ojs/12778/12778-52-16295-1-2-20201228.pdf), [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf) |
| 4. Change them | A candidate gets a wall moved by one tile, a room cut in half, or a monster or lamp added, removed or moved. Moving the goal is rarer, because it upsets the whole way. No candidate is mixed with another. Afterwards rooms that are too small go to their neighbours | [Mutation](../../general/search-based.md) and repair | Developer (2017) | [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf) |
| 5. Judge them | Two marks are added: how well the shortest way fits the curve, and how many rooms lie on the ways to the goal and to a second, imagined goal, less one point for each room without a door. More rooms on the way than the curve has values: the first mark is zero | [Score](../../general/search-based.md#SBS-1) | Developer (2017) | [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf) |
| 6. Repeat | 100 candidates, 100 rounds. Better ones are drawn more often, and the best 3% stay as they are | Genetic search | Developer (2017) | [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf) |
| 7. Choose the sounds | The program reads the tension that the finished mansion really has, not the one that was wished for. Each room gets a sound of its own, the tenser the room, the tenser the sound. Rooms on the shortest way choose first | Sorting | Developer (2016 and 2017) | [Lopes et al., ICCC 2016](https://antoniosliapis.com/papers/framing_tension_for_game_generation.pdf), [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf) |
| 8. Build it in 3D | Ready pieces of wall, floor and door fill the plan. Doors stand near the middle of a shared wall. Monsters get six random points in their room to walk between | [Tiles](../../specific/dungeons/README.md) | Developer (2017) | [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf) |
| 9. Play | The room's sound loops. Near a door the sound of the next room mixes in ([below](#from-room-to-room)). A monster that sees somebody runs after them, also into the next room | [Mixing by place](../../specific/sound-and-music/README.md#AUDIO-43) | Developer (2017) | [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf) |

**How tension is counted.** Follow the shortest way room by room, beginning at zero. A room with a monster adds 1. A room without one takes away 0.5, because the visitor calms down. A lamp takes away a little more. The sum never falls below zero ([Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf)). So four rooms with monster, monster, nothing, monster have the tensions 1, 2, 1.5 and 2.5. The numbers are the authors' own and simplified from the literature. They write that they should ideally come from tests with players ([Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf)).

**Who draws the curve.** In 2015 the designer did ([Lopes et al., AIIDE 2015](https://cdn.aaai.org/ojs/12778/12778-52-16295-1-2-20201228.pdf)). In 2016 the program could do it as well. It knows eight wishes taken from storytelling, such as rising tension, a deep valley, a high peak, a cliffhanger or a peak just before the end. It draws one, or two joined by *and* or *or*, and breeds a curve that fits ([Lopes et al., ICCC 2016](https://antoniosliapis.com/papers/framing_tension_for_game_generation.pdf)). Which wish it takes is left to chance, and the authors name that as a limit ([Lopes et al., ICCC 2016](https://antoniosliapis.com/papers/framing_tension_for_game_generation.pdf)).

## How close do the levels come?

This was measured on levels, by the program's own score. The thesis ran each of four curves 75 times. The mansions had about 8 rooms, some two fewer than the curve asked for, and mostly one or two ways through ([Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf)). The best of the 75 are shown in a figure, with both curves. We read them off again:

| Curve | Rooms on the way, wished and made | Off by, for each room | Pairs of rooms in the right order | Score of this mansion, and the average of 75 | Source |
| --- | --- | --- | --- | --- | --- |
| High, low, high (V) | 11, 11 | 0.36 | 83% | 1.51, average 0.93 | [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf), figure 5.2; two middle columns are our own |
| Low, high, low | 11, 10 | 0.36 | 80% | 1.43, average 1.03 | [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf), figure 5.2; two middle columns are our own |
| Two peaks | 10, 9 | 0.19 | 100% | 1.48, average 1.08 | [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf), figure 5.2; two middle columns are our own |
| A straight rise | 11, 11 | 0.30 | 92% | 1.53, average 1.07 | [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf), figure 5.2; two middle columns are our own |

*Off by* is the average gap between the wished and the counted tension. *Pairs in the right order* asks of every two rooms: is the one that should be tenser also counted as tenser? One needs both. A mansion that stayed at tension 1 in every room would be off by only 0.55 to 0.58 from these curves, and would follow none of them (our own sum).

- **The pictures show the best of 75.** The average mansion scores far lower. The thesis says so beside each picture ([Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf)).
- **The steps are coarse.** One monster lifts tension by a whole point and an empty room lowers it by half a point. A jump from 0 to 3 between two rooms, which some wishes ask for, can't be built ([Lopes et al., ICCC 2016](https://antoniosliapis.com/papers/framing_tension_for_game_generation.pdf)). The lamps came later and give a finer step.
- **A missing end changes the story.** Some mansions had fewer rooms than the curve, and there the end was cut off. So a curve with a calm ending came out as a cliffhanger, and the other way round ([Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf)). In 2015 a curve for ten rooms had been squeezed to fit seven ([Lopes et al., AIIDE 2015](https://cdn.aaai.org/ojs/12778/12778-52-16295-1-2-20201228.pdf)).
- **Long curves failed.** With 20 and 22 values the mansions still had only 8 to 10 rooms that one can reach ([Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf)).
- **Size hardly matters.** Grids of 14 × 14, 20 × 20 and 20 × 24 tiles gave nearly the same scores ([Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf)).

## How tense is a sound?

The library holds 97 short loops, made with a software synthesiser by a "horror sound expert" ([Lopes et al., Horror Soundscapes, 2017](https://antoniosliapis.com/papers/modelling_affect_for_horror_soundscapes.pdf)). To learn which are tense, the team chose 40 of them that differ most in loudness and in high notes, and asked the public. On a website people heard two sounds and said which one was tenser, or both, or neither. They were asked the same about excitement and pleasantness ([Lopes et al., Horror Soundscapes, 2017](https://antoniosliapis.com/papers/modelling_affect_for_horror_soundscapes.pdf)).

- **1,009 answers came in.** 453 compared two sounds. The other 556 compared a sound with itself after an effect such as echo or a filter ([Lopes et al., Horror Soundscapes, 2017](https://antoniosliapis.com/papers/modelling_affect_for_horror_soundscapes.pdf)). How many people answered, we found no source that says.
- **403 of the 453 name a tenser sound.** Each sound gets a mark: the times it was called the tenser one, less the times it wasn't, divided by its answers ([Lopes et al., Horror Soundscapes, 2017](https://antoniosliapis.com/papers/modelling_affect_for_horror_soundscapes.pdf)).
- **Loud and high didn't mean tense.** The sounds had been chosen by these two, because earlier research had tied them to fear. In the answers neither goes along with tension (rank correlations 0.05 and 0.04) ([Lopes et al., Horror Soundscapes, 2017](https://antoniosliapis.com/papers/modelling_affect_for_horror_soundscapes.pdf)).
- **Effects made sounds tamer.** 79% of the answers called the sound with an effect less tense. The authors think that some effects had simply made it quieter ([Lopes et al., Horror Soundscapes, 2017](https://antoniosliapis.com/papers/modelling_affect_for_horror_soundscapes.pdf)).

Then a program learned to guess the answer from the sound alone, so that new sounds need no new questions. On pairs that it hadn't seen it was right 65% of the time, where always naming the second sound gives 54% ([Lopes et al., Horror Soundscapes, 2017](https://antoniosliapis.com/papers/modelling_affect_for_horror_soundscapes.pdf)). A video by the project says about 80 percent ([Sonancia, video, August 2017](https://www.youtube.com/watch?v=9cS8LUBA2LY), machine-made captions). In the papers that is the best of five parts of one test that included the effects, not an average ([Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf)).

### How sure is the order?

40 sounds make 780 pairs, and the 403 useful answers can't cover them all. The thesis says itself that the data "did not cover the substantial amount of pairs required" ([Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf)). How rough is the order, then? They don't say, so we built a toy. Forty sounds get a true tension, drawn from a bell curve. A listener who hears two of them names the tenser one more often the further they are apart. 403 different pairs are asked, and the sounds are sorted by the authors' mark.

One value has to be guessed, how clearly listeners tell sounds apart. The paper of 2016 helps: it prints the marks of the sounds at places 1, 4, 7 and so on up to 22, from 0.79 down to 0.04 ([Lopes et al., ICCC 2016](https://antoniosliapis.com/papers/framing_tension_for_game_generation.pdf), table 1). A spread of about 0.9 on our scale comes nearest.

| Answers | Three places apart, right order | Ten places apart, right order | A sound is off by | Source |
| --- | --- | --- | --- | --- |
| 100 | 55% | 68% | 8.0 places | our own model, after [Lopes et al., Horror Soundscapes, 2017](https://antoniosliapis.com/papers/modelling_affect_for_horror_soundscapes.pdf) |
| **403, as in the study** | **63%** | **83%** | **4.8 places** | our own model, after [Lopes et al., Horror Soundscapes, 2017](https://antoniosliapis.com/papers/modelling_affect_for_horror_soundscapes.pdf) |
| 780 | 68% | 91% | 3.6 places | our own model, after [Lopes et al., Horror Soundscapes, 2017](https://antoniosliapis.com/papers/modelling_affect_for_horror_soundscapes.pdf) |
| 3,120 | 80% | 99% | 1.9 places | our own model, after [Lopes et al., Horror Soundscapes, 2017](https://antoniosliapis.com/papers/modelling_affect_for_horror_soundscapes.pdf) |
| 12,480 | 91% | 100% | 1.1 places | our own model, after [Lopes et al., Horror Soundscapes, 2017](https://antoniosliapis.com/papers/modelling_affect_for_horror_soundscapes.pdf) |

Half is what a coin gets right. If listeners hear less or more clearly than we think (spread 0.6 to 1.4), the 63% become 60% to 67%, and the 83% become 76% to 89%.

**The rough order holds, the fine one doesn't.** For a mansion with eight rooms on the way the program of 2016 took sounds three places apart ([Lopes et al., ICCC 2016](https://antoniosliapis.com/papers/framing_tension_for_game_generation.pdf)). By our estimate two neighbours among them stand the wrong way round in more than one case in three. Three or four classes, from calm to terrible, are what so many answers can carry.

**More answers help slowly.** One comparison took 42 seconds on average ([Lopes et al., Horror Soundscapes, 2017](https://antoniosliapis.com/papers/modelling_affect_for_horror_soundscapes.pdf)). The 453 make five hours of work. To get nine of ten neighbours right would take about 145 hours (our own sum).

**65% is better than it sounds.** People don't agree with each other either. In the toy even somebody who knows the true tension of every sound guesses a single answer right only 71% of the time.

**Asking cleverly didn't help.** We had expected that questions about neighbours in the order so far would beat random pairs. With 403 answers it made no difference (64%).

What the toy leaves out: it takes for granted that all people hear alike and that tension is one line. If tastes differ, the order is rougher still.

## From room to room

- **2015: the sound says the opposite of the room.** Tension stood for monsters, and suspense was taken as its opposite. So the most dramatic sounds went to the rooms with the least tension ([Lopes et al., AIIDE 2015](https://cdn.aaai.org/ojs/12778/12778-52-16295-1-2-20201228.pdf)).
- **2016: the sound says the same as the room.** Rooms with monsters get the scarier sounds. The paper names the change, but gives no comparison of the two ([Lopes et al., ICCC 2016](https://antoniosliapis.com/papers/framing_tension_for_game_generation.pdf)). The thesis offers both, and a random choice ([Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf)).
- **The next room can be heard before it's seen.** All chosen sounds loop, and their volume follows the distance to the neighbouring rooms. Near a door the next sound rises, which is meant as a warning ([Lopes et al., workshop 2015](https://antoniosliapis.com/papers/sonancia_sonification_of_procedurally_generated_game_levels.pdf), [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf)).
- **Each room has one sound, and none comes twice.** That keeps the sounds from piling up ([Lopes et al., CIG 2016](https://antoniosliapis.com/papers/sonancia_a_multi-faceted_generator_for_horror.pdf)). In the playable version of 2016, short sounds also go off once, halfway between two doors of a room ([Lopes et al., CIG 2016](https://antoniosliapis.com/papers/sonancia_a_multi-faceted_generator_for_horror.pdf)).
- **For the test with players** each room took the sound whose value lay nearest to its own tension ([Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf)).
- **The sound belongs to the room, not to the visitor.** Somebody who comes back hears the same sound, whatever happened in between. The thesis says that tension along a person's real walk drifts away from the value for which the room's sound was chosen ([Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf)).

## Did people feel it?

The thesis asks: "Can our system, i.e. Sonancia, construct a gameplay experience that follows a desired progression of tension?" ([Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf)). For the test two mansions were made in advance. Everybody played one of them three times, in an order that changed from person to person: with sounds chosen by the learned order, with sounds in a random order, and with no background sound. After each round they watched a video of their own play and turned a wheel to show how tense they had been. A wristband measured their skin ([Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf)).

**How many took part?** The thesis speaks of 41 participants, and says that about half of the experiments had to be dropped, because the wristband didn't work on dry skin. 40 runs were left ([Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf)). The paper on the wheel says that 41 runs came from 14 people, and that 40 were kept ([Lopes et al., RankTrace, 2017](https://antoniosliapis.com/papers/ranktrace_relative_and_unbounded_affect_annotation.pdf)). The thesis counts 14, 14 and 13 runs of the three kinds ([Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf)). So the results below seem to rest on 14 people (our reading).

The program's side was worked out again for each run: the tension rule was applied to the rooms that this person really entered, in that order ([Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf)). So the test asks whether tension follows the *rule*. It doesn't ask whether it follows the drawn *curve*. We found no word on which curve the two mansions had been made for.

The results are counts of pairs. Take two moments of a run. Does the wheel say that tension rose, and does the rule say so, too? A value of 0 means that they agree in half the pairs, as by chance. 0.2 means 60 of 100, and 1 means always.

| What was compared with the rule | Learned sounds | Random sounds | No background sound | Source |
| --- | --- | --- | --- | --- |
| The wheel, its average in each room, all pairs of moments | 0.21 | about −0.08 | 0.17 | [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf), figure 7.23 |
| The wheel, its rise or fall in each room, neighbouring moments | 0.02 | 0.28 | −0.07 | [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf), figure 7.27 |
| The skin, its quick answers, all pairs | −0.06 | 0.12 | 0.12 | [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf), figure 7.20 |
| The skin, its quick answers, neighbouring moments | 0.17 | −0.01 | 0.03 | [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf), figure 7.21 |

Some of these numbers stand in the text, and we read the others from the pictures, to about 0.01. We picked four of many rows. The figures mark the first row, the 0.28 and both 0.12 as more than chance, and none of the others. The thesis adds that many values pass this test only because so many pairs were compared ([Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf)).

- **The rule holds a little.** Over all runs the wheel agreed with it at about 0.1, so in 55 of 100 pairs ([Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf), figure 7.23).
- **The three kinds of sound can't be ranked.** Each of them does best somewhere. The thesis says that none clearly beat the others, finds the learned sounds the most consistent with the wheel, and calls the results on the skin hard to claim "as anything but preliminary" ([Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf)).
- **The house itself wasn't tested.** All three versions had the same walls and monsters ([Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf)). A mansion with monsters placed at random would have shown what the curve adds.
- **Mazes confuse, and that counts.** The second mansion had more side ways. People took 117 seconds there on average and 84 in the first one, and only there did anybody run out of time ([Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf)). From the first round to the third the average fell from 123 to 89 seconds ([Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf)).
- **Rising and falling is the better question.** What agreed best with the skin was not how high the wheel stood but whether it went up or down (0.12 to 0.19) ([Lopes et al., RankTrace, 2017](https://antoniosliapis.com/papers/ranktrace_relative_and_unbounded_affect_annotation.pdf)).

A later paper asked a program to guess from the skin and from events in the game whether tension would go up or down from one three-second stretch to the next. For Sonancia it was right in 75% of cases, where always giving the same answer makes 52%. The data came from 11 people ([Camilleri et al., 2017](https://antoniosliapis.com/papers/towards_general_models_of_player_affect.pdf)). So there's something to find, though perhaps not for a rule that knows only the rooms (our reading).

## If players stray

The paper of 2015 already names the gap. Horror "often relies on players getting lost in order to enhance suspense, rather than finding the quickest way to the exit" ([Lopes et al., AIIDE 2015](https://cdn.aaai.org/ojs/12778/12778-52-16295-1-2-20201228.pdf)). The authors planned a curve of its own for every side way, worked out from the monsters that stand there, so that the sounds fit there as well ([Lopes et al., AIIDE 2015](https://cdn.aaai.org/ojs/12778/12778-52-16295-1-2-20201228.pdf)). The thesis comes back to it: with one way in view, the houses turn out mostly straight, and people wander all the same ([Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf)). What does the wandering do to the curve? That can be worked out.

**Our toy mansion.** 12 rooms in 4 × 3 squares. A random tree of doors joins them all, and each other wall gets a door with a chance of 10%. The start is a random room, and the goal is the room that is farthest away, or one of them by lot. On average 6.8 rooms lie on the shortest way. If there are two such ways, one is drawn. The curve is one of the four in the table above, from 0 to 2. Tension is counted by the authors' rule, without lamps. A monster counts again whenever somebody enters its room. For each walk the curve is stretched over all its rooms. There are 4,096 ways to place the monsters, and the program tries them all, so no search can fail. Ties are drawn by lot. Each number is an average over 2,000 mansions with 1,000 new walks in each. A second program with mansions of its own, which works with the exact chance of every walk, gives the same distances to within 0.03.

**Our toy visitor** has no map and doesn't know where the goal is. In each room they take a random door that leads to a room they haven't seen. If there's none, they go back the way they came. With a certain chance, the *lead*, they take the right door instead. A lead of 100% is the shortest way, and stands for a house whose light and landmarks guide people well.

**How the monsters are placed.** Each way below looks for the placing with the smallest average gap between tension and curve. The first two look at the shortest way alone. The third gives each room the value of its place in the house (the rooms from the start, divided by the rooms from the start plus the rooms to the goal) and counts tension along a shortest way to that room. The fourth takes the average over a hundred walks. The fifth isn't a placing. On each entry the game puts a monster in or takes it out, whichever brings tension closer to the value of that place. The first three need only the house and the curve, which the program has. The fourth must know how people walk, which nobody knows before a test. The fifth must know where the visitor has been, which the game knows while it runs.

| How the monsters were placed | Lead 100% | Lead 75% | Lead 50% | No lead | Source |
| --- | --- | --- | --- | --- | --- |
| Shortest way judged, side rooms left to chance (half have a monster) | 0.37, 90% | 0.56, 85% | 0.75, 81% | **1.10, 74%** | our own model, rule after [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf) |
| Shortest way judged, side rooms empty | 0.36, 91% | 0.44, 87% | 0.50, 84% | **0.60, 78%** | our own model, rule after [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf) |
| Every room judged, by the shortest way that leads to it | 0.35, 91% | 0.47, 86% | 0.61, 83% | 0.84, 76% | our own model, rule after [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf) |
| A hundred walks judged, by visitors of the same kind | 0.33, 92% | 0.38, 88% | 0.42, 85% | **0.46, 82%** | our own model, rule after [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf) |
| Decided at the door, each time that somebody enters | 0.36, 92% | 0.40, 88% | 0.44, 84% | 0.49, 78% | our own model, rule after [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf) |
| For comparison: the monsters of the hundred walks, in shuffled rooms | 0.95, 59% | 0.88, 57% | 0.95, 57% | 1.05, 57% | our own model, rule after [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf) |
| For comparison: a hundred walks judged against an even 1 | 0.66, 52% | 0.67, 52% | 0.68, 52% | 0.68, 52% | our own model, rule after [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf) |

The first number says how far each room is off the curve, the second how many pairs of rooms on the walk stand in the right order. If the monsters are placed by lot that's 48 to 59% for three of the curves, and 78% for the one that only rises, because tension climbs by itself. On the shortest way itself nothing better than 0.33 and 92% is possible, because tension moves in steps.

**A level judged by its shortest way is made for people who know the way.** Without a lead it's as far off the curve (1.10) as one whose monsters were shuffled (1.05). The order survives better, with 74% of the pairs.

**Leave the side rooms empty, and two thirds of the damage are gone.** That needs no guess about players, but it has a price. A dead end then holds nothing to fear, and a monster gives the way away. In the [demo](../../demos/the-museum-night-with-a-wrong-turn.html) visitors who go where it's frightening enter 9 rooms on average in place of 12, and those who prefer quiet rooms enter 13.

**Two things do the harm, and only together.** One is monsters in side rooms, the other is meeting a monster again on the way back. With only one of the two a walk is 0.60 or 0.67 off, and with neither 0.62. With both it's 1.10. The reason lies in the rule: a monster adds 1 and an empty room takes away ½, so the sum climbs as soon as more than one entered room in three has a monster that counts. With both causes it's 44 of 100 entered rooms, with one of them 37 or 30, and with neither 26.

**Judging walks works best, and ten walks nearly do it.** One walk gives 0.80, two give 0.64, five 0.51, ten 0.48 and a hundred 0.46. In so small a house a visitor without a lead has only about 14 different walks on average, and in half of the houses ten or fewer.

**One or two walks do worse than plain empty side rooms, unless you also empty the rooms that they didn't enter.** Nobody judges those rooms, so they stay with chance. If they are left empty, one walk gives 0.59 and two give 0.54. Two walks picked on purpose need no guess about how people stray: the shortest, and one that takes every wrong door first. They give 0.52.

The demo below shows this with a dormouse in a museum at night. Its floors creak in place of monsters, and you can lay them yourself.

<div class="demo" data-demo="the-museum-night-with-a-wrong-turn" data-step="3" data-steps="3-8" markdown>

[Interactive demo: The museum night with a wrong turn, steps 3 to 8](../../demos/the-museum-night-with-a-wrong-turn.html#step=3&steps=3-8)

</div>

**The order is hard to repair.** The best placing lifts the pairs from 74% to 82%, and people on the shortest way get 92%. Leading them does more: with a lead of 75% even the second row reaches 87%.

**What would a designer have to guess?**

| Setting | Can one know it before a test? | If we change it alone (no lead; rows 1, 2, 3 and 4 of the table above) | Source |
| --- | --- | --- | --- |
| Rooms, doors, monsters, curve | Yes. The program has them | 9 rooms: 0.84, 0.56, 0.74, 0.45. 16 rooms (300 mansions): 1.45, 0.65, 0.96, 0.48 | our own model, rule after [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf) |
| How much one monster and one empty room count | No. The authors' values are simplified from the literature ([Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf)) | Calming twice as fast: 0.94, 0.61, 0.78, 0.50. Half as fast: 1.22, 0.57, 0.89, 0.46 | our own model, rule after [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf) |
| Whether a monster frightens the second time | No | Only the first time: 0.67, 0.62, 0.56, 0.45 | our own model, rule after [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf) |
| Whether tension has a ceiling | No. The authors' curve ends at 3, their sum has no stated limit | At 3: 0.76, 0.60, 0.65, 0.46. At 2: 0.52, 0.56, 0.47, 0.39 | our own model, rule after [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf) |
| How well people find the way | Only after watching some of them, as the thesis did | See the table above | our own model, rule after [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf) |
| How people stray | Only after watching | Visitors who know the way but take a random door three times in ten: 0.69, 0.59, 0.65, 0.49 | our own model, rule after [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf) |
| What the curve means for somebody who strays | It's the designer's choice | Each room keeps the value of its place in the house: 1.07, 0.52, 0.77, 0.40 | our own model, rule after [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf) |

The settings before the change: a monster counts 1, an empty room −0.5, no ceiling, 12 rooms.

**Judging walks wins in every line, as long as the judges are like the visitors.** The advice to empty the side rooms doesn't. If tension can't rise above the top of the curve, monsters in side rooms do no harm, and empty ones are even a little worse.

**A wrong guess about people often costs little, with two exceptions.** If the hundred walks come from people with a lead of 80% and the real ones have none, they are 0.50 off in place of 0.46. If all hundred take the shortest way, it's 1.06. The other way round, a house judged by lost visitors is 0.43 off in place of 0.33 for people who go straight. So put some lost visitors among the test walkers, even if you don't know how many there will be. The second exception is a matter of taste. If the judges prefer quiet rooms and the real visitors don't, a house with its thrill in the middle is 1.28 off, worse than one with side rooms left to chance, which is 1.17 off ([demo](../../demos/the-museum-night-with-a-wrong-turn.html)).

The last two steps of the demo set seven guesses against seven truths, and compare ten ways to lay the floors.

<div class="demo" data-demo="the-museum-night-with-a-wrong-turn" data-step="9" data-steps="9-10" markdown>

[Interactive demo: The museum night with a wrong turn, steps 9 to 10](../../demos/the-museum-night-with-a-wrong-turn.html#step=9&steps=9-10)

</div>

**What we had expected and didn't find.** We thought that judging walks would bring a lost visitor near the 0.33 of the shortest way. It stops at 0.46, because one placing has to serve many walks. We thought that a wish for every room, also in the side ways, would beat empty side rooms. It does so only if a monster frightens once or if tension has a low ceiling, because such a wish forgets the way back. And we thought that no monster should stand where a side way branches off, since people pass there twice. That rule made it worse (0.69 in place of 0.60).

**In the authors' own two mansions** the same can be worked out. We read rooms, doors, monsters and lamps from the picture of the test levels, and sent our visitor without a lead through them. The wish is each mansion's own tension along its shortest way. In the first, its two side rooms branch off where no monster stands, and 89% of the pairs stay in order. In the second, two of three side rooms branch off rooms with a monster. There it's 68%, and 80% if a monster counts only once ([Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf), figure 7.6; our own calculation).

What the toy can't say: whether anybody is afraid. Its visitors don't hide, run or listen, they spend the same time in every room, and they feel exactly what the rule says.

## What came of it

| When | What was new | Source |
| --- | --- | --- |
| 2015, workshop | Rooms and doors only. The score wants a long way through many rooms. About 50 sounds, sorted by a value that people had given | [Lopes et al., workshop 2015](https://antoniosliapis.com/papers/sonancia_sonification_of_procedurally_generated_game_levels.pdf) |
| 2015, AIIDE | Monsters, side quests and the curve. Sounds for suspense, against the tension | [Lopes et al., AIIDE 2015](https://cdn.aaai.org/ojs/12778/12778-52-16295-1-2-20201228.pdf) |
| 2016, ICCC | The program draws the curve. The public ranks the sounds. Sounds go with the tension | [Lopes et al., ICCC 2016](https://antoniosliapis.com/papers/framing_tension_for_game_generation.pdf) |
| 2016, CIG | A game in 3D to download, with lamps and sounds that go off once | [Lopes et al., CIG 2016](https://antoniosliapis.com/papers/sonancia_a_multi-faceted_generator_for_horror.pdf) |
| 2017 | A learned order of sounds, the wheel, and the test with players | [Lopes et al., Horror Soundscapes, 2017](https://antoniosliapis.com/papers/modelling_affect_for_horror_soundscapes.pdf), [Lopes et al., RankTrace, 2017](https://antoniosliapis.com/papers/ranktrace_relative_and_unbounded_affect_annotation.pdf), [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf) |
| 2017 and 2019 | The players' data used for a study across three games. Sonancia as one of the cases in an overview of generators that make several parts of a game fit | [Camilleri et al., 2017](https://antoniosliapis.com/papers/towards_general_models_of_player_affect.pdf), [Liapis et al., 2019](https://antoniosliapis.com/papers/orchestrating_game_generation.pdf) |

On 27 December 2026 the project's own site, where the papers place the sound data and the wheel, had no address any more. The link to the game's download still works, but it leads to that site. Of eight videos that we tried, one is still public ([Sonancia, video, August 2017](https://www.youtube.com/watch?v=9cS8LUBA2LY)). We found no code, and no licence for the game.

## Where the accounts differ

- **How much a lamp calms.** The thesis says 0.5 in its description of the method and 0.2 in its results. The drawn curves fit 0.2 ([Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf), sections 4.3.3 and 5.1.1; our own check).
- **A curve that is too long.** The thesis says that the curve is fitted to the rooms that are there. Its figures show curves whose last values are left out ([Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf), section 4.3.3, figures 5.2 and 5.10; our reading).
- **How two wishes are joined.** In 2016 *or* adds two marks and *and* multiplies them ([Lopes et al., ICCC 2016](https://antoniosliapis.com/papers/framing_tension_for_game_generation.pdf)). One section of the thesis says the same, a later one says it the other way round ([Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf), sections 4.2 and 5.2.4).
- **The formula for the fit.** It is printed as a sum over the rooms ([Lopes et al., AIIDE 2015](https://cdn.aaai.org/ojs/12778/12778-52-16295-1-2-20201228.pdf), [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf)). The marks in the figures stay below 1, the paper of 2016 speaks of an average ([Lopes et al., ICCC 2016](https://antoniosliapis.com/papers/framing_tension_for_game_generation.pdf)), and the thesis says that each room of a curve with 20 values counts one twentieth ([Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf)). So a share is meant, not a sum (our reading).
- **Whether sounds pass the door.** The thesis says that the next room's sound blends in near a door, and two pages later that sounds don't flood into the rooms beside them ([Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf), sections 4.4 and 4.6).
- **How much a player can take.** More than three hits in the demo of 2016 ([Lopes et al., CIG 2016](https://antoniosliapis.com/papers/sonancia_a_multi-faceted_generator_for_horror.pdf)), more than five in the test of 2017 ([Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf)).

**What the sources don't say:** which first mansions the search begins with, how often each kind of change happens, which curves the two test mansions were made for, how many people compared the sounds, and whether anybody enjoyed the game.

## Family

The paper of 2015 says that Sonancia "draws inspiration from the tension model of Left 4 Dead" ([Lopes et al., AIIDE 2015](https://cdn.aaai.org/ojs/12778/12778-52-16295-1-2-20201228.pdf)). The table shows what else grew out of that game.

<!-- lineage:left-4-dead -->

| Game | Year | Descends from | What it changed in generation | Evidence | Source |
| --- | --- | --- | --- | --- | --- |
| [Left 4 Dead](../left-4-dead/README.md) | 2008 | — | The first of this family: an AI Director that, during play, spawns enemies around the survivors as they move along the route, chooses which of the designers' item placements exist, and paces threats from an estimate of each survivor's emotional intensity, in a cycle of build-up, peak, fade and relax | Developer | [Booth, AIIDE 2009](https://steamcdn-a.akamaihd.net/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf), [Booth, GDC 2009](https://steamcdn-a.akamaihd.net/apps/valve/2009/GDC2009_ReplayableCooperativeGameDesign_Left4Dead.pdf) |
| [Left 4 Dead 2](../left-4-dead-2/README.md) | 2009 | Left 4 Dead (sequel) | AI Director 2.0: weather, versions of map sections chosen from how the team is doing, ambient mobs and three new special Infected; its authoring tools let a custom map change its layout with how "angry" the Director is | Developer | [Steam, Left 4 Dead 2](https://store.steampowered.com/app/550/Left_4_Dead_2/), [Swift, Gamasutra 2009](https://www.gamedeveloper.com/game-platforms/q-a-valve-s-swift-on-i-left-4-dead-2-i-s-production-ai-boost), [Valve, All I want for Christmas is an SDK](https://www.l4d.com/blog/post.php?id=3286) |
| [Warframe](../warframe/README.md) | 2013 | Left 4 Dead (influence) | An AI Director on levels joined from hand-made tiles: it reads a graph of the generated level, spawns ahead of the players instead of mostly behind them, and moves the peaks of some missions to fit the layout | Developer | [Brewer, 2021](https://www.gameaipro.com/GameAIProOnlineEdition2021/GameAIProOnlineEdition2021_Chapter07_Managing_Pacing_in_Procedural_Levels_in_Warframe.pdf), [PC Gamer, 2019](https://www.pcgamer.com/15-years-later-warframe-is-finally-close-to-realizing-its-original-vision/) |
| Sonancia | 2015 | Left 4 Dead (influence) | A research prototype whose makers say that it draws inspiration from Left 4 Dead's tension model. The curve of tension comes before play, from the designer or from a wish, and a search builds a mansion that fits it. Nothing is spawned while people play | Developer | [Lopes et al., AIIDE 2015](https://cdn.aaai.org/ojs/12778/12778-52-16295-1-2-20201228.pdf) |
| Warhammer: End Times – Vermintide | 2015 | Left 4 Dead (influence) | Fatshark says it was heavily influenced by the AI Director when it made its pacing system, a "conflict director" that reads how well the players do. For Vermintide 2's two enemy factions, the system fills levels in chunks, and designers mark each area as Skaven, Chaos or a mix | Developer (interviews) | [80 Level, Building Warhammer Vermintide with Stingray (2015)](https://80.lv/articles/warhammer-vermintide-stingray-interview), [GamingBolt, Vermintide 2 interview (2017)](https://gamingbolt.com/warhammer-vermintide-2-interview-rat-kings-crew) |
| Back 4 Blood | 2021 | Left 4 Dead (spiritual successor) | Made at Turtle Rock by seven of Left 4 Dead's original developers. Its AI Director watches how players play and also deals "Corruption Cards": in the alpha it dealt two to four at the start of a round, which set the special enemies on the map, while players draft cards of their own from decks | Wiki, Developer (interviews) | [Wikipedia, Left 4 Dead: Legacy](https://en.wikipedia.org/wiki/Left_4_Dead#Legacy), [Inverse, O'Driscoll interview (2021)](https://www.inverse.com/gaming/back-4-blood-matt-odriscoll-interview-ai-card-system), [PC Gamer, Back 4 Blood has bigger ambitions (2021)](https://www.pcgamer.com/back-4-blood-has-bigger-ambitions-than-being-left-4-dead-3/) |

<!-- /lineage:left-4-dead -->

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Judge a level by the walks that people take, and put some who get lost among them. In a small house ten walks were enough | [`DESIGN-19`](../../specific/game-design/README.md#DESIGN-19), [`SBS-3`](../../general/search-based.md#SBS-3) | [Lopes et al., AIIDE 2015](https://cdn.aaai.org/ojs/12778/12778-52-16295-1-2-20201228.pdf), our own model |
| Decide what side rooms are for. A curve that is judged without them leaves their monsters to chance | [`DUNG-47`](../../specific/dungeons/README.md#DUNG-47), [`DUNG-8`](../../specific/dungeons/README.md#DUNG-8) | [Lopes et al., AIIDE 2015](https://cdn.aaai.org/ojs/12778/12778-52-16295-1-2-20201228.pdf), [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf), our own model |
| Check a rule for fear against people before you build on its numbers. This one agreed with them in 55 of 100 pairs | [`QUEST-22`](../../specific/quests/README.md#QUEST-22) | [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf) |
| Test each part against chance. The sounds were compared with random ones and with silence, which showed how little could be claimed. The house had no such rival | [`TAX-20`](../../general/taxonomy.md#TAX-20) | [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf) |
| Choose what comes later by the level that came out, not by the plan. Where the search missed the curve, the sounds still fit the rooms | [`TAX-91`](../../general/taxonomy.md#TAX-91) (compare) | [Lopes et al., ICCC 2016](https://antoniosliapis.com/papers/framing_tension_for_game_generation.pdf), [Lopes et al., CIG 2016](https://antoniosliapis.com/papers/sonancia_a_multi-faceted_generator_for_horror.pdf) |
| Ask people which of two is stronger, and then use the order only as finely as the number of answers allows | [`DESIGN-51`](../../specific/game-design/README.md#DESIGN-51), [`AUDIO-34`](../../specific/sound-and-music/README.md#AUDIO-34) (compare) | [Lopes et al., Horror Soundscapes, 2017](https://antoniosliapis.com/papers/modelling_affect_for_horror_soundscapes.pdf), our own model |
| Look at the smallest step that your pieces can make. A curve can't be followed more finely than one monster and one lamp allow | [Search](../../general/search-based.md): no rule yet | [Lopes et al., ICCC 2016](https://antoniosliapis.com/papers/framing_tension_for_game_generation.pdf), [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf) |
| If a level comes out shorter than its curve, squeeze the curve. A cut turns a calm ending into a cliffhanger | [Quests](../../specific/quests/README.md): no rule yet; compare [`AUDIO-32`](../../specific/sound-and-music/README.md#AUDIO-32) | [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf), [Lopes et al., AIIDE 2015](https://cdn.aaai.org/ojs/12778/12778-52-16295-1-2-20201228.pdf) |
| Don't throw a candidate away for one room too many. The authors blame this hard limit for lost good mansions, and propose a mark that sinks step by step | [`SBS-26`](../../general/search-based.md#SBS-26) (compare) | [Lopes et al., AIIDE 2015](https://cdn.aaai.org/ojs/12778/12778-52-16295-1-2-20201228.pdf), [Lopes, thesis, 2017](https://www.um.edu.mt/library/oar/bitstream/123456789/89783/1/PhDThesis_Lopes-Final%20%281%29.pdf) |
