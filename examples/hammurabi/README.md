# Hammurabi

Hammurabi is an experimental political management game by LabLabLab, a research-creation group at Concordia University led by Jonathan Lessard. It reworks Hamurabi (Dyment, 1968), the mainframe game also known as The Sumer Game, in which the player rules Babylon through a steward who reports on people, grain and land. Hammurabi replaces the steward with three viziers, each with a personality, who report on what they did with the king's money and advise him what to do next ([Lessard et al., 2017](https://jonathanlessard.net/wp-content/uploads/2017/09/a67-lessard.pdf)). It was started in the summer of 2016 as the project's first prototype ([Lessard et al., 2017](https://jonathanlessard.net/wp-content/uploads/2017/09/a67-lessard.pdf)), and it runs in a browser and was made with Unity ([itch.io](https://lablablab.itch.io/hammurabi)); James Ryan dates it 2017 ([Ryan, Curating Simulated Storyworlds](https://escholarship.org/content/qt1340j5h2/qt1340j5h2.pdf)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

Its generator is worth studying because the viziers' words are the interface. Every report and every piece of advice is generated from a grammar, because the game's states are too many to write all the lines in advance. The same grammars also decide what each vizier does, such as stealing grain, so that what a vizier says and what it does come from one script that a writer controls ([Lessard et al., 2017](https://jonathanlessard.net/wp-content/uploads/2017/09/a67-lessard.pdf)). Ryan calls it "the most extensive use of text generation in the medium to date" ([Ryan, Curating Simulated Storyworlds](https://escholarship.org/content/qt1340j5h2/qt1340j5h2.pdf)).

A note on evidence: the one detailed source is the team's paper at the Foundations of Digital Games conference in August 2017, which describes the project "after a year of development" as ongoing (Developer). The game's itch.io page doesn't give a release date.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | LabLabLab (Concordia University), started in summer 2016; HTML5 in the browser, made with Unity, free on itch.io. Ryan's dissertation dates it 2017 | [Lessard et al., 2017](https://jonathanlessard.net/wp-content/uploads/2017/09/a67-lessard.pdf), [itch.io](https://lablablab.itch.io/hammurabi), [Ryan, Curating Simulated Storyworlds](https://escholarship.org/content/qt1340j5h2/qt1340j5h2.pdf) |
| Generates | The viziers' reports and advice each turn, in the game bits layer of the [Hendrikx pyramid](../../general/taxonomy.md) as this collection files [dialogue and text](../../specific/dialogue-and-text/README.md); also the viziers' decisions, which are entity behaviour | [Lessard et al., 2017](https://jonathanlessard.net/wp-content/uploads/2017/09/a67-lessard.pdf) |
| When | On every turn, from the current state of the game | [Lessard et al., 2017](https://jonathanlessard.net/wp-content/uploads/2017/09/a67-lessard.pdf) |
| Seed | No source describes a seed | [Lessard et al., 2017](https://jonathanlessard.net/wp-content/uploads/2017/09/a67-lessard.pdf) |
| Approach | Context-free [grammars](../../general/grammars.md) with tags on every fragment, written in Expressionist, and a "productionist" inside the game that expands them by the tags | [Lessard et al., 2017](https://jonathanlessard.net/wp-content/uploads/2017/09/a67-lessard.pdf) |

## Adopted references

- `8` [Striving for Author-Friendly Procedural Dialogue Generation](https://jonathanlessard.net/wp-content/uploads/2017/09/a67-lessard.pdf) (Jonathan Lessard, Etienne Brunelle-Leclerc, Timothy Gottschalk, Marc-Antoine Jetté-Léger, Odile Prouveur and Christopher Tan, FDG 2017; Developer): the grammars, the kinds of tags, the characters' memory and what the team learned. **Start here.**
- `8` [Curating Simulated Storyworlds](https://escholarship.org/content/qt1340j5h2/qt1340j5h2.pdf) (James Ryan, PhD dissertation, UC Santa Cruz, 2018), section 12.2: Expressionist, the tool Hammurabi's grammars are written in, by its author.

## How it works

The game as the paper describes it in August 2017.

The demo below follows the paper's steps with a kingdom, advisors and fragments of its own, and a much smaller simulation: one granary instead of three ministries.

<div class="demo" data-demo="advisor-grammar" data-step="5" data-steps="1-7" markdown>

[Interactive demo: an advisor's report from a tagged grammar, steps 1 to 7](../../demos/advisor-grammar.html#step=5&steps=1-7)

</div>

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | The player assigns each of three viziers to a ministry (public service, commerce or agriculture) and gives them a budget. Random harvests and disasters change the results, and a vizier may do as told, keep some grain or add its own. A third currency, public approval, makes it political: the king must stop any vizier from growing popular enough to overthrow him | Simulation | Developer | [Lessard et al., 2017](https://jonathanlessard.net/wp-content/uploads/2017/09/a67-lessard.pdf) |
| 2 | Each vizier has its own grammar, written by one author as that character's voice, instead of one grammar for every character. The grammars are written in Expressionist, which exports them as JSON: symbols, their production rules and the tags on every fragment | [Grammars](../../general/grammars.md) | Developer | [Lessard et al., 2017](https://jonathanlessard.net/wp-content/uploads/2017/09/a67-lessard.pdf) |
| 3 | A report is a template of slots, such as a greeting, a comment on the vizier's mood, the agriculture report, a comment on how the vizier did and a goodbye. Each slot expands into fragments written as whole phrases; the grammar rarely varies single words | Template expansion | Developer | [Lessard et al., 2017](https://jonathanlessard.net/wp-content/uploads/2017/09/a67-lessard.pdf) |
| 4 | "Must Have" tags make a fragment valid only when the state matches, such as "rats none", "rats low" or "rats high", so that a vizier who mentions the rats says something true, or knows the truth when it lies. A fragment carries only the tags its content depends on, and other variables are ignored when choosing it | Tag filtering | Developer | [Lessard et al., 2017](https://jonathanlessard.net/wp-content/uploads/2017/09/a67-lessard.pdf) |
| 5 | Because strict tags can leave a request with nothing to say, some tags are only "Nice to Have": they make a fragment more relevant but don't rule it out. Writers then word such fragments so that they don't assume every condition is true. These tags also add flavour from the vizier's mood and opinion of the king | Ranking by salience | Developer | [Lessard et al., 2017](https://jonathanlessard.net/wp-content/uploads/2017/09/a67-lessard.pdf) |
| 6 | A "thinking grammar" produces no text, only output tags, such as "steal", "do nothing" or "give", picked up as the productionist walks the grammar. The game reads them as the vizier's decision, as if it weighed its options. Other output tags change the vizier's mood and opinions | Grammar as decision | Developer | [Lessard et al., 2017](https://jonathanlessard.net/wp-content/uploads/2017/09/a67-lessard.pdf) |
| 7 | A fragment tagged "Memory", such as a vizier's hunch about a good omen, creates a variable that is sent with every later request, so that a writer can continue a small story over several turns | Memory | Developer | [Lessard et al., 2017](https://jonathanlessard.net/wp-content/uploads/2017/09/a67-lessard.pdf) |
| 8 | Planned: the output tags of one character's line become the input tags of the next speaker's, and the grammars generate several lines as a dialogue menu for the player | Dialogue from tags | Developer | [Lessard et al., 2017](https://jonathanlessard.net/wp-content/uploads/2017/09/a67-lessard.pdf) |

## Family

What came before and after, as far as sources say, with what each one changed in how it makes its content. The table is data from [lineage.csv](../lineage.csv), shown with the other families on [Families of games](../families.md):

<!-- lineage:hamurabi -->

| Game | Year | Descends from | What it changed in generation | Evidence | Source |
| --- | --- | --- | --- | --- | --- |
| Hamurabi (The Sumer Game) | 1968 | — | The first of this family: a steward reports on people, grain and land in fixed sentences | Developer (of Hammurabi, paper) | [Lessard et al., 2017](https://jonathanlessard.net/wp-content/uploads/2017/09/a67-lessard.pdf) |
| Hammurabi | 2017 | Hamurabi (The Sumer Game) (remake) | Three viziers with personalities take the place of the steward, and a grammar with tags writes what they report and advise | Developer | [Lessard et al., 2017](https://jonathanlessard.net/wp-content/uploads/2017/09/a67-lessard.pdf) |

<!-- /lineage:hamurabi -->

## Lessons

What other generators can learn from this one. Lessons that no rule covers yet name the page they belong to.

| Lesson | Related rules | Source |
| --- | --- | --- |
| Varying the wording isn't enough: players remember what a report said, so a new phrasing of the same content still feels repetitive | [`DIAL-6`](../../specific/dialogue-and-text/README.md#DIAL-6) | [Lessard et al., 2017](https://jonathanlessard.net/wp-content/uploads/2017/09/a67-lessard.pdf) |
| Split conditions into those a fragment must have and those that would be nice, so that requests never come back empty, and word fragments so that they don't assume the nice ones | [`DIAL-3`](../../specific/dialogue-and-text/README.md#DIAL-3) | [Lessard et al., 2017](https://jonathanlessard.net/wp-content/uploads/2017/09/a67-lessard.pdf) |
| Read tags back from generated text: the fragment a character chooses can be its decision, so that what it says and what it does can't disagree | [`DIAL-7`](../../specific/dialogue-and-text/README.md#DIAL-7) | [Lessard et al., 2017](https://jonathanlessard.net/wp-content/uploads/2017/09/a67-lessard.pdf) |
| Let a line write a fact back, such as a remembered omen, so that later lines can follow it up | [`DIAL-5`](../../specific/dialogue-and-text/README.md#DIAL-5) | [Lessard et al., 2017](https://jonathanlessard.net/wp-content/uploads/2017/09/a67-lessard.pdf) |
| Give each writer a grammar of their own: one shared grammar is hard to read and to edit together | [`DIAL-11`](../../specific/dialogue-and-text/README.md#DIAL-11) | [Lessard et al., 2017](https://jonathanlessard.net/wp-content/uploads/2017/09/a67-lessard.pdf) |
| Show writers how a sentence was expanded: without a trace of the choices, they can't form a mental model of the generator or fix its errors | [`DIAL-10`](../../specific/dialogue-and-text/README.md#DIAL-10) | [Lessard et al., 2017](https://jonathanlessard.net/wp-content/uploads/2017/09/a67-lessard.pdf) |

## Tutorials and further reading

- `5` [Hammurabi](https://lablablab.itch.io/hammurabi) (LabLabLab, itch.io; Official data): the game itself, free in the browser.
