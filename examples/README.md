# Examples

How real games generate their content. Each page describes one game's generator step by step, names the evidence for every claim (the developers' own words, official data, a wiki, an analysis, or only observation) and the version it applies to, and links the techniques it uses. Example pages describe and don't prescribe: the rules they illustrate are in the [general](../general/README.md) and [content-type](../specific/README.md) guidelines. [Families of games](families.md) shows which games descend from which, and what each changed in generation, as one tree.

## Examples

Grouped by genre, using the genres that each game's Wikipedia article lists, or for a game without one, its store page. A game that fits several groups is in the one closest to how it generates its content, and all its genres are named after it. To find the games that use a technique, see the "Used in" table of its page. Roguelikes are split by two of the [Berlin Interpretation](https://www.roguebasin.com/index.php/Berlin_Interpretation)'s high-value traits: traditional roguelikes are turn-based and played on a grid of tiles; the other roguelikes and roguelites go in the second group.

### Traditional roguelikes

- [Rogue](rogue/README.md) (roguelike): the game the genre is named after, from 1980: a 3 × 3 grid of rooms, some missing, joined by a spanning tree of corridors, and a new level on every visit.
- [NetHack](nethack/README.md) (roguelike): a dungeon of branches and special levels, rooms in free rectangles, the Gnomish Mines from a cellular automaton, mazes, levels written in Lua, and bones files from dead players' games.
- [Angband](angband/README.md) (roguelike): Moria's descendant, which picks a generator for each level from weighted profiles (classic rooms, caverns, labyrinths, lairs), with room templates and vaults in data files.
- [Dungeon Crawl Stone Soup](dungeon-crawl-stone-soup/README.md) (roguelike): a hand-made vault placed first and a weighted layout built around it, from thousands of maps in a level description language, with a seed for every branch.
- [Brogue](brogue/README.md) (roguelike): rooms of many shapes added one at a time, loops where they save the most walking, lakes that never cut the level, and machines with nested locks and keys.
- [Cogmind](cogmind/README.md) (role-playing, roguelike): tunnelers that dig from planned exits, caves from a cellular automaton, hand-drawn prefabs and a seed for every map, as its developer documented them.
- [Caves of Qud](caves-of-qud/README.md) (roguelike, role-playing): a world made in two phases, the simulated histories of its sultans, villages built from abstract to concrete, ruins filled with Wave Function Collapse, and quests from templates.
- [Cataclysm: Dark Days Ahead](cataclysm-dda/README.md) (roguelike, survival horror): an open-source world without edges, made overmap by overmap as the player explores, with cities grown from crossroads, Bézier rivers, roads by path search, special locations in sectors, and local maps from weighted JSON pieces with palettes and nested chunks.
- [HyperRogue](hyperrogue/README.md) (roguelike): an open-source roguelike on the hyperbolic plane, whose world is generated in rings around the player as a tree of cells, with lands that spread from cell to cell, Great Walls placed only in unseen ground, and danger tied to the treasure collected.
- [Shattered Pixel Dungeon](shattered-pixel-dungeon/README.md) (roguelike): an open-source fork of Pixel Dungeon whose floors are built "room first": each floor chooses its rooms, each room states how it may connect, an interchangeable builder lays them out in loops, and each room paints itself; with run-wide queues for rooms and items, and seeds that players can type.
- [Tales of Maj'Eyal](tales-of-maj-eyal/README.md) (roguelike): an open-source roguelike on the T-Engine 4 whose zone files choose a map, monster, object and trap generator for each level, from 17 map generators that include rooms joined in a ring, noise caves, mazes and Wave Function Collapse, with level ranges, egos and random bosses scaled to the zone.

### Action roguelikes and roguelites

- [The Binding of Isaac](the-binding-of-isaac/README.md) (roguelike, action-adventure): floors grown room by room on a small grid, with hand-made rooms placed afterwards.
- [Spelunky](spelunky/README.md) (platformer, roguelike): a solution path through a 4×4 grid of rooms, hand-made room templates with random chunks, and daily seeds.
- [Noita](noita/README.md) (platformer, roguelike): a hand-made map of biomes, filled with hand-drawn herringbone Wang tiles whose pixel colours set materials and spawns, then simulated pixel by pixel as falling sand.
- [Unexplored](unexplored/README.md) (roguelike, action role-playing): cyclic dungeon generation: a plan for the whole run, then each floor built around loops of locks, keys and shortcuts by thousands of graph rules.
- [Enter the Gungeon](enter-the-gungeon/README.md) (bullet hell, roguelite): hand-made flows of rooms varied by rules, filled with hand-made rooms and laid out loops first.
- [Dead Cells](dead-cells/README.md) (roguelike, Metroidvania): a hand-made island of biomes, each with a hand-made graph of its rooms that the generator fills with hand-made rooms whose exits match, then enemies from a budget.
- [Slay the Spire](slay-the-spire/README.md) (roguelike deck-building): act maps from six walks up a grid, room types dealt from a shuffled list, card rarity that catches up after bad luck, and seeds that players share.
- [FTL: Faster Than Light](ftl/README.md) (strategy, roguelike): sectors of beacons on a jittered grid, hand-written text events dealt out by quotas from data files, stores and ships by sector, and a rebel fleet that sweeps across each map.
- [Rogue Legacy](rogue-legacy/README.md) (platform, roguelike, Metroidvania): a castle grown door by door from hand-made rooms, zone by zone, a new castle for every heir unless the Architect locks it, and heirs with random classes, spells and genetic traits; and what Rogue Legacy 2 changed.
- [Hades](hades/README.md) (action roguelike): hand-made chambers drawn for each region and flipped to match the way in, rewards shown on the doors and kept near a target share, boons from pools with prerequisites, and story events picked from a library by requirements and priority.
- [Brotato](brotato/README.md) (shoot 'em up, roguelite): runs of 20 hand-made waves, in which the shop's offers, their tiers and prices are drawn from the wave number and the player's Luck, pools filtered by the character, guaranteed weapons in the first shops, and elite and horde waves in fixed windows.
- [Vampire Survivors](vampire-survivors/README.md) (shoot 'em up, roguelike): hand-made waves for each stage, one a minute, refilled to a minimum and capped, level-up offers drawn by rarity weight with a fourth from Luck, chests of one to five items, and map events whose odds Luck changes.
- [Delver](delver/README.md) (first-person roguelike, dungeon crawler): floors of 4 × 4 hand-made chunks placed by matching exits, rooms built from scratch in the same slots since 2015, cave rooms dug by random walks, loot weighted by the player's stats, and the engine's whole generator released as open source.
- [Balatro](balatro/README.md) (roguelike deck-building): runs from a seed that players can see and type, with a separate random stream for each kind of draw, bosses chosen from those seen least, and shops of jokers, packs and vouchers drawn by weight and rarity.

### Action RPGs and dungeon crawlers

- [Diablo](diablo/README.md) (action RPG): sixteen dungeon levels from four stage generators, each level rebuilt from its seed on every visit, and loot from item levels, affixes and item seeds.
- [Borderlands](borderlands/README.md) (action role-playing, first-person shooter): guns built from weighted parts for each slot, by manufacturer, rarity and level, with names from their parts, from 2009 to Borderlands 4.
- [Path of Exile](path-of-exile/README.md) (action role-playing): items whose modifiers are filtered by item level and base-type tags and drawn by weight, one per group, in tiers; currency items that reroll them in place of gold; and areas laid out from graphs of tiles or rooms.
- [Darkest Dungeon](darkest-dungeon/README.md) (role-playing, roguelike): expedition maps of rooms and corridors built from a few settings for each length, quest type and region, weighted curios and encounters, heroes whose quirks and afflictions build a history, and the sequel's regions of nodes and roads.
- [Realm of the Mad God](realm-of-the-mad-god/README.md) (MMORPG, bullet hell, roguelike): island maps from Voronoi polygons, and the line of map generators that followed them.
- [Cube World](cube-world/README.md) (action RPG): voxel worlds of regions and zones, pieced together from the developer's posts and reverse engineering, with what isn't documented.
- [Veloren](veloren/README.md) (action RPG, voxel): an open-source world simulated before play, with erosion by uplift and the stream power law, rivers and lakes, climate, civilisations with towns and roads, and centuries of economy.
- [Horizon Zero Dawn](horizon-zero-dawn/README.md) (action role-playing, open world): a landscape laid out by hand, dressed during play by a placement system on the GPU that turns painted and baked world maps into a density map per asset and dithers it into plants, rocks, effects, pickups and wildlife, deterministically and around the player.

### Online role-playing games

- [Ultima Online](ultima-online/README.md) (MMORPG): an early generated ecology, in which creatures were spawned from surplus resources and hunted by their needs, the economy of sources and drains that replaced it, and loot from budgets, in a hand-made world shared by thousands of players.
- [Anarchy Online](anarchy-online/README.md) (MMORPG): endless music strung during play from more than 750 recorded samples by the transitions the composers wrote for each one, started on the beat, with a shortest path to the track of a new area or a fight, and fading to silence at regular intervals.

### Shooters

- [Deep Rock Galactic](deep-rock-galactic/README.md) (cooperative first-person shooter): caves carved from hand-made room templates of spheres and planes, roughened by each biome's noise, in destructible terrain, with enemy pools chosen per mission and waves on timers.
- [Left 4 Dead](left-4-dead/README.md) (cooperative first-person shooter): hand-made maps, and an AI Director that decides during play when and where the Infected attack and which items exist, pacing the game from an estimate of each Survivor's intensity.
- [Risk of Rain 2](risk-of-rain-2/README.md) (third-person shooter, roguelike): hand-made stages with variants, and directors that earn credits from a difficulty that grows with time and spend them on chests, shrines, monsters, elites and the teleporter's boss.
- [F.E.A.R.](fear/README.md) (first-person shooter): enemies that plan their moves during play, searching backwards with A* through actions with preconditions and effects that programmers wrote and designers assigned to each kind of character, with squad orders and dialogue written by hand on top.
- [Battlefield: Bad Company and Battlefield 3](battlefield/README.md) (first-person shooters): hand-made terrain textured during play by material shaders that compute their own masks from slope and height and combine them with painted and destruction masks in a fixed order, and undergrowth scattered from the same masks on a jittered grid seeded by each cell; Battlefield 3 caches the result in a virtual texture.
- [.kkrieger](kkrieger/README.md) (first-person shooter, demoscene): a game of 96 KB whose textures, meshes, animation and music are built at start-up from the artists' recipes of operators, with the tools released as open source.
- [Quake III Arena](quake-iii-arena/README.md) (first-person shooter): bot characters whose item and weapon preferences are trees of fuzzy weights written by hand, and a genetic algorithm in the released code that breeds the item weights offline from duels between bots of one character, compared step by step with the bot author's thesis.
- [Unreal](unreal/README.md) (first-person shooter): animated fire, water and ice textures computed while the game runs instead of stored as frames: designers paint sparks and drops in the editor, fire and water textures build each frame from the last while they are on screen, everything wraps so that they tile, a texture takes about 4 KB on disk, and they keep no mipmaps.

### Racing

- [Forza: Drivatars](forza/README.md) (racing): AI drivers that learn how each player drives and race in other players' games, from a patent of 2003 to models trained in the cloud since Forza Motorsport 5, with griefing left out of the training and a layer of designer control between the model and the car.
- [Gran Turismo: GT Sophy](gt-sophy/README.md) (racing): an opponent trained by deep reinforcement learning on PlayStation 4s, with a reward rebuilt until it raced fairly, chosen by tests and test drivers, and shipped in Gran Turismo 7 from a one-month event in 2023 to permanent versions on hundreds of cars.

### Sandbox and survival

- [Minecraft](minecraft/README.md) (sandbox, survival): infinite voxel worlds from density functions, multi-noise biomes and noise caves, and how they changed from 2009 to today.
- [Luanti](luanti/README.md) (voxel game engine, sandbox): the open-source engine formerly called Minetest, with eight map generators that share one pipeline for chunks of 80 nodes, biomes as points in heat and humidity, caves, ores, dungeons and decorations registered as data by each game.
- [Terraria](terraria/README.md) (action-adventure, sandbox): a finite side-view world built by a long, ordered list of generation passes.
- [Starbound](starbound/README.md) (action-adventure, sandbox): a universe of wrapping side-view planets addressed by coordinates, caves from noise with one job each, hand-made dungeon parts and quests planned backwards from a goal.
- [No Man's Sky](no-mans-sky/README.md) (action-adventure, survival): a universe from one seed, with planets generated on demand from noise and voxels, and how updates regenerated it.
- [Rain World](rain-world/README.md) (platform, survival): hand-made rooms filled with creatures that hunt, flee and go home whether or not the player is watching, simulated in full on the screen and more coarsely elsewhere, each built from one number.
- [Rust](rust/README.md) (survival, multiplayer): an island generated anew at every wipe from a seed and a size, split into tiers by the quality of the loot, with hand-made monuments placed by trying many layouts, a ring road and rails that join them, and resources that respawn toward a target mix.

### Simulation

- [Dwarf Fortress](dwarf-fortress/README.md) (construction and management simulation, roguelike, survival): a world built from fields, erosion and rivers, then centuries of simulated history and legends.
- [RimWorld](rimworld/README.md) (construction and management simulation): AI storytellers that deal out raids and other events during play from the colony's wealth, people and recent losses, on a generated planet of hexagonal tiles.
- [Spore](spore/README.md) (god game, life simulation, real-time strategy): creatures that players build and that walk with any body, planets and a galaxy, painting and baking, and procedural music.
- [Elite](elite/README.md) (space trading and combat simulator): eight galaxies of 256 systems from three seed numbers, names from letter pairs, and how the authors chose their galaxies by eye.
- [Elite Dangerous](elite-dangerous/README.md) (space trading and combat): a Milky Way of 400 billion star systems generated from the top down by Stellar Forge, real stars from catalogues as fixed points, planets formed in a simulated disc, 64-bit identifiers from sectors, and planet terrain from noise graphs, replaced in Odyssey.
- [Factorio](factorio/README.md) (construction and management simulation, real-time strategy): an endless map of tiles from noise expressions of position and seed that mods can replace, a predictable start, and ore, enemies and landforms that grow with the distance from it.
- [Townscaper](townscaper/README.md) (city-building game): blocks that the player places on an irregular, endless grid of quads, turned into houses, arches and stairs by Wave Function Collapse, which picks hand-made pieces from the corners that are filled, with no randomness, at every click.
- [OpenTTD](openttd/README.md) (business simulation): the open-source remake of Transport Tycoon Deluxe, with heightmaps from octaves of value noise and the sea level set from a histogram, rivers, towns that grow along their own roads, and names built from tables of parts.
- [KeeperRL](keeperrl/README.md) (dungeon building, roguelike): an open-source dungeon-keeper game whose world map comes from noise cut by shares and cellular automata, with sites placed by distance and difficulty, and each site's level built from a queue of composable level makers, its own map scripting language and settlements built on the remains of others.
- [Creatures](creatures/README.md) (artificial life): norns whose brains and body chemistry are built from a genome, which learn from rewards, punishments and the player's strokes and slaps, and whose children inherit crossed and mutated genomes.
- [Hammurabi](hammurabi/README.md) (simulation, on its itch.io page): three viziers whose reports, advice and decisions come from one tagged grammar each, with tags that a line must have, tags that would be nice, and tags the game reads back as a decision.
- [Space Nerds In Space](space-nerds-in-space/README.md) (cooperative starship bridge simulator): planet textures made offline by the developer, gas giants by moving millions of coloured particles through a field from the curl of noise, earthlike planets from bumps of real elevation data with a sea level set from a histogram, and ring variants made from one texture.

### Strategy

- [Into the Breach](into-the-breach/README.md) (turn-based strategy): hand-made 8 × 8 maps with random forests, sand and mission buildings, missions, objectives and enemy species generated for each island under limits, enemy counts from fixed formulas, and every attack shown in advance so that each turn is a puzzle.
- [Bad North](bad-north/README.md) (real-time tactics): islands assembled by a three-dimensional Wave Function Collapse from more than 300 hand-made tiles, with the houses placed first, a heuristic that keeps the decided part walkable and puts forests where it isn't, a check of each island and a restart when it fails, and a campaign map made of random walks through a graph of nodes, from Oskar Stålberg's own words and Tommy Thompson's analysis.
- [OpenXcom](openxcom/README.md) (turn-based tactics, strategy): the open-source clone of UFO: Enemy Unknown, whose battle maps are joined from hand-made blocks by map scripts in its rulesets, with the craft and the UFO placed first, route nodes for the units, and monthly mission scripts that decide where the aliens strike.
- [Wildermyth](wildermyth/README.md) (tactical role-playing): an overland map of Voronoi tiles, heroes generated with personalities and relationships, story events drawn from a library and cast from the heroes by their traits, heroes who age, change and are scarred, and a legacy that carries them between campaigns.
- [Screeps](screeps/README.md) (MMO real-time strategy, programming): rooms of 50 × 50 tiles from an open-source generator that copies exits from the neighbours, grows walls with a cellular automaton, checks the open ground with a flood fill and places sources, a controller and a mineral; and a persistent world that grows by sectors.
- [Civilization](civilization/README.md) (turn-based strategy, 4X): the series' world generators, from the 1991 game's land built by random walks, its climate passes and resources computed from coordinates, through Civilization IV's map scripts and Civilization V's start regions of equal fertility, to Civilization VII's continents grown on Voronoi cells.
- [Freeciv](freeciv/README.md) (turn-based strategy, 4X): the open-source game in the style of Civilization, with six map generators behind one set of settings, land shares set by ranking the heights, islands grown one at a time for fair starts, and start positions scored by what a city could produce.
- [Unciv](unciv/README.md) (turn-based strategy, 4X): an open-source remake of Civilization V whose 13 map types come from Perlin noise and shape masks, sampled on a cylinder for maps that wrap, with regions of equal fertility for fair starts, scored over three rings, and luxuries and city-states placed by region.
- [Mindustry](mindustry/README.md) (tower defense, real-time strategy): an open-source factory game whose planets are subdivided icosahedra, with one noise field for the globe and every sector, sectors made playable by rooms, paths and a flood fill, and enemy bases and waves set by a sector's threat.
- [0 A.D.](0-ad/README.md) (real-time strategy): an open-source game of ancient warfare whose random maps are JavaScript scripts run in a sandbox with a seeded generator, built from placers, painters and constraints, biomes kept as data, and starts made fair by giving every player the same base.
- [Age of Empires](age-of-empires/README.md) (real-time strategy): the series' random maps, from Age of Empires II's plain-text random map scripts, with lands grown from their origins to their share of the map and fair starts by construction, to the XS scripts of Age of Mythology and Age of Empires III and Age of Empires IV's balanced distribution of resources.
- [Supreme Commander 2](supreme-commander-2/README.md) (real-time strategy): four neural networks that decide whether the computer's platoons fight or flee and what they attack, trained by self-play with random actions and a fitness from before-and-after statistics, an ACU that every platoon fled until the fitness was fixed, aggression set by scaling the inputs, and patches that retrained the networks until 2013.

### Board games

- [Yavalath](yavalath/README.md) (abstract board game): a game whose rules a program wrote: Cameron Browne's Ludi bred new rule sets from 79 known games, repaired, named, timed and judged each one by self-play, and its losing condition grew from a rule that could never fire until one number mutated.

### Puzzle games

- [Simon Tatham's Portable Puzzle Collection](simon-tathams-puzzles/README.md) (puzzle, on its home page): 40 small puzzles, each generated when a game starts from a seed that players can share, by methods its author lists for developers: reverse play, a solver that tweaks a grid until it can finish, or clues removed while the solver still succeeds, under a written policy of fairness.
- [Mini Metro](mini-metro/README.md) (puzzle, strategy): a subway game whose cities grow at random and whose music has no loops: each line plays a note and a rhythm from the city's own series, timed to one clock that also sets when passengers appear and board.
- [The Witness](the-witness/README.md) (puzzle, exploration): an island of more than 650 hand-made puzzles, and one timed section, the Challenge, whose puzzles are generated each time from short random recipes and kept only if a solver finds a solution; two decoy panels in a set are kept only if it finds none.
- [Infinite Refraction](infinite-refraction/README.md) (educational puzzle, research): a version of Refraction whose fraction puzzles are generated offline by an answer set solver, each solvable with only one network of beams, and given in an order chosen from the features of their solutions and a model of the player; tested against the hand-made original with 2,377 players.
- [Linjat](linjat/README.md) (logic puzzle, web): line puzzles generated offline by a solver that imitates players, a generator that adds the least informative dots until that solver can finish, and a pool of hill climbers; a player found that the unique solution was a shortcut, and the generator was changed in May 2019 to close it.
- [Microsoft FreeCell](freecell/README.md) (patience card game, casual; Windows): deals numbered 1 to 32,000, and up to 1 million from Windows XP, each the seed of Microsoft's C library random number generator for one fixed shuffle; kept unchanged across Windows versions and copied by other programs so that numbers stay shareable, and never checked: players and solvers found deal 11982 and about one in 84,000 deals that can't be won.

### Action-adventure

- [Middle-earth: Shadow of Mordor](shadow-of-mordor/README.md) (action-adventure): the Nemesis system, an army of generated orc captains with names, traits, strengths and weaknesses, which promotes the orc who kills the player, brings captains back with scars, and lets each one remember the last meeting; and what Shadow of War added.
- [Watch Dogs: Legion](watch-dogs-legion/README.md) (action-adventure): a London of generated people, each a possible recruit, with a profile filled in on demand, a job, a schedule, relations and memories that the game keeps consistent as the player meets, recruits or harms them.
- [Lenna's Inception](lennas-inception/README.md) (action-adventure): an overworld and Zelda-like dungeons generated from word seeds; the dungeons come from Metazelda, Tom Coxon's open-source library, which locks rooms in key order so every puzzle can be solved, adds loops that keep the puzzle, and gives each room an intensity for the game to spend on enemies.
- [The Last of Us Part II](the-last-of-us-part-ii/README.md) (action-adventure): characters, dogs and horses moved by motion matching: a spring model plans the path, a search picks the recorded frame that best fits pose and path, weights, biases and layers steer it, and a procedural pass of steering, time scaling, clamping and foot IK cleans up; with what it cost in data, memory and stage time.
- [Star Control II](star-control-ii/README.md) (adventure, shoot 'em up): the planets, moons, surfaces, minerals and creatures of 502 hand-placed stars, generated again on every visit from each star's position on the map and each world's position in its orbit, as the released 3DO code shows, with story systems changed by hand after the same draws, a physical model of planets that the designers dropped, and fans who keep every random draw "to preserve the universe".

### Action games

- [Ape Out](ape-out/README.md) (top-down action): a gorilla escapes through generated levels while a simulated jazz drummer improvises: rules pick the next pattern by intensity, density and similarity from a pool that a neural network generated before release, and every kill crashes a cymbal chosen by where it happened on screen.
- [Ballblazer](ballblazer/README.md) (futuristic sports): theme music improvised while the game plays by riffology, which strings together riffs that musicians wrote, each next riff the one of a few random draws that joins most smoothly.
- [Overgrowth](overgrowth/README.md) (action): characters animated from a few hand-keyed poses: code blends them with cubic interpolation, plays walk and run cycles at the speed the character moves, corrects every pose with tilt, balance, foot IK and springy ears and tails, and turns hits and falls into active ragdolls whose joint strength the key frames weight bone by bone, from open-source code.

### Platform and adventure games

- [Canabalt](canabalt/README.md) (endless runner, platform): an endless city of rooftops, built one building at a time as the last one scrolls away, with each gap, width and climb sized from the runner's current speed, a special building every few buildings unless the numbers would make it unfair, and forgiving collision; from the designer's article and two releases of the code.
- [Cloudberry Kingdom](cloudberry-kingdom/README.md) (platform): levels for a fast platformer built one block at a time by a depth-first search that asks a player AI after every block whether the level can still be finished and backs up from dead ends, with obstacles kept off the AI's path, style from preferences and limits on the AI, and thousands of parameters behind one difficulty rating; from the lead programmer's article of 2012, written before release, and a review of the released game.
- [Gibbon: Beyond the Trees](gibbon-beyond-the-trees/README.md) (adventure, platform): procedural animation of a swinging gibbon, which reaches with its arm at right angles to its velocity, built in levels of detail from the centre of mass to the bones, with each flight chosen by scoring random arcs.
- [Heaven's Vault](heavens-vault/README.md) (adventure, archaeological science fiction): conversations offered from over 10,000 written lines by a model of what the player knows, each line valid between what it needs and what makes it redundant, with recent discoveries raised and investigations cut to a shuffled three; artefacts generated on demand from a model of how objects moved around the Nebula, with hand-written "icing" for those whose attributes match; from the writer's posts, two of them from before release.

### Immersive sims

- [Shadows of Doubt](shadows-of-doubt/README.md) (immersive sim, first-person detective stealth game): a city of blocks and buildings with every interior furnished, citizens with homes, jobs, routines and memories, and murders simulated among them, whose clues are what the simulation leaves.

### Interactive fiction

- [Voyageur](voyageur/README.md) (interactive fiction, role-playing, on its itch.io page): a galaxy for each game, and a paragraph for every planet from Improv, a grammar library that keeps the text consistent with a model of the planet.

### Tools and other media

- [ANGELINA](angelina/README.md) (automated game designer, research, 2011 to 2018): small whole games from cooperative coevolution of rules, map and layout judged in simulated play-outs; later versions made Metroidvania games, newsgames themed on The Guardian, and 3D Unity games from a word, with web media and a commentary.
- [Dreams](dreams/README.md) (game creation system, PS4, 2020): sculptures kept as flat lists of simple shapes that add, subtract or colour with a soft blend, evaluated on the GPU into a sparse distance field by hierarchical culling with max-norm bounds, then into clusters of points drawn as splats, as of a 2015 developer talk given after three renderers had been dropped; content made from what players sculpt, with no seed.
- [Game-O-Matic](game-o-matic/README.md) (newsgame authoring tool, 2012 to 2013): small arcade games from a map of nouns joined by verbs, with a micro-rhetoric for each verb, win, lose and structure recipes chosen by scored preconditions, and patches that repair the combination.
- [Gamika fluidic games](gamika/README.md) (game design apps for iOS, research, 2016 to 2018): games kept as values of up to 284 parameters, apps cut down around one game, No Second Chance's generate button that breeds two preset games, filters the children, has a bot play four at eight times speed and keeps the one it nearly wins, and Wevva, the app that shipped, whose inspiration button perturbed a random existing game.
- [METAGAME](metagame/README.md) (game rule generator, research, 1992 to 1993): symmetric chess-like games sampled from a stochastic context-free grammar with a probability at every choice, piece names generated first so that rules can name other pieces, constraints checked where each part is drawn, and a public generator whose games programs must play unseen.
- [Obsidian](obsidian/README.md) (level generator for Doom and Heretic): the open-source continuation of the OBLIGE Level Maker, which grows every room with a shape grammar, cuts the finished rooms into quests with keys and switches, and sets monsters, health and ammo from a simulation of the fights.
- [SpaceEngine](spaceengine/README.md) (universe simulator): real catalogues of stars, planets and galaxies with everything between them generated: stars in a tree ordered by brightness, made on demand with a seed and a name from their address, and a whole generated universe replaced in 0.991, with the old version kept.
