# Voyageur

Voyageur is a space exploration and trading game by Bruno Dias, in which the player hops from planet to planet ([Dias, Improv](https://www.procjam.com/tutorials/en/improv/)). It is sold on itch.io for Windows, macOS and Linux, with "a unique galaxy generated just for you" and a crew of misfits to recruit ([itch.io](https://brunodias.itch.io/voyageur)). Andrew Plotkin reviewed it in February 2017 ([Plotkin, 2017](https://blog.zarfhome.com/2017/02/text-in-spaaaace-ftl-out-there-voyageur)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

Its generator is worth studying for its text. Every planet has independent factors, such as its ecology, its ideology and its economy, and gets a paragraph that describes all of them. Dias wrote a library for this, Improv, which keeps the text consistent with a model of the thing it describes; its basic structure comes from [Tracery](../tracery/README.md) and from the method that Emily Short developed for [The Annals of the Parrigues](../annals-of-the-parrigues/README.md) ([Dias, Improv](https://www.procjam.com/tutorials/en/improv/)). It is also a lesson in what generated text is for: Plotkin found the descriptions "endlessly varied" but flat, and stopped reading them, because nothing in them helped him travel ([Plotkin, 2017](https://blog.zarfhome.com/2017/02/text-in-spaaaace-ftl-out-there-voyageur)).

A note on evidence: Dias describes Improv, and says that it was designed for Voyageur, in a tutorial for PROCJAM (Developer), but he doesn't describe Voyageur's own grammar: it uses a "secret sauce" of filters, and the tutorial names only two of their aims. What the descriptions look like in play comes from Plotkin's review (Analysis). No source here gives the release date.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Bruno Dias; Windows, macOS and Linux, on itch.io. Reviewed in February 2017 | [itch.io](https://brunodias.itch.io/voyageur), [Plotkin, 2017](https://blog.zarfhome.com/2017/02/text-in-spaaaace-ftl-out-there-voyageur) |
| Generates | A galaxy for each game, and a descriptive paragraph for every planet: [dialogue and text](../../specific/dialogue-and-text/README.md), in the game bits layer of the [Hendrikx pyramid](../../general/taxonomy.md) as this collection files it | [itch.io](https://brunodias.itch.io/voyageur), [Dias, Improv](https://www.procjam.com/tutorials/en/improv/) |
| When | When a game starts (the galaxy); no source says whether a planet's paragraph is written when the galaxy is made or when the player lands | [itch.io](https://brunodias.itch.io/voyageur) |
| Seed | No source describes a seed | [itch.io](https://brunodias.itch.io/voyageur) |
| Approach | A [grammar](../../general/grammars.md) backed by a model: each choice is filtered and scored against the facts about the planet, and the facts that each chosen phrase uses are added to the model | [Dias, Improv](https://www.procjam.com/tutorials/en/improv/) |

## Adopted references

- `7` [Improv](https://www.procjam.com/tutorials/en/improv/) (Bruno Dias, PROCJAM tutorial; Developer): the library written for Voyageur: grammars, tags, the model, reincorporation, the mismatch filter and salience scores. **Start here.**
- `6` [Text in spaaaace: FTL, Out There, Voyageur](https://blog.zarfhome.com/2017/02/text-in-spaaaace-ftl-out-there-voyageur) (Andrew Plotkin, 12 February 2017; Analysis): what Voyageur's planet descriptions look like in play, and why they read as flat, next to two games whose text isn't generated.

## How it works

Improv as Dias's tutorial describes it, and Voyageur's descriptions as Plotkin saw them in 2017.

The demo below writes its own planets with a small engine written from the tutorial, not Improv's code. Voyageur's grammar and filters aren't public, so its scores are the demo's own; its last step shows Plotkin's point about what the text is for.

<div class="demo" data-demo="improv-planets" data-step="4" data-steps="1-7" markdown>

[Interactive demo: planet descriptions from a grammar backed by a model, steps 1 to 7](../../demos/improv-planets.html#step=4&steps=1-7)

</div>

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | A planet has independent factors, such as its ecology, its ideology and its economy, and its description has to touch on all of them. Plotkin saw sentences and details chosen from general statistics about the planet, and special features such as religious centres, alien satellites and universities | Model of the subject | Developer, Analysis | [Dias, Improv](https://www.procjam.com/tutorials/en/improv/), [Plotkin, 2017](https://blog.zarfhome.com/2017/02/text-in-spaaaace-ftl-out-there-voyageur) |
| 2 | A grammar is a set of rules. Each rule holds groups, and each group has a list of tags and a list of phrases; phrases contain directives that point at other rules | [Grammars](../../general/grammars.md) | Developer | [Dias, Improv](https://www.procjam.com/tutorials/en/improv/) |
| 3 | To expand a rule, Improv first filters its groups against the model of what is being described, then pools the phrases of the groups that remain and picks one at random, and expands its directives | Filtering, then a random choice | Developer | [Dias, Improv](https://www.procjam.com/tutorials/en/improv/) |
| 4 | Tags are lists, such as `['type', 'military']`, so they form a hierarchy. With reincorporation on, the tags of every phrase used are added to the model, and the mismatch filter then drops any group with a tag that contradicts it: same first element, different rest. This "stops Improv from contradicting itself" | Consistency by tags | Developer | [Dias, Improv](https://www.procjam.com/tutorials/en/improv/) |
| 5 | Other filters don't drop groups but return positive or negative numbers, which add up to a salience score; Improv chooses by that score. Voyageur uses "a complex 'secret sauce' of filtering methods". The tutorial names two of their aims: breadth of description, by tags that weren't used yet, and specificity, by text that is tied to rare conditions | Ranking by salience | Developer | [Dias, Improv](https://www.procjam.com/tutorials/en/improv/) |
| 6 | A model can also be made ahead of time by some other method and passed in, and kept after generating, to write more text about the same subject with the same tags | Model reuse | Developer | [Dias, Improv](https://www.procjam.com/tutorials/en/improv/) |

## Lessons

What other generators can learn from this one. Lessons that no rule covers yet name the page they belong to.

| Lesson | Related rules | Source |
| --- | --- | --- |
| Keep generated text consistent with itself: add the tags of each phrase used to the model, and drop phrases whose tags contradict it | [`DIAL-8`](../../specific/dialogue-and-text/README.md#DIAL-8) | [Dias, Improv](https://www.procjam.com/tutorials/en/improv/) |
| Score candidates instead of only filtering them, so that the most fitting phrase usually wins and something always fits | [`DIAL-3`](../../specific/dialogue-and-text/README.md#DIAL-3) | [Dias, Improv](https://www.procjam.com/tutorials/en/improv/) |
| Tie descriptions to what the player can act on: varied text that never helps the player gets skipped, because the market screen and the action buttons already say what matters | [`DIAL-6`](../../specific/dialogue-and-text/README.md#DIAL-6) | [Plotkin, 2017](https://blog.zarfhome.com/2017/02/text-in-spaaaace-ftl-out-there-voyageur) |
| Describe a generated thing from a model of it, made first, and let the text read the model: then the same facts can drive the game and several texts | [`DIAL-8`](../../specific/dialogue-and-text/README.md#DIAL-8) | [Dias, Improv](https://www.procjam.com/tutorials/en/improv/) |

## Open-source implementations

- `6` [Improv](https://improv.readthedocs.io/en/latest/intro.html) (Bruno Dias; Official): the documentation of the JavaScript library, which uses a world model and filters to change which phrases are considered, with its filtering API.

## Tutorials and further reading

- `6` [Bowls of Oatmeal and Text Generation](https://emshort.blog/2016/09/21/bowls-of-oatmeal-and-text-generation/) (Emily Short, 2016): why generated text that is endlessly varied can still bore, unless it is connected to something mechanical.
- `5` [Voyageur](https://brunodias.itch.io/voyageur) (Bruno Dias, itch.io; Official data): the game's page, with its platforms and price.
