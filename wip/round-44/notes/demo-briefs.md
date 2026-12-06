# The briefs given to the three demo builders

Each was run as a background demo-building agent. Paths under the scratchpad are from the session of 6 December 2026; in a new machine, use the copies in this folder instead.

## sc2-systems

````text
Build one interactive demo for the repository at /home/user/procedural-generation-guidelines: `demos/sc2-systems.html`, "A star system from its address". It follows, step by step, how Star Control II's code (as released by its developers, The Ur-Quan Masters) rebuilds a star system's planets, moons and surfaces from the star's position on the map, using a star field, type names, colour tables and palettes that are the demo's own.

## Read first
- `demos/README.md`: the demo contract. Follow all of it: one self-contained HTML file, deterministic (no `Math.random`), the seed and every setting in the page's address, steps numbered from 1 with one idea per step, light and dark mode, the compact embed mode (`embed=1`), the test hook, and a footer that lists what comes from the sources and everything that is the page's own. "Summarise in your own words: don't copy code or text from them."
- Recent demos as models of structure and quality: `demos/constrained-markov.html`, `demos/float-seeds.html` and `demos/ranged-dice.html`. `demos/galaxy-from-seed.html` already shows a galaxy from a seed; don't repeat it.
- `examples/star-control-ii/README.md`: the page this demo will be embedded on. Every number the demo shows as the game's must match this page and the code.
- The plan: section 4, "Demo idea: A star system from its address" (from line 312 to the end of section 4), of /tmp/claude-0/-home-user-procedural-generation-guidelines/e46c5e9d-98ee-5d17-b861-c08698700110/scratchpad/r44/pages/star-control-ii-notes.md. It proposes 14 steps and the address settings. You may merge or reorder steps if that reads better, but keep one idea per step. Section 3 of the same file lists the lessons the page has no rule for yet (3.1 modulo bias, 3.2 wrapping height maps); the demo should show both.
- The code: the GPL source of The Ur-Quan Masters, cloned at /tmp/claude-0/-home-user-procedural-generation-guidelines/e46c5e9d-98ee-5d17-b861-c08698700110/scratchpad/r44/repos/uqm/sc2/src/ (start with `libs/math/random.c`, `libs/math/random2.c`, `uqm/planets/calc.c`, `uqm/planets/gentopo.c`, `uqm/planets/plangen.c`, `uqm/planets/solarsys.c`, `uqm/planets/generate/gendefault.c` and `uqm/plandata.c` for the type data), and the 0.8.0 copies of the same files in /tmp/claude-0/-home-user-procedural-generation-guidelines/e46c5e9d-98ee-5d17-b861-c08698700110/scratchpad/r44/v080/. My test scripts for the generator are in /tmp/claude-0/-home-user-procedural-generation-guidelines/e46c5e9d-98ee-5d17-b861-c08698700110/scratchpad/r44/scscripts/ (`pm/` has the comparison with Park and Miller's method). Read the code to understand it; implement everything from your own reading.

## Constraints
- Don't use the game's star table, star names, planet type names, colour tables, palettes, art, music or text. Make your own small star field, star sizes and colours, type list and palettes, and say in the footer that they were made for the page. The generator's constants and step order (the multiplier, the seed formula, the band width, the thresholds) are facts about the method and may be used, with the source named in the footer.
- Don't copy code. Short identifiers are fine in the footer to say where a step comes from (file and function).
- Where the code does something the page calls a flaw (the modulo bias, the loop with no limit, the 256 moon seeds), show it faithfully and say plainly what happens; the `cap=off` loop must still stop after a fixed number of tries and say so on screen.
- Don't edit any other file in the repository and don't commit. Don't use Firecrawl. Refer to people with they/them.
- Two other agents are building other demos at the same time in the same tree. Touch only `demos/sc2-systems.html` and your scratch folder.

## Check
- Run `timeout 300 env PGG_CHROMIUM=/opt/pw-browsers/chromium node scripts/test_demos.mjs sc2-systems` from the repository root until it passes.
- Take screenshots of every step at 700 px and 390 px wide, in light and dark mode, with Playwright (pre-installed; `require('playwright')` works, `chromium.launch()` needs no options). Save them in /tmp/claude-0/-home-user-procedural-generation-guidelines/e46c5e9d-98ee-5d17-b861-c08698700110/scratchpad/r44/demos/sc2-systems/. Look at them and fix overlapping or cut-off text, unreadable labels and empty views.
- Check the generator against the code: from the same seed, the demo's first draws (both `rng=game` and `rng=pm`) must equal what the C code gives. Write a small C or Python check in your scratch folder and report the numbers.

## Report back
1. The final list of steps, each with its title.
2. For each step, what comes from the code (file and function) or the page, and what is the demo's own.
3. Suggested embeds: the page, the paragraph to put it after, `data-step` and `data-steps`. At least `examples/star-control-ii/README.md`; also any of `general/randomness.md`, `specific/space/README.md` or `specific/terrain/README.md` that a step clearly illustrates (name the step range for each).
4. A one-line description for the table in `demos/README.md`.
5. The test result, and the generator check's numbers.
````

## quake-bot-breeding

````text
Build one interactive demo for the repository at /home/user/procedural-generation-guidelines: `demos/quake-bot-breeding.html`, "Breeding bot tastes". It shows how Quake III Arena's bot code breeds a bot character's item weights (trees of fuzzy weights) by duels, ranking, interbreeding and mutation, and compares, step by step, the method van Waveren's 2001 thesis describes with what the 1.32 source code does.

## Read first
- `demos/README.md`: the demo contract. Follow all of it: one self-contained HTML file, deterministic from a seed (no `Math.random`), the seed and every setting in the page's address, steps numbered from 1 with one idea per step, light and dark mode, the compact embed mode (`embed=1`), the test hook, and a footer that lists what comes from the sources and everything that is the page's own. "Summarise in your own words: don't copy code or text from them."
- Recent demos as models of structure and quality: `demos/constrained-markov.html`, `demos/expressive-range.html` and `demos/ranged-dice.html`. Look at `demos/dynamic-scripting.html` and `demos/map-elites.html` too, so as not to repeat them.
- `examples/quake-iii-arena/README.md`: the page this demo will be embedded on. Every claim the demo makes about the thesis or the code must match this page.
- The plan: section 5, "Demo idea: Breeding bot tastes" (from line 312 to the end), of /tmp/claude-0/-home-user-procedural-generation-guidelines/e46c5e9d-98ee-5d17-b861-c08698700110/scratchpad/r44/pages/quake-iii-arena-notes.md. It proposes 10 steps, a "thesis" / "1.32 code" toggle and the address settings. Section 2 of the same file, points (a) to (g), says exactly where the code differs from the thesis, with file and line numbers; the toggle must show each of those differences. You may merge or reorder steps if that reads better, but keep one idea per step.
- The thesis: J.M.P. van Waveren, "The Quake III Arena Bot", TU Delft, 2001. Text at /tmp/claude-0/-home-user-procedural-generation-guidelines/e46c5e9d-98ee-5d17-b861-c08698700110/scratchpad/r44/thesis/t.txt (PDF t.pdf in the same folder). Read chapters 8 and 9 (fuzzy logic, weights, genetic selection) in full.
- The code: id Software's GPL release, cloned at /tmp/claude-0/-home-user-procedural-generation-guidelines/e46c5e9d-98ee-5d17-b861-c08698700110/scratchpad/r44/repos/q3/code/ (`botlib/be_ai_weight.c`, `botlib/be_ai_gen.c`, `botlib/be_ai_goal.c`, `game/ai_main.c`, and the other files the notes name). Read it to understand it; implement everything from your own reading.

## Constraints
- Fitness is a stand-in: duels are simulated from the two bots' weights with the seeded generator, not real Quake. The demo must say so on the duel step and in the footer, and must not present its measured ranks or trends as the game's.
- Use items of the demo's own, with plain invented names; no Quake III item, weapon or character names, art or text. The thesis's example numbers for one weight (1→0, 50→70, 100→77, 200→80) may be used as the thesis's, with the section named.
- The thesis is "all rights reserved": summarise it, quote at most a few words.
- Don't copy code. File and function names are fine in the footer to say where a step comes from.
- Don't edit any other file in the repository and don't commit. Don't use Firecrawl. Refer to people with they/them.
- Two other agents are building other demos at the same time in the same tree. Touch only `demos/quake-bot-breeding.html` and your scratch folder.

## Check
- Run `timeout 300 env PGG_CHROMIUM=/opt/pw-browsers/chromium node scripts/test_demos.mjs quake-bot-breeding` from the repository root until it passes.
- Take screenshots of every step at 700 px and 390 px wide, in light and dark mode, in both modes of the toggle, with Playwright (pre-installed; `require('playwright')` works, `chromium.launch()` needs no options). Save them in /tmp/claude-0/-home-user-procedural-generation-guidelines/e46c5e9d-98ee-5d17-b861-c08698700110/scratchpad/r44/demos/quake-bot-breeding/. Look at them and fix overlapping or cut-off text, unreadable labels and empty views.

## Report back
1. The final list of steps, each with its title.
2. For each step, what comes from the thesis (section) or the code (file and function), and what is the demo's own.
3. Suggested embeds: the page, the paragraph to put it after, `data-step` and `data-steps`. At least `examples/quake-iii-arena/README.md`; also any general or specific page whose rules a step clearly illustrates (the notes name `SBS-1`, `SBS-2`, `BHV-4`, `BHV-9` and `TAX-16`; check each rule's text in the repository before suggesting it).
4. A one-line description for the table in `demos/README.md`.
5. The test result.
````

## dreams-edits

````text
Build one interactive demo for the repository at /home/user/procedural-generation-guidelines: `demos/dreams-edits.html`, "A sculpture from a list of edits". It is a 2D version of the geometry pipeline Alex Evans described for Dreams in the 2015 SIGGRAPH talk "Learning from failure": a seeded list of simple shapes that add, subtract or colour with a soft blend, evaluated hierarchically with per-cell lists of the edits that can touch each cell, turned into one point per surface voxel, ordered along a Hilbert curve into clusters, thinned across levels of detail, and drawn as splats.

## Read first
- `demos/README.md`: the demo contract. Follow all of it: one self-contained HTML file, deterministic from a seed (no `Math.random`), the seed and every setting in the page's address, steps numbered from 1 with one idea per step, light and dark mode, the compact embed mode (`embed=1`), the test hook, and a footer that lists what comes from the source and everything that is the page's own. "Summarise in your own words: don't copy code or text from them."
- Recent demos as models of structure and quality: `demos/constrained-markov.html`, `demos/simplex-noise.html` and `demos/erosion-filter.html`.
- `demos/meshing.html`: an existing demo of distance-function fields, marching squares and dual methods, already embedded on the Dreams page. Don't repeat it: the last step should link to it rather than redo it.
- `examples/dreams/README.md`: the page this demo will be embedded on, and `general/density-functions.md` and `specific/meshes/README.md`, where it may also go. Every claim the demo makes about the talk must match the talk and this page.
- The plan: section 4, "Demo idea: A sculpture from a list of edits" (from line 106 to the end), of /tmp/claude-0/-home-user-procedural-generation-guidelines/e46c5e9d-98ee-5d17-b861-c08698700110/scratchpad/r44/pages/dreams-notes.md. It proposes 12 steps with the slides each one follows, and lists what the demo has to choose because the talk skips it. You may merge or reorder steps if that reads better, but keep one idea per step. Every choice from that list must appear in the footer as the page's own.
- The source: Alex Evans, "Learning from failure", SIGGRAPH 2015 Advances in Real-Time Rendering, https://advances.realtimerendering.com/s2015/AlexEvans_SIGGRAPH-2015-sml.pdf. A text copy with page markers is at /tmp/claude-0/-home-user-procedural-generation-guidelines/e46c5e9d-98ee-5d17-b861-c08698700110/scratchpad/r44/dreams-paged.txt. Read the slides the plan names (5 to 49 and 105 to 118) in full. The max-norm paper the talk cites (Varadhan et al., 2003) is at /tmp/claude-0/-home-user-procedural-generation-guidelines/e46c5e9d-98ee-5d17-b861-c08698700110/scratchpad/r44/fetch-dreams/maxnorm.pdf if you need it.

## Constraints
- Use shapes, colours and textures of the demo's own; no Dreams art, characters, screenshots or text. The talk is pre-release: say in the footer that it describes the engine in 2015 and not necessarily what shipped.
- Where the game's roulette and jitter change every frame, make them deterministic with a seeded hash, as the plan says, and say so.
- Keep it fast: if 256 × 256 is too slow for some step on a phone, use a smaller grid for that step and say so.
- Don't edit any other file in the repository and don't commit. Don't use Firecrawl. Refer to people with they/them.
- Two other agents are building other demos at the same time in the same tree. Touch only `demos/dreams-edits.html` and your scratch folder.

## Check
- Run `timeout 300 env PGG_CHROMIUM=/opt/pw-browsers/chromium node scripts/test_demos.mjs dreams-edits` from the repository root until it passes.
- Take screenshots of every step at 700 px and 390 px wide, in light and dark mode, with Playwright (pre-installed; `require('playwright')` works, `chromium.launch()` needs no options). Save them in /tmp/claude-0/-home-user-procedural-generation-guidelines/e46c5e9d-98ee-5d17-b861-c08698700110/scratchpad/r44/demos/dreams-edits/. Look at them and fix overlapping or cut-off text, unreadable labels and empty views.
- Check that the culled evaluation gives the same field as brute force wherever it matters (near the surface), and report the largest difference and the share of evaluations saved.

## Report back
1. The final list of steps, each with its title.
2. For each step, what comes from the talk (slide numbers) and what is the demo's own.
3. Suggested embeds: the page, the paragraph to put it after, `data-step` and `data-steps`. At least `examples/dreams/README.md`; also `general/density-functions.md` or `specific/meshes/README.md` if a step range clearly illustrates a paragraph or rule there.
4. A one-line description for the table in `demos/README.md`.
5. The test result, the largest field difference and the share of evaluations saved.
````

