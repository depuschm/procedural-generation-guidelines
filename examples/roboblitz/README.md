# RoboBlitz: textures stored as steps, to fit a game into 50 MB

RoboBlitz is an action game with physics puzzles. An orange robot called Blitz has to get an old space cannon to work again, in 19 levels ([Mitchell, review, 2006](https://www.engadget.com/2006-12-26-x360f-review-roboblitz.html), [Steam, RoboBlitz](https://store.steampowered.com/app/4300/)). Naked Sky Entertainment, a studio of about twelve people, made it with Unreal Engine 3 in eleven months. It came out for PC in November 2006 and for the Xbox 360 in December ([Naked Sky, postmortem, 2007](https://www.gamedeveloper.com/design/postmortem-naked-sky-entertainment-s-i-roboblitz-i-)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

On the Xbox 360 it was sold as a download, and at the time such a game was allowed at most 50 MB ([Microsoft, 4 March 2007](https://news.microsoft.com/source/2007/03/04/microsoft-announces-512mb-memory-unit-for-xbox-360-and-increased-xbox-live-arcade-game-size-limit/)). By the toolmaker's figures, the textures of the first level alone would have taken 80 MB as ordinary compressed pictures ([toolmaker's text, quoted in a blog, 2006](https://tlundmark.blogspot.com/2006/12/allegorithmic-profx-procedural.html)). So the studio didn't ship most of them. It shipped the steps for making them, and the console carried out these steps while a level loaded ([Naked Sky, postmortem, 2007](https://www.gamedeveloper.com/design/postmortem-naked-sky-entertainment-s-i-roboblitz-i-)). The finished game measured 49.32 MB ([Naked Sky, postmortem, 2007](https://www.gamedeveloper.com/design/postmortem-naked-sky-entertainment-s-i-roboblitz-i-)).

This page asks what such a texture looks like, what the trade cost, and why the idea didn't become normal although its tool did.

- **The makers say 80%, the seller says 95%.** The share of generated textures depends on who counts, and so does the saving. The figures run from 20 times to 1,110 times smaller ([below](#what-each-number-counts)).
- **Loading took longer.** The studio's chief technology officer said nine years later that the levels "would have loaded a lot faster" without the limit. The seller had promised the opposite. Both can be right, for different drives ([below](#what-it-cost-while-loading)).
- **Good packing alone wouldn't have saved them.** In a test of ours, ordinary pictures shrink to a fifth or a quarter at a common quality. That would still have been about 100 MB ([below](#would-ordinary-pictures-have-fitted)).
- **Artists didn't want to work like this.** The toolmaker's founder says that 99 of 100 answered "Umm, no thanks" ([below](#what-it-cost-the-artists)).
- **The limit fell after 88 days.** Since then most of what we read treats the steps as a tool for the studio, and the picture as what gets shipped. Where a small limit came back, on phones, the method came back too ([below](#why-the-pictures-came-back)).

**Terms.** A *material* is everything that gives a surface its look. Here it's usually three pictures, called *maps*: colour, shine, and a *normal map*, which holds the direction in which each point faces. *DXT* is a family of packed picture formats that graphics cards read directly. It takes half a byte or one byte for each pixel, whatever the picture shows. *Smaller copies* of a texture, each half as wide as the one before, are used for things far away (mipmaps). A *graph* is a set of steps in which each may use the results of earlier ones. MB means a million bytes in our own sums.

**A note on evidence.** Four kinds of people speak here. Naked Sky speaks first-hand about its game ([Naked Sky, postmortem, 2007](https://www.gamedeveloper.com/design/postmortem-naked-sky-entertainment-s-i-roboblitz-i-), [Glazer in Griliopoulos, 2015](https://www.pcgamer.com/generation-proc/2/)). It also praised the tool in the seller's announcement ([press release, March 2006](https://hexus.net/gaming/items/xbox-360/4818-roboblitz-set-first-360-game-use-unreal-engine-3/)). Allegorithmic, a French company, sold the tool, ProFX. Rows with "Developer (toolmaker)" are its word. Its founder Sébastien Deguy gave interviews in 2006, 2007 and 2009, and his colleague Alexis Khouri told the story in 2016, ten years after the game ([Deguy, interview, 2006](https://www.gamedeveloper.com/game-platforms/q-a-allegorithmic-s-dr-sebastien-deguy-on-profx-procedural-texturing), [Deguy, interview, 2007](https://www.gamedeveloper.com/game-platforms/q-a-allegorithmic-s-sebastien-deguy-talks-profx), [Deguy in MCV, 2009](https://mcvuk.com/development-news/key-release-substance-air/), [Khouri, 80 Level, 2016](https://80.lv/articles/allegorithmic-how-past-shapes-the-future)). Their numbers on size and speed are claims. We found nobody who measured them. Gameloft, a second studio, tells what happened when it did the same for phones, in the seller's magazine ([Krasikov, Gameloft, 2020](https://magazine.substance3d.com/reducing-mobile-game-size-through-texture-when-gameloft-met-substance/)). A few players and reviewers tell what they saw. *Our own* marks sums and tests of this page. Nothing here comes from the game's files.

Related pages: [.kkrieger](../kkrieger/README.md) puts a whole game into 96 KB with the same idea, and shows from public code how the steps are stored. [Unreal](../unreal/README.md) works out fire and water anew for every picture. [Material Maker](../material-maker/README.md) is a free tool of the same kind. The page on [textures](../../specific/textures/README.md) explains the techniques.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Naked Sky Entertainment. PC on 7 November 2006, Xbox 360 on 6 December 2006 (Developer, store page) | [Naked Sky, postmortem, 2007](https://www.gamedeveloper.com/design/postmortem-naked-sky-entertainment-s-i-roboblitz-i-), [Steam, RoboBlitz](https://store.steampowered.com/app/4300/), [Mu, Thibault and Glazer, interview, 2006](https://www.gamedeveloper.com/game-platforms/road-to-the-igf-i-roboblitz-i-s-naked-sky-talk-physical-action) |
| Generates | [Textures](../../specific/textures/README.md): most of what covers the levels ([game bits](../../general/taxonomy.md#what-is-generated-the-six-layers)). The animation also comes from physics, and sounds are varied while the game runs. The levels are made by hand (Developer) | [Naked Sky, postmortem, 2007](https://www.gamedeveloper.com/design/postmortem-naked-sky-entertainment-s-i-roboblitz-i-), [Glazer in Griliopoulos, 2015](https://www.pcgamer.com/generation-proc/2/) |
| When | While a level loads (Developer). On PC a player of the demo waited before the start instead (Observed) | [Naked Sky, postmortem, 2007](https://www.gamedeveloper.com/design/postmortem-naked-sky-entertainment-s-i-roboblitz-i-), [Bieeanda, comment on Slashdot, 2006](https://games.slashdot.org/story/06/11/10/1638220/procedural-textures-the-future-of-games) |
| Seed | We found no mention of one. Everybody gets the same textures. The numbers in the steps are the artists' choice (our reading) | [Deguy, interview, 2007](https://www.gamedeveloper.com/game-platforms/q-a-allegorithmic-s-sebastien-deguy-talks-profx) |
| Approach | Constructive: a fixed list of steps is carried out once, and nothing tests the result ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes); our reading) | [Deguy, interview, 2007](https://www.gamedeveloper.com/game-platforms/q-a-allegorithmic-s-sebastien-deguy-talks-profx) |
| Tool | ProFX, with the drawing program MaPZone, by Allegorithmic. It was an alpha version. The later products are called Substance and belong to Adobe today (Developer (toolmaker), Official data) | [Deguy, interview, 2007](https://www.gamedeveloper.com/game-platforms/q-a-allegorithmic-s-sebastien-deguy-talks-profx), [Khouri, 80 Level, 2016](https://80.lv/articles/allegorithmic-how-past-shapes-the-future), [Adobe, Unreal Engine plugin, 2026](https://experienceleague.adobe.com/en/docs/substance-3d/ecosystem/game-engines/unreal-engine/unreal-engine-5/plugin-settings-ue5) |
| Size | 49.32 MB for the Xbox 360 (Developer). The PC version asks for 400 MB of disk space (store page) | [Naked Sky, postmortem, 2007](https://www.gamedeveloper.com/design/postmortem-naked-sky-entertainment-s-i-roboblitz-i-), [Steam, RoboBlitz](https://store.steampowered.com/app/4300/) |

## Adopted references

- `7` [Postmortem: Naked Sky Entertainment's RoboBlitz](https://www.gamedeveloper.com/design/postmortem-naked-sky-entertainment-s-i-roboblitz-i-) (Naked Sky Entertainment, Gamasutra, now Game Developer, 17 January 2007; Developer): how the size was reached, which risks paid off, and what went wrong. **Start here.**
- `6` [Q&A: Allegorithmic's Sebastien Deguy Talks ProFX](https://www.gamedeveloper.com/game-platforms/q-a-allegorithmic-s-sebastien-deguy-talks-profx) (Patrick Murphy, Gamasutra, 21 November 2007; Developer (toolmaker), interview): the best account of how the tool works, from the drawing program to the finished pictures.
- `6` [Allegorithmic: How Past Shapes The Future](https://80.lv/articles/allegorithmic-how-past-shapes-the-future) (Alexis Khouri, 80 Level, 16 November 2016; Developer (toolmaker), looking back): why the first tool failed with artists, and what sold instead.
- `6` [Reducing Mobile Game Size Through Texture: When Gameloft met Substance](https://magazine.substance3d.com/reducing-mobile-game-size-through-texture-when-gameloft-met-substance/) (Nikita Krasikov, Gameloft, 26 August 2020, in the toolmaker's magazine; Developer): the same method in phone games under 30 MB, with the working time.
- `6` [Generation Proc](https://www.pcgamer.com/generation-proc/2/), page 2 (Daniel Griliopoulos, Maximum PC, on PC Gamer, 27 November 2015; Developer, quoted): Joshua Glazer of Naked Sky on loading and on what was not generated.
- `6` [Opinion: RAM Fill Time](https://www.gamedeveloper.com/programming/opinion-ram-fill-time) (Drew Thaler, Sony, September 2011; Analysis): how fast the drives of the Xbox 360 and PlayStation 3 read, and how to estimate a loading time.
- `6` [Editing, optimizing, and rendering procedural textures, US 2013/0187940 A1](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/20130187940) (Cyrille Damez and Christophe Soum, Allegorithmic, first filed in July 2010, a scan; Developer (toolmaker): patent application): what a program does with the graph before the game gets it. It describes the later engine.
- `6` [Procedural Materials: Memory Usage and Caching Behaviour](https://docs.unity3d.com/2017.3/Documentation/Manual/ProceduralMaterials-Caching.html) (Unity manual, 2017.3; Official data): the choices between steps, pictures, and pictures kept on the player's disk.
- `5` [Generating procedural images with a cache, US 2013/0181994 A1](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/20130181994) (Christophe Soum, Allegorithmic, first filed in July 2010, a scan; Developer (toolmaker): patent application): which results in between to keep when memory is short.
- `5` [Key Release: Substance Air](https://mcvuk.com/development-news/key-release-substance-air/) (Ed Fear, MCV/Develop, 2 June 2009; press, with quotations of Deguy): why ProFX had few customers.
- `5` [Q&A: Allegorithmic's Dr Sebastien Deguy on ProFX Procedural Texturing](https://www.gamedeveloper.com/game-platforms/q-a-allegorithmic-s-dr-sebastien-deguy-on-profx-procedural-texturing) (Alistair Wallis, Gamasutra, 3 November 2006; Developer (toolmaker), interview): the claims at the time of the game's release.
- `5` [Microsoft Announces 512MB Memory Unit](https://news.microsoft.com/source/2007/03/04/microsoft-announces-512mb-memory-unit-for-xbox-360-and-increased-xbox-live-arcade-game-size-limit/) (Microsoft, 4 March 2007; Official): the end of the 50 MB limit.
- `5` [Plugin Settings - UE5](https://experienceleague.adobe.com/en/docs/substance-3d/ecosystem/game-engines/unreal-engine/unreal-engine-5/plugin-settings-ue5) (Adobe, 2026; Official data): the choices that are left today.
- `4` [RoboBlitz set to be first 360 game to use Unreal Engine 3](https://hexus.net/gaming/items/xbox-360/4818-roboblitz-set-first-360-game-use-unreal-engine-3/) (press release of both companies on HEXUS, 6 March 2006): the promise, eight months before the release.
- `4` [Game Changers: Allegorithmic](https://mcvuk.com/development-news/game-changers-allegorithmic/) (MCV/Develop, 26 August 2010; sponsored article): why studios asked for a tool that packs the pictures they had.
- `3` [Allegorithmic: ProFX - Procedural Textures](https://tlundmark.blogspot.com/2006/12/allegorithmic-profx-procedural.html) (blog Through the Looking Glass, 5 December 2006): it quotes a text by the toolmaker with numbers for the first level. We couldn't open the original.

## How it works

The steps follow Deguy's account of November 2007 ([Deguy, interview, 2007](https://www.gamedeveloper.com/game-platforms/q-a-allegorithmic-s-sebastien-deguy-talks-profx)). He describes the product a year after the game. RoboBlitz was made with an earlier, unfinished version. Where the studio speaks for itself, the row says so.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Draw with steps.** In MaPZone an artist starts from patterns that a formula makes, such as noise. They filter them, mix them, filter again, and so arrive at the colour, the shine, the normal map and others. If step three was wrong, they change step three, and the later steps follow | [Node graph](../../specific/textures/README.md#techniques) | Developer (toolmaker) | [Deguy, interview, 2007](https://www.gamedeveloper.com/game-platforms/q-a-allegorithmic-s-sebastien-deguy-talks-profx), [Bye, Ten Ton Hammer, 2007](https://www.tentonhammer.com/articles/compressing-massive-worlds-a-look-at-the-allegorithmic-middleware) |
| 2 | **Save the settings, not the picture.** The file holds only "parameter values" and weighs a few bytes, says Deguy. The announcement of 2006 speaks of 1 KB for each material | [The recipe instead of the result](../../specific/textures/README.md#graphs-seeds-and-size) | Developer (toolmaker) | [Deguy, interview, 2007](https://www.gamedeveloper.com/game-platforms/q-a-allegorithmic-s-sebastien-deguy-talks-profx), [press release, March 2006](https://hexus.net/gaming/items/xbox-360/4818-roboblitz-set-first-360-game-use-unreal-engine-3/) |
| 3 | **Join the files of a level.** A program called the cooker takes the graphs of all textures of a level, cleans them up, and makes one big graph. In it, no noise and no filter is worked out twice. Deguy says that the result weighs a few kilobytes. For the first level of RoboBlitz, the text of 2006 says 280 KB | [Shared results are computed once](../../general/density-functions.md#DENS-4) | Developer (toolmaker) | [Deguy, interview, 2007](https://www.gamedeveloper.com/game-platforms/q-a-allegorithmic-s-sebastien-deguy-talks-profx), [toolmaker's text, quoted in a blog, 2006](https://tlundmark.blogspot.com/2006/12/allegorithmic-profx-procedural.html) |
| 4 | **Pack the game.** The joined file goes into the package, together with the pictures that stay pictures, the models, the sound and the program | | Developer, Developer (toolmaker) | [Naked Sky, postmortem, 2007](https://www.gamedeveloper.com/design/postmortem-naked-sky-entertainment-s-i-roboblitz-i-), [Deguy, interview, 2007](https://www.gamedeveloper.com/game-platforms/q-a-allegorithmic-s-sebastien-deguy-talks-profx) |
| 5 | **Carry out the steps when a level loads.** This makes "80 percent of the textures for each level". By the toolmaker's text, the first level has 73 materials with about 200 maps, and that is 80 MB as DXT | [Generation at loading time](../../general/taxonomy.md#TAX-3) | Developer, Developer (toolmaker) | [Naked Sky, postmortem, 2007](https://www.gamedeveloper.com/design/postmortem-naked-sky-entertainment-s-i-roboblitz-i-), [toolmaker's text, quoted in a blog, 2006](https://tlundmark.blogspot.com/2006/12/allegorithmic-profx-procedural.html) |
| 6 | **Use them like any others.** The finished pictures go to the engine "in a traditional way". From here on they cost as much memory as stored ones, and no extra time in each frame (the second half is our conclusion) | | Developer (toolmaker) | [Deguy, interview, 2007](https://www.gamedeveloper.com/game-platforms/q-a-allegorithmic-s-sebastien-deguy-talks-profx) |

### What a texture looks like as steps

Deguy compared it with a line of text. A thousand ones in a row take a thousand bytes. The sentence "write a thousand 1" takes 18 ([Deguy, interview, 2006](https://www.gamedeveloper.com/game-platforms/q-a-allegorithmic-s-dr-sebastien-deguy-on-profx-procedural-texturing)). A row of bricks isn't so different: a step says how many bricks there are in each direction, how wide the gap is, and how round the edge. Another adds noise. A third picks a colour for each height.

One kind of step shows well why so few numbers are enough. The tool was based on the FX-Map, a patented idea that the company brought out in 2003 ([Bye, Ten Ton Hammer, 2007](https://www.tentonhammer.com/articles/compressing-massive-worlds-a-look-at-the-allegorithmic-middleware)). In today's manual, one node of an FX-Map cuts its picture into four quarters, and the next node cuts each of these again. Four such nodes in a row do the work of 256 ([Adobe, FXMaps, 2026](https://experienceleague.adobe.com/en/docs/substance-3d-designer/using/substance-function-graphs/fx-maps/fxmaps)).

The patent application of 2010 describes how such a graph is made ready for a game. Steps that lead nowhere are removed. Two turns in a row become one. Then the graph becomes a plain list, in an order that needs little memory while it runs ([patent application, 2010, editing](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/20130187940)). A second application of the same month deals with the results in between. They are kept as long as they fit. If memory runs short, the one that is large, quick to make again and not needed soon has to go ([patent application, 2010, cache](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/20130181994)). Whether the version of 2006 did all this isn't said.

The demo tells it with blankets that a pigeon has to carry to a mountain hut. A finished one weighs 8,192 bytes, its knitting pattern 11. Change one byte of the pattern, and most stitches change with it. The blankets, their patterns and all weights are the demo's own; real recipes are longer.

<div class="demo" data-demo="forty-blankets-by-pigeon" data-step="1" data-steps="1-4" markdown>

[Interactive demo: forty blankets by pigeon, steps 1 to 4](../../demos/forty-blankets-by-pigeon.html#step=1&steps=1-4)

</div>

### What stayed a picture

"We procedurally generated the textures for everything except Blitz (the hero) and the baddies", says Joshua Glazer, the studio's chief technology officer. "Pretty much every single square inch of the levels" and "most of the props" were made from steps ([Glazer in Griliopoulos, 2015](https://www.pcgamer.com/generation-proc/2/)). He gives no reason for the exception. Deguy names a general one. Some work of artists can't be stored as steps, and "it won't ever totally replace bitmap textures" ([Deguy, interview, 2006](https://www.gamedeveloper.com/game-platforms/q-a-allegorithmic-s-dr-sebastien-deguy-on-profx-procedural-texturing)). His company's own patent application of 2010 is more severe. Procedural textures "cannot be easily created and manipulated by graphics designers, and their use remains restricted to a small number of specific types of material" ([patent application, 2010, editing](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/20130187940)). It says so to praise the new invention.

A station of metal, plates and pipes suits steps like these. One reviewer found the textures clean, and the setting "a little bland and devoid of any organic elements" ([Mitchell, review, 2006](https://www.engadget.com/2006-12-26-x360f-review-roboblitz.html)). Whether the tool led to the setting or the setting to the tool, nobody says.

## What each number counts

| Number | Who says it, and when | What it counts | Source |
| --- | --- | --- | --- |
| Below 1/20 | Glazer, March 2006, in the press release | "Our footprint", when the library of textures was replaced. It isn't said if that means the textures or the whole game | [press release, March 2006](https://hexus.net/gaming/items/xbox-360/4818-roboblitz-set-first-360-game-use-unreal-engine-3/) |
| Almost 80% | Glazer, August 2006, as reported by Gamasutra | Textures made "on-the-fly" | [Glazer in Cifaldi, August 2006](https://www.gamedeveloper.com/game-platforms/gamefest-naked-sky-talks-i-roboblitz-i-for-xbla) |
| About 95% | Deguy, November 2006 | "The textures of the game" | [Deguy, interview, 2006](https://www.gamedeveloper.com/game-platforms/q-a-allegorithmic-s-dr-sebastien-deguy-on-profx-procedural-texturing) |
| 80% | Naked Sky, January 2007 | "The textures for each level", made at loading time | [Naked Sky, postmortem, 2007](https://www.gamedeveloper.com/design/postmortem-naked-sky-entertainment-s-i-roboblitz-i-) |
| All but the hero and the enemies | Glazer, 2015 | Nearly every surface of the levels and most props | [Glazer in Griliopoulos, 2015](https://www.pcgamer.com/generation-proc/2/) |
| "Only procedural textures" | Khouri, 2016 | The game. This contradicts the studio | [Khouri, 80 Level, 2016](https://80.lv/articles/allegorithmic-how-past-shapes-the-future) |
| 1 KB for each material | Both companies, March 2006 | The average size of the "source files". In the first level it was 3.8 KB (our division) | [press release, March 2006](https://hexus.net/gaming/items/xbox-360/4818-roboblitz-set-first-360-game-use-unreal-engine-3/), [toolmaker's text, quoted in a blog, 2006](https://tlundmark.blogspot.com/2006/12/allegorithmic-profx-procedural.html) |
| 80 MB to 280 KB, about 290 : 1 | A text of the toolmaker, 2006 | The first level, 73 materials: DXT against the file of steps | [toolmaker's text, quoted in a blog, 2006](https://tlundmark.blogspot.com/2006/12/allegorithmic-profx-procedural.html) |
| 480 MB to 3 MB, 160 : 1 | The toolmaker, November 2006 | All generated textures, compressed, against the steps | [toolmaker in bit-tech, 2006](https://www.bit-tech.net/reviews/gaming/Procedural_Textures_Future_Gam/2/) |
| 1,110 : 1 | Deguy, November 2006 | "The procedural library" against "the bitmaps generated out of that". Which library, and how the pictures were stored, isn't said | [Deguy, interview, 2006](https://www.gamedeveloper.com/game-platforms/q-a-allegorithmic-s-dr-sebastien-deguy-on-profx-procedural-texturing) |
| 500 to 1,000 : 1 | Allegorithmic, 2007 | "Typically", for ProFX 2.6. One report says compared with compressed pictures, Deguy says "regular bitmaps" | [MCV, 2007](https://mcvuk.com/development-news/allegorithmic-unveils-new-version-of-profx/), [Deguy, interview, 2007](https://www.gamedeveloper.com/game-platforms/q-a-allegorithmic-s-sebastien-deguy-talks-profx) |

**How many textures?** We trust the studio, which said almost 80% before the release and 80% after it. All the same, 80% and 95% needn't clash. If 480 MB had been 80% of the data, the rest would be 120 MB, far too much for the package. If it was 95%, the rest is 25 MB, which could just fit. So the 80% seems to count textures, and the 95% may count bytes (our own reasoning from [Naked Sky, postmortem, 2007](https://www.gamedeveloper.com/design/postmortem-naked-sky-entertainment-s-i-roboblitz-i-), [Deguy, interview, 2006](https://www.gamedeveloper.com/game-platforms/q-a-allegorithmic-s-dr-sebastien-deguy-on-profx-procedural-texturing) and [toolmaker in bit-tech, 2006](https://www.bit-tech.net/reviews/gaming/Procedural_Textures_Future_Gam/2/)). The 480 MB look like an estimate. They are exactly six times the 80 MB of the first level.

**How much smaller?** That question has no answer without the size of the picture. The steps stay the same when the picture grows, but the picture needs four times the space for each doubling. In the first level a material has 3.8 KB of steps on average. Set against three maps in DXT, that gives very different ratios:

| Width of the texture | Three maps in DXT with all smaller copies | Against 3.8 KB of steps | Source |
| --- | --- | --- | --- |
| 128 pixels | 44 KB | 11 : 1 | our own sum, from [toolmaker's text, quoted in a blog, 2006](https://tlundmark.blogspot.com/2006/12/allegorithmic-profx-procedural.html) |
| 256 pixels | 175 KB | 46 : 1 | our own sum, from [toolmaker's text, quoted in a blog, 2006](https://tlundmark.blogspot.com/2006/12/allegorithmic-profx-procedural.html) |
| 512 pixels | 699 KB | 182 : 1 | our own sum, from [toolmaker's text, quoted in a blog, 2006](https://tlundmark.blogspot.com/2006/12/allegorithmic-profx-procedural.html) |
| 1,024 pixels | 2.8 MB | 729 : 1 | our own sum, from [toolmaker's text, quoted in a blog, 2006](https://tlundmark.blogspot.com/2006/12/allegorithmic-profx-procedural.html) |
| 2,048 pixels | 11.2 MB | 2,916 : 1 | our own sum, from [toolmaker's text, quoted in a blog, 2006](https://tlundmark.blogspot.com/2006/12/allegorithmic-profx-procedural.html) |

By this measure, "500 to 1,000 times smaller" is true for textures 1,024 pixels wide, and wrong for most others. The first level's 80 MB for 73 materials come to 1.1 MB each, so its textures were mostly 512 pixels wide, with some of 1,024 (our own estimate).

## How the 50 MB were filled

No source splits up the 49.32 MB. If the toolmaker's 3 MB for the steps are right, some 46 MB were left for everything else: the pictures that stayed pictures, the models, the sound, the texts and the program ([Naked Sky, postmortem, 2007](https://www.gamedeveloper.com/design/postmortem-naked-sky-entertainment-s-i-roboblitz-i-), [toolmaker in bit-tech, 2006](https://www.bit-tech.net/reviews/gaming/Procedural_Textures_Future_Gam/2/); our own subtraction). The studio lists what else it did:

- All movement comes from physics, so no animation had to be stored ([Naked Sky, postmortem, 2007](https://www.gamedeveloper.com/design/postmortem-naked-sky-entertainment-s-i-roboblitz-i-)).
- Pieces of music were looped "just right" ([Naked Sky, postmortem, 2007](https://www.gamedeveloper.com/design/postmortem-naked-sky-entertainment-s-i-roboblitz-i-)).
- Sounds were changed while the game ran, "so that we could get more use out of the samples" ([Glazer in Griliopoulos, 2015](https://www.pcgamer.com/generation-proc/2/)).
- Artists reused parts of a texture through clever mapping, as we understand the studio's words "masterful UV kung-fu" ([Naked Sky, postmortem, 2007](https://www.gamedeveloper.com/design/postmortem-naked-sky-entertainment-s-i-roboblitz-i-)).
- The engine's own way of packing files was tuned ([Naked Sky, postmortem, 2007](https://www.gamedeveloper.com/design/postmortem-naked-sky-entertainment-s-i-roboblitz-i-)).

The studio had planned for the limit from the start. Even so, "there were definitely times we weren't sure we were going to make it". On the last day the package came in just below ([Naked Sky, postmortem, 2007](https://www.gamedeveloper.com/design/postmortem-naked-sky-entertainment-s-i-roboblitz-i-)).

Not only space was won. Because a texture cost next to nothing, the studio could use "a much greater palette of textures when decorating the levels" ([Naked Sky, postmortem, 2007](https://www.gamedeveloper.com/design/postmortem-naked-sky-entertainment-s-i-roboblitz-i-)).

## What it cost while loading

Here the sources clash:

| Who | What they say | Source |
| --- | --- | --- |
| Deguy, November 2006 | Making textures is "often faster" than loading them, and this "will become more and more true" as processors gain power faster than the lines that carry the data | [Deguy, interview, 2006](https://www.gamedeveloper.com/game-platforms/q-a-allegorithmic-s-dr-sebastien-deguy-on-profx-procedural-texturing) |
| A text of the toolmaker, 2006 | The 80 MB of the first level are made "in 4 seconds at load-time". The machine isn't named | [toolmaker's text, quoted in a blog, 2006](https://tlundmark.blogspot.com/2006/12/allegorithmic-profx-procedural.html) |
| A player of the PC demo, November 2006 | "about five to ten minutes of it claiming to unpack procedural textures before the game actually began" | [Bieeanda, comment on Slashdot, 2006](https://games.slashdot.org/story/06/11/10/1638220/procedural-textures-the-future-of-games) |
| Glazer, 2015 | "All those levels would have loaded a lot faster if it weren't for Microsoft's 50MB requirement, coupled with the requirement that we couldn't have any kind of 'install' process that unpacked the game after download" | [Glazer in Griliopoulos, 2015](https://www.pcgamer.com/generation-proc/2/) |

Deguy and Glazer seem to speak of different drives. A year later Deguy named the rival: ProFX is "faster than streaming bitmaps from a DVD or HD-DVD/Blu-Ray" ([Deguy, interview, 2007](https://www.gamedeveloper.com/game-platforms/q-a-allegorithmic-s-sebastien-deguy-talks-profx)). Four seconds for 80 MB are 20 MB a second. Drew Thaler, an engineer at Sony, gives 20 to 40 MB a second for the first hard disks of the Xbox 360. For its DVD drive he gives 5 to 12 times the basic speed, which is 7 to 17 MB a second ([Thaler, 2011](https://www.gamedeveloper.com/programming/opinion-ram-fill-time)). So 80 MB of finished pictures would take:

| From | Time for 80 MB | Compared with the claimed 4 seconds | Source |
| --- | --- | --- | --- |
| DVD drive of the Xbox 360 | 5 to 12 seconds | Steps win | our own sum, from [Thaler, 2011](https://www.gamedeveloper.com/programming/opinion-ram-fill-time) and [toolmaker's text, quoted in a blog, 2006](https://tlundmark.blogspot.com/2006/12/allegorithmic-profx-procedural.html) |
| Hard disk of the first Xbox 360 | 2 to 4 seconds | Pictures win, or it's even | our own sum, from [Thaler, 2011](https://www.gamedeveloper.com/programming/opinion-ram-fill-time) and [toolmaker's text, quoted in a blog, 2006](https://tlundmark.blogspot.com/2006/12/allegorithmic-profx-procedural.html) |
| Drive of a PlayStation 5, 5.5 GB a second | 0.015 seconds | Pictures win by a factor of 275 | our own sum, from [PlayStation Blog, 2020](https://blog.playstation.com/2020/03/18/unveiling-new-details-of-playstation-5-hardware-technical-specs/) and [toolmaker's text, quoted in a blog, 2006](https://tlundmark.blogspot.com/2006/12/allegorithmic-profx-procedural.html) |

A downloaded game didn't come from a DVD. It lay on the hard disk or on a memory card ([Gamasutra, March 2007](https://www.gamedeveloper.com/game-platforms/microsoft-officially-relaxes-xbox-live-arcade-limits)). So the seller's promise held for games on discs, and RoboBlitz wasn't one. Even so, two seconds aren't "a lot". And these are times for reading in one go. Thaler adds that real loading is slower, because the data lie in many places, and that speaks for the steps again. So either the claimed four seconds were a good day, or other parts of the squeezed game took their share. Glazer doesn't say how much of the wait was due to the textures ([Thaler, 2011](https://www.gamedeveloper.com/programming/opinion-ram-fill-time), [Glazer in Griliopoulos, 2015](https://www.pcgamer.com/generation-proc/2/)).

The prophecy that computing would pull ever farther ahead didn't come true for the drives of consoles. The drive of the PlayStation 5 reads about 140 to 275 times as fast as the first disk of the Xbox 360 ([PlayStation Blog, 2020](https://blog.playstation.com/2020/03/18/unveiling-new-details-of-playstation-5-hardware-technical-specs/), [Thaler, 2011](https://www.gamedeveloper.com/programming/opinion-ram-fill-time); our own division).

**Pay once or pay every time?** What Glazer missed most was a way to unpack the game once after the download, which Microsoft didn't allow ([Glazer in Griliopoulos, 2015](https://www.pcgamer.com/generation-proc/2/)). On PC that rule didn't apply. This fits the player who waited for minutes, and the 400 MB that the store page asks for ([Bieeanda, comment on Slashdot, 2006](https://games.slashdot.org/story/06/11/10/1638220/procedural-textures-the-future-of-games), [Steam, RoboBlitz](https://store.steampowered.com/app/4300/)). The link between the two is our guess. No source says what fills the 400 MB, and the PC version also brought a level editor.

For players with a slow connection the trade was a good one. With the toolmaker's figures the download shrinks by 477 MB. (Packed pictures would have been smaller, so these numbers favour the steps.) If making the textures costs 2 seconds more than reading them, then so many loadings use up the time won:

| Speed of the connection | Download saved | Loadings until the time is used up, at 2 seconds each | At 4 seconds each | Source |
| --- | --- | --- | --- | --- |
| 2 megabits a second | 32 minutes | 954 | 477 | our own sum, from [toolmaker in bit-tech, 2006](https://www.bit-tech.net/reviews/gaming/Procedural_Textures_Future_Gam/2/) |
| 10 megabits | 6.4 minutes | 191 | 95 | our own sum, from [toolmaker in bit-tech, 2006](https://www.bit-tech.net/reviews/gaming/Procedural_Textures_Future_Gam/2/) |
| 100 megabits | 38 seconds | 19 | 10 | our own sum, from [toolmaker in bit-tech, 2006](https://www.bit-tech.net/reviews/gaming/Procedural_Textures_Future_Gam/2/) |
| 500 megabits | 8 seconds | 4 | 2 | our own sum, from [toolmaker in bit-tech, 2006](https://www.bit-tech.net/reviews/gaming/Procedural_Textures_Future_Gam/2/) |

At 100 megabits, playing 19 levels once just uses up the time won. On faster lines the bargain is lost long before the end.

## What it cost the artists

RoboBlitz was the first real job of the tool. Deguy says that Naked Sky took the risk of "utilizing a technology that was not ready for production" ([Deguy, interview, 2007](https://www.gamedeveloper.com/game-platforms/q-a-allegorithmic-s-sebastien-deguy-talks-profx)). The studio calls ProFX "untested", and also "instrumental". It counts using it among its smartest choices, and complains of the physics program, not of this one ([Naked Sky, postmortem, 2007](https://www.gamedeveloper.com/design/postmortem-naked-sky-entertainment-s-i-roboblitz-i-)). What its artists thought of MaPZone, we didn't find.

The company tells more about its other customers, and grew franker with the years:

| Year | What the toolmaker says | Source |
| --- | --- | --- |
| 2007 | Making a texture is "usually between 1 and 2 times faster" than in Photoshop. New users can find the tool "somewhat cryptic". In its first form one typed rows of numbers | [Deguy, interview, 2007](https://www.gamedeveloper.com/game-platforms/q-a-allegorithmic-s-sebastien-deguy-talks-profx) |
| 2009 | "Artists find it hard." With ProFX the company "only 'changed the lives' of about one per cent of people – 99 per cent said, 'Umm, no thanks'". After two hours of training people are comfortable, he adds | [Deguy in MCV, 2009](https://mcvuk.com/development-news/key-release-substance-air/) |
| 2010 | Studios in Asia liked the saving, but had no time to make their textures again. They asked for a program that packs the pictures they had. It saved 50 to 70%, not 99.8 | [Deguy in MCV, 2010](https://mcvuk.com/development-news/game-changers-allegorithmic/) |
| 2016 | MaPZone had "horrible UI and UX", good for engineers and "definitely not artist-oriented". It was "obviously super alien for any 3D artist at the time" | [Khouri, 80 Level, 2016](https://80.lv/articles/allegorithmic-how-past-shapes-the-future) |

A studio that came later gives times. In 2014 the lead artist of Gameloft in Kharkiv asked for three weeks for a first texture, a piece of asphalt, "fully optimized", and nearly used them. In the first year, the time for simple textures fell to about a quarter. Characters and complicated patterns came after that. The team also says what it would do differently: bring artists and programmers together from the first day ([Krasikov, Gameloft, 2020](https://magazine.substance3d.com/reducing-mobile-game-size-through-texture-when-gameloft-met-substance/)).

## Would ordinary pictures have fitted?

Was there really no other way? The sources only say so ("there's no way all the textures in RoboBlitz could have fit", [Naked Sky, postmortem, 2007](https://www.gamedeveloper.com/design/postmortem-naked-sky-entertainment-s-i-roboblitz-i-)). We tried it with two sets of materials of our choice, 512 pixels wide, three maps each:

- **Eight made from steps.** We wrote eight short recipes: riveted plates, rust, a grating, concrete, warning stripes, glowing cells, bricks and pipes. Each has 7 to 14 steps, and all eight together take 507 bytes ([Deguy, interview, 2007](https://www.gamedeveloper.com/game-platforms/q-a-allegorithmic-s-sebastien-deguy-talks-profx) describes the method; the recipes are ours).
- **Six made from photographs of real surfaces.** Concrete, paving stones, bark, bricks, planks and asphalt, from the free library ambientCG ([ambientCG, licence CC0](https://docs.ambientcg.com/license/)).

Then we packed the pictures in the ways that a studio had in 2006, or nearly:

| Way of storing | Eight from steps, share of DXT | Six from photographs, share of DXT | What 480 MB would become | Source |
| --- | --- | --- | --- | --- |
| DXT, as the graphics card reads it | 100% | 100% | 480 MB | our own test, with textures from [ambientCG, licence CC0](https://docs.ambientcg.com/license/) |
| DXT, packed like a ZIP file | 58% | 82% | 276 to 396 MB | our own test, with textures from [ambientCG, licence CC0](https://docs.ambientcg.com/license/) |
| DXT, packed with a stronger method (LZMA) | 50% | 76% | 241 to 362 MB | our own test, with textures from [ambientCG, licence CC0](https://docs.ambientcg.com/license/) |
| JPEG, with no more error than DXT has | 25% | 55% | 120 to 264 MB | our own test, with textures from [ambientCG, licence CC0](https://docs.ambientcg.com/license/) |
| JPEG at quality 75 | 21% | 24% | 100 to 116 MB | our own test, with textures from [ambientCG, licence CC0](https://docs.ambientcg.com/license/) |

- **Nothing comes near 50 MB.** JPEG at a common quality gives twice the size of the whole game, with nothing else in it. For pictures of full size the studio's statement holds, as far as our textures resemble its own ([Naked Sky, postmortem, 2007](https://www.gamedeveloper.com/design/postmortem-naked-sky-entertainment-s-i-roboblitz-i-); our own test).
- **It could have been done with less sharp pictures.** At half the width, JPEG at quality 75 would bring the 480 MB to 26 to 36 MB. That might have fitted, with 14 to 24 MB left for everything else. By this test, the steps bought sharpness more than the game itself ([Naked Sky, postmortem, 2007](https://www.gamedeveloper.com/design/postmortem-naked-sky-entertainment-s-i-roboblitz-i-), [toolmaker in bit-tech, 2006](https://www.bit-tech.net/reviews/gaming/Procedural_Textures_Future_Gam/2/); our own test).
- **Pictures that come from steps are easy ones.** They pack better than photographs in every row. Whoever can describe a surface in ten steps has chosen a simple surface ([ambientCG, licence CC0](https://docs.ambientcg.com/license/); our own test). The toolmaker's later packer for existing pictures, at 50 to 70% saved, lies in the range of our JPEG rows ([Deguy in MCV, 2010](https://mcvuk.com/development-news/game-changers-allegorithmic/)).
- **No small format is free.** The graphics card wants DXT, so a JPEG must be unpacked and packed again at every loading. In our program, a plain one, making the textures took as long as packing them as DXT afterwards. One core managed 23 MB of DXT a second in all, much like the claim of 2006 ([toolmaker's text, quoted in a blog, 2006](https://tlundmark.blogspot.com/2006/12/allegorithmic-profx-procedural.html); our own test, a rough figure).

**What the test can't show.** These aren't the game's textures, and 14 materials are few. At 1,024 pixels, JPEG at quality 75 takes 14% for our recipes and 28% for the photographs. The lower value would mean 68 MB, still too much. Normal maps are stored with two channels, as one byte for each pixel in DXT and as two grey pictures in JPEG. The error is the average squared difference, map by map, not what an eye sees. A second program, written apart in another language, made the same pictures from the recipes, no value more than 1 of 255 away, and the same ZIP share within half a point. A second JPEG program gave 22% and 26% at quality 75, and 28% and 57% for equal error ([ambientCG, licence CC0](https://docs.ambientcg.com/license/); our own test).

The later steps of the demo ask who pays for the light parcel. Finished blankets can be there sooner or later than knitted ones, depending on the carrier. A patch that a guest wants in red lands elsewhere when the pattern changes. And the same parcel can be called 80%, 99.6% or 555 to 1.

<div class="demo" data-demo="forty-blankets-by-pigeon" data-step="5" data-steps="5-10" markdown>

[Interactive demo: forty blankets by pigeon, steps 5 to 10](../../demos/forty-blankets-by-pigeon.html#step=5&steps=5-10)

</div>

## Why the pictures came back

We found no count of how many games store their textures and how many make them. That most went back to pictures is what the toolmaker, the engines' manuals and Naked Sky itself suggest. The sources hold four reasons and a sign:

1. **The limit went.** On 4 March 2007, 88 days after RoboBlitz came to the Xbox 360, Microsoft raised it to 150 MB. The announcement praised RoboBlitz as a game that delivers "within a compact size limit" ([Microsoft, 4 March 2007](https://news.microsoft.com/source/2007/03/04/microsoft-announces-512mb-memory-unit-for-xbox-360-and-increased-xbox-live-arcade-game-size-limit/)). The 50 MB had been there for owners without a hard disk, whose memory card held 64 MB ([Gamasutra, March 2007](https://www.gamedeveloper.com/game-platforms/microsoft-officially-relaxes-xbox-live-arcade-limits)).
2. **Games on discs had room.** For shops, said Deguy in 2009, being small "isn't such an important thing", because "they've got all the space of a DVD" ([Deguy in MCV, 2009](https://mcvuk.com/development-news/key-release-substance-air/)).
3. **The tool sold for another reason.** In 2010 smaller downloads were "the key selling point". By 2016 "we don't talk about this feature anymore. It's just cool icing on the cake". From 2013 the new way of lighting surfaces brought large studios to Substance, as a program for artists ([Khouri, 80 Level, 2016](https://80.lv/articles/allegorithmic-how-past-shapes-the-future)).
4. **Pictures load faster.** Unity's manual offered to turn the steps into pictures before the release "to speed up loading", and warned that more complex materials cost more while the game runs ([Unity 2017.3, caching](https://docs.unity3d.com/2017.3/Documentation/Manual/ProceduralMaterials-Caching.html), [Unity 2017.3, Procedural Materials](https://docs.unity3d.com/2017.3/Documentation/Manual/ProceduralMaterials.html)). In 2018 Unity dropped its built-in support ([Unity 2018.1, ProceduralMaterial](https://docs.unity3d.com/2018.1/Documentation/ScriptReference/ProceduralMaterial.html), [Unity 2021.3, ProceduralMaterial](https://docs.unity3d.com/2021.3/Documentation/ScriptReference/ProceduralMaterial.html)).
5. **The makers themselves moved on.** Scrapforce, the studio's newest game in 2015, "mostly avoided procedural generation" ([Glazer in Griliopoulos, 2015](https://www.pcgamer.com/generation-proc/2/)).

Between steps and pictures there are more than two answers. Unity had six ([Unity 2017.3, caching](https://docs.unity3d.com/2017.3/Documentation/Manual/ProceduralMaterials-Caching.html)). These are the ones that matter:

| Choice | Download | First start | Later starts | Can change during play | Source |
| --- | --- | --- | --- | --- | --- |
| Ship pictures only | Large | Fast | Fast | No | [Unity 2017.3, caching](https://docs.unity3d.com/2017.3/Documentation/Manual/ProceduralMaterials-Caching.html) |
| Ship steps, compute at every loading (RoboBlitz on the Xbox 360) | Small | Slow | Slow | Yes, if the program is there | [Naked Sky, postmortem, 2007](https://www.gamedeveloper.com/design/postmortem-naked-sky-entertainment-s-i-roboblitz-i-), [Unity 2017.3, caching](https://docs.unity3d.com/2017.3/Documentation/Manual/ProceduralMaterials-Caching.html) |
| Ship steps, compute once, keep the pictures on disk | Small | Slow | "almost as fast as loading regular bitmaps" | Yes, if the steps stay in memory | [Unity 2017.3, caching](https://docs.unity3d.com/2017.3/Documentation/Manual/ProceduralMaterials-Caching.html) |
| Ship small copies as pictures, and compute only the large ones | Fairly small | Blurred at first, then sharp | The same | Yes | [Adobe, Unreal Engine plugin, 2026](https://experienceleague.adobe.com/en/docs/substance-3d/ecosystem/game-engines/unreal-engine/unreal-engine-5/plugin-settings-ue5) |

The third comes close to what Glazer wanted and wasn't allowed. The fourth is in Adobe's settings for Unreal Engine today ([Adobe, Unreal Engine plugin, 2026](https://experienceleague.adobe.com/en/docs/substance-3d/ecosystem/game-engines/unreal-engine/unreal-engine-5/plugin-settings-ue5)). It uses the fact that nearly all bytes are in the largest copies. Without the largest one, a quarter is left, and without the two largest a sixteenth. For RoboBlitz's 480 MB that would be 30 MB (our own sum, from [toolmaker in bit-tech, 2006](https://www.bit-tech.net/reviews/gaming/Procedural_Textures_Future_Gam/2/)).

### Where the limit came back

Online games for China, and Korean games for export, had to get through slow lines. Their makers were most of ProFX's customers ([Khouri, 80 Level, 2016](https://80.lv/articles/allegorithmic-how-past-shapes-the-future), [Deguy in MCV, 2009](https://mcvuk.com/development-news/key-release-substance-air/)). Deguy's example is a version of Ragnarok Online that went from 1.3 GB to 900 MB, and he says that its income rose by 38% ([Deguy in MCV, 2009](https://mcvuk.com/development-news/key-release-substance-air/)). He calls that a quarter less, but it's 31%.

On phones the limit returned even smaller. Gameloft's racing game Asphalt Nitro (2015) is a download of 15 MB, with 14 tracks and 10 cars. Its textures were made from steps by the player's phone. On average over its games, says the studio, the set of textures shrank to less than a thirtieth. It wasn't more because the set also held ordinary pictures. A single texture made of steps was up to 200 times smaller than an uncompressed picture. The price was the processor: "The fewer nodes you have in your texture, the faster it will be processed" ([Krasikov, Gameloft, 2020](https://magazine.substance3d.com/reducing-mobile-game-size-through-texture-when-gameloft-met-substance/)). These figures, 30 and 200, and Glazer's 20 are the only ones we found from people who shipped such games.

Four games and what they stored:

| Game | What is stored | When it's worked out | Size | Source |
| --- | --- | --- | --- | --- |
| [Unreal](../unreal/README.md) (1998) | Sparks and settings of moving textures | For every picture on the screen | About 4 KB for each texture | [Sweeney, 1998](https://www.zx.net.nz/mirror/unreal.epicgames.com/Texture.htm) |
| [.kkrieger](../kkrieger/README.md) (2004) | Steps for everything, by the team's own tool | Once, at the start. The team left out packing textures, because it took too long | 96 KB for the whole game | [.kkrieger readme, 2004](https://www.pouet.net/prod_nfo.php?which=12036), [Giesen in Wen, 2005](https://www.gamedeveloper.com/design/interview-frugal-fragging-with-i-kkrieger-i-) |
| RoboBlitz (2006) | Steps for most textures, by a bought tool | At every loading of a level | 49.32 MB, of which perhaps 3 MB are steps | [Naked Sky, postmortem, 2007](https://www.gamedeveloper.com/design/postmortem-naked-sky-entertainment-s-i-roboblitz-i-), [toolmaker in bit-tech, 2006](https://www.bit-tech.net/reviews/gaming/Procedural_Textures_Future_Gam/2/) |
| Asphalt Nitro (2015) | Steps for many textures, by the successor of that tool | On the phone. When exactly isn't said | 15 MB as a download | [Krasikov, Gameloft, 2020](https://magazine.substance3d.com/reducing-mobile-game-size-through-texture-when-gameloft-met-substance/) |

## What the sources don't say

- **How long a level of RoboBlitz took to load.** The four seconds are the seller's, for the first level and an unnamed machine ([toolmaker's text, quoted in a blog, 2006](https://tlundmark.blogspot.com/2006/12/allegorithmic-profx-procedural.html)). We found no measurement by a player or a reviewer, and one review doesn't mention loading at all ([Mitchell, review, 2006](https://www.engadget.com/2006-12-26-x360f-review-roboblitz.html)).
- **What a real recipe of the game looked like.** The number of steps, the settings and the names aren't published in anything that we could read ([Deguy, interview, 2007](https://www.gamedeveloper.com/game-platforms/q-a-allegorithmic-s-sebastien-deguy-talks-profx)).
- **How the 49.32 MB were shared out,** and how large the stored pictures were ([Naked Sky, postmortem, 2007](https://www.gamedeveloper.com/design/postmortem-naked-sky-entertainment-s-i-roboblitz-i-)).
- **What the PC version keeps on disk** ([Steam, RoboBlitz](https://store.steampowered.com/app/4300/)).
- **What the artists of Naked Sky thought,** and how many textures they made in the eleven months ([Naked Sky, postmortem, 2007](https://www.gamedeveloper.com/design/postmortem-naked-sky-entertainment-s-i-roboblitz-i-)).
- **How many games compute their textures today.** Adobe's plugin still offers it ([Adobe, Unreal Engine plugin, 2026](https://experienceleague.adobe.com/en/docs/substance-3d/ecosystem/game-engines/unreal-engine/unreal-engine-5/plugin-settings-ue5)).

Several interviews of 2006 and 2007 lie on sites that we can't read or have vanished, and so does a discussion of the game among programmers. They may hold some of the answers. The figure of 480 MB comes from one of them. We take it from this collection's record of November 2026 ([toolmaker in bit-tech, 2006](https://www.bit-tech.net/reviews/gaming/Procedural_Textures_Future_Gam/2/)).

## Versions

| Version | What changed for the textures | Source |
| --- | --- | --- |
| RoboHordes (2005), a technical demo for Intel | One level, made in eight weeks. Nearly all code, art and design were later replaced. One of its artists brought the toolmaker and the studio together | [Naked Sky, postmortem, 2007](https://www.gamedeveloper.com/design/postmortem-naked-sky-entertainment-s-i-roboblitz-i-), [Deguy, interview, 2007](https://www.gamedeveloper.com/game-platforms/q-a-allegorithmic-s-sebastien-deguy-talks-profx) |
| RoboBlitz for PC (7 November 2006) | A demo and an editor came with it. The demo said that it was unpacking procedural textures | [Steam, RoboBlitz](https://store.steampowered.com/app/4300/), [Bieeanda, comment on Slashdot, 2006](https://games.slashdot.org/story/06/11/10/1638220/procedural-textures-the-future-of-games) |
| RoboBlitz for Xbox 360 (6 December 2006) | Textures from ProFX, an alpha version, at every loading of a level | [Mu, Thibault and Glazer, interview, 2006](https://www.gamedeveloper.com/game-platforms/road-to-the-igf-i-roboblitz-i-s-naked-sky-talk-physical-action), [Naked Sky, postmortem, 2007](https://www.gamedeveloper.com/design/postmortem-naked-sky-entertainment-s-i-roboblitz-i-), [Deguy, interview, 2007](https://www.gamedeveloper.com/game-platforms/q-a-allegorithmic-s-sebastien-deguy-talks-profx) |
| ProFX 2.6 (December 2007) | Uses more kinds of graphics card. Joined Epic's partner programme for Unreal Engine 3 | [Nutt, December 2007](https://www.gamedeveloper.com/game-platforms/allegorithmic-ships-texturing-middleware-profx-2-6) |
| Substance Air (2009) | The third version, "completely rewritten", with a new name. Aimed at online games | [Deguy in MCV, 2009](https://mcvuk.com/development-news/key-release-substance-air/) |
| Substance Designer (2010), engine built into Unity until 2017 | A program for artists first. In 2018.1 Unity's own support is "no longer available" | [Khouri, 80 Level, 2016](https://80.lv/articles/allegorithmic-how-past-shapes-the-future), [Unity 2018.1, ProceduralMaterial](https://docs.unity3d.com/2018.1/Documentation/ScriptReference/ProceduralMaterial.html) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Ship steps when the download is the bottleneck, and only then. Two studios did it for games of 15 to 50 MB, and both say that it would hardly have worked otherwise | [`TEX-13`](../../specific/textures/README.md#TEX-13) | [Naked Sky, postmortem, 2007](https://www.gamedeveloper.com/design/postmortem-naked-sky-entertainment-s-i-roboblitz-i-), [Krasikov, Gameloft, 2020](https://magazine.substance3d.com/reducing-mobile-game-size-through-texture-when-gameloft-met-substance/) |
| If you may write to the player's disk, work the steps out once and keep the pictures. The saving stays, and later starts are nearly as fast as with stored pictures | [`TEX-42`](../../specific/textures/README.md#TEX-42). [`TAX-3`](../../general/taxonomy.md#TAX-3) speaks of loading, not of keeping | [Glazer in Griliopoulos, 2015](https://www.pcgamer.com/generation-proc/2/), [Unity 2017.3, caching](https://docs.unity3d.com/2017.3/Documentation/Manual/ProceduralMaterials-Caching.html) |
| Compare the time for making with the time for reading from the drive that the game really lies on. The same four seconds beat a DVD, tie with an old hard disk, and lose badly to a modern drive | [`TAX-3`](../../general/taxonomy.md#TAX-3) | [Thaler, 2011](https://www.gamedeveloper.com/programming/opinion-ram-fill-time), [Glazer in Griliopoulos, 2015](https://www.pcgamer.com/generation-proc/2/), [Deguy, interview, 2006](https://www.gamedeveloper.com/game-platforms/q-a-allegorithmic-s-dr-sebastien-deguy-on-profx-procedural-texturing) |
| Don't believe a factor of saving without the size of the picture, the format it's compared with, and the share of the game that it covers. For one tool we found factors from 20 to 1,110 | [`TEX-13`](../../specific/textures/README.md#TEX-13) | [press release, March 2006](https://hexus.net/gaming/items/xbox-360/4818-roboblitz-set-first-360-game-use-unreal-engine-3/), [Deguy, interview, 2006](https://www.gamedeveloper.com/game-platforms/q-a-allegorithmic-s-dr-sebastien-deguy-on-profx-procedural-texturing), [Krasikov, Gameloft, 2020](https://magazine.substance3d.com/reducing-mobile-game-size-through-texture-when-gameloft-met-substance/) |
| Before you generate, test how small ordinary pictures get, and how they look at half the width | [`TAX-82`](../../general/taxonomy.md#TAX-82) counts what a generator costs, not what the plain way costs | [Deguy in MCV, 2010](https://mcvuk.com/development-news/game-changers-allegorithmic/), [Naked Sky, postmortem, 2007](https://www.gamedeveloper.com/design/postmortem-naked-sky-entertainment-s-i-roboblitz-i-), our test with [ambientCG, licence CC0](https://docs.ambientcg.com/license/) |
| Join the graphs of all textures that load together, and work out a shared step once | [`DENS-4`](../../general/density-functions.md#DENS-4), [`TEX-30`](../../specific/textures/README.md#TEX-30) | [Deguy, interview, 2007](https://www.gamedeveloper.com/game-platforms/q-a-allegorithmic-s-sebastien-deguy-talks-profx), [patent application, 2010, editing](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/20130187940) |
| Plan weeks until an artist is quick with steps, sit them next to a programmer, and count the nodes of each texture against the loading time | [`TAX-76`](../../general/taxonomy.md#TAX-76) | [Krasikov, Gameloft, 2020](https://magazine.substance3d.com/reducing-mobile-game-size-through-texture-when-gameloft-met-substance/), [Deguy in MCV, 2009](https://mcvuk.com/development-news/key-release-substance-air/), [Khouri, 80 Level, 2016](https://80.lv/articles/allegorithmic-how-past-shapes-the-future) |
| Plan for the limit from the first day. Physics instead of stored movement, looped music and varied sounds all helped before the last megabyte was found | [`TAX-3`](../../general/taxonomy.md#TAX-3) | [Naked Sky, postmortem, 2007](https://www.gamedeveloper.com/design/postmortem-naked-sky-entertainment-s-i-roboblitz-i-), [Glazer in Griliopoulos, 2015](https://www.pcgamer.com/generation-proc/2/) |
