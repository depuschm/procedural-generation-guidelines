# Roadmap

Plans that the maintainer has decided on but not scheduled. Read this before adding a new kind of content or a new section to the website.

## Now: more demos

Keep adding demos for the techniques and content types, one idea per step, each following its sources ([demos/README.md](../demos/README.md)). The "Demo ideas" in the [showcase](../general/showcase.md#demo-ideas) list candidates.

## Next: content beyond worlds

The content types cover the game space layer of the [Hendrikx pyramid](../general/taxonomy.md) best. More will follow from every layer, not only world generation: for example procedural animation, textures, sound and music, behaviour, puzzles, and content derived from play.

- **Content types** stay grouped by the layer of the pyramid they belong to ([specific/README.md](../specific/README.md)). Check the layer against the Hendrikx survey when you add one. Procedural animation, for example, probably belongs with game bits, next to behaviour.
- **Examples** stay grouped by genre ([examples/README.md](../examples/README.md)), whatever they generate. Their one-line description says what that is, such as animation or music. Something that isn't a game, such as a tool or a film's pipeline, goes in the "Tools and other media" group, which starts with Obsidian, a level generator for Doom.

## Next: families of games

A game often has many descendants, and each one changes something in how content is generated: it adds a step, drops one, or uses a different algorithm altogether. That isn't always an improvement, so describe the change, not its worth. Show these lines of descent as tables: each game, the year, what it descends from, what it changed in generation, and a source for that claim. Two families exist: Rogue's descendants on the [Rogue](../examples/rogue/README.md) page, and Elite's family on the [Elite](../examples/elite/README.md) page. [Families of games](../examples/families.md) draws them as one tree, generated from the data. A later step could make the tree interactive. Add other families where sources say what was borrowed. Only claim that one game took something from another when a source says so: No Man's Sky, for example, stays out of Elite's family because its source says only that its creator played Elite.

The goal is one family tree of procedural generation across many games. It is really a web, since a game can borrow from several ancestors. To get there without rewriting tables later:

- **Keep the links as data**, one file with a row per link: the game, its year, the ancestor, what it changed in generation, the evidence and the source.
- **Generate the views from it:** the family table on each game's page, and the whole tree as a diagram on the website, perhaps an interactive one.
- **Check it** like the rules: every link has a source, and every ancestor exists.

## Later: experiments

Once there are many more demos, the project will add **experiments**: new work that combines the demos and what the guidelines describe into something new, and larger, more complete demos, such as a whole world made of terrain, caves, rivers, vegetation and towns together. There's no date yet.

Experiments are a different kind of thing from demos:

| | Demos | Experiments |
| --- | --- | --- |
| Purpose | Show one technique from its sources, step by step | Try something new by combining techniques and results |
| Faithfulness | Follow their sources and list every difference in the footer | Original work; say which demos, rules and sources they build on |
| Where | `demos/`, embedded in guideline pages | Their own folder and **their own section of the website** |

To decide when the work starts, and record in a decision record ([docs/decisions](decisions/README.md)):

- **The section.** Probably a folder such as `experiments/` with an index page, and its own area on the website next to Demos, with a card on the home page (`AREA_ICONS` and the navigation in [scripts/build_site.py](../scripts/build_site.py)).
- **The contract.** Which demo rules experiments keep. Likely all of determinism, the state in the address, light and dark mode and the tests, but not "follow the source" or "one idea per step".
- **Shared code.** Every demo is one self-contained file with its own random number generator, noise and drawing code. Combining them is easier with shared modules, so decide whether experiments may import shared code or stay self-contained.
- **No new rules from experiments.** What an experiment teaches goes into `general/` or `specific/` only with a source, as everything else does.
