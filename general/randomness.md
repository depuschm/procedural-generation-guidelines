<!-- rule-prefix: SEED -->
# Seeds and randomness

Scope: where a generator gets its random numbers, and how to keep its output reproducible. It covers seeds, pseudo-random number generators (PRNGs), hash functions used as random number sources, and determinism across runs, platforms and versions. Smooth, coherent noise built on these hashes is covered in [noise](noise.md).

> Entries are sorted by score from 1 to 10 ([criteria](../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

## Adopted references

- `8` [Math for Game Programmers: Noise-Based RNG](https://www.gdcvault.com/play/1024365/Math-for-Game-Programmers-Noise) (Squirrel Eiserloh, GDC 2017, free video): compares stateful RNGs with noise functions, and argues that a position-based noise (hash) function should replace the generator in most game code, because it gives unordered access, easy reseeding, record and playback, and lock-free parallel use. **Start here.**
- `8` [PCG, A Family of Better Random Number Generators](https://www.pcg-random.org/) (Melissa O'Neill): small, fast and statistically good generators, with multiple streams and jump-ahead.
- `8` [xoshiro / xoroshiro generators and the PRNG shootout](https://prng.di.unimi.it/) (David Blackman and Sebastiano Vigna): recommends xoshiro256++ for 64-bit and xoshiro128++ for 32-bit output, provides jump functions for non-overlapping streams, and recommends SplitMix64 to turn a 64-bit seed into a generator state.
- `8` [Hash Functions for GPU Rendering](https://jcgt.org/published/0009/03/02/) (Mark Jarzynski and Marc Olano, JCGT 2020, open access): tests over 100 hash functions for quality and speed. It recommends pcg3d and pcg4d for multidimensional input and output, and xxhash32 for 3D input with one output.
- `8` [Floating-Point Determinism](https://randomascii.wordpress.com/2013/07/16/floating-point-determinism/) (Bruce Dawson, 2013, updated 2023): what makes the same floating-point code give different results: compiler settings, FMA, x87 versus SSE, maths libraries, CPUs and compiler versions.
- `7` [SquirrelNoise5.hpp](http://eiserloh.net/noise/SquirrelNoise5.hpp) (Squirrel Eiserloh): the talk's code, updated to version 5. It hashes 1D to 4D integer positions plus a seed into 32 well-mixed bits. The header explains why it is stateless and order-independent, and warns that many bit-noise functions found online are badly biased.
- `7` [Reproducibility](https://rust-random.github.io/book/crate-reprod.html) (The Rust Rand Book): a clear policy on which generators and distributions give the same values across platforms and releases, and how to test that with test vectors.
- `7` [Fast splittable pseudorandom number generators](https://doi.org/10.1145/2714064.2660195) (Guy Steele, Doug Lea and Christine Flood, OOPSLA 2014): the paper that introduces SplitMix, a fast generator that can split into independent child generators.
- `6` [Parallel random numbers: as easy as 1, 2, 3](https://doi.org/10.1145/2063384.2063405) (John Salmon and others, SC 2011): counter-based generators such as Philox, where each output is a keyed function of a counter, so any element can be computed directly.

## How it works

A seeded PRNG holds a state and steps it forward, so each value depends on how many values were drawn before it. That is fine inside one closed unit of work, such as one dungeon floor, but it ties the result to the order of generation. A hash or counter-based generator instead computes each value directly from its inputs: the seed plus a position, an index or a name. The value for chunk (1000, −3) is then the same whether that chunk is generated first, last or twice, on any thread.

Most generators combine both. One world seed is hashed together with stable keys, such as a system name and coordinates, into sub-seeds. Each sub-seed then drives either a stateless hash (for terrain sampled at a position) or a small local PRNG (for sequential choices inside one room or one run).

The demo below keeps its seed in the page address, so a copied link reproduces the same terrain. Its "Jump to x = 1,000,000" button generates a column far from the origin without generating anything in between, which only a stateless, position-based function can do. Step 12 shows a pass that a pure point function can't do on its own: placing materials by looking at the neighbouring cells.

<div class="demo" data-demo="terrain-pipeline" data-step="12" markdown>

[Interactive demo: a world from one function, step 12](../demos/terrain-pipeline.html#step=12)

</div>

Determinism also has to survive new compilers, new platforms and new versions of the game. The engines of the C++ standard library, such as `std::mt19937`, are specified exactly, but its distributions, many language runtimes' default generators, and floating-point maths are not. And any change to the generator itself changes every seed's world.

## Techniques

| Technique | What it does | Good for | Source |
| --- | --- | --- | --- |
| Stateful PRNG | Steps an internal state; the n-th value depends on the n − 1 values before it | Sequential choices inside one unit, such as one level or one run | [PCG](https://www.pcg-random.org/) |
| Jumpable or multi-stream PRNG | Skips ahead in constant time, or selects one of many streams, to give non-overlapping sequences | Several systems that each need their own sequence from one seed | [Blackman and Vigna](https://prng.di.unimi.it/) |
| Splittable PRNG (SplitMix) | Splits a generator into independent children | Recursive or parallel generation, such as subdividing a world | [Steele, Lea and Flood](https://doi.org/10.1145/2714064.2660195) |
| Counter-based PRNG (Philox) | Computes each output as a keyed function of a counter, with no state between calls | Random access and parallel generation; standard in C++26 as `std::philox_engine` | [cppreference, philox_engine](https://en.cppreference.com/cpp/numeric/random/philox_engine) |
| Noise-based RNG (coordinate hash) | Hashes a position or index plus a seed into random bits | Infinite or chunked worlds, where generation order must not matter | [Eiserloh, GDC 2017](https://www.gdcvault.com/play/1024365/Math-for-Game-Programmers-Noise) |
| Seed sequence | Mixes a user seed with counters or keys into well-spread generator states | Turning one world seed into many independent sub-seeds | [NumPy, Parallel random number generation](https://numpy.org/doc/stable/reference/random/parallel.html) |

## Key rules

### Seeding

- `10` `SEED-1` **Derive every random decision in generation from the world seed.** The seed, together with the generator version, must be enough to rebuild the world exactly, so players can share it and you can reproduce bug reports. ([Mojang, Speedrunning Minecraft](https://www.minecraft.net/en-us/article/speedrunning-minecraft), [Eiserloh, Noise-Based RNG](https://www.gdcvault.com/play/1024365/Math-for-Game-Programmers-Noise))
- `9` `SEED-2` **Never call the platform's global random generator inside generation code.** JavaScript's `Math.random()` can't be seeded at all, and `UnityEngine.Random` is one static state that is seeded from the operating system and shared by all code, so any other draw shifts your sequence; pass an explicit generator or hash instead. ([MDN, Math.random()](https://developer.mozilla.org/en-US/docs/Web/JavaScript/Reference/Global_Objects/Math/random), [Unity 6.6, Random](https://docs.unity.com/en-us/engine/6000.6/script-reference/unityengine/random))
- `9` `SEED-3` **Derive sub-seeds from the world seed and stable keys, not from the order of generation.** Hash the world seed with a system name and the chunk, level or object coordinates, so a place is the same whether it was generated first or last, and adding a new system doesn't shift the others. ([SquirrelNoise5](http://eiserloh.net/noise/SquirrelNoise5.hpp), [NumPy, Parallel random number generation](https://numpy.org/doc/stable/reference/random/parallel.html), [Unity Mathematics 1.3, Random.CreateFromIndex](https://docs.unity3d.com/Packages/com.unity.mathematics@1.3/api/Unity.Mathematics.Random.html))
- `7` `SEED-4` **Mix every seed through a good hash before you use it.** Small or adjacent seeds such as 12345 and 12346 can give similar streams; a seed sequence or SplitMix64 spreads them over the whole state. ([NumPy, Parallel random number generation](https://numpy.org/doc/stable/reference/random/parallel.html), [Blackman and Vigna](https://prng.di.unimi.it/))

### Generators and hashes

- `8` `SEED-5` **Prefer stateless, position-based randomness for anything generated on demand.** A hash of seed and position gives random access, no dependence on generation order and lock-free parallelism; keep stateful generators for sequential choices inside one unit. ([Eiserloh, Noise-Based RNG](https://www.gdcvault.com/play/1024365/Math-for-Game-Programmers-Noise), [Salmon and others, Parallel random numbers](https://doi.org/10.1145/2063384.2063405))
- `7` `SEED-6` **Use a documented, tested generator or hash family, not ad hoc bit mixing.** PCG, xoshiro256++ or xoshiro128++, SplitMix64 for seeding, and pcg3d, pcg4d or xxhash32 for coordinates are fast and tested; many hash snippets found online are badly biased. ([PCG](https://www.pcg-random.org/), [Blackman and Vigna](https://prng.di.unimi.it/), [Jarzynski and Olano](https://jcgt.org/published/0009/03/02/), [SquirrelNoise5](http://eiserloh.net/noise/SquirrelNoise5.hpp))

### Determinism across platforms and versions

- `9` `SEED-7` **Own the code of your generator and of every distribution you use.** C++ engines such as `std::mt19937` give the same output everywhere, but the standard distributions don't, and Microsoft's `std::uniform_int_distribution` changed its output between Visual Studio 17.4 and 17.5; .NET's `System.Random` and most of Python's `random` module may also change between versions. ([cppreference, Pseudo-random number generation](https://en.cppreference.com/cpp/numeric/random), [P2059R0, Make Pseudo-random Numbers Portable](https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2020/p2059r0.pdf), [microsoft/STL issue 3541](https://github.com/microsoft/STL/issues/3541), [.NET, Random class](https://learn.microsoft.com/en-us/dotnet/api/system.random), [Python, Notes on reproducibility](https://docs.python.org/3/library/random.html#notes-on-reproducibility))
- `9` `SEED-8` **Version the generator, and store the version with every seed.** Any change to the generator changes every seed's world: when Mojang replaced the world-generation random number generator in snapshot 21w41a, it told players to "expect all worlds to look different". ([Mojang, Minecraft Snapshot 21w41a](https://www.minecraft.net/en-us/article/minecraft-snapshot-21w41a))
- `8` `SEED-9` **Make random decisions with integer arithmetic, and keep floating point for shapes.** Floating-point results can change with compiler flags, FMA, CPU and maths library, and types whose size depends on the platform, such as Rust's `usize`, change results between 32-bit and 64-bit targets. ([Dawson, Floating-Point Determinism](https://randomascii.wordpress.com/2013/07/16/floating-point-determinism/), [Rust Rand Book, Reproducibility](https://rust-random.github.io/book/crate-reprod.html))
- `7` `SEED-10` **Keep the old generator when old seeds must keep producing the same world.** Freeze it behind the stored version instead of fixing it in place, as NumPy keeps its legacy `RandomState` stream unchanged and Python keeps a backward-compatible seeder. ([NumPy, NEP 19](https://numpy.org/neps/nep-0019-rng-policy.html), [Python, Notes on reproducibility](https://docs.python.org/3/library/random.html#notes-on-reproducibility))
- `7` `SEED-11` **Pin the exact versions of your random and noise libraries, and treat an upgrade as a generator change.** Rand's `StdRng` and `SmallRng` may change values in any release and other items in minor releases, and Abseil's generators promise the same sequence only within one process. ([Rust Rand Book, Reproducibility](https://rust-random.github.io/book/crate-reprod.html), [Abseil, Random library](https://abseil.io/docs/cpp/guides/random))

### Shares

- `6` `SEED-14` **Deal from a shuffled list when every result must stay close to planned shares.** Fill a list with the planned number of each kind, such as room types or pieces, shuffle it with the seeded generator and deal from it; independent rolls drift from the plan and allow long droughts. Slay the Spire fills each act's map this way, from shares for shops, rest sites, events and elites, and the Tetris "7-bag" never lets more than 12 pieces pass between two I pieces. ([sts_map_oracle, lib.rs](https://github.com/Ru5ty0ne/sts_map_oracle/blob/master/src/lib.rs), [Tetris Wiki, Random Generator](https://tetris.wiki/Random_Generator))

### Seeds as a feature

- `6` `SEED-12` **Show the seed, and let players enter and share it.** A shared seed lets players play the same world, which supports set-seed challenges such as Minecraft's set-seed speedrun categories. ([Mojang, Speedrunning Minecraft](https://www.minecraft.net/en-us/article/speedrunning-minecraft))
- `5` `SEED-13` **Give every player the same seed for a daily or weekly challenge.** Slay the Spire's Daily Climb uses one seed for everyone, so players can compare their results on the same choices. ([Mega Crit, Weekly Patch 14](https://steamcommunity.com/games/646570/announcements/detail/1667893138240704350))

## How to check

- `7` [Abseil Random library: generator stability](https://abseil.io/docs/cpp/guides/random): explains why "same seed, same output" must be tested across separate processes and builds, not only within one run. Determinism test: generate the same seeds twice in two processes and compare a hash of the full output. Checks `SEED-1` and `SEED-2`.
- `7` [Jest snapshot testing](https://jestjs.io/docs/snapshot-testing) (Jest 30): golden-seed test. Store the output, or a hash of it, for a few fixed seeds as committed snapshot files; the test fails when the output changes, and an intended change is accepted with `jest --updateSnapshot` in the same commit as a generator version bump. Run it in CI on every target platform and compiler. Checks `SEED-8`, `SEED-7` and `SEED-9`.
- `7` [Rust Rand Book: Reproducibility, Testing](https://rust-random.github.io/book/crate-reprod.html): test each generator and sampling function against a fixed vector of expected values, which catches a library upgrade that changed values. Checks `SEED-11`.
- `6` [insta](https://insta.rs/docs/): the same golden-seed snapshot test for Rust. Checks `SEED-8`.

## Tools and libraries

- `7` [NumPy parallel random number generation](https://numpy.org/doc/stable/reference/random/parallel.html) (NumPy 2.5): `SeedSequence` spawning, which mixes a user seed with counters into independent streams.
- `6` [Unity.Mathematics.Random](https://docs.unity3d.com/Packages/com.unity.mathematics@1.3/api/Unity.Mathematics.Random.html) (Unity Mathematics 1.3.2): a seedable xorshift generator stored in a 32-bit struct, with `CreateFromIndex` to hash an index into a separate generator per entity, job or chunk; use it instead of the global `UnityEngine.Random`.
- `6` [std::philox_engine](https://en.cppreference.com/cpp/numeric/random/philox_engine) (C++26): a counter-based engine in the C++ standard library.
- `5` [Java SplittableRandom](https://docs.oracle.com/en/java/javase/21/docs/api/java.base/java/util/SplittableRandom.html) (Java 21): a splittable generator whose `split()` gives an independent child generator for a subtask.

## Used in

| Example | How it uses this | Source |
| --- | --- | --- |
| [Minecraft](../examples/minecraft/README.md) | Java Edition snapshot 21w41a (on the way to 1.18) replaced the world-generation random number generator, which moved everything in every seed's world | [Mojang, Minecraft Snapshot 21w41a](https://www.minecraft.net/en-us/article/minecraft-snapshot-21w41a) |
| [Minecraft](../examples/minecraft/README.md) | Data-pack noise settings keep a `legacy_random_source` switch that selects the generator from before 1.18; according to the wiki, the vanilla Nether and End still use it | [Minecraft Wiki, Noise settings](https://minecraft.wiki/w/Noise_settings) |
| [Minecraft](../examples/minecraft/README.md) | The same seed gives the same world, which set-seed speedrun categories rely on | [Mojang, Speedrunning Minecraft](https://www.minecraft.net/en-us/article/speedrunning-minecraft) |
| [Caves of Qud](../examples/caves-of-qud/README.md) | Since July 2020, a die roll can name a randomizer channel, which gives a consistent series for that channel and the world seed; since May 2021, the world seed is shown under Game Info (Developer) | [Freehold Games, Tomb of the Eaters patch notes](https://freeholdgames.itch.io/cavesofqud/devlog/162886/the-tomb-of-the-eaters-is-here), [Freehold Games, Feature Friday, May 7, 2021](https://freeholdgames.itch.io/cavesofqud/devlog/251161/feature-friday-may-7-2021) |
| [Diablo](../examples/diablo/README.md) | A game seed from the clock gives one seed per level at the start of a game, a level is generated again from its seed on every visit, and saves and network messages rebuild every item from its own seed (Analysis, 1.09) | [Devilution, multi.cpp](https://github.com/diasurgical/devilution/blob/master/Source/multi.cpp), [Devilution, pack.cpp](https://github.com/diasurgical/devilution/blob/master/Source/pack.cpp) |
| [Elite](../examples/elite/README.md) | Builds eight galaxies of 256 systems from three 16-bit seeds stepped like a Tribonacci sequence, four steps per system, and makes the next galaxy's seeds by rotating every seed byte one bit to the left (Analysis, 6502 versions) | [Moxon, Twisting the system seeds](https://elite.bbcelite.com/deep_dives/twisting_the_system_seeds.html) |
| [Rogue](../examples/rogue/README.md) | Seeds one generator from the clock plus the process ID and uses it for both generation and play; only wizard mode can set the seed (Developer, source code of 5.4.4) | [Rogue 5.4.4, main.c](https://github.com/Davidslv/rogue/blob/master/main.c) |
| [NetHack](../examples/nethack/README.md) | Uses ISAAC64 seeded from the operating system, and reseeds both its main and its display generator before and after making each level, when the seed source can't be guessed, so that players can't predict levels (Developer, 5.0.0) | [NetHack 5.0.0, rnd.c](https://github.com/NetHack/NetHack/blob/NetHack-5.0.0_Released/src/rnd.c), [mklev.c](https://github.com/NetHack/NetHack/blob/NetHack-5.0.0_Released/src/mklev.c) |
| [Slay the Spire](../examples/slay-the-spire/README.md) | Starts several of its random generators in the same state from the run's seed, so their results are linked and can be predicted from one another (Analysis) | [ForgottenArbiter, Correlated Randomness](https://forgottenarbiter.github.io/Correlated-Randomness/) |
| [Cogmind](../examples/cogmind/README.md) | Derives a seed for every map from one world seed when the world is created, because maps are generated only when the player arrives and players visit them in different orders (Developer, 2017) | [Ge, Working with Seeds](https://www.gridsagegames.com/blog/2017/05/working-seeds/) |
| [Angband](../examples/angband/README.md) | Uses the WELL1024a generator for most of the game's randomness (Developer, source code of 4.2.6) | [Angband 4.2.6, z-rand.c](https://github.com/angband/angband/blob/4.2.6/src/z-rand.c) |
| [Starbound](../examples/starbound/README.md) | A star system's X and Y coordinates, with a planet's orbit number, work as the seed, so the same coordinates give the same planet in every game; players share coordinates rather than seeds, and scripts can read a 64-bit seed for each planet (Wiki, 1.4) | [Starbounder, Navigation: Coordinates](https://starbounder.org/Navigation#Coordinates), [Starbounder, Lua celestial table](https://starbounder.org/Modding:Lua/Tables/Celestial) |
| [Dead Cells](../examples/dead-cells/README.md) | The seed has been shown on the map since 2017 so that players can report broken levels; the Daily Run gave everyone the same level and loot each day, and Custom Mode's fixed seed turns the lore rooms off (Official data, Wiki) | [Patch notes, update 3](https://deadcells.com/patchnotes/3), [Dead Cells Wiki, Custom Mode](https://deadcells.wiki.gg/wiki/Custom_Mode) |
| [RimWorld](../examples/rimworld/README.md) | The world seed reproduces the land, rivers and mountains but not the roads or faction bases, and since Beta 18 a save stores the planet itself instead of its seed (Wiki, Developer) | [RimWorld Wiki, World generation](https://rimworldwiki.com/wiki/World_generation#Create_world), [Ludeon, Beta 18 notes](https://ludeon.com/blog/2017/11/rimworld-beta-18-a-world-of-story-is-released/) |
| [FTL](../examples/ftl/README.md) | A save keeps a seed for the sector map and a seed for each sector, drawn when the player enters it; version 1.6.1 replaced the platform's random functions with one generator for all platforms and keeps the old one for older saves (Analysis) | [FTL Profile Editor, SavedGameParser.java](https://github.com/Vhati/ftl-profile-editor/blob/master/src/main/java/net/blerf/ftl/parser/SavedGameParser.java) |
| [Deep Rock Galactic](../examples/deep-rock-galactic/README.md) | Each mission has a seed for its caves, minerals and enemies, and the weekly Deep Dives give every player the same three pre-seeded missions (Developer) | [Ghost Ship, Season 04 (2023)](https://steamcommunity.com/games/DeepRockGalactic/announcements/detail/3647400203330259572), [Ghost Ship, Deep Dives FAQ](https://steamcommunity.com/games/DeepRockGalactic/announcements/detail/1600390507851737552) |
| [Factorio](../examples/factorio/README.md) | Writes the seed, a 32-bit number, and all map settings out as the map exchange string: the game version, the settings and the seed, compressed, in base 64 between ">>>" and "<<<", and ended by a checksum | [Noise expressions, Auxiliary Docs](https://lua-api.factorio.com/latest/auxiliary/noise-expressions.html), [Factorio Wiki, Map exchange string format](https://wiki.factorio.com/Map_exchange_string_format) |
| [Left 4 Dead](../examples/left-4-dead/README.md) | Deals the kinds of boss event from a shuffled deck of three, Tank, Witch and Nothing, so that no kind comes twice in a row | [Booth, AIIDE 2009](https://steamcdn-a.akamaihd.net/apps/valve/2009/ai_systems_of_l4d_mike_booth.pdf) |
| [Shadows of Doubt](../examples/shadows-of-doubt/README.md) | A city's seed doesn't survive updates: a change to the game's data, such as a new piece of furniture, can change other parts of a city from the same seed, so a save depends on its stored city file | [Jefferies, DevBlog 36](https://colepowered.com/shadows-of-doubt-devblog-36-a-roadmap-update/) |
| [Rain World](../examples/rain-world/README.md) | Gives every interactive object a unique integer ID, which seeds a creature's looks, personality and voice; an item takes its ID from the place where it was put, so it looks the same every time | [Jakobsson, devlog, October 2014](https://candlesign.github.io/Rain-World-Devlog/Pages/040#793), [Jakobsson, devlog, November 2014](https://candlesign.github.io/Rain-World-Devlog/Pages/044#863) |

## Tutorials and further reading

- `7` [P2059R0, Make Pseudo-random Numbers Portable](https://www.open-std.org/jtc1/sc22/wg21/docs/papers/2020/p2059r0.pdf) (Martin Hořeňovský, WG21, 2020): why the C++ standard distributions differ across implementations, and a proposal to fix it for testing, simulation and games.
- `7` [Python, Notes on reproducibility](https://docs.python.org/3/library/random.html#notes-on-reproducibility) (Python 3.15 documentation): exactly what the `random` module promises to keep across Python versions.
- `6` [NEP 19, Random number generator policy](https://numpy.org/neps/nep-0019-rng-policy.html) (NumPy): how a large library separates a frozen legacy stream from a generator that may improve.
- `6` [microsoft/STL issue 3541](https://github.com/microsoft/STL/issues/3541): a real case where tests broke because `std::uniform_int_distribution` output changed with a compiler update.
