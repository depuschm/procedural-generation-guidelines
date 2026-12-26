# Spilled Mushrooms: play first, set the goal afterwards

Spilled Mushrooms is a card puzzle for one player on the Playdate, a small handheld console by Panic. Mushrooms lie in three places, and the player has seven days to collect them all. Each day the deck shows two animals. One of them is sent to a place, where it gathers for a few days. The other goes to the bottom of the deck and comes back later ([Playdate Community Wiki](https://playdate-wiki.com/wiki/Spilled_Mushrooms), [Engadget, 2024](https://www.engadget.com/gaming/spilled-mushrooms-is-my-new-playdate-card-game-addiction-140006678.html)). John Weachock, who signs as scizzorz, designed and programmed it. It came out in Panic's own store on 24 September 2024 and won the prize for the best puzzle game in the console's community awards of that year ([Playdate store](https://play.date/games/spilled-mushrooms/), [Community awards 2024](https://play.date/games/community-awards-2024-puzzle/)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

Every puzzle is generated on the console, and every one can be solved. Many puzzle generators promise that by starting at the solved state and going backwards. That fails here, because a card can change what other cards do on earlier and later days. So the game turns the order round. It deals the cards, plays them at random for seven days, and only then decides how many mushrooms there were: exactly as many as were collected ([Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/)).

Three things make this worth a page. The trick is simple, and it can work wherever pieces act on each other and any result can serve as a goal. The raw results are mostly dull, and the maker says what he did about it, with numbers. And he tells how the generator changed the game: two traits had to be rebuilt, because the generator couldn't see what they were for.

**Terms.** An animal card is a *critter*, a place is an *area*, and a puzzle is a *delivery*. A critter has a number of baskets, which says how many mushrooms it takes in a day, a number of days that it stays, and up to two *traits*, rules of its own. An area can have a trait, too. A *move tree* is the maker's word for one complete way of playing the seven days. This page calls it a play.

**A note on evidence.** Nearly everything about the generator comes from one source, a post that Weachock wrote on 6 October 2024, twelve days after the release (Developer). It describes what he calls the final implementation. Two earlier posts tell about the prototype and its models, and release notes run up to March 2026. The rules of play also come from the players' wiki, a review and a film. No public code was found. *This page's own* marks sums and a small model with cards of its own, described [below](#a-small-model). It shows what the method does. It isn't the game.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | John Weachock (scizzorz), with others for music, sound and art. 24 September 2024, for Playdate only (Developer, Official data) | [Playdate store](https://play.date/games/spilled-mushrooms/), [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/) |
| Generates | Puzzles: which 3 areas and 8 critters, in which order the critters come, and how many mushrooms lie in each area ([puzzles](../../specific/puzzles/README.md); game scenarios in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers)) | [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/) |
| When | On the console, while cards are shuffled on the screen, for 1.6 seconds at a time (Developer) | [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/) |
| Seed | No source found mentions one. Since version 1.2.8 players share a puzzle by uploading it, and others download it (Developer) | [1.2.8 release notes, 2025](https://scizzorz.github.io/mushrooms.pd/posts/1-2-8/) |
| Approach | Built from a solution, then generate and test: random plays with two conditions, and the best of them kept ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes)) (Developer) | [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/) |
| Size | 40 critters and 20 areas in July 2025 (Wiki). Two later versions each added 8 critters and 4 areas (Developer) | [Playdate Community Wiki](https://playdate-wiki.com/wiki/Spilled_Mushrooms), [1.2.8 release notes, 2025](https://scizzorz.github.io/mushrooms.pd/posts/1-2-8/), [1.3.7 release notes, 2026](https://scizzorz.github.io/mushrooms.pd/posts/1-3-7/) |

## Adopted references

- `8` [Puzzle generation](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/) (John Weachock, dev log, 6 October 2024; Developer): the whole generator in one post, with its two conditions, its times, the cards that had to change, and what it does to difficulty and balance. **Start here.**
- `6` [Inspiration](https://scizzorz.github.io/mushrooms.pd/posts/inspiration/) (Weachock, dev log, 10 May 2024; Developer): the games behind the game, and why every deal should be solvable and worth a second try.
- `5` [Concept](https://scizzorz.github.io/mushrooms.pd/posts/concept/) (Weachock, dev log, 3 May 2024; Developer): the four decisions at the start, and a prototype whose deals often couldn't be won.
- `4` [Spilled Mushrooms is my new Playdate card game addiction](https://www.engadget.com/gaming/spilled-mushrooms-is-my-new-playdate-card-game-addiction-140006678.html) (Cheyenne MacDonald, Engadget, 20 October 2024; Observed): the rules in plain words, and how the puzzles feel.
- `4` [Spilled Mushrooms](https://playdate-wiki.com/wiki/Spilled_Mushrooms) (Playdate Community Wiki, July 2025; Wiki, by players and with work by Weachock): the turn, the trophies, and which cards the daily puzzle draws from.
- `4` [Spilled Mushrooms](https://play.date/games/spilled-mushrooms/) (Playdate store; Official data): dates, credits, and the promise of at least one solution.
- `3` [1.2.8 Mythical Mushrooms release notes](https://scizzorz.github.io/mushrooms.pd/posts/1-2-8/) (Weachock, 8 August 2025; Developer): puzzles that players can upload and download.
- `3` [Spilled Mushrooms: Playdate gameplay and impressions](https://www.youtube.com/watch?v=p35FXHQj-hU) (Attack Slug, Destination Playdate, 9 October 2024, video, 9 minutes; Observed, read as machine-made captions): one puzzle played through, the hints, and puzzles that players put together themselves.

## How it works

The steps follow one puzzle in the generator of October 2024. The post doesn't say in every case where in the program a test is made, so steps 3 to 6 may overlap.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Shuffle and draw** 3 area cards and 8 critter cards | A random start | Developer | [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/) |
| 2 | **Fill the areas with far too many mushrooms.** Each starts with "an arbitrarily high number", so that none can run out | A goal left open | Developer | [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/) |
| 3 | **Play seven days at random.** On each day the program sends one of two critters to one of three areas, by the same rules as the player. Each area must get between one and three of the seven cards. Some plays are cut short because a move is invalid. The post doesn't say what makes it so | [Solution first](../../specific/puzzles/README.md#PUZZ-1), with a source that is made narrower ([`TAX-44`](../../general/taxonomy.md#TAX-44)) | Developer; the choice of six moves from the post on influences | [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/), [Inspiration, 2024](https://scizzorz.github.io/mushrooms.pd/posts/inspiration/) |
| 4 | **Count what was gathered in each area.** If one has fewer than 10, the play is no good | [Generate and test](../../general/taxonomy.md#how-a-generator-behaves-seven-axes) | Developer | [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/) |
| 5 | **Try again with the same cards** for as long as the animation of the shuffle lasts. It takes 48 frames, or 1.6 seconds. In each frame the program works through four days, so that at least 27 plays fit in | [A fixed number of tries](../../general/taxonomy.md#TAX-4) | Developer | [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/) |
| 6 | **Keep the play with the most mushrooms**, because high numbers "tend to result from satisfying combos" | [The best of several](../../general/search-based.md#SBS-12) | Developer | [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/) |
| 7 | **Or give the cards up.** If no play is good enough, the cards are thrown away, and new ones are drawn. Just under half of the shuffles succeed | [A way out of a bad draw](../../general/taxonomy.md#TAX-4) | Developer | [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/) |
| 8 | **Turn the harvest into the puzzle.** The number gathered in each area becomes the number that lies there at the start. The random play is now a solution | [The goal from the solution](../../specific/puzzles/README.md#PUZZ-1) | Developer | [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/) |
| 9 | **Keep the solution.** A player who has failed often enough can have it shown. One trophy is for following it exactly, others for doing better | The generator's answer as a hint and a yardstick | Developer; Wiki; Observed | [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/), [Playdate Community Wiki](https://playdate-wiki.com/wiki/Spilled_Mushrooms), [Destination Playdate, 2024](https://www.youtube.com/watch?v=p35FXHQj-hU) |

The sources leave some things open. They don't say how the random numbers are made, or whether the daily puzzle is the same for everybody. The wiki only tells that Monday's draws from the basic cards and Sunday's from almost all ([Playdate Community Wiki](https://playdate-wiki.com/wiki/Spilled_Mushrooms)). They don't say whether the cards of the later packs changed the generator, or how its two conditions were found, beyond a remark that several other tests were tried and "most of them had a tendency to make incredibly boring puzzles" ([Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/)).

## Why not backwards?

In the prototype every area simply began with 10. Many deals couldn't be won, and one never knew. "If I struggled to solve a puzzle, there was no way to know if it was because I was missing some key strategy, or if the puzzle just sucked" ([Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/), [Concept, 2024](https://scizzorz.github.io/mushrooms.pd/posts/concept/)). That spoils the wish to try the same deal again, which is something that the maker wanted very much ([Inspiration, 2024](https://scizzorz.github.io/mushrooms.pd/posts/inspiration/)).

Two other ways were ruled out first:

- **Search all plays.** With two critters and three areas to choose from on seven days there are 6⁷ = 279,936 plays, the "nearly 280k" of the post. The console was far too slow for that ([Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/)). At the speed given [below](#the-price-a-second-and-a-half), a full search would take 24 to 32 minutes, even if the days that many plays share were worked out only once (this page's sum).
- **Go backwards from the goal.** The post names mahjong solitaire, whose tiles can be dealt in reverse. That works if a move, taken back, leaves everything else as it was. Here it doesn't, because the cards "can alter the results of turns before or after" ([Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/)).

An example with cards of our own shows the trouble. A helper carries 2 stones a day for 3 days, so 6 in all. On the third day another helper arrives and lets everybody stay a day longer. Now the first has carried 8. Whoever builds the game from its end must know on the first day what came on the third. The way out is to play forwards and to count at the end. Weachock had the idea from his brother. He says that it can still be seen as going backwards: the critters don't collect the mushrooms, they spill them as they go ([Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/)).

The demo tries it with a week at the beach. Seven helpers come one after the other, and the visitor chooses a cove for each. Such a puzzle can be written from its end, but most of its numbers are wrong. Over 250 deals, all coves were right in only 20 of 100 weeks. In 61 the goal was too low, and in 20 it was too high somewhere, so that the planned week falls short. Counting anew after every step mends this, but the last count is the whole week played forwards (all counts are the demo's own).

<div class="demo" data-demo="spill-first-gather-afterwards" data-step="3" data-steps="2-4" markdown>

[Interactive demo: Spill first, gather afterwards, steps 2 to 4](../../demos/spill-first-gather-afterwards.html#step=3&steps=2-4)

</div>

## Most random plays are dull

A random play gives a puzzle that can be solved, but seldom a good one. Weachock's reason is that over half of all plays skip an area or send most of the critters to one, and that the others then hold hardly any mushrooms. Such puzzles are "incredibly obvious to solve" ([Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/)).

The first part can be counted without any cards. Of the 279,936 plays, 52.0% send four or more critters to one area. The 17.4% that leave out an area are all among them, since seven critters in two areas always make four in one. The rule of one to three for each area removes exactly these and leaves 134,400, the "about 134k" of the post (this page's count; the rule from [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/)).

### A small model

For the second part one needs cards. So we wrote a small game with the same skeleton and other contents. Helpers clear three fields of stones in seven days. A deal takes 8 of 16 helpers and 3 of 8 kinds of field. The rules for the turn, the seven days, the two conditions and the 27 tries are those of the post ([Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/)). The rest is ours, and it was written down once and not adjusted afterwards:

- **Helpers, as stones a day × days.** Most bring 4 to 6 stones alone, as the maker's critters are meant to, and three that need company bring 2 or 3. Without an effect: 1 × 5, 1 × 6, 2 × 3, 4 × 1, 5 × 1. With one: 1 × 4, each other helper in the field carries one more; 3 × 2, each other carries one less; 2 × 2, all who are already there stay a day longer; 2 × 2, when they leave, those who stay carry one more; 2 × 2, double on the first day; 2 × 4, nothing on the first day; 1 × 3, two more if exactly two are there; 1 × 3, one more when alone; 0 × 3, plus one for each helper in the field, itself included; two days with the load of whoever came last, or 1; 2 × 2, one more each time the card was put back (this page's own; the 4 to 6 from [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/)).
- **Fields.** Plain; one more on a helper's first day; one less for all; a day longer; a day shorter, but at least one; only the two who came first can work; loads below two don't count; one more for the first helper who comes (this page's own, for the areas with traits in [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/)).

For the first two columns the program went through every play of 8,000 random deals. For the last two it made 4,000 puzzles in each way and counted how many of the 279,936 plays win them. The *middle puzzle* is the median: half of the puzzles have more winning plays, and half have fewer. A second program, written apart from the first, agreed on all of 18,000 plays.

| How the goal is made | A field with no stones at all | A field with fewer than 5 | Plays that win, in the middle puzzle | Puzzles with only one | Source |
| --- | --- | --- | --- | --- | --- |
| From any random play | 24.6% | 63.5% | 4,203 | 2 of 4,000 | this page's own model, after [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/) |
| One to three helpers in each field | 6.1% | 45.0% | 5,760 | 0 of 4,000 | this page's own model, after [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/) |
| The same, and at least 10 in each: the first play that passes | none | none | 830 | 7 of 4,000 | this page's own model, after [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/) |
| The same, and the largest of 27 plays | none | none | 300 | 18 of 4,000 | this page's own model, after [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/) |

The model agrees with the post: without conditions, most puzzles have an almost empty field. It also shows what each trick is good for. The first one hardly makes a puzzle harder by itself, in the model at least. It doubles the share of plays that reach 10 everywhere, from 2.4% to 4.7%, so half as many tries are needed. The limit of 10 does most of the work, and taking the largest result cuts the winning plays by almost two thirds once more.

## The price: a second and a half

One play takes 30 to 40 thousandths of a second on the console, after "a moderate (but not extensive) amount" of tuning. "Usually" about 30 plays are enough. That would be one second. But some deals can't do it at all: an area with a hard trait may never give 10, whatever is played there. So the program gives such cards up ([Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/)).

The wait is hidden, and the hiding has three parts:

- **An animation of fixed length.** The critter cards slide over the screen as if they were being shuffled. The work gets the time that the animation lasts, and not the other way round ([Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/)).
- **Small portions.** A whole play in each frame made the cards stutter. With four days in a frame, a play takes 1.75 frames. Some of the time is wasted, and the cards slide smoothly ([Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/)).
- **The longest pause where nothing moves.** The program clears its memory only when all cards have left the screen. Weachock believes that the finished game does so a moment too early: the last card can still just be seen ([Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/)).

How long should the shuffle be? He tried several lengths and names the success of three:

| Shuffle | Plays that fit in | It succeeds | If all deals were equally easy | Average wait | Source |
| --- | --- | --- | --- | --- | --- |
| 16 frames, 0.53 s | 9 | just under 30% | 30% | about 1.8 s | lengths and success from [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/), the rest is this page's sum |
| 48 frames, 1.6 s (the game) | 27 | just under 50% | 66% | about 3.2 s | [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/), and this page's sum |
| 112 frames, 3.73 s | 64 | just over 60% | 92% | about 6.2 s | [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/), and this page's sum |

The fourth column starts from the first row and asks what more tries would bring if every deal had the same chance. The real numbers stay far below it. By this page's reading, the deals differ very much, and more tries help the bad ones little. Our model, whose cards weren't fitted to this, behaves in the same way: 26%, 42% and 53% for 9, 27 and 64 tries. The last column supposes that each failed shuffle is followed by another one.

By that sum the shortest shuffle would be the fastest way to a puzzle. Weachock had another reason for the longer one. More tries bring the cards closer together in how often they appear, which gives "a more balanced suite of puzzles". He calls 48 frames "the sweet spot" ([Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/)). In the model, too, the rarest kind of field came up at only 8% of its fair share with 9 tries, and at 22% with 64 (this page's own, after [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/)).

## Cards that the generator can't see

Playing forwards has a price in the design. While the generator plays, the goal isn't known. The areas hold an endless supply. So a card that asks how much is left gets a false answer. Two traits did just that ([Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/)):

- **Ambush** waited until it could take everything that was left. In the generator that moment never came. To it such a critter was "a dead card", and the puzzles were too easy, since six critters were enough for them ([Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/)).
- **Burrow** let the gopher move on when its area was empty. In the generator no area was ever empty. So the gopher stayed where it was, and the player could get more out of it than the generator had ([Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/)).

Both were rebuilt so that they work in the same way however many mushrooms are there. Now the gopher is in some of the hardest puzzles, and its maker writes: "I do not enjoy puzzles with a Gopher" ([Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/)).

Our model shows the size of the effect. In every deal we replaced one helper with another, who stays for three days and can take 6 stones on one of them. In one version this helper waits until 6 or fewer are left, in the other until the third day. With the first, 1,769 plays won the middle puzzle, and with the second 294. By this count the helper who watches the goal makes the puzzle about six times as easy. The generator also needed more deals for each puzzle, 4.5 instead of 2.3, because one card did nothing (this page's own model, 4,000 puzzles each, after [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/)).

The demo shows the opposite case as well. A helper who gathers only while plenty is left does well as long as the supply is endless, and stands idle later. Then about half of the puzzles can't be won at all. So the promise holds only if every card does the same with the goal lying there as with an endless supply. A simple test is to play one finished week twice, once in each way (the demo's own finding).

<div class="demo" data-demo="spill-first-gather-afterwards" data-step="7" data-steps="5-8" markdown>

[Interactive demo: Spill first, gather afterwards, steps 5 to 8](../../demos/spill-first-gather-afterwards.html#step=7&steps=5-8)

</div>

## One answer or many?

The game promises "at least one solution" ([Playdate store](https://play.date/games/spilled-mushrooms/)). The post names no step that looks for others. In our model there are nearly always others: 300 winning plays in the middle puzzle, and only 18 of 4,000 puzzles with a single one. That is still only about one play in a thousand (this page's own model, after [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/)).

For Weachock this freedom is no fault. The generator plays at random, so it makes mistakes, and a mistake leaves room for the player. If every day had to be played perfectly, the puzzles would be "exceedingly difficult". So the game gives trophies to those who beat its own solution, for example by finishing early or with a critter that collects nothing. He also expects that it's harder to gather exactly as many as the generator did ([Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/)). In the model, one in eight of the winning plays does so in the middle puzzle.

**Combinations.** The generator knows nothing about good pairs of cards. But since it keeps the largest harvest, it prefers plays in which cards help each other. It finds pairs that the designer never thought of, which leaves him with the question "how the #$@! am I supposed to collect 85 mushrooms in 7 turns?" It balances the cards as well. If a pair is too strong, the puzzle simply asks for more. Only weak cards remain a problem, because they turn up seldom and then lie unused ([Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/)).

**A bug as a solution.** The generator can't tell a rule from a fault. Early on, Weachock sat for more than an hour over one puzzle, gave up and looked at the answer. It used a fault in how two cards worked together, one that he hadn't known of ([Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/)).

**How hard is it?** He found "no reliable metrics". Fewer solutions or more mushrooms generally mean a harder puzzle, with plenty of exceptions. The best sign he knows is a gopher ([Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/)). In the model, too, more stones go with fewer winning plays, but only in part: the rank correlation is −0.54, where −1 would be perfect (this page's own). Players describe a wide range. The store says that most deliveries can be completed "with ease" ([Playdate store](https://play.date/games/spilled-mushrooms/)). The reviewer of Engadget was briefly stuck on the very first one, and writes of the puzzles: "Sometimes, they're pretty hard" ([Engadget, 2024](https://www.engadget.com/gaming/spilled-mushrooms-is-my-new-playdate-card-game-addiction-140006678.html)). The host of Destination Playdate needed 16 attempts and almost half an hour for one of them, because they "just knew" that it could be done ([Destination Playdate, 2024](https://www.youtube.com/watch?v=p35FXHQj-hU)). That is what the promise is for. In puzzles that players put together themselves, the promise doesn't hold, and there are no hints ([Destination Playdate, 2024](https://www.youtube.com/watch?v=p35FXHQj-hU)).

## Beside other puzzles on this site

| Game | What is fixed first | What is worked out from it | What that promises | Page |
| --- | --- | --- | --- | --- |
| Pegs, Boxoban | The end | The start, by moves in reverse | A solution | [Simon Tatham's puzzles](../simon-tathams-puzzles/README.md), [Boxoban](../boxoban/README.md) |
| KenKen | The full grid, which is the answer | The clues | A solution. That there is only one must be tested | [KenKen](../kenken/README.md) |
| Skiddy | A random start | Everything that can happen from there | What the test asks for, here that no position is lost | [Skiddy](../skiddy/README.md) |
| FreeCell | A random start | Nothing | Nothing. One of the 32,000 deals can't be won | [Microsoft FreeCell](../freecell/README.md) |
| Spilled Mushrooms | The start and the moves | The goal | A solution, and not that there is only one | [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/) |

The nearest relative on this site isn't a card game. [Infinite Alchemy](../infinite-alchemy/README.md) picks its daily goals from what stored recipes can make, so its goals, too, come from what can be reached. In research, a generator of Sokoban levels does much the same. A simulated player pushes boxes about, and the places where they end up become the goals ([Kartal, Sohre and Guy, 2016](https://ojs.aaai.org/index.php/AIIDE/article/view/12859)).

## Versions

| Version | What changed in generation | Source |
| --- | --- | --- |
| First prototype, no date given | Text only. Each area holds 10 at the start, and some traits change that number. The deck is shuffled anew at each attempt and on the fourth day. Two, three or four areas set the difficulty: "Easy was usually brainless, normal was occasionally solvable, and hard was effectively impossible" (Developer) | [Concept, 2024](https://scizzorz.github.io/mushrooms.pd/posts/concept/) |
| During development | A search through all plays, given up as too slow. Then the generator of this page. Ambush and Burrow are rebuilt for it (Developer) | [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/) |
| Release, 24 September 2024 | The released game. The post of 6 October describes its generator as the final one (Official data, Developer) | [Playdate store](https://play.date/games/spilled-mushrooms/), [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/) |
| 1.1.9, 5 March 2025 | 8 more critters and 4 more areas (Developer) | [1.1.9 release notes, 2025](https://scizzorz.github.io/mushrooms.pd/posts/1-1-9/) |
| 1.2.8, 8 August 2025 | 8 and 4 more. Puzzles can be uploaded and downloaded, and no longer saved as a picture (Developer) | [1.2.8 release notes, 2025](https://scizzorz.github.io/mushrooms.pd/posts/1-2-8/) |
| 1.3.7, 4 March 2026 | 8 and 4 more. From the week of 6 April the daily puzzles use more of the new cards (Developer) | [1.3.7 release notes, 2026](https://scizzorz.github.io/mushrooms.pd/posts/1-3-7/) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| If a move can change what earlier or later moves do, don't build the puzzle from its end. Play forwards from the start, with a goal that is still open, and make the goal from the result | [`PUZZ-41`](../../specific/puzzles/README.md#PUZZ-41), [`PUZZ-1`](../../specific/puzzles/README.md#PUZZ-1). A case in which [`PUZZ-3`](../../specific/puzzles/README.md#PUZZ-3) doesn't help | [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/) |
| Look first for a simple, countable reason why results are dull, and stop making those. Here one rule removes half of all plays before any is tested | [`TAX-44`](../../general/taxonomy.md#TAX-44) | [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/) |
| Make several results and keep the best by one plain number, but know what that number favours. The largest harvest favours cards that work together | [`SBS-12`](../../general/search-based.md#SBS-12) | [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/) |
| Give a bad draw up after a fixed number of tries. If draws differ, more tries help much less than the average suggests. They also decide which pieces players ever see, so count the pieces when you change the number | [`TAX-4`](../../general/taxonomy.md#TAX-4), [`TAX-33`](../../general/taxonomy.md#TAX-33) | [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/) |
| Go through all pieces and ask whether the generator sees what the player will see. A piece whose effect depends on something that isn't fixed yet, such as the goal, can be dead to the generator and an easy win for the player | [`PUZZ-41`](../../specific/puzzles/README.md#PUZZ-41). Compare [`DESIGN-9`](../../specific/game-design/README.md#DESIGN-9) | [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/) |
| A generator that plays at random tests your rules as well. When its solution surprises you, find out whether it's a good combination or a fault | [`ITEM-5`](../../specific/items/README.md#ITEM-5) | [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/) |
| Leave room between the solution that you know and the best one. It makes the puzzle easier, lets players find ways of their own, and gives good players something to beat | [Puzzles](../../specific/puzzles/README.md): no rule yet. Compare [`PUZZ-38`](../../specific/puzzles/README.md#PUZZ-38) | [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/) |
| If players have to wait for the generator, give the wait a form with a fixed length, do the work in portions that fit into a frame, and put the longest pause where nothing moves | [Taxonomy](../../general/taxonomy.md): no rule yet. Compare [`TAX-3`](../../general/taxonomy.md#TAX-3), [`SBS-9`](../../general/search-based.md#SBS-9) | [Puzzle generation, 2024](https://scizzorz.github.io/mushrooms.pd/posts/puzzles/) |
