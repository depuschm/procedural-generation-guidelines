# General guidelines

Foundations and techniques that apply to any generator, whatever it makes. Guidance for one kind of content in [`../specific`](../specific/README.md) builds on these files, and the [examples](../examples/README.md) show them at work in real games.

## Topics

- [Learning paths](learning-paths.md): which idea needs which, and in what order to learn them: a short path for everybody, then one each for worlds, levels, stories, living things and sound.
- [Taxonomy](taxonomy.md): what generators make (the Hendrikx pyramid), how they behave (online or offline, constructive or generate-and-test, …) and how to judge their output (expressive range, the oatmeal problem).
- [Randomness and seeds](randomness.md): seeded generators, hashing by coordinates, determinism across platforms and versions, seeds as a feature.
- [Noise](noise.md): value, Perlin, simplex and cellular noise, octaves, ridged noise and domain warping.
- [Density functions](density-functions.md): generators that are a function of position, built as a graph of modules, and the passes that must look at neighbours instead.
- [Cellular automata](cellular-automata.md): grids that update from their neighbours: cave generation with the 4-5 rule, birth and survival rules, smoothing, falling sand, and chunked worlds.
- [Sampling and Voronoi](sampling.md): placing points evenly with jittered grids and Poisson-disc sampling, blue noise, Voronoi cells, Delaunay triangles, Lloyd relaxation and cell graphs.
- [Constraint solving](constraint-solving.md): Wave Function Collapse, model synthesis, Wang tiles and answer set programming, with contradictions, backtracking and restarts.
- [Grammars](grammars.md): L-systems and the turtle, shape grammars for buildings, graph grammars for levels, and text grammars such as Tracery.
- [Agents and random walks](agents.md): drunkard's walks and diggers that carve caves and dungeons, maze algorithms and the textures they leave, rooms and mazes, and agents that shape terrain.
- [Search-based and evolutionary](search-based.md): searching a space of candidates with an evaluation function: representations, evolutionary algorithms, constraints, costs, and quality-diversity algorithms such as MAP-Elites.
- [Simulation](simulation.md): hydraulic and thermal erosion, tectonic uplift, wind and rain, plant growth and simulated histories, and when to simulate instead of using noise.
- [Machine learning](machine-learning.md): generators that learn from existing content: Markov chains, neural networks, GANs, language models, reinforcement learning and learned world models, and the data they need.
- [Showcase](showcase.md): the most beautiful places to see and learn procedural generation: explainers, generators to play with, videos, games and generative art.
- [Reading list](reading-list.md): books, interactive explainers, talks, papers and communities.
