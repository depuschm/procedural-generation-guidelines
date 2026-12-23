# Ranking criteria

Every source and every key rule in this repository has a score from 1 to 10. Scores decide the order of each list (highest first). They group entries into three levels, and they give generator reviews a severity hint.

The criteria follow the sister project, the [Architecture Guidelines](https://github.com/depuschm/architecture-guidelines/blob/main/RANKING.md). The examples below are for procedural generation.

## Levels

| Score | Sources | Key rules |
| --- | --- | --- |
| 9–10 | **Start here**: read these first | **Strongly recommended**: follow unless you have a documented reason not to |
| 6–8 | **Recommended**: read when working on the topic | **Recommended**: follow in most generators |
| 1–5 | **Further reading**: for depth or special cases | **Conditional**: follow when the situation calls for it |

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

## How scores are used

- **Ordering**: every list of ranked entries is sorted by score, highest first.
- **Overview**: [SOURCES.md](SOURCES.md) lists every source in one place, grouped by level.
- **Reviews**: generator reviews use rule scores as a severity hint. Breaking a 9–10 rule is usually *High*, 6–8 *Medium* and 1–5 *Low*, adjusted for the actual impact.

## Calibration

Scores are judgements, so they are checked with blind second opinions, as in the sister project: after large additions, sample entries across files and score bands, have someone score them blind against this file, and re-check any band where the difference is systematic. The results of each round are recorded here.

No round has been run yet.

## Changing a score

- **Sources**: edit the `score` column in [sources.csv](sources.csv).
- **Key rules**: edit the number at the start of the rule.

Then run `python3 scripts/rank.py fix`. It updates the scores shown in the guideline files, re-sorts the lists and regenerates SOURCES.md. `python3 scripts/rank.py check` (also run in CI) fails if anything is unscored, unsorted or out of sync.

Scores are judgements. When you change one, explain why in the pull request, citing the criteria above.
