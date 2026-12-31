# Transport Fever: land for trains, and towns that grow by themselves

Transport Fever is a series of management games by the Swiss studio Urban Games. Players lay railways and roads, send ships and planes, carry people and goods, and watch towns grow where the service is good ([Digitec, November 2025](https://www.digitec.ch/en/page/trains-goals-and-future-plans-visiting-urban-games-in-schaffhausen-40144)). There are four games: Train Fever (2014), Transport Fever (2016), Transport Fever 2 (2019) and Transport Fever 3 (2026) ([Steam, Train Fever](https://store.steampowered.com/app/304730/), [Transport Fever](https://store.steampowered.com/app/446800/), [Transport Fever 2](https://store.steampowered.com/app/1066780/), [Transport Fever 3](https://store.steampowered.com/app/3493540/)). The founders wanted a modern Transport Tycoon ([Automaton, October 2026](https://automaton-media.com/en/interviews/transport-fever-3-developers-sit-down-with-the-creators-of-the-a-train-series-for-a-railway-geek-out/)), the game that [OpenTTD](../openttd/README.md) remakes with open code.

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

A free game starts on a generated map with land, towns, industries and roads ([Urban Games, video, May 2019](https://www.youtube.com/watch?v=pQ-j30eACeY)). Then a second kind of generation begins. The towns go on building by themselves for as long as the game runs ([Steam, Transport Fever](https://store.steampowered.com/app/446800/)). Four things make the series worth a page:

- **The makers say what was wrong with their own maps.** The older ones looked alike because the generator was "*engineered*". For the third game designers took over from engineers ([GamingBolt, June 2025](https://gamingbolt.com/transport-fever-3-interview-new-features-new-industries-new-environments-and-more)).
- **The towns come from a master's thesis.** It was called "Urban Simulation for Games", and the studio took its name from it ([GamesMarkt, December 2025](https://www.gamesmarket.global/urban-games-largely-self-financed-25-million-budget-for-transport-fever-3/)). A research paper by the same author shows such a method in full ([Weber et al., 2009](https://cgl.ethz.ch/Downloads/Publications/Papers/2009/Web09/Web09.pdf)).
- **One kind of land was too good for trains.** On the temperate maps of the earlier games a railway could follow every river bank without a slope. The new ones put lakes and side rivers in the way ([Urban Games, video, July 2025](https://www.youtube.com/watch?v=vsML-WkcoSQ)).
- **Distance decides a lot.** Where the generator puts a farm, a factory and a town sets what a player can do in the first years. Players have complained about it for years, and others disagree. A small calculation below shows how both can be right ([players, 2020](https://steamcommunity.com/app/1066780/discussions/0/2147595112902780052/), [players, September 2026](https://steamcommunity.com/app/3493540/discussions/0/588439235122499349/)).

**Where the facts come from.** The clearest account of the map generator is a blog post by Matthias Gürtler, lead product engineer, from August 2025, more than a year before the release. Videos and interviews by the studio add to it (Developer). The videos were read as transcripts. For the towns there are the archived website of Train Fever and the paper of 2009. How the results feel comes from reviews and from players on Steam (Observed). The studio also has public documentation for modders, which would answer many open questions. Its websites showed us a check for visitors after a few pages, so that documentation wasn't read. Nothing comes from the games' files, and players' posts that rest on them were left out.

**Neighbours**, and the comparison is ours. The towns of [OpenTTD](../openttd/README.md) grow along their own roads, and there every rule can be read. [SimCity](../simcity/README.md) works on a grid of cells and combines the demand of the whole city with the value of each place. Train Fever has no grid ([Steam, Train Fever](https://store.steampowered.com/app/304730/)). [Anno](../anno/README.md) goes the other way with its land: its islands are shaped at the studio, finished by hand and then dealt out by a seed.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Urban Games, founded by the brothers Basil and Urban Weber in 2013, today more than 25 people. Transport Fever 3 came out on 29 September 2026, published with Paradox Interactive | [GamesMarkt, December 2025](https://www.gamesmarket.global/urban-games-largely-self-financed-25-million-budget-for-transport-fever-3/), [Steam, Transport Fever 3](https://store.steampowered.com/app/3493540/) |
| Generates | Land with water, mountains, trees and ground cover, towns, industries and roads. During play, the towns' streets and houses. Game space and game systems in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers); the sorting is this page's | [Gürtler, August 2025](https://www.transportfever3.com/news/dev-blog-episode-1-environment/), [Urban Games, video, May 2019](https://www.youtube.com/watch?v=pQ-j30eACeY), [Steam, Transport Fever](https://store.steampowered.com/app/446800/), [players, November 2018](https://steamcommunity.com/app/446800/discussions/0/1752358461535070418/) |
| When | The map once, before play. Towns grow and industries come during play. In Transport Fever 2 the player can go back to the generator in the middle of a game | [Urban Games, video, May 2019](https://www.youtube.com/watch?v=pQ-j30eACeY), [Urban Games, video, July 2026](https://www.youtube.com/watch?v=tdmumafIwwY) |
| Seed | Yes. The same seed with other settings keeps the "basic geography" | [Urban Games, video, July 2025](https://www.youtube.com/watch?v=vsML-WkcoSQ), [Urban Games on Steam, February 2016](https://store.steampowered.com/news/app/304730/view/2900837329928183044) |
| Approach | Offline and in passes ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes)): a stack of layers in Transport Fever 2, a graph of nodes in Transport Fever 3 | [Gürtler, August 2025](https://www.transportfever3.com/news/dev-blog-episode-1-environment/) |
| Size | Up to 16,384 metres a side in a normal game on PC. Larger maps are an experiment behind a switch | [All Things How, October 2026](https://allthings.how/transport-fever-3-how-to-unlock-the-megalomaniac-and-gigantomaniac-maps/) |
| Climates | Temperate, dry and tropical in the second game. The third adds subarctic, and mixes several biomes on one map | [Steam, Transport Fever 2](https://store.steampowered.com/app/1066780/), [Gürtler, August 2025](https://www.transportfever3.com/news/dev-blog-episode-1-environment/) |

## Adopted references

- `7` [Interactive Geometric Simulation of 4D Cities](https://cgl.ethz.ch/Downloads/Publications/Papers/2009/Web09/Web09.pdf) (Basil Weber, Pascal Müller, Peter Wonka and Markus Gross, Eurographics 2009; Developer: the later head of the studio is the first author): a town that grows on its own, from streets and traffic to land use, lots and buildings, with formulas. It describes a research system, not the games. **Start here** for the towns.
- `7` [Dev Blog, Episode 1: Environment](https://www.transportfever3.com/news/dev-blog-episode-1-environment/) (Matthias Gürtler, Urban Games, 13 August 2025; Developer): the four steps of the map generator, and why a graph of nodes replaced the stack of layers. **Start here** for the maps.
- `6` [First Look: Environment](https://www.youtube.com/watch?v=vsML-WkcoSQ) (Urban Games, 17 July 2025, video, 5 minutes; Developer): one seed with different settings, and what each climate asks of a planner.
- `6` [Transport Fever 3 Interview](https://gamingbolt.com/transport-fever-3-interview-new-features-new-industries-new-environments-and-more) (Joelle Daniels with Sam Bennett of Urban Games, GamingBolt, 25 June 2025; Developer): why the old maps looked alike.
- `5` [Development Highlights: World Editing](https://www.youtube.com/watch?v=pQ-j30eACeY) (Urban Games, 17 May 2019, video, 5 minutes; Developer): what the generator and the editor of Transport Fever 2 do together. Its pictures are from before the release.
- `5` [Train Fever, archived website](https://www.train-fever.com/) (Urban Games; Developer): the front page holds the post "Misconceptions" of December 2015, with the rules for the growth of towns. The page [Simulation](https://www.train-fever.com/game-info/simulation/) explains the value of land.
- `5` [Urban Games Largely Self-Financed the $25m Budget for Transport Fever 3](https://www.gamesmarket.global/urban-games-largely-self-financed-25-million-budget-for-transport-fever-3/) (Marcel Kleffmann with Basil Weber, GamesMarkt, 23 December 2025; Developer): the thesis behind the first game.
- `5` [First Look: Tycoon](https://www.youtube.com/watch?v=09WJsb-N_04) (Urban Games, 5 March 2026, video, 5 minutes; Developer): what makes a town grow in Transport Fever 3.
- `4` [Scripting](https://www.train-fever.com/modding/developer/scripting/) (Urban Games, Train Fever's archived website; Official data): how a mod changes rules and lists. With [Developer Info](https://www.train-fever.com/modding/developer/) it is all of the studio's documentation that we could read.
- `4` [How does a town growth in size?](https://steamcommunity.com/app/1066780/discussions/0/3963662566183381517/) (players on Steam, 2019 to 2023; Observed): how the towns of Transport Fever 2 react to service.

## How it works: a map in Transport Fever 3

Steps 3 to 6 are the four steps of the blog post, in its order. Where towns and industries come in, no source says. The post is thirteen months older than the game.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Choose the land.** A climate, how much of each biome the map should have, a size, and how many towns and industries. In the tropics there is a setting for the ratio of land to water | [Settings with names that players understand](../../general/taxonomy.md#TAX-12) | Developer (August 2025); Observed (September 2026) | [Gürtler, August 2025](https://www.transportfever3.com/news/dev-blog-episode-1-environment/), [But Why Tho, September 2026](https://butwhytho.net/2026/09/review-transport-fever-3-urban-games/) |
| 2 | **Take a seed.** A new one spreads the biomes in another way, under the same settings. With the old seed and new settings, "the basic geography of the map remains the same" | [Seeds](../../general/randomness.md) | Developer (July and August 2025) | [Gürtler, August 2025](https://www.transportfever3.com/news/dev-blog-episode-1-environment/), [Urban Games, video, July 2025](https://www.youtube.com/watch?v=vsML-WkcoSQ) |
| 3 | **Divide the map** into sub-biomes, such as water, hills and mountain ranges | [Regions first](../../specific/terrain/README.md#TERR-21) | Developer (August 2025) | [Gürtler, August 2025](https://www.transportfever3.com/news/dev-blog-episode-1-environment/) |
| 4 | **Make the heights.** Each sub-biome gets a heightmap of its own. They are combined by the division of step 3 | [Several kinds of land in one map](../../specific/terrain/README.md#TERR-3) | Developer (August 2025) | [Gürtler, August 2025](https://www.transportfever3.com/news/dev-blog-episode-1-environment/) |
| 5 | **Add rivers or volcanoes** "where they fit". By which test, the post doesn't say | Features placed on finished heights | Developer (August 2025) | [Gürtler, August 2025](https://www.transportfever3.com/news/dev-blog-episode-1-environment/) |
| 6 | **Spread the first trees, rocks** and other large decoration | [Objects after the terrain](../../specific/terrain/README.md#TERR-9) | Developer (August 2025) | [Gürtler, August 2025](https://www.transportfever3.com/news/dev-blog-episode-1-environment/) |
| 7 | **Dress the ground.** A material is chosen from the heights and the biomes, by a graph like the one for the terrain. It brings its own small plants and stones. It changes when the land changes during play | [Fields handed on](../../specific/terrain/README.md#TERR-12) | Developer (August 2025) | [Gürtler, August 2025](https://www.transportfever3.com/news/dev-blog-episode-1-environment/) |
| 8 | **Put in towns, industries and roads.** Industries go into fitting biomes. The rest is known only as a list of what the second game's generator could fill in | Placement by region | Developer (May 2019, August 2025) | [Urban Games, video, May 2019](https://www.youtube.com/watch?v=pQ-j30eACeY), [Gürtler, August 2025](https://www.transportfever3.com/news/dev-blog-episode-1-environment/) |
| 9 | **Let towns grow.** Each person and each item that arrives gives a town experience points. At a target it rises by a level, from hamlet to metropolis. Bad ratings slow this down | [Growth by levels](#what-makes-a-town-grow) | Developer (March 2026) | [Urban Games, video, March 2026](https://www.youtube.com/watch?v=09WJsb-N_04) |
| 10 | **Let industries come.** They appear in suitable biomes "when there is enough demand", quarries in mountains and refineries near water | Placement during play | Developer (July 2026) | [Urban Games, video, July 2026](https://www.youtube.com/watch?v=tdmumafIwwY) |

### From a stack to a graph

The generator was built anew at least once, and what the player may set has grown with it.

| | How the map is made | Water and mountains | Source |
| --- | --- | --- | --- |
| Train Fever, 2012 to 2016 | A prototype of 2012 already had randomly generated towns. The last update, in 2016, added maps from height pictures and "predefined seeds" | Unknown | [Basil Weber, video, October 2012](https://www.youtube.com/watch?v=fvO4I9mIOaw), [Urban Games on Steam, February 2016](https://store.steampowered.com/news/app/304730/view/2900837329928183044) |
| Transport Fever, 2016 | Random terrain again, with a choice such as flat or hilly | "Flat" still had mountains | [Steam, Transport Fever](https://store.steampowered.com/app/446800/), [players, March 2017](https://steamcommunity.com/app/446800/discussions/0/135512305401428235/) |
| Transport Fever 2, 2019 | A stack of layers, "similar to layers in photo editing software" | Settings for mountains, canyons, forests and the water level, in a preview. On temperate maps, writes a player, a river with "some bloated areas" was the most one could get for a lake | [Gürtler, August 2025](https://www.transportfever3.com/news/dev-blog-episode-1-environment/), [Gamepressure, July 2019](https://www.gamepressure.com/editorials/transport-fever-2-preview-hope-for-the-railroad/z1197), [a player, December 2024](https://steamcommunity.com/app/1066780/discussions/0/4635989156416290255/) |
| Transport Fever 3, 2026 | A graph of nodes | Seas, lakes, fjords, swamps, gorges and volcanoes, by climate | [Gürtler, August 2025](https://www.transportfever3.com/news/dev-blog-episode-1-environment/), [Urban Games, video, July 2025](https://www.youtube.com/watch?v=vsML-WkcoSQ) |

A stack and a graph differ in what a step may know. In a picture made of layers, each layer lies on the one below. In a graph, a step can take in the result of any earlier one. The post gives this as the gain: more data can be "forwarded, recomputed and shared" between the stages ([Gürtler, August 2025](https://www.transportfever3.com/news/dev-blog-episode-1-environment/)). The ground of step 7 is an example. Two places at the same height can look different, because the step also knows the biome.

It also brought a tool. The editor for the graph sits inside the map editor. One starts with nothing or changes one of the climates, runs a part alone to see what it makes, and tries the whole without starting the game again. What the studio developed for its own maps, everybody gets ([Gürtler, August 2025](https://www.transportfever3.com/news/dev-blog-episode-1-environment/)).

### What "engineered" means

"Historically, our map generator did a good job at making different environments, but there were very clear similarities between them. This came out of the map generator being *engineered*", says Sam Bennett of Urban Games ([GamingBolt, June 2025](https://gamingbolt.com/transport-fever-3-interview-new-features-new-industries-new-environments-and-more)). A player puts it more bluntly: Transport Fever 2 offered several settings, but "all maps had a very 'samey' look" ([a player, December 2025](https://steamcommunity.com/app/3493540/discussions/0/686365798279686983/)). A reviewer had seen it at the release: "not very diverse territories" ([Gamepressure, December 2019](https://www.gamepressure.com/editorials/reviews/transport-fever-2-review-good-sim-poor-tycoon/z520c)).

What did the studio change? The sources name three things:

- **Who decides.** The engineers had led the work, now the designers do ([GamingBolt, June 2025](https://gamingbolt.com/transport-fever-3-interview-new-features-new-industries-new-environments-and-more)). The nodes let the art team bring "visual and emotional value" into the maps, and let designers tune what matters for play ([Urban Games, video, July 2025](https://www.youtube.com/watch?v=vsML-WkcoSQ)).
- **What the model is.** The new maps follow "how geography works in reality". Temperate land falls from high mountains to fields and woods near the sea. In dry land erosion works differently, so mountains and rivers are handled differently there ([GamingBolt, June 2025](https://gamingbolt.com/transport-fever-3-interview-new-features-new-industries-new-environments-and-more)).
- **What changes from map to map.** The seed shifts the mix of sub-biomes, "making the result less predictable" ([GamingBolt, June 2025](https://gamingbolt.com/transport-fever-3-interview-new-features-new-industries-new-environments-and-more)). In 2017 a player had suggested something like it: hilliness for single regions, instead of one value for the whole map ([players, March 2017](https://steamcommunity.com/app/446800/discussions/0/135512305401428235/)).

Neither an engineer nor a designer is a method, of course. Our reading is that the third point does most of the work. If hills, water and flat land are mixed evenly everywhere, a new seed moves them around and the map feels the same. If they come in regions, a new seed changes which region lies next to which.

Has it worked? In the first days after the release one player found the maps "a lot better", with rivers that cut into cliffs. Another called the generator "garbage", with rivers too small and too jagged. A third couldn't get a dry map without lakes, "no matter what the slider is to" ([players, October 2026](https://steamcommunity.com/app/3493540/discussions/0/588439235122610471/)). So the land has changed. That everybody likes it more can't be said.

### Where a railway finds its way

A train climbs badly, and a station needs level ground. Does the generator make sure that a track fits? No source says so. The games put the tools into the player's hand instead. A track in Transport Fever follows the contours of the land, or the player sets the slope and the ground is changed to match. Then there are bridges and tunnels ([Urban Games, video, June 2016](https://www.youtube.com/watch?v=Ecxe7TzbhBc)). So hardly any line is impossible. It is only expensive. What the land does is set the price:

| Land | What it means for a line | Source |
| --- | --- | --- |
| River banks on temperate maps, before 2026 | A ready-made railway. One could build "along every river bank" without a thought for slopes. Players say why: all water lay at one height | [Urban Games, video, July 2025](https://www.youtube.com/watch?v=vsML-WkcoSQ), [a player, December 2024](https://steamcommunity.com/app/1066780/discussions/0/4635989156416290255/), [a player, December 2025](https://steamcommunity.com/app/3493540/discussions/0/686365798279686983/) |
| River banks, 2026 | Lakes and side rivers interrupt them | [Urban Games, video, July 2025](https://www.youtube.com/watch?v=vsML-WkcoSQ) |
| Mountains, 2017 | Scenery. Towns and industries stood in the valleys, and one could reach everything by going round the mountains | [players, March 2017](https://steamcommunity.com/app/446800/discussions/0/135512305401428235/) |
| Plateaus and gorges, 2026 | Rivers cut steep gorges into the plateaus of the dry climate. One looks for a ramp, takes a long way round, or pays for a very large bridge | [Gürtler, August 2025](https://www.transportfever3.com/news/dev-blog-episode-1-environment/) |
| Swamps, 2026 | Often closed to ships, and a railway needs expensive bridges or dams. Roads become winding | [Gürtler, August 2025](https://www.transportfever3.com/news/dev-blog-episode-1-environment/) |
| Islands, 2026 | Railways are "almost impossible", so ships and helicopters carry the goods | [Gürtler, August 2025](https://www.transportfever3.com/news/dev-blog-episode-1-environment/) |

The first and the third row show the same gap. Land is only difficult if the easy way round is gone and if something lies behind it. In 2017 a player who wanted a challenge was disappointed: "everything of relevance" stayed on flat ground ([players, March 2017](https://steamcommunity.com/app/446800/discussions/0/135512305401428235/)). That makes sense for the towns, which need room. Another player saw the other side of it: on a "flat" map every town sat between hills, with no room for a station ([players, March 2017](https://steamcommunity.com/app/446800/discussions/0/135512305401428235/)). In the third game quarries appear in the mountains ([Urban Games, video, July 2026](https://www.youtube.com/watch?v=tdmumafIwwY)). That gives a railway a reason to go up there.

The price of changing the land has risen as well. In a preview of Transport Fever 3, draining a swamp near a town cost its goodwill, and two demolished houses took the reputation to zero, which the tester found too harsh ([Digitec, February 2026](https://www.digitec.ch/en/page/testing-transport-fever-3-the-writings-on-the-wall-for-chock-a-block-roads-41584)). Bennett asks whether one builds straight ahead or works "with the contours of the land" ([Urban Games, video, July 2025](https://www.youtube.com/watch?v=vsML-WkcoSQ)). It is a rule of play that makes the generated land count. The generator doesn't have to do anything for it.

Whether rivers may lie at different heights now, no source says. Readers asked about it under the blog post. A gorge through a plateau would fit water that still lies at one height, but that is only our guess ([Gürtler, August 2025](https://www.transportfever3.com/news/dev-blog-episode-1-environment/)).

### Far apart and next door

A town wants planks. The sawmill stands nearby in a dense forest, but its logs come from the other end of the map. A player reported this on the day after the release ([players, September 2026](https://steamcommunity.com/app/3493540/discussions/0/588439235122499349/)). The complaint is old. In Transport Fever 2 a player found four farms, in 2020, in one corner of a map and everybody who needed grain in the opposite one. An answer in the same thread says the contrary: on every map a farm and a food factory had stood almost on top of the town ([players, March 2020](https://steamcommunity.com/app/1066780/discussions/0/2147595112902780052/)). How can both be right?

Suppose that the generator drops each site at random, without looking at the others. Some players believe this. One adds that sites keep a distance that depends on how many there are to be ([players, September 2026](https://steamcommunity.com/app/3493540/discussions/0/588439235122499349/)). No maker has confirmed either. We put equal numbers of factories and farms on an empty square of 16,384 metres. Then we measured, for one town, the way to the nearest factory and on to its nearest farm. The calculation is this page's, with 40,000 maps for each row; the size of the square is that of the largest normal map ([All Things How, October 2026](https://allthings.how/transport-fever-3-how-to-unlock-the-megalomaniac-and-gigantomaniac-maps/)).

| Factories and farms, each | One town in ten has at most | Half have at most | One in ten has more than | The size of the map is from |
| --- | --- | --- | --- | --- |
| 2 | 6.6 km | 12.2 km | 18.8 km | [All Things How, October 2026](https://allthings.how/transport-fever-3-how-to-unlock-the-megalomaniac-and-gigantomaniac-maps/) |
| 4 | 4.6 km | 8.6 km | 13.7 km | [All Things How, October 2026](https://allthings.how/transport-fever-3-how-to-unlock-the-megalomaniac-and-gigantomaniac-maps/) |
| 8 | 3.3 km | 6.0 km | 9.7 km | [All Things How, October 2026](https://allthings.how/transport-fever-3-how-to-unlock-the-megalomaniac-and-gigantomaniac-maps/) |
| 16 | 2.3 km | 4.2 km | 6.8 km | [All Things How, October 2026](https://allthings.how/transport-fever-3-how-to-unlock-the-megalomaniac-and-gigantomaniac-maps/) |

The lucky town and the unlucky one differ by almost a factor of three in every row. Now take twelve towns and four of each site. On 99% of such maps some town has a chain of 9 km or more, and on about 20% some other town has one of 3 km or less at the same time. Nobody has to spread the sites on purpose. Pure chance makes the hopeless town and the easy one, often on one map.

The demo plays this through with fields, mills and villages that want bread. It has fewer villages than the map in the sum above and keeps sites a little apart, so its chances are milder: in 26 of 100 draws one village is hopeless and another dull. More sites don't cure it. They only trade hopeless villages for dull ones.

<div class="demo" data-demo="the-mill-at-the-other-end" data-step="2" data-steps="1-4" markdown>

[Interactive demo: The mill at the other end of the valley, steps 1 to 4](../../demos/the-mill-at-the-other-end.html#step=2&steps=1-4)

</div>

More sites help, but only slowly: four times as many halve the way. And they crowd the land. One player keeps industries at the minimum because at higher settings trains have to wriggle around them ([players, March 2020](https://steamcommunity.com/app/1066780/discussions/0/2147595112902780052/)). The makers have added other ways out:

- **Let time repair it.** Since a large update in 2022, Transport Fever 2 can let new industries appear and unused ones vanish ([Urban Games, video, May 2022](https://www.youtube.com/watch?v=CcefDk950Fs)).
- **Ask the land.** In Transport Fever 3 each industry looks for its biome ([Urban Games, video, July 2026](https://www.youtube.com/watch?v=tdmumafIwwY)). That makes a place look right. It doesn't bring the forest and the sawmill together, as the plank story shows ([players, September 2026](https://steamcommunity.com/app/3493540/discussions/0/588439235122499349/)).
- **Let the player ask.** One can prospect for an industry within the land of a town, and it has a chance to appear there ([But Why Tho, September 2026](https://butwhytho.net/2026/09/review-transport-fever-3-urban-games/)).

Three findings of the demo bear on this list. Sites on their own kind of land help only if the two kinds lie side by side. A scout who looks for a new field should look near the mill and not near the hungry village: that saves 84 of 100 hopeless villages instead of 26. And one site that the generator itself moves after the draw makes 92 of 100 valleys fit.

<div class="demo" data-demo="the-mill-at-the-other-end" data-step="8" data-steps="5-8" markdown>

[Interactive demo: The mill at the other end of the valley, steps 5 to 8](../../demos/the-mill-at-the-other-end.html#step=8&steps=5-8)

</div>

The first large update of Transport Fever 3, in December 2026, adjusted the spawning of industries once more. The announcement doesn't say how ([Urban Games on Steam, December 2026](https://store.steampowered.com/news/app/3493540/view/702160837624726590)).

### A town from a thesis

Basil Weber wanted to make a better Transport Tycoon since the age of 15. They studied computer science at ETH Zurich, with a focus on graphics, and began Train Fever together with their brother Urban. The master's thesis then solved one problem of the game: "how to simulate cities and make them grow dynamically" ([GamesMarkt, December 2025](https://www.gamesmarket.global/urban-games-largely-self-financed-25-million-budget-for-transport-fever-3/)). A colleague adds that the idea of the game was older, but that only this simulation showed them that they could make it ([Automaton, October 2026](https://automaton-media.com/en/interviews/transport-fever-3-developers-sit-down-with-the-creators-of-the-a-train-series-for-a-railway-geek-out/)).

The thesis itself we didn't find. But in 2009 Basil Weber published a paper on growing cities with three researchers, and it thanks Urban Weber ([Weber et al., 2009](https://cgl.ethz.ch/Downloads/Publications/Papers/2009/Web09/Web09.pdf)). That the game's towns stand on this work is our reading. The paper's system is a research program, and the games needn't work like it. Its steps:

| Step in the paper | What happens | Source |
| --- | --- | --- |
| 1. Lengthen the streets | First the main streets, then small ones in the areas between them. A crossing is drawn at random, more likely near a centre of growth. It sends out a new street, straight or to the side, in an organic, a grid or a radial pattern | [Weber et al., 2009](https://cgl.ethz.ch/Downloads/Publications/Papers/2009/Web09/Web09.pdf), section 3.1 |
| 2. Fit them to the land | A street bends until it isn't too steep, stops at water, and snaps to a crossing nearby. What still doesn't fit is thrown away | [Weber et al., 2009](https://cgl.ethz.ch/Downloads/Publications/Papers/2009/Web09/Web09.pdf), section 3.1 |
| 3. Count the traffic | People travel to places that are near and full of others. A right-angled turn counts like 500 metres of straight road | [Weber et al., 2009](https://cgl.ethz.ch/Downloads/Publications/Papers/2009/Web09/Web09.pdf), section 3.2 |
| 4. Build what is needed | A new street is only a plan. It is built when enough traffic would use it | [Weber et al., 2009](https://cgl.ethz.ch/Downloads/Publications/Papers/2009/Web09/Web09.pdf), section 3.2 |
| 5. Find a use for each lot | Again and again a lot is drawn at random and tries another use, such as housing or industry. The change stays if it makes the city better, and sometimes when it makes it worse | [Weber et al., 2009](https://cgl.ethz.ch/Downloads/Publications/Papers/2009/Web09/Web09.pdf), section 4.1 |
| 6. Cut the lots | Blocks are split again and again, into larger lots for industry than for housing | [Weber et al., 2009](https://cgl.ethz.ch/Downloads/Publications/Papers/2009/Web09/Web09.pdf), sections 4.1 and 5.1 |
| 7. Build and replace | The price of the land gives the floor space, and so the number of floors. Old buildings on land that has become dear are more likely to be replaced | [Weber et al., 2009](https://cgl.ethz.ch/Downloads/Publications/Papers/2009/Web09/Web09.pdf), sections 5.2 to 5.4 |

A town of 3,005 streets grew in 58 seconds, about one second for each step ([Weber et al., 2009](https://cgl.ethz.ch/Downloads/Publications/Papers/2009/Web09/Web09.pdf)). Weber later helped with a paper on [cutting blocks into lots](../../specific/cities/README.md) as well ([Vanegas et al., 2012](https://www.cs.purdue.edu/cgvlab/papers/aliaga/eg2012.pdf)).

In Train Fever the same ideas return in the words of a game. Land has a price, the price sets how densely it is built, and houses keep away from dirty industry ([Train Fever, Simulation](https://www.train-fever.com/game-info/simulation/)). One thing is different. The paper does without single persons, because this made it ten to a hundred times faster ([Weber et al., 2009](https://cgl.ethz.ch/Downloads/Publications/Papers/2009/Web09/Web09.pdf)). In the game every person is simulated, with a home and a workplace ([Train Fever, Simulation](https://www.train-fever.com/game-info/simulation/)). It has to be so, for these people are the passengers.

The demo builds a small town by the water with the rules of the paper. A weighted draw proposes a street, the land bends or refuses it, and people have to need it before it's built. Plots try other uses all the time. In step 6 the same shuffled town grows twice. The one that sometimes keeps a change for the worse ended better in all 100 towns that we tried. These are the rules of 2009, not those of the games, and nearly all numbers are ours.

<div class="demo" data-demo="a-town-that-nobody-planned" data-step="2" data-steps="1-8" markdown>

[Interactive demo: How a town builds itself, steps 1 to 8](../../demos/a-town-that-nobody-planned.html#step=2&steps=1-8)

</div>

### What makes a town grow

| Game | What drives growth | Can the player see it? | Source |
| --- | --- | --- | --- |
| Train Fever | The more workplaces, shops and leisure people can reach in limited time, the more their address is worth and the denser it is built. A trip may take 20 minutes at most, with the walk, the ride and an average wait. Delivered goods are a bonus | Hardly. The studio had to explain that growth is "not random nor predefined" | [Train Fever, Simulation](https://www.train-fever.com/game-info/simulation/), [Urban Games, December 2015](https://www.train-fever.com/) |
| Transport Fever | Rising land value near a station brings new buildings. Commercial districts want tools, food and goods, industrial ones want building material, machines and fuel | Districts in three colours | [Urban Games, video, October 2016](https://www.youtube.com/watch?v=ORyvsoKiaE0) |
| Transport Fever 2, as players describe it | A target size: the size at the start, raised by percentages for connections and goods, lowered for full stations, jams and emissions. The town stops growing at the target | A list of percentages in the town's window | [players, 2019 to 2023](https://steamcommunity.com/app/1066780/discussions/0/3963662566183381517/) |
| Transport Fever 3 | Points for each passenger and each item, which lift a town through levels, "from small hamlet to large metropolis". Unhappy passengers, late goods, jams, noise and pollution slow it down | Ratings in green, yellow and red | [Urban Games, video, March 2026](https://www.youtube.com/watch?v=09WJsb-N_04), [Urban Games, video, September 2026](https://www.youtube.com/watch?v=yrDfByRhl6Q) |

No source gives a formula for the first row. The demo builds a small town with numbers of its own, in which every place is worth what lies within 15 minutes on foot. The town's demand says how many new homes come each year, and value and luck together say where.

<div class="demo" data-demo="how-far-is-a-quarter-of-an-hour" data-step="2" data-steps="1-5" markdown>

[Interactive demo: How far is a quarter of an hour?, steps 1 to 5](../../demos/how-far-is-a-quarter-of-an-hour.html#step=2&steps=1-5)

</div>

The way of Transport Fever 2 can be checked with a pencil. A player gives an example: a base of 160 people and 800% on top make 160 + 160 × 8 = 1,440 ([players, October 2023](https://steamcommunity.com/app/1066780/discussions/0/3879346999825598874/)). By this account the base never grows. Another player had seen it rise by half in 150 years ([players, 2019 to 2023](https://steamcommunity.com/app/1066780/discussions/0/3963662566183381517/)). Either way, a town that starts small stays small unless its percentages are very high. Goods alone give at most 200% ([Urban Games, video, May 2022](https://www.youtube.com/watch?v=CcefDk950Fs)), which would be 480 people here. The rest has to come from places that people can reach, and these are other towns. How many lie nearby is up to the map generator, or to a player who drops extra towns next to the first. One who did that got more growth than from hours of work on supply chains, and it "kind of sucked the air out of the game" ([players, 2019 to 2023](https://steamcommunity.com/app/1066780/discussions/0/3963662566183381517/)).

So a rule for growth and a rule for placing towns belong together, even if they are written in different parts of the program. Train Fever's limit of 20 minutes works the same way. It turns every distance on the map into a yes or a no ([Urban Games, December 2015](https://www.train-fever.com/)).

How much does the distance matter? In the demo's model two villages 4 minutes apart have about 840 homes after a hundred years, and 32 minutes apart about 290, hardly more than two lone villages. That holds because more neighbours are always better there. With limited places in every shop, much less of the effect was left in a trial.

<div class="demo" data-demo="how-far-is-a-quarter-of-an-hour" data-step="7" data-steps="6-7" markdown>

[Interactive demo: How far is a quarter of an hour?, steps 6 to 7](../../demos/how-far-is-a-quarter-of-an-hour.html#step=7&steps=6-7)

</div>

Over the four games a hidden calculation became a set of gauges. That is our summary. In Train Fever the value of land did the work, and the studio had to tell players that growth isn't chance. In Transport Fever 3 one reads in the town's window what is wrong. The reward has changed too. In the second game one always had enough money at some point, and then "the game gets boring", says Nicolas Heini of the studio ([Digitec, November 2025](https://www.digitec.ch/en/page/trains-goals-and-future-plans-visiting-urban-games-in-schaffhausen-40144)). Now the growth of the towns is the aim, and money the means ([Urban Games, video, September 2026](https://www.youtube.com/watch?v=yrDfByRhl6Q)). Not everybody enjoys it. For one player the pollution eats up the growth that the deliveries bring ([players, October 2026](https://steamcommunity.com/app/3493540/discussions/0/588440437425970415/)).

### What players say about the towns

| Complaint | Which game | Source |
| --- | --- | --- |
| They look like a "'noise' of generated buildings, slapped on randomly generated lines of roads". Others in the thread find them fine | The earlier ones, and pictures of the third before its release | [players, September 2025](https://steamcommunity.com/app/3493540/discussions/0/594034910828796564/) |
| Houses turn up among factories. Some players tear them down by hand until the quarter is pure | Transport Fever | [players, September 2025](https://steamcommunity.com/app/3493540/discussions/0/594034910828796564/) |
| On a slope the doors hang in the air, and gardens cut into the next plot like terraces | Transport Fever 2 | [players, March 2026](https://steamcommunity.com/app/3493540/discussions/0/804594822447953019/) |
| A player's fast road is turned into a town street with houses. As a fence against it, some lay railway tracks beside the road | Transport Fever | [players, November 2018](https://steamcommunity.com/app/446800/discussions/0/1752358461535070418/) |

The last row is about who owns the land. In Transport Fever 3 players can forbid the town to build on a chosen piece of ground, to keep it free for a road ([VGTimes, August 2026](https://vgtimes.com/vgtimes-interviews/165723-transport-fever-3-interview-gamescom.html)).

The houses themselves were once generated as well. Train Fever made them while the game ran, and promised: "you will never see the same building twice" ([Train Fever, Simulation](https://www.train-fever.com/game-info/simulation/)). For Transport Fever 2 the studio had them "completely" redesigned by a partner, vrbn studios, in the styles of three eras ([80 Level, September 2019](https://80.lv/articles/setting-up-industrial-area-for-transport-fever-2)). Whether the later games still put houses together from parts, no source says.

One plan didn't come off, as far as we can see. For the game after Train Fever the studio wanted a rival run by the computer. A student began with a program that plans bus lines through a town, with a genetic algorithm, but it was far from beating a person ([Kretschmar, project abstract](https://www.ost.ch/fileadmin/dateiliste/97_daten/abstracts/kretschmar.pdf)). In Transport Fever 2 a reviewer still missed an opponent ([Gamepressure, December 2019](https://www.gamepressure.com/editorials/reviews/transport-fever-2-review-good-sim-poor-tycoon/z520c)).

### What modders can write

The studio publishes documentation for its modding tools, but only the part on Train Fever's old website opened for us. It shows three ways to change a rule without touching the game's own files ([Train Fever, Scripting](https://www.train-fever.com/modding/developer/scripting/)):

- **Set a value** in one large table of settings, such as the price for raising the ground ([Train Fever, Scripting](https://www.train-fever.com/modding/developer/scripting/)).
- **Filter a list.** A function sees each vehicle, tree, building or industry, and says whether it belongs in this game ([Train Fever, Scripting](https://www.train-fever.com/modding/developer/scripting/)).
- **Change things as they load.** A function gets each file's data and hands it back altered. Several mods can do this one after the other, without one overwriting the other's file ([Train Fever, Scripting](https://www.train-fever.com/modding/developer/scripting/)).

Looks and names are choices by name. A mod can add another look for the terrain or another list of towns and streets, and the player picks one at the start ([Train Fever, Scripting](https://www.train-fever.com/modding/developer/scripting/)). Each saved game remembers which mods it uses ([Train Fever, Developer Info](https://www.train-fever.com/modding/developer/)). From 2015 on, more of the simulation was opened: how large a town starts, how fast it grows, and how large an industry may get ([Urban Games on Steam, September 2015](https://store.steampowered.com/news/app/304730/view/2900837329928183346), [February 2016](https://store.steampowered.com/news/app/304730/view/2900837329928183044)).

Transport Fever added buildings that are small programs. The file of a station names its options, and the game turns them into buttons. If the player clicks one, the script runs again and gives back another building, with more tracks or a roof ([Urban Games, video, June 2016](https://www.youtube.com/watch?v=Kr_X_PIpx_E)). In Transport Fever 2 players wrote map generators of their own, and one names a mod that could do lakes and coasts that the game's own couldn't ([a player, December 2024](https://steamcommunity.com/app/1066780/discussions/0/4635989156416290255/)). In Transport Fever 3 the graph itself is open to them. The studio hopes that they take it "in directions we hadn't even considered" ([Urban Games, video, July 2025](https://www.youtube.com/watch?v=vsML-WkcoSQ)).

### The editor keeps what the generator made

Transport Fever 2 brought a map editor. It takes over a generated map with everything on it, and after that land, coasts, towns and industries can be changed at any time, also years into a game. One can even go back to the generator and add or remove something there ([Urban Games, video, May 2019](https://www.youtube.com/watch?v=pQ-j30eACeY)). Two details are easy to miss:

- **The generated ground stays underneath.** Paint on the terrain can be wiped off "to get back to the generated state" ([Urban Games, video, May 2019](https://www.youtube.com/watch?v=pQ-j30eACeY)).
- **A road can be taken back.** Remove it, and the landscape returns. In the third game the trees come back too ([Urban Games, video, May 2019](https://www.youtube.com/watch?v=pQ-j30eACeY), [Urban Games, video, December 2025](https://www.youtube.com/watch?v=eyDKt6C1kC0)).

That works only if the game still knows, or can work out again, what was there. How it does that isn't told.

**What the sources don't say.** Which noise or other functions make the heights. What the nodes of the graph are called and how many there are. How a river finds its way, and whether it can run downhill now. How the generator picks a place for a town or an industry, which distances it keeps, and whether it tests that anything can be reached. How streets grow in any of the games. Whether the towns on a new map were grown by the rules that work during play. What a seed covers, and whether maps stay the same after an update. The names and numbers of the modding documentation of the second and third game.

## Family

The series is part of [the family of Transport Tycoon Deluxe](../families.md), as data from [lineage.csv](../lineage.csv). The sources speak of Transport Tycoon, the game of which Deluxe is the later version. The table on the page about [OpenTTD](../openttd/README.md#family) shows all of them.

## Versions

| Version | What changed in generation | Source |
| --- | --- | --- |
| Prototype of Train Fever, October 2012 | Randomly generated towns whose people travel to work | [Basil Weber, video, October 2012](https://www.youtube.com/watch?v=fvO4I9mIOaw) |
| Train Fever, 4 September 2014 | Random terrain, towns that develop, houses made by the program, no grid | [Steam, Train Fever](https://store.steampowered.com/app/304730/) |
| Train Fever, September 2015 and February 2016 | Starting size and growth of towns open to mods, maps from height pictures, fixed seeds | [Urban Games on Steam, September 2015](https://store.steampowered.com/news/app/304730/view/2900837329928183346), [February 2016](https://store.steampowered.com/news/app/304730/view/2900837329928183044) |
| Transport Fever, 8 November 2016 | Ships and planes, and stations as small programs | [Steam, Transport Fever](https://store.steampowered.com/app/446800/), [Urban Games, video, June 2016](https://www.youtube.com/watch?v=Kr_X_PIpx_E) |
| Transport Fever 2, 11 December 2019 | A generator with many more settings, three climates, a map editor | [Steam, Transport Fever 2](https://store.steampowered.com/app/1066780/), [Urban Games, video, May 2019](https://www.youtube.com/watch?v=pQ-j30eACeY) |
| Transport Fever 2, May 2022 | Industries that come and go, more wishes from larger towns | [Urban Games, video, May 2022](https://www.youtube.com/watch?v=CcefDk950Fs) |
| Transport Fever 3, 29 September 2026 | The graph of nodes, several biomes on one map, four climates, towns with levels and ratings | [Steam, Transport Fever 3](https://store.steampowered.com/app/3493540/), [Gürtler, August 2025](https://www.transportfever3.com/news/dev-blog-episode-1-environment/), [Urban Games, video, March 2026](https://www.youtube.com/watch?v=09WJsb-N_04) |
| Transport Fever 3, Update 1, 17 December 2026 | Spawning of industries adjusted. Industries, warehouses and stations fit their time better. On PC first | [Urban Games on Steam, December 2026](https://store.steampowered.com/news/app/3493540/view/702160837624726590) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Let a late step ask what an early one knew, such as the biome at a place, and don't hand on the finished picture alone. The studio left its stack of layers for this | [`TERR-12`](../../specific/terrain/README.md#TERR-12), [`TAX-21`](../../general/taxonomy.md#TAX-21) | [Gürtler, August 2025](https://www.transportfever3.com/news/dev-blog-episode-1-environment/) |
| Give the generator to those who judge the maps. They need a view of every step, a run of single parts and no restart. Then give players the same tool | [`TAX-9`](../../general/taxonomy.md#TAX-9), [`TAX-59`](../../general/taxonomy.md#TAX-59), [`TAX-80`](../../general/taxonomy.md#TAX-80) | [GamingBolt, June 2025](https://gamingbolt.com/transport-fever-3-interview-new-features-new-industries-new-environments-and-more), [Gürtler, August 2025](https://www.transportfever3.com/news/dev-blog-episode-1-environment/) |
| Vary what lies next to what, not only where the same mixture falls. There were several settings in Transport Fever 2, and to players the maps felt alike | [`TERR-3`](../../specific/terrain/README.md#TERR-3), [`TAX-6`](../../general/taxonomy.md#TAX-6) | [GamingBolt, June 2025](https://gamingbolt.com/transport-fever-3-interview-new-features-new-industries-new-environments-and-more), [a player, December 2025](https://steamcommunity.com/app/3493540/discussions/0/686365798279686983/), [players, March 2017](https://steamcommunity.com/app/446800/discussions/0/135512305401428235/) |
| Turn one setting with the same seed and look at the result. It should do what its name says: a dry map without lakes, if the player asks for one | [`TAX-57`](../../general/taxonomy.md#TAX-57), [`SEED-40`](../../general/randomness.md#SEED-40) | [Urban Games, video, July 2025](https://www.youtube.com/watch?v=vsML-WkcoSQ), [players, October 2026](https://steamcommunity.com/app/3493540/discussions/0/588439235122610471/) |
| Look for the piece of your land that solves the player's task for nothing. Here it was the river bank | [`DESIGN-31`](../../specific/game-design/README.md#DESIGN-31) | [Urban Games, video, July 2025](https://www.youtube.com/watch?v=vsML-WkcoSQ) |
| If hard land should matter, put something behind it or in it that players need. Mountains that one can walk around are scenery | [`TERR-48`](../../specific/terrain/README.md#TERR-48), [`DESIGN-42`](../../specific/game-design/README.md#DESIGN-42) | [players, March 2017](https://steamcommunity.com/app/446800/discussions/0/135512305401428235/), [Urban Games, video, July 2026](https://www.youtube.com/watch?v=tdmumafIwwY) |
| Don't draw sites that need each other as if they were strangers. Chance then makes hopeless and dull starts on one map. If you leave it to chance, look at the finished map and move a site or two, or give players a way to mend it | [`SEED-46`](../../general/randomness.md#SEED-46), [`TAX-19`](../../general/taxonomy.md#TAX-19) | [players, March 2020](https://steamcommunity.com/app/1066780/discussions/0/2147595112902780052/), [players, September 2026](https://steamcommunity.com/app/3493540/discussions/0/588439235122499349/), [But Why Tho, September 2026](https://butwhytho.net/2026/09/review-transport-fever-3-urban-games/) |
| If growth depends on what lies within reach, the spacing of your map is a setting for growth. Tune the two together, above all if more neighbours are always better | [Cities](../../specific/cities/README.md): no rule yet. [`CITY-22`](../../specific/cities/README.md#CITY-22) is about demand and place | [players, October 2023](https://steamcommunity.com/app/1066780/discussions/0/3879346999825598874/), [players, 2019 to 2023](https://steamcommunity.com/app/1066780/discussions/0/3963662566183381517/), [Urban Games, December 2015](https://www.train-fever.com/) |
| Show what drives a simulated town. If nobody sees the calculation, it can be taken for chance | [`DESIGN-32`](../../specific/game-design/README.md#DESIGN-32) | [Urban Games, December 2015](https://www.train-fever.com/), [Urban Games, video, September 2026](https://www.youtube.com/watch?v=yrDfByRhl6Q) |
| Keep the generated ground under what players paint and build, so that every change can be taken back | [`DENS-1`](../../general/density-functions.md#DENS-1). [`TAX-53`](../../general/taxonomy.md#TAX-53) looks at edits from the other side | [Urban Games, video, May 2019](https://www.youtube.com/watch?v=pQ-j30eACeY) |
