# General guidelines

Foundations and techniques that apply to any generator, whatever it makes. Guidance for one kind of content in [`../specific`](../specific/README.md) builds on these files, and the [examples](../examples/README.md) show them at work in real games.

## Topics

- [Taxonomy](taxonomy.md): what generators make (the Hendrikx pyramid), how they behave (online or offline, constructive or generate-and-test, …) and how to judge their output (expressive range, the oatmeal problem).
- [Randomness and seeds](randomness.md): seeded generators, hashing by coordinates, determinism across platforms and versions, seeds as a feature.
- [Noise](noise.md): value, Perlin, simplex and cellular noise, octaves, ridged noise and domain warping.
- [Density functions](density-functions.md): generators that are a function of position, built as a graph of modules, and the passes that must look at neighbours instead.
- [Reading list](reading-list.md): books, interactive explainers, talks, papers and communities.
