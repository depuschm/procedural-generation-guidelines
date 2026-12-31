# KeyForge: millions of decks, each printed once

KeyForge is a card game for two players, designed by Richard Garfield, who also made Magic: The Gathering. Players don't build their decks. They buy a finished one of 36 cards and play it as it is. A program puts each deck together, gives it a name and a picture, and it is printed once. The publisher promises that no other deck has the same cards. Fantasy Flight Games published the first set in November 2018. Since June 2022 the game belongs to Ghost Galaxy ([Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI), [Tabletop Gaming, 2024](https://www.tabletopgaming.co.uk/features/what-happened-to-keyforge/), [Ghost Galaxy Acquires KeyForge, 2022](https://keyforging.com/ghost-galaxy-acquires-keyforge/)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

It is worth studying because the results of its generator are things that people buy, own and take to tournaments. That raises questions that a generated level seldom raises. How sure must one be that no two results are equal? May some be better than others? What happens when a bad name is already printed? And what if the program itself is lost? KeyForge met all four. More than 5 million decks were sold in the first two years ([The Wind Which Blew Us Here!, 2023](https://gamefound.com/en/projects/ghost-galaxy-games/keyforge-grim-reminders/updates/9)). In 2021 the publisher had to say that it could no longer make a single new one ([Down, But Not Out, 2021](https://miniaturegamingguide.com/down-but-not-out/)).

**Terms.** A *house* is a faction. A deck has three of them, with 12 cards each, and in a turn a player uses the cards of one house. A *set* is a card pool from which decks are made. The first is Call of the Archons. In 2026 there are ten main sets and some special ones ([Draconian Measures, 2025](https://keyforging.com/keyforge-draconian-measures-is-coming/)). An *archon* is the invented owner of a deck, with a name and a portrait that are on the back of every card. A *house pod* is the 12 cards of one house in one deck.

**A note on evidence.** The best source is a talk by Brad Andres, who developed the game with Garfield at Fantasy Flight (Developer, March 2019, read as machine-made captions). It goes through the generator step by step, and leaves out what the studio calls a trade secret. Two long podcast interviews with Garfield tell how the rules came about (Developer, read as machine-made transcripts, which don't mark who is speaking). Ghost Galaxy writes about its own version (Developer). The addresses of Fantasy Flight's old articles now lead to its general news page. This page reads some of the articles as copies on Miniature Gaming Guide, a news site that reposts makers' news, and says *repost* where it does. Players' counts are marked as such. *This page's own* marks our sums and two small models with dice. We took no data from the game's web service, and nothing here comes from its files.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Richard Garfield, with Brad Andres, Skaff Elias, Nate French and Daniel Schaefer. Fantasy Flight Games, November 2018. Ghost Galaxy since June 2022 | [Master Rulebook 18.4, 2026](https://keyforging.com/wp-content/uploads/2026/06/KeyForge-Master-Rulebook-v18-4.pdf), [Tabletop Gaming, 2024](https://www.tabletopgaming.co.uk/features/what-happened-to-keyforge/), [Ghost Galaxy Acquires KeyForge, 2022](https://keyforging.com/ghost-galaxy-acquires-keyforge/) |
| Generates | Decks of 36 cards from a pool of about 370 in the first two sets, a name and a card back for each ([items](../../specific/items/README.md); game bits in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers)) | [Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI) |
| When | Before printing, in the publisher's software. Nothing is generated during play | [Andres, 2018 (repost)](https://miniaturegamingguide.com/quixo-the-adventurer/) |
| Seed | None is mentioned. Every deck has a code that is printed on its list card, and scanning it registers the deck | [Deck Clones](https://keyforging.com/deck-clones/) |
| Approach | Constructive, with fixed and weighted choices, then a test that throws bad decks away ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes)) | [Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI), ['Tis But A Token, 2022](https://keyforging.com/tis-but-a-token/) |
| Published rules | Only in outline. In 2018 Andres called them secret | [Andres, 2018 (repost)](https://miniaturegamingguide.com/quixo-the-adventurer/) |

## Adopted references

- `8` [Board Game Design Day: KeyForge: Creating the World's First Unique Deck Game](https://www.youtube.com/watch?v=Gk3NITPmMvI) (Brad Andres, GDC 2019, video, 60 minutes; Developer): the whole generator in order, the sum behind "unique", names, card backs, testing, and good questions from the audience. **Start here.**
- `6` [Think Like a Game Designer #11](https://justingarydesign.substack.com/p/think-like-a-game-designer-11-richard-8fd) (Richard Garfield with Justin Gary, podcast with transcript, December 2019; Developer): from minute 71 on why the decks aren't balanced, which decks were thrown out, and what Garfield calls a stupid mistake.
- `6` ['Tis But A Token](https://keyforging.com/tis-but-a-token/) (Ghost Galaxy, August 2022; Developer): five steps of the new generator, among them the two checks at the end.
- `6` [Dis in Formats](https://keyforging.com/dis-in-formats/) (Ghost Galaxy, October 2022; Developer): variety against balance as the publisher sees it, and why players leave.
- `5` [The Wind Which Blew Us Here!](https://gamefound.com/en/projects/ghost-galaxy-games/keyforge-grim-reminders/updates/9) (Ghost Galaxy, October 2023; Developer): how the software was lost and rebuilt.
- `5` [Think Like a Game Designer #31](https://justingarydesign.substack.com/p/think-like-a-game-designer-31-richard-047) (Garfield and Gary, podcast with transcript, September 2021; Developer): what Garfield learned from the first set, and the next game that grew out of it.
- `5` [Quixo the "Adventurer"](https://miniaturegamingguide.com/quixo-the-adventurer/) (interview with Andres, Fantasy Flight Games, September 2018, repost; Developer): deck generator, name generator and factory in short.
- `5` [Keyforge Data Scraping Part 3: Plots](https://d3v6tisschbcnk.cloudfront.net/keyforge-data-scraping-part-3-plots/) (Allison Tharp, December 2018; Analysis): counts over more than 200,000 registered decks, with the queries.
- `5` [KeyForge Master Rulebook 18.4](https://keyforging.com/wp-content/uploads/2026/06/KeyForge-Master-Rulebook-v18-4.pdf) (Ghost Galaxy, June 2026; Official data): what rarity, maverick, legacy and enhance mean, chains, and Garfield's essay on the origin of the game.
- `4` [2024 Alliance Restricted List](https://keyforging.com/2024-alliance-restricted-list/) (Ghost Galaxy, January 2024; Developer): what happens when players may recombine what the generator kept apart.
- `4` [End of the Twin Deck Service](https://keyforging.com/end-of-the-twin-deck-service/) (Ghost Galaxy, June 2026; Developer): decks that were printed twice.
- `4` [Archon Names](https://miniaturegamingguide.com/archon-names/) (Fantasy Flight Games, November 2018, repost; Developer): the recall of badly named decks.

## How it works

The steps follow Andres's talk of March 2019, for the first two sets. Rows with a later year say what other sets added. The talk doesn't say at which point mavericks and legacy cards come in, and it explains the card back before the name without saying that the program does so too.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Collect the rules.** Some are as plain as three houses in a deck. Others exist for the sake of a single card. They are looked at again for every new set | A list of rules | Developer | [Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI) |
| 2 | **Choose three of seven houses.** Everything after this depends on them. For the set of 2023 the publisher says that they are chosen at random | [A coarse choice first](../../general/randomness.md#SEED-46) | Developer | [Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI), [Token creatures, 2022](https://keyforging.com/token-creatures/) |
| 3 | **Fill one house after the other** with 12 cards. For each card the program works out a rarity. The symbol for it is on the card, and "is used by the deck-generation algorithm to determine how frequently a card will appear". Special cards stand outside these odds | [Rarity first, then the item](../../specific/items/README.md#ITEM-21) | Developer; Official data (2026) | [Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI), [Master Rulebook 18.4, 2026](https://keyforging.com/wp-content/uploads/2026/06/KeyForge-Master-Rulebook-v18-4.pdf) |
| 4 | **Pick a variant**, if the card has some. Master of 1, 2 and 3 are one card with different numbers | A second small draw | Developer | [Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI) |
| 5 | **Bring companions along.** Some cards never come without another one, such as Timetraveller and Help from Future Self | [Drawn together](../../general/randomness.md#SEED-46) | Developer | [Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI) |
| 6 | **Break the frame now and then.** A *maverick* is a card that turns up in a house it doesn't belong to. A *legacy* card, since May 2019, comes from an older set. Both are rare | [Rare results outside the normal range](../../general/taxonomy.md#TAX-23) | Official data; Developer | [Master Rulebook 18.4, 2026](https://keyforging.com/wp-content/uploads/2026/06/KeyForge-Master-Rulebook-v18-4.pdf), [Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI) |
| 7 | **Add what depends on the finished list.** Since 2020 some cards put extra symbols on random other cards of the deck. In 2023 each deck got one kind of token creature, most likely from the house with the most cards that make such creatures, unless a rare card in the deck demanded a certain one. In September 2025 each got a power chosen from a list of 28 by what is in the deck | [Extras that fit the contents](../../specific/items/README.md#ITEM-15) | Developer | [Mass Mutation, 2020 (repost)](https://miniaturegamingguide.com/mass-mutation/), ['Tis But A Token, 2022](https://keyforging.com/tis-but-a-token/), [Crucible Clash, 2025](https://keyforging.com/keyforge-crucible-clash-in-september/) |
| 8 | **Test the deck** against a longer list of rules for single cards. "If it violates those, it's kicked out" | [Generate and test](../../general/taxonomy.md#how-a-generator-behaves-seven-axes) | Developer | [Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI), ['Tis But A Token, 2022](https://keyforging.com/tis-but-a-token/) |
| 9 | **Compare its code with every deck made so far**, so that no list of cards comes twice | A test for equal results | Developer | [Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI) |
| 10 | **Make the card back** from seven random parts: body, head, left arm, right arm, background, symbol and colour. Each part has a code of its own, and the seven together are compared with all backs so far | A picture from parts | Developer | [Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI) |
| 11 | **Make the name.** The cards decide which of 18 word lists the deck may use, for example whether it is aggressive. Words from these lists fill the gaps in a pattern. The name is compared with all others, too | [Names from what defines the thing](../../specific/items/README.md#ITEM-15), [patterns with gaps](../../general/grammars.md) | Developer | [Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI) |
| 12 | **Render the cards and send the files to the factory.** Each deck is printed by itself on digital presses. Its code is checked again at every step | Checks after generation | Developer | [Andres, 2018 (repost)](https://miniaturegamingguide.com/quixo-the-adventurer/), [Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI) |

The demo makes a deck by the same steps, for a village fair with seven teams and 21 cards. Three teams are drawn, each card first gets a rarity, the bear brings its honey jar, and a deck with too few faces is thrown away. Then it gets a picture and a name, and is compared with all the others. The cards, the words and every chance are the demo's own:

<div class="demo" data-demo="a-deck-that-exists-only-once" data-step="1" data-steps="1-8" markdown>

[Interactive demo: A deck that exists only once, steps 1 to 8](../../demos/a-deck-that-exists-only-once.html#step=1&steps=1-8)

</div>

Why three of seven? Andres remembers talking with Garfield about how often two opponents share a house, because a shared house makes a different game. The figure in the talk, from memory and with an "I think", is 60 to 70%. If all houses are equally likely, it is 31 of 35, or 89%. In 51% of games it is exactly one house (this page's sum, after [Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI)).

## Can two decks be the same?

If any of 369 cards could stand in any of 36 places, there would be 369³⁶ decks, a number with 93 digits. Andres shows this first and then takes in the rules, after which far fewer remain ([Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI)). The sources don't agree on how many:

| Figure for the first set | Who has it | One pair of equal decks to be expected after | Source |
| --- | --- | --- | --- |
| 32 billion | PC Gamer, at the announcement, for the publisher | 253,000 decks | [PC Gamer, 2018](https://www.pcgamer.com/magic-the-gatherings-creator-has-a-new-card-game-in-which-every-deck-is-unique/) |
| 104 quadrillion (104 and 15 zeros) | A news site and a reviewer, both for the publisher | 456 million decks | [The Comeback, 2018](https://thecomeback.com/gaming/unfortunate-keyforge-deck-titanflayer-farmer-racism.html), [Nerdlab, 2019](https://nerdlab-games.com/keyforge-a-game-design-review-of-the-unique-deck-idea/) |
| 104 and 24 zeros (septillion) | A newspaper that prints all the zeros, for the makers | 14 trillion decks | [La Tercera, 2018, in Spanish](https://www.latercera.com/mouse/keyforge-magic-richard-garfield/) |
| 104 octillion (104 and 27 zeros) | The captions of the talk | 456 trillion decks | [Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI) |

The third column is this page's sum. It uses the birthday problem, as the talk does: with *D* equally likely results, one pair of equal ones is to be expected after about √(2*D*) draws. The talk's own table has fifteen trillion decks there. Only the septillion fits that.

By that number, the chance that the first 5 million decks held two equal ones would have been about 1 in 8 trillion, without any check (this page's sum, after [The Wind Which Blew Us Here!, 2023](https://gamefound.com/en/projects/ghost-galaxy-games/keyforge-grim-reminders/updates/9)). The studio checks "just in case" ([Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI)). The sum has a weak point. Real decks aren't equally likely, since commons come more often than rares.

**A model with dice** shows how much that matters. It takes three of seven houses at random, and in each house 12 independent draws from 53 cards. The rarity comes first, common, uncommon or rare at 8 : 3 : 1, and then a card of that rarity. A card may repeat. Each house has 17 commons, 17 uncommons and 19 rares. We made up this split. The sources only say that decks have three rares on average, which a player reports from a studio article, and that rares are the most numerous kind ([Cards and their value, 2018](https://ffg-forum-archive.entropicdreams.com/topic/280245-cards-and-their-value/page/3/), [Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI)). The model allows 1.2 × 10³⁹ different decks. But they repeat as often as if there were only 1.5 × 10³² equally likely ones, about eight million times fewer. So the number of possible results says little about when two will meet. Here there is room enough for both counts.

The pieces of a deck are less safe:

- **House pods.** If five sets had a million decks each, the model would expect about 200 pairs of equal pods among them, or 50 to 1,000 with other splits of the 53 cards. In 2022 Ghost Galaxy looked through all the "millions-and-millions" of decks and found that "less than a hundred Alliance match-ups could be identical". It doesn't say exactly what was compared ([Dis in Formats, 2022](https://keyforging.com/dis-in-formats/)).
- **Card backs.** To expect fewer than one equal pair among 5 million backs without a check, each of the seven parts would need about 75 versions. With a check, 10 versions of each are enough to have a back for every deck. How many the studio drew isn't known (this page's sum, after [Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI)).

### What broke the promise

It wasn't the dice. A "very small number" of Winds of Exchange decks were printed twice, after "a human error in the file-handling process at our production factory". Ghost Galaxy gave the owners a way out that fits the game. They could have the deck made again with the same cards, a new portrait, and a name that begins with "Twin of". The service ended on 31 July 2026 ([End of the Twin Deck Service, 2026](https://keyforging.com/end-of-the-twin-deck-service/)).

The factory of 2018 had its slips, too. A player found a sealed deck with the list card of another one. A second player calls it a known problem that such a box holds half of one deck and half of another ([Mismatched Archon card, 2018](https://ffg-forum-archive.entropicdreams.com/topic/288123-unopened-keyforge-deck-has-mismatched-archon-card/)). So a deck can be unique on the computer and wrong in the box.

Once the makers copied decks on purpose. In Dark Tidings, the set of 2021, some decks are the *evil twin* of another deck in print. They have the same list, but every creature that has an evil version appears in it ([Dark Tidings, 2020 (repost)](https://miniaturegamingguide.com/dark-tidings/)). Today owners can also order copies of their decks. These are marked on every card ([Deck Clones](https://keyforging.com/deck-clones/)).

## Variety against balance

Asked how one balances such a game, Garfield's first answer was: "you don't". A serious attempt would "cut into the variety of decks too much". That some decks are better was "the price of admission" ([Garfield, 2019](https://justingarydesign.substack.com/p/think-like-a-game-designer-11-richard-8fd)). Ghost Galaxy tells the same story from the other side. Garfield "heavily leaned towards variability", and the team at Fantasy Flight moved the decks "towards balance" ([Dis in Formats, 2022](https://keyforging.com/dis-in-formats/)).

What came out is mainly a floor, with limits on a few combinations that are too strong ([Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI)). A deck that is weaker than nine out of ten should still have a chance against an average one. For this Garfield names three means ([Garfield, 2019](https://justingarydesign.substack.com/p/think-like-a-game-designer-11-richard-8fd)):

- **Enough creatures.** Garfield first resisted a minimum, since a deck without creatures might be strong and interesting. Then such decks turned up. They were strong, and "weren't all that fun to play". So they were given up ([Garfield, 2019](https://justingarydesign.substack.com/p/think-like-a-game-designer-11-richard-8fd)).
- **Few loose ends.** A card that needs humans, in a deck without humans, is "just a stupid mistake and an oversight in the algorithms" ([Garfield, 2019](https://justingarydesign.substack.com/p/think-like-a-game-designer-11-richard-8fd)). It took "basically the first release" to see that the makers should "take a little more responsibility for getting those combos in the deck" ([Garfield, 2021](https://justingarydesign.substack.com/p/think-like-a-game-designer-31-richard-047)). A reviewer still had a deck with a card for artifacts and, they think, two artifacts ([Space-Biff!, 2019](https://spacebiff.com/2019/06/18/keyforge/)).
- **Strong commons.** The weakest decks are full of common cards. If those are reasonable, a weak deck can only be so bad ([Garfield, 2019](https://justingarydesign.substack.com/p/think-like-a-game-designer-11-richard-8fd)). Rarity stands for how complex a card is, not for how strong ([Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI)).

The team tested for more than two years with over 40 groups. In one test 60 decks went to different groups. Some won everywhere, some only in one group, and some nowhere. In another, players changed decks after ten games, and the better players often won more games with either deck ([Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI)).

Both ends of the scale have since become products. Unchained decks are made with most of the rules switched off, close to Garfield's first idea, and "no balance is guaranteed" ([Unchained 2023 Deck](https://keyforging.com/products/keyforge-unchained-2023-deck/)). Some players wanted more structure. Menagerie decks are built around at least one of more than 50 prepared groups of cards, and the generator fills the rest by the normal rarities. Neither kind is allowed in official tournaments ([Meet the Menagerie, 2023](https://keyforging.com/meet-the-menagerie/)).

### Fairness outside the generator

What the generator leaves uneven, the rules of play can level out:

- **Chains.** A player with chains draws fewer cards. The rulebook suggests four chains for the stronger deck, one more after two wins in a row and one less after two defeats ([Master Rulebook 18.4, 2026](https://keyforging.com/wp-content/uploads/2026/06/KeyForge-Master-Rulebook-v18-4.pdf)). In the weekly tournaments of 2019, decks that won got chains and kept them for the next weeks ([Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI)).
- **Bidding.** In the *Adaptive* format of 2019 both players play both decks. If the same deck wins twice, they bid chains for it, and whoever accepts more may play it ([Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI)).
- **Swapping.** In *Reversal* one brings a deck that one knows how to beat, and hands it to the opponent. So weak decks are worth something, too ([Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI)).

Ghost Galaxy didn't keep these for its official tournaments. *Adaptive* lives on at side events ([Alternative Formats Guide, 2026](https://keyforging.com/wp-content/uploads/2026/05/KeyForge-AFG-v1.1b.pdf)). The publisher argues with a count from 2022: more than 30 people had stopped playing for each one who still played. It names three common reasons: a deck that was bad or had a bad score on a fan site, new decks that only pushed old ones aside, and too little to decide about one's own deck. A handicap "does not solve the core issues" of these people ([Dis in Formats, 2022](https://keyforging.com/dis-in-formats/)). Its answer is the *Alliance* format. Players put together three house pods from up to three decks of one set. A bad deck may hold one splendid pod, and every new deck makes a collection richer.

That opened a hole. The generator's rules prevent certain combinations, but only inside a deck. "The Alliance format gives players the opportunity to creatively manipulate some of those behind-the-scenes rules", and without limits it would become "tiresome" ([2024 Alliance Restricted List](https://keyforging.com/2024-alliance-restricted-list/)). So there is now a list by hand: a deck may use only one of the cards on it. A deck that comes unchanged from the generator is free of that ([Dis in Formats, 2022](https://keyforging.com/dis-in-formats/)).

## What players found by counting

The rules are secret, but the decks aren't. Whoever registers a deck makes its list public ([Tharp, The API, 2018](https://d3v6tisschbcnk.cloudfront.net/keyforge-data-scraping-part-1-the-api/)), and players counted. Tharp collected the lists of more than 200,000 decks in the first weeks and compared every deck with every other, which took almost three days ([Tharp, 2018](https://d3v6tisschbcnk.cloudfront.net/keyforge-data-scraping-part-3-plots/)). We set the counts beside the model with dice from above. It knows no rule except houses and rarities, and it made 206,750 decks, as many as Tharp compared. We ran it three times for each of three splits of the 53 cards. Where both agree, a count tells nothing about hidden rules. Where they differ, there may be one.

| What was counted | In real decks | With dice (this page's own) | As we read it | Source |
| --- | --- | --- | --- | --- |
| Cards that two decks of the same house share there | Mostly 2 to 4 of 12, in some 100 lists seen before the release | 3 on average | No hidden rule needed | [How unique is unique?, 2018](https://ffg-forum-archive.entropicdreams.com/topic/281717-how-unique-is-unique) |
| The most different cards that any two decks share | 23, in four pairs among 206,750 decks | 22 to 24 | No hidden rule needed | [Tharp, 2018](https://d3v6tisschbcnk.cloudfront.net/keyforge-data-scraping-part-3-plots/) |
| The most rares in a deck | 11, in three decks | 12 or 13, and more than 20 decks with 11 or more | Rares are a little rarer than we assumed, or something limits them | [Tharp, 2018](https://d3v6tisschbcnk.cloudfront.net/keyforge-data-scraping-part-3-plots/) |
| Cards that never come twice in a deck | 14 | None. Any given rare is doubled in about 80 to 150 decks | A limit of one. Andres names this as a tool against combinations that are too strong | [Tharp, 2018](https://d3v6tisschbcnk.cloudfront.net/keyforge-data-scraping-part-3-plots/), [Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI) |
| Six copies of one card | 12 decks, and it is always Niffle Ape | 10 to 74 decks, with any common card | See the next row | [Tharp, 2018](https://d3v6tisschbcnk.cloudfront.net/keyforge-data-scraping-part-3-plots/) |
| Niffle Apes beside one Niffle Queen, counted with a fan site's search | 0 decks with one ape, 17,855 with two, 9,094 with three, 1,488 with four or more | Many decks with none or one | The queen brings two apes along, and other apes come by chance | [Deck Algorithm "Card Combos", 2019](https://ffg-forum-archive.entropicdreams.com/topic/289196-deck-algorithm-card-combos/) |
| Copies of Routine Job | 0 decks with one, 10,866 with two, 21 with three, 109 with four | Mostly one | The pair is drawn as if it were one card | [Deck Algorithm "Card Combos", 2019](https://ffg-forum-archive.entropicdreams.com/topic/289196-deck-algorithm-card-combos/) |

The company can also go one way only. In Winds of Exchange, Hallafest always comes with Harmal Atoon, but Harmal Atoon also comes alone, so it's in about twice as many pods ([2024 Alliance Restricted List](https://keyforging.com/2024-alliance-restricted-list/)).

### Throw away, or bring along?

The generator has two ways to deal with a card that needs a partner. It can bring the partner along (step 5), or it can throw the deck away if the partner is missing (step 8). Both give decks without loose ends. They don't give the same decks.

To see the difference, we gave five of the 53 cards in each house a need: two uncommons and three rares that are worth nothing without one certain common card of their house. Then we made a million decks in each way. The cards are invented, and the numbers of the real game aren't known.

| Way | Decks with a useless card | Decks thrown away | Cards with a need, per deck | Source |
| --- | --- | --- | --- | --- |
| Dice alone | 62% | none | 1.53 | this page's own model, after [Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI) |
| Throw the deck away | none | 62% | 0.61 | this page's own model, after [Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI) |
| Bring the partner along | none | none | 1.42 | this page's own model, after [Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI) |

A test at the end makes the cards that it tests much rarer, here by 60%. Such a card stays only if its partner is among the other eleven cards of its house, and that happens in about 36 of 100 cases. How many cards have a need hardly matters for this; it only makes the pile of rejected decks larger. So the cards with the most interesting demands disappear, although their rarity says otherwise. Company keeps nearly all of them, and pays with a few more copies of the partners. That fits what players saw: the one card that reached six copies is one that others bring along.

The demo shows the same with surprise boxes from a toy shop, where a kite needs a string. With five kinds of toys that have a need, throwing away the bad boxes makes kites 36% and puppets 66% rarer. If the string comes along, kites lose only 14%, and strings come 18% more often. If the odds are then corrected as well, nothing is useless, no toy is too rare, and no box is thrown away. All numbers are the demo's own.

<div class="demo" data-demo="the-kite-that-needs-its-string" data-step="4" data-steps="2-6" markdown>

[Interactive demo: The kite that needs its string, steps 2 to 6](../../demos/the-kite-that-needs-its-string.html#step=4&steps=2-6)

</div>

## Names

The archon stands for the player, and its name is often funny by accident, as in "The King that Surrounds Porridge" ([Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI)). Players showed photos of their decks' names around "with pride (and sometimes horror)" ([Stegmaier, 2018](https://stonemaiergames.com/is-there-value-in-one-of-a-kind-products-and-rewards-ks-lesson-255/)).

The horror had a reason. Days before the release, the publisher had to recall some decks. The words come from a list of "tens of thousands". Some of them "created the potential for defective Archon Decks with an unfortunate pairing of words". Such decks, less than 0.05% of the first print run, had "already reached the public" ([Archon Names, 2018 (repost)](https://miniaturegamingguide.com/archon-names/)). One such deck was called "Titanflayer, the Farmer of Racism". The reviewers of Shut Up & Sit Down call this a human failing: nobody had put some words on a list of forbidden ones ([Shut Up & Sit Down, 2018](https://www.shutupandsitdown.com/games-news-26-11-18/)).

There are two different faults here. Some words spoil any name. Others are harmless alone and rude in company, and nobody can read all the pairs. Ten thousand words make a hundred million pairs. Reading one pair a second would take three years (this page's sum, after [Archon Names, 2018 (repost)](https://miniaturegamingguide.com/archon-names/)).

A game on a screen would be patched. Here the names were on paper. So the publisher did three things. It adjusted the program for later decks. It made the app refuse the bad ones, which kept them out of official play. And it gave two new decks for each one that was sent back ([Archon Names, 2018 (repost)](https://miniaturegamingguide.com/archon-names/)). For Andres the biggest challenge of the whole project was a different one: names in other languages. In the end each language got a name generator of its own ([Andres, 2018 (repost)](https://miniaturegamingguide.com/quixo-the-adventurer/)).

## Printing what the program makes

Card games are usually printed in large numbers from the same plates. That doesn't work if every sheet is different, so KeyForge depends on digital printing. The studio found a printer in Germany who built an assembly line for it ([Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI)). Garfield says that printing had to catch up with the idea first ([Garfield, 2019](https://justingarydesign.substack.com/p/think-like-a-game-designer-11-richard-8fd)).

The slow part isn't the choice of cards. A designer who reviewed the game remembers from a studio article that 100,000 decks once took 166 days to render ([Nerdlab, 2019](https://nerdlab-games.com/keyforge-a-game-design-review-of-the-unique-deck-idea/)). That would be 143 seconds for a deck, and 23 years for 5 million at that speed (this page's sum). The article can't be read any more, so take the figure with care. Ghost Galaxy, too, calls the rendering "not a trivial matter" ([The Wind Which Blew Us Here!, 2023](https://gamefound.com/en/projects/ghost-galaxy-games/keyforge-grim-reminders/updates/9)).

## The generator that got lost

On 10 September 2021 the publisher announced a pause. A new set was finished, but "the deckbuilding algorithm for KeyForge is broken and needs to be rebuilt from the ground up" ([Down, But Not Out, 2021 (repost)](https://miniaturegamingguide.com/down-but-not-out/)). The company that bought the game uses another word: lost. The accounts one after the other:

| When | Who | What they say | Source |
| --- | --- | --- | --- |
| September 2021 | Fantasy Flight Games | The algorithm is broken, and "we cannot currently generate any new decks". No reason is given | [Down, But Not Out, 2021 (repost)](https://miniaturegamingguide.com/down-but-not-out/) |
| August 2022 | Ghost Galaxy | "Loss of the original deck-creation software engine" | [Winds of Gamefound, 2022](https://keyforging.com/winds-of-gamefound/) |
| September 2022 | Ghost Galaxy | The new software makes decks from start to end, with faults. The data of the old cards were lost as well, and exist "only in old printing files" | [It's ALIVE!, 2022](https://keyforging.com/it-is-alive/) |
| October 2022 | Ghost Galaxy | The lists of all decks survived in the public register. The extra symbols on the cards hadn't been kept with them | [Dis in Formats, 2022](https://keyforging.com/dis-in-formats/) |
| February 2023 | Ghost Galaxy | The symbols, believed lost, are back in the register. How isn't said | [Enhance Your Vault Experience, 2023](https://keyforging.com/enhance-your-vault-experience/) |
| October 2023 | Ghost Galaxy | After changes inside Fantasy Flight in 2019, the team was "upended", and "under an unlucky set of circumstances they soon thereafter lost the expensive software" | [The Wind Which Blew Us Here!, 2023](https://gamefound.com/en/projects/ghost-galaxy-games/keyforge-grim-reminders/updates/9) |

Nobody says how software is lost. Nor does it quite fit together: two more sets came out after 2019, in May 2020 and March 2021 ([Tabletop Gaming, 2024](https://www.tabletopgaming.co.uk/features/what-happened-to-keyforge/)). Perhaps their decks had been generated before. That is a guess of ours.

What helped was people. Christian Petersen, who had led Fantasy Flight, had founded Ghost Galaxy, and most of the engineers of the first version worked in the same group of companies. They were already writing Forgefire, a general tool for card games. After the purchase in June 2022 KeyForge became a project in it. The team hoped to print from December 2022. It took three months longer ([The Wind Which Blew Us Here!, 2023](https://gamefound.com/en/projects/ghost-galaxy-games/keyforge-grim-reminders/updates/9)). Some of the loss stayed. Decks of the first five sets can be reprinted for their owners only in English ([Deck Clones](https://keyforging.com/deck-clones/)).

**What the sources don't say.** We don't know the odds of the rarities, how many decks fail the test, how often mavericks come, or how the new program differs from the old one in its rules. Garfield would have liked cards that are generated themselves. The game kept to fixed cards so that players could learn them ([Garfield, 2019](https://justingarydesign.substack.com/p/think-like-a-game-designer-11-richard-8fd), [Garfield, 2021](https://justingarydesign.substack.com/p/think-like-a-game-designer-31-richard-047)). The extra symbols since 2020 are a small step in that direction.

## Family

What grew out of KeyForge's generator, as far as sources say. The table is data from [lineage.csv](../lineage.csv), shown with the other families on [Families of games](../families.md):

<!-- lineage:keyforge -->

| Game | Year | Descends from | What it changed in generation | Evidence | Source |
| --- | --- | --- | --- | --- | --- |
| KeyForge | 2018 | — | The first of this family: finished decks from three of seven houses, by rarity and secret rules, each with a name and a card back of its own, printed once and not to be changed | Developer (talk) | [Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI) |
| SolForge Fusion | 2021 | KeyForge (influence) | Half decks instead of whole ones, so that the player chooses two that go together. The cards are generated, too, each from a noun and an adjective: over 17,000 possible ones in the first set, from some 200 words | Developer (podcast by both designers, at the start of the crowdfunding) | [Garfield and Gary, 2021](https://justingarydesign.substack.com/p/think-like-a-game-designer-31-richard-047) |

<!-- /lineage:keyforge -->

## Versions

| Set or year | What changed in generation | Source |
| --- | --- | --- |
| Call of the Archons, November 2018 | 369 cards that aren't fixed, seven houses, variants, companions and mavericks (Developer; Official data) | [Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI), [Tabletop Gaming, 2024](https://www.tabletopgaming.co.uk/features/what-happened-to-keyforge/) |
| Age of Ascension, May 2019 | 204 new cards join 166 old ones. No deck has only old cards. Legacy cards come from the first set (Developer) | [Age of Ascension, 2019 (repost)](https://miniaturegamingguide.com/age-of-ascension/) |
| Mass Mutation, May 2020 | *Enhance*: symbols on random cards, so that single cards can be unique. Creatures that take two cards (Developer) | [Mass Mutation, 2020 (repost)](https://miniaturegamingguide.com/mass-mutation/) |
| Dark Tidings, March 2021 | Evil twins of decks in print (Developer) | [Dark Tidings, 2020 (repost)](https://miniaturegamingguide.com/dark-tidings/) |
| September 2021 to early 2023 | No generator (Developer) | [Down, But Not Out, 2021 (repost)](https://miniaturegamingguide.com/down-but-not-out/), [The Wind Which Blew Us Here!, 2023](https://gamefound.com/en/projects/ghost-galaxy-games/keyforge-grim-reminders/updates/9) |
| Winds of Exchange, August 2023 | The new generator in Forgefire. One of 28 token creatures for each deck, with its picture on the card backs. Unchained decks beside it (Developer) | ['Tis But A Token, 2022](https://keyforging.com/tis-but-a-token/), [The Winds of Exchange Nears, 2023](https://keyforging.com/the-winds-of-exchange-nears/) |
| Menagerie, announced for May 2024 | Prepared groups of cards, and the rest generated (Developer) | [Meet the Menagerie, 2023](https://keyforging.com/meet-the-menagerie/), [Tokens of Change, 2024](https://keyforging.com/keyforge-tokens-of-change-announcement/) |
| Discovery, announced for the end of 2024 | A pool of over 300 cards chosen because they are simple, for beginners (Developer) | [Introducing KeyForge: Discovery, 2024](https://keyforging.com/introducing-keyforge-discovery/) |
| Crucible Clash, September 2025 | A power for each deck, chosen by its contents. In official tournaments with single decks or pods it's left out (Developer) | [Crucible Clash, 2025](https://keyforging.com/keyforge-crucible-clash-in-september/) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| If every result must be unique, follow it to the end. Give it a code, and compare the finished thing with that code at each step, also where people move files and boxes. The draw itself was the safest part | [Taxonomy](../../general/taxonomy.md): no rule yet. Compare [`SEED-47`](../../general/randomness.md#SEED-47) | [End of the Twin Deck Service, 2026](https://keyforging.com/end-of-the-twin-deck-service/), [Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI) |
| If a piece needs a partner, draw the two together. A test at the end works as well, but it makes such pieces much rarer than their odds say, so count them afterwards | [`SEED-46`](../../general/randomness.md#SEED-46), [`TAX-33`](../../general/taxonomy.md#TAX-33), [`TAX-71`](../../general/taxonomy.md#TAX-71) | [Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI) |
| Decide openly how unequal results may be. KeyForge lifts the weakest ones, blocks what is strong but no fun, and leaves the rest alone. For the difference it gave players a handicap | [`TAX-11`](../../general/taxonomy.md#TAX-11), [`TAX-71`](../../general/taxonomy.md#TAX-71) | [Garfield, 2019](https://justingarydesign.substack.com/p/think-like-a-game-designer-11-richard-8fd) |
| Let rarity stand for how much a piece asks of the player, and make the common pieces good. The weakest results consist of them | [`TAX-73`](../../general/taxonomy.md#TAX-73) | [Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI), [Garfield, 2019](https://justingarydesign.substack.com/p/think-like-a-game-designer-11-richard-8fd) |
| Check names as whole names, because two harmless words can make a rude one. Do it before anything is printed, and plan what happens to those that are already out | [`GRAM-12`](../../general/grammars.md#GRAM-12), [`TAX-68`](../../general/taxonomy.md#TAX-68) | [Archon Names, 2018 (repost)](https://miniaturegamingguide.com/archon-names/) |
| Choose names and extras by what the result contains. Then they tell something about it | [`ITEM-15`](../../specific/items/README.md#ITEM-15), [`TAX-49`](../../general/taxonomy.md#TAX-49) | [Andres, GDC 2019](https://www.youtube.com/watch?v=Gk3NITPmMvI), [Crucible Clash, 2025](https://keyforging.com/keyforge-crucible-clash-in-september/) |
| The generator's rules protect whole results only. If players may take them apart and join the parts anew, they need a rule of their own | [`TAX-19`](../../general/taxonomy.md#TAX-19), [`ITEM-5`](../../specific/items/README.md#ITEM-5) | [2024 Alliance Restricted List](https://keyforging.com/2024-alliance-restricted-list/) |
| Keep the generator so that others could run it: the program, the data of all pieces in a form that can be read, and everything that it added to each result. Here it helped that the engineers of the first version were still within reach | [Taxonomy](../../general/taxonomy.md): no rule yet. Compare [`SEED-11`](../../general/randomness.md#SEED-11) | [It's ALIVE!, 2022](https://keyforging.com/it-is-alive/), [The Wind Which Blew Us Here!, 2023](https://gamefound.com/en/projects/ghost-galaxy-games/keyforge-grim-reminders/updates/9) |
