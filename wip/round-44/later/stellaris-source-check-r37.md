# Source check: Stellaris and SpaceEngine

Checked on 2026-12-05 for a possible example page in `examples/`. No file in the repository was edited.

- Claims file: `/tmp/claude-0/-home-user-procedural-generation-guidelines/e46c5e9d-98ee-5d17-b861-c08698700110/scratchpad/r37/games-claims.tsv` (159 lines, `URL<TAB>exact quote`).
- Every quote was checked by script against the saved copy of its page (`tools/check_claims.py`): 159 claims, 0 problems. Separate parts of one quote are joined with ` ... `.
- Every URL below returned HTTP 200 at the address given, unless it is in the "Could not fetch" section.
- Firecrawl, crystalcodepalace.com, decompiled or leaked code, forum mirrors and web archives were not used.

## Verdicts

| Game | Verdict | Why |
| --- | --- | --- |
| SpaceEngine (Romanyuk, 2010; software) | **Enough for a page** | The developer's own blog (2010 to 2025) and the official manual describe how each level is generated: the universe octree, the star octree with per-star seeds, multiple stars, moons, planet composition, life, terrain, catalogue objects as fixed points, and the 0.991 "universe reset". Facts table, steps, versions and lessons can all be sourced with Developer or Official data evidence. |
| Stellaris (Paradox, 2016) | **Not enough now (borderline)** | The fetchable sources (Steam copies of dev diaries and patch notes) say *what* is generated and which settings exist, plus fragments of *how*. The sources that explain the algorithm (Dev Diary #3 "Galaxy Generation", the Stellaris wiki's galaxy and map-modding pages, the forum dev diaries) are behind bot challenges. There is no source for star counts, how stars are placed in a shape, how hyperlanes are built, or how empires are placed. |

## SpaceEngine

### Why it is enough

- **How stars are made** is described by the developer: "Hierarchical octal tree, 10 levels, nodes of level 0 contains the brightest stars, level 1 - weaker stars, ... level 9 - dim red dwarfs." and "When star in a node is being generated, a unique seed is assigned to it, so the same stars are always created at the same places." ([blog100201](https://spaceengine.org/news/blog100201/), Developer, 2010).
- **How galaxies are made and named**: "(universe sector number)-(universe node level)-(universe node number)-(galaxy number in node)" and "the new coordinate system (128-bit fixed point numbers) is working fine" ([blog120306](https://spaceengine.org/news/blog120306), Developer, 2012).
- **How real data and generation combine** is in the official manual: the star solver "tries to compute or generate missing data for a star based on the provided data", and `SolFade` suppresses procedural objects near the Sun "to prevent change of appearance of real constellations" ([Creating a star](https://spaceengine.org/manual/making-addons/creating-a-star/), [Creating a DSO](https://spaceengine.org/manual/making-addons/creating-a-dso/), Official data, current manual).
- **Versioning and what a generator change costs**: "Generation changes like this cause a universe reset— recalculating the 'where' and 'what' of all procedural objects." and "build 0.990.48.2075 has been saved as a legacy branch" ([blog251118](https://spaceengine.org/news/blog251118), Developer, 0.991, 2025).

### Proposed placement

- `examples/spaceengine/README.md`, listed under "Tools and other media" in `examples/README.md` (it is software, not a game with goals). It sits next to Elite Dangerous in subject, but no source found says either influenced the other, so no `lineage.csv` parent is proposed.
- `sources.csv` already has `5,SpaceEngine (official site),https://spaceengine.org/` for `general/showcase.md`; keep it and add the pages below.

### Facts table (At a glance)

| Row | Draft text | Source | Evidence, version |
| --- | --- | --- | --- |
| Developer and release | Vladimir Romanyuk, first released in June 2010. Cosmographic Software, founded in February 2022, continues development. 0.990, the first paid version, came out on Steam in June 2019 (Early Access) | [Wikipedia, SpaceEngine](https://en.wikipedia.org/wiki/SpaceEngine); [Steam store](https://store.steampowered.com/app/314650/SpaceEngine/) | Wiki; Official data (store page) |
| Generates | Everything not in its catalogues: galaxies, stars, star clusters, nebulae, planetary systems and planet surfaces, in a cube of universe over 10 billion parsecs a side | [Steam store](https://store.steampowered.com/app/314650/SpaceEngine/); [Wikipedia](https://en.wikipedia.org/wiki/SpaceEngine); [blog250908](https://spaceengine.org/news/blog250908/) | Official data; Wiki; Developer, 0.991 |
| When | On demand as the camera moves: octree nodes and their stars are made and removed during flight; terrain textures are made on demand by the GPU | [blog100201](https://spaceengine.org/news/blog100201/); [blog171120](https://spaceengine.org/news/blog171120/) | Developer, 2010 and 2017 |
| Seed | One universe for everyone. Each object gets a seed from its place in the octree, so the same objects are always made in the same places; names encode that place ("RS 123-456-789"). No source found mentions a seed that players can see or choose. Changing the generator changes every procedural object (0.991 "universe reset") | [blog100201](https://spaceengine.org/news/blog100201/); [Creating a planet](https://spaceengine.org/manual/making-addons/creating-a-planet); [blog251118](https://spaceengine.org/news/blog251118) | Developer, 2010 and 0.991; Official data |
| Approach | Constructive and hierarchical (universe octree, galaxy, star octree, system, planet, surface quadtree), with "scientific formulae and special algorithms" filling every gap between real catalogue data | [blog250908](https://spaceengine.org/news/blog250908/); [Creating a star](https://spaceengine.org/manual/making-addons/creating-a-star/) | Developer, 0.991; Official data |

### Adopted references (proposed)

- [Procedural stars update (2010)](https://spaceengine.org/news/blog100201/): the star octree, seeds and names, by the developer.
- [Overview of the 0.991 Universe Generation Update (2025)](https://spaceengine.org/news/blog250911): what the current generator changed, by the team.
- [SpaceEngine manual, Creating a star](https://spaceengine.org/manual/making-addons/creating-a-star/) and [Creating a DSO](https://spaceengine.org/manual/making-addons/creating-a-dso/): how catalogue data and generation combine.

### How it works (step table)

Generation order, coarse to fine. "Evidence" gives the kind and the version or date the source applies to.

| Step | What | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | Universe and galaxies | Galaxies are generated per node of a universe octree and named by sector, node level, node and index; coordinates are 128-bit fixed point. In 2012 they were spread uniformly, with large-scale structure (clusters, filaments, walls) planned. Catalogue galaxies keep their catalogue number. 0.991 changed galaxy type probabilities, suppresses generated galaxies near the Milky Way more strongly, and overhauled globular cluster systems (in 0.990 their number followed only the volume of the galaxy's model) | Developer, 2012 and 0.991 | [blog120306](https://spaceengine.org/news/blog120306); [blog250911](https://spaceengine.org/news/blog250911); [blog251118](https://spaceengine.org/news/blog251118) |
| 2 | Galaxy and nebula models | A galaxy or nebula without a model of its own gets one of the models made for its type, picked at random (`UseForType`); procedural irregular galaxies and nebulae can use "fully procedural fractal-based generation of a sprite distribution". A galaxy's `SysTexture` R, G and B channels set where nebulae, open clusters and blue stars go | Official data, current manual (see the conflict below) | [Creating a DSO](https://spaceengine.org/manual/making-addons/creating-a-dso/) |
| 3 | Stars | A 10-level octree: level 0 holds the brightest stars, level 9 dim red dwarfs. Star density follows the luminosity function near the Sun; positions follow the galaxy's shape and subsystems (spiral pattern, disk, bulge, halo). Nodes are made and removed on demand; each star gets a unique seed. Low levels repeat, but the unique high levels hide it. Fast camera moves skip the low levels | Developer, 2010 | [blog100201](https://spaceengine.org/news/blog100201/) |
| 4 | Real catalogues as fixed points | Hipparcos, all known exoplanets, over ten thousand galaxies: over 130,000 objects. The star solver computes or generates missing values (random RA and Dec if absent); missing metallicity and C/O come from the star's place in the galaxy. Procedural objects near the Sun are suppressed (`SolFade`, `StarMaxAppMagn`) so the real constellations stay. A single catalogue star with no planets in the catalogue gets a procedural planetary system | Official data (manual, FAQ); Developer, 2017 and 2018 | [FAQ](https://spaceengine.org/manual/faq/); [Creating a star](https://spaceengine.org/manual/making-addons/creating-a-star/); [Creating a DSO](https://spaceengine.org/manual/making-addons/creating-a-dso/); [blog170724](https://spaceengine.org/news/blog170724/); [blog180921](https://spaceengine.org/news/blog180921/) |
| 5 | Star systems | A star can be replaced by a binary's barycentre, recursively up to 8 stars and 7 barycentres. Metallicity raises the chance of hot gas giants. 0.991 updated "star system seed generation" | Developer, 2011, 2017 and 0.991 | [blog110502](https://spaceengine.org/news/blog110502/); [blog170724](https://spaceengine.org/news/blog170724/); [blog251118](https://spaceengine.org/news/blog251118) |
| 6 | Planets | The generator sets each planet's abundances of iron, silicates, carbides and water ice, then reads its radius from a grid of models. 0.990 classes planets by bulk composition (terra, carbonia, ferria, aquaria, neptune, jupiter). 0.991 made dwarf planets common, where before they were "exceedingly rare" | Developer, 2017, 0.990 and 0.991 | [blog170729](https://spaceengine.org/news/blog170729/); [blog190611](https://spaceengine.org/news/blog190611/); [blog250911](https://spaceengine.org/news/blog250911) |
| 7 | Moons | Inner, regular and outer moons; up to 100 for gas giants, 40 for ice giants, 20 for small planets | Developer, 2013 | [blog131110](https://spaceengine.org/news/blog131110/) |
| 8 | Life and climate | After the system is made, life is "seeded" (from surface volatiles since 0.990) and changes the atmosphere; if that freezes the planet or causes a runaway greenhouse, life is wiped out or moved under ice or into the air. A climate model computes a global temperature map from energy transport (0.990.46.1980) | Developer, 2018, 0.990 and 2023 | [blog181210](https://spaceengine.org/news/blog181210/); [blog190611](https://spaceengine.org/news/blog190611/); [blog230920](https://spaceengine.org/news/blog230920/) |
| 9 | Surface | A cube-sphere of six quadtrees; each node's textures are generated on the GPU on demand. Elevation from multi-octave noise (Perlin, fBm, distorted fBm, Worley with a crater function), colour from elevation and slope, "pseudo rivers". Biome presets are picked by weight. Single-precision shaders can't generate detail below about ten metres on an Earth-sized planet; extra levels bring colour maps to about 1 m per pixel, which the developer calls "the fundamental limitation of the SE engine". In 2018, 10 more quadtree levels were added | Developer, 2010 to 2018 | [blog100531](https://spaceengine.org/news/blog100531/); [blog100824](https://spaceengine.org/news/blog100824/); [blog100909](https://spaceengine.org/news/blog100909/); [blog131222](https://spaceengine.org/news/blog131222/); [blog171016](https://spaceengine.org/news/blog171016/); [blog171120](https://spaceengine.org/news/blog171120/); [blog180323](https://spaceengine.org/news/blog180323/); [Planet biome presets](https://spaceengine.org/manual/making-addons/planet-biome-presets/) |
| 10 | Add-ons | Any parameter an add-on leaves out is computed or generated; a `Randomize` vector makes two otherwise identical planets look different | Official data, current manual | [Creating a planet](https://spaceengine.org/manual/making-addons/creating-a-planet) |

### Versions

| Version or date | Change to generation | Source | Evidence |
| --- | --- | --- | --- |
| June 2010 | First release | [Wikipedia](https://en.wikipedia.org/wiki/SpaceEngine) | Wiki |
| 2010 | Star octree with per-star seeds; noise terrain moved to the GPU | [blog100201](https://spaceengine.org/news/blog100201/); [blog100824](https://spaceengine.org/news/blog100824/) | Developer |
| 2011 | Multiple star systems | [blog110502](https://spaceengine.org/news/blog110502/) | Developer |
| 2012 | Procedural galaxies in a universe octree, 128-bit coordinates | [blog120306](https://spaceengine.org/news/blog120306) | Developer |
| 2013 | New moon system generator; pseudo rivers | [blog131110](https://spaceengine.org/news/blog131110/); [blog131222](https://spaceengine.org/news/blog131222/) | Developer |
| 0.980 (2016-07-30) | Rogue planets (planemos) | [0.9.8.0 released](https://spaceengine.org/news/spaceengine-0-9-8-0-released/) | Developer |
| 0.990 (2019-06-11, Steam) | Planet classes by composition, life from volatiles, procedural raymarched nebulae, upgraded terrain | [blog190611](https://spaceengine.org/news/blog190611/) | Developer |
| 0.990 public beta (2019-06-23) | Fixed "a bug with galaxy/quasar seed change (which sometimes destroyed saved locations)" | [blog190623](https://spaceengine.org/news/blog190623/) | Developer |
| 0.990.46.1980 (2023-09-20) | Climate model | [blog230920](https://spaceengine.org/news/blog230920/) | Developer |
| 0.991.49.2090 (2025-11-19) | Universe generation update: new star system seeds, galaxy type probabilities, more dwarf planets; a universe reset; 0.990.48.2075 kept as a legacy branch on Steam | [blog250908](https://spaceengine.org/news/blog250908/); [blog250911](https://spaceengine.org/news/blog250911); [blog251118](https://spaceengine.org/news/blog251118) | Developer |

### Lessons (draft)

| Lesson | Related rules | Source | Evidence |
| --- | --- | --- | --- |
| Use real data as fixed points and generate only the gaps; compute missing values from known ones before inventing them, and keep generated objects from spoiling what players already know (the real night sky) | [simulation](../../general/simulation.md): no rule yet (as on the Elite Dangerous page); compare [`CONS-5`](../../general/constraint-solving.md#CONS-5) | [Creating a star](https://spaceengine.org/manual/making-addons/creating-a-star/); [Creating a DSO](https://spaceengine.org/manual/making-addons/creating-a-dso/); [blog180921](https://spaceengine.org/news/blog180921/) | Official data; Developer |
| Give every object a seed and a name from its address in the octree, so it can be regenerated on demand and found again by name | [`SEED-3`](../../general/randomness.md#SEED-3), [`SEED-5`](../../general/randomness.md#SEED-5) | [blog100201](https://spaceengine.org/news/blog100201/); [blog120306](https://spaceengine.org/news/blog120306) | Developer |
| Put the brightest objects in the top levels of the octree and the faintest in the deepest, so the deep levels can be skipped when the camera moves fast | [`GRAM-2`](../../general/grammars.md#GRAM-2) | [blog100201](https://spaceengine.org/news/blog100201/) | Developer |
| A change to the generator changes everything below it: bundle such changes into one release, warn players that saved places will be lost, and keep the old build available | [`SEED-8`](../../general/randomness.md#SEED-8), [`SEED-10`](../../general/randomness.md#SEED-10) | [blog250908](https://spaceengine.org/news/blog250908/); [blog251118](https://spaceengine.org/news/blog251118) | Developer |
| Precision sets the smallest detail on a planet-sized surface | [`NOISE-8`](../../general/noise.md#NOISE-8) | [blog171016](https://spaceengine.org/news/blog171016/); [blog171120](https://spaceengine.org/news/blog171120/) | Developer |
| Add a process after generation to fix implausible results, such as life changing a planet's atmosphere | [`SIM-7`](../../general/simulation.md#SIM-7) | [blog181210](https://spaceengine.org/news/blog181210/) | Developer |
| Keep probabilities and presets in data with weights, so they can be tuned without code | [`TAX-12`](../../general/taxonomy.md#TAX-12) | [blog170724](https://spaceengine.org/news/blog170724/); [blog171016](https://spaceengine.org/news/blog171016/) | Developer |

Rule links are written as they would be from `examples/spaceengine/README.md`; each ID and its file was checked against RULES.md.

### Gaps and conflicts to state on the page

- **Conflict**: the manual says "the current version of SpaceEngine does not support procedural generation of galaxies and nebulae, therefore all galaxies/nebulae uses one of the standard models", but the 0.990 changelog lists "Procedural volumetric raymarched nebulae" and "Procedural open cluster is generated in the center of a procedural diffuse nebula". The manual page is probably older than 0.990; say which source says what.
- **Old sources**: the 2010 to 2013 posts describe early builds. Nothing found says the star octree or naming changed, but 0.991 changed seeds and probabilities without describing the algorithm. Mark the 2010 to 2013 steps with their dates.
- **Not found**: whether large-scale structure (clusters, filaments, walls) was ever implemented; how planets' orbits are spaced; the hashing used for seeds. Say "not documented".
- **Authors**: posts from 2010 to 2015 are signed "admin" and written in the first person by the single developer; 2016 to 2018 mostly "SpaceEngineer"; 2025 posts are by the team. All count as Developer.

### Proposed SpaceEngine sources (sources.csv)

Scores follow RANKING.md: authority (all primary), coverage (one part of the generator each, so mostly 6 to 7), currency (old posts stay authoritative for their version), access (all free), actionability.

| Score | Title | URL | Why |
| --- | --- | --- | --- |
| 8 | SpaceEngine, Procedural stars update (2010) | https://spaceengine.org/news/blog100201/ | Developer's own account of the star generator: octree, density, shape, seeds, names. A whole important sub-topic. Dated (2010) |
| 7 | SpaceEngine, Procedural galaxies (2012) | https://spaceengine.org/news/blog120306 | Developer post on one part: universe octree, galaxy names, coordinates |
| 7 | SpaceEngine, Overview of the 0.991 Universe Generation Update (2025) | https://spaceengine.org/news/blog250911 | Current; what the new generator changes and why |
| 7 | SpaceEngine, Update 0.991.49.2090: Universe Generation (2025) | https://spaceengine.org/news/blog251118 | Current changelog; reset and legacy branch |
| 7 | SpaceEngine, 0.991, The Universe Generation Update is Coming Soon! (2025) | https://spaceengine.org/news/blog250908/ | Explains how generation fills gaps and why a change resets the universe |
| 7 | SpaceEngine manual, Creating a star | https://spaceengine.org/manual/making-addons/creating-a-star/ | Official data: star solver, catalogue stars with generated systems |
| 7 | SpaceEngine manual, Creating a DSO | https://spaceengine.org/manual/making-addons/creating-a-dso/ | Official data: galaxy models, SolFade, SysTexture. Partly outdated (see conflict) |
| 7 | SpaceEngine, Terrain engine upgrade #3 (2017) | https://spaceengine.org/news/blog171120/ | Developer post on the cube-sphere quadtree and its limits |
| 6 | SpaceEngine, New planet classification (2017) | https://spaceengine.org/news/blog170724/ | Metallicity, catalogue gaps, probabilities in config |
| 6 | SpaceEngine, Current work and new nebulae (2017) | https://spaceengine.org/news/blog170729/ | Planet composition and radius from a model grid |
| 6 | SpaceEngine, The Map mode upgrade (2018) | https://spaceengine.org/news/blog180921/ | Real constellations kept; cubes of stars |
| 6 | SpaceEngine, New procedural moon system generator (2013) | https://spaceengine.org/news/blog131110/ | One part: moons |
| 6 | SpaceEngine, Procedural terrain on GPU (2010) | https://spaceengine.org/news/blog100824/ | One part: terrain shaders |
| 6 | SpaceEngine, Terrain engine upgrade #1 (2017) | https://spaceengine.org/news/blog171016/ | Precision limit, weighted biome presets |
| 6 | SpaceEngine 0.990 release! (2019) | https://spaceengine.org/news/blog190611/ | Changelog; many lines on generation |
| 6 | SpaceEngine manual, Creating a planet | https://spaceengine.org/manual/making-addons/creating-a-planet | Official data: generated defaults, Randomize, procedural names |
| 5 | SpaceEngine, Multiple stars (2011) | https://spaceengine.org/news/blog110502/ | One detail |
| 5 | SpaceEngine, Preparing for 0.990 release (2018) | https://spaceengine.org/news/blog181210/ | One detail: life seeding |
| 5 | SpaceEngine, Update 0.990.46.1980: The Climate Model (2023) | https://spaceengine.org/news/blog230920/ | One detail |
| 5 | SpaceEngine manual, FAQ | https://spaceengine.org/manual/faq/ | Catalogue counts |
| 5 | Wikipedia, SpaceEngine | https://en.wikipedia.org/wiki/SpaceEngine | Secondary: dates, studio, universe size |
| 4 | SpaceEngine, First procedural terrain (2010); Procedural planets update (2010); Procedural rivers (2013); Terrain engine upgrade #6 (2018); Public beta (2019); 0.9.8.0 released (2016); manual, Planet biome presets | https://spaceengine.org/news/blog100531/ , https://spaceengine.org/news/blog100909/ , https://spaceengine.org/news/blog131222/ , https://spaceengine.org/news/blog180323/ , https://spaceengine.org/news/blog190623/ , https://spaceengine.org/news/spaceengine-0-9-8-0-released/ , https://spaceengine.org/manual/making-addons/planet-biome-presets/ | One line each; use only if a step needs them |
| 4 | Steam, SpaceEngine | https://store.steampowered.com/app/314650/SpaceEngine/ | Store page: release date, Early Access |
| 4 | Digital Trends, Explore 100 billion realistic galaxies with Space Engine (2016) | https://www.digitaltrends.com/gaming/explore-100-billion-realistic-galaxies-with-space-engine/ | Interview quotes; general |

## Stellaris

### Why it is not enough now

What the fetchable sources do say (all Developer evidence, from Steam copies of the official posts):

- The galaxy is random and made at game start: "Since we use a random galaxy generated at game start (unless you mod in a static one)" (DD #31, 1.0, 2016).
- Shapes became script with parameters in 3.6: "Now you can define a new galaxy in script and feed parameters into it" and arms can now be set freely "and also combine them with a ring" (DD #269, 2022). New shapes in 3.6 "Orion": 3 and 6 arm spirals, Barred, Starburst, Cartwheel, Spoked. Random and static galaxy code "differ completely" (DD #269); static galaxies were brought "in line with Random Galaxy creation" in 3.6.1 (DD #280).
- Hyperlanes: in 2.1, "stars are now grouped in highly connected 'constellations' separated by thin 'highways', making for more strategic placement of natural chokepoints"; the "full" density "guarantees every possible hyperlane will exist" (2.1.1).
- Starts and placement are tuned by rules: no Leviathans next to starting systems (1.6), Fallen Empires further apart (1.6) and away from the edges (2.1), Marauders less likely near starts (2.1.2), no Gateways in adjacent systems (2.2.2), guaranteed habitable worlds near the start (2.2), scripted systems kept out of starting clusters with normalised weights such as `@spawn_system_rare = 0.1 ... @spawn_system_max = 99999` (4.0, DD #368).
- Seed: only "This keeps the random seed (all the random events in the Galaxy) the same on the save you made." (DD #397, 4.1, 2025). No player-facing galaxy seed is documented.

What is missing for the step table: how stars are placed within a shape, how many stars each size has, how hyperlanes are built and pruned, how empires' starting positions are chosen, how systems and planets are picked (DD #3 and the planets diary are summarised by PC Gamer but the originals are blocked), and the setup scenario file format. These are what Dev Diary #3 and the wiki's galaxy and modding pages are said to cover, but they could not be loaded.

**Recommendation**: a maintainer opens [Dev Diary #3](https://forum.paradoxplaza.com/forum/developer-diary/stellaris-dev-diary-3-galaxy-generation.885267/) and the [Stellaris wiki, Galaxy](https://stellaris.paradoxwikis.com/Galaxy) in a browser. If they describe star placement, hyperlane building and start placement, a page becomes viable with the skeleton below.

### Partial skeleton (if the blocked sources confirm the rest)

| Row | Draft text | Source | Evidence, version |
| --- | --- | --- | --- |
| Developer and release | Paradox Development Studio; released May 9, 2016 | [Wikipedia](https://en.wikipedia.org/wiki/Stellaris_(video_game)) | Wiki |
| Generates | Galaxy shape, star systems, hyperlanes, empires (randomly created opponents), anomalies and scripted systems | [Steam store](https://store.steampowered.com/app/281990/Stellaris/); [Release date post](https://store.steampowered.com/news/app/281990/view/272838467466579697) | Official data; Developer |
| When | Once, at game start; effects run during galaxy generation are not rerun | [DD #31](https://store.steampowered.com/news/app/281990/view/3819571572131174852); [2.8.0 patch notes](https://store.steampowered.com/news/app/281990/view/3884878205215090190) | Developer, 1.0 and 2.8 |
| Seed | Kept in the save; no documented seed for players to share | [DD #397](https://store.steampowered.com/news/app/281990/view/1811772772472983) | Developer, 4.1 |
| Approach | Not documented in fetchable sources (needs DD #3 or the wiki) | | |

Versions that are sourced: 1.3 (setup options), 1.3.1 (sizes Tiny to Huge), 1.6 (spawn distances), 1.8 (partly random empire counts), 1.8.2 (thicker ring galaxies), 2.0 (hyperlanes only, DD #92), 2.0.3 (max hyperlane density 2.0x), 2.1 Distant Stars (constellations and highways; binary and trinary systems; L-Cluster), 2.1.1 ("full" hyperlanes), 2.2 (guaranteed habitable worlds), 2.2.6 (`hyperlane_distance` and `hyperlane_jumps` in initializers), 2.8 (setup values in script), 3.4.4 (disable L-Gates), 3.6 Orion (scripted shapes), 3.6.1 (static galaxies reworked), 3.8 (`initializer = random`), 3.99 (Rare habitable worlds, precursor choice), 4.0 (scripted-system weights). URLs are in the claims file.

Possible lessons once the gaps are filled: gameplay structure from a graph of hyperlanes ([`NOISE-14`](../../general/noise.md#NOISE-14)), galaxy shapes and setup values as data ([`DENS-11`](../../general/density-functions.md#DENS-11), [`TAX-12`](../../general/taxonomy.md#TAX-12)), calm starts kept away from threats ([`TERR-13`](../../specific/terrain/README.md#TERR-13)) and fair starts ([`TERR-15`](../../specific/terrain/README.md#TERR-15), [`TERR-16`](../../specific/terrain/README.md#TERR-16)). These are suggestions; the sources found don't say how Stellaris places starts, so none of them can be written yet.

### Proposed Stellaris sources (only if a page is written)

| Score | Title | URL | Why |
| --- | --- | --- | --- |
| 7 | Stellaris Dev Diary #269 - Digging a Grave, and Galactic Matters (2022) | https://store.steampowered.com/news/app/281990/view/4588629064109818997 | Developer; one section on scripted galaxy shapes |
| 6 | Distant Stars: Patch Notes (2.1, 2018) | https://store.steampowered.com/news/app/281990/view/2391853754553608390 | Developer; the hyperlane rework in one line, plus placement changes |
| 6 | Stellaris Dev Diary #368 - 4.0 Changes: Part 2 (2025) | https://store.steampowered.com/news/app/281990/view/1790214123080613 | Developer; current weights for scripted systems |
| 6 | Stellaris Dev Diary #366 - Announcing Stellaris 4.0 (2025) | https://store.steampowered.com/news/app/281990/view/1789039014333023 | Developer; why weights were normalised |
| 5 | Stellaris 3.6 "Orion" Features Summary (2022) | https://store.steampowered.com/news/app/281990/view/4836332027659187412 | List of new shapes |
| 5 | Development Diary - Heinlein patch (part 3) (2016) | https://store.steampowered.com/news/app/281990/view/3819571572131172814 | Setup options and why |
| 5 | Stellaris Dev Diary #280 - A Look Back at 2022 | https://store.steampowered.com/news/app/281990/view/5623338145750124474 | Static galaxies matched to random ones |
| 5 | Wikipedia, Stellaris | https://en.wikipedia.org/wiki/Stellaris_(video_game) | Secondary: release, hyperlanes, updates |
| 4 | Other patch notes (1.3, 1.3.1, 1.6, 1.8, 1.8.2, 2.0.3, 2.1.1, 2.1.2, 2.2, 2.2.2, 2.2.6, 2.8.0, 3.4.4, DD #31, #32, #92 excerpt, #232, #241, #254, #272, #300, #374, #397) | see claims file | One line each |
| 4 | Steam, Stellaris | https://store.steampowered.com/app/281990/Stellaris/ | Store page |
| 3 | PC Gamer, Stellaris dev: the galaxy should always be unknown and surprising; Stellaris dev explains how planets work (2015) | https://www.pcgamer.com/stellaris-dev-the-galaxy-should-always-be-unknown-and-surprising/ , https://www.pcgamer.com/stellaris-dev-explains-how-planets-work/ | Secondary summaries of pre-release diaries |
| 3 | Gameranx, interview with Henrik Fåhraeus (pre-release) | https://gameranx.com/features/id/48334/article/stellaris-interview-with-paradox-development-studios-henrik-fahraeus/ | General statements |
| 7 to 8 if confirmed | Dev Diary #3 - Galaxy Generation (2015); the Stellaris wiki's galaxy and modding pages | see below | Could not be read |

## Could not fetch

| URL | Result |
| --- | --- |
| https://stellaris.paradoxwikis.com/Galaxy | "Client Challenge" page with curl; HTTP 427 with WebFetch. Not worked around |
| https://forum.paradoxplaza.com/forum/developer-diary/stellaris-dev-diary-3-galaxy-generation.885267/ | HTTP 200 but the page is a "Client Challenge" (checked again today) |
| https://forum.paradoxplaza.com/forum/index.php?threads/stellaris-dev-diary-92-ftl-rework-and-galactic-terrain.1052958/ | "Client Challenge" (the Steam copy is a short excerpt) |
| https://forum.paradoxplaza.com/forum/index.php?threads/.1090092 | "Client Challenge"; thought to be a later galaxy diary, title not confirmed |
| https://forum.paradoxplaza.com/forum/forums/stellaris.900/ | "Client Challenge" |
| https://www.reddit.com/r/Stellaris/comments/3nk8ol/stellaris_dev_diary_3_galaxy_generation/ | JavaScript challenge (this is the link in the Steam copy of DD #3) |
| https://www.moddb.com/games/stellaris/features/dev-diary-3-galaxy-generation | 403 (Cloudflare) |
| https://news.softpedia.com/news/stellaris-reveals-galaxy-generation-process-star-variety-493748.shtml | 403 (Cloudflare) |
| https://stellaris.fandom.com/wiki/Galaxy | 403 |
| https://www.paradoxinteractive.com/games/stellaris/about | 406 |
| https://forums.civfanatics.com/threads/stellaris-paradox-can-into-space.550721/page-3 | JavaScript challenge |
| https://thenerdstash.com/dev-diary-3-stellaris-edition/ | 410 Gone |
| https://medium.com/inner-worlds/inner-worlds-i-vladimir-romanyuk-the-space-engineer-276fccfc36dc | 403 challenge |
| https://steamcommunity.com/games/281990/announcements/detail/<gid> | Redirects to the announcements list, so not usable; the store news URLs were used instead |
| https://spaceengine.org/universe/ | HTTP 200, but its text is drawn by script and the saved page is empty |

## Note on the Steam news URLs

`https://store.steampowered.com/news/app/281990/view/<gid>` returns HTTP 200 but is a script page whose title is only "Stellaris - Steam News Hub". The text of each post was read from Steam's own news API, `https://api.steampowered.com/ISteamNews/GetNewsForApp/v2/?appid=281990&count=1000&maxlength=0&feeds=steam_community_announcements`, matching the same `gid`. The repository's link checker will see the URL load, but a reviewer reading it needs a browser.
