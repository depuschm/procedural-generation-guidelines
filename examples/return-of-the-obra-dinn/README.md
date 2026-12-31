# Return of the Obra Dinn: what the dots hold on to

Return of the Obra Dinn is a detective game seen through the player's own eyes. A ship drifts into port without its crew, and the player has to find out who was on board and how each of them died. Lucas Pope made it, mostly alone, and released it on 18 October 2018 ([dukope.com](https://dukope.com/), [Pope in PC Gamer, 2019](https://www.pcgamer.com/lucas-pope-on-the-challenge-of-creating-obra-dinns-1-bit-aesthetic/)). The picture has only two colours. Every shade between them is a pattern of dots, which the program lays over a grey picture ([Pope, PlayStation Blog, 2019](https://blog.playstation.com/2019/10/17/return-of-the-obra-dinn-adventures-in-one-bit-out-tomorrow/)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

For a picture that stands still, this is an old and well-solved task. The trouble begins when the camera moves. Do the dots stay on the screen, while the ship slides along behind them? Do they stay on the ship, and grow when the player comes near? Pope chose something between the two, a sphere around the player's head ([Pope, PlayStation Blog, 2019](https://blog.playstation.com/2019/10/17/return-of-the-obra-dinn-adventures-in-one-bit-out-tomorrow/)). A sentence from Pope's development log says what that cost: "It feels a little weird to put 100 hours into something that won't be noticed by its absence" (quoted by [Willison, 2017](https://simonwillison.net/2017/Nov/23/return-of-the-obra-dinn/)).

- **Whatever the dots hold on to, one thing gets worse.** [A table](#what-can-the-dots-hold-on-to) compares five choices.
- **Counting changed pixels misleads.** In a small model of ours, a turning camera changes half of all pixels in every new picture when the dots lie on the sphere, and not one when they lie on the screen. [Look at one spot of the wall instead](#calm-on-the-screen-or-calm-on-the-wall), and the order turns round. A study with 15 people points the same way ([Bénard et al., 2010](https://diglib.eg.org/items/f18a4a93-de2c-49d9-bd3a-263384bb386e)).
- **Bayer's pattern wants to lie exactly on the pixels.** Once it's bent over a sphere or pinned to a wall, [an irregular one is safer](#a-regular-pattern-or-an-irregular-one). The fault isn't that it's regular, but that it's built by halves. Pope went over to irregular dots early, and gave other reasons.
- **Since 2025, dots can stay on things and keep their size.** Rune Skovbo Johansen's method lets [dots come and go](#dots-that-come-and-go) ([Johansen, video, 2025](https://www.youtube.com/watch?v=HPqGaIMVuLs)). The rule behind it was already in a paper on hatching from 2001 ([Praun et al., 2001](https://hhoppe.com/hatching.pdf)).

**Terms.** *Dithering* shows a grey as a mix of black and white pixels. In *ordered dithering*, each pixel gets a *threshold*, a number from a small square table that is repeated over the picture. The pixel turns white if its grey is lighter than that number. A *Bayer pattern* is such a table with a strict order, which gives grids and crosses. A *blue noise* table is irregular, but keeps the dots evenly apart, so there are no clumps ([Peters, 2016](https://momentsingraphics.de/BlueNoise.html)). We call one entry of the table a *cell*.

**A note on evidence.** Pope speaks first-hand in an article of 2019 and in interviews of 2015, 2018 and 2019. The fullest account, a development log on the TIGSource forum, exists and is much quoted. That forum is closed to us, so we haven't read the log, and we haven't looked for copies either. Alan Zucconi and Rune Skovbo Johansen retell parts of it. Rows that rest on them say "retold". Johansen, Kosuke Tanaka of Hi-Fi RUSH and the makers of the Playdate console speak first-hand about their own work. *Our own* marks sums and models of this page. Nothing here comes from the game's files.

Related pages: [Sampling](../../general/sampling.md) explains blue noise and ordered dithering for placing plants. [Horizon Zero Dawn](../horizon-zero-dawn/README.md) uses such patterns to plant a landscape. [Textures](../../specific/textures/README.md) covers pictures that a program computes.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Lucas Pope (company name 3909), for computers on 18 October 2018 and for PlayStation 4 a year later. The port was made by Warp Digital Entertainment (Developer) | [dukope.com](https://dukope.com/), [Pope, PlayStation Blog, 2019](https://blog.playstation.com/2019/10/17/return-of-the-obra-dinn-adventures-in-one-bit-out-tomorrow/) |
| Generates | The dots that stand for every shade, anew for each picture. These are game bits in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers) (the sorting is ours). The ship, the people and the story are made by hand | [Pope, PlayStation Blog, 2019](https://blog.playstation.com/2019/10/17/return-of-the-obra-dinn-adventures-in-one-bit-out-tomorrow/), [Pope in Game Developer, 2018](https://www.gamedeveloper.com/design/for-lucas-pope-i-return-of-the-obra-dinn-i-was-a-bunch-of-appealing-design-problems) |
| When | While the game runs, as the last steps of drawing a picture (Developer; Analysis) | [Pope, PlayStation Blog, 2019](https://blog.playstation.com/2019/10/17/return-of-the-obra-dinn-adventures-in-one-bit-out-tomorrow/), [Zucconi, 2018](https://www.alanzucconi.com/2018/10/24/shader-showcase-saturday-11/) |
| Seed | None named. The pattern depends on the shade and on the direction in which the player looks (our reading) | [Pope, PlayStation Blog, 2019](https://blog.playstation.com/2019/10/17/return-of-the-obra-dinn-adventures-in-one-bit-out-tomorrow/), [Johansen, video, 2025](https://www.youtube.com/watch?v=HPqGaIMVuLs) |
| Approach | Constructive ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes)): one comparison for each pixel, no test of the result | [Zucconi, 2018](https://www.alanzucconi.com/2018/10/24/shader-showcase-saturday-11/) |
| Size of the picture | 800 × 450 pixels, enlarged to the screen. During most of the work it was 640 × 360 (Developer) | [Pope, PlayStation Blog, 2019](https://blog.playstation.com/2019/10/17/return-of-the-obra-dinn-adventures-in-one-bit-out-tomorrow/) |

## Adopted references

- `8` [The void-and-cluster method for dither array generation](https://cv.ulichney.com/papers/1993-void-cluster.pdf) (Robert Ulichney, SPIE 1913, 1993, author's copy; Developer of the method): what is wrong with Bayer's patterns, and how to make an irregular table that can be repeated.
- `7` [Return of the Obra Dinn – Adventures in One Bit, Out Tomorrow](https://blog.playstation.com/2019/10/17/return-of-the-obra-dinn-adventures-in-one-bit-out-tomorrow/) (Lucas Pope, PlayStation Blog, 17 October 2019; Developer): the whole way from the first sketch to the sphere, with pictures. **Start here.**
- `7` [Surface-Stable Fractal Dithering Explained](https://www.youtube.com/watch?v=HPqGaIMVuLs) (Rune Skovbo Johansen, video of 22 minutes, 23 January 2025; Developer of the method): why Pope's sphere was a compromise, and how dots can stay on surfaces.
- `7` [A Dynamic Noise Primitive for Coherent Stylization](https://diglib.eg.org/items/f18a4a93-de2c-49d9-bd3a-263384bb386e) (Pierre Bénard, Ares Lagae, Peter Vangorp, Sylvain Lefebvre, George Drettakis and Joëlle Thollot, 2010; Developer of a method, with a study): names the three wishes that can't all come true, and asks 15 people.
- `7` [Real-Time Hatching](https://hhoppe.com/hatching.pdf) (Emil Praun, Hugues Hoppe, Matthew Webb and Adam Finkelstein, SIGGRAPH 2001; Developer of the method): strokes on surfaces that only ever gain neighbours when the camera comes closer.
- `6` [For Lucas Pope, Return of the Obra Dinn was a bunch of appealing design problems](https://www.gamedeveloper.com/design/for-lucas-pope-i-return-of-the-obra-dinn-i-was-a-bunch-of-appealing-design-problems) (Bryant Francis, Game Developer, 26 November 2018; Developer, interview): why dots in motion hurt, a try that everybody hated, and the sphere in plain words.
- `6` [3D Toon Rendering in 'Hi-Fi RUSH'](https://www.youtube.com/watch?v=gdBACyIOCtc) (Kosuke Tanaka and Takashi Komada, Tango Gameworks, GDC 2024, video; Developer of another game): dots on surfaces for solid things, dots on the screen for glow and fog.
- `6` [Designing for Playdate](https://help.play.date/developer/designing-for-playdate/) (Panic, documentation; Official data): why a scrolling pattern flashes, and three ways to stop it.
- `6` [Surface-Stable Fractal Dither on Playdate](https://aras-p.info/blog/2025/02/09/Surface-Stable-Fractal-Dither-on-Playdate/) (Aras Pranckevičius, 9 February 2025; Analysis): Johansen's method step by step in pictures, and what it costs on a small processor.
- `5` [Lucas Pope and the rise of the 1-bit 'dither-punk' aesthetic](https://www.gamedeveloper.com/design/lucas-pope-and-the-rise-of-the-1-bit-dither-punk-aesthetic) (Game Developer, 30 November 2015; Developer, interview during the work): plain areas, outlines, and why the dots became irregular.
- `5` [Lucas Pope on the challenge of creating Obra Dinn's 1-bit aesthetic](https://www.pcgamer.com/lucas-pope-on-the-challenge-of-creating-obra-dinns-1-bit-aesthetic/) (Steven T. Wright, PC Gamer, 23 January 2019; Developer, interview): the test players who felt ill, and the two output modes.
- `5` [Shader Showcase Saturday #11: Return of the Obra Dinn](https://www.alanzucconi.com/2018/10/24/shader-showcase-saturday-11/) (Alan Zucconi, 24 October 2018; Analysis): a short summary of the log, with two of Pope's own posts and their dates.

## How it works

No source that we could read lists the steps in order. The table puts together what Pope and others say, in the order in which a picture must be made (our reading). It's the state at the release.

The demo builds such a picture in a small garden, and asks the question behind the game's look: when you turn your head, what should the dots hold on to? In step 4 they stay on the screen, in step 5 they are painted on the things, and in step 6 they lie on a ball round the head, as in the game. Step 8 counts which way is the calmest, once for an eye that rests on the screen and once for one that follows the wall:

<div class="demo" data-demo="what-do-the-dots-hold-on-to" data-step="4" data-steps="1-9" markdown>

[Interactive demo: What do the dots hold on to?, steps 1 to 9](../../demos/what-do-the-dots-hold-on-to.html#step=4&steps=1-9)

</div>

| Step | What happens | Evidence | Source |
| --- | --- | --- | --- |
| 1 | **Prepare textures for the program, not for the eye.** Pope painted them knowing "exactly what the shader is going to do to each of the RGB channels". What each channel is for, we found no source that says | Developer | [Pope, Game Maker's Notebook, 2019](https://www.youtube.com/watch?v=quNbkpzhx1E) |
| 2 | **Draw the scene in grey.** The game engine draws the ship with light and shadow, and this grey picture is the input of all that follows | Developer | [Pope, PlayStation Blog, 2019](https://blog.playstation.com/2019/10/17/return-of-the-obra-dinn-adventures-in-one-bit-out-tomorrow/) |
| 3 | **Leave most of it plain.** The lighting is sharp. Most things are fully white or fully black, because that was easier to read in 3D | Developer (2015, 2019) | [Pope in Game Developer, 2015](https://www.gamedeveloper.com/design/lucas-pope-and-the-rise-of-the-1-bit-dither-punk-aesthetic), [Pope in PC Gamer, 2019](https://www.pcgamer.com/lucas-pope-on-the-challenge-of-creating-obra-dinns-1-bit-aesthetic/) |
| 4 | **Draw outlines.** Each shape gets a line, black in front of white and white in front of black. Zucconi says that a filter finds the edges in the finished picture | Developer, Analysis | [Pope in Game Developer, 2018](https://www.gamedeveloper.com/design/for-lucas-pope-i-return-of-the-obra-dinn-i-was-a-bunch-of-appealing-design-problems), [Zucconi, 2018](https://www.alanzucconi.com/2018/10/24/shader-showcase-saturday-11/) |
| 5 | **Look up a threshold for each pixel.** The table of thresholds isn't laid on the screen but on a sphere with the player's head in the middle. So the direction in which a pixel lies, seen from the head, decides which cell it gets (our reading) | Developer, retold | [Pope, PlayStation Blog, 2019](https://blog.playstation.com/2019/10/17/return-of-the-obra-dinn-adventures-in-one-bit-out-tomorrow/), [Johansen, video, 2025](https://www.youtube.com/watch?v=HPqGaIMVuLs) |
| 6 | **Compare.** A pixel lighter than its threshold becomes the light colour, any other the dark one | Analysis | [Zucconi, 2018](https://www.alanzucconi.com/2018/10/24/shader-showcase-saturday-11/) |
| 7 | **Enlarge.** The 800 × 450 pixels are blown up to the screen. "Smooth" also bends the pattern while the camera moves, which Pope compares to motion blur. "Sharp" doesn't, and its picture is smaller | Developer | [Pope, PlayStation Blog, 2019](https://blog.playstation.com/2019/10/17/return-of-the-obra-dinn-adventures-in-one-bit-out-tomorrow/), [Pope in PC Gamer, 2019](https://www.pcgamer.com/lucas-pope-on-the-challenge-of-creating-obra-dinns-1-bit-aesthetic/) |

Step 3 is easy to miss, and Pope calls it the main thing: "Ultimately, the most important part of using dithering was to use it as little as possible" ([Pope, PlayStation Blog, 2019](https://blog.playstation.com/2019/10/17/return-of-the-obra-dinn-adventures-in-one-bit-out-tomorrow/)). The arithmetic agrees. If the dots of two pictures have nothing to do with each other, then a grey with a share *g* of white pixels changes 2 × *g* × (1 − *g*) of them. That is 50% for a middle grey, 18% for a grey with one white pixel in ten, and nothing for plain black (our own sum).

### How the answer was found

| When | What Pope tried | Evidence | Source |
| --- | --- | --- | --- |
| July 2014 | "Blue noise instead of Bayer", in a post with a picture | Developer, shown by Zucconi | [Zucconi, 2018](https://www.alanzucconi.com/2018/10/24/shader-showcase-saturday-11/) |
| November 2015 | 640 × 360 pixels. The surroundings have a pattern with random elements | Developer | [Pope in Game Developer, 2015](https://www.gamedeveloper.com/design/lucas-pope-and-the-rise-of-the-1-bit-dither-punk-aesthetic) |
| "midway through development" | Some test players feel ill when they play at full screen. The game had been planned for a window | Developer, told by the reporter | [Pope in PC Gamer, 2019](https://www.pcgamer.com/lucas-pope-on-the-challenge-of-creating-obra-dinns-1-bit-aesthetic/) |
| Later, no date | A pattern like a woodcut, with lines in place of shades. On the forum "nobody else liked it" | Developer | [Pope in Game Developer, 2018](https://www.gamedeveloper.com/design/for-lucas-pope-i-return-of-the-obra-dinn-i-was-a-bunch-of-appealing-design-problems), [Pope, PlayStation Blog, 2019](https://blog.playstation.com/2019/10/17/return-of-the-obra-dinn-adventures-in-one-bit-out-tomorrow/) |
| No date | The pattern on the surfaces themselves. The dots changed their size with the distance | Retold by Johansen | [Johansen, video, 2025](https://www.youtube.com/watch?v=HPqGaIMVuLs) |
| 23 November 2017 | The sphere: "Reducing 1-bit dot flicker via sphere-mapped dither pattern" | Developer, shown by Zucconi | [Zucconi, 2018](https://www.alanzucconi.com/2018/10/24/shader-showcase-saturday-11/), [Willison, 2017](https://simonwillison.net/2017/Nov/23/return-of-the-obra-dinn/) |
| October 2018 | The sphere, and a "slight resolution increase to 800×450" | Developer | [Pope, PlayStation Blog, 2019](https://blog.playstation.com/2019/10/17/return-of-the-obra-dinn-adventures-in-one-bit-out-tomorrow/) |

The accounts don't quite fit together. In 2019 Pope places the look back at the pictures, and what followed, in 2018. But the post on the sphere is from November 2017 ([Pope, PlayStation Blog, 2019](https://blog.playstation.com/2019/10/17/return-of-the-obra-dinn-adventures-in-one-bit-out-tomorrow/), [Zucconi, 2018](https://www.alanzucconi.com/2018/10/24/shader-showcase-saturday-11/)). In the interview of 2018, Pope had decided not to raise the resolution. In the article of 2019, a small rise was part of the answer ([Pope in Game Developer, 2018](https://www.gamedeveloper.com/design/for-lucas-pope-i-return-of-the-obra-dinn-i-was-a-bunch-of-appealing-design-problems), [Pope, PlayStation Blog, 2019](https://blog.playstation.com/2019/10/17/return-of-the-obra-dinn-adventures-in-one-bit-out-tomorrow/)). And PC Gamer ties the bending of the pattern to the mode "Smooth" alone. Whether "Sharp" uses the sphere as well, we couldn't find out ([Pope in PC Gamer, 2019](https://www.pcgamer.com/lucas-pope-on-the-challenge-of-creating-obra-dinns-1-bit-aesthetic/)).

**How large is a pixel?** In a small window the game always looked good. On a 27-inch screen two feet away, the eye no longer mixed the dots into grey ([Pope, PlayStation Blog, 2019](https://blog.playstation.com/2019/10/17/return-of-the-obra-dinn-adventures-in-one-bit-out-tomorrow/), [Pope in PC Gamer, 2019](https://www.pcgamer.com/lucas-pope-on-the-challenge-of-creating-obra-dinns-1-bit-aesthetic/)). We worked it out from Pope's numbers. At 640 × 360, one pixel is 0.93 mm wide on that screen. At 800 × 450 it's 0.75 mm. On the Macintosh Plus of Pope's childhood, with 512 × 342 pixels on nine inches, it was 0.37 mm (our own sums, from [Pope, PlayStation Blog, 2019](https://blog.playstation.com/2019/10/17/return-of-the-obra-dinn-adventures-in-one-bit-out-tomorrow/)). So the larger picture took a fifth off each pixel, and they stayed twice as large as the ones that the look came from.

## What can the dots hold on to?

Researchers named the conflict long before the game. A pattern should look flat, as if drawn on paper. It should move with the things it covers. And it shouldn't change abruptly from picture to picture. These wishes contradict each other, so that every method is "necessarily a compromise" ([Bénard et al., 2010](https://diglib.eg.org/items/f18a4a93-de2c-49d9-bd3a-263384bb386e)). A pattern that stays on the screen has a name of its own there, the "shower door": you seem to look at the world through a pane of frosted glass ([Praun et al., 2001](https://hhoppe.com/hatching.pdf)).

| The dots hold on to | When the camera turns | When it walks | Size of the dots | Who does it | Source |
| --- | --- | --- | --- | --- | --- |
| Nothing: a new pattern for each picture | They boil | They boil | Even | Programs that blend many pictures over time. There, tables that also spread out evenly in time work better | [Wolfe et al., 2021](https://arxiv.org/abs/2112.09629) |
| The screen | The world slides along behind them | The same | Even | Advised for games on the Playdate. Hi-Fi RUSH, for glow and fog | [Panic, Designing for Playdate](https://help.play.date/developer/designing-for-playdate/), [Tanaka and Komada, GDC 2024](https://www.youtube.com/watch?v=gdBACyIOCtc) |
| A sphere around the head | They go with the world | The world slides | Larger towards the edges (our own sum, [below](#how-large-are-the-dots)) | Obra Dinn | [Pope, PlayStation Blog, 2019](https://blog.playstation.com/2019/10/17/return-of-the-obra-dinn-adventures-in-one-bit-out-tomorrow/), [Johansen, video, 2025](https://www.youtube.com/watch?v=HPqGaIMVuLs) |
| Surfaces, as a fixed pattern | They go with the world | The same | Large nearby, too fine far away | Tried and dropped for Obra Dinn. Hi-Fi RUSH, for solid things | [Johansen, video, 2025](https://www.youtube.com/watch?v=HPqGaIMVuLs), [Tanaka and Komada, GDC 2024](https://www.youtube.com/watch?v=gdBACyIOCtc) |
| Surfaces, but dots come and go | They go with the world | The same | Roughly even. Squeezed on slanting surfaces | Hatching in 2001, Johansen's dots in 2025 | [Praun et al., 2001](https://hhoppe.com/hatching.pdf), [Johansen, video, 2025](https://www.youtube.com/watch?v=HPqGaIMVuLs) |

The idea of moving a flat pattern along with the turning camera isn't new either. Bénard and colleagues describe a method of 2003, by Cunzi and others, that moves one flat texture as a whole, so that it follows the scene as well as it can. They note that it still slides strongly ([Bénard et al., 2010](https://diglib.eg.org/items/f18a4a93-de2c-49d9-bd3a-263384bb386e)). We couldn't open that paper itself. We found no source in which Pope names it.

## Calm on the screen, or calm on the wall?

Pope says that the sphere made the picture "less flickery" ([Pope, PlayStation Blog, 2019](https://blog.playstation.com/2019/10/17/return-of-the-obra-dinn-adventures-in-one-bit-out-tomorrow/)). How much less? No source that we could read gives a number, so we built a small model and counted.

**The model.** The camera looks at a flat, evenly grey wall, four metres away, and 30% of the pixels should be white. The picture has 800 × 450 pixels and a view 90 degrees wide. It's drawn 60 times a second. We count two things. *At the pixel*: how many pixels change their colour from one picture to the next. *At the wall*: how many places on the wall have another colour a twelfth of a second later. The first is what an eye sees that rests on the screen, the second what it sees when it follows the wall. All numbers are per cent.

| The dots hold on to | Turning by 10 degrees a second: at the pixel, at the wall | Stepping sideways at 1.4 m a second | Walking ahead at 1.4 m a second | Source |
| --- | --- | --- | --- | --- |
| Nothing: a new pattern for each picture | 42, 42 | 42, 42 | 42, 42 | our own model, after [Wolfe et al., 2021](https://arxiv.org/abs/2112.09629) |
| The screen | 0, 42 | 0, 41 | 0, 42 | our own model, after [Pope, PlayStation Blog, 2019](https://blog.playstation.com/2019/10/17/return-of-the-obra-dinn-adventures-in-one-bit-out-tomorrow/) |
| A sphere around the head | 51, 17 | 0, 42 | 0, 42 | our own model, after [Pope, PlayStation Blog, 2019](https://blog.playstation.com/2019/10/17/return-of-the-obra-dinn-adventures-in-one-bit-out-tomorrow/) |
| The wall, as a fixed pattern | 46, 20 | 41, 17 | 42, 22 | our own model, after [Johansen, video, 2025](https://www.youtube.com/watch?v=HPqGaIMVuLs) |
| The wall, but dots come and go | 36, 24 | 41, 22 | 43, 26 | our own model, after [Dither3D, Dither3DInclude.cginc](https://github.com/runevision/Dither3D/blob/34fa85832268dc0649aad24b1b4fe07420782724/Assets/Dither3D/Dither3DInclude.cginc) |
| The least that is possible, for each number alone | 0, 0 | 0, 0 | 0, 0 | our own model, after [Pope, PlayStation Blog, 2019](https://blog.playstation.com/2019/10/17/return-of-the-obra-dinn-adventures-in-one-bit-out-tomorrow/) |

- **42 means no connection.** Two patterns that know nothing of each other differ in 2 × 0.3 × 0.7 of all places (our own sum, after [Peters, 2016](https://momentsingraphics.de/BlueNoise.html)).
- **At the pixel, the screen is as calm as anything can be, and the sphere the opposite.** During a turn, the sphere changes even more pixels than a new pattern each time, because next to a dot there's seldom another one. That depends on the speed: it's 6% at 1 degree a second, 18% at 3, and between 41% and 51% from 10 degrees on. On a wall with soft light and shade it's the same: the screen pattern changed 2.0% of the pixels in each picture, the sphere about 55%. And 2.0% is exactly the least that is possible. Each pixel keeps its threshold, so it changes only if the shade itself passes that number (our own model, after [Pope, PlayStation Blog, 2019](https://blog.playstation.com/2019/10/17/return-of-the-obra-dinn-adventures-in-one-bit-out-tomorrow/)).
- **So the number of changed pixels can't be what Pope repaired.** It got worse. What got better is the second number, 17 in place of 42. Our reading: people follow the ship with their eyes, and to such an eye a pattern on the screen flickers without a pause ([Pope, PlayStation Blog, 2019](https://blog.playstation.com/2019/10/17/return-of-the-obra-dinn-adventures-in-one-bit-out-tomorrow/)).
- **What is left at the wall comes from the pixels.** Dots as small as one pixel must jump from one pixel to the next. With dots two pixels wide, the sphere's 17 become 9, and with four pixels 5 (our own model, after [Pope, PlayStation Blog, 2019](https://blog.playstation.com/2019/10/17/return-of-the-obra-dinn-adventures-in-one-bit-out-tomorrow/)).
- **The sphere does nothing for a walking player.** Pope says so, too: it's more comfortable "when you're just standing there looking around" ([Pope in Game Developer, 2018](https://www.gamedeveloper.com/design/for-lucas-pope-i-return-of-the-obra-dinn-i-was-a-bunch-of-appealing-design-problems)). It may be a good bargain all the same. A quick look around, 90 degrees in a second, moves the picture by 10 pixels each time. Walking past a wall four metres away moves it by 2 (our own sums, after [Johansen, video, 2025](https://www.youtube.com/watch?v=HPqGaIMVuLs)).

**Can both be calm at once?** Only in special cases. The documentation of the Playdate, a small console with a black and white screen, shows one. A checkered pattern that scrolls by one pixel swaps every black pixel for a white one. So "always scroll by a multiple of 2 pixels", or use lines that run along with the movement ([Panic, Designing for Playdate](https://help.play.date/developer/designing-for-playdate/)). In other words, move the picture by whole steps of the pattern, and screen and wall agree. We counted it for a Bayer pattern of 8 × 8 cells and a grey of 30%. After a step of one pixel 59% of the pixels differ, after two pixels 9%, after eight none (our own count, after [Panic, Designing for Playdate](https://help.play.date/developer/designing-for-playdate/)). A camera that turns in 3D doesn't move in such steps.

**What do people mind?** Bénard and colleagues had 15 people sort films of the same scene, drawn with six kinds of moving patterns. In a walk through a room, they found that the pattern on the screen changed least, and also that it moved least with the things. It shared the last place for how pleasant it was. The pattern on the surfaces was among those that they found to change most, and they liked it best ([Bénard et al., 2010](https://diglib.eg.org/items/f18a4a93-de2c-49d9-bd3a-263384bb386e), figure 5). That is the same reversal as in our table. The authors conclude that moving together is "probably the most important quality to preserve". Their patterns were coloured hatching, not dots of one pixel, and they weren't looking for headaches.

**Settings.** The table of thresholds has 64 × 64 cells, made by Ulichney's method with a filter of 1.5 pixels, from a start with one cell in ten filled ([Ulichney, 1993](https://cv.ulichney.com/papers/1993-void-cluster.pdf)). A new pattern means the same table, shifted by a random number of cells in both directions. The last row but one uses Bayer's order. A pixel gets the cell in which its middle lies. On the sphere, a cell is as wide and as high as the middle pixel, 0.143 degrees of longitude and of latitude. On the wall it's 1 cm, which is one pixel at four metres. The camera turns from 5 degrees left to 5 degrees right, or moves by 1.4 m in a second, half before and half after the four metres: 61 pictures. For the count at the wall, the place under the middle of each pixel is looked up five pictures earlier, in the pixel where it lay then. The dots that come and go are round, with the area of one pixel. They sit on a square grid whose spacing is a power of two in metres: the widest grid that has room for 0.3 dots in the area of each pixel. Its points are filled in Bayer's order (64 × 64) until there are enough. A pixel's length on the wall is taken in the direction in which it's shortest. The wall with soft light has a shade of 0.5 + 0.3 × sin(2π*x* / 0.6 m) × sin(2π*y* / 0.6 m). Between 1 and 180 degrees a second, and for a view of 60 or 90 degrees, the sphere stayed between 7 and 21 at the wall and the screen between 41 and 52. A second program, written in another language with its own table of thresholds, agrees with every number in the table to within one point. So does a third, written for a last check from this text alone, for all rows but the dots that come and go.

**What the model can't say.** How visible any of this is. It knows no eye, no blur of the display and no outlines. The width of the view and the walking speed are ours, not the game's.

## How large are the dots?

A flat screen shows the edge of a wide view stretched. So a pattern that is even on a sphere can't be even on the screen, and one of equal size on the screen can't stay with the world when the camera turns. Johansen met the same limit: dots "must be larger towards the edge of the screen in order to be stable under camera rotation" ([Dither3D, README](https://github.com/runevision/Dither3D/blob/34fa85832268dc0649aad24b1b4fe07420782724/README.md)). These are the sizes in our model:

| The dots hold on to | Where | Size of one cell in pixels | Source |
| --- | --- | --- | --- |
| The screen | Everywhere | 1 × 1 | our own sum, after [Pope, PlayStation Blog, 2019](https://blog.playstation.com/2019/10/17/return-of-the-obra-dinn-adventures-in-one-bit-out-tomorrow/) |
| The sphere, view 90 degrees wide | Middle; left and right edge; corners | 1 × 1; 2.0 wide and 1.4 high; 3.3 times the area | our own sum, after [Johansen, video, 2025](https://www.youtube.com/watch?v=HPqGaIMVuLs) |
| The sphere, view 60 degrees wide | Left and right edge; corners | 1.3 wide and 1.2 high; 1.7 times the area | our own sum, after [Johansen, video, 2025](https://www.youtube.com/watch?v=HPqGaIMVuLs) |
| A wall in front, fixed pattern | At 1, 2, 4 and 8 metres | 4, 2, 1 and a half | our own sum, after [Johansen, video, 2025](https://www.youtube.com/watch?v=HPqGaIMVuLs) |
| A floor, fixed pattern, eyes at 1.7 m | At 3 and at 10 metres | 1.3 wide and 0.8 high; 0.4 wide and 0.07 high | our own sum, after [Johansen, video, 2025](https://www.youtube.com/watch?v=HPqGaIMVuLs) |
| A floor, dots come and go | At 10 metres | The same width as nearby, but six times as wide as high | our own sum, after [Johansen, video, 2025](https://www.youtube.com/watch?v=HPqGaIMVuLs) |

The sphere's price is modest, a factor of three. The fixed pattern on surfaces has no limit at all, which fits what Johansen retells of Pope's try: dots must have "a consistent scale on the screen in order to be effective" ([Johansen, video, 2025](https://www.youtube.com/watch?v=HPqGaIMVuLs)).

## A regular pattern, or an irregular one?

Pope used both and names a strength of each. Bayer patterns "reproduce a range more accurately", and blue noise feels "more organic" ([Pope, PlayStation Blog, 2019](https://blog.playstation.com/2019/10/17/return-of-the-obra-dinn-adventures-in-one-bit-out-tomorrow/)). In 2015 the surroundings had the irregular kind, and the reason was video. A regular pattern looked worse after compression, because some methods "can accentuate that" ([Pope in Game Developer, 2015](https://www.gamedeveloper.com/design/lucas-pope-and-the-rise-of-the-1-bit-dither-punk-aesthetic)). Zucconi adds from the log that blue noise also survived the scaling of the picture better ([Zucconi, 2018](https://www.alanzucconi.com/2018/10/24/shader-showcase-saturday-11/)). Where the finished game still uses Bayer's order, we found no source by the maker that says. A commenter in a forum writes that some objects have it ([Hacker News, 2024](https://news.ycombinator.com/item?id=42084080)).

**More accurate, yes, but only on the screen.** We cut the model's picture into squares of 16 × 16 pixels and compared the share of white in each with the 30% that it should have. *Off* is the usual error, in points.

| Pattern on | Bayer: off, and squares wrong by more than 10 points | Blue noise: off, and squares wrong by more than 10 points | Source |
| --- | --- | --- | --- |
| The screen | 0.3, none | 0.7, none | our own model, after [Pope, PlayStation Blog, 2019](https://blog.playstation.com/2019/10/17/return-of-the-obra-dinn-adventures-in-one-bit-out-tomorrow/) |
| The sphere | 2.7, 0.1% | 1.7, none | our own model, after [Pope, PlayStation Blog, 2019](https://blog.playstation.com/2019/10/17/return-of-the-obra-dinn-adventures-in-one-bit-out-tomorrow/) |
| A wall at 4 metres | 1.7, none | 0.9, none | our own model, after [Johansen, video, 2025](https://www.youtube.com/watch?v=HPqGaIMVuLs) |
| A wall at 7 metres | 5.9, 7% | 2.7, under 0.1% | our own model, after [Johansen, video, 2025](https://www.youtube.com/watch?v=HPqGaIMVuLs) |
| A wall at 8 metres | 23, 63% | 3.1, under 0.1% | our own model, after [Johansen, video, 2025](https://www.youtube.com/watch?v=HPqGaIMVuLs) |
| A floor seen from 1.7 m | 4.3, 4% | 2.6, none | our own model, after [Johansen, video, 2025](https://www.youtube.com/watch?v=HPqGaIMVuLs) |

At eight metres, two cells of the wall fall on one pixel. So each pixel skips every second cell, and in Bayer's order the cells that are left hold only one quarter of the scale of thresholds. The even grey breaks up into light and dark patches, because the view turns by up to 5 degrees, and other cells are met in each part of the wall. Seen quite straight, the whole wall would get one wrong shade. One square in seven has hardly any white pixel left. The same happens at 16 metres, but not at 12, where each pixel takes every third cell. Blue noise has no such order, and nothing special happens at any of these distances. That is a reason for irregular dots that we haven't found in any source by Pope: **on the screen Bayer is the more exact one, and as soon as the cells no longer sit on the pixels, blue noise is the safer one** (our own model, after [Ulichney, 1993](https://cv.ulichney.com/papers/1993-void-cluster.pdf)). The game's pattern sits on a sphere.

**Is it because the pattern is regular?** No. We first thought so, and the [demo](../../demos/the-wall-that-breaks-up.html) below shows that it's the way in which the table is built. Bayer's order is made by halves: every second column and row holds one quarter of the scale. A table made by thirds has no trouble at 2, 4 or 8 cells to a pixel, and falls apart at 3 and 6. And a rule that is strictly regular but slanted, 13 numbers up for each cell to the right and 5 for each cell down, out of 61, has no bad distance at all. In the model above it's off by 1.1 points at eight metres, and blue noise by 3. Numbers in any order, drawn by lot, are off by 3 as well, so that far away blue noise has lost its advantage (our own counts, after [Wolfe, 2022](https://blog.demofox.org/2022/01/01/interleaved-gradient-noise-a-different-kind-of-low-discrepancy-sequence/), who describes such a slanted rule by Jorge Jimenez). The price is fine stripes, and most such rules must be tried first: in our count between a fifth and two fifths of them have a bad distance somewhere.

<div class="demo" data-demo="the-wall-that-breaks-up" data-step="3" data-steps="2-8" markdown>

[Interactive demo: The grey wall that breaks up into patches, steps 2 to 8](../../demos/the-wall-that-breaks-up.html#step=3&steps=2-8)

</div>

**The video.** We tried the reason that Pope gives, too. We drew the wall with soft light at 640 × 360, doubled it, and sent two seconds of the same slow turn (60 pictures) through a common encoder, x264, at 1.5 megabits a second. *Greyed* is the share of pixels that came out between a quarter and three quarters bright, though all had been black or white.

| Pattern | On the screen: greyed | On the sphere: greyed | Source |
| --- | --- | --- | --- |
| Bayer | 5% | 53% | our own test, after [Pope in Game Developer, 2015](https://www.gamedeveloper.com/design/lucas-pope-and-the-rise-of-the-1-bit-dither-punk-aesthetic) |
| Blue noise | 34% | 49% | our own test, after [Pope in Game Developer, 2015](https://www.gamedeveloper.com/design/lucas-pope-and-the-rise-of-the-1-bit-dither-punk-aesthetic) |

On the screen, the regular pattern came through far better. It did so at a third and at nearly three times the data rate, too, and with the newer encoder VP9 at the same rate. On the sphere the two are close. So we couldn't confirm the reason of 2015. We didn't test YouTube itself, nor the encoders of that year, and our count doesn't say what looks ugly, which is what Pope speaks about ([Pope in Game Developer, 2015](https://www.gamedeveloper.com/design/lucas-pope-and-the-rise-of-the-1-bit-dither-punk-aesthetic)).

**Settings.** For the squares: eleven pictures between 5 degrees left and right, 1 degree apart and each 0.3 degrees further to the right. For the floor, only the 13 rows of squares below the horizon. A second program found the same numbers to within 0.4 points. A third did so as well, but had 60% in place of 63 at eight metres. Its form of Bayer's order was another one, and at 30% grey one of the four quarters is off by just 10 points, so that a hair decides. For the video: 30 pictures a second, ffmpeg 6.1, "medium", counted from the 16th picture on, and each pixel averaged over its doubled copy. A second program with its own table of blue noise gave 6% and 32% on the screen, and 53% and 44% on the sphere.

## Dots that come and go

Johansen liked Obra Dinn's look and wondered whether dots could stay in place for a walking player as well. The result came out in January 2025 with public code ([Johansen, runevision.com](https://runevision.com/tech/dither3d/), [Johansen, video, 2025](https://www.youtube.com/watch?v=HPqGaIMVuLs)).

| Step | What happens | Evidence | Source |
| --- | --- | --- | --- |
| 1 | **Pin the pattern to the surface,** with the same coordinates that place a texture on it | Developer | [Johansen, video, 2025](https://www.youtube.com/watch?v=HPqGaIMVuLs) |
| 2 | **Measure the size.** For each pixel, the program works out how fast these coordinates change on the screen. On a slanting surface that differs with the direction. The code takes the direction in which the pattern is stretched most | Developer (source code) | [Dither3D, Dither3DInclude.cginc](https://github.com/runevision/Dither3D/blob/34fa85832268dc0649aad24b1b4fe07420782724/Assets/Dither3D/Dither3DInclude.cginc) |
| 3 | **Halve or double.** This rate is rounded down to a power of two, and the pattern is scaled by it. On the screen its size now varies by a factor of two at most | Developer | [Johansen, video, 2025](https://www.youtube.com/watch?v=HPqGaIMVuLs) |
| 4 | **Add dots one by one.** The rest of the rounding picks one of a stack of ready-made layers. Each layer has one dot more than the one before | Developer | [Johansen, video, 2025](https://www.youtube.com/watch?v=HPqGaIMVuLs) |
| 5 | **Close the circle.** The dots come in Bayer's order. In it, the first quarter of the dots forms the same pattern at twice the size. So the last layer of one size is the first layer of the next, and one can zoom in for ever | Developer | [Johansen, video, 2025](https://www.youtube.com/watch?v=HPqGaIMVuLs) |
| 6 | **Make it lighter or darker** by more or fewer dots of one size. Larger dots, as in a newspaper, are a setting | Developer | [Johansen, video, 2025](https://www.youtube.com/watch?v=HPqGaIMVuLs), [Dither3D, README](https://github.com/runevision/Dither3D/blob/34fa85832268dc0649aad24b1b4fe07420782724/README.md) |

Johansen states two rules for a pattern that is stable on surfaces. A dot sticks to its surface. And when the pattern grows on the screen, "additional dots may be added", "but no dots may be removed". The second one is "in particular what is new" ([Dither3D, README](https://github.com/runevision/Dither3D/blob/34fa85832268dc0649aad24b1b4fe07420782724/README.md)).

As a wish, it's older. Praun and colleagues drew hatching on surfaces in 2001, from a stack of finished pictures for near and far. They demanded that all strokes of a coarser picture appear in the same place in every finer one. Their reason was an earlier method whose levels had been made one by one: its strokes seemed to swim when the camera came closer ([Praun et al., 2001](https://hhoppe.com/hatching.pdf)). What Johansen adds, in our reading, is a pattern that contains itself, so it needs no finest picture at which the stack ends. Johansen's pages that we could read don't mention the older paper.

**What it doesn't solve,** by Johansen's own account:

- On surfaces seen at a shallow angle, the dots clump together into lines ([Johansen, video, 2025](https://www.youtube.com/watch?v=HPqGaIMVuLs)).
- It needs a pattern whose quarters repeat the whole. Bayer's has that. For blue noise Johansen knew of none, and hopes that others will build one ([Dither3D, README](https://github.com/runevision/Dither3D/blob/34fa85832268dc0649aad24b1b4fe07420782724/README.md)).
- Under a turning camera, dots at the edge would have to be larger. There's an option for it. The code says that it "doesn't entirely work" yet, but helps ([Dither3D, Dither3DInclude.cginc](https://github.com/runevision/Dither3D/blob/34fa85832268dc0649aad24b1b4fe07420782724/Assets/Dither3D/Dither3DInclude.cginc)).

It also costs more. On the Playdate, which has no graphics chip, a first version took 830 milliseconds for one picture and a much simplified one 45. Pranckevičius calls it "not really practical" there, and advises patterns fixed to the screen ([Pranckevičius, 2025](https://aras-p.info/blog/2025/02/09/Surface-Stable-Fractal-Dither-on-Playdate/)).

Would Obra Dinn have been better with it? "Not really", says Johansen, who wouldn't change anything about the game's look and doesn't plan to use the method in games of their own ([Johansen, video, 2025](https://www.youtube.com/watch?v=HPqGaIMVuLs)).

## How other makers decided

- **By what the dots belong to.** Hi-Fi RUSH fills shadows with lines and light with dots. On solid things they should look "printed on the surface and not attached to the front of the camera". So the pattern takes its place from the world and is laid flat on whichever of three planes fits the surface best. Mixing the three was tried and left out. Glow and fog have no surface, and get their dots on the screen ([Tanaka and Komada, GDC 2024](https://www.youtube.com/watch?v=gdBACyIOCtc)).
- **By a look at the running game.** The makers of Kill Knight liked dithering in their sketches. In play it was "noisy and hard to read", and took away clarity in place of adding to the old look ([Kill Knight's makers in Unity blog, 2025](https://unity.com/blog/how-playside-studios-built-kill-knight-visual-identity)).
- **By a mix.** A developer in a forum lays the dots on nearby surfaces at a size that depends on the distance, and uses the directions of a sphere for what is far away. The pattern is drawn anew at certain distances, which is "not very loud in practice" ([Hacker News, 2024](https://news.ycombinator.com/item?id=42084080)).

**For some players it isn't solved.** In the same thread two people write that Obra Dinn made them motion sick. One of them has played such games since Wolfenstein 3D and knows it from no other ([Hacker News, 2024](https://news.ycombinator.com/item?id=42084080)). Two voices are no measurement.

**What the sources don't say.** How the sphere is divided into cells, whose directions are never even, and how large a cell is. How the two output modes work in detail. Which things have Bayer's order and which blue noise. How many test players felt ill, and whether anybody tested the sphere with players. The maker's support site has a page called Getting Motion Sickness, but it checks its visitors, and we didn't get in. The log may answer some of this.

## Versions

| Version | What changed in the picture | Source |
| --- | --- | --- |
| Demos of 2014 to 2016 | 640 × 360 pixels. First Bayer's pattern, then blue noise from July 2014. No sphere yet (our reading of the dates) | [Pope, PlayStation Blog, 2019](https://blog.playstation.com/2019/10/17/return-of-the-obra-dinn-adventures-in-one-bit-out-tomorrow/), [Zucconi, 2018](https://www.alanzucconi.com/2018/10/24/shader-showcase-saturday-11/), [dukope.com](https://dukope.com/) |
| Release, 18 October 2018 | 800 × 450 pixels, the sphere, "Smooth" and "Sharp" | [Pope, PlayStation Blog, 2019](https://blog.playstation.com/2019/10/17/return-of-the-obra-dinn-adventures-in-one-bit-out-tomorrow/), [Pope in PC Gamer, 2019](https://www.pcgamer.com/lucas-pope-on-the-challenge-of-creating-obra-dinns-1-bit-aesthetic/) |
| 1.2.120, September 2022 | A newer version of the engine Unity. The notes name no change to the dots | [Steam, version 1.2.120, 2022](https://store.steampowered.com/news/app/653530/view/3425573192162641739) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Decide what a pattern rests on by what moves most. If players mostly look around, a sphere around the head is enough. For solid things that they walk up to, use the surface. For glow and fog, use the screen | [`TEX-47`](../../specific/textures/README.md#TEX-47) | [Pope in Game Developer, 2018](https://www.gamedeveloper.com/design/for-lucas-pope-i-return-of-the-obra-dinn-i-was-a-bunch-of-appealing-design-problems), [Tanaka and Komada, GDC 2024](https://www.youtube.com/watch?v=gdBACyIOCtc), [Johansen, video, 2025](https://www.youtube.com/watch?v=HPqGaIMVuLs) |
| Don't judge a moving pattern by how many pixels change. Follow one spot of the wall and count there. The pattern that changed least shared the last place for pleasantness in a study | [`TEX-46`](../../specific/textures/README.md#TEX-46) | [Bénard et al., 2010](https://diglib.eg.org/items/f18a4a93-de2c-49d9-bd3a-263384bb386e) |
| If a pattern has to keep its size while things come nearer, let it gain elements and never lose any | [`TEX-45`](../../specific/textures/README.md#TEX-45) | [Praun et al., 2001](https://hhoppe.com/hatching.pdf), [Dither3D, README](https://github.com/runevision/Dither3D/blob/34fa85832268dc0649aad24b1b4fe07420782724/README.md) |
| Use a table of thresholds that is built by halves only where its cells sit exactly on the pixels. Where the pattern is bent, scaled or pinned to things, take a large table of blue noise or a slanted rule, and look at all distances | [`TEX-44`](../../specific/textures/README.md#TEX-44); for the wrong scale see [`TEX-7`](../../specific/textures/README.md#TEX-7) | [Ulichney, 1993](https://cv.ulichney.com/papers/1993-void-cluster.pdf), [Zucconi, 2018](https://www.alanzucconi.com/2018/10/24/shader-showcase-saturday-11/) |
| Use the pattern as little as you can. Plain areas and outlines carry the picture, and plain areas never flicker | [`TEX-43`](../../specific/textures/README.md#TEX-43) | [Pope, PlayStation Blog, 2019](https://blog.playstation.com/2019/10/17/return-of-the-obra-dinn-adventures-in-one-bit-out-tomorrow/), [Pope in Game Developer, 2015](https://www.gamedeveloper.com/design/lucas-pope-and-the-rise-of-the-1-bit-dither-punk-aesthetic), [Kill Knight's makers in Unity blog, 2025](https://unity.com/blog/how-playside-studios-built-kill-knight-visual-identity) |
| Judge the look at the size, the distance and the length of play that players will have, and do it early. Pope saw the trouble at the start, put it off for years, and met it again at full size when most of the game was built | [`TEX-20`](../../specific/textures/README.md#TEX-20) | [Pope, PlayStation Blog, 2019](https://blog.playstation.com/2019/10/17/return-of-the-obra-dinn-adventures-in-one-bit-out-tomorrow/), [Pope in Game Developer, 2018](https://www.gamedeveloper.com/design/for-lucas-pope-i-return-of-the-obra-dinn-i-was-a-bunch-of-appealing-design-problems) |
| A fine pattern that scrolls by one pixel can flash like a lamp. Move it in whole steps, or lay it on after the movement | [`BUL-18`](../../specific/bullet-patterns/README.md#BUL-18) | [Panic, Designing for Playdate](https://help.play.date/developer/designing-for-playdate/) |

## Open-source implementations

- `6` [Dither3D](https://github.com/runevision/Dither3D/blob/34fa85832268dc0649aad24b1b4fe07420782724/README.md) (Rune Skovbo Johansen, Mozilla Public License 2.0, for Unity; read at the commit of 9 February 2025): the shader with long comments, the maker of the layers, and an example project. The README holds the two rules and the open question on blue noise.

## Tutorials and further reading

- `6` [Free blue noise textures](https://momentsingraphics.de/BlueNoise.html) (Christoph Peters, 2016; Analysis): what blue noise is, with pictures beside white noise and Bayer's pattern, and tables to download.
