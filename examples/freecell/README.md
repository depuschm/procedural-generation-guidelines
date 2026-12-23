# Microsoft FreeCell

Microsoft FreeCell is the version of the patience card game FreeCell that Jim Horne wrote for Windows. Michael Keller's FreeCell FAQ dates its first release to Microsoft Entertainment Pack 2 in 1992, and the game came with Windows from Windows 95 ([Keller, FreeCell FAQ](http://solitairelaboratory.com/fcfaq.html), [Wikipedia, Microsoft FreeCell](https://en.wikipedia.org/wiki/Microsoft_FreeCell)). All 52 cards are dealt face up into eight columns, four of seven cards and four of six. The player builds the columns down in alternating colours and the four suits up from their aces, with four free cells that hold one card each ([Wikipedia, FreeCell](https://en.wikipedia.org/wiki/FreeCell), [Keller, FreeCell FAQ](http://solitairelaboratory.com/fcfaq.html)). Each game is a numbered deal: the deal number is the seed of the random number generator in Microsoft's C library, and one shuffle turns it into the layout ([Horne, shuffle code](http://solitairelaboratory.com/mshuffle.txt)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

The generator is a few lines long. It is worth studying for what happened around it. First, the seed is the name players use for the content. Horne numbered the deals so that players could swap the numbers of hard deals and play through all of them in order, and many did ([Keller, FreeCell FAQ](http://solitairelaboratory.com/fcfaq.html)). Second, the numbers have kept their meaning for decades. The shuffle and the generator didn't change, so a deal number gives the same game in later Windows versions and in other FreeCell programs, which reproduce Microsoft's generator to keep it so ([Keller, FreeCell FAQ](http://solitairelaboratory.com/fcfaq.html), [Wikipedia, Microsoft FreeCell](https://en.wikipedia.org/wiki/Microsoft_FreeCell)). Third, nothing checks whether a deal can be won. The rules of FreeCell make almost every deal winnable, and players and solvers have since counted the exceptions: one in the first 32,000 deals, and about one in 84,000 over all 8.6 billion deals of the extended range ([Keller, FreeCell FAQ](http://solitairelaboratory.com/fcfaq.html), [Fish, solvability report](https://fc-solve.shlomifish.org/charts/fc-pro--4fc-deals-solvability--report/)).

A note on evidence and versions. Horne's dealing code is the developer's own (Developer). It comes in an undated e-mail, which Keller's site, Solitaire Laboratory, publishes with Horne's permission. The code calls the C library's `rand()` without giving its constants; this page takes them from a third-party reimplementation, pysol_cards (Analysis). The history of the deals, and what players and solvers found, come from Keller's FAQ, revised on 3 April 2026 (Analysis), from a report on the Freecell Solver site (Analysis), and from Wikipedia, read on 8 December 2026 (Wiki). No Microsoft documentation of the deals was found. The page covers the Windows versions from 3.1 to 7. The sources read for it don't say how Microsoft Solitaire Collection numbers its deals, so this page doesn't either.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Jim Horne, at Microsoft. First on Microsoft Entertainment Pack 2 in 1992 by Keller's account (Wikipedia's infobox gives 1991), then with Windows for Workgroups and Win32s, and with Windows from Windows 95. Wikipedia's screenshot shows it on Windows 7, and the article says that Windows 8 doesn't include it and that it is part of Microsoft Solitaire Collection instead | [Keller, FreeCell FAQ](http://solitairelaboratory.com/fcfaq.html), [Wikipedia, Microsoft FreeCell](https://en.wikipedia.org/wiki/Microsoft_FreeCell) |
| Generates | One deal: the order of the 52 cards in the eight columns at the start of a game ([puzzles](../../specific/puzzles/README.md), game scenarios in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers)). Not the rules, and not the four deals with negative numbers, which were made by hand | [Horne, shuffle code](http://solitairelaboratory.com/mshuffle.txt), [Keller, FreeCell FAQ](http://solitairelaboratory.com/fcfaq.html) |
| When | When a game starts. New Game (F2) picks a deal number at random, or the player types one in. The game keeps no record of the deals played | [Keller, FreeCell FAQ](http://solitairelaboratory.com/fcfaq.html) |
| Seed | The deal number itself: 1 to 32,000 in the first versions, 1 to 1,000,000 from Windows XP (2001). The same number always gives the same deal | [Keller, FreeCell FAQ](http://solitairelaboratory.com/fcfaq.html), [Horne, shuffle code](http://solitairelaboratory.com/mshuffle.txt) |
| Approach | Constructive and online, in one pass: the C library's generator, seeded with the deal number, shuffles the deck once, with no test of the result ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes)) | [Horne, shuffle code](http://solitairelaboratory.com/mshuffle.txt), [Keller, FreeCell FAQ](http://solitairelaboratory.com/fcfaq.html) |

## Adopted references

- `8` [The FreeCell shuffle](http://solitairelaboratory.com/mshuffle.txt) (Jim Horne, an e-mail with the dealing code, undated, published on Solitaire Laboratory with his permission; Developer): the whole dealing routine: the order of the deck, the deal number as the seed, the draws and the deal into eight columns, and Horne's warning that it depends on the `rand()` and `srand()` of Microsoft's compilers. **Start here.**
- `5` [FreeCell -- Frequently Asked Questions](http://solitairelaboratory.com/fcfaq.html) (Michael Keller, Solitaire Laboratory, revised 3 April 2026; Analysis): why Horne numbered the deals, what Windows 95, Windows XP and FreeCell Pro changed, the urban legends about how deals are made, and what players and solvers found.
- `4` [Microsoft FreeCell](https://en.wikipedia.org/wiki/Microsoft_FreeCell) (Wikipedia; Wiki): the releases, from Horne's DOS version to Microsoft Solitaire Collection, and the "Microsoft 32,000".

## How it works

The dealing routine is the one in Horne's e-mail. Keller's FAQ says that FreeCell Pro used this code to recreate all 32,000 deals of the Microsoft versions, and that FreeCell Pro's first million deals are the same as Windows XP's.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | The deal number. New Game (F2) picks a number from 1 to 32,000 at random, or the player types one in. The game doesn't remember which deals were played, so a number can come up again. Windows XP raised the limit to 1,000,000 | [Seeds as a feature](../../general/randomness.md#seeds-as-a-feature) | Analysis | [Keller, FreeCell FAQ](http://solitairelaboratory.com/fcfaq.html) |
| 2 | The deck. The code numbers the cards from 0 to 51, by rank and then by suit: the four aces in the order clubs, diamonds, hearts, spades, then the four twos, and so on. The deck starts in that order. Horne adds that the game's card library, cards.dll, has its own numbering of the cards, and that the code "will give you the idea" | Fixed starting order | Developer (code) | [Horne, shuffle code](http://solitairelaboratory.com/mshuffle.txt) |
| 3 | Seeding. Just before the shuffle, the deal number is passed to `srand()`, the C library's seeding function. Horne warned that the shuffle depends on the `rand()` and `srand()` built into Microsoft's compilers, and wrote that he believed they work the same in all of them | [Stateful PRNG](../../general/randomness.md#generators-and-hashes) | Developer (code) | [Horne, shuffle code](http://solitairelaboratory.com/mshuffle.txt) |
| 4 | The generator. Neither Horne's e-mail nor Keller's FAQ gives the constants of Microsoft's `rand()`. pysol_cards, a third-party reimplementation, computes it as a linear congruential generator: each call multiplies the state by 214,013, adds 2,531,011, and returns bits 16 to 30 of the result, a number from 0 to 32,767. Horne's loop (step 5) with these constants gives exactly the layout of deal 94717719 that Keller's FAQ prints (checked for this page by running them). Keller writes that the algorithm can deal over 2 billion different numbered deals before it repeats | [Stateful PRNG](../../general/randomness.md#generators-and-hashes) | Analysis | [pysol_cards, random.py](https://raw.githubusercontent.com/shlomif/pysol_cards/9355e1e2bd3228e2a76b292c301493a1dfdea77c/code/pysol_cards/random.py), [Keller, FreeCell FAQ](http://solitairelaboratory.com/fcfaq.html) |
| 5 | The shuffle and the deal, in one loop of 52 draws. Each draw divides the next random number by the number of cards still in the deck, deals the card at the place the remainder gives, and moves the last card of the deck into the gap, so that no card is drawn twice. The cards go to the eight columns in turn, one row at a time, so the first four columns get seven cards and the other four get six | [Seeds and randomness](../../general/randomness.md) | Developer (code) | [Horne, shuffle code](http://solitairelaboratory.com/mshuffle.txt) |
| 6 | No check. The deals are random: they aren't built backwards from a solution, as an urban legend has it, and they aren't chosen by hand. The rules do the work instead. Paul Alfille made FreeCell from Baker's Game by letting cards be packed in alternate colours, which makes nearly every deal winnable. One of the 32,000, deal 11982, can't be won. The help file says only that it "is believed (though not proven)" that every game is winnable. Keller writes that Horne already knew that impossible deals could be constructed, and worded the claim to challenge players to find them, while meaning that the 32,000 deals could all be won | [Puzzles: solvability](../../specific/puzzles/README.md#solvability-and-uniqueness) | Analysis | [Keller, FreeCell FAQ](http://solitairelaboratory.com/fcfaq.html) |
| 7 | Hand-made deals outside the range. Windows 95 added deals −1 and −2, which can't be won, as a joke. Windows Vista added −3 and −4, which play themselves. These four are the only deals chosen on purpose | Hand-made content | Analysis | [Keller, FreeCell FAQ](http://solitairelaboratory.com/fcfaq.html) |

<div class="demo" data-demo="freecell-deals" data-step="5" data-steps="1-8" markdown>

[Interactive demo: A deal from its number, steps 1 to 8](../../demos/freecell-deals.html#step=5&steps=1-8)

</div>

The demo runs steps 1 to 5 with the constants from pysol_cards and draws the cards in its own style; it doesn't use the game's card library. Its deals 1, 617 and 94717719 are the same, card for card, as a separate implementation of Horne's loop with those constants, and its deal 94717719 is the layout printed in Keller's FAQ (checked for this page). Text that isn't a deal number is turned into a number from 1 to 1,000,000 by the demo's own rule, and the four hand-made deals can't be shown, because no source read for this page gives their layouts. That the first random number of the next deal is only 3 or 4 higher, and that neighbouring deals have about one card in the same place, as unrelated shuffles would, are computed in the demo (Observed, in the demo).

### What players and solvers found

Every deal has a number, so the whole set can be checked, and it was: first by hand, then by solvers over ever larger ranges. Counts are of deals that can't be won with four free cells.

| Deals checked | Can't be won | Who and when | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 to 32,000 | 1: deal 11982 | The Internet FreeCell Project, run by Dave Ring from August 1994 to April 1995: more than 100 volunteers, each given 100 consecutive deals to solve by hand. Since then, at least eight solvers, and by Keller's estimate thousands of players, have failed on 11982 | Analysis, Wiki | [Keller, FreeCell FAQ](http://solitairelaboratory.com/fcfaq.html), [Wikipedia, Microsoft FreeCell](https://en.wikipedia.org/wiki/Microsoft_FreeCell) |
| 1 to 1,000,000 (Windows XP's range) | 8 | Counted in Keller's FAQ. Adrian Ettlinger had analysed the first 20 million deals with Don Woods' solver, extended, in FreeCell Pro, and his list of unsolvable deals starts with 11982 | Analysis | [Keller, FreeCell FAQ](http://solitairelaboratory.com/fcfaq.html) |
| 1 to 100,000,000 (FreeCell Pro) | 1,282, about one in 78,000 | Ryan L. Miller, running Tom Holroyd's Patsolve in FreeCell Pro for more than 22 days of computing time, with help from others | Analysis | [Keller, FreeCell FAQ](http://solitairelaboratory.com/fcfaq.html) |
| 1 to 8,589,934,591 (all of FreeCell Pro's range) | 102,075, about one in 84,000; six of them can't be won with five free cells either | Theodore Pringle ran a solver over the whole range; Shlomi Fish settled the last nine undecided deals in 2018, with a solver that searches every position | Analysis, Wiki | [Fish, solvability report](https://fc-solve.shlomifish.org/charts/fc-pro--4fc-deals-solvability--report/), [Wikipedia, FreeCell](https://en.wikipedia.org/wiki/FreeCell) |

<div class="demo" data-demo="freecell-deals" data-step="10" data-steps="9-10" markdown>

[Interactive demo: A deal from its number, steps 9 and 10](../../demos/freecell-deals.html#step=10&steps=9-10)

</div>

The solver of step 9 is the demo's own best-first search with a budget of positions, not one of the solvers in the table. When it finds no solution, as for deal 11982, that says nothing about the deal; that 11982 can't be won is Keller's report of others' work. Step 10 shows the counts from the sources; the demo checks none of them.

## Family

What came before and after, as far as sources say, with what each one changed in how it makes its content. The table is data from [lineage.csv](../lineage.csv), shown with the other families on [Families of games](../families.md):

<!-- lineage:freecell -->

| Game | Year | Descends from | What it changed in generation | Evidence | Source |
| --- | --- | --- | --- | --- | --- |
| Free Cell (PLATO) | 1978 | — | The first of this family, by Paul Alfille. No numbered deals were found in it, though players can save interesting deals and share them | Analysis | [Keller, FreeCell FAQ](http://solitairelaboratory.com/fcfaq.html) |
| Microsoft FreeCell | 1992 | Free Cell (PLATO) (based on) | 32,000 numbered deals, each shuffled from its number, so that players could exchange the numbers of hard ones | Analysis; Developer (shuffle code) | [Keller, FreeCell FAQ](http://solitairelaboratory.com/fcfaq.html), [Horne, shuffle code](http://solitairelaboratory.com/mshuffle.txt) |

<!-- /lineage:freecell -->

## Versions

| Version | What changed in generation | Source |
| --- | --- | --- |
| Free Cell on PLATO (Paul Alfille, 1978) | The original game, which Horne learned on PLATO. Keller, who tried it on a PLATO system that is still online, found no numbered deals, though players can save interesting deals and share them (Analysis) | [Keller, FreeCell FAQ](http://solitairelaboratory.com/fcfaq.html) |
| Windows 3.1, Microsoft Entertainment Pack 2 (1992) | 32,000 numbered deals, each seeded with its number, so that players could exchange the numbers of hard deals and play through them in order (Analysis) | [Keller, FreeCell FAQ](http://solitairelaboratory.com/fcfaq.html) |
| Windows 95 and later | The same 32,000 deals, so any deal number means the same game in all Microsoft versions, by Keller's account. Two unwinnable deals, −1 and −2, added as a joke (Analysis) | [Keller, FreeCell FAQ](http://solitairelaboratory.com/fcfaq.html) |
| FreeCell Pro (Wilson Callan and Adrian Ettlinger, 1997) | Horne's dealing code, used with his permission, which recreated all 32,000 deals; Ettlinger later used a different storage type for the deal number and extended the range to over 8 billion (Analysis). The Freecell Solver FAQ says that the deals can be extended to 31-bit numbers, and that FreeCell Pro extended them to 33 bits. pysol_cards, which deals FreeCell Pro's numbers too, accepts numbers up to 8,589,934,591 and changes the generator's output for numbers of 2,147,483,648 and above (Analysis) | [Keller, FreeCell FAQ](http://solitairelaboratory.com/fcfaq.html), [Freecell Solver FAQ](https://fc-solve.shlomifish.org/faq.html#what_are_ms_deals), [pysol_cards, random.py](https://raw.githubusercontent.com/shlomif/pysol_cards/9355e1e2bd3228e2a76b292c301493a1dfdea77c/code/pysol_cards/random.py), [pysol_cards, README](https://raw.githubusercontent.com/shlomif/pysol_cards/9355e1e2bd3228e2a76b292c301493a1dfdea77c/README.rst) |
| Windows XP (2001) | Deals up to 1,000,000. The first 32,000 are unchanged, and the others are the same as in FreeCell Pro, Pretty Good Solitaire and other programs (Analysis) | [Keller, FreeCell FAQ](http://solitairelaboratory.com/fcfaq.html), [Wikipedia, Microsoft FreeCell](https://en.wikipedia.org/wiki/Microsoft_FreeCell) |
| Windows Vista | Two more hand-made deals, −3 and −4, which play themselves (Analysis) | [Keller, FreeCell FAQ](http://solitairelaboratory.com/fcfaq.html) |
| Windows 7 | Wikipedia, citing a book on Windows 7, says that eight of the deals in the current Windows games can't be won; Keller counts eight in Windows XP's million. Neither says how Windows 7 numbers its deals (Wiki) | [Wikipedia, Microsoft FreeCell](https://en.wikipedia.org/wiki/Microsoft_FreeCell), [Keller, FreeCell FAQ](http://solitairelaboratory.com/fcfaq.html) |
| Windows 8 and Windows 10 | Windows 8 doesn't include FreeCell. It is part of Microsoft Solitaire Collection, free in the Windows Store and bundled with Windows 10 (Wiki). How that collection numbers its deals is beyond this page's sources | [Wikipedia, Microsoft FreeCell](https://en.wikipedia.org/wiki/Microsoft_FreeCell) |

## Lessons

What other generators can learn from this one. Lessons that no rule covers yet say so.

| Lesson | Related rules | Source |
| --- | --- | --- |
| Let the number that players type be the seed itself: FreeCell's deal numbers let players swap hard deals, play through every deal in order, and pick any deal they like | [`SEED-12`](../../general/randomness.md#SEED-12), [`SEED-1`](../../general/randomness.md#SEED-1) | [Keller, FreeCell FAQ](http://solitairelaboratory.com/fcfaq.html) |
| Keep the shuffle and its generator frozen when shared numbers must keep their meaning, and add new numbers rather than change old ones: the 32,000 deals stayed the same from Windows 3.1 to Windows 95 and XP, and XP only added deals after them. This is the other path that `PUZZ-15` leaves open: a fixed generator instead of a description | [`SEED-10`](../../general/randomness.md#SEED-10), [`PUZZ-15`](../../specific/puzzles/README.md#PUZZ-15) | [Keller, FreeCell FAQ](http://solitairelaboratory.com/fcfaq.html) |
| A seed is only as stable as every piece of code behind it, the library's generator included. FreeCell runs against `SEED-7`: its deals depend on the compiler's `rand()`, which Horne could only believe was the same in all Microsoft compilers, and programs that deal the same games had to rebuild Microsoft's generator instead of using their platform's own | [`SEED-7`](../../general/randomness.md#SEED-7), [`SEED-2`](../../general/randomness.md#SEED-2) | [Horne, shuffle code](http://solitairelaboratory.com/mshuffle.txt), [Wikipedia, Microsoft FreeCell](https://en.wikipedia.org/wiki/Microsoft_FreeCell), [pysol_cards, random.py](https://raw.githubusercontent.com/shlomif/pysol_cards/9355e1e2bd3228e2a76b292c301493a1dfdea77c/code/pysol_cards/random.py) |
| When one program has several generators, mark which one a number belongs to: pysol_cards deals numbers up to 32,000 the Microsoft way, deals larger ones with its own generators unless Microsoft deals are asked for, and writes Microsoft deal numbers with the prefix "ms" | [`SEED-8`](../../general/randomness.md#SEED-8) | [pysol_cards, random.py](https://raw.githubusercontent.com/shlomif/pysol_cards/9355e1e2bd3228e2a76b292c301493a1dfdea77c/code/pysol_cards/random.py) |
| Settle how a number in a range is drawn before seeds are shared. FreeCell takes the plain remainder of a 15-bit number by the cards left; with 32,768 values and at most 52 cards, a few cards are favoured by at most one part in 630 (computed for this page from the two sources), so the bias is tiny, but a fairer draw now would change every numbered deal | [`SEED-18`](../../general/randomness.md#SEED-18), [`SEED-10`](../../general/randomness.md#SEED-10) | [Horne, shuffle code](http://solitairelaboratory.com/mshuffle.txt), [pysol_cards, random.py](https://raw.githubusercontent.com/shlomif/pysol_cards/9355e1e2bd3228e2a76b292c301493a1dfdea77c/code/pysol_cards/random.py) |
| Rules that make nearly every random start winnable can stand in for a check, if the game says no more than it knows. FreeCell never checks a deal, and its help file only says that every game is believed winnable; one deal in 32,000 isn't. This runs against `PUZZ-1`, which asks for proof, and is a choice of the kind `TAX-11` describes | [`TAX-11`](../../general/taxonomy.md#TAX-11), [`PUZZ-1`](../../specific/puzzles/README.md#PUZZ-1) | [Keller, FreeCell FAQ](http://solitairelaboratory.com/fcfaq.html) |
| Number every piece of content so that players and tools can check the whole set: volunteers took 100 consecutive deals each and found the one impossible deal of 32,000 in eight months, and solvers later went through all 8.6 billion of FreeCell Pro's range | [`PUZZ-23`](../../specific/puzzles/README.md#PUZZ-23) | [Keller, FreeCell FAQ](http://solitairelaboratory.com/fcfaq.html), [Fish, solvability report](https://fc-solve.shlomifish.org/charts/fc-pro--4fc-deals-solvability--report/) |

## Open-source implementations

- `6` [pysol_cards, random.py](https://raw.githubusercontent.com/shlomif/pysol_cards/9355e1e2bd3228e2a76b292c301493a1dfdea77c/code/pysol_cards/random.py) (Shlomi Fish, 2019, Expat licence, commit 9355e1e of 17 July 2025; Analysis): a Python module that deals the Microsoft FreeCell and FreeCell Pro deals, as well as PySol's own, as its [README](https://raw.githubusercontent.com/shlomif/pysol_cards/9355e1e2bd3228e2a76b292c301493a1dfdea77c/README.rst) says. This file holds its version of Microsoft's generator, with the constants, and the choice between that generator and PySol's.

## Tutorials and further reading

- `5` [Report: The solvability statistics of the Freecell Pro 4-Freecells Deals](https://fc-solve.shlomifish.org/charts/fc-pro--4fc-deals-solvability--report/) (Shlomi Fish, Freecell Solver site, 12 December 2016, updated 18 August 2018; Analysis): how every deal of FreeCell Pro's range was found to be winnable or not, the 102,075 that can't be won, and the six that need more than five free cells.
- `4` [What are the Microsoft Freecell deals?](https://fc-solve.shlomifish.org/faq.html#what_are_ms_deals) (Freecell Solver FAQ; Analysis): a short account of the deals, the note that researchers treat them as the standard set, and links to implementations of the dealing in several languages.
- `4` [FreeCell](https://en.wikipedia.org/wiki/FreeCell) (Wikipedia; Wiki): the rules, numbered hands across FreeCell programs, and unsolvable hands.
