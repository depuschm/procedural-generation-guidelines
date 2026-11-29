# Families of games

A game often descends from another and changes how it generates its content: it adds a step, drops one, or uses a different algorithm. This page shows every line of descent that the [example pages](README.md) record, as one tree. It describes what each game changed, not whether that was an improvement, and it only links two games when a source says what one took from the other, so every family here is incomplete.

All of it comes from one data file, [lineage.csv](lineage.csv), with a row per game: its year, the games it descends from and how (a fork, a port, a sequel, a clone or an influence), what it changed in generation, the evidence and the sources. The tree, the table of families and the family table on each game's page are generated from it by `python3 scripts/lineage.py fix`, and the checks fail when a row has no source or a table is out of date. To add a game or a family, follow step 3 for examples in [CONTRIBUTING.md](../CONTRIBUTING.md).

## The tree

Each arrow points from a game to one that descends from it, and says how. A thick border marks a game with a page of its own; the others are described only in their family's table.

<!-- lineage-tree -->

```mermaid
flowchart LR
  subgraph f_rogue ["Rogue's family"]
    g_rogue["Rogue<br/>1980"]
    g_hack["Hack<br/>1982"]
    g_moria["Moria<br/>1983"]
    g_nethack["NetHack<br/>1987"]
    g_umoria["Umoria<br/>1987"]
    g_angband["Angband<br/>1990"]
    g_linley_crawl["Linley's Dungeon Crawl<br/>1997"]
    g_dungeonmaker["DungeonMaker<br/>2002"]
    g_dcss["Dungeon Crawl Stone Soup<br/>2006"]
    g_brogue["Brogue<br/>2009"]
    g_angband_3_3["Angband 3.3<br/>2011"]
    g_cogmind["Cogmind<br/>2015"]
    g_angband_4_2["Angband 4.2<br/>2020"]
    g_brogue_ce["Brogue: Community Edition<br/>2020"]
  end
  subgraph f_elite ["Elite's family"]
    g_elite["Elite<br/>1984"]
    g_frontier_elite_2["Frontier: Elite II<br/>1993"]
    g_frontier_first_encounters["Frontier: First Encounters<br/>1995"]
    g_oolite["Oolite<br/>2004"]
    g_elite_dangerous["Elite Dangerous<br/>2014"]
  end
  subgraph f_spelunky ["Spelunky's family"]
    g_spelunky["Spelunky<br/>2008"]
    g_dead_cells["Dead Cells<br/>2017"]
  end
  g_rogue -->|based on| g_hack
  g_rogue -->|based on| g_moria
  g_hack -->|fork| g_nethack
  g_moria -->|port| g_umoria
  g_umoria -->|variant| g_angband
  g_elite -->|sequel| g_frontier_elite_2
  g_frontier_elite_2 -->|sequel| g_frontier_first_encounters
  g_nethack -->|influence| g_linley_crawl
  g_elite -->|clone| g_oolite
  g_linley_crawl -->|fork| g_dcss
  g_rogue -->|rewrite| g_brogue
  g_angband -->|version| g_angband_3_3
  g_frontier_first_encounters -->|sequel| g_elite_dangerous
  g_dungeonmaker -->|influence| g_cogmind
  g_spelunky -->|influence| g_dead_cells
  g_angband_3_3 -->|version| g_angband_4_2
  g_brogue -->|continuation| g_brogue_ce
  classDef page stroke-width:3px
  class g_rogue,g_nethack,g_angband,g_angband_3_3,g_angband_4_2,g_dcss,g_brogue,g_cogmind,g_brogue_ce,g_elite,g_spelunky,g_dead_cells page
```

<!-- /lineage-tree -->

## The families

<!-- lineage-families -->

| Family | Games | Years | Table |
| --- | --- | --- | --- |
| Rogue's family | 14 | 1980 to 2020 | [Rogue's descendants](rogue/README.md#rogues-descendants) |
| Elite's family | 5 | 1984 to 2014 | [Elite's family](elite/README.md#elites-family) |
| Spelunky's family | 2 | 2008 to 2017 | [Spelunky's family](spelunky/README.md#spelunkys-family) |

<!-- /lineage-families -->
