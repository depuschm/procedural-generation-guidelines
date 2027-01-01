# Roche Fusion: a generator that goes into debt

Roche Fusion is an arcade shoot 'em up in space for one player, or for two on one screen ([Steam](https://store.steampowered.com/app/334140/Roche_Fusion/)). Wave after wave of enemies crosses the screen, the player shoots forwards, and after each wave there is one of three upgrades to choose ([Worthplaying, 2015](https://worthplaying.com/article/2015/2/2/reviews/94816-pc-review-roche-fusion/)). Paul Scharf and Tom Rijnbeek began it as students in Utrecht in September 2013, under the name Beard Game, and a small team joined them ([Press page](https://rochefusion.com/press), [Alpha, 2013](https://rochefusion.com/news/122/alpha)). It came out on 23 January 2015 ([FAQ](https://rochefusion.com/faq)). Each game is meant to feel different: enemies, their flight and the upgrades on offer are put together by the program ([Press page](https://rochefusion.com/press)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

How does it make its fights while it runs? The makers explained it in a technical article, a news feed, a dev log and some design documents. Four things make that worth a page:

- **It buys first and pays later.** The first version saved up for large fights, and the player had to wait before each of them. The second goes into debt, so the wait comes afterwards ([Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation)). [A model of ours](#the-bank) shows what that changes, and what it doesn't.
- **Every part promises a price range.** An order for a fight of a certain difficulty goes from hand to hand, and each hand can meet every price in its own range ([Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation)).
- **A rule for luck in five versions.** Rijnbeek published how the rule for bonus orbs changed, with the fault that led to each next step ([Less is more, 2014](https://rochefusion.com/devlog/242/less-is-more)).
- **Players who still found it unfair.** The makers put the answers to a questionnaire online ([Response tables, 2014](https://docs.google.com/spreadsheets/d/13LEmtDU0Wqd6BC7ggw-3CKwPl35bgn377eSSEXDxR74/htmlview)).

**Terms.** *Credits* are what the generator may spend. An *event* is one thing that it sends: a swarm, a group, a boss. A *blueprint* is the finished plan of one enemy. *Orbs* are the small green bonuses that enemies leave behind.

**A note on evidence.** Nearly everything here comes from the two programmers (Developer). Rijnbeek writes that he was "mainly responsible for the procedural generation systems" ([Portfolio](https://tomrijnbeek.me/)). But most of it is older than the released game, so each row names its date. The design documents call themselves "work-in-progress". *This page's own* marks our models and conclusions. We used nothing from the game's files.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Paul Scharf, Tom Rijnbeek and a small team, published by Scharf as amulware. Steam, 23 January 2015. Update 1.1 on 18 May 2015 | [Press page](https://rochefusion.com/press), [FAQ](https://rochefusion.com/faq), [Update 1.1](https://rochefusion.com/news/364/first-free-content-update-now-out) |
| Generates | When the next fight comes and how hard it is, which enemies it brings and how they are armed: game scenarios in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers). Also the upgrades on offer, and the orbs | [Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation), [Less is more, 2014](https://rochefusion.com/devlog/242/less-is-more) |
| When | During play, one event at a time | [Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation) |
| Seed | None is named in any source that we could read | [Dev log](https://rochefusion.com/devlog) |
| Approach | Constructive, from the large to the small: difficulty, event, enemy type, equipment. A short search trims the equipment to the wished price ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes)). Enemies, behaviour and formations are designed by hand | [Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation), [How to design content, 2015](https://rochefusion.com/devlog/353/how-to-design-content-in-five-simple-steps) |

## Adopted references

- `8` [Meet the Mastermind - a technical introduction to gameplay generation](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation) (Tom Rijnbeek, 1 March 2014; Developer): the whole generator, from the bank to the last piece of equipment, and why the first version was thrown out. **Start here.**
- `7` [Less is more](https://rochefusion.com/devlog/242/less-is-more) (Tom Rijnbeek, 28 October 2014; Developer): how the rule for orbs changed, step by step, with short pseudo-code.
- `6` [Assembly lines](https://rochefusion.com/news/117/assembly-lines) (Tom Rijnbeek, 25 September 2013; Developer): an earlier plan of the generator, as a story with Chuck Norris, his designers and a factory.
- `6` [Event design – Spikeys](https://rochefusion.com/design/spiky.pdf) (amulware, June 2014, PDF; Developer: design document): formations of laser ships, and the parts of the screen that they block.
- `6` [Event design – Greens](https://rochefusion.com/design/green-design-clean.pdf) (amulware, July 2014, PDF; Developer: design document): swarms, groups that leave the player alone, and a strong enemy that borrows its shield from a swarm.
- `6` [Time flies](https://rochefusion.com/devlog/258/time-flies) (Paul Scharf, 1 December 2014; Developer): why the large bosses spoiled the pace, and what was changed.
- `6` [Questioneering](https://rochefusion.com/devlog/254/questioneering) (Paul Scharf, 24 November 2014; Developer): what the makers read out of their questionnaire.
- `6` [0.16 questionnaire response tables](https://docs.google.com/spreadsheets/d/13LEmtDU0Wqd6BC7ggw-3CKwPl35bgn377eSSEXDxR74/htmlview) (amulware, 2014; Official data): the answers to the questions with fixed choices, from eight players.
- `6` [Picking brains](https://rochefusion.com/devlog/346/picking-brains) (Tom Rijnbeek, 27 March 2015; Developer): behaviour as a small graph of states.
- `6` [Graph violence](https://rochefusion.com/devlog/350/graph-violence) (Tom Rijnbeek, 10 April 2015; Developer): the same for a boss that picks its next action by chance.
- `6` [Enemy Spawn Director](https://spacemarine2-modding.prismray.io/guides/modder_reference/enemy_spawn_director/) (Warhammer 40,000: Space Marine 2, official modding documentation; Official data): another way to time fights, by the enemies still in action.
- `5` [Roche Fusion review](https://worthplaying.com/article/2015/2/2/reviews/94816-pc-review-roche-fusion/) (Worthplaying, 2 February 2015; Observed): the released game, with luck as its charm.

## How it works

Steps 1 to 7 follow the article of 1 March 2014, almost eleven months before the release. The others come from later texts, and no source puts them in order.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Earn credits.** An account, the "National Bank of Space", receives an income that sets how hard the game is | [Budget](../../specific/dungeons/README.md#DUNG-19) over time | Developer, March 2014 | [Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation) |
| 2 | **Buy as soon as the balance is positive.** The generator buys an event that costs more than there is. The balance falls below zero, and nothing new comes until the debt is paid | [The bank](#the-bank) | Developer, March 2014 | [Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation) |
| 3 | **Choose a difficulty** for the event, at random, but so that it "fits with the current gamestate". Early events generally cost less than later ones | Draw within limits | Developer, March 2014 | [Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation) |
| 4 | **Choose who makes it.** There is a large set of event generators, the "minions". Each has a window of difficulties and promises an event for every value in it. One whose window fits is chosen | From the large to the small ([`GRAM-2`](../../general/grammars.md#GRAM-2)) | Developer, March 2014 | [Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation) |
| 5 | **Choose a type of enemy.** A type has a "base cost", and a lowest and a highest cost for its equipment. That is a window too. The event generator looks for a type that can cost what it wants to spend | Ranges instead of fixed prices | Developer, March 2014 | [Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation) |
| 6 | **Arm it.** The credits for equipment are divided over the slots at random (only weapons at that time). Each slot gets a fitting piece, with a little chance in it. Then about ten swaps bring the total [closer to the wish](#an-enemy-at-a-wished-price) | [Search with a set number of tries](../../general/search-based.md#SBS-9) | Developer, March 2014 | [Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation) |
| 7 | **Put it together.** The blueprint goes back to the event generator, which adds it to its own plan. Extra code guards against "boring bits", and allows for upgrade stages and boss fights. How, the article doesn't say | One plan, many copies | Developer, March 2014 | [Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation) |
| 8 | **Fly in formation.** Spikeys, ships with lasers, mostly fly in arcs. "If enough credits are available", a second row follows, shifted by half a gap so that it can shoot through. Squids come in groups of 3 to 6, small cuties of 2 to 4, large ones of 1 to 3, and the meanie, stronger still, alone | [Patterns made by people](../../specific/bullet-patterns/README.md#BUL-10), drawn within limits | Developer, design documents of June and July 2014 | [Design document, Spikeys](https://rochefusion.com/design/spiky.pdf), [Design document, Greens](https://rochefusion.com/design/green-design-clean.pdf) |
| 9 | **Block a part of the screen.** Arcs "block event generation in the 2 to 5 parts of the screen that they occupy". The photos show nine parts, three by three (this page's reading). Two events can also share: a meanie takes its shield of small blobs from a swarm that is passing | Reserved space | Developer, June and July 2014 | [Design document, Spikeys](https://rochefusion.com/design/spiky.pdf), [Design document, Greens](https://rochefusion.com/design/green-design-clean.pdf), [Synergy, 2014](https://rochefusion.com/devlog/209/synergy) |
| 10 | **Let each enemy act** by a graph of states. A dark blue drone has two, moving and shooting, a squid four. The boss of update 1.1 picks its next action by chance at the moment when it leaves the last one | [Generated behaviour](../../specific/behaviour/README.md) | Developer, March and April 2015 | [Picking brains, 2015](https://rochefusion.com/devlog/346/picking-brains), [Graph violence, 2015](https://rochefusion.com/devlog/350/graph-violence) |
| 11 | **Pay the player.** Each enemy has a value for how hard it is. It gives the points and sets how many [orbs](#a-guarantee-that-can-come-up-empty) may fall. Experience fills the level, and then the player picks one of three random upgrades | [Drop tables](../../specific/items/README.md) | Developer, October and December 2014 | [Less is more, 2014](https://rochefusion.com/devlog/242/less-is-more), [Time flies, 2014](https://rochefusion.com/devlog/258/time-flies), [Multi-cooptional choice paradigm, 2014](https://rochefusion.com/devlog/263/multi-cooptional-choice-paradigm) |

### Three accounts

The makers described the whole generator twice, in September 2013 and in March 2014. Both times credits stand for difficulty, a large decision is handed down in smaller ones, and an enemy is built to fit a price. The design documents only touch on it. The accounts differ in this:

| Question | September 2013 | March 2014 | Design documents, summer 2014 | Source |
| --- | --- | --- | --- | --- |
| What gets the credits? | Each level, and more after every level survived | The whole game, as an income over time | "If enough credits are available" | [Assembly lines, 2013](https://rochefusion.com/news/117/assembly-lines), [Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation), [Design document, Spikeys](https://rochefusion.com/design/spiky.pdf) |
| What is decided first? | The nature of the level, then its places are filled | How hard the next event is | Not told | [Assembly lines, 2013](https://rochefusion.com/news/117/assembly-lines), [Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation) |
| Who makes an enemy? | A designer with a speciality, from a template and added parts | A generator for each type, from a base cost and equipment | Not told | [Assembly lines, 2013](https://rochefusion.com/news/117/assembly-lines), [Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation) |
| What keeps events apart? | Not told | The time that a debt takes | Blocked parts of the screen | [Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation), [Design document, Spikeys](https://rochefusion.com/design/spiky.pdf) |

The text of 2013 says that its system isn't "fully functional yet" ([Assembly lines, 2013](https://rochefusion.com/news/117/assembly-lines)). Whether it's the version that was later "fired", no source says.

**What nobody says.** We found no prices, and no figures for the income or how it grows. No seed is named. Nothing says that the generator watches how the player is doing. The "gamestate" is explained only by how far the game has gone, and the makers set the pace by hand, "fiddling with the numbers for a few hours", until it was "roughly the rate a player can handle" ([Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation)). It's also open how much of all this is in the release. The green enemies, for one, went through three redesigns within a year ([How to design content, 2015](https://rochefusion.com/devlog/353/how-to-design-content-in-five-simple-steps)).

## The bank

The makers wanted easy and hard events mixed. Their first generator got an income and bought events at random times. A large event had to be saved for, "which would result in a long pause before harder events". But by the article, the pause should follow such an event. "Long story short: we fired him" ([Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation)).

The next one works with a "debt-based credit system". It buys whenever its balance is positive, and then has to pay back. The larger the event, the longer the debt lasts, and the longer the player has for it ([Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation)).

What does that change? We let both rules spend the same income on the same list of events in the same order. Only the rule differs:

| In ten minutes | Save, then buy | Buy, then pay back | Source |
| --- | --- | --- | --- |
| Wait before a large event | 25 seconds | 8 | this page's own model, after [Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation) |
| Wait after a large event | 8 | 25 | this page's own model, after [Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation) |
| Empty screen just before a large event | 9 | 2 | this page's own model, after [Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation) |
| Enemies still there when an event follows a large one | 65% of its strength | none | this page's own model, after [Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation) |
| Time with two or more events on the screen | 52.5% | none | this page's own model, after [Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation) |
| Strength on the screen, on average | 11.2 credits | 6.9 | this page's own model, after [Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation) |
| Highest strength in a game | 29.7 credits | 29.7 | this page's own model, after [Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation) |
| Time with an empty screen | 23% | 20% | this page's own model, after [Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation) |
| Spent | 591 credits | 608 | this page's own model, after [Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation) |

- **It's the same timetable, moved by one place.** Both rules make the same waits, each as long as the price of one event. Saving puts the wait before the event that it pays for, and debt puts it behind. So the total differs only by the one event that debt has in advance ([Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation); this page's own model).
- **Yet the player meets another game.** A saver sends the next small group soon after the large one, on top of it. With debt the player can finish the large one first. The peaks are as high as before, but less is left lying about ([Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation); this page's own model).
- **A debt is paid by the clock, not by the player.** It works like a guess of how long the fight will take. If the player is slower than the income, enemies pile up under both rules, on average 68 and 69 credits of them ([Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation); this page's own model).

In the demo both rules send waves against a puffin's sandcastle, one coin a minute, with the same waves in the same order. Step 6 lets them run side by side, and in step 7 you pull the waves of the saver to the front of their own coins, until nothing hits an unfinished castle any more ([Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation)). A debt isn't even needed: a reserve that is always filled up before the next purchase makes the same waits. So what moves the pause is the rule to pay back before the next purchase.

<div class="demo" data-demo="a-caterer-on-credit" data-step="7" data-steps="1-7" markdown>

[Interactive demo: The long pause: before or after the big wave?, steps 1 to 7](../../demos/a-caterer-on-credit.html#step=7&steps=1-7)

</div>

**Settings.** The income is 1 credit a second, and the balance starts at 0. Four of five events are small, with 2 to 6 credits, and one is large, with 20 to 30. All whole numbers are equally likely. The player wears down 1.25 credits a second, the oldest enemies first, and the slow player of the last point 0.8. The numbers are averages of 20,000 games. A second program with a clock and a real account comes to the same waits, strength and sums. If income and player grow to four times their strength during the game, the picture stays the same. The real first version bought at random times, which we left out, and in the real game events do overlap: the shared swarm of step 9 needs two at once ([Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation); this page's own model).

Other games answer the same question, when the next fight may come, in other ways:

| Game | What decides when | Where the rest falls | Evidence | Source |
| --- | --- | --- | --- | --- |
| Roche Fusion, first version | Random intervals, and enough credits for the event | Before a large event | Developer, 2014 | [Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation) |
| Roche Fusion, second version | A debt that has been paid | After it, as long as it was large | Developer, 2014 | [Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation) |
| [Risk of Rain 2](../risk-of-rain-2/README.md) | Credits too. A director that tries less often can "save up a tiny bit more". In 2019 the makers chose this on purpose, for "slightly fewer small monsters, and more big monsters" | Before the big ones (our conclusion) | Official data, 2019 | [Hopoo Games, Skills 2.0, 2019](https://steamcommunity.com/games/632360/announcements/detail/3629261603725096696) |
| [Left 4 Dead](../left-4-dead/README.md) | An estimate of how tense each player is | After a peak, for 30 to 45 seconds or until the team has moved on | Developer, 2009 | [Booth, AIIDE 2009](https://steamcdn-a.akamaihd.net/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf) |
| Space Marine 2 | A cycle of tension, wave and breather. Within a wave, the next group comes when the enemies in action fall below a set challenge | After the wave | Official data, read in December 2026 | [Enemy Spawn Director](https://spacemarine2-modding.prismray.io/guides/modder_reference/enemy_spawn_director/) |

Saving isn't wrong, then. It brings large monsters in the first place, because a buyer who takes whatever it can pay for never has much. Risk of Rain 2 runs [several directors](../risk-of-rain-2/README.md#how-it-works) side by side, so one can save while another spends. Roche Fusion's first generator had one account, and there the saving was felt as a pause. Debt gives large events without a long pause before them. What it can't do is notice that the player is still busy, as the last two games do (this page's conclusion).

## An enemy at a wished price

By the makers' estimate, one type of enemy with three slots and ten pieces of equipment has a thousand variations, and a boss with twice the slots a million ([Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation)). How does the generator hit a price among them? Each slot adds its own small error, so the first try can miss. Then it picks another piece at random for one slot and looks whether the total comes closer. After about ten tries it stops. The article calls this "a variant of simulated annealing", a kind of search, and says that it "greatly improves the predictability of the enemy value" ([Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation)).

We counted it with prices of our own:

| Swaps tried | Off by, on average | More than a tenth off | Exactly right | Source |
| --- | --- | --- | --- | --- |
| 0 | 11.8% of the wish | 45% | 10% | this page's own model, after [Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation) |
| 1 | 10.2% | 38% | 13% | this page's own model, after [Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation) |
| 3 | 7.9% | 27% | 17% | this page's own model, after [Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation) |
| 10 | 4.3% | 9% | 30% | this page's own model, after [Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation) |
| 30 | 2.0% | 1% | 49% | this page's own model, after [Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation) |

Ten cheap tries remove nearly two thirds of the error. **Settings.** Three slots, ten pieces for 1, 2, 3, 4, 6, 8, 11, 15, 20 and 26 credits, and wishes from 10 to 60. The wish is split into three whole shares, every split equally likely. Each share is changed by up to 2 either way, and the slot takes the piece nearest to it. A swap is kept only if the total comes closer. We worked this out exactly, and 200,000 simulated enemies agree ([Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation); this page's own model).

**Why the windows matter.** With fixed prices, a budget can run out of things to buy. In a small count of ours, six kinds of enemy for 1 to 12 credits and at most six in a fight make 30 different fights for 24 credits, one for 72, and none above. If equipment can bring each price up to three times the first, it's 19,371 fights for 24 credits, and the end moves to 216 ([Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation); this page's own count). Risk of Rain 2 came to such an end in 2019. In very long runs monsters stopped coming, because the game found all of them "too easy" for its credits ([Hopoo Games, Development Thoughts #2, 2019](https://steamcommunity.com/games/632360/announcements/detail/1764756677254082128)).

## A guarantee that can come up empty

Orbs should tempt players into danger. They fall where an enemy died and don't stay long, and that only works while they are rare. At first their number followed the enemy's value. As the enemies grew harder, orbs filled the screen. Four more rules were tried. The first of them gives each kill a fixed chance for a draw, and the draw decides how many orbs fall. But then it was possible to reach the second upgrade "without seeing a single orb" ([Less is more, 2014](https://rochefusion.com/devlog/242/less-is-more)).

So a counter forces a draw after a set number of kills without orbs. For a weak enemy, though, a draw can still give 0. At least one orb each time was too many for swarms. In the rule of October 2014, an empty draw sets the counter not to 0 but to half ([Less is more, 2014](https://rochefusion.com/devlog/242/less-is-more)).

The makers' numbers aren't published. In our model a kill has a 10% chance for a draw, a draw is forced after 15 kills without one, and half of all draws give 0:

| Rule | Kills until the first orb, on average | 95 of 100 games have one within | Still none after 60 kills | Source |
| --- | --- | --- | --- | --- |
| Chance alone | 20.0 | 59 kills | 4.6% | this page's own model, after [Less is more, 2014](https://rochefusion.com/devlog/242/less-is-more) |
| Forced, counter back to 0 | 16.3 | 43 | 1.4% | this page's own model, after [Less is more, 2014](https://rochefusion.com/devlog/242/less-is-more) |
| At least one orb | 8.1 | 16 | none | this page's own model, after [Less is more, 2014](https://rochefusion.com/devlog/242/less-is-more) |
| Forced, counter halved | 15.2 | 37 | 0.5% | this page's own model, after [Less is more, 2014](https://rochefusion.com/devlog/242/less-is-more) |
| Ours: an empty draw leaves the counter alone, forced after 25 kills | 15.3 | 30 | less than 0.001% | this page's own model, after [Less is more, 2014](https://rochefusion.com/devlog/242/less-is-more) |

A forced draw that may give nothing is no limit. Halving makes long waits rare, but a lucky draw that comes out empty also halves the counter, and so moves the forced one away. If empty draws leave it alone, orbs come about as often, and the long waits nearly vanish. A second program agrees ([Less is more, 2014](https://rochefusion.com/devlog/242/less-is-more); this page's own model). In the real game the version with the counter back to 0 already felt "quite balanced" to Rijnbeek, and with the halved counter Rijnbeek was "pretty happy about the current drop rates". People disliked, though, that orbs came in bunches ([Less is more, 2014](https://rochefusion.com/devlog/242/less-is-more)).

## Was it fair?

In November 2014 the makers asked their testers. Eight answered, on a scale from −2 to 2 ([Response tables, 2014](https://docs.google.com/spreadsheets/d/13LEmtDU0Wqd6BC7ggw-3CKwPl35bgn377eSSEXDxR74/htmlview); the counts are ours):

- Six of the eight agreed that "The way enemies appear in the game can be very unfair", and five that getting ahead depends more on luck with the enemies than on skill ([Response tables, 2014](https://docs.google.com/spreadsheets/d/13LEmtDU0Wqd6BC7ggw-3CKwPl35bgn377eSSEXDxR74/htmlview)).
- Seven found the green enemies very easy. The red spiders were very easy for three and very hard for two ([Response tables, 2014](https://docs.google.com/spreadsheets/d/13LEmtDU0Wqd6BC7ggw-3CKwPl35bgn377eSSEXDxR74/htmlview)).

Eight people are few, but the last point touches the bank. The article asks that "the cost and difficulty of an event are proportional to each other" ([Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation)). Here players didn't agree how hard an enemy is, so no price can be right for all of them (this page's reading). The same luck pleased a reviewer of the release: sometimes easy fights or strong weapons, sometimes "all of the tough stuff early on", and that was the reason to play once more ([Worthplaying, 2015](https://worthplaying.com/article/2015/2/2/reviews/94816-pc-review-roche-fusion/)).

**The wall.** The makers had meant the large bosses "to be game-ending". A tester drew the course of a game with a blue line across it, the "blue brick wall of doom", just before the part that this tester liked best. Scharf called the decision a mistake. The plan wasn't to weaken the bosses. They were to come later, when the player has more upgrades, and more evenly from game to game. A large boss always gives enough experience to finish the level, so an upgrade follows ([Time flies, 2014](https://rochefusion.com/devlog/258/time-flies)).

**Colours as a promise.** In a game that never repeats, players can't learn a level by heart. So enemies of one colour behave alike: red ones hunt or spit like animals, purple ones fly in formations, blue ones shoot or fire lasers. Later variants keep to it, and so do the bosses ([Cheating Newton's Laws, 2015](https://rochefusion.com/devlog/362/cheating-newtons-laws)).

## Versions

| Version | What changed in generation | Source |
| --- | --- | --- |
| September 2013 | Level generation begins, with credits for each level, designers and blueprints. Also planned: a small chance of secret bonus levels | [90 degrees, 2013](https://rochefusion.com/news/115/90-degrees), [Assembly lines, 2013](https://rochefusion.com/news/117/assembly-lines) |
| By 1 March 2014 | The generator that saved up is replaced by the one that goes into debt. The game has about a dozen enemies | [Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation) |
| Summer 2014 | Laser ships in arcs, new green enemies, the first two events that share something | [Red dots, 2014](https://rochefusion.com/devlog/165/red-dots), [Synergy, 2014](https://rochefusion.com/devlog/209/synergy) |
| October to December 2014 | The new rule for orbs. The first large boss, then later and more even places for the bosses | [Less is more, 2014](https://rochefusion.com/devlog/242/less-is-more), [Epic Proportions, 2014](https://rochefusion.com/devlog/235/epic-proportions), [Time flies, 2014](https://rochefusion.com/devlog/258/time-flies) |
| 1.1 (18 May 2015) | Helpers of bosses get tougher during a game. "Events no longer spawn inside the remainder of circular drone swarms". The snake boss is as likely as the other small bosses | [Update 1.1](https://rochefusion.com/news/364/first-free-content-update-now-out) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| If fights are bought from an income, decide on which side of a large one the wait should fall. Saving puts it before, a debt that is paid back first puts it after, at the same cost | [`QUEST-13`](../../specific/quests/README.md#QUEST-13), [`DUNG-19`](../../specific/dungeons/README.md#DUNG-19) | [Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation) |
| Give each part of a generator the range of prices that it can meet, and see that together they cover every budget that a game can reach | [`TAX-90`](../../general/taxonomy.md#TAX-90) | [Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation), [Hopoo Games, 2019](https://steamcommunity.com/games/632360/announcements/detail/1764756677254082128) |
| When random parts must add up to a price, a few random swaps at the end go a long way. Set their number beforehand | [`SBS-9`](../../general/search-based.md#SBS-9) | [Meet the Mastermind, 2014](https://www.moddb.com/games/rochefusion/news/meet-the-mastermind-a-technical-introduction-to-the-gameplay-generation) |
| Let each event name the space that it blocks, and free it only when its last member is gone. The second half came with a repair in update 1.1 | [Bullet patterns](../../specific/bullet-patterns/README.md): no rule yet | [Design document, Spikeys](https://rochefusion.com/design/spiky.pdf), [Update 1.1](https://rochefusion.com/news/364/first-free-content-update-now-out) |
| Count bad luck from the last real find, and look at what a forced draw does when it comes up empty | [`ITEM-10`](../../specific/items/README.md#ITEM-10) | [Less is more, 2014](https://rochefusion.com/devlog/242/less-is-more) |
| Don't put a fight that ends most games before the part that players like best. Move it, spread it evenly, and let a win pay at once | [`QUEST-32`](../../specific/quests/README.md#QUEST-32) | [Time flies, 2014](https://rochefusion.com/devlog/258/time-flies) |
| If fights never repeat, give each family of enemies a colour and a way to act that always go together, bosses included | [`TAX-66`](../../general/taxonomy.md#TAX-66) | [Cheating Newton's Laws, 2015](https://rochefusion.com/devlog/362/cheating-newtons-laws) |
| Ask players how hard each kind is before you trust its price, and look at how far the answers lie apart, not only at the average | [`DUNG-19`](../../specific/dungeons/README.md#DUNG-19), [`TAX-11`](../../general/taxonomy.md#TAX-11) | [Response tables, 2014](https://docs.google.com/spreadsheets/d/13LEmtDU0Wqd6BC7ggw-3CKwPl35bgn377eSSEXDxR74/htmlview) |
