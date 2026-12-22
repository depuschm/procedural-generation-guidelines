<!-- rule-prefix: GRAM -->
# Grammars

Scope: generators that build content by rewriting symbols with rules: L-systems for plants, shape and split grammars for buildings, L-systems for road networks, graph grammars for missions and levels, and text grammars such as Tracery. Markov chains, which learn their rules from examples instead, are covered for names. Generators that state constraints and let a solver satisfy them are covered in [constraint solving](constraint-solving.md), and mission graphs for dungeons in [dungeons and levels](../specific/dungeons/README.md).

> Entries are sorted by score from 1 to 10 ([criteria](../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

## Adopted references

- `9` [The Algorithmic Beauty of Plants](https://algorithmicbotany.org/papers/#abop) (Przemysław Prusinkiewicz and Aristid Lindenmayer, Springer-Verlag, 1990, free as PDF chapters): the defining book on L-systems. Its [chapter 1, Graphical modeling using L-systems](https://algorithmicbotany.org/papers/abop/abop-ch1.pdf), covers parallel rewriting, turtle interpretation, edge and node rewriting, bracketed L-systems for branches, and stochastic, context-sensitive and parametric L-systems. **Start here** for L-systems.
- `9` [Procedural Modeling of Buildings](https://peterwonka.net/Publications/pdfs/2006.SG.Mueller.ProceduralModelingOfBuildings.final.pdf) (Pascal Müller, Peter Wonka, Simon Haegler, Andreas Ulmer and Luc Van Gool, SIGGRAPH 2006): CGA shape, a sequential shape grammar for buildings. Rules split scoped shapes into floors, tiles and faces, with repeat and component splits; priorities make the derivation go from the mass model to the details, and occlusion and snap-line queries keep the details consistent.
- `9` [So you want to build a generator…](https://galaxykate0.tumblr.com/post/139774965871/so-you-want-to-build-a-generator) (Kate Compton, 2016): its section "Grammars" explains why grammars give deep, nested structure with fine control, and their weakness: they can't handle constraints unless the constraints are written into the rules, nor relate things generated far apart.
- `8` [Grammars and L-systems with applications to vegetation and levels](https://www.pcgbook.com/chapter05.pdf) (Julian Togelius, Noor Shaker and Joris Dormans, *Procedural Content Generation in Games*, chapter 5, 2016): formal grammars, L-systems with turtle graphics and brackets, evolving L-systems, graph grammars that generate missions and then spaces, and grammatical evolution for platform levels. **Start here** for grammars in games.
- `8` [Procedural Modeling of Cities](https://cgl.ethz.ch/Downloads/Publications/Papers/2001/p_Par01.pdf) (Yoav Parish and Pascal Müller, SIGGRAPH 2001): the CityEngine pipeline, which grows a road network with an extended L-system, splits the land into lots, and builds the buildings with another L-system. Its L-system only proposes a generic successor; separate functions for global goals and local constraints set and adjust the parameters.
- `8` [Adventures in level design: generating missions and spaces for action adventure games](https://dl.acm.org/doi/10.1145/1814256.1814257) (Joris Dormans, PCG workshop, 2010): the paper that splits a level into a mission (the tasks the player performs, as a graph) and a space, generated in two steps with different grammars.
- `6` [Graph Rewriting for Procedural Level Generation](https://www.boristhebrave.com/2021/04/02/graph-rewriting/) (Boris the Brave, 2021): how graph rewriting rules find and replace parts of a level graph, with Dormans' lock-and-key rules as the example.
- `6` [PhantomGrammar and Ludoscope](https://www.boristhebrave.com/2021/04/02/phantomgrammar-and-ludoscope/) (Boris the Brave, 2021): Joris Dormans' graph rewriting system behind Unexplored: rules with attributes and conditions, recipes that run rule sets in order, and three ways to apply a rule (to one random match, to every match like an L-system, or all at once like a cellular automaton).
- `5` [Names from a high order Markov Process and a simplified Katz back-off scheme](https://www.roguebasin.com/index.php/Names_from_a_high_order_Markov_Process_and_a_simplified_Katz_back-off_scheme) (RogueBasin, community wiki): a name generator from a Markov chain over letters, with a higher order, a smoothing prior, back-off to lower orders, start and end symbols, and how to tune and evaluate it, with Python code.

## How it works

A grammar has an axiom, the symbol it starts from, and production rules, each replacing a symbol (or a pattern) with others. Applying the rules again and again is a derivation. Chomsky grammars apply one rule at a time, in sequence. L-systems replace every symbol of the string at once, in parallel, because they model cells that divide at the same time ([Prusinkiewicz and Lindenmayer, chapter 1](https://algorithmicbotany.org/papers/abop/abop-ch1.pdf), [PCG book, chapter 5](https://www.pcgbook.com/chapter05.pdf)).

<div class="demo" data-demo="l-systems" data-step="1" data-steps="1-3" markdown>

[Interactive demo: rewriting and the turtle, steps 1 to 3](../demos/l-systems.html#step=1&steps=1-3)

</div>

The output of an L-system is only a string. A turtle then reads it as drawing commands: `F` moves forward and draws a line, `+` and `−` turn by a fixed angle, and the brackets `[` and `]` save and restore the turtle's position and heading, which draws a branch. Stochastic L-systems give each rule for a symbol a probability, context-sensitive ones look at the neighbouring symbols, and parametric ones attach numbers to symbols, so that lengths and angles needn't be whole multiples of one step ([Prusinkiewicz and Lindenmayer, chapter 1](https://algorithmicbotany.org/papers/abop/abop-ch1.pdf)).

<div class="demo" data-demo="l-systems" data-step="6" data-steps="4-8" markdown>

[Interactive demo: brackets, plants, chance, a forest and context, steps 4 to 8](../demos/l-systems.html#step=6&steps=4-8)

</div>

Parish and Müller grow road networks with an extended L-system. Its productions only propose a generic road segment; a function called globalGoals sets the segment's direction from maps such as population density, and a function called localConstraints adjusts or rejects it to fit the land and the roads already there. The productions stay simple, and new patterns and constraints need no change to them ([Parish and Müller](https://cgl.ethz.ch/Downloads/Publications/Papers/2001/p_Par01.pdf), [`GRAM-4`](#GRAM-4)).

<div class="demo" data-demo="city-roads" data-step="2" data-steps="2-5" markdown>

[Interactive demo: an L-system that only proposes, and the two functions outside it, steps 2 to 5](../demos/city-roads.html#step=2&steps=2-5)

</div>

Shape grammars rewrite shapes instead of letters. In CGA shape, each shape has a scope, a box in space, and rules apply one at a time: a split divides a façade into floors and each floor into tiles, a repeat split fits as many tiles as there is room for, and a component split turns a volume into its faces ([Müller et al., 2006](https://peterwonka.net/Publications/pdfs/2006.SG.Mueller.ProceduralModelingOfBuildings.final.pdf)). Graph grammars match a small pattern of nodes and edges and replace it, keeping the edges to the rest of the graph. They express missions with locks, keys and several paths more easily than strings can ([PCG book, chapter 5](https://www.pcgbook.com/chapter05.pdf)).

A shape grammar can also grow whole levels. Obsidian grows the rooms of a Doom level on a grid: each rule is a small before-and-after picture, tried in eight orientations, in passes that start rooms, grow them, sprout new ones and decorate them ([Obsidian v21, grower.lua](https://github.com/GTD-Carthage/Obsidian-Content/blob/Obsidian-v21-20251226/scripts/grower.lua)):

<div class="demo" data-demo="obsidian-grammar" data-step="5" data-steps="1-8" markdown>

[Interactive demo: rooms grown by a shape grammar, as in Obsidian, steps 1 to 8](../demos/obsidian-grammar.html#step=5&steps=1-8)

</div>

Graph grammars rewrite graphs: a rule finds a subgraph that matches its left side and replaces it with its right side, keeping the edges to the rest of the graph. Unexplored grows each floor of its dungeons this way, from one large loop into cycles of locks, keys and shortcuts, and Dormans' rules work on a fixed grid of nodes that they mark but never move ([Boris the Brave, Dungeon Generation in Unexplored](https://www.boristhebrave.com/2021/04/10/dungeon-generation-in-unexplored/), [PhantomGrammar and Ludoscope](https://www.boristhebrave.com/2021/04/02/phantomgrammar-and-ludoscope/)).

<div class="demo" data-demo="unexplored-cycles" data-step="5" data-steps="3-8" markdown>

[Interactive demo: dungeons grown from cycles, steps 3 to 8](../demos/unexplored-cycles.html#step=5&steps=3-8)

</div>

Text grammars expand symbols into words. In Tracery, a grammar maps each symbol to a list of rules, a rule can refer to other symbols as `#symbol#`, modifiers such as `.capitalize` change the expanded text, and a rule can save a choice, such as the hero's name, for the rest of the story ([Tracery](https://github.com/galaxykate/tracery)). A Markov chain has no authored rules: it learns from a list of names how likely each letter is after the previous few, and generates names letter by letter ([RogueBasin, Names from a high order Markov Process](https://www.roguebasin.com/index.php/Names_from_a_high_order_Markov_Process_and_a_simplified_Katz_back-off_scheme)).

<div class="demo" data-demo="text-grammars" data-step="2" data-steps="1-5" markdown>

[Interactive demo: stories from a text grammar, steps 1 to 5](../demos/text-grammars.html#step=2&steps=1-5)

</div>

A grammar can also leave parts of a design open while other rules complete it. Game-O-Matic's micro-rhetorics leave details as non-terminals, names that start with an underscore, and every engine component carries tags for what it can stand for; the non-terminals are resolved to components with a matching tag only when the game is nearly complete, and the game is written in the engine's format at the very end, to keep the generator apart from the engine ([Treanor et al., 2012](https://www.pcgworkshop.com/archive/treanor2012gameomatic.pdf)).

<div class="demo" data-demo="concept-map-games" data-step="10" data-steps="4-10" markdown>

[Interactive demo: non-terminals that stay open until the game is complete, steps 4 to 10](../demos/concept-map-games.html#step=10&steps=4-10)

</div>

A grammar can also carry a probability at every choice. METAGAME samples chess-like games from a grammar in which each nondeterministic choice point has its own probability distribution, and checks each constraint at the point in the grammar where it can first be checked, which Pell found much faster than checking only the finished game ([Pell, TR-277](https://www.kmjn.org/pdf/UCAM-CL-TR-277.pdf), [Pell, thesis](https://www.cl.cam.ac.uk/techreports/UCAM-CL-TR-315.ps.gz)).

<div class="demo" data-demo="chess-like-games" data-step="8" data-steps="6-8" markdown>

[Interactive demo: chess-like games sampled from a grammar, steps 6 to 8](../demos/chess-like-games.html#step=8&steps=6-8)

</div>

## Techniques

| Technique | What it does | Good for | Source |
| --- | --- | --- | --- |
| Deterministic L-system | Rewrites every symbol in parallel, a fixed number of times, and draws the string with a turtle | Fractal curves and regular branching patterns | [Prusinkiewicz and Lindenmayer, chapter 1](https://algorithmicbotany.org/papers/abop/abop-ch1.pdf) |
| Bracketed L-system | Saves and restores the turtle's state at `[` and `]`, so the string describes a tree of branches | Trees, bushes and other branching plants | [Prusinkiewicz and Lindenmayer, chapter 1](https://algorithmicbotany.org/papers/abop/abop-ch1.pdf), [PCG book, chapter 5](https://www.pcgbook.com/chapter05.pdf) |
| Stochastic L-system | Chooses among several rules for a symbol by their probabilities | Many different specimens of one species | [Prusinkiewicz and Lindenmayer, chapter 1](https://algorithmicbotany.org/papers/abop/abop-ch1.pdf) |
| Context-sensitive and parametric L-systems | Lets a rule depend on the neighbouring symbols, or attaches numeric parameters and conditions to symbols | Interactions between parts of a plant, such as the flow of nutrients or hormones, and exact lengths and angles | [Prusinkiewicz and Lindenmayer, chapter 1](https://algorithmicbotany.org/papers/abop/abop-ch1.pdf) |
| Extended L-system with global goals and local constraints | The L-system proposes a generic road segment; one function sets its parameters from maps, and another adjusts or rejects it to fit the terrain | Road networks that follow population density, street patterns and coastlines | [Parish and Müller, 2001](https://cgl.ethz.ch/Downloads/Publications/Papers/2001/p_Par01.pdf) |
| Split grammar (CGA shape) | Replaces scoped shapes one at a time by rules that split, repeat and decompose them, from the mass model to the details | Buildings, façades and roofs | [Müller et al., 2006](https://peterwonka.net/Publications/pdfs/2006.SG.Mueller.ProceduralModelingOfBuildings.final.pdf), [CityEngine, CGA Shape Grammar Reference](https://doc.arcgis.com/en/cityengine/latest/cga/cityengine-cga-introduction.htm) |
| Graph grammar | Finds a subgraph that matches a rule's left side and replaces it with the right side, keeping the edges to the rest of the graph | Missions, lock-and-key structures and graphs of rooms | [PCG book, chapter 5](https://www.pcgbook.com/chapter05.pdf), [Boris the Brave, Graph Rewriting](https://www.boristhebrave.com/2021/04/02/graph-rewriting/), [Dormans, missions and spaces](https://dl.acm.org/doi/10.1145/1814256.1814257) |
| Text grammar (Tracery) | Expands `#symbol#` references from lists of rules, with modifiers and saved choices | Names, descriptions, dialogue and bots | [Tracery](https://github.com/galaxykate/tracery) |
| Markov chain over letters | Learns the probability of each letter after the previous n letters of a list of names, then samples new names | Names in the style of a culture, a language or a book | [RogueBasin, Names from a high order Markov Process](https://www.roguebasin.com/index.php/Names_from_a_high_order_Markov_Process_and_a_simplified_Katz_back-off_scheme) |

## Key rules

### Derivation

- `8` `GRAM-1` **Bound every derivation.** Fix the number of rewriting steps of an L-system, whose string can double with every step, and apply graph rules in a set sequence with a count for each, because a rule that can always match again has no upper limit; see [`TAX-4`](taxonomy.md#TAX-4). ([Prusinkiewicz and Lindenmayer, chapter 1](https://algorithmicbotany.org/papers/abop/abop-ch1.pdf), [PCG book, chapter 5](https://www.pcgbook.com/chapter05.pdf), [Boris the Brave, PhantomGrammar and Ludoscope](https://www.boristhebrave.com/2021/04/02/phantomgrammar-and-ludoscope/))
- `7` `GRAM-2` **Generate in stages, from coarse to fine, each with a small rule set of its own.** One grammar that generates everything at once is next to impossible to debug and maintain, so run separate steps, such as the mission before the space ([`DUNG-6`](../specific/dungeons/README.md#DUNG-6)) or the mass model before the façades. ([PCG book, chapter 5](https://www.pcgbook.com/chapter05.pdf), [Boris the Brave, PhantomGrammar and Ludoscope](https://www.boristhebrave.com/2021/04/02/phantomgrammar-and-ludoscope/), [Boris the Brave, Dungeon Generation in Unexplored](https://www.boristhebrave.com/2021/04/10/dungeon-generation-in-unexplored/), [Müller et al., 2006](https://peterwonka.net/Publications/pdfs/2006.SG.Mueller.ProceduralModelingOfBuildings.final.pdf), [Dormans, missions and spaces](https://dl.acm.org/doi/10.1145/1814256.1814257))
- `7` `GRAM-3` **Keep rewriting separate from interpretation.** Let the grammar produce symbols and a separate step turn them into geometry or text, as a turtle reads an L-system's string, so that you can change, test and reuse each on its own. ([Prusinkiewicz and Lindenmayer, chapter 1](https://algorithmicbotany.org/papers/abop/abop-ch1.pdf), [PCG book, chapter 5](https://www.pcgbook.com/chapter05.pdf), [Parish and Müller, 2001](https://cgl.ethz.ch/Downloads/Publications/Papers/2001/p_Par01.pdf))
- `6` `GRAM-4` **Let functions outside the rules set parameters and check them against the surroundings.** Writing every goal and every case into the productions makes them multiply, so let the rules propose generic results and let separate functions, or occlusion queries, adjust or reject them. ([Parish and Müller, 2001](https://cgl.ethz.ch/Downloads/Publications/Papers/2001/p_Par01.pdf), [Müller et al., 2006](https://peterwonka.net/Publications/pdfs/2006.SG.Mueller.ProceduralModelingOfBuildings.final.pdf), [CityEngine, CGA Shape Grammar Reference](https://doc.arcgis.com/en/cityengine/latest/cga/cityengine-cga-introduction.htm))

### Choosing a grammar

- `6` `GRAM-5` **Rewrite in parallel for growth and in sequence for structure.** Parallel rewriting, as in L-systems, models parts that develop at the same time, while sequential rewriting, as in CGA shape, is better at placing features and components in space. ([Müller et al., 2006](https://peterwonka.net/Publications/pdfs/2006.SG.Mueller.ProceduralModelingOfBuildings.final.pdf), [Prusinkiewicz and Lindenmayer, chapter 1](https://algorithmicbotany.org/papers/abop/abop-ch1.pdf), [Boris the Brave, PhantomGrammar and Ludoscope](https://www.boristhebrave.com/2021/04/02/phantomgrammar-and-ludoscope/))
- `5` `GRAM-6` **Use a constraint solver, not a bigger grammar, when distant parts of the output must agree.** A grammar handles constraints only when they are written into its rules, and finds it hard to relate things generated at different points, such as foreshadowing at the start of a story; see [constraint solving](constraint-solving.md). ([Compton, So you want to build a generator…](https://galaxykate0.tumblr.com/post/139774965871/so-you-want-to-build-a-generator))

### Randomness

- `7` `GRAM-7` **Replace a grammar library's own random source with your seeded generator.** The original `tracery.js` picks rules by calling `Math.random()` directly, and JavaScript's `Math.random()` can't be seeded; the Node port adds `setRng` to pass in your own generator, so use it, or use a per-shape seed, as CityEngine's `seedian` attribute provides; see [`SEED-1`](randomness.md#SEED-1) and [`SEED-2`](randomness.md#SEED-2). ([Tracery, tracery.js](https://github.com/galaxykate/tracery/blob/master/tracery.js), [tracery-grammar, Making Tracery deterministic](https://github.com/v21/tracery), [CityEngine, seedian](https://doc.arcgis.com/en/cityengine/latest/cga/cga-seedian-attribute.htm), [MDN, Math.random()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/random))
- `6` `GRAM-8` **Randomise the rules, not only their interpretation, when the results must differ in structure.** Random lengths and angles in the interpretation change only the geometry of a plant, while stochastic rules change its branching topology as well. ([Prusinkiewicz and Lindenmayer, chapter 1](https://algorithmicbotany.org/papers/abop/abop-ch1.pdf))
- `5` `GRAM-9` **Tune a Markov name generator's order and smoothing by reading batches of its names.** Too low an order misses syllables, too high an order or too little smoothing copies the training names, and too much smoothing loses their sound; the author recommends generating many names and inspecting them. ([RogueBasin, Names from a high order Markov Process](https://www.roguebasin.com/index.php/Names_from_a_high_order_Markov_Process_and_a_simplified_Katz_back-off_scheme))
- `5` `GRAM-13` **Check the odds of a grammar's branches after each addition, or weight each branch by how many texts it leads to.** If one new option stands beside a list of eight and the two branches are equally likely, the new one appears half the time and the text repeats itself more, although it has more content. Counting what each branch can produce gives every derivation the same chance; keep your own weights where some results should be rarer. [`ITEM-21`](../specific/items/README.md#ITEM-21) is the case where the groups should keep their share. ([Short, Visualizing Procgen Text, Part Two](https://emshort.blog/2016/09/12/visualizing-procgen-text-part-two/), [Dreyfus, Héam and Kouchnarenko, 2013](https://arxiv.org/abs/1311.6606))

### Writing the content

- `6` `GRAM-10` **Write the grammar's word lists in the voice of the hand-written text, theme by theme, and plan for a lot of writing.** Caves of Qud's generated texts sit beside more than 40,000 hand-written words because each theme's lists were written in the same voice. Unexplored's variety comes from thousands of hand-written rules, vignettes and puzzles: a good tool made them quick to write, but generation didn't remove the design work. ([Grinblat and Bucklew, 2017](https://pcgworkshop.com/archive/grinblat2017subverting.pdf), [Boris the Brave, Dungeon Generation in Unexplored](https://www.boristhebrave.com/2021/04/10/dungeon-generation-in-unexplored/))
- `6` `GRAM-11` **Plan generated text for translation from the start, and let the translators control how inserted words, such as names, agree with the sentence.** Koster writes that localization tends to demand static text: much of Ultima Online's dynamically assembled text was removed when the game was localized, which cost its dialogue much of its flavour. Watch Dogs: Legion inserts the names of generated characters into text in about 14 languages, with a system driven by data that the localisation team sets up, so that each line gets the right gendered form. ([Koster, UO's resource system, part 3](https://www.raphkoster.com/2006/06/05/uos-resource-system-part-3/), [Thompson, 2020](https://www.gamedeveloper.com/design/how-watch-dogs-legion-s-play-as-anyone-simulation-works))
- `6` `GRAM-12` **Check generated names on the final text, everywhere players can reach: reject or replace rude results, and compare names, not the numbers that make them.** Elite's authors checked the 256 system names of the galaxy where players start for four-letter words, and threw away a whole galaxy for one system called Arse. Path of Exile dropped the prefix "black" from its monster names in the beta because it too quickly made offensive names. OpenTTD replaces rude beginnings of English town names, and draws again until a name differs from every other town's, comparing the names because several numbers can make the same one. ([Spufford, 2003](https://www.theguardian.com/books/2003/oct/18/features.weekend), [GamesBeat, 2017](https://gamesbeat.com/path-of-exiles-storied-road-to-success/), [OpenTTD 15.3, townname.cpp](https://github.com/OpenTTD/OpenTTD/blob/15.3/src/townname.cpp))

## How to check

- `7` [Jest snapshot testing](https://jestjs.io/docs/snapshot-testing): golden-seed snapshots of each grammar's output catch a changed rule, rule order or random source. Checks `GRAM-7`.
- `5` [Hypothesis](https://hypothesis.readthedocs.io/en/latest/) (Python) or [fast-check](https://fast-check.dev/) (JavaScript and TypeScript): property-based tests that derive many seeds and assert that each derivation stops within its step and size budget and leaves no unexpanded symbols, such as a `#symbol#` with no rules. Checks `GRAM-1`.

## Tools and libraries

- `6` [Tracery](https://github.com/galaxykate/tracery) (Kate Compton): a JavaScript library and language for text grammars written as JSON objects, with modifiers and saved choices, under the Apache 2.0 licence. [tracery.io](https://tracery.io/) links the editor, a zine, the academic paper and works made with it.
- `6` [Using Shape Grammar with PCG in Unreal Engine](https://dev.epicgames.com/documentation/unreal-engine/using-shape-grammar-with-pcg-in-unreal-engine) (Epic Games, Unreal Engine 5.9): the shape grammar of Unreal's PCG framework, which fills a spline or a cross-section with modules: sequences, repeats, weighted random choices such as `{A:2, B:1}` that consider "only modules that still fit in the remaining space", and priority choices such as `<A, B, C>`, with a fence and its gate as the worked example. Fortnite creators get the same grammar in Unreal Editor for Fortnite ([shape grammar in Fortnite](https://dev.epicgames.com/documentation/fortnite/using-shape-grammar-with-pcg-in-fortnite)), where PCG "is editor only", so it shapes an island while it is built, not during play ([PCG overview for UEFN](https://dev.epicgames.com/documentation/fortnite/procedural-content-generation-overview-for-uefn)).
- `6` [CGA Shape Grammar Reference](https://doc.arcgis.com/en/cityengine/latest/cga/cityengine-cga-introduction.htm) (Esri ArcGIS CityEngine 2026.1): the operations and functions of CGA, CityEngine's shape grammar language, such as `split`, `comp`, roof shapes, the occlusion functions `inside`, `overlaps` and `touches`, and probability functions driven by a per-shape seed.
- `5` [tracery-grammar](https://github.com/v21/tracery) (George Buckenham): the Node.js port of Tracery, on npm as `tracery-grammar`, with `setRng` for deterministic output.

## Used in

| Example | How it uses this | Source |
| --- | --- | --- |
| [Unexplored](../examples/unexplored/README.md) | Generates its dungeons with Dormans' PhantomGrammar: graph rewriting rules that build cycles, over 5000 rules split into modules run by recipes (Analysis, with help from the developers) | [Boris the Brave, Dungeon Generation in Unexplored](https://www.boristhebrave.com/2021/04/10/dungeon-generation-in-unexplored/), [Boris the Brave, PhantomGrammar and Ludoscope](https://www.boristhebrave.com/2021/04/02/phantomgrammar-and-ludoscope/), [Dormans, cyclic generation](https://ctrl500.com/tech/handcrafted-feel-dungeon-generation-unexplored-explores-cyclic-dungeon-generation/) |
| [Enter the Gungeon](../examples/enter-the-gungeon/README.md) | Varies its dungeons with graph replacement rules, whose patterns are usually a single room (Analysis) | [Boris the Brave, Graph Rewriting](https://www.boristhebrave.com/2021/04/02/graph-rewriting/) |
| CityEngine | Parish and Müller's 2001 system of that name grew roads, lots and buildings with L-systems; Esri bought Procedural, Pascal Müller's company that sold CityEngine, in 2011, and documents its CGA shape grammar today (Developer and Official data) | [Parish and Müller, 2001](https://cgl.ethz.ch/Downloads/Publications/Papers/2001/p_Par01.pdf), [Esri, Esri Acquires 3D Software Company Procedural](https://www.esri.com/news/releases/11-3qtr/esri-acquires-3d-software-company-procedural.html), [CityEngine, CGA Shape Grammar Reference](https://doc.arcgis.com/en/cityengine/latest/cga/cityengine-cga-introduction.htm) |
| Fitzwilliam Darcy's Dance Challenge | Generates insults for a rhythm game with Tracery (listed on Tracery's home page by its author) | [tracery.io](https://tracery.io/) |
| [Caves of Qud](../examples/caves-of-qud/README.md) | Writes the histories of its sultans with a state machine and a replacement grammar, and makes the text of books from an order-2 Markov chain of words (Developer, Wiki) | [Grinblat and Bucklew, 2017](https://pcgworkshop.com/archive/grinblat2017subverting.pdf), [Caves of Qud wiki, Markov chain](https://wiki.cavesofqud.com/wiki/Markov_chain) |
| [Elite](../examples/elite/README.md) | Writes each system's description by expanding text tokens inside tokens, with the random generator reseeded from the system's seeds so that a system always gets the same text (Analysis; all versions except the BBC Micro cassette and the Electron) | [Moxon, Extended system descriptions](https://elite.bbcelite.com/deep_dives/extended_system_descriptions.html) |
| [Rogue](../examples/rogue/README.md) | Names each kind of scroll anew in every game with a title of 2 to 4 words made of random syllables (Developer, source code of 5.4.4) | [Rogue 5.4.4, init.c](https://github.com/Davidslv/rogue/blob/master/init.c) |
| [OpenTTD](../examples/openttd/README.md) | Builds each town's name from a 32-bit number, taking each part from its table with a different range of the number's bits, and filters rude results | [townname.cpp](https://github.com/OpenTTD/OpenTTD/blob/15.3/src/townname.cpp) |
| [Obsidian](../examples/obsidian/README.md) | Grows every room of a Doom level with a shape grammar of more than 800 rules, each a small before-and-after pattern on a grid of 128 units, applied in passes that start rooms, grow them, sprout new ones and decorate them | [Obsidian v21, grower.lua](https://github.com/GTD-Carthage/Obsidian-Content/blob/Obsidian-v21-20251226/scripts/grower.lua) |
| [Yavalath](../examples/yavalath/README.md) | Ludi named each new game with a Markov chain over letter combinations of up to three characters, learnt from a list of 601 Tolkien-style names; larger lists of Latin and Greek words gave worse names | [Browne, thesis](https://eprints.qut.edu.au/17025/1/Cameron_Browne_Thesis.pdf) |
| [Game-O-Matic](../examples/game-o-matic/README.md) | Builds each game from micro-rhetorics that leave details as non-terminals, whose names start with an underscore, and resolves them at the end to engine components that carry the same tag (Developer, 2012) | [Treanor et al., 2012](https://www.pcgworkshop.com/archive/treanor2012gameomatic.pdf) |
| [METAGAME](../examples/metagame/README.md) | Generates the rules of chess-like games from a stochastic context-free grammar: a probability on every choice point serves as a setting, the piece names are generated first and shared by every production, and constraints redraw a subtree at the first point where it can be checked (Developer, 1993) | [Pell, thesis](https://www.cl.cam.ac.uk/techreports/UCAM-CL-TR-315.ps.gz) |
| [Sure Footing](../examples/sure-footing/README.md) | Derives each sprint's actions from one of several designer-written grammars whose rules carry costs, stopping when the action budget can pay for no more; the 2016 paper prints two of them (Developer) | [Dewsbury et al., 2016](https://pcgworkshop.com/archive/dewsbury2016scalable.pdf), [Thompson, Keep Running](https://www.gamedeveloper.com/design/keep-running-procedural-level-generation-in-sure-footing) |
| [AI Dungeon](../examples/ai-dungeon/README.md) | The open-source release writes the openings of its fantasy and apocalyptic stories with Tracery, in two parts: who the player is, and a first scene that stops mid-sentence for the language model to finish (Developer, source code, 2020) | [grammars/\_\_init\_\_.py](https://github.com/Latitude-Archives/AIDungeon/blob/591f318091f46306d01a5307505534a32bd18024/story/grammars/__init__.py), [fantasy_rules.json](https://github.com/Latitude-Archives/AIDungeon/blob/591f318091f46306d01a5307505534a32bd18024/story/grammars/fantasy_rules.json) |
| [The Annals of the Parrigues](../examples/annals-of-the-parrigues/README.md) | A nested text grammar whose pieces carry tags checked against an evolving world model; provinces are described first and pass their traits to their towns | [Short, appendix, pp. 82 to 83](https://gwern.net/doc/ai/fiction/2015-short-theannalsoftheparrigues.pdf) |
| [Microsoft Flight Simulator](../examples/microsoft-flight-simulator/README.md) | A shape grammar in a text language, compiled to C++, extrudes a building's footprint, splits it into top, sides and bottom, and textures the parts on the player's machine (Developer, paper of 2022 on the general system used for the 2020 game) | [Hollosi et al., 2022](https://s3.amazonaws.com/amz.xcdsystem.com/44ECEE4F-033C-295C-BAE73278B7F9CA1D_abstract_File16562/PaperUpload_22454_0620085101.pdf) |
| [Hammurabi](../examples/hammurabi/README.md) | Each adviser has a grammar of their own, written by one author in that character's voice, in Expressionist, a tool that marks every fragment with tags (Developer) | [Lessard et al., 2017](https://jonathanlessard.net/wp-content/uploads/2017/09/a67-lessard.pdf) |
| [Luanti](../examples/luanti/README.md) | L-system decorations grow trees from rewriting rules while a chunk is generated, since version 5.9 (Official data) | [lua_api.md](https://github.com/luanti-org/luanti/blob/5.18.1/doc/lua_api.md) |
| [Pioneer: a galaxy in open code](../examples/pioneer/README.md) | Names of stars: one of four builders, chosen evenly, joins fragments of words or syllables; dim and far stars get a catalogue number instead (Developer: source code) | [NameGenerator.cpp](https://github.com/pioneerspacesim/pioneer/blob/5aa96504b9c53cd2d27684506f6bbc3e896ef10c/src/galaxy/NameGenerator.cpp) |
| [RimWorld](../examples/rimworld/README.md) | Names of factions in a style for each kind, and descriptions of artworks that retell an event of the colony with the names of the people involved (Wiki, Developer) | [RimWorld Wiki, Factions: Faction naming](https://rimworldwiki.com/wiki/Factions#Faction_naming), [Modding Tutorials/GrammarResolver](https://rimworldwiki.com/wiki/Modding_Tutorials/GrammarResolver) |
| [Veloren](../examples/veloren/README.md) | Names of lakes, forests and peaks: connected areas of one biome are found by flood fill and named by their size, and peaks by their height, such as "Hill", "Crag" or "Mount" (Developer: source code) | [civ/mod.rs](https://gitlab.com/veloren/veloren/-/blob/v0.18.0/world/src/civ/mod.rs) |
| [Voyageur](../examples/voyageur/README.md) | Describes each planet with a grammar whose groups of phrases carry tags, so that later phrases fit earlier ones (Developer) | [Dias, Improv](https://www.procjam.com/tutorials/en/improv/) |
| [Wildermyth](../examples/wildermyth/README.md) | Tags inside hand-written events choose words by the cast: gender, personality, weapon, a lost limb or the biome; a tag can make the same choice through a whole conversation (Wiki, Developer) | [Tag Reference](https://wildermyth.com/wiki/Tag_Reference) |

## Tutorials and further reading

- `7` [Dungeon Generation in Unexplored](https://www.boristhebrave.com/2021/04/10/dungeon-generation-in-unexplored/) (Boris the Brave, 2021): cyclic generation in detail, from the cycle types to the graph rewriting rules and the tile map.
