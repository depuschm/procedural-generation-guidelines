# Star Control II page: notes for the maintainer

Page written: `examples/star-control-ii/README.md`. It is a new file, and I changed nothing else in the repository.

Checks run on 2026-12-06:

- `python3 scripts/check_citations.py examples/star-control-ii/README.md` passes, and so does the whole repository (139 files).
- `python3 scripts/rank.py check` fails, as expected, because the page's 42 URLs have no score yet (see 1.1).
- `python3 scripts/lineage.py check` passes (no change).
- `rank.py check` reports nothing else for this page, so every rule ID the page names is active.

I did not run `rank.py fix`.

C = `https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2` (UQM, commit 3ec5f47 of 4 October 2026). The CSV rows below spell out every URL in full.

## 0. Two things to do before merging

### 0.1 `sources.csv` already has the page's URLs, with no score and short titles

- **What happened:** someone else's `rank.py fix` (another page's work: the same run added the Dreams rows) found the 42 URLs and added them with no score. Each was given the page's link text as its title, for example `,orbits.c,…` and `,README,…`.
- **What to do:** replace those 42 rows with the scored rows in 1.1, then run `rank.py fix`.

### 0.2 SourceForge blocks the link checkers' user agent

All 37 SourceForge URLs (36 on `sourceforge.net/p/sc2/…` and `https://sc2.sourceforge.net/`) answer HTTP 403 to the browser user agent in `lychee.toml` and `scripts/verify_sources.py`. With curl's default agent, every one of them gives 200.

What I tested on 2026-12-06:

| Client | Result |
| --- | --- |
| `curl`, default agent | 200 |
| `curl -A "lychee/0.15"` | 200 |
| `curl -A "<the Chrome/126 string from lychee.toml>"` | 403 |
| `verify_sources.classify()` | `blocked` (403) on all 37 |

**Consequences:**
- `verify_sources.py` only prints BLOCKED for these URLs. It doesn't fail on them.
- lychee accepts only 200–299 and 429, so the CI link check **will fail** on these 37 URLs unless they are excluded.

**Suggested fix:** add these lines to the `exclude` list in `lychee.toml`, next to `libnoise.sourceforge.net`:

```
  # SourceForge answers the browser user agent above with 403 although the pages exist;
  # curl's default agent gets 200 (checked 2026-12-06). Check new links by hand.
  '^https://sourceforge\.net/p/sc2/',
  '^https://sc2\.sourceforge\.net/',
```

**Other checker results:**
- During the same bulk run, Wikipedia gave the verifier 429 (rate limited). lychee accepts 429.
- The Ars article page and both Pistol Shrimp pages passed `classify()` as `ok`.

## 1. URLs, sources.csv rows and scores

### How every URL was fetched

- **Method.** I fetched all 42 URLs with curl on 2026-12-06, following redirects (`-L`). Every one gave **200**, and the final URL was the same as the URL requested.
- **SourceForge.** Use curl's default agent: a short `Mozilla/5.0` agent gets 403 from SourceForge.
- **Ars Technica.** The article page needs a browser agent: it gives 403 without one and 200 with one. The transcript loads either way.
- **The code files.** The 33 files at commit 3ec5f47 are byte-identical to the local clone at that commit. The generation files the page cites are also identical to the `v0.8.0` tag; I fetched them for this comparison (scratch copies are in `r44/v080/`).
- **Release 0.7.0.** I fetched the 0.7.0 files and compared their random draws by reading them (`r44/fetched070/`).
- **Pistol Shrimp post.** I also read it with WebFetch.
- **Not used:** Firecrawl, decompiled code and leaked code.

### 1.1 Rows for `sources.csv`

These replace the 42 unscored rows (`score,title,url,verified`).

```
8,"The Ur-Quan Masters source code at commit 3ec5f47 (Toys for Bob's 3DO code), orbits.c (number of planets, types, orbits, positions and seeds)",https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/src/uqm/planets/orbits.c?format=raw,2026-12-06
7,"The Ur-Quan Masters source code at commit 3ec5f47, solarsys.c (seeding a system, its planets and moons)",https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/src/uqm/planets/solarsys.c?format=raw,2026-12-06
7,"The Ur-Quan Masters source code at commit 3ec5f47, calc.c (temperature, gravity, tilt, atmosphere and chance of life)",https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/src/uqm/planets/calc.c?format=raw,2026-12-06
7,"The Ur-Quan Masters source code at commit 3ec5f47, plangen.c (surface maps, craters, gas giants, colours and the 4x close-up)",https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/src/uqm/planets/plangen.c?format=raw,2026-12-06
7,"The Ur-Quan Masters source code at commit 3ec5f47, gendefault.c (default system: moons, seeds for life and minerals)",https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/src/uqm/planets/generate/gendefault.c?format=raw,2026-12-06
6,"The Ur-Quan Masters source code at commit 3ec5f47, gentopo.c (fault formation on a map that wraps)",https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/src/uqm/planets/gentopo.c?format=raw,2026-12-06
6,"The Ur-Quan Masters source code at commit 3ec5f47, surface.c (mineral, creature and energy nodes)",https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/src/uqm/planets/surface.c?format=raw,2026-12-06
6,"The Ur-Quan Masters source code at commit 3ec5f47, plandata.c (the star map and the planet type tables)",https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/src/uqm/plandata.c?format=raw,2026-12-06
5,"The Ur-Quan Masters source code at commit 3ec5f47, random.c (random contexts)",https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/src/libs/math/random.c?format=raw,2026-12-06
5,"The Ur-Quan Masters source code at commit 3ec5f47, random2.c (Leyland and Ford's Lehmer generator, 1989)",https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/src/libs/math/random2.c?format=raw,2026-12-06
5,"The Ur-Quan Masters source code at commit 3ec5f47, state.c (what the save keeps of each world)",https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/src/uqm/state.c?format=raw,2026-12-06
5,"The Ur-Quan Masters source code at commit 3ec5f47, planets.h (map size, orbit constants and the generation random context)",https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/src/uqm/planets/planets.h?format=raw,2026-12-06
5,"The Ur-Quan Masters source code at commit 3ec5f47, gensol.c (the Sol system)",https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/src/uqm/planets/generate/gensol.c?format=raw,2026-12-06
5,"The Ur-Quan Masters source code at commit 3ec5f47, genvux.c (the VUX systems, default steps run twice)",https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/src/uqm/planets/generate/genvux.c?format=raw,2026-12-06
5,"The Ur-Quan Masters, ChangeLog at commit 3ec5f47",https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/ChangeLog?format=raw,2026-12-06
5,"The Ur-Quan Masters, README at commit 3ec5f47 (origin of the code)",https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/README?format=raw,2026-12-06
5,"The Ur-Quan Masters, COPYING at commit 3ec5f47 (GPL for code, CC BY-NC-SA 2.5 for content)",https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/COPYING?format=raw,2026-12-06
4,"The Ur-Quan Masters source code at commit 3ec5f47, genmyc.c (the Mycon system)",https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/src/uqm/planets/generate/genmyc.c?format=raw,2026-12-06
4,"The Ur-Quan Masters source code at commit 3ec5f47, genchmmr.c (the Chmmr system)",https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/src/uqm/planets/generate/genchmmr.c?format=raw,2026-12-06
4,"The Ur-Quan Masters source code at commit 3ec5f47, gendru.c (the Druuge system)",https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/src/uqm/planets/generate/gendru.c?format=raw,2026-12-06
4,"The Ur-Quan Masters source code at commit 3ec5f47, gendef.c (table of systems with code of their own)",https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/src/uqm/gendef.c?format=raw,2026-12-06
4,"The Ur-Quan Masters source code at commit 3ec5f47, uqmdebug.c (universe dump)",https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/src/uqm/uqmdebug.c?format=raw,2026-12-06
4,"The Ur-Quan Masters source code at commit 3ec5f47, starmap.h",https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/src/uqm/starmap.h?format=raw,2026-12-06
4,"The Ur-Quan Masters source code at commit 3ec5f47, planets.c (entering orbit)",https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/src/uqm/planets/planets.c?format=raw,2026-12-06
4,"The Ur-Quan Masters source code at commit 3ec5f47, plandata.h (planet type data)",https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/src/uqm/planets/plandata.h?format=raw,2026-12-06
4,"The Ur-Quan Masters source code at commit 3ec5f47, sundata.h (star and world data)",https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/src/uqm/planets/sundata.h?format=raw,2026-12-06
4,"The Ur-Quan Masters source code at commit 3ec5f47, lifeform.h (kinds of creatures)",https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/src/uqm/planets/lifeform.h?format=raw,2026-12-06
3,"The Ur-Quan Masters source code at commit 3ec5f47, units.h (screen and map sizes)",https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/src/uqm/units.h?format=raw,2026-12-06
3,"The Ur-Quan Masters source code at commit 3ec5f47, pl_stuff.c (drawing the planet sphere)",https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/src/uqm/planets/pl_stuff.c?format=raw,2026-12-06
5,"The Ur-Quan Masters 0.7.0, orbits.c",https://sourceforge.net/p/sc2/uqm/ci/v0.7.0/tree/sc2/src/uqm/planets/orbits.c?format=raw,2026-12-06
4,"The Ur-Quan Masters 0.7.0, solarsys.c (global generator, seed saved and restored)",https://sourceforge.net/p/sc2/uqm/ci/v0.7.0/tree/sc2/src/uqm/planets/solarsys.c?format=raw,2026-12-06
5,"The Ur-Quan Masters 0.8.0, orbits.c",https://sourceforge.net/p/sc2/uqm/ci/v0.8.0/tree/sc2/src/uqm/planets/orbits.c?format=raw,2026-12-06
6,"Daniel Ribeiro Maciel, Planet Topography Code (UQM developer notes, 2006)",https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/doc/devel/planettopo?format=raw,2026-12-06
5,"Serge van den Boom, Generation functions (UQM developer notes, 2005)",https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/doc/devel/generate?format=raw,2026-12-06
5,"Planet surface rendering code (UQM developer notes)",https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/doc/devel/planetrender?format=raw,2026-12-06
4,"PhracturedBlue, Planet-rotate code (UQM developer notes, 2002)",https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/doc/devel/planetrotate?format=raw,2026-12-06
7,"Lee Hutchinson, War Stories: How Star Control II was almost a much more boring game (Ars Technica, 2018)",https://arstechnica.com/gaming/2018/12/video-how-star-control-ii-was-almost-a-much-more-boring-game/,2026-12-06
7,"Ars Technica, War Stories: Star Control II, transcript (Paul Reiche III and Fred Ford, 2018)",https://cdn.arstechnica.net/wp-content/uploads/2018/10/starcon_2_transcript.txt,2026-12-06
6,"Dan Gerstein, Exploring the Planets (Pistol Shrimp Games, 2023)",https://pistolshrimpgames.com/2023/07/exploring-the-planets/,2026-12-06
4,"Pistol Shrimp Games, Our Story",https://pistolshrimpgames.com/our-story/,2026-12-06
4,"Wikipedia, Star Control II",https://en.wikipedia.org/wiki/Star_Control_II,2026-12-06
5,"The Ur-Quan Masters (project home page)",https://sc2.sourceforge.net/,2026-12-06
```

### 1.2 Why each score

The criteria are those of RANKING.md: authority, coverage, currency, access and actionability.

**orbits.c, 8.** I'd keep 8; the alternative is 7 (last bullet).
- Authority: the developers' own code. Evidence: Developer, source code.
- Coverage: the core of the page's sub-topic, the whole layout of a system, in one file: how many planets, their types, distances, directions and seeds, and the same for moons.
- Currency: unchanged since 0.8.0.
- Access: free (GPL).
- Actionability: complete code that runs.
- It is the first link of the adopted reference that stands for the whole generator.
- The alternative: the Canabalt and Quake pages gave single core files 7 (Sequence.hx; be_ai_weight.c). For consistency with them, give 7; `rank.py fix` then updates the page.

**solarsys.c, calc.c, plangen.c and gendefault.c, 7.** Primary code for one large part each:
- the seeding of systems;
- physical data;
- surfaces;
- the default system and the order of its seeds.

Each is complete and authoritative but narrower than orbits.c.

**gentopo.c, surface.c and plandata.c, 6.** Primary code for one technique or one table each: fault formation, the nodes, and the star map with the type tables.

**At 5:**
- **random.c, random2.c, state.c, planets.h, gensol.c and genvux.c.** Primary code, each cited for a few supporting details:
  - the generator and its context;
  - the save masks;
  - the constants;
  - Sol;
  - the double call.
- **ChangeLog.** Developer, release notes. Cited for the dates of the UQM changes.
- **README and COPYING.** Provenance and licences only.

**At 4:**
- **genmyc.c, genchmmr.c, gendru.c, gendef.c, uqmdebug.c, starmap.h, planets.c, plandata.h, sundata.h and lifeform.h.** Narrow: one override or one definition each.
- **Our Story.** Cited only to tie Pistol Shrimp to Ford and Reiche.
- **Wikipedia.** Wiki. Used for release dates, the 3DO port, the 3,800 planets, a remark on the star map and the height-map sentence. The repository scores most Wikipedia rows 4–5.

**units.h and pl_stuff.c, 3.** Only partly relevant: map size constants and sphere drawing.

**Tagged releases:**
- **v0.7.0 orbits.c and v0.8.0 orbits.c, 5.** Primary code for older versions. Each is cited only to show what changed between versions.
- **v0.7.0 solarsys.c, 4.** Cited for one detail, the seed saved and restored.

**UQM developer notes (Analysis: maintainers' study of the code):**
- **planettopo, 6.** A clear walk-through of `DeltaTopography`, a good tutorial.
- **generate, 5.** A reference list of the generation functions.
- **planetrender, 5.** Short, on colour maps.
- **planetrotate, 4.** Narrow: the spinning sphere.

**Ars War Stories, 7, with its transcript, 7.** Developer, interview of Reiche and Ford.
- It is the designers' own account of why the physical model was dropped and the planet types came in.
- It is one part of the generator's design story.
- I read the transcript, not the video. Every quote on the page comes from the transcript. I made no claim from the video.

**Gerstein, Exploring the Planets, 6.** Developer: a post by the original developers' current studio.
- It confirms the hand-laid star map and the random seed for planets.
- It is short, and it is about the studio's new game as much as Star Control II.
- Pistol Shrimp's Our Story names Ford, Reiche, Ken Ford and Gerstein as founders.

**UQM home, 5.** The project's home page, the first link of the "Open-source implementations" entry. The code itself is cited separately.

### 1.3 Considered and not cited

| Source | Why not |
| --- | --- |
| UQM wiki | HTTP 503 (origin nginx) on every try |
| GDC 2015 Star Control II postmortem (video) | Not watched |
| The War Stories video itself | Only its transcript was used |
| MS-DOS code | No published source found. The page says the DOS original may differ |
| `starmap.h` at v0.7.0 | Gave 404, so not linked. Its contents at 0.7.0 were compared from the release files |
| Wikipedia, Starflight | Not on the page. I fetched it with curl on 2026-12-06 (200, final URL unchanged) only for the lineage advice in 2.6. If those rows are added, add this source too: `4,"Wikipedia, Starflight",https://en.wikipedia.org/wiki/Starflight,2026-12-06` |

## 2. Rows for other files

### 2.1 `README.md`: the examples table, under Action-adventure

Append after The Last of Us Part II:

```
|  | [Star Control II](examples/star-control-ii/README.md) | The planets, moons and surfaces of 502 hand-placed stars, generated again on every visit from each star's position on the map and each world's position in its orbit, from the 3DO code that fans keep as The Ur-Quan Masters |
```

Genre:
- Wikipedia's gameplay section calls it "an action-adventure science fiction game", and its infobox says "Adventure, shoot 'em up".
- The alternative is the Simulation rows, next to Elite, if you'd rather group the space games.

Optional: add it to the **"Building a galaxy"** bullet (line 27). Append:

```
[Star Control II](examples/star-control-ii/README.md) seeds each hand-placed star's planets from its position on the map.
```

### 2.2 `examples/README.md`, under `### Action-adventure`

```
- [Star Control II](star-control-ii/README.md) (adventure, shoot 'em up): the planets, moons, surfaces, minerals and creatures of 502 hand-placed stars, generated again on every visit from each star's position on the map and each world's position in its orbit, as the released 3DO code shows, with story systems changed by hand after the same draws, a physical model of planets that the designers dropped, and fans who keep every random draw "to preserve the universe".
```

### 2.3 `specific/space/README.md`, "Used in" (append)

```
| [Star Control II](../../examples/star-control-ii/README.md) | 502 stars placed by hand; each system's 1 to 9 planets, their types by star colour, orbits, moons, surfaces, minerals and creatures generated again on every visit from the star's position on the map and each world's position in its orbit; story systems run the same draws, then change a planet (Developer: source code, the 3DO version as UQM keeps it) | [orbits.c](https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/src/uqm/planets/orbits.c?format=raw), [Gerstein, Exploring the Planets](https://pistolshrimpgames.com/2023/07/exploring-the-planets/) |
```

### 2.4 `general/randomness.md`, "Used in" (append)

```
| [Star Control II](../examples/star-control-ii/README.md) | Seeds its generator with a star's position on the map, x in the low 16 bits and y in the high 16, and each planet and moon with its position in orbit; its Lehmer generator cites Park and Miller but wraps an unsigned value, so about one draw in 90 comes out 2 higher than theirs, and the fans who keep the code preserve the number and order of every draw "to preserve the universe" (Developer: source code, the 3DO version as UQM keeps it) | [solarsys.c](https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/src/uqm/planets/solarsys.c?format=raw), [random2.c](https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/src/libs/math/random2.c?format=raw), [orbits.c](https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/src/uqm/planets/orbits.c?format=raw) |
```

### 2.5 Optional rows on technique and content pages

**`specific/terrain/README.md`, "Used in":**

```
| [Star Control II](../../examples/star-control-ii/README.md) | Each world's 242 × 75 height map comes from fault formation on a map that wraps east to west, with 80 to 500 faults set by the planet's type, then up to 200 craters kept off the seam and dither; gas giants are bands roughened by faults, with oval storms (Developer: source code, the 3DO version as UQM keeps it) | [gentopo.c](https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/src/uqm/planets/gentopo.c?format=raw), [plangen.c](https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/src/uqm/planets/plangen.c?format=raw), [UQM notes, planettopo](https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/doc/devel/planettopo?format=raw) |
```

**`general/simulation.md`, "Used in":**

```
| [Star Control II](../examples/star-control-ii/README.md) | A first model of planets simulated atmospheres from the star's brightness and colour and gave "ice balls and Venuses and nothing in between"; the game kept a short formula for temperature and planet types with a character instead (Developer: interview, 2018; source code) | [Ars Technica, War Stories transcript](https://cdn.arstechnica.net/wp-content/uploads/2018/10/starcon_2_transcript.txt), [calc.c](https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/src/uqm/planets/calc.c?format=raw) |
```

Pages I checked that don't need a row:
- `general/constraint-solving.md`: draw-again loops are too minor for it.
- `general/taxonomy.md`
- `specific/derived-content/`: its scope is content made from play, not saves.

### 2.6 `examples/lineage.csv`: optional, and a source is needed for each row

**What the sources support:**
- Wikipedia's Star Control II article says that once Reiche and Ford conceived Star Control 2, "they would draw large inspiration from Starflight". It adds that Reiche had helped on Starflight, and that the game "is sometimes credited as a spiritual successor to Starflight".
- Wikipedia's Starflight article (fetched 2026-12-06) gives:
  - 1986, Binary Systems;
  - 270 star systems with 0 to 8 planets each, about 800 in all;
  - a "fractal generator" that took six man-years.
- I found no source on how Starflight's generator works, so its row says so, as the Transport Tycoon Deluxe row does.

**Option A: the game and its port.** Family `star-control-ii`, two rows; follows the TTD/OpenTTD precedent.

```
star-control-ii,Star Control II,1992,,,"The first of this family in the sources: 502 stars placed by hand; each system's planets, moons, surfaces, minerals and creatures generated again on every visit from the star's position on the map and each world's position in its orbit, with planet types chosen in place of a physical model that the designers dropped",Developer (source code); Developer (interview),"[orbits.c](https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/src/uqm/planets/orbits.c?format=raw), [Ars Technica, War Stories transcript](https://cdn.arstechnica.net/wp-content/uploads/2018/10/starcon_2_transcript.txt)",examples/star-control-ii/README.md,star-control-ii
the-ur-quan-masters,The Ur-Quan Masters,2002,star-control-ii,port,"The fans' port of the 3DO source code that Toys for Bob released in 2002. It keeps the number and order of the original code's draws, gives generation a random number generator object of its own by 0.8.0, and since 0.5 adds a four-times close-up of surfaces whose detail isn't seeded from the world",Developer (source code),"[The Ur-Quan Masters](https://sc2.sourceforge.net/), [ChangeLog](https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/ChangeLog?format=raw), [plangen.c](https://sourceforge.net/p/sc2/uqm/ci/3ec5f474b366d7ecc72bec6dfe23367520a1918d/tree/sc2/src/uqm/planets/plangen.c?format=raw)",,star-control-ii
```

**Option B: also Starflight as the root.**
- Family `starflight`, with the two rows above re-tagged to that family.
- `star-control-ii` then gets `parents=starflight` and `relation=influence`, and its `changed` text starts with "Reiche had helped on Starflight, and the game drew 'large inspiration' from it." Add `[Wikipedia, Star Control II](https://en.wikipedia.org/wiki/Star_Control_II)` to its sources and `Wiki` to its evidence.
- "spiritual successor" is an existing relation value and would also fit Wikipedia's wording.

```
starflight,Starflight,1986,,,"The first of this family in the sources: Binary Systems' space game of 270 star systems with 0 to 8 planets each, about 800 in all, made with what its developers called a ""fractal generator""; no source checked for the Star Control II page describes how that generator works",Wiki,"[Wikipedia, Starflight](https://en.wikipedia.org/wiki/Starflight)",,starflight
```

**Either way:**
- Add the markers `<!-- lineage:FAMILY -->` and `<!-- /lineage:FAMILY -->` to the page in a `## Family` section after "How it works" (as on the OpenTTD page). Then run `python3 scripts/lineage.py fix`.
- Add `Wikipedia, Starflight` to `sources.csv` if Option B's links end up on a page.

## 3. Lessons with no rule yet

The page's Lessons table has 15 rows. After a last check against RULES.md, I pointed two rows that said "no rule yet" at existing rules:
- "Save only what the player changed" now cites `DENS-1` ("store player changes separately, as edits applied on top of it").
- "On a map that wraps, make every change wrap" now cites `TEX-5` (textures: "making every stage of it periodic") and `NOISE-15` (noise), and says that terrain has no rule yet.

Still without a rule:

### 3.1 Bias from taking a random value modulo a count (randomness)

- **Evidence:** in orbits.c, the planet type is a byte modulo 59. Since 256 = 4 × 59 + 20, the first 20 types come up 5 times in 256 and the other 39 come up 4 times: a quarter more often.
- **Possible rule:** "Reduce a random number to a range without bias (draw again, or multiply and shift), or check that the bias doesn't matter."
- **Suggested score:** 5.
- **Caveat:** the only source is this code. A general source would have to be found and verified. Candidates I have **not** fetched: Lemire's "Fast Random Integer Generation in an Interval" (2019), or O'Neill's PCG blog post on generating a number in a range.

### 3.2 Make every operation on a wrapping height map wrap (terrain)

- **Evidence:**
  - gentopo.c: each fault line divides the map into two parts that both wrap.
  - The planettopo notes explain why one region always wraps.
  - plangen.c: craters are kept off the seam instead.
- **Possible rule:** "On a terrain map that wraps, make every operation wrap, such as faults, craters and filters, or keep it away from the seam."
- **Suggested score:** 5.
- **Note:** this could instead be a sentence added to `TEX-5`.

### 3.3 Compute a value that players see in one place (space)

- **Evidence:** in calc.c, the colour of a planet's orbit on the system map uses a temperature without the greenhouse bonus that the scan in orbit includes. A UQM comment of 2013 had to guess why ("probably there to model a greenhouse effect", "the orbits may not always have the colour you'd expect").
- **Possible rule:** "Compute each fact that players see in one function, so that every view of it agrees."
- **Suggested score:** 4.
- **Caveat:** the only source is code plus a maintainer's comment.

### 3.4 Covered, but worth a sentence in an existing rule

Moon seeds are only the moon's place around its planet: 4 orbits × 64 directions, so at most 256 seeds in the whole game. As a result, moons of the same type in the same place share a height map.
- The page cites `SPACE-4` and `SEED-3`.
- A clause in `SEED-3`, "include the parent's seed in a child's", would cover it.

## 4. Demo idea: "A star system from its address"

A demo that follows the code step by step for one star. It uses **its own** star field, type names, colour tables and palettes: none of the game's star table, names, art or text.

**Address and settings:** `x`, `y`, star size, star colour, `rng=game|pm`, `cap=on|off`, `extra=<step>`, and the step number.

**Contract** (demos/README.md):
- deterministic;
- steps numbered from 1;
- seed and settings in the address;
- run `npm test` after adding it.

Steps:

1. **The address.** Click a star on an invented star field, or type x and y. Show seed = x + (y << 16) as bits.
2. **The generator.** Lehmer ×16807 mod 2³¹−1, done with the quotient-and-remainder method and an unsigned state.
   - The `rng=pm` toggle shows Park and Miller's method.
   - A strip marks the draws where the two differ by 2 (about 1 in 88: 11,341 of 1,000,000 in my test).
   - One draw is kept as the star's own seed.
3. **How many planets.** Draw modulo 10, and draw again on 0. Rejected draws are shown greyed.
4. **Type by star colour.** Split each draw into bytes:
   - the second-lowest byte modulo N (the demo's own small type list) picks a type;
   - the lowest byte is tested against that colour's table (0 never passes, 255 always does).
   - A side histogram over 10,000 draws shows the modulo bias.
5. **Distance with bands.**
   - The minimum depends on star size and whether the planet is a gas giant; the maximum is 15.5 Earth orbits.
   - The bands are 5/8 of an Earth orbit wide. A draw is redone when its band is the same as an earlier planet's or next to one.
   - Ghost rings show the redone draws.
   - `cap=off` with a supergiant and 9 planets shows that the loop has no limit (stop it after N tries and say so). `cap=on` shows a limited version.
6. **Direction and the planet's seed.** One of 64 directions. The position (x, y in orbit) becomes the planet's seed, and the planets are sorted by distance.
7. **Moons.** One draw per planet, using its lowest byte against the thresholds:
   - large rocky: 25% one moon, 5% two;
   - gas giant: 90%, 75%, 50% and 25%.
8. **A system with code of its own.** The toggle runs the default steps, then replaces one planet's type while keeping its seed. Every other planet stays the same, which illustrates TAX-1.
9. **Moon seeds.** Show the 4 × 64 grid of possible moon positions: only 256 seeds. Highlight two moons in different systems that get the same seed, and so the same surface (SEED-3).
10. **Fault formation on a wrapped map.**
    - Seed the generator with the world's seed. Each fault picks two points on the top and bottom edges, and raises one side and lowers the other by the depth.
    - Animate the fault count from 80 to 500.
    - Show the map tiled twice side by side to prove there is no seam.
11. **Craters, dither and repair.**
    - 0 to 200 craters: 1 in 32 large, 4 in 32 medium, the rest small; a raised rim and a sunken floor; none crosses the seam.
    - Dither by up to ±4.
    - Then the repair pass, with a "show overflow" toggle that highlights the heights it fixes.
12. **Gas giant instead.** 10 bands, edges roughened by faults in a strip 5 rows high, then 5 to 8 oval storms placed again until they are 4 cells clear of each other.
13. **Colour and sphere.**
    - The demo's own palettes, cold, normal or hot by temperature.
    - The map wrapped round a sphere lit from the star's direction, tilted by a bell-curve tilt (10 draws added).
14. **The butterfly.** `extra=<step>` adds one extra draw at that step. Every later value in this system changes, while other systems, each seeded from its own address, don't (SEED-10).

**Rules it illustrates:** SEED-3, SEED-6/SEED-7, SEED-10, SPACE-4, TAX-1, TAX-4, DENS-1 (optional extra step: mark nodes as taken, save a bit mask, regenerate), TEX-5/NOISE-15, and the rule-less lessons 3.1 and 3.2.

## 5. Other notes

**Changes made in this session, after the first draft:**
- **Step 1.** It now says that Wikipedia, citing a third-party article of 2008 (John Harris, Gamasutra), calls the star map's generation "algorithmically assisted". The developers' 2023 post says the map was laid out by hand, and the code holds only the finished table. I didn't fetch the 2008 article; the page cites only Wikipedia for the remark.
- **Intro.** "about 3,800 planets" is now "3,800 planets", as Wikipedia has it.
- **Lessons.** Two rows now point at `DENS-1` and `TEX-5` (see 3).

**Numbers checked by script** (scratchpad `r44/scscripts/`, run with `python3 -I` on the clone's plandata.c):
- 502 stars: 469 dwarfs, 24 giants and 9 supergiants.
- Colours: 105 red, 102 green, 102 orange, 85 blue, 55 yellow and 53 white.
- 54 stars with an index, 45 distinct indexes.
- x runs from 62 to 9,960 and y from 35 to 9,979. No two stars share a position.
- Rocky types: 36 cratered and 14 topographic.
- `pm/pm.c`:
  - The first divergence from the minimal standard is at draw 14 from seed 1.
  - The intermediate is negative in 11,341 of 1,000,000 draws.
  - After 10,000 draws from seed 1, the game gives 1044743993 and Park and Miller's method gives 1043618065.

**Pronouns.** I named no one with he or she. PhracturedBlue, Maciel, van den Boom, Gerstein, Reiche and Ford appear by name only.

**Game content.** The page uses none of the game's art or text. The short quotes are code comments and interview lines.
