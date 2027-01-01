# Sparklite: the rooms move, the solved puzzles stay solved

*Sparklite* is an action adventure seen from above, in the manner of the older Zelda games. Ada, an engineer, crashes in the land of Geodia. Whenever she is knocked out, the land breaks up and its rooms are laid out anew, but she keeps nearly everything she has gained. It was made by Red Blue Games in Durham, North Carolina: the twins Edward and Lucas Rowe, and Kevin Mabie. It came out on 14 November 2019 ([Press kit](http://redbluegames.com/presskit/sparklite-presskit/), [Steam, Sparklite](https://store.steampowered.com/app/943140/Sparklite/)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

For somebody who builds generators, the layout is the lesser part. The makers have said more about something else: which content may come back in another place, and which may not. This page is short, because they haven't explained how the rooms are joined. In short:

- **The makers sorted content by one question: is it still fun when you know it?** Traps and fights may return. Rooms with a puzzle or a person keep their state for good ([Nintendo Everything, November 2019](https://nintendoeverything.com/interview-sparklite-dev-on-zelda-inspirations-art-style-possible-post-launch-additions-more/)).
- **A puzzle over several rooms didn't survive the shuffle.** Mirrors in different rooms were an idea for the desert, and stayed one ([Mirrors, July 2020](https://steamcommunity.com/app/943140/discussions/0/2793871682815957987/#c2798375980834677441)).
- **A collection that hangs on a draw takes long.** To meet all twenty of the mines called furnaces, a player needs at least 13 new worlds on average. The makers soon asked for less ([Twenty furnaces, November 2019](https://steamcommunity.com/app/943140/discussions/0/3356799628305699743/#c1661194811510532076), [our calculation](#how-our-numbers-were-made)).
- **Known rooms in a new order still look known.** Several reviewers felt that after a few defeats ([TheSixthAxis, December 2019](https://www.thesixthaxis.com/2019/12/03/sparklite-review/), [Cubed3, January 2020](https://www.cubed3.com/games/reviews/nintendo-switch/sparklite)).

## At a glance

| | | Source |
| --- | --- | --- |
| Made by and when | Red Blue Games, published by Merge Games at first. Windows, PlayStation 4, Xbox One and Nintendo Switch in November 2019, Linux in July 2020 (Developer) | [Noisy Pixel, October 2019](https://noisypixel.net/sparklite-interview/), [PlayStation Blog, November 2019](https://blog.playstation.com/2019/11/14/how-red-blue-went-indie-and-built-sparklite-lighting-up-ps4-today/), [Linux update, July 2020](https://steamcommunity.com/games/943140/announcements/detail/2500009902649119830) |
| Generates | The layout of a land of five regions, from rooms made by hand. In the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers) that's game space (our sorting; Developer) | [World-gens, May 2020](https://steamcommunity.com/app/943140/discussions/0/2254559285379017917/#c2254559285380369772), [Press kit](http://redbluegames.com/presskit/sparklite-presskit/) |
| When | Each time Ada is defeated, or the player ends the run. After a beaten boss the land stays as it is (Developer; Observed) | [World-gens, May 2020](https://steamcommunity.com/app/943140/discussions/0/2254559285379017917/#c2254559285380369772), [End run, November 2019](https://steamcommunity.com/app/943140/discussions/0/1640927981800430721/?ctp=2#c1661194916743151143), [Indie Game Website, November 2019](https://www.indiegamewebsite.com/2019/11/14/sparklite-guide-beginners-tips-tricks/) |
| Seed | We found no mention of one in the makers' update notes | [Update 1.5, February 2020](https://steamcommunity.com/games/943140/announcements/detail/1718623319872491695) |
| Approach | Rooms by people, their order by the program: [mixed authorship](../../general/taxonomy.md#how-a-generator-behaves-seven-axes) (our sorting; Developer) | [Shacknews film, October 2019](https://www.youtube.com/watch?v=BIogJuMF1V0) |

## Adopted references

- `7` [Interview: Sparklite dev on Zelda inspirations, art style, possible post-launch additions, more](https://nintendoeverything.com/interview-sparklite-dev-on-zelda-inspirations-art-style-possible-post-launch-additions-more/) (Edward Rowe in Nintendo Everything, 17 November 2019; Developer: interview): the fullest answer on what is random and what stays. **Start here.**
- `6` [The makers on puzzles and a procedural world](https://steamcommunity.com/app/943140/discussions/0/2793871682815957987/#c2798375980834677441) (Red Blue Games on the Steam forum, 22 July 2020; Developer): the mirror puzzle that didn't fit in, looking back after the release.
- `6` [Sparklite Interview – Going Rogue](https://gamingbolt.com/sparklite-interview-going-rogue) (Lucas Rowe in GamingBolt, 4 September 2019; Developer: interview): why there are no large generated dungeons.
- `6` [Sparklite - Gameplay Interview](https://www.youtube.com/watch?v=BIogJuMF1V0) (Lucas Rowe and Kevin Mabie, Shacknews, October 2019, video, 10 minutes; Developer, read as machine-made captions): rooms as a deck of cards, and the difficulty of rooms.
- `5` [January Update!](https://steamcommunity.com/games/943140/announcements/detail/1716368354765431196) (Red Blue Games, 10 January 2020; Developer): repairs that show how places are remembered.
- `5` [Sparklite Review: A Fresh, Imperfect Spin on Zelda](https://punishedbacklog.com/sparklite-review/) (David Silbert, The Punished Backlog, 1 December 2019; Observed): the clearest account of the shuffle from a player's side.

## Is it still fun the second time?

The makers liked the short sessions and surprises of roguelikes, and wanted the progress of an adventure as well ([GamingBolt, September 2019](https://gamingbolt.com/sparklite-interview-going-rogue)). So the same player meets the same rooms again and again. For many puzzles, says Edward Rowe, "once you know the solution the fun is over". The team took a Zelda game apart and asked which parts could stand alone in such a world ([Nintendo Everything, November 2019](https://nintendoeverything.com/interview-sparklite-dev-on-zelda-inspirations-art-style-possible-post-launch-additions-more/)):

| Part | What became of it | Evidence | Source |
| --- | --- | --- | --- |
| Tricky encounters with traps | Repeated, in *sinkholes*. Players don't know what they will get when they jump in | Developer, 2019 | [Nintendo Everything, November 2019](https://nintendoeverything.com/interview-sparklite-dev-on-zelda-inspirations-art-style-possible-post-launch-additions-more/) |
| Elaborate challenges, and people to meet | *Event rooms*. The game remembers their state "across plays" | Developer, 2019 | [Nintendo Everything, November 2019](https://nintendoeverything.com/interview-sparklite-dev-on-zelda-inspirations-art-style-possible-post-launch-additions-more/) |
| Large dungeons with a chain of puzzles | Left out. The makers didn't want to take on generating their "elegant progression". Small puzzles that don't bore the second time take their place | Developer, 2019 | [GamingBolt, September 2019](https://gamingbolt.com/sparklite-interview-going-rogue) |
| Puzzles that teach a new tool | *Vaults*, designed by Lucas Rowe over many days. There's one in each region, and each is done once | Developer; Observed (one, once) | [Vaults, September 2019](https://steamcommunity.com/games/943140/announcements/detail/1607145907281102894), [TheGamer, November 2019](https://www.thegamer.com/sparklite-things-wish-knew-before-starting/) |
| Puzzles over several rooms | Left out. In the desert a beam was to go from room to room over mirrors. With a procedural world that is "a nightmare", and within one screen it was less engaging | Developer, 2020 | [Mirrors, July 2020](https://steamcommunity.com/app/943140/discussions/0/2793871682815957987/#c2798375980834677441) |

Keys had the same trouble. Bombs and similar *widgets* open secret places, but they are lost with each defeat, and having to find the right one by luck on every trip would annoy. So the *gadgets*, which are kept, took over that part ([Gadgets, May 2020](https://steamcommunity.com/app/943140/discussions/0/4120176169364435374/#c2254560552289069005)).

## What is told about the layout

No source gives the steps of the generator. These are its parts, as far as they are known.

| Part | What is told | Evidence | Source |
| --- | --- | --- | --- |
| Room | Fills the screen. The makers couldn't zoom out, because players would see into neighbouring rooms. Rooms are mended and added one by one, so we take them to be made by hand | Developer | [Full screen, February 2020](https://steamcommunity.com/app/943140/discussions/0/1745643424482668658/#c1753525328598254215), [Neighbouring rooms, December 2019](https://steamcommunity.com/app/943140/discussions/0/1744512030850120524/#c1755771741306728759), [Linux update, July 2020](https://steamcommunity.com/games/943140/announcements/detail/2500009902649119830) |
| Draw | Like "drawing a new card from a deck". Rooms have a difficulty, so that no hard one comes right at the start | Developer, before the release | [Shacknews film, October 2019](https://www.youtube.com/watch?v=BIogJuMF1V0) |
| Name of a room | One repair names "FH_DeadEnd_S_ClawFisherEmbedded". We read that as region, kind of room, open side and content. FH may be the Foothills, which another post mentions | Developer; the meaning is our reading | [January update, January 2020](https://steamcommunity.com/games/943140/announcements/detail/1716368354765431196), [Titan Tactics, November 2019](https://steamcommunity.com/games/943140/announcements/detail/1618409350697307462) |
| Size | One review counts a grid of 17 × 10, another about 20 rooms in each region. If both are right, five regions fill about 100 of 170 places (our calculation) | Observed | [RPGamer, November 2019](https://rpgamer.com/review/sparklite-review/), [Nintendo World Report, November 2019](https://www.nintendoworldreport.com/review/51981/sparklite-switch-review) |
| Regions | Always in the same direction: grassland where the player starts, forest to the east, swamp to the south, desert to the west, mountains to the north | Observed | [TechArx, November 2019](https://techarx.com/sparklite-review-ps4/), [8 Bit Horse, November 2019](https://8bithorse.blogspot.com/2019/11/sparklite.html) |
| Start | The same anchor point in the grassland each time | Observed | [Nintendo World Report, November 2019](https://www.nintendoworldreport.com/review/51981/sparklite-switch-review) |
| Way onward | Each beaten boss gives the ability that opens the next region. So what is needed to get on doesn't hang on the draw (our reading) | Observed | [RPGamer, November 2019](https://rpgamer.com/review/sparklite-review/), [Indie Game Website, November 2019](https://www.indiegamewebsite.com/2019/11/14/sparklite-guide-beginners-tips-tricks/) |

A new world isn't quite the same set again. Some rooms turn up elsewhere, others are missing, and new ones stand in for them ([Punished Backlog, December 2019](https://punishedbacklog.com/sparklite-review/)).

## What a defeat changes

| Thing | After a defeat | Evidence | Source |
| --- | --- | --- | --- |
| Money, patches (upgrades), plans for gadgets | Stay | Developer | [End run, November 2019](https://steamcommunity.com/app/943140/discussions/0/1640927981800430721/?ctp=2#c1661194916743151143) |
| Widgets (items to use up) | Lost | Developer | [End run, November 2019](https://steamcommunity.com/app/943140/discussions/0/1640927981800430721/?ctp=2#c1661194916743151143) |
| Bosses | Stay beaten | Observed | [RPGamer, November 2019](https://rpgamer.com/review/sparklite-review/) |
| Chests with patches | Patches lie in fixed places while the maps change: in certain rooms, as we read it. An opened chest is still open where it turns up again | Developer (publisher); Observed | [Patches, November 2019](https://steamcommunity.com/app/943140/discussions/0/3356799628313661868/#c1661194811510756993), [TheGamer, November 2019](https://www.thegamer.com/sparklite-things-wish-knew-before-starting/) |
| Furnaces (mines full of enemies) | Drawn again: each region has four, and which one is loaded is random | Developer | [Twenty furnaces, November 2019](https://steamcommunity.com/app/943140/discussions/0/3356799628305699743/#c1661194811510532076), [Which furnace, February 2020](https://steamcommunity.com/app/943140/discussions/0/2823131412460695897/#c2823131412462783862) |
| Beats (small singing creatures to collect) | Ten in each region. Not all are there each time, and one may need "a very specific room" | Developer (publisher) | [Ten beats, November 2019](https://steamcommunity.com/app/943140/discussions/0/3356799628318870303/#c3356799628320409704), [Last beat, December 2019](https://steamcommunity.com/app/943140/discussions/0/3356799628318870303/?ctp=3#c1755771866735965127) |
| Margo and Pogo, two explorers who lost each other | Apart again, unless both were found before | Developer | [Meet Pogo, September 2019](https://steamcommunity.com/games/943140/announcements/detail/1613900039347881017) |

A single world can't be explored to the last room, Mabie wrote, except perhaps near the end, when all abilities are there ([World-gens, May 2020](https://steamcommunity.com/app/943140/discussions/0/2254559285379017917/#c2254559285380369772)).

## A collection that hangs on a draw

One achievement asked for all twenty furnaces. In the first week players wondered whether it was broken. The publisher's account explained the draw and announced an easier goal: all furnaces on one map. On 25 November the condition had changed ([Twenty furnaces, November 2019](https://steamcommunity.com/app/943140/discussions/0/3356799628305699743/#c1661194811510532076), [Three or four, November 2019](https://steamcommunity.com/app/943140/discussions/0/1661194916745981233/)).

How long would the first version take, if every world has one furnace in each region, and the player clears them all?

| Goal | Worlds needed, on average | Nine of ten players are done after | Source |
| --- | --- | --- | --- |
| All four furnaces of one region | 8.3 | 13 | [our calculation](#how-our-numbers-were-made) |
| All twenty | **13.2** | **19** | [our calculation](#how-our-numbers-were-made) |
| All twenty, if the draw left out beaten ones | 4 | 4 | [our calculation](#how-our-numbers-were-made) |

In the demo, hot springs take the place of the mines, and a family of capybaras wants to bathe in all twenty. Steps 3 to 5 show where the long wait comes from, and step 7 tries the draw that leaves out what is done:

<div class="demo" data-demo="the-last-hot-spring" data-step="5" data-steps="1-8" markdown>

[Interactive demo: Why the last of twenty stamps takes so long, steps 1 to 8](../../demos/the-last-hot-spring.html#step=5&steps=1-8)

</div>

Real players need more. They can't enter every region at first, and one player counted only three or four furnaces in a world ([Three or four, November 2019](https://steamcommunity.com/app/943140/discussions/0/1661194916745981233/)).

The beats had the same fault. One player came back from eleven trips to the mountains with four ([Eleven trips, November 2019](https://steamcommunity.com/app/943140/discussions/0/3356799628321466077/#c1661194811509070942)). Since then the map shows how many beats this world holds, and they come more often ([Winter update, December 2019](https://steamcommunity.com/games/943140/announcements/detail/1716366446329952511), [January update, January 2020](https://steamcommunity.com/games/943140/announcements/detail/1716368354765431196)).

## What went wrong, and what was changed

| When | What changed in the world (Developer) | Source |
| --- | --- | --- |
| November and December 2019 | Walls no longer stand on top of caves and block them. A beat stuck under a chest was moved. The menu got a way to end a run, "to re-roll the world". Before, players let themselves be knocked out | [Winter update, December 2019](https://steamcommunity.com/games/943140/announcements/detail/1716366446329952511), [End run, November 2019](https://steamcommunity.com/app/943140/discussions/0/1640927981800430721/?ctp=2#c1661194916743151143) |
| January 2020 | Beats come more often. One puzzle now keeps its state "across plays", and a buried chest can't be dug up again and again any more | [January update, January 2020](https://steamcommunity.com/games/943140/announcements/detail/1716368354765431196) |
| 1.5, February 2020 | A casual mode with more places to dig. A harder mode in which the player starts with all plans, so the vaults are left out of the world | [Update 1.5, February 2020](https://steamcommunity.com/games/943140/announcements/detail/1718623319872491695) |
| July 2020 | Several new forest rooms, "to improve general feel of the zone". A ledge, a pit and a tile in single rooms mended | [Linux update, July 2020](https://steamcommunity.com/games/943140/announcements/detail/2500009902649119830) |

## What players saw

- **Easy to find one's way.** Since the regions keep their direction, a reviewer never struggled to find the one they wanted ([God is a Geek, November 2019](https://godisageek.com/reviews/sparklite-review/)).
- **Soon familiar.** One found the range of set-ups "disappointingly narrow", another saw the "same handful of room designs" ([TheSixthAxis, December 2019](https://www.thesixthaxis.com/2019/12/03/sparklite-review/), [Cubed3, January 2020](https://www.cubed3.com/games/reviews/nintendo-switch/sparklite)).
- **The locked chest is gone.** Some chests need a gadget that the player doesn't have yet. On the next trip that room may be missing, and one player tells of waiting two or three worlds more ([HonestGamers, March 2020](https://www.honestgamers.com/14693/switch/sparklite/review.html)).

A player told the makers that generated maps had held back their puzzles. "You hit the nail on the head", they answered ([Mirrors, July 2020](https://steamcommunity.com/app/943140/discussions/0/2793871682815957987/#c2798375980834677441)).

## Relatives

Mabie names [Rogue Legacy](../rogue-legacy/README.md) as a model for keeping progress after a defeat ([The Escapist, October 2019](https://www.escapistmagazine.com/sparklite-is-a-roguelike-that-uses-permalife-to-make-you-want-to-try-again/)). Edward Rowe adds [FTL](../ftl/README.md) and [The Binding of Isaac](../the-binding-of-isaac/README.md) as games they played at the time ([Nintendo Everything, November 2019](https://nintendoeverything.com/interview-sparklite-dev-on-zelda-inspirations-art-style-possible-post-launch-additions-more/)). [Chasm](../chasm/README.md) took the other way: one generated world that stays for the whole game.

## What the sources don't say

- **How rooms are joined.** Neither the interviews nor the notes tell what happens when no room fits, or how a way to each boss is made sure ([Shacknews film, October 2019](https://www.youtube.com/watch?v=BIogJuMF1V0)).
- **How many rooms there are.** We found counts of rooms in a world, from reviewers, but none of the stock they are drawn from ([Nintendo World Report, November 2019](https://www.nintendoworldreport.com/review/51981/sparklite-switch-review)).
- **How difficulty is measured**, and whether it matters after the start ([Shacknews film, October 2019](https://www.youtube.com/watch?v=BIogJuMF1V0)).
- **What we couldn't read.** A film with Mabie and Edward Rowe from the Game Developers Conference of 2019 has no captions ([Gamereactor, 2019](https://www.gamereactor.eu/video/439273/Sparklite+-+Kevin+Mabie+Edward+Rowe+Interview/)). The studio's blog didn't answer.

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Ask of each kind of content whether it's still fun when known. Let the one kind return, and let the other exist once and remember its state | [`DUNG-51`](../../specific/dungeons/README.md#DUNG-51) | [Nintendo Everything, November 2019](https://nintendoeverything.com/interview-sparklite-dev-on-zelda-inspirations-art-style-possible-post-launch-additions-more/), [January update, January 2020](https://steamcommunity.com/games/943140/announcements/detail/1716368354765431196) |
| A puzzle over several rooms needs a layout that hands them out together. Decide early whether yours can | [`QUEST-37`](../../specific/quests/README.md#QUEST-37) is close | [Mirrors, July 2020](https://steamcommunity.com/app/943140/discussions/0/2793871682815957987/#c2798375980834677441) |
| Put what players need to get on in sure places, and leave the extras to the draw | [`TAX-1`](../../general/taxonomy.md#TAX-1) | [Luck, November 2019](https://steamcommunity.com/app/943140/discussions/0/1640927981802452604/#c1640927981802706234), [Indie Game Website, November 2019](https://www.indiegamewebsite.com/2019/11/14/sparklite-guide-beginners-tips-tricks/), [Gadgets, May 2020](https://steamcommunity.com/app/943140/discussions/0/4120176169364435374/#c2254560552289069005) |
| Before a goal asks for everything in a pool, count the draws it takes. Here, leaving out what is done cuts 13 worlds to 4 | [`QUEST-37`](../../specific/quests/README.md#QUEST-37), [`SEED-54`](../../general/randomness.md#SEED-54) | [Twenty furnaces, November 2019](https://steamcommunity.com/app/943140/discussions/0/3356799628305699743/#c1661194811510532076), [our calculation](#how-our-numbers-were-made) |
| Give each hand-made room a difficulty, and keep the hard ones away from the start | [`DUNG-10`](../../specific/dungeons/README.md#DUNG-10) | [Shacknews film, October 2019](https://www.youtube.com/watch?v=BIogJuMF1V0) |
| Known rooms in another order don't feel new for long | [`TAX-6`](../../general/taxonomy.md#TAX-6) | [TheSixthAxis, December 2019](https://www.thesixthaxis.com/2019/12/03/sparklite-review/), [Cubed3, January 2020](https://www.cubed3.com/games/reviews/nintendo-switch/sparklite) |
| If a world changes between visits, keep the large directions, so that players can still plan a way | [Dungeons](../../specific/dungeons/README.md): no rule yet | [God is a Geek, November 2019](https://godisageek.com/reviews/sparklite-review/), [8 Bit Horse, November 2019](https://8bithorse.blogspot.com/2019/11/sparklite.html) |

## How our numbers were made

This is the old puzzle of the picture cards: how many packets until the album is full? That there are four furnaces in each of five regions, and that chance picks one, is told. That all four are equally likely, and that every region always has one, are our assumptions. We worked the figures out exactly, then drew 400,000 players in a second program, in another language: 8.34 and 13.18 worlds, and 13 and 19 for nine of ten. Uneven chances or missing furnaces make it longer. If a region has none in one case out of five, the average for all twenty rises to 16.8. We didn't count the beats, because no source tells how often they come.
