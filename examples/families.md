# Families of games

A game often descends from another and changes how it generates its content: it adds a step, drops one, or uses a different algorithm. This page shows every line of descent that the [example pages](README.md) record, as one tree. It describes what each game changed, not whether that was an improvement, and it only links two games when a source says what one took from the other, so every family here is incomplete.

All of it comes from one data file, [lineage.csv](lineage.csv), with a row per game: its year, the games it descends from and how (a fork, a port, a sequel, a clone or an influence), what it changed in generation, the evidence and the sources. The tree, the table of families and the family table on each game's page are generated from it by `python3 scripts/lineage.py fix`, and the checks fail when a row has no source or a table is out of date. To add a game or a family, follow step 3 for examples in [CONTRIBUTING.md](../CONTRIBUTING.md).

## The tree

Each arrow points from a game to one that descends from it, and says how. A thick border marks a game with a page of its own; the others are described only in their family's table. On the website, click a game with a thick border to open its page, and use the buttons to show one family at a time; games of other families that it descends from are then drawn with a dashed border.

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
    g_zangband["Zangband<br/>1994"]
    g_linley_crawl["Linley's Dungeon Crawl<br/>1997"]
    g_tome_middle_earth["ToME (Tales of Middle Earth)<br/>1998"]
    g_dungeonmaker["DungeonMaker<br/>2002"]
    g_dcss["Dungeon Crawl Stone Soup<br/>2006"]
    g_brogue["Brogue<br/>2009"]
    g_tales_of_maj_eyal["Tales of Maj'Eyal (ToME4)<br/>2010"]
    g_angband_3_3["Angband 3.3<br/>2011"]
    g_cogmind["Cogmind<br/>2015"]
    g_angband_4_2["Angband 4.2<br/>2020"]
    g_brogue_ce["Brogue: Community Edition<br/>2020"]
    g_rift_wizard["Rift Wizard<br/>2021"]
  end
  subgraph f_elite ["Elite's family"]
    g_elite["Elite<br/>1984"]
    g_frontier_elite_2["Frontier: Elite II<br/>1993"]
    g_frontier_first_encounters["Frontier: First Encounters<br/>1995"]
    g_oolite["Oolite<br/>2004"]
    g_pioneer["Pioneer<br/>2008"]
    g_elite_dangerous["Elite Dangerous<br/>2014"]
  end
  subgraph f_civilization ["Civilization's family"]
    g_civilization["Civilization<br/>1991"]
    g_civilization_ii["Civilization II<br/>1996"]
    g_freeciv["Freeciv<br/>1996"]
    g_civilization_iii["Civilization III<br/>2001"]
    g_civilization_iv["Civilization IV<br/>2005"]
    g_civilization_v["Civilization V<br/>2010"]
    g_civilization_vi["Civilization VI<br/>2016"]
    g_unciv["Unciv<br/>2017"]
    g_civilization_vii["Civilization VII<br/>2025"]
  end
  subgraph f_star_control_ii ["Star Control II's family"]
    g_star_control_ii["Star Control II<br/>1992"]
    g_the_ur_quan_masters["The Ur-Quan Masters<br/>2002"]
  end
  subgraph f_evolved_virtual_creatures ["Evolved Virtual Creatures's family"]
    g_evolved_virtual_creatures["Evolved Virtual Creatures<br/>1994"]
    g_evolution["Evolution<br/>2016"]
    g_lit_creature_forge["LIT Creature Forge<br/>2026"]
  end
  subgraph f_x_com ["UFO: Enemy Unknown (X-COM: UFO Defense)'s family"]
    g_ufo_enemy_unknown["UFO: Enemy Unknown (X-COM: UFO Defense)<br/>1994"]
    g_openxcom["OpenXcom<br/>2010"]
    g_xcom_enemy_unknown["XCOM: Enemy Unknown<br/>2012"]
    g_openxcom_extended["OpenXcom Extended<br/>2014"]
    g_xcom_2["XCOM 2<br/>2016"]
  end
  subgraph f_transport_tycoon_deluxe ["Transport Tycoon Deluxe's family"]
    g_transport_tycoon_deluxe["Transport Tycoon Deluxe<br/>1995"]
    g_openttd["OpenTTD<br/>2004"]
  end
  subgraph f_diablo ["Diablo's family"]
    g_diablo["Diablo<br/>1996"]
    g_diablo_2["Diablo II<br/>2000"]
    g_borderlands["Borderlands<br/>2009"]
    g_borderlands_2["Borderlands 2<br/>2012"]
    g_path_of_exile["Path of Exile<br/>2013"]
    g_chasm["Chasm<br/>2018"]
    g_borderlands_3["Borderlands 3<br/>2019"]
    g_path_of_exile_2["Path of Exile 2<br/>2024"]
    g_borderlands_4["Borderlands 4<br/>2025"]
  end
  subgraph f_ultima_online ["Ultima Online's family"]
    g_ultima_online["Ultima Online<br/>1997"]
    g_star_wars_galaxies["Star Wars Galaxies<br/>2003"]
  end
  subgraph f_age_of_empires ["Age of Empires II's family"]
    g_age_of_empires_ii["Age of Empires II<br/>1999"]
    g_star_wars_galactic_battlegrounds["Star Wars: Galactic Battlegrounds<br/>2001"]
    g_0_ad["0 A.D.<br/>2010"]
  end
  subgraph f_facade ["Façade's family"]
    g_facade["Façade<br/>2005"]
    g_versu["Versu<br/>2013"]
  end
  subgraph f_dwarf_fortress ["Dwarf Fortress's family"]
    g_dwarf_fortress["Dwarf Fortress<br/>2006"]
    g_rimworld["RimWorld<br/>2013"]
    g_barotrauma["Barotrauma<br/>2019"]
  end
  subgraph f_oblige ["OBLIGE Level Maker's family"]
    g_oblige["OBLIGE Level Maker<br/>2007"]
    g_obsidian["Obsidian<br/>2021"]
  end
  subgraph f_left_4_dead ["Left 4 Dead's family"]
    g_left_4_dead["Left 4 Dead<br/>2008"]
    g_left_4_dead_2["Left 4 Dead 2<br/>2009"]
    g_vermintide["Warhammer: End Times – Vermintide<br/>2015"]
    g_back_4_blood["Back 4 Blood<br/>2021"]
  end
  subgraph f_spelunky ["Spelunky's family"]
    g_spelunky["Spelunky<br/>2008"]
    g_ftl["FTL: Faster Than Light<br/>2012"]
    g_worm_run["Worm Run<br/>2013"]
    g_dead_cells["Dead Cells<br/>2017"]
    g_slay_the_spire["Slay the Spire<br/>2017"]
    g_hades["Hades<br/>2018"]
    g_into_the_breach["Into the Breach<br/>2018"]
    g_wildermyth["Wildermyth<br/>2019"]
    g_balatro["Balatro<br/>2024"]
  end
  subgraph f_minecraft ["Minecraft's family"]
    g_minecraft["Minecraft<br/>2009"]
    g_luanti["Luanti (Minetest)<br/>2010"]
    g_vintage_story["Vintage Story<br/>2016"]
    g_deep_rock_galactic["Deep Rock Galactic<br/>2018"]
    g_crafter["Crafter<br/>2021"]
    g_oasis["Oasis<br/>2024"]
  end
  subgraph f_cataclysm ["Cataclysm's family"]
    g_cataclysm["Cataclysm<br/>2010"]
    g_cataclysm_dda["Cataclysm: Dark Days Ahead<br/>2013"]
    g_cataclysm_bn["Cataclysm: Bright Nights<br/>2020"]
  end
  subgraph f_pixel_dungeon ["Pixel Dungeon's family"]
    g_pixel_dungeon["Pixel Dungeon<br/>2012"]
    g_shattered_pixel_dungeon["Shattered Pixel Dungeon<br/>2014"]
  end
  subgraph f_cube_world ["Cube World's family"]
    g_cube_world["Cube World<br/>2013"]
    g_veloren["Veloren<br/>2018"]
  end
  subgraph f_risk_of_rain ["Risk of Rain's family"]
    g_risk_of_rain["Risk of Rain<br/>2013"]
    g_risk_of_rain_2["Risk of Rain 2<br/>2019"]
    g_risk_of_rain_returns["Risk of Rain Returns<br/>2023"]
  end
  subgraph f_rogue_legacy ["Rogue Legacy's family"]
    g_rogue_legacy["Rogue Legacy<br/>2013"]
    g_rogue_legacy_2["Rogue Legacy 2<br/>2020"]
  end
  subgraph f_shadow_of_mordor ["Middle-earth: Shadow of Mordor's family"]
    g_shadow_of_mordor["Middle-earth: Shadow of Mordor<br/>2014"]
    g_shadow_of_war["Middle-earth: Shadow of War<br/>2017"]
  end
  subgraph f_darkest_dungeon ["Darkest Dungeon's family"]
    g_darkest_dungeon["Darkest Dungeon<br/>2015"]
    g_darkest_dungeon_2["Darkest Dungeon II<br/>2021"]
  end
  subgraph f_watch_dogs_2 ["Watch Dogs 2's family"]
    g_watch_dogs_2["Watch Dogs 2<br/>2016"]
    g_watch_dogs_legion["Watch Dogs: Legion<br/>2020"]
  end
  subgraph f_magic_survival ["Magic Survival's family"]
    g_magic_survival["Magic Survival<br/>2018"]
    g_vampire_survivors["Vampire Survivors<br/>2021"]
    g_brotato["Brotato<br/>2022"]
  end
  g_rogue -->|based on| g_hack
  g_rogue -->|based on| g_moria
  g_hack -->|fork| g_nethack
  g_moria -->|port| g_umoria
  g_umoria -->|variant| g_angband
  g_elite -->|sequel| g_frontier_elite_2
  g_angband -->|variant| g_zangband
  g_frontier_elite_2 -->|sequel| g_frontier_first_encounters
  g_civilization -->|sequel| g_civilization_ii
  g_angband -->|influence| g_diablo
  g_civilization -->|clone| g_freeciv
  g_nethack -->|influence| g_linley_crawl
  g_zangband -->|variant| g_tome_middle_earth
  g_diablo -->|sequel| g_diablo_2
  g_civilization_ii -->|sequel| g_civilization_iii
  g_age_of_empires_ii -->|variant| g_star_wars_galactic_battlegrounds
  g_star_control_ii -->|port| g_the_ur_quan_masters
  g_ultima_online -->|influence| g_star_wars_galaxies
  g_elite -->|clone| g_oolite
  g_transport_tycoon_deluxe -->|rewrite| g_openttd
  g_civilization_iii -->|sequel| g_civilization_iv
  g_linley_crawl -->|fork| g_dcss
  g_frontier_elite_2 -->|remake| g_pioneer
  g_diablo -->|influence| g_borderlands
  g_rogue -->|rewrite| g_brogue
  g_left_4_dead -->|sequel| g_left_4_dead_2
  g_age_of_empires_ii -->|influence| g_0_ad
  g_civilization_iv -->|sequel| g_civilization_v
  g_minecraft -->|influence| g_luanti
  g_ufo_enemy_unknown -->|rewrite| g_openxcom
  g_tome_middle_earth -->|rewrite| g_tales_of_maj_eyal
  g_angband -->|version| g_angband_3_3
  g_borderlands -->|sequel| g_borderlands_2
  g_spelunky -->|influence| g_ftl
  g_ufo_enemy_unknown -->|remake| g_xcom_enemy_unknown
  g_cataclysm -->|fork| g_cataclysm_dda
  g_diablo_2 -->|influence| g_path_of_exile
  g_dwarf_fortress -->|influence| g_rimworld
  g_facade -->|influence| g_versu
  g_spelunky -->|influence| g_worm_run
  g_frontier_first_encounters -->|sequel| g_elite_dangerous
  g_openxcom -->|fork| g_openxcom_extended
  g_pixel_dungeon -->|fork| g_shattered_pixel_dungeon
  g_dungeonmaker -->|influence| g_cogmind
  g_left_4_dead -->|influence| g_vermintide
  g_civilization_v -->|sequel| g_civilization_vi
  g_evolved_virtual_creatures -->|influence| g_evolution
  g_minecraft -->|influence| g_vintage_story
  g_xcom_enemy_unknown -->|sequel| g_xcom_2
  g_spelunky -->|influence| g_dead_cells
  g_left_4_dead -->|influence| g_dead_cells
  g_shadow_of_mordor -->|sequel| g_shadow_of_war
  g_ftl -->|influence| g_slay_the_spire
  g_civilization_v -->|remake| g_unciv
  g_diablo -->|influence| g_chasm
  g_minecraft -->|influence| g_deep_rock_galactic
  g_slay_the_spire -->|influence| g_hades
  g_ftl -->|influence| g_into_the_breach
  g_cube_world -->|influence| g_veloren
  g_dwarf_fortress -->|influence| g_barotrauma
  g_borderlands_2 -->|sequel| g_borderlands_3
  g_risk_of_rain -->|sequel| g_risk_of_rain_2
  g_ftl -->|influence| g_wildermyth
  g_angband_3_3 -->|version| g_angband_4_2
  g_brogue -->|continuation| g_brogue_ce
  g_cataclysm_dda -->|fork| g_cataclysm_bn
  g_rogue_legacy -->|sequel| g_rogue_legacy_2
  g_watch_dogs_2 -->|sequel| g_watch_dogs_legion
  g_left_4_dead -->|spiritual successor| g_back_4_blood
  g_minecraft -->|influence| g_crafter
  g_darkest_dungeon -->|sequel| g_darkest_dungeon_2
  g_oblige -->|fork| g_obsidian
  g_dcss -->|influence| g_rift_wizard
  g_tales_of_maj_eyal -->|influence| g_rift_wizard
  g_magic_survival -->|based on| g_vampire_survivors
  g_vampire_survivors -->|influence| g_brotato
  g_risk_of_rain -->|remake| g_risk_of_rain_returns
  g_slay_the_spire -->|influence| g_balatro
  g_minecraft -->|influence| g_oasis
  g_path_of_exile -->|sequel| g_path_of_exile_2
  g_borderlands_3 -->|sequel| g_borderlands_4
  g_civilization_vi -->|sequel| g_civilization_vii
  g_evolved_virtual_creatures -->|based on| g_lit_creature_forge
  classDef page stroke-width:3px
  class g_rogue,g_nethack,g_angband,g_angband_3_3,g_angband_4_2,g_dcss,g_brogue,g_cogmind,g_brogue_ce,g_elite,g_oolite,g_elite_dangerous,g_spelunky,g_dead_cells,g_dwarf_fortress,g_rimworld,g_diablo,g_borderlands,g_borderlands_2,g_borderlands_3,g_borderlands_4,g_ftl,g_slay_the_spire,g_minecraft,g_deep_rock_galactic,g_left_4_dead,g_left_4_dead_2,g_ultima_online,g_star_wars_galaxies,g_path_of_exile,g_shadow_of_mordor,g_rogue_legacy,g_watch_dogs_legion,g_into_the_breach,g_darkest_dungeon,g_wildermyth,g_balatro,g_vampire_survivors,g_brotato,g_hades,g_risk_of_rain_2,g_openttd,g_cube_world,g_veloren,g_cataclysm_dda,g_civilization,g_freeciv,g_luanti,g_vintage_story,g_crafter,g_oasis,g_obsidian,g_shattered_pixel_dungeon,g_age_of_empires_ii,g_0_ad,g_openxcom,g_xcom_2,g_unciv,g_tales_of_maj_eyal,g_rift_wizard,g_star_control_ii,g_worm_run,g_pioneer,g_barotrauma,g_facade,g_versu,g_evolved_virtual_creatures,g_evolution,g_chasm page
```

<!-- /lineage-tree -->

## The families

<!-- lineage-families -->

| Family | Games | Years | Table |
| --- | --- | --- | --- |
| Rogue's family | 18 | 1980 to 2021 | [Rogue's descendants](rogue/README.md#rogues-descendants) |
| Elite's family | 6 | 1984 to 2014 | [Elite's family](elite/README.md#elites-family) |
| Civilization's family | 9 | 1991 to 2025 | [Family](civilization/README.md#family) |
| Star Control II's family | 2 | 1992 to 2002 | [Family](star-control-ii/README.md#family) |
| Evolved Virtual Creatures's family | 3 | 1994 to 2026 | [Family](evolved-virtual-creatures/README.md#family) |
| UFO: Enemy Unknown (X-COM: UFO Defense)'s family | 5 | 1994 to 2016 | [Family](openxcom/README.md#family) |
| Transport Tycoon Deluxe's family | 2 | 1995 to 2004 | [Family](openttd/README.md#family) |
| Diablo's family | 9 | 1996 to 2025 | [Diablo's family](diablo/README.md#diablos-family) |
| Ultima Online's family | 2 | 1997 to 2003 | [Family](ultima-online/README.md#family) |
| Age of Empires II's family | 3 | 1999 to 2010 | [Family](0-ad/README.md#family) |
| Façade's family | 2 | 2005 to 2013 | [Family](versu/README.md#family) |
| Dwarf Fortress's family | 3 | 2006 to 2019 | [Dwarf Fortress's family](dwarf-fortress/README.md#dwarf-fortresss-family) |
| OBLIGE Level Maker's family | 2 | 2007 to 2021 | [Family](obsidian/README.md#family) |
| Left 4 Dead's family | 4 | 2008 to 2021 | [Family](left-4-dead/README.md#family) |
| Spelunky's family | 9 | 2008 to 2024 | [Spelunky's family](spelunky/README.md#spelunkys-family) |
| Minecraft's family | 6 | 2009 to 2024 | [Family](luanti/README.md#family) |
| Cataclysm's family | 3 | 2010 to 2020 | [Family](cataclysm-dda/README.md#family) |
| Pixel Dungeon's family | 2 | 2012 to 2014 | [Family](shattered-pixel-dungeon/README.md#family) |
| Cube World's family | 2 | 2013 to 2018 | [Family](veloren/README.md#family) |
| Risk of Rain's family | 3 | 2013 to 2023 | [Family](risk-of-rain-2/README.md#family) |
| Rogue Legacy's family | 2 | 2013 to 2020 | [Family](rogue-legacy/README.md#family) |
| Middle-earth: Shadow of Mordor's family | 2 | 2014 to 2017 | [Family](shadow-of-mordor/README.md#family) |
| Darkest Dungeon's family | 2 | 2015 to 2021 | [Family](darkest-dungeon/README.md#family) |
| Watch Dogs 2's family | 2 | 2016 to 2020 | [Family](watch-dogs-legion/README.md#family) |
| Magic Survival's family | 3 | 2018 to 2022 | [Family](vampire-survivors/README.md#family) |

<!-- /lineage-families -->
