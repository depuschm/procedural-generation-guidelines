# Impossible Creatures: two animals, one body, one price

Impossible Creatures is a real-time strategy game by Relic Entertainment, published by Microsoft. It came out in January 2003 ([Microsoft, January 2003](https://news.microsoft.com/source/2003/01/08/lions-tigers-and-impossible-creatures-roar-into-stores-today/)), and a version for today's computers has been on Steam since November 2015 ([GameSpew, 2015](https://www.gamespew.com/2015/11/impossible-creatures-evolving-rts/)). Its soldiers aren't given. The player picks two animals, takes the head from one and the legs from the other, and the game makes a living unit of it: a shark that walks on land, a rhino with the wings of a snowy owl ([Microsoft, January 2003](https://news.microsoft.com/source/2003/01/08/lions-tigers-and-impossible-creatures-roar-into-stores-today/)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

This page asks how two finished animals become one, what the result can do, and what it should cost. In short:

- **The player chooses the parts, and the game does the sums.** For each part of the body one says whose it is. Health, damage, armour, speed, abilities, price and level follow from that ([GamesFirst, February 2003](https://www.gamesfirst.com/articles/2003/impossible-creatures-review/), [GameSpew, 2015](https://www.gamespew.com/2015/11/impossible-creatures-evolving-rts/)).
- **How the bodies are joined, we can't tell in full.** The makers are said to have explained it in a development diary of 2002, on a site that we may not read ([Oliveira, April 2016](https://yankooliveira.tumblr.com/post/142813974028/digital-archaeology-is-an-impossible-creature)). We have a short statement by somebody at Relic, and the accounts of two later makers who know this game and met the same problems ([Oliveira, May 2016](https://www.gamedeveloper.com/programming/your-problems-are-not-always-what-they-seam-combining-different-meshes-into-seamless-procedural-characters), [RujiK, 2022](https://www.youtube.com/watch?v=ohYIUxmxI-I)).
- **Thousands of creatures were possible, by some counts tens of thousands, and few were used.** The head of Relic expected a third of them to be of use ([4Gamer, February 2002](https://www.4gamer.net/games/002/G000250/20020228225545/)). A reviewer looked up the best ones on the internet before playing ([GameSpew, 2015](https://www.gamespew.com/2015/11/impossible-creatures-evolving-rts/)).
- **A price for parts misses what the parts do together.** A fan project has been teaching the price for years ([Tellurian notes, 2.8 and 2.9](https://steamcommunity.com/sharedfiles/filedetails/changelog/655968653?p=3)). In [our model](#what-must-a-price-know) it isn't adding up that does the harm, as we had expected. It's adding up percentages. And no price is fair both to armies that fight all at once and to armies that fight one by one.

A note on evidence. The makers speak on this page through two reports from 2002, a press release and a statement from a forum that somebody else quotes (Developer). For the finished game we rely on reviews and on two texts by players who took its rules seriously (Observed, Analysis). *Tellurian* is a mod by players, on Steam since 2016. Its makers describe their own changes, not Relic's rules. Nothing here comes from the game's files. A player has posted what is said to be a guide by Relic for people who make their own animals. We saw no licence with it and left it out. *Our model* is a small program of our own.

Related pages: in [Spore](../spore/README.md) the player builds a body from parts, and the game teaches it to walk. [Borderlands](../borderlands/README.md) puts guns together from parts by lot. [Phoenix Point](../phoenix-point/README.md) lets the enemy choose its body parts. [Wobbledogs](../wobbledogs/README.md) breeds bodies from genes.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Relic Entertainment. January 2003 for Windows; the free add-on Insect Invasion with 15 more animals in June 2003; Steam Edition by THQ Nordic, then called Nordic Games, in November 2015 | [Microsoft, January 2003](https://news.microsoft.com/source/2003/01/08/lions-tigers-and-impossible-creatures-roar-into-stores-today/), [4Gamer, June 2003](https://www.4gamer.net/games/002/G000250/20030621194206/), [Steam, Impossible Creatures](https://store.steampowered.com/app/324680/), [COGconnected, 2015](https://cogconnected.com/review/impossible-creatures-review/) |
| Generates | A unit for every choice of two animals and their parts: body, movement, numbers, abilities, price. In the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers) these are game bits (our sorting) | [GamesFirst, February 2003](https://www.gamesfirst.com/articles/2003/impossible-creatures-review/) |
| When | While the player designs an army, before or during a game. For multiplayer one makes them in advance | [GamesFirst, February 2003](https://www.gamesfirst.com/articles/2003/impossible-creatures-review/), [4Gamer, February 2002](https://www.4gamer.net/games/002/G000250/20020228225545/) |
| Seed | We found no source that names one. Nothing suggests that chance plays a part | [GameSpew, 2015](https://www.gamespew.com/2015/11/impossible-creatures-evolving-rts/) |
| Approach | Constructive, with [mixed authorship](../../general/taxonomy.md#how-a-generator-behaves-seven-axes): the player decides which parts, the program what they add up to (our sorting) | [Ghoul King, Customization, 2018](https://vigaroeentertainment.blogspot.com/2018/09/impossible-creatures-customization.html) |

## Adopted references

- `6` [Impossible Creatures: Customization Mechanics](https://vigaroeentertainment.blogspot.com/2018/09/impossible-creatures-customization.html) (Ghoul King, September 2018; Analysis): the fullest text on how size, armour and parts turn into strength and price, and why some mixes are simply better. **Start here.**
- `6` [Your problems are not always what they seam](https://www.gamedeveloper.com/programming/your-problems-are-not-always-what-they-seam-combining-different-meshes-into-seamless-procedural-characters) (Yanko Oliveira, May 2016; Developer of another game): how to join two bodies at an open edge without a visible seam.
- `6` [Monster Breeding](https://www.youtube.com/watch?v=ohYIUxmxI-I) (RujiK the Comatose, April 2022, video; Developer of another game): what goes wrong when two bodies are averaged, and how the maker of [Critter Crosser](../critter-crosser/README.md) mended it.
- `5` [Impossible Creatures at the IGF 2002](https://www.4gamer.net/games/002/G000250/20020228225545/) (Okutani, 4Gamer, February 2002, in Japanese; Developer, reported): Alex Garden, head of Relic, on parts, abilities, levels and how many mixes are of use.
- `5` [Tellurian, change notes](https://steamcommunity.com/sharedfiles/filedetails/changelog/655968653?p=3) (the2ndSign and others, since 2016; makers of a mod): the longest record of how one learns to price a mixed creature.
- `4` [Impossible Creatures 101](https://steamcommunity.com/sharedfiles/filedetails/?id=553316371) (wolfcubs and others, 2015 to 2020; players' guide): how to choose nine creatures, with quotations from the official strategy guide.
- `4` [Impossible Creatures Preview](https://www.gamesfirst.com/articles/2002/impossible-creatures-preview-pc/) (GamesFirst, May 2002; Developer, reported): the lead developer's own count at a trade fair.

## From two animals to one unit

The steps follow the player's path. No source tells in which order the program works.

| Step | What happens | Evidence | Source |
| --- | --- | --- | --- |
| 1. Get animals | In the campaign the hero shoots wild animals with a tranquiliser gun to sample their DNA. In multiplayer all are there from the start | Observed | [GameSpew, 2015](https://www.gamespew.com/2015/11/impossible-creatures-evolving-rts/) |
| 2. Pick two | Always two. An army may hold nine such mixes | Observed | [Worthplaying, February 2003](https://worthplaying.com/article/2003/2/6/reviews/8130-pc-review-impossible-creatures/) |
| 3. Choose each part | Head, front legs, torso, hind legs and tail can each come from one parent or the other. An early report speaks of up to six parts for each animal, wings among them | Observed | [COGconnected, 2015](https://cogconnected.com/review/impossible-creatures-review/), [Quarter to Three, May 2001](https://quartertothree.com/features/e3_2001/sigma/sigma.shtml) |
| 4. See it | The animals' parts stand on both sides of the screen, the finished creature in the middle, its numbers below. They change with every choice | Observed | [Worthplaying, February 2003](https://worthplaying.com/article/2003/2/6/reviews/8130-pc-review-impossible-creatures/) |
| 5. Size | The mix gets the size of the larger parent, in steps up to 10. Health, damage and range grow with size | Analysis | [Ghoul King, Customization, 2018](https://vigaroeentertainment.blogspot.com/2018/09/impossible-creatures-customization.html) |
| 6. Numbers | What the parts bring is added up. A cheetah's legs give speed, a porcupine's body armour. Sight comes from the head alone | Observed, Analysis | [GamesFirst, February 2003](https://www.gamesfirst.com/articles/2003/impossible-creatures-review/), [Ghoul King, Customization, 2018](https://vigaroeentertainment.blogspot.com/2018/09/impossible-creatures-customization.html) |
| 7. Abilities | Most sit in one part. To fly, a mix of owl and rhino must keep the wings, and to ram, the rhino's head. A few come with any part of the animal, such as the wolf's strength in a pack | Observed; the last from a players' guide | [Worthplaying, February 2003](https://worthplaying.com/article/2003/2/6/reviews/8130-pc-review-impossible-creatures/), [Impossible Creatures 101](https://steamcommunity.com/sharedfiles/filedetails/?id=553316371) |
| 8. Level and price | Each mix gets a level from 1 to 5, which must be researched first, and a price in coal and electricity. In early 2002 the level followed from how rare the parents are. In the finished game strong parents can also give a mix of level 1 | Developer, 2002; official guide, as players quote it | [4Gamer, February 2002](https://www.4gamer.net/games/002/G000250/20020228225545/), [Impossible Creatures 101](https://steamcommunity.com/sharedfiles/filedetails/?id=553316371) |
| 9. Advice | An "army analyzer" looks at the nine mixes and says what the army lacks | Observed | [Worthplaying, February 2003](https://worthplaying.com/article/2003/2/6/reviews/8130-pc-review-impossible-creatures/) |

**What isn't allowed** is little. There are never more than two parents. Armour stops at 90%. A creature that flies is at least of level 3. One of level 1 can't swim, fly or shoot ([Ghoul King, Customization, 2018](https://vigaroeentertainment.blogspot.com/2018/09/impossible-creatures-customization.html)). We found no source that says which parts look bad together, or whether the makers barred any.

The demo goes through rows 3 to 8 with animals and numbers of our own. Speed is added up, sight comes from the head, and an ability comes with its part. Then a mouse gets a whale's tail. The last step has six animals, and 480 creatures can be made from them. Its best pair is almost never the two tallest animals: size counts for the whole creature, and a gap, such as no legs, can't be made up for by a good head.

<div class="demo" data-demo="one-creature-from-two-animals" data-step="5" data-steps="1-8" markdown>

[Interactive demo: How one creature is made from two animals, steps 1 to 8](../../demos/one-creature-from-two-animals.html#step=5&steps=1-8)

</div>

## How do two bodies become one?

A short statement by a person from Relic has come down to us. Yanko Oliveira quotes it from a forum that no longer answers. The animals "are made out of bezier patch meshes". What says which part hangs on which limb "is dropped after combining", so "they essentially become one limb post-combine" ([Oliveira, April 2016](https://yankooliveira.tumblr.com/post/142813974028/digital-archaeology-is-an-impossible-creature)). A Bézier patch is a curved piece of surface that a few points steer. As we read it, joining two such surfaces means making the points along the cut agree, and the triangles come later. The address of the thread shows what the question was: can finished creatures serve as base animals again? With the marks gone, that isn't simple (our reading). The rest of Oliveira's post looks at shapes captured from the running game and at tools of modders. We left it out.

The rest is in a development diary at IGN, whose address carries the date 18 November 2002. Oliveira found it in 2016, after days of searching, and says that the makers "explain exactly how things work" there ([Oliveira, April 2016](https://yankooliveira.tumblr.com/post/142813974028/digital-archaeology-is-an-impossible-creature)). IGN is closed to us, so this page doesn't know what it says.

Two later makers know this game well. Oliveira studied it before joining bodies of their own ([Oliveira, May 2016](https://www.gamedeveloper.com/programming/your-problems-are-not-always-what-they-seam-combining-different-meshes-into-seamless-procedural-characters)), and RujiK names it as an inspiration ([PC Gamer, April 2022](https://www.pcgamer.com/and-now-a-cute-monster-breeding-game-from-a-former-genetic-engineering-tech/)). Neither says how Relic did it. But they had to answer the same questions:

| Question | An answer | From | Source |
| --- | --- | --- | --- |
| Where the two surfaces meet | Mark the points along the open edge of both parts by hand, in advance. In the game, move each point of the guest onto its partner on the host, and average the directions in which the surface faces there. Best is the same number of points on both edges, or nearly the same. If one side has more, change the host as well, or let several points go to one | Bestiarium, by Yanko Oliveira | [Oliveira, May 2016](https://www.gamedeveloper.com/programming/your-problems-are-not-always-what-they-seam-combining-different-meshes-into-seamless-procedural-characters) |
| One long, one short | Bring both bodies to the same length first. Before that, the back half of a weasel was simply stuck on behind the hamster | [Critter Crosser](../critter-crosser/README.md), by RujiK, then without a final name | [RujiK, 2022](https://www.youtube.com/watch?v=ohYIUxmxI-I) |
| Eight legs and four | Keep the number between those of the parents. At first only the length of the legs was averaged, and a spider with a dog gave twelve | Critter Crosser | [RujiK, 2022](https://www.youtube.com/watch?v=ohYIUxmxI-I) |
| How it walks | Let no recording decide. A foot stays where it is until it's too far from where its next step would end. The knee follows from hip and foot | Critter Crosser, 2020 | [RujiK, 2020](https://www.youtube.com/watch?v=z_fmMD-Gazw) |
| Two skeletons, two sets of recordings | Not solved in the article. They would have to be "mashed up together, along with their animations, in runtime" | Bestiarium | [Oliveira, May 2016](https://www.gamedeveloper.com/programming/your-problems-are-not-always-what-they-seam-combining-different-meshes-into-seamless-procedural-characters) |

The next demo takes the first row of the table apart with a plush lizard and a tail from another toy. Moving the points closes the gap, and averaging the directions takes the jump out of the light. Neither does the other's work. "Very close" to the same number, as the article puts it, turns out to be too little. If the edge that moves has 11 points for 12, the hole is as deep as with 6 for 12. So the edge with more points should move.

<div class="demo" data-demo="the-lizard-with-the-borrowed-tail" data-step="3" data-steps="2-6" markdown>

[Interactive demo: The lizard with the borrowed tail, steps 2 to 6](../../demos/the-lizard-with-the-borrowed-tail.html#step=3&steps=2-6)

</div>

**Swapping and blending are two different things.** In Impossible Creatures each part is wholly from one parent, so there are seams to hide. RujiK takes the average of both parents in every segment of the body. That should leave no seam (our reading), but it needs rules for what can't be averaged, such as eyes ([RujiK, 2022](https://www.youtube.com/watch?v=ohYIUxmxI-I)).

**Then the finished body must fit into the world.** Tellurian adds animals to the original. In 2020 its makers had to shorten very long units, which "can no longer teleport", and to do away with units so small that they fit through a gap of one tile ([Tellurian notes, 2.6.3 and 2.7](https://steamcommunity.com/sharedfiles/filedetails/changelog/655968653?p=4)). In 2022 they mended the size of heads for the bolas spider and the elephant ([Tellurian notes, 2.9.1](https://steamcommunity.com/sharedfiles/filedetails/changelog/655968653?p=2)).

How Relic made one walk out of two unlike pairs of legs, no source that we could read says.

## How many creatures are there?

| When | Who | How many | Source |
| --- | --- | --- | --- |
| February 2002 | Alex Garden, head of Relic, with 40 animals | Easily more than 40,000 by estimate, of which about a third can really be used | [4Gamer, February 2002](https://www.4gamer.net/games/002/G000250/20020228225545/) |
| May 2002 | "The lead developer", with 50 animals | "about 4,200 possible units", and "Probably about 2000 that are completely unique" | [GamesFirst, May 2002](https://www.gamesfirst.com/articles/2002/impossible-creatures-preview-pc/) |
| January 2003 | Microsoft, with more than 50 animals | "thousands" | [Microsoft, January 2003](https://news.microsoft.com/source/2003/01/08/lions-tigers-and-impossible-creatures-roar-into-stores-today/) |
| February 2003 | A reviewer | "over 40,000 unique creatures" | [Worthplaying, February 2003](https://worthplaying.com/article/2003/2/6/reviews/8130-pc-review-impossible-creatures/) |

The two makers' numbers of 2002 differ tenfold, within three months. Nobody says how they were counted. Our sum: 51 animals make 1,275 pairs. If each of five parts can come from either parent, a pair gives 32 creatures, and that makes 40,800. It fits the large number, but that proves nothing. The small one is about 3.4 creatures for each pair of 50 animals.

**What players did with them.** In May 2001, after a first look at a trade fair, a journalist wondered whether Relic could "keep players from gravitating to just a few hybrid animal types" ([Quarter to Three, May 2001](https://quartertothree.com/features/e3_2001/sigma/sigma.shtml)). In 2015 another found that one uses the lobster's power to heal "for just about every creature", and that wolf and coyote do the job of dearer animals ([GameSpew, 2015](https://www.gamespew.com/2015/11/impossible-creatures-evolving-rts/)). An experienced player calls the lobster one of their "most used animals" ([IC Tips, 2016](https://steamcommunity.com/sharedfiles/filedetails/?id=676932439)). These are single voices. Nobody has published how often each mix was built.

## What is a creature worth?

Relic's own rule for the price isn't published in any source that we could read. A player who writes as Ghoul King describes what it does, for the game without the add-on, and doesn't say how the numbers were found ([Ghoul King, Customization, 2018](https://vigaroeentertainment.blogspot.com/2018/09/impossible-creatures-customization.html), Analysis):

- **Bigger is cheaper for what it gives.** The price in coal rises more slowly than health does, so big creatures win over small ones ([Ghoul King, Customization, 2018](https://vigaroeentertainment.blogspot.com/2018/09/impossible-creatures-customization.html)).
- **Armour is priced by the point, but works as a percentage.** Ten points cost the same whether one goes from 0 to 10 or from 80 to 90. At 90 a creature takes only a tenth of the damage ([Ghoul King, Customization, 2018](https://vigaroeentertainment.blogspot.com/2018/09/impossible-creatures-customization.html)).
- **A weakness in a part that one can swap is none.** The lobster was meant to be balanced by its poor sight. Sight comes with the head, so players give it another head ([Ghoul King, Customization, 2018](https://vigaroeentertainment.blogspot.com/2018/09/impossible-creatures-customization.html)).
- **Every creature takes one of 50 places.** So a cheap one hardly helps in a long game, however much it gives for its price ([Ghoul King, Customization, 2018](https://vigaroeentertainment.blogspot.com/2018/09/impossible-creatures-customization.html)).

The makers of Tellurian want "as many stock creatures" as possible to be useful ([Steam, Tellurian](https://steamcommunity.com/sharedfiles/filedetails/?id=655968653)). A stock creature is one of the original animals. Their notes read like a list of what a price has to learn:

| When | What the price was taught | Source |
| --- | --- | --- |
| December 2017, 2.4 | A new formula for a creature's power | [Tellurian notes, 2.4](https://steamcommunity.com/sharedfiles/filedetails/changelog/655968653?p=7) |
| April 2019, 2.6 | A strong bite costs more on a creature that also shoots | [Tellurian notes, 2.6](https://steamcommunity.com/sharedfiles/filedetails/changelog/655968653?p=5) |
| February 2020, 2.6.3 | Speed counts. Two kinds of poison on one creature are paid for only once | [Tellurian notes, 2.6.3 and 2.7](https://steamcommunity.com/sharedfiles/filedetails/changelog/655968653?p=4) |
| June 2020, 2.7 | Nine abilities get "a new method" of pricing. A "double range" is "now charged for appropriately", which we take to mean two ranged attacks on one creature | [Tellurian notes, 2.6.3 and 2.7](https://steamcommunity.com/sharedfiles/filedetails/changelog/655968653?p=4) |
| July 2020, 2.8 | At levels 1 to 3 the exponent in the price becomes 1, "to decrease spam cost" | [Tellurian notes, 2.8 and 2.9](https://steamcommunity.com/sharedfiles/filedetails/changelog/655968653?p=3) |
| February 2021, 2.9 | Of two creatures that can take equally much, the one with more armour is slightly cheaper | [Tellurian notes, 2.8 and 2.9](https://steamcommunity.com/sharedfiles/filedetails/changelog/655968653?p=3) |
| April 2022, 2.9.1.0 | Flying has no price of its own any more. It multiplies toughness, damage and mobility, and the price follows from those | [Tellurian notes, 2.9.1](https://steamcommunity.com/sharedfiles/filedetails/changelog/655968653?p=2) |

The last line is the lesson in small: what multiplies other strengths gets no price of its own. The mod also caps armour at 60 where the original had 90. It works out a hidden *power* from health, armour and damage, and lets it decide the level. As of version 2.6.1 that is toughness to the power of 0.608, times a sum that grows with damage ([Tellurian: A Comprehensive Guide](https://steamcommunity.com/sharedfiles/filedetails/?id=1755832415)). *Toughness* is what a creature can take: health / (1 − armour / 100). An add-on for the mod brings back the old rule of one place for each creature, "regardless of the creature's power" ([Tellurian notes, 2.5 and before](https://steamcommunity.com/sharedfiles/filedetails/changelog/655968653?p=6)). So in the mod itself strong creatures take more places.

Players of the original use a "power rating": the square root of damage times toughness, with the square of the price in coal added under the root. Their guide explains it with words from the official strategy guide, which warns against comparing creatures of different kinds with it ([Impossible Creatures 101](https://steamcommunity.com/sharedfiles/filedetails/?id=553316371)).

## What must a price know?

The sources leave open what everybody meets who lets players put ready-made parts together. What must a price know, so that no mix is worth far more than it costs? We built a toy for it, with numbers of our own. None come from the game.

**The toy in short.** There are 50 animals of five parts. Each part brings some health, damage and armour, and a mix has the sums of its parts. Armour counts in percent, up to 60 for an animal and 90 for a mix. As a whole every animal is worth the same and costs 100 coins. A mix takes each part from one of two animals, which makes 36,750 mixes. An army is bought for 1,000 coins. The *value* of a mix says how far its money goes: at 2, its army holds even against one of plain animals that cost twice as much. We look at two kinds of fight. *All at once* is an open field, where every creature strikes. *One at a time* is a narrow pass. The game knows both. A player writes that "You cannot fit many big strong creatures around a base", while forty flying ones can strike a building together ([IC Tips, 2016](https://steamcommunity.com/sharedfiles/filedetails/?id=676932439)). The exact rules are [at the end](#how-our-numbers-were-made).

### Which price leaves no bargain?

The program can know everything in the second column at the moment when the player finishes a mix.

| Price of a mix | What the program needs | Best mix, all at once | Best mix, four at the front | Best mix, one at a time | Source |
| --- | --- | --- | --- | --- | --- |
| What the parents cost, here always 100 | The two animals | 2.2 | 2.8 | 4.2 | [Our model](#how-our-numbers-were-made) |
| A price tag on each part, added up | The parts' numbers | 1.7 | 2.2 | 3.3 | [Our model](#how-our-numbers-were-made) |
| Toughness plus damage of the finished creature | Its finished numbers | 1.06 | 1.3 | 1.8 | [Our model](#how-our-numbers-were-made) |
| Root of toughness times damage | The same | 1.05 | 1.4 | 2.0 | [Our model](#how-our-numbers-were-made) |
| The product to the power of 0.7 | The same | 1.4 | 1.07 | 1.5 | [Our model](#how-our-numbers-were-made) |
| Toughness times damage | The same | 2.4 | 1.1 | 1.0 | [Our model](#how-our-numbers-were-made) |

**Balanced animals don't make balanced mixes.** If a mix costs what its parents cost, the best one gives twice as much for the money, and four times as much one at a time. It takes each part from the parent that is better there. Relic's lobster with a borrowed head is such a case.

**Adding up isn't the mistake. Adding percentages is.** We had expected a sum to miss that toughness and damage help each other. If all fight at once, it doesn't. There an army of twice the size is about four times as strong, as Lanchester's model of combat says, too ([MacKay, 2006](https://arxiv.org/abs/math/0606300)). So a creature with twice the toughness and twice the damage is worth two ordinary ones, and a sum says the same. Nor does a sum of the two ever fall below the root of their product. So it gives hardly any bargains, and only makes lopsided creatures too dear. What the price tags get wrong is armour. The first 10 points let a creature last 1.1 times as long. The step from 80 to 90 doubles it. All this holds for armies of one kind. Put a tough creature in front of hard hitters, and those two multiply as well. With such a wall the root leaves 1.9 on the field, and the sum 1.3 ([demo](../../demos/a-pillow-fight-on-a-footbridge.html#step=8)). No army beats the sum by more than about 1.4 there. So what looks too dear for lopsided creatures is also an insurance.

**But fair to whom?** One at a time, the same creature is worth four ordinary ones. There sums and roots are far too cheap for giants, and only the product is right. On the open field the product is the worst price of all, because the weakest mix in the whole zoo comes in a swarm: about 60 of them for the price of ten ordinary animals. So one price breeds giants in the pass, and the other breeds swarms on the field. Even the player who always builds the strongest creature, whatever it costs, does well with one and badly with the other: price tags give such a player 1.7 on the field, the product 0.5. Of these five the power of 0.7 does the least harm. In six cases, with three fronts and armies of 1,000 and 5,000 coins, its best mix is worth 1.5 at most.

A price that is right everywhere exists, but it must know the ground. It asks how many of the mixes hold even with the ordinary animals for the same money, and divides the money by that number. For four at the front that also depends on the size of the army, since the same pass is narrower for a larger one. If the ground isn't known, one can take the average of the right prices for the field and the pass. Then the best mix is worth 1.4 at most, and each mix has one ground on which it pays ([demo](../../demos/a-pillow-fight-on-a-footbridge.html#step=7)). In the next demo twelve lambs beat five grown sheep on a meadow and lose to them on a footbridge.

<div class="demo" data-demo="a-pillow-fight-on-a-footbridge" data-step="2" data-steps="1-2" markdown>

[Interactive demo: A pillow fight on a footbridge, steps 1 to 2](../../demos/a-pillow-fight-on-a-footbridge.html#step=2&steps=1-2)

</div>

**A place is a price, too.** If each creature takes one of ten places and money no longer counts, that is the first row again: a price that is the same for all. The best mix then does as much as two to four times as many ordinary ones. So places need the same care as coins.

**If every price is right, no choice matters.** With the root and all at once, all 36,750 mixes are within a tenth of the best. With price tags it's four of them. A price can only make mixes equal. What makes them different is tasks that need different creatures. A field and a pass are two such tasks, if one price has to serve both.

<div class="demo" data-demo="a-pillow-fight-on-a-footbridge" data-step="7" data-steps="3-10" markdown>

[Interactive demo: A pillow fight on a footbridge, steps 3 to 10](../../demos/a-pillow-fight-on-a-footbridge.html#step=7&steps=3-10)

</div>

### Which cure helps against which cause?

Two things differ from part to part in the toy: armour, and health with damage. Here each stands alone, too. The first number is for all at once, the second for one at a time. Every row but the last two uses price tags.

| Cure | No armour in the world | Only armour differs | Both | Both, with 10 animals | Source |
| --- | --- | --- | --- | --- | --- |
| None | 1.05, 1.6 | 1.6, 3.0 | 1.7, 3.3 | 1.3, 2.0 | [Our model](#how-our-numbers-were-made) |
| At least two parts from each parent | 1.05, 1.6 | 1.6, 3.0 | 1.7, 3.3 | 1.3, 2.0 | [Our model](#how-our-numbers-were-made) |
| Armour tags twice as dear | 1.05, 1.6 | 1.4, 2.4 | 1.4, 2.8 | 1.2, 1.8 | [Our model](#how-our-numbers-were-made) |
| Armour ends at 60 | 1.05, 1.6 | 1.1, 1.4 | 1.2, 2.0 | 1.2, 1.7 | [Our model](#how-our-numbers-were-made) |
| 30 repairs: the part used most gets dearer | 1.04, 1.5 | 1.4, 2.5 | 1.5, 2.8 | 1.2, 1.7 | [Our model](#how-our-numbers-were-made) |
| 100 such repairs | 1.05, 1.4 | 1.3, 2.0 | 1.3, 2.3 | 1.2, 1.6 | [Our model](#how-our-numbers-were-made) |
| Toughness plus damage in place of tags | 1.05, 1.6 | 1.01, 1.4 | 1.06, 1.8 | 1.05, 1.5 | [Our model](#how-our-numbers-were-made) |
| Toughness times damage | 2.4, 1.0 | 1.3, 1.0 | 2.4, 1.0 | 1.8, 1.0 | [Our model](#how-our-numbers-were-made) |

- **A rule on how many parts each parent gives does nothing.** In 95 of 100 worlds the best mix takes two or three from each anyway ([our model](#how-our-numbers-were-made)).
- **No tag for armour is right.** Twice as dear, it helps a little. Three times as dear, a mix with hardly any armour is the best, at 1.4 ([our model](#how-our-numbers-were-made)). What helps is another unit. If 100 points of armour let a creature last twice as long, and 200 three times, points can be added up. Then price tags leave 1.15 and 1.8 on farms of 24 animals, in place of 1.5 and 2.6 ([demo](../../demos/a-pillow-fight-on-a-footbridge.html#step=10)).
- **A limit is crude, and helps a lot.** At 60 a mix can't have more armour than a single animal. Tellurian has a limit of 60, too ([Tellurian: A Comprehensive Guide](https://steamcommunity.com/sharedfiles/filedetails/?id=1755832415)).
- **Mending parts one by one is slow.** With 250 parts, 100 repairs do less than one change of the formula. With the 50 parts of ten animals they work faster, and still don't get as far. Only in a world without armour, and one at a time, do repairs beat the sum of toughness and damage ([our model](#how-our-numbers-were-made)). It's faster if all parts in the best mixes get dearer at once, each by how often it's used. On a farm of 24 animals ten such rounds reach 1.24 on the field, and a hundred of the others 1.28. The formula still does better ([demo](../../demos/a-pillow-fight-on-a-footbridge.html#step=9)).

### How does the gap grow?

| Animals | Best mix, price tags | Found by trying 20 mixes | Best mix, toughness plus damage | Source |
| --- | --- | --- | --- | --- |
| 5 | 1.2, 1.7 | 1.1, 1.4 | 1.04, 1.4 | [Our model](#how-our-numbers-were-made) |
| 10 | 1.3, 2.0 | 1.1, 1.4 | 1.05, 1.5 | [Our model](#how-our-numbers-were-made) |
| 20 | 1.4, 2.4 | 1.1, 1.4 | 1.05, 1.6 | [Our model](#how-our-numbers-were-made) |
| 50 | 1.7, 3.3 | 1.1, 1.4 | 1.06, 1.8 | [Our model](#how-our-numbers-were-made) |
| 100 | 1.9, 4.0 | 1.1, 1.4 | 1.06, 1.9 | [Our model](#how-our-numbers-were-made) |

**Each new animal widens the gap between those who read a list and those who try.** Somebody who tries 20 mixes at random and keeps the best doesn't get further with 100 animals than with 5. For whoever looks up the best mix, 5 animals make 1.2 on the field, and 100 make 1.9. In the pass it's 1.7 and 4.0. That fits the reviewer who had looked on the internet first.

**Finer cuts widen it, too.** We cut the same animals into two, four or eight movable parts. With price tags the best mix rises from 1.25 to 1.35 and 1.57 all at once, and from 1.8 to 2.1 and 2.8 one at a time ([our model](#how-our-numbers-were-made)). At first we had seen the opposite: more parts, weaker best mixes. But those animals had been made of more parts that differ by lot, and so they had become more alike as a whole.

### Which guesses matter?

One setting is changed at a time. All at once comes first, one at a time second.

| What is changed | Price tags | Toughness plus damage | Toughness times damage | Source |
| --- | --- | --- | --- | --- |
| Nothing | 1.7, 3.3 | 1.06, 1.8 | 2.4, 1.0 | [Our model](#how-our-numbers-were-made) |
| Parts of an animal are nearly alike | 1.08, 1.2 | 1.02, 1.1 | 1.2, 1.0 | [Our model](#how-our-numbers-were-made) |
| A few parts carry nearly all | 2.6, 8.4 | 1.3, 3.8 | about 19, 1.0 | [Our model](#how-our-numbers-were-made) |
| Animals have armour up to 30 | 1.1, 1.7 | 1.05, 1.6 | 2.4, 1.0 | [Our model](#how-our-numbers-were-made) |
| Animals have armour up to 80 | 2.0, 4.6 | 1.08, 2.1 | 2.5, 1.0 | [Our model](#how-our-numbers-were-made) |
| The animals aren't worth the same | 1.8, 4.2 | 1.04, 2.1 | 3.4, 1.0 | [Our model](#how-our-numbers-were-made) |
| 5,000 coins for an army | 1.6, 3.3 | 1.03, 1.8 | 2.5, 1.0 | [Our model](#how-our-numbers-were-made) |
| Whole creatures only, and blows that are too strong are partly lost | 1.7, 3.3 | 1.08, 1.8 | 4.3, 1.04 | [Our model](#how-our-numbers-were-made) |

In every row toughness plus damage leaves the smallest gap on the field and the product the largest. In the pass the product leaves the smallest and price tags the largest. How large it is depends above all on how much the parts of one animal differ. If blows can be wasted, swarms gain, and the product becomes worse still on the open field.

**What the toy can't show.** Its armies are all of one kind. It has no speed, no range, no abilities and no size that grows with the larger parent. No creature is good against one kind and bad against another, so there is no rock, paper, scissors. Fights have no ground and no player who commands. And it can't say what the numbers in Impossible Creatures are.

## What changed over the years

| When | What | Source |
| --- | --- | --- |
| May 2001 | The game is called Sigma. An army has ten mixes, and bases matter little (first look at a trade fair) | [Quarter to Three, May 2001](https://quartertothree.com/features/e3_2001/sigma/sigma.shtml) |
| November 2001 | It becomes Impossible Creatures, due in 2002 | [Worthplaying, November 2001](https://worthplaying.com/article/2001/11/16/news/1269-sigma-changes-their-rtss-name-to-impossible-creatures-screens/) |
| February 2002 | 40 animals, about 30 abilities of which a mix can have one to four, nine mixes in an army. Release planned for spring | [4Gamer, February 2002](https://www.4gamer.net/games/002/G000250/20020228225545/) |
| January 2003 | Release with more than 50 animals | [Microsoft, January 2003](https://news.microsoft.com/source/2003/01/08/lions-tigers-and-impossible-creatures-roar-into-stores-today/) |
| June 2003 | Version 1.1 changes the balance. We found no list of what it changed | [4Gamer, version 1.1](https://www.4gamer.net/games/002/G000250/20030621095140/) |
| June 2003 | The free add-on Insect Invasion with 15 more animals | [4Gamer, June 2003](https://www.4gamer.net/games/002/G000250/20030621194206/) |
| November 2015 and March 2016 | Steam Edition, later with support for mods | [Steam, patch 3, March 2016](https://store.steampowered.com/news/app/324680/view/5280989840369106684) |
| October 2025 | Relic's Earth vs Mars, a turn-based game in which people are mixed with animals. A preview speaks of up to three animals out of ten for one soldier, so the zoo is smaller and the mix deeper (our summary) | [PC Gamer, July 2025](https://www.pcgamer.com/games/strategy/relics-taken-a-break-from-real-time-strategy-to-make-a-turn-based-hybrid-of-advance-wars-and-cult-classic-impossible-creatures-but-it-feels-totally-removed-from-the-studios-legendary-legacy/), [Steam, Earth vs Mars](https://store.steampowered.com/app/3269230/) |

## What the sources don't say

- **How Relic cut, joined and moved the bodies**, beyond that short statement. The diary at IGN may well tell it ([Oliveira, April 2016](https://yankooliveira.tumblr.com/post/142813974028/digital-archaeology-is-an-impossible-creature)).
- **How two skins meet.** No text that we could read has a word on it. Oliveira's joints deal with shape and light, not with the pattern on the skin ([Oliveira, May 2016](https://www.gamedeveloper.com/programming/your-problems-are-not-always-what-they-seam-combining-different-meshes-into-seamless-procedural-characters)).
- **How the makers tested tens of thousands of mixes**, and what they changed because of it. Garden only says that much was learned in 2001 ([4Gamer, February 2002](https://www.4gamer.net/games/002/G000250/20020228225545/)).
- **What the makers thought of it afterwards.** Ian Thomson, a programmer at Relic, recalls "many years" of work and "learning a lot", and speaks of the engine, not of the animals ([PC Gamer, October 2016](https://www.pcgamer.com/the-making-of-company-of-heroes-design-prototypes-and-the-donkeyschreck/)).

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Price the finished mix, not its parts, wherever one number multiplies another. Percentages are the usual trap | [`ITEM-32`](../../specific/items/README.md#ITEM-32), [`ITEM-1`](../../specific/items/README.md#ITEM-1) | [Tellurian notes, 2.9.1](https://steamcommunity.com/sharedfiles/filedetails/changelog/655968653?p=2), [Ghoul King, Customization, 2018](https://vigaroeentertainment.blogspot.com/2018/09/impossible-creatures-customization.html), [our model](#which-price-leaves-no-bargain) |
| Before you choose the formula, ask how many can fight at once, compared with the size of an army, and whether an army may mix two kinds. A price that is fair on a field isn't fair in a pass | No rule yet | [Our model](#which-price-leaves-no-bargain) |
| Mend the formula first, and single parts after that | [`TAX-87`](../../general/taxonomy.md#TAX-87) | [Our model](#which-cure-helps-against-which-cause) |
| Put a weakness where it can't be swapped out, or it isn't one | Close to it: [`CHAR-2`](../../specific/characters/README.md#CHAR-2), at least one weakness on every opponent | [Ghoul King, Customization, 2018](https://vigaroeentertainment.blogspot.com/2018/09/impossible-creatures-customization.html) |
| Count the mixes that somebody would use, not those that are possible | [`TAX-6`](../../general/taxonomy.md#TAX-6) | [4Gamer, February 2002](https://www.4gamer.net/games/002/G000250/20020228225545/), [GameSpew, 2015](https://www.gamespew.com/2015/11/impossible-creatures-evolving-rts/) |
| Bring two bodies to one length before you mix them, and keep the number of legs and eyes between those of the parents | [`CHAR-30`](../../specific/characters/README.md#CHAR-30) | [RujiK, 2022](https://www.youtube.com/watch?v=ohYIUxmxI-I) |
| Mark the points of an open edge while you make the parts, so that the game only has to lay one edge on the other | [`MESH-11`](../../specific/meshes/README.md#MESH-11) | [Oliveira, May 2016](https://www.gamedeveloper.com/programming/your-problems-are-not-always-what-they-seam-combining-different-meshes-into-seamless-procedural-characters) |
| For a body that no recording knows, plan each foot anew | [`ANIM-7`](../../specific/animation/README.md#ANIM-7), [`ANIM-1`](../../specific/animation/README.md#ANIM-1) | [RujiK, 2020](https://www.youtube.com/watch?v=z_fmMD-Gazw) |
| Try the longest and the smallest mix in the real world, with its gaps and corners | [`CHAR-30`](../../specific/characters/README.md#CHAR-30), [`ITEM-5`](../../specific/items/README.md#ITEM-5) | [Tellurian notes, 2.6.3 and 2.7](https://steamcommunity.com/sharedfiles/filedetails/changelog/655968653?p=4) |

## How our numbers were made

**The animals.** For each of the five parts of an animal two numbers are drawn evenly between 0 and 1, its health and its damage. The animal's armour as a whole is drawn evenly between 0 and 60. It is shared out among the parts in proportion to a third number of the same kind. *Toughness* is health / (1 − armour / 100). Then all health and all damage of the animal are multiplied by one factor, so that its toughness times its damage is 1. That makes all animals worth the same in every fight below.

**The mixes.** Each pair of animals gives a mix for each way to share out the five parts, except the two that take all from one parent. That is 1,225 × 30 = 36,750. Health, damage and armour are sums over the parts. Armour above 90 counts as 90. A finished mix isn't scaled again.

**The fight.** At most *f* creatures of each side fight at the same time: all, four or one. Each deals its damage evenly over time to the foremost enemy. When that one dies, the rest of the blow goes to the next. An army may have a part of a creature: it comes wounded and stands in front. The strength of an army is then *toughness* × *damage* × (1 + 2 + 3 + …), one number for each creature, and none of them larger than *f*. The wounded one counts for its part of the next number. The stronger army wins, and equal ones hold even. The value of a mix is 1,000 divided by the money for an army that holds even against ten animals for 1,000 coins, or fifty for 5,000.

**The prices.** All are set so that ordinary animals cost about 100. *Price tags*: health and damage of a part cost 50 coins for as much as an average animal has in all. A point of armour costs 50 / (100 − *average armour*), which is what it's worth to the average animal. Then all tags are multiplied by one factor, so that the average animal costs 100. *Toughness plus damage*: half of the price goes by toughness and half by damage, each compared with the average animal. The other three are 100 × (*toughness* × *damage*) to the power of 0.5, 0.7 and 1. The averages come from the 50 animals of the same world, so the program knows them. If armour ends at 60, tags for armour beyond that are paid for in vain. We tried the powers 0.5, 0.6, 0.7, 0.75, 0.8, 0.9 and 1.

**The causes.** *No armour*: the armour is 0. *Only armour differs*: all parts have the same health and the same damage before the common factor.

**The repairs.** After each round we take the 100 mixes of the greatest value and count how often each part of each animal occurs in them. The one that occurs most, or the first of them, gets 2 coins dearer. An average tag is 20 coins. Since all this makes everything dearer, the best mix is compared with the middle one here. It makes hardly any difference before the first repair. If the makers look at 100 players who each try 20 mixes, it takes longer: 1.5 after 100 repairs in place of 1.3. Steps of 4 coins also bring it to 1.3, steps of 1 coin to 1.4.

**Trying 20 mixes** means 20 drawn by lot, repeats allowed, of which the best counts, on average over 200 such tries in each world.

**Other settings.** *Nearly alike*: the drawn numbers lie between 0.75 and 1.25. *A few carry nearly all*: each drawn number is multiplied by itself twice. *Not worth the same*: all animals of a world share one factor, so that the product is 1 only on average. *Finer cuts*: each animal has eight pieces, moved in fours, in pairs or one by one.

**How sure.** Each number is an average over 200 worlds, or 100, 60, 40 or 30 for rarer settings. Numbers with two decimals are good to about 0.02, those with one to about 0.05. Above 3 it's about 0.2, and the 19 may be off by 2. A second program in another language, with random numbers of its own, plays each fight from death to death in place of the formula, and finds the size of the even army by trying. All its numbers agree with the first program's within that margin, and the tables give the mean of both. It also played the last row of the last table: whole creatures, which all strike once a second at the same enemy, with ten blows for an ordinary animal to fell another. What is left of a blow is lost there. Only the mixes that are best by the smooth rules were tried in it. A third program, written from this page alone, gives the first table, the repairs, the growth and the settings again, within the margins above.

**What we got wrong.** Our first price tags had a hidden constant in them, and tiny creatures became nearly free. And we first compared the repaired prices with a yardstick that hadn't become dearer, so that repairs looked better than they were.
