---
status: accepted
date: 2026-11-28
decision-makers: depuschm
---

# Build interactive demos in the repository, and embed them in the pages

## Context and Problem Statement

Procedural generation is easiest to understand by changing a parameter and watching the result: the best explanations, such as Red Blob Games' articles, are interactive. The sister project is reference-first and links instead of rewriting. Should this project only link to existing demos, or build its own?

## Decision Drivers

* Readers learn by trying things while they read, at the point where the text needs it.
* Existing demos are excellent but scattered, each with its own controls, and they can't be opened at a chosen step from our pages.
* Demos must not replace sources, and must not become a maintenance burden.

## Considered Options

* Link to existing demos only
* Embed third-party demos in frames
* Build our own demos in the repository, following one contract, and link to the best existing ones as well

## Decision Outcome

Chosen option: "Build our own demos", following the contract in [demos/README.md](../../demos/README.md):

* Each demo is one self-contained HTML file that explains one generator step by step, after a named source, which its footer cites.
* It's deterministic: the seed and settings live in the address, so a link reproduces the exact result.
* It can be embedded at any step, or range of steps, so **one demo can appear at different steps on different pages**: the noise page shows the terrain demo's turbulence step, the caves page its cave steps.
* Pages still cite the sources the demo implements, and keep linking to the best existing interactive explanations under "Adopted references".

### Consequences

* Good, because readers can try every idea where they read about it, with the same controls everywhere.
* Good, because demos open at the step the text discusses, and their links reproduce what the reader saw.
* Bad, because demos are code to maintain. The contract keeps them small and dependency-free, and `npm test` checks every demo on every push.
* Neutral, because demos are licensed as code (MIT), like the scripts and skills.

### Confirmation

CI runs `npm test` ([scripts/test_demos.mjs](../../scripts/test_demos.mjs)): every demo loads without errors, renders identical pixels for the same address, renders different results for different seeds, hides its full-page parts when embedded, posts its height, and doesn't scroll sideways on a phone.
