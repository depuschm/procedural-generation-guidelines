# Roadmap

Plans that the maintainer has decided on but not scheduled. Read this before adding a new kind of content or a new section to the website.

## Now: more demos

Keep adding demos for the techniques and content types, one idea per step, each following its sources ([demos/README.md](../demos/README.md)). The "Demo ideas" in the [showcase](../general/showcase.md#demo-ideas) list candidates.

## Next: content beyond worlds

The content types began with the game space layer of the [Hendrikx pyramid](../general/taxonomy.md), and every layer now has some: textures, meshes, animation, sound, and dialogue and text among game bits; cities, ecosystems, characters and their behaviour among game systems; quests, puzzles, game rules and content derived from play above them. More will follow from every layer, not only world generation.

- **Content types** stay grouped by the layer of the pyramid they belong to ([specific/README.md](../specific/README.md)). Check the layer against the Hendrikx survey when you add one. Procedural animation, for example, is with game bits. The survey splits behaviour: how game bits behave, such as breaking or exploding when hit, is a game bit, and the behaviour of characters and creatures is a game system, which is where [generated behaviour](../specific/behaviour/README.md) is.
- **Examples** stay grouped by genre ([examples/README.md](../examples/README.md)), whatever they generate. Their one-line description says what that is, such as animation or music. Something that isn't a game, such as a tool or a film's pipeline, goes in the "Tools and other media" group, which starts with Obsidian, a level generator for Doom.

## Later: experiments

Once there are many more demos, the project will add **experiments**: new work that combines the demos and what the guidelines describe into something new, and larger, more complete demos, such as a whole world made of terrain, caves, rivers, vegetation and towns together. There's no date yet.

Experiments are a different kind of thing from demos:

| | Demos | Experiments |
| --- | --- | --- |
| Purpose | Show one technique from its sources, step by step | Try something new by combining techniques and results |
| Faithfulness | Follow their sources and list every difference in the footer | Original work; say which demos, rules and sources they build on |
| Where | `demos/`, embedded in guideline pages | Their own folder and **their own section of the website** |

To decide when the work starts, and record in a decision record ([docs/decisions](decisions/README.md)):

- **The section.** Probably a folder such as `experiments/` with an index page, and its own area on the website next to Demos, with a card on the home page (`AREA_ICONS` and the navigation in [scripts/site_extras.py](../scripts/site_extras.py)).
- **The contract.** Which demo rules experiments keep. Likely all of determinism, the state in the address, light and dark mode and the tests, but not "follow the source" or "one idea per step".
- **Shared code.** Every demo is one self-contained file with its own random number generator, noise and drawing code. Combining them is easier with shared modules, so decide whether experiments may import shared code or stay self-contained.
- **No new rules from experiments.** What an experiment teaches goes into `general/` or `specific/` only with a source, as everything else does.
