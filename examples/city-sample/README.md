# City Sample: a whole city from a few lines and 24 styles of house

City Sample isn't a game. It's a free example project by Epic Games for its Unreal Engine 5, published in April 2022 ([Automaton, 2026](https://automaton-media.com/articles/newsjp/20260828-463849/)). It holds the open city of The Matrix Awakens, a demo for PlayStation 5 and Xbox Series X|S that came out in December 2021 ([PlayStation Blog, 2021](https://blog.playstation.com/2021/12/09/the-matrix-awakens-an-unreal-engine-5-experience-hits-ps5-today/)). You can walk, drive and fly through that city, and it comes with the generator that made it ([City Sample, documentation](https://dev.epicgames.com/documentation/unreal-engine/city-sample-project-unreal-engine-demonstration)). So this is a rare case. A studio shows a generated city, explains it, and hands over the tools. We can also see what happened when other people used them.

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

- **Four kinds of lines are enough to start.** People draw the outline of the city, its main roads, its zones and its motorway. Programs do the rest, from the asphalt to the echo between the houses ([below](#how-it-works)).
- **About 7,000 houses come from 24 styles with 2,333 pieces.** The makers call every house unique. By our calculation a walker meets a known ground floor again at about the seventh house ([below](#few-pieces-many-houses)).
- **The modelling program decides where, the engine puts it there.** Between the two there's only a cloud of points with notes on them ([below](#who-does-what)).
- **The city was made again 53 times, in parts or as a whole.** In Marvel's Spider-Man people and programs worked on the same streets for years instead ([below](#made-again-instead-of-mended)).
- **For others the generator was fragile.** What their cities lacked, such as roofs, was mostly what Epic's set of pieces couldn't build either ([below](#when-others-made-a-city)).
- **In 2026 Epic rebuilt the city inside its own engine.** One of its makers now calls the old way "fairly rigid" ([below](#the-same-city-again-in-2026)).

**Terms.** *Houdini* is a program by SideFX for building 3D models with rules. A *kit* holds all pieces of one style of house: walls, corners, entrances. Epic calls the pieces *modules*. An *instance* is one more copy of a piece that's already in memory. It costs little more than a place and a turn. A *point cloud* is a list of such places, with notes on what belongs there. The *Rule Processor* is Epic's tool that reads the points in Unreal Engine and puts something at each. A *lot* is the ground for one house, and a *footprint* the outline that the house stands on. The *far view* is a simpler stand-in for everything that is far away. *PCG* is the engine's own system for generated content, since 2023.

**A note on evidence.** Nearly everything on how the city was made comes from Epic. In two talks of April 2022 six of its people speak about their own work, and one guest from SideFX, which sells Houdini. We read them as captions, and they are well edited. Two guides and two overviews from Epic's documentation agree with them in most points. One of the speakers came back in 2026 and told how the city was made anew. All of these also advertise a product. Independent are the people who tried it: we read a whole forum thread with 126 posts, and the captions of a video tutorial. A research team that photographed the city gives other sizes than Epic. We found no independent study of the generator. We haven't downloaded the project and describe nothing from its files. Numbers of our own are marked, and [explained at the end](#how-our-numbers-were-made).

Related pages: [Marvel's Spider-Man](../marvels-spider-man/README.md) tells how another team built a Manhattan with the same modelling program. [Transport Fever](../transport-fever/README.md) and [X-Plane](../x-plane/README.md) fill blocks between roads. [WaveFunctionCollapse](../wavefunctioncollapse/README.md) explains the method behind this city's rooftops. The page on [cities](../../specific/cities/README.md) has the usual order from roads to blocks to houses.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Epic Games. The demo on 9 December 2021, City Sample on 5 April 2022, a large update on 28 August 2026 (Developer, press) | [PlayStation Blog, 2021](https://blog.playstation.com/2021/12/09/the-matrix-awakens-an-unreal-engine-5-experience-hits-ps5-today/), [Automaton, 2026](https://automaton-media.com/articles/newsjp/20260828-463849/) |
| Generates | Streets, pavements, a motorway, lots, houses with their rooftops, street furniture, road markings, the paths of cars and people, and points that tell the sound where it is ([Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers): game bits, game space and game systems) (Official data) | [City Sample, documentation](https://dev.epicgames.com/documentation/unreal-engine/city-sample-project-unreal-engine-demonstration) |
| When | In the studio. Players get a finished city. Cars, people and street sounds are set out and steered while it runs (Developer) | [Marchand, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I), [City Sample, documentation](https://dev.epicgames.com/documentation/unreal-engine/city-sample-project-unreal-engine-demonstration) |
| Seed | We found none for the whole city. A city follows from its lines and settings. The shop signs of a house are drawn from the numbers of its lot and building, so they come out the same every time (Developer) | [Osborne, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I), [guide for Houdini](https://dev.epicgames.com/documentation/unreal-engine/city-sample-quick-start-for-generating-a-city-and-freeway-using-houdini) |
| Approach | A fixed chain of steps with the engine as the last link. House fronts come from a shape grammar, rooftops from Wave Function Collapse ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes)) (Developer) | [Marmier and Osborne, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I) |
| What it costs to use | The project is free. The generator needs a licence for Houdini. Users found that the free edition doesn't write the point clouds (Developer, Official data, users) | [Platteaux, 2022](https://www.youtube.com/watch?v=xLVJP-o0g28), [City Sample, documentation](https://dev.epicgames.com/documentation/unreal-engine/city-sample-project-unreal-engine-demonstration), [forum thread, post 30](https://forums.unrealengine.com/t/city-sample-in-houdini-cant-process-and-export/593207) |
| How large | 16 km², 260 km of streets, about 7,000 houses, more than 8.5 million instances. [Not all sources agree](#what-the-numbers-count) (Developer) | [PlayStation Blog, 2021](https://blog.playstation.com/2021/12/09/the-matrix-awakens-an-unreal-engine-5-experience-hits-ps5-today/), [Levi, 2022](https://www.youtube.com/watch?v=xLVJP-o0g28) |

## Adopted references

- `8` [The Matrix Awakens: Generating a World](https://www.youtube.com/watch?v=usJrcwN6T4I) (Quentin Marmier, Mai Ao, Robert Osborne and Julien Marchand, State of Unreal, April 2022, video, 60 minutes; Developer): the whole chain, from the first line to the traffic. **Start here.**
- `7` [The Matrix Awakens: Creating a World](https://www.youtube.com/watch?v=xLVJP-o0g28) (Jerome Platteaux, Votch Levi and Scott Clifford, State of Unreal, April 2022, video, 48 minutes; Developer): the kits, their pieces, their materials, and how the points become a city in the engine.
- `7` [City Sample PCG](https://dev.epicgames.com/documentation/unreal-engine/city-sample-pcg-for-unreal-engine) (Epic Games, documentation, 2026; Official data): the new city inside the engine, with all 18 steps in order and a list of the house styles.
- `7` [City Sample Quick Start: Generating a City and Freeway using Houdini](https://dev.epicgames.com/documentation/unreal-engine/city-sample-quick-start-for-generating-a-city-and-freeway-using-houdini) (Epic Games, documentation; Official data): which lines to draw and which settings to turn. A [second part](https://dev.epicgames.com/documentation/unreal-engine/city-sample-quick-start-for-generating-a-city-and-freeway-in-unreal-engine-5) covers the engine.
- `6` [City Sample](https://dev.epicgames.com/documentation/unreal-engine/city-sample-project-unreal-engine-demonstration) (Epic Games, documentation; Official data): an overview of the project, with the order of the steps and what isn't made of copies.
- `6` [From Words to Worlds](https://www.youtube.com/watch?v=lDf_y-YPELo) (Epic Games, Unreal Fest Chicago, 2026, video, 37 minutes, title shortened; Developer): how the city was rebuilt with the engine's own tools and a language model.
- `5` [City sample in houdini can't process and export](https://forums.unrealengine.com/t/city-sample-in-houdini-cant-process-and-export/593207) (Unreal Engine forums, June 2022 to February 2024; Observed by users): what went wrong for people who followed the guides, and their repairs.

## How it works

These are the steps for the big city of 2021 and 2022. The order is the one of the talk, as far as it gives one.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Draw the outline and the main roads.** Two inputs are enough to start: a closed line for the shape and one or more lines for the arteries | [Major roads first](../../specific/cities/README.md#CITY-4) | Developer | [Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I), [guide for Houdini, steps 3 and 4](https://dev.epicgames.com/documentation/unreal-engine/city-sample-quick-start-for-generating-a-city-and-freeway-using-houdini) |
| 2 | **Fill in the streets.** The arteries are traced by a search for the shortest path. Between them the tool looks for the grid that fits the wished size of block best. Two arteries make four quarters, and their streets run in different directions. Settings for density, angle and merging help against blocks and streets that are too small | [Roads](../../specific/cities/README.md#roads) | Developer, Official data | [Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I), [guide for Houdini, steps 4 and 5](https://dev.epicgames.com/documentation/unreal-engine/city-sample-quick-start-for-generating-a-city-and-freeway-using-houdini) |
| 3 | **Shape the skyline.** People draw zones. Each has a height and a curve that says how it falls off towards the rim | [Drive every stage from maps](../../specific/cities/README.md#CITY-2) | Developer, Official data | [Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I), [guide for Houdini, step 6](https://dev.epicgames.com/documentation/unreal-engine/city-sample-quick-start-for-generating-a-city-and-freeway-using-houdini) |
| 4 | **Lay the streets.** Each street is cut back at its ends to make room for the crossing. It's then filled with pieces of 20, 10 and 5 m. With three widths of street that makes nine basic pieces. The smallest are stretched a little, so that the length comes out | [Shape grammars](../../general/grammars.md#GRAM-2) | Developer | [Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I) |
| 5 | **Trace the lanes.** A line for each lane, joined at the crossings, becomes the base of the traffic | [Networks](../../general/sampling.md#networks-between-points) | Developer | [Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I) |
| 6 | **Build the motorway.** Designers drew its path for the car chase, in the engine. Its deck bends freely, so it's one large model of its own, cut into chunks of 100 m. Barriers, pillars and signs along it are copies | [Meshes and models](../../specific/meshes/README.md) | Developer | [Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I) |
| 7 | **Cut the lots and choose footprints.** Lots under the motorway go. The others are divided by a rule that weighs height against ground, with some chance. Then each lot gets one of 17 footprints. Lots whose shape doesn't suit are filled with one that fits inside | [Blocks and lots](../../specific/cities/README.md#blocks-and-lots) | Developer | [Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I) |
| 8 | **Raise the houses.** A house is described by a few values: footprint, size, position, direction, three layers of height, set-backs, and a style. Some noise varies the sizes. A volume can have two styles, one below and one above | [The mass before the façade](../../specific/cities/README.md#CITY-13) | Developer, Official data | [Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I), [City Sample, documentation](https://dev.epicgames.com/documentation/unreal-engine/city-sample-project-unreal-engine-demonstration) |
| 9 | **Cover them with pieces.** Each house is sliced into floors, the corners are found, and a pattern puts pieces along each wall ([below](#why-a-wall-must-not-be-too-short)). The kit and its patterns come as one text file for each style, which both programs can read. Pieces hidden by the house next door are left out. That saves a quarter of all pieces, signs and markings on houses | [Shape grammars](../../general/grammars.md#how-it-works) | Developer | [Osborne, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I), [Levi, 2022](https://www.youtube.com/watch?v=xLVJP-o0g28) |
| 10 | **Furnish the windows and the shops.** Behind the windows a program lays out rooms by what the house is for. Each front gets a brand for its signs and awnings | [Room program](../../specific/cities/README.md#CITY-14) | Developer | [Osborne, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I) |
| 11 | **Cover the ground.** Tiles fill pavements and yards, 2.5 million in all. What is left over becomes a plaza, a car park or land by the motorway, filled with groups of things that were arranged by hand | [Placing points](../../general/sampling.md#placing-points) | Developer | [Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I) |
| 12 | **Mark and furnish the streets.** Lane lines and crossings follow the lanes. Lamps and the like keep clear of doors, because each entrance carries a tag | [Placing points](../../general/sampling.md#placing-points) | Developer | [Marmier and Osborne, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I) |
| 13 | **Note what the sound needs.** Points every 3 m say how enclosed a place is and which kind of sound belongs there | [Work out what follows](../../general/taxonomy.md#TAX-91) | Developer | [Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I) |
| 14 | **Build it in the engine.** The Rule Processor turns points into instances. The engine solves the rooftops and makes the far view | [Generator and drawing apart](../../general/taxonomy.md#TAX-84) | Developer | [Levi, 2022](https://www.youtube.com/watch?v=xLVJP-o0g28), [Osborne, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I) |

**Why not a real city?** The makers thought about OpenStreetMap, a free map of the world. They dropped it because its shapes are arbitrary, "unique in size and shape for any given place". That would have made too many models that exist only once ([Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I)). So the city is invented. Its houses follow models from San Francisco, Chicago and New York ([Levi, 2022](https://www.youtube.com/watch?v=xLVJP-o0g28)). In Marmier's words, the task was to "quantify the world and make our own construction set to build it" ([Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I)).

**What the footprints are for.** Many generators cut lots first and then try to put a house on each. Here the set of 17 outlines comes first, "so we would always know what to expect". Each style of house also has a shortest wall, below which its pieces don't fit. A footprint is used only if the style can fill it ([Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I)).

## Who does what

| Part | In Houdini, before | In Unreal Engine, before | While it runs | Source |
| --- | --- | --- | --- | --- |
| Streets | Network, pieces, markings | Copies placed by the Rule Processor | The material shifts its texture from patch to patch, so that the asphalt doesn't repeat | [Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I), [Clifford, 2022](https://www.youtube.com/watch?v=xLVJP-o0g28) |
| Motorway | The deck, 55 ramps, places for the parts | Designers drew its path here, with a Houdini tool inside the engine | | [Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I) |
| Houses | Volumes, floors, pieces, rooms, signs | Kits and materials. Copies. One simple box to bump into for all upper floors | Bricks change from copy to copy. Flat windows look like rooms | [Osborne, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I), [Levi and Clifford, 2022](https://www.youtube.com/watch?v=xLVJP-o0g28) |
| Rooftops | The things on top, and roofs of houses that aren't rectangular | More than 2,600 structures from 33 tiles | | [Osborne, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I), [City Sample, documentation](https://dev.epicgames.com/documentation/unreal-engine/city-sample-project-unreal-engine-demonstration) |
| Leftover land | Which group goes where, without overlap | The groups, arranged by hand | | [Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I), [Levi, 2022](https://www.youtube.com/watch?v=xLVJP-o0g28) |
| Cars and people | Lanes, crossings, parking spaces, how busy each street is | One network of lanes for people, one for cars | 17,000 cars and 35,000 people choose their ways | [Marchand, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I) |
| Sound | Points with echo and kind of place | Packed into cells that load with the map | Sounds appear round the listener by what the points say | [Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I), [City Sample, documentation](https://dev.epicgames.com/documentation/unreal-engine/city-sample-project-unreal-engine-demonstration) |
| Far view | | Two levels. The nearer one is made anew every night. For the farther one, all models in a cell are merged into one | The nearer level from 128 m on, the farther from 768 m | [Levi, 2022](https://www.youtube.com/watch?v=xLVJP-o0g28) |

The cut is clean. "The 'generation' of the city happens only inside Houdini", says the documentation, and its result is "a huge point cloud" ([City Sample, documentation](https://dev.epicgames.com/documentation/unreal-engine/city-sample-project-unreal-engine-demonstration)). A point can say which piece stands there, and which rooms lie behind it. The rules on the other side can be as simple as "for each point, spawn an actor". They can also sort the points: an upper floor goes into this layer of the map, without its own collision shape ([Levi, 2022](https://www.youtube.com/watch?v=xLVJP-o0g28)). So the engine's people could change how the city is stored without a new city, and the makers of the city could change it without knowing how it's stored (our reading).

Two parts don't follow the scheme. The rooftops came from a second look. The streets were rich, but from the air "it became obvious that more complexity was needed". So they're solved in the engine, by Wave Function Collapse, with about 5,000 constraints on which tile may stand beside which. The constraints weren't written down but read off sample layouts that people built from the tiles ([Osborne, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I)). And the generator for single houses runs in both programs. So one can add a house to a finished city by hand, and choose its size and style in the engine ([Osborne, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I)).

**One set of lanes for everything.** Lanes, crossings and the wished density come out of the same data as the asphalt. Marchand's team turned them into two networks, for people and for cars, and set both out along the lines, more where a street should be busy. Nobody vanishes when you look away ([Marchand, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I)). This has a price that a picture of a city doesn't have. A stop light at the end of a motorway, very many cars, and a simulation that forgets nothing made for "some nice anecdotes", and the city had to be changed often for the sake of its traffic ([Marchand, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I)). Players found the same out within days. In one player's video a badly parked truck holds up the cars for about ten blocks ([GamesRadar, 2021](https://www.gamesradar.com/matrix-awakens-traffic-jam/)).

## Few pieces, many houses

| Made of | Number | Used for | Source |
| --- | --- | --- | --- |
| House pieces | 2,333 for 24 styles, 97 for each on average (our calculation). One kit has 72, another 485 | About 7,000 houses | [Levi and Clifford, 2022](https://www.youtube.com/watch?v=xLVJP-o0g28) |
| Footprints | 17 | Every house | [Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I) |
| Street pieces | 9 basic ones | 260 km of streets | [Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I) |
| Roof tiles | 33 | More than 2,600 rooftop structures | [Osborne, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I) |
| Patterns of stone and brick | 8. Each comes in 10 versions, in two columns and five rows | All pieces of houses | [Clifford, 2022](https://www.youtube.com/watch?v=xLVJP-o0g28) |
| Copies of all this | 8,556,732. Of these about 2.5 million, or 29%, are ground tiles (the share is our calculation) | The whole city | [Levi, 2022](https://www.youtube.com/watch?v=xLVJP-o0g28), [Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I) |

The rest of the copies would make 865 for each house, if all of them were parts of houses (our calculation). That fits the documentation, which speaks of "hundreds of instances" for a house ([City Sample, documentation](https://dev.epicgames.com/documentation/unreal-engine/city-sample-project-unreal-engine-demonstration)).

**How the repetition is hidden.** The makers didn't rely on one trick:

- **The same piece doesn't show the same bricks.** Each copy picks one of the five rows of its pattern at random. All versions have the same bricks at the left and right edge, so neighbours still fit ([Clifford, 2022](https://www.youtube.com/watch?v=xLVJP-o0g28)).
- **Dirt follows the shape.** Grime and drips are worked out from the folds of each piece, with "no hand painting" ([Clifford, 2022](https://www.youtube.com/watch?v=xLVJP-o0g28)).
- **Two styles can share a house**, one below and one above ([City Sample, documentation](https://dev.epicgames.com/documentation/unreal-engine/city-sample-project-unreal-engine-demonstration)).
- **Shops change.** Signs and awnings hang on points that artists marked by hand. The program picks a brand for each front and a variant for each sign ([Levi, 2022](https://www.youtube.com/watch?v=xLVJP-o0g28)).
- **Windows differ.** The kind of room, blinds, lights and glass vary ([Clifford, 2022](https://www.youtube.com/watch?v=xLVJP-o0g28)).
- **The height and the mass vary**, with set-backs like those of the Empire State Building ([Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I)).

Marmier says that this makes "an infinite variation of buildings, ensuring every single one of them would be unique" ([Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I)). In numbers that's surely true. But what does a walker see? Seven thousand houses on 260 km make 27 houses for each kilometre of street. That's more than there are styles. We asked at which house one meets something again, with a chance of one in two.

| What one notices | Different looks, at most | First repeat | After | Source |
| --- | --- | --- | --- | --- |
| The style of the ground floor | 24 | 7th house | 260 m | [Our calculation](#how-our-numbers-were-made) |
| The styles below and above | 576 | 29th house | 1.1 km | [Our calculation](#how-our-numbers-were-made) |
| Both, and the footprint | 9,792 | 117th house | 4.3 km | [Our calculation](#how-our-numbers-were-made) |

This is the best case, in which all styles are equally common and freely mixed. If a few are more common, the repeat comes sooner. For 7,000 houses that all look different to the eye, one would need about 35 million looks. So the variety of a street doesn't come from the number of possible houses. It comes from what differs at the height of the eye, such as signs, windows and the state of the stone (our reading). For the measure behind this, see [`TAX-6`](../../general/taxonomy.md#TAX-6).

## Why a wall must not be too short

A wall made of pieces has to come out even. In City Sample each style has several patterns. One might say: a corner, an entrance, as many windows as fit, a corner. The program takes the pattern that leaves the smallest gap without being longer than the wall. The pieces that are marked for it are then stretched until the gap is closed ([Osborne, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I)). CityEngine, a well-known program for generated houses, has two more ways. It can take the number of repeats with the least stretching, so that its pieces may also shrink. And it can cut a piece off at the end of the wall ([CityEngine, split](https://doc.arcgis.com/en/cityengine/latest/cga/cga-split.htm)). A city made of copies can't do the second, because each cut piece would be a new model (our reading).

Marmier says that every style has a shortest wall, but not how long it is ([Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I)). It follows from three things: the widths of the pieces, how far they may be stretched, and whether they may be squeezed. We worked it out for some examples of our own. The table says from which length on every wall can be filled.

| Widths of the pieces | Stretched by up to 5% | Stretched by up to 10% | Stretched or squeezed by up to 10% | Source |
| --- | --- | --- | --- | --- |
| 4 m | 80 m | 40 m | 18 m | [Our calculation](#how-our-numbers-were-made) |
| 4 m and 6 m | 40 m | 20 m | 9 m | [Our calculation](#how-our-numbers-were-made) |
| 4 m and 5 m | 20 m | 12 m | 7.2 m | [Our calculation](#how-our-numbers-were-made) |
| 3 m, 4 m and 5 m | 20 m | 10 m | 4.5 m | [Our calculation](#how-our-numbers-were-made) |

- **A second width does more than a looser limit.** With one width of 4 m, stretching by 20% instead of 10% halves the 40 m. A second piece of 5 m brings them down to 12. But it has to be well chosen: a second piece of 8 m does nothing for the length ([our calculation](#how-our-numbers-were-made)).
- **The second width should be about a quarter larger.** What counts is how evenly the possible rows follow one another. Beside 4 m the best second widths are 4.9 to 5.2 m. Pieces of 4 and 6 m can only add up to even numbers, so one might blame the measure that they share. But 4 and 5.9 m share only 10 cm, and they are safe from 19.8 m, hardly better than the 20 of 4 and 6. The shared measure decides only if it's large or the limit is tight ([our calculation](#how-our-numbers-were-made)).
- **Letting pieces shrink as well** more than halves the shortest wall for a single width ([our calculation](#how-our-numbers-were-made)).
- **If only half of the wall may stretch**, those pieces have to stretch twice as far ([our calculation](#how-our-numbers-were-made)).

The demo has bookcases instead of house fronts, ten times smaller. It also shows what a pattern costs. If pieces of 40 and 50 cm must take turns, the wall is safe only from 400 cm on, as with one width alone (the demo's own counts).

<div class="demo" data-demo="a-bookshelf-that-comes-out-even" data-step="6" data-steps="3-10" markdown>

[Interactive demo: A bookshelf that comes out even, steps 3 to 10](../../demos/a-bookshelf-that-comes-out-even.html#step=6&steps=3-10)

</div>

This sheds another light on something that bothered the makers. Pieces that seemed the same on a real house were "many feet different in width", and none of the houses had one base measure. They merged widths that were close, to save pieces ([Levi, 2022](https://www.youtube.com/watch?v=xLVJP-o0g28)). That costs little if the widths are really close. We counted all pairs of second and third widths beside a piece of 40 cm. If they differ by at most 2 cm, 79 of 100 kits lose nothing when one of them goes. If they differ by more than 10 cm, only 10 of 100 do (our count). The kits of Skyrim go the other way: everything is a multiple of one measure ([`DUNG-42`](../../specific/dungeons/README.md#DUNG-42)). That needs no stretching at all, but the lots must keep to the measure, too.

## Made again instead of mended

"Over the course of the project, we have regenerated the city 53 times" ([Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I)), at least in parts. Each time the makers looked for faults, changed a rule, and let the programs run. Marvel's Spider-Man took another road ([its page](../marvels-spider-man/README.md)).

| | Marvel's Spider-Man, 2018 | City Sample, 2021 | Source |
| --- | --- | --- | --- |
| The model | One real island, with landmarks that people know | No real city. Styles from three | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE), [Levi, 2022](https://www.youtube.com/watch?v=xLVJP-o0g28) |
| What it's for | Missions, crimes and swinging, all over the city | One car chase, then free roaming | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE), [Platteaux, 2022](https://www.youtube.com/watch?v=xLVJP-o0g28) |
| What people change | What goes in, and also what came out: walls, shop fronts, crimes | As far as we can see, mostly what goes in: lines, zones, rules, kits, groups of things | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE), [Marmier and Osborne, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I) |
| A new run | Only for parts that people haven't taken over. The ground alone took about five hours | All or part of the city, in "a couple of hours" at the end | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE), [Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I) |
| What gets locked | Each thing, once all that it needs is locked. The roads more than seven months before the release | The path of the motorway. We found no word on other locks | [Santiago, GDC 2019](https://www.youtube.com/watch?v=4aw9uyj9MAE), [Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I) |
| Houses per km² | 698 | 438 | [Marvel's Spider-Man](../marvels-spider-man/README.md#a-fifth-of-the-real-island), [our calculation](#how-our-numbers-were-made) |

A city that can be thrown away has no domino effect. When a street moves, all that depends on it is simply made again. That works as long as nobody's evening of work lies on the result (our reading). So the makers put their work by hand somewhere else: into the pieces, into groups of roof and street furniture, and into some special houses and areas. The groups and the special houses then go into the generator like large pieces ([Levi, 2022](https://www.youtube.com/watch?v=xLVJP-o0g28)). Whoever has missions in every street can't do it so easily.

**Late changes went to the end of the chain.** When memory became short, houses of a certain height had to be lower. The makers didn't touch the zones, from which everything else follows. They put a step just before the houses are covered with pieces, which changes only the volumes that need it. Osborne calls it a "surgical strike" that avoids a "butterfly effect" further down ([Osborne, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I)). The same step placed fire escapes and mended single houses ([Osborne, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I)).

On the demo's small island four lines make a city, in six programs one after the other. Move a line, and the row at the top shows which programs work again. Step 8 asks where a late wish should go. At the start of the row it cuts new lots and takes other houses with it. Near the end it changes only what is too tall. In 300 cities of ours, 18 houses went away in the first case and none in the second. Formulas and numbers are ours, except the 53 runs.

<div class="demo" data-demo="a-city-made-again-from-four-lines" data-step="7" data-steps="1-8" markdown>

[Interactive demo: A city made again from four lines, steps 1 to 8](../../demos/a-city-made-again-from-four-lines.html#step=7&steps=1-8)

</div>

**Finding faults in 7,000 houses.** "We literally could not see the buildings for the city in some situations", says Osborne ([Osborne, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I)). Three things helped:

- **An address that both programs understand.** The engine can write down a place and a direction of view as a line of text. A small tool reads it in Houdini and jumps to the same house, and back ([Osborne, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I)).
- **Test maps without the city.** A filter picks all houses with a certain style or feature and sets them out on a map of their own ([Osborne, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I)).
- **Two versions of the house generator.** New features were tried in one, while the city was built with the other ([Osborne, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I)).

## When others made a city

For Epic's own designers the tools "enabled an infinite number of different cities to be generated in a short period of time", says the documentation ([City Sample, documentation](https://dev.epicgames.com/documentation/unreal-engine/city-sample-project-unreal-engine-demonstration)). What did others make of them? We read the longest thread that we found. 39 people wrote the 126 posts that can still be read, from June 2022 to February 2024 ([forum thread](https://forums.unrealengine.com/t/city-sample-in-houdini-cant-process-and-export/593207)). About a dozen of them had a city of their own in the engine at some point. Some were content ([posts 22 and 103](https://forums.unrealengine.com/t/city-sample-in-houdini-cant-process-and-export/593207)). Others gave up ([post 73](https://forums.unrealengine.com/t/city-sample-in-houdini-cant-process-and-export/593207)). We saw no answer that was signed by Epic.

| What stood in the way | What the users found | Source |
| --- | --- | --- |
| The version | The tools were written for Houdini with Python 2. Under Python 3 three lines stop the work at once, because their brackets are missing | [forum thread, posts 4, 11 and 22](https://forums.unrealengine.com/t/city-sample-in-houdini-cant-process-and-export/593207) |
| The licence | The free edition of Houdini doesn't write the point clouds. One user had followed the guide for nearly a week before finding out | [posts 28 and 30](https://forums.unrealengine.com/t/city-sample-in-houdini-cant-process-and-export/593207) |
| The folders | A copy into the wrong folder ends in an error about something else | [posts 90, 91 and 114](https://forums.unrealengine.com/t/city-sample-in-houdini-cant-process-and-export/593207) |
| The lines | You "HAVE to be very precise and follow unwritten/unmentioned rules", says one user who made it. The guide itself warns that a "unique city shape could cause issues" | [solodev, 2023](https://forums.unrealengine.com/t/city-sample-in-houdini-cant-process-and-export/593207/71), [guide for Houdini, step 4](https://dev.epicgames.com/documentation/unreal-engine/city-sample-quick-start-for-generating-a-city-and-freeway-using-houdini) |
| The computer | One user needed about 50 hours for a city of 6 × 2 km, 30 of them for the far view. For another, 64 GB of memory weren't enough for more than 2 × 2 km | [solodev, 2023](https://forums.unrealengine.com/t/city-sample-in-houdini-cant-process-and-export/593207/71), [post 99](https://forums.unrealengine.com/t/city-sample-in-houdini-cant-process-and-export/593207) |

Then the cities stood there, and many had holes. Eight people found houses without roofs. Where they say which, it's those that aren't rectangular ([forum thread](https://forums.unrealengine.com/t/city-sample-in-houdini-cant-process-and-export/593207)). One of them made a clean test. They took the small city that Epic ships, changed nothing, and wrote its points out again. With their own points it had no roofs. With the points that Epic had saved, it had them ([Freimanis, 2023](https://forums.unrealengine.com/t/city-sample-in-houdini-cant-process-and-export/593207/56)). So for this user the published generator no longer made the published city. The models of the roofs were there. What was missing were points that say where they go ([post 57](https://forums.unrealengine.com/t/city-sample-in-houdini-cant-process-and-export/593207)). In May 2023 somebody joined these points in again. That helped a second user, but not a third ([posts 94, 98 and 112](https://forums.unrealengine.com/t/city-sample-in-houdini-cant-process-and-export/593207)). In February 2024 another one also gave the points the number of their house, and reports that the roofs came back ([sss1337xyz, 2024](https://forums.unrealengine.com/t/city-sample-in-houdini-cant-process-and-export/593207/136)). One person had never seen the fault ([post 108](https://forums.unrealengine.com/t/city-sample-in-houdini-cant-process-and-export/593207)). We can't say why.

What else was missing? The surface or the ramps of the motorway ([posts 12 and 48](https://forums.unrealengine.com/t/city-sample-in-houdini-cant-process-and-export/593207)), lane lines and other small markings ([post 105](https://forums.unrealengine.com/t/city-sample-in-houdini-cant-process-and-export/593207)), and solid ground to stand on ([post 134](https://forums.unrealengine.com/t/city-sample-in-houdini-cant-process-and-export/593207)). Now compare this with what the documentation lists as models of their own, because the pieces couldn't build it: "collisions, the freeway deck, road decals, and custom roofs for non-rectangular buildings" ([City Sample, documentation](https://dev.epicgames.com/documentation/unreal-engine/city-sample-project-unreal-engine-demonstration)). Three of these four are on the users' list, too. Nearly all copies go one way through the tools, and that way mostly worked. The exceptions each go a way of their own, and there it broke (our reading). It isn't a law. The small markings are copies, and one city arrived without any houses ([post 132](https://forums.unrealengine.com/t/city-sample-in-houdini-cant-process-and-export/593207)). Cars also went missing, for other reasons ([posts 39, 118 and 128](https://forums.unrealengine.com/t/city-sample-in-houdini-cant-process-and-export/593207)).

"Very little custom geometry is used in the city", says the documentation ([City Sample, documentation](https://dev.epicgames.com/documentation/unreal-engine/city-sample-project-unreal-engine-demonstration)). In 2026 one user built a part of Miami, and imported almost 5,000 such models for it ([Korotkin, 2026](https://www.youtube.com/watch?v=oEqk84qlo1A)).

**Four years later** this user, Alexander Korotkin, published the old tools in a version for Houdini 22. An AI system wrote all the code for it, and Korotkin tested each step ([Korotkin, forum post, 2026](https://forums.unrealengine.com/t/free-city-generator-real-city-districts-in-unreal-engine-5-8-2-houdini-22-epic-city-sample/2838564)). It takes the streets of a real district from OpenStreetMap, the source that Epic had rejected. The result isn't meant to be exact, only "roughly" like the real place. It was tried on four cities. For others Korotkin expects trouble with motorways and their ramps ([Korotkin, 2026](https://www.youtube.com/watch?v=oEqk84qlo1A)), which again don't come from pieces.

## The same city again, in 2026

In a talk of 2026 Quentin, who by name and work is the Marmier of 2022 (our reading), looks back. The old city "was generated outside of Unreal and overall was fairly rigid to set up and to interact with" ([Epic, 2026](https://www.youtube.com/watch?v=lDf_y-YPELo)). So their team made it again, with the engine's own system for generated content.

| | The city of 2021 | The city of 2026 | Source |
| --- | --- | --- | --- |
| Where it's made | In Houdini, then put into the engine | In the engine only | [City Sample, documentation](https://dev.epicgames.com/documentation/unreal-engine/city-sample-project-unreal-engine-demonstration), [City Sample PCG](https://dev.epicgames.com/documentation/unreal-engine/city-sample-pcg-for-unreal-engine) |
| Lines that people draw | Outline, arteries, zones, motorway | The land, the outline, arteries, motorways, two zones for high houses | [guide for Houdini](https://dev.epicgames.com/documentation/unreal-engine/city-sample-quick-start-for-generating-a-city-and-freeway-using-houdini), [City Sample PCG](https://dev.epicgames.com/documentation/unreal-engine/city-sample-pcg-for-unreal-engine) |
| Order | One large graph in three stages | 18 graphs with numbers. A change starts all later ones again. There's one step back: the streets level the land, and that starts whatever stands on the land | [Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I), [City Sample PCG](https://dev.epicgames.com/documentation/unreal-engine/city-sample-pcg-for-unreal-engine) |
| A new city | "A couple of hours", with the way into the engine | "Within a few minutes", probably before it's cut up for loading (our reading) | [Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I), [City Sample PCG](https://dev.epicgames.com/documentation/unreal-engine/city-sample-pcg-for-unreal-engine) |
| Ground and streets | Flat land, straight streets (our reading of the comparison) | Hills, curved streets, trees | [City Sample PCG](https://dev.epicgames.com/documentation/unreal-engine/city-sample-pcg-for-unreal-engine) |
| Placed by hand | Some special houses and areas | A tall tower, and Central Park at a quarter of its size | [Levi, 2022](https://www.youtube.com/watch?v=xLVJP-o0g28), [City Sample PCG](https://dev.epicgames.com/documentation/unreal-engine/city-sample-pcg-for-unreal-engine) |
| Styles of house | 24, and one as a test | The same, with the same grammar, listed under 27 names | [Levi, 2022](https://www.youtube.com/watch?v=xLVJP-o0g28), [City Sample PCG](https://dev.epicgames.com/documentation/unreal-engine/city-sample-pcg-for-unreal-engine) |
| Cars and people | Yes | No, and no traffic lights | [City Sample PCG](https://dev.epicgames.com/documentation/unreal-engine/city-sample-pcg-for-unreal-engine) |

"This didn't take weeks like it used to. It took a day", says the talk ([Epic, 2026](https://www.youtube.com/watch?v=lDf_y-YPELo)). One should know what the day counts. A language model wrote the graphs, step by step, from what people asked for. Before that, Epic had built more than 80 ready parts for it, and a collection of examples. The first ideas were about a year old. The kits had been ready for years. And the speakers add that this is "not going to be a one prompt that's going to give you a result" ([Epic, 2026](https://www.youtube.com/watch?v=lDf_y-YPELo)).

Epic isn't alone in this move. Lucid Games, a studio in Liverpool, began its tool for houses and the one for blocks in Houdini, and rebuilt both inside the engine, so that artists have fewer steps to go. It also turned the order round. It draws the block first and gets the streets from what is left, because starting with the streets had led to "messy or unpredictable block geometry" ([Burroughs, Maloney and Queen, 2026](https://www.youtube.com/watch?v=7uuFPOKIw8I)).

Did the Rule Processor grow into the engine's PCG system? It looks likely, since both turn points into copies. But we found no source that says so. In a talk of 2025 Epic lets the history of PCG begin in 2023, with another sample ([Epic, 2025](https://www.youtube.com/watch?v=TbNZ4GKaTow)).

## What the numbers count

| What | Who says what | Our reading | Source |
| --- | --- | --- | --- |
| Size | 4 × 5 km, and 16 km² in the same talk (Marmier). 4 × 4 km, and "approximately 5 km wide" (documentation). 25.3 km² (a research team that took pictures of all of it) | An island isn't a rectangle. 25 km² is a square of 5 km, so the researchers may have counted the water. They don't say | [Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I), [City Sample, documentation](https://dev.epicgames.com/documentation/unreal-engine/city-sample-project-unreal-engine-demonstration), [guide for Houdini](https://dev.epicgames.com/documentation/unreal-engine/city-sample-quick-start-for-generating-a-city-and-freeway-using-houdini), [Li et al., 2023](https://arxiv.org/abs/2309.16553) |
| Houses | "More than 7,000" (Marmier), "almost 7,000" (Osborne), in one talk | We use 7,000 | [Marmier and Osborne, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I) |
| Styles | 24, and one more from Epic's library as a test (Levi). 18 (Clifford). 27 names (2026) | The 27 names are the 24, the extra one, and two doubles with the same description. Six of the New York styles seem to share the one kit of 485 pieces (our reading). That makes 19 kits, still not 18 | [Levi and Clifford, 2022](https://www.youtube.com/watch?v=xLVJP-o0g28), [City Sample PCG](https://dev.epicgames.com/documentation/unreal-engine/city-sample-pcg-for-unreal-engine) |
| Instances | Seven million (2021), eight million (Marmier), 8,556,732 (Levi) | The last is the only exact one. It leaves out cars and people | [PC Gamer, 2021](https://www.pcgamer.com/the-matrix-awakens-contains-38146-driveable-cars-of-which-we-can-drive-zero/), [Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I), [Levi, 2022](https://www.youtube.com/watch?v=xLVJP-o0g28) |
| Cars | 17,000 driving (Marchand), 18,000 (Marmier). 45,073 parked, of which 38,146 can be driven | With 35,000 people and 1,248 crossings, which run in the same system, that makes 98,000 to 99,000. The talk says "upwards of 100,000" | [Marmier and Marchand, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I), [PlayStation Blog, 2021](https://blog.playstation.com/2021/12/09/the-matrix-awakens-an-unreal-engine-5-experience-hits-ps5-today/), [City Sample, documentation](https://dev.epicgames.com/documentation/unreal-engine/city-sample-project-unreal-engine-demonstration) |
| Runs | 53 (Marmier), "around 50" (Levi) | They agree. Not all were complete | [Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I), [Levi, 2022](https://www.youtube.com/watch?v=xLVJP-o0g28) |

The times differ most, because each counts something else.

| Who | Which city | Time | What it counts | Source |
| --- | --- | --- | --- | --- |
| Marmier, 2022 | The big one | About 25 minutes | "This graph", which should be everything in Houdini | [Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I) |
| Osborne, 2022 | The same | 30 minutes, on one computer with a very large processor | The houses alone. So the 25 minutes leave something out, or used more computers | [Osborne, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I) |
| Marmier, 2022 | The same | "A couple of hours" | Houdini, import and the Rule Processor | [Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I) |
| Epic's guide | The small and the big one | Under 10 minutes and "upwards of 40 minutes" | The import into the engine. A run of the Rule Processor takes another 15 minutes to an hour, by the size of the city | [guide for Unreal Engine](https://dev.epicgames.com/documentation/unreal-engine/city-sample-quick-start-for-generating-a-city-and-freeway-in-unreal-engine-5) |
| One user, 2023 | 6 × 2 km | About 50 hours | All of it, at home, with 30 hours for the far view | [solodev, 2023](https://forums.unrealengine.com/t/city-sample-in-houdini-cant-process-and-export/593207/71) |
| Korotkin, 2026 | A part of Miami | 40 to 50 minutes, and at least as much again | Houdini only: making the city, then writing it out | [Korotkin, 2026](https://www.youtube.com/watch?v=oEqk84qlo1A) |

## What the sources don't say

- We found no word on how many people worked on the city, or for how long. Marmier only mentions "the relative small size of our environment team" ([Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I)).
- We found no example of a city in Epic's talks that failed, and no share of the 53 runs that were complete ([Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I)).
- We found no source that says what happens to a change made by hand on a finished house when the city is made again. The Rule Processor "keeps track" of what it has put down and clears away the old ([Levi, 2022](https://www.youtube.com/watch?v=xLVJP-o0g28)).
- The widths of the pieces, the limits for stretching and the shortest walls aren't given ([Osborne, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I), [Levi, 2022](https://www.youtube.com/watch?v=xLVJP-o0g28)).
- We found nothing on how the styles are shared out over the city, beyond the lots of low houses, which are cut as in New York ([Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I)).
- We found no test with players on whether the city looks repetitive, and no review that says it does. Our numbers only say when a style comes back ([our calculation](#how-our-numbers-were-made)).

## Versions

| Date | What happened | Source |
| --- | --- | --- |
| 9 December 2021 | The Matrix Awakens, with the big city, for PlayStation 5 and Xbox Series X\|S | [PlayStation Blog, 2021](https://blog.playstation.com/2021/12/09/the-matrix-awakens-an-unreal-engine-5-experience-hits-ps5-today/) |
| 5 April 2022 | City Sample, with the big city, a small one, the kits and the files for Houdini | [Automaton, 2026](https://automaton-media.com/articles/newsjp/20260828-463849/), [City Sample, documentation](https://dev.epicgames.com/documentation/unreal-engine/city-sample-project-unreal-engine-demonstration) |
| February 2023 | A first report in the thread of a large city by a user, with traffic. Some roofs are missing | [solodev, 2023](https://forums.unrealengine.com/t/city-sample-in-houdini-cant-process-and-export/593207/71) |
| February 2024 | A user's repair for the roofs, for one version of Houdini | [sss1337xyz, 2024](https://forums.unrealengine.com/t/city-sample-in-houdini-cant-process-and-export/593207/136) |
| 28 August 2026 | An update for Unreal Engine 5.8. Two new levels are made entirely in the engine. The old city stays | [Automaton, 2026](https://automaton-media.com/articles/newsjp/20260828-463849/), [City Sample PCG](https://dev.epicgames.com/documentation/unreal-engine/city-sample-pcg-for-unreal-engine) |
| 8 October 2026 | Korotkin's version of the old tools for Houdini 22, with streets from map data | [Korotkin, forum post, 2026](https://forums.unrealengine.com/t/free-city-generator-real-city-districts-in-unreal-engine-5-8-2-houdini-22-epic-city-sample/2838564) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Decide which outlines your pieces can build, and fit these into the lots, instead of asking the pieces to follow every lot | [`CITY-10`](../../specific/cities/README.md#CITY-10), [`CITY-13`](../../specific/cities/README.md#CITY-13), [`MESH-13`](../../specific/meshes/README.md#MESH-13) | [Marmier, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I) |
| Work out the shortest wall that your pieces can always fill. If it's too long, add a width about a quarter larger than the narrowest, and don't tie it to a fixed pattern | [`GRAM-19`](../../general/grammars.md#GRAM-19), and [`DUNG-42`](../../specific/dungeons/README.md#DUNG-42) for the case with one measure for all | [Marmier and Osborne, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I), [CityEngine, split](https://doc.arcgis.com/en/cityengine/latest/cga/cga-split.htm), [our calculation](#how-our-numbers-were-made) |
| Let the generator hand over places with notes, and let rules in the engine decide how each is stored and drawn | [`TAX-84`](../../general/taxonomy.md#TAX-84), [`GRAM-3`](../../general/grammars.md#GRAM-3) | [Levi, 2022](https://www.youtube.com/watch?v=xLVJP-o0g28), [City Sample, documentation](https://dev.epicgames.com/documentation/unreal-engine/city-sample-project-unreal-engine-demonstration) |
| Judge variety by what one person sees in one street, not by the number of possible results | [`TAX-6`](../../general/taxonomy.md#TAX-6), [`TEX-6`](../../specific/textures/README.md#TEX-6) | [Clifford, 2022](https://www.youtube.com/watch?v=xLVJP-o0g28), [our calculation](#how-our-numbers-were-made) |
| Write a list of what your pieces can't build, and test each entry by itself | [Taxonomy](../../general/taxonomy.md): no rule yet | [City Sample, documentation](https://dev.epicgames.com/documentation/unreal-engine/city-sample-project-unreal-engine-demonstration), [forum thread](https://forums.unrealengine.com/t/city-sample-in-houdini-cant-process-and-export/593207) |
| Before you publish a generator, make the published example again with it, from an empty folder and with the versions that people will have | [`TAX-93`](../../general/taxonomy.md#TAX-93), [`SEED-11`](../../general/randomness.md#SEED-11) | [Freimanis, 2023](https://forums.unrealengine.com/t/city-sample-in-houdini-cant-process-and-export/593207/56), [forum thread](https://forums.unrealengine.com/t/city-sample-in-houdini-cant-process-and-export/593207) |
| Put a late correction as far down the chain as it can go, so that nothing else moves | [`TAX-92`](../../general/taxonomy.md#TAX-92) | [Osborne, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I) |
| Put the generator where the people who use it already work. A bridge between two programs has to be kept up for every new version of both | [`TAX-94`](../../general/taxonomy.md#TAX-94), [`TAX-76`](../../general/taxonomy.md#TAX-76) | [Epic, 2026](https://www.youtube.com/watch?v=lDf_y-YPELo), [Burroughs, Maloney and Queen, 2026](https://www.youtube.com/watch?v=7uuFPOKIw8I), [forum thread](https://forums.unrealengine.com/t/city-sample-in-houdini-cant-process-and-export/593207) |
| Give every place an address that all your tools understand, so that a fault can be looked up where it arose | [`TAX-67`](../../general/taxonomy.md#TAX-67), [`TAX-81`](../../general/taxonomy.md#TAX-81) | [Osborne, 2022](https://www.youtube.com/watch?v=usJrcwN6T4I) |

## How our numbers were made

**The walk.** 7,000 houses divided by 260 km of streets are 26.9 houses for each kilometre. Houses at corners stand on two streets, so a walker passes more, and the repeats come even sooner. Each house draws its look by itself, and every look is equally likely. The first repeat is the house at which the chance of having seen its look before passes one half. For 24 looks that's the 7th house. In one walk in ten it's the 3rd or an earlier one, in nine of ten at the latest the 11th. After 27 houses one has seen 16 of the 24. If the commonest style is twice as common as the second, three times as common as the third, and so on, the first repeat is the 5th house. We don't know how common the styles really are. The number of 35 million is 7,000 × 6,999 ÷ 2, divided by the natural logarithm of 2. A second program, written apart in another language, played 20,000 walks for each row and got the same houses.

**The walls.** A wall is filled from corner to corner with pieces of the given widths, in any number and order. All of them get the same factor. The corners themselves aren't counted. With "stretched", this factor lies between 1 and 1.05 or 1.1. With "stretched or squeezed", between 0.9 and 1.1. The table gives the length from which on no wall is left over. Shorter walls can work by luck. Of all lengths between 5 and 40 m, stretching by up to 10% fills 50% with one width of 4 m, 81% with 4 and 6 m, 89% with 4 and 5 m, and 96% with 3, 4 and 5 m. The first program works with exact fractions. The second, written apart, tries every wall from 1 to 100 m in steps of 5 mm. Its shortest walls are the same, and its shares differ by at most 0.3 percentage points. The widths are examples of ours and not those of City Sample.

**The copies.** 2.5 million of 8,556,732 are 29%. The other 6.06 million, divided by 7,000 houses, are 865. In truth some of these are street pieces, lamps and litter, so a house has fewer.

**The density.** 7,000 houses on 16 km² are 438 for each km². With 20 km² it would be 350, with 25.3 km² 277.

**The thread.** We read all 126 posts that the forum still shows. They are numbered from 1 to 136, and ten numbers are missing. We counted a person as successful if they say or show that a city of their own stood in the engine, with or without faults. That is a reading by hand. The eight with missing roofs wrote posts 10, 37, 38, 51, 71, 94, 112 and 136. People who fail and say nothing aren't in a thread, and neither are those for whom all went well.

## Tutorials and further reading

- `6` [Procedural Cities for Tech Artists: Geometry Scripting & PCG](https://www.youtube.com/watch?v=7uuFPOKIw8I) (Sean Burroughs, Chris Maloney and Riley Queen, Lucid Games, Unreal Fest Chicago, 2026, video, 44 minutes; Developer, names from the captions): another studio's tools for houses, blocks and streets, built from the block outwards.
- `4` [Free City Generator: Real City Districts in Unreal Engine 5.8.2 + Houdini 22](https://www.youtube.com/watch?v=oEqk84qlo1A) (Alexander Korotkin, 2026, video, 52 minutes; Observed by a user): the whole way from an empty folder to a city, with all the waiting and the faults on the way.
- `4` [MatrixCity: A Large-scale City Dataset for City-scale Neural Rendering and Beyond](https://arxiv.org/abs/2309.16553) (Yixuan Li and others, ICCV 2023): not about the generator. It shows another use of a generated city, as a place to take 519,000 pictures with exactly known cameras.
