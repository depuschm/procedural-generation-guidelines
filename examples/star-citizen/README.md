# Star Citizen: planets painted by a few, and painted again

Star Citizen is an online game about life in space, for PC. Players fly a ship from orbit down to the ground, get out and walk, without a loading screen ([Terra Firmer, 2019](https://www.youtube.com/watch?v=IfCc_aDNsAw)). The makers, Cloud Imperium Games, still call it an alpha, and add to it in numbered versions. This page is about its planets and moons, which players could first land on in December 2017 ([Alpha 3.0.0](https://robertsspaceindustries.com/en/comm-link/transmission/16349-Star-Citizen-Alpha-300)). Since December 2026 the newest of them, Nyx I, is made in a new way ([Alpha 5.0](https://robertsspaceindustries.com/en/comm-link/Patch-Notes/21486-Star-Citizen-Alpha-50)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

A planet the size of Nyx I has more than 12 million square kilometres. A handful of artists can't paint that, and the studio didn't want to leave it to a program either. So it looked for something in between, and has changed its answer four times. That makes the game a rare case: one team, one task, and five methods, each explained by the people who used it.

- **One stroke paints the whole planet.** In the fourth version, artists paint conditions and not places. Whoever paints a spot at 20 °C and 50% humidity paints every spot with these values ([below](#one-stroke-for-the-whole-planet)).
- **Two numbers weren't enough.** They made work fast, but the far side of a planet looked like the near side. In the fifth version each plant carries rules of its own, and the plants compete ([below](#rules-that-failed-and-came-back)).
- **It isn't the extra data that brings the variety.** In a small model of ours, more data changes little as long as the mixtures of plants are finished beforehand ([below](#what-brings-the-variety)).
- **Each new method costs the old planets.** For the fourth version every planet and moon was done again. For the fifth, this still lies ahead ([below](#what-had-to-be-done-again)).
- **Places for people came last.** Outposts were put down by hand, one by one, until 2026. An architect who plays the game finds the new, automatic ones less believable ([below](#places-for-people)).

**Terms.** A *height map* is a picture whose brightness says how high the ground is. A *biome* is a kind of landscape, such as savanna. The studio's *ecosystem* was at first a square of land with its height map, its colours and its objects. *Scattering* means that a program puts down rocks and plants. An *object preset* is a finished mixture of such objects. *Planet Tech* is the studio's name for its method, and *V1* to *V5* are its versions. They aren't the versions of the game. *Stanton*, *Pyro* and *Nyx* are the three star systems. The *test server* is open to some players before a version comes out.

**A note on evidence.** Nearly everything here comes from the makers: talks on stage, films, reports and patch notes. The people who speak in them built the planets or the tools, so they speak first-hand. They also speak to their customers. We therefore keep apart what was announced, what was shown on a stage, and what players had ([Versions](#versions)). Independent are the interviews by Gamers Nexus, a few press reports and one review by a player. Talks were read as machine-made captions, which garble names, so we quote only what is clear. Nothing here comes from the game's files. Numbers of our own are marked, and [explained at the end](#how-our-model-was-made).

Related pages: [No Man's Sky](../no-mans-sky/README.md) works out its planets from seeds while people play, and [Elite Dangerous](../elite-dangerous/README.md) grows a whole galaxy from the top down. [Starfield](../starfield/README.md) joins ready-made squares of land at the landing place. [Far Cry 5](../far-cry-5/README.md) let plants compete before Star Citizen did. The page on [space](../../specific/space/README.md) explains how to lay a grid over a ball.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Cloud Imperium Games. In development, playable as an alpha. This page goes up to Alpha 5.0 of December 2026 (Developer) | [Alpha 5.0](https://robertsspaceindustries.com/en/comm-link/Patch-Notes/21486-Star-Citizen-Alpha-50), [letter, December 2026](https://robertsspaceindustries.com/en/comm-link/transmission/21505-Letter-From-The-Chairman) |
| Generates | The ground, its colours, rocks and plants. Caves and the insides of space stations by 2019. On Nyx I outposts, farms and mines as well. Game bits and game space in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers) (Developer) | [Terra Firmer, 2019](https://www.youtube.com/watch?v=IfCc_aDNsAw), [Alpha 5.0](https://robertsspaceindustries.com/en/comm-link/Patch-Notes/21486-Star-Citizen-Alpha-50) |
| When | The plan of a planet is made in the studio. Ground, objects and collision shapes are worked out from it during play, near the player (Developer) | [Terra Firmer, 2019](https://www.youtube.com/watch?v=IfCc_aDNsAw) |
| Seed | We found no mention of a seed that players could choose. All of them find the same planet (Developer) | [Alpha 5.0](https://robertsspaceindustries.com/en/comm-link/Patch-Notes/21486-Star-Citizen-Alpha-50) |
| Approach | V4: artists paint a table of climates. V5: more data about the land, partly from simulations, and rules for each object ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes), the terms are this page's) (Developer) | [Painting Planets, 2020](https://www.youtube.com/watch?v=kcaCEYZS1eE), [Brave New Worlds, 2024](https://www.youtube.com/watch?v=wYvPpQ25XGc) |
| How much | 12,566,371 km² on Nyx I, says the studio. That is exactly a ball with a radius of 1,000 km (our calculation) | [Letter, December 2026](https://robertsspaceindustries.com/en/comm-link/transmission/21505-Letter-From-The-Chairman) |
| Team | Three people at the core in July 2016, and two newcomers. Eleven in October 2018, two of them for light (Developer) | [Report, July 2016](https://robertsspaceindustries.com/en/comm-link/transmission/15444-Monthly-Studio-Report-July-2016), [Biome on the Range, 2018](https://www.youtube.com/watch?v=JNj986LBYD4) |

## Adopted references

- `7` [CitizenCon 2949: Terra Firmer](https://www.youtube.com/watch?v=IfCc_aDNsAw) (Marco Corbetta, Michel Kooper and Alistair Brown, 2019, video, 44 minutes; Developer): the way from V1 to V4, told by the people who made it, with the faults of each version. **Start here.**
- `7` [CitizenCon 2954: Brave New Worlds](https://www.youtube.com/watch?v=wYvPpQ25XGc) (Benoit Beauséjour, Ali Brown, Will Hain, Sebastian Schroeder, Ian Duforet and others, 2024, video, 84 minutes; Developer): what V4 couldn't do, and the plan for V5 and for settlements.
- `6` [Star Citizen Live: Painting Planets](https://www.youtube.com/watch?v=kcaCEYZS1eE) (Patrick Gladys, February 2020, video, 62 minutes; Developer): an artist paints a planet in the V4 editor, and answers questions.
- `6` [Star Citizen Alpha 5.0](https://robertsspaceindustries.com/en/comm-link/Patch-Notes/21486-Star-Citizen-Alpha-50) (Cloud Imperium Games, December 2026; Developer): what players really got of V5.
- `6` [Inside CIG: The Genesis of Alpha 5.0](https://www.youtube.com/watch?v=m_tukTfU-pk) (Cloud Imperium Games, December 2026, video, 20 minutes; Developer): why outposts had to be put down again whenever the land changed.
- `6` [Star Citizen Live: Making Mountains](https://www.youtube.com/watch?v=ksMQ4hYhfSA) (Patrick Gladys, October 2020, video, 64 minutes; Developer): how a height map is made, and how a few of them fill a planet.
- `6` [CitizenCon 2948: Biome on the Range](https://www.youtube.com/watch?v=JNj986LBYD4) (Patrick Gladys, 2018, video, 31 minutes; Developer): an ecosystem of V3, step by step.
- `6` [Sean Tracy on 64-bit Engine Tech & Procedural Edge Blending](https://gamersnexus.net/gg/2622-star-citizen-sean-tracy-64bit-engine-tech-edge-blending) (Steve Burke, Gamers Nexus, September 2016, title shortened; Developer interview): the step from V1 to V2.
- `5` [Chris Roberts on Star Citizen's Procedural Planets](https://gamersnexus.net/gg/2613-chris-roberts-star-citizen-procedural-planets-alpha3-citizencon) (Steve Burke, Gamers Nexus, September 2016, title shortened; Developer interview): what the head of the studio promised for V2.
- `5` [Environment Art AMA Recap](https://robertsspaceindustries.com/en/comm-link/transmission/17735-Environment-Art-AMA-Recap) (seven artists of the studio, August 2020; Developer): answers to players on roads, lava, caves and rocks in the way.
- `5` [CitizenCon 2953: The Future of StarEngine](https://www.youtube.com/watch?v=xKWa4WoTkV4) (Ali Brown and others, 2023, video, 95 minutes, title shortened; Developer): the first plans for V5, with an experiment in machine learning.
- `4` [An Architect Reviews Starchitect](https://www.youtube.com/watch?v=ag10i6106CU) (Morphologis, November 2026, video, 16 minutes; Analysis): the generated outposts compared with those made by hand.

## How it works

These are the steps of V4. It came to players in December 2019, and Stanton and Pyro still use it. The order is this page's.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Make a library of land.** An artist joins noises, shapes and erosion into a graph. Out comes a height map. Another random seed in the first node gives a new map | [Combining noise](../../general/noise.md#combining-and-shaping) | Developer (2018, 2020) | [Biome on the Range, 2018](https://www.youtube.com/watch?v=JNj986LBYD4), [Making Mountains, 2020](https://www.youtube.com/watch?v=ksMQ4hYhfSA) |
| 2 | **Bring all maps to one size.** Each covers exactly 4 × 4 km, and goes at most 1 km up and 1 km down. Only then do the values worked out from them mean the same everywhere | [One range for all results](../../general/noise.md#NOISE-9) | Developer (2019) | [Terra Firmer, 2019](https://www.youtube.com/watch?v=IfCc_aDNsAw) |
| 3 | **Work out climate for each map.** Simulations show where water runs and gathers, and that it is colder uphill. Formerly artists made finished masks of this. Now the data itself goes to the engine | [Simulation](../../general/simulation.md) | Developer (2019) | [Terra Firmer, 2019](https://www.youtube.com/watch?v=IfCc_aDNsAw) |
| 4 | **Fill a planet with 16 maps.** A planet has 16 places for height maps from the library. Each is shifted, and blended with itself and its neighbours | [Blending maps](../../specific/terrain/README.md) | Developer (2020) | [Making Mountains, 2020](https://www.youtube.com/watch?v=ksMQ4hYhfSA) |
| 5 | **Give the planet a climate.** An artist makes two grey pictures for the whole ball, one of temperature and one of humidity. They may follow nature, but needn't | [Biomes from two fields](../../specific/terrain/README.md#TERR-4) | Developer (2020) | [Painting Planets, 2020](https://www.youtube.com/watch?v=kcaCEYZS1eE) |
| 6 | **Paint the table.** Temperature and humidity have 128 grades each. For each pair the table holds a colour, a kind of ground and an object preset. Artists fill it with a brush, on the ball or on the table itself | [Paint over generated inputs](../../specific/vegetation/README.md#VEG-14) | Developer (2019, 2020) | [Terra Firmer, 2019](https://www.youtube.com/watch?v=IfCc_aDNsAw), [Painting Planets, 2020](https://www.youtube.com/watch?v=kcaCEYZS1eE) |
| 7 | **Put down places by hand.** Outposts don't follow the table. Caves were assembled by a layout tool, and then placed as finished pieces. An invisible volume keeps rocks and trees out of their entrance | [Clearing the ground first](../../specific/vegetation/README.md#VEG-9) | Developer (2019, 2020, 2026) | [Terra Firmer, 2019](https://www.youtube.com/watch?v=IfCc_aDNsAw), [Painting Planets, 2020](https://www.youtube.com/watch?v=kcaCEYZS1eE), [Inside CIG, 2026](https://www.youtube.com/watch?v=m_tukTfU-pk) |
| 8 | **Build the ball near the player.** The faces of a cube are pushed out onto a sphere. The ground gets finer as one comes closer, and neighbouring ecosystems are blended | [A grid for a sphere](../../specific/space/README.md#SPACE-3) | Developer (2019) | [Terra Firmer, 2019](https://www.youtube.com/watch?v=IfCc_aDNsAw) |
| 9 | **Colour it.** The climate is stored every 4 m. Stones and sand come from detail textures whose average is a middle grey. The table's colour is then laid over them | [Texture from a control map](../../specific/textures/README.md#TEX-9) | Developer (2019) | [Terra Firmer, 2019](https://www.youtube.com/watch?v=IfCc_aDNsAw) |
| 10 | **Scatter objects** by the same climate. Large rocks and trees stand from far off. Small ground cover appears only near the ground | [From fields to plants](../../specific/vegetation/README.md#VEG-11) | Developer (2019) | [Terra Firmer, 2019](https://www.youtube.com/watch?v=IfCc_aDNsAw) |
| 11 | **Make it solid.** Client and server both build the shapes that things collide with, piece by piece, where somebody is | [Generating on demand](../../general/taxonomy.md#TAX-3) | Developer (2019) | [Terra Firmer, 2019](https://www.youtube.com/watch?v=IfCc_aDNsAw) |

How far do 16 maps go? A ball of the size of Nyx I holds about 785,000 squares of 4 × 4 km. If all maps were used evenly, each would appear some 49,000 times (our calculation, for a planet of that size in V4). The shifting and blending are there to hide this. An artist calls some of the results "happy accidents" ([Making Mountains, 2020](https://www.youtube.com/watch?v=ksMQ4hYhfSA)). The studio didn't fool itself about it. In 2023 it said that its planets are built from pieces that are "mixed and matched together", and so "not truly unique" as the Grand Canyon is ([The Future of StarEngine, 2023](https://www.youtube.com/watch?v=xKWa4WoTkV4)).

## Five methods in eleven years

| | What the program did | What people did | What went wrong, by the makers' own account | Source |
| --- | --- | --- | --- | --- |
| V1, shown in 2015 | Layers of noise, and colours by height and slope | Little. They set basic properties of a planet | One material for a whole planet, and no way to follow a wish of the art director | [Terra Firmer, 2019](https://www.youtube.com/watch?v=IfCc_aDNsAw), [Tracy, 2016](https://gamersnexus.net/gg/2622-star-citizen-sean-tracy-64bit-engine-tech-edge-blending) |
| V2, in the game from 2017 | Blended ecosystems, and scattered objects by the same map | Built ecosystems, shaped the ball, and painted ecosystems on it with brushes | Only three materials for each ecosystem | [Roberts, 2016](https://gamersnexus.net/gg/2613-chris-roberts-star-citizen-procedural-planets-alpha3-citizencon), [Terra Firmer, 2019](https://www.youtube.com/watch?v=IfCc_aDNsAw), [Biome on the Range, 2018](https://www.youtube.com/watch?v=JNj986LBYD4) |
| V3, from 2018 | The same with 16 materials | The same, and one colour picture for the whole planet | About 500 files for one complex planet, hard borders between biomes, a blur between far and near | [Terra Firmer, 2019](https://www.youtube.com/watch?v=IfCc_aDNsAw) |
| V4, from December 2019 | Looked up each place in a table of climates | Made the climate and painted the table | Biomes repeat, and forests are too thin | [Brave New Worlds, 2024](https://www.youtube.com/watch?v=wYvPpQ25XGc) |
| V5, from December 2026 | Lets objects compete by their rules, and fills in outposts | Describe objects, write the rules, build the parts of outposts | Not told yet. Better outposts, roads and rivers are on the list for 2027 | [Alpha 5.0](https://robertsspaceindustries.com/en/comm-link/Patch-Notes/21486-Star-Citizen-Alpha-50), [letter, December 2026](https://robertsspaceindustries.com/en/comm-link/transmission/21505-Letter-From-The-Chairman) |

The studio didn't go straight from hand work to programs. V1 left most to the program, V2 and V3 gave more and more to the artists, and V4 and V5 gave some of it back (our reading).

Why not stay with V1? The answer of 2019 is worth keeping. With a purely procedural planet "the variety you get is actually just limited by the complexity of the algorithm". It may give you a million rivers. But there won't be a waterfall until somebody writes one. And the game has a story: its art director wants a certain cliff, and not any cliff ([Terra Firmer, 2019](https://www.youtube.com/watch?v=IfCc_aDNsAw)). Chris Roberts, the head of the studio, had said the same in 2016. Other games do well with generated planets, but Roberts wanted to be able to order one that looks like Hoth, the ice planet from Star Wars ([PC Gamer, 2016](https://www.pcgamer.com/star-citizens-procedurally-generated-planets-showcased-at-citizencon/)).

Two sources don't agree on V2. In 2016 Sean Tracy, then technical director, said that V2 gave artists "up to 16 layers" of ground ([Tracy, 2016](https://gamersnexus.net/gg/2622-star-citizen-sean-tracy-64bit-engine-tech-edge-blending)). By the talks of 2018 and 2019 the first moons had three, and 16 came with V3 ([Biome on the Range, 2018](https://www.youtube.com/watch?v=JNj986LBYD4), [Terra Firmer, 2019](https://www.youtube.com/watch?v=IfCc_aDNsAw)). Tracy spoke before the release, so this looks like a plan that came one version later.

## One stroke for the whole planet

V3 reached its limits at Hurston, the first real planet after a few moons. A moon has one biome. Hurston has wasteland, savanna, acidic areas and green ones. In V3 each square of land had its look built in. So wherever two biomes met, artists had to make more squares to fit in between. To make the planet's red a little weaker, somebody had to change 20 files or more ([Terra Firmer, 2019](https://www.youtube.com/watch?v=IfCc_aDNsAw)).

V4 takes the look out of the land. A square of land now only knows its height, where its water runs, and how much colder it is at the top. What grows there follows from temperature and humidity, and that is asked at each point. So the border between two biomes follows the valleys and slopes, and should look different everywhere ([Terra Firmer, 2019](https://www.youtube.com/watch?v=IfCc_aDNsAw)).

But 128 × 128 grades make 16,384 pairs, and each needs an answer. The team first wrote rules: this tree in this range of temperature, at this altitude. That was "too unwieldy". Then it gave the artists a brush. Whoever paints where it has 20 °C and 50% humidity is "actually painting every single point on the planet that has exactly those climate conditions" ([Terra Firmer, 2019](https://www.youtube.com/watch?v=IfCc_aDNsAw)). On a ball the size of Nyx I, one pair stands for 767 km² on average (our calculation). Whoever paints on the ground hits the common pairs more often than the rare ones. In a model of ours a stroke therefore reaches about three times the average, which would be some 2,300 km².

A film of an artist at work shows what this gives and what it takes ([Painting Planets, 2020](https://www.youtube.com/watch?v=kcaCEYZS1eE)).

| What it gives | What it takes | Source |
| --- | --- | --- |
| The climate can be changed when everything is painted. With hot poles instead of cold ones the whole planet rearranges itself within seconds. That leaves no bare ground only if the pairs that no place needed before are painted too (our reading) | "You're never just editing one area." Asked for a mask that protects a spot, the artist says that there is none, because another spot with the same values has to look the same | [Painting Planets, 2020](https://www.youtube.com/watch?v=kcaCEYZS1eE) |
| The same climate with another table gives another moon. That was done for some moons, "but the players never notice" | If one spot must differ, its climate has to be changed there | [Painting Planets, 2020](https://www.youtube.com/watch?v=kcaCEYZS1eE) |
| Objects can also ask for the height above the sea | On a moon without a sea, coral suddenly stood on dry land: the ground there lay near the height at which a sea would be | [Painting Planets, 2020](https://www.youtube.com/watch?v=kcaCEYZS1eE) |

The demo paints a small world in this way, with a table of 16 × 16 climates. In 100 worlds of its kind a tap reaches 40 of the 4,256 spots, in about six places, and 82 of 100 spots have a twin on the other side of the ball. A garden in one place alone needs a climate that no other spot has. Then the climate jumps at its edge, or the surroundings change with it (the demo's own counts).

<div class="demo" data-demo="one-stroke-paints-everywhere" data-step="6" data-steps="2-7" markdown>

[Interactive demo: One stroke paints everywhere, steps 2 to 7](../../demos/one-stroke-paints-everywhere.html#step=6&steps=2-7)

</div>

## The same planet from orbit and from the ground

Players choose a landing place from space. If it looks different when they arrive, the planet has lied to them. Each version had another answer.

| Version | Where the colour from orbit comes from | What is wrong or better | Source |
| --- | --- | --- | --- |
| V3 | One painted picture for the whole planet | It can have another colour than the ground. In between comes a "dead zone" that looks blurry | [Terra Firmer, 2019](https://www.youtube.com/watch?v=IfCc_aDNsAw) |
| V4 | The same table that colours the ground. It also knows how many trees stand there, so that a forest is green from space and not brown like its soil | The colour agrees. But far away one pixel covers many climates | [Terra Firmer, 2019](https://www.youtube.com/watch?v=IfCc_aDNsAw) |
| V5 | The rules that place the plants are asked what would grow there | No table painted by hand. In Alpha 5.0 a forest "reads as forest from the air" | [Brave New Worlds, 2024](https://www.youtube.com/watch?v=wYvPpQ25XGc), [Alpha 5.0](https://robertsspaceindustries.com/en/comm-link/Patch-Notes/21486-Star-Citizen-Alpha-50) |

Alistair Brown calls the last fault of V4 "one slight flaw". Take a range of mountains with shrubs, snow and polar desert. From far away the computer averages the climate and looks up the result. That gives neither a mixture nor all three, but only what lies in the middle: polar desert. The team therefore stores beside the climate how much it varies within a pixel. The program then adds up an area of the table instead of reading one point, so that land that is half snow and half grass looks half and half from space, too ([Terra Firmer, 2019](https://www.youtube.com/watch?v=IfCc_aDNsAw); compare [`VEG-22`](../../specific/vegetation/README.md#VEG-22)).

The demo does this with one mountain of our own, half snow and half meadow. From space it first turns red, the colour of gravel, which covers hardly any of it. With the average alone, 208 of the 716 dots of its planet are more than half wrong. With the stored variation it's 11. The planet, its lands and the counts are ours.

<div class="demo" data-demo="one-mountain-from-far-and-near" data-step="5" data-steps="3-8" markdown>

[Interactive demo: One mountain, seen from far and near, steps 3 to 8](../../demos/one-mountain-from-far-and-near.html#step=5&steps=3-8)

</div>

## Rules that failed, and came back

In 2024 the makers showed a pine forest on microTech, a cold planet of the Stanton system. It looks good, they said, though not as dense as a real one. Then you go to the other side of the planet, and "you'd be excused if you thought we just turned around". The reason: artists "create slices of biomes in great number", and the program spreads them by humidity and temperature. Two degrees of freedom are "not enough" ([Brave New Worlds, 2024](https://www.youtube.com/watch?v=wYvPpQ25XGc)).

The artists had seen it earlier. After painting planets and moons anew for Alpha 3.12, they wrote that the styles of some "are becoming too close together" ([Alpha 3.12 Postmortem, 2021](https://robertsspaceindustries.com/en/comm-link/transmission/17991-Alpha-312-Postmortem)). Their cure then was to make more objects.

V5 changes who decides.

| | V4 | V5 | Source |
| --- | --- | --- | --- |
| What is known about a place | Temperature and humidity; height and slope beside them | Also rainfall, rock, kind and depth of soil, erosion | [Terra Firmer, 2019](https://www.youtube.com/watch?v=IfCc_aDNsAw), [Alpha 5.0](https://robertsspaceindustries.com/en/comm-link/Patch-Notes/21486-Star-Citizen-Alpha-50), [Inside CIG, 2026](https://www.youtube.com/watch?v=m_tukTfU-pk) |
| Who says what grows | An artist, who paints a finished mixture into the table | The plants. Each has rules for how well a place suits it, and the program compares them | [Painting Planets, 2020](https://www.youtube.com/watch?v=kcaCEYZS1eE), [Brave New Worlds, 2024](https://www.youtube.com/watch?v=wYvPpQ25XGc) |
| How artists steer | With the brush | With each plant's likings, and with its "dominance", which lets it win more often. Shade is handed down from large plants to small ones | [Brave New Worlds, 2024](https://www.youtube.com/watch?v=wYvPpQ25XGc) |
| Rocks | Spread by the object preset | Placed by maps from erosion simulations, which the studio runs beforehand (shown in 2024). Ore comes "out of the geology" | [Brave New Worlds, 2024](https://www.youtube.com/watch?v=wYvPpQ25XGc), [Alpha 5.0](https://robertsspaceindustries.com/en/comm-link/Patch-Notes/21486-Star-Citizen-Alpha-50) |
| Ground | One texture or another, by climate | Four layers: bedrock, soil, debris such as needles, and snow (shown in 2024) | [Brave New Worlds, 2024](https://www.youtube.com/watch?v=wYvPpQ25XGc) |
| Where it is computed | Mostly on the processor | On the graphics card, so that forests can be denser. A version for the processor remains, because solid things need it | [Terra Firmer, 2019](https://www.youtube.com/watch?v=IfCc_aDNsAw), [Alpha 5.0](https://robertsspaceindustries.com/en/comm-link/Patch-Notes/21486-Star-Citizen-Alpha-50) |

So rules for each plant, which were "too unwieldy" in 2019, are the heart of the method in 2026. What is different? In our reading, the kind of rule. The rule of 2019 said *where* a tree stands. For each new tree one had to think of all the others, so that no gap and no crowd appeared. The rule of 2024 says *how well* a tree does. Gaps and crowds are settled by the comparison. One of the makers puts it like this: V5 watches what happens "rather than describing every potential situation on a planet" ([Inside CIG, 2026](https://www.youtube.com/watch?v=m_tukTfU-pk)). The idea is older than V5. [Far Cry 5](../far-cry-5/README.md) gave each species such a score, called viability, by 2018 ([Carrier, GDC 2018](https://media.gdcvault.com/gdc2018/presentations/ProceduralWorldGeneration.pdf)).

### What brings the variety?

V5 changed two things at once: more data, and plants that compete. The makers praise both. Which one brings the variety? We found no source that takes them apart, so we did it in a small model with 100 invented planets and 40 invented plants each. We asked how often two places look alike that are more than 500 km apart. "Alike" means that at least 90% of the plants are the same kinds in the same shares.

| What grows at a place | Two numbers | Six numbers | Source |
| --- | --- | --- | --- |
| One of 12 finished mixtures | 6.8% | 6.0% | [This page's model](#how-our-model-was-made) |
| One of 12, with soft borders | 4.3% | 3.7% | [This page's model](#how-our-model-was-made) |
| One of 50 finished mixtures | 1.5% | 0.60% | [This page's model](#how-our-model-was-made) |
| One of 200 | 0.53% | 0.045% | [This page's model](#how-our-model-was-made) |
| One of 800 | 0.50% | 0.014% | [This page's model](#how-our-model-was-made) |
| Each place works out its own by competition | 0.50% | 0.012% | [This page's model](#how-our-model-was-made) |

- **More data alone does little.** With twelve mixtures, six numbers instead of two bring 6.0% instead of 6.8% ([model](#how-our-model-was-made)).
- **Competition alone does much more:** 0.50% instead of 6.8%, with the same two numbers ([model](#how-our-model-was-made)).
- **Both together do the most.** Only when the mixtures aren't finished beforehand do the four extra numbers pay ([model](#how-our-model-was-made)).
- **But competition isn't magic.** With two numbers, 200 finished mixtures do about as well. With six, it takes about 800 ([model](#how-our-model-was-made)).

So what counts is how many different mixtures there are. Competition is a cheap way to get many: in our model it needs 13 numbers for each of the 40 plants, where 800 mixtures would have to be made one by one. This is a statement about the model. How many object presets a planet of V4 has, we found in no source. The model also knows nothing of what people notice, such as the shape of a hill or one odd tree.

## What had to be done again

| When | What was replaced | What became of the older work | Source |
| --- | --- | --- | --- |
| By December 2017, V1 to V2 | The engine's whole system for terrain was rewritten for balls | We found no source that says that a planet of V1 ever reached players | [Terra Firmer, 2019](https://www.youtube.com/watch?v=IfCc_aDNsAw) |
| December 2019, V3 to V4 | The picture for the whole planet, the colours built into the land, the size of all height maps | Every planet and moon of two and a half years was done again. The mountains on Hurston changed too, and players asked where the old ones were | [Terra Firmer, 2019](https://www.youtube.com/watch?v=IfCc_aDNsAw), [Painting Planets, 2020](https://www.youtube.com/watch?v=kcaCEYZS1eE) |
| By October 2020, within V4 | All ground textures. New ones, 80 or 90 of them, come from photographs | That took two or three weeks for every texture there was. The planets take them from one library | [Making Mountains, 2020](https://www.youtube.com/watch?v=ksMQ4hYhfSA) |
| Autumn 2020, Alpha 3.11 | Brushes and tools | All planets and moons of Stanton were painted again | [Alpha 3.11 Postmortem](https://robertsspaceindustries.com/en/comm-link/transmission/17887-Alpha-311-Postmortem) |
| End of 2020, Alpha 3.12 | The way of painting, learned on Pyro | Two planets were painted anew, and object presets and rules were made "from scratch". Some moons weren't finished in time | [Alpha 3.12 Postmortem, 2021](https://robertsspaceindustries.com/en/comm-link/transmission/17991-Alpha-312-Postmortem) |
| December 2026, V4 to V5 | Finished mixtures, painted tables, outposts set by hand | Only the new Nyx I uses V5. Stanton and Pyro "will get the Genesis treatment", says the plan for 2027. "Genesis" is the name for V5 and the new outposts together | [Alpha 5.0](https://robertsspaceindustries.com/en/comm-link/Patch-Notes/21486-Star-Citizen-Alpha-50), [letter, December 2026](https://robertsspaceindustries.com/en/comm-link/transmission/21505-Letter-From-The-Chairman) |

What survived best was the library of rocks, plants and height maps (our reading), though the maps had to be brought to one size. For the moons of early 2020 the artists took rocks from the caves and gave them a skin of snow ([Moons and Carrack Swoons, 2020](https://www.youtube.com/watch?v=FQ6zXxdmKDA)). Even the show of V5 in 2024 used plants that players already knew ([Brave New Worlds, 2024](https://www.youtube.com/watch?v=wYvPpQ25XGc)). For a dusty moon most objects exist, said an artist in 2020, but for a tropical island each palm has to be made first ([AMA, 2020](https://robertsspaceindustries.com/en/comm-link/transmission/17735-Environment-Art-AMA-Recap)).

**What didn't survive was everything put down by hand.** An outpost stands on a certain slope. If the planet team changed the land, artists had to "go back in and re-drop their location". The studio calls this a "huge kind of maintenance burden on a relatively small team" ([Inside CIG, 2026](https://www.youtube.com/watch?v=m_tukTfU-pk)). So the wish to improve the land and the wish to fill it stood in each other's way.

**How long does a moon take?** It depends on who is asked, and when.

| Who, when | What was said | What it is | Source |
| --- | --- | --- | --- |
| Chris Roberts, September 2016 | "An artist can crank out five or six moons in a week for you", once the building blocks exist | A promise, 15 months before the first moon was in the game | [Roberts, 2016](https://gamersnexus.net/gg/2613-chris-roberts-star-citizen-procedural-planets-alpha3-citizencon) |
| Two artists, January 2019 | About four weeks for the moon Wala, and four to five for Lyria. They were a test of "how fast are we really" | Experience with V3 | [Around the Verse, 2019](https://www.youtube.com/watch?v=jVf85_gglxc) |
| An artist, February 2020 | Lyria took two people a month. Now one makes two moons in less than a month, and another makes one | Experience with V4, with objects that were already there. The first sketches aren't counted | [Moons and Carrack Swoons, 2020](https://www.youtube.com/watch?v=FQ6zXxdmKDA), [Painting Planets, 2020](https://www.youtube.com/watch?v=kcaCEYZS1eE) |

By these accounts the work became about two to four times faster (our calculation: from two person-months for one moon to between half a month and a month). How much of that is due to V4, and how much to the larger library, nobody says. None of the later accounts comes near the week of 2016. For V5 we found no such number. Will Hain, who worked on it, says that the method itself took "nearly 3 years" ([Alpha 5.0](https://robertsspaceindustries.com/en/comm-link/Patch-Notes/21486-Star-Citizen-Alpha-50)). That fits the monthly report which says that work began in March 2024 ([report, March 2024](https://robertsspaceindustries.com/en/comm-link/transmission/19869-Star-Citizen-Monthly-Report-March-2024)).

## Places for people

The first plan was automatic. In January 2017 a report said that the planet editor could already spawn outposts by the maps of the ecosystems ([report, January 2017](https://robertsspaceindustries.com/en/comm-link/transmission/15704-Monthly-Studio-Report-January-2017)). What players got was made by hand. For each new place an artist went to the spot, looked at the land and the light, and set it down ([Inside CIG, 2026](https://www.youtube.com/watch?v=m_tukTfU-pk)). In 2024 a designer counted 73 bunkers in all of Stanton, and wanted to find "something let's say every 100 clicks" instead ([Brave New Worlds, 2024](https://www.youtube.com/watch?v=wYvPpQ25XGc)). If a click is a kilometre, that means about 1,260 places on a ball like Nyx I (our calculation: one in each 100 × 100 km).

On Nyx I a tool called Starchitect does it, and it builds from the large to the small ([Alpha 5.0](https://robertsspaceindustries.com/en/comm-link/Patch-Notes/21486-Star-Citizen-Alpha-50)).

1. The planet is divided into *sectors*. Each may hold several biomes ([Alpha 5.0](https://robertsspaceindustries.com/en/comm-link/Patch-Notes/21486-Star-Citizen-Alpha-50)).
2. In a sector lie *clusters*. Most grow round a hub, with small outposts, farms and camps about it ([Alpha 5.0](https://robertsspaceindustries.com/en/comm-link/Patch-Notes/21486-Star-Citizen-Alpha-50)).
3. Rules by designers and artists say where a place may stand, by terrain, soil, temperature, rain and resources ([Alpha 5.0](https://robertsspaceindustries.com/en/comm-link/Patch-Notes/21486-Star-Citizen-Alpha-50)).
4. Each place is put together from *tiles* of several sizes, which people have built. They have points where they join, so that entrances, paths and landing pads can fit together ([Alpha 5.0](https://robertsspaceindustries.com/en/comm-link/Patch-Notes/21486-Star-Citizen-Alpha-50)).

The planet is "pre-generated", so that what one player finds is there for all, and still there tomorrow ([Alpha 5.0](https://robertsspaceindustries.com/en/comm-link/Patch-Notes/21486-Star-Citizen-Alpha-50)). So the tool works in the studio, and not while people play (our reading). And if the land changes, the places can be set again by the program ([Inside CIG, 2026](https://www.youtube.com/watch?v=m_tukTfU-pk)).

**Does it look like a place where people live?** Morphologis, a player who reviews the game's buildings as an architect, went to look on the test server in November 2026. They like the planet and the prefabricated houses, but not the plans. In the outposts of Nyx I "there are no roads". Landing pads may lie next to fields, and the fuel is sometimes far away from the pads. An architect, they say, thinks first of the ways that people take. The older outposts in Pyro, made by hand, have a main road with paths leading off it. On Nyx I the outposts seem "haphazardly placed", and "pretty much the same no matter where they are" ([Morphologis, 2026](https://www.youtube.com/watch?v=ag10i6106CU)).

That contradicts the studio, which says that rules make each place believable where it stands ([Alpha 5.0](https://robertsspaceindustries.com/en/comm-link/Patch-Notes/21486-Star-Citizen-Alpha-50)). Both can be true: a rule can be kept without anybody seeing it. This is one person's view of a test version. But the plan for 2027 names "roads" and "improved Starchitect layouts" ([letter, December 2026](https://robertsspaceindustries.com/en/comm-link/transmission/21505-Letter-From-The-Chairman)).

**Rivers and roads** are hard for all these methods, because they are long and thin, and join distant places (our reading). On stage in 2016 water was still laid down by hand ([Planet Ed demo, 2016](https://www.youtube.com/watch?v=ahGLguBQBQ8)). In 2020 flowing water wasn't possible, and roads existed only as shapes in a height map, as in the mining pits on Hurston ([AMA, 2020](https://robertsspaceindustries.com/en/comm-link/transmission/17735-Environment-Art-AMA-Recap)). A first river came in April 2022 with Alpha 3.17, on microTech ([Alpha 3.17](https://robertsspaceindustries.com/en/comm-link/transmission/18553-Alpha-317-Has-Launched)). The patch notes of Alpha 5.0 list swamps, beaches and wetlands on Nyx I, but no river ([Alpha 5.0](https://robertsspaceindustries.com/en/comm-link/Patch-Notes/21486-Star-Citizen-Alpha-50)).

## What the sources don't say

- We found no source that says how the heights of Nyx I were made. In 2023 the studio had three ideas: tools outside the game, a simulation in the engine, or machine learning. It showed a first test of the last, trained on data of the Earth, Mars and the Moon, and called it early ([The Future of StarEngine, 2023](https://www.youtube.com/watch?v=xKWa4WoTkV4)). In 2024 it spoke of erosion simulations that run beforehand ([Brave New Worlds, 2024](https://www.youtube.com/watch?v=wYvPpQ25XGc)). Neither talk is about the finished planet.
- We found no number of outposts on Nyx I. The studio only says that their density is "comparable to the total number in Pyro" ([Q&A, Alpha 5.0](https://robertsspaceindustries.com/en/comm-link/engineering/21483-Q-A-Alpha-50-New-Features-Content)).
- We found no formula for "viability", "vitality" or "dominance", and no number of plants or presets for a planet. The talk of 2024 only names the terms ([Brave New Worlds, 2024](https://www.youtube.com/watch?v=wYvPpQ25XGc)).
- We found no source that tells how many people made Nyx I, or how long they took. The film calls it the "first attempt" at a planet of V5 that can be shipped ([Inside CIG, 2026](https://www.youtube.com/watch?v=m_tukTfU-pk)).

## Versions

| Date | Announced or shown | In the players' game | Source |
| --- | --- | --- | --- |
| March 2014 | A team for research, with "entire planets worth of exploration" as its goal | | [Letter, March 2014](https://robertsspaceindustries.com/en/comm-link/transmission/13783-Letter-From-The-Chairman-41-Million) |
| December 2015 | V1 in a film | | [Tom's Hardware, 2015](https://www.tomshardware.com/news/star-citizen-procedurally-generated-planets,30777.html) |
| October 2016 | V2 on stage, with a planet of five ecosystems made for the show | | [Report, October 2016](https://robertsspaceindustries.com/en/comm-link/transmission/15587-Monthly-Studio-Report), [Planet Ed demo, 2016](https://www.youtube.com/watch?v=ahGLguBQBQ8) |
| 23 December 2017 | | Alpha 3.0: three moons and a planetoid, "over 3 million square kilometers", with V2 | [Alpha 3.0.0](https://robertsspaceindustries.com/en/comm-link/transmission/16349-Star-Citizen-Alpha-300), [Terra Firmer, 2019](https://www.youtube.com/watch?v=IfCc_aDNsAw) |
| November 2018 | | Hurston, the first planet, with V3 | [Report, November 2018](https://robertsspaceindustries.com/en/comm-link/transmission/16893-Star-Citizen-Monthly-Report-November-2018), [Terra Firmer, 2019](https://www.youtube.com/watch?v=IfCc_aDNsAw) |
| November 2019 | V4 on stage, with the planet microTech. Pyro is planned for 2020 | | [PC Gamer, 2019](https://www.pcgamer.com/star-citizens-chilly-new-world-microtech-is-coming-in-december/) |
| December 2019 | | Alpha 3.8: V4 on all planets and moons | [Terra Firmer, 2019](https://www.youtube.com/watch?v=IfCc_aDNsAw), [Report, November and December 2019](https://robertsspaceindustries.com/en/comm-link/transmission/17416-Star-Citizen-Monthly-Report-November-December-2019) |
| October 2023 | Plans for a new method, with machine learning as one of three ways | | [The Future of StarEngine, 2023](https://www.youtube.com/watch?v=xKWa4WoTkV4) |
| October 2024 | V5 and Starchitect on stage, as "a vertical slice", with swamps and jungles. Seasons are promised | | [Brave New Worlds, 2024](https://www.youtube.com/watch?v=wYvPpQ25XGc) |
| 19 December 2024 | | Preview of Alpha 4.0: Pyro, with six planets and six moons | [Alpha 4.0](https://robertsspaceindustries.com/en/comm-link/transmission/20341-Alpha-40-Destination-Pyro), [date of the announcement](https://robertsspaceindustries.com/spectrum/community/SC/forum/1/thread/star-citizen-alpha-4-0-destination-pyro-now-availa) |
| 18 December 2026 | | Alpha 5.0: Nyx I, one planet, with V5 and Starchitect. The studio counts 22 December as the official day | [Simulation Daily, 2026](https://simulationdaily.com/news/star-citizen-alpha-5-0-released-quietly/), [letter, December 2026](https://robertsspaceindustries.com/en/comm-link/transmission/21505-Letter-From-The-Chairman) |
| December 2026 | For 2027: V5 for Stanton and Pyro, roads, rivers. "Not everything may be released" | | [Letter, December 2026](https://robertsspaceindustries.com/en/comm-link/transmission/21505-Letter-From-The-Chairman) |

From the stage to the game it took V2 fourteen months, V4 one month, and V5 twenty-six months, and then for one planet (our count from the table). The seasons promised in 2024 aren't mentioned in the patch notes of Alpha 5.0 ([Alpha 5.0](https://robertsspaceindustries.com/en/comm-link/Patch-Notes/21486-Star-Citizen-Alpha-50)).

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Let artists paint conditions instead of places when the world is too large to paint. Tell them the price: no spot can be changed alone, unless it gets a climate that no other spot has | [`TAX-76`](../../general/taxonomy.md#TAX-76), [`VEG-14`](../../specific/vegetation/README.md#VEG-14) | [Terra Firmer, 2019](https://www.youtube.com/watch?v=IfCc_aDNsAw), [Painting Planets, 2020](https://www.youtube.com/watch?v=kcaCEYZS1eE) |
| Keep the shape of the land apart from what grows on it. Then a border between biomes needs no land of its own, and one change of colour is one change | [`TERR-11`](../../specific/terrain/README.md#TERR-11), [`TERR-4`](../../specific/terrain/README.md#TERR-4) | [Terra Firmer, 2019](https://www.youtube.com/watch?v=IfCc_aDNsAw) |
| Count how many finished results your generator can choose from before you give it more data | [`VEG-28`](../../specific/vegetation/README.md#VEG-28), [`TAX-6`](../../general/taxonomy.md#TAX-6) | [Brave New Worlds, 2024](https://www.youtube.com/watch?v=wYvPpQ25XGc), [this page's model](#how-our-model-was-made) |
| Write for each kind of plant how well a place suits it, not where it stands, and let a comparison decide | [`VEG-28`](../../specific/vegetation/README.md#VEG-28), [`VEG-13`](../../specific/vegetation/README.md#VEG-13), [`VEG-18`](../../specific/vegetation/README.md#VEG-18) | [Terra Firmer, 2019](https://www.youtube.com/watch?v=IfCc_aDNsAw), [Brave New Worlds, 2024](https://www.youtube.com/watch?v=wYvPpQ25XGc), [Carrier, GDC 2018](https://media.gdcvault.com/gdc2018/presentations/ProceduralWorldGeneration.pdf) |
| From far away, show the mixture of the looks, not the look of the average | [`VEG-22`](../../specific/vegetation/README.md#VEG-22) | [Terra Firmer, 2019](https://www.youtube.com/watch?v=IfCc_aDNsAw) |
| If the land will be generated again, don't tie hand-made places to coordinates. Give them a rule that finds their spot anew | [`TAX-53`](../../general/taxonomy.md#TAX-53), [`TERR-9`](../../specific/terrain/README.md#TERR-9), [`TERR-47`](../../specific/terrain/README.md#TERR-47) | [Inside CIG, 2026](https://www.youtube.com/watch?v=m_tukTfU-pk) |
| Lay out the ways through a settlement before its buildings | [`CITY-1`](../../specific/cities/README.md#CITY-1) | [Morphologis, 2026](https://www.youtube.com/watch?v=ag10i6106CU) |
| Look at scattered rocks and plants through a driver's eyes too. In 2020 players asked for fewer rocks in the way of their vehicles, and the studio was adjusting the number on every planet and moon | [`VEG-20`](../../specific/vegetation/README.md#VEG-20) | [AMA, 2020](https://robertsspaceindustries.com/en/comm-link/transmission/17735-Environment-Art-AMA-Recap) |

## How our model was made

The model compares the two changes of V5 one at a time. It uses nothing from the game.

**The planets.** Each planet is a ball with a radius of 1,000 km and 20,000 evenly spread places. A place has six numbers. Temperature falls from the equator to the poles, with some disorder. The other five are smooth random fields: 40 waves in space, 250 to 4,000 km long, with longer waves stronger. Each field is then ranked, so that all values from 0 to 1 are equally common. "Two numbers" are temperature and the first field. "Six numbers" are all of them.

**The plants.** Each planet has 40 plants. For each number a plant has a best value, drawn from 0 to 1, and a tolerance, drawn from 0.1 to 0.4. It also has a dominance, drawn from 0.5 to 1. How well a place suits it is a bell curve for each number, all multiplied, times the dominance. The plants share the place in proportion. One exponent for the whole planet makes the competition sharper or softer. It is set so that a place has 5 plants on average, with two numbers as well as with six. The average is the usual one for unequal shares: 1 divided by the sum of the squared shares.

**Finished mixtures.** For 12, 50, 200 or 800 mixtures, the places are sorted into that many groups with similar numbers (k-means, 25 rounds). The mixture of a group is what the competition gives at its centre. Each place takes the mixture of its nearest centre. For soft borders all twelve are mixed, weighted by a bell curve of the distance to their centres. Its standard deviation is a quarter of the average gap between a centre and its nearest neighbour.

**The measure.** For each planet, 400,000 random pairs of places at least 500 km apart. For each plant we take the smaller of its two shares, and add these up. If the sum is at least 0.9, the two places look alike. The table shows averages over 100 planets.

**The check.** A second program was written apart, in another language, and shares no code with the first. It has 16,000 random places instead of even ones, 300,000 pairs, random numbers of its own, another way to start the groups, and it widens the tolerances instead of using an exponent. Its results over 100 planets:

| | Two numbers, first and second program | Six numbers, first and second program | Source |
| --- | --- | --- | --- |
| 12 mixtures | 6.83% and 6.89% | 5.96% and 6.04% | [The model above](#how-our-model-was-made) |
| 12, soft borders | 4.27% and 4.33% | 3.72% and 3.78% | [The model above](#how-our-model-was-made) |
| 50 mixtures | 1.46% and 1.48% | 0.60% and 0.61% | [The model above](#how-our-model-was-made) |
| 200 mixtures | 0.53% and 0.54% | 0.045% and 0.045% | [The model above](#how-our-model-was-made) |
| 800 mixtures | 0.50% and 0.51% | 0.014% and 0.012% | [The model above](#how-our-model-was-made) |
| Competition at each place | 0.50% and 0.51% | 0.012% and 0.010% | [The model above](#how-our-model-was-made) |

**How far it holds.** We also tried 20 and 80 plants, 3 and 8 plants for each place, and limits of 0.8 and 0.95, with 10 planets each. Twelve mixtures always gave 6.7% or 6.8% with two numbers, and 5.9% or 6.0% with six. Competition with two numbers gave between 0.12% and 1.7%, and with six between less than 0.001% and 0.15%. The order of the rows stayed the same, apart from 200, 800 and competition with two numbers, which lie too close together. With the stricter limit of 0.95, though, 200 mixtures no longer keep up with competition on two numbers (0.32% against 0.12%), and 800 do. The smallest numbers differ a lot from planet to planet.

**What it can't show.** Groups made by a computer cover the climates evenly. A person who paints twelve biomes will do it less evenly, or put more care into the places that players see. Real plants also have a shape and a size, and the ground under them does too. So the model says which of the two changes brings more mixtures. It doesn't say how different Nyx I looks.
