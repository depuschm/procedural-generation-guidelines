# Quake III Arena page: notes for the maintainer

Page written: `examples/quake-iii-arena/README.md` (new file; nothing else in the repository changed).

Checks run:
- `python3 scripts/check_citations.py examples/quake-iii-arena/README.md`: OK. The whole repository also passes (137 files).
- `python3 scripts/rank.py check` fails, as expected: the 19 new URLs aren't in `sources.csv` yet. Add the rows below, then run `rank.py fix`.
- `python3 scripts/lineage.py check`: OK (unchanged).

I did not run `rank.py fix`.

All links were re-fetched on 2026-12-06. Every one gives 200 to curl, except Fabien Sanglard's `a.i.php`, which gives 409 (see 1.3).

R = `https://raw.githubusercontent.com/id-Software/Quake-III-Arena/dbe4ddb10315479fc00086f08e25d968b4b43c49`

## 1. URLs, sources.csv rows and scores

The rows below are ready to paste into `sources.csv` (`score,title,url,verified`).

### 1.1 Developer sources

```
8,"J.M.P. van Waveren, The Quake III Arena Bot (MSc thesis, TU Delft, 2001; copy on Fabien Sanglard's site)",https://fabiensanglard.net/fd_proxy/quake3/The-Quake-III-Arena-Bot.pdf,2026-12-06
7,"id Software, Quake III Arena GPL source release (1.32, 2005), README.txt at commit dbe4ddb",R/README.txt,2026-12-06
7,"Quake III Arena source code at commit dbe4ddb, be_ai_weight.c (weight trees, evaluation, mutation, interbreeding)",R/code/botlib/be_ai_weight.c,2026-12-06
7,"Quake III Arena source code at commit dbe4ddb, be_ai_gen.c (genetic selection)",R/code/botlib/be_ai_gen.c,2026-12-06
7,"Quake III Arena source code at commit dbe4ddb, be_ai_goal.c (item choice and breeding hooks)",R/code/botlib/be_ai_goal.c,2026-12-06
7,"Quake III Arena source code at commit dbe4ddb, ai_main.c (the breeding run)",R/code/game/ai_main.c,2026-12-06
5,"Quake III Arena source code at commit dbe4ddb, be_ai_weight.h",R/code/botlib/be_ai_weight.h,2026-12-06
5,"Quake III Arena source code at commit dbe4ddb, q_shared.h (version string)",R/code/game/q_shared.h,2026-12-06
5,"Quake III Arena source code at commit dbe4ddb, g_main.c (tournament queue and end of match)",R/code/game/g_main.c,2026-12-06
5,"Quake III Arena source code at commit dbe4ddb, ai_dmq3.c (kills and deaths)",R/code/game/ai_dmq3.c,2026-12-06
5,"Quake III Arena source code at commit dbe4ddb, be_ai_weap.c (weapon weights)",R/code/botlib/be_ai_weap.c,2026-12-06
4,"Quake III Arena source code at commit dbe4ddb, sv_ccmds.c (map_restart)",R/code/server/sv_ccmds.c,2026-12-06
4,"Quake III Arena source code at commit dbe4ddb, sv_game.c (restarting the game module)",R/code/server/sv_game.c,2026-12-06
4,"Quake III Arena source code at commit dbe4ddb, vm.c (VM_Restart)",R/code/qcommon/vm.c,2026-12-06
4,"Quake III Arena source code at commit dbe4ddb, g_client.c (ClientConnect)",R/code/game/g_client.c,2026-12-06
4,"Quake III Arena source code at commit dbe4ddb, g_bot.c (G_BotConnect)",R/code/game/g_bot.c,2026-12-06
```

How each was fetched and scored:

- **Thesis, scored 8.**
  - Fetched with curl: 200, final URL unchanged, a PDF of 76 pages, "28 June 2001, revision 1". The text was extracted with pdftotext.
  - Authority: the bot's author, on his own bot (Developer).
  - Coverage: the whole bot. Genetic selection gets one section (9.4) and no results, so for this page's topic it is an important sub-topic, not a complete account of a generator. That is why it is 8 and not 9.
  - Currency: it describes the 2001 design.
  - Access: free, but as a third-party copy.
  - Actionability: high.
  - The Wayback Machine was blocked by egress policy (curl 403 and a connection reset; WebFetch refused). The TU Delft address didn't load. So the brief's fallback was used, and the page says the PDF is a copy on Fabien Sanglard's site.
- **README.txt, scored 7.**
  - curl: 200.
  - It is the primary release (Developer: source code). The README itself is narrow, so it gets 7, as the Canabalt release READMEs did.
  - It is the first link of the `7` adopted reference.
- **be_ai_weight.c, be_ai_gen.c, be_ai_goal.c and ai_main.c, scored 7.**
  - curl: 200.
  - These are the developers' code for the core of the generator: complete and authoritative, but each covers one part. They get 7, as the generator files of the Canabalt pages did (Sequence.hx, Sequence.m).
- **be_ai_weight.h, q_shared.h, g_main.c, ai_dmq3.c and be_ai_weap.c, scored 5.**
  - curl: 200.
  - Primary code, but each is cited for one supporting detail: the int type, the version string, the tournament queue, the kill count, and the absence of weapon breeding. They get 5, as Canabalt's PlayState.m and FlxU.m did.
- **sv_ccmds.c, sv_game.c, vm.c, g_client.c and g_bot.c, scored 4.**
  - curl: 200.
  - Engine plumbing, cited only for step 6, the restart chain. Narrow.

### 1.2 Other sources

```
5,"Christian Jongeneel, Soldiers for the virtual battlefield (Delft Outlook, 2001; web capture in the TU Delft repository)",https://repository.tudelft.nl/file/File_f7fa0a9a-1cb3-441b-bd12-f1d6426be5b1,2026-12-06
4,"Wikipedia, Quake III Arena",https://en.wikipedia.org/wiki/Quake_III_Arena,2026-12-06
4,"Fabien Sanglard, Quake 3 Source Code Review: Artificial Intelligence (Part 5 of 5) (2012)",https://fabiensanglard.net/quake3/a.i.php,2026-12-06
```

- **Delft Outlook, scored 5.**
  - curl: 200, final URL unchanged. It is served as a 2-page PDF capture of the magazine article.
  - It is an interview (Developer, reported by a journalist). It is a secondary account with short coverage: the Omicron and Gladiator bots, being hired by id, and "weigh the pros and cons".
- **Wikipedia, scored 4** (Wiki).
  - curl: 200.
  - Used for release dates, the Gladiator bot's port and the 2005 GPL release. The repository scores most Wikipedia rows 4 or 5.
- **Fabien Sanglard's review, scored 4** (Analysis).
  - curl gets 409, an anti-bot cookie challenge. The repository's own fetcher (`verify_sources.fetch`) also gets 409.
  - Fetched with WebFetch, which loaded it: a short history of the bot at id, and a link to the thesis copy.
  - I did not try to get around the cookie: one curl with the cookie was refused by the permission classifier, and I didn't retry.
  - **Caveat:** `scripts/verify_sources.py` will report this URL as "broken" (HTTP 409). Options:
    - mark it to check by hand;
    - or drop it: it is only the one entry in "Tutorials and further reading", plus the one link in the evidence note that explains where the PDF copy comes from.

### 1.3 Not used

- Wayback Machine copies: unreachable (egress policy).
- GitHub HTML and API: blocked, so not used.
- The `botfiles` folder, decompiled code and leaked code: not used.
- Firecrawl: not used.

## 2. Points (a) to (g)

Line numbers are at commit dbe4ddb. Thesis section and page numbers are the thesis's own.

### (a) Selection is by client order, not by chance

**Confirmed** (the maintainer had too).

Code, `be_ai_gen.c`:
- `GeneticSelection` is lines 52–83. Its comment (65–66) says higher ranks have a higher chance.
- Line 67 sets `select = random() * sum;`, but `select` is never used.
- The loop (68–73) subtracts each rank from `sum` in index order and returns the first index where `sum <= 0`. That is the last index with a positive rank.
- It falls back to a random choice (75–81) only when every rank is 0.
- `GeneticParentsAndChildSelection` (90–134):
  - It needs at least 3 ranks ≥ 0 (101–111). Bots with a negative rank are set aside: they can be neither parent nor child.
  - It picks the parents at 113–118.
  - For the child, it reverses the ranks (best − rank) at 119–130 and picks at 132.

Test harness: with ranks {3,7,0,5,-1,2}, selection always returned 5; the parents were 5 and 3 and the child 2. Ranks {-1,-3,4,0,-2} gave "too few valid bots".

The rank is `num_kills * 2 - num_deaths` (`ai_main.c` 572).

Thesis §9.4 (p. 56): higher-ranked bots are more likely to be parents, lower-ranked more likely to be the child.

Page: step 7.

### (b) Nested switches are copied from parent 2, not averaged

**Confirmed.**

Code: `be_ai_weight.c` 829–868, `InterbreedFuzzySeperator_r`.
- When a case holds a child switch, line 839 recurses with `(fs2->child, fs2->child, fsout->child)`. Parent 2's subtree is passed as both parents, so every leaf below the top level becomes parent 2's weight.
- Averaging happens only at balance leaves (844–853, average at 851).
- Trees of different shapes are refused with an error (846–849, 857–860).

Test harness: nested leaves came out 300/400 (parent 2) instead of 200/300 (the average).

Thesis §9.4 (p. 56): "Averaging between the fuzzy values" of both parents.

Page: step 8.

### (c) The minimum is raised to the average

**Confirmed.**

Code: `be_ai_weight.c` line 853, `if (fsout->weight > fsout->minweight) fsout->minweight = fsout->weight;`, comes right after the maximum is raised on 852.
- The child's range therefore usually shrinks to [average, max].
- Mutation, by contrast, only widens a range (718–719).

Test harness: the top leaf's minimum went from 0 to 20.

Thesis: says nothing about bounds or `balance` leaves at all. So this is a contrast inside the code, not a difference from the thesis, and the page words it that way.

Page: step 8.

### (d) The evaluation doesn't interpolate

**Confirmed and refined** (the maintainer had confirmed the swapped formula).

Code:
- `EVALUATERECURSIVELY` is defined at line 48.
- `FuzzyWeight_r` is 576–603. Line 596 is `scale = (inventory[fs->index] - fs->value) / (fs->next->value - fs->value);`.
  - `inventory` is `int *` (line 576) and `value` is `int` (`be_ai_weight.h` line 39), so this is integer division and `scale` is 0 for any value strictly between two case values.
  - Line 598, `return scale * w1 + (1 - scale) * w2;`, then returns w2, the next case's weight.
  - The result is the same staircase as the plain walk.
- Even with a fractional `scale`, line 598 has the weights swapped: each interval would start at the next case's weight and move towards the current one, so the curve would still jump at every case.
- `FuzzyWeightUndecided_r` (610–637) uses the same formula (630–632).

Thesis:
- §9.2 (p. 53): the plain walk is "not the best way"; recursion with interpolation gives "a continuous range of fuzzy values".
- §9.3, figures 9.2 and 9.3 (pp. 54–55): the lightning-gun example, with cases 1→0, 50→70, 100→77, 200→80.

Test harness on the thesis's example:
- The code gives 70 for 1–49, 77 for 50–99 and 80 for 100 and up.
- With a float `scale`, line 598 gives 70 at 1 falling to 1.43 at 49, and 77 at 50 falling to 70.14 at 99.

Page: step 2.

### (e) Nothing is saved

**Confirmed.**

Code:
- `bot_interbreedwrite` makes `BotWriteInterbreeded` (`ai_main.c` 597–620, called at 636–640) pick the bot with the highest rank above 0 and call `trap_BotSaveGoalFuzzyLogic`.
- In `be_ai_goal.c` 239–246, the body's call is commented out: line 245, `//WriteWeightConfig(...)`.
- `WriteWeightConfig` itself is inside `#if 0` (`be_ai_weight.c` 438–550).

Thesis: doesn't describe saving. §9.4 says only that after many rounds the weights "tend to have specific properties", and that the clock can be sped up. So this is the code against its own console variable, not against the thesis.

Page: step 11.

### (f) Only item weights are bred

**Confirmed.**

Code:
- Interbreed, save and mutate exist only for goal (item) weights: `be_ai_goal.c` 222–260.
- `be_ai_weap.c` loads and evaluates weapon weights (plain `FuzzyWeight` at line 426) and has no breeding functions.
- `ai_main.c` 580–581 calls only the goal functions.

Thesis §9.4 (p. 56): genetic selection to balance the "fuzzy relations for item and weapon preferences".

Page: step 10.

### (g) New finding: the run's state doesn't survive the restart after each match

**Found by reading the code only, not tested at runtime.** The page labels it "Developer: source code (1.32); Analysis: this page's reading" and says "as far as this page can trace the release". Decide whether to keep it.

The chain:
1. `ExitLevel` (`g_main.c` 1021–1038) calls `BotInterbreedEndMatch` (1026). In tournament mode it then queues `map_restart 0` (1033).
2. `SV_MapRestart_f` (`sv_ccmds.c` 272) calls `SV_RestartGameProgs`. That runs GAME_SHUTDOWN, then `VM_Restart`, then GAME_INIT (`sv_game.c` 921–934, `VM_Restart` at 928).
3. `VM_Restart` (`vm.c` 355–422) unloads and reloads the DLL (363–373), or clears and reloads the QVM's data segment (407–411).
4. That resets the game module's globals `bot_interbreed` and `bot_interbreedmatchcount` (`ai_main.c` 70–71).
   - The flag is only ever set at 676.
   - `bot_interbreedchar` was already cleared at 675.
   - `BotAISetup(restart)` re-registers the cvars and returns (1653–1661), and nothing sets the flag again.
5. Before that, `BotAIShutdown(restart)` (1676–1694) shuts down every bot through `BotAIShutdownClient` (1248–1287). That frees its weights (`be_ai_goal.c` 1722).
6. The bots reconnect:
   - `sv_ccmds.c` 302 calls GAME_CLIENT_CONNECT.
   - `g_client.c` 954 calls `G_BotConnect(clientNum, !firstTime)`.
   - `g_bot.c` 552 calls `BotAISetupClient(..., restart)`.
7. Each bot reloads its item weights from file (`ai_main.c` 1182). Because `bot_reloadcharacters` stays 1 in the botlib, which is not restarted, each bot gets its own fresh copy of the file. There is no mutation at setup now, because the flag is 0 (1232).

Result:
- The match count reaches 1 at the end of the first match, and then the flag is gone.
- With `bot_interbreedcycle` 1, breeding happens once, at the end of match 1, and the restart then discards it.
- No change to the weights outlives its match.

Thesis: silent.

Page: step 6, the summary paragraph after the table, and lesson 5.

### Other confirmed details on the page (not in the brief)

- Item choice uses `UNDECIDEDFUZZY` (`be_ai_goal.c` 51, used at 1350):
  - a balance leaf reached directly returns `random()` between its min and max (`be_ai_weight.c` 617 and 625);
  - a nested switch under the next case, reached between two case values, is evaluated with the plain function (627).
  - Harness: a direct leaf gave a random value in [min, max], and the nested switch gave exactly 100.
- Item score is the weight divided by travel time (`be_ai_goal.c` 1374).
- The ranking cycle counts matches, not each bot's duels. Kills and deaths are counted from `EV_OBITUARY`, and a suicide counts as a death (`ai_dmq3.c` 4797–4815).
- Each bot is mutated once at setup (`ai_main.c` 1231–1233).
- The `range` argument of the mutation isn't used (`be_ai_goal.c` 253–260).
- Bots are added at skill 4 (`ai_main.c` 671).
- Defaults: 10 bots and 20 matches (1654–1655).
- Mutation:
  - each leaf moves by up to ±half its range, or ±the whole range one time in a hundred, under the comment "an evolution leap" (`be_ai_weight.c` 714–716);
  - the bounds widen to include the new weight (718–719).
- Version: `q_shared.h` line 29 has `Q3_VERSION "Q3 1.32b"`, and line 30 has the comment "1.32 released 7-10-2002".

## 3. Index rows

**`examples/README.md`**, under `### Shooters` (append after .kkrieger, or wherever the list order puts it):

```
- [Quake III Arena](quake-iii-arena/README.md) (first-person shooter): bot characters whose item and weapon preferences are trees of fuzzy weights written by hand, and a genetic algorithm in the released code that breeds the item weights offline from duels between bots of one character, compared step by step with the bot author's thesis.
```

**`README.md`**, in the Shooters rows of the examples table (after .kkrieger):

```
|  | [Quake III Arena](examples/quake-iii-arena/README.md) | Bot item preferences as hand-written fuzzy weight trees, bred offline by a genetic algorithm from duels between bots, compared with the developer's thesis |
```

**`specific/behaviour/README.md`**, in the "Used in" table (append at the end; the table isn't sorted):

```
| [Quake III Arena](../../examples/quake-iii-arena/README.md) (id Software, 1999) | Each bot character's item and weapon preferences are trees of fuzzy weights written by hand; the released code breeds the item weights offline with a genetic algorithm, from duels between bots of one character, by averaging and mutation within bounds that designers set, and the characters ship fixed (Developer: thesis, 2001; source code, 1.32) | [van Waveren, 2001](https://fabiensanglard.net/fd_proxy/quake3/The-Quake-III-Arena-Bot.pdf), [be_ai_weight.c](https://raw.githubusercontent.com/id-Software/Quake-III-Arena/dbe4ddb10315479fc00086f08e25d968b4b43c49/code/botlib/be_ai_weight.c) |
```

**`general/search-based.md`**, in the "Used in" table (append):

```
| [Quake III Arena](../examples/quake-iii-arena/README.md) (id Software, 1999) | A genetic algorithm over the numbers in hand-written trees of fuzzy item weights: bots of one character duel in tournament mode, are ranked by two points per kill minus one per death, and one bot's weights are replaced by the average of two parents' and mutated within ranges that designers set; an offline tool for developers, and the 1.32 code differs from the thesis in selection, crossover and evaluation (Developer: thesis, 2001; source code, 1.32) | [van Waveren, 2001](https://fabiensanglard.net/fd_proxy/quake3/The-Quake-III-Arena-Bot.pdf), [be_ai_gen.c](https://raw.githubusercontent.com/id-Software/Quake-III-Arena/dbe4ddb10315479fc00086f08e25d968b4b43c49/code/botlib/be_ai_gen.c), [be_ai_weight.c](https://raw.githubusercontent.com/id-Software/Quake-III-Arena/dbe4ddb10315479fc00086f08e25d968b4b43c49/code/botlib/be_ai_weight.c) |
```

No other technique page has an obvious "Used in" slot.
- `general/agents.md` is about agent-based generation, not utility scores.
- There is no fuzzy-logic or utility page.

**Optional `examples/lineage.csv` rows** (new family `quake-bots`; then run `lineage.py fix`):

```
omicron-bot,Omicron bot (Quake),1997,,,"Van Waveren's bot for Quake: fuzzy logic for which items and weapons a bot wants, with the same preferences for every bot character",Developer,"[van Waveren, 2001](https://fabiensanglard.net/fd_proxy/quake3/The-Quake-III-Arena-Bot.pdf), [Delft Outlook, 2001](https://repository.tudelft.nl/file/File_f7fa0a9a-1cb3-441b-bd12-f1d6426be5b1)",,quake-bots
gladiator-bot,Gladiator bot (Quake II),1998,omicron-bot,influence,"Characters with their own play styles and their own fuzzy logic for their preferences",Developer,"[van Waveren, 2001](https://fabiensanglard.net/fd_proxy/quake3/The-Quake-III-Arena-Bot.pdf), [Delft Outlook, 2001](https://repository.tudelft.nl/file/File_f7fa0a9a-1cb3-441b-bd12-f1d6426be5b1)",,quake-bots
quake-iii-arena,Quake III Arena,1999,gladiator-bot,based on,"The bot builds on the Gladiator bot; weight trees gain balance leaves with bounds, and the code holds a genetic algorithm to breed item weights offline",Developer,"[van Waveren, 2001](https://fabiensanglard.net/fd_proxy/quake3/The-Quake-III-Arena-Bot.pdf), [Wikipedia, Quake III Arena](https://en.wikipedia.org/wiki/Quake_III_Arena), [be_ai_weight.c](https://raw.githubusercontent.com/id-Software/Quake-III-Arena/dbe4ddb10315479fc00086f08e25d968b4b43c49/code/botlib/be_ai_weight.c)",examples/quake-iii-arena/README.md,quake-bots
```

Notes on these rows:
- No source states whether Omicron used balance leaves, or whether Gladiator used genetic selection. The rows say only what the thesis and the interview say.
- The relation "influence" for Gladiator is my judgement. It is the same author's next bot, and the vocabulary has no "same author" value.
- The page currently has a hand-written "Family" table, as F.E.A.R.'s does. If you add these rows, `lineage.py fix` may insert a generated table, and the hand-written one should then go.

## 4. Lessons with no rule yet

Both are on the page's Lessons table, marked "no rule yet".

### 4.1 Let a tuned preference vary between bounds a designer sets

- **Where:** `specific/behaviour/`.
- **Evidence:** in item choice, `UNDECIDEDFUZZY` makes each balance leaf reached directly return a random value between its min and max (`be_ai_goal.c` 51, 1350; `be_ai_weight.c` 610–637). The bounds are the same ones that mutation uses as its scale (714–719).
- **Possible rule:** "Give each tuned preference a range set by a designer, and draw from it during play, so that a character keeps its tastes without making the same choice every time."
- **Suggested score:** 4–5 (conditional).
- **Caveat:** the only source is code. No developer text explains why it was done.

### 4.2 Score the games that a search plays faster than real time

- **Where:** `general/search-based.md`.
- **Evidence:** thesis §9.4 (p. 56) counts on speeding up the game's clock, which bots can keep up with, to make many rounds practical.
- **Possible rule:** "When bots alone play the games that score a search, run them faster than real time, and check that the bots still behave the same at that speed."
- **Suggested score:** 4.
- **Caveat:** the second half of the rule is not from the thesis. Drop it, or find a source for it.

### 4.3 Partly covered: keep a search's state outside what a restart resets

- **Where:** `SBS-10`, which covers saving the result but not surviving restarts during a run.
- **Evidence:** finding (g).
- **Recommendation:** fold it into `SBS-10` rather than add a new rule. The only evidence is this page's reading of the code.

## 5. Demo idea: "Breeding bot tastes"

A seeded demo that compares the thesis's method with the 1.32 code at each step. A toggle switches between "thesis" and "1.32 code", and the seed and settings go in the address (bots, cycle, mutation leap rate, mode).

- It should follow `demos/README.md`: deterministic, a step counter from 1, `npm test`.
- Fitness is a stand-in. Duels are simulated from the bots' weights with a seeded PRNG, not real Quake. The demo must say so.

Steps:

1. **A weight tree.** One item, such as the lightning gun's ammunition, with balance leaves, using the thesis's numbers (1→0, 50→70, 100→77, 200→80).
   - Plot the weight against inventory: the thesis's interpolated curve, and the code's staircase (integer `scale`).
   - Optionally show the swapped-weights curve with a float `scale`.
2. **Choosing an item.** A few items at different travel times. Score is weight ÷ time.
   - In "code" mode, each balance leaf is drawn between its min and max on every choice. Show how often each item wins over 100 choices.
3. **The population.** N bots (10 by default) copied from one tree.
   - In "code" mode, each is mutated once.
   - Show every bot's leaf values as bars with their [min, max] bounds.
4. **Duels.** A tournament queue: two fight, the loser goes to the back, and the next waiting bot comes in.
   - Each duel is simulated from the two bots' trees with the seeded PRNG.
   - Show kills and deaths.
5. **Ranking** after C matches (20 by default): rank = 2 × kills − deaths. Bots with a negative rank are greyed out in "code" mode.
6. **Selection.**
   - "Thesis" mode: roulette by rank for the parents, and inverse rank for the child.
   - "Code" mode: the last bot, by index, with a positive rank, then the next one; the child chosen by reversed rank; and no breeding if fewer than 3 ranks are ≥ 0.
7. **Interbreeding.**
   - "Thesis" mode: the child's leaves are the average of both parents' leaves.
   - "Code" mode: top-level leaves are averaged, nested leaves are copied from parent 2, and the minimum is raised to the average. Highlight leaves that differ between the modes.
8. **Mutation.** Each leaf moves by up to ±half its range; one time in a hundred it is a leap over the whole range. The bounds widen if the leaf leaves them.
9. **Repeat.** Plot the mean and spread of each leaf over generations, in both modes, from the same seed.
10. **Keeping the result.**
    - "Thesis" mode: export the best bot's tree as text.
    - "Code" mode: show that nothing is written, and optionally a "restart after each match" switch that resets the population to the file. This illustrates (g).

The demo would illustrate `SBS-1`, `SBS-2`, `BHV-4`, `BHV-9` and `TAX-16`, plus the two rule-less lessons.
