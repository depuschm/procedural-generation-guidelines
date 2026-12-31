# Reigns: a bag of cards that grows and shrinks

Reigns is a game about a king who can only say yes or no. Advisers, peasants and enemies come before the throne one at a time, each on a card with a request. The player swipes the card to one side or the other, as on the dating app Tinder. Every answer shifts the power of the church, the people, the army or the treasury. When one of the four runs empty or gets too full, the king dies and an heir takes over. Nerial, a British studio, brought the game out for phones and computers in August 2016 ([Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-), [Steam](https://store.steampowered.com/app/474750/Reigns/), [GamingTrend, August 2016](https://gamingtrend.com/interviews/one-night-with-the-king-reigns-developer-interviewed-on-games-success/), [Short, August 2016](https://emshort.blog/2016/08/20/reigns/), [Game Developer, October 2026](https://www.gamedeveloper.com/business/nerial-to-enter-hibernation-mode-and-lay-off-developers)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

François Alliot designed the game, programmed it and wrote all 770 cards of its first version. The program does one small thing: it decides which card comes next, and it decides afresh after every swipe ([Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU), [Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-)). The method fits into a few sentences, and Alliot has explained it twice in public. That makes the game a good place to learn from. How do a few hundred cards become a story that nobody planned? How does a war push itself to the front and then make room again? And how do longer stories come out of a random draw at all?

**Where the facts come from.** Alliot wrote an article about the system in October 2016 and spoke about it at the Game Developers Conference (GDC) in 2017. Leigh Alexander, who wrote the second game, Reigns: Her Majesty, spoke there in 2018. Interviews from 2016 to 2026 add to this (Developer). What a player sees comes from two people who play such games and write about how they work, Emily Short and Dan Cox (Observed). The two talks were read as transcripts made by a machine, without the slides, so few of their words are quoted. An article by Alliot in Polygon and an interview with Alexander in Kotaku are known here only from reports in Game Developer. Nothing comes from the games' files. The page says that there is a Devil in the game, as the store does, and doesn't tell how the story ends.

Other pages cover the neighbours. Alliot says that Reigns follows, "very humbly and scantily", the method of the studio behind [Fallen London](../fallen-london/README.md) ([Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-)). There, players choose among several open scenes. Here the game puts one card on the table, and they can only answer it. [King of Dragon Pass](../king-of-dragon-pass/README.md) draws its scenes too, from a clan's situation, and lets each rest for years. A later game by Nerial, [The Crush House](../the-crush-house/README.md), chooses whole scenes for a cast that the player puts together. The maker of [Road 96](../road-96/README.md) names Reigns as a model ([jeu.video, 2022](https://jeu.video/article/interview-de-yoan-fanise-directeur-de-digixart-jeu-road-96)).

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Nerial, published by Devolver Digital, on 11 August 2016. Alliot: design, program and text. Mieko Murakami: art and the first idea. Five more games followed, the last in February 2026. In October 2026 the studio ended development and let its staff go | [Steam](https://store.steampowered.com/app/474750/Reigns/), [Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU), [GamingTrend, August 2016](https://gamingtrend.com/interviews/one-night-with-the-king-reigns-developer-interviewed-on-games-success/), [GamesRadar, August 2019](https://www.gamesradar.com/how-reigns-convinced-two-million-people-to-swipe-right-to-rule-their-kingdom-and-captured-the-game-of-thrones-license/), [Steam, The Witcher](https://store.steampowered.com/app/1651600/Reigns_The_Witcher/), [Game Developer, October 2026](https://www.gamedeveloper.com/business/nerial-to-enter-hibernation-mode-and-lay-off-developers) |
| Generates | The order of hand-written cards. These are game scenarios in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers); the sorting is this page's | [Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-) |
| When | During play, again before every card | [Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-) |
| How much | 770 cards at release, later more ([see below](#how-many-cards)). A game session is about 20 minutes, in which one should be able to play hundreds of cards | [Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU) |
| Seed | No source mentions one | [Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-), [Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU) |
| Approach | [Storylets](../../specific/quests/README.md#QUEST-3), small pieces with conditions and effects, picked by [a weighted draw](../../general/randomness.md) | [Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-), [Kreminski and Wardrip-Fruin, 2018](https://mkremins.github.io/publications/Storylets_SketchingAMap.pdf) |
| Tools | A spreadsheet with one line for each card, read into the game engine Unity | [Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU) |
| Models | Tinder for the swipe. A game called Royals for the turn of one year. The studio Failbetter for the method, "quality-based narrative" (all named by Alliot) | [GamingTrend, August 2016](https://gamingtrend.com/interviews/one-night-with-the-king-reigns-developer-interviewed-on-games-success/), [Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU), [Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-) |
| Time | Six months of production | [GDC 2017, summary](https://gdcvault.com/play/1024278/) |

## Adopted references

- `7` [Game Design Deep Dive: Creating an adaptive narrative in Reigns](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-) (François Alliot, Game Developer, then Gamasutra, 26 October 2016; Developer): the bag, the sizes and the kinds of cards, in the clearest words that exist about it. **Start here.**
- `7` [The Casual (but Regal) Swipe: Creating Game Mechanics in Reigns](https://www.youtube.com/watch?v=tDdtbh-oUTU) (François Alliot, GDC 2017, video; Developer): the same system with the table of cards behind it, the dungeon, and why the numbers left the screen.
- `6` [Queens of the Phone Age: The Narrative Design of Reigns: Her Majesty](https://www.youtube.com/watch?v=qiV4Um77bnc) (Leigh Alexander, GDC 2018, video; Developer): what a writer does with weights and numbers. Most of the talk is about power and how to write a queen.
- `6` [How Reigns and its sequel make their 'Tinderocracy' work](https://www.pcgamer.com/how-reigns-and-its-forthcoming-sequel-make-their-tinderocracy-work/) (Jody Macgregor, PC Gamer, 30 November 2017; Developer, interview with Alliot): what didn't work in the first game, and advisers who blink.
- `6` [Sketching a Map of the Storylets Design Space](https://mkremins.github.io/publications/Storylets_SketchingAMap.pdf) (Max Kreminski and Noah Wardrip-Fruin, ICIDS 2018; Analysis): where Reigns stands among eight games and systems made of small scenes, after Alliot's talk.
- `5` [One night with the king: Reigns developer interviewed on game's success](https://gamingtrend.com/interviews/one-night-with-the-king-reigns-developer-interviewed-on-games-success/) (Elisha Deogracias, GamingTrend, 18 August 2016; Developer, interview with Alliot): the system a week after the release, and how a character grows card by card.
- `5` [Tinder Meets Royalty in 'Reigns'](https://www.inverse.com/gaming/23117-reigns-francois-alliot-nerial-developer-interview) (Steven T. Wright, Inverse, 2 November 2016; Developer, interview with Alliot): why no tree of branches, and why the dynasty goes on after a death.
- `5` [The importance of tools when writing Reigns: Her Majesty](https://www.gamedeveloper.com/design/the-importance-of-tools-when-writing-i-reigns-her-majesty-i-) (Emma Kidwell, Game Developer, 1 February 2018; Developer, a report of Kotaku's interview with Alexander): text that goes from the table into the running game.
- `5` [Reigns](https://emshort.blog/2016/08/20/reigns/) (Emily Short, 20 August 2016; Analysis, from play): what the draw does to a player who likes stories.
- `5` [Understanding Reigns (2016) through Storylet Design Terms](https://videlais.com/2021/01/01/understanding-reigns-2016-through-storylet-design-terms/) (Dan Cox, 1 January 2021; Observed): what the screens of the game give away about the state it keeps. Cox writes that the makers never spoke of quality-based narrative. In the article above, Alliot does.
- `5` [The next Witcher spin-off game is about Dandelion sharing his version of Geralt's adventures with the world](https://www.pcgamer.com/games/card-games/the-next-witcher-spin-off-is-about-dandelion-sharing-his-version-of-geralts-adventures-with-the-world-you-might-encounter-a-stuffed-unicorn/) (Jody Macgregor, PC Gamer, 19 February 2026; Developer, interview with Alliot and Oscar Harrington-Shaw): how the four values were fitted to another world.

## How it works: from one card to the next

In Alliot's article a bag stands for the pool. It can grow and shrink "in order to fit the contents you put in it". Steps 2 to 6 follow the article, the others are put together from several sources.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Keep the state of the kingdom.** It has the four powers and many other values: whether there is a queen, whether there is a war, what the player has set off before. Cox lists what the menus show of it: goals reached, characters met, deaths, cards seen | Shared state | Developer (2016 and 2017); Observed (2021) | [Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-), [Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU), [Cox, January 2021](https://videlais.com/2021/01/01/understanding-reigns-2016-through-storylet-design-terms/) |
| 2 | **Put all cards into the bag.** That is where every draw begins, not with what the last one left | A pool filled anew | Developer (2016) | [Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-) |
| 3 | **Take out what doesn't fit.** Without a marriage, all cards about the queen go. With a weak church, a card that needs a strong one goes | [Conditions on scenes](../../specific/quests/README.md#QUEST-3) | Developer (2016) | [Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-) |
| 4 | **Take out what came up lately.** Each card has a number of turns for which it stays locked after it was played | [A rest for each piece](../../specific/quests/README.md#QUEST-12) | Developer (2016 and 2017) | [Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-), [Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU) |
| 5 | **Look at the sizes.** Every card has one, called its weight in the table. A large card takes up more of the bag | Weights | Developer (2016 and 2017) | [Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-), [Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU) |
| 6 | **Draw one card at random.** A large one is likelier. How much likelier depends on what else is in the bag | [Weighted draw](../../general/randomness.md) | Developer (2016) | [Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-) |
| 7 | **Show the card.** A character, a request and two answers. If the player tilts the card, dots appear over the powers that would change. A larger dot means a larger change. Whether it goes up or down, one has to guess | A partial preview | Observed (2016 and 2021) | [Cox, January 2021](https://videlais.com/2021/01/01/understanding-reigns-2016-through-storylet-design-terms/), [Short, August 2016](https://emshort.blog/2016/08/20/reigns/) |
| 8 | **Write the answer back.** Each of the two answers has its own effects, on the four powers and on the rest of the state. Some answers add cards for good, for example those of a new character | Effects on shared state | Developer (2016 and 2017) | [Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU), [Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-) |
| 9 | **Check the four powers.** If one is empty or full, the reign is over | Two ways to lose for each value | Developer (2018); Observed (2016) | [Alexander, GDC 2018](https://www.youtube.com/watch?v=qiV4Um77bnc), [Short, August 2016](https://emshort.blog/2016/08/20/reigns/) |
| 10 | **Let the heir begin.** The powers go back to the middle. What earlier kings have set off can still work, "over the centuries, even". Before each reign the game sets goals, and reaching them unlocks new cards | Progress beyond one life | Developer (2016); Official data (store); Observed (2016) | [Inverse, November 2016](https://www.inverse.com/gaming/23117-reigns-francois-alliot-nerial-developer-interview), [Short, August 2016](https://emshort.blog/2016/08/20/reigns/), [Steam](https://store.steampowered.com/app/474750/Reigns/) |

Then the next card is due, and the bag is put together again. Alliot writes that this happens "every time the player swipes" ([Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-)).

### What a war does to the odds

In the first prototype the questions were drawn at random. Alliot says that this was fun for ten minutes ([Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-)). What followed is a draw with conditions and sizes, and the trick lies in the two together. The chance of a card is its size, divided by the sizes of all cards in the bag. A war doesn't have to push anything aside. Its cards are large, they are let in, and all others become rarer by themselves. When the war is over they fall out, and the others are back at their old odds without anybody having touched them.

Here is the arithmetic with **invented numbers**, because the makers publish none. Alliot only says that a war has "10 or so cards", and that the jester's cards are among those that become rarer then ([Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-)). Say that 200 ordinary cards of size 1 are allowed, five of them the jester's, and that each war card has size 10.

| Situation | In the bag | Chance of a war card | Chance of a jester card | Method from |
| --- | --- | --- | --- | --- |
| Peace | 200 cards of size 1 | 0 | 5 of 200, or 2.5% | [Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-) |
| War | the same, and 10 of size 10 | 100 of 300, or 33% | 5 of 300, or 1.7% | [Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-) |
| A duel | only the duel's own few cards | 0 | 0 | [Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-) |

So a size alone means nothing. It counts only beside the rest of the bag, which changes with every swipe. That is this page's conclusion from the method.

Two researchers describe the same draw in another way: a card that fits the situation well can be dealt into the deck several times ([Kreminski and Wardrip-Fruin, 2018](https://mkremins.github.io/publications/Storylets_SketchingAMap.pdf)). They name Alliot's talk as their source. In the talk, as in the article, each card is there once and has a volume ([Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU)). For the odds it makes no difference: a card of size 3 comes up as often as three copies of size 1.

### Seven kinds of story from one bag

Alliot began with single cards and then tried longer and longer things ([Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-)). All of them use the same draw. What differs is how many cards are allowed, and how large they are.

| Form | How it is made | The makers' example | Source |
| --- | --- | --- | --- |
| A single card | It stands alone | A priest who offers to build churches | [GamingTrend, August 2016](https://gamingtrend.com/interviews/one-night-with-the-king-reigns-developer-interviewed-on-games-success/) |
| A theme for a while | Fewer but larger cards, among the ordinary ones | The war, the spice trade | [Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU), [Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-) |
| A short storyline | A group of cards, triggered within a short time | None is named | [Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-) |
| A game inside the game | An answer opens a named group, such as "dungeon one". From then on only cards with this name are drawn. The group can be called again, so that the dungeon goes on | The dungeon and the duels. A duel has a thin layer of code of its own on top | [Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU), [Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-) |
| A fixed order | The bag holds a single card, then the next one | The meetings with the Devil | [Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-), [GamingTrend, August 2016](https://gamingtrend.com/interviews/one-night-with-the-king-reigns-developer-interviewed-on-games-success/) |
| An addition | An event puts new cards into the pool for good | New characters | [Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-) |
| The long story | Values that outlive the king | A hidden story "triggered over centuries" | [Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-), [Inverse, November 2016](https://www.inverse.com/gaming/23117-reigns-francois-alliot-nerial-developer-interview) |

So the dungeon isn't a second system. It is the first one with a filter in front of it. Alliot calls it a rudimentary procedural dungeon crawler, squeezed into Reigns ([Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU)).

The Devil steps in after 10 to 15 minutes, or about 100 cards. That is on purpose. By then players know how the game works, and so it is the best moment to break everything ([Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU)).

The demo has such a bag, with letters to a hare who keeps a winter inn. Its letters, sizes and turns of rest are its own. Step 5 is the storm that crowds everything out, step 6 the filter, and step 7 the fixed order.

<div class="demo" data-demo="ten-fat-letters-make-a-storm" data-step="5" data-steps="1-7" markdown>

[Interactive demo: ten fat letters make a storm, steps 1 to 7](../../demos/ten-fat-letters-make-a-storm.html#step=5&steps=1-7)

</div>

### Why nobody can tell what was planned

With only 50 cards in the prototype, players already made up connections, for example between a famine and an offer of marriage. Nothing in the program joined the two. The team decided to build on this ([Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-)).

- **A few real consequences are enough.** Only a minority of the cards take earlier choices into account. But once players have noticed one, they can't tell the drawn cards from the planned ones. So every card might mean something ([Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-)). In an article for Polygon, as Game Developer quotes it, Alliot says that it is enough to pull such a trick "three or four times in a session" ([Game Developer, September 2016](https://www.gamedeveloper.com/design/how-i-reigns-i-lead-developer-made-politics-feel-as-goofy-as-tinder)).
- **The values make chains that nobody wrote.** Short married to avoid a war, let the new wife give a feast, and the feast ruined the kingdom. The makers may not have thought of this row of events. It follows from the way the numbers move ([Short, August 2016](https://emshort.blog/2016/08/20/reigns/)).
- **Words that point at things one never sees.** The kingdom itself is never shown, only the people who talk about it. One card names a garrison, a dungeon and an unknown body without hands, and players imagine the rest ([Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU)).

It has a limit. Short finds the story a little thin. The draw is random, kings die all the time, and there isn't much to control. That made Short lean back rather than forward. The long story often didn't move on for several deaths in a row ([Short, August 2016](https://emshort.blog/2016/08/20/reigns/)).

Can you tell them apart? Step 8 of the demo shows eight letters in a row, and some of them follow from an earlier answer. In its counts a row holds 0.8 planned letters on average, and 2.4 pairs that only look joined, because they share a guest or a thing.

<div class="demo" data-demo="ten-fat-letters-make-a-storm" data-step="8" data-steps="8-10" markdown>

[Interactive demo: ten fat letters make a storm, steps 8 to 10](../../demos/ten-fat-letters-make-a-storm.html#step=8&steps=8-10)

</div>

### Four values that keep a reign short

- **Both ends kill.** An army that is too strong is as deadly as one that is too weak. No way of playing can be kept up, since going steadily in any direction ends in death ([Short, January 2018](https://emshort.blog/2018/01/24/reigns-her-majesty/), [Alexander, GDC 2018](https://www.youtube.com/watch?v=qiV4Um77bnc)). Alliot had this in mind: power has to be balanced. Those who fill the treasury choke at their own feast, every single time. Alliot received hate mail for it ([Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU)).
- **The player can't act, only answer.** Somebody whose treasury is nearly full can't decide to spend. They have to hope for a card on which money can go ([Short, August 2016](https://emshort.blog/2016/08/20/reigns/)).
- **Refusing has a price.** If a character is refused again and again, they blink faster, and the bad results of what they bring grow. Alliot likes small systems without much explanation: "If someone notices that's good, if not too bad" ([PC Gamer, November 2017](https://www.pcgamer.com/how-reigns-and-its-forthcoming-sequel-make-their-tinderocracy-work/)).
- **The balance can't be held.** Alliot says that this is basically impossible, and means it as a comment on power ([Inverse, November 2016](https://www.inverse.com/gaming/23117-reigns-francois-alliot-nerial-developer-interview)). Two days after the release the best player had reached 201 years ([GamingTrend, August 2016](https://gamingtrend.com/interviews/one-night-with-the-king-reigns-developer-interviewed-on-games-success/)).

A game that kills so quickly must be able to go on after it. Alliot didn't want players to start the same thing again and to feel punished. So the dynasty goes on, and with it the longer story ([Inverse, November 2016](https://www.inverse.com/gaming/23117-reigns-francois-alliot-nerial-developer-interview)).

**The numbers that disappeared.** The first version showed the values as figures. Players in tests always prefer that, says Alliot, because it helps them to calculate. But they soon stopped reading the text and only tuned their numbers. So the figures went, very late in development, although the testers liked them. What stayed are four symbols that fill and empty, and the dots without a direction ([Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU), [Short, August 2016](https://emshort.blog/2016/08/20/reigns/), [Cox, January 2021](https://videlais.com/2021/01/01/understanding-reigns-2016-through-storylet-design-terms/)).

### One line in a table for each card

Alliot wrote the game in a spreadsheet. The program in Unity reads it in. Alliot kept as much as possible in this table, also the dungeon, and switched between writing and programming all the time. To Alliot there is no difference between the two ([Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU)).

| Column | What it does | Source |
| --- | --- | --- |
| Question and bearer | The text, and the character who brings it | [Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU) |
| Lock turn | For how many turns the card stays away after it was played | [Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU) |
| Weight | Its size in the bag | [Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU) |
| Conditions | In which states of the kingdom it may come | [Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU) |
| Yes, and the same again for no | What the answer does to the four powers and to the rest of the state | [Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU) |
| Further results | In Her Majesty, for example, a card added to the deck or a condition that stays for good | [Alexander, GDC 2018](https://www.youtube.com/watch?v=qiV4Um77bnc) |

For Her Majesty Alliot built an addition that brings the table on Google's servers straight into Unity. Alexander could change a card and see it in the running game, without a new build each time ([Game Developer, February 2018](https://www.gamedeveloper.com/design/the-importance-of-tools-when-writing-i-reigns-her-majesty-i-)). Alexander decided on more than words. She proposed what each answer does to the values and which later cards it opens, and then the team balanced it together. Whether cards join into small stories depends as much on this balancing as on the text, says Alexander ([Alexander, GDC 2018](https://www.youtube.com/watch?v=qiV4Um77bnc)). She calls the work "knitting in a spreadsheet" ([Game Developer, March 2018](https://www.gamedeveloper.com/design/there-is-no-right-way-to-be-queen-in-i-reigns-her-majesty-i-)).

- **Numbers tell a part of the story.** Nobody has to write that the church and magic are enemies. It is enough that the church's value falls whenever the queen does something magical ([Alexander, GDC 2018](https://www.youtube.com/watch?v=qiV4Um77bnc)).
- **A card has the length of a tweet.** In this space it has to set up a situation, offer two answers that are clear opposites, and hint at what they will do ([Alexander, GDC 2018](https://www.youtube.com/watch?v=qiV4Um77bnc)).
- **Yes and no are the rule.** They are the most practical, says Alexander, and some players swipe without reading and know which side is yes. Where they could, the makers still put other words and finer choices in their place ([Alexander, GDC 2018](https://www.youtube.com/watch?v=qiV4Um77bnc)).

People often asked for a version with real cards. Alexander thinks that would be difficult: "it's not the cards it's the system in which the cards are performing" ([Alexander, GDC 2018](https://www.youtube.com/watch?v=qiV4Um77bnc)).

### What the makers found hard

| Problem | What they did | Source |
| --- | --- | --- |
| A tree of branches can't be written for hundreds of cards | Conditions and a draw. "It would be a crazy amount of work", says Alliot of the tree, for a game in which one makes a hundred decisions in five minutes | [Inverse, November 2016](https://www.inverse.com/gaming/23117-reigns-francois-alliot-nerial-developer-interview), [Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU) |
| The tone. Alliot had studied literature and liked long sentences | Practice in writing short ones. The tone was found only after the first 200 cards | [Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU), [GamesRadar, August 2019](https://www.gamesradar.com/how-reigns-convinced-two-million-people-to-swipe-right-to-rule-their-kingdom-and-captured-the-game-of-thrones-license/) |
| Advisers repeat themselves a bit, and the kings seem to remember all that went before | A reason inside the story: a curse holds the dynasty in a loop, and only by tricking the Devil can one get out. The idea came relatively late | [PC Gamer, November 2017](https://www.pcgamer.com/how-reigns-and-its-forthcoming-sequel-make-their-tinderocracy-work/), [Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU) |
| One waits "a very long time" for an important card, and only that card opens the hidden parts | In Her Majesty the player carries things and can play them on a character. Alliot calls them shortcuts in the story | [PC Gamer, November 2017](https://www.pcgamer.com/how-reigns-and-its-forthcoming-sequel-make-their-tinderocracy-work/) |
| Cards come back too often | More than 1,200 cards in Her Majesty | [PC Gamer, November 2017](https://www.pcgamer.com/how-reigns-and-its-forthcoming-sequel-make-their-tinderocracy-work/) |
| When is such a game finished? | Until very late Alliot didn't know. The number 770 is arbitrary, says Alliot. Tests and a feeling for it decided when to stop | [Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU) |
| The system isn't balanced, and some things make little sense | They let it be. Alliot would rather explore an idea than finish a perfect machine | [Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU), [Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-) |
| People come back from the dead. In Three Kingdoms, scenes with characters who had already died came up, one warlord above all | Corrected in a patch, for this warlord not for the first time | [Patch notes, January 2024](https://store.steampowered.com/news/app/2437040/view/3966049540918553506), [Steam, January 2024](https://store.steampowered.com/news/app/2437040/view/3966049540921763017) |

### The later games

No source that we found describes the draw in the games after Her Majesty. So the table shows only what the makers changed around it.

| Game | What is new for the player | Source |
| --- | --- | --- |
| Her Majesty (December 2017) | Five things that can be found, improved and played on cards | [Steam, Her Majesty](https://store.steampowered.com/app/717640/Reigns_Her_Majesty/), [PC Gamer, November 2017](https://www.pcgamer.com/how-reigns-and-its-forthcoming-sequel-make-their-tinderocracy-work/) |
| Game of Thrones (October 2018) | Several rulers to unlock, each with a story of their own. The card of a bothersome character can be torn in half, "but at what cost?" | [Steam, Game of Thrones](https://store.steampowered.com/app/897820/Reigns_Game_of_Thrones/) |
| Beyond (2020 for Apple Arcade, April 2024 for PC) | A rock band travels from planet to planet and has to look after its ship's supplies | [Steam, Beyond](https://store.steampowered.com/app/1663400/Reigns_Beyond/), [Pocket Tactics, January 2021](https://www.pockettactics.com/reigns-beyond/interview) |
| Three Kingdoms (November 2022 for Netflix, January 2024 for PC) | Quests with arcs of their own, and battles in turns with the people whom one has recruited, also against other players | [Press release, November 2022](https://www.cosmocover.com/newsroom/reigns-three-kingdoms-brings-epic-tale-of-romance-war-to-netflix/), [Steam, Three Kingdoms](https://store.steampowered.com/app/2437040/Reigns_Three_Kingdoms/) |
| The Witcher (February 2026) | Instead of a dynasty, the songs of a bard about one hero | [Steam, The Witcher](https://store.steampowered.com/app/1651600/Reigns_The_Witcher/), [GAMINGbible, February 2026](https://www.gamingbible.com/news/witcher-lore-almost-rewritten-reigns-spin-off-058601-20260204) |

Two of these changes touch what the first game lacks. With things to play, and with cards that can be torn up, players can do something else than answer. That link is this page's.

**Four other values.** For The Witcher the makers first had values that put too much weight on classes in society, they say, and left little room for fights. So they cut the groups down to three: humans, nonhumans and mages. The fourth value measures the hunt for monsters. When it is full, nobody dies. A fight begins ([PC Gamer, February 2026](https://www.pcgamer.com/games/card-games/the-next-witcher-spin-off-is-about-dandelion-sharing-his-version-of-geralts-adventures-with-the-world-you-might-encounter-a-stuffed-unicorn/)). When it is empty, the hero gives up his trade ([PC Gamer, review, February 2026](https://www.pcgamer.com/games/the-witcher/reigns-the-witcher-review/)). An heir was missing, too, because witchers have no dynasty ([GAMINGbible, February 2026](https://www.gamingbible.com/news/witcher-lore-almost-rewritten-reigns-spin-off-058601-20260204)). The bard's songs solved this: each run is a song, and not something that really happened to him ([PC Gamer, February 2026](https://www.pcgamer.com/games/card-games/the-next-witcher-spin-off-is-about-dandelion-sharing-his-version-of-geralts-adventures-with-the-world-you-might-encounter-a-stuffed-unicorn/)).

### How many cards?

| Version | Cards | Source |
| --- | --- | --- |
| First prototype | 50 | [Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-) |
| Prototype for the publisher Devolver | 100 | [Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU) |
| Release, August 2016 | 770 according to Alliot. Cox has 750 and refers to Alliot's article in Polygon | [Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU), [Inverse, November 2016](https://www.inverse.com/gaming/23117-reigns-francois-alliot-nerial-developer-interview), [Cox, January 2021](https://videlais.com/2021/01/01/understanding-reigns-2016-through-storylet-design-terms/) |
| Update, March 2017 | 100 more, "over 850" together | [Press release, March 2017](https://www.cosmocover.com/newsroom/royal-adventure-reigns-gets-update-fit-for-a-king/) |
| Her Majesty, December 2017 | More than 1,200, said Alliot a week before the release, and 200 more in July 2018 | [PC Gamer, November 2017](https://www.pcgamer.com/how-reigns-and-its-forthcoming-sequel-make-their-tinderocracy-work/), [Press release, July 2018](https://www.cosmocover.com/newsroom/reigns-her-majesty-expands-and-transforms-in-new-free-update/) |
| Beyond, on PC, 2024 | More than 1,400 according to the store, over 1,700 according to the announcement | [Steam, Beyond](https://store.steampowered.com/app/1663400/Reigns_Beyond/), [Steam, March 2024](https://store.steampowered.com/news/app/474750/view/4139441932568098811) |
| Three Kingdoms, November 2022 | "over 1500 card permutations", whatever counts as one | [Press release, November 2022](https://www.cosmocover.com/newsroom/reigns-three-kingdoms-brings-epic-tale-of-romance-war-to-netflix/) |
| Reigns, tenth anniversary, August 2026 | More than 190 new ones, with a new ending | [Steam, August 2026](https://store.steampowered.com/news/app/474750/view/701024152480384714) |

The figures don't always agree. Alliot calls the 1,200 of Her Majesty about 30 percent more than Reigns had ([PC Gamer, November 2017](https://www.pcgamer.com/how-reigns-and-its-forthcoming-sequel-make-their-tinderocracy-work/)). Compared with 770 it would be 56 percent. Compared with the "over 850" after the update it is about 41 percent. Both are this page's calculations.

**What the sources don't say.** How large any card really is, and for how many turns any card is locked. What happens when no card is allowed, or whether a few cards without conditions make sure that this never happens. How many of the cards depend on earlier choices, beyond "a minority". Whether the game ever helps a king who is about to die. How far the answers shift the four powers. How many cards a player sees in one game. How the draw works from Game of Thrones on. Whether the new cards of an update come up more often at first. No source describes tests by program, only tests with players.

## Family

What came before and after, as far as sources say, as data from [lineage.csv](../lineage.csv), shown with the other families on [Families of games](../families.md):

<!-- lineage:reigns -->

| Game | Year | Descends from | What it changed in generation | Evidence | Source |
| --- | --- | --- | --- | --- | --- |
| Reigns | 2016 | — | The first of this family: a bag of all cards, filled anew after every swipe; what doesn't fit the kingdom is taken out, the rest has sizes, and a named group can narrow the draw | Developer | [Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-), [Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU) |
| Reigns: Her Majesty | 2017 | Reigns (sequel) | The same system and table, with more than 1,200 cards by another writer, things that players play on cards as shortcuts, and text that goes from the table into the running game | Developer | [Alexander, GDC 2018](https://www.youtube.com/watch?v=qiV4Um77bnc), [PC Gamer, November 2017](https://www.pcgamer.com/how-reigns-and-its-forthcoming-sequel-make-their-tinderocracy-work/) |
| [Road 96](../road-96/README.md) | 2021 | Reigns (influence) | Scenes of about ten minutes in 3D in place of cards, a new hero for every trip, moods that may not repeat, and a date that ends the game | Developer | [jeu.video, 2022](https://jeu.video/article/interview-de-yoan-fanise-directeur-de-digixart-jeu-road-96), [Game Developer, 2021](https://www.gamedeveloper.com/design/road-96-the-narrative-system-history-of-the-development-and-inspirations) |
| Tides of Tomorrow | 2026 | Road 96 (successor) | The track of another player sets the state of each level, in a mostly fixed order of scenes | Developer | [80 Level, 2026](https://80.lv/articles/how-tides-of-tomorrow-s-story-link-system-lets-players-shape-each-other-s-stories), [4Gamer, 2026](https://www.4gamer.net/games/543/G054347/20261102030/) |

<!-- /lineage:reigns -->

## Versions

| Version | What changed in generation | Source |
| --- | --- | --- |
| Prototype, 50 cards | Questions drawn at random, with four values to balance | [Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-) |
| Reigns, 11 August 2016 | The steps above | [Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-), [Steam](https://store.steampowered.com/app/474750/Reigns/) |
| Update, March 2017 | 100 more cards | [Press release, March 2017](https://www.cosmocover.com/newsroom/royal-adventure-reigns-gets-update-fit-for-a-king/) |
| Reigns: Her Majesty, 6 December 2017 | Another game with the same system and table, and with things to play on cards | [Steam, Her Majesty](https://store.steampowered.com/app/717640/Reigns_Her_Majesty/), [Alexander, GDC 2018](https://www.youtube.com/watch?v=qiV4Um77bnc), [PC Gamer, November 2017](https://www.pcgamer.com/how-reigns-and-its-forthcoming-sequel-make-their-tinderocracy-work/) |
| Tenth anniversary, 11 August 2026 | More than 190 cards and an ending. Saved games were reset, because the new content needs another way of storing them | [Steam, August 2026](https://store.steampowered.com/news/app/474750/view/701024152480384714) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Give the pieces of a passing situation a condition and a large weight, and leave all others alone. While it lasts they crowd out the rest, and afterwards the old odds come back by themselves | [`QUEST-18`](../../specific/quests/README.md#QUEST-18), which also puts a rank before the weights, for pieces that must come | [Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-), [Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU) |
| Build special episodes with the draw that you already have. Give their pieces a common name, and draw only among them for a while | [`QUEST-38`](../../specific/quests/README.md#QUEST-38). [`TAX-49`](../../general/taxonomy.md#TAX-49) is about labels, [`QUEST-36`](../../specific/quests/README.md#QUEST-36) about scenes in a fixed order | [Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU), [Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-) |
| Let some pieces answer to what the player did, and mix them among random ones. If players have noticed it a few times, they look for a meaning in all of them | [`QUEST-9`](../../specific/quests/README.md#QUEST-9), which gets there by a shared theme | [Alliot, October 2016](https://www.gamedeveloper.com/design/game-design-deep-dive-creating-an-adaptive-narrative-in-i-reigns-i-), [Game Developer, September 2016](https://www.gamedeveloper.com/design/how-i-reigns-i-lead-developer-made-politics-feel-as-goofy-as-tinder) |
| Make too much as dangerous as too little. Then nobody gets far by always answering in the same direction, and every value stays worth a look | [`DESIGN-31`](../../specific/game-design/README.md#DESIGN-31) | [Short, January 2018](https://emshort.blog/2018/01/24/reigns-her-majesty/), [Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU) |
| If the text matters, watch whether players still read it. Exact figures can turn a story into a sum. Here the dots show which value will move and how far, and the text has to hint at the direction | [Game design](../../specific/game-design/README.md): no rule yet. [`DESIGN-30`](../../specific/game-design/README.md#DESIGN-30) wants the odds shown where players plan with them. [`DESIGN-32`](../../specific/game-design/README.md#DESIGN-32) is kept here: one sees how near a power is to its end | [Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU), [Cox, January 2021](https://videlais.com/2021/01/01/understanding-reigns-2016-through-storylet-design-terms/), [Alexander, GDC 2018](https://www.youtube.com/watch?v=qiV4Um77bnc) |
| Don't let the draw alone decide when an important piece comes. Give players something with which they can call it | [`QUEST-37`](../../specific/quests/README.md#QUEST-37) | [PC Gamer, November 2017](https://www.pcgamer.com/how-reigns-and-its-forthcoming-sequel-make-their-tinderocracy-work/) |
| If a weakness of the generator can't be removed, give it a reason in the story. Here the advisers repeat themselves because the king is caught in a loop | [`DIAL-23`](../../specific/dialogue-and-text/README.md#DIAL-23) | [PC Gamer, November 2017](https://www.pcgamer.com/how-reigns-and-its-forthcoming-sequel-make-their-tinderocracy-work/) |
| Put text, conditions, weight and effects of a piece into one line of a table that writers know, and let a changed line show at once in the running game. Then the person who writes the words can also decide when they come | [`DIAL-11`](../../specific/dialogue-and-text/README.md#DIAL-11), [`TAX-59`](../../general/taxonomy.md#TAX-59) | [Alliot, GDC 2017](https://www.youtube.com/watch?v=tDdtbh-oUTU), [Game Developer, February 2018](https://www.gamedeveloper.com/design/the-importance-of-tools-when-writing-i-reigns-her-majesty-i-), [Alexander, GDC 2018](https://www.youtube.com/watch?v=qiV4Um77bnc) |
| If chance may end a game within minutes, let something go on beyond it, so that a short game was not for nothing | [`TAX-11`](../../general/taxonomy.md#TAX-11) | [Inverse, November 2016](https://www.inverse.com/gaming/23117-reigns-francois-alliot-nerial-developer-interview) |
| Ask before each draw whether the people in a scene are still alive. With many quests in one pool, somebody will come back from the dead | [`QUEST-10`](../../specific/quests/README.md#QUEST-10), [`QUEST-17`](../../specific/quests/README.md#QUEST-17) | [Patch notes, January 2024](https://store.steampowered.com/news/app/2437040/view/3966049540918553506), [Steam, January 2024](https://store.steampowered.com/news/app/2437040/view/3966049540921763017) |
