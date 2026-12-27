# Sentient Sketchbook: a map drawn by a person while a program keeps suggesting others

Sentient Sketchbook is a research tool for drawing maps for strategy games. A person puts down a few tiles. The program tests the map after every change, gives it six marks, and fills the edge of the window with up to twelve other maps that it has bred from the drawing. One click puts any of them in place of the drawing ([Liapis, Yannakakis and Togelius, 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf)). Antonios Liapis made it as part of a doctoral thesis at the IT University of Copenhagen ([the tool's website](https://www.sentientsketchbook.com/creator.php)), with Georgios N. Yannakakis and Julian Togelius as authors of the papers ([Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

The question of this page: what is a suggestion worth that nobody asked for? In short:

- **The person draws coarsely, and the program does the rest.** A sketch has 64 to 256 tiles of four kinds. What the program promises is that every base and every resource can be reached ([Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf)).
- **Five people from the trade took a suggestion 22 times in 24 sessions.** In nine sessions they took none. When they did take one, it was mostly among their last steps ([Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf)).
- **Twelve suggestions aren't twelve ideas.** We rebuilt the search from the papers. The six maps that are picked for being different are near twins in part: in more than four cases out of five, two of them differ in at most 4 of 64 tiles ([our model](#six-suggestions-that-look-alike)).
- **A plainer way does better at that.** Change the sketch 110 times at random, throw away what doesn't work, and pick six that lie far apart from each other. They end up nearly four times as far apart as the search's six, and hardly further from the sketch ([our model](#six-suggestions-that-look-alike)).
- **Nobody has tested that with people.** The later work on learning a designer's taste was tried on programs and on old recordings, "not yet tested with human designers" ([Liapis et al., 2014](https://antoniosliapis.com/papers/designer_modeling_for_sentient_sketchbook.pdf)).

**Terms.** A *sketch* is the small map that a person draws. A *base* is where a player starts, and a *resource* is something worth collecting. A *chokepoint* is a narrow place. A *genetic algorithm* breeds candidates: it takes good ones, mixes them, changes a few parts, and repeats that for some *generations*. *Mixing* means that a child gets a stretch of tiles from one parent and the rest from the other. *Novelty search* is a genetic algorithm that rewards being different in place of being good. An *archive* is its list of earlier finds. Tools in which person and program both make decisions are called *mixed-initiative*.

**A note on evidence.** Nearly everything here comes from the makers: papers from 2012 to 2021, Liapis's thesis of 2014 and the tool's website (Developer). The code isn't public in any source that we could read, and we didn't run the program that can be downloaded. Numbers marked as ours come from a search that we rebuilt from the papers, and from pictures in the papers that we read tile by tile (Analysis). The section [Do people use them?](#do-people-use-them) has what was measured on people. All else was measured on maps.

Related pages: [Tanagra](../tanagra/README.md) fills in what a person leaves open, so that the level can be finished. [Ropossum](../ropossum/README.md) breeds the rest of a puzzle around the pieces that a designer keeps. [Baba is Y'all](../baba-is-yall/README.md) lets people and a search improve each other's levels. In [Picbreeder](../picbreeder/README.md) and [Galactic Arms Race](../galactic-arms-race/README.md) people's choices do the breeding. [Sonancia](../sonancia/README.md) is another search with Liapis and Yannakakis among its authors. For strategy maps that games make for themselves see [OpenRA](../openra/README.md), [0 A.D.](../0-ad/README.md) and [Age of Empires](../age-of-empires/README.md). The method behind the suggestions is explained in [search-based generation](../../general/search-based.md).

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Antonios Liapis, Georgios N. Yannakakis and Julian Togelius, IT University of Copenhagen and University of Malta. First papers in 2013, a thesis in 2014, extensions until 2015 (Developer) | [Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf), [list of publications](https://antoniosliapis.com/publications.php) |
| Generates | Coarse maps for strategy games, as suggestions, and a finished map from the coarse one ([Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers): game space) (Developer) | [Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf) |
| Made by people | The sketch, the choice of a suggestion, and the six measures, which the authors wrote (Developer) | [Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf), [Map sketches, 2013](https://antoniosliapis.com/papers/generating_map_sketches_for_strategy_games.pdf) |
| When | While a person is drawing (Developer) | [Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf) |
| Seed | We found none named | [Liapis, 2014](https://antoniosliapis.com/papers/searching_for_sentient_design_tools_for_game_development.pdf) |
| Approach | [Search-based](../../general/search-based.md): seven short genetic algorithms side by side. The finished map comes from [cellular automata](../../general/cellular-automata.md) and chance (Developer) | [Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf) |
| Open to the public | A Java program of the 2013 version can be downloaded. The page names no licence and offers no source code (Observed, December 2026) | [download page](https://www.sentientsketchbook.com/download.php) |

## Adopted references

- `7` [Sentient Sketchbook: Computer-Aided Game Level Authoring](https://antoniosliapis.com/papers/sentient_sketchbook.pdf) (Antonios Liapis, Georgios N. Yannakakis and Julian Togelius, Foundations of Digital Games 2013; Developer): eight pages with the tool, the suggestions and the study with five people. **Start here.**
- `7` [Towards a Generic Method of Evaluating Game Levels](https://antoniosliapis.com/papers/towards_a_generic_method_of_evaluating_game_levels.pdf) (Liapis, Yannakakis and Togelius, AIIDE 2013; Developer): the measures as formulas that also fit dungeons and shooters.
- `7` [Mixed-Initiative Co-Creativity](https://antoniosliapis.com/papers/mixed_initiative_co-creativity.pdf) (Georgios N. Yannakakis, Antonios Liapis and Constantine Alexopoulos, Foundations of Digital Games 2014; Developer): seven sessions shown step by step, and which steps other designers saw as turning points.
- `7` [Designer Modeling for Sentient Sketchbook](https://antoniosliapis.com/papers/designer_modeling_for_sentient_sketchbook.pdf) (Liapis, Yannakakis and Togelius, IEEE CIG 2014; Developer): why suggestions weren't taken, and three ways to fit them to a person.
- `6` [Generating Map Sketches for Strategy Games](https://antoniosliapis.com/papers/generating_map_sketches_for_strategy_games.pdf) (Liapis, Yannakakis and Togelius, EvoApplications 2013; Developer): the first version, with the six measures and what goes wrong when only one of them counts.
- `6` [Searching for Good and Diverse Game Levels](https://antoniosliapis.com/papers/searching_for_good_and_diverse_game_levels.pdf) (Mike Preuss, Antonios Liapis and Julian Togelius, IEEE CIG 2014; Developer): other ways to get six maps that are good and unlike each other.
- `6` [Constrained Novelty Search: A Study on Game Content Generation](https://antoniosliapis.com/papers/constrained_novelty_search.pdf) (Liapis, Yannakakis and Togelius, *Evolutionary Computation*, 2015; Developer): the search for difference on its own, with every setting varied.
- `5` [Searching for Sentient Design Tools for Game Development](https://antoniosliapis.com/papers/searching_for_sentient_design_tools_for_game_development.pdf) (Antonios Liapis, doctoral thesis, IT University of Copenhagen, 2014; Developer): the whole story. Chapter 5 is the tool, chapter 6 the study, chapter 11 a frank list of limits.

## How it works

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Draw a sketch.** The person paints tiles on a small square: free ground, blocked ground, bases and resources. In the study it had 8, 12 or 16 tiles on each side | A coarse map in place of the real one | Developer | [Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf) |
| 2 | **Test it.** Every base and every resource must be reachable from every other. If not, the six marks show "N/A". If only resources are missing or cut off, the four other marks stay | [Playability as a condition](../../general/search-based.md#SBS-5) | Developer | [Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf) |
| 3 | **Mark it.** Six numbers from 0 to 100% are worked out again after every change. Other views show paths, narrow places, safe areas and ground that no shortest path uses | [Tests while designing](../../general/taxonomy.md#TAX-60) | Developer | [Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf), [Yannakakis et al., 2014](https://antoniosliapis.com/papers/mixed_initiative_co-creativity.pdf) |
| 4 | **Breed suggestions.** Seven searches start from changed copies of the sketch. Six of them each raise one mark. The seventh looks for maps that differ from each other | [Search with two populations](../../general/search-based.md) | Developer | [Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf) |
| 5 | **Repair.** If a child has too many or too few bases or resources, some are taken away or added at random places. If something can't be reached, "there is no straightforward way of repairing the map". Such children live in a population of their own, which is bred towards being connected | Repair what is easy, breed the rest | Developer | [Liapis, 2014, section 5.5](https://antoniosliapis.com/papers/searching_for_sentient_design_tools_for_game_development.pdf) |
| 6 | **Show up to twelve.** The best map of each of the first six searches, and the six most different ones of the seventh. Maps equal to the sketch or to each other are left out | A gallery of small pictures | Developer | [Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf) |
| 7 | **Compare.** If a person selects a suggestion, its marks appear beside those of the sketch | A preview of what would change | Developer | [Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf) |
| 8 | **Take it, or go on.** A suggestion replaces the whole sketch. There is no way to take a part of it | All or nothing | Developer (the last sentence is our reading) | [Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf) |
| 9 | **Finish the map.** Chance and a cellular automaton turn the sketch into a detailed map that looks grown | [Cellular automata](../../general/cellular-automata.md) | Developer | [Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf) |

**Why so coarse?** An earlier tool of the same authors had maps of 64 by 64 tiles. Five game developers drew one each, and then chose five times among maps bred from it. In the end "all five designers selected the original hand-crafted map". The authors' reading: whoever has finished a map has made up their mind. So the next tool should ask for less work at the start, and give advice while the map is still growing ([Liapis et al., 2012](https://antoniosliapis.com/papers/limitations_of_choice-based_interactive_evolution_for_game_level_design.pdf)). That is Sentient Sketchbook.

**What does the finished map keep?** The narrow places and the paths, the authors say ([Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf)). One sketch can become four maps. Two are landscapes. In the third blocked ground turns into water and the narrow places into bridges. In the fourth, a dungeon, open parts become rooms and the narrow places corridors ([Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf)). How the program makes sure of this isn't told in detail in any source that we could read.

## What the six numbers count

All six rest on one idea. A place is *safe* for a base if that base is much closer than any other. Take the way to the nearest enemy base, subtract the way to one's own, and divide by the sum of both. On the middle line that gives 0. Beside one's own base it comes close to 1. A tile counts as safe above 0.35 ([Map sketches, 2013](https://antoniosliapis.com/papers/generating_map_sketches_for_strategy_games.pdf)). By our sum the enemy's way must then be a little more than twice as long.

| Measure | What it counts | Meant for | Source |
| --- | --- | --- | --- |
| Resource safety | How safe each resource is for the base it is safest for, on average | High for slow, defensive play. Low if resources are contested | [Map sketches, 2013](https://antoniosliapis.com/papers/generating_map_sketches_for_strategy_games.pdf) |
| Safe area | The share of the open tiles that are safe for one of the bases | High for slow, defensive play | [Map sketches, 2013](https://antoniosliapis.com/papers/generating_map_sketches_for_strategy_games.pdf) |
| Exploration | Water poured in at one base spreads over the open tiles until it reaches another. The share of tiles that got wet, averaged over all pairs | High if bases are hard to find | [Map sketches, 2013](https://antoniosliapis.com/papers/generating_map_sketches_for_strategy_games.pdf) |
| Balance of resource safety | 100% if every base has equally safe resources | Fair starts | [Map sketches, 2013](https://antoniosliapis.com/papers/generating_map_sketches_for_strategy_games.pdf) |
| Balance of safe area | 100% if every base has as many safe tiles as the others. Differences count as a share of the larger one | Fair starts | [Map sketches, 2013](https://antoniosliapis.com/papers/generating_map_sketches_for_strategy_games.pdf) |
| Balance of exploration | 100% if all bases are equally hard to find | Fair starts | [Map sketches, 2013](https://antoniosliapis.com/papers/generating_map_sketches_for_strategy_games.pdf) |

The ideas come from a book of patterns in game design by Björk and Holopainen. The measure of safety resembles one from earlier work on StarCraft maps ([Map sketches, 2013](https://antoniosliapis.com/papers/generating_map_sketches_for_strategy_games.pdf)). The limit of 0.35 was chosen "as it amounts to a good ratio of contested areas in most maps" ([Map sketches, 2013](https://antoniosliapis.com/papers/generating_map_sketches_for_strategy_games.pdf)). The same formulas fit other games if the tiles get other names, such as monsters and treasures in a dungeon, or weapons in a shooter. For a platformer the ways would need a direction, because one can jump down where one can't climb up ([Liapis et al., AIIDE 2013](https://antoniosliapis.com/papers/towards_a_generic_method_of_evaluating_game_levels.pdf)).

**One mark alone makes bad maps.** Bred for even exploration, the best maps often have their bases side by side. Bred for all three balances they do so too, and "such maps are not generally playable in a strategy game" ([Map sketches, 2013](https://antoniosliapis.com/papers/generating_map_sketches_for_strategy_games.pdf)). The authors also name what the marks miss. No player explores like water. And the measure of safety "underestimates the impact of chokepoints" ([Map sketches, 2013](https://antoniosliapis.com/papers/generating_map_sketches_for_strategy_games.pdf)). With more than two bases it has another gap, because a contested tile may still be far from the third ([Liapis et al., AIIDE 2013](https://antoniosliapis.com/papers/towards_a_generic_method_of_evaluating_game_levels.pdf)).

### What the numbers notice

A designer would notice a base with a single door, a resource that has moved, or a map turned upside down. Do the numbers? We rebuilt the six measures. For four sketches that can be seen with their marks in the papers, 15 of 16 marks for safety, area and their balances agree to the percent ([our model](#how-our-numbers-were-made)). Then we changed small maps of 8 by 8 tiles and two bases:

| Change | Average change of a mark | Marks that move by 5 points or more, of six | Source |
| --- | --- | --- | --- |
| Walls beside one base until it has a single door (two tiles on average) | 19.7 points | 4.1 | [our model](#how-our-numbers-were-made) |
| As many walls in other places | 4.1 points | 1.5 | [our model](#how-our-numbers-were-made) |
| One resource moved by one tile | 0.6 points | 0.03 | [our model](#how-our-numbers-were-made) |
| The whole map turned by half a turn | 0 | 0 | [our model](#how-our-numbers-were-made) |

We had expected the numbers to miss the door. They see it at once, but as a weakness. The walled base loses nearly half of its safe tiles, 7.0 in place of 12.8, because every way out of it gets longer. The other base gains, 17.9 in place of 12.8 ([our model](#how-our-numbers-were-made)). A player who has one door to guard may see it the other way round (our remark). So a high mark doesn't mean what a person would mean by "safe".

The opposite also happens. These two maps differ in 33 of 64 tiles, about as many as two maps that have nothing to do with each other. Their six marks are the same to within one point (`B` base, `r` resource, `#` blocked):

```text
r.#..#..        .#..r.#.
..#.....        ...#.#.r
.rrB..#.        B....r#.
r#....r.        .......r
..r##...        #.###.B#
....#...        ...r.#..
.#..B..#        ......r.
..#....#        .#......
34 54 78 66 65 81    34 54 79 66 65 81
```

Six numbers are a summary, not a likeness. This is why difference has to be measured on the tiles or on what the eye sees, if a person is to see it (our conclusion from [our model](#how-our-numbers-were-made)).

## Where the suggestions come from

| Question | Answer | Source |
| --- | --- | --- |
| How large is a search? | 10 maps in 10 generations, begun with changed copies of the sketch (Developer) | [Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf) |
| What does a change do? | It alters 5 to 20% of the tiles. A tile swaps places with a neighbour, or free ground becomes blocked and the other way round. A child of two parents is changed with a chance of only 1% (Developer) | [Liapis, 2014](https://antoniosliapis.com/papers/searching_for_sentient_design_tools_for_game_development.pdf) |
| When are they made anew? | While the person is editing, from the map as it is now (Developer) | [Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf) |
| How fast? | No measured time is given. On large maps it took so long that people "often had made further changes or additions" before the suggestions came (Developer) | [Liapis, 2014, chapter 11](https://antoniosliapis.com/papers/searching_for_sentient_design_tools_for_game_development.pdf) |
| What does "different" mean? | The share of tiles that aren't the same, averaged over the 20 most similar maps in the population and in an archive. The archive takes the five most unusual maps of each generation, and is emptied for each new search (Developer) | [Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf) |
| What happens after a suggestion is taken? | It becomes the sketch, and new suggestions grow from it (Developer) | [Liapis et al., 2014](https://antoniosliapis.com/papers/designer_modeling_for_sentient_sketchbook.pdf) |

The two populations pay off on large maps. In a test with 16 by 16 tiles and eight bases, a plain genetic algorithm found a map that works in 1 of 20 runs. With a second population for the broken ones it was 20 of 20, after 11 generations on average ([Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf)). That is later than the tenth generation, where the tool stops. But the test began with random maps, and the tool begins with a drawing (our remark).

These tests had 100 maps and 100 generations, ten times as many of both. The authors say so themselves ([Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf)). Two years later they found small populations of 20 or 50 "quite detrimental for most methods" ([Liapis et al., 2015](https://antoniosliapis.com/papers/constrained_novelty_search.pdf)). We found no test of the search in the size that people met. So we made one.

### Six suggestions that look alike

We rebuilt the seventh search from the papers and gave it 4,000 small sketches with two bases. Then we made six suggestions in other ways. All of them use only what the tool knows at that moment: the sketch, its own way of changing it, and a count of the tiles that differ. The distances are tiles out of 64.

| Way to get six suggestions | Maps tried | From the sketch | To the most similar of the others | Source |
| --- | --- | --- | --- | --- |
| Six changed copies of the sketch, no search | 7 | 6.4 | 8.5 | [our model](#how-our-numbers-were-made) |
| **The search as published**, 10 maps and 10 generations (5.5 suggestions on average) | 93 | 10.6 | **4.8** | [our model](#how-our-numbers-were-made) |
| The same search, but six picked far apart from all maps that it ever made | 93 | 11.3 | 10.7 | [our model](#how-our-numbers-were-made) |
| Six searches, the winner of each | 560 | 11.3 | 15.2 | [our model](#how-our-numbers-were-made) |
| 110 changed copies, six picked far apart, the sketch counted as one of the chosen | 110 | 12.4 | 16.9 | [our model](#how-our-numbers-were-made) |
| **The same copies, but the sketch isn't counted** | 110 | 11.6 | **18.2** | [our model](#how-our-numbers-were-made) |
| Six copies with a quarter of the tiles changed, no picking | 8 | 12.4 | 16.8 | [our model](#how-our-numbers-were-made) |
| 110 copies, the sketch not counted, and each change also made on the opposite side | 110 | 13.3 | 19.8 | [our model](#how-our-numbers-were-made) |
| The search without mixing, every child changed (4.1 suggestions) | 91 | 30.4 | 17.9 | [our model](#how-our-numbers-were-made) |
| Six maps that have nothing to do with the sketch | – | 30.9 | 27.6 | [our model](#how-our-numbers-were-made) |

*Picked far apart* means: take the map that differs most from the sketch, then always the one whose nearest neighbour among those already chosen is furthest away. We first counted the sketch among the chosen. A paper of 1997 on choosing light for computer graphics filled its galleries in the same way ([Marks et al., 1997](https://www.merl.com/publications/docs/TR97-14.pdf)).

**Leave the sketch out of the picking.** That small change matters, as we found while building the [demo](../../demos/six-cakes-that-look-the-same.html). Two copies that are made independently lie nearly as far from each other as both together lie from the sketch. So the sketch is almost always the nearest, in 99.9% of all looks, and the picking takes nothing but the six largest changes. Six copies with a quarter of the tiles changed do the same after eight tries. Without the sketch the picking works: the six lie further apart, and nearer to the sketch ([our model](#how-our-numbers-were-made)).

**This contradicts what we expected.** A search that rewards being different should give maps that differ. It does move away from the sketch. But with ten maps the six get more alike with every generation:

| Generations | From the sketch | To the most similar of the others | The same, parents drawn at random | Source |
| --- | --- | --- | --- | --- |
| 0 | 7.7 | 11.2 | 11.2 | [our model](#how-our-numbers-were-made) |
| 1 | 8.2 | 7.9 | 7.8 | [our model](#how-our-numbers-were-made) |
| 5 | 9.4 | 5.9 | 4.2 | [our model](#how-our-numbers-were-made) |
| 10 (the tool) | 10.6 | 4.8 | 2.9 | [our model](#how-our-numbers-were-made) |
| 40 | 15.7 | 3.0 | 2.4 | [our model](#how-our-numbers-were-made) |

After 40 generations fewer than four different maps are left to show ([our model](#how-our-numbers-were-made)). The last column shows the cause. Mixing brings in nothing new, but by itself it loses nothing either: if every map became a parent exactly once, the ten would stay as different as they were. The loss comes from the lot. Some maps have many children and others none, and what dies out doesn't come back. In the [demo](../../demos/six-cakes-that-look-the-same.html) only about five of the ten first maps have any changes left after ten generations, and three of them hold 84% of all. Rewarding difference slows this down and can't stop it. With 100 maps in place of 10 the loss is gone: 18.3 tiles, nearly as good as a crowd of the same size, which reaches 19.2. But these six also lie 17 tiles from the sketch in place of 11 ([our model](#how-our-numbers-were-made)). So the tests with 100 maps were no guide to a tool with 10.

The demo below shows both with cakes: how the search breeds near twins, and how to pick six that differ. You can draw the cake yourself.

<div class="demo" data-demo="six-cakes-that-look-the-same" data-step="6" data-steps="2-6" markdown>

[Interactive demo: Six cakes that look the same, steps 2 to 6](../../demos/six-cakes-that-look-the-same.html#step=6&steps=2-6)

</div>

**The authors had a hint of it.** In 2014 they looked for six maps that are good and unlike each other, with 20,000 maps tried in each run. "To our surprise" two searches that keep starting afresh in new places beat novelty search at being different. Even maps drawn at random gave "very high diversity values", though poor marks. The six were picked by grouping the finds and taking one from each group. For a tool that must answer within seconds the authors still thought that novelty search "might therefore still be the better alternative" ([Preuss et al., 2014](https://antoniosliapis.com/papers/searching_for_good_and_diverse_game_levels.pdf)). In our model a plain crowd is better still. Its copies know nothing of each other, so nothing that one of them has is lost.

**A picture of the real tool looks the same.** A screenshot in the paper of 2013 shows a sketch of 8 by 8 tiles with all twelve suggestions. By our reading the last six, which are the different ones, lie 16 tiles from the sketch on average, and 4.7 from the most similar of the others. Three of the six have a neighbour that differs in two tiles ([Liapis et al., 2013, figure 1](https://antoniosliapis.com/papers/sentient_sketchbook.pdf), read tile by tile). One picture proves little, but it fits. In three later screenshots with nine or ten suggestions the two most alike differ in 4 to 8 tiles ([Preuss et al., 2014, figure 1](https://antoniosliapis.com/papers/searching_for_good_and_diverse_game_levels.pdf), [Liapis et al., 2014, figure 1](https://antoniosliapis.com/papers/designer_modeling_for_sentient_sketchbook.pdf), [Yannakakis et al., 2014, figure 1](https://antoniosliapis.com/papers/mixed_initiative_co-creativity.pdf), read in the same way).

**Does it depend on our guesses?** We changed one setting at a time: the way parents are drawn, both published kinds of change, the chance and the size of a change, the archive, the free pass for the best map, the places for broken maps, the number of walls and resources, sketches without symmetry, six maps that people drew in the study, and maps of 12 by 12 and 16 by 16 tiles. The crowd kept its six further apart in every case but one, although the sketch was still counted there. If every mixed child is changed as well, the search reaches about 20 tiles. But then its maps are 30 tiles away from the sketch, as far as maps that have nothing to do with it ([our model](#how-our-numbers-were-made)).

**For the marks, too, a search this short adds little.** We compared the first six searches with one crowd that serves all six marks:

| Way | Maps tried | Resource safety | Safe area | Exploration | From the sketch | Source |
| --- | --- | --- | --- | --- | --- | --- |
| The sketch itself | – | 36 | 49 | 78 | 0 | [our model](#how-our-numbers-were-made) |
| Six searches as published, one for each mark | 560 | 51 | 70 | 87 | about 8 tiles | [our model](#how-our-numbers-were-made) |
| One crowd of 110 changed copies, the best for each mark | 110 | 52 | 75 | 90 | about 8 tiles | [our model](#how-our-numbers-were-made) |
| Six climbs of 110 steps, a change kept if the mark doesn't fall | 660 | 69 | 89 | 97 | 25 to 32 tiles | [our model](#how-our-numbers-were-made) |

The crowd tries a fifth as many maps, and its marks are the same or a little better. Much better marks are to be had, but then the person's map is gone. The three balances aren't in the table because they can't rise. A sketch that looks the same after half a turn has 100% in all three. So for such a drawing three of the twelve places can't show anything better. The authors saw this in the study: suggestions for balance were seldom taken, probably because people's symmetric maps were already "optimal in most balance dimensions" ([Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf)).

What would we do? Make one crowd, take the best map for each mark that can still rise, and fill the other places with maps that lie far apart from each other, without counting the sketch. For a symmetric sketch make each change on both sides, as the authors proposed in 2014 ([Liapis et al., 2014](https://antoniosliapis.com/papers/designer_modeling_for_sentient_sketchbook.pdf)). Whether people would take such suggestions more often, our model can't say. It counts tiles, and a person sees a map.

The next steps of the demo turn to the eye: a cake moved by one dot differs in 26 of its 64 dots and looks the same. Then you can pick six yourself, and compare ten ways.

<div class="demo" data-demo="six-cakes-that-look-the-same" data-step="8" data-steps="7-10" markdown>

[Interactive demo: Six cakes that look the same, steps 7 to 10](../../demos/six-cakes-that-look-the-same.html#step=8&steps=7-10)

</div>

## Do people use them?

**Measured on people.** We found one study of the tool itself. Five people took part: independent developers, programmers and level designers ([Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf)). They were acquaintances of the authors, got the tool by e-mail and used it for about a week as they liked ([Yannakakis et al., 2014](https://antoniosliapis.com/papers/mixed_initiative_co-creativity.pdf)).

| What was counted | Result | Source |
| --- | --- | --- |
| Sessions, each from an empty map to a finished one | 24, at least four for each person | [Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf) |
| Actions in a session | 13 to 168, 58 on average | [Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf) |
| Suggestions taken | 22, so about one in 63 actions (our division) | [Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf) |
| Sessions with none, with one, with four | 9, 12 and 2. The last session must have had two (our sum) | [Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf) |
| When | In 3 sessions early, as a first draft. In 10 among the last steps, to break up a pattern or to raise a mark | [Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf) |
| Which kind | 16 bred for a mark, most often exploration (5), and 6 bred for being different | [Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf) |
| How much a taken suggestion changed | 8 to 50% of the tiles, and a quarter in the middle case. Only the ten that can be seen in figures (our reading) | [Liapis et al., 2013, figure 7](https://antoniosliapis.com/papers/sentient_sketchbook.pdf), [Yannakakis et al., 2014, figure 3](https://antoniosliapis.com/papers/mixed_initiative_co-creativity.pdf) |

People gave four reasons for leaving suggestions alone ([Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf)):

- They had a map in mind already. One wanted to "re-create the map from the first Warlords game" ([Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf)).
- A suggestion had more or fewer bases than the sketch, so it was for another number of players ([Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf)).
- It looked untidy: "when I do something very symmetrical, it feels like the generator just does a more messy version of the same map" ([Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf)).
- It came from nowhere. The suggestions were interesting, one said, "but it was not entirely clear how they related to what I was doing" ([Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf)).

The third complaint can be counted. In a symmetric sketch every tile matches its opposite. After one change 82% still do, and after the search 72% ([our model](#how-our-numbers-were-made)).

One person warmed to the suggestions: "the tool starts pushing you to places you didn’t really consider". Others asked for faster suggestions on large maps, and to be "able to lock some features" ([Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf)). The different views of the map were liked most. The authors conclude that the knowledge of these people was enough for good maps, and that suggestions "were thus often overlooked". Next time they would ask beginners ([Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf)). We found no such study with this tool.

**Rare, but remembered.** For the seven sessions on small maps the authors asked the same people which steps in the others' work were turning points. Of 134 steps 28 were named by at least two people. Four of the six suggestions taken were among them. The authors add that a suggestion is easy to spot, and that "the lack of a control experiment" is an obvious criticism ([Yannakakis et al., 2014](https://antoniosliapis.com/papers/mixed_initiative_co-creativity.pdf)). Many tiles change at once when one takes a suggestion, so this may show that the step is large, not that it is good (our remark).

### Learning what somebody likes

Against a plan in somebody's head no suggestion helps, the authors write in 2014, and the number of bases is easy to fix. For the two other reasons they built models of the person ([Liapis et al., 2014](https://antoniosliapis.com/papers/designer_modeling_for_sentient_sketchbook.pdf)):

| Model | Learns from | What it changes | Tested on | Source |
| --- | --- | --- | --- | --- |
| Style: which marks somebody likes | Each suggestion taken, compared with those left lying. It is remembered | The mixture of marks that the search raises, also downwards | Three programs that pick by a simple rule, 50 runs each. It works if they like high marks. If one likes low resource safety, a start with equal weights learns that very slowly | [Liapis et al., 2014](https://antoniosliapis.com/papers/designer_modeling_for_sentient_sketchbook.pdf) |
| Process: what somebody is doing now | The last edit, compared with the map before. Nothing is remembered | The same mixture, afresh after each edit | Three of the 24 recorded sessions. The mixture often jumps from one edit to the next | [Liapis et al., 2014](https://antoniosliapis.com/papers/designer_modeling_for_sentient_sketchbook.pdf) |
| Goal: which symmetry somebody is after | The sketch, compared with eight mirrored and turned versions | Suggestions change one half and copy it to the other, if the likeness is above 0.75 | The same three sessions. In two of them it would have found a symmetry well before the end. The third had none | [Liapis et al., 2014](https://antoniosliapis.com/papers/designer_modeling_for_sentient_sketchbook.pdf) |

The authors name the weak spot of the first model. It learns only when somebody takes a suggestion, "which may be problematic if those suggestions are not appealing in the first place" ([Liapis et al., 2014](https://antoniosliapis.com/papers/designer_modeling_for_sentient_sketchbook.pdf)). The study gives the size of it: 22 suggestions taken by five people, four or five for each (our division from [Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf)).

Others ran into this later. The [Evolutionary Dungeon Designer](../evolutionary-dungeon-designer/README.md), a tool by Alberto Alvarez and others that also learns from suggestions taken, was tried with 15 students of game design (reported in 2020). They made 105 rooms and took 43 suggestions, mostly when the dungeon was almost done. That was too little "to be able to draw accurate conclusions from the study" ([Alvarez and Font, 2020](https://arxiv.org/abs/2003.03268)). The model of process learns from every edit, so it wouldn't starve (our remark). Whether it learns the right thing hasn't been tried with people in any source that we could read.

## What came of it

| Version or relative | What changed in generation | Source |
| --- | --- | --- |
| 2012, before the sketch | Maps of 64 by 64 tiles. The person picks a favourite in each round, and a preference model breeds on (Developer) | [Liapis et al., 2012](https://antoniosliapis.com/papers/limitations_of_choice-based_interactive_evolution_for_game_level_design.pdf) |
| Early 2013 | Sketches and six measures. The person asks for a map that is good at one or more of them (Developer) | [Map sketches, 2013](https://antoniosliapis.com/papers/generating_map_sketches_for_strategy_games.pdf) |
| 2013, as described here | Suggestions that nobody has to ask for, and the search for difference. The version for download is this one, with a richer view of the finished map (Developer) | [Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf), [download page](https://www.sentientsketchbook.com/download.php) |
| 2014 | Three models of the designer, tried without people (Developer) | [Liapis et al., 2014](https://antoniosliapis.com/papers/designer_modeling_for_sentient_sketchbook.pdf) |
| 2015, sketch by sketch | A coarse sketch, then a finer one bred inside it, for maps in the style of Endless Legend, a small dungeon game and a shooter with two floors (Developer) | [Liapis and Yannakakis, 2015](https://antoniosliapis.com/papers/refining_the_paradigm_of_sketching_in_ai-based_level_design.pdf) |
| 2015, on the web | A service that takes a description of tiles, conditions and measures, and sends maps back (Developer). The page is still there. The address that it calls no longer exists (Observed, December 2026) | [Liapis, 2015](https://antoniosliapis.com/papers/map_sketch_generation_as_a_service.pdf), [examples page](https://www.sentientsketchbook.com/webservice/examples.html) |
| 2017, 3Buddy | A tool for the dungeon game Legend of Grimrock 2 that builds on this work. With three sliders the person sets how new the suggestions should be, how close to given goals, and how close to the present draft (Developer of another tool) | [Lucas and Martinho, 2017](https://computationalcreativity.net/iccc2017/ICCC_17_accepted_submissions/ICCC-17_paper_12.pdf) |
| 2020, [Evolutionary Dungeon Designer](../evolutionary-dungeon-designer/README.md) | Areas of a room can be locked, and the person chooses in which ways suggestions should differ (Developer of another tool) | [Alvarez and Font, 2020](https://arxiv.org/abs/2003.03268) |
| 2021, SuSketch | Liapis again, with Panagiotis Migkotzidis: a trained network foretells how a match on a shooter level would go. Suggestions leave the walls alone and change only power-ups and classes (Developer) | [Migkotzidis and Liapis, 2021](https://antoniosliapis.com/papers/susketch_surrogate_models_of_gameplay_as_a_design_assistant.pdf) |

In a test of SuSketch 16 people took 5.1 suggestions in a session on average. In 9 of 55 sessions they took none, and in one 44 ([Migkotzidis and Liapis, 2021](https://antoniosliapis.com/papers/susketch_surrogate_models_of_gameplay_as_a_design_assistant.pdf)). That looks like far more than in 2013. But two of the three guided tasks told people to use suggestions, so the numbers can't be compared (our reading of the same paper). Its authors found that the predictions and suggestions were used less than the plain parts of the tool ([Migkotzidis and Liapis, 2021](https://antoniosliapis.com/papers/susketch_surrogate_models_of_gameplay_as_a_design_assistant.pdf)).

We found no source that names a published game with a map from Sentient Sketchbook. The nearest thing is a shooter for two with walls that break, by Lasse Astrup Jørgensen, which reads maps in this form ([Liapis, 2014, figure 11.4](https://antoniosliapis.com/papers/searching_for_sentient_design_tools_for_game_development.pdf)).

## Where the accounts differ

| Question | One account | Another account | Source |
| --- | --- | --- | --- |
| Different from what? | From the other maps in the population and the archive. The sketch isn't in the formula (Developer) | "Visually diverse from the user’s sketch" (Developer, 2014). In our model it makes no difference if the sketch is added to the archive | [Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf), [Yannakakis et al., 2014](https://antoniosliapis.com/papers/mixed_initiative_co-creativity.pdf) |
| When were suggestions taken? | In 10 sessions at the end, in 3 at the start (Developer) | "Most design suggestions were selected in the beginning" (Analysis, in a survey by others). The makers' own count speaks against it | [Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf), [Karimi et al., 2018](https://arxiv.org/abs/1807.09886) |
| How many turning points? | 28 of 134 steps. The most generous person named 8.4 in a session, the strictest 1.17 (Developer) | 27, and 8.1 and 1.4 (Developer). The thesis doesn't explain the change | [Yannakakis et al., 2014](https://antoniosliapis.com/papers/mixed_initiative_co-creativity.pdf), [Liapis, 2014](https://antoniosliapis.com/papers/searching_for_sentient_design_tools_for_game_development.pdf) |
| What does a change do? | Free ground may become anything, bases included, and the whole map may be turned (Developer, 2013) | A change moves bases and resources, but never makes or removes one (Developer, 2014) | [Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf), [Liapis, 2014](https://antoniosliapis.com/papers/searching_for_sentient_design_tools_for_game_development.pdf) |
| How is the balance of resource safety worked out? | The printed formula adds up the difference for each resource. With two bases it is then nothing but 100% minus resource safety (our derivation) | Screenshots show both marks high at once, such as 30% and 98%. If one adds up over all resources first, as the web service describes it, three of four screenshots come out right (our reading) | [Map sketches, 2013](https://antoniosliapis.com/papers/generating_map_sketches_for_strategy_games.pdf), [Preuss et al., 2014, figure 1](https://antoniosliapis.com/papers/searching_for_good_and_diverse_game_levels.pdf), [web service, documentation](https://www.sentientsketchbook.com/webservice_documentation.php) |

The last row matters to anybody who rebuilds the tool. We use the version that fits the screenshots.

## What the sources don't say

In what we could read, nobody says how many seconds a suggestion took, how long a session lasted, how the finished map is made to keep its paths, under which licence the program stands, or whether the models of the designer were ever tried with people. Nobody compares the suggestions with random changes of the sketch in front of people. For another tool that has been done: Sean Walton and two colleagues gave some people evolved suggestions and others random ones. Those with the evolved ones changed them far more ([Walton, Rahat and Stovold, 2021](https://arxiv.org/abs/2005.07478)). The page on [Tanagra](../tanagra/README.md#did-it-help-anybody) puts such studies side by side.

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Ask for a coarse sketch, and begin to help while it is still growing. Somebody who has finished a map won't swap it for another | [`TAX-60`](../../general/taxonomy.md#TAX-60) | [Liapis et al., 2012](https://antoniosliapis.com/papers/limitations_of_choice-based_interactive_evolution_for_game_level_design.pdf), [Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf) |
| Suggestions beside the drawing cost little, but don't count on their being used. Measure how often people take one, when, and how much they change it | [`TAX-25`](../../general/taxonomy.md#TAX-25), [`TAX-95`](../../general/taxonomy.md#TAX-95) | [Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf), [Alvarez and Font, 2020](https://arxiv.org/abs/2003.03268) |
| Test the search in the size that people will meet. A result for 100 maps and 100 generations says little about 10 and 10 | [`TAX-7`](../../general/taxonomy.md#TAX-7), [`SBS-9`](../../general/search-based.md#SBS-9) | [Liapis et al., 2015](https://antoniosliapis.com/papers/constrained_novelty_search.pdf), [our model](#six-suggestions-that-look-alike) |
| If you show several suggestions at once, make many, and pick a set that lies far apart. The top of one short search is a row of near twins | [`SBS-39`](../../general/search-based.md#SBS-39), [`SBS-12`](../../general/search-based.md#SBS-12) | [Marks et al., 1997](https://www.merl.com/publications/docs/TR97-14.pdf), [Preuss et al., 2014](https://antoniosliapis.com/papers/searching_for_good_and_diverse_game_levels.pdf), [our model](#six-suggestions-that-look-alike) |
| Let people lock what they like, and keep the lock out of the search's reach | [`TAX-61`](../../general/taxonomy.md#TAX-61), [`SBS-30`](../../general/search-based.md#SBS-30) | [Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf), [Alvarez and Font, 2020](https://arxiv.org/abs/2003.03268) |
| Look for the sketch's symmetry, and keep it in the suggestions. People in the study asked for tidier suggestions | [`DUNG-46`](../../specific/dungeons/README.md#DUNG-46), [`PUZZ-36`](../../specific/puzzles/README.md#PUZZ-36) | [Liapis et al., 2013](https://antoniosliapis.com/papers/sentient_sketchbook.pdf), [Liapis et al., 2014](https://antoniosliapis.com/papers/designer_modeling_for_sentient_sketchbook.pdf) |
| Before you trust a mark, change one thing that a player would notice and look which way it moves | [`SBS-1`](../../general/search-based.md#SBS-1) | [Map sketches, 2013](https://antoniosliapis.com/papers/generating_map_sketches_for_strategy_games.pdf), [our model](#what-the-numbers-notice) |
| If a tool should learn somebody's taste, let it learn from every edit too. Suggestions taken are few | [`SBS-37`](../../general/search-based.md#SBS-37) | [Liapis et al., 2014](https://antoniosliapis.com/papers/designer_modeling_for_sentient_sketchbook.pdf), [Alvarez and Font, 2020](https://arxiv.org/abs/2003.03268) |

## How our numbers were made

The model is ours, not the tool's. Whatever we had to guess about the search was varied.

**Maps.** 8 by 8 tiles. A base stands on a random tile, and the other on the opposite one, after half a turn. Two straight bars of three blocked tiles, lying or standing, and three resources go to random free places, each with its opposite. So a sketch has 2 bases, 6 resources and 12 blocked tiles. If anything can't be reached in steps up, down, left and right, it is drawn again.

**A change.** Draw a share between 5 and 20%, and take that many of the 64 tiles, at least one. Each of them, with equal chances, either swaps places with a random neighbour, or turns from free to blocked or back. Bases and resources only swap, and stay as they are if they are drawn for turning. If more than 10 resources or 2 bases are left, some turn into free ground, and missing ones (fewer than 4 resources or 2 bases) go to random free tiles.

**The search.** Ten changed copies. In each generation maps that work and maps that don't breed apart. A map that works scores the mean share of differing tiles to its 20 nearest among the working maps and the archive, or to all of them if there are fewer. A broken one scores one minus the share of pairs that aren't connected. Parents are drawn in proportion to their score, and the same map may be drawn as both parents of a pair. Two children come from each pair by swapping the stretch between two random cuts, row after row, and each is changed with a chance of 1%. The best map of each kind goes on unchanged. If fewer maps work than don't, each kind gets half of the places. Otherwise each gets as many as before. After ten generations the six working maps with the highest score are shown, without copies of each other or of the sketch.

**The other ways.** The crowds have 110 maps, as many as a search has places in its first population and ten generations. Broken maps are dropped. The first pick is always the map that differs most from the sketch, also where the sketch isn't counted afterwards. For the row of all maps of a search it was counted. Without it, that row gives 9.7 and 12.7 tiles. For changes on both sides the upper half of a changed map is copied to the lower one, turned, and maps with a wrong number of bases or resources are dropped too. The search tries only 93, since the best ones are passed on. *Without mixing* means that every child has one parent and is always changed. Maps that have nothing to do with the sketch are its own tiles, shuffled until everything can be reached. For *parents drawn at random* the parents and the map that goes on unchanged are drawn by lot, and the six that differ most are shown as before. A climb keeps a change if the mark doesn't fall. The table of marks rests on 1,500 sketches, that of generations on 2,000, the changed settings on 400 to 1,000 each, and the search with 100 maps on 400.

**The measures.** The formulas are those of the paper, except for the balance of resource safety, as told [above](#where-the-accounts-differ). A step costs 1, and a slanting step 1.41 if both tiles beside it are free. The papers don't say so, but the distances between bases on the four screenshots fit only this way. For exploration we count the tiles nearer than the other base and half of those just as far, since the order in which the water spreads isn't told. On the screenshots this comes within four points. On random maps our averages lie within 0.03 of the published ones, on a scale from 0 to 1. The doors rest on 20,000 maps in which the chosen base had at least two free neighbours.

**Checks.** A second program, written apart in another language and with other methods for ways, connections and chance, repeated the tables with fewer sketches. Its distances lie within 0.3 tiles of the first program's, and its marks within one point. The rows on leaving the sketch out and on larger changes come from the demo's programs, and a program written before the demo repeated them with 4,000 sketches to within 0.1 tiles. The search itself we could only compare with published tests of 100 maps and 100 generations. For all six marks the best score came within 0.01 of the thesis. The average mark of the population was higher there, by up to 0.15. So the real search was probably somewhat greedier than ours. A greedier one, in our tests, makes the six still more alike.

**What it leaves out.** People, above all. We count tiles, but one tile can close a map, and ten can go unnoticed. Six far maps may look like six strangers. And a tool that shows new suggestions after every stroke gives people many chances to see something else.

## Further reading

- `7` [Mixed-initiative content creation](https://www.pcgbook.com/chapter11.pdf) (Antonios Liapis, Gillian Smith and Noor Shaker, *Procedural Content Generation in Games*, chapter 11, 2016): Sentient Sketchbook next to other tools of its kind.
- `6` [Design Galleries: A General Approach to Setting Parameters for Computer Graphics and Animation](https://www.merl.com/publications/docs/TR97-14.pdf) (Joe Marks and others, SIGGRAPH 1997): try thousands of settings, and show people a set of results that lie far apart.
- `5` [Learning the Designer's Preferences to Drive Evolution](https://arxiv.org/abs/2003.03268) (Alberto Alvarez and Jose Font, 2020): the taste of designers learned while they build a dungeon, with an honest report of a test that gave too little data.
- `5` [SuSketch: Surrogate Models of Gameplay as a Design Assistant](https://antoniosliapis.com/papers/susketch_surrogate_models_of_gameplay_as_a_design_assistant.pdf) (Panagiotis Migkotzidis and Antonios Liapis, *IEEE Transactions on Games*, 2021): suggestions from a trained forecast of the match.
