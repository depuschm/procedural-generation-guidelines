# Demos

Interactive demos that the guideline pages embed, so readers learn by changing things while they read. Each demo shows one generator step by step, and one demo can be embedded at different steps on different pages ([ADR-0007](../docs/decisions/0007-interactive-demos-in-the-repository.md)).

| Demo | What it shows | Steps | Sources it implements |
| --- | --- | --- | --- |
| [A world from one function](terrain-pipeline.html) | Side-view terrain built from one function of position: gradient, threshold, jitter, turbulence, heightmap, overhangs, terrain types, caves and depth, caching and cost, a pass that looks at neighbours, and 3D tunnels | 13 | [Tippetts, 3D Cube World Level Generation](https://accidentalnoise.sourceforge.net/minecraftworlds.html) |
| [Rooms on a grid](room-floors.html) | A dungeon floor grown room by room on a grid, with dead ends, a boss room, a hidden room and special rooms | 9 | [Boris the Brave, Dungeon Generation in Binding of Isaac](https://www.boristhebrave.com/2020/09/12/dungeon-generation-in-binding-of-isaac/) |
| [Rooms and mazes](rooms-and-mazes.html) | A dungeon of rooms and winding corridors: scatter rooms, fill the gaps with mazes, connect the regions with a spanning tree and a few extra doors, then fill the dead ends back in | 7 | [Nystrom, Rooms and Mazes: A Procedural Dungeon Generator](https://journal.stuffwithstuff.com/2014/12/21/rooms-and-mazes/) |
| [Rogue's nine rooms](rogue-levels.html) | Rogue 5.4.4's level layout: a 3 × 3 grid of cells, some left empty, a room in every other cell, dark rooms and mazes by depth, a spanning tree of links between cells and a few extra ones, doors, corridors with one jog, and hidden doors and corridors | 9 | [Rogue 5.4.4, rooms.c](https://github.com/Davidslv/rogue/blob/master/rooms.c) and [passages.c](https://github.com/Davidslv/rogue/blob/master/passages.c) |
| [Brogue's rooms, loops and lakes](brogue-levels.html) | Brogue CE 1.15.1's level layout: rooms of many shapes, each designed on its own sheet and slid until a door meets a wall, doorways opened where the walk around is long, doors or open gaps, and lakes placed only where they cut nothing off | 8 | [Brogue CE 1.15.1, Architect.c](https://github.com/tmewett/BrogueCE/blob/v1.15.1/src/brogue/Architect.c) |
| [Rooms that fit a hand-made graph](dead-cells-rooms.html) | Dead Cells' levels: a hand-made graph for a biome, a pool of hand-made rooms tagged by purpose and exits, random rooms tried until one fits, then only the rooms whose exits match, the rooms joined, and monsters from a budget set by the length of the combat rooms, with rules for each kind | 8 | [Bénard, Building the Level Design of a procedurally generated Metroidvania](https://www.gamedeveloper.com/design/building-the-level-design-of-a-procedurally-generated-metroidvania-a-hybrid-approach-) and [his later comments](https://deepnight.net/tutorial/the-level-design-of-dead-cells-a-hybrid-approach/) |
| [Caves from cellular automata](cellular-automata.html) | Random fill, the 4-5 rule and its open-space variant, regions found by flood fill, keeping or connecting them, and a neighbouring chunk | 8 | [RogueBasin, Cellular Automata Method for Generating Random Cave-Like Levels](https://www.roguebasin.com/index.php/Cellular_Automata_Method_for_Generating_Random_Cave-Like_Levels) and [the PCG book, chapter 3](https://www.pcgbook.com/chapter03.pdf) |
| [Caves from noises with one job each](karst-caves.html) | Starbound's "karst" caves: cave layers with a minimum spacing, one noise each for where a cave runs, its ceiling, its floor and its tilt, tapered ends, tall chambers, worm caves, and sampling around a circle so the world wraps | 9 | [Chucklefish, October 27th – Caves](https://playstarbound.com/october-27th-caves/) |
| [A planet in layers](starbound-layers.html) | Starbound's planets: the size class, the stack of layers from space to the core, the primary biome and its threat tier, secondary biomes and sub-biomes with the wiki's shares, underground layers chosen apart from the surface, cave biomes, and the number of major dungeons | 8 | [Starbounder wiki, Layer](https://starbounder.org/Layer), [Planets](https://starbounder.org/Planets) and [Biome](https://starbounder.org/Biome) |
| [Points, cells and a map graph](sampling-and-voronoi.html) | Random, jittered and Poisson-disc points, Delaunay triangles, Voronoi cells, Lloyd relaxation, the dual graph and a small island | 8 | [Bridson, Fast Poisson Disk Sampling in Arbitrary Dimensions](https://www.cs.ubc.ca/~rbridson/docs/bridson-siggraph07-poissondisk.pdf) and [Patel, Polygonal Map Generation for Games](https://theory.stanford.edu/~amitp/game-programming/polygon-map-generation/) |
| [Wave Function Collapse](wave-function-collapse.html) | The simple tiled model: tiles and rules, the wave, observing the least uncertain cell, propagation, contradictions with restart or backtracking, and weights | 8 | [Gumin, WaveFunctionCollapse](https://github.com/mxgmn/WaveFunctionCollapse) and [Boris the Brave, Wave Function Collapse Explained](https://www.boristhebrave.com/2020/04/13/wave-function-collapse-explained/) |
| [Plants from rewriting rules](l-systems.html) | L-systems: rewriting, the turtle, brackets, the book's plants, seeded stochastic productions, a forest, and signals that look at their neighbours | 8 | [Prusinkiewicz and Lindenmayer, The Algorithmic Beauty of Plants, chapter 1](https://algorithmicbotany.org/papers/abop/abop-ch1.pdf) |
| [Mazes from random walks](mazes.html) | Perfect mazes as spanning trees: a random walk (Aldous-Broder), Wilson's algorithm, the recursive backtracker, Prim's and Kruskal's, the bias of binary tree and sidewinder, and the dead ends each one leaves | 8 | [Buck, Maze Generation: Algorithm Recap](https://weblog.jamisbuck.org/2011/2/7/maze-generation-algorithm-recap) |
| [Raindrops that move the ground](hydraulic-erosion.html) | Droplet erosion on a heightmap: one drop and its path, picking up and depositing sediment, evaporation, thousands of drops, before and after, the parameters and the cost | 8 | [McDonald, Simple Particle-Based Hydraulic Erosion](https://nickmcd.me/2020/04/10/simple-particle-based-hydraulic-erosion/) |
| [A level from a path and room templates](spelunky-rooms.html) | A Spelunky-style level: a solution path through a 4 × 4 grid, room types with the exits the path needs, side rooms, templates, obstacle chunks, chance tiles and placement rules | 8 | [Kazemi, Spelunky Generator Lessons](https://tinysubversions.com/spelunkyGen/) |
| [Sentences from a grammar](text-grammars.html) | A Tracery-style text grammar: symbols and rules, one choice, recursion, modifiers, saved choices, variety, weights, avoiding repeats and a depth limit | 9 | [Compton, Tracery](https://github.com/galaxykate/tracery) |
| [A seamless world from hand-made tiles](herringbone-wang-tiles.html) | Wang tiles on a square grid, then 2:1 tiles in a herringbone pattern: edge constraints, the order of the fill, variants, a world and its tile set | 8 | [Barrett, Herringbone Tiles](https://nothings.org/gamedev/herringbone/herringbone_tiles.html) |
| [A world where every pixel falls](falling-sand.html) | Falling sand: materials, the sand rule, updating from the bottom up, liquids, density, fire and steam, chunks that sleep, and a seeded cave run frame by frame | 8 | [80 Level, Noita: a Game Based on Falling Sand Simulation](https://80.lv/articles/noita-a-game-based-on-falling-sand-simulation) and [Bittker, Making Sandspiel](https://maxbittker.com/making-sandspiel/) |
| [An organic grid of quads](townscaper-grid.html) | Townscaper's irregular grid: a hexagon of triangles, random pairs merged, every piece split into quads, relaxation by averaging and towards squares, patches that fill the plane, relaxation across the seams, and a small town on the grid | 8 | [Boris the Brave, Townscaper Grid](https://boristhebrave.com/docs/sylves/1/articles/tutorials/townscaper.html) |
| [Rain and rivers from one wind](rainfall-and-rivers.html) | Mapgen4's climate: elevation, regions sorted along the wind, moisture from upwind, mountains that limit what the air holds, rainfall and the rain shadow, the way downhill, flow, and rivers as wide as their flow | 8 | [Patel, Mapgen4: rainfall](https://simblob.blogspot.com/2018/09/mapgen4-rainfall.html) and [mapgen4's source code](https://github.com/redblobgames/mapgen4) |
| [Loot, one roll at a time](loot-tables.html) | Loot in the style of Diablo II: weighted drop tables with nested tables, the item level from the monster, the rarity roll, affixes filtered by item level with at most one per group, value ranges, names, and a thousand kills | 9 | [The Arreat Summit, Magic Items](https://classic.battle.net/diablo2exp/items/magic.shtml) and [Minecraft Wiki, Loot table](https://minecraft.wiki/w/Loot_table) |
| [A gun from parts](borderlands-guns.html) | Borderlands 2's guns with invented parts: the drop roll, weighted pools down to a balance, the item level, a list of weighted parts for each slot with level ranges, the body setting the manufacturer, rarity setting the extras, damage growing by 1.13 per level, and the name from the parts | 9 | [BLCMods, Understanding Item and Weapon Parts Definitions](https://github.com/BLCM/BLCMods/wiki/Understanding-Item-and-Weapon-Parts-Definitions) and [GameBanshee, Hellquist on loot](https://www.gamebanshee.com/news/112395-borderlands-2-creative-director-on-loot.html) |
| [Legs that find their own steps](procedural-walk.html) | Procedural walking: a bone chain, FABRIK, following a target, joint limits, planted feet that step when too far from home, legs taking turns, a body over uneven ground, and a creature from the seed | 8 | [Aristidou and Lasenby, FABRIK](https://www.andreasaristidou.com/publications/papers/FABRIK.pdf) and [WeaverDev, Procedural animation tutorial](https://weaverdev.io/projects/proc-anim-tutorial) |
| [A galaxy from three numbers](galaxy-from-seed.html) | The technique behind Elite's universe: three seed numbers, the twist, position and properties read from seed bits, names from letter pairs, a galaxy of 256 systems and the next galaxy by rotating the bits, with its own seeds and letter pairs | 8 | [Moxon, Twisting the system seeds](https://elite.bbcelite.com/deep_dives/twisting_the_system_seeds.html) and [Bell, Text Elite](http://www.elitehomepage.org/text/index.htm) |
| [Trees that grow into empty space](space-colonization.html) | The space colonization algorithm: attraction points in an envelope, each influencing its closest node, growth along the mean direction, points removed at the kill distance, the pipe model, the parameters, envelopes, and trees competing for space | 10 | [Runions, Lane and Prusinkiewicz, Modeling Trees with a Space Colonization Algorithm](https://algorithmicbotany.org/papers/colonization.egwnp2007.pdf) |
| [Box puzzles that can always be solved](box-puzzles.html) | Box-pushing levels from 3 × 3 templates, a reverse search that pulls the boxes away from the goals, the farthest position by box lines, goal placements, scoring, solving forwards, a playable level and a set sorted by difficulty | 10 | [Taylor and Parberry, Procedural Generation of Sokoban Levels](https://ianparberry.com/pubs/GAMEON-NA_METH_03.pdf) |
| [Two ways to make a texture](textures.html) | Noise, turbulence and marble as functions of position, tiling by making every stage periodic, then synthesis from an example pixel by pixel, the window size, and the failures | 10 | [Perlin, An Image Synthesizer](https://doi.org/10.1145/325165.325247) and [Efros and Leung, Texture Synthesis by Non-parametric Sampling](https://people.eecs.berkeley.edu/~efros/research/EfrosLeung.html) |
| [Sound from a few numbers](sound-effects.html) | Sound effects from a waveform, an envelope and a slide, presets that draw them from ranges, variations, then random notes kept in a scale, a melody and a change of mood | 8 | [DrPetter, sfxr](https://www.drpetter.se/project_sfxr.html) |
| [Quests that grow from a reason](quest-generator.html) | A quest grammar: a character's motivation, a strategy for it, actions expanded by rules under the world's conditions, sub-quests, a depth limit, the quest tree, and the quest read out as sentences | 10 | [Doran and Parberry, A Prototype Quest Generator](https://ianparberry.com/pubs/pcg2011.pdf) |
| [Three storytellers, one colony](rimworld-storyteller.html) | RimWorld's AI storytellers: threat points from a toy colony's wealth and colonists, the difficulty and adaptation, Cassandra's on and off phases, Phoebe's quiet phases, Randy's weighted rolls, raiders bought with the points, and the three side by side | 10 | [RimWorld Wiki, AI Storytellers](https://rimworldwiki.com/wiki/AI_Storytellers), [Raid points](https://rimworldwiki.com/wiki/Raid_points) and [Raider](https://rimworldwiki.com/wiki/Raider) |
| [Levels by search: one winner, or the best of every kind](map-elites.html) | A genome of bits, a level and its score, mutation and a plain evolutionary loop, then MAP-Elites: two measures, a map of cells, a random start, one child at a time, and the elites | 12 | [Mouret and Clune, Illuminating search spaces by mapping elites](https://arxiv.org/abs/1504.04909) and [PCG book, chapter 2](https://www.pcgbook.com/chapter02.pdf) |
| [New names from old ones](markov-names.html) | A Markov chain over letters: counts per context, start and end markers, generation letter by letter, the order, a prior, back-off to shorter contexts, a filter for copies, and tuning | 10 | [RogueBasin, Names from a high order Markov Process](https://www.roguebasin.com/index.php/Names_from_a_high_order_Markov_Process_and_a_simplified_Katz_back-off_scheme) |
| [New board games, judged by playing themselves](board-games.html) | Board games in the manner of Ludi: a tree of rules, players that search a few moves ahead, self-play, measures such as balance and drama, a score, crossover and mutation of rule trees, the best and worst games found, and a game to play | 12 | [Browne, Evolutionary Game Design](https://evolution.sigevo.org/issues/pdf/SIGEVOlution0602.pdf) and [PCG book, chapter 6](https://www.pcgbook.com/chapter06.pdf) |

## The demo contract

Every demo follows these rules, and `npm test` ([`scripts/test_demos.mjs`](../scripts/test_demos.mjs)) checks the ones marked *(tested)*.

### Files

- One self-contained HTML file per demo: `demos/<name>.html`. No external scripts, fonts, images or network requests, and no cookies or storage.
- It works when opened directly from the file system, on the website, and embedded in a page.
- The main drawing is a `<canvas id="view">` with an `aria-label` that describes the current step. *(tested)*
- The footer cites the sources the demo implements, with links. Summarise in your own words: don't copy code or text from them.

### Determinism

- **All generation randomness comes from the seed**, through the demo's own PRNG or hash. Never use `Math.random()` in generation. Picking a new random seed name is the only place where non-seeded randomness is allowed.
- **The same address gives the same pixels**, every time, in the same browser. *(tested)*
- Different seeds give different results. *(tested)*

### State in the address

The address hash holds the whole state, as URL-encoded `key=value` pairs, so a copied link reproduces the exact result:

| Key | Meaning |
| --- | --- |
| `seed` | The seed, any text |
| `step` | The current step, **numbered from 1** |
| `steps` | Optional: a range such as `3-5`. Only these steps get buttons, and Previous/Next stay inside the range |
| `embed` | `1` for the compact embedded layout (below) |
| `more` | `1` to open "More" in the compact embedded layout |
| `theme` | Optional: `light` or `dark`, overriding the system preference, so an embedded demo matches the website's theme toggle |
| *other keys* | The demo's own settings, such as `freq` or `level`. Missing or invalid values fall back to the defaults, clamped to their range |

The demo updates the hash with `history.replaceState` as the reader changes things, and listens for `hashchange`. It never changes the query string (the part before `#`): on the website, an embedded demo gets `?from=` and `fromtitle=` there, the page and embed it sits in. *(tested)*

### Embedded layout (`embed=1`)

Embedded demos are **compact**: the page's own paragraph does the explaining, so the frame shows the picture and the few things a reader needs to try the step, and keeps the rest one click away. A compact embed keeps the paragraph it illustrates on screen.

- Hide everything marked `data-full-only`: at least the title, introduction, notes, gallery and footer. *(tested)*
- **The picture** spans the frame's width, with its height capped at 450 pixels: wide pictures scale down, and square ones are centred.
- **Under the picture**, in this order:
  1. One row with the step buttons of the `steps` range and Previous/Next.
  2. **A caption**: the step's number and title in bold, and at most one short sentence. The full step text moves behind "More".
  3. **At most two key controls** for the current step, inline. Which ones depends on the step: the control that changes what the step is about. That can be "show the inside" or a view switch where they make the step's idea visible, or a legend where the picture needs one to be read.
  4. **A "More" toggle**, a button with `data-more-toggle` and `aria-expanded`, that opens everything else inside the frame: the full step text, the legend, the seed, the other controls, "show the inside" and any view switches. `more=1` in the address opens it, and the address follows the toggle. *(tested)*
  5. **One credit line** with the source and an **"Open full demo"** link (`target="_blank"`) to the same file with the current state, without `embed`, `steps` and `more`. *(tested: the link has `data-open-full`)*
- **Height**: collapsed, at most **660 pixels tall at 700 pixels wide**, and the same height for every step of the range where possible, so the page doesn't jump while the reader steps through. *(tested)*
- Post the page's height to the parent whenever it changes, including when "More" opens and closes, so the website can size the frame without scroll bars: `parent.postMessage({ type: "pgg-demo:height", height }, "*")`, using a `ResizeObserver`. *(tested)*
- Keep the compact layout usable at 390 pixels wide and with a keyboard: the steps, the key controls and "More" must all be reachable.

### Test hook

After every render, set `window.pggDemo = { steps: <number of steps>, step: <current step, from 1>, rendered: <a counter that increases on every render> }`. *(tested)*

### Quality

- One idea per step, with a plain-English explanation of one to four sentences.
- A way to "show the inside": the field, queue or state that drives the current step.
- Light and dark mode, with a three-way **Auto / Light / Dark** switch at the top right of the full page, which stays there however long the title is (a long title wraps beside it, and on a phone the switch sits above the title) *(tested)*: Auto follows the system and writes nothing, Light and Dark write `theme` to the address, and the canvas palette follows the switch as well as the page. The switch is full-page only (`data-full-only`), because embedded demos take the theme from the website. Labelled controls, `aria-pressed` on step buttons, arrow keys to change step, and no horizontal scrolling at 390 pixels wide.
- Keep a full render fast. Show how long it took where cost is part of the lesson.

## Embedding

See [CONTRIBUTING.md](../CONTRIBUTING.md#5-demos) for the Markdown that embeds a demo in a page. On the website, a small script ([`scripts/build_site.py`](../scripts/build_site.py) writes it to `assets/demos.js`) loads the demo when the reader scrolls to it, passes the website's theme, and sizes the frame.

On the website, every embed has a stable anchor (`#demo-1`, `#demo-2`, … in page order), and so does every plain link to a demo, such as those in the demo tables and in "Start here" (`#demo-link-1`, …). The build adds a small script to every demo it publishes. "Open full demo", or a plain link, then opens the full demo with the address of the page and the embed or link it came from, and the full demo shows **"← Back to *page*"**, which returns to that spot. Links from one demo to another keep the way back. The link appears only when the demo was opened from a page of the website, and only for addresses on the website itself. The demo files in this folder don't contain the script; it is `DEMO_BACK_JS` in [`scripts/build_site.py`](../scripts/build_site.py).
