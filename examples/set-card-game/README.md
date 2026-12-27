# SET: a deck without a bad card, and a table that wears out

SET is a card game for as many people as fit round a table. Twelve cards lie open. Everybody looks for a *set*: three cards that are all alike or all different in each of four features. Whoever sees one first takes it, and three new cards come from the deck ([Norvig](https://www.norvig.com/SET.html), [Taatgen et al., 2003](https://www.ai.rug.nl/~niels/publications/SetICCM.pdf)). Marsha Falco, who studied the genetics of animals, had the idea in 1974. The game came out in 1990 ([PlayMonster](https://playmonster.com/set-marsha-falco/)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

The dealer is a shuffle. Nobody looks at the cards before they lie on the table, and nothing promises that there is anything to find. Still, it nearly always works. This page asks why, and what happens to the promise while people play:

- **The deck has no bad card.** Each pair of cards is completed by exactly one third card, and each card belongs to 40 of the 1,080 sets ([Norvig](https://www.norvig.com/SET.html)).
- **At first 3.2% of the tables have no set, later 7%.** Both numbers are right. They belong to two ways of counting ([below](#which-number-belongs-to-what); [Settergren, 2020](https://github.com/RubeRad/SET/blob/c644b2b0fe62f4daaf798fe6929a797be4f62182/enumerate_deals.tex), [Warne, 2011](https://henrikwarne.com/2011/09/30/10-million-set-games-random-sets/)).
- **The table wears out, not the deck.** If the sets that players take go back into the deck, the share rises just the same ([below](#why-the-table-gets-poorer); this page's own model, after [Norvig](https://www.norvig.com/SET.html)).
- **A stop often brings the next one.** After a table without a set, the following table of twelve has none in 30% of the cases ([below](#one-stop-brings-the-next); this page's own model, after [Warne, 2011](https://henrikwarne.com/2011/09/30/10-million-set-games-random-sets/)).
- **It matters which set is taken.** Depending on the players' habit, between 3.3% and 11% of all tables have no set ([below](#which-set-is-taken); this page's own model, after [Warne, 2011](https://henrikwarne.com/2011/09/30/set-probabilities-revisited/) and [Faulk, 2022](https://mitchellmfaulk.wordpress.com/2022/09/15/clearing-the-table-in-the-game-set-part-3/)).
- **No shuffle was hopeless.** Players who take any set clear all 81 cards in 1.2% of the games. Somebody who knew the order could have cleared each of 500,000 decks that we tried ([below](#can-every-deck-be-cleared); this page's own count, after [Faulk, 2022](https://mitchellmfaulk.wordpress.com/2022/09/09/clearing-the-table-in-the-game-set/)).
- **Twelve cards with exactly six sets**, the form of the daily puzzle, are one deal in 43. A program can simply wait for one ([below](#six-sets-in-twelve-cards); [Settergren, 2020](https://github.com/RubeRad/SET/blob/c644b2b0fe62f4daaf798fe6929a797be4f62182/enumerate_deals.tex)).
- **The same boards in words took more than twice as long** as in pictures ([below](#what-makes-a-set-hard-to-see); [Nyamsuren and Taatgen, 2013](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0080550)).

**Terms.** The *table* is the open cards. A *stop* is a table without a set, so that three more cards are needed. A *feature* is number, shape, colour or shading, and each has three values. The *level* of a set is the number of features in which its cards differ, from 1 to 4.

**A note on evidence.** The makers' own website couldn't be read for this page, because its certificate had expired. So we have the makers' story of the game, but not their words on the puzzles. The rules are told by people who studied the game. Most numbers come from people who counted or simulated it (Analysis), and from five studies with players. Numbers marked as this page's *own* are explained [at the end](#how-our-counts-were-made). No card design and no published puzzle is shown.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Marsha Falco, idea 1974, released 1990. Now sold by PlayMonster (Developer) | [PlayMonster](https://playmonster.com/set-marsha-falco/) |
| Generates | Tables of twelve cards, one after another ([puzzles](../../specific/puzzles/README.md); game scenarios in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers)) | [Norvig](https://www.norvig.com/SET.html) |
| When | Three cards at a time, while people play (Analysis) | [Norvig](https://www.norvig.com/SET.html) |
| Seed | None at a real table. A fan's daily puzzle makes its seed from the year and the day (Developer of that program) | [daily_set, game_board.rs](https://github.com/kfc35/daily_set/blob/1a5e1d1c9dd2f927f1ee402e9aeab2b4f65b43bf/src/state/game_board.rs) |
| Approach | A draw without replacement and without any test. A rule of play deals with bad tables ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes)) (Analysis) | [Norvig](https://www.norvig.com/SET.html), [Khesin and Khovanova, 2025](https://arxiv.org/abs/2507.11235) |
| Size | 81 cards, about 7 × 10¹³ first tables (Analysis) | [Settergren, 2020](https://github.com/RubeRad/SET/blob/c644b2b0fe62f4daaf798fe6929a797be4f62182/enumerate_deals.tex) |

## Adopted references

- `6` [The Odds of Finding a SET in The Card Game SET](https://www.norvig.com/SET.html) (Peter Norvig, undated; Analysis): two pages that notice the gap between the printed odds and real games, and look for the reason. **Start here.**
- `6` [SET Probabilities Revisited](https://henrikwarne.com/2011/09/30/set-probabilities-revisited/) (Henrik Warne, 2011, with comments up to 2025; Analysis): ten million games for each of three habits, round by round.
- `6` [Clearing the table in the game SET, part 1](https://mitchellmfaulk.wordpress.com/2022/09/09/clearing-the-table-in-the-game-set/) (Mitchell Faulk, 2022, four posts; Analysis): what careful and greedy players do to the rest of the deck.
- `6` [Complete Enumeration of the Game SET for up to 12 Cards](https://github.com/RubeRad/SET/blob/c644b2b0fe62f4daaf798fe6929a797be4f62182/enumerate_deals.tex) (Reuben Settergren, draft of a paper, in a repository last changed in December 2020; Analysis): every deal of up to twelve cards, by its number of sets.
- `6` [SET! From Groups to Games](https://arxiv.org/abs/2507.11235) (Andrey Boris Khesin and Tanya Khovanova, 2025; Analysis): other decks, and what makes one of them a good game.
- `6` [How many cards should you lay out in a game of EvenQuads?](https://arxiv.org/abs/2212.05353) (Julia Crager, Felicia Flores, Timothy Goldberg, Lauren Rose, Daniel Rose-Levine, Darrion Thornburgh and Raphael Walker, 2022, revised 2025; Analysis, and Developer, because Rose introduced the game): the same question for a deck of 64 cards, answered exactly.
- `6` [Set as an Instance of a Real-world Visual-cognitive Task](https://www.ai.rug.nl/~niels/publications/11-1183R2.pdf) (Enkhbold Nyamsuren and Niels Taatgen, manuscript of a paper in Cognitive Science, 2012; Analysis): where players look, and which sets take them long.
- `6` [The Effect of Visual Representation Style in Problem-Solving](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0080550) (Enkhbold Nyamsuren and Niels Taatgen, PLOS ONE, 2013; Analysis): the same boards as pictures and as words.
- `5` [How to Construct a Believable Opponent using Cognitive Modeling in the Game of Set](https://www.ai.rug.nl/~niels/publications/SetICCM.pdf) (Niels Taatgen, Marcia van Oploo, Jos Braaksma and Jelle Niemantsverdriet, 2003; Analysis): the first times by level, and a computer player that misses what people miss.
- `5` [SETSET-ALL](https://www-cs-faculty.stanford.edu/~knuth/programs/setset-all.w) (Donald Knuth, March 2001, program with comments; Analysis): counts all groups of cards without a set, up to the largest.
- `5` [daily_set, game_board.rs](https://github.com/kfc35/daily_set/blob/1a5e1d1c9dd2f927f1ee402e9aeab2b4f65b43bf/src/state/game_board.rs) (Kevin Chen, 2026; Developer): how one daily puzzle with six sets is built, in commented code.

## How it works: from the deck to the last card

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **The deck.** Four features with three values each make 3 × 3 × 3 × 3 = 81 cards. Every combination is there once | All combinations of a few parts | Analysis | [Khesin and Khovanova, 2025](https://arxiv.org/abs/2507.11235) |
| 2 | **Shuffle, and lay twelve cards open** | [A draw without replacement](../../general/randomness.md#shares) | Analysis | [Norvig](https://www.norvig.com/SET.html) |
| 3 | **Everybody searches at once.** Three cards are a set if in each feature they are all alike or all different | One puzzle for the whole table | Analysis | [Taatgen et al., 2003](https://www.ai.rug.nl/~niels/publications/SetICCM.pdf) |
| 4 | **Take the set, and lay three new cards.** The nine others stay | Each puzzle begins as the last one ended | Analysis | [Norvig](https://www.norvig.com/SET.html) |
| 5 | **If there is no set, add three cards.** All players have to agree that there is none | A repair by a rule of play, not by the dealer | Analysis | [Faulk, 2022](https://mitchellmfaulk.wordpress.com/2022/09/09/clearing-the-table-in-the-game-set/) |
| 6 | **After a set from fifteen, add nothing** until only twelve are left | The table goes back to its size | Analysis | [Faulk, 2022](https://mitchellmfaulk.wordpress.com/2022/09/09/clearing-the-table-in-the-game-set/) |
| 7 | **If fifteen don't do, go on to eighteen.** Among 21 cards there is always a set | A repair with a proved end | Analysis | [Settergren, 2020](https://github.com/RubeRad/SET/blob/c644b2b0fe62f4daaf798fe6929a797be4f62182/enumerate_deals.tex), [Warne, 2011](https://henrikwarne.com/2011/09/30/set-probabilities-revisited/) |
| 8 | **When the deck is empty, go on without new cards.** The game ends when the rest holds no set. Usually 6 or 9 cards are left | The end comes by itself | Analysis | [Faulk, 2022](https://mitchellmfaulk.wordpress.com/2022/09/09/clearing-the-table-in-the-game-set/), [comment by Dostalík, 2025](https://henrikwarne.com/2011/09/30/set-probabilities-revisited/) |

Chance decides only the order of the deck. All players see the same table, so nobody is dealt a worse one. That is also true of [Ricochet Robots](../ricochet-robots/README.md), which has the same kind of round: one puzzle, everybody at once, and a rule for when it goes wrong.

## What the deck guarantees

Take any two cards. Where they agree in a feature, the third card must agree, too. Where they differ, it must have the third value. So exactly one card completes them ([Settergren, 2020](https://github.com/RubeRad/SET/blob/c644b2b0fe62f4daaf798fe6929a797be4f62182/enumerate_deals.tex)). From this follows the rest:

- **There are 1,080 sets**, and every card is in 40 of them. Norvig looked for "good" and "poor" cards and found that there is no such thing ([Norvig](https://www.norvig.com/SET.html)). Khesin and Khovanova count it among the virtues of a deck that its cards are equivalent ([section 5](https://arxiv.org/abs/2507.11235)).
- **The four levels don't come equally often.** One feature differs in 108 sets, two in 324, three in 432, all four in 216. That is 10%, 30%, 40% and 20% (this page's own sum, after [Khesin and Khovanova, 2025](https://arxiv.org/abs/2507.11235)).
- **Twelve cards hold 2.8 sets on average**, because each of their 220 groups of three is a set with a chance of 1 in 79 (this page's own sum, after [Warne, 2011](https://henrikwarne.com/2011/09/30/set-probabilities-revisited/)).
- **Twenty cards can lie without a set, 21 can't.** This was proved in 1971, before the game existed ([Knuth, 2001](https://www-cs-faculty.stanford.edu/~knuth/programs/setset-all.w), [Settergren, 2020](https://github.com/RubeRad/SET/blob/c644b2b0fe62f4daaf798fe6929a797be4f62182/enumerate_deals.tex)).
- **Twelve cards can hold up to 14 sets** ([Stevens et al., 2025](https://arxiv.org/abs/2501.12565)). Such a table is one in 23 million ([Settergren, 2020](https://github.com/RubeRad/SET/blob/c644b2b0fe62f4daaf798fe6929a797be4f62182/enumerate_deals.tex)).

No source that we could read says that this was the plan. The makers tell it as a discovery: Falco drew symbols on file cards to keep track of animals and their traits, and saw "the fun in finding different combinations" ([PlayMonster](https://playmonster.com/set-marsha-falco/)).

Here is the first table, exactly. Settergren went through all 70.7 trillion deals of twelve cards. It took 90 hours on a graphics card ([paper, 2020](https://github.com/RubeRad/SET/blob/c644b2b0fe62f4daaf798fe6929a797be4f62182/enumerate_deals.tex)). We got the same 15 numbers in two seconds. The deck has so many symmetries that most deals needn't be looked at. [Knuth's program of 2001](https://www-cs-faculty.stanford.edu/~knuth/programs/setset-all.w) uses them in the same way.

| Sets among twelve cards | Share of first tables | Source |
| --- | --- | --- |
| 0 | 3.2% | [Settergren, 2020](https://github.com/RubeRad/SET/blob/c644b2b0fe62f4daaf798fe6929a797be4f62182/enumerate_deals.tex), [Knuth, 2001](https://www-cs-faculty.stanford.edu/~knuth/programs/setset-all.w), and this page's own count |
| 1 | 14.5% | [Settergren, 2020](https://github.com/RubeRad/SET/blob/c644b2b0fe62f4daaf798fe6929a797be4f62182/enumerate_deals.tex), and this page's own count |
| 2 | 26.1% | [Settergren, 2020](https://github.com/RubeRad/SET/blob/c644b2b0fe62f4daaf798fe6929a797be4f62182/enumerate_deals.tex), and this page's own count |
| 3 | 27.3% | [Settergren, 2020](https://github.com/RubeRad/SET/blob/c644b2b0fe62f4daaf798fe6929a797be4f62182/enumerate_deals.tex), and this page's own count |
| 4 | 18.0% | [Settergren, 2020](https://github.com/RubeRad/SET/blob/c644b2b0fe62f4daaf798fe6929a797be4f62182/enumerate_deals.tex), and this page's own count |
| 5 | 8.0% | [Settergren, 2020](https://github.com/RubeRad/SET/blob/c644b2b0fe62f4daaf798fe6929a797be4f62182/enumerate_deals.tex), and this page's own count |
| 6 | 2.3% | [Settergren, 2020](https://github.com/RubeRad/SET/blob/c644b2b0fe62f4daaf798fe6929a797be4f62182/enumerate_deals.tex), and this page's own count |
| 7 to 14 | 0.5% | [Settergren, 2020](https://github.com/RubeRad/SET/blob/c644b2b0fe62f4daaf798fe6929a797be4f62182/enumerate_deals.tex), and this page's own count |

## Which number belongs to what

The booklet in the box gives odds of 33:1 that twelve cards hold a set, and 2500:1 for fifteen. Two people played, got stuck much more often than that, and wrote a program to find out why ([Norvig](https://www.norvig.com/SET.html), [Ching, 2021](https://mching.github.io/2021/09/07/set-simulation/)). The numbers in circulation look like a quarrel. They aren't one:

| Published number | What was counted | Our check | Source |
| --- | --- | --- | --- |
| 33:1 for 12 cards, 2500:1 for 15 | Fresh cards from a full deck, as Norvig supposes | 30.0:1 and 2,741:1, exactly | booklet, quoted by [Norvig](https://www.norvig.com/SET.html) and [Ching, 2021](https://mching.github.io/2021/09/07/set-simulation/) |
| 3.23% without a set | All first tables | The same | [Settergren, 2020](https://github.com/RubeRad/SET/blob/c644b2b0fe62f4daaf798fe6929a797be4f62182/enumerate_deals.tex) |
| 29:1 and 2631:1 | 100,000 fresh deals each | 30.0:1 and 2,741:1, exactly | [Norvig](https://www.norvig.com/SET.html) |
| 8:1 | Twelve cards whose first nine hold no set | 8.2:1, exactly | [Norvig](https://www.norvig.com/SET.html) |
| 15:1 | Tables of twelve in whole games. The program always takes the first set it finds | 14.8:1 | [Norvig](https://www.norvig.com/SET.html) |
| 30:1 at first, 14:1 from about the fourth round, then slowly to 13:1 | Tables of twelve by the number of cards left, a random set taken | 30:1, 14.3:1, 13.2:1 | [Warne, 2011](https://henrikwarne.com/2011/09/30/10-million-set-games-random-sets/) |
| "about 7%" | Twelve cards "during a game" | 6.7% over whole games, 7.0% late in the game | [An, 2023](https://www.mit.edu/~anser/files/set.pdf) |
| 88:1 to 90:1 for 15 cards | Fifteen cards after a stop | 87.6:1, exactly, for fresh cards whose first twelve hold no set | [Warne, 2011](https://henrikwarne.com/2011/09/30/set-probabilities-revisited/) |
| 31% of the games | Games without any stop | 31.4% | [Warne, 2011](https://henrikwarne.com/2011/09/30/10-million-set-games-random-sets/) |

The two rows for fifteen cards show the point best. Fifteen fresh cards nearly always hold a set. But nobody ever looks at fifteen fresh cards. One looks at fifteen because twelve had none, and then the odds are thirty times worse.

With random sets taken, our model gives 1.54 stops in each game. A real table probably has a few more. People may overlook a set and agree that there is none, as a reader of Warne's page remarked in 2011 ([comment by Lars](https://henrikwarne.com/2011/09/30/set-probabilities-revisited/)). We found nobody who measured it.

## Why the table gets poorer

Norvig named two suspects. Either players take the good cards and leave the poor ones, or the act of taking is to blame. After a set is gone, nine old cards are left, and only three new ones can help. A third test showed that tables whose first nine cards hold no set are worse, and Norvig took this as evidence for the second suspect ([Norvig](https://www.norvig.com/SET.html)). One question stayed open. Why does the share change so steeply in the first rounds and then hardly at all? Warne asked it in 2012 and would "love to hear theories or explanations" ([comments](https://henrikwarne.com/2011/09/30/10-million-set-games-random-sets/)).

A model can take the suspects apart. In each row only one thing is changed. All players take a random set:

| What happens after each set | First table | Second | Fourth | With 42 cards left | With 3 left | Source |
| --- | --- | --- | --- | --- | --- | --- |
| **The real game** | 3.2% without a set | 5.3% | 6.6% | 6.9% | 7.0% | this page's own model, after [Warne, 2011](https://henrikwarne.com/2011/09/30/10-million-set-games-random-sets/) |
| **Only the table wears.** The set goes back, and the deck is shuffled | 3.2% | 5.4% | 7.1% | 7.5%, in any later round | never comes | this page's own model, after [Norvig](https://www.norvig.com/SET.html) |
| **Only the deck wears.** The nine cards that stay go back into the deck, too, and twelve are dealt anew | 3.2% | 3.2% | 3.3% | 3.3% | 4.7% | this page's own model, after [Norvig](https://www.norvig.com/SET.html) |
| **Neither.** Three random cards are replaced, set or no set | 3.2% | 3.2% | 3.2% | 3.2% | 3.2% | this page's own test of the model, after [Norvig](https://www.norvig.com/SET.html) |

So Norvig was right. The old cards on the table make the whole rise. The deck stays as good as new until its last few cards. It even helps a little that the sets leave it. When the nine cards that stay hold no set, 44 of 100 cards in the deck would complete one of their pairs, but only 26 of 100 that have just been taken. If the taken cards go back, they get in the way.

The old cards do it in two ways, and each makes about half of the rise. Nine of them stay after every set, and twelve stay after a stop. If a stop brought twelve new cards, 5.0% of the second to the 23rd tables would have no set, and not 6.8% (this page's own model, after [Warne, 2011](https://henrikwarne.com/2011/09/30/10-million-set-games-random-sets/)).

The demo plays this with seed packets on a gardener's bench. You can switch the two suspects one at a time, and see what a stop leaves behind.

<div class="demo" data-demo="the-bench-that-wears-out" data-step="7" data-steps="5-8" markdown>

[Interactive demo: The bench that wears out, steps 5 to 8](../../demos/the-bench-that-wears-out.html#step=7&steps=5-8)

</div>

It can be seen on the nine cards that stay. Nine fresh cards hold no set in 29.7% of all cases ([Knuth, 2001](https://www-cs-faculty.stanford.edu/~knuth/programs/setset-all.w), and our count). The nine that are left after the first set hold none in 42%, and from about the fifth round in 50% (this page's own model, after [Warne, 2011](https://henrikwarne.com/2011/09/30/10-million-set-games-random-sets/)). Each round takes a set away and leaves what didn't fit. After a few rounds the old cards can't get any poorer, because three new ones mix in each time. This is our reading of the steep start and the long level part.

One small thing is left. When the last three cards are dealt, the share jumps from 7.0% to 7.4%, in [Warne's table](https://henrikwarne.com/2011/09/30/10-million-set-games-random-sets/) as in ours. Number the values of each feature 0, 1 and 2. Then every set adds up to nothing, counted in threes, and so does the whole deck. So the last cards must add up to nothing, too. Among fresh tables of this kind 3.4% have no set, not 3.2%, and the ratio is the same (this page's own count, after [Khesin and Khovanova, 2025](https://arxiv.org/abs/2507.11235)). It is also the reason why a game never ends with three cards on the table ([comment by Dostalík, 2025](https://henrikwarne.com/2011/09/30/set-probabilities-revisited/)).

### One stop brings the next

The rule for a stop adds three cards and doesn't touch the twelve that failed. Once a set is found among the fifteen, twelve cards are left, and by the rule nothing new comes. Most of them have just been searched:

| A table of twelve that comes | Share of all such tables | Without a set | Source |
| --- | --- | --- | --- |
| after a set from twelve cards: nine old ones, three new | 93% | 5.2% | this page's own model, after [Warne, 2011](https://henrikwarne.com/2011/09/30/10-million-set-games-random-sets/) |
| after a set from fifteen: nothing new. At least ten of the twelve lay there at the stop | 7% | **30%** | this page's own model, after [Warne, 2011](https://henrikwarne.com/2011/09/30/10-million-set-games-random-sets/) |

These few tables make 29% of all tables without a set. The printed odds, and every average, hide this. At the table it may look like a run of bad luck. A house rule helps: if the table stays at fifteen after the first stop, there are 0.7 stops in a game instead of 1.5 ([below](#what-a-dealer-who-looks-can-do)).

## Which set is taken

With 2.4 sets on the table on average, players have a choice, though in a race they hardly know it. Warne let three programs play. One takes the first set that it finds, one a random set, one the most alike. The first had slightly better odds, and Warne couldn't say why. A reader proposed to shuffle the table before the search, and Warne expected the same result as from a random choice ([comments, 2012](https://henrikwarne.com/2011/09/30/10-million-set-games-random-sets/)). It isn't the same:

| Habit | Tables of twelve without a set | Stops in a game | Games that end with no card left | Source |
| --- | --- | --- | --- | --- |
| A random one of the sets | 6.7% | 1.54 | 1.2% | this page's own model; [Warne](https://henrikwarne.com/2011/09/30/10-million-set-games-random-sets/) has 1.2%, too |
| The first one seen, going through a shuffled table | 6.4% | 1.47 | 1.5% | this page's own model; [Warne](https://henrikwarne.com/2011/09/30/10-million-set-games-first-found-set/) has 1.5% for a fixed order |
| The most alike | 6.7% | 1.55 | 1.2% | this page's own model, after [Warne, 2011](https://henrikwarne.com/2011/09/30/set-probabilities-revisited/) |
| The one that shares cards with the fewest other sets | **4.5%** | 1.03 | 3.0% | this page's own model, after [Faulk, 2022](https://mitchellmfaulk.wordpress.com/2022/09/09/clearing-the-table-in-the-game-set/) |
| Leave the most sets among the nine that stay, and then the most cards in the deck that complete a pair | **3.3%** | 0.79 | 3.8% | this page's own model, after [Faulk, 2022](https://mitchellmfaulk.wordpress.com/2022/09/09/clearing-the-table-in-the-game-set/) |
| The one that shares cards with the most | **11.1%** | 2.57 | 0.2% | this page's own model, after [Faulk, 2022](https://mitchellmfaulk.wordpress.com/2022/09/09/clearing-the-table-in-the-game-set/) |
| Careful: leave as many possible sets as you can | 4.5% | 1.09 | 13.5% | this page's own model; [Faulk](https://mitchellmfaulk.wordpress.com/2022/09/09/clearing-the-table-in-the-game-set/) has 13.5% |
| Greedy: leave as few as you can | 9.3% | 2.04 | 0.17% | this page's own model; [Faulk](https://mitchellmfaulk.wordpress.com/2022/09/15/clearing-the-table-in-the-game-set-part-3/) has 0.17% |

**Why "first seen" isn't "random".** Say there are three sets. Two of them share a card, the third stands alone. A random choice takes the lonely one in 1 case of 3. But the three sets cover eight cards, and three of these belong to the lonely one. So somebody who goes from card to card meets it first in 3 cases of 8. It breaks no other set when it goes, and more is left on the table. This explains the small gap that Warne saw. It also shows that "random" has to be spelled out in a model.

**Choice works in two places.** The first is the table. A set that overlaps others takes their cards along. The second is the deck. Faulk counted the sets that are still possible with all cards not yet taken. After one set there are always 962, after two always 853. From the third on it depends on which ones were taken ([Faulk, 2022](https://mitchellmfaulk.wordpress.com/2022/09/09/clearing-the-table-in-the-game-set/)). There is a simple reason. If *d* cards are gone, 1,080 − 40*d* + *d*(*d* − 1)/2 − *s* sets remain, and only *s* is open. It is the number of sets that the taken cards form among themselves (this page's own formula, tested on random groups of cards, after [Norvig](https://www.norvig.com/SET.html)). So Norvig and Faulk are both right. No card is better than another. But the more sets the taken cards could form among themselves, the fewer are left for the rest of the game.

A careful player gets better tables as the game goes on. By the last one only 0.3% are without a set. With a greedy one it is 23% (this page's own model; [Faulk, 2022](https://mitchellmfaulk.wordpress.com/2022/09/12/revisiting-set-probabilities-revisited/) gives "nearly 300:1" for the careful one).

**Real players aren't in this table.** We found no record of the sets that people take in real games. The studies say that alike cards are found first ([below](#what-makes-a-set-hard-to-see)). In our model this habit doesn't change how many tables have a set. It changes which sets lie about. Call a table hard if it has no set, or only sets of level 3 and 4. That holds for 30% of the first tables. In the middle of a game it is 37% with random players, and 43% if they always take the most alike (this page's own model, after [Warne, 2011](https://henrikwarne.com/2011/09/30/set-probabilities-revisited/)). The easy ones are gone, and the hard ones stay.

## Can every deck be cleared?

Faulk found it "somewhat unsatisfying" to end a game with cards on the table ([part 1](https://mitchellmfaulk.wordpress.com/2022/09/09/clearing-the-table-in-the-game-set/)), and asked how far one can get by care, without knowing the deck. The best method, which looks one step further than "careful" above, cleared the table in about 18% of 15,000 games ([Faulk, 2022](https://mitchellmfaulk.wordpress.com/2022/09/14/clearing-the-table-in-the-game-set-part-2/)).

What is the most that is possible? We let a program see the whole deck and search for a way to take all 27 sets, by the rules above. It found one for each of 500,000 shuffled decks, mostly after a few hundred positions. So if there are hopeless shuffles, they are rarer than about 1 in 170,000 (this page's own count, after [Faulk, 2022](https://mitchellmfaulk.wordpress.com/2022/09/09/clearing-the-table-in-the-game-set/)). The cards that are left at the end are a result of play, not of the deal. In this SET is like [FreeCell](../freecell/README.md), where nearly every deal can be won, too.

One site offers a "Daily Deal", in which everybody gets the same deck and clears it against the clock ([setdaily.app](https://setdaily.app/)). It doesn't say whether the decks are tested. By our count that wouldn't be necessary.

## Six sets in twelve cards

The daily puzzle is the other way to play: twelve cards that hold exactly six sets, and one person who finds them all. Nothing is replaced. Several sites offer it in this form ([setdaily.app](https://setdaily.app/), [setpuzzledaily.com](https://setpuzzledaily.com/)). How the makers choose theirs, we can't say. None of the sources that we could read tells it.

**How rare is it?** Of all deals of twelve cards, 2.33% hold exactly six sets, one in 43 ([Settergren, 2020](https://github.com/RubeRad/SET/blob/c644b2b0fe62f4daaf798fe6929a797be4f62182/enumerate_deals.tex), and our count). That is 1.6 trillion deals. If the names of the features and values are swapped, a puzzle only looks new. Even so there are at least 53 million different ones, enough for 145,000 years (this page's own sum, after [Knuth, 2001](https://www-cs-faculty.stanford.edu/~knuth/programs/setset-all.w)).

**Two ways to make one:**

| Way | Deals per puzzle | Sets of level 1, 2, 3, 4 | Puzzles in which every card is used | Source |
| --- | --- | --- | --- | --- |
| Deal twelve cards until there are six sets | 43 | 10%, 30%, 40%, 20%, as in the deck | 19% | this page's own count, after [Settergren, 2020](https://github.com/RubeRad/SET/blob/c644b2b0fe62f4daaf798fe6929a797be4f62182/enumerate_deals.tex) |
| Build it up. Six random cards come first. Then each new one either completes a set or is chosen to complete none, until there are six | 1 | 10%, 30%, 40%, 20% | 23% | this page's own model, after [daily_set](https://github.com/kfc35/daily_set/blob/1a5e1d1c9dd2f927f1ee402e9aeab2b4f65b43bf/src/state/game_board.rs) |
| The same, with the levels drawn by weights, as in Kevin Chen's program | 1 | 14%, 5%, 36%, 45% | 27% | this page's own model of the steps in [daily_set](https://github.com/kfc35/daily_set/blob/1a5e1d1c9dd2f927f1ee402e9aeab2b4f65b43bf/src/state/game_board.rs) |

Chen's program is the one recipe that we found in the open. It makes the seed from the year and the day, so everybody's computer builds the same puzzle without asking a server ([`SEED-50`](../../general/randomness.md#SEED-50)). It draws the level of the next set by weights, "to ensure some degree of difficulty", as a comment says ([game_board.rs](https://github.com/kfc35/daily_set/blob/1a5e1d1c9dd2f927f1ee402e9aeab2b4f65b43bf/src/state/game_board.rs)). By our rebuilding of its steps, nearly half of the sets differ in all four features. In the deck it is one in five. This can't be had by waiting for six sets alone. But one could wait a little longer and ask for the mix as well.

For six sets and nothing more, waiting is the simpler way. It needs 43 deals, which a computer does in less time than one can notice, and every fitting deal is equally likely.

**Six isn't a degree of difficulty.** Among the puzzles with six sets, 0.5% have none of level 3 or 4, and in 3.4% all six are of this kind (this page's own count, after [Settergren, 2020](https://github.com/RubeRad/SET/blob/c644b2b0fe62f4daaf798fe6929a797be4f62182/enumerate_deals.tex)). The cards differ in use, too. In 19% of these puzzles every card belongs to a set, in 55% one card belongs to none, and in the rest two or three.

## What a dealer who looks can do

A program knows at once whether there is a set. *Set with Friends*, an open-source version for the web, shows three more cards in the same moment ([util.js, `splitDeck`](https://github.com/ekzhang/setwithfriends/blob/dcd104cca74b06e8ebc396876e8c7e0e97c5d805/src/util.js)). So nobody has to agree that there is none. A dealer could go further, and look before the cards lie on the table:

| Dealer | Stops in a game | What it costs | Source |
| --- | --- | --- | --- |
| Shuffled deck, official rule | 1.54 | nothing | this page's own model, after [Faulk, 2022](https://mitchellmfaulk.wordpress.com/2022/09/09/clearing-the-table-in-the-game-set/) |
| Shuffled deck, and the table stays at fifteen after the first stop | 0.70 | 3.6 sets on a table on average, not 2.6 | this page's own model, after [Faulk, 2022](https://mitchellmfaulk.wordpress.com/2022/09/09/clearing-the-table-in-the-game-set/) |
| Shuffled deck, fifteen cards from the start | 0.02 | 5.2 sets on a table | this page's own model, after [Norvig](https://www.norvig.com/SET.html) |
| Put the new cards back and draw again until there is a set | 0.0007 | about 1.07 draws for a table | this page's own model, after [Khesin and Khovanova, 2025](https://arxiv.org/abs/2507.11235) |
| Toss a coin at each table without a set, and draw again on heads. The first table stays as it is | 0.88 | 3.8% of the later tables have no set | this page's own model, after [Khesin and Khovanova, 2025](https://arxiv.org/abs/2507.11235) |
| Draw again until there are two or three sets | 0.01 | 1.8 draws for a table, 3 when six cards are left | this page's own model, after [Khesin and Khovanova, 2025](https://arxiv.org/abs/2507.11235) |
| Draw again until all sets are of level 3 or 4 | 0.02 | 2.9 draws in the middle of the game, 10 when nine cards are left | this page's own model, after [Nyamsuren and Taatgen, 2012](https://www.ai.rug.nl/~niels/publications/11-1183R2.pdf) |

Sets on a table are counted where there are any. The last draw is the limit of all these dealers. When three cards are left, nothing can be chosen, and 6 to 9% of the last tables have no set, much as before. The games don't get longer or shorter: with every dealer in the table 24.4 or 24.5 of 27 sets are taken.

**What gets lost.** With such a dealer, "there is none" is never the answer. Two sources treat it as a part of the game. The authors of the paper on EvenQuads, a similar game, leave the size of the table to the players. With ten cards there is always something to find. With eight "the challenge is either to find a quad or to show that none exists" ([Crager et al., section 1.2](https://arxiv.org/abs/2212.05353)). The game designer Frank Lantz describes evenings with a version that has a "NO SET button", with "the sweet chime of correctness or the harsh whinny of incorrectness" ([Lantz, 2025](https://franklantz.substack.com/p/why-i-love-set)). A stop can also give too much away. Khesin and Khovanova warn of adding only one card. Then the new set must contain this card, and it is "much easier to find" ([section 5](https://arxiv.org/abs/2507.11235)). EvenQuads has just this rule ([section 1.1](https://arxiv.org/abs/2212.05353)).

There is a way between. A dealer who mends only every second bad table keeps "there is none" as a possible answer, and the tables hardly get poorer. The demo compares ten ways, and says what each one takes away from the players.

<div class="demo" data-demo="the-bench-that-wears-out" data-step="10" data-steps="9-10" markdown>

[Interactive demo: The bench that wears out, steps 9 to 10](../../demos/the-bench-that-wears-out.html#step=10&steps=9-10)

</div>

## What makes a set hard to see

| Study | Who and what | Result | Source |
| --- | --- | --- | --- |
| Taatgen and others, 2003 | 8 students, 20 boards with one set each | The more features differ, the longer it takes. Beginners and experienced players are equally fast at level 1 and far apart at the higher ones | [paper](https://www.ai.rug.nl/~niels/publications/SetICCM.pdf) |
| Nyamsuren and Taatgen, 2012 | 14 people, 60 boards with one set each, eyes tracked | On average about 28, 41, 68 and 70 seconds for levels 1 to 4 (read from a chart). With one card of the set marked, less than half | [manuscript, figure 2](https://www.ai.rug.nl/~niels/publications/11-1183R2.pdf) |
| The same study, the eyes | the same | People look through cards that share a value. Within a feature it is mostly the most frequent value (85% of the trials), and colour is used twice as often as any other feature. Later they turn to cards that differ. Fast players turn sooner | [manuscript](https://www.ai.rug.nl/~niels/publications/11-1183R2.pdf) |
| Nyamsuren and Taatgen, 2013 | 18 people, 32 boards with one card marked, once as pictures and once as four words for each card | Words took more than twice as long. Each level added 4.5 seconds with pictures and 17.2 with words | [PLOS ONE](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0080550) |
| The same authors, on the largest group | 14 students, boards shown for 0.6 or 2 seconds | Asked for the most frequent value, people do best with colours, and there 0.6 seconds are as good as 2. Large groups are named more often than small ones | [paper](https://www.ai.rug.nl/~niels/publications/paper0567.pdf) |
| De Vries, 2009 | 31 people, 80 boards of six cards, shown for less and less time | Those with more experience spot more sets at a glance. Those who spot more move their eyes less | [thesis, section 6.2](https://liacs.leidenuniv.nl/assets/Masterscripties/2009-06TimodeVries.pdf) |

Three things follow for somebody who deals boards by program:

- **The level is a usable measure, up to 3.** In both studies with unmarked boards, sets of level 3 take much longer than those of level 1. Between 3 and 4 there is hardly a step. In 2003 level 4 was even a little faster ([Taatgen et al., 2003](https://www.ai.rug.nl/~niels/publications/SetICCM.pdf), [Nyamsuren and Taatgen, 2012](https://www.ai.rug.nl/~niels/publications/11-1183R2.pdf)).
- **The look decides as much as the logic.** A board in words is the same puzzle, and people use the same strategy. They just can't see alike cards from the corner of the eye any more ([Nyamsuren and Taatgen, 2013](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0080550)).
- **The studies aren't the game.** The boards behind these times hold exactly one set. In play this is one table in seven at first and one in five later (this page's own model, after [Warne, 2011](https://henrikwarne.com/2011/09/30/10-million-set-games-random-sets/)). Taatgen's group made its computer players faster than the people in the experiment, because "there is usually more than one Set on the table" ([paper](https://www.ai.rug.nl/~niels/publications/SetICCM.pdf)). We found no study that measures how the time falls with the number of sets.

## Other decks

What happens with more or fewer features, or with another rule? We played whole games with random sets taken. A stop adds three cards, in EvenQuads one:

| Deck | Open cards | First table without a set | In the middle of the game | Stops in a game | Most cards without a set | Source |
| --- | --- | --- | --- | --- | --- | --- |
| 3 features, 27 cards | 8 | 2.8% | 3.5% | 0.26 | 9 | this page's own count and model, after [Khesin and Khovanova, 2025](https://arxiv.org/abs/2507.11235) |
| 3 features, 27 cards | 12, as in the junior game of Set with Friends | never | never | 0 | 9 | this page's own count, after [game.ts](https://github.com/ekzhang/setwithfriends/blob/dcd104cca74b06e8ebc396876e8c7e0e97c5d805/functions/src/game.ts) |
| **4 features, 81 cards (SET)** | 12 | 3.2% | 6.9% | 1.5 | 20 | this page's own model; [Settergren, 2020](https://github.com/RubeRad/SET/blob/c644b2b0fe62f4daaf798fe6929a797be4f62182/enumerate_deals.tex) |
| 5 features, 243 cards | 18 | 2.3% | 12% | 10 | 45 | this page's own model; [Brilliant](https://brilliant.org/wiki/set-game/) for the 45 |
| 5 features, 243 cards | 21 | 0.2% | 1.4% | 1.1 | 45 | this page's own model; [Brilliant](https://brilliant.org/wiki/set-game/) for the 45 |
| EvenQuads, 64 cards, sets of four | 8 | 21.0% | 21.3% | 3.5 | 9 | this page's own model; [Crager et al.](https://arxiv.org/abs/2212.05353) for the first table |
| EvenQuads | 9 | 3.6% | 3.7% | 0.5 | 9 | this page's own model; [Crager et al.](https://arxiv.org/abs/2212.05353) for the first table |
| ProSet, 63 cards, sets of any size | 7 | never | never | 0 | 6 | [Khesin and Khovanova, 2025](https://arxiv.org/abs/2507.11235) |

A first table tells little about the game. A deck with five features and 18 open cards looks better than SET at first and is much worse to play. EvenQuads hardly changes at all before its last table, so there the paper's exact numbers hold for nearly the whole game. In SET they hold for the first table. We haven't found one cause for these differences.

Khesin and Khovanova name what else counts. The deck must be large enough to last and small enough to shuffle. Too many open cards overwhelm people, and too few lead to many stops. In a good game "we do not want to start with much more than a dozen cards", with "a reasonably high probability of finding a set" ([section 5](https://arxiv.org/abs/2507.11235)).

## What the sources don't say

No source that we could read says why there are twelve cards on the table, or how the odds in the booklet were worked out. We couldn't read the makers on how the official daily puzzle is chosen, and we don't know whether it has a mix of levels. We found no records of real games: which sets people take, how often they overlook one, how long they look before they agree that there is none. One study used some boards with several sets, but gives no times for them ([de Vries, 2009](https://liacs.leidenuniv.nl/assets/Masterscripties/2009-06TimodeVries.pdf)). And our models play with perfect eyes.

## Versions

| When | What changed | Source |
| --- | --- | --- |
| 1974 | Falco has the idea in Cambridge, England, and tries it out with family and friends over the years | [PlayMonster](https://playmonster.com/set-marsha-falco/) |
| 1990 | SET is released | [PlayMonster](https://playmonster.com/set-marsha-falco/) |
| Not dated | The booklet gives 33:1 and 2500:1 for twelve and fifteen cards. Norvig reports it to the makers and hopes for a correction | [Norvig](https://www.norvig.com/SET.html) |
| 2001 | Knuth counts all groups of cards without a set | [Knuth](https://www-cs-faculty.stanford.edu/~knuth/programs/setset-all.w) |
| 2020 | *Set with Friends*, with three more cards as soon as there is no set, and a junior game of 27 cards (code read in the version of February 2025) | [game.ts](https://github.com/ekzhang/setwithfriends/blob/dcd104cca74b06e8ebc396876e8c7e0e97c5d805/functions/src/game.ts), [util.js](https://github.com/ekzhang/setwithfriends/blob/dcd104cca74b06e8ebc396876e8c7e0e97c5d805/src/util.js) |
| By 2021 | Another player still finds 33:1 and 2500:1 in the instructions | [Ching, 2021](https://mching.github.io/2021/09/07/set-simulation/) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| If a plain shuffle is to make playable deals, put the care into the set of pieces. Make every piece as useful as any other, and let any two be completed by exactly one more | [`PUZZ-55`](../../specific/puzzles/README.md#PUZZ-55), [`TAX-44`](../../general/taxonomy.md#TAX-44), [`TAX-34`](../../general/taxonomy.md#TAX-34) | [Norvig](https://www.norvig.com/SET.html), [Crager et al.](https://arxiv.org/abs/2212.05353), [Khesin and Khovanova, 2025](https://arxiv.org/abs/2507.11235) |
| Measure in the states that play leaves behind. Later tables lacked a set twice as often as the first one, and five times as often with a larger deck | [`PUZZ-48`](../../specific/puzzles/README.md#PUZZ-48) | [Norvig](https://www.norvig.com/SET.html), [Warne, 2011](https://henrikwarne.com/2011/09/30/10-million-set-games-random-sets/) |
| When you measure with test players, give them several habits, and say exactly what "random" means | [`PUZZ-39`](../../specific/puzzles/README.md#PUZZ-39) | [Warne, 2011](https://henrikwarne.com/2011/09/30/set-probabilities-revisited/), [Faulk, 2022](https://mitchellmfaulk.wordpress.com/2022/09/15/clearing-the-table-in-the-game-set-part-3/) |
| Look at what comes after a repair. If it leaves the old pieces lying, the same trouble returns soon | [`PUZZ-48`](../../specific/puzzles/README.md#PUZZ-48) | [Warne, 2011](https://henrikwarne.com/2011/09/30/10-million-set-games-random-sets/), [Faulk, 2022](https://mitchellmfaulk.wordpress.com/2022/09/09/clearing-the-table-in-the-game-set/) |
| If you print a chance, say for which moment it holds. Players compare it with what they meet, and that is mostly the middle of the game | [`DESIGN-30`](../../specific/game-design/README.md#DESIGN-30) | [Norvig](https://www.norvig.com/SET.html), [Ching, 2021](https://mching.github.io/2021/09/07/set-simulation/) |
| If one deal in fifty fits, throw the others away. It is fair, and it takes a few lines | [`SEED-21`](../../general/randomness.md#SEED-21), [`TAX-4`](../../general/taxonomy.md#TAX-4) | [Settergren, 2020](https://github.com/RubeRad/SET/blob/c644b2b0fe62f4daaf798fe6929a797be4f62182/enumerate_deals.tex) |
| A fixed number of answers isn't a fixed difficulty. Count the kinds of answers as well | [`PUZZ-9`](../../specific/puzzles/README.md#PUZZ-9), [`PUZZ-30`](../../specific/puzzles/README.md#PUZZ-30) | [Taatgen et al., 2003](https://www.ai.rug.nl/~niels/publications/SetICCM.pdf), [Nyamsuren and Taatgen, 2012](https://www.ai.rug.nl/~niels/publications/11-1183R2.pdf) |
| Before a program makes sure that there is always an answer, decide whether "there is none" is a part of the game | [`PUZZ-56`](../../specific/puzzles/README.md#PUZZ-56) | [Crager et al.](https://arxiv.org/abs/2212.05353), [Lantz, 2025](https://franklantz.substack.com/p/why-i-love-set) |
| Give the features that a puzzle asks about a look that the eye can sort. The same boards in words took twice as long | [`PUZZ-57`](../../specific/puzzles/README.md#PUZZ-57) | [Nyamsuren and Taatgen, 2013](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0080550), [Khesin and Khovanova, 2025](https://arxiv.org/abs/2507.11235) |

## How our counts were made

- **All deals.** One program lists the deals of seven cards up to the symmetries of the deck. There are only 34 kinds. It adds the other cards in all possible ways and weighs each kind by its number of deals. The totals agree with Settergren's for up to twelve cards and with the published counts of groups without a set up to 20 cards ([Settergren, 2020](https://github.com/RubeRad/SET/blob/c644b2b0fe62f4daaf798fe6929a797be4f62182/enumerate_deals.tex), [Brilliant, after Knuth](https://brilliant.org/wiki/set-game/)). For 13 and 14 cards we counted all deals as well. The most sets are 16 and 19, as [Stevens and co-authors](https://arxiv.org/abs/2501.12565) suspected.
- **Whole games.** Five million games with random sets, one million for each other row, and 100,000 to 500,000 for dealers and other decks. The rules are those in the table of steps. After a set from fifteen cards nothing is added. The players see every set, always. The odds by round agree with [Warne's tables](https://henrikwarne.com/2011/09/30/10-million-set-games-random-sets/) within 0.1.
- **Habits.** "Shares cards with the fewest others" counts the other sets on the table that touch the set. "Careful" and "greedy" count the possible sets that vanish, as in Faulk's first method. Ties are broken at random. [Faulk](https://mitchellmfaulk.wordpress.com/2022/09/09/clearing-the-table-in-the-game-set/) takes the first.
- **Dealers.** The three new cards go back into the deck, the deck is shuffled, and three are drawn again, up to 1,000 times. The first twelve are drawn again as a whole. For five features only 60,000 and 40,000 games were played ([deck after Khesin and Khovanova](https://arxiv.org/abs/2507.11235)).
- **Clearing a deck.** A search that goes back when it is stuck, and tries the set first that costs the fewest possible sets. It would stop when nothing is left to try, or after five million positions. Neither happened ([rules after Faulk](https://mitchellmfaulk.wordpress.com/2022/09/09/clearing-the-table-in-the-game-set/)).
- **The puzzle that is built up** follows the comments and the order of steps in [daily_set](https://github.com/kfc35/daily_set/blob/1a5e1d1c9dd2f927f1ee402e9aeab2b4f65b43bf/src/state/game_board.rs). It was written anew. The rare cases in which our version ran into a dead end were dropped, 1 in 5,000.
- **A second set of programs**, written apart in another language and with cards as rows of four digits, repeated the tables on this page with fewer games. All numbers agree within chance. The complete counts were checked against [Settergren's](https://github.com/RubeRad/SET/blob/c644b2b0fe62f4daaf798fe6929a797be4f62182/enumerate_deals.tex) instead, and the clearing of decks was repeated for 300 of them.

## Open-source implementations

- `5` [Set with Friends](https://github.com/ekzhang/setwithfriends/blob/dcd104cca74b06e8ebc396876e8c7e0e97c5d805/functions/src/game.ts) (Eric Zhang and Cynthia Du, 2020, MIT licence): the game for the web, with three variants.
- `4` [SET Game Simulator+](https://github.com/mitchellfaulk/set-card-game/blob/294a815ddadaad0af25b87d77bbfd9e16a9ba51f/README.md) (Mitchell Faulk, 2022, no licence given): plays whole games with five habits and any number of features.

## Tutorials and further reading

- `5` [Why I Love SET](https://franklantz.substack.com/p/why-i-love-set) (Frank Lantz, 2025): a designer on a game that consists of one act of seeing.
- `4` [How to Get Good at SET](https://www.mit.edu/~anser/files/set.pdf) (Serena An, slides, 2023): tips for players, with exercises.
