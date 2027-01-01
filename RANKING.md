# Ranking criteria

Every source, every key rule and every [demo](demos/README.md) in this repository has a score from 1 to 10. Scores decide the order of each list (highest first). They group entries into three levels, and they give generator reviews a severity hint.

The criteria follow the sister project, the [Architecture Guidelines](https://github.com/depuschm/architecture-guidelines/blob/main/RANKING.md). The examples below are for procedural generation.

## Levels

| Score | Sources | Key rules | Demos |
| --- | --- | --- | --- |
| 9–10 | **Start here**: read these first | **Strongly recommended**: follow unless you have a documented reason not to | **Start here**: try these first |
| 6–8 | **Recommended**: read when working on the topic | **Recommended**: follow in most generators | **Recommended**: try them when working on the topic |
| 1–5 | **Further reading**: for depth or special cases | **Conditional**: follow when the situation calls for it | **For one point**: only if that point is yours |

## Scoring sources

Judge each source on five criteria:

1. **Authority**: is it the primary source? That means the person or team who invented the technique, the developers of the game describing their own generator, or the official documentation of the tool.
2. **Coverage**: does it cover the whole topic, or one detail of it?
3. **Currency**: is it still accurate for the current version of the game, tool or technique? Old sources stay authoritative for the version they describe.
4. **Access**: is the full content freely available online? Paywalled talks, books and papers score lower unless they are the primary source.
5. **Actionability**: can a reader implement or decide something from it? Interactive explanations and complete, working code count here.

Then pick the score whose description fits best:

| Score | The source is… | Examples |
| --- | --- | --- |
| 10 | The definitive, free, current guide to a whole topic, which this repository adopts as the baseline | a complete textbook on procedural generation, free online |
| 9 | An essential primary source: the defining work on a technique, or a developer's own complete account of a game's generator | the original paper of a technique by its inventor, the reference implementation by the author of an algorithm |
| 8 | A highly authoritative source on an important sub-topic | an in-depth interactive explainer of one technique, a developer talk on one game's whole generator, official documentation of a game's data-driven world generation |
| 7 | Authoritative but narrower or less current | a single section of a page, a developer post on one part of a generator, a community wiki page derived from the game's code, a respected book that isn't freely available |
| 6 | Good supporting material that overlaps with higher-ranked sources | a clear tutorial, a worked example, a useful open-source implementation |
| 5 | Useful in specific contexts, or a secondary explanation of something covered better elsewhere | a library's home page, a forum post with a working answer |
| 4 | Narrow, tool-specific or community material with limited scope | |
| 3 | Dated or only partly relevant | an article about an old version of a game, written as if current |
| 1–2 | Kept for completeness only: archived, superseded or hard to access | |

A reference entry (in "Adopted references", "Tools and libraries", "Open-source implementations", "Tutorials and further reading" or the reading list) shows the score of its **first link**.

Rules of thumb carried over from the sister project's calibration rounds:

- A link to one section of a page usually scores at most 7, even when the page as a whole is an 8 or higher.
- An 8 needs an authoritative source on a whole important sub-topic, not a page about one feature or option.
- A documentation home page or index scores at most 9. A 10 is for a guide that itself covers the whole topic.

### Evidence for how a game works

Example pages ([`examples/`](examples/README.md)) describe how real games generate their content, and the sources for that vary a lot in reliability. Each claim in an example page names its **evidence**:

| Evidence | Meaning | Typical score |
| --- | --- | --- |
| Developer | The developers' own talk, post, paper or book | 7–9 |
| Official data | Official documentation, data formats or modding interfaces published by the developer, such as data-pack definitions | 7–8 |
| Wiki | A community wiki page, usually derived from the game's code or files | 5–7 |
| Analysis | A third party's study of the code, files or behaviour | 4–7 |
| Observed | Seen in play, without a primary source | Say so in the text. Never the only support for a claim about how the code works |

Only the entries for sources have a score there, and they start with the link. A statement in a list or a table names its source, but has no score of its own.

## Scoring key rules

Judge each rule on four criteria:

1. **Impact if ignored**: does breaking it cause broken seeds or saves, unplayable or unreachable content, visible seams, generation too slow to ship, or content that all feels the same? Or does it only cause friction?
2. **Breadth**: does it apply to almost every generator, or only to some kinds, such as infinite worlds or multiplayer?
3. **Consensus**: do several authoritative sources agree, or does a primary source recommend it strongly?
4. **Cost to fix later**: is it cheap to adopt now and expensive to retrofit? Changing how seeds work after release, for example, changes every world players have shared.

| Score | The rule… |
| --- | --- |
| 10 | Prevents severe problems (lost or corrupted worlds, content that can't be completed), applies to almost every generator, and has universal consensus |
| 9 | Is a strong default for nearly every generator, and primary sources recommend it strongly |
| 8 | Is important for most generators: ignoring it causes significant problems that are costly to reverse |
| 7 | Is recommended for most generators, with a clear benefit at modest cost |
| 6 | Improves quality, but ignoring it is easy to recover from |
| 5 | Is valuable in common but not universal situations, for example in infinite or multiplayer worlds |
| 3–4 | Applies only in specific circumstances |
| 1–2 | Is niche |

Within a topic subsection, rules are sorted by score. Rules with the same score keep their written order.

## Scoring demos

A demo gets points for four things, and its score is their sum. Points for one thing at a time leave less to taste than one number for everything.

| Criterion | Points | What the points mean |
| --- | --- | --- |
| **Backing**: whose rules run in it? | 1–3 | Follows from the label ([ADR-0008](docs/decisions/0008-every-demo-says-what-it-is.md)): 3 for "How the game does it" and "A known method", 2 for "How the game does it, in outline", 1 for "Our own question" |
| **Focus**: does it stay with one question? | 0–2 | 2: every step serves the question of the title. 1: up to three steps leave it. 0: two or more demos in one |
| **Insight**: what does a reader take away? | 0–3 | 3: something happens on the screen that you wouldn't have guessed, and that helps with other generators too. 2: you see how something works that is hard to get from reading. 1: most of it is what you'd expect, or a sentence would say as much. 0: it teaches nothing, or something doubtful |
| **Ease**: can everybody use and read it? | 0–2 | 2: the first step is clear at once, there is something to do in nearly every step, and the picture itself shows the point. 1: one or two steps are hard to follow, or the pictures are mostly tables and bars. 0: several steps are hard to follow |

So a question of our own reaches 8 at most, however good it is, because it tells little about a real generator. Judge focus, insight and ease from what a visitor sees, not from the work behind it, and use the whole range. Demos in the [archive](demos/README.md#archive) are scored in the same way. Their table also names the score of the demo to see instead. A low score alone doesn't put a demo there. It needs a reason, and the table gives it.

## How scores are used

- **Ordering**: every list of ranked entries is sorted by score, highest first. In the [overview of the demos](demos/README.md) that holds for each topic.
- **Overview**: [SOURCES.md](SOURCES.md) lists every source in one place, grouped by level.
- **Reviews**: generator reviews use rule scores as a severity hint. Breaking a 9–10 rule is usually *High*, 6–8 *Medium* and 1–5 *Low*, adjusted for the actual impact.

## Calibration

Scores are judgements, so they are checked with blind second opinions, as in the sister project: after large additions, sample entries across files and score bands, have someone score them blind against this file, and re-check any band where the difference is systematic. The results of each round are recorded here.

- **Demos, 31 December 2026.** Seven raters (AI agents) shared 536 demos in random order, with the criteria above and six demos rated beforehand as a scale. They saw the texts and pictures, but neither the labels nor each other's points. 84 demos were rated by two of them: 71 got the same points for focus, 63 for insight and 75 for ease, and no pair was more than one point apart on any of the three. The sums were equal for 48 demos, one point apart for 33 and two points apart for 3, which were looked at again. No rater was stricter than the others by more than a fifth of a point. So a difference of one point between two demos means little, and one of two or more means something.
- **Archived demos, 31 December 2026.** The five demos in the archive were scored afterwards by one rater, who knew why they are there. So their scores (3 to 5) weren't blind.
- **Repaired demos, 31 December 2026.** After the texts of 23 demos were repaired, a new rater scored them blind. Of the 69 points, 55 were the same and 14 one apart. The sums were equal for 16 demos, higher for 2 and lower for 5, and only one was two points apart. That one lost a point after another look, and the others keep their scores. So the repairs made the texts more honest, but not easier: 7 of the 23 are still hard to follow, because their steps are full of numbers.
- **Demos in plain words, 31 December 2026.** Three demos without a point for ease got new texts, with the same pictures and programs. A new rater scored them blind among nine demos that hadn't changed, and was asked to count the steps in which a visitor of 14 would be lost. The three went from 0 to 1, 1 and 2 points for ease. The rater was stricter than the first one: of the other nine, five got fewer points for ease than before, and none got more. So plain words help, and other demos go through the same work. The three have their new scores, and the nine keep theirs until their own turn.
- **Nine new demos and eight rewritten ones, 31 December 2026.** A third rater scored twenty demos blind, again counting the steps in which a visitor of 14 would be lost. The new demos on the real rules of games lose nobody in four cases and lose them in one or two steps in the other five. Six of the nine got one or two points less than we had given them, and all nine have the rater's points now. Five of the eight rewritten demos had been counted before the rewriting: together they lost a visitor in 38 steps then and in 19 now. But six of the eight still do so in three steps or more. What is left is seldom the text but the picture: charts in powers of ten, tables and rows of numbers. So the pictures hold back next: they show what the text speaks about, and the rest waits behind a box.
- **Eighteen rewritten demos, sixteen of them with calmer pictures, 31 December 2026.** Two new raters scored 21 demos blind and apart from each other, one from the top of the list and one from the bottom: the eighteen and three that nobody had rewritten. This time they saw the picture of every step. They agreed on the point for ease in 19 of 21 demos, and mostly named the same steps. Six of the rewritten demos had been counted before their pictures held back: they lost a visitor in 23 steps then, and in 4 now, by either rater. Part of that comes from the brief, which was gentler: a step that is hard but can be followed didn't count, nor did one that says it's for programmers. Four demos that hadn't changed since the last count fell, too, but only from 22 steps to 12 and 10. Of all eighteen, nine lose nobody by either rater, and nine lose somebody in one step, or by one rater in two. The demos have their points for ease, and where the raters disagreed the lower one. Focus and insight stay, because no two raters agreed on another number.
- **The last sixteen on guideline pages, and two new demos, 31 December 2026.** Two more raters scored twenty demos in the same way: the sixteen that had just been rewritten, the new demos on Pixel City and Sonancia, one that was rewritten before and one that nobody has rewritten. They agreed on the point for ease in 17 of 20. Of the sixteen, nine lose nobody by either rater, and seven lose somebody in one or two steps. The two new ones lose nobody. The one rewritten before has a point less for ease, because both raters named the same step, and the one that nobody has rewritten still loses a visitor in seven steps or more. Where both raters gave the same number for focus or insight and it wasn't ours, the demos have theirs: five went up a point in insight, and four went down one in focus, mostly because the new texts say openly which steps leave the question.
- **Seventeen demos with one or two hard steps, repaired, and four new demos, 31 December 2026.** The two tests before had named the steps, and each got a new picture and a new text. Two more raters scored the seventeen, together with the new demos on The Lords of Midnight, RoboRosewater, Soundodger and Avorion. They agreed on the point for ease in 18 of 21. The four new ones lose nobody. Of the seventeen, only four lose nobody by either rater now: niche-food-web, learned-from-leaves, dreams-edits and disc-slices. In the other thirteen at least one rater still names a step, in ten of them the very step that was repaired. Some steps are hard in themselves, such as a proof, a texture that keeps its greys or a cut through noise, and another text doesn't change that. These thirteen stay as they are, with one point for ease in place of two.
- **Forty-eight rewritten demos on game pages, and four new ones, 31 December 2026.** Four raters shared the 52 demos in random order, two for each, from the top of the list and from the bottom. They agreed on the point for ease in 41 of 52. All 48 had no point for ease before. Now none of them loses a visitor in more than two steps, by either rater: 25 lose nobody, and 23 lose somebody in one or two steps. The new demos on Crossfire, Blue Prince, The Sapling and Rainbow Six Siege lose nobody. In several demos it's the first step that is hard, because it takes something for granted that hasn't been shown yet. One rater also found a sentence that its own picture contradicts, on the clouds of Oolite's planets, and it's corrected. The five demos that are left on game pages weren't ready for this test.
- **Fifteen new demos that run a game's own rules, and the last five rewritten ones, 31 December 2026.** Two raters scored the twenty in random order, one from the top of the list and one from the bottom. They agreed on the point for ease in 17 of 20. Of the fifteen new demos, fourteen lose nobody by either rater. In the one on Shattered Planet one rater named a step, in which a treasure turned up unannounced, and its text is mended. Both raters gave A crossword fills itself all three points for insight, so it has ten now. Where the new demos lost points, they mostly took a side step near the end that their question didn't need. Of the five rewritten ones, Budget sprints loses nobody, and three lose somebody in one or two steps. The beat gets lost over the pond still loses a visitor in three steps by one rater, so it keeps no point for ease.
- **Seventeen weak demos on real games, rebuilt, and thirteen new ones, 31 December 2026.** The seventeen had five points or fewer, mostly because they asked several questions at once. Each was rebuilt around one question. Two raters scored them together with thirteen new demos, one from the top of the list and one from the bottom. They agreed on focus in 25 of 30, on insight in 22 and on ease in 25, and never differed by more than one point. Where they differed, the lower number counts. The seventeen have 7 to 9 points now, and thirteen of them lose nobody by either rater. In NetHack's and Roblox's demos both raters named the same steps, and in five others, two of them rebuilt, one rater did. The texts of these steps are rewritten since, but the points stay until a new test.
- **The last thirty-one new demos on game pages, 1 January 2027.** Two raters each scored them in two lists, from the top and from the bottom. They agreed on ease in 28 of 31, on insight in 27 and on focus in 26, and never differed by more than one point. 22 demos lost nobody. In the other nine, at least one rater named a step, eleven steps in all. These got new pictures and texts and were scored again among two others by two new raters, and four of them once more after another change. The last one, on why a slanted fin pushes a body ahead, needed a third picture. Now all eleven steps lose nobody by either rater. A second demo on Battle for Wesnoth, tested together with the last step, and the demo on Sparklite, tested afterwards, lose nobody either. Where two raters differ, the lower number counts, and a changed demo has the points of its newest test.

No round has been run yet for sources and rules.

## Changing a score

- **Sources**: edit the `score` column in [sources.csv](sources.csv).
- **Key rules**: edit the number at the start of the rule.
- **Demos**: edit `focus`, `insight` or `ease` in [demos/demos.csv](demos/demos.csv), and run `python3 scripts/demos.py fix`.

Then run `python3 scripts/rank.py fix`. It updates the scores shown in the guideline files, re-sorts the lists and regenerates SOURCES.md. `python3 scripts/rank.py check` (also run in CI) fails if anything is unscored, unsorted or out of sync.

Scores are judgements. When you change one, explain why in the pull request, citing the criteria above.
