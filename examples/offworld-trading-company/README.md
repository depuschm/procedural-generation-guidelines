# Offworld Trading Company: an unfair map, and a clock that sells the first choice

Offworld Trading Company is a real-time strategy game without soldiers. Each player runs a company on Mars, founds a headquarters on a map that is new in every game, digs for iron or water, and buys and sells about a dozen goods on one market that all share. A game lasts about half an hour and ends when one company has bought up the others ([Notes #17, 2016](https://www.designer-notes.com/otc-designer-notes-17-stock-market/), [Johnson, GDC 2017](https://www.youtube.com/watch?v=o2C4z_apu2I)). Mohawk Games made it, under the lead of Soren Johnson. It came out on 28 April 2016, after 14 months in early access ([Steam](https://store.steampowered.com/app/271240/Offworld_Trading_Company/), [Johnson, June 2016](https://www.designer-notes.com/offworld-trading-company-early-access-postmortem/)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

The question of this page: what do you do with a random map on which one place is better than all others? In short:

- **The makers don't even it out. They sell the first choice.** All see the whole map. A price for founding falls second by second, and whoever wants the best place first pays more, in debt ([Notes #7, 2016](https://www.designer-notes.com/otc-designer-notes-7-reveal-map/)).
- **What each company needs is kept apart on purpose.** Each raw material belongs to a kind of ground, and each kind of ground lies in a part of the map of its own ([Notes #18, 2016](https://www.designer-notes.com/otc-designer-notes-18-adaptive-gameplay/)).
- **The clock swaps one unfairness for another.** Players argued for months about whether it's enough. By [our model](#what-does-the-clock-leave) the lead that remains no longer depends on the map. It's about as large as the players' error when they judge a place.
- **One number holds everything.** When the ranked games dealt the same map several times, players found the same black market and the same events with it, and knew the shortages in advance ([Forum, 13 January 2016](https://forums.offworldgame.com/474663/random-map-generation-for-qm), Observed).

A note on evidence. Nearly everything about the design comes from Johnson: 19 designer notes of April and May 2016, a talk of 2017 and answers in the forum. Johnson says what a rule is for and seldom gives a number for the maps. The studio's update notes give dates. Players' accounts are marked Observed. They rest on play, and we say when somebody guesses. Nothing here comes from the game's files, although the studio invites people to change them ([Mohawk, February 2016](https://mohawkgames.com/2016/02/03/modding-tutorials/)). What players wrote after reading the program is left out.

Related pages have other answers. [Old World](../old-world/README.md) is by the same studio. [Age of Empires](../age-of-empires/README.md) shares out gold and stone by areas that each player can reach. [Freeciv](../freeciv/README.md) can copy one island for everybody, and [Anno](../anno/README.md) deals from a stock of finished islands.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Mohawk Games, published by Stardock. Early access from 12 February 2015, release on 28 April 2016. Io followed in 2017, Europa in 2019, mixed worlds in 2021 | [Mohawk, February 2015](https://mohawkgames.com/2015/02/12/todays-the-day/), [Steam](https://store.steampowered.com/app/271240/Offworld_Trading_Company/), [Johnson, May 2017](https://www.designer-notes.com/offworld-trading-company-jupiters-forge/), [Steam, Europa](https://store.steampowered.com/app/1022910/Offworld_Trading_Company_The_Europa_Wager_Expansion/), [Steam, Interdimensional](https://store.steampowered.com/app/1469670/Offworld_Trading_Company_Interdimensional_DLC/) |
| Generates | The land and the raw materials in it. At the start of each game also the black market and, if wanted, the starting prices. During play events, auctions and the growth of the colony. In the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers) that is game space and game systems (this page's sorting) | [Notes #18, 2016](https://www.designer-notes.com/otc-designer-notes-18-adaptive-gameplay/), [Notes #8, 2016](https://www.designer-notes.com/otc-designer-notes-8-neutral-colony/), [Johnson, GDC 2017](https://www.youtube.com/watch?v=o2C4z_apu2I) |
| When | Before each game. Mines and purchases change the rest | [Notes #18, 2016](https://www.designer-notes.com/otc-designer-notes-18-adaptive-gameplay/), [Notes #15, 2016](https://www.designer-notes.com/otc-designer-notes-15-black-market-part-iii/) |
| Seed | A number. Since February 2016 it's shown in the menu and can be typed in. There is one for all players each day | [Beta 10, February 2016](https://forums.offworldgame.com/475230/offworld-trading-company-beta-10-now-available), [Johnson, June 2016](https://www.designer-notes.com/offworld-trading-company-early-access-postmortem/) |
| Approach | Chance with reins: odds that depend on the ground, regions that keep kinds of ground apart, minimum amounts, pairs of which one must come. A person's judgement at the start mends the rest ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes), the terms are this page's) | [Notes #18, 2016](https://www.designer-notes.com/otc-designer-notes-18-adaptive-gameplay/), [Notes #7, 2016](https://www.designer-notes.com/otc-designer-notes-7-reveal-map/), [Beta 2, April 2015](https://mohawkgames.com/2015/04/17/beta-2-update/) |
| Players | One to eight, against each other, in teams or against the computer | [Steam](https://store.steampowered.com/app/271240/Offworld_Trading_Company/), [Johnson, January 2015](https://www.designer-notes.com/offworld-and-early-access/) |

## Adopted references

- `7` [OTC Designer Notes #18: Adaptive Gameplay](https://www.designer-notes.com/otc-designer-notes-18-adaptive-gameplay/) (Soren Johnson, May 2016; Developer): all that is dealt anew for each game, with the reason for each. **Start here.**
- `7` [OTC Designer Notes #7: Reveal Map](https://www.designer-notes.com/otc-designer-notes-7-reveal-map/) (Soren Johnson, April 2016; Developer): why finding a place felt unfair, which cures were turned down, and the debt clock.
- `7` [Offworld Trading Company: An RTS Without Guns](https://www.youtube.com/watch?v=o2C4z_apu2I) (Soren Johnson, GDC 2017, video with captions; Developer): the whole design in an hour, with the market, the starting prices and the black market.
- `6` [OTC Designer Notes #2: Free Markets](https://www.designer-notes.com/otc-designer-notes-2-free-markets/) (Soren Johnson, April 2016; Developer): how two prices became one, and what that did.
- `6` [OTC Designer Notes #8: Neutral Colony](https://www.designer-notes.com/otc-designer-notes-8-neutral-colony/) (Soren Johnson, April 2016; Developer): a simulated town that nobody understood, and what was left of it.
- `6` [Offworld Rules](https://mohawkgames.com/2014/06/16/offworld-rules/) (Soren Johnson, June 2014, changed later; Developer): the game as a rule book. Johnson also kept [the first version](https://www.designer-notes.com/offworld-rules-circa-june-2014/), so one can compare.
- `5` [Reflections of a rusty player](https://forums.offworldgame.com/474927/reflections-of-a-rusty-player-on-double-fuel-cost-balance-and-map-genertaio) (forum, January 2016; Observed, with answers by Johnson): the best of the players' debates about unequal maps and the clock.
- `5` [Map Overview and thoughts on map gen](https://forums.offworldgame.com/467037/map-overview-and-thoughts-on-map-gen) (YerAnd, June 2015; Observed): ten types of map compared by somebody who looked at many of them.
- `5` [Why you shouldn't use a toss for overtime](https://plus.maths.org/toss-overtime) (Steven J. Brams and Zeve N. Sanderson, 2013; research): the same question in sport. Two teams bid for the first move, and the mean of the bids counts.

## How it works

The order of steps 2 to 6 is this page's, except that the colony now comes before the raw materials. No source gives the whole order.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Choose a world.** One sets the place, the type of map, its size, how much raw material it has and a minimum of it. Since May 2015 the type is left to chance unless somebody picks one | [Settings with names](../../general/taxonomy.md#TAX-12) | Developer (May 2015, February 2016); Observed (the two settings for raw materials, 2019) | [Beta 3, May 2015](https://mohawkgames.com/2015/05/21/beta-3-update/), [Beta 10, February 2016](https://forums.offworldgame.com/475230/offworld-trading-company-beta-10-now-available), [Forum, June 2019](https://forums.offworldgame.com/495590/resource-minimum-and-resource-presence-meaning) |
| 2 | **Lay the land.** Six-sided tiles form plateaus at several heights. Mountains, slopes and canyons can't be used and hold nothing. The kinds of ground that carry a raw material are "limited" to "different sections of the map" | [Regions with a job each](../../specific/terrain/README.md) | Developer (rules, 2014; notes, 2016) | [Rules, 2014 and later](https://mohawkgames.com/2014/06/16/offworld-rules/), [Notes #18, 2016](https://www.designer-notes.com/otc-designer-notes-18-adaptive-gameplay/) |
| 3 | **Put the colony in the middle.** Its first buildings now come before the raw materials. A repair of July 2022 did this, so that the colony doesn't push the amounts below the minimum | [Check after the last step](../../general/taxonomy.md#TAX-51) | Developer (2016, July 2022) | [Notes #8, 2016](https://www.designer-notes.com/otc-designer-notes-8-neutral-colony/), [Update 1.23.62045, July 2022](https://www.stardock.com/games/article/513661/offworld-trading-company-update-12362045) |
| 4 | **Strew the raw materials.** The kind of ground decides how likely each one is: carbon in craters, water in lakebeds, silicon in sand, iron on volcanic ground. A tile holds a low, a medium or a high amount, and may hold several kinds. (Traces were dealt, too, until they became what certain attacks leave behind.) Around the colony lies a "dead zone", so that people found further out and need longer ways | Odds by terrain | Developer (rules, 2014; notes, 2016) | [Notes #18, 2016](https://www.designer-notes.com/otc-designer-notes-18-adaptive-gameplay/), [Notes #4, 2016](https://www.designer-notes.com/otc-designer-notes-4-resources/), [Rules, 2014 and later](https://mohawkgames.com/2014/06/16/offworld-rules/), [Notes #16, 2016](https://www.designer-notes.com/otc-designer-notes-16-hq-types/) |
| 5 | **Set the starting prices.** With the option Random Prices half of the goods keep their usual price, a quarter cost half and a quarter double | [Few steps instead of any number](#starting-prices) | Developer (2016, 2017) | [Notes #18, 2016](https://www.designer-notes.com/otc-designer-notes-18-adaptive-gameplay/), [Johnson, GDC 2017](https://www.youtube.com/watch?v=o2C4z_apu2I) |
| 6 | **Stock the black market.** Six to eight tricks out of eighteen, with some certain to come | [A place of its own](../../general/randomness.md#SEED-54) | Developer (2016) | [Notes #18, 2016](https://www.designer-notes.com/otc-designer-notes-18-adaptive-gameplay/), [Notes #13, 2016](https://www.designer-notes.com/otc-designer-notes-13-black-market-part-i/) |
| 7 | **Let everybody look, and let the price fall.** Map, black market and prices lie open. A debt counts down from $200,000. Whoever founds now takes the place and that debt. (In single-player skirmishes one uncovers the map piece by piece instead.) | [An auction for the first move](#who-goes-first-and-what-it-costs) | Developer (2015, 2016) | [Notes #7, 2016](https://www.designer-notes.com/otc-designer-notes-7-reveal-map/), [Beta 4, June 2015](https://mohawkgames.com/2015/06/24/beta-4-update/), [Beta 7, October 2015](https://mohawkgames.com/2015/10/28/beta-7-update/) |
| 8 | **Found.** Only now does a player choose one of four kinds of company, each with other needs. What lies under the headquarters is gone, and the player gets some of it at once. No other headquarters may stand within 4 tiles, and for 60 seconds nobody else may claim the tiles beside it | Choose after seeing | Developer (May 2015, 2016) | [Notes #16, 2016](https://www.designer-notes.com/otc-designer-notes-16-hq-types/), [Rules, 2014 and later](https://mohawkgames.com/2014/06/16/offworld-rules/), [Beta 3, May 2015](https://mohawkgames.com/2015/05/21/beta-3-update/) |
| 9 | **Let trade move the prices.** Each unit bought makes a good dearer for all, and each unit sold makes it cheaper | [One shared market](#one-price-for-everybody) | Developer (rules, 2014) | [Rules, 2014 and later](https://mohawkgames.com/2014/06/16/offworld-rules/) |
| 10 | **Let the colony grow.** Outside the campaign new parts appear at random, whatever players and prices do. Each part uses up certain goods, such as chemicals for a laboratory | Demand that one can see | Developer (2016) | [Notes #8, 2016](https://www.designer-notes.com/otc-designer-notes-8-neutral-colony/) |
| 11 | **Throw in events and auctions.** Shortages, gluts, dust storms. An auction about once a day of the game's time, for a tile, a patent or a trick | Chance during play | Developer (2016, 2017) | [Notes #18, 2016](https://www.designer-notes.com/otc-designer-notes-18-adaptive-gameplay/), [Johnson, GDC 2017](https://www.youtube.com/watch?v=o2C4z_apu2I) |
| 12 | **Open a way out.** Late in the game rockets sell goods to the asteroid belt. Goods leave and money comes in. Those prices start at random and rise slowly. Players can't push them down, so that every game can end | [A drain that never closes](../../specific/ecosystems-and-economies/README.md#ECO-7) | Developer (rules, 2014 and later; 2016) | [Notes #12, 2016](https://www.designer-notes.com/otc-designer-notes-12-offworld-market/), [Rules, 2014 and later](https://mohawkgames.com/2014/06/16/offworld-rules/) |

## How a map is made

**Far apart, and never in the middle.** Johnson wants maps to differ, but not anyhow. "By preventing different resources types from being too close together, each potential founding location is defined by what resources are close and what resources are not." If the sand lies in the north-west and the lakebeds in the south-east, silicon and water are far from each other ([Notes #18, 2016](https://www.designer-notes.com/otc-designer-notes-18-adaptive-gameplay/)). A raw material that costs a long flight costs fuel too, and sometimes a distant mine is switched off, because shipping eats up what it earns ([Notes #9, 2016](https://www.designer-notes.com/otc-designer-notes-9-patent-lab/)).

The demo makes such a map with an island and four tea houses in place of the companies. Each good keeps to its own part, the middle belongs to a town, and there's a minimum of everything. Step 7 shows what the repair of July 2022 was for: with the town built last, the promise breaks on 42 of 100 islands. All numbers are ours.

<div class="demo" data-demo="a-map-where-nobody-has-everything" data-step="3" data-steps="1-8" markdown>

[Interactive demo: A map where nobody has everything, steps 1 to 8](../../demos/a-map-where-nobody-has-everything.html#step=3&steps=1-8)

</div>

**Kinds of company answer kinds of map.** A tester asked why one couldn't choose the company after seeing the map. It took "about an hour to code" ([Notes #16, 2016](https://www.designer-notes.com/otc-designer-notes-16-hq-types/)). Now each of the four companies "should have a different ideal founding location", so that it pays to be able to play all four. It also means that two players needn't want the same place (our remark). How often they do want the same one isn't told.

**A minimum, and who gets it.** In April 2015 the studio raised the minimum of raw materials in games with fewer players ([Beta 2, April 2015](https://mohawkgames.com/2015/04/17/beta-2-update/)). In February 2016 it took a promise back: maps with ice no longer always have water, nor maps with dry ice carbon. The same update put more carbon on maps ([Beta 10, February 2016](https://forums.offworldgame.com/475230/offworld-trading-company-beta-10-now-available)).

**What players saw.** YerAnd compared the ten types of map in June 2015, by playing and looking. Five of them have a ground that rules, and with it one raw material: iron on Volcanic, water on Lakebeds, carbon on Craters. The more hills, the less there is. Only one type, Plateau, had enough good places for everybody nearly always. YerAnd concluded that maps for four and for six players were a little too small, and took part of this back a week later ([Forum, June 2015](https://forums.offworldgame.com/467037/map-overview-and-thoughts-on-map-gen), Observed). How often a map was unfair or awful, players only guessed: 10 to 15 in a hundred ([Forum, August 2015](https://forums.offworldgame.com/470690/quickmatch-resource-allocation-random-events)), about 20 ([Forum, 20 August 2015](https://forums.offworldgame.com/470551/please-implement-reveal-map-in-quickmatches)), one in four ([Forum, January 2016](https://forums.offworldgame.com/474927/reflections-of-a-rusty-player-on-double-fuel-cost-balance-and-map-genertaio), all Observed).

**Players change the map at once.** Founding on top of a deposit destroys it. It gives a gift of raw material, and it takes the deposit away from the others. InSyncOTC wrote that players would be "stupid not to" ([Forum, August 2015](https://forums.offworldgame.com/470690/quickmatch-resource-allocation-random-events), Observed). So who takes the best place can also spoil the second best. The studio doesn't say whether the generator allows for that.

## Who goes first, and what it costs

At first the map was dark. Each player uncovered pieces of it, one scan after another. In the first tournament of early access people complained: if a map has one best place, whoever happens to find it wins. The game did pay the late ones, with an extra claim (the right to use one more tile) and an earlier black market. That wasn't enough ([Notes #7, 2016](https://www.designer-notes.com/otc-designer-notes-7-reveal-map/)). In the talk Johnson adds that it's about what people feel: "perception is reality it felt unfair" ([Johnson, GDC 2017](https://www.youtube.com/watch?v=o2C4z_apu2I)).

Three cures were turned down. In one, players mark their favourites and settle conflicts somehow. In another there's an auction for the right to go first, but how would that work with eight? Blind bids would work for any number, and would make the start "a turgid, turn-based affair" ([Notes #7, 2016](https://www.designer-notes.com/otc-designer-notes-7-reveal-map/)). The clock does the same in real time.

| Date | What changed | Source |
| --- | --- | --- |
| June 2014 | Everybody scans. Who founds later gets more claims and is let into the black market sooner (Developer) | [Rules, first version, 2014](https://www.designer-notes.com/offworld-rules-circa-june-2014/) |
| May 2015 | Reveal Map comes as an option: the map lies open, and founding early means debt (Developer) | [Beta 3, May 2015](https://mohawkgames.com/2015/05/21/beta-3-update/) |
| Summer 2015 | Ranked games get it. The notes of June say so already, and in August Johnson names the next update (Developer) | [Beta 4, June 2015](https://mohawkgames.com/2015/06/24/beta-4-update/), [Forum, 20 August 2015](https://forums.offworldgame.com/470551/please-implement-reveal-map-in-quickmatches) |
| October and December 2015 | It becomes the default for several players, and then the rule for the daily challenge. In other single-player games people still scan, now in turns (Developer) | [Beta 7, October 2015](https://mohawkgames.com/2015/10/28/beta-7-update/), [Beta 9, December 2015](https://mohawkgames.com/2015/12/16/beta-9-update/) |
| February 2016 | The clock runs "a little slower", a warning appears if somebody founds too early, and the computer's players get better at it. In a test version of January it had dropped by $8,000 at a time, by players' accounts (Developer; Observed) | [Beta 10, February 2016](https://forums.offworldgame.com/475230/offworld-trading-company-beta-10-now-available), [Forum, January 2016](https://forums.offworldgame.com/474927/reflections-of-a-rusty-player-on-double-fuel-cost-balance-and-map-genertaio) |
| Before release | The clock no longer stops at zero. After that a bonus grows for whoever founds. In a tournament two players had both waited, because there were two good places and the later one would get a free claim (Developer) | [Notes #7, 2016](https://www.designer-notes.com/otc-designer-notes-7-reveal-map/) |
| January 2018 | The bonus is halved each time somebody founds (Developer) | [Update 13, January 2018](https://mohawkgames.com/2018/01/19/offworld-trading-company-update-13/) |
| April 2018 | Founding late had become too good: "many players would only found without it in the most dire of circumstances". The last four founders now all get a free claim, each at another stage of the game (Developer) | [Update 14, April 2018](https://mohawkgames.com/2018/04/23/offworld-trading-company-update-14/) |

**Is it fair?** Johnson calls the system "perfectly balanced for all players" ([Notes #7, 2016](https://www.designer-notes.com/otc-designer-notes-7-reveal-map/)). In the forum the same person is more careful: "how good is the 2nd-best spot?" If it's bad, founding for more than $40,000 is easy to justify, and there is "some limit where the 2nd spot is not worth playing out" ([Forum, January 2016](https://forums.offworldgame.com/474927/reflections-of-a-rusty-player-on-double-fuel-cost-balance-and-map-genertaio)). The players were divided (Observed):

- **It's a skill.** Cubit32: "Unbalanced maps test player's map analytical skills." Veivi: some debt always makes both places equal ([Forum, January 2016](https://forums.offworldgame.com/474927/reflections-of-a-rusty-player-on-double-fuel-cost-balance-and-map-genertaio)).
- **It's a gamble.** GalacticWino: "it is truly a guessing game how much debt a spot is worth", because auctions and events come later. InSyncOTC wants no game to hang on one click ([Forum, January 2016](https://forums.offworldgame.com/474927/reflections-of-a-rusty-player-on-double-fuel-cost-balance-and-map-genertaio)).
- **It's too fast.** Offworld_Blues: as long as the price is high there is "not enough time to process enough of the map". Cubit32 would like the first place to go to a rising auction ([Forum, January 2016, page 2](https://forums.offworldgame.com/474927/reflections-of-a-rusty-player-on-double-fuel-cost-balance-and-map-genertaio/page/2), [Forum, January 2016](https://forums.offworldgame.com/474927/reflections-of-a-rusty-player-on-double-fuel-cost-balance-and-map-genertaio)).

One accident speaks for the clock. While the ranked games kept dealing the same map (see [below](#one-number-for-everything)), blackmagic1 played it several times. "The found got earlier and earlier until we found the breaking point" ([Forum, January 2016, page 2](https://forums.offworldgame.com/474927/reflections-of-a-rusty-player-on-double-fuel-cost-balance-and-map-genertaio/page/2), Observed). (A "found" is a founding.) Those who know the map well bid the right price. But then the map is no longer new.

## What does the clock leave?

The dispute can be put as a question: how much of the unfairness is left, if people misjudge places? No source measures it. So we made a small model with two players. It isn't the game, and its numbers for the size of errors are ours.

A map has six places, each with a worth in thousands of dollars of starting debt, since that is the coin of the auction. The worths are drawn from a bell curve with a spread of 30. The best place is then ahead of the second by 19 on average. Nobody sees the true worth, in the model or in the game. Each player sees a guess that is off by some error. A player's limit is the best guess minus the second best: what they'd lose by leaving the best place to the other. The clock falls, the one with the higher limit founds first and pays it, and the other takes the best place that's left. The table shows the lead that one of the two has after founding, whoever it is.

| Way | Error 0 | Error 5 | Error 10 | Error 20 | Error 30 | First founder wins, at error 10 | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Two places that are alike | 0 | 0 | 0 | 0 | 0 | 50 in 100 | [our model](#how-our-numbers-were-made) |
| A lot decides who goes first, nobody pays | 18.8 | 19.4 | 20.9 | 24.3 | 27.1 | 64 | [our model](#how-our-numbers-were-made) |
| The same, and the later one gets a fixed gift of 18.8 | 12.4 | 13.4 | 16.1 | 22.1 | 26.6 | 49 | [our model](#how-our-numbers-were-made) |
| Whoever values it more goes first, nobody pays | 18.8 | 19.3 | 20.7 | 24.0 | 26.9 | 65 | [our model](#how-our-numbers-were-made) |
| A lot decides, and the first one pays their own limit | 0 | 5.7 | 11.3 | 21.0 | 29.0 | 48 | [our model](#how-our-numbers-were-made) |
| Falling clock: whoever values it more goes first and pays their own limit | 0 | 5.6 | 11.0 | 21.3 | 30.8 | 44 | [our model](#how-our-numbers-were-made) |
| Rising price: the last one bidding pays the other's limit | 0 | 5.4 | 10.3 | 18.2 | 24.0 | 54 | [our model](#how-our-numbers-were-made) |
| Both write down a limit, and the mean is paid, after [Brams and Sanderson, 2013](https://plus.maths.org/toss-overtime) | 0 | 4.3 | 8.8 | 17.3 | 24.7 | 49 | [our model](#how-our-numbers-were-made) |

**With perfect judgement the clock is perfect.** So Johnson's claim holds. With errors the lead that remains is about as large as the error ([our model](#how-our-numbers-were-made)).

**It's the paying that helps, and not who goes first.** The fourth row lets the keener player go first for free, and nothing is gained. The fifth has a lot and a payment, and does nearly all that the clock does ([our model](#how-our-numbers-were-made)).

**A fixed gift evens out the seats and not the games.** With a gift as large as the average gap, going first wins 49 times in 100. But on one map it's too much and on the next too little, and three quarters of the lead remain. The old system with its extra claim works like this ([our model](#how-our-numbers-were-made)).

**The clock makes even maps worse.** We hadn't expected this. The next table sorts the maps by how far the best place is ahead, at error 10.

| Lead of the best place on the map | Share of maps | Lot, nobody pays | Falling clock | Falling clock, careful players | Source |
| --- | --- | --- | --- | --- | --- |
| under 5 | 20% | 4.7 | 13.0 | 9.0 | [our model](#how-our-numbers-were-made) |
| 5 to 10 | 17% | 9.2 | 12.2 | 9.1 | [our model](#how-our-numbers-were-made) |
| 10 to 20 | 26% | 16.6 | 10.7 | 9.1 | [our model](#how-our-numbers-were-made) |
| 20 to 40 | 27% | 30.6 | 9.6 | 9.4 | [our model](#how-our-numbers-were-made) |
| over 40 | 11% | 55.2 | 9.4 | 10.7 | [our model](#how-our-numbers-were-made) |

Without a clock the map decides. With it, all maps end up about alike. On the wild ones that's a rescue. On the calm ones somebody pays for a difference that isn't there. So the clock is worth it once the best place is ahead by about as much as people usually err. A map that is roughly even needs no clock ([our model](#how-our-numbers-were-made)).

<div class="demo" data-demo="who-pitches-first" data-step="6" data-steps="3-7" markdown>

[Interactive demo: Who pitches first?, steps 3 to 7](../../demos/who-pitches-first.html#step=6&steps=3-7)

</div>

**The one who founds first tends to pay too much.** There are two reasons. One's own favourite is often a place that one overrates, so even with a lot the first one wins only 48 times in 100. And of two players the keener one has often misjudged more, which makes it 44. The second is the winner's curse, which Johnson names for the other auctions of the game ([Notes #6, 2016](https://www.designer-notes.com/otc-designer-notes-6-auctions/)). Careful players know it. If they trust each guess a tenth less and wait until the price is 4 lower still, both win equally often. The lead that remains hardly shrinks, from 11.0 to 9.3. They only change who has it ([our model](#how-our-numbers-were-made)).

**A rising price isn't the cure.** We had expected Cubit32's proposal to do clearly better, because the winner pays only as much as the other was ready to pay. It leaves 10.3 in place of 11.0, and now the first founder is ahead. The mean of both limits does best up to an error of 20, but it needs the sealed bids that Johnson didn't want ([our model](#how-our-numbers-were-made)). On even maps it does about half as much harm as the clock, and on wild ones more ([demo](../../demos/who-pitches-first.html)).

**Skill and gamble are both true.** If one player's error is 5 and the other's 20, the better judge wins 56 games in 100 without payment and 62 with the clock. So the clock does reward a good eye. The rest is chance ([our model](#how-our-numbers-were-made)).

**The gift needs a price below zero.** With a free claim worth 18.8 for the later one, the clock would have to fall below zero on many maps. If it stops there, in 42 of 100 games neither player wants to go. That is the scene from the tournament. If it goes on into a bonus, the gift cancels out exactly, whatever its size, provided that both know what it's worth ([our model](#how-our-numbers-were-made)).

| Gift for the later founder | Lead if the clock goes on below zero | Lead if it stops at zero | Neither wants to go at zero | Source |
| --- | --- | --- | --- | --- |
| none | 11.0 | 11.0 | 0 in 100 | [our model](#how-our-numbers-were-made) |
| 10 | 11.0 | 11.3 | 17 | [our model](#how-our-numbers-were-made) |
| 18.8, the average gap | 11.0 | 13.3 | 42 | [our model](#how-our-numbers-were-made) |
| 30 | 11.0 | 18.9 | 68 | [our model](#how-our-numbers-were-made) |

**With more players the order turns round.** With four players and twelve places, a lot and no payment give the first founder 45 wins in 100 and the last one 12. With the clock it's 18 for the first and 32 for the last. The early ones each pay the highest price that anybody would have paid ([our model](#how-our-numbers-were-made)). It needs both, that the keenest goes first and pays. If a lot deals the turns and each pays their own limit, the four win about equally often (24, 23, 24 and 28 of 100, [demo](../../demos/who-pitches-first.html)).

The model leaves out much: that founding destroys deposits, that four companies want different things, that a high price leaves less time to look, and that one can watch the other player. The largest unknown is the error. The makers could measure it: they'd let good players judge the same maps twice and compare ([our remark](#how-our-numbers-were-made)).

## One price for everybody

**Two prices became one.** The market comes from Age of Empires II, where a building buys and sells at prices that all players move. There, buying costs double. The first Offworld did it the same way, and the market stayed a side matter. Then Johnson "collapsed the buy and sell price into a single value", and "the results were immediate and positive" ([Notes #2, 2016](https://www.designer-notes.com/otc-designer-notes-2-free-markets/)). Our rule [`ECO-9`](../../specific/ecosystems-and-economies/README.md#ECO-9) asks for a gap between the two. We'd keep it for shops with money of the game's own. Here trade among players is the game itself.

**What makes a price move.** Each unit traded shifts it a little, so that 100 units at $20 cost more than $2,000 ([Rules, 2014 and later](https://mohawkgames.com/2014/06/16/offworld-rules/)). Only trade counts, not digging ([Forum, May 2016](https://forums.offworldgame.com/477305/are-market-prices-influenced-by-production), Observed). Water, food and oxygen are used up all the time, so their price climbs until somebody sells some ([Notes #4, 2016](https://www.designer-notes.com/otc-designer-notes-4-resources/)). Power can't be stored. It's sold at once, so its price rises when the sun goes down and the solar panels stop ([Notes #9, 2016](https://www.designer-notes.com/otc-designer-notes-9-patent-lab/)). How much one unit moves a price, no source that we may use says. It decides much. In our demo a market with a price for everybody comes to rest only if this step is small enough for the number of traders and for the time that they need to change over.

<div class="demo" data-demo="everybody-bakes-pretzels" data-step="4" data-steps="1-5" markdown>

[Interactive demo: Everybody bakes pretzels, steps 1 to 5](../../demos/everybody-bakes-pretzels.html#step=4&steps=1-5)

</div>

**From a clever town to a plain one.** The colony was once a simulation: parts with several needs and building costs, jobs, and people who left when food was dear. "Most players simply ignored the Colony as it wasn't clear what was going into the black box or what was coming out of it." Piece by piece this was taken away. What remained is a sign that shows demand ([Notes #8, 2016](https://www.designer-notes.com/otc-designer-notes-8-neutral-colony/)). It also replaced a hidden curve that had driven prices up. Something hidden seems to be left, since a note of October 2017 lowers the "base market demand" a little ([Notes #8, 2016](https://www.designer-notes.com/otc-designer-notes-8-neutral-colony/), [Update 11, October 2017](https://mohawkgames.com/2017/10/10/offworld-trading-company-update-11/)).

**Too much of one thing.** More of the same building side by side makes each one better. At first seven in a ring gave +300%, and people tore down and rebuilt whole rings as prices moved. Now each further neighbour adds less, up to +100%, and three in a triangle are the usual choice ([Notes #3, 2016](https://www.designer-notes.com/otc-designer-notes-3-claims/)).

**A floor under a price is a buyer who never stops.** Some kinds of colony kept a good from falling below a certain price. In April 2018 the studio lowered these floors. In the daily challenge the best plan had become many mines on one easy material: "because the resource would never drop below $30 a player could just sell that one resource until they had won" ([Update 14, April 2018](https://mohawkgames.com/2018/04/23/offworld-trading-company-update-14/)). It doesn't calm a market either. In our model it leaves the swing of the other price nearly as it was, and only pays the sellers more ([demo](../../demos/everybody-bakes-pretzels.html)).

### Starting prices

With fixed prices veterans began with the same buildings each time. So Johnson first rolled a price for every good. That gave variety, and a wall of numbers that nobody could take in at a glance: "too much cognitive" load, in the captions of the talk. Now a price is usual, half or double, and a colour marks the changed ones ([Johnson, GDC 2017](https://www.youtube.com/watch?v=o2C4z_apu2I)). By a note of 2016 half of the goods stay the same, a quarter are halved and a quarter doubled ([Notes #18, 2016](https://www.designer-notes.com/otc-designer-notes-18-adaptive-gameplay/)). The effect is large enough. If iron starts at $40 and steel at $30, a steel mill turns $40 of iron into $15 of steel, and the usual opening loses money ([Notes #18, 2016](https://www.designer-notes.com/otc-designer-notes-18-adaptive-gameplay/)).

It can also trap people. In one tournament game steel was double and iron half price, and both players built three steel mills. Together they drove iron up until neither mill paid, and both were stuck, until the game offered a rich iron tile at auction. It went for about $224,000, as we read the captions, and the buyer drowned in the debt ([Johnson, GDC 2017](https://www.youtube.com/watch?v=o2C4z_apu2I)).

<div class="demo" data-demo="everybody-bakes-pretzels" data-step="8" data-steps="8-9" markdown>

[Interactive demo: Everybody bakes pretzels, steps 8 to 9](../../demos/everybody-bakes-pretzels.html#step=8&steps=8-9)

</div>

## What else is dealt

**The black market.** It used to sell the same seven tricks in every game. Then there were eighteen, of which about seven come. (One note says eighteen, another adds twelve to the seven.) At first they were drawn "like picking cards from a deck". That was too random, because some companies fear only certain tricks. So three pairs got a promise: one of each pair always came. A guard comes if there are at least two tricks that it stops ([Notes #13, 2016](https://www.designer-notes.com/otc-designer-notes-13-black-market-part-i/), [Notes #18, 2016](https://www.designer-notes.com/otc-designer-notes-18-adaptive-gameplay/)).

How much does that promise change? With seven plain draws from eighteen, a given pair would be missing from 36 games in 100, and only 22 in 100 would have one of each pair ([our count](#how-our-numbers-were-made)). In January 2018 the studio gave up the third promise, on attacks against ships ([Update 13, January 2018](https://mohawkgames.com/2018/01/19/offworld-trading-company-update-13/)). Three months later it made these attacks likelier again ([Update 14, April 2018](https://mohawkgames.com/2018/04/23/offworld-trading-company-update-14/)).

**Events.** Shortages and gluts move the price of one good or of several. Since April 2015 the same kind never comes twice in a row, and with few players a shortage is weaker ([Beta 2, April 2015](https://mohawkgames.com/2015/04/17/beta-2-update/)). In May 2016 all events got a stronger effect ([Patch 3, May 2016](https://mohawkgames.com/2016/05/25/offworld-trading-company-patch-3/)). A player can also fake one, and the others can't tell ([Notes #11, 2016](https://www.designer-notes.com/otc-designer-notes-11-hacker-array/)). One kind of company, the Scavengers, hears of them early ([Rules, 2014 and later](https://mohawkgames.com/2014/06/16/offworld-rules/)). In ranked games for two, players asked for them to be switched off: what one loses, the other wins ([Forum, August 2015](https://forums.offworldgame.com/470690/quickmatch-resource-allocation-random-events), Observed).

**What fits together isn't checked.** Braggi found in May 2016 that events, auctions and tricks often have nothing to do with the map, and asked for themes: with long distances, offer what makes transport cheaper. DeathTacticus answered that the mix is what stops anybody from winning with one plan ([Forum, 13 May 2016](https://forums.offworldgame.com/477464/thoughts-on-random-scenario-generation), Observed). One such repair is known. Since April 2018 a patent that needs hot springs is no longer auctioned on maps without any ([Update 14, April 2018](https://mohawkgames.com/2018/04/23/offworld-trading-company-update-14/)).

## One number for everything

Until April 2015 the numbers for maps ran from 0 to 999. Then an update widened them to the largest whole number that the program can hold ([Beta 2, April 2015](https://mohawkgames.com/2015/04/17/beta-2-update/)). In January 2016 blackmagic1 wrote that ranked games kept dealing known maps. Johnson answered: "There are 10,000 maps, so eventually you might see the same maps. I can bump it up to 100,000" ([Forum, 13 January 2016](https://forums.offworldgame.com/474663/random-map-generation-for-qm)). So one mode had kept a small pool.

The players did the sums and weren't satisfied. In 30 games blackmagic1 had met one map four times and two others twice. From 10,000 maps, half of all players would see a first repeat within 119 games. But one map four times in 30 games would happen to about one player in 37 million ([our count](#how-our-numbers-were-made)). The pool was small, and something else was broken. What it was, the thread doesn't say. Two weeks later blackmagic1 speaks of it as past ([Forum, January 2016, page 2](https://forums.offworldgame.com/474927/reflections-of-a-rusty-player-on-double-fuel-cost-balance-and-map-genertaio/page/2), Observed).

The repeat gave away more than land. blackmagic1 found that "the same map generates the same black market and same random events". So they knew that chemicals would run short first, and which patents would come up for auction ([Forum, 13 January 2016](https://forums.offworldgame.com/474663/random-map-generation-for-qm), Observed). For a daily challenge this is a virtue. Everybody gets the same day, and Johnson watched the best replay each morning to mend the computer's players ([Johnson, GDC 2017](https://www.youtube.com/watch?v=o2C4z_apu2I)). For ranked games it's a leak.

The daily challenge had a slip of its own. On 7 February 2021 two players got different days, one Mars and one Europa. Their seeds were 18665 and 18664 ([Forum, February 2021](https://forums.offworldgame.com/503618/bug-daily-challenge-different-for-some-players), Observed). That day was the 18,665th after 1 January 1970, the day from which many computers count. So the seed seems to be the date itself, and for one of the two the new day hadn't begun. Such a seed needs no server, as in [`SEED-50`](../../general/randomness.md#SEED-50), and anybody can work out tomorrow's number (our sum and our guess). A repair of July 2022 speaks of a grace period of two hours, in which results had counted for the wrong date ([Update 1.23.62045, July 2022](https://www.stardock.com/games/article/513661/offworld-trading-company-update-12362045)).

## Worlds with other rules

Whether the other worlds are dealt in the same way isn't told. This is what differs, as far as the makers say.

| World | What is different | Source |
| --- | --- | --- |
| Mars, 2016 | Five raw materials: water, iron, aluminium, silicon and carbon. Heights matter for sun and wind (Developer) | [Notes #4, 2016](https://www.designer-notes.com/otc-designer-notes-4-resources/), [Rules, 2014 and later](https://mohawkgames.com/2014/06/16/offworld-rules/) |
| Ceres, August 2016 | Deposits shrink over time, from high to medium to low. Uranium, caves that reach all neighbouring tiles, ice on every map, no wind, days of 9 hours (Developer) | [Mohawk, August 2016](https://mohawkgames.com/2016/08/22/ceres-initiative-dlc/) |
| Io, May 2017 | No water at all. Oxygen from frost and hydrogen from the sky have to be joined first. Shrinking deposits, lakes of basalt, days of 42 hours (Developer) | [Johnson, May 2017](https://www.designer-notes.com/offworld-trading-company-jupiters-forge/), [Stardock, April 2017](https://www.stardock.com/games/article/482615) |
| Europa, November 2019 | Methane geysers, and cracks in the ground that make building slower (Developer, shop page) | [Steam, Europa](https://store.steampowered.com/app/1022910/Offworld_Trading_Company_The_Europa_Wager_Expansion/) |
| Interdimensional, March 2021 | Ground of all four side by side on one map, with the rules of each (Developer, shop page) | [Steam, Interdimensional](https://store.steampowered.com/app/1469670/Offworld_Trading_Company_Interdimensional_DLC/) |

Johnson took on Io because the market had proved "remarkably robust": buying and selling balance the game by themselves, so map, companies and even the tree of goods may change ([Johnson, May 2017](https://www.designer-notes.com/offworld-trading-company-jupiters-forge/)).

## Campaign and computer players

**The campaign is dealt, not written.** By the rules of April 2015 a player goes through up to seven games. Each has a type of map, a size, an amount of raw material, an event and a prize. Between games one hires from sixteen workers drawn by chance, and without the right worker a building can't be used ([Campaign rules, April 2015](https://mohawkgames.com/2015/04/20/the-campaign-rules/)). Since July 2015 prices carry over from one game to the next ([Beta 5, July 2015](https://mohawkgames.com/2015/07/28/beta-5-update/)). Later there were lengths of 4, 7 or 10 weeks, and stories that fit themselves to the games that come ([Stardock, May 2017](https://www.stardock.com/games/article/482817)).

**The computer's players trade on the same market.** Johnson built what they do from the studio's own matches, with "the same tricks and strategies I have both employed and witnessed" ([Johnson, January 2015](https://www.designer-notes.com/offworld-and-early-access/)). Later players' replays showed the holes, and a repair could be out within a day ([Johnson, June 2016](https://www.designer-notes.com/offworld-trading-company-early-access-postmortem/), [Johnson, GDC 2017](https://www.youtube.com/watch?v=o2C4z_apu2I)). New maps gave them trouble. Several updates improve their founding, and one their play on icy maps ([Beta 10, February 2016](https://forums.offworldgame.com/475230/offworld-trading-company-beta-10-now-available), [Update 12, October 2017](https://mohawkgames.com/2017/10/27/offworld-trading-company-update-12/), [Patch 3, May 2016](https://mohawkgames.com/2016/05/25/offworld-trading-company-patch-3/)). Two tricks, the disguise of a building and the spy who sees through it, were at first kept for games between people. If the program saw through a disguise, Johnson argues, nobody would believe that it hadn't cheated ([Johnson, GDC 2017](https://www.youtube.com/watch?v=o2C4z_apu2I)). How the program judges a place isn't told.

## Versions

| Version | What changed in generation | Source |
| --- | --- | --- |
| Prototype, from 2013 | Several colonies with their own prices, no headquarters. Goods were flown to where they brought most. Then one headquarters for each player and one market (Developer) | [Notes #2, 2016](https://www.designer-notes.com/otc-designer-notes-2-free-markets/), [Johnson, GDC 2017](https://www.youtube.com/watch?v=o2C4z_apu2I) |
| Beta 2, April 2015 | More minimum raw material with fewer players, seeds beyond 999, no event twice in a row (Developer) | [Beta 2, April 2015](https://mohawkgames.com/2015/04/17/beta-2-update/) |
| Beta 3, May 2015 | The map may lie open, with debt for early founders. The type of map is random by default (Developer) | [Beta 3, May 2015](https://mohawkgames.com/2015/05/21/beta-3-update/) |
| Beta 4, June 2015 | "Improved resource distribution", without details. By YerAnd's account ice now lies on top of other ground, and no longer brings large mixed deposits (Developer; Observed) | [Beta 4, June 2015](https://mohawkgames.com/2015/06/24/beta-4-update/), [Forum, June 2015](https://forums.offworldgame.com/467037/map-overview-and-thoughts-on-map-gen) |
| Beta 7 and 8, October and December 2015 | The clock as a default, more variety in the daily challenge, better events, and prices in the asteroid belt that rise slowly (Developer) | [Beta 7, October 2015](https://mohawkgames.com/2015/10/28/beta-7-update/), [Beta 8, December 2015](https://mohawkgames.com/2015/12/02/beta-8-update/) |
| Beta 10, February 2016 | More carbon, no more promise of water with ice, seeds shown and typed in, a slower clock (Developer) | [Beta 10, February 2016](https://forums.offworldgame.com/475230/offworld-trading-company-beta-10-now-available) |
| Update 13, January 2018 | Pirates or magnetic storms are no longer certain. The bonus for founding is halved each time (Developer) | [Update 13, January 2018](https://mohawkgames.com/2018/01/19/offworld-trading-company-update-13/) |
| Update 14, April 2018 | Free claims for the last four founders, lower price floors (Developer) | [Update 14, April 2018](https://mohawkgames.com/2018/04/23/offworld-trading-company-update-14/) |
| 1.23.62045, July 2022 | The colony before the raw materials (Developer) | [Update 1.23.62045, July 2022](https://www.stardock.com/games/article/513661/offworld-trading-company-update-12362045) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| If a random map has one best place, you can sell the first choice instead of evening the land. The price has to be paid in something that lasts, and it must be able to go below zero, or people wait for each other | [`TERR-54`](../../specific/terrain/README.md#TERR-54). [`TERR-16`](../../specific/terrain/README.md#TERR-16) is the other way | [Notes #7, 2016](https://www.designer-notes.com/otc-designer-notes-7-reveal-map/), [Brams and Sanderson, 2013](https://plus.maths.org/toss-overtime) |
| Such an auction is only as good as people's judgement. Give them time to look, show in numbers what a place offers, and leave the auction out where starts are about equal (the last two points are ours). Telling even maps from uneven ones pays only if the generator judges places better than the players do. If it's as far off as they are, telling them its numbers helps more ([demo](../../demos/who-pitches-first.html#step=9)) | [`TERR-15`](../../specific/terrain/README.md#TERR-15) | [Forum, January 2016](https://forums.offworldgame.com/474927/reflections-of-a-rusty-player-on-double-fuel-cost-balance-and-map-genertaio), [our model](#what-does-the-clock-leave) |
| A fixed consolation for those who come second is right on average and wrong on most maps (ours) | [`TAX-11`](../../general/taxonomy.md#TAX-11) | [Update 14, April 2018](https://mohawkgames.com/2018/04/23/offworld-trading-company-update-14/), [our model](#what-does-the-clock-leave) |
| Place what may take away tiles before you count out a promised minimum, or count again at the end | [`TAX-51`](../../general/taxonomy.md#TAX-51), [`TAX-1`](../../general/taxonomy.md#TAX-1) | [Update 1.23.62045, July 2022](https://www.stardock.com/games/article/513661/offworld-trading-company-update-12362045) |
| Keep the good things apart, so that each place is known by what it lacks. Then there is a choice between places and not only a best one | [Terrain](../../specific/terrain/README.md): no rule yet. [`TERR-48`](../../specific/terrain/README.md#TERR-48) gives land a meaning in another way | [Notes #18, 2016](https://www.designer-notes.com/otc-designer-notes-18-adaptive-gameplay/) |
| When a pool grows, promise one of each pair that others rely on. Work out how often a plain draw would break the promise (the second sentence is ours) | [`SEED-54`](../../general/randomness.md#SEED-54) | [Notes #13, 2016](https://www.designer-notes.com/otc-designer-notes-13-black-market-part-i/), [our count](#what-else-is-dealt) |
| Count the seeds in every mode, not only in one, and ask what a player learns who has seen a seed before | [`SEED-31`](../../general/randomness.md#SEED-31), [`SEED-15`](../../general/randomness.md#SEED-15), [`SEED-20`](../../general/randomness.md#SEED-20) | [Beta 2, April 2015](https://mohawkgames.com/2015/04/17/beta-2-update/), [Forum, 13 January 2016](https://forums.offworldgame.com/474663/random-map-generation-for-qm) |
| Draw starting values from a few steps and mark the unusual ones. People can plan with "double", and not with a list of odd numbers | [`DESIGN-40`](../../specific/game-design/README.md#DESIGN-40) is about chance and planning. No rule yet for the steps | [Johnson, GDC 2017](https://www.youtube.com/watch?v=o2C4z_apu2I) |
| Let prices fall as far as trade takes them. A floor turns into endless income as soon as somebody can dig more cheaply | [`ECO-11`](../../specific/ecosystems-and-economies/README.md#ECO-11), [`ECO-9`](../../specific/ecosystems-and-economies/README.md#ECO-9) | [Update 14, April 2018](https://mohawkgames.com/2018/04/23/offworld-trading-company-update-14/) |
| If players don't see why demand changes, a deep simulation is lost on them. Show the demand, and drop the rest | [`ECO-6`](../../specific/ecosystems-and-economies/README.md#ECO-6), [`ECO-13`](../../specific/ecosystems-and-economies/README.md#ECO-13) | [Notes #8, 2016](https://www.designer-notes.com/otc-designer-notes-8-neutral-colony/) |

## What the sources don't say

In what we could read, nobody gives the odds of a raw material on its ground, the size of the minimum, the size of the dead zone, or how far the regions reach. We found no word on whether the generator compares founding places, or throws a map away. Two guides by strong players were given away with the game ([Johnson, June 2016](https://www.designer-notes.com/offworld-trading-company-early-access-postmortem/)), and we couldn't read them outside of it. How often events come, how much a traded unit moves a price and how fast the clock falls today isn't in any source that we may use. The players' wiki has such numbers, but it's closed to programs like ours, and we don't know how it got them. Whether the clock made games fairer was never measured, or nobody told.

## How our numbers were made

**The model.** Units are thousands of dollars of debt at the start. For each map we draw the worth of six places from a normal distribution with mean 0 and standard deviation 30. For each player and each place we draw an error with mean 0 and standard deviation E, and add it to the worth. That's the guess. The limit of a player is their highest guess minus their second highest, minus the gift for the later founder, if there is one.

- *Lot, nobody pays*: each player goes first in half of the games. The first takes the place with their highest guess, the other the free place with theirs ([rule of the old scans, simplified](https://www.designer-notes.com/otc-designer-notes-7-reveal-map/)).
- *Falling clock*: the player with the higher limit goes first and pays that limit. The other pays nothing, since nobody is left to outbid them. At equal limits a lot decides. If the clock stops at zero and both limits are below zero, a lot decides who goes, for nothing ([the clock](https://www.designer-notes.com/otc-designer-notes-7-reveal-map/)).
- *Rising price*: the player with the higher limit goes first and pays the lower limit ([Cubit32's wish](https://forums.offworldgame.com/474927/reflections-of-a-rusty-player-on-double-fuel-cost-balance-and-map-genertaio)).
- *The mean*: the player with the higher limit goes first and pays the mean of both limits ([Brams and Sanderson](https://plus.maths.org/toss-overtime)).
- *Careful players*: the limit is 0.9 times the difference of the guesses, minus 4. The 0.9 is what statistics advises for a spread of 30 and an error of 10: 900 / (900 + 100). The 4 was tried out ([our model](#what-does-the-clock-leave)).

The *lead* is the difference between the two results, worth minus payment plus gift, without its sign, averaged over all maps. For *wins* we add to each result the luck of the rest of the game, normal with standard deviation 30. The higher sum wins. Who could know what: the worth of a place is known to nobody, the guess only to the player, the clock to all. One's own error can be learned from replays, the other's hardly. The average gap that sets the gift could only be known to the makers, after many games.

Each number of the tables stands on the same 1,000,000 maps, those for four players on 150,000. A second program in another language, with its own random numbers, lets the clock tick in steps of 0.1 and asks each player at each tick. Its results differ by at most 0.2 in the lead and 0.6 in the counts out of 100. In its first version four of the eight rows were wrong, by a mistake in that program, and the comparison showed it.

**Other settings.** The clock begins to leave less than a lot on maps whose best place is ahead by about 5 at an error of 5, by 10 at an error of 10, and by 16 at an error of 20. With 3 places in place of 6 the lead is 26.5 without payment and 11.5 with the clock, and with 12 places 18.2 and 10.7. With half the spread of worths it's 12.2 and 10.6, and with double 38.8 and 11.1. If a few places are far better than the rest (an exponential distribution with the same spread), it's 32.3 and 10.7. If both players make the same errors, it's 21.0 and 10.9, and the first founder wins 48 of 100. The luck of the rest of the game changes only the wins. With 15 in place of 30 the first founder wins 72 without payment and 39 with the clock, with 60 it's 58 and 47. With four players there are twelve places. A player's limit is then the best free guess minus the guess of the place that would be left if all others chose first by the same guesses. It's worked out anew after each founding, and whoever's new limit lies above the price founds at once at that price. The last one pays nothing.

**The counts.** *Black market*: 7 of 18 without putting back. A given pair is missing with 16·15·…·10 / (18·17·…·12), which is 36%. All three pairs are there in 22%, by inclusion and exclusion. With 6 it's 14%, with 8 31%. *Maps*: seeds drawn evenly from 10,000. The chance that no map comes more than three times in 30 games was worked out exactly.
