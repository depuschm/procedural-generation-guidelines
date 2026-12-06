# Round 44: work in progress, saved on 6 December 2026

This branch, `wip/round-44-demos`, keeps unfinished work safe while the demo builders wait for their usage limit to reset (8 December 2026, 12:00 UTC). It is an exception the maintainer approved: nothing here is on `main` or on the site, and nothing here is reviewed enough to publish. When the work is done, it goes to `main` the usual way (files in `demos/`, embeds, indexes, checks) and this branch can be deleted.

## What is here

| Path | What it is | State |
| --- | --- | --- |
| `demos/quake-bot-breeding.html` | "Breeding bot tastes": Quake III Arena's bot code breeding item weights, with a switch between van Waveren's 2001 thesis and the 1.32 code at every step (12 steps) | Built, passes `scripts/test_demos.mjs`, reviewed against the code. Three fixes needed, below |
| `demos/sc2-systems.html` | "A star system from its address": Star Control II's star systems rebuilt from their map position | Unfinished: the builder stopped while making the controls. Passes the contract test, not reviewed |
| `demos/dreams-edits.html` | "A sculpture from a list of edits": a 2D version of the Dreams geometry pipeline from the 2015 talk | Nearly finished: the builder stopped while taking screenshots. Passes the contract test, not reviewed |
| `notes/demo-briefs.md` | The exact brief each builder was given | Paths in it point at the old machine's scratchpad; use this folder's copies |
| `notes/*-notes.md` | The research notes for the three game pages, with each demo's plan (Star Control II section 4, Quake III section 5, Dreams section 4) and the code-versus-thesis points for Quake III (section 2) | Reference |
| `scripts/scscripts/` | Small scripts that checked Star Control II's numbers (star table counts, the generator against Park and Miller's method) | Reference |
| `later/stellaris-source-check-r37.md`, `later/moonlighter-urls.txt` | Inputs for the Moonlighter and Stellaris pages (task 111), which need Firecrawl | Waiting for Firecrawl credits |

## Fixes for the Quake III demo

1. Step 6, code mode: the sentence "With the code's function the same ranks always give the same three bots, except when ranks tie at zero: the bots' order decides, not chance." is unclear. In `be_ai_gen.c`, `GeneticSelection` picks at random only when every rank still in play is zero; for the child, whose ranks are reversed (best minus rank), that happens when all the remaining ranks are equal. Say that instead.
2. Footer: drop "and records no seed" after "the game uses the C library's". Nothing checked supports it (the bot library's `random()` is `rand()` from the C library, through `q_shared.h`, and the engine never calls `srand`).
3. Links: the lede and footer link to `https://github.com/id-Software/Quake-III-Arena`, which couldn't be fetched to verify. Use the commit-pinned release README that the example page already cites: `https://raw.githubusercontent.com/id-Software/Quake-III-Arena/dbe4ddb10315479fc00086f08e25d968b4b43c49/README.txt` (loads, HTTP 200).

The builder's suggested embeds, still to check against each page's paragraphs:

- `examples/quake-iii-arena/README.md`, after the paragraph that follows the "How it works" table: `data-step="6" data-steps="1-12"`.
- `specific/behaviour/README.md`, near `BHV-9`: steps 6 to 8.
- `general/search-based.md`, near `SBS-10`: steps 9 to 12.
- `general/taxonomy.md`, `TAX-16`: step 6 (or 1 to 6).

Its line for `demos/README.md` used the GitHub root link; swap in the README link above.

## Sources to fetch again on a new machine

The copies the builders read aren't saved here, because they are other people's work. All can be fetched or cloned again:

- Star Control II: The Ur-Quan Masters source, `git clone https://git.code.sf.net/p/sc2/uqm`, read at commit `3ec5f474b366d7ecc72bec6dfe23367520a1918d` (the example page names the files and versions).
- Quake III Arena: `git clone https://github.com/id-Software/Quake-III-Arena` and check out `dbe4ddb10315479fc00086f08e25d968b4b43c49`; the thesis is at `https://fabiensanglard.net/fd_proxy/quake3/The-Quake-III-Arena-Bot.pdf`.
- Dreams: `https://advances.realtimerendering.com/s2015/AlexEvans_SIGGRAPH-2015-sml.pdf`; the max-norm paper at `https://gamma.cs.unc.edu/RECONS/maxnorm.pdf`.
