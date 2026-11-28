---
name: pipeline-diagram
description: Draw the pipeline of a procedural generator as a Mermaid diagram, from the code or from a description, such as world generation passes, a noise or density-function module graph, a dungeon generator's stages, or seed derivation. Shows the order of stages, which are functions of position and which are passes that look at neighbours, where seeds flow, and where validation and retries happen, labelled with the techniques and rule IDs from the Procedural Generation Guidelines. Use when the user asks for a diagram, overview or picture of how a generator works, or wants a generator documented visually.
argument-hint: "[path | generator name] [stages | module-graph | seeds]"
---

# Pipeline diagram

Draw how a generator works, so that its structure can be discussed and reviewed.

## 1. Choose the view

- **Stages** (default): the generator's steps in order, as a left-to-right flowchart, like the step tables on the example pages (`examples/*/README.md`).
- **Module graph**: for an implicit generator, the graph of noise and function modules that one position flows through, as in `general/density-functions.md`. Draw it top-down, from the inputs (position, seed) to the output (density, or solid and air).
- **Seeds**: how the world seed becomes the sub-seeds of chunks, levels or systems (`SEED-3`).

Use Mermaid `flowchart` syntax in Markdown, which GitHub and the documentation site render. If the project already has diagrams in another format, update them in that format.

## 2. Gather the facts

From the code: the entry point of generation, then each stage it calls in order (pass lists, generation steps, function calls); the fields and grids each stage reads and writes; where random numbers and seeds enter; loops that retry; and checks that validate. From the user: what the code can't show, such as which stages are planned or why they're ordered that way.

The guidelines root is `${CLAUDE_PLUGIN_ROOT}`, or two directories above this file. Use the terms of `general/taxonomy.md` and the technique pages for the labels.

## 3. Notation

- **Every node** names the stage and its technique, for example `Elevation<br/>fBm noise, 6 octaves`.
- **Kinds of stage**, as classes with a legend under the diagram:
  - `implicit`: a function of position only (`DENS-1`); it can run for any chunk in any order.
  - `pass`: reads neighbours or the whole grid (`DENS-2`); note how far it reads (`DENS-3`).
  - `check`: validates a guarantee (`TAX-1`); draw the retry edge back to where it restarts, labelled with its limit (`TAX-4`).
  - `data`: a field, grid or graph that stages share.
- **Edges** are labelled with what flows: "elevation field", "room graph", "sub-seed". Seed edges are dotted.
- Add rule IDs to the nodes where a rule applies, sparingly.
- Keep it readable: about 20 nodes at most. Split large generators into an overview and one diagram per phase.

## 4. Example

```mermaid
flowchart LR
  seed([World seed]) -.->|hash with chunk x, z| sub([Chunk seed])
  sub -.-> elev[Elevation<br/>fBm, 6 octaves]
  sub -.-> moist[Moisture<br/>fBm, own offset]
  elev --> biome[Biome lookup<br/>elevation × moisture]
  moist --> biome
  biome --> caves[Caves<br/>thresholded ridged noise]
  caves --> water[Water and grass<br/>pass with neighbours]
  water --> check{Spawn reachable?}
  check -->|no, retry ≤ 3, then move spawn| water
  check -->|yes| done([Chunk])
  classDef implicit fill:#dbeafe,stroke:#2563eb
  classDef pass fill:#fef3c7,stroke:#d97706
  classDef check fill:#fee2e2,stroke:#dc2626
  class elev,moist,biome,caves implicit
  class water pass
  class check check
```

*Legend: blue = function of position (any chunk, any order); amber = pass that looks at neighbours; red = check with a retry limit; dotted = seeds.*

## 5. Finish

Put the diagram where the user asks, or next to the generator's design record if there is one (the `generator-design-record` skill). List any stages you inferred rather than found in code, and any open questions.
