# Demos

Interactive demos that the guideline pages embed, so readers learn by changing things while they read. Each demo shows one generator step by step, and one demo can be embedded at different steps on different pages ([ADR-0007](../docs/decisions/0007-interactive-demos-in-the-repository.md)).

| Demo | What it shows | Steps | Sources it implements |
| --- | --- | --- | --- |
| [A world from one function](terrain-pipeline.html) | Side-view terrain built from one function of position: gradient, threshold, jitter, turbulence, heightmap, overhangs, terrain types, caves and depth, caching and cost, a pass that looks at neighbours, and 3D tunnels | 13 | [Tippetts, 3D Cube World Level Generation](https://accidentalnoise.sourceforge.net/minecraftworlds.html) |
| [Rooms on a grid](room-floors.html) | A dungeon floor grown room by room on a grid, with dead ends, a boss room, a hidden room and special rooms | 9 | [Boris the Brave, Dungeon Generation in Binding of Isaac](https://www.boristhebrave.com/2020/09/12/dungeon-generation-in-binding-of-isaac/) |
| [Rooms and mazes](rooms-and-mazes.html) | A dungeon of rooms and winding corridors: scatter rooms, fill the gaps with mazes, connect the regions with a spanning tree and a few extra doors, then fill the dead ends back in | 7 | [Nystrom, Rooms and Mazes: A Procedural Dungeon Generator](https://journal.stuffwithstuff.com/2014/12/21/rooms-and-mazes/) |
| [Caves from cellular automata](cellular-automata.html) | Random fill, the 4-5 rule and its open-space variant, regions found by flood fill, keeping or connecting them, and a neighbouring chunk | 8 | [RogueBasin, Cellular Automata Method for Generating Random Cave-Like Levels](https://www.roguebasin.com/index.php/Cellular_Automata_Method_for_Generating_Random_Cave-Like_Levels) and [the PCG book, chapter 3](https://www.pcgbook.com/chapter03.pdf) |
| [Points, cells and a map graph](sampling-and-voronoi.html) | Random, jittered and Poisson-disc points, Delaunay triangles, Voronoi cells, Lloyd relaxation, the dual graph and a small island | 8 | [Bridson, Fast Poisson Disk Sampling in Arbitrary Dimensions](https://www.cs.ubc.ca/~rbridson/docs/bridson-siggraph07-poissondisk.pdf) and [Patel, Polygonal Map Generation for Games](http://www-cs-students.stanford.edu/~amitp/game-programming/polygon-map-generation/) |
| [Wave Function Collapse](wave-function-collapse.html) | The simple tiled model: tiles and rules, the wave, observing the least uncertain cell, propagation, contradictions with restart or backtracking, and weights | 8 | [Gumin, WaveFunctionCollapse](https://github.com/mxgmn/WaveFunctionCollapse) and [Boris the Brave, Wave Function Collapse Explained](https://www.boristhebrave.com/2020/04/13/wave-function-collapse-explained/) |
| [Plants from rewriting rules](l-systems.html) | L-systems: rewriting, the turtle, brackets, the book's plants, seeded stochastic productions, a forest, and signals that look at their neighbours | 8 | [Prusinkiewicz and Lindenmayer, The Algorithmic Beauty of Plants, chapter 1](https://algorithmicbotany.org/papers/abop/abop-ch1.pdf) |

## The demo contract

Every demo follows these rules, and `npm test` ([`scripts/test_demos.mjs`](../scripts/test_demos.mjs)) checks the ones marked *(tested)*.

### Files

- One self-contained HTML file per demo: `demos/<name>.html`. No external scripts, fonts, images or network requests, and no cookies or storage.
- It works when opened directly from the file system, on the website, and embedded in a page.
- The main drawing is a `<canvas id="view">` with an `aria-label` that describes the current step. *(tested)*
- The footer cites the sources the demo implements, with links. Summarise in your own words: don't copy code or text from them.

### Determinism

- **All generation randomness comes from the seed**, through the demo's own PRNG or hash. Never use `Math.random()` in generation. Picking a new random seed name is the only place where non-seeded randomness is allowed.
- **The same address gives the same pixels**, every time, in the same browser. *(tested)*
- Different seeds give different results. *(tested)*

### State in the address

The address hash holds the whole state, as URL-encoded `key=value` pairs, so a copied link reproduces the exact result:

| Key | Meaning |
| --- | --- |
| `seed` | The seed, any text |
| `step` | The current step, **numbered from 1** |
| `steps` | Optional: a range such as `3-5`. Only these steps get buttons, and Previous/Next stay inside the range |
| `embed` | `1` for the compact embedded layout (below) |
| `more` | `1` to open "More" in the compact embedded layout |
| `theme` | Optional: `light` or `dark`, overriding the system preference, so an embedded demo matches the website's theme toggle |
| *other keys* | The demo's own settings, such as `freq` or `level`. Missing or invalid values fall back to the defaults, clamped to their range |

The demo updates the hash with `history.replaceState` as the reader changes things, and listens for `hashchange`. It never changes the query string (the part before `#`): on the website, an embedded demo gets `?from=` and `fromtitle=` there, the page and embed it sits in. *(tested)*

### Embedded layout (`embed=1`)

Embedded demos are **compact**: the page's own paragraph does the explaining, so the frame shows the picture and the few things a reader needs to try the step, and keeps the rest one click away. A compact embed keeps the paragraph it illustrates on screen.

- Hide everything marked `data-full-only`: at least the title, introduction, notes, gallery and footer. *(tested)*
- **The picture** spans the frame's width, with its height capped at 450 pixels: wide pictures scale down, and square ones are centred.
- **Under the picture**, in this order:
  1. One row with the step buttons of the `steps` range and Previous/Next.
  2. **A caption**: the step's number and title in bold, and at most one short sentence. The full step text moves behind "More".
  3. **At most two key controls** for the current step, inline. Which ones depends on the step: the control that changes what the step is about. That can be "show the inside" or a view switch where they make the step's idea visible, or a legend where the picture needs one to be read.
  4. **A "More" toggle**, a button with `data-more-toggle` and `aria-expanded`, that opens everything else inside the frame: the full step text, the legend, the seed, the other controls, "show the inside" and any view switches. `more=1` in the address opens it, and the address follows the toggle. *(tested)*
  5. **One credit line** with the source and an **"Open full demo"** link (`target="_blank"`) to the same file with the current state, without `embed`, `steps` and `more`. *(tested: the link has `data-open-full`)*
- **Height**: collapsed, at most **660 pixels tall at 700 pixels wide**, and the same height for every step of the range where possible, so the page doesn't jump while the reader steps through. *(tested)*
- Post the page's height to the parent whenever it changes, including when "More" opens and closes, so the website can size the frame without scroll bars: `parent.postMessage({ type: "pgg-demo:height", height }, "*")`, using a `ResizeObserver`. *(tested)*
- Keep the compact layout usable at 390 pixels wide and with a keyboard: the steps, the key controls and "More" must all be reachable.

### Test hook

After every render, set `window.pggDemo = { steps: <number of steps>, step: <current step, from 1>, rendered: <a counter that increases on every render> }`. *(tested)*

### Quality

- One idea per step, with a plain-English explanation of one to four sentences.
- A way to "show the inside": the field, queue or state that drives the current step.
- Light and dark mode, with a three-way **Auto / Light / Dark** switch at the top right of the full page: Auto follows the system and writes nothing, Light and Dark write `theme` to the address, and the canvas palette follows the switch as well as the page. The switch is full-page only (`data-full-only`), because embedded demos take the theme from the website. Labelled controls, `aria-pressed` on step buttons, arrow keys to change step, and no horizontal scrolling at 390 pixels wide.
- Keep a full render fast. Show how long it took where cost is part of the lesson.

## Embedding

See [CONTRIBUTING.md](../CONTRIBUTING.md#5-demos) for the Markdown that embeds a demo in a page. On the website, a small script ([`scripts/build_site.py`](../scripts/build_site.py) writes it to `assets/demos.js`) loads the demo when the reader scrolls to it, passes the website's theme, and sizes the frame.

On the website, every embed has a stable anchor (`#demo-1`, `#demo-2`, … in page order), and the build adds a small script to every demo it publishes. "Open full demo" then opens the full demo in the same tab with the address of the page and embed it came from, and the full demo shows **"← Back to *page*"**, which returns to that embed. The link appears only when the demo was opened from a page of the website, and only for addresses on the website itself. The demo files in this folder don't contain the script; it is `DEMO_BACK_JS` in [`scripts/build_site.py`](../scripts/build_site.py).
