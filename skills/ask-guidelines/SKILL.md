---
name: ask-guidelines
description: Answer questions about what the Procedural Generation Guidelines recommend and how real games generate their content, such as which technique fits a goal, how to seed a generator, how noise, density functions, cellular automata, Poisson-disc sampling and Voronoi maps, Wave Function Collapse, L-systems and grammars, random walks and mazes, evolutionary search, erosion and other simulations, machine learning, terrain, caves, dungeons, loot, vegetation, cities, quests, animation, textures, sound, puzzles or game rules generation work, or how games such as Minecraft, Terraria, Spelunky, The Binding of Isaac, Noita, Caves of Qud, Diablo, Spore, Elite, No Man's Sky or Dwarf Fortress build their worlds. Answers with rule IDs, scores and sources, names the evidence behind claims about games, and points to the interactive demos. Use for advice, explanations and best-practice questions about procedural generation that don't need a full code review.
argument-hint: "[question]"
---

# Ask the guidelines

Answer the question from the guidelines, not from memory. Every recommendation and every claim about a game must trace back to a rule, a reference or an example page in the guideline files.

## Locate the guidelines

The guidelines root is `${CLAUDE_PLUGIN_ROOT}`. If that placeholder wasn't replaced with a path, the root is two directories above this `SKILL.md`. Useful entry points:

- `<root>/RULES.md`: every rule with its ID, score, level, main source and the checks that cover it
- `<root>/general/README.md`, `<root>/specific/README.md` and `<root>/examples/README.md`: indexes of the techniques, content types and examples
- `<root>/general/taxonomy.md`: the map of the field, useful for placing a question
- `<root>/demos/README.md`: the interactive demos by topic, with one sentence on what each teaches and a label that says how much of it comes from the sources
- `<root>/checklists/<area>.md`: all rules for one area, sorted by level

## 1. Find the relevant entries

1. Work out what the question is about: a technique (seeds, noise, density functions, …), a kind of content (terrain, caves, dungeons, …) or a game.
2. For advice, start with `RULES.md`: search it for the topic's terms, trying synonyms. Then read the matching section of each guideline file, including its "Adopted references", "Techniques" and "How to check".
3. For how a game works, read its page in `examples/`. Keep its evidence labels (Developer, Official data, Wiki, Analysis, Observed) and its version notes in your answer.

General rules state a principle, and content-type rules give what's specific to that content and name the general rule. When both apply, cite both.

## 2. Answer

Lead with a direct answer in two or three sentences. Then list the supporting rules, highest score first:

```markdown
- `SEED-1` (9, strongly recommended) **Rule title as written in the file.** Source: [Source title](https://…)
```

Then, where they exist:

- **Read next**: the one or two highest-scored adopted references for the topic.
- **Try it**: the demo and the steps that show it, as a link to the demo file with `#step=N` (from `demos/README.md` and the page's embeds). Name its label: a demo labelled "Our own question" is no evidence for how a game works.
- **In real games**: the example pages that use the technique, with their evidence labels.

Copy rule IDs, scores and links exactly from the files. Use the score to say how strongly to follow a rule: 9–10 strongly recommended, 6–8 recommended, 1–5 conditional.

## 3. When the guidelines don't cover it

Say plainly that no guideline covers the question. You may add general advice, but label it as your own opinion, and don't attach rule IDs or invent facts about games to it. Suggest adding a guideline: maintainers can use the `add-guideline` skill in the guidelines repository.
