# Demos

Interactive demos that the guideline pages embed, so readers learn by changing things while they read. Each demo shows one generator step by step, and one demo can be embedded at different steps on different pages ([ADR-0007](../docs/decisions/0007-interactive-demos-in-the-repository.md)).

Every demo carries a label that says how much of it comes from the sources ([ADR-0008](../docs/decisions/0008-every-demo-says-what-it-is.md)). The demo itself says it in more detail, right under its introduction, and its footer has the sources. Every demo also has a score from 1 to 10 ([criteria](../RANKING.md#scoring-demos)), and the best ones come first in each topic. Demos that no longer teach enough are in the [archive](#archive) at the end of the overview.

<!-- overview -->

- **How the game does it** (174 demos): The rules are those of a real game or program, known from its code, its data or a careful analysis. The setting is often ours, and where a number is ours too, the demo says so.
- **How the game does it, in outline** (189 demos): The makers describe what their game does, step by step or in a few sentences, but not the exact rules. We filled the gaps, and the demo says with what.
- **A known method** (109 demos): The steps follow a paper, an article or a well-known technique, as its source describes it.
- **Our own question** (147 demos): The demo takes one idea from a source and then asks something of its own. The rules and counts are ours, so it tells little about the game it names.

## Demos by kind of content

### Items and loot

13 demos. The guidelines: [Items and loot](../specific/items/README.md).

| Score | Demo | What you learn | Label | Game page |
| --- | --- | --- | --- | --- |
| 9 | [Shake it once more](shake-it-once-more.html) | What it costs to get a wished item by running parts of its generator again, tool by tool. | How the game does it | [Path of Exile](../examples/path-of-exile/README.md) |
| 8 | [Weapons bred from what the player fires](weapon-evolution.html) | How a game breeds new weapons from the ones a player fires most, without asking for any rating. | How the game does it | [Galactic Arms Race](../examples/galactic-arms-race/README.md) |
| 8 | [A deck that exists only once](a-deck-that-exists-only-once.html) | How a program can make decks that all differ and can still all be played. | How the game does it, in outline | [KeyForge](../examples/keyforge/README.md) |
| 7 | [A gun from parts](borderlands-guns.html) | How Borderlands 2 builds a gun: kind and rarity by weight, then one part for each slot. | How the game does it | [Borderlands](../examples/borderlands/README.md) |
| 7 | [Twenty places, and every morning the toys sit somewhere else](twenty-places-every-morning.html) | How chance can lay out a whole board in every round while the player's choices still decide the result. | How the game does it, in outline | [Luck be a Landlord](../examples/luck-be-a-landlord/README.md) |
| 7 | [Loot, one roll at a time](loot-tables.html) | How a monster's drop is made roll by roll: table, item level, rarity, bonuses, values and name. | A known method | [Diablo](../examples/diablo/README.md), [Path of Exile](../examples/path-of-exile/README.md) |
| 7 | [What the bulb does while it waits](what-the-bulb-does-while-it-waits.html) | A small chance can ruin most players although the average is fine; a fixed count or income helps. | Our own question | [Luck be a Landlord](../examples/luck-be-a-landlord/README.md) |
| 6 | [A shop that follows the wave and your Luck](brotato-shop.html) | How Brotato's shop rolls its offers: better tiers open with the waves, and Luck stops at a cap. | How the game does it | [Brotato](../examples/brotato/README.md) |
| 6 | [An offer that knows your town](an-offer-that-knows-your-town.html) | Leaving useless choices out of random offers costs little variety; picking the helpful ones makes games alike. | How the game does it, in outline | [Against the Storm](../examples/against-the-storm/README.md) |
| 6 | [Every stat has a price: one budget for items, skills and monsters](stat-budget.html) | How one unit of strength, priced for every stat, balances items, skills and monsters at each level. | How the game does it, in outline |  |
| 6 | [The jar that swaps the labels](the-jar-that-swaps-the-labels.html) | One item that scrambles all learned names keeps players guessing: on average they know half, however many kinds. | Our own question | [ToeJam & Earl](../examples/toejam-and-earl/README.md) |
| 6 | [What goes with the gherkins?](what-goes-with-the-gherkins.html) | One of three offers is a real choice only if its worth depends on what you already have. | Our own question |  |
| 5 | [A pillow fight on a footbridge](a-pillow-fight-on-a-footbridge.html) | Why prices on single parts leave bargains when strengths multiply, and why fair prices depend on the ground. | Our own question | [Impossible Creatures](../examples/impossible-creatures/README.md) |

### Vegetation

14 demos. The guidelines: [Vegetation](../specific/vegetation/README.md).

| Score | Demo | What you learn | Label | Game page |
| --- | --- | --- | --- | --- |
| 10 | [How a grain of seed grows its tree](a-tree-that-carries-its-plan.html) | How sixty switches in a seed, four short programs that call each other, decide what tree grows from it. | How the game does it | [The Powder Toy](../examples/the-powder-toy/README.md) |
| 9 | [The bean that keeps asking](the-bean-that-keeps-asking.html) | How a climbing plant grows: try a random piece, keep it if there's room and something to hold. | How the game does it | [Cloud Gardens and Planter](../examples/cloud-gardens/README.md) |
| 9 | [What happens to an edit when the branch is gone?](edits-that-outlive-the-branch.html) | What becomes of a change by hand when the rules that grow the plant change afterwards. | How the game does it | [SpeedTree](../examples/speedtree/README.md) |
| 9 | [A wood that closes behind the road](placement-passes.html) | Keep everything you placed in a list and only leave things out: then the road can move every day. | How the game does it, in outline | [Ghost Recon Wildlands](../examples/ghost-recon-wildlands/README.md) |
| 8 | [A tree from a few columns of numbers](a-tree-from-columns.html) | How a small table, with one column for each level of branches, describes a whole kind of tree. | How the game does it | [Sapling Tree Gen](../examples/sapling-tree-gen/README.md) |
| 8 | [Stand-ins first, then the view, then the detail](stand-ins-first.html) | How to plan a scene with cheap boxes, choose the view, and only then build what it shows. | How the game does it | [Infinigen](../examples/infinigen/README.md) |
| 8 | [Trees that grow into empty space](space-colonization.html) | How a tree grows towards scattered points and fills a crown without being told where to branch. | A known method |  |
| 7 | [A field of grass made blade by blade](grass-blades.html) | How a game makes each blade of grass while drawing, from a grid and three small maps. | How the game does it, in outline | [Ghost of Tsushima](../examples/ghost-of-tsushima/README.md) |
| 7 | [Density maps turned into plants](density-dithering.html) | How Horizon Zero Dawn plants forests: maps give a density, and a repeated pattern of points becomes plants. | How the game does it, in outline | [Horizon Zero Dawn](../examples/horizon-zero-dawn/README.md) |
| 7 | [Plants that compete, and a forest with an edge](forest-viability.html) | How plants get their places: a score for every spot, then a contest where plants stand too close. | How the game does it, in outline | [Far Cry 5](../examples/far-cry-5/README.md) |
| 7 | [One stroke paints everywhere](one-stroke-paints-everywhere.html) | Painting a world by climate is quick, but each stroke also changes far places with the same climate. | Our own question | [Star Citizen](../examples/star-citizen/README.md) |
| 7 | [One tree in ten](one-tree-in-ten.html) | How to store corrections by hand so that they still hit the right tree after the rules change. | Our own question | [Just Cause](../examples/just-cause/README.md) |
| 7 | [The path that grew over](the-path-that-grew-over.html) | A coarse plant map loses paths narrower than its cells; keeping the path as a line saves it. | Our own question | [Just Cause](../examples/just-cause/README.md) |
| 7 | [What the bushes hide](what-the-bushes-hide.html) | How to keep bushes from hiding rocks: check from the rider's eye at the stopping distance. | Our own question | [Pacific Drive](../examples/pacific-drive/README.md) |

### Procedural animation

22 demos. The guidelines: [Procedural animation](../specific/animation/README.md).

| Score | Demo | What you learn | Label | Game page |
| --- | --- | --- | --- | --- |
| 10 | [The recording that falls over](the-recording-that-falls-over.html) | A simulated body can’t simply play a recording: it looks at itself all the time and asks for other angles. | A known method | [DeepMimic](../examples/deepmimic/README.md) |
| 10 | [Who closes the lips?](who-closes-the-lips.html) | Why overlapping mouth shapes never quite close the lips, and why a rule must have the last word. | A known method | [Cyberpunk 2077](../examples/cyberpunk-2077/README.md) |
| 9 | [A good grip in the wrong place](a-good-grip-in-the-wrong-place.html) | How fingers close round any shape, joint by joint, and why the hand should hardly move for it. | How the game does it, in outline | [Lone Echo](../examples/lone-echo/README.md) |
| 9 | [Legs that find their own steps](procedural-walk.html) | How legs walk without animation: a foot stays put until the body is too far away, then steps. | A known method |  |
| 9 | [One chain, five ways to reach](ik-solvers.html) | Five ways to bend a chain of bones so that its end touches a target, and their speeds. | A known method |  |
| 8 | [It has no legs, it pulls itself along](it-has-no-legs-it-pulls.html) | How a bunch of balls without legs moves by pulling, and why it's helpless where there is nothing to hold | How the game does it, in outline | [Carrion](../examples/carrion/README.md) |
| 8 | [A walk that keeps its balance](simbicon-walk.html) | How a simulated body walks and keeps its balance by putting the next foot where it is falling. | A known method |  |
| 8 | [Hold on to your hat](hold-on-to-your-hat.html) | How a pushed body can stagger, hold on and fall without a recording, and return to its walk. | A known method | [Euphoria](../examples/euphoria/README.md) |
| 7 | [A run from four key poses](few-keys-runner.html) | How a run is made from four drawn poses, with code adding pace, hop, lean, ground and tumbling. | How the game does it | [Overgrowth](../examples/overgrowth/README.md) |
| 7 | [A big creature moved by layers in a fixed order](creature-layers.html) | How a big animal's hand-made walk is fitted to the ground by small corrections in a fixed order. | How the game does it, in outline | [The Last Guardian](../examples/the-last-guardian/README.md) |
| 7 | [A creature from poses, layers and a little chance](poses-and-layers.html) | How a few movements come to look alive: shuffled loops, small movements on top, and a little chance. | How the game does it, in outline | [Petz](../examples/petz/README.md) |
| 7 | [A flat walk, bent](a-flat-walk-bent.html) | How a walk made for flat floors gets over walls: find each landing early, bend the step. | How the game does it, in outline | [Spyder](../examples/spyder/README.md) |
| 7 | [Gestures from the words of a line](gestures-from-words.html) | How a program chooses hand gestures from the words of a line and finds the right moment. | How the game does it, in outline | [Assassin's Creed Odyssey](../examples/assassins-creed-odyssey/README.md) |
| 7 | [Motion matching, step by step](motion-matching.html) | How a game picks, frame by frame, the recorded movement that best fits the pose and the path. | How the game does it, in outline | [The Last of Us Part II](../examples/the-last-of-us-part-ii/README.md) |
| 7 | [No beer mat needed](no-beer-mat-needed.html) | How a body with uneven legs finds a believable stand by adding up weights, without a simulation. | How the game does it, in outline | [Species](../examples/species-alre/README.md) |
| 7 | [Planned footholds: the next step comes first](planned-footholds.html) | How a wobbly walk arises: plan the next foothold first, and let springs pull the body after it. | How the game does it, in outline | [Grow Home](../examples/grow-home/README.md) |
| 7 | [Planning a swing through the trees](swing-planner.html) | How a game plans each swing of an ape: guess many arcs, refine them, keep the best one. | How the game does it, in outline | [Gibbon](../examples/gibbon-beyond-the-trees/README.md) |
| 7 | [The code walks, the body follows](body-on-a-leash.html) | How a game answers the stick exactly although recorded strides move the body: the body follows a point. | How the game does it, in outline | [For Honor](../examples/for-honor/README.md) |
| 7 | [The owl blinks at the comma](the-owl-blinks-at-the-comma.html) | How a program decides from voice and words when a talking face blinks and lifts its brows. | How the game does it, in outline | [Cyberpunk 2077](../examples/cyberpunk-2077/README.md) |
| 7 | [The hop that was good enough](the-hop-that-was-good-enough.html) | A body that is paid for likeness may settle for a hop, unless tries that stray are stopped. | Our own question | [DeepMimic](../examples/deepmimic/README.md) |
| 6 | [A body of springs that many systems push](huddle-core.html) | How INSIDE moves its final creature: springs hold a body together, many systems push it, limbs only follow. | How the game does it, in outline | [INSIDE](../examples/inside/README.md) |
| 6 | [Lanterns that pull themselves along](lanterns-that-pull-themselves-along.html) | How a body without legs can pull itself along, and which rules for its arms keep it moving. | Our own question | [Carrion](../examples/carrion/README.md) |

### Textures and sprites

22 demos. The guidelines: [Textures and sprites](../specific/textures/README.md).

| Score | Demo | What you learn | Label | Game page |
| --- | --- | --- | --- | --- |
| 9 | [One mountain, seen from far and near](one-mountain-from-far-and-near.html) | Why a mountain of snow and meadow can look like gravel from space, and how storing its variation repairs that. | How the game does it, in outline | [Star Citizen](../examples/star-citizen/README.md) |
| 9 | [Swirls from curl noise on a sphere](curl-noise.html) | How noise makes swirls like a gas giant's: turn its slope arrows sideways and let coloured dots drift. | A known method | [Space Nerds In Space](../examples/space-nerds-in-space/README.md) |
| 8 | [A crowd from one grey picture](crowd-from-one-picture.html) | How Left 4 Dead 2 gives a horde many looks: one grey picture, colour tables and random stains. | How the game does it | [Left 4 Dead 2](../examples/left-4-dead-2/README.md) |
| 8 | [Content from a recipe of operators](kkrieger-operators.html) | How .kkrieger fits in 96 KB: it stores the steps that make each texture and model, not results. | How the game does it | [.kkrieger](../examples/kkrieger/README.md) |
| 8 | [Rain from two small pictures](rain-from-pictures.html) | How Remember Me makes rain from two small pictures: one for rings on puddles, one for heights. | How the game does it | [Remember Me](../examples/remember-me/README.md) |
| 8 | [How a few dots become a fire that never repeats](spark-textures.html) | Why a few dots make a fire that never repeats: a rule makes flames, chance keeps them alive. | How the game does it, in outline | [Unreal](../examples/unreal/README.md) |
| 8 | [One design, worn differently on every box](worn-paint.html) | How one painted design wears differently on every item: shape maps, scratches and a few random numbers. | How the game does it, in outline | [Counter-Strike](../examples/counter-strike/README.md) |
| 8 | [A picture from four numbers](a-picture-from-four-numbers.html) | How a tiny network paints a picture: it turns each spot's position into a shade, at any size. | A known method | [Picbreeder](../examples/picbreeder/README.md) |
| 8 | [How striped hills get a new look every morning](the-same-hills-in-new-paint.html) | A flat striped picture, hung from a line of hills, is enough to make the same hills look new. | A known method | [Tiny Wings](../examples/tiny-wings/README.md) |
| 8 | [More texture from one example, without losing its contrast](histogram-blend.html) | How one small example fills a large area without visible repeats, and why plain blending washes it out. | A known method | [Roblox smooth terrain](../examples/roblox-terrain/README.md) |
| 8 | [One firefly, a whole picture](one-firefly-a-whole-picture.html) | How one point that jumps by a few rules paints a whole picture, and how counts become light. | A known method | [Electric Sheep](../examples/electric-sheep/README.md) |
| 7 | [A floor that answers questions](a-floor-that-answers-questions.html) | How a texture tool works without pictures: each step answers one question about one place. | How the game does it | [Material Maker](../examples/material-maker/README.md) |
| 7 | [Texturing a hand-made terrain from masks](terrain-splatting.html) | How Battlefield textures sculpted land: each material works out where it lies, and plants use the same masks. | How the game does it | [Battlefield](../examples/battlefield/README.md) |
| 7 | [What do the dots hold on to?](what-do-the-dots-hold-on-to.html) | Why dots fixed to the screen flicker when you turn your head, and why a ball round it helps. | How the game does it, in outline | [Return of the Obra Dinn](../examples/return-of-the-obra-dinn/README.md) |
| 6 | [One culture, many things](one-culture-many-things.html) | How separate picture generators read the same few facts about a nation, so that its things look related. | How the game does it, in outline | [Ultima Ratio Regum](../examples/ultima-ratio-regum/README.md) |
| 6 | [Two ways to make a texture](textures.html) | Two ways to make a texture: a function of the position, or growing more from a small example. | A known method |  |
| 6 | [Forty blankets by pigeon](forty-blankets-by-pigeon.html) | What it saves to send the steps for a picture instead of the picture, and what it costs. | Our own question | [RoboBlitz](../examples/roboblitz/README.md) |
| 6 | [Shine through, or change](shine-through-or-change.html) | Blending two recipes beats blending two pictures only if a step above the difference bends the mixture. | Our own question | [Electric Sheep](../examples/electric-sheep/README.md), [Genetic Images](../examples/genetic-images/README.md) |
| 6 | [That's my deckchair!](thats-my-deckchair.html) | How nine pictures can dress a hundred things without twins: plan the cuts by a list. | Our own question | [Pixel City](../examples/pixel-city/README.md) |
| 6 | [The grey wall that breaks up into patches](the-wall-that-breaks-up.html) | Why an even grey made of two colours breaks into patches at some distances, and what avoids it. | Our own question | [Return of the Obra Dinn](../examples/return-of-the-obra-dinn/README.md) |
| 6 | [The harbour melts behind the ferry](the-harbour-melts-behind-the-ferry.html) | Why windows lit in stretches stay visible from farther away than windows lit one by one. | Our own question | [Pixel City](../examples/pixel-city/README.md) |
| 5 | [Must the sloth pull them all down?](must-the-sloth-pull-them-all-down.html) | Many random formulas draw a blank picture; three simple rules find most of them without drawing anything. | Our own question | [Genetic Images](../examples/genetic-images/README.md) |

### Meshes and models

13 demos. The guidelines: [Meshes and models](../specific/meshes/README.md).

| Score | Demo | What you learn | Label | Game page |
| --- | --- | --- | --- | --- |
| 10 | [Which way does this face look?](a-mill-by-its-faces.html) | How a generator asks each wall which way it looks before it places doors, wheels and chimneys. | How the game does it | [Spaceship Generator](../examples/spaceship-generator/README.md) |
| 8 | [One outline, many pots](one-outline-many-pots.html) | How one fixed set of points gives many shapes, and when a combined shape must be drawn too. | How the game does it | [MakeHuman](../examples/makehuman/README.md) |
| 8 | [How a spaceship grows from a single block](a-ship-grows-from-one-block.html) | How a program builds spaceships by hanging ready-made parts on open points. | How the game does it, in outline | [Avorion](../examples/avorion/README.md) |
| 8 | [How a wall breaks wherever you hit it](a-hole-nobody-drew.html) | How a wall can break anywhere without drawings of the damage: an artist draws the cutter, the program cuts. | How the game does it, in outline | [Rainbow Six Siege](../examples/rainbow-six-siege/README.md) |
| 8 | [A mesh that loses its cheapest edges first](mesh-simplify.html) | How a landscape of triangles gets by with far fewer: always merge the two corners whose merging does least damage. | A known method |  |
| 8 | [Bodies grown from a graph](creature-graphs.html) | How a small graph grows into a body of boxes, and how two such graphs have children. | A known method | [Evolved Virtual Creatures](../examples/evolved-virtual-creatures/README.md) |
| 8 | [Dual contouring on a quadtree](adaptive-contours.html) | How an outline needs far fewer points when large squares replace small ones wherever the error stays small. | A known method |  |
| 7 | [Build from simple solids, finish the whole](whole-shape-bevel.html) | How Limit Theory's code builds a ship from simple solids and rounds all its edges in one go. | How the game does it | [Limit Theory](../examples/limit-theory/README.md) |
| 7 | [Cut the fence, keep the vine](cut-the-fence-keep-the-vine.html) | Why things that hang on others should find them again by place, not by number, after an edit. | How the game does it, in outline | [Tiny Glade](../examples/tiny-glade/README.md) |
| 7 | [Paint the ground, and its shape changes](roblox-voxels.html) | Why painting ground with another material can change its shape, although nobody digs. | How the game does it, in outline | [Roblox smooth terrain](../examples/roblox-terrain/README.md) |
| 6 | [Meshes from a field, and from voxels](meshing.html) | How a field of numbers or a world of blocks becomes triangles, and where holes appear. | A known method | [Dreams](../examples/dreams/README.md), [Roblox smooth terrain](../examples/roblox-terrain/README.md), [Space Engineers](../examples/space-engineers/README.md) |
| 6 | [The lizard with the borrowed tail](the-lizard-with-the-borrowed-tail.html) | Where two meshes meet, moved points close the gap, but only shared directions make the light even. | Our own question | [Impossible Creatures](../examples/impossible-creatures/README.md) |
| 5 | [The load that grew into a pole](the-load-that-grew-into-a-pole.html) | Things grown at open connectors turn into sticks for two reasons, and each needs a different cure. | Our own question | [Avorion](../examples/avorion/README.md) |

### Dialogue and text

16 demos. The guidelines: [Dialogue and text](../specific/dialogue-and-text/README.md).

| Score | Demo | What you learn | Label | Game page |
| --- | --- | --- | --- | --- |
| 9 | [How a program writes a card, letter by letter](a-card-letter-by-letter.html) | A program can write believable cards by guessing the next letter without knowing what a word or a price means. | How the game does it, in outline | [RoboRosewater](../examples/roborosewater/README.md) |
| 8 | [One evening, many tellers](one-evening-many-tellers.html) | How a program tells the same events in many ways by changing who knows, who speaks and when. | How the game does it | [Curveship](../examples/curveship/README.md) |
| 8 | [Planet descriptions that agree with a model](improv-planets.html) | How a generated description avoids contradicting itself: only phrases that agree with the known facts may be used. | How the game does it | [Voyageur](../examples/voyageur/README.md) |
| 8 | [Who says what: dialogue from a rule database](dialogue-rules.html) | How game characters find a fitting line: of all rules that fit, the most detailed wins. | How the game does it | [Left 4 Dead](../examples/left-4-dead/README.md) |
| 8 | [A goose called Stamp](a-goose-called-stamp.html) | How to tune two word lists so that random names are mostly plain and sometimes absurd. | How the game does it, in outline | [Blaseball](../examples/blaseball/README.md) |
| 8 | [Every bend called, on a road made just now](every-bend-called-on-a-road-made-just-now.html) | Calls for a road nobody has driven are recorded before it exists, in an even voice that fits any order. | How the game does it, in outline | [DiRT 4](../examples/dirt-4/README.md) |
| 8 | [Which one? Naming one thing among several](name-the-thing.html) | How a character finds just enough words to name one thing among several, such as the black dog. | A known method |  |
| 7 | [Which bark plays](saliency-barks.html) | How a dialogue tool picks one of several fitting lines, by conditions and by how often each played. | How the game does it |  |
| 7 | [An advisor's report from a tagged grammar](advisor-grammar.html) | How an advisor's report is built from phrases that each say which facts they need. | How the game does it, in outline | [Hammurabi](../examples/hammurabi/README.md) |
| 6 | [What the storyteller gets to read](story-context.html) | What AI Dungeon sends to its language model each turn, and which facts of the story get lost. | How the game does it | [AI Dungeon](../examples/ai-dungeon/README.md) |
| 6 | [A guidebook that settles its facts as it tells them](told-facts.html) | How a text without a plan avoids contradictions: a fact is made up when needed, then kept. | How the game does it, in outline | [The Annals of the Parrigues](../examples/annals-of-the-parrigues/README.md) |
| 6 | [The first pass of a scene](scene-first-pass.html) | How a program makes a first version of a dialogue scene that people then change by hand. | How the game does it, in outline | [The Witcher 3](../examples/the-witcher-3/README.md) |
| 6 | [The miller knows a boat](the-miller-knows-a-boat.html) | If stories open routes, even hurried players read them; one journey sees only a small part of everything. | How the game does it, in outline | [80 Days](../examples/80-days/README.md) |
| 6 | [What the characters are thinking about](knowledge-topics.html) | How Heaven's Vault finds something fitting to talk about: lines linked to the latest discoveries come first. | How the game does it, in outline | [Heaven's Vault](../examples/heavens-vault/README.md) |
| 6 | [You said that on Tuesday](you-said-that-on-tuesday.html) | Lines stop seeming repeated only if each rests as long as the listener remembers it. | Our own question | [Daggerfall and Arena](../examples/daggerfall/README.md) |
| 5 | [Verses that fit in any order](verses-that-fit-in-any-order.html) | A rhyme inside each line lets a program join lines in any order, with one line per place. | Our own question | [Sea of Thieves](../examples/sea-of-thieves/README.md) |

### Sound and music

28 demos. The guidelines: [Sound and music](../specific/sound-and-music/README.md).

| Score | Demo | What you learn | Label | Game page |
| --- | --- | --- | --- | --- |
| 9 | [How a road is drawn from music](how-a-road-is-drawn-from-music.html) | How a program finds the beats in any music: it compares the sound just now with a moment ago. | How the game does it, in outline | [Vib-Ribbon](../examples/vib-ribbon/README.md) |
| 8 | [A dance from a table and two dice](a-dance-from-a-table.html) | How dice can write a dance: every bar that may land in a place fits the same chord. | How the game does it | [Musical dice games](../examples/musical-dice-games/README.md) |
| 8 | [A drummer made of finished bars](drum-patterns.html) | Always going on with the most similar piece of music gets stuck; a short list to choose from frees it. | How the game does it, in outline | [Ape Out](../examples/ape-out/README.md) |
| 8 | [How a song becomes a fight while it plays](the-song-fills-the-tanks.html) | One live signal that fills tanks of different sizes gives small, middling and big events, without any plan. | How the game does it, in outline | [Beat Hazard](../examples/beat-hazard/README.md) |
| 8 | [How endless music finds the way out](sample-layers.html) | Endless music from short pieces gets to the next place soon only if the game looks for the way. | How the game does it, in outline | [Anarchy Online](../examples/anarchy-online/README.md) |
| 8 | [How one song gets eighty beginnings](the-song-that-never-starts-the-same.html) | Music that starts again and again stays fresh if its first minute varies; the rest may stay the same. | How the game does it, in outline | [Alto's Adventure and Alto's Odyssey](../examples/altos-odyssey/README.md) |
| 8 | [Loud, soft or silent?](loud-soft-or-silent.html) | A recorded tune follows you if it exists twice, is cut into short pieces, and may fall silent. | How the game does it, in outline | [Untitled Goose Game](../examples/untitled-goose-game/README.md) |
| 8 | [Music that waits for the right bar](music-hooks.html) | How composed music can follow a fight: it changes only at places that the composer has marked. | A known method | [Monkey Island 2 (iMUSE)](../examples/monkey-island-2/README.md) |
| 8 | [Rhythms spread as evenly as possible](euclidean-rhythms.html) | How spreading strokes as evenly as possible over a cycle gives rhythms that people play worldwide. | A known method |  |
| 8 | [Sound from a few numbers](sound-effects.html) | How a waveform and eight numbers, drawn from ranges, make a new laser, coin or explosion each time. | A known method |  |
| 7 | [Chords chosen by the notes they share](common-tone-chords.html) | How Mini Motorways picks its next chord: it draws scales until one shares the right number of notes. | How the game does it | [Mini Motorways](../examples/mini-motorways/README.md) |
| 7 | [Music that follows a falling ball](shot-music.html) | How Peggle turns every hit of a ball into a note that always fits the music underneath. | How the game does it | [Peggle 2 and Peggle Blast](../examples/peggle/README.md) |
| 7 | [Music that waits for the players](music-that-waits-for-the-players.html) | Written music follows a game nobody can plan: each change has its own rule, and a lead lifts notes. | How the game does it | [Plants vs. Zombies](../examples/plants-vs-zombies/README.md) |
| 7 | [A town in one key](town-in-one-key.html) | How music follows a player through doors: variations of one theme, joined by short written bridges. | How the game does it, in outline | [Monkey Island 2 (iMUSE)](../examples/monkey-island-2/README.md) |
| 7 | [Music from a growing network](transit-music.html) | How Mini Metro turns the player's network into music: each line loops, with a pulse for every station. | How the game does it, in outline | [Mini Metro](../examples/mini-metro/README.md) |
| 7 | [Music woven by a rule](a-score-from-a-pattern.html) | How a pattern woven by a simple rule is read as music, and why random notes lack order. | How the game does it, in outline | [WolframTones](../examples/wolframtones/README.md) |
| 7 | [Percussion that composes its way from calm to danger](percussion-states.html) | How a written drum pattern can be thinned out and sped up beat by beat, without a stumble. | How the game does it, in outline | [Rise of the Tomb Raider](../examples/rise-of-the-tomb-raider/README.md) |
| 7 | [Three places at the front](three-places-at-the-front.html) | How to pick the sound that must be heard: ask what matters, then put one sound in front. | How the game does it, in outline | [Overwatch](../examples/overwatch-sound/README.md) |
| 7 | [A solo strung together from riffs](riffology.html) | How a program improvises a solo: it draws a few written phrases and keeps the smoothest join. | A known method | [Ballblazer](../examples/ballblazer/README.md) |
| 7 | [Loops that drift apart and meet again](loops-that-drift.html) | How a few short loops of unequal length make a piece that hardly ever repeats exactly. | A known method | [Generative.fm](../examples/generative-fm/README.md) |
| 7 | [Rhythms that keep to the beat](binary-rhythms.html) | How cutting a bar in half again and again, by chance, gives rhythms that keep to the beat. | A known method |  |
| 7 | [What does a mouse hole let through?](what-does-a-mouse-hole-let-through.html) | What to tell a sound system when a wall breaks: which wall, where, and how big a hole. | Our own question | [Rainbow Six Siege](../examples/rainbow-six-siege/README.md) |
| 6 | [Who sounds like whom?](who-sounds-like-whom.html) | How a generated song hangs together: first decide which parts are alike, then look for variants that agree. | How the game does it | [Abundant Music](../examples/abundant-music/README.md) |
| 6 | [A tune in forty-eight pitches](a-tune-in-forty-eight-pitches.html) | How NieR:Automata turns any music into an old console's sound without knowing a single note of it. | How the game does it, in outline | [NieR:Automata](../examples/nier-automata/README.md) |
| 6 | [How far is it round the wall?](how-far-round-the-wall.html) | Why a sound behind a wall should follow the length of the way round, not a straight ray. | How the game does it, in outline | [Overwatch](../examples/overwatch-sound/README.md), [Tears of the Kingdom](../examples/tears-of-the-kingdom/README.md) |
| 6 | [The tap drips, the mice begin](the-tap-drips-the-mice-begin.html) | How chance can still sound like music: a common beat, written patterns, and notes that wait their turn. | How the game does it, in outline | [Rhythm Doggo](../examples/rhythm-doggo/README.md) |
| 6 | [A melody chosen note by note, by rules and points](scored-melody.html) | How a program writes a tune: try every nearby note, strike out some, score the rest, keep one. | A known method | [Sid Meier's C.P.U. Bach](../examples/cpu-bach/README.md) |
| 5 | [Any valve first](any-valve-first.html) | What musical parts need to fit in any order: each works alone, and each pair fits together. | Our own question | [Portal 2](../examples/portal-2/README.md) |

### Terrain

52 demos. The guidelines: [Terrain](../specific/terrain/README.md).

| Score | Demo | What you learn | Label | Game page |
| --- | --- | --- | --- | --- |
| 9 | [A coast that keeps its word](a-coast-that-keeps-its-word.html) | How to add detail to a coarse map so that land, sea and every harbour stay as promised. | How the game does it | [Around The World](../examples/around-the-world/README.md) |
| 9 | [How a game finds a good place for every castle](where-may-the-castles-stand.html) | How a program scores places for castles one by one, and why good places still don't make a fair game. | How the game does it | [Battle for Wesnoth](../examples/battle-for-wesnoth/README.md) |
| 9 | [How random ground becomes a map for trains](openttd-tgp.html) | How random ground gets the ordered sea, height and slopes: it's counted, stretched and cut, never steered. | How the game does it | [OpenTTD](../examples/openttd/README.md) |
| 9 | [Same seed, another walk](same-seed-another-walk.html) | Why two worlds from one seed can differ: across a border, the thing that is made first wins. | How the game does it |  |
| 9 | [The same land for every player](same-land-for-all.html) | How to make land alike for every player, and why each later pass can break the match again. | How the game does it | [OpenRA](../examples/openra/README.md) |
| 9 | [A continent on cracked glass](a-continent-on-cracked-glass.html) | How continents grow piece by piece from rules, which can promise things that noise only gives by luck. | How the game does it, in outline | [Civilization](../examples/civilization/README.md) |
| 9 | [The river leads to the bear](the-river-leads-to-the-bear.html) | If height also means danger, rivers lead beginners straight to the top; a road along the slope helps. | How the game does it, in outline | [Realm of the Mad God](../examples/realm-of-the-mad-god/README.md) |
| 9 | [When the sea has gone, what is still in the way?](the-last-low-tide.html) | If water shapes a map and then leaves, what replaces it has to be in the ground from the start. | How the game does it, in outline | [Humankind](../examples/humankind/README.md) |
| 9 | [Why do the mountains wobble?](why-do-the-mountains-wobble.html) | Why ground from a formula wobbles when its points move with the viewer, and how fixed points cure it. | A known method | [Kerbal Space Program](../examples/kerbal-space-program/README.md) |
| 8 | [A ledge for every snail](a-ledge-for-every-snail.html) | How a program finds each player a place on unseen land, and which wishes it drops first. | How the game does it | [Hedgewars](../examples/hedgewars/README.md) |
| 8 | [A planet in layers](starbound-layers.html) | How a Starbound planet is put together: a stack of layers, each filled from its own short list. | How the game does it | [Starbound](../examples/starbound/README.md) |
| 8 | [A site from a queue of makers](keeperrl-makers.html) | How KeeperRL builds an outdoor map with a row of small programs, each working on the last result. | How the game does it | [KeeperRL](../examples/keeperrl/README.md) |
| 8 | [Regions of equal fertility](unciv-regions.html) | How Unciv gives every player a fair start: regions worth the same, then the best place in each. | How the game does it | [Unciv](../examples/unciv/README.md) |
| 8 | [Richer where two sides meet](richer-between.html) | How a map gets better things where two players are equally near, and why that alone isn't fair. | How the game does it | [Star Ruler 2](../examples/star-ruler-2/README.md) |
| 8 | [Ten thousand meadows, and nobody looked](ten-thousand-meadows.html) | How The Sentinel makes 10,000 lands from numbers, and what can go wrong if nobody tests them. | How the game does it | [The Sentinel](../examples/the-sentinel/README.md) |
| 8 | [A name becomes an island](a-name-becomes-an-island.html) | How a typed name grows into an island, and why a piece that a hole cuts off stays hanging. | How the game does it, in outline | [Worms](../examples/worms/README.md) |
| 8 | [A world painted as a picture](a-world-painted-as-a-picture.html) | How colours can carry a whole world as numbers, and why nobody may make such a picture prettier. | How the game does it, in outline | [Core Keeper](../examples/core-keeper/README.md) |
| 8 | [How a small map turns into thousands of landscapes](a-view-from-every-square.html) | How a program makes thousands of views from one small map and a few drawings, by painting far things first. | How the game does it, in outline | [The Lords of Midnight and Midwinter](../examples/lords-of-midnight/README.md) |
| 8 | [How a world for one journey is grown](a-world-for-one-journey.html) | How a map can be grown from a few rules about neighbours so that crossing it is a good journey. | How the game does it, in outline | [Unexplored 2](../examples/unexplored-2/README.md) |
| 8 | [Mountains where plates meet](mountains-where-plates-meet.html) | How to fake moving plates so that mountains stand in ranges along borders and not just anywhere. | How the game does it, in outline | [Around The World](../examples/around-the-world/README.md) |
| 8 | [A globe from one tetrahedron](globe-from-a-tetrahedron.html) | How the height of any single point on a planet is found by itself, without making the rest. | A known method | [Remnants of the Precursors](../examples/remnants-of-the-precursors/README.md) |
| 8 | [An erosion filter](erosion-filter.html) | How to draw gullies on a mountain with noise alone, without simulating any water. | A known method |  |
| 8 | [Fair for whom?](fair-for-whom.html) | A program that picks the fairest map must test it with players who play like the real ones. | Our own question | [Worms](../examples/worms/README.md) |
| 8 | [Flat, says the heron](flat-says-the-heron.html) | Map pieces whose edges all have one height give flat land; more heights at the edges give hills. | Our own question | [Subnautica](../examples/subnautica/README.md) |
| 8 | [One map, many hands](one-map-many-hands.html) | When jobs share one map, their order decides: only 9 of 720 orders always give a sound hill. | Our own question | [Terraria](../examples/terraria/README.md) |
| 8 | [Why are all my islands round?](why-are-all-my-islands-round.html) | Noise changes only the coast: to get other islands, change the shape beneath the noise. | Our own question | [Watabou's Procgen Arcana](../examples/procgen-arcana/README.md) |
| 7 | [A coast you can read](a-coast-you-can-read.html) | One full set of places per region keeps land of any size fair, and lets players guess what lies ahead. | How the game does it | [Curious Expedition](../examples/curious-expedition/README.md) |
| 7 | [A map from placers, painters and constraints](0ad-maps.html) | How a strategy game builds a fair map: bases first, then shapes that must keep their distance. | How the game does it | [0 A.D.](../examples/0-ad/README.md) |
| 7 | [A world from random walks and climate](civ-worlds.html) | How the first Civilization makes a world from short random walks, without noise or a height map. | How the game does it | [Civilization](../examples/civilization/README.md) |
| 7 | [Lands grown to their share](aoe2-lands.html) | How an Age of Empires II script builds a map: lands grow together, then hills, forests and objects. | How the game does it | [Age of Empires](../examples/age-of-empires/README.md) |
| 7 | [One mapchunk, from noise to decorations](luanti-mapchunk.html) | How Luanti makes one cube of its world: noise, mountains, rivers, biomes, caves, ores, then trees across the border. | How the game does it | [Luanti](../examples/luanti/README.md) |
| 7 | [A map where nobody has everything](a-map-where-nobody-has-everything.html) | How a map can hold enough for everybody although every place lacks something, and why the town comes first. | How the game does it, in outline | [Offworld Trading Company](../examples/offworld-trading-company/README.md) |
| 7 | [The land between the measured points](land-between-the-measured-points.html) | How a program makes up everything between measured heights, and why it’s the same each time you come back. | How the game does it, in outline | [Outerra](../examples/outerra/README.md) |
| 7 | [A shorter inchworm, a worse hill](a-shorter-inchworm-a-worse-hill.html) | Finer measurements make invented detail worse, unless its strength follows the distance between the points. | Our own question | [Outerra](../examples/outerra/README.md) |
| 7 | [How long until the next boat?](how-long-until-the-next-boat.html) | How large a shared world may be, worked out from how often strangers should meet. | Our own question | [Sea of Thieves](../examples/sea-of-thieves/README.md) |
| 7 | [The lump that stayed](the-lump-that-stayed.html) | A brush should change what people see, because strokes on a hidden wish sometimes do nothing. | Our own question | [Mapgen4](../examples/mapgen4/README.md) |
| 7 | [Where do the puddles go?](where-the-puddles-go.html) | Invented bumps hold water only if they are steeper than the hill; bumps drawn out downhill leave few puddles. | Our own question | [Outerra](../examples/outerra/README.md) |
| 7 | [Which bridge is worth its planks?](which-bridge-is-worth-its-planks.html) | A shortcut pays when it saves a long way round and also joins two large areas. | Our own question | [LOVE](../examples/love/README.md) |
| 6 | [Fair islands and scored starts](freeciv-islands.html) | How Freeciv makes a map, scores every tile for a city and gives each player a fair start. | How the game does it | [Freeciv](../examples/freeciv/README.md) |
| 6 | [Things that look before they stand](look-before-you-place.html) | How a tree or bridge searches the finished ground first, so that some trees mark a cave. | How the game does it | [Hytale](../examples/hytale/README.md) |
| 6 | [A 3D map grown from a path, and a crowd that runs straight at you](path-heights-map.html) | How Megabonk grows a map from a path, and why its enemies need no route: they simply climb. | How the game does it, in outline | [Megabonk](../examples/megabonk/README.md) |
| 6 | [An island from a seed and a size](rust-island.html) | How Rust builds an island: land, water, tiers and biomes first, then monuments, roads and power lines. | How the game does it, in outline | [Rust](../examples/rust/README.md) |
| 6 | [First the resources, then the start](resources-then-the-start.html) | Why it helps to choose the starting place last, once every resource already lies on the map. | How the game does it, in outline | [The Riftbreaker](../examples/the-riftbreaker/README.md) |
| 6 | [A roof for the hay](a-roof-for-the-hay.html) | A line whose direction swings beyond 90 degrees makes ledges; beyond 121 degrees it meets itself. | Our own question | [Worms](../examples/worms/README.md) |
| 6 | [Harder the farther you row](harder-the-farther-you-row.html) | Rings make danger fair but dull; letting patches choose among the lands allowed at their distance keeps both. | Our own question | [Valheim](../examples/valheim/README.md) |
| 6 | [New seeds for an old garden](new-seeds-for-an-old-garden.html) | What an update of a generator does to land already seen, and what each way of keeping it costs. | Our own question | [Core Keeper](../examples/core-keeper/README.md), [Valheim](../examples/valheim/README.md) |
| 6 | [Six pictures a second](six-pictures-a-second.html) | How to split a fixed amount of work per second between land and figures while somebody moves. | Our own question | [Rescue on Fractalus!](../examples/rescue-on-fractalus/README.md) |
| 6 | [The brook that jumped](the-brook-that-jumped.html) | Why a small change in one corner can move a river far away, although nothing is random. | Our own question | [Mapgen4](../examples/mapgen4/README.md) |
| 6 | [Who pitches first?](who-pitches-first.html) | If one start is best, selling the first choice evens out wild maps, but does harm on even ones. | Our own question | [Offworld Trading Company](../examples/offworld-trading-company/README.md) |
| 5 | [A hop between two posts](a-hop-between-two-posts.html) | Measured heights lose small ramps and invent bumps, and even exact heights rarely give a good ride. | Our own question | [SSX](../examples/ssx/README.md) |
| 5 | [Past the edge of the drawing](past-the-edge-of-the-drawing.html) | How a program continues a hand-drawn map: a wide strip mixed in patches hides the seam. | Our own question | [Project Zomboid](../examples/project-zomboid/README.md) |
| 5 | [Valleys under snow](valleys-under-snow.html) | One region per player and a smallest distance do different work; as many regions as players works best. | Our own question | [Endless Space 2](../examples/endless-space-2/README.md) |

### Caves

7 demos. The guidelines: [Caves](../specific/caves/README.md).

| Score | Demo | What you learn | Label | Game page |
| --- | --- | --- | --- | --- |
| 10 | [Tunnels that cross chunk borders](caves-across-chunks.html) | How tunnels cross separately made map squares: each square repeats all nearby walks and digs its own part. | How the game does it | [Vintage Story](../examples/vintage-story/README.md) |
| 8 | [Caves from noises with one job each](karst-caves.html) | How Starbound's layered caves come from several noises that each decide one thing, such as the ceiling. | How the game does it, in outline | [Starbound](../examples/starbound/README.md) |
| 7 | [The passage first, the rock second](passage-first.html) | How a level starts from a way wide enough for the player's vehicle; the rock comes afterwards. | How the game does it | [Barotrauma](../examples/barotrauma/README.md) |
| 7 | [A cave that lets you dig](a-cave-that-lets-you-dig.html) | If players can dig, only the ground must hang together, and one wave of arrows leads a whole crowd. | How the game does it, in outline | [Deep Rock Galactic](../examples/deep-rock-galactic-survivor/README.md) |
| 7 | [Caves from templates of spheres](drg-caves.html) | How Deep Rock Galactic carves caves from hand-made clusters of spheres and then roughens the walls with noise. | How the game does it, in outline | [Deep Rock Galactic](../examples/deep-rock-galactic/README.md) |
| 6 | [A room that fits its neighbours](screeps-rooms.html) | How a Screeps room gets walls from smoothed noise and exits that always match the rooms next door. | How the game does it | [Screeps](../examples/screeps/README.md) |
| 6 | [A bucket of oats and a shovel](a-bucket-of-oats-and-a-shovel.html) | If players can dig, closed maps needn't be thrown away: about three dug blocks open one. | Our own question | [Deep Rock Galactic](../examples/deep-rock-galactic-survivor/README.md) |

### Dungeons and levels

61 demos. The guidelines: [Dungeons and levels](../specific/dungeons/README.md).

| Score | Demo | What you learn | Label | Game page |
| --- | --- | --- | --- | --- |
| 10 | [A dungeon that is made when you open the door](a-dungeon-behind-each-door.html) | How a program makes a whole dungeon in one moment, and why two keys spare it all planning. | How the game does it | [Crossfire](../examples/crossfire/README.md) |
| 10 | [The mole that counts](the-mole-that-counts.html) | If places are numbered while digging, a key with a smaller number than its lock is always reachable. | How the game does it | [Captive and Liberation](../examples/captive/README.md) |
| 10 | [Two lines that keep the promise](two-lines-that-keep-the-promise.html) | A text full of chance can promise a way through, if the lines that clear it come last. | How the game does it | [MiniHack](../examples/minihack/README.md) |
| 10 | [Far from the trumpet](far-from-the-trumpet.html) | How to find the two rooms farthest apart on foot, and when the quick search is wrong. | A known method | [The Dungeoning](../examples/the-dungeoning/README.md) |
| 9 | [A level from a path and room templates](spelunky-rooms.html) | How a Spelunky level is built: first a path through 16 rooms, then a hand-made template for each. | How the game does it | [Spelunky](../examples/spelunky/README.md) |
| 9 | [A maze grown round three rooms](a-maze-round-three-rooms.html) | Why a program should place the rooms that must exist first, and let a maze grow round them. | How the game does it | [Eldritch](../examples/eldritch/README.md) |
| 9 | [Brogue's rooms, loops and lakes](brogue-levels.html) | How Brogue builds a level: rooms join door to wall, then extra doorways shorten the long walks. | How the game does it | [Brogue](../examples/brogue/README.md) |
| 9 | [Rooms on a grid](room-floors.html) | How a Binding of Isaac floor grows from its start room, with the boss in a dead end. | How the game does it | [The Binding of Isaac](../examples/the-binding-of-isaac/README.md) |
| 9 | [Fewer corridors, longer walk](darkest-expedition.html) | With fewer corridors a map takes longer to explore, not shorter: dead ends send you back the same way. | How the game does it, in outline | [Darkest Dungeon](../examples/darkest-dungeon/README.md) |
| 9 | [How a ship is put together from rooms](a-ship-from-rooms.html) | How a ship grows so that every room can be reached, and how keys then go into its dead ends. | How the game does it, in outline | [Heat Signature](../examples/heat-signature/README.md) |
| 9 | [One purse for a crowd and for an empty place](the-same-purse-for-every-place.html) | If every place spends the same points, a place that looks nearly empty hides the most. | How the game does it, in outline | [Everspace](../examples/everspace/README.md) |
| 9 | [Rooms and mazes](rooms-and-mazes.html) | How a dungeon is made from scattered rooms, mazes between them, a few doors and filled-in dead ends. | A known method |  |
| 8 | [A building from a list of layers](list-of-layers.html) | How a list of small steps builds a dungeon, and what breaks when two of them swap places. | How the game does it | [Space Station 14](../examples/space-station-14/README.md) |
| 8 | [A cathedral level from a seed](diablo-cathedral.html) | How Diablo's cathedral levels grow from a central hall and come back the same on every visit. | How the game does it | [Diablo](../examples/diablo/README.md) |
| 8 | [A floor built room first](spd-floors.html) | How Shattered Pixel Dungeon chooses a floor's rooms first and then finds places for them along a loop. | How the game does it | [Shattered Pixel Dungeon](../examples/shattered-pixel-dungeon/README.md) |
| 8 | [A floor from a hand-made flow](gungeon-flows.html) | How Enter the Gungeon lays out a hand-made plan of rooms: loops first, side branches around them. | How the game does it | [Enter the Gungeon](../examples/enter-the-gungeon/README.md) |
| 8 | [A map built around an item order](map-from-an-item-order.html) | How a map grows around an order of tools: each path starts with what the newest tool opens. | How the game does it | [A Robot Named Fight](../examples/a-robot-named-fight/README.md) |
| 8 | [A vault first, then a level around it](crawl-vaults.html) | How Dungeon Crawl places a hand-made piece first, builds a level around it and rejects bad results. | How the game does it | [Dungeon Crawl Stone Soup](../examples/dungeon-crawl-stone-soup/README.md) |
| 8 | [An act's map from six walks](spire-map.html) | How Slay the Spire makes its map: six paths up a grid, then rooms from a shuffled list. | How the game does it | [Slay the Spire](../examples/slay-the-spire/README.md) |
| 8 | [One list for a hundred floors](one-list-for-a-hundred-floors.html) | How one ordered list makes both easy and hard floors: the higher the floor, the more lines are read. | How the game does it | [Obstacle Tower](../examples/obstacle-tower/README.md) |
| 8 | [Rogue's nine rooms](rogue-levels.html) | How Rogue builds a level: nine cells, a room in most, and corridors only between neighbouring cells. | How the game does it | [Rogue](../examples/rogue/README.md) |
| 8 | [Rooms grown by a shape grammar, then locked](obsidian-grammar.html) | How a level generator for Doom grows rooms by picture rules first and locks doors afterwards. | How the game does it | [Obsidian](../examples/obsidian/README.md) |
| 8 | [When is a hill full of rooms?](nethack-rooms.html) | How a list of free rectangles places rooms that never touch, and why it runs out so early. | How the game does it | [NetHack](../examples/nethack/README.md) |
| 8 | [A house built door by door](a-house-built-door-by-door.html) | How a program that only answers one door at a time makes houses that still feel like your own. | How the game does it, in outline | [Blue Prince](../examples/blue-prince/README.md) |
| 8 | [A map from a chain of small changes](chain-of-mutators.html) | How Rift Wizard gets very different maps from one recipe: a row of small random changes, then repairs. | How the game does it, in outline | [Rift Wizard](../examples/rift-wizard/README.md) |
| 8 | [A map with holes in it](a-fair-with-holes-in-it.html) | How chance fills the holes of a hand-drawn map, and how each condition leaves fewer fitting pieces. | How the game does it, in outline | [XCOM 2](../examples/xcom-2/README.md) |
| 8 | [A mission from rooms in order](a-mission-from-rooms-in-order.html) | A mission follows an order that people wrote; chance only picks rooms inside it, most freely on side paths. | How the game does it, in outline | [Minecraft Dungeons](../examples/minecraft-dungeons/README.md) |
| 8 | [How a house is carved out of a block](a-house-carved-from-a-block.html) | How a program carves an explorable house from a block, pass by pass, and why it closes rooms on purpose. | How the game does it, in outline | [The Swindle](../examples/the-swindle/README.md) |
| 8 | [How a house is filled with rooms, and nobody is locked in](a-house-from-letter-patterns.html) | How blocks of letters fill a house of any shape, and why only a search gets everybody out. | How the game does it, in outline | [A Valley Without Wind](../examples/a-valley-without-wind/README.md) |
| 8 | [The same library in another house](the-same-library-in-another-house.html) | A room made once by hand becomes a new problem when its doors and guards are decided outside it. | How the game does it, in outline | [Monaco 2](../examples/monaco-2/README.md) |
| 8 | [Where sixty crabs come out of the sand](where-the-crabs-come-out.html) | Enemies from a few changing places are fairer and more varied, but a polite distance can shut them out. | How the game does it, in outline | [Crab Champions](../examples/crab-champions/README.md) |
| 8 | [Every fix but the test](every-fix-but-the-test.html) | Repairing causes of blocked ways one by one leaves some behind; testing the finished map finds all. | Our own question | [Songs of Conquest](../examples/songs-of-conquest/README.md) |
| 7 | [A level from a profile](angband-profiles.html) | How Angband picks one of several recipes for a level, builds it and rates how dangerous it is. | How the game does it | [Angband](../examples/angband/README.md) |
| 7 | [Chambers with rewards on the doors](hades-chambers.html) | How Hades lines up hand-made rooms, shows rewards on the doors and steers their mix towards a target. | How the game does it | [Hades](../examples/hades/README.md) |
| 7 | [Locks and keys that always work](key-levels.html) | How locks and keys are placed so that a dungeon can always be finished, without testing it. | How the game does it | [Lenna's Inception](../examples/lennas-inception/README.md) |
| 7 | [A hamster run from nine letters](a-hamster-run-from-nine-letters.html) | How hand-made pieces are joined in a set order, and how counting steps back reveals poor sets. | How the game does it, in outline | [Warframe](../examples/warframe/README.md) |
| 7 | [A walk cut out of a longer line](a-walk-cut-out-of-a-longer-line.html) | How a path that never crosses itself is cut from a larger curve, and when that pays. | How the game does it, in outline | [Galak-Z](../examples/galak-z/README.md) |
| 7 | [Almost a mirror](almost-a-mirror.html) | How a floor plan grows in equal pairs, and why equal pairs alone don't make a mirrored house. | How the game does it, in outline | [Watabou's Procgen Arcana](../examples/procgen-arcana/README.md) |
| 7 | [Dungeons grown from cycles](unexplored-cycles.html) | How Unexplored builds a dungeon floor around one loop, then adds locks, keys, rooms and corridors. | How the game does it, in outline | [Unexplored](../examples/unexplored/README.md) |
| 7 | [How a garden of floating islands is built](islands-that-crumble-at-the-edge.html) | How a floating level grows in eight steps, and why a maze that suits whole rooms fails on crumbled ones. | How the game does it, in outline | [Moon Hunters and Shattered Planet](../examples/moon-hunters/README.md) |
| 7 | [How a room written with letters gets into a building](a-room-written-with-letters.html) | How rooms typed as rows of letters join at their doors, and why one without a door is never seen. | How the game does it, in outline | [Dungeons of Dredmor](../examples/dungeons-of-dredmor/README.md) |
| 7 | [New ways between old places](new-ways-between-old-places.html) | How a map can be new in every game although its important places never move. | How the game does it, in outline | [Chasm](../examples/chasm/README.md) |
| 7 | [How small do you cut the beach?](how-small-do-you-cut-the-beach.html) | Middle-sized pieces give the most results that look different; tiny ones all look alike, whole ones run out. | Our own question | [Moon Hunters and Shattered Planet](../examples/moon-hunters/README.md) |
| 7 | [No duck in the Parlour of Ducks](no-duck-in-the-parlour-of-ducks.html) | How a room's random name can also decide what stands in it, so that name and room fit. | Our own question | [Dungeons of Dredmor](../examples/dungeons-of-dredmor/README.md) |
| 7 | [The key is in there, somewhere](the-key-is-in-there.html) | A key on every floor can still lie in a hidden room, and spare keys hide that fault. | Our own question | [The Dungeoning](../examples/the-dungeoning/README.md) |
| 7 | [The tree house that stopped growing](the-tree-house-that-stopped-growing.html) | Rooms with many doors come most often, and evening that out makes the whole building smaller. | Our own question | [Dungeons of Dredmor](../examples/dungeons-of-dredmor/README.md) |
| 7 | [The wrong door](the-wrong-door.html) | A level that can be finished may still trap a player who opens the wrong door first. | Our own question | [Obstacle Tower](../examples/obstacle-tower/README.md) |
| 7 | [What does a nine mean?](what-does-a-nine-mean.html) | In a random fill, a piece's weight says roughly how much ground it covers, not its number. | Our own question | [Darkest Dungeon II](../examples/darkest-dungeon-ii/README.md) |
| 6 | [A battle map joined from blocks](openxcom-blocks.html) | How a battle map is joined from hand-made blocks by a short list of commands. | How the game does it | [OpenXcom](../examples/openxcom/README.md) |
| 6 | [A castle grown door by door](legacy-castle.html) | How Rogue Legacy grows a castle: the oldest open door always gets the next hand-made room. | How the game does it | [Rogue Legacy and Rogue Legacy 2](../examples/rogue-legacy/README.md) |
| 6 | [A floor from chunks with matching exits](delver-chunks.html) | How Delver joins square pieces whose exits agree, throws poor layouts away and builds some rooms from scratch. | How the game does it | [Delver](../examples/delver/README.md) |
| 6 | [A sector of beacons](ftl-sector.html) | How FTL builds a sector: linked stops on a loose grid, then events dealt by quota in order. | How the game does it | [FTL](../examples/ftl/README.md) |
| 6 | [Rooms in a ring, then a path test](tome-roomer.html) | How Tales of Maj'Eyal scatters rooms, joins them in a ring and rebuilds a level without a path. | How the game does it | [Tales of Maj'Eyal](../examples/tales-of-maj-eyal/README.md) |
| 6 | [A museum locked for the night](museum-at-night.html) | How a stealth level is planned as a whole: safe locks, guards kept apart, size by walking time. | How the game does it, in outline | [Invisible, Inc.](../examples/invisible-inc/README.md) |
| 6 | [Layouts made before the game](stored-layouts.html) | Why a studio ran its slow room generator in advance and lets the game only pick stored layouts. | How the game does it, in outline | [Returnal](../examples/returnal/README.md) |
| 6 | [Rooms that fit a hand-made graph](dead-cells-rooms.html) | How Dead Cells fills a hand-drawn plan with hand-made rooms and counts its monsters by room length. | How the game does it, in outline | [Dead Cells](../examples/dead-cells/README.md) |
| 6 | [Where may the bat hang?](where-may-the-bat-hang.html) | How a program measures hand-drawn caves and finds by itself where each thing may stand or hang. | How the game does it, in outline | [Mother Machine](../examples/mother-machine/README.md) |
| 6 | [A house the cat can go round](a-house-the-cat-can-go-round.html) | Rooms joined door to door rarely form loops; more door places and a well-chosen spot change that. | Our own question | [Monaco 2](../examples/monaco-2/README.md) |
| 6 | [How many cabins must the carpenter build?](how-many-cabins.html) | How many hand-made rooms of each shape a generator needs, and how many a player still sees twice. | Our own question | [Eldritch](../examples/eldritch/README.md) |
| 6 | [The museum night with a wrong turn](the-museum-night-with-a-wrong-turn.html) | A house tuned to a curve of tension works on the shortest way, but not for somebody lost. | Our own question | [Sonancia](../examples/sonancia/README.md) |
| 4 | [A house you needn't empty](a-house-you-neednt-empty.html) | With a guaranteed way out nobody gets stuck, but going on is always right unless a clock runs. | Our own question | [The Swindle](../examples/the-swindle/README.md) |

### Space: galaxies, stars and planets

16 demos. The guidelines: [Space: galaxies, stars and planets](../specific/space/README.md).

| Score | Demo | What you learn | Label | Game page |
| --- | --- | --- | --- | --- |
| 9 | [A planet's maps from its seed](oolite-planets.html) | How Oolite paints a planet from a seed: heights from noise, then colours, ice, shine and clouds. | How the game does it | [Oolite](../examples/oolite/README.md) |
| 9 | [Planets grown by aggregation](planet-accretion.html) | How planets grow from dust: one after another sweeps its lane clean until nothing is left. | A known method |  |
| 9 | [Precision at planet scale](planet-precision.html) | Why things shake far from a world's centre, and which remedies a planet or galaxy needs. | A known method | [Elite Dangerous](../examples/elite-dangerous/README.md), [SpaceEngine](../examples/spaceengine/README.md) |
| 8 | [A galaxy from three numbers](galaxy-from-seed.html) | How Elite stored three numbers and made eight galaxies of 256 star systems from them. | How the game does it | [Elite](../examples/elite/README.md) |
| 8 | [A star system from its address](sc2-systems.html) | How Star Control II rebuilds planets, moons and surfaces from one number, the star's place on the map. | How the game does it | [Star Control II](../examples/star-control-ii/README.md) |
| 8 | [Planets cut from one disc](disc-slices.html) | How Pioneer gives each planet a mass in one pass, from its own slice of the star's disc. | How the game does it | [Pioneer](../examples/pioneer/README.md) |
| 8 | [A galaxy from the top down](top-down-galaxy.html) | How Elite Dangerous makes any star system on demand, from the whole galaxy down to one planet. | How the game does it, in outline | [Elite Dangerous](../examples/elite-dangerous/README.md) |
| 8 | [Thousands of planets from two pictures](thousands-of-planets-from-two-pictures.html) | Pushing one picture round a ball only turns the planet, but pushing one of two makes a new planet. | How the game does it, in outline | [EVE Online](../examples/eve-online/README.md) |
| 8 | [A grid for a planet](sphere-grids.html) | No grid covers a planet evenly; this compares four, and shows where to read the noise. | A known method | [No Man's Sky](../examples/no-mans-sky/README.md) |
| 8 | [A warm stone on three balls](a-warm-stone-on-three-balls.html) | Heat spreads correctly over a globe only if the grid and the rule fit each other. | A known method | [Universe Sandbox](../examples/universe-sandbox/README.md) |
| 7 | [A galaxy from its class](a-galaxy-from-its-class.html) | How a class and a seed become a galaxy: stars and gas follow the same curve. | How the game does it | [Gaia Sky](../examples/gaia-sky/README.md) |
| 7 | [How a small galaxy is dealt](how-a-small-galaxy-is-dealt.html) | Fix how much of each kind a map holds, and let chance decide only which ones and where. | How the game does it | [Strange Adventures in Infinite Space](../examples/strange-adventures/README.md) |
| 6 | [A planet from brushes](spore-planets.html) | How Spore paints a planet's mountains and seas with brushes that wander over a ball. | How the game does it, in outline | [Spore](../examples/spore/README.md) |
| 6 | [Stars in a tree of nodes](star-octree.html) | How SpaceEngine sorts a galaxy's stars by brightness, so that faint ones are only made nearby. | How the game does it, in outline | [SpaceEngine](../examples/spaceengine/README.md) |
| 6 | [The long ferry](the-long-ferry.html) | Faster time spares the wait across true distances, but beyond a certain speed it gains hardly anything. | Our own question | [Frontier](../examples/frontier-elite-2/README.md) |
| 4 | [One rule, three sizes](one-rule-three-sizes.html) | Planets look ordered only if each gets its own strip and the matter has one peak. | Our own question | [Frontier](../examples/frontier-elite-2/README.md) |

### Cities, roads and buildings

25 demos. The guidelines: [Cities, roads and buildings](../specific/cities/README.md).

| Score | Demo | What you learn | Label | Game page |
| --- | --- | --- | --- | --- |
| 10 | [How a city at night is built from nine pictures of windows](a-city-from-nine-windows.html) | How a few rules, black boxes and nine pictures of windows make a whole city at night. | How the game does it | [Pixel City](../examples/pixel-city/README.md) |
| 9 | [A road into land that isn't there yet](cube-world-zones.html) | Roads that fit at every border can still lead nowhere; a rough map of the region, made first, joins them. | How the game does it, in outline | [Cube World](../examples/cube-world/README.md) |
| 9 | [How a photo of a roof becomes a house](town-from-photo.html) | How a photo of a roof becomes a whole house, and why every player sees the same one. | How the game does it, in outline | [Microsoft Flight Simulator](../examples/microsoft-flight-simulator/README.md) |
| 9 | [An organic grid of quads](townscaper-grid.html) | How to make a crooked grid whose cells all have four sides: merge triangles, split, then even out. | A known method | [Townscaper](../examples/townscaper/README.md) |
| 8 | [A street with half its data](half-known-street.html) | How to fill in missing building heights: draw from a table by type, then ask the neighbours. | How the game does it | [Arnis](../examples/arnis/README.md) |
| 8 | [A tent town from layers](a-town-from-layers.html) | How a town grows by itself: rough maps that read one another, one demand, and a draw per plot. | How the game does it | [SimCity](../examples/simcity/README.md) |
| 8 | [A village that grows at its open ends](a-village-at-its-open-ends.html) | How Minecraft places a village and lets it grow piece by piece from its open ends. | How the game does it | [Starbound](../examples/starbound/README.md) |
| 8 | [Realms that grow by price](realms-that-grow-by-price.html) | How borders appear without being drawn: every realm grows into the cheapest cell until two of them meet. | How the game does it | [Azgaar's Fantasy Map Generator](../examples/azgaars-fantasy-map-generator/README.md) |
| 8 | [A city from lines and boxes](a-city-from-lines-and-boxes.html) | People draw only lines and boxes; programs build a city on them, and rebuild it after every change. | How the game does it, in outline | [Marvel's Spider-Man](../examples/marvels-spider-man/README.md) |
| 8 | [A city made again from four lines](a-city-made-again-from-four-lines.html) | How programs in a row build a city from four lines, and where in the row a change belongs. | How the game does it, in outline | [City Sample](../examples/city-sample/README.md) |
| 8 | [How a country is built, from the sea to the front door](from-the-sea-to-the-front-door.html) | In which order a program builds a country, and what goes wrong if a step comes too early. | How the game does it, in outline | [Streets of Rogue](../examples/streets-of-rogue/README.md) |
| 8 | [How a town builds itself](a-town-that-nobody-planned.html) | How a town grows without a planner: draws propose, land and need decide, and an occasional step back helps. | A known method | [Transport Fever](../examples/transport-fever/README.md) |
| 7 | [A house grown from a tree of rooms](house-from-a-tree.html) | How a floor plan grows from a tree of rooms, and why failed houses can shift the mix. | How the game does it | [ProcTHOR](../examples/procthor/README.md) |
| 7 | [A railway from one box](a-railway-from-one-box.html) | How MetaDrive lays roads: draw a piece, test it, try again, or take the last piece back. | How the game does it | [MetaDrive](../examples/metadrive/README.md) |
| 7 | [An overmap made next to its neighbours](cataclysm-overmap.html) | How an endless world is planned square by square, so that roads and rivers meet at the edges. | How the game does it | [Cataclysm](../examples/cataclysm-dda/README.md) |
| 7 | [Heavy stalls keep apart](heavy-stalls-keep-apart.html) | A budget that neighbours use up keeps costly buildings apart; a limit for the whole town doesn't. | How the game does it, in outline | [7 Days to Die](../examples/7-days-to-die/README.md) |
| 7 | [How the gaps between real roads are filled with houses](houses-for-the-gaps-between-roads.html) | How a program makes up every house in a town, and why people would still know the town. | How the game does it, in outline | [X-Plane](../examples/x-plane/README.md) |
| 7 | [Somebody must live here](somebody-must-live-here.html) | How an island of uneven cells becomes old farmland: villages, roads between cells, sensible neighbours, hedges and rows. | How the game does it, in outline | [Sir, You Are Being Hunted](../examples/sir-you-are-being-hunted/README.md) |
| 7 | [Roads grown by an L-system](city-roads.html) | How a city's roads grow: each new piece is proposed, steered towards people, and fitted to the land. | A known method |  |
| 7 | [Nobody walks on a wall](nobody-walks-on-a-wall.html) | The rule that draws good streets makes bad offices, because people walk on streets and not on walls. | Our own question | [Subversion](../examples/subversion/README.md) |
| 6 | [Winding roads, good spots and names that fit](roads-villages-names.html) | How Battle for Wesnoth lays winding roads, finds good spots for villages and names them after their neighbours. | How the game does it | [Battle for Wesnoth](../examples/battle-for-wesnoth/README.md) |
| 6 | [A house that fits its hill](a-house-that-fits-its-hill.html) | How to set houses on a slope: pick even ground first, then change only the land you need. | How the game does it, in outline | [Generative Design in Minecraft (GDMC)](../examples/gdmc/README.md) |
| 6 | [Rooms for every address](address-rooms.html) | How a flat is divided into rooms: the most important room first, each tried in every free spot. | How the game does it, in outline | [Shadows of Doubt](../examples/shadows-of-doubt/README.md) |
| 5 | [How far is a quarter of an hour?](how-far-is-a-quarter-of-an-hour.html) | A town grows dense where bread, work and school are a short walk away, and thins out beyond. | Our own question | [Transport Fever](../examples/transport-fever/README.md) |
| 4 | [A village at the speed of a snail](a-village-at-the-speed-of-a-snail.html) | How large a city, how long its streets and how fine its detail should be follows from speed. | Our own question |  |

### Ecosystems and economies

10 demos. The guidelines: [Ecosystems and economies](../specific/ecosystems-and-economies/README.md).

| Score | Demo | What you learn | Label | Game page |
| --- | --- | --- | --- | --- |
| 10 | [A food web from two numbers](niche-food-web.html) | How two numbers are enough to make a believable web of who eats whom. | A known method |  |
| 8 | [Where the cats gather tonight](where-the-cats-gather-tonight.html) | How a town that was drawn by hand can still be full in other places in every game. | How the game does it, in outline | [Project Zomboid](../examples/project-zomboid/README.md) |
| 8 | [A market of agents](economy-agents.html) | How prices arise when fifty agents only guess, trade and learn, and nobody sets a price. | A known method |  |
| 7 | [A world made of resources](uo-resources.html) | Why Ultima Online's world ran out of animals: players hoarded what new animals are made of. | How the game does it, in outline | [Ultima Online](../examples/ultima-online/README.md) |
| 7 | [Creatures that live on out of sight](rain-world-sim.html) | How Rain World keeps creatures alive off screen: a full simulation nearby, a simple board game elsewhere. | How the game does it, in outline | [Rain World](../examples/rain-world/README.md) |
| 7 | [How a first fin becomes a hoof](from-a-first-fin-to-a-hoof.html) | How blind small changes along a drawn tree of parts turn a swimmer into a runner with hooves. | How the game does it, in outline | [The Sapling](../examples/the-sapling/README.md) |
| 7 | [Plants, herds and hunters that the land can feed](food-chain-landscape.html) | How to fill a land with plants, herds and hunters so that nobody eats more than grows. | A known method |  |
| 7 | [Heads a crab, tails a shrimp](heads-a-crab-tails-a-shrimp.html) | A world refilled by fair lots can still end with one kind only, depending on how animals leave. | Our own question | [S.T.A.L.K.E.R.](../examples/stalker/README.md) |
| 6 | [Everybody bakes pretzels](everybody-bakes-pretzels.html) | A shared price swings for ever when sellers react late and each trade moves it too far. | Our own question | [Offworld Trading Company](../examples/offworld-trading-company/README.md) |
| 5 | [One name for two meadows](one-name-for-two-meadows.html) | Why comparing with an average keeps one name for two groups that can no longer breed together. | Our own question | [Species](../examples/species-alre/README.md) |

### Characters and NPCs

14 demos. The guidelines: [Characters and NPCs](../specific/characters/README.md).

| Score | Demo | What you learn | Label | Game page |
| --- | --- | --- | --- | --- |
| 10 | [Leaves learned from leaves](learned-from-leaves.html) | How a generator is computed from examples: take their average and the main ways in which they differ. | How the game does it | [FaceGen](../examples/facegen/README.md) |
| 8 | [Stories cast from the heroes](wildermyth-casting.html) | How a game picks a written story: it looks for one whose roles the player's heroes can fill. | How the game does it | [Wildermyth](../examples/wildermyth/README.md) |
| 8 | [A child for any two animals](a-child-for-any-two.html) | How a program mixes two animals, why pieces need someone who counts, and why averaging evens out a herd. | How the game does it, in outline | [Critter Crosser](../examples/critter-crosser/README.md) |
| 8 | [Long legs, short neck, no supper](long-legs-short-neck-no-supper.html) | Drawing related sizes from a shared parent value makes nearly all random animals work, without making them alike. | How the game does it, in outline | [The Big Forest](../examples/the-big-forest/README.md) |
| 8 | [How related are two guinea pigs?](how-related-are-two-guinea-pigs.html) | How to keep track of who is related: one number for every two animals, averaged at each birth. | A known method | [Mewgenics](../examples/mewgenics/README.md) |
| 7 | [What does everyone want from each other?](weighted-wishes.html) | How characters decide what they want from each other: hundreds of small rules add up, past events included. | How the game does it | [Prom Week](../examples/prom-week/README.md) |
| 7 | [A billion cats from numbered drawings](a-billion-cats-from-numbered-drawings.html) | How a few numbered drawings give a billion different cats, and why one walk is enough for all of them. | How the game does it, in outline | [Mewgenics](../examples/mewgenics/README.md) |
| 7 | [A dinner party run by social practices](social-practices.html) | How a dinner scene runs without a script: each shared situation offers actions, and every guest chooses. | How the game does it, in outline | [Versu](../examples/versu/README.md) |
| 7 | [A person filled in on demand](legion-census.html) | How Watch Dogs: Legion invents a person only when needed, and keeps every new detail consistent. | How the game does it, in outline | [Watch Dogs](../examples/watch-dogs-legion/README.md) |
| 7 | [An army that remembers](nemesis-army.html) | How a game's enemies remember: whoever kills the player rises, and survivors come back with scars. | How the game does it, in outline | [Middle-earth](../examples/shadow-of-mordor/README.md) |
| 7 | [How one creature is made from two animals](one-creature-from-two-animals.html) | Why the best parts of two animals rarely make the best creature: size and gaps belong to the pair. | How the game does it, in outline | [Impossible Creatures](../examples/impossible-creatures/README.md) |
| 6 | [Animals from a few blueprints](creature-blueprints.html) | How a few skeleton templates, with lengths and parts that vary, give many animals that share one walk. | How the game does it, in outline | [No Man's Sky](../examples/no-mans-sky/README.md), [Spore](../examples/spore/README.md) |
| 6 | [A town of characters who remember](characters-town.html) | How a small town of generated people gets jobs, names, friends and grudges, and remembers what you did. | A known method |  |
| 6 | [The baker's cat again](the-bakers-cat-again.html) | To meet somebody again, only those already met must live on; the rest can be made up. | Our own question | [S.T.A.L.K.E.R.](../examples/stalker/README.md) |

### Generated behaviour

23 demos. The guidelines: [Generated behaviour](../specific/behaviour/README.md).

| Score | Demo | What you learn | Label | Game page |
| --- | --- | --- | --- | --- |
| 10 | [Who skates next to whom?](who-skates-next-to-whom.html) | How to find neighbours in a crowd cheaply, and what goes wrong if some of them are missed. | A known method | [ABZÛ](../examples/abzu/README.md), [Particle Life](../examples/particle-life/README.md) |
| 9 | [Creatures that learn to move](evolved-walkers.html) | How creatures learn to move: many random brains run, and those that get farthest have children. | How the game does it | [Evolution](../examples/evolution/README.md) |
| 9 | [Whoever wins gets the harder game](whoever-wins-gets-the-harder-game.html) | If enemies change when they lose and multiply when they win, the better player breeds the harder enemies. | How the game does it, in outline | [Phoenix Point](../examples/phoenix-point/README.md) |
| 8 | [A network that learns when to fight](fight-or-flee.html) | How a small network learns from thousands of practice fights when a squad should attack and when run. | How the game does it | [Supreme Commander 2](../examples/supreme-commander-2/README.md) |
| 8 | [The bowler would rather not](the-bowler-would-rather-not.html) | How a small table of who likes whom makes groups and chases, and when all comes to rest. | How the game does it | [Particle Life](../examples/particle-life/README.md) |
| 8 | [The first yes wins](first-yes-wins.html) | How a character picks its next job: it asks an ordered list, and the first yes wins. | How the game does it | [Halo](../examples/halo/README.md) |
| 8 | [How a whale that can't stop finds its way](a-whale-that-cannot-stop.html) | How an animal that can't stop or turn on the spot reaches any goal along pieces of circles. | How the game does it, in outline | [Sea of Thieves](../examples/sea-of-thieves/README.md) |
| 7 | [A plan from goals and actions](goal-planner.html) | How a character finds its own plan: searching backwards from the goal through actions with needs and costs. | How the game does it | [F.E.A.R.](../examples/fear/README.md) |
| 7 | [A copy that looks things up](a-copy-that-looks-things-up.html) | How a program copies a player without training: find the most similar recorded moment and do the same. | How the game does it, in outline | [Killer Instinct](../examples/killer-instinct/README.md) |
| 7 | [A creature from a genome](creatures-genome.html) | How genes can build a small brain and body chemistry, so that creatures learn, grow, breed and differ. | How the game does it, in outline | [Creatures](../examples/creatures/README.md) |
| 7 | [A scene that sets the limits](scenes-set-limits.html) | Characters who choose for themselves miss the plot; a scene can switch off what would ruin it. | How the game does it, in outline | [Versu](../examples/versu/README.md) |
| 7 | [Bots planned in three layers](killzone-bots.html) | How Killzone 2 plans its bots in three layers: a commander, squads, and a plan for each bot. | How the game does it, in outline | [Killzone 2's multiplayer bots](../examples/killzone-2/README.md) |
| 7 | [Objects that offer, people who choose](objects-that-advertise.html) | How people in The Sims choose: objects offer their actions, and need, distance and personality set the worth. | How the game does it, in outline | [The Sims](../examples/the-sims/README.md) |
| 7 | [The cook who thinks the evening through](the-cook-who-thinks-ahead.html) | How an enemy plans a turn: play every order on a copy, score each end, take the best. | How the game does it, in outline | [Dicey Dungeons](../examples/dicey-dungeons/README.md) |
| 7 | [The hedgehog decides](the-hedgehog-decides.html) | How a hero chooses its way through a dungeon that the player lays, and can be steered. | How the game does it, in outline | [Guild of Dungeoneering](../examples/guild-of-dungeoneering/README.md) |
| 7 | [Two ways to see a tunnel](two-ways-to-see.html) | Why a walking machine that measures ground from above fears tunnels, and how rays from its body help. | How the game does it, in outline | [ARC Raiders](../examples/arc-raiders/README.md) |
| 7 | [A harvest fair with six stalls](a-harvest-fair-with-six-stalls.html) | When many walkers share a goal, one wave from the goal is cheaper than a search for each. | A known method | [Planet Coaster](../examples/planet-coaster/README.md) |
| 7 | [Opponents that learn between fights](dynamic-scripting.html) | How opponents learn between fights: rules that helped are drawn more often, rules that failed less often. | A known method |  |
| 6 | [A driver that learns your lines](drivatar.html) | How a computer driver copies a player: record each piece of track, then replay one attempt at random. | How the game does it, in outline | [Forza](../examples/forza/README.md) |
| 6 | [A reward that races fairly](race-reward.html) | How each reward or penalty changes the way a learning driver races, and which loopholes it finds. | How the game does it, in outline | [Gran Turismo](../examples/gt-sophy/README.md) |
| 6 | [Teach a pet what to eat](teach-a-pet.html) | How a pet guesses from praise and scolding what its owner likes, and how training makes it duller. | How the game does it, in outline | [Black & White](../examples/black-and-white/README.md) |
| 6 | [Giraffe! No, a tree](giraffe-no-a-tree.html) | How long to wait before believing a signal that wavers, so that nothing twitches and little comes late. | Our own question | [Untitled Goose Game](../examples/untitled-goose-game/README.md) |
| 5 | [News from the other shore](news-from-the-other-shore.html) | Two lines of news chosen for the player's plan help as much as sixteen of the newest. | Our own question | [The Lords of Midnight and Midwinter](../examples/lords-of-midnight/README.md) |

### Quests, stories and histories

33 demos. The guidelines: [Quests, stories and histories](../specific/quests/README.md).

| Score | Demo | What you learn | Label | Game page |
| --- | --- | --- | --- | --- |
| 9 | [A quest, read backwards](a-quest-read-backwards.html) | How to make a quest that can always be finished: start from its last action and work backwards. | How the game does it | [TextWorld](../examples/textworld/README.md) |
| 9 | [Story beats chosen to follow a tension arc](tension-beats.html) | How Façade picks the next scene of a play so that the tension follows a planned line. | How the game does it | [Façade](../examples/facade/README.md) |
| 9 | [Grandpa knows, Grandma seeks](grandpa-knows-grandma-seeks.html) | How a hunter stays near without cheating: a helper knows your place but gives only a rough hint. | How the game does it, in outline | [Alien](../examples/alien-isolation/README.md) |
| 9 | [How two writers who never met tell one story](two-writers-who-never-met.html) | Stories by strangers join up if each leaves a mark on somebody or looks for one, instead of naming another. | How the game does it, in outline | [Old World](../examples/old-world/README.md) |
| 9 | [The long pause: before or after the big wave?](a-caterer-on-credit.html) | If a program buys waves first and pays afterwards, the same pauses fall after the big ones, not before. | How the game does it, in outline | [Roche Fusion](../examples/roche-fusion/README.md) |
| 9 | [The stone that came too early](the-stone-that-came-too-early.html) | Too much luck can break a story, and then a new rule isn't enough: saved games need repair, too. | How the game does it, in outline | [Children of Morta](../examples/children-of-morta/README.md) |
| 9 | [The true story makes the others false](the-true-story-makes-the-others-false.html) | Nobody has to write false leads: each one is the true clue of another night. | How the game does it, in outline | [Murder on the Zinderneuf and Covert Action](../examples/covert-action/README.md) |
| 9 | [Why the last of twenty stamps takes so long](the-last-hot-spring.html) | Why the last pieces of a collection that chance hands out take longest, and two ways to shorten the wait. | How the game does it, in outline | [Sparklite](../examples/sparklite/README.md) |
| 9 | [Four ways to hide the same key](four-ways-to-hide-the-same-key.html) | Each quick way to hide key items favours some results; only throwing until it works is always even. | A known method | [A Link to the Past Randomizer](../examples/alttpr/README.md) |
| 8 | [Directors that buy monsters with credits](ror2-directors.html) | How Risk of Rain 2 buys its monsters: credits grow with time and are spent on one kind. | How the game does it | [Risk of Rain 2](../examples/risk-of-rain-2/README.md) |
| 8 | [Three storytellers, one colony](rimworld-storyteller.html) | How RimWorld decides when a raid comes and how large it is, for each of three storytellers. | How the game does it | [RimWorld](../examples/rimworld/README.md) |
| 8 | [Nobody says good evening](nobody-says-good-evening.html) | One “good evening” spoils four of five orders of a story, and two such words can leave none. | How the game does it, in outline | [Road 96](../examples/road-96/README.md) |
| 8 | [Ten fat letters make a storm](ten-fat-letters-make-a-storm.html) | How Reigns gets jokes, a long war and a fixed story out of one draw from a bag. | How the game does it, in outline | [Reigns](../examples/reigns/README.md) |
| 8 | [Quests that grow from a reason](quest-generator.html) | How a quest grows from what a character needs, step by step, into a list of small tasks. | A known method |  |
| 8 | [The house that isn't built yet](the-house-that-isnt-built-yet.html) | How a game can hint at places not built yet: first settle a short list for each place. | Our own question | [Unexplored 2](../examples/unexplored-2/README.md) |
| 7 | [A wave every minute](vs-waves.html) | How Vampire Survivors refills each minute's crowd of enemies, and how Luck changes offers and chests. | How the game does it | [Vampire Survivors](../examples/vampire-survivors/README.md) |
| 7 | [Five suspects you can tell apart](five-suspects.html) | How a search picks five suspects so that every innocent has a clue that clears them. | How the game does it | [Data Adventures, WikiMystery and DATA Agent](../examples/data-adventures/README.md) |
| 7 | [A director that paces the horde](l4d-director.html) | How Left 4 Dead decides when enemies come: more until the players are stressed, then a pause. | How the game does it, in outline | [Left 4 Dead](../examples/left-4-dead/README.md) |
| 7 | [A village of small scenes](a-village-of-small-scenes.html) | How short scenes make a long story without knowing each other: each changes numbers that others ask for. | How the game does it, in outline | [King of Dragon Pass](../examples/king-of-dragon-pass/README.md) |
| 7 | [Lives first, reasons after](qud-sultans.html) | How Caves of Qud writes the life of an ancient ruler: random events first, reasons for them afterwards. | How the game does it, in outline | [Caves of Qud](../examples/caves-of-qud/README.md) |
| 7 | [One counter, five stories](one-counter-five-stories.html) | How one number gives free scenes an order, and why limits on several numbers leave stories stuck. | How the game does it, in outline | [Fallen London](../examples/fallen-london/README.md) |
| 7 | [Keys hidden backwards](backwards-keys.html) | Hiding key items backwards, starting with all in hand, nearly never fails; hiding them forwards crowds the start. | A known method | [Ocarina of Time Randomizer](../examples/oot-randomizer/README.md) |
| 7 | [Grandmother writes after every wet delivery](grandmother-writes-after-the-rain.html) | Story scenes that wait for a failure are missed by good players and used up by weak ones. | Our own question | [Children of Morta](../examples/children-of-morta/README.md) |
| 7 | [The bell and the flood](the-bell-and-the-flood.html) | When chance brings a danger, bring its remedy too, keep them apart, and check it can be reached. | Our own question | [Strange Adventures in Infinite Space](../examples/strange-adventures/README.md) |
| 7 | [Three ferries at the pier](three-ferries-at-the-pier.html) | Chance alone often gives three hard stops in a row; only a rule that looks back prevents it. | Our own question | [Crab Champions](../examples/crab-champions/README.md) |
| 6 | [Enemies that rise fairly](breach-spawns.html) | How Into the Breach keeps battles fair: chance picks which enemies come and where, never how many. | How the game does it | [Into the Breach](../examples/into-the-breach/README.md) |
| 6 | [A quilt that asks for more](a-quilt-that-asks-for-more.html) | A goal that grows with the player keeps long games hard; a fixed one becomes a gift. | How the game does it, in outline | [Dorfromantik](../examples/dorfromantik/README.md) |
| 6 | [Hand-made pieces in a wave budget](snippet-waves.html) | How Dome Keeper fills a wave up to a strength, and how one shared copy made waves lopsided. | How the game does it, in outline | [Dome Keeper](../examples/dome-keeper/README.md) |
| 6 | [The wish that waits for its hill](the-wish-that-waits-for-its-hill.html) | How long a goal can take that only chance fulfils, and what each way of helping costs. | Our own question | [Alto's Adventure and Alto's Odyssey](../examples/altos-odyssey/README.md) |
| 6 | [Who took the gingerbread?](who-took-the-gingerbread.html) | False leads mislead longer when they come from whole stories that simply weren't the true one. | Our own question | [Murder on the Zinderneuf and Covert Action](../examples/covert-action/README.md) |
| 5 | [Any two friends will do](any-two-friends-will-do.html) | Scenes written for a kind of relationship fit nearly every cast; scenes for named people rarely do. | Our own question | [The Crush House](../examples/the-crush-house/README.md) |
| 5 | [The next guest comes early](the-next-guest-comes-early.html) | When the next wave comes early, quick players needn't wait, but slow ones get more at once. | Our own question | [Plants vs. Zombies](../examples/plants-vs-zombies/README.md) |
| 5 | [Who can do this errand?](who-can-do-this-errand.html) | Before giving out a task, ask who gets it: each check cures one trouble, second solutions cure more. | Our own question | [Streets of Rogue](../examples/streets-of-rogue/README.md) |

### Platformer levels

23 demos. The guidelines: [Platformer levels](../specific/platformer-levels/README.md).

| Score | Demo | What you learn | Label | Game page |
| --- | --- | --- | --- | --- |
| 9 | [A tunnel that must not trap itself](tunnel-way-out.html) | How an endless tunnel avoids shutting itself in: each piece must leave a way to the grid's edge. | How the game does it | [Worm Run](../examples/worm-run/README.md) |
| 9 | [How much of an arena can be left to chance?](one-shell-arenas.html) | Why arenas look more different if chance fills a few boxes in a drawing than if it decides every square. | How the game does it, in outline | [TowerFall](../examples/towerfall/README.md) |
| 9 | [Where the hard parts of a level belong](level-difficulty-arc.html) | Hard parts belong on both sides of a rest, because it can't give back more than was used before. | How the game does it, in outline | [30XX](../examples/30xx/README.md) |
| 8 | [An endless run sized from speed](rooftop-run.html) | How Canabalt sizes each roof and gap from the runner's speed, one building ahead. | How the game does it | [Canabalt](../examples/canabalt/README.md) |
| 8 | [Every door turns a dial](every-door-turns-a-dial.html) | What happens when a player turns the dials of a level generator, and what the game keeps for itself. | How the game does it, in outline | [Endless Web](../examples/endless-web/README.md) |
| 8 | [The same field with a lower sun](the-same-field-with-a-lower-sun.html) | When light runs out during play, a hand-made piece gets harder the later it comes, though nobody changed it. | How the game does it, in outline | [Race the Sun](../examples/race-the-sun/README.md) |
| 8 | [A level grown from where the player might stand](ore-levels.html) | How a level grows from hand-made pieces, joined at the places where the player might stand. | A known method |  |
| 8 | [Levels bred for a rhythm of challenge](challenge-rhythm.html) | Breeding levels for steady challenge gives shapeless ones; for challenge that rises and falls it gives a rhythm. | A known method |  |
| 8 | [Rhythm-based platformer levels](rhythm-levels.html) | A platform level from a rhythm: first the player's moves, then the ground, then the best of 1,000. | A known method |  |
| 8 | [The cat doesn't wait](the-cat-doesnt-wait.html) | Rows with holes can still leave no way through; a search over time finds and mends this. | Our own question | [Crossy Road](../examples/crossy-road/README.md) |
| 8 | [The pea and the thimble](the-pea-and-the-thimble.html) | Thousands of misses don't prove that a level is impossible; trying every move from every spot does. | Our own question | [Desert Golfing](../examples/desert-golfing/README.md) |
| 7 | [A level searched block by block with a player AI](player-ai-levels.html) | How to build a level block by block, keeping only what a computer player can reach. | How the game does it, in outline | [Cloudberry Kingdom](../examples/cloudberry-kingdom/README.md) |
| 7 | [A track from a song](track-from-a-song.html) | How music becomes a race track: smoothed loudness makes the hills, sudden peaks make the things to catch. | How the game does it, in outline | [Audiosurf](../examples/audiosurf/README.md) |
| 7 | [The same path again](the-same-path-again.html) | A new level after each failure rewards luck; the same level again rewards practice. | How the game does it, in outline | [Super Meat Boy Forever](../examples/super-meat-boy-forever/README.md) |
| 7 | [Around, not through](around-not-through.html) | Level pieces that each work alone can still block a long row; more width or short rests help. | Our own question | [Race the Sun](../examples/race-the-sun/README.md) |
| 7 | [Room to fall](room-to-fall.html) | Pieces full of detail leave a falling player little choice; about half of the ledges leaves the most. | Our own question | [Downwell](../examples/downwell/README.md) |
| 6 | [Levels from weighted segments](segment-weights.html) | How Infinite Mario Bros builds levels from left to right out of five parts, drawn by difficulty. | How the game does it | [Infinite Mario Bros](../examples/infinite-mario-bros/README.md) |
| 6 | [Rooms placed only where the player can go](one-way-rooms.html) | How rooms are placed only where the player can go, and how neighbour rules then shape the ground. | How the game does it, in outline | [Magicmaker](../examples/magicmaker/README.md) |
| 6 | [Sprints from two budgets](budget-sprints.html) | How Sure Footing pays for actions from one budget and for harder pieces from another. | How the game does it, in outline | [Sure Footing](../examples/sure-footing/README.md) |
| 6 | [Nine ledges of ten](nine-ledges-of-ten.html) | Ledges that each appear nine times in ten still trap players; a search that adds a few doesn't. | Our own question | [A Valley Without Wind](../examples/a-valley-without-wind/README.md) |
| 6 | [The hill did the climbing](the-hill-did-the-climbing.html) | If players may turn a generator's dial, where, how far and how often decides what stays difficult. | Our own question | [Endless Web](../examples/endless-web/README.md) |
| 6 | [Which hits may stay?](which-hits-may-stay.html) | Keeping the stronger of two close events can drop far too many; a look four ahead fixes it. | Our own question | [Vib-Ribbon](../examples/vib-ribbon/README.md) |
| 5 | [One number or two](one-number-or-two.html) | Random hills play more evenly from day to day if a dip's depth grows with its width. | Our own question | [Tiny Wings](../examples/tiny-wings/README.md) |

### Bullet patterns and attacks

12 demos. The guidelines: [Bullet patterns and attacks](../specific/bullet-patterns/README.md).

| Score | Demo | What you learn | Label | Game page |
| --- | --- | --- | --- | --- |
| 8 | [Cranes that keep their shape](cranes-that-keep-their-shape.html) | How a few numbers describe a flock of bullets, and how an unseen leader keeps it in shape. | How the game does it | [Danmokou](../examples/danmokou/README.md) |
| 8 | [A song becomes a storm](a-song-becomes-a-storm.html) | A program that hears only how loud a song is can still turn it into shots to dodge. | How the game does it, in outline | [Soundodger](../examples/soundodger/README.md) |
| 8 | [How much room for the duckling?](how-much-room-for-the-duckling.html) | Don't only ask whether a way through exists: measure how wide it is and how far players see. | Our own question | [Keiki](../examples/keiki/README.md) |
| 8 | [Snow from above, snow in the face](snow-from-above-snow-in-the-face.html) | What makes bullet patterns fair in first person: attacks from the front, warning calls, seeing your own width. | Our own question | [Luna Abyss](../examples/luna-abyss/README.md) |
| 7 | [A drop that hands on its orders](a-drop-that-hands-on-its-orders.html) | How PARSEC47 gets many patterns from few files: each bullet runs the next file on its list. | How the game does it | [PARSEC47 and Torus Trooper](../examples/parsec47/README.md) |
| 7 | [Ask a dodger how hard it is](ask-the-dodger.html) | How a program can judge a bullet pattern: let a clumsy or short-sighted player try it many times. | A known method | [Talakat](../examples/talakat/README.md) |
| 7 | [A ladybird on the rim of a plate](a-ladybird-on-the-rim.html) | Patterns that are fair alone can block the way together, so test how each follows the last. | Our own question | [Super Hexagon](../examples/super-hexagon/README.md) |
| 6 | [A price for every strength](a-price-for-every-strength.html) | How Gunroar designs a gun from one amount: strengths cost, a weakness pays back, the rest becomes speed. | How the game does it | [Gunroar](../examples/gunroar/README.md) |
| 6 | [One budget, many nozzles](one-budget-many-guns.html) | How rRootage shares one amount of difficulty among all guns, and lets them rest when they overdo it. | How the game does it | [rRootage](../examples/rrootage/README.md) |
| 6 | [Chance with a gap in it](chance-with-gaps.html) | How random shots stay fair: planned thin places, and aimed shots that a player can lead away. | How the game does it, in outline | [Touhou Project](../examples/touhou/README.md) |
| 6 | [One more drop each summer](one-more-drop-each-summer.html) | A room drawn by hand is only fair as drawn: test it again when a mode adds bullets. | Our own question | [Star of Providence](../examples/star-of-providence/README.md) |
| 4 | [The beat gets lost over the pond](the-beat-gets-lost-over-the-pond.html) | Shots fired on the beat arrive off it, because they fly at different speeds or over different distances. | Our own question | [Soundodger](../examples/soundodger/README.md) |

### Puzzles

28 demos. The guidelines: [Puzzles](../specific/puzzles/README.md).

| Score | Demo | What you learn | Label | Game page |
| --- | --- | --- | --- | --- |
| 10 | [A new puzzle every round](a-new-puzzle-every-round.html) | If every goal stands in a corner that stops pieces, puzzles dealt by chance can nearly always be solved. | How the game does it | [Ricochet Robots](../examples/ricochet-robots/README.md) |
| 10 | [A crossword fills itself](a-crossword-fills-itself.html) | How a program finds words that all fit into each other: hardest place first, with room for the neighbours. | A known method | [Crosswords by computer](../examples/crosswords/README.md) |
| 9 | [A garden for one flight](a-garden-for-one-flight.html) | Three ways to get solvable physics levels: score them, play them, or start from the actions. | How the game does it | [Ropossum](../examples/ropossum/README.md) |
| 9 | [A puzzle graded by the steps it takes](graded-by-steps.html) | How a Sudoku site scores a puzzle by the solving steps it needs, and why the grades drift. | How the game does it | [SudokuWiki](../examples/sudokuwiki/README.md) |
| 9 | [How a picture becomes a jigsaw](how-a-picture-becomes-a-jigsaw.html) | How pieces that all differ are cut without a plan: draw a line, look whether it crosses, draw again. | How the game does it | [Palapeli](../examples/palapeli/README.md) |
| 9 | [Leaves that always get home](leaves-that-always-get-home.html) | How one search finds every position of a puzzle and shows where the player can no longer win. | How the game does it | [Skiddy](../examples/skiddy/README.md) |
| 9 | [Stacked on the quay](stacked-on-the-quay.html) | A puzzle built from its solution can be solved, but the building decides how often careless players win. | How the game does it | [Mahjong solitaire](../examples/mahjong-solitaire/README.md) |
| 9 | [The bench that wears out](the-bench-that-wears-out.html) | Why a game of finding groups gets poorer during play, found by changing one thing at a time. | How the game does it | [SET](../examples/set-card-game/README.md) |
| 9 | [The move that everything hangs on](the-move-that-everything-hangs-on.html) | How a program finds sliding puzzles with one clever move by looking at a map of all positions. | How the game does it, in outline | [Islands of Insight](../examples/islands-of-insight/README.md) |
| 9 | [The wombat gave up ten times](the-wombat-gave-up-ten-times.html) | How to get hard puzzles from a generator that can't aim: keep the ones that a player fails. | How the game does it, in outline | [Boxoban](../examples/boxoban/README.md) |
| 9 | [Box puzzles that can always be solved](box-puzzles.html) | How to make box-pushing puzzles that can always be solved: start solved, pull backwards, keep the farthest position. | A known method |  |
| 8 | [Puzzles graded by a solver that imitates players](pond-planks.html) | How a puzzle generator uses a solver that thinks like a player to measure how hard puzzles are. | How the game does it | [Linjat](../examples/linjat/README.md) |
| 8 | [Puzzles mined where only one move works](only-move-puzzles.html) | How Lichess finds puzzles in played games: a big mistake, then only one good move each turn. | How the game does it | [Lichess puzzles](../examples/lichess-puzzles/README.md) |
| 8 | [Puzzles with one network, in an order](irrigation-puzzles.html) | How to pick the next puzzle for each player by the ideas that its solutions share. | How the game does it | [Infinite Refraction](../examples/infinite-refraction/README.md) |
| 8 | [The night watchman's round](the-night-watchmans-round.html) | How many clues a loop puzzle can lose before a second loop fits, or before simple steps fail. | How the game does it | [Slitherlink](../examples/slitherlink/README.md) |
| 8 | [Thirsty beds](thirsty-beds.html) | Two small rules decide whether a line puzzle has one answer: fill every cell, never touch yourself. | How the game does it | [Numberlink](../examples/numberlink/README.md) |
| 8 | [Spill first, gather afterwards](spill-first-gather-afterwards.html) | When a puzzle's moves affect each other, play it at random first, then set the goal. | How the game does it, in outline | [Spilled Mushrooms](../examples/spilled-mushrooms/README.md) |
| 8 | [A quilt with only one answer](a-quilt-with-only-one-answer.html) | How to turn a picture into a number puzzle with one answer by changing only a few cells. | A known method | [Nonograms](../examples/nonograms/README.md) |
| 8 | [How hard a Sudoku is for a person](sudoku-difficulty.html) | How a simulated person rates a Sudoku: by open cells at each step and by effort when stuck. | A known method |  |
| 8 | [How many beds may share a sign?](how-many-beds-may-share-a-sign.html) | How far clues can be merged before a second answer fits; fewer clues can still be easier. | A known method | [KenKen](../examples/kenken/README.md) |
| 8 | [Sliding-car puzzles from their whole state space](car-puzzle-states.html) | How to find all good sliding puzzles: list every position, then keep the hardest of each group. | A known method | [Rush Hour](../examples/rush-hour/README.md) |
| 8 | [Will the luggage stand?](a-tower-of-luggage.html) | Why a support rule for each block doesn't keep a tower standing, and testing after every row does. | A known method | [Angry Birds levels](../examples/angry-birds-levels/README.md) |
| 7 | [A test player that learned from players](learned-playtester.html) | How a bot trained on players' moves predicts how hard a new match-three level will be. | How the game does it, in outline | [Candy Crush Saga](../examples/candy-crush-saga/README.md) |
| 7 | [Path puzzles by generate and test](path-puzzles.html) | Puzzles by trial: scatter pieces at random, ask a solver, throw away what can't be solved, try again. | How the game does it, in outline | [The Witness](../examples/the-witness/README.md) |
| 7 | [Where the stones come to rest](where-the-stones-come-to-rest.html) | Puzzles that start where the last one ended can get longer by themselves, and random tests miss it. | Our own question | [Ricochet Robots](../examples/ricochet-robots/README.md) |
| 6 | [Fair puzzles made with a solver](solver-puzzles.html) | How a puzzle collection keeps its puzzles fair: a solver that reasons like a player tests every candidate. | How the game does it, in outline | [Simon Tatham's Portable Puzzle Collection](../examples/simon-tathams-puzzles/README.md) |
| 6 | [Right so far, and wrong](right-so-far-and-wrong.html) | Two puzzles with one solution each can differ fourteenfold in how many wrong answers look right. | Our own question | [Knotwords](../examples/knotwords/README.md) |
| 6 | [Too many cousins](too-many-cousins.html) | Counting how many answers look alike predicts quite well which guessing puzzles are hard. | Our own question | [Wordle](../examples/wordle/README.md) |

### Game rules and whole games

22 demos. The guidelines: [Game rules and whole games](../specific/game-design/README.md).

| Score | Demo | What you learn | Label | Game page |
| --- | --- | --- | --- | --- |
| 9 | [A deck from a table of facts](a-deck-from-a-table.html) | How a table of facts becomes a card game in which nearly every card can win. | How the game does it | [Data games](../examples/data-games/README.md) |
| 9 | [One number for each gate](one-number-for-each-gate.html) | A game can draw almost nothing and be hard: fixed settings leave the hand too little time for each tap. | How the game does it | [Flappy Bird](../examples/flappy-bird/README.md) |
| 9 | [Ten cards lay the table](ten-cards-lay-the-table.html) | How a card game with hundreds of special cards can still be set up by one short rule. | How the game does it | [Dominion](../examples/dominion/README.md) |
| 9 | [How a game sees what you film](how-a-game-sees-what-you-film.html) | A program knows what you film because it secretly draws the view again in flat colours and counts dots. | How the game does it, in outline | [The Crush House](../examples/the-crush-house/README.md) |
| 8 | [Games from a concept map](concept-map-games.html) | How a map of nouns and verbs becomes a small arcade game, by hand-written patterns chosen by score. | How the game does it, in outline | [Game-O-Matic](../examples/game-o-matic/README.md) |
| 8 | [New board games, judged by playing themselves](board-games.html) | How a program invents board games: it breeds rules and lets two artificial players test each game. | How the game does it, in outline | [Yavalath](../examples/yavalath/README.md) |
| 8 | [A button that changes one number](mechanic-miner.html) | How a program finds new game mechanics: a button changes one variable, and a blocked exit becomes reachable. | A known method | [ANGELINA](../examples/angelina/README.md) |
| 8 | [Which rules wore this board?](worn-board.html) | How worn lines on an old board can point to its lost rules, and how often that fails. | A known method | [Ludii's reconstructions of ancient games](../examples/ludii-reconstructions/README.md) |
| 7 | [Chess-like games sampled from a grammar](chess-like-games.html) | How a program writes rules for chess-like games by rolling every choice and redrawing parts that can't work. | How the game does it | [METAGAME](../examples/metagame/README.md) |
| 7 | [One word, four roles](one-word-four-roles.html) | How one typed word becomes a small game, through the ways in which people finish questions about it. | How the game does it | [A Rogue Dream](../examples/a-rogue-dream/README.md) |
| 7 | [Which kinds of level are missing?](words-that-make-rules.html) | How to find missing kinds of level: note the rules at start and win, then look for gaps. | How the game does it | [Baba is Y'all](../examples/baba-is-yall/README.md) |
| 7 | [Parts that evolve together](coevolved-games.html) | How to evolve a room, a layout and rules together, by testing each inside one whole game. | How the game does it, in outline | [ANGELINA](../examples/angelina/README.md) |
| 7 | [A game to order](a-game-to-order.html) | How to measure rivalry and fairness of a game from its goals alone, and search for wished values. | A known method | [XLand](../examples/xland/README.md) |
| 7 | [Guess which one I like](guess-which-one-i-like.html) | A program's guess of your taste can look good by luck, so test it on new things. | Our own question | [crisp-game-lib](../examples/crisp-game-lib/README.md) |
| 7 | [The laziest way to pass](the-laziest-way-to-pass.html) | A search that invents game rules passes every test in the laziest way, so tests must be complete. | Our own question | [GVGAI](../examples/gvgai/README.md), [PuzzleScript](../examples/puzzlescript/README.md) |
| 7 | [The puddles that seem to shrink](the-puddles-that-seem-to-shrink.html) | Later obstacles can look easier only because weak players are already gone, though nobody has learned anything. | Our own question | [Flappy Bird](../examples/flappy-bird/README.md) |
| 7 | [The setting or the dice?](the-setting-or-the-dice.html) | A harder setting that only shifts the odds looks like bad luck; a raised price is clear. | Our own question | [Slay the Spire 2](../examples/slay-the-spire-2/README.md) |
| 6 | [A table of rules that fills up during play](rules-on-request.html) | How a crafting game can let a model invent recipes during play, and why first answers are kept. | How the game does it, in outline | [Infinite Craft](../examples/infinite-craft/README.md) |
| 6 | [Breed four games, keep the near miss](near-miss-games.html) | How an app breeds small games and offers the one that its test player nearly won. | How the game does it, in outline | [Gamika fluidic games](../examples/gamika/README.md) |
| 6 | [Games from a wish list of meanings](games-from-meaning.html) | How to make small games that carry a wished meaning: list all, then cross out what doesn't fit. | How the game does it, in outline | [Gemini and Germinate](../examples/gemini-germinate/README.md) |
| 5 | [A round with one good stop](a-round-with-one-good-stop.html) | Three ways to tame a piece that is too good: weaken it, limit it, or add trouble. | Our own question | [Loop Hero](../examples/loop-hero/README.md) |
| 5 | [Home before the lamps go out](home-before-the-lamps-go-out.html) | To match a map with a time limit, check how much of it the best possible route reaches. | Our own question | [Strange Adventures in Infinite Space](../examples/strange-adventures/README.md) |

### Derived content

3 demos. The guidelines: [Derived content](../specific/derived-content/README.md).

| Score | Demo | What you learn | Label | Game page |
| --- | --- | --- | --- | --- |
| 8 | [Stories found while they happen](story-sifting.html) | How a program finds stories in a simulated town's record, even while they are still happening. | A known method |  |
| 6 | [The story of a run, from its record](run-chronicle.html) | How a game turns the record of a run into a history, a highlight and a remembering enemy. | A known method |  |
| 5 | [Six fall, six are new](six-fall-six-are-new.html) | If a tenth of a pool changes each game, players still recognise it, but whole kinds can vanish. | Our own question | [Oath](../examples/oath/README.md) |

## Demos by technique

### Taxonomy

14 demos. The guidelines: [Taxonomy](../general/taxonomy.md).

| Score | Demo | What you learn | Label | Game page |
| --- | --- | --- | --- | --- |
| 9 | [A new sea from finished islands](a-new-sea-from-finished-islands.html) | Why a game deals finished islands instead of inventing them, how soon they come back, and what is new then. | How the game does it, in outline | [Anno](../examples/anno/README.md) |
| 8 | [The quick question first](the-quick-question-first.html) | How the order of tests decides what a make-and-check generator costs, but not which results it keeps. | A known method | [Knotwords](../examples/knotwords/README.md) |
| 8 | [The range of a generator, and the knobs that move it](expressive-range.html) | How to measure what a generator can make, and how to search for settings that hit a target. | A known method |  |
| 7 | [Lands on the hyperbolic plane](hyperrogue-lands.html) | How HyperRogue makes an endless curved world ring by ring around the player, and where new lands begin. | How the game does it | [HyperRogue](../examples/hyperrogue/README.md) |
| 7 | [How many clean tests?](how-many-clean-tests.html) | How rare a fault can still be after many clean tests, and why to test extreme sizes separately. | Our own question | [Crossfire](../examples/crossfire/README.md) |
| 7 | [How many keys are there really?](how-many-keys-are-there-really.html) | Billions of random results can hold few different ones: with some tolerance, look-alikes come after about 72. | Our own question | [Palapeli](../examples/palapeli/README.md) |
| 7 | [Six thousand sandwiches](six-thousand-sandwiches.html) | Thousands of combinations shrink to a few dozen kinds once small differences aren't noticed; new shapes add most. | Our own question | [Daggerfall and Arena](../examples/daggerfall/README.md) |
| 7 | [What each rule takes away](what-each-rule-takes-away.html) | Most rules against bad results cost little variety, but one worded too widely takes nearly all surprises away. | Our own question | [Everspace](../examples/everspace/README.md) |
| 6 | [A garden described in ten lines](a-garden-in-ten-lines.html) | In a text that leaves details to chance, choices that are harmless alone can block the way together. | Our own question | [MiniHack](../examples/minihack/README.md) |
| 6 | [Something is wrong, but where?](something-is-wrong-but-where.html) | What an error message should say: naming the place saves most of the search, the cause even more. | Our own question | [Humankind](../examples/humankind/README.md) |
| 6 | [The walrus has been here before](the-walrus-has-been-here-before.html) | How much a returning player must search again: one thing far away counts more than all moved slightly. | Our own question | [Subnautica](../examples/subnautica/README.md) |
| 6 | [Whose hat is this?](whose-hat-is-this.html) | To make one maker's things recognisable, share one loud sign that nobody else has, not many small likenesses. | Our own question | [Avorion](../examples/avorion/README.md) |
| 5 | [Mend the map, not the picture](mend-the-map-not-the-picture.html) | If everything is made anew from sources, repair the source; patching first and mending later never catches up. | Our own question | [X-Plane](../examples/x-plane/README.md) |
| 5 | [The street that moves last](the-street-that-moves-last.html) | When people polish what a program still changes, lock first what reaches most; late changes cost the most. | Our own question | [Marvel's Spider-Man](../examples/marvels-spider-man/README.md) |

### Seeds and randomness

44 demos. The guidelines: [Seeds and randomness](../general/randomness.md).

| Score | Demo | What you learn | Label | Game page |
| --- | --- | --- | --- | --- |
| 10 | [How a game’s title turns into its own sounds](a-title-that-makes-its-own-sounds.html) | A title becomes one number, and that number picks a recipe and fills it in. Neighbouring numbers give near twins. | How the game does it | [crisp-game-lib](../examples/crisp-game-lib/README.md) |
| 9 | [A fair way to mix up a puzzle](fair-scrambles.html) | Why the cube scrambler draws a random state, not random moves: only then are all states equally likely. | How the game does it | [TNoodle](../examples/tnoodle/README.md) |
| 9 | [A garden that comes back](a-garden-that-comes-back.html) | Why boards come back when a place is read from the last digits of a simple random number. | How the game does it | [Minesweeper](../examples/minesweeper/README.md) |
| 9 | [A list used twice](a-list-used-twice.html) | Why a shuffled list is no longer fair after a first use, and how shuffling again mends it. | How the game does it | [A Link to the Past Randomizer](../examples/alttpr/README.md) |
| 9 | [A monster in every packet](a-monster-in-every-packet.html) | How a toy finds one of 126 creatures in any barcode, though it looks at only four of the digits. | How the game does it | [Found numbers](../examples/found-numbers/README.md) |
| 9 | [A random start that is always legal](legal-random-start.html) | How Chess960 draws one of 960 legal starts with a die, and why repairing is less fair. | How the game does it | [Chess960](../examples/chess960/README.md) |
| 9 | [A spark that spoils the recording](a-spark-that-spoils-the-recording.html) | Why a recorded game goes wrong when an update draws just one more random number than before. | How the game does it | [Taisei Project](../examples/taisei-project/README.md) |
| 9 | [How a short table becomes five hundred worlds](five-hundred-worlds-from-a-table.html) | How a world's number gives its name, its row of rules and its seed, so 99 rows make 495 worlds. | How the game does it | [Populous](../examples/populous/README.md) |
| 9 | [How many seeds are left?](seeds-left.html) | Why a galaxy of many stars has few different worlds: one step from place to seed loses most. | How the game does it | [Noctis](../examples/noctis/README.md) |
| 9 | [Seven kinds of luck](seven-kinds-of-luck.html) | How Tetris versions choose the next piece, and why no rule is even, quick and surprising at once. | How the game does it | [Tetris](../examples/tetris/README.md) |
| 9 | [Which edit rolls the dice again?](which-edit-rolls-again.html) | Why a small edit can change a whole generated picture, and how random numbers per part limit that. | How the game does it | [Context Free](../examples/context-free/README.md) |
| 9 | [Which harbour, which parcel?](which-harbour-which-parcel.html) | How two random streams that each look fine can be tied together, and how a plot shows it. | How the game does it | [Slay the Spire 2](../examples/slay-the-spire-2/README.md) |
| 9 | [A galaxy without a list](a-galaxy-without-a-list.html) | How a galaxy of 100 billion stars fits on one disk, and what must still be stored. | How the game does it, in outline | [Frontier](../examples/frontier-elite-2/README.md) |
| 9 | [One coin or 24 dice: what makes two worlds differ?](one-throw-at-the-top.html) | Why one throw at the top of a generator changes more than dozens of throws further down. | How the game does it, in outline | [Remnant II](../examples/remnant-ii/README.md) |
| 9 | [Dice from random bits](ranged-dice.html) | Why the remainder of a random number makes an unfair die, and four methods that are fair. | A known method |  |
| 9 | [One bit apart: floats that break a seed](float-seeds.html) | Why one seed can give different worlds on two computers: rounding differs, and one decision flips. | A known method | [Valheim](../examples/valheim/README.md) |
| 8 | [A coast from a handful of dice](a-world-from-dice.html) | How two dice and links between rolls make places whose parts mostly fit each other. | How the game does it | [Traveller](../examples/traveller/README.md) |
| 8 | [When may the blue hut come back?](when-may-the-blue-hut-come-back.html) | What each setting against repeated places in Starfield's editor really counts, and where repeats slip through. | How the game does it | [Starfield](../examples/starfield/README.md) |
| 8 | [One forest, and every ride through it is new](one-forest-and-every-drive-is-new.html) | Several thin layers of chance over one finished map multiply, so even the tenth visit brings news. | How the game does it, in outline | [Pacific Drive](../examples/pacific-drive/README.md) |
| 8 | [A canal that can be walked both ways](a-canal-walked-both-ways.html) | How a tiny counter gives Pitfall 255 screens in a mixed order that works in both directions. | A known method | [Pitfall! and River Raid](../examples/pitfall/README.md) |
| 8 | [A crest from a number](a-crest-from-a-number.html) | How a name becomes a small crest: each group of bits makes one choice, and symmetry costs variety. | A known method | [Identicons](../examples/identicons/README.md) |
| 8 | [Every biscuit looks the same](every-biscuit-looks-the-same.html) | How to tell whether a generator's rule or its random numbers are at fault: swap one of them. | Our own question | [The Seven Cities of Gold](../examples/seven-cities-of-gold/README.md) |
| 8 | [The skunk knows this corner](the-skunk-knows-this-corner.html) | Why 96 layouts from four two-sided pieces soon look familiar: all eight sides are seen by evening five. | Our own question | [Ricochet Robots](../examples/ricochet-robots/README.md) |
| 8 | [Two windows on one pond](two-windows-on-one-pond.html) | How two computers show the same moving water from one number and a clock, and what spoils it. | Our own question | [Sea of Thieves](../examples/sea-of-thieves/README.md) |
| 8 | [Who bit first?](who-bit-first.html) | Which rules give the same result on two computers when events arrive in another order, and which don't. | Our own question | [Rainbow Six Siege](../examples/rainbow-six-siege/README.md) |
| 7 | [A deal from its number](freecell-deals.html) | How one number deals the same 52 cards to everybody, and which deals nobody can win. | How the game does it | [Microsoft FreeCell](../examples/freecell/README.md) |
| 7 | [A die or a bag](die-or-bag.html) | Why Threes deals from a shuffled bag and not by dice: long runs of one piece stay rare. | How the game does it | [Threes!](../examples/threes/README.md) |
| 7 | [One seed, a stream for each kind of draw](balatro-seed.html) | How one seed fixes Balatro's shops: every kind of draw gets its own row of random numbers. | How the game does it | [Balatro](../examples/balatro/README.md) |
| 7 | [Both on the same day](both-on-the-same-day.html) | Why waiting for two chance events at once takes so long, and why limiting each doesn't help. | Our own question | [Blue Prince](../examples/blue-prince/README.md) |
| 7 | [Everybody keeps their garden plot](everybody-keeps-their-garden-plot.html) | Why a place worked out from a thing's own name stays put when others come or go. | Our own question | [Beat Hazard](../examples/beat-hazard/README.md) |
| 7 | [I turned the knob. Did anything happen?](i-turned-the-knob.html) | A small change in odds shows only after many samples, or sooner if drafts are compared and chosen. | Our own question | [Endless Web](../examples/endless-web/README.md) |
| 7 | [Six seeds in every box](six-seeds-in-every-box.html) | Why spreading good things evenly over separate draws gives the least steady total, and bundling them steadies it. | Our own question | [Boggle](../examples/boggle/README.md) |
| 7 | [The figure that never came](the-figure-that-never-came.html) | How to find rare content that works when called by hand but never appears, by counting many runs. | Our own question | [Blue Prince](../examples/blue-prince/README.md), [Remnant II](../examples/remnant-ii/README.md) |
| 7 | [The good seed is gone](the-good-seed-is-gone.html) | Why a repair early in a generator changes every old seed, and one at the end only few. | Our own question | [Anno](../examples/anno/README.md) |
| 7 | [The kite that needs its string](the-kite-that-needs-its-string.html) | How the odds change when results with a missing partner are thrown away, or get their partner added. | Our own question | [KeyForge](../examples/keyforge/README.md) |
| 7 | [Two painters, one die](two-painters-one-die.html) | Why one seed can give 200 results when two workers share random numbers, and which repairs hold. | Our own question | [7 Days to Die](../examples/7-days-to-die/README.md) |
| 6 | [Mine floors that change each day](stardew-floors.html) | Which parts of Stardew Valley's mine floors are fixed, which change each day, and which on every visit. | How the game does it | [Stardew Valley](../examples/stardew-valley/README.md) |
| 6 | [How an endless game chooses what comes next](what-comes-next-on-the-ring.html) | Finished patterns in an order set by chance let an endless game feel wild and still be learned. | How the game does it, in outline | [Super Hexagon](../examples/super-hexagon/README.md) |
| 6 | [A newt in every tea tin](a-newt-in-every-tea-tin.html) | Why numbers that count up, like barcodes, give neighbours the same result, and what parts them. | Our own question | [Found numbers](../examples/found-numbers/README.md) |
| 6 | [The mill at the other end of the valley](the-mill-at-the-other-end.html) | Why placing linked sites by chance leaves some villages hopeless and others dull, and what helps. | Our own question | [Transport Fever](../examples/transport-fever/README.md) |
| 6 | [Two people, one dune](two-people-one-dune.html) | How two computers keep the same diggable ground: send each dig in one order, and compare check numbers. | Our own question | [Astroneer](../examples/astroneer/README.md) |
| 5 | [A place for the tea house](a-place-for-the-tea-house.html) | How long it takes to find a special place in generated land, and what later changes do. | Our own question | [Starflight](../examples/starflight/README.md) |
| 5 | [Soup of the day](soup-of-the-day.html) | How everybody gets the same daily item from a stored list, and why removing one shifts later days. | Our own question | [Wordle](../examples/wordle/README.md) |
| 5 | [Ten stalls for tonight's market](ten-stalls-for-tonights-market.html) | When card boxes are mixed, things in every box stay common, but one box's theme ends up alone. | Our own question | [Dominion](../examples/dominion/README.md) |

### Noise

7 demos. The guidelines: [Noise](../general/noise.md).

| Score | Demo | What you learn | Label | Game page |
| --- | --- | --- | --- | --- |
| 9 | [Curves that follow a grid of angles](flow-fields.html) | How to draw flowing curves: a grid of angles, and lines that follow it in small steps. | A known method |  |
| 8 | [One noise, seven layers](one-noise-many-layers.html) | How a whole small map comes from flat slices of one noise, each slice for one kind of thing. | How the game does it | [Crafter](../examples/crafter/README.md) |
| 8 | [Noise that keeps to its band](wavelet-noise.html) | How to make noise that holds detail of one size only, so that nothing flickers far away. | A known method |  |
| 8 | [Perlin noise, repaired by its inventor](improving-noise.html) | What was wrong with the first Perlin noise, and how a new curve and 12 fixed directions mend it. | A known method |  |
| 8 | [Simplex noise, corner by corner](simplex-noise.html) | How simplex noise works: three corners of a triangle each add a small bump that fades out. | A known method |  |
| 7 | [Terrain from one noise with many knobs](nms-uber-noise.html) | How one noise function with many settings can make hills, ridges, worn slopes and bent valleys. | How the game does it, in outline | [No Man's Sky](../examples/no-mans-sky/README.md) |
| 5 | [How many waves hide a wave?](how-many-waves-hide-a-wave.html) | Ground from a few sine waves repeats visibly; each doubling of the view costs about ten more waves. | Our own question | [Zarch and Lander](../examples/zarch/README.md) |

### Density functions

7 demos. The guidelines: [Density functions](../general/density-functions.md).

| Score | Demo | What you learn | Label | Game page |
| --- | --- | --- | --- | --- |
| 9 | [The overworld from density functions](minecraft-overworld.html) | How Minecraft shapes its land since 1.18: one function decides for each block whether it is solid. | How the game does it | [Minecraft](../examples/minecraft/README.md) |
| 9 | [A world from one function](terrain-pipeline.html) | How one function of position gives a whole block world: hills, overhangs and caves. | A known method | [Terraria](../examples/terraria/README.md) |
| 8 | [A cellar in the sky](a-cellar-in-the-sky.html) | How floating islands come from one noise and two ramps, and how to find rock thick enough for a room. | How the game does it |  |
| 8 | [A sculpture from a list of edits](dreams-edits.html) | How Dreams kept a sculpture as a list of shapes and skipped most of the work of evaluating it. | How the game does it | [Dreams](../examples/dreams/README.md), [Space Engineers](../examples/space-engineers/README.md) |
| 8 | [Asteroids kept as a recipe](recipe-asteroids.html) | How Space Engineers keeps an asteroid as a short recipe and stores only what players changed. | How the game does it | [Space Engineers](../examples/space-engineers/README.md) |
| 8 | [A land from a stack of rules](land-from-rules.html) | How a planet can be a short list of rules that is asked for the height of any point. | How the game does it, in outline | [Star Wars Galaxies](../examples/star-wars-galaxies/README.md) |
| 8 | [A planet is a number for every point](a-planet-is-a-number-for-every-point.html) | How a whole planet that players can dig is only numbers: small functions added up for each point alone. | How the game does it, in outline | [Astroneer](../examples/astroneer/README.md) |

### Cellular automata

8 demos. The guidelines: [Cellular automata](../general/cellular-automata.md).

| Score | Demo | What you learn | Label | Game page |
| --- | --- | --- | --- | --- |
| 10 | [Caves from cellular automata](cellular-automata.html) | How random noise becomes caves when each tile copies most of its neighbours, and how to join them. | A known method |  |
| 10 | [The jelly nobody drew](the-jelly-nobody-drew.html) | How one smooth rule on a grid of numbers makes a gliding creature that random starts rarely find. | A known method | [Lenia](../examples/lenia/README.md) |
| 9 | [A hedge from five neighbours](a-hedge-from-five-neighbours.html) | What a maze rule that sees only five neighbours can promise, and how to prove it. | How the game does it | [Entombed](../examples/entombed/README.md) |
| 9 | [A world where every pixel falls](falling-sand.html) | How a world of falling pixels works: a rule or two per material, updated from the bottom up. | A known method | [Noita](../examples/noita/README.md), [Sandspiel](../examples/sandspiel/README.md) |
| 8 | [Four seeds to a tray](four-seeds-to-a-tray.html) | How falling grains are moved in separate blocks of four cells, so that processors can share the work. | A known method |  |
| 7 | [A garden from one falling number](garden-from-a-number.html) | How a flower grows from one cell whose number falls, and why the update order makes heaps lean. | How the game does it | [Sandspiel](../examples/sandspiel/README.md) |
| 6 | [A planet of sectors, and one made playable](mindustry-sectors.html) | How Mindustry makes a playable map: carve, smooth, join rooms by paths, close what can't be reached. | How the game does it | [Mindustry](../examples/mindustry/README.md) |
| 6 | [Who goes first?](who-goes-first.html) | If things act in the order of a list, some directions and neighbours are favoured, and players notice. | Our own question | [The Powder Toy](../examples/the-powder-toy/README.md) |

### Sampling

7 demos. The guidelines: [Sampling](../general/sampling.md).

| Score | Demo | What you learn | Label | Game page |
| --- | --- | --- | --- | --- |
| 8 | [Ore patches from spot noise](factorio-ores.html) | How Factorio spreads ore: each region has a budget, spent on random points until it is used up. | How the game does it | [Factorio](../examples/factorio/README.md) |
| 8 | [Paths from too many links](starlanes-thinned-out.html) | How FreeOrion makes star lanes: link all neighbours, then remove every link that has a short way round. | How the game does it | [FreeOrion](../examples/freeorion/README.md) |
| 8 | [Shares of one garden](shares-of-one-garden.html) | How VCMI turns a plan of sizes and links into a map with fitting regions and natural borders. | How the game does it | [VCMI](../examples/vcmi/README.md) |
| 8 | [Points kept by removing the most crowded](sample-elimination.html) | How to get an exact number of evenly spaced points: scatter too many, then remove the most crowded. | A known method |  |
| 7 | [Points, cells and a map graph](sampling-and-voronoi.html) | How scattered points become the regions of a map, and why evenly spaced points give better regions. | A known method | [Realm of the Mad God](../examples/realm-of-the-mad-god/README.md) |
| 7 | [The post road through one village](the-post-road-through-one-village.html) | Why shortcuts that meet in one place crowd it, and why routes that run straight through don't. | Our own question | [EVE Online](../examples/eve-online/README.md) |
| 6 | [Every fence in its own strip](every-fence-in-its-own-strip.html) | How to keep random border lines from crossing: test and redraw them, or give each its own space. | Our own question | [Palapeli](../examples/palapeli/README.md) |

### Constraint solving

13 demos. The guidelines: [Constraint solving](../general/constraint-solving.md).

| Score | Demo | What you learn | Label | Game page |
| --- | --- | --- | --- | --- |
| 9 | [A dungeon from an answer set program](asp-dungeon.html) | How to describe a dungeon by rules alone and let a solver find maps that obey them all. | A known method |  |
| 9 | [A seamless world from hand-made tiles](herringbone-wang-tiles.html) | How hand-made map pieces with matching edges fill a world without any search and hide their seams. | A known method | [Noita](../examples/noita/README.md) |
| 9 | [Wave Function Collapse](wave-function-collapse.html) | How a computer fills a grid with tiles so that every pair of neighbours fits. | A known method | [Townscaper](../examples/townscaper/README.md) |
| 9 | [What the little mosaic taught](what-the-little-mosaic-taught.html) | What a program learns from one tiny picture when it grows a larger one, and what it misses. | A known method | [WaveFunctionCollapse](../examples/wavefunctioncollapse/README.md) |
| 8 | [Inherit first, then solve the rest](inherit-then-solve.html) | How a child gets some of its parents' traits, and a solver adds others that don't contradict them. | How the game does it | [City of Gangsters](../examples/city-of-gangsters/README.md) |
| 8 | [A level built round your platforms](a-level-built-round-your-platforms.html) | Between two fixed platforms moving the others may never help, while one changed action, such as a spring, does. | How the game does it, in outline | [Tanagra](../examples/tanagra/README.md) |
| 8 | [A road that never turns sharply](a-road-that-never-turns-sharply.html) | Forbidding sharp turns leaves so few road shapes that ten pieces, turned and mirrored, can pave an endless road. | How the game does it, in outline | [Darkest Dungeon II](../examples/darkest-dungeon-ii/README.md) |
| 8 | [Model synthesis and Wave Function Collapse](model-synthesis.html) | Why filling a large map in rows or small blocks can fail less often than Wave Function Collapse. | A known method |  |
| 8 | [Nobody ordered that word](nobody-ordered-that-word.html) | Why a program that picks words at random still uses the same few again and again. | Our own question | [Crosswords by computer](../examples/crosswords/README.md) |
| 8 | [Which two of the six?](which-two-of-the-six.html) | When wishes can't all be met, a program should name the few that clash, not just say no. | Our own question | [Tanagra](../examples/tanagra/README.md) |
| 7 | [Who sits down first?](who-sits-down-first.html) | The order in which a story event fills its roles can decide whether it ever happens. | Our own question | [Old World](../examples/old-world/README.md) |
| 6 | [Islands you can walk across](walkable-islands.html) | How Bad North fits tiles into an island while checking that soldiers can walk and ships can land. | How the game does it, in outline | [Bad North](../examples/bad-north/README.md) |
| 6 | [How many trellises can the gardener weave?](how-many-trellises.html) | A short sum estimates how many solutions a matching puzzle has, but one case can still have none. | Our own question | [Crosswords by computer](../examples/crosswords/README.md) |

### Grammars

9 demos. The guidelines: [Grammars](../general/grammars.md).

| Score | Demo | What you learn | Label | Game page |
| --- | --- | --- | --- | --- |
| 10 | [A turn in slow motion](a-turn-in-slow-motion.html) | In a puzzle engine a key press marks a wish to move; rules change it before anything moves. | How the game does it | [PuzzleScript](../examples/puzzlescript/README.md) |
| 9 | [A mole with a list of wishes](a-mole-with-a-list-of-wishes.html) | How pairs of small pictures dig a maze, and why the order of the rules changes everything. | How the game does it | [MarkovJunior](../examples/markovjunior/README.md) |
| 9 | [Three lines become a sculpture](three-lines-become-a-sculpture.html) | How a short rule that calls itself grows a shape in space, and why one degree can change everything. | How the game does it | [Structure Synth](../examples/structure-synth/README.md) |
| 8 | [Plants from rewriting rules](l-systems.html) | How a few rules for replacing letters grow a string that, read as drawing commands, becomes a plant. | A known method |  |
| 8 | [Sentences from a grammar](text-grammars.html) | How a program writes sentences from lists of phrases with gaps, and keeps them from sounding alike. | A known method |  |
| 8 | [The curtain is going up](the-curtain-is-going-up.html) | If work on a growing shape may be stopped at any moment, do the largest part first. | Our own question | [Structure Synth](../examples/structure-synth/README.md) |
| 7 | [A hundred corals of one age](a-hundred-corals-of-one-age.html) | When a shape grows by forking, each way to stop it evens out size or age, rarely both. | Our own question | [Structure Synth](../examples/structure-synth/README.md) |
| 6 | [A story inside a story](a-story-inside-a-story.html) | How a text generator keeps each hero's name, even when one story is told inside another. | How the game does it | [Tracery](../examples/tracery/README.md) |
| 6 | [A bookshelf that comes out even](a-bookshelf-that-comes-out-even.html) | Which ready-made pieces fill a wall of any length: a second, well-chosen width helps most. | Our own question | [City Sample](../examples/city-sample/README.md) |

### Agents and random walks

6 demos. The guidelines: [Agents and random walks](../general/agents.md).

| Score | Demo | What you learn | Label | Game page |
| --- | --- | --- | --- | --- |
| 9 | [How a rough sketch steers diggers that have never seen it](cogmind-tunnelers.html) | With a few strokes, a person can plan what all maps have in common, though chance digs each of them. | How the game does it, in outline | [Cogmind](../examples/cogmind/README.md) |
| 9 | [Mazes from random walks](mazes.html) | Different ways to carve a maze without loops, and the texture that each one leaves behind. | A known method |  |
| 9 | [When do you stop the slime?](when-do-you-stop-the-slime.html) | How simple walkers that follow each other's trail draw a network, and why it never stays the same. | A known method | [Physarum](../examples/physarum/README.md) |
| 8 | [A river from a brush](river-from-a-brush.html) | How SimCity draws a river: a brush on a random walk that sometimes returns to its course. | How the game does it | [SimCity](../examples/simcity/README.md) |
| 8 | [How diggers that see nothing hide a treasure well](floor-by-diggers.html) | How diggers that see nothing still hide a treasure in the farthest corner: they mark every end of their way. | How the game does it, in outline | [Nuclear Throne](../examples/nuclear-throne/README.md) |
| 8 | [An island raised by agents](agent-island.html) | How simple walking agents raise an island: some make coast, some mountains, some beaches, some rivers. | A known method |  |

### Search-based and evolutionary generation

23 demos. The guidelines: [Search-based and evolutionary generation](../general/search-based.md).

| Score | Demo | What you learn | Label | Game page |
| --- | --- | --- | --- | --- |
| 10 | [A house that follows your fear](a-house-that-follows-your-fear.html) | How a program finds a house for a feeling: change by chance, count points, and let the better ones multiply. | How the game does it | [Sonancia](../examples/sonancia/README.md) |
| 9 | [Genes that can only grow](genes-that-only-grow.html) | If changes can only make a gene longer, everything drifts to extremes, even when nobody chooses. | How the game does it, in outline | [Wobbledogs](../examples/wobbledogs/README.md) |
| 9 | [How random bodies come to swim](random-bodies-learn-to-swim.html) | Asked only to get far, random bodies come to swim, but whether they can aim is left to luck. | How the game does it, in outline | [Ecosystem](../examples/ecosystem/README.md) |
| 9 | [Levels by search: one winner, or the best of every kind](map-elites.html) | How a search improves levels bit by bit, and how a map keeps the best of every kind. | A known method |  |
| 9 | [Sixteen dice full of words](sixteen-dice-full-of-words.html) | How a program finds all words at once, and why accepting a poorer board can lead to a better one. | A known method | [Boggle](../examples/boggle/README.md) |
| 9 | [Two groups in every cell: what broken scripts are good for](two-groups-per-cell.html) | Why a search should keep broken candidates: two broken parents can have a child that works. | A known method | [Talakat](../examples/talakat/README.md) |
| 8 | [A tree of niches, and creatures bred to fill it](niche-tree.html) | How a game keeps many species alive: every way to make a living has room for one. | How the game does it | [Thrive](../examples/thrive/README.md) |
| 8 | [The score they asked for](the-score-they-asked-for.html) | A search gives what its score pays for: asked for speed, tall figures simply fall over. | How the game does it, in outline | [Evolved Virtual Creatures](../examples/evolved-virtual-creatures/README.md) |
| 8 | [Images evolved from expressions](evolved-images.html) | How pictures are bred: a formula paints each one, small changes make children, and you pick the parent. | A known method | [Genetic Images](../examples/genetic-images/README.md) |
| 8 | [Next door or anywhere](next-door-or-anywhere.html) | Where a new candidate lands decides how fast one success takes over and how much choice is left. | A known method | [Avida](../examples/avida/README.md) |
| 8 | [Nobody asked for pink hats](nobody-asked-for-pink-hats.html) | Colours copied with tiny errors often end up garish, because half of all mixtures are garish. | Our own question | [Species](../examples/species-alre/README.md) |
| 8 | [The new oar came last](the-new-oar-came-last.html) | A changed body is often worse at first, so let it compete only with equally new ones. | Our own question | [Ecosystem](../examples/ecosystem/README.md) |
| 7 | [A program that reads the dungeon room you drew](a-program-that-reads-your-room.html) | How a program names the parts of a dungeon room, and why its favourite may look nothing like yours. | How the game does it, in outline | [Evolutionary Dungeon Designer](../examples/evolutionary-dungeon-designer/README.md) |
| 7 | [A slide for otters](a-slide-for-otters.html) | The cheapest way down is a dull ride; scoring whole lines and changing good ones gives better rides. | How the game does it, in outline | [Riders Republic](../examples/riders-republic/README.md) |
| 7 | [Uneven teams on purpose](uneven-teams-on-purpose.html) | How to get a random match with a chosen imbalance: draw until it fits, or push the draw. | How the game does it, in outline | [Really Bad Chess](../examples/really-bad-chess/README.md) |
| 7 | [First prize, tail first](first-prize-tail-first.html) | If a score only asks how far something swims, half of the winners swim backwards. | Our own question | [Ecosystem](../examples/ecosystem/README.md) |
| 7 | [The hedge that nobody copied](the-hedge-that-nobody-copied.html) | Why a helper that keeps breeding variants ignores your newest stroke, and what makes it take it up. | Our own question | [Evolutionary Dungeon Designer](../examples/evolutionary-dungeon-designer/README.md) |
| 7 | [The lonely summit](the-lonely-summit.html) | Changing a puzzle step by step seldom finds the hardest one; starting again often helps more than patience. | Our own question | [Rush Hour](../examples/rush-hour/README.md) |
| 7 | [The luckiest of a thousand](the-luckiest-of-a-thousand.html) | The best of many tries was partly lucky, so test the leaders again before you believe their score. | Our own question | [MarioGAN](../examples/mario-gan/README.md) |
| 6 | [Breeding bot tastes](quake-bot-breeding.html) | How a shooter's code breeds what its bots like to fetch, and why the result is never saved. | How the game does it | [Quake III Arena](../examples/quake-iii-arena/README.md) |
| 6 | [Six cakes that look the same](six-cakes-that-look-the-same.html) | Six suggestions differ more when picked from many changed copies than when bred for difference. | Our own question | [Sentient Sketchbook](../examples/sentient-sketchbook/README.md) |
| 6 | [Two jobs for one part](two-jobs-for-one-part.html) | A new part that pays only with a partner needs a step in between that already pays alone. | Our own question | [The Sapling](../examples/the-sapling/README.md) |
| 6 | [Which brush has children?](which-brush-has-children.html) | A score made from use can't tell what somebody likes from what the job made them use. | Our own question | [Galactic Arms Race](../examples/galactic-arms-race/README.md) |

### Simulation

9 demos. The guidelines: [Simulation](../general/simulation.md).

| Score | Demo | What you learn | Label | Game page |
| --- | --- | --- | --- | --- |
| 9 | [A climate that won't sit still](a-climate-that-swings.html) | Why values that depend on each other can swing for ever, and how keeping part of the old one helps. | A known method | [StarGen](../examples/stargen/README.md) |
| 9 | [A line that grows until it ruffles](differential-growth.html) | How a line that keeps getting longer, but keeps its distance, folds into ruffles like a lettuce leaf. | A known method |  |
| 8 | [A town with 140 years behind it](town-history.html) | How Bad News makes 140 years of a town while simulating only a few days a year in full. | How the game does it | [Bad News](../examples/bad-news/README.md) |
| 8 | [Rain and rivers from one wind](rainfall-and-rivers.html) | How one wind across a map gives rain on one side of the mountains, and rivers from that rain. | How the game does it | [Mapgen4](../examples/mapgen4/README.md) |
| 8 | [Rivers that carve the land](veloren-erosion.html) | How Veloren carves its land: for a hundred steps the ground rises while rivers cut it down. | How the game does it | [Veloren](../examples/veloren/README.md) |
| 8 | [Centuries of history in a few seconds](df-history.html) | How a world's history is simulated year by year, and why it is just a list of events. | How the game does it, in outline | [Dwarf Fortress](../examples/dwarf-fortress/README.md) |
| 8 | [Raindrops that move the ground](hydraulic-erosion.html) | How thousands of simulated raindrops wear valleys into bumpy land made of noise. | A known method |  |
| 7 | [The planet that never turns](the-planet-that-never-turns.html) | Why averaging first and calculating afterwards gives a wrong mean temperature, by up to 125 degrees. | A known method | [Universe Sandbox](../examples/universe-sandbox/README.md) |
| 6 | [Mud that mends a river](mud-that-mends-a-river.html) | How one missing rule, water thick with soil, turns a deep and angular river bed into a wide one. | How the game does it, in outline | [From Dust](../examples/from-dust/README.md) |

### Machine learning

15 demos. The guidelines: [Machine learning](../general/machine-learning.md).

| Score | Demo | What you learn | Label | Game page |
| --- | --- | --- | --- | --- |
| 9 | [Thirty-two numbers make a level](thirty-two-numbers-make-a-level.html) | How a trained network turns numbers into a level, and how a search finds good numbers for a wish. | How the game does it | [MarioGAN](../examples/mario-gan/README.md) |
| 9 | [A spiral written as a table](a-spiral-written-as-a-table.html) | A table of shots knows each shot but not the rule behind them, so small errors break the pattern. | How the game does it, in outline | [Keiki](../examples/keiki/README.md) |
| 9 | [A level evolved to match an example's tile patterns](pattern-divergence.html) | How to grow a level in one example's style: match the counts of its small tile patterns. | A known method |  |
| 9 | [A Markov chain that obeys constraints](constrained-markov.html) | How to make a level learned from examples obey rules: redraw only the parts that break them. | A known method |  |
| 8 | [Goals that survive a clean-up](goals-after-cleanup.html) | How to delete bad recipes without breaking goals already planned: protect the nearest days, repair the rest. | How the game does it | [Infinite Alchemy](../examples/infinite-alchemy/README.md) |
| 8 | [Halfway between two ribbons](halfway-between-two-ribbons.html) | To mix two finished things, walk between their learned descriptions; mixing their parts by coin breaks them. | A known method | [MusicVAE](../examples/music-vae/README.md) |
| 8 | [Levels from n-grams](ngram-levels.html) | How new platform levels come from old ones: count which slice follows which, then draw slice by slice. | A known method |  |
| 8 | [New names from old ones](markov-names.html) | How a program makes new names: it counts which letter follows which and draws from these counts. | A known method |  |
| 8 | [Prompts made by counting](prompts-by-counting.html) | How training levels get their captions without a writer: a program counts things and turns counts into words. | A known method | [MarioGPT](../examples/mario-gpt/README.md) |
| 8 | [Seen and unseen levels](seen-and-unseen-levels.html) | A program trained on few levels learns them by heart, so test it on levels it never saw. | A known method | [Procgen Benchmark](../examples/procgen-benchmark/README.md) |
| 7 | [One bracket at a time](one-bracket-at-a-time.html) | How a program invents board games: replace one rule of a good game, play it, keep the best. | A known method | [GAVEL](../examples/gavel/README.md) |
| 7 | [A world that exists only on the screen](world-on-the-screen.html) | Why a world that a model draws picture by picture forgets places, and how small faults grow. | Our own question | [Oasis](../examples/oasis/README.md) |
| 7 | [The sprinkler that fools three meters](the-sprinkler-that-fools-three-meters.html) | Three common measures can stay the same after a pattern is shuffled, because none looks at the order. | Our own question | [Keiki](../examples/keiki/README.md) |
| 7 | [Which way does the lamp turn next?](which-way-does-the-lamp-turn.html) | Whether a network can learn directions depends on how they are written: as degrees, two coordinates, or turns. | Our own question | [Keiki](../examples/keiki/README.md), [RoboRosewater](../examples/roborosewater/README.md) |
| 6 | [Strips and a check](strips-and-a-check.html) | Pasting strips of a level and checking the result can make good new pieces without any training. | Our own question | [MarioGAN](../examples/mario-gan/README.md) |

## Archive

Demos that no page shows any more. They still work, and each says why it is here. The number behind the demo to see instead is its score.

| Score | Demo | Game page | Since | Why it is here | See instead |
| --- | --- | --- | --- | --- | --- |
| 7 | [Shelves for an old cat](shelves-for-an-old-cat.html) | [Tanagra](../examples/tanagra/README.md) | 31 December 2026 | The new demo shows the same method where it belongs, in a jumping level. Step 7, on what a named reason is worth after a bare no, is still worth a look. | [A level built round your platforms](a-level-built-round-your-platforms.html) (8) |
| 6 | [Does the enemy learn, or is it luck?](does-the-enemy-learn-or-is-it-luck.html) | [Phoenix Point](../examples/phoenix-point/README.md) | 31 December 2026 | A question of our own about how long players need to notice that an enemy learns. The new demo follows the game's own plan. | [Whoever wins gets the harder game](whoever-wins-gets-the-harder-game.html) (9) |
| 6 | [The one gap in the hedge](the-one-gap-in-the-hedge.html) | [Islands of Insight](../examples/islands-of-insight/README.md) | 1 January 2027 | The new demo follows the makers' program in its own order. Here simple players test the chosen puzzles in the last steps, and they don't get stuck longer at the key position than elsewhere. | [The move that everything hangs on](the-move-that-everything-hangs-on.html) (9) |
| 5 | [Room for one more tent](room-for-one-more-tent.html) | [Populous](../examples/populous/README.md) | 31 December 2026 | It counts how an invented warden with invented prices levels invented meadows, and the result is what one expects. Its question, how much of a generated land is left when players may reshape it, is still a good one. | [How a short table becomes five hundred worlds](five-hundred-worlds-from-a-table.html) (9) |
| 5 | [The one behind reads the bends](the-one-behind-reads-the-bends.html) | [DiRT 4](../examples/dirt-4/README.md) | 1 January 2027 | It asks several questions of our own. Two of them aren't in the new demo: how soon the same pieces come back, and when a call comes too late. | [Every bend called, on a road made just now](every-bend-called-on-a-road-made-just-now.html) (8) |
| 5 | [Two paths mown last](two-paths-mown-last.html) | [MiniHack](../examples/minihack/README.md) | 1 January 2027 | The new demo runs the level file's own rules line by line. Here seven ways to place the paths are compared, among them one that does harm, and a search finds the squares that can't be reached. | [Two lines that keep the promise](two-lines-that-keep-the-promise.html) (10) |
| 5 | [Which market shall we open?](which-market-shall-we-open.html) | [Populous](../examples/populous/README.md), [Anno](../examples/anno/README.md) | 31 December 2026 | Most of its steps show what anybody would expect, and sorting by shade only helps because we built a judge who likes shade. Step 8, when to stop looking, is still worth a look. | [The luckiest of a thousand](the-luckiest-of-a-thousand.html) (7), [A place for the tea house](a-place-for-the-tea-house.html) (5) |
| 4 | [A tree from sixty bits](a-tree-from-sixty-bits.html) | [The Powder Toy](../examples/the-powder-toy/README.md) | 31 December 2026 | It puts growth rules of its own in place of the game's public ones, so its counts differ from the game's. Its second half, on crossing two seeds and breeding towards a goal, is still worth a look. | [How a grain of seed grows its tree](a-tree-that-carries-its-plan.html) (10) |
| 4 | [Plain rooms, better tools](plain-rooms-better-tools.html) | [Heat Signature](../examples/heat-signature/README.md) | 31 December 2026 | It counts how invented tools do in an invented cellar, although the designer's real rules for building ships are known. Its last step is hard to follow and takes back part of the main idea. | [How a ship is put together from rooms](a-ship-from-rooms.html) (9) |
| 3 | [Four boxes, then the windmill](four-boxes-then-the-windmill.html) | [Minecraft Dungeons](../examples/minecraft-dungeons/README.md) | 31 December 2026 | Its results follow from habits that we gave the caterpillars, and seven questions leave no room for one. What a single bad join does, in step 8, is still worth a look. | [A mission from rooms in order](a-mission-from-rooms-in-order.html) (8) |

<!-- /overview -->

## The demo contract

Every demo follows these rules, and `npm test` ([`scripts/test_demos.mjs`](../scripts/test_demos.mjs)) checks the ones marked *(tested)*.

### Files

- One self-contained HTML file per demo: `demos/<name>.html`. No external scripts, fonts, images or network requests, and no cookies or storage.
- It works when opened directly from the file system, on the website, and embedded in a page.
- The main drawing is a `<canvas id="view">` with an `aria-label` that describes the current step. *(tested)*
- The footer cites the sources the demo implements, with links. Summarise in your own words: don't copy code or text from them.

### Label

Every demo has a row in [`demos.csv`](demos.csv), and `python3 scripts/demos.py fix` writes the label box and the overview above from it. *(tested)*

| Column | What goes in |
| --- | --- |
| `demo`, `title` | The file name without `.html`, and a short title |
| `kind` | `game`, `outline`, `method` or `own`: where the rules that run in most of the steps come from |
| `told` | What comes from the sources, and from whom, in at most 28 words |
| `ours` | What we made up, in at most 20 words. If only the outline is told, say so plainly: "every rule, chance and number" |
| `learn` | What a reader learns, in one plain sentence of at most 20 words that makes sense without the title |
| `topic` | The guideline page under which a reader would look for it, such as `specific/dungeons` |
| `focus`, `insight`, `ease` | Points for staying with one question (0 to 2), for what a reader takes away (0 to 3) and for how easy it is to use and read (0 to 2). [RANKING.md](../RANKING.md#scoring-demos) says when to give which. With 1 to 3 points for the label they add up to the score |
| `extra`, `about` | Optional: the steps that turn to something else, such as `8 9 10`, and in at most 20 words what they are about. The label box says so, and their buttons get a dashed border. A new demo needs no such steps: give a second question a demo of its own |

The box has the class `demo-label` and the attribute `data-demo-label`. Don't use either name for anything else in a demo.

### Moving a demo to the archive

No demo is deleted, because we may need it, or a part of it, later. One that no longer teaches enough goes into the archive ([ADR-0009](../docs/decisions/0009-weak-demos-go-to-an-archive.md)): *(tested)*

1. Add a row to [`archive.csv`](archive.csv): the demo, the game pages it was on (folders in `examples/`, may be empty), the day (`2026-12-31`), why it goes there in one or two sentences, and which demos to see instead (file names, separated by spaces; may be empty). Its row in `demos.csv` stays, with its points.
2. Take its embeds out of the pages in `general/`, `specific/` and `examples/`, with the text around them. A plain link may stay.
3. Run `python3 scripts/demos.py fix`. It moves the demo to the end of the overview and writes the reason into its label box.

The file keeps its name, so old links still work, and it's still tested. To bring a demo back, take its row out of `archive.csv` and embed it again.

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

The demo updates the hash with `history.replaceState` as the reader changes things, and listens for `hashchange`. It writes the address only when its own state has changed. Written again on every redraw, a new address that arrives during a resize would be lost. *(tested)* It never changes the query string (the part before `#`): on the website, an embedded demo gets `?from=` and `fromtitle=` there, the page and embed it sits in. *(tested)*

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

After every render, set `window.pggDemo = { steps: <number of steps>, step: <current step, from 1>, rendered: <a counter that increases on every render> }`. *(tested)* If a step goes on working after its first picture, set it only when the first complete picture is there. Otherwise the test may compare two unfinished ones.

### Quality

- One idea per step, with a plain-English explanation of one to four sentences.
- In the notes, one paragraph that begins with **In more detail.** It gives the exact rule with the usual name of the technique, says what one or two settings change, and what the method can't do or costs. It's for whoever wants to know more after the steps, so it explains and doesn't list, and it speaks about the method, not about the reader's own game.
- A way to "show the inside": the field, queue or state that drives the current step.
- Light and dark mode, with a three-way **Auto / Light / Dark** switch at the top right of the full page, which stays there however long the title is (a long title wraps beside it, and on a phone the switch sits above the title) *(tested)*: Auto follows the system and writes nothing, Light and Dark write `theme` to the address, and the canvas palette follows the switch as well as the page. The switch is full-page only (`data-full-only`), because embedded demos take the theme from the website. Labelled controls, `aria-pressed` on step buttons, arrow keys to change step, and no horizontal scrolling at 390 pixels wide.
- Keep a full render fast. Show how long it took where cost is part of the lesson.

## Embedding

See [CONTRIBUTING.md](../CONTRIBUTING.md#5-demos) for the Markdown that embeds a demo in a page. On the website, a small script ([`scripts/site_extras.py`](../scripts/site_extras.py) writes it to `assets/demos.js`) loads the demo when the reader scrolls to it, passes the website's theme, and sizes the frame.

On the website, every embed has a stable anchor (`#demo-1`, `#demo-2`, … in page order), and so does every plain link to a demo, such as those in the demo tables and in "Start here" (`#demo-link-1`, …). The build adds a small script to every demo it publishes. "Open full demo", or a plain link, then opens the full demo with the address of the page and the embed or link it came from, and the full demo shows **"← Back to *page*"**, which returns to that spot. Links from one demo to another keep the way back. The link appears only when the demo was opened from a page of the website, and only for addresses on the website itself. The demo files in this folder don't contain the script; it is `DEMO_BACK_JS` in [`scripts/build_site.py`](../scripts/build_site.py).
