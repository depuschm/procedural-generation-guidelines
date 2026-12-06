# Notes for examples/dreams/README.md

Page written: `examples/dreams/README.md` (only that file; no other repository file touched, `rank.py fix` not run).

Checks run:

- `python3 scripts/check_citations.py examples/dreams/README.md`: OK.
- `python3 scripts/rank.py check` (read-only): the only problems for this page are "no score in sources.csv" for the new URLs below, as expected until they are added and `rank.py fix` runs. Nothing else is reported for the page.

All links re-checked on 2026-12-06. "curl" means `curl -L` gave 200 with the content read; "WebFetch" means curl was refused and the page was read with WebFetch.

## 1. Every URL on the page

### External sources (all need rows in sources.csv except the two Quilez pages)

| # | URL | Title for sources.csv | Score | Why that score (RANKING.md) | Fetched | Final URL |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | https://advances.realtimerendering.com/s2015/AlexEvans_SIGGRAPH-2015-sml.pdf | Alex Evans, Learning from Failure: renderers for Dreams PS4 (SIGGRAPH 2015 slides) | 8 | Developer's own talk on the whole geometry pipeline of one game, free, with speaker notes. Not 9: pre-release (artwork marked pre-production, "WIP", "active areas of R&D"), "only covers rendering techniques", skips "lots of implementation details" of the culling, and no later source confirms how much shipped | curl: 200, application/pdf, 34.7 MB, 145 pages, text extracted with page markers | same |
| 2 | https://advances.realtimerendering.com/s2015/index.html | Advances in Real-Time Rendering in Games, SIGGRAPH 2015 (course page) | 5 | Official host of the talk with its abstract and the speaker's bio; secondary to the slides | curl: 200 (note: a bare "Mozilla/5.0" user agent gets 406; curl's default agent and a full browser agent get 200). Listed the PDF as updated 12 August 2015 | same |
| 3 | https://www.mediamolecule.com/blog/article/siggraph_2015 | Media Molecule, Alex at SIGGRAPH 2015: Learning from Failure (2015) | 5 | Developer post, dated 12/08/2015, but only introduces the talk ("only covers rendering techniques"). Its download links on media.lolrus.mediamolecule.com no longer resolve (curl: could not resolve host) | curl: 200 | same |
| 4 | https://www.mediamolecule.com/blog/article/alex_at_umbra_ignite_2015_learning_from_failure_video | Media Molecule, Alex at Umbra Ignite 2015: Learning from Failure (video post) | 4 | Developer post, 02/10/2015, the same talk given in Helsinki as a video. Narrow; the video was NOT watched, and the page says so | curl: 200 | same |
| 5 | https://www.mediamolecule.com/blog/article/announcing_our_winning_engine_name_for_dreams | Media Molecule, Announcing our Winning Engine Name for Dreams! (2015) | 4 | Developer post, 23/10/2015: BubbleBath chosen in a community competition run on the Dream Bubble forums; no technical content | curl: 200 | same |
| 6 | https://en.wikipedia.org/wiki/Dreams_%28video_game%29 | Wikipedia, Dreams (video game) | 4 | Encyclopedia article used only for dates, roles and the one-line engine description; not derived from the game's code | curl: 200, plus the raw wikitext (`action=raw`) | same (encoded parentheses, as the Noita page does) |
| 7 | https://docs.indreams.me/en/create/resources/edit-mode-guide/sculpt/tools | Indreams, Sculpt Mode tools (Dreams user guide) | 7 | Official documentation of the tools that make edits in the current (final) game; describes tools, not the engine. Footer: Dreams Docs Version 11.3.390478 | curl: 200 | same |
| 8 | https://docs.indreams.me/en/create/resources/edit-mode-guide/sculpt/shapes | Indreams, Sculpt Mode shapes | 6 | Official, current, but only the list of shapes | curl: 200 | same |
| 9 | https://docs.indreams.me/en/create/resources/edit-mode-guide/sculpt/add-subtract | Indreams, Add/Subtract | 5 | Official, one narrow detail (coloured subtract) | curl: 200 | same |
| 10 | https://docs.indreams.me/en/create/resources/edit-mode-guide/sculpt/flecks | Indreams, Flecks | 5 | Official, narrow: what flecks are and the 16 fleck types | curl: 200 | same |
| 11 | https://docs.indreams.me/en/create/resources/edit-mode-guide/assembly/tools | Indreams, Assembly tools | 6 | Official, current; one section (Adjust Detail) used: cost colours, consider scale, clones | curl: 200 | same (the guessed subpage .../assembly/adjust-detail is a 404; the entry is on this page) |
| 12 | https://docs.indreams.me/en/create/resources/edit-mode-guide/play-test/heatmaps | Indreams, Heatmaps | 5 | Official, narrow: physics as "a collection of spheres", physics cost setting | curl: 200 | same |
| 13 | https://docs.indreams.me/en/whats-happening/updates/release-notes/dreams/v244 | Indreams, Dreams v2.44 release notes (2022) | 5 | Official, dated 4 May 2022; two relevant lines (Adjust Detail, Luma Noise) | curl: 200 | same (older `/en-US/updates/...` paths redirect to `/en-US/whats-happening/updates/...`) |
| 14 | https://docs.indreams.me/en/whats-happening/updates/release-notes/dreams/v252 | Indreams, Dreams v2.52 release notes (2022) | 5 | Official, dated 7 December 2022; one relevant line (Neatness) | curl: 200 | same |
| 15 | https://docs.indreams.me/en/whats-happening/updates/release-notes/dreams/v264 | Indreams, Dreams v2.64 release notes (2023) | 4 | Official, dated 13 September 2023; used only for "final major update" | curl: 200 | same |
| 16 | https://docs.indreams.me/en/whats-happening/updates/release-notes/dreams/v265 | Indreams, Dreams v2.65 release notes (2025) | 4 | Official, dated 26 February 2025; "A very small patch to update and maintain some backend software" | curl: 200 | same |
| 17 | https://docs.indreams.me/en/whats-happening/news/dreams-support-update | Indreams, Dreams support update (2023) | 5 | Official announcement, 11 April 2023: live support discontinued after 1 September 2023; new server 22 May 2023 | curl: 200 | same |
| 18 | https://iquilezles.org/articles/smin/ | (already in sources.csv: "Quilez, Smooth minimum") | 7 (existing) | Unchanged. Quoted: "Around 2015 the Media Molecule folks making the Dreams game optimized it (or maybe re-developed it, should ask Dave Smith)." and "I've been using their version ever since they published the optimization." Quadratic version: `k *= 4.0; h = max(k-abs(a-b),0)/k; return min(a,b) - h*h*k*(1/4)` | WebFetch (curl gets 404 from this host) | same |
| 19 | https://iquilezles.org/articles/distfunctions/ | (already in sources.csv: "Quilez, Distance functions") | 8 (existing) | Unchanged. Its ellipsoid is in the section of functions that are not exact SDFs (a bound) | WebFetch (curl gets 404) | same |
| 20 | https://gamma.cs.unc.edu/RECONS/maxnorm.pdf | Varadhan et al., Efficient Max-Norm Distance Computation and Reliable Voxelization (2003) | 6 | Primary paper (Varadhan, Krishnan, Kim, Diggavi, Manocha, Eurographics Symposium on Geometry Processing 2003), free, 12 pages; supporting material here, cited by slide 29 | curl: 200, PDF; the slide's http:// URL redirects to this https URL | same |
| 21 | https://www.gamedeveloper.com/design/how-media-molecule-designed-a-fun-and-robust-toolset-for-i-dreams-i- | Jack Yarwood, How Media Molecule designed a fun and robust toolset for Dreams (Game Developer, 2019) | 5 | Article with a developer interview (Jon Eckersley, Abbie Heppe), 17 June 2019; the CSG sentence is the writer's words; spells the prototype author "Anton Kirkczenow" (the talk's slide 40 has "Kirczenow"; the page uses the slide's spelling) | curl: 200 | same |
| 22 | https://www.engadget.com/2015-10-30-dreams-ps4-paris-games-week.html | Aaron Souppouris, 'Dreams' isn't an enigma, it's 'LittleBigPlanet' reborn (Engadget, 2015) | 4 | Journalist's report of a demo, 30 October 2015; "sending the list of actions used to create an object, rather than the result", "less than 50KB" | curl: 200 (the old engadget.com/2015/10/30/... form redirects here) | same |
| 23 | https://dreamskool.wordpress.com/2019/11/27/dreams-under-the-hood-2-with-alex-evans/ | Dreamschool, Dreams under the Hood #2 with Alex Evans (fan summary, 2019) | 4 | Community, non-verbatim summary ("This is not a verbatim script") of a 26 November 2019 stream, published 27 November 2019 by ladylexuk; the summariser warns about technical terms. The stream video was not watched | curl: 200 | same |

### Slides of the PDF that the page relies on

Page N of the PDF is slide N (145 in all). Relied on: 3, 4 (and the pre-production caveat on 4 to 7 and later), 5, 7, 8, 10, 11, 12, 17, 18 to 20, 21, 22, 23, 24, 25, 26, 28, 29, 30, 31, 33, 34, 39, 40, 41, 43, 46, 47 to 49, 50 to 52, 54, 56 to 80 (volumetric billboards 56 to 58, Gigavoxels 64, bricks 67 to 70, OIT 71 to 80), 81 to 104 (refinement renderer, "4x-10x" on 104), 105 to 109, 110, 111, 112, 113, 114, 115, 116 to 118, 123, 125, 138, 144, 145.

Exact short quotes used from the talk: "NB! Pre-production/concept/prototype artwork. Not representative of final game." (slide 4 on); "simple list, not tree" (7); "distance-like" (10); "the core idea of lists of simple SDF elements, is still how all sculptures are made in dreams" and "first pillar" (12); "pretty expensive" (19); "great for incremental edits, but terrible for loading and animation", "a fast evaluator" (20); "much to the chagrin" (22); "too many" (23); "really tricky" (26); "breaks ALL THE CULLING", "lots of implementation details" and the soft_min formula from the speaker notes (30; the slide image has a typo, `abs(a,b)`, the notes have `abs(a - b)`, the page quotes the notes); "mushy" (41); "Pick one" (49); "without a human artist in the loop" (54); "the main engine a lot of the artists used for a couple of years" (70); "untextured" (105); "the only thing that has survived all this upheaval" (108); "so loved" (109); "EVERYTHING", "at evaluation time", "another talk" (110); "IIRC" (111); "a cloud of clouds of point clouds" (123); "WIP land" (138); "active areas of R&D" (144).

### Internal links on the page

- `../../RANKING.md`
- `../../general/taxonomy.md#what-is-generated-the-six-layers`, `#how-a-generator-behaves-seven-axes`, `#TAX-3`, `#TAX-9`, `#TAX-18`
- `../../specific/meshes/README.md#techniques`, `#finishing-and-cost`, `#MESH-1`, `#MESH-2`, `#MESH-4`, `#MESH-7`, `#MESH-8`, `#MESH-18`, `#MESH-20`
- `../../general/density-functions.md#techniques`, `#cost`, `#DENS-6`
- `../../specific/textures/README.md#TEX-12`
- `../../demos/meshing.html#step=1&steps=1-7` (embed `data-demo="meshing" data-step="1" data-steps="1-7"`; the page says the demo illustrates the techniques and does not follow the talk)

## 2. Rows to add to other files

### examples/README.md, under "### Tools and other media" (after ANGELINA, alphabetical)

Wikipedia gives the genre as "Game creation system", which fits no existing heading; "Tools and other media" is the closest. (Alternative: a new heading such as "### Creation games", if more such examples are planned.)

```markdown
- [Dreams](dreams/README.md) (game creation system, PS4, 2020): sculptures kept as flat lists of simple shapes that add, subtract or colour with a soft blend, evaluated on the GPU into a sparse distance field by hierarchical culling with max-norm bounds, then into clusters of points drawn as splats, as of a 2015 developer talk given after three renderers had been dropped; content made from what players sculpt, with no seed.
```

### README.md (root), Examples table, in the "Tools and other media" group (after ANGELINA)

```markdown
|  | [Dreams](examples/dreams/README.md) | Sculptures kept as lists of simple shapes with soft blends, turned into a sparse distance field and then into points drawn as splats, from the technical director's 2015 talk; generated from what players sculpt, with no seed |
```

### specific/meshes/README.md, "Used in" table (`| Example | How it generates this content | Source |`)

```markdown
| [Dreams](../../examples/dreams/README.md) | Keeps every sculpture as a flat list of simple shapes that add, subtract or colour with a soft blend, evaluates it hierarchically into a sparse distance field, and turns that into clusters of points with one point cloud per mip level, drawn as splats; marching cubes, dual contouring and two volume renderers were tried and dropped (Developer, 2015 talk, before release) | [Evans, Learning from Failure](https://advances.realtimerendering.com/s2015/AlexEvans_SIGGRAPH-2015-sml.pdf) |
```

### general/density-functions.md, "Used in" table (`| Example | How it uses this | Source |`)

```markdown
| [Dreams](../examples/dreams/README.md) | A field defined only by a list of player-placed signed distance shapes, joined by a soft minimum that equals the hard minimum beyond a radius, so that a hierarchical evaluator can cull shapes from each cell; distances are bounded in the max norm (Developer, 2015 talk, before release) | [Evans, Learning from Failure](https://advances.realtimerendering.com/s2015/AlexEvans_SIGGRAPH-2015-sml.pdf) |
```

### Optional: general/taxonomy.md, "Used in" table (`| Example | Where it sits on the map | Source |`)

```markdown
| [Dreams](../examples/dreams/README.md) | Game bits generated online from what players sculpt, with no seed: the player places every shape of a sculpture, and the engine makes its surface and the points that are drawn (Developer, 2015 talk; Analysis, 2019) | [Evans, Learning from Failure](https://advances.realtimerendering.com/s2015/AlexEvans_SIGGRAPH-2015-sml.pdf) |
```

No lineage markers were added and no "Family" section was written: no source describes Dreams' generator as descended from another game's.

## 3. Lessons on the page that have no rule yet

Each is named on the page as "<page>: no rule yet". Suggested wording, placement and sources, for whoever writes rules:

1. **Allow only edits whose reach you can bound** (general/density-functions.md, "Cost" or "Graph structure"). Dreams left out domain deformation and non-local effects such as blur, so a long list of edits can be culled per cell. Source: Evans, slides 22 and 30. Note: the shipped game has a "stretch" tool that stretches or squashes part of a sculpture; the guide doesn't say how it works, so it isn't evidence either way.
2. **Make a blend's reach finite, and allow for it when culling** (general/density-functions.md, "Cost"; extends DENS-6). The soft minimum must equal the hard minimum beyond its radius, or no shape can ever be culled; culling must add the blend radius. Sources: Evans, slide 30; Quilez, Smooth minimum.
3. **Evaluate a long list of shapes hierarchically, with a list of candidate shapes per cell** (general/density-functions.md, "Cost"). Coarse grid, split near the surface only, stop in empty and full cells; Dreams reports over 99% culled. Sources: Evans, slides 24 to 26, 33 and 34.
4. **Bound distances in the norm that matches the cells** (general/density-functions.md, "Cost"). Max norm: a ball is a cube like a cell, and many shapes need only quadratics; not rotation-invariant. Sources: Evans, slide 29; Varadhan et al., 2003.
5. **Let the look decide the representation, and keep the tools players love** (specific/meshes/README.md, "Choosing a method"). The renderer was changed for art direction; the sculpting tools and evaluator stayed. Source: Evans, slides 105 to 109. (This may be judged a production lesson rather than a generation rule.)
6. **Make parallel generation output come out in a fixed order** (specific/meshes/README.md, "Finishing and cost", or general/randomness.md; TEX-12 is the texture version). An ordered append buffer gave GPU meshing a deterministic output order; Hilbert order kept output cache-friendly. Source: Evans, slides 50 to 52 and 112.

Lessons linked to existing rules: MESH-7 and TAX-18 (recipe), MESH-1 and DENS-6 (field for carving and blending), MESH-4 (margin of valid samples), MESH-2 and MESH-8 (meshing methods tested), MESH-18 (automatic levels of detail), TAX-9 and TAX-3 (debug and cost views), TAX-3 and MESH-20 (evaluate once).

## 4. Demo idea: "A sculpture from a list of edits" (2D, following the talk)

A 2D version of the 2015 pipeline on a canvas of, say, 256 × 256 voxels. Deterministic: a seed in the address makes the edit list (and the hash used for Russian roulette); settings (blend radius, resolution limit, margin, norm, LOD) in the address; steps numbered from 1.

Steps:

1. **Edits.** A seeded list of 20 to 200 simple 2D shapes (circle, box, rounded box, ellipse, a "markoid" super-ellipse with its own power per axis, a capsule stroke), each add, subtract or colour, drawn as outlines in list order (slides 5 and 7).
2. **Hard and soft blend.** The field of the list folded left to right, with the hard minimum and with `soft_min(a, b, r)`; a slider for r; show that it equals the hard minimum where the two fields differ by more than r (slides 8 to 10 and 30).
3. **Brute force.** Count the evaluations of every edit at every voxel (slides 22 and 23).
4. **Coarse grid and edit lists.** A 4 × 4 grid; each cell lists the edits that could touch it, with a margin for the blend radius; colour the cells by list length (slides 24 and 25).
5. **Refine.** Split cells near the surface 4 × 4 at a time (the 2D analogue of 4 × 4 × 4) down to a resolution limit; empty and full cells stop early; heatmap of edits per leaf, as on slide 31; counter of evaluations saved (slides 26 and 33 to 34).
6. **Max norm.** Show a cell's bound as a square "ball"; switch between Euclidean and max-norm bounds and compare how many edits survive (slides 28 and 29).
7. **Margins and gaps.** A margin toggle: too little splitting leaves holes in the points, too much multiplies the work (slide 26).
8. **Points.** One point per leaf voxel whose 2 × 2 corners change sign (dual grid), with a normal from the field's gradient and a colour from the colour edits (slide 111).
9. **Hilbert order and clusters.** Sort the points along a Hilbert curve over 4 × 4 bricks, cut them into clusters of N points, and draw each cluster's bounding box (slides 112 and 113).
10. **Levels of detail.** A pyramid of the field at 256, 128 and 64 across, each with its own points; Russian roulette thins a cluster from 100% to 25% before switching level, by a seeded hash per point (slides 113 to 115).
11. **Splats.** Draw the points as discs, then turn density down so each point becomes a larger textured stroke, "megasplats" (slides 116 to 118).
12. **Compare.** The same field contoured by marching squares, linking to `demos/meshing.html` (slides 39 to 49).

What the demo has to choose because the talk skips it:

- The cull test itself: how to bound an edit's effect on a cell (field at the cell centre against the cell's half-size in the chosen norm, plus the blend radius), how the "future soft blend" is accounted for along a right-leaning list, and how colour-only edits are culled. The talk says it is "skipping over lots of implementation details".
- The interval arithmetic: which operations get interval versions, and how tight the bounds are.
- Max-norm distance functions for each primitive (the talk says only "some quadratics"), and how a rotated shape is handled, since the max norm is not rotation-invariant.
- How subtraction uses the soft maximum, whether each edit has its own radius, and how colour edits blend colour (the talk gives no formula for colour).
- The resolution limit, the number of refinement levels, and the margin (the talk gives 1 to 1.5 voxels for the renderers).
- Where in a leaf voxel the point goes (centre, or projected onto the surface along the gradient) and how its normal is computed; the talk says only one point per leaf voxel, on a dual grid "IIRC".
- How the field is filtered for the mip levels, the cluster size in 2D, the distances at which levels switch, and the roulette rate as a function of distance.
- Splat size, jitter and shape. The game's roulette and jitter change every frame; the demo must make them deterministic (seeded hash) to meet the demo contract, and should say so.
