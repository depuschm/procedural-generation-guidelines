# Galactic Arms Race: weapons bred from what players fire

Galactic Arms Race is a space shooter seen from above. You fly a small ship, fight pirates and aliens, and collect weapons. Nobody drew these weapons. Each is a small network that steers its own bullets, and the game breeds new ones from those that players fire most ([Stanley and Hastings, patent](https://patents.google.com/patent/US11007441B2/en)). It began as the doctoral work of Erin Hastings at the University of Central Florida, with Kenneth O. Stanley as advisor ([Hastings, 2009](https://stars.library.ucf.edu/etd/3997/)). The first public version came out in July 2009 ([Slashdot, 2009](https://games.slashdot.org/story/09/07/08/1419242/Experimental-Video-Game-Evolves-Its-Own-Content)), and since May 2014 the game has been on Steam ([Steam](https://store.steampowered.com/app/249610/)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

The question of this page: how far does one get if firing is the only thing that players are ever asked? In short:

- **The game asks nothing and still learns something.** Players never rate a weapon. They needn't even know that the game breeds anything ([patent](https://patents.google.com/patent/US11007441B2/en)).
- **The score doesn't say "liked".** Read literally, the published rule only lets a weapon climb that gets more than half of the shots. Below that, if weapons are used in turns, the one used last before a new one appears counts most ([our model](#what-a-shot-says), after the [patent](https://patents.google.com/patent/US11007441B2/en)).
- **The makers took strength out of the breeding.** A weapon's pattern and colours don't change its damage ([a developer, June 2014](https://steamcommunity.com/app/249610/discussions/0/522729358566938959/?ctp=2)). That keeps the weapons fair, and makes many of them a matter of looks.
- **The makers' best number leaves room for doubt.** Less than 4% of the kills came from the plain weapons that everybody starts with ([a developer, July 2014](https://steamcommunity.com/app/249610/discussions/0/37470847838078952/)). Players without any preference would get there as well, once they have picked up about 75 weapons ([our calculation](#two-per-cent-four-per-cent)).
- **Useful can beat pretty.** One player with several hours in the game wrote that firing in a straight line "was the only one I really needed" ([forum, July 2014](https://steamcommunity.com/app/249610/discussions/0/37470847838078952/)).

**Terms.** The makers call the network behind a weapon a *CPPN*: a neural network whose nodes use simple functions such as waves and bell curves. *NEAT* is Stanley's method for breeding networks that grow, and *cgNEAT* is its version for this game. *Fitness* is the score that decides who has children. In the game a weapon is an *isotope*. A *starter* is one of the plain weapons that everybody begins with, and the *pool* is a collection of weapons that the makers prepared.

**A note on evidence.** The makers speak here in five places: a patent, a short paper on one part of the game, the abstracts of three longer texts, the game's website, and a developer's posts in the Steam forum. The patent is the fullest account that we could read. It describes the game as an example of a wider idea, so its numbers may not be those of the game. The two main papers of 2009 and the thesis couldn't be opened, only their abstracts. Independent are the players' reviews and posts, the authors of a similar game, a textbook, and research on other systems. We opened no file of the game. Numbers of our own are marked, and [explained at the end](#how-our-numbers-were-made).

Related pages: [Picbreeder](../picbreeder/README.md) breeds pictures with the same kind of network, and people pick the parents. [Electric Sheep](../electric-sheep/README.md) breeds from votes. [Bullet patterns](../../specific/bullet-patterns/README.md) and [items](../../specific/items/README.md) cover what is bred here. The demo [Weapons bred from what the player fires](../../demos/weapon-evolution.html) rebuilds the loop.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Erin Hastings, Kenneth O. Stanley, Derick Janssen and others, as Evolutionary Games and the research group EPlex. Public since July 2009, at first as a free research game, sold from 2012, on Steam since 31 May 2014 (Developer, textbook) | [website, Developers](https://galacticarmsrace.blogspot.com/p/developers.html), [Slashdot, 2009](https://games.slashdot.org/story/09/07/08/1419242/Experimental-Video-Game-Evolves-Its-Own-Content), [PCG book, chapter 2](https://www.pcgbook.com/chapter02.pdf), [Steam](https://store.steampowered.com/app/249610/) |
| Generates | Weapons: the flight and the colours of their bullets. The systems of the galaxy aren't generated ([Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers): game bits) (Developer) | [patent](https://patents.google.com/patent/US11007441B2/en), [a developer, June 2014](https://steamcommunity.com/app/249610/discussions/0/522729358546416340/) |
| When | During play, whenever an enemy base falls (Developer) | [patent](https://patents.google.com/patent/US11007441B2/en) |
| Seed | None is named. A weapon is stored as its network (Developer) | [website, Server Help](https://galacticarmsrace.blogspot.com/p/server-help.html) |
| Approach | [Search](../../general/search-based.md) while the game runs. The players' use is the score (Developer) | [patent](https://patents.google.com/patent/US11007441B2/en) |
| How many players | One, or up to 32 on a server. Alone, the weapons come from your own three. On a server they come from everybody's (Developer) | [Steam](https://store.steampowered.com/app/249610/), [patent](https://patents.google.com/patent/US11007441B2/en) |

## Adopted references

- `8` [US 11,007,441 B2: Systems and methods for evolving content for computer games](https://patents.google.com/patent/US11007441B2/en) (Kenneth O. Stanley and Erin J. Hastings, filed 2010, granted 2021; Developer): the whole loop, with this game as its example: starters, pool, fitness, chances, single and multiplayer. **Start here.**
- `6` [Interactive Genetic Engineering of Evolved Video Game Content](https://www.pcgworkshop.com/archive/hastings2010interactive.pdf) (Erin J. Hastings and Kenneth O. Stanley, PCG Workshop 2010; Developer): the Weapons Lab, in which players change a weapon's numbers by hand, with a good short account of the game.
- `6` [Procedural Ennui and Game Development](https://steamcommunity.com/app/249610/discussions/0/37470847838078952/) (Steam forum, July 2014 to March 2015; Developer and Observed by players): a player explains why a straight weapon was enough, and a developer answers with numbers. The best page on what use can't show.
- `6` [Interesting play, couple questions](https://steamcommunity.com/app/249610/discussions/0/522729358566938959/) (Steam forum, June 2014; Developer): the same developer on damage, depth and an earlier number.
- `6` [Team Blockhead Wars: Generating FPS Weapons in a Multiplayer Environment](https://www.cs.oswego.edu/~alex/AlexPantaleevPCG2013.pdf) (Eric McDuffee and Alex Pantaleev, PCG Workshop 2013; Developer of another game): a first-person shooter "partly inspired by GAR" that scores its weapons in another way.
- `5` [Research](https://galacticarmsrace.blogspot.com/p/research.html) (the game's website; Developer): how the parts fit together, in the makers' plain words, and the list of their papers.
- `5` [Next patch: balancing and suggestions thread](https://steamcommunity.com/app/249610/discussions/0/34095051751755712/) (Steam forum, August 2014; Developer): the weapon effects that were added on top of the bred patterns, with their chances.
- `4` [Automatic Content Generation in the Galactic Arms Race Video Game](https://stars.library.ucf.edu/facultybib2000/1627/) (Erin J. Hastings, Ratan K. Guha and Kenneth O. Stanley, IEEE TCIAIG 1(4), 2009; Developer; the university's record, with the abstract only): the main paper. We couldn't open the text.

## How it works

The steps follow the patent, which explains the loop with this game. Where the released game says more, the row names it.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Start with weapons that work.** Three slots hold starters that shoot straight ahead. Random ones could all be "undesirable", the makers write. Starters can't have children, since everybody has them | A safe start | Developer (patent, website) | [patent](https://patents.google.com/patent/US11007441B2/en), [website, Client Help](https://galacticarmsrace.blogspot.com/p/client-help.html) |
| 2 | **Let every bullet ask the network.** In each frame a bullet hands over where it is, seen from the ship, and how far away that is. It gets back its speed to the side and forward, and its colour. So its path comes out of many small answers | [A picture as a function](../picbreeder/README.md#how-it-works), here of movement | Developer (patent) | [patent](https://patents.google.com/patent/US11007441B2/en) |
| 3 | **Count the firing.** The weapon in use gains fitness at a steady rate. The others in the same ship lose at the same rate. The score stays between 1 and 1,000 | Use as the score | Developer (patent; for the top also the achievement for "maximum Isotope fitness") | [patent](https://patents.google.com/patent/US11007441B2/en), [Steam, achievements](https://steamcommunity.com/achievements/249610) |
| 4 | **Wait for a base to fall.** Destroying an enemy base or a commander brings a new weapon | A drop as the clock | Developer (patent) | [patent](https://patents.google.com/patent/US11007441B2/en) |
| 5 | **Choose where it comes from.** The patent's example: 80% children, 10% copies from the pool, 10% random | Three sources | Developer (patent, "one example") | [patent](https://patents.google.com/patent/US11007441B2/en) |
| 6 | **Draw the parents.** Twice the fitness means twice the chance. If a starter is drawn, the game drops a random weapon from the pool instead. That is how the breeding gets going | Weighted choice | Developer (patent) | [patent](https://patents.google.com/patent/US11007441B2/en) |
| 7 | **Mix and change.** The two networks are lined up by marks that say which parts have a common origin. Changes can add nodes and links, so patterns can become more complex. NEAT's shelter for new kinds is left out, because a person selects | [NEAT](../../general/search-based.md#techniques) | Developer (patent) | [patent](https://patents.google.com/patent/US11007441B2/en) |
| 8 | **Show it before it counts.** The new weapon floats in space and fires by itself, so that one sees the pattern first. It can have children only after somebody has taken it | A look before the choice | Developer (patent), Observed by a player (the floating) | [patent](https://patents.google.com/patent/US11007441B2/en), [player's review, July 2014](https://steamcommunity.com/app/249610/reviews/?browsefilter=toprated&filterLanguage=all) |
| 9 | **Take it or leave it.** It replaces one of the three, or is broken up for material. A weapon that is thrown away leaves the population. The score never decides that | People as the filter | Developer (patent, website) | [patent](https://patents.google.com/patent/US11007441B2/en), [website, Client Help](https://galacticarmsrace.blogspot.com/p/client-help.html) |
| 10 | **Change it by hand, for a price.** In the Weapons Lab players pay with the material of weapons they didn't want. The changed weapon can have children again, also with those of other players | [Players in the search](../../general/taxonomy.md#TAX-61) | Developer (paper, website) | [Hastings and Stanley, 2010](https://www.pcgworkshop.com/archive/hastings2010interactive.pdf), [website, Client Help](https://galacticarmsrace.blogspot.com/p/client-help.html) |

On a server, the server does the breeding and sends the results to the players. It also keeps the most popular weapons. The pool lies there as files, and whoever runs the server may take weapons out or put others in ([website, Server Help](https://galacticarmsrace.blogspot.com/p/server-help.html)). The patent adds a list of weapons of people who have just left. It keeps the breeding going when few are playing ([patent](https://patents.google.com/patent/US11007441B2/en)).

The demo follows the patent's example with a simulated player. In step 3 a shot raises one weapon and lowers the others.

<div class="demo" data-demo="weapon-evolution" data-step="3" data-steps="1-7" markdown>

[Interactive demo: weapons bred from what the player fires, steps 1 to 7](../../demos/weapon-evolution.html#step=3&steps=1-7)

</div>

## What a shot says

Why should the other weapons lose? The patent gives two reasons. Some weapons need more shots to do their work, such as one that builds a wall against enemy bullets. And some people play more than others. With a plain count of shots, both would take over ([patent](https://patents.google.com/patent/US11007441B2/en)).

The cure changes what is measured. Say a weapon gets a share of all shots. It gains on that share and loses on the rest. So it only climbs if its share is above one half, and at most one of the three can do that. The other two sink to the bottom, no matter whether they are fired often or hardly ever. We played this through with a pilot who fires 100 shots between two bases:

| Shots with A, B and C | When C is used | Chance to become a parent: A, B, C | Source |
| --- | --- | --- | --- |
| 60, 25, 15 | Last, against the base | 97%, 1%, 2% | [our model](#how-our-numbers-were-made), after the [patent](https://patents.google.com/patent/US11007441B2/en) |
| 45, 35, 20 | Last, against the base | 3%, 42%, 55% | [our model](#how-our-numbers-were-made), after the [patent](https://patents.google.com/patent/US11007441B2/en) |
| 45, 35, 20 | First. A is used last | 96%, 2%, 2% | [our model](#how-our-numbers-were-made), after the [patent](https://patents.google.com/patent/US11007441B2/en) |
| 45, 35, 20 | Mixed at random, shot by shot | 54%, 28%, 18% | [our model](#how-our-numbers-were-made), after the [patent](https://patents.google.com/patent/US11007441B2/en) |
| 45, 35, 20, plain count without loss | At any time | 45%, 35%, 20% | [our model](#how-our-numbers-were-made) |

- **One clear favourite: the rule works.** It breeds almost only from the weapon that is used more than half of the time ([our model](#how-our-numbers-were-made)).
- **No clear favourite: the last one often wins.** Each of the three gains while it's in use and loses it again afterwards. New weapons come when a base falls. So whatever breaks bases breeds. It needs more than half as many shots as the weapon before it, and that can be enough even if it had the fewest of all ([our model](#how-our-numbers-were-made)).
- **In a shared world the faithful decide.** Playing longer doesn't help beyond the 1,000 points, but sticking to one weapon does. Next to a pilot of the first kind, the three weapons of one who changes get only 4 to 5% of the draws ([our model](#how-our-numbers-were-made)).

The patent calls the loss a strength, because it "emphasizes emerging new weapon trends" ([patent](https://patents.google.com/patent/US11007441B2/en)). That fits. The score says what you have fired most *lately*. Whether the game uses exactly this rule we can't tell. If the other two share one loss between them, the limit is a third, and two weapons can climb ([our model](#how-our-numbers-were-made)).

The demo tells this with a duck and three brushes, and counts through everything that can happen. The loss sharpens every lead in shots, whatever the reason for it. That's why it can't hold back a weapon that needs many. To count jobs in place of shots would (the demo's own counts).

<div class="demo" data-demo="which-brush-has-children" data-step="3" data-steps="1-6" markdown>

[Interactive demo: Which brush has children?, steps 1 to 6](../../demos/which-brush-has-children.html#step=3&steps=1-6)

</div>

Firing has more than one reason, and the game sees them all alike:

| You may fire a weapon because… | What the game does about it | What stays open | Source |
| --- | --- | --- | --- |
| it needs many shots | The loss for the others. The patent says that it "ensures that weapons that require more firing do not come to dominate" | In the demo above it does the opposite. A weapon that is used in 20 of 100 jobs but needs four times the shots gets about 75 of 100 draws, and about 50 with a plain count | [patent](https://patents.google.com/patent/US11007441B2/en) |
| you play all day | The top at 1,000 | In the demo the loss does most of this work. Somebody who changes weapons never comes near the top, however long they play. A loyal player still weighs more | [patent](https://patents.google.com/patent/US11007441B2/en) |
| you are trying it out | Nothing that we found. "Most players find a weapon, pick it up, test it, drop it again" | The shots vanish with the weapon, but they have already lowered the other two (our reading) | [a developer, August 2014](https://steamcommunity.com/app/249610/discussions/0/34095132084316687/) |
| nothing better has come along | One drop in five isn't a child, in the patent's example | Nobody can fire what never appeared | [patent](https://patents.google.com/patent/US11007441B2/en) |
| you like the plain starter | A random weapon from the pool drops | The wish for more of the same is lost (our reading) | [patent](https://patents.google.com/patent/US11007441B2/en) |
| it hits, although you find it dull | Nothing that we found | The heart of the matter, see [below](#two-per-cent-four-per-cent) | [forum, July 2014](https://steamcommunity.com/app/249610/discussions/0/37470847838078952/) |

Research on other systems says the same. Clicks and reading times are cheap to collect, but their "inherent biases are a key obstacle" to using them well ([Joachims, Swaminathan and Schnabel, 2016](https://arxiv.org/abs/1608.04468)). The PCG textbook calls data from use "usually noisy and based on assumptions", and answers to questions more reliable, but questions interrupt play ([PCG book, chapter 2](https://www.pcgbook.com/chapter02.pdf)). Its chapter 11 adds that the choice of the number can decide what wins: shots fired may favour other things than the time a player survives ([PCG book, chapter 11](https://www.pcgbook.com/chapter11.pdf)). And a system that learns from choices that it offered itself makes people more alike. That came out of a simulation of recommendations, in which the users weren't better off for it ([Chaney, Stewart and Engelhardt, 2018](https://arxiv.org/abs/1710.11214)).

## Two per cent, four per cent

Do bred weapons beat the plain ones? The makers treated the starters as the "control" in their experiment. A player can go back to one at any time, by scrapping a weapon at a station, and even gets money for it. A developer gave two numbers in the forum ([7 June 2014](https://steamcommunity.com/app/249610/discussions/0/522729358566938959/), [24 July 2014](https://steamcommunity.com/app/249610/discussions/0/37470847838078952/)):

| What was counted | Share with starters | Source |
| --- | --- | --- |
| Kills "during beta" | "only around 2%" | [a developer, 7 June 2014](https://steamcommunity.com/app/249610/discussions/0/522729358566938959/) |
| Kills by the end of the experiment, "several months, thousands of players, millions of shots fired" | "less than 4%" | [a developer, 24 July 2014](https://steamcommunity.com/app/249610/discussions/0/37470847838078952/) |

Nobody says whether these are two counts or two memories of one. Either way, few people went back for good. But does it show that bred weapons are *better*? Take a pilot who doesn't care at all. Each new weapon goes into a slot at random, and all three are fired alike. The starters' share of the shots is then 3 divided by the number of weapons picked up. After 75 it's 4%, after 150 it's 2%. If the starters go first, 50 and 100 are enough ([our calculation](#how-our-numbers-were-made)). A small share is what one gets anyway when there are three starters and very many other weapons. How many weapons those players had picked up isn't said.

The number answered a player who works in games marketing. After several hours they had found that a straight shot does the job, and that anything "that moved in a cool patern was less efficient" ([forum, July 2014](https://steamcommunity.com/app/249610/discussions/0/37470847838078952/)). The developer disagreed. Bullets can stop enemy bullets, and that "makes it so that a wide variety of guns are useful". The weapons with the most kills among players had "a huge amount of variety" ([forum, July 2014](https://steamcommunity.com/app/249610/discussions/0/37470847838078952/)).

The player's answer goes to the point. A nearly straight weapon that was bred counts as bred. One should sort all weapons by how far their bullets stray from a straight line, and then look at how often each sort is used, separately for fights against the computer and against people. "Just because it's popular doesn't make it the most efficient in the right hands" ([forum, July 2014](https://steamcommunity.com/app/249610/discussions/0/37470847838078952/)). That would be a good test. We found no sign that it was ever made.

## How weapons stay usable

We found no source that speaks of a program that tests a new weapon before it appears. The makers rely on other things:

| Means | How it helps | Evidence | Source |
| --- | --- | --- | --- |
| Strength isn't inherited | Damage comes mainly from the ship and its parts, with a bonus for rare weapons. The network only decides where bullets go and how they look, so breeding can't raise the damage | Developer | [a developer, 8 June 2014](https://steamcommunity.com/app/249610/discussions/0/522729358566938959/?ctp=2), [19 July 2014](https://steamcommunity.com/app/249610/discussions/0/41973820969008455/) |
| A plain weapon is always at hand | One can go back to it at any station | Developer | [website, Client Help](https://galacticarmsrace.blogspot.com/p/client-help.html), [a developer, July 2014](https://steamcommunity.com/app/249610/discussions/0/37470847838078952/) |
| A pool that people have checked | It holds "acceptable" weapons that the makers made or bred. They shape what new players see, and good ones may come back | Developer | [patent](https://patents.google.com/patent/US11007441B2/en) |
| Weapons may be bad | With three slots, nobody has to use a poor one ([`SBS-8`](../../general/search-based.md#SBS-8)) | Analysis (survey, with Stanley among its authors) | [Togelius et al., 2011](https://julian.togelius.com/Togelius2011Searchbased.pdf) |
| A bad one has a use | It's broken up for warheads and for the lab ([`ITEM-29`](../../specific/items/README.md#ITEM-29)) | Developer | [website, Client Help](https://galacticarmsrace.blogspot.com/p/client-help.html), [Hastings and Stanley, 2010](https://www.pcgworkshop.com/archive/hastings2010interactive.pdf) |
| An odd one has a use | Bullets stop bullets, so a weapon that hits nothing can still be a shield | Developer, Observed by players | [forum, July 2014](https://steamcommunity.com/app/249610/discussions/0/37470847838078952/), [reviews](https://steamcommunity.com/app/249610/reviews/?browsefilter=toprated&filterLanguage=all) |
| A weapon can be turned round | If it "just happens to fire in the opposite direction", a click reverses it | Developer | [website, Client Help](https://galacticarmsrace.blogspot.com/p/client-help.html) |

The first line deserves a second look. It settles the balance of damage once and for all. It also takes away most of what a new weapon could be good for. A player asked in June 2014 what else differs apart from pattern and colour. After a few hours they had three patterns that worked, and broke up everything else ([forum, June 2014](https://steamcommunity.com/app/249610/discussions/0/522729358566938959/)).

In August 2014 the makers put something on top. Rare weapons now got better values and up to three effects, such as fire, acid or side barrels ([a developer, 7 August 2014](https://steamcommunity.com/app/249610/discussions/0/34094415717643915/)). By the published chances, one weapon in five had at least one ([forum, 12 August 2014](https://steamcommunity.com/app/249610/discussions/0/34095051751755712/)). "In retrospect, those should have been in at release", wrote the developer ([forum, July 2014](https://steamcommunity.com/app/249610/discussions/0/37470847838078952/)). They also saw the danger. They didn't want quality to "trump weapon pattern simply due to rarity" ([forum, 12 August 2014](https://steamcommunity.com/app/249610/discussions/0/34095051751755712/)). A week later they consoled a player who had lost some old weapons: the new ones "are THAT much better" ([forum, August 2014](https://steamcommunity.com/app/249610/discussions/0/34094415844890846/)). Since then a shot can praise the flight of a weapon or its fire. The score can't tell the two apart (our reading). We found no word on whether effects are inherited.

**A recipe that doesn't always give the same dish.** Some weapons fired another pattern after the player had logged out and in again. The developer blamed "unstable equations" in them ([forum, July 2014](https://steamcommunity.com/app/249610/discussions/0/37470847805906695/)). A few also looked different on other people's computers ([forum, June 2014](https://steamcommunity.com/app/249610/discussions/0/522729359164295326/)). That can happen because each answer of the network decides the place of the next question. So a tiny difference can grow with every frame (our reading).

## What players say

Steam's community page shows 84 reviews, 39 for the game and 45 against it. The store counts 16 of them, half of them positive ([reviews](https://steamcommunity.com/app/249610/reviews/?browsefilter=toprated&filterLanguage=all), [Steam](https://store.steampowered.com/app/249610/), read on 27 December 2026). About 25 of the 84 speak of the weapons, and roughly a dozen like them or call them the best part. The complaints are of two kinds ([our count](#how-our-numbers-were-made)):

- **They look alike.** One player got a weapon "that looks exactly like the one you just got from the last base" ([review, December 2015](https://steamcommunity.com/app/249610/reviews/?browsefilter=toprated&filterLanguage=all)). Two more say much the same.
- **They don't hit.** The best weapons "are the starting weapons, or weapons with even tighter grouping of bullets than that" ([review, June 2014](https://steamcommunity.com/app/249610/reviews/?browsefilter=toprated&filterLanguage=all)). Three more mention patterns that miss, and one of these found a use for them as a barrier.

Reviews come from people who cared enough to write, so these are examples and no shares of all players. The achievements cover everybody who plays through Steam, but say less:

| Achievement | Players on Steam | Source |
| --- | --- | --- |
| Fired 1,000 shots, 10,000 shots | 13.6%, 4.2% | [Steam, achievements](https://steamcommunity.com/achievements/249610) |
| Collected 10 weapons, 100 weapons | 12.6%, 2.5% | [Steam, achievements](https://steamcommunity.com/achievements/249610) |
| Changed a weapon in the lab | 10.0% | [Steam, achievements](https://steamcommunity.com/achievements/249610) |
| Brought a weapon to the highest fitness | 6.9% | [Steam, achievements](https://steamcommunity.com/achievements/249610) |

So half as many people have brought a weapon to the top as have fired a thousand shots. Having one clear favourite isn't rare. And many people never got far enough to be asked anything at all (our reading).

The lab got two sorts of answers. "I have no idea what I am doing", wrote one player ([forum, June 2014](https://steamcommunity.com/app/249610/discussions/0/522729358566938959/)). Another worked like a breeder: start with a plain weapon, change it, test it, and take the change back if it's worse. They asked for three steps back instead of one ([forum, June 2014](https://steamcommunity.com/app/249610/discussions/0/522730075831744202/)). The makers' paper had named an undo as a possible improvement ([Hastings and Stanley, 2010](https://www.pcgworkshop.com/archive/hastings2010interactive.pdf)).

## Other ways to ask

| System | What people do | What the program makes of it | What is hard about it | Source |
| --- | --- | --- | --- | --- |
| Galactic Arms Race | Fire | A score for use, against the other two weapons | It costs the player nothing and doesn't say why | [patent](https://patents.google.com/patent/US11007441B2/en) |
| Team Blockhead Wars (2013, unfinished) | Carry a weapon, and kill with it | A score from the time and the kills. New weapons every ten minutes. Each is then trimmed to a fixed limit of damage per second, or all would grow towards one best weapon | Kills reward strength even more than shots do (our reading). The paper reports no test with outsiders | [McDuffee and Pantaleev, 2013](https://www.cs.oswego.edu/~alex/AlexPantaleevPCG2013.pdf) |
| Picbreeder (from 2007 or 2008) | Look at 15 pictures and pick the parents | No score at all | A clear answer, but people tire: half of the recorded sessions had 11 rounds or fewer | [Picbreeder](../picbreeder/README.md#how-it-works), [Earle et al., 2026](https://arxiv.org/abs/2605.23908) |
| Electric Sheep (numbers from 2004) | Vote up or down, ten times a day at most | A score that fades from day to day | Exact copies of favourites got hardly any votes, so the votes measure luck or novelty as well | [Electric Sheep](../electric-sheep/README.md#what-the-numbers-can-show), [Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf) |
| Petalz (2012 and later) | Breed flowers, and sell seeds to others for play money | No score. Breeders pick what they like, and buyers what they want | A price says that somebody wants it. It needs a game that is about having flowers (our reading) | [Risi et al., 2012, abstract](https://stars.library.ucf.edu/scopus2010/3850/), [2016, abstract](https://stars.library.ucf.edu/scopus2015/2960/), [Risi et al., 2014](https://www.pcgworkshop.com/archive/risi2014automatically.pdf) |

The less a system asks, the more people take part, and the less each answer says (our reading). Three things come back in most of them:

- **A start that people made.** Team Blockhead Wars also begins with two fixed weapons that "do not contribute to evolution" ([McDuffee and Pantaleev, 2013](https://www.cs.oswego.edu/~alex/AlexPantaleevPCG2013.pdf)). Electric Sheep replaced most of its random genomes with old favourites ([Draves, 2007](https://draves.org/aoae07/draves-aoae07.pdf)).
- **A limit on one person.** Here it's the top at 1,000. In Electric Sheep it's the ten votes a day, brought in after some had voted many times in a row ([Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf)).
- **A score that fades,** by the shots of the others here, by the day there ([patent](https://patents.google.com/patent/US11007441B2/en), [Draves, 2005](https://draves.org/evomusart05/evomusart05draves.pdf)).

The later steps compare ten ways to ask. One result fits step 9 of the table above, where people decide which weapon goes. In the demo this matters more than who has children. If the least liked brush of three is thrown out each time, 2.7 of them are liked after 60 pictures, even with parents drawn blindly. If any one may go, it's 2.1 even with perfect parents (the demo's own counts). So a player who throws weapons away may do more for the breeding than the score does (our reading).

<div class="demo" data-demo="which-brush-has-children" data-step="9" data-steps="7-10" markdown>

[Interactive demo: Which brush has children?, steps 7 to 10](../../demos/which-brush-has-children.html#step=9&steps=7-10)

</div>

## The patent, in plain words

The research foundation of the University of Central Florida filed the idea in June 2010 and got the patent in May 2021, after a refusal in 2019. Google's record expects it to run until July 2032 ([patent record](https://patents.google.com/patent/US11007441B2/en)). We aren't lawyers. As we read claim 1, it covers a game that does all of this, again and again: a player gets an item for themselves, the game scores it by how much they use it, and a new item is made in one of three ways, each with its chance: from the scored item, at random, or from a prepared pool. Everybody can find the new item, and it shares something with the old one. Networks aren't mentioned in the claims, and neither are weapons ([patent, claims](https://patents.google.com/patent/US11007441B2/en)).

Did that keep others from trying? We found no source that says so, and none that says why so few shooters followed. We found one that did, Team Blockhead Wars. Three facts may have played a part, but this is our guess. The idea needs many players at the same time, and reviews from 2014 on speak of empty servers ([reviews](https://steamcommunity.com/app/249610/reviews/?browsefilter=toprated&filterLanguage=all)). It needs weapons that may be bad. And the makers themselves came to the view that patterns alone aren't enough ([forum, July 2014](https://steamcommunity.com/app/249610/discussions/0/37470847838078952/)).

## Where the accounts differ

| Question | One account | Another | What we make of it | Source |
| --- | --- | --- | --- | --- |
| Is there a highest fitness? | None, in one version | 1,000 | The released game has a maximum, and its achievement's internal name is "fitness1000" | [patent](https://patents.google.com/patent/US11007441B2/en), [Steam, achievements](https://steamcommunity.com/achievements/249610) |
| Where does evolution start? | With the simple weapons that shoot straight | Starters have no children. The first ones come from the pool | The makers' word counts | [PCG book, chapter 2](https://www.pcgbook.com/chapter02.pdf), [patent](https://patents.google.com/patent/US11007441B2/en) |
| What is counted? | How often a weapon is fired | How often it's fired "relative to how long it sits unused" | The second has Stanley among its authors and fits the patent | [PCG book, chapter 11](https://www.pcgbook.com/chapter11.pdf), [Togelius et al., 2011](https://julian.togelius.com/Togelius2011Searchbased.pdf) |
| Who made the weapons? | "All player weapons are generated by the cgNEAT algorithm" | The makers prepared starters and pool. Some of the pool was bred, too | The shop text rounds up | [Steam](https://store.steampowered.com/app/249610/), [patent](https://patents.google.com/patent/US11007441B2/en) |
| How many players? | "Over 1,000 online players" who killed over a million enemies, "mostly with evolved weapons" | "Thousands of players" | The first is from a paper of 2010, the second a memory of 2014. We found no exact number | [Hastings and Stanley, 2010](https://www.pcgworkshop.com/archive/hastings2010interactive.pdf), [a developer, July 2014](https://steamcommunity.com/app/249610/discussions/0/37470847838078952/) |
| First release | 2009 | 2010 | The game was public in July 2009. The textbook may mean a later version | [Slashdot, 2009](https://games.slashdot.org/story/09/07/08/1419242/Experimental-Video-Game-Evolves-Its-Own-Content), [PCG book, chapter 2](https://www.pcgbook.com/chapter02.pdf) |

## What we didn't find

- The chances, the number of points for a shot, and the first score of a new weapon in the released game. There is "no public version" of the code ([a developer, November 2016](https://steamcommunity.com/app/249610/discussions/0/217691032447637171/)).
- A weapon's family tree, or any data on which weapons were bred and how old their lines are. The game shows players where a weapon comes from ([website, Client Help](https://galacticarmsrace.blogspot.com/p/client-help.html)), but we found no such data online.
- A comparison with random weapons, or with weapons that people designed. The abstracts say that players discover "a wide variety of appealing content" ([Hastings, Guha and Stanley, 2009](https://stars.library.ucf.edu/facultybib2000/1627/)). They don't say how that was judged.
- The size and the making of the pool ([patent](https://patents.google.com/patent/US11007441B2/en)).
- A sequel. In August 2015 a developer wrote that it would be made with Unreal Engine 4 ([forum, August 2015](https://steamcommunity.com/app/249610/discussions/0/520518053428043891/)).

## Family

One other game names this one as a source for its weapons. The table is data from [lineage.csv](../lineage.csv), shown with the other families on [Families of games](../families.md):

<!-- lineage:galactic-arms-race -->

| Game | Year | Descends from | What it changed in generation | Evidence | Source |
| --- | --- | --- | --- | --- | --- |
| Galactic Arms Race | 2009 | — | The first of this family: weapons bred while people play, from which ones they fire. Before it came NEAT Particles, a program in which one person breeds particle effects | Developer (website) | [Research](https://galacticarmsrace.blogspot.com/p/research.html) |
| Team Blockhead Wars | 2013 | Galactic Arms Race (partly inspired by) | A first-person shooter, unfinished: each weapon is a row of numbers, scored by the time it is carried and by its kills, and trimmed to a limit of damage | Developer (paper) | [McDuffee and Pantaleev, 2013](https://www.cs.oswego.edu/~alex/AlexPantaleevPCG2013.pdf) |

<!-- /lineage:galactic-arms-race -->

## Versions

| When | What changed in generation | Source |
| --- | --- | --- |
| 2007 | NEAT Particles, a program in which one person breeds particle effects by picking them. The makers call it "a predecessor to GAR" (Developer) | [website, Research](https://galacticarmsrace.blogspot.com/p/research.html), [patent, list of papers](https://patents.google.com/patent/US11007441B2/en) |
| April and July 2009 | A video of an early version, and then the free game (Developer) | [EPlex, video](https://www.youtube.com/watch?v=QiBOk6ar1mg), [Slashdot, 2009](https://games.slashdot.org/story/09/07/08/1419242/Experimental-Video-Game-Evolves-Its-Own-Content) |
| 2010 | The Weapons Lab is described, for "a future release" (Developer) | [Hastings and Stanley, 2010](https://www.pcgworkshop.com/archive/hastings2010interactive.pdf) |
| 2012 to January 2013 | The commercial version (textbook, press) | [PCG book, chapter 2](https://www.pcgbook.com/chapter02.pdf), [Dad's Gaming Addiction, 2013](https://www.dadsgamingaddiction.com/galactic-arms-race/) |
| 31 May 2014 | On Steam (Official data) | [Steam](https://store.steampowered.com/app/249610/) |
| By July 2014 | Weapons are shared between playing alone and online, as testers had asked. So what one breeds alone can meet the weapons of others (Developer; the second sentence is our reading) | [forum, July 2014](https://steamcommunity.com/app/249610/discussions/0/37470848092091159/) |
| August 2014 | Effects and better values for rare weapons. Chances: 50% common, 30% uncommon, 10% rare, 7% epic, 3% artifact (Developer) | [forum, 7 August 2014](https://steamcommunity.com/app/249610/discussions/0/34094415717643915/), [12 August 2014](https://steamcommunity.com/app/249610/discussions/0/34095051751755712/) |
| April 2017 | The official server goes down after a break-in, "temporarily" (Developer) | [Steam news, 28 April 2017](https://store.steampowered.com/news/app/249610/view/2870438037408626007) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| If use is your score, count it against what else could have been used at that moment, and limit what one person can add. Then work out on paper when the score goes up. Here it takes more than half of the shots, or the last word before a drop | [`SBS-37`](../../general/search-based.md#SBS-37), [`SBS-34`](../../general/search-based.md#SBS-34), [`SBS-1`](../../general/search-based.md#SBS-1) | [patent](https://patents.google.com/patent/US11007441B2/en), [Joachims et al., 2016](https://arxiv.org/abs/1608.04468), [our model](#how-our-numbers-were-made) |
| Before you take pride in a share, work out what it would be if nobody cared | [`SBS-34`](../../general/search-based.md#SBS-34) for votes, [`TAX-20`](../../general/taxonomy.md#TAX-20) for random content as a lower bound | [forum, July 2014](https://steamcommunity.com/app/249610/discussions/0/37470847838078952/), [our calculation](#how-our-numbers-were-made) |
| Give new players a plain start that works and has no children, begin the breeding from a checked pool, and go on mixing some of it in | [`SBS-38`](../../general/search-based.md#SBS-38), [`BUL-10`](../../specific/bullet-patterns/README.md#BUL-10) for patterns | [patent](https://patents.google.com/patent/US11007441B2/en), [McDuffee and Pantaleev, 2013](https://www.cs.oswego.edu/~alex/AlexPantaleevPCG2013.pdf), [Draves, 2007](https://draves.org/aoae07/draves-aoae07.pdf) |
| Breed how an item behaves, and set its strength elsewhere, by the ship or by a limit. Otherwise use will breed strength | [`ITEM-31`](../../specific/items/README.md#ITEM-31), [`ITEM-1`](../../specific/items/README.md#ITEM-1) for the limit | [a developer, June 2014](https://steamcommunity.com/app/249610/discussions/0/522729358566938959/?ctp=2), [McDuffee and Pantaleev, 2013](https://www.cs.oswego.edu/~alex/AlexPantaleevPCG2013.pdf) |
| Then make sure that behaviour matters. If a straight shot does every job, all other patterns are decoration | [`DESIGN-42`](../../specific/game-design/README.md#DESIGN-42), [`BUL-4`](../../specific/bullet-patterns/README.md#BUL-4), [`ECO-19`](../../specific/ecosystems-and-economies/README.md#ECO-19) | [forum, July 2014](https://steamcommunity.com/app/249610/discussions/0/37470847838078952/), [reviews](https://steamcommunity.com/app/249610/reviews/?browsefilter=toprated&filterLanguage=all) |
| Don't add a strong quality to a thing whose use you are measuring, or count it apart. After that the use speaks of the new quality | [`TAX-57`](../../general/taxonomy.md#TAX-57) is close. No rule yet | [forum, August 2014](https://steamcommunity.com/app/249610/discussions/0/34094415844890846/), [12 August 2014](https://steamcommunity.com/app/249610/discussions/0/34095051751755712/) |
| Give a result that nobody wants a small, sure use | [`ITEM-29`](../../specific/items/README.md#ITEM-29) | [Hastings and Stanley, 2010](https://www.pcgworkshop.com/archive/hastings2010interactive.pdf), [website, Client Help](https://galacticarmsrace.blogspot.com/p/client-help.html) |
| Let players see an item work before they choose. Then leaving it is an answer, too | [Items](../../specific/items/README.md): no rule yet | [patent](https://patents.google.com/patent/US11007441B2/en), [review, July 2014](https://steamcommunity.com/app/249610/reviews/?browsefilter=toprated&filterLanguage=all) |
| Test that a stored result still behaves the same when it's loaded, and on another machine, above all if each step builds on the one before | [`SEED-45`](../../general/randomness.md#SEED-45) | [forum, July 2014](https://steamcommunity.com/app/249610/discussions/0/37470847805906695/), [June 2014](https://steamcommunity.com/app/249610/discussions/0/522729359164295326/) |

## How our numbers were made

**The score.** Three weapons start with a fitness of 1. For each shot the fired one gains a point and each of the other two loses one, between 1 and 1,000. When the base falls, a weapon's chance is its fitness divided by the sum. The table shows the state after 400 bases. In the second row the numbers are 1, 16 and 21 at the fall of every base. With 400 shots for each base they become 1, 61 and 81, and the chances 1, 43 and 57%. The first score doesn't matter in the long run, because everything below one half sinks to the bottom. For the pilot who mixes at random we took the average over 20 runs of 800 bases. With turns of 10 or 30 shots in place of single ones, A gets 62 to 64%. If the two losers share one point between them, two weapons climb: A and B then take nearly all draws in the long run, and C about 4% at most. We took a new weapon's parents one by one and left out what happens when a starter is drawn. A second program, written apart in another language, adds whole turns at once and solves the random pilot as a chain of states without any chance. It gets the same numbers: 1, 16 and 21 for the second row, 54, 28 and 18% for the fourth ([the rule is in the patent](https://patents.google.com/patent/US11007441B2/en)).

**What the model can't show.** The patent gives the rule in words, for "some embodiments", and names no unit. We don't know how many shots a base takes, whether people use their weapons in turns, or whether the released game does it this way. The model shows what the published words mean, and not what happened in the game ([patent](https://patents.google.com/patent/US11007441B2/en)).

**In a shared world.** The loyal pilot's three weapons have 987 to 1,002 points together, those of the one who changes 38 to 48. That is 3.7 to 4.6% of the sum ([patent](https://patents.google.com/patent/US11007441B2/en) for the rule).

**The starters.** A weapon that is picked up replaces a slot at random. After n of them the share of starters in the slots is two thirds to the power of n. Summed over all stretches and divided by their number, that is 3 divided by n for large n. If starters are replaced first, it's 2 divided by n. We take a kill for a shot, and all three slots as used alike. A simulation of 20,000 pilots gave 4.01% after 75 and 2.00% after 150 ([the two shares are in the forum](https://steamcommunity.com/app/249610/discussions/0/37470847838078952/)).

**The reviews.** We read all 84 that the community page shows for all languages. Whether a review speaks of the weapons is a reading by hand, hence "about". Alike: three. Missing: four ([reviews](https://steamcommunity.com/app/249610/reviews/?browsefilter=toprated&filterLanguage=all)).

## Tutorials and further reading

- `5` [Evolving Particle Weapons in Galactic Arms Race](https://www.youtube.com/watch?v=N8q2uOwWcFc) (AI and Games, June 2014, video, 10 minutes; Analysis): the game in motion, and the idea in simple words.
- `5` [The Saturday Paper: Procedural Guneration](https://www.gamedeveloper.com/design/the-saturday-paper-procedural-guneration) (Michael Cook, 2013; Analysis): what is good about Team Blockhead Wars, and what a central server could do with the data of all players.
- `4` [Automatically Categorizing Procedurally Generated Content for Collecting Games](https://www.pcgworkshop.com/archive/risi2014automatically.pdf) (Sebastian Risi, Joel Lehman, David B. D'Ambrosio and Kenneth O. Stanley, PCG Workshop 2014; Developer): how Petalz sorts bred flowers into 80 kinds, so that players have something to collect.
