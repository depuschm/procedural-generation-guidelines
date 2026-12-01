<!-- rule-prefix: DUNG -->
# Dungeons and levels

Scope: dungeons and levels made of rooms, such as roguelike floors, Zelda-like dungeons and room-based platformer levels. They belong to the game space layer of the [Hendrikx pyramid](../../general/taxonomy.md). Open caves carved by noise or cellular automata are covered in [caves](../caves/README.md), and seeds in [randomness](../../general/randomness.md).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

## Adopted references

- `8` [Constructive generation methods for dungeons and levels](https://www.pcgbook.com/chapter03.pdf) (Shaker, Liapis, Togelius, Lopes and Bidarra, *Procedural Content Generation in Games*, chapter 3, 2016): space partitioning, agent-based digging, cellular automata and grammar-based generation, what each one can and can't guarantee, and Spelunky as a worked example. **Start here.**
- `8` [Rooms and Mazes: A Procedural Dungeon Generator](https://journal.stuffwithstuff.com/2014/12/21/rooms-and-mazes/) (Bob Nystrom, 2014): a complete roguelike dungeon generator, explained by its author with interactive demos: random rooms, mazes in the space between them, connectors, a few extra loops and dead-end removal.
- `8` [Dungeon Generation in Binding of Isaac](https://www.boristhebrave.com/2020/09/12/dungeon-generation-in-binding-of-isaac/) (Boris the Brave, 2020): a floor of same-sized rooms grown breadth-first on a small grid, checked and retried, with special rooms on the dead ends. Based on a decompilation and on answers from the game's developers. See the [example page](../../examples/the-binding-of-isaac/README.md).
- `8` [Adventures in level design: generating missions and spaces for action adventure games](https://dl.acm.org/doi/10.1145/1814256.1814257) (Joris Dormans, PCG workshop, 2010): the paper that splits a level into a mission (the tasks the player performs, as a graph) and a space, generated in two steps with different grammars.
- `8` [A Handcrafted Feel: 'Unexplored' Explores Cyclic Dungeon Generation](https://ctrl500.com/tech/handcrafted-feel-dungeon-generation-unexplored-explores-cyclic-dungeon-generation/) (Joris Dormans, 2016): cyclic generation, which starts from a loop of two paths between the entrance and the goal instead of a branching tree, and turns cycles into lock-and-key, shortcut and danger patterns.
- `8` [Building the Level Design of a procedurally generated Metroidvania: a hybrid approach](https://www.gamedeveloper.com/design/building-the-level-design-of-a-procedurally-generated-metroidvania-a-hybrid-approach-) (Sébastien Bénard, Dead Cells, 2017): a hand-made world layout, hand-made room "tiles", a concept graph for each level, and a generator that tries random rooms until one fits the graph.
- `7` [Spelunky Generator Lessons](https://tinysubversions.com/spelunkyGen/) (Darius Kazemi): a modded, working copy of Spelunky that shows how the 4×4 room grid and the solution path are made. [Part 2](https://tinysubversions.com/spelunkyGen2/) covers room templates, probabilistic tiles and obstacle blocks.
- `7` [Dungeon Generation in Enter The Gungeon](https://www.boristhebrave.com/2019/07/28/dungeon-generation-in-enter-the-gungeon/) (Boris the Brave, 2019): hand-made graphs of rooms ("flows") laid out in space with hand-made rooms, studied with a decompiler.
- `7` [EPC2016: Cyclic Dungeon Generation](https://www.youtube.com/watch?v=mA6PacEZX9M) (Joris Dormans, talk, 2016): the ideas behind Unexplored's cyclic generator, in its designer's words.
- `6` [Articles](https://www.roguebasin.com/index.php/Articles) (RogueBasin, community wiki): the index of roguelike map generation articles, including partitioning, diggers, cellular automata and random walks.

## How it works

Most room-based generators work in layers. First they decide the layout: which rooms exist and how they connect, as cells on a grid, leaves of a partition or nodes of a graph. Then they choose each room's shape and contents, often from hand-made templates, and last they add monsters, items and keys. Boris the Brave finds this split between floorplan and details in [Diablo](https://www.boristhebrave.com/2019/07/14/dungeon-generation-in-diablo-1/), [Enter the Gungeon](https://www.boristhebrave.com/2019/07/28/dungeon-generation-in-enter-the-gungeon/) and [The Binding of Isaac](https://www.boristhebrave.com/2020/09/12/dungeon-generation-in-binding-of-isaac/).

The simplest layout is a small grid of same-sized rooms. In The Binding of Isaac, a floor grows outward from the start room, breadth-first. Each room looks at its four neighbours, and a neighbour becomes a room unless it is taken, it would touch more than one room, the room budget is spent, or a coin flip says no. Rooms that add no neighbour become dead ends. The demo below shows this growth with generic shapes.

<div class="demo" data-demo="room-floors" data-step="2" data-steps="2-4" markdown>

[Interactive demo: a floor of rooms grown on a grid, steps 2 to 4](../../demos/room-floors.html#step=2&steps=2-4)

</div>

Growth is random, so the generator checks the result: the right number of rooms, and a boss room that doesn't touch the start. A floor that fails is thrown away and grown again from an empty grid. Because the floor grew outward ring by ring, the last dead end found is one of the rooms farthest from the start, so it gets the boss without any path-finding.

<div class="demo" data-demo="room-floors" data-step="5" data-steps="5-6" markdown>

[Interactive demo: checking the floor and placing the boss room, steps 5 and 6](../../demos/room-floors.html#step=5&steps=5-6)

</div>

[Rogue](../../examples/rogue/README.md) used a grid of cells, not rooms, in 1980: nine cells, three by three, each with one room of random size and place, except up to three cells that are left empty. Corridors join neighbouring cells along a spanning tree, and a few extra links make loops, so the level is connected by construction.

<div class="demo" data-demo="rogue-levels" data-step="5" data-steps="1-6" markdown>

[Interactive demo: Rogue's nine rooms, steps 1 to 6](../../demos/rogue-levels.html#step=5&steps=1-6)

</div>

Other generators build more of the guarantees into the layout itself. [Spelunky](https://tinysubversions.com/spelunkyGen/) first draws a solution path through a 4×4 grid and gives every room on it the exits the path needs. [Unexplored](https://www.boristhebrave.com/2021/04/10/dungeon-generation-in-unexplored/) and [Enter the Gungeon](https://www.boristhebrave.com/2019/07/28/dungeon-generation-in-enter-the-gungeon/) start from a graph of the level and then lay it out in space. [Dead Cells](https://www.gamedeveloper.com/design/building-the-level-design-of-a-procedurally-generated-metroidvania-a-hybrid-approach-) fixes the world layout by hand and fills a graph for each level with hand-made rooms.

<div class="demo" data-demo="spelunky-rooms" data-step="2" data-steps="2-5" markdown>

[Interactive demo: a Spelunky-style room grid, steps 2 to 5](../../demos/spelunky-rooms.html#step=2&steps=2-5)

</div>

<div class="demo" data-demo="gungeon-flows" data-step="6" data-steps="5-9" markdown>

[Interactive demo: a floor from a hand-made flow, steps 5 to 9, composites, trees, loops and assembly](../../demos/gungeon-flows.html#step=6&steps=5-9)

</div>

[Dead Cells](../../examples/dead-cells/README.md) keeps a hand-made graph for each level and fills each node with a hand-made room whose purpose and exits fit. At first it drew random rooms until one fitted; later it looked only at rooms whose exits match, because porting the first version to the Switch proved tricky.

<div class="demo" data-demo="dead-cells-rooms" data-step="4" data-steps="3-6" markdown>

[Interactive demo: rooms that fit a hand-made graph, steps 3 to 6](../../demos/dead-cells-rooms.html#step=4&steps=3-6)

</div>

Rooms and mazes grows the corridors instead of choosing them: it scatters rooms that don't overlap, fills every gap between them with a maze, joins all regions through a spanning tree of doors with a few extra doors for loops, and fills the dead ends back in ([Nystrom, Rooms and Mazes](https://journal.stuffwithstuff.com/2014/12/21/rooms-and-mazes/)).

<div class="demo" data-demo="rooms-and-mazes" data-step="6" data-steps="2-7" markdown>

[Interactive demo: rooms and mazes, steps 2 to 7](../../demos/rooms-and-mazes.html#step=6&steps=2-7)

</div>

[Brogue](../../examples/brogue/README.md) attaches every new room through a door to a wall of what is already there, so the level is connected by construction. Then it looks at each wall with floor on both sides and opens a doorway where the walk between the two sides is long, so the loops appear where they save the most walking.

<div class="demo" data-demo="brogue-levels" data-step="5" data-steps="3-6" markdown>

[Interactive demo: Brogue's rooms and loops, steps 3 to 6](../../demos/brogue-levels.html#step=5&steps=3-6)

</div>

## Techniques

| Technique | What it does | Good for | Source |
| --- | --- | --- | --- |
| Room grid, random growth | Starts from one cell of a coarse grid and adds neighbouring rooms breadth-first, with random chances and neighbour checks, until a room budget is met | Small floors of same-sized rooms with no loops, in the style of Zelda dungeons | [Boris the Brave, Binding of Isaac](https://www.boristhebrave.com/2020/09/12/dungeon-generation-in-binding-of-isaac/) |
| Room grid, solution path | Walks a path from a start room in the top row to an exit in the bottom row, gives rooms on the path guaranteed exits, and fills the other cells with side rooms | Levels that must always be completable, with optional side areas | [Kazemi, Spelunky Generator Lessons](https://tinysubversions.com/spelunkyGen/), [PCG book, chapter 3](https://www.pcgbook.com/chapter03.pdf) |
| Binary space partitioning (BSP) | Splits the map recursively into smaller areas, puts a room in each leaf, then connects sibling areas with corridors up the tree | Rectangular rooms that never overlap, and a structured look | [PCG book, chapter 3](https://www.pcgbook.com/chapter03.pdf), [RogueBasin, Basic BSP Dungeon generation](https://www.roguebasin.com/index.php/Basic_BSP_Dungeon_generation) |
| Agent or drunkard diggers | An agent moves through solid rock and digs corridors and rooms, or a drunkard's walk carves random steps until enough of the map is floor | Organic or chaotic layouts. A single walk is always connected, but rooms may overlap or cluster in one corner | [PCG book, chapter 3](https://www.pcgbook.com/chapter03.pdf), [RogueBasin, Random Walk Cave Generation](https://www.roguebasin.com/index.php/Random_Walk_Cave_Generation), [RogueBasin, Dungeon-Building Algorithm](https://www.roguebasin.com/index.php/Dungeon-Building_Algorithm) |
| Cellular automata | Fills a grid randomly, then smooths it with neighbour-count rules into cave-like areas (see [caves](../caves/README.md)) | Cave levels. Connectivity isn't guaranteed, so disconnected areas must be joined, filled or rejected | [RogueBasin, Cellular Automata Method](https://www.roguebasin.com/index.php/Cellular_Automata_Method_for_Generating_Random_Cave-Like_Levels), [PCG book, chapter 3](https://www.pcgbook.com/chapter03.pdf) |
| Rooms and mazes | Places random rooms that don't overlap, fills the space between them with mazes (a randomized flood fill, such as the growing tree algorithm), connects all regions through randomly chosen connectors (a spanning tree plus a few extra connections for loops), then removes dead ends | Roguelike dungeons with winding corridors, every corridor leading somewhere | [Nystrom, Rooms and Mazes](https://journal.stuffwithstuff.com/2014/12/21/rooms-and-mazes/) |
| Graph first (mission graph to space) | Generates a graph of rooms or tasks, with a graph grammar, cycles or hand-made flows, and then lays it out in space | Lock-and-key puzzles, a required order of tasks, and pacing | [Dormans, missions and spaces](https://dl.acm.org/doi/10.1145/1814256.1814257), [Dormans, cyclic generation](https://ctrl500.com/tech/handcrafted-feel-dungeon-generation-unexplored-explores-cyclic-dungeon-generation/), [Boris the Brave, Enter the Gungeon](https://www.boristhebrave.com/2019/07/28/dungeon-generation-in-enter-the-gungeon/) |
| Templates of hand-made rooms | Fills each cell or node of the layout with a hand-authored room chosen from a pool by its exits, type and difficulty, sometimes with random tiles inside | Rooms of designed quality in a layout that changes every run | [Bénard, Dead Cells](https://www.gamedeveloper.com/design/building-the-level-design-of-a-procedurally-generated-metroidvania-a-hybrid-approach-), [Kazemi, Spelunky Generator Lessons part 2](https://tinysubversions.com/spelunkyGen2/) |

## Key rules

### Completability

- `10` `DUNG-1` **Guarantee that the goal can be reached, by construction or by validation.** Prefer a layout that connects the start to the goal by design, such as a solution path, a spanning tree or a single random walk, and test reachability after generation wherever the technique can't promise it, as with cellular automata. ([Kazemi, Spelunky Generator Lessons](https://tinysubversions.com/spelunkyGen/), [Nystrom, Rooms and Mazes](https://journal.stuffwithstuff.com/2014/12/21/rooms-and-mazes/), [RogueBasin, Random Walk Cave Generation](https://www.roguebasin.com/index.php/Random_Walk_Cave_Generation), [PCG book, chapter 3](https://www.pcgbook.com/chapter03.pdf), [RogueBasin, Cellular Automata Method](https://www.roguebasin.com/index.php/Cellular_Automata_Method_for_Generating_Random_Cave-Like_Levels))
- `8` `DUNG-2` **Give every hand-made room a contract for its exits, and keep it.** Tag each room template with the sides it opens on, and make sure its inside joins those exits, so the layout's guarantees still hold once the rooms are filled in. ([Kazemi, Spelunky Generator Lessons](https://tinysubversions.com/spelunkyGen/), [Boris the Brave, Binding of Isaac](https://www.boristhebrave.com/2020/09/12/dungeon-generation-in-binding-of-isaac/), [Bénard, Dead Cells](https://www.gamedeveloper.com/design/building-the-level-design-of-a-procedurally-generated-metroidvania-a-hybrid-approach-))
- `6` `DUNG-3` **Check reachability on the finished map, not only on the room graph.** Pits, locked doors and walled-off rooms can cut a path that the layout promised, and a flood fill or breadth-first search from the start over the final tiles finds the cells it can't reach. ([Red Blob Games, Breadth First Search: multiple start points](https://www.redblobgames.com/pathfinding/distance-to-any/), [Boris the Brave, Binding of Isaac](https://www.boristhebrave.com/2020/09/12/dungeon-generation-in-binding-of-isaac/), [Kazemi, Spelunky Generator Lessons](https://tinysubversions.com/spelunkyGen/))

### Layout

- `7` `DUNG-4` **Generate the floorplan before the room contents.** Decide which rooms exist and how they connect first, then choose each room's layout and contents, so each stage stays simple and can be tuned on its own. ([Boris the Brave, Binding of Isaac](https://www.boristhebrave.com/2020/09/12/dungeon-generation-in-binding-of-isaac/), [Boris the Brave, Diablo 1](https://www.boristhebrave.com/2019/07/14/dungeon-generation-in-diablo-1/), [Himsl, Room Generation Explained](https://www.youtube.com/watch?v=1-HIA6-LBJc))
- `7` `DUNG-5` **Place the goal by graph distance from the start.** Measure distances from the start room over the room graph, for example with a breadth-first search, and put the boss or exit in the farthest dead end and the next important rooms in the next farthest. ([Boris the Brave, Binding of Isaac](https://www.boristhebrave.com/2020/09/12/dungeon-generation-in-binding-of-isaac/), [Binding of Isaac: Rebirth Wiki, Level Generation](https://bindingofisaacrebirth.wiki.gg/wiki/Level_Generation), [Red Blob Games, Breadth First Search: multiple start points](https://www.redblobgames.com/pathfinding/distance-to-any/))
- `7` `DUNG-6` **Generate the mission graph first when the level has locks, keys or a required order.** Build the player's tasks as a graph, then lay out space that follows it, so that each key is placed where the player can reach it before its lock. ([Dormans, missions and spaces](https://dl.acm.org/doi/10.1145/1814256.1814257), [PCG book, chapter 3](https://www.pcgbook.com/chapter03.pdf), [Dormans, cyclic generation](https://ctrl500.com/tech/handcrafted-feel-dungeon-generation-unexplored-explores-cyclic-dungeon-generation/), [Boris the Brave, Lock and Key Dungeons](https://www.boristhebrave.com/2021/02/27/lock-and-key-dungeons/))
- `6` `DUNG-7` **Add a few extra connections so the dungeon isn't a perfect tree.** Connect every region once (a spanning tree), then open a small, tunable share of the remaining connections, so that players get loops and shortcuts instead of only dead-end branches. ([Nystrom, Rooms and Mazes](https://journal.stuffwithstuff.com/2014/12/21/rooms-and-mazes/), [Dormans, cyclic generation](https://ctrl500.com/tech/handcrafted-feel-dungeon-generation-unexplored-explores-cyclic-dungeon-generation/))
- `6` `DUNG-8` **Remove dead ends, or give them a purpose.** Prune corridors that lead nowhere, as rooms and mazes does, or put special rooms at the ends of branches, as The Binding of Isaac does. ([Nystrom, Rooms and Mazes](https://journal.stuffwithstuff.com/2014/12/21/rooms-and-mazes/), [Boris the Brave, Binding of Isaac](https://www.boristhebrave.com/2020/09/12/dungeon-generation-in-binding-of-isaac/), [Binding of Isaac: Rebirth Wiki, Level Generation](https://bindingofisaacrebirth.wiki.gg/wiki/Level_Generation))
- `6` `DUNG-15` **Record the area each placed structure takes, and check it before placing the next one, so that later passes don't build over it.** Terraria keeps a map of occupied rectangles during world generation, and structures ask it whether an area is free before they build and add their own area after. ([tModLoader wiki, World Generation](https://github.com/tModLoader/tModLoader/wiki/World-Generation))
- `6` `DUNG-18` **Show players the risks a generated level or route holds before they choose it, reward the riskier choice, and always leave a choice without it.** Deep Rock Galactic shows a mission's warnings on the mission board and pays for them with a hazard bonus. Dead Cells never curses every exit of a level, so a path without the curse always remains. Giovannetti says that choosing a route in Slay the Spire adds risk, reward and planning without much complexity. ([Ghost Ship, Update 15](https://steamcommunity.com/games/DeepRockGalactic/announcements/detail/1700555018182968579), [Deep Rock Galactic Wiki, Hazard Bonus](https://deeprockgalactic.wiki.gg/wiki/Hazard_Bonus), [Dead Cells, patch notes of update 35](https://deadcells.com/patchnotes/35), [Game Developer, Road to the IGF: Slay the Spire](https://www.gamedeveloper.com/game-platforms/road-to-the-igf-mega-crit-games-i-slay-the-spire-i-))
- `6` `DUNG-20` **Keep generated layouts simple enough that players find their way: a few loops rather than a sprawl, and rooms that lead towards the exit.** Getting lost makes a mission long and tiring. Ghost Ship kept Deep Rock Galactic's cave systems fairly simple, shapes rooms to funnel players towards the next exit, and added Mission Control's voice to explain the caves; Thompson reports that an average floor of Unexplored holds only a couple of embedded cycles. ([GamingBolt, 2017](https://gamingbolt.com/deep-rock-galactic-interview-heigh-ho-off-to-plunder-we-go), [Ghost Ship, Cave generation](https://steamcommunity.com/games/DeepRockGalactic/announcements/detail/4593196713081471259), [Ghost Ship, Mission Control](https://steamcommunity.com/games/DeepRockGalactic/announcements/detail/4240783699902507168), [Thompson, 2021](https://www.gamedeveloper.com/design/unexplored-s-secret-cyclic-dungeon-generation-))
- `5` `DUNG-16` **Give each branch and special level a range of depths, and draw its place for each game.** The shape of the whole dungeon then changes from game to game within designed limits. NetHack's dungeon file gives the Oracle a base level of 5 and a range of 5, and the big room a 40% chance to exist at all; Dungeon Crawl Stone Soup puts the entrance to the Lair between levels 8 and 11 and leaves out one of Shoals and Swamp and one of Spider and Snake. ([NetHack 5.0.0, dungeon.lua](https://github.com/NetHack/NetHack/blob/NetHack-5.0.0_Released/dat/dungeon.lua), [Stone Soup 0.34.1, branch-data.h](https://github.com/crawl/crawl/blob/0.34.1/crawl-ref/source/branch-data.h), [branch.cc](https://github.com/crawl/crawl/blob/0.34.1/crawl-ref/source/branch.cc))

### Rooms

- `8` `DUNG-9` **Combine hand-authored rooms with a procedural layout when room quality matters.** Let the generator choose and connect the rooms, and let designers make the rooms themselves, drawn from pools by exits, type and difficulty. ([Bénard, Dead Cells](https://www.gamedeveloper.com/design/building-the-level-design-of-a-procedurally-generated-metroidvania-a-hybrid-approach-), [Kazemi, Spelunky Generator Lessons part 2](https://tinysubversions.com/spelunkyGen2/), [Boris the Brave, Enter the Gungeon](https://www.boristhebrave.com/2019/07/28/dungeon-generation-in-enter-the-gungeon/), [Boris the Brave, Binding of Isaac](https://www.boristhebrave.com/2020/09/12/dungeon-generation-in-binding-of-isaac/))
- `5` `DUNG-10` **Choose room templates from difficulty pools that follow the depth.** Sort hand-made rooms into pools such as easy, medium and hard, and move the pools a floor draws from as the player goes deeper. ([Boris the Brave, Binding of Isaac](https://www.boristhebrave.com/2020/09/12/dungeon-generation-in-binding-of-isaac/), [Himsl, Room Generation Explained](https://www.youtube.com/watch?v=1-HIA6-LBJc), [Binding of Isaac: Rebirth Wiki, Level Generation](https://bindingofisaacrebirth.wiki.gg/wiki/Level_Generation))
- `5` `DUNG-11` **Avoid repeating the same hand-made room on one floor.** Remove a room from the pool once it is used, or lower its chance, so that a floor doesn't show the same layout twice. ([Boris the Brave, Binding of Isaac](https://www.boristhebrave.com/2020/09/12/dungeon-generation-in-binding-of-isaac/), [Himsl, Room Generation Explained](https://www.youtube.com/watch?v=1-HIA6-LBJc))

### Contents

- `6` `DUNG-17` **Keep monsters out of sight of the place where the player arrives on a level.** Brogue runs a field-of-view check from the stairs up before it places monsters, "so that monsters do not spawn within sight of it"; Walker had found it unfair that Rogue could greet the player at the stairs with a room full of monsters. ([Brogue CE 1.15.1, Architect.c](https://github.com/tmewett/BrogueCE/blob/v1.15.1/src/brogue/Architect.c), [Walker, Lessons from the original Rogue](https://groups.google.com/g/rec.games.roguelike.development/c/xEICB75s6iE))
- `6` `DUNG-19` **Place enemies from a budget: set its size from the level or the player's progress, price each kind of enemy by how dangerous it is, and spend it.** In Bénard's example, Dead Cells takes one monster for every 5 tiles of combat rooms, and a dangerous monster costs as much as two. RimWorld gives a raid threat points from the colony's wealth and colonists and buys raiders by their combat power; it counts wealth rather than combat strength, so that players can't stay weak on purpose to get easier raids. ([Bénard, Building the Level Design of a procedurally generated Metroidvania](https://www.gamedeveloper.com/design/building-the-level-design-of-a-procedurally-generated-metroidvania-a-hybrid-approach-), [RimWorld Wiki, Raid points](https://rimworldwiki.com/wiki/Raid_points), [Ludeon, Alpha 4 notes](https://ludeon.com/blog/2014/06/alpha-4-giant-centipede-robots-released/))
- `5` `DUNG-21` **Spawn enemies out of the players' sight, in a place chosen by what each kind of enemy is for.** Left 4 Dead spawns its special Infected only in areas that no Survivor can see: slow Boomers ahead of the team, because they can't chase it, and Smokers above it. Most mobs come from behind, because the team meets the other threats ahead. ([Booth, AIIDE 2009](https://steamcdn-a.akamaihd.net/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf))

### Validation and retries

- `8` `DUNG-12` **Reject and retry with a bounded number of attempts, then fall back.** Every loop that retries a placement or a whole floor needs a limit and a plan for when the limit is reached, such as relaxing the criteria or accepting a smaller result, so that generation can never hang. ([Nystrom, Rooms and Mazes](https://journal.stuffwithstuff.com/2014/12/21/rooms-and-mazes/), [Boris the Brave, Binding of Isaac](https://www.boristhebrave.com/2020/09/12/dungeon-generation-in-binding-of-isaac/), [Boris the Brave, Enter the Gungeon](https://www.boristhebrave.com/2019/07/28/dungeon-generation-in-enter-the-gungeon/), [Himsl, Room Generation Explained](https://www.youtube.com/watch?v=1-HIA6-LBJc))
- `7` `DUNG-13` **Validate design constraints as well as connectivity.** Check the counts and distances the design needs, such as the number of rooms, enough dead ends for the special rooms, a minimum amount of floor, and a goal that isn't next to the start, and reject layouts that miss them. ([Boris the Brave, Binding of Isaac](https://www.boristhebrave.com/2020/09/12/dungeon-generation-in-binding-of-isaac/), [Binding of Isaac: Rebirth Wiki, Level Generation](https://bindingofisaacrebirth.wiki.gg/wiki/Level_Generation), [Boris the Brave, Diablo 1](https://www.boristhebrave.com/2019/07/14/dungeon-generation-in-diablo-1/))
- `5` `DUNG-14` **Retry the smallest part that failed.** Try another room or backtrack one choice when a local placement fails, and restart the whole layout only when a full try is cheap. ([Boris the Brave, Enter the Gungeon](https://www.boristhebrave.com/2019/07/28/dungeon-generation-in-enter-the-gungeon/), [Bénard, Dead Cells](https://www.gamedeveloper.com/design/building-the-level-design-of-a-procedurally-generated-metroidvania-a-hybrid-approach-), [Boris the Brave, Binding of Isaac](https://www.boristhebrave.com/2020/09/12/dungeon-generation-in-binding-of-isaac/))

## How to check

- `7` [Breadth First Search: multiple start points](https://www.redblobgames.com/pathfinding/distance-to-any/) (Red Blob Games): distances and connected components with one breadth-first search. Run it in a test over many seeds to assert that every room is reachable from the start and that the goal is far enough away. Checks `DUNG-1`, `DUNG-3` and `DUNG-5`.

## Tools and libraries

- `6` [Edgar](https://github.com/OndrejNepozitek/Edgar-DotNet) (Ondřej Nepožitek): a .NET Standard 2.0 library (MIT licence) that lays out a graph of rooms and connections using hand-made room templates, each an outline with possible door positions. The README says its API is being refactored.
- `5` [rooms-and-mazes](https://github.com/munificent/rooms-and-mazes) (Bob Nystrom): the Dart code behind the animated demos in "Rooms and Mazes". The author points to his roguelike Hauberk for a cleaner version of the generator.

## Used in

| Example | How it generates this content | Source |
| --- | --- | --- |
| [The Binding of Isaac](../../examples/the-binding-of-isaac/README.md) | Grows a floor breadth-first on a 9×8 grid, retries until it passes its checks, puts the boss in the last dead end and fills rooms from hand-made pools | [Boris the Brave, Binding of Isaac](https://www.boristhebrave.com/2020/09/12/dungeon-generation-in-binding-of-isaac/) |
| [Spelunky](../../examples/spelunky/README.md) | Draws a solution path through a 4×4 grid of rooms, then picks a hand-made template for each room by its exits and adds random tiles and obstacle blocks | [Kazemi, Spelunky Generator Lessons](https://tinysubversions.com/spelunkyGen/) |
| [Dead Cells](../../examples/dead-cells/README.md) | Fixes the world layout by hand, then fills a concept graph for each level with hand-made rooms that match it, trying another room when one doesn't fit | [Bénard, Dead Cells](https://www.gamedeveloper.com/design/building-the-level-design-of-a-procedurally-generated-metroidvania-a-hybrid-approach-) |
| [Enter the Gungeon](../../examples/enter-the-gungeon/README.md) | Picks a hand-made flow (a graph of rooms), lays it out with hand-made rooms, and backtracks up to 3 times when a layout fails | [Boris the Brave, Enter the Gungeon](https://www.boristhebrave.com/2019/07/28/dungeon-generation-in-enter-the-gungeon/) |
| [Unexplored](../../examples/unexplored/README.md) | Builds cycles with graph rewriting rules on a 5×5 grid of nodes, then expands the grid into a tile map | [Boris the Brave, Unexplored](https://www.boristhebrave.com/2021/04/10/dungeon-generation-in-unexplored/) |
| [Diablo](../../examples/diablo/README.md) | Gives each of its four stages its own generator on a 40 × 40 grid. Each generates a floorplan of walkable tiles first, scraps and retries dungeons that are too small, and pastes in hand-made set pieces for quests | [Boris the Brave, Diablo 1](https://www.boristhebrave.com/2019/07/14/dungeon-generation-in-diablo-1/) |
| [NetHack](../../examples/nethack/README.md), Gnomish Mines | Smooths random floor with four cellular automaton passes, then joins the separate cave areas with random lines | [Boris the Brave, Gnomish Mines](https://www.boristhebrave.com/2026/10/18/dungeon-generation-in-the-gnomish-mines-of-nethack/) |
| [Caves of Qud](../../examples/caves-of-qud/README.md) | Places historic sites, dungeons of several floors tied to a sultan's history, each with a guaranteed relic chest on its bottom floor (Wiki) | [Caves of Qud wiki, Historic site](https://wiki.cavesofqud.com/wiki/Historic_site) |
| [Rogue](../../examples/rogue/README.md) | Cuts the 80 × 24 screen into a 3 × 3 grid of cells, leaves 0 to 3 cells without a room, puts one room in each other cell, and joins the cells with a random spanning tree of corridors plus a few extra links (Developer, source code of 5.4.4) | [Rogue 5.4.4, rooms.c](https://github.com/Davidslv/rogue/blob/master/rooms.c), [passages.c](https://github.com/Davidslv/rogue/blob/master/passages.c) |
| [NetHack](../../examples/nethack/README.md), ordinary levels | Places rooms in a list of free rectangles, cutting each placed room out of the rectangles, then joins the rooms with corridors (Developer, 5.0.0) | [NetHack 5.0.0, mklev.c](https://github.com/NetHack/NetHack/blob/NetHack-5.0.0_Released/src/mklev.c), [rect.c](https://github.com/NetHack/NetHack/blob/NetHack-5.0.0_Released/src/rect.c) |
| [Slay the Spire](../../examples/slay-the-spire/README.md) | Builds each act's map from six paths drawn up a grid 7 cells wide and 15 floors high, then assigns room types under placement rules; elites are 1.6 times as likely from Ascension 1 (Analysis of a re-implementation) | [sts_map_oracle, lib.rs](https://github.com/Ru5ty0ne/sts_map_oracle/blob/master/src/lib.rs) |
| [Brogue](../../examples/brogue/README.md) | Attaches rooms of several shapes to the level one at a time, each through a door against an existing wall, then opens a doorway wherever the floor on either side of a wall is more than 20 steps apart by path (Developer, source code of Community Edition 1.15.1) | [Brogue CE 1.15.1, Architect.c](https://github.com/tmewett/BrogueCE/blob/v1.15.1/src/brogue/Architect.c) |
| [Angband](../../examples/angband/README.md) | Draws each level's generator by weight from profiles in a data file, such as classic rooms, a modified generator, caverns, labyrinths and lairs (Official data, 4.2.6) | [Angband 4.2.6, dungeon_profile.txt](https://github.com/angband/angband/blob/4.2.6/lib/gamedata/dungeon_profile.txt) |
| [Starbound](../../examples/starbound/README.md) | Dungeons and microdungeons are hand-made parts, first images whose pixel colours mark blocks, connection points and the biome's own blocks, since 2015 Tiled maps with connectors and anchors; the engine joins them and fits them into generated terrain (Developer) | [Brice, Dungeon Generation](https://playstarbound.com/dungeon-generation/), [Chucklefish, Tiled example mission](https://starbounder.org/Modding:Tiled/Example_Mission) |
| [Deep Rock Galactic](../../examples/deep-rock-galactic/README.md) | Builds a cave "like pearls on a string", one room at a time from 119 templates with variants, warped, mirrored or overlapped depending on the mission's type, length and difficulty (Developer, 2024) | [Ghost Ship, Cave generation (2024)](https://steamcommunity.com/games/DeepRockGalactic/announcements/detail/4593196713081471259) |
| [Path of Exile](../../examples/path-of-exile/README.md) | Lays out outdoor areas tile by tile from a graph of nodes and typed edges, and indoor areas room by room from hand-made rooms that can be rotated or flipped | [Dan_GGG, 2017](https://www.pathofexile.com/forum/view-thread/1998012), [Level Design interview, 2016](https://www.pathofexile.com/forum/view-thread/1654235) |
| [Rogue Legacy](../../examples/rogue-legacy/README.md) | Grows each zone of the castle door by door from a queue of open doors, picks random hand-made rooms whose doors face the open one, walls up the doors left unused, and retries a zone up to 15 times before it starts the whole castle again | [Rogue Legacy source code, LevelBuilder2.cs](https://github.com/flibitijibibo/RogueLegacy1/blob/main/RogueCastle/src/LevelBuilder2.cs) |

## Tutorials and further reading

- `7` [Dungeon Generation in Diablo 1](https://www.boristhebrave.com/2019/07/14/dungeon-generation-in-diablo-1/) (Boris the Brave, 2019): each of the game's dungeon types, generated as a floorplan first, with retries and hand-made set pieces. Based on a fan reconstruction of the source code.
- `7` [Dungeon Generation in Unexplored](https://www.boristhebrave.com/2021/04/10/dungeon-generation-in-unexplored/) (Boris the Brave, 2021): cyclic generation in detail, from the cycle types to the graph rewriting rules and the tile map.
- `6` [Graph Rewriting for Procedural Level Generation](https://www.boristhebrave.com/2021/04/02/graph-rewriting/) (Boris the Brave, 2021): how graph rewriting rules find and replace parts of a level graph.
- `6` [Lock and Key Dungeons](https://www.boristhebrave.com/2021/02/27/lock-and-key-dungeons/) (Boris the Brave, 2021): locks and keys in the broad sense, and mission graphs that show what depends on what.
- `6` [Dungeon Generation in the Gnomish Mines of NetHack](https://www.boristhebrave.com/2026/10/18/dungeon-generation-in-the-gnomish-mines-of-nethack/) (Boris the Brave, 2026): a cellular automaton cave level, with a visualiser and links to the source code.
- `5` [Unexplored's Secret: 'Cyclic Dungeon Generation'](https://www.gamedeveloper.com/design/unexplored-s-secret-cyclic-dungeon-generation-) (Tommy Thompson, AI and Games, 2021): a secondary explainer of cyclic generation and how its graph becomes a tile map.
- `5` [BFS for dungeon generation](https://www.redblobgames.com/x/2043-bfs-dungeons/) (Red Blob Games, 2020): rooms grown from scattered seeds with breadth-first search, then graph analysis to choose doors and prune rooms.
