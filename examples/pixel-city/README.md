# Pixel City: one and a half thousand buildings in nine pictures of windows

Pixel City is a screensaver for Windows that builds a city at night and flies through it. Shamus Young wrote it in about 50 hours and showed it on 1 May 2009 ([Pixel City, video, May 2009](https://www.youtube.com/watch?v=-d2-PtK4F6Y)). The project page sums it up: "There are no art assets. All content is generated at runtime" ([Pixel City, project page](https://code.google.com/archive/p/pixelcity/)). The source code followed two days later, and by 8 May the last version was out, a download of 66 KB ([Pixel City, change notes](https://code.google.com/archive/p/pixelcity/source/default/commits), [Pixel City, downloads](https://code.google.com/archive/p/pixelcity/downloads)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

The program is small, and nearly everything in its city is black. Simple shapes, nine pictures of lit windows, lamps, moving lights and a glow have to do the work. In short:

- **Detail goes where the camera flies.** About 25 large buildings stand in the middle, some 400 plainer ones around them, and over 1,100 bare boxes outside ([our count](#how-our-numbers-were-made) after [World.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/World.cpp)).
- **All of them share nine pictures of windows.** Each building reads a picture from another place. How far that hides the sharing depends on [the direction of the shift](#nine-pictures-for-the-whole-city).
- **Windows aren't lit one by one.** The program draws stretches of light along a floor, and changes the rule every eight floors ([Texture.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Texture.cpp)). In our model ([Lit in stretches](#lit-in-stretches-not-one-by-one)) the stretches are what shows from near. From far away the change every eight floors does as much, although it hardly shows from near.
- **The last version shows the same city each time.** A fixed seed that helps "when running tests" is switched on in the last published code. Two readers noticed ([below](#the-same-city-each-time)).

**A note on evidence.** What the program does comes from Young's own code, read as text at its last change of 9 May 2009, from the change notes, and from short texts that Young wrote for the project page and the video (Developer). What people met on their computers comes from the project's list of reports (Observed). Young also told the making of the program step by step on the blog Twenty Sided ([Pixel City, video, May 2009](https://www.youtube.com/watch?v=-d2-PtK4F6Y)). A student found it "eye-opening" to follow the thinking there ([Hawkins, 2010](https://ems.andrew.cmu.edu/2010spring/01/31/pixel-city/)). **We haven't read that series.** When we asked for its first post in December 2026, the site answered with a check for human visitors, and we stopped there. So this page can say what the program does, but often not why. *Our count* and *our model* mark [this page's own calculations](#how-our-numbers-were-made).

Related pages: [.kkrieger](../kkrieger/README.md) also makes its pictures when it starts. [Subversion](../subversion/README.md) grows its streets, and [City Sample](../city-sample/README.md) hides how few pieces its houses have. [Electric Sheep](../electric-sheep/README.md) is another screen saver. Young's older faces for blog readers are on the page about [identicons](../identicons/README.md).

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Shamus Young. Video on 1 May 2009, code from 3 May, version 1.0.011 on 8 May 2009 (Developer) | [Pixel City, video, May 2009](https://www.youtube.com/watch?v=-d2-PtK4F6Y), [Pixel City, change notes](https://code.google.com/archive/p/pixelcity/source/default/commits), [Pixel City, downloads](https://code.google.com/archive/p/pixelcity/downloads) |
| Generates | Streets, lots, buildings, cars, and every texture. In the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers) that's game space, with game bits for the textures (our sorting; Developer) | [Pixel City, project page](https://code.google.com/archive/p/pixelcity/), [World.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/World.cpp) |
| When | At every start. As a screensaver it's set to build again after two minutes. Building "takes about 5 seconds" (Developer) | [Pixel City, video, May 2009](https://www.youtube.com/watch?v=-d2-PtK4F6Y), [Win.h](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Win.h) |
| Seed | One for the whole city. In the last published code it's always 6 (Developer) | [World.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/World.cpp) |
| Approach | Constructive ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes)): each step takes what the last one left free, and the finished city isn't tested (our reading; Developer) | [World.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/World.cpp) |
| Limits set in advance | No art assets, no programs for the graphics card (shaders), and acceptable speed on machines "five years old or less" (Developer) | [Pixel City, project page](https://code.google.com/archive/p/pixelcity/) |
| Licence | GPL 3 by the project page. The code files name no licence, and one says "All Rights Reserved" (Developer) | [Pixel City, project page](https://code.google.com/archive/p/pixelcity/), [Entity.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Entity.cpp) |

## Adopted references

- `7` [Texture.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Texture.cpp) (Young, 2009; Developer: source code): all pictures of the program in one file, with comments on the settings. **Start here**, at the function that draws the windows.
- `7` [World.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/World.cpp) (Young, 2009; Developer: source code): streets, lots, the choice of a kind for each lot, and the order of the steps.
- `6` [Building.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Building.cpp) (Young, 2009; Developer: source code): the four kinds of building and their roofs.
- `6` [Pixel City, project page](https://code.google.com/archive/p/pixelcity/) (Young, Google Code Archive, 2009; Developer): the aims in three points.
- `6` [System and methods for generating procedural window lighting effects](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10380790) (Yang, Ren and Chandler, Robert Bosch GmbH, US patent 10,380,790, 2019; Developer): lit windows by room or by floor, for city maps. An independent answer to the same task.
- `5` [Pixel City, video, May 2009](https://www.youtube.com/watch?v=-d2-PtK4F6Y) (Young, 4 and a half minutes; Developer): the city in motion, with a few numbers in the description.
- `5` [Pixel City, change notes](https://code.google.com/archive/p/pixelcity/source/default/commits) (Young, May 2009; Developer): 27 notes within a week on what was repaired, added and dropped.
- `4` [Pixel City, reports](https://code.google.com/archive/p/pixelcity/issues) (35 reports, 2009 to 2012; Observed): how the program ran on other people's computers.

## How a city is built

The demo builds a city by the program's own rules, from the first street to the lights. Its last step shows the city by day, which the program never does:

<div class="demo" data-demo="a-city-from-nine-windows" data-step="7" data-steps="1-8" markdown>

[Interactive demo: how a city at night is built from nine pictures of windows, steps 1 to 8](../../demos/a-city-from-nine-windows.html#step=7&steps=1-8)

</div>

The steps follow the code of 9 May 2009, in the order in which it runs. One field of the map is as wide as one window and one floor is as high.

| Step | What happens | Evidence | Source |
| --- | --- | --- | --- |
| 1 | **Lay the streets.** The map has 1,024 × 1,024 fields. Straight streets cross the whole map in both directions, all of them between field 200 and field 824, and mostly 25 to 49 fields from one to the next. Most are 6 to 11 fields wide. One broad street of 19 runs through the middle in each direction. Pavements and lanes are marked on the map. There are about 17 streets each way (our count) | Developer | [World.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/World.cpp) |
| 2 | **Hang up the street lamps.** Each stretch of kerb of at least ten fields gets one long flat strip with a repeated spot of light. The streets themselves aren't drawn, except in a test view. The lamps and the cars show where they are | Developer | [World.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/World.cpp), [Deco.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Deco.cpp) |
| 3 | **Find lots for the large buildings.** Up to 350 times the program picks a place in the middle of the map, measures the free land around it and halves it at random until it has at most 800 fields. About 25 buildings of 45 to 54 floors come out of this (our count) | Developer | [World.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/World.cpp) |
| 4 | **Choose the kind.** A nearly square lot more than 20 fields wide gets a round tower. Everywhere else the kind that is behind comes next, to "try to keep a good mix" | Developer | [World.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/World.cpp) |
| 5 | **Fill the rest.** The program goes over the map field by field. Where it finds free land it tries a lot of 12 to 31 fields each way and shrinks it until it fits. Between the streets that frame the middle a coin decides between two kinds, with 15 to 29 floors. Outside come plain boxes, and near the edge large gaps | Developer | [World.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/World.cpp) |
| 6 | **Give each building a shape** (next table) and one of 15 tints, two of them alike, from "a narrow group of hues": mostly yellows, oranges and blues that suit lamps | Developer | [Building.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Building.cpp), [World.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/World.cpp) |
| 7 | **Put something on the roof.** Slabs that get smaller, then one box for air conditioning for every 15 floors. Roofs above the 35th floor may get a sign, a strip of lights or a lamp at each corner. Above 45 floors comes a radio mast. Its lamp blinks at a pace of its own, so that the masts don't blink together. Round towers get a plain cap, with a sign or a strip of lights at times | Developer | [Building.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Building.cpp), [Light.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Light.cpp) |
| 8 | **Paint the pictures**, one in each frame: sky, lamps, signs, and nine kinds of window. The sky has a dark line of houses and clouds made of soft spots. It goes round the horizon five times | Developer | [Texture.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Texture.cpp), [Sky.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Sky.cpp) |
| 9 | **Write the signs.** A company name has a middle word and either a beginning or an ending. Both would be "Too verbose". The three lists allow 1,254 names (our count). The letters come from seven fonts of Windows | Developer | [Texture.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Texture.cpp), [Render.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Render.cpp) |
| 10 | **Send out 500 cars.** Each is one flat picture of two lights: bright if it comes towards the camera, dim and lower if it drives away. Cars are only set down where the camera can see them, and taken away when it can't. They keep to their lane, wait if the field ahead is taken, and never turn | Developer | [Car.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Car.cpp) |
| 11 | **Hide the end of the world.** From 412 fields on everything fades to black, and at 512 it's gone | Developer | [Render.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Render.cpp) |
| 12 | **Let it glow.** The scene is drawn a second time, small, and laid over the picture 37 times, a few pixels aside each time and very faintly, in a colour that is drawn once for each city (our count of the copies) | Developer | [Texture.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Texture.cpp), [Render.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Render.cpp) |
| 13 | **Fly.** The camera follows the streets around the middle or circles at a height of 60 floors, and changes its way every 15 seconds | Developer | [Camera.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Camera.cpp) |

The four kinds of building differ in how the program gets from a lot to a shape:

| Kind | How it gets its shape | Where | In an average city | Source |
| --- | --- | --- | --- | --- |
| Box | One box with a lid that sticks out a little. Made for what is "far from the camera" | Outside the middle | 1,117 | [Building.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Building.cpp), [our count](#how-our-numbers-were-made) |
| Tower | From the ground up. Each section takes a fixed part of the height that is left, from a half to a fifth. A ledge follows. After every 1 to 10 sections it gets narrower | Middle | 8 large, 205 lower | [Building.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Building.cpp), [our count](#how-our-numbers-were-made) |
| Blocks | From the top down. Seen from above, each part is a random rectangle that "ALWAYS" contains the centre. A lower part must stick out somewhere, or nobody would see it | Middle | 8 large, 204 lower | [Building.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Building.cpp), [our count](#how-our-numbers-were-made) |
| Round tower | 36 steps round an ellipse. After one to eight steps a flat wall cuts a piece off. If the wall is long enough, a sign goes on top | Middle, on nearly square lots, or if it's this kind's turn | 9 or 10 | [Building.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Building.cpp), [our count](#how-our-numbers-were-made) |

**What is left to chance?** Nearly every number: widths, heights, sections, tints. Some things are fixed so that the result looks planned. The streets come first. The kinds are counted and not drawn by lot. And where a wall has blank strips between its windows, its two halves mirror each other ([World.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/World.cpp), [Building.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Building.cpp)).

## Nine pictures for the whole city

Each of the nine pictures shows 64 × 64 windows, eight pixels wide each. They differ in the form of the window: with a frame, narrow, in pairs, with blinds, with four panes and so on. Every building picks one of the nine by lot and colours it with its tint ([Texture.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Texture.cpp), [Building.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Building.cpp)). So 1,550 buildings, the average in [our count](#how-our-numbers-were-made), read from the same nine pictures.

To hide this, buildings start at different places of the picture. But the kinds differ in this:

- **Boxes** start at a random column and a random floor of the picture ([Building.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Building.cpp)).
- **Towers and blocks** start at a random column. The floor isn't shifted. So all buildings with the same picture have the same rows of lights on the same floors, only moved sideways. Blank strips break these rows up. A tower also draws a new column for each section ([Building.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Building.cpp)).
- **Round towers** always start at the same corner of the picture. Two of them with the same picture show the same windows on the side where they begin. A city has nine or ten of them, and on average six share their picture with another one ([our count](#how-our-numbers-were-made)).

Does it matter? We gave 20 walls to three viewers. Each wall is 20 windows wide and 45 floors high and shows a part of one of nine pictures. The first viewer compares two walls spot by spot, as one does at a glance. The second looks for ten rows and ten columns of windows that are the same on the same floors, however far they are moved sideways. The third looks for such a patch anywhere.

| Shift | Pairs of twins among 20 walls: same spot | Same floors | Anywhere | Pictures needed until twins are less likely than not: same floors | Anywhere | Source |
| --- | --- | --- | --- | --- | --- | --- |
| None, as for round towers | 21 | 21 | 21 | 281 | 281 | [our model](#how-our-numbers-were-made), after [Building.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Building.cpp) |
| Sideways, as for towers and blocks | 0.3 | 6.9 | 6.9 | about 90 | about 90 | [our model](#how-our-numbers-were-made), after [Building.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Building.cpp) |
| Sideways and upwards, as for boxes | 0.005 | 0.1 | 6.9 | 2 | about 90 | [our model](#how-our-numbers-were-made), after [Building.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Building.cpp) |
| Both, and every second wall mirrored | 0.003 | 0.05 | 3.5 | 1 | about 45 | [our model](#how-our-numbers-were-made) |

- **Any shift does most of the work against a glance.** Without one, nine pictures give 21 pairs of twins among 20 walls. With a sideways shift it's one pair in three such views ([our model](#how-our-numbers-were-made)).
- **A sideways shift doesn't help against somebody who compares floors.** One more random number, for the floor, brings 6.9 pairs down to 0.1 ([our model](#how-our-numbers-were-made)).
- **Against somebody who searches the whole wall it brings nothing.** A picture of 64 floors is hardly taller than a wall of 45. However two walls are moved, they have at least 13 floors in common. A taller picture isn't the way out either. One four times as tall leaves 1.9 pairs, and four times as many pictures leave 1.7 ([our model](#how-our-numbers-were-made)).

Such a searcher may not exist. None of the 35 reports on the project mentions windows that repeat. One asks for finer pictures ([Report 31, 2010](https://code.google.com/archive/p/pixelcity/issues/31)). Still, Bosch's engineers thought of it for their city maps. Their patent adds a number for each building to the function that lights the windows, "to avoid neighboring buildings having the same pattern of lit and unlit windows" ([Bosch patent, 2019](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10380790)). In their example each floor is shifted by one step, and each building by one step too. So the house with the next number shows the same rows one floor lower (our reading of their first formula). That passes the first viewer and the second, but not the third.

All shifts in the table are drawn by lot. A plan can do more, even against somebody who searches the whole wall. If the walls start at least 11 columns apart, no two of them share ten columns. A picture of 64 columns has room for five such starts, so nine pictures give 45 walls without a twin, and 90 with mirroring (our own sum).

Another demo tries all this on a beach, with a hundred deckchairs from nine rolls of cloth. By lot, a crab that looks everywhere finds a twin for 96 of them. With a list of planned cuts it finds none.

<div class="demo" data-demo="thats-my-deckchair" data-step="4" data-steps="1-10" markdown>

[Interactive demo: that's my deckchair, steps 1 to 10](../../demos/thats-my-deckchair.html#step=4&steps=1-10)

</div>

## Lit in stretches, not one by one

Here is how the program lights a picture ([Texture.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Texture.cpp)):

1. Every eight floors it draws two settings: how long a stretch may be, from 2 to 10, and what share of the windows is lit, a half, a third (twice as likely) or a quarter ([Texture.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Texture.cpp)).
2. It goes along the floor. At the start of each stretch one draw decides for all its windows: lit or dark. The length is drawn, too, from 0 up to one less than the setting. A 0 counts as one window ([Texture.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Texture.cpp)).
3. Each lit window gets a brightness of its own. A line that would have given one colour to the whole stretch is still there, switched off ([Texture.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Texture.cpp)).

On average 35% of the windows are lit, and a stretch has 2.7 windows (our calculation). A comment explains the setting: "1 produces a complete scatter, higher numbers make long strings of lights" ([Texture.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Texture.cpp)). By our reading 2 gives a complete scatter as well. So on average one band of floors in nine is lit window by window after all. Bosch's patent gets stretches of unequal length on each floor in another way, from a wavy curve and a limit: the windows are lit where the curve is above it ([Bosch patent, 2019](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10380790)).

What are the stretches good for? The code doesn't say. We asked two things: how much of a wall must one see to tell it from windows lit one by one, and what is left of the pattern from far away?

**The model.** Seven ways to light a picture of 64 × 64 windows, all with 35% lit on average. Three *near viewers* see single windows. Each measures one thing, then shuffles the windows of the same wall many times and measures again. If the shuffled walls reach the value in at most 5% of the cases, the viewer says "not one by one". One compares neighbours: are windows side by side alike more often than windows one above the other? One takes the longest string of lit windows. One looks at how unequal the numbers of lit windows on the floors are. For the *far viewer* a block of 4 × 4, 8 × 8 or 16 × 16 windows melts into one dot. We give the contrast: how much the dots differ, in percent of their average brightness.

| Way to light | What the program must know at each window | Near, a wall of 16 × 16: neighbours, string, floors | Far: dots of 4 × 4, 8 × 8, 16 × 16 | Whole walls against each other | Source |
| --- | --- | --- | --- | --- | --- |
| One by one | Nothing | 5%, 4%, 4% | 34, 17, 8 | 5 | [our model](#how-our-numbers-were-made) |
| Stretches only | The window before | **96%**, 82%, 85% | 50, 28, 15 | 8 | [our model](#how-our-numbers-were-made), after [Texture.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Texture.cpp) |
| One by one, new share every eight floors | The floor | 5%, 6%, 21% | 40, 25, 17 | 12 | [our model](#how-our-numbers-were-made), after [Texture.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Texture.cpp) |
| Both, as in Pixel City | The window before and the floor | **96%**, 83%, 89% | 54, 34, 21 | 13 | [our model](#how-our-numbers-were-made), after [Texture.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Texture.cpp) |
| Whole floors lit or dark | The floor | 100%, 100%, 100% | 65, 45, 30 | 20 | [our model](#how-our-numbers-were-made) |
| One by one, own share for each building | The building, or the picture that it uses | 5%, 4%, 4% | 33, 17, 8 | **26** | [our model](#how-our-numbers-were-made) |
| Stretches, floors and own share together | All three | 95%, 82%, 88% | 53, 34, 21 | **29** | [our model](#how-our-numbers-were-made) |

- **256 windows are enough to notice the stretches**, if one compares neighbours: the viewer is right for 96 walls in 100. Somebody who only looks for long strings needs 784 windows, a wall of 28 × 28. With the setting fixed at 10 it's 64 windows, at 4 it's 144, at 3 it's 400 ([our model](#how-our-numbers-were-made)).
- **From far away stretches are worth as much as standing nearer.** The contrast falls to 20% when a dot covers 6.8 × 6.8 windows lit one by one, or 11.6 × 11.6 windows lit in stretches. So the wall keeps this contrast about 1.7 times as far away. Limits of 30% and 10% give nearly the same factor. With both of Young's rules it's about 2.5 times, and 2.1 times with a limit of 30% ([our model](#how-our-numbers-were-made)). The factor for stretches is nearly fixed. The one for both rules isn't: in the houses of the demo below it goes from 1.8 with 15% of the windows lit to 2.4 with 45% ([demo](../../demos/the-harbour-melts-behind-the-ferry.html#step=10)).
- **The change every eight floors is nearly invisible from near, and just as strong from far.** This we hadn't expected. The viewer who compares neighbours notices it no more often than by chance, even on a whole picture. The one who counts floors does so on one wall of 16 × 16 in five, and on two of 20 × 45 in three. But for dots of 12 × 12 windows and more it gives as much contrast as the stretches or more. If half of the windows are lit, that begins at about 6 × 6. If only a fifth are, the two are level at 32 × 32 ([our model](#how-our-numbers-were-made)). So it hides from people who compare windows, not from somebody who counts. In the demo's houses of 24 × 48 windows, counting the lights of each floor finds such a change on 79 houses of 100, and comparing neighbours on 5 ([demo](../../demos/the-harbour-melts-behind-the-ferry.html#step=5)).
- **Only a share of its own tells one building from the next.** Then whole walls differ by 26% and not by 5%. A picture that many buildings use can't give each of them its own share. But each of the nine pictures could have had one, at no extra cost. Pixel City draws the same mixture of shares in all nine and leaves this work to the tints ([our model](#how-our-numbers-were-made), [Texture.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Texture.cpp)). That goes for large buildings. Two houses of 8 × 12 windows differ by more than a fifth in one pair of three, although one lot is as good as another ([demo](../../demos/the-harbour-melts-behind-the-ferry.html#step=7)).
- **The line that was switched off hardly matters.** One brightness for a whole stretch adds 1% to 2% to the contrast at 8 × 8 windows ([our model](#how-our-numbers-were-made), after [Texture.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Texture.cpp)).

The next demo asks why. A dot is an average, and an average of many lots is nearly always the same. Stretches have fewer lots. If you ask every window how long its own stretch is, the average says how many windows count as one, and the wall lasts at most as many times as far as the root of that number.

<div class="demo" data-demo="the-harbour-melts-behind-the-ferry" data-step="2" data-steps="1-5" markdown>

[Interactive demo: The harbour melts behind the ferry, steps 1 to 5](../../demos/the-harbour-melts-behind-the-ferry.html#step=2&steps=1-5)

</div>

**And a real night?** We found one study that watched a city at night. For three weeks Gregory Dobler and others took a picture of a city every ten seconds and followed 4,147 sources of light. Together they repeat their pattern, but the single ones "decorrelate by an average of one hour after only one night" ([Dobler et al., 2015, summary](https://rdw.rowan.edu/engineering_facpub/51/)). We could open only the summary. It says nothing about windows side by side, so we can't say which of the seven ways comes closest.

## What was tried and dropped

The code and its notes keep some traces. Where a reason is given, it's Young's.

| What | What became of it | Source |
| --- | --- | --- |
| Towers that get narrower with every section, or never | Since 6 May every 1 to 10 sections. The note gives the reasons: "more variety", and an end to a look of steps that "those buildings were sometimes prone to have" | [Pixel City, change notes](https://code.google.com/archive/p/pixelcity/source/default/commits), revision 14 |
| Blocks on every long lot, so that they "sprawl blockily" | Switched off, without a reason | [World.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/World.cpp) |
| Pointed roofs | There is a routine for a spike, and towers still draw a number for it, but nothing builds it. The mast draws a height, too, and is always 15 floors high (our reading) | [Building.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Building.cpp) |
| A wire model of the city that slowly fades into the finished picture, in place of the loading screen | In the code since 8 May, switched off. "It's slow & wasteful" | [Pixel City, change notes](https://code.google.com/archive/p/pixelcity/source/default/commits), revision 23 |
| Working out only a hundred times a second what the camera can see | Dropped on 8 May. The gain "was too small to measure", and buildings vanished for a moment when the camera jumped | [Pixel City, change notes](https://code.google.com/archive/p/pixelcity/source/default/commits), revision 24 |
| Clouds as a layer of their own | Painted into the sky since 9 May, which made them sharper and saved a picture | [Pixel City, change notes](https://code.google.com/archive/p/pixelcity/source/default/commits), revision 28 |

Young is hard on the file that makes the pictures. It's "the victim of iterative and experimental development", and full of numbers that "could be endlessly tweaked" ([Texture.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Texture.cpp)).

## The same city each time

The program is meant to show a new city every two minutes, and the R key asks for one at once ([Win.h](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Win.h), [Render.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Render.cpp)). On 17 May 2009 a reader wrote that version 1.0.011 "generates the same city every time". The reader had watched the names on the buildings, and guessed that the random numbers always start from the same number ([Report 22, 2009](https://code.google.com/archive/p/pixelcity/issues/22)). In 2012 another one saw it by the names as well: the screen goes black and "comes back with the same exact city" ([Report 35, 2012](https://code.google.com/archive/p/pixelcity/issues/35)).

The guess fits the code. A line sets the seed to 6 before each city, and its comment says: "Helpful when running tests" ([World.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/World.cpp)). In the first public code of 3 May this line was switched off ([World.cpp, 3 May 2009](https://github.com/skeeto/pixelcity/blob/948502769c3d33f7b212cbdec07a7039d14c066f/World.cpp)). In the last one it's on. Neither report got an answer in the list. The Linux port left the line out. Since December 2026 it has a setting for people who *want* a certain city, a seed of their own ([rss-glx, ChangeLog](https://github.com/torule/rss-glx/blob/2c143df389cae1e07cc737fca3382709802aff4f/ChangeLog)).

## What it costs, and what readers said

By the program's own way of counting, an average city has about 47,000 polygons, without signs and lamps. Of these 70% are in the 409 lower towers and blocks, and 21% in the 1,117 boxes (our count, after [Building.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Building.cpp)). A download of 66 KB makes pictures that take about 13 MB in memory (our calculation from the sizes in [Texture.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Texture.cpp), with the size of the file from [Pixel City, downloads](https://code.google.com/archive/p/pixelcity/downloads)).

- **On a fast machine it was easy.** With a Radeon HD 4870 a reader got a steady 60 to 65 frames a second ([Report 15, 2009](https://code.google.com/archive/p/pixelcity/issues/15)). On two screens at once, with a GeForce 8800 GTS, another got 35 ([Report 7, 2009](https://code.google.com/archive/p/pixelcity/issues/7)).
- **On graphics built into the main board it could be hopeless.** One reader first saw a black screen, came back after some ten minutes, and found the progress at about 8%. After an update it took 23 seconds until the first picture, and 12 for each one after that ([Report 4, 2009](https://code.google.com/archive/p/pixelcity/issues/4)).
- **The glow was to blame, at least for some.** It draws the city twice. In 2011 somebody measured half a picture to one picture a second with it, on Intel graphics of any age. Without it the program "runs amazing" on the same machines. The wish: leave the glow off at the first start ([Report 32, 2011](https://code.google.com/archive/p/pixelcity/issues/32)).
- **Wishes** were traffic lights ([Report 27, 2010](https://code.google.com/archive/p/pixelcity/issues/27)), to watch the city grow ([Report 14, 2009](https://code.google.com/archive/p/pixelcity/issues/14)), and Neo flying past, "Not even St. Nick" being there ([Report 28, 2010](https://code.google.com/archive/p/pixelcity/issues/28)).

Five of the first six reports are Young's own, to judge by the account, which also closes others (our reading). One says that the program stutters about once a second on a slow machine ([Report 1, 2009](https://code.google.com/archive/p/pixelcity/issues/1)). It was never closed.

## What others made of it

| Who | What | Source |
| --- | --- | --- |
| Tugrul Galatali | A port for Linux, in the collection rss-glx since January 2010. It's still looked after: release 0.10.1 came out in December 2026. Signs need an extra library. The masts now use the height that is drawn for them (Developer of the port) | [Report 29, 2010](https://code.google.com/archive/p/pixelcity/issues/29), [rss-glx, Building.cpp](https://github.com/torule/rss-glx/blob/2c143df389cae1e07cc737fca3382709802aff4f/src/PixelCity/Building.cpp), [rss-glx, README](https://github.com/torule/rss-glx/blob/2c143df389cae1e07cc737fca3382709802aff4f/README.md) |
| Others on Linux | A port for XScreenSaver, announced four days after the code came out. Its address no longer opens for us. A patch for Ubuntu in March 2010 (Observed) | [Report 11, 2009](https://code.google.com/archive/p/pixelcity/issues/11), [Report 29, 2010](https://code.google.com/archive/p/pixelcity/issues/29) |
| Christopher Wellons and Stijn Sanders | A copy of the code with its history on GitHub. In 2017 Wellons made it build with free tools. In 2021 Sanders repaired a fault in the plain boxes that a reader had reported in June 2009 (Developer of the copy) | [pixelcity, commit of 2017](https://github.com/skeeto/pixelcity/commit/b61d0cc67d50c52943187659668741123fbbe2df), [pixelcity, commit of 2021](https://github.com/skeeto/pixelcity/commit/8e0a90a34ce2e216cfa3c93b001f50a49f1adcf5), [Report 23, 2009](https://code.google.com/archive/p/pixelcity/issues/23) |
| Blogs and teachers | A blog on geography showed the video in 2009, and an art course at Carnegie Mellon University took it up in 2010: "I'll show this in class" (Observed) | [VerySpatial, 2009](https://veryspatial.com/2009/05/pixel-city-procedurally-generated-nighttime-cityscape/), [Hawkins, 2010](https://ems.andrew.cmu.edu/2010spring/01/31/pixel-city/) |

## What the sources don't say

- **Why most things are as they are.** The comments explain what a setting does, seldom why it was chosen. The series on the blog, to which the [Pixel City, video, May 2009](https://www.youtube.com/watch?v=-d2-PtK4F6Y) points, may well say it.
- **Whether real buildings were the model** for the stretches of light or for the eight floors. The code gives no source ([Texture.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Texture.cpp)).
- **What came before 3 May 2009.** The public history begins with a finished program ([Pixel City, change notes](https://code.google.com/archive/p/pixelcity/source/default/commits)).
- **Whether the released file always had the fixed seed.** Version 1.0.011 was put up on 8 May, and the line appears in the public code four hours later. Two readers saw the effect in that version ([Pixel City, downloads](https://code.google.com/archive/p/pixelcity/downloads), [Pixel City, change notes](https://code.google.com/archive/p/pixelcity/source/default/commits), [Report 22, 2009](https://code.google.com/archive/p/pixelcity/issues/22)).

## Versions

| Version | What changed in generation | Source |
| --- | --- | --- |
| First public code, 3 May 2009 | Lots of up to 600 fields for large buildings, streets 20 to 49 fields apart, 600 cars, the seed line switched off (Developer) | [World.cpp, 3 May 2009](https://github.com/skeeto/pixelcity/blob/948502769c3d33f7b212cbdec07a7039d14c066f/World.cpp) |
| 1.0.003 and 1.0.005, 5 May 2009 | First downloads. A fault that tinted all lights yellow is repaired on the same day (Developer) | [Pixel City, downloads](https://code.google.com/archive/p/pixelcity/downloads), [Pixel City, change notes](https://code.google.com/archive/p/pixelcity/source/default/commits) |
| 1.0.010 and 1.0.011, 8 May 2009 | The last downloads. More variety for towers, dimmer and shorter tail lights, pictures that no longer turn black on weak graphics (Developer) | [Pixel City, downloads](https://code.google.com/archive/p/pixelcity/downloads), [Pixel City, change notes](https://code.google.com/archive/p/pixelcity/source/default/commits) |
| Last public code, 9 May 2009 | One picture for sky and clouds, 500 cars, lots of up to 800 fields, the fixed seed (Developer) | [Pixel City, change notes](https://code.google.com/archive/p/pixelcity/source/default/commits), [World.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/World.cpp), [Win.h](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Win.h) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Light windows in stretches along the floor. The pattern shows from near, and in our model it keeps its contrast about 1.7 times as far away | [`TEX-49`](../../specific/textures/README.md#TEX-49), [`TEX-27`](../../specific/textures/README.md#TEX-27) | [Texture.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Texture.cpp), [Bosch patent, 2019](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10380790), [our model](#how-our-numbers-were-made) |
| Change the share of lit windows between groups of floors, too, and give each shared picture a share of its own. Our near viewers hardly noticed it, and from afar it carried as much as the stretches | [`TEX-49`](../../specific/textures/README.md#TEX-49) | [Texture.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Texture.cpp), [our model](#how-our-numbers-were-made) |
| If many buildings share a few pictures, start each at another place, sideways *and* upwards. Against a patient searcher, starts by lot don't help. Planned ones do for a while: five columns far enough apart on each of the nine pictures give 45 walls without a twin (our sum). Beyond that only more painted windows help | [`TEX-21`](../../specific/textures/README.md#TEX-21) | [Building.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Building.cpp), [Bosch patent, 2019](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10380790), [our model](#how-our-numbers-were-made) |
| Take the fixed seed of your tests out before you publish. Then ask for a second city and look whether it's another one | [`TAX-57`](../../general/taxonomy.md#TAX-57). [`SEED-41`](../../general/randomness.md#SEED-41) is near | [World.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/World.cpp), [Report 22, 2009](https://code.google.com/archive/p/pixelcity/issues/22), [Report 35, 2012](https://code.google.com/archive/p/pixelcity/issues/35) |
| If the camera keeps to one part of the city, build that part well and the rest from boxes | [`MESH-31`](../../specific/meshes/README.md#MESH-31). [`CITY-24`](../../specific/cities/README.md#CITY-24) is near | [World.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/World.cpp), [Camera.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Camera.cpp) |
| To get a good mix of a few kinds, count them and take the one that is behind. A lot that suits one kind may break the turn | [`SEED-24`](../../general/randomness.md#SEED-24). [`SEED-14`](../../general/randomness.md#SEED-14) is near | [World.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/World.cpp) |
| If one effect costs far more than the rest, leave it off at the first start, or measure first. Here the glow decided whether people with weak graphics saw a city at all | [`TAX-3`](../../general/taxonomy.md#TAX-3) is near | [Report 32, 2011](https://code.google.com/archive/p/pixelcity/issues/32) |

## Open-source implementations

- `5` [Really Slick Screensavers Port to GLX](https://github.com/torule/rss-glx/blob/2c143df389cae1e07cc737fca3382709802aff4f/README.md) (Tugrul Galatali, since 2002, GPL; Developer of the port): the collection in which Pixel City runs on Linux today.

## How our numbers were made

**The city.** We didn't run Young's program. A program of our own follows steps 1 and 3 to 5, and for the polygons also the shapes, as they stand in [World.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/World.cpp) and [Building.cpp](https://github.com/skeeto/pixelcity/blob/ea90760535dd14b0a55d097d0bbfc5264bd30520/Building.cpp), with other random numbers. 400 cities have 1,444 to 1,681 buildings, on average 1,551: 25 large ones, 409 lower ones in the middle and 1,117 boxes. The search for large lots stops when a counter reaches 50. Each large building raises it twice, and that's why there are 25. A second program in another language gives 1,551, with 9.6 round towers for 9.5. The polygons are averages for the buildings of 100 cities, counted as the program's own counter does it. A second program agrees within 1% for each kind. A box counts five, a strip of walls one for each wall. Signs, lamps and cars are left out.

**Twins.** A picture has 64 × 64 windows and goes on at its edges. Two walls of 20 × 45 windows are twins for the first viewer if picture and starting point are the same. For the others at least 10 columns next to each other and 10 floors must be the same. If only the columns are shifted, 21 of the 64 possible distances leave ten columns in common. That gives the pairs among the 190 pairs of 20 walls, divided by nine pictures. Mirrored patches count as different. For the numbers of pictures we took the pairs as independent, except in the first row, where the exact chance is used. The chance was then checked by lot. A second program paints real pictures with Young's rule, cuts the walls out and compares their windows. It found 7.1 pairs for 6.9.

**The windows.** A stretch that isn't used up at the end of a floor goes on at the start of the next one, as in the code. It's cut off where a band of eight floors ends. "New share every eight floors" draws a half, a third, a third or a quarter. "Own share" does the same once for each picture. For all three together the two shares are multiplied and divided by 35.4%. The walls for the near viewers start at the ground and at a random column. There are 4,000 for each way and size. The limit for each viewer comes from 3,000 shuffled walls with the same number of lit windows (rounded to steps of a 64th of the wall). A value that's equal to the limit counts as reached. "Enough" means right for 95 walls in 100, tested on squares of 4 to 64 windows a side. The viewers know nothing but the wall in front of them.

**The far view.** The blocks begin at a random window and floor of the picture. That matters: if every block of 8 × 8 starts exactly at a band of eight floors, the bands seem to have a contrast of 29 and not of 25. The contrast is the spread within one picture (the squares averaged over 3,000 pictures, then the root), divided by the average share of lit windows. Whole walls are 20 × 45. Single walls of 16 × 16 to 24 × 48 windows give nearly the same contrasts as whole pictures. With brightness as in the code, lit windows from 0.5 to 1 and dark ones up to 0.15, the contrasts shrink by a fifth to a quarter, and the order stays the same.

**Checks.** The contrasts were worked out again without chance, from the odds of the lengths alone. The largest difference is 0.4 points. The near viewers were written again in another language, with 199 shuffles of each single wall. On 16 × 16 windows they gave 96%, 82% and 85% for the stretches. With 20% or 50% of the windows lit the viewer who compares neighbours needs 18 × 18 or 16 × 16.

**What the model leaves out.** It has flat walls seen straight on, no blank strips, no glow and no eye. A dot mixes its windows evenly. "Contrast" is a number for comparing ways to light, not a statement about what people see.
