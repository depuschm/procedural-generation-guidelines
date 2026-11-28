# Reading list

Books, explainers, talks, communities and papers about procedural generation, referenced as a whole. The topic pages link to specific chapters where they need them, and the [taxonomy](taxonomy.md) explains the terms.

> Entries are sorted by score from 1 to 10 ([criteria](../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

## Books

- `10` [Procedural Content Generation in Games](https://www.pcgbook.com/) (Shaker, Togelius and Nelson, Springer, 2016): the free textbook of the field, with one chapter per family of methods, from search, noise and grammars to answer set programming, mixed-initiative design and evaluation. The site also has the slides of the 2013 course at the IT University of Copenhagen. **Start here.**
- `9` [The Algorithmic Beauty of Plants](https://algorithmicbotany.org/papers/#abop) (Prusinkiewicz and Lindenmayer, Springer-Verlag, 1990): the defining book on L-systems for modelling plants, free as PDF chapters.
- `8` [Artificial Intelligence and Games, 2nd edition](https://gameaibook.org/) (Yannakakis and Togelius, Springer, 2025): the textbook on AI in games, with sections on playing games, generating them and modelling players. The site links a free PDF.
- `7` [The Nature of Code](https://natureofcode.com/) (Daniel Shiffman): free to read online under a Creative Commons licence, with chapters on randomness and Perlin noise, cellular automata, fractals and evolutionary computing.
- `7` [Procedural Generation in Game Design](https://www.routledge.com/Procedural-Generation-in-Game-Design/Short-Adams/p/book/9781498799195) (Short and Adams, editors, A K Peters/CRC Press, 2017): chapters by many experts on how procedural generation is implemented and used in games, from random maps onwards. Paid.
- `6` [Procedural Storytelling in Game Design](https://www.routledge.com/Procedural-Storytelling-in-Game-Design/Short-Adams/p/book/9781138595309) (Short and Adams, editors, A K Peters/CRC Press, 2019): the companion collection, on how characterisation, world-building, theme and atmosphere work in system-driven stories. Paid.
- `6` [Texturing and Modeling: A Procedural Approach, 3rd edition](https://shop.elsevier.com/books/texturing-and-modeling/ebert/978-1-55860-848-1) (Ebert, Musgrave, Peachey, Perlin and Worley, 2003): the classic graphics book on procedural textures, noise and fractal terrain, with material on noise by Ken Perlin himself. Paid.
- `6` [Mazes for Programmers](https://pragprog.com/titles/jbmaze/mazes-for-programmers/) (Jamis Buck, Pragmatic Bookshelf, 2015): a dozen maze algorithms, from binary tree and sidewinder to Wilson's and Eller's, with Ruby code. Paid.

## Essays and interactive explainers

- `9` [So you want to build a generator…](https://galaxykate0.tumblr.com/post/139774965871/so-you-want-to-build-a-generator) (Kate Compton, 2016): how to plan a generator from its good and bad properties, the main families of methods, the ways generators fail, and the 10,000 bowls of oatmeal problem.
- `8` [Red Blob Games](https://www.redblobgames.com/) (Amit Patel): interactive explainers on maps, grids and noise. For generation, start with [Making maps with noise functions](https://www.redblobgames.com/maps/terrain-from-noise/), the [Voronoi maps tutorial](https://www.redblobgames.com/x/2022-voronoi-maps-tutorial/) and the paintable [mapgen4](https://www.redblobgames.com/maps/mapgen4/) generator.
- `8` [Inigo Quilez: articles](https://iquilezles.org/articles/): short, precise articles on procedural noise, such as fractal Brownian motion, noise derivatives, domain warping and Voronoise, and on signed distance functions and raymarched terrain.
- `7` [The Book of Shaders: Noise](https://thebookofshaders.com/11/) (Patricio Gonzalez Vivo and Jen Lowe): value, gradient and simplex noise in fragment shaders, followed by [Fractal Brownian Motion](https://thebookofshaders.com/13/): octaves, lacunarity and gain, turbulence, ridges and domain warping.
- `7` [Boris the Brave: all posts](https://www.boristhebrave.com/all-posts/): in-depth posts on procedural generation, such as how the dungeons of The Binding of Isaac and of NetHack's Gnomish Mines are made, Wave Function Collapse, tilings and Voronoi grids.
- `6` [Pseudorandom Noise](https://catlikecoding.com/unity/tutorials/pseudorandom-noise/) (Jasper Flick, Catlike Coding): a Unity tutorial series from hashing to value, Perlin, Voronoi and simplex noise.

## Talks

- `8` [Practical Procedural Generation for Everyone](https://www.youtube.com/watch?v=WumyfLEa6bU) (Kate Compton, GDC 2017, 31 minutes): a fast catalogue of methods, what each is good for and what it costs, and cheap ways to make any generator's output better.
- `6` [Procedural Map Generation Techniques](https://www.youtube.com/watch?v=TlLIOgWYVpI) (Herbert Wolverson, Roguelike Celebration): a conference talk on techniques for generating roguelike maps.

## Communities and events

- `7` [PCG Workshop](https://www.pcgworkshop.com/): the yearly research workshop on procedural content generation, held with the [Foundations of Digital Games (FDG)](https://www.pcgworkshop.com/cfp.php) conference. Its [past workshops](https://www.pcgworkshop.com/archive.php) go back to 2010, and it keeps a paper database.
- `6` [PROCJAM](https://www.procjam.com/): a friendly community that holds jams to "make something that makes something", with tutorials, free art packs, the Seeds zine and recorded talks.
- `6` [Roguelike Celebration](https://www.roguelike.club/): a yearly, community-run weekend of talks on roguelikes, procedural generation and game design, with past talks on YouTube.
- `6` [RogueBasin: articles](https://www.roguebasin.com/index.php/Articles): the roguelike developers' wiki, with dozens of articles on dungeon and cave generation, such as binary space partitioning, cellular automata and random-walk caves.

## Papers and surveys

- `9` [Procedural Content Generation for Games: A Survey](https://atlarge-research.com/pdfs/2013-hendrikx-procedural.pdf) (Hendrikx, Meijer, Van der Velden and Iosup, 2013): the six layers of game content, from game bits to derived content, and the methods used for each.
- `9` [Search-based Procedural Content Generation: A Taxonomy and Survey](https://julian.togelius.com/Togelius2011Searchbased.pdf) (Togelius, Yannakakis, Stanley and Browne, 2011): the first taxonomy of how generators behave, and a survey of search-based generation.
- `9` [Analyzing the Expressive Range of a Level Generator](https://dl.acm.org/doi/pdf/10.1145/1814256.1814260) (Smith and Whitehead, 2010): how to see what a generator tends to make, by plotting thousands of its levels on two metrics.
- `8` [WaveFunctionCollapse is Constraint Solving in the Wild](https://dl.acm.org/doi/pdf/10.1145/3102071.3110566) (Karth and Smith, FDG 2017): Wave Function Collapse explained in the terms of constraint solving, and compared with an answer set programming version.
- `8` [Procedural Content Generation via Machine Learning (PCGML)](https://arxiv.org/abs/1702.00539) (Summerville et al., 2017, revised 2018): a survey of generating game content with models trained on existing content, from Markov chains to neural networks.
- `6` [Procedural Content Generation: Goals, Challenges and Actionable Steps](https://julian.togelius.com/Togelius2013Procedural.pdf) (Togelius et al., Dagstuhl Follow-Ups 6, 2013): three grand goals for the field, nine research challenges and five first steps.
- `5` [Procedural Content Generation in Games: A Survey with Insights on Emerging LLM Integration](https://arxiv.org/abs/2410.15644) (Maleki and Zhao, 2024): a recent survey of search-based, machine learning, noise-based and large language model methods, compared by content type and date.
