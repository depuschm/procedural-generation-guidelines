# Families of games

A game often descends from another and changes how it generates its content: it adds a step, drops one, or uses a different algorithm. This page shows every line of descent that the [example pages](README.md) record, as one tree. It describes what each game changed, not whether that was an improvement, and it only links two games when a source names the link, so every family here is incomplete. A first game of a family can be one whose content was made by hand: then the row says what a later game took over.

All of it comes from one data file, [lineage.csv](lineage.csv), with a row per game: its year, the games it descends from and how (a fork, a port, a sequel, a clone or an influence), what it changed in generation, the evidence and the sources. The tree, the table of families and the family table on each game's page are generated from it by `python3 scripts/lineage.py fix`, and the checks fail when a row has no source or a table is out of date. To add a game or a family, follow step 3 for examples in [CONTRIBUTING.md](../CONTRIBUTING.md).

## The tree

Each arrow points from a game to one that descends from it, and says how. A thick border marks a game with a page of its own; the others are described only in their family's table. On the website the drawing shows one family at a time: choose it from the first list, or choose any game from the second. Games of other families that a game descends from are drawn with a dashed border, and a click on a game with a thick border opens its page.

<!-- lineage-tree -->

```mermaid
flowchart LR
  subgraph f_hamurabi ["Family of Hamurabi (The Sumer Game)"]
    g_hamurabi["Hamurabi (The Sumer Game)<br/>1968"]
    g_hammurabi["Hammurabi<br/>2017"]
  end
  subgraph f_acrete ["Family of ACRETE (Dole)"]
    g_acrete["ACRETE (Dole)<br/>1969"]
    g_fogg_accrete["Fogg's version<br/>1985"]
    g_starform["starform (Burdick)<br/>1988"]
    g_stargen["StarGen<br/>1999"]
    g_stargen_2["StarGen II<br/>2020"]
  end
  subgraph f_traveller ["Family of Traveller"]
    g_traveller["Traveller<br/>1977"]
    g_cepheus_engine["Cepheus Engine<br/>2016"]
  end
  subgraph f_freecell ["Family of Free Cell (PLATO)"]
    g_free_cell_plato["Free Cell (PLATO)<br/>1978"]
    g_freecell["Microsoft FreeCell<br/>1992"]
  end
  subgraph f_rogue ["Family of Rogue"]
    g_rogue["Rogue<br/>1980"]
    g_hack["Hack<br/>1982"]
    g_moria["Moria<br/>1983"]
    g_nethack["NetHack<br/>1987"]
    g_umoria["Umoria<br/>1987"]
    g_angband["Angband<br/>1990"]
    g_toejam_and_earl["ToeJam & Earl<br/>1991"]
    g_zangband["Zangband<br/>1994"]
    g_linley_crawl["Linley's Dungeon Crawl<br/>1997"]
    g_tome_middle_earth["ToME (Tales of Middle Earth)<br/>1998"]
    g_dungeonmaker["DungeonMaker<br/>2002"]
    g_toejam_and_earl_3["ToeJam & Earl III: Mission to Earth<br/>2002"]
    g_dcss["Dungeon Crawl Stone Soup<br/>2006"]
    g_brogue["Brogue<br/>2009"]
    g_tales_of_maj_eyal["Tales of Maj'Eyal (ToME4)<br/>2010"]
    g_angband_3_3["Angband 3.3<br/>2011"]
    g_dungeons_of_dredmor["Dungeons of Dredmor<br/>2011"]
    g_hyperrogue["HyperRogue<br/>2011"]
    g_keeperrl["KeeperRL<br/>2013"]
    g_cogmind["Cogmind<br/>2015"]
    g_back_in_the_groove["ToeJam & Earl: Back in the Groove<br/>2019"]
    g_angband_4_2["Angband 4.2<br/>2020"]
    g_brogue_ce["Brogue: Community Edition<br/>2020"]
    g_minihack["MiniHack<br/>2021"]
    g_rift_wizard["Rift Wizard<br/>2021"]
  end
  subgraph f_amaze ["Family of Amaze (Minotaur)"]
    g_amaze["Amaze (Minotaur)<br/>1981"]
    g_entombed["Entombed<br/>1982"]
    g_towering_inferno["Towering Inferno<br/>1982"]
  end
  subgraph f_sokoban ["Family of Sokoban"]
    g_sokoban["Sokoban<br/>1982"]
    g_boxoban["Boxoban<br/>2018"]
    g_gym_sokoban["gym-sokoban<br/>2018"]
  end
  subgraph f_the_lords_of_midnight ["Family of Doomdark's Revenge"]
    g_doomdarks_revenge["Doomdark's Revenge<br/>1984"]
    g_the_lords_of_midnight["The Lords of Midnight<br/>1984"]
    g_midwinter["Midwinter<br/>1989"]
    g_flames_of_freedom["Flames of Freedom (Midwinter II)<br/>1991"]
  end
  subgraph f_elite ["Family of Elite"]
    g_elite["Elite<br/>1984"]
    g_frontier_elite_2["Frontier: Elite II<br/>1993"]
    g_frontier_first_encounters["Frontier: First Encounters<br/>1995"]
    g_eve_online["EVE Online<br/>2003"]
    g_oolite["Oolite<br/>2004"]
    g_pioneer["Pioneer<br/>2008"]
    g_elite_dangerous["Elite Dangerous<br/>2014"]
  end
  subgraph f_rescue_on_fractalus ["Family of Rescue on Fractalus!"]
    g_rescue_on_fractalus["Rescue on Fractalus!<br/>1984"]
    g_koronis_rift["Koronis Rift<br/>1985"]
    g_the_eidolon["The Eidolon<br/>1985"]
  end
  subgraph f_seven_cities_of_gold ["Family of The Seven Cities of Gold"]
    g_seven_cities_of_gold["The Seven Cities of Gold<br/>1984"]
    g_heart_of_africa["Heart of Africa<br/>1985"]
    g_seven_cities_of_gold_1993["Seven Cities of Gold: Commemorative Edition<br/>1993"]
  end
  subgraph f_super_mario_bros ["Family of Super Mario Bros."]
    g_super_mario_bros["Super Mario Bros.<br/>1985"]
    g_infinite_mario_bros["Infinite Mario Bros<br/>2006"]
    g_mario_gan["MarioGAN<br/>2018"]
    g_mario_gpt["MarioGPT<br/>2023"]
  end
  subgraph f_starflight ["Family of Starflight"]
    g_starflight["Starflight<br/>1986"]
    g_starflight_2["Starflight 2: Trade Routes of the Cloud Nebula<br/>1989"]
    g_strange_adventures["Strange Adventures in Infinite Space<br/>2002"]
    g_weird_worlds["Weird Worlds: Return to Infinite Space<br/>2005"]
    g_infinite_space_iii["Infinite Space III: Sea of Stars<br/>2015"]
  end
  subgraph f_zelda ["Family of The Legend of Zelda"]
    g_the_legend_of_zelda["The Legend of Zelda<br/>1986"]
    g_the_binding_of_isaac["The Binding of Isaac<br/>2011"]
    g_the_binding_of_isaac_rebirth["The Binding of Isaac: Rebirth<br/>2014"]
    g_a_robot_named_fight["A Robot Named Fight<br/>2017"]
    g_star_of_providence["Star of Providence<br/>2017"]
  end
  subgraph f_the_sentinel ["Family of The Sentinel"]
    g_the_sentinel["The Sentinel<br/>1986"]
    g_sentinel_returns["Sentinel Returns<br/>1998"]
    g_zenith["Zenith<br/>2005"]
  end
  subgraph f_lander ["Family of Lander"]
    g_lander["Lander<br/>1987"]
    g_zarch["Zarch<br/>1987"]
    g_conqueror["Conqueror<br/>1988"]
    g_virus["Virus<br/>1988"]
    g_v2000["V2000<br/>1998"]
  end
  subgraph f_populous ["Family of Populous"]
    g_populous["Populous<br/>1989"]
    g_powermonger["Powermonger<br/>1990"]
    g_populous_ii["Populous II<br/>1991"]
    g_topia_world_builder["Topia World Builder<br/>2012"]
  end
  subgraph f_simcity ["Family of SimCity"]
    g_simcity["SimCity<br/>1989"]
    g_micropolis["Micropolis<br/>2008"]
  end
  subgraph f_captive ["Family of Captive"]
    g_captive["Captive<br/>1990"]
    g_liberation_captive_2["Liberation: Captive II<br/>1993"]
    g_captive_3000["Captive 3000<br/>2026"]
  end
  subgraph f_damocles ["Family of Damocles (Mercenary II)"]
    g_damocles["Damocles (Mercenary II)<br/>1990"]
    g_noctis["Noctis IV<br/>2000"]
  end
  subgraph f_civilization ["Family of Civilization"]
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
  subgraph f_simant ["Family of SimAnt"]
    g_simant["SimAnt<br/>1991"]
    g_the_sims["The Sims<br/>2000"]
    g_the_sims_2["The Sims 2<br/>2004"]
    g_the_sims_3["The Sims 3<br/>2009"]
    g_the_crush_house["The Crush House<br/>2024"]
  end
  subgraph f_star_control_ii ["Family of Star Control II"]
    g_star_control_ii["Star Control II<br/>1992"]
    g_the_ur_quan_masters["The Ur-Quan Masters<br/>2002"]
  end
  subgraph f_genetic_images ["Family of Genetic Images"]
    g_genetic_images["Genetic Images<br/>1993"]
    g_international_genetic_art["International Genetic Art II<br/>1994"]
    g_electric_sheep["Electric Sheep<br/>1999"]
    g_evolver["Evolver<br/>2000"]
  end
  subgraph f_master_of_orion ["Family of Master of Orion"]
    g_master_of_orion["Master of Orion<br/>1993"]
    g_freeorion["FreeOrion<br/>2004"]
    g_endless_space["Endless Space<br/>2012"]
    g_endless_space_2["Endless Space 2<br/>2017"]
    g_remnants_of_the_precursors["Remnants of the Precursors<br/>2022"]
  end
  subgraph f_evolved_virtual_creatures ["Family of Evolved Virtual Creatures"]
    g_evolved_virtual_creatures["Evolved Virtual Creatures<br/>1994"]
    g_evolution["Evolution<br/>2016"]
    g_ecosystem["Ecosystem<br/>2021"]
    g_lit_creature_forge["LIT Creature Forge<br/>2026"]
  end
  subgraph f_daggerfall ["Family of The Elder Scrolls: Arena"]
    g_arena["The Elder Scrolls: Arena<br/>1994"]
    g_daggerfall["The Elder Scrolls II: Daggerfall<br/>1996"]
    g_morrowind["The Elder Scrolls III: Morrowind<br/>2002"]
    g_skyrim["The Elder Scrolls V: Skyrim<br/>2011"]
    g_starfield["Starfield<br/>2023"]
  end
  subgraph f_x_com ["Family of UFO: Enemy Unknown (X-COM: UFO Defense)"]
    g_ufo_enemy_unknown["UFO: Enemy Unknown (X-COM: UFO Defense)<br/>1994"]
    g_openxcom["OpenXcom<br/>2010"]
    g_xcom_enemy_unknown["XCOM: Enemy Unknown<br/>2012"]
    g_openxcom_extended["OpenXcom Extended<br/>2014"]
    g_invisible_inc["Invisible, Inc.<br/>2015"]
    g_xcom_2["XCOM 2<br/>2016"]
    g_phoenix_point["Phoenix Point<br/>2019"]
  end
  subgraph f_petz ["Family of Petz (Dogz)"]
    g_petz["Petz (Dogz)<br/>1995"]
    g_babyz["Babyz<br/>1999"]
  end
  subgraph f_transport_tycoon_deluxe ["Family of Transport Tycoon Deluxe"]
    g_transport_tycoon_deluxe["Transport Tycoon Deluxe<br/>1995"]
    g_openttd["OpenTTD<br/>2004"]
    g_train_fever["Train Fever<br/>2014"]
    g_transport_fever_2["Transport Fever 2<br/>2019"]
    g_transport_fever_3["Transport Fever 3<br/>2026"]
  end
  subgraph f_red_alert ["Family of Command & Conquer: Red Alert"]
    g_red_alert["Command & Conquer: Red Alert<br/>1996"]
    g_openra["OpenRA<br/>2010"]
  end
  subgraph f_creatures ["Family of Creatures"]
    g_creatures["Creatures<br/>1996"]
    g_creatures_2["Creatures 2<br/>1998"]
  end
  subgraph f_diablo ["Family of Diablo"]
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
  subgraph f_omicron_bot ["Family of Omicron bot (Quake)"]
    g_omicron_bot["Omicron bot (Quake)<br/>1997"]
    g_gladiator_bot["Gladiator bot (Quake II)<br/>1998"]
    g_quake_iii_arena["Quake III Arena<br/>1999"]
  end
  subgraph f_ultima_online ["Family of Ultima Online"]
    g_ultima_online["Ultima Online<br/>1997"]
    g_star_wars_galaxies["Star Wars Galaxies<br/>2003"]
  end
  subgraph f_mahjong_solitaire ["Family of GNOME Mahjongg"]
    g_gnome_mahjongg["GNOME Mahjongg<br/>1998"]
    g_kmahjongg["KMahjongg 0.7.3<br/>2001"]
  end
  subgraph f_age_of_empires ["Family of Age of Empires II"]
    g_age_of_empires_ii["Age of Empires II<br/>1999"]
    g_star_wars_galactic_battlegrounds["Star Wars: Galactic Battlegrounds<br/>2001"]
    g_0_ad["0 A.D.<br/>2010"]
  end
  subgraph f_king_of_dragon_pass ["Family of King of Dragon Pass"]
    g_king_of_dragon_pass["King of Dragon Pass<br/>1999"]
    g_fallen_london["Fallen London (Echo Bazaar)<br/>2009"]
    g_sunless_sea["Sunless Sea<br/>2015"]
    g_six_ages["Six Ages: Ride Like the Wind<br/>2018"]
    g_six_ages_2["Six Ages 2: Lights Going Out<br/>2023"]
  end
  subgraph f_black_and_white ["Family of Black & White"]
    g_black_and_white["Black & White<br/>2001"]
    g_black_and_white_2["Black & White 2<br/>2005"]
  end
  subgraph f_halo ["Family of Halo: Combat Evolved"]
    g_halo_ce["Halo: Combat Evolved<br/>2001"]
    g_halo_2["Halo 2<br/>2004"]
    g_halo_3["Halo 3<br/>2007"]
  end
  subgraph f_fear ["Family of No One Lives Forever 2"]
    g_nolf_2["No One Lives Forever 2<br/>2002"]
    g_fear["F.E.A.R.<br/>2005"]
    g_fear_2["F.E.A.R. 2: Project Origin<br/>2009"]
  end
  subgraph f_space_station_13 ["Family of Space Station 13"]
    g_space_station_13["Space Station 13<br/>2003"]
    g_space_station_14["Space Station 14<br/>2015"]
  end
  subgraph f_killzone ["Family of Killzone"]
    g_killzone["Killzone<br/>2004"]
    g_killzone_2["Killzone 2<br/>2009"]
  end
  subgraph f_battlefield ["Family of Battlefield 2"]
    g_battlefield_2["Battlefield 2<br/>2005"]
    g_battlefield_bad_company["Battlefield: Bad Company<br/>2008"]
    g_battlefield_3["Battlefield 3<br/>2011"]
  end
  subgraph f_context_free ["Family of Context Free"]
    g_context_free["Context Free<br/>2005"]
    g_structure_synth["Structure Synth<br/>2007"]
  end
  subgraph f_facade ["Family of Façade"]
    g_facade["Façade<br/>2005"]
    g_versu["Versu<br/>2013"]
  end
  subgraph f_dwarf_fortress ["Family of Dwarf Fortress"]
    g_dwarf_fortress["Dwarf Fortress<br/>2006"]
    g_ultima_ratio_regum["Ultima Ratio Regum<br/>2011"]
    g_rimworld["RimWorld<br/>2013"]
    g_barotrauma["Barotrauma<br/>2019"]
  end
  subgraph f_flight_simulator ["Family of Microsoft Flight Simulator X"]
    g_flight_simulator_x["Microsoft Flight Simulator X<br/>2006"]
    g_microsoft_flight_simulator["Microsoft Flight Simulator<br/>2020"]
    g_microsoft_flight_simulator_2024["Microsoft Flight Simulator 2024<br/>2024"]
  end
  subgraph f_identicon ["Family of Identicon (Don Park)"]
    g_identicon["Identicon (Don Park)<br/>2007"]
    g_monsterid["MonsterID<br/>2007"]
    g_wavatars["Wavatars<br/>2007"]
  end
  subgraph f_model_synthesis ["Family of Model synthesis (Paul Merrell)"]
    g_model_synthesis["Model synthesis (Paul Merrell)<br/>2007"]
    g_wavefunctioncollapse["WaveFunctionCollapse<br/>2016"]
  end
  subgraph f_oblige ["Family of OBLIGE Level Maker"]
    g_oblige["OBLIGE Level Maker<br/>2007"]
    g_obsidian["Obsidian<br/>2021"]
  end
  subgraph f_powder_game ["Family of Powder Game"]
    g_powder_game["Powder Game<br/>2007"]
    g_the_powder_toy["The Powder Toy<br/>2008"]
    g_dust["dust<br/>2015"]
    g_sandspiel["Sandspiel<br/>2018"]
    g_sandspiel_studio["Sandspiel Studio<br/>2022"]
    g_the_powder_box["The Powder Box<br/>2023"]
  end
  subgraph f_supreme_commander ["Family of Supreme Commander"]
    g_supreme_commander["Supreme Commander<br/>2007"]
    g_supreme_commander_2["Supreme Commander 2<br/>2010"]
    g_planetary_annihilation["Planetary Annihilation<br/>2014"]
  end
  subgraph f_audiosurf ["Family of Audiosurf"]
    g_audiosurf["Audiosurf<br/>2008"]
    g_audiosurf_2["Audiosurf 2<br/>2015"]
  end
  subgraph f_left_4_dead ["Family of Left 4 Dead"]
    g_left_4_dead["Left 4 Dead<br/>2008"]
    g_left_4_dead_2["Left 4 Dead 2<br/>2009"]
    g_warframe["Warframe<br/>2013"]
    g_sonancia["Sonancia<br/>2015"]
    g_vermintide["Warhammer: End Times – Vermintide<br/>2015"]
    g_back_4_blood["Back 4 Blood<br/>2021"]
  end
  subgraph f_outerra ["Family of Outerra"]
    g_outerra["Outerra<br/>2008"]
    g_ghost_of_tsushima["Ghost of Tsushima<br/>2020"]
    g_serious_sam_4["Serious Sam 4<br/>2020"]
    g_ghost_of_yotei["Ghost of Yōtei<br/>2025"]
  end
  subgraph f_spelunky ["Family of Spelunky"]
    g_spelunky["Spelunky<br/>2008"]
    g_ftl["FTL: Faster Than Light<br/>2012"]
    g_eldritch["Eldritch<br/>2013"]
    g_worm_run["Worm Run<br/>2013"]
    g_downwell["Downwell<br/>2015"]
    g_the_swindle["The Swindle<br/>2015"]
    g_dead_cells["Dead Cells<br/>2017"]
    g_everspace["Everspace<br/>2017"]
    g_slay_the_spire["Slay the Spire<br/>2017"]
    g_hades["Hades<br/>2018"]
    g_into_the_breach["Into the Breach<br/>2018"]
    g_wildermyth["Wildermyth<br/>2019"]
    g_luck_be_a_landlord["Luck be a Landlord<br/>2021"]
    g_everspace_2["Everspace 2<br/>2023"]
    g_balatro["Balatro<br/>2024"]
    g_pacific_drive["Pacific Drive<br/>2024"]
    g_mother_machine["Mother Machine<br/>2025"]
    g_slay_the_spire_2["Slay the Spire 2<br/>2026"]
  end
  subgraph f_spore ["Family of Spore"]
    g_spore["Spore<br/>2008"]
    g_the_sapling["The Sapling<br/>2019"]
  end
  subgraph f_canabalt ["Family of Canabalt"]
    g_canabalt["Canabalt<br/>2009"]
    g_launchpad["Launchpad<br/>2009"]
    g_rathenn["Rathenn<br/>2011"]
    g_endless_web["Endless Web<br/>2012"]
    g_clay["CLAY<br/>2015"]
    g_tombs_of_tomeria["Tombs of Tomeria<br/>2016"]
    g_sure_footing["Sure Footing<br/>2018"]
  end
  subgraph f_galactic_arms_race ["Family of Galactic Arms Race"]
    g_galactic_arms_race["Galactic Arms Race<br/>2009"]
    g_team_blockhead_wars["Team Blockhead Wars<br/>2013"]
  end
  subgraph f_minecraft ["Family of Minecraft"]
    g_minecraft["Minecraft<br/>2009"]
    g_luanti["Luanti (Minetest)<br/>2010"]
    g_vintage_story["Vintage Story<br/>2016"]
    g_deep_rock_galactic["Deep Rock Galactic<br/>2018"]
    g_crafter["Crafter<br/>2021"]
    g_craftax["Craftax<br/>2024"]
    g_craftax_classic["Craftax-Classic<br/>2024"]
    g_oasis["Oasis<br/>2024"]
  end
  subgraph f_cataclysm ["Family of Cataclysm"]
    g_cataclysm["Cataclysm<br/>2010"]
    g_cataclysm_dda["Cataclysm: Dark Days Ahead<br/>2013"]
    g_cataclysm_bn["Cataclysm: Bright Nights<br/>2020"]
  end
  subgraph f_refraction ["Family of Refraction"]
    g_refraction["Refraction<br/>2010"]
    g_infinite_refraction["Infinite Refraction<br/>2015"]
    g_refraction_2["Refraction 2<br/>2015"]
  end
  subgraph f_super_gravitron ["Family of Super Gravitron (in VVVVVV)"]
    g_super_gravitron["Super Gravitron (in VVVVVV)<br/>2010"]
    g_super_hexagon["Super Hexagon<br/>2012"]
    g_open_hexagon["Open Hexagon<br/>2013"]
  end
  subgraph f_wavespark ["Family of Wavespark"]
    g_wavespark["Wavespark<br/>2010"]
    g_tiny_wings["Tiny Wings<br/>2011"]
    g_wavespark_iii["Wavespark III<br/>2024"]
  end
  subgraph f_mapgen ["Family of mapgen1"]
    g_mapgen1["mapgen1<br/>2010"]
    g_mapgen2["mapgen2 (Realm of the Mad God)<br/>2010"]
    g_mapgen3["mapgen3<br/>2014"]
    g_azgaars_fantasy_map_generator["Azgaar's Fantasy Map Generator<br/>2017"]
    g_mapgen2_html5["mapgen2 (HTML5)<br/>2017"]
    g_mapgen4["mapgen4<br/>2018"]
  end
  subgraph f_anno ["Family of Anno 2070"]
    g_anno_2070["Anno 2070<br/>2011"]
    g_anno_2205["Anno 2205<br/>2015"]
    g_anno["Anno 1800 and Anno 117<br/>2019"]
  end
  subgraph f_game_o_matic ["Family of Game-O-Matic"]
    g_game_o_matic["Game-O-Matic<br/>2012"]
    g_the_game_o_mat["The Game-O-Mat<br/>2021"]
  end
  subgraph f_ghost_recon ["Family of Ghost Recon: Future Soldier"]
    g_ghost_recon_future_soldier["Ghost Recon: Future Soldier<br/>2012"]
    g_ghost_recon_wildlands["Ghost Recon Wildlands<br/>2017"]
  end
  subgraph f_pixel_dungeon ["Family of Pixel Dungeon"]
    g_pixel_dungeon["Pixel Dungeon<br/>2012"]
    g_shattered_pixel_dungeon["Shattered Pixel Dungeon<br/>2014"]
  end
  subgraph f_altos ["Family of Ski Safari"]
    g_ski_safari["Ski Safari<br/>2012"]
    g_altos_adventure["Alto's Adventure<br/>2015"]
    g_altos_odyssey["Alto's Odyssey<br/>2018"]
  end
  subgraph f_alttp_entrance_randomizer ["Family of Super Metroid Randomizer"]
    g_super_metroid_randomizer["Super Metroid Randomizer<br/>2012"]
    g_alttp_randomizer["A Link to the Past Randomizer (Dessyreqt and others)<br/>2016"]
    g_alttp_vt_randomizer["A Link to the Past Randomizer (alttpr.com)<br/>2016"]
    g_alttp_entrance_randomizer["A Link to the Past Entrance Randomizer<br/>2017"]
    g_oot_randomizer["Ocarina of Time Randomizer<br/>2018"]
    g_alttp_door_randomizer["A Link to the Past Door Randomizer<br/>2019"]
    g_archipelago["Archipelago<br/>2020"]
  end
  subgraph f_cube_world ["Family of Cube World"]
    g_cube_world["Cube World<br/>2013"]
    g_veloren["Veloren<br/>2018"]
  end
  subgraph f_monaco ["Family of Monaco: What's Yours Is Mine"]
    g_monaco["Monaco: What's Yours Is Mine<br/>2013"]
    g_tooth_and_tail["Tooth and Tail<br/>2017"]
    g_monaco_2["Monaco 2<br/>2025"]
  end
  subgraph f_race_the_sun ["Family of Race the Sun"]
    g_race_the_sun["Race the Sun<br/>2013"]
    g_whisker_squadron["Whisker Squadron<br/>2021"]
  end
  subgraph f_risk_of_rain ["Family of Risk of Rain"]
    g_risk_of_rain["Risk of Rain<br/>2013"]
    g_risk_of_rain_2["Risk of Rain 2<br/>2019"]
    g_risk_of_rain_returns["Risk of Rain Returns<br/>2023"]
  end
  subgraph f_rogue_legacy ["Family of Rogue Legacy"]
    g_rogue_legacy["Rogue Legacy<br/>2013"]
    g_sparklite["Sparklite<br/>2019"]
    g_rogue_legacy_2["Rogue Legacy 2<br/>2020"]
  end
  subgraph f_sorcery ["Family of Sorcery!"]
    g_sorcery["Sorcery!<br/>2013"]
    g_80_days["80 Days<br/>2014"]
    g_sorcery_3["Sorcery! 3<br/>2015"]
    g_heavens_vault["Heaven's Vault<br/>2019"]
    g_pendragon["Pendragon<br/>2020"]
    g_overboard["Overboard!<br/>2021"]
  end
  subgraph f_threes ["Family of 2048"]
    g_2048["2048<br/>2014"]
    g_threes["Threes!<br/>2014"]
  end
  subgraph f_endless_legend ["Family of Endless Legend"]
    g_endless_legend["Endless Legend<br/>2014"]
    g_humankind["Humankind<br/>2021"]
    g_endless_legend_2["Endless Legend 2<br/>2026"]
  end
  subgraph f_shadow_of_mordor ["Family of Middle-earth: Shadow of Mordor"]
    g_shadow_of_mordor["Middle-earth: Shadow of Mordor<br/>2014"]
    g_shadow_of_war["Middle-earth: Shadow of War<br/>2017"]
  end
  subgraph f_talk_of_the_town ["Family of Bad News"]
    g_bad_news["Bad News<br/>2015"]
    g_talk_of_the_town["Talk of the Town<br/>2015"]
  end
  subgraph f_darkest_dungeon ["Family of Darkest Dungeon"]
    g_darkest_dungeon["Darkest Dungeon<br/>2015"]
    g_darkest_dungeon_2["Darkest Dungeon II<br/>2021"]
  end
  subgraph f_grow_home ["Family of Grow Home"]
    g_grow_home["Grow Home<br/>2015"]
    g_grow_up["Grow Up<br/>2016"]
  end
  subgraph f_mini_metro ["Family of Mini Metro"]
    g_mini_metro["Mini Metro<br/>2015"]
    g_mini_motorways["Mini Motorways<br/>2019"]
  end
  subgraph f_rise_of_the_tomb_raider ["Family of Rise of the Tomb Raider"]
    g_rise_of_the_tomb_raider["Rise of the Tomb Raider<br/>2015"]
    g_marvels_avengers["Marvel's Avengers<br/>2020"]
  end
  subgraph f_the_witcher_3 ["Family of The Witcher 3: Wild Hunt"]
    g_the_witcher_3["The Witcher 3: Wild Hunt<br/>2015"]
    g_assassins_creed_odyssey["Assassin's Creed Odyssey<br/>2018"]
  end
  subgraph f_townscaper ["Family of Planet (Oskar Stålberg)"]
    g_stalberg_planet["Planet (Oskar Stålberg)<br/>2016"]
    g_bad_north["Bad North<br/>2018"]
    g_townscaper["Townscaper<br/>2021"]
    g_tiny_glade["Tiny Glade<br/>2024"]
    g_island_architect["Island Architect<br/>2025"]
  end
  subgraph f_reigns ["Family of Reigns"]
    g_reigns["Reigns<br/>2016"]
    g_reigns_her_majesty["Reigns: Her Majesty<br/>2017"]
    g_road_96["Road 96<br/>2021"]
    g_tides_of_tomorrow["Tides of Tomorrow<br/>2026"]
  end
  subgraph f_spaceship_generator ["Family of Spaceship Generator"]
    g_spaceship_generator["Spaceship Generator<br/>2016"]
    g_spaceship_generator_fork["Spaceship Generator (D'Oliveiro's fork)<br/>2022"]
  end
  subgraph f_steep ["Family of Steep"]
    g_steep["Steep<br/>2016"]
    g_riders_republic["Riders Republic<br/>2021"]
  end
  subgraph f_watch_dogs_2 ["Family of Watch Dogs 2"]
    g_watch_dogs_2["Watch Dogs 2<br/>2016"]
    g_watch_dogs_legion["Watch Dogs: Legion<br/>2020"]
  end
  subgraph f_20xx ["Family of 20XX"]
    g_20xx["20XX<br/>2017"]
    g_30xx["30XX<br/>2023"]
  end
  subgraph f_from_other_suns ["Family of From Other Suns"]
    g_from_other_suns["From Other Suns<br/>2017"]
    g_remnant_from_the_ashes["Remnant: From the Ashes<br/>2019"]
    g_remnant_ii["Remnant II<br/>2023"]
  end
  subgraph f_horizon_zero_dawn ["Family of Horizon Zero Dawn"]
    g_horizon_zero_dawn["Horizon Zero Dawn<br/>2017"]
    g_astroneer["Astroneer<br/>2019"]
    g_horizon_forbidden_west["Horizon Forbidden West<br/>2022"]
  end
  subgraph f_hyrule ["Family of The Legend of Zelda: Breath of the Wild"]
    g_breath_of_the_wild["The Legend of Zelda: Breath of the Wild<br/>2017"]
    g_tears_of_the_kingdom["The Legend of Zelda: Tears of the Kingdom<br/>2023"]
  end
  subgraph f_unexplored ["Family of Unexplored"]
    g_unexplored["Unexplored<br/>2017"]
    g_obstacle_tower["Obstacle Tower<br/>2019"]
    g_unexplored_2["Unexplored 2: The Wayfarer's Legacy<br/>2022"]
  end
  subgraph f_coinrun ["Family of CoinRun"]
    g_coinrun["CoinRun<br/>2018"]
    g_procgen_benchmark["Procgen Benchmark<br/>2019"]
  end
  subgraph f_gemini ["Family of Gemini"]
    g_gemini["Gemini<br/>2018"]
    g_germinate["Germinate<br/>2020"]
  end
  subgraph f_keyforge ["Family of KeyForge"]
    g_keyforge["KeyForge<br/>2018"]
    g_solforge_fusion["SolForge Fusion<br/>2021"]
  end
  subgraph f_magic_survival ["Family of Magic Survival"]
    g_magic_survival["Magic Survival<br/>2018"]
    g_vampire_survivors["Vampire Survivors<br/>2021"]
    g_brotato["Brotato<br/>2022"]
    g_deep_rock_galactic_survivor["Deep Rock Galactic: Survivor<br/>2024"]
    g_megabonk["Megabonk<br/>2025"]
  end
  subgraph f_musicvae ["Family of Multitrack MusicVAE"]
    g_multitrack_musicvae["Multitrack MusicVAE<br/>2018"]
    g_musicvae["MusicVAE<br/>2018"]
    g_groovae["GrooVAE<br/>2019"]
  end
  subgraph f_talakat ["Family of Talakat"]
    g_talakat["Talakat<br/>2018"]
    g_edd["Evolutionary Dungeon Designer<br/>2019"]
    g_baba_is_yall["Baba is Y'all<br/>2020"]
  end
  subgraph f_metadrive ["Family of PGDrive"]
    g_pgdrive["PGDrive<br/>2020"]
    g_metadrive["MetaDrive<br/>2021"]
  end
  g_amaze -->|based on| g_entombed
  g_rogue -->|based on| g_hack
  g_amaze -->|based on| g_towering_inferno
  g_rogue -->|based on| g_moria
  g_the_lords_of_midnight -->|sequel| g_doomdarks_revenge
  g_acrete -->|version| g_fogg_accrete
  g_seven_cities_of_gold -->|successor| g_heart_of_africa
  g_rescue_on_fractalus -->|based on| g_koronis_rift
  g_rescue_on_fractalus -->|based on| g_the_eidolon
  g_hack -->|fork| g_nethack
  g_moria -->|port| g_umoria
  g_lander -->|based on| g_zarch
  g_zarch -->|based on| g_conqueror
  g_zarch -->|version| g_virus
  g_fogg_accrete -->|version| g_starform
  g_the_lords_of_midnight -->|influence| g_midwinter
  g_starflight -->|sequel| g_starflight_2
  g_umoria -->|variant| g_angband
  g_populous -->|based on| g_powermonger
  g_midwinter -->|sequel| g_flames_of_freedom
  g_populous -->|sequel| g_populous_ii
  g_rogue -->|influence| g_toejam_and_earl
  g_free_cell_plato -->|based on| g_freecell
  g_elite -->|sequel| g_frontier_elite_2
  g_captive -->|sequel| g_liberation_captive_2
  g_seven_cities_of_gold -->|remake| g_seven_cities_of_gold_1993
  g_genetic_images -->|influence| g_international_genetic_art
  g_angband -->|variant| g_zangband
  g_frontier_elite_2 -->|sequel| g_frontier_first_encounters
  g_civilization -->|sequel| g_civilization_ii
  g_angband -->|influence| g_diablo
  g_civilization -->|clone| g_freeciv
  g_arena -->|sequel| g_daggerfall
  g_nethack -->|influence| g_linley_crawl
  g_creatures -->|sequel| g_creatures_2
  g_omicron_bot -->|successor| g_gladiator_bot
  g_the_sentinel -->|sequel| g_sentinel_returns
  g_zangband -->|variant| g_tome_middle_earth
  g_virus -->|sequel| g_v2000
  g_petz -->|successor| g_babyz
  g_genetic_images -->|influence| g_electric_sheep
  g_gladiator_bot -->|based on| g_quake_iii_arena
  g_starform -->|version| g_stargen
  g_diablo -->|sequel| g_diablo_2
  g_genetic_images -->|based on| g_evolver
  g_damocles -->|influence| g_noctis
  g_simant -->|influence| g_the_sims
  g_civilization_ii -->|sequel| g_civilization_iii
  g_gnome_mahjongg -->|based on| g_kmahjongg
  g_age_of_empires_ii -->|variant| g_star_wars_galactic_battlegrounds
  g_starflight -->|influence| g_strange_adventures
  g_nethack -->|influence| g_strange_adventures
  g_daggerfall -->|sequel| g_morrowind
  g_star_control_ii -->|port| g_the_ur_quan_masters
  g_toejam_and_earl -->|sequel| g_toejam_and_earl_3
  g_elite -->|influence| g_eve_online
  g_ultima_online -->|influence| g_eve_online
  g_ultima_online -->|influence| g_star_wars_galaxies
  g_master_of_orion -->|influence| g_freeorion
  g_halo_ce -->|sequel| g_halo_2
  g_elite -->|clone| g_oolite
  g_transport_tycoon_deluxe -->|rewrite| g_openttd
  g_the_sims -->|sequel| g_the_sims_2
  g_black_and_white -->|sequel| g_black_and_white_2
  g_civilization_iii -->|sequel| g_civilization_iv
  g_nolf_2 -->|successor| g_fear
  g_strange_adventures -->|sequel| g_weird_worlds
  g_the_sentinel -->|remake| g_zenith
  g_linley_crawl -->|fork| g_dcss
  g_super_mario_bros -->|clone| g_infinite_mario_bros
  g_halo_2 -->|sequel| g_halo_3
  g_identicon -->|influence| g_monsterid
  g_context_free -->|influence| g_structure_synth
  g_monsterid -->|influence| g_wavatars
  g_battlefield_2 -->|successor| g_battlefield_bad_company
  g_simcity -->|version| g_micropolis
  g_frontier_elite_2 -->|remake| g_pioneer
  g_diablo -->|influence| g_borderlands
  g_rogue -->|rewrite| g_brogue
  g_fear -->|sequel| g_fear_2
  g_king_of_dragon_pass -->|influence| g_fallen_london
  g_killzone -->|sequel| g_killzone_2
  g_left_4_dead -->|sequel| g_left_4_dead_2
  g_the_sims_2 -->|sequel| g_the_sims_3
  g_age_of_empires_ii -->|influence| g_0_ad
  g_civilization_iv -->|sequel| g_civilization_v
  g_minecraft -->|influence| g_luanti
  g_red_alert -->|rewrite| g_openra
  g_ufo_enemy_unknown -->|rewrite| g_openxcom
  g_supreme_commander -->|sequel| g_supreme_commander_2
  g_tome_middle_earth -->|rewrite| g_tales_of_maj_eyal
  g_mapgen1 -->|successor| g_mapgen2
  g_angband -->|version| g_angband_3_3
  g_battlefield_bad_company -->|successor| g_battlefield_3
  g_nethack -->|influence| g_dungeons_of_dredmor
  g_linley_crawl -->|influence| g_dungeons_of_dredmor
  g_rogue -->|influence| g_hyperrogue
  g_launchpad -->|based on| g_rathenn
  g_the_legend_of_zelda -->|influence| g_the_binding_of_isaac
  g_daggerfall -->|influence| g_skyrim
  g_wavespark -->|influence| g_tiny_wings
  g_dwarf_fortress -->|influence| g_ultima_ratio_regum
  g_borderlands -->|sequel| g_borderlands_2
  g_master_of_orion -->|influence| g_endless_space
  g_rathenn -->|successor| g_endless_web
  g_launchpad -->|successor| g_endless_web
  g_spelunky -->|influence| g_ftl
  g_weird_worlds -->|influence| g_ftl
  g_super_gravitron -->|simplified from, by its maker's words| g_super_hexagon
  g_populous -->|influence| g_topia_world_builder
  g_ufo_enemy_unknown -->|remake| g_xcom_enemy_unknown
  g_cataclysm -->|fork| g_cataclysm_dda
  g_spelunky -->|influence| g_eldritch
  g_nethack -->|influence| g_keeperrl
  g_super_hexagon -->|began as a clone of| g_open_hexagon
  g_diablo_2 -->|influence| g_path_of_exile
  g_dwarf_fortress -->|influence| g_rimworld
  g_galactic_arms_race -->|partly inspired by| g_team_blockhead_wars
  g_facade -->|influence| g_versu
  g_left_4_dead -->|influence| g_warframe
  g_spelunky -->|influence| g_worm_run
  g_threes -->|variant| g_2048
  g_sorcery -->|successor| g_80_days
  g_frontier_first_encounters -->|sequel| g_elite_dangerous
  g_openxcom -->|fork| g_openxcom_extended
  g_supreme_commander_2 -->|influence| g_planetary_annihilation
  g_pixel_dungeon -->|fork| g_shattered_pixel_dungeon
  g_the_binding_of_isaac -->|remake| g_the_binding_of_isaac_rebirth
  g_transport_tycoon_deluxe -->|influence| g_train_fever
  g_mapgen2 -->|successor| g_mapgen3
  g_ski_safari -->|influence| g_altos_adventure
  g_anno_2070 -->|sequel| g_anno_2205
  g_audiosurf -->|sequel| g_audiosurf_2
  g_talk_of_the_town -->|based on| g_bad_news
  g_endless_web -->|influence| g_clay
  g_dungeonmaker -->|influence| g_cogmind
  g_spelunky -->|influence| g_downwell
  g_refraction -->|based on| g_infinite_refraction
  g_weird_worlds -->|sequel| g_infinite_space_iii
  g_ufo_enemy_unknown -->|influence| g_invisible_inc
  g_ftl -->|influence| g_invisible_inc
  g_spelunky -->|influence| g_invisible_inc
  g_refraction -->|sequel| g_refraction_2
  g_left_4_dead -->|influence| g_sonancia
  g_sorcery -->|successor| g_sorcery_3
  g_80_days -->|successor| g_sorcery_3
  g_space_station_13 -->|remake| g_space_station_14
  g_fallen_london -->|successor| g_sunless_sea
  g_spelunky -->|influence| g_the_swindle
  g_left_4_dead -->|influence| g_vermintide
  g_powder_game -->|influence| g_dust
  g_the_powder_toy -->|influence| g_dust
  g_super_metroid_randomizer -->|based on| g_alttp_randomizer
  g_alttp_randomizer -->|port| g_alttp_vt_randomizer
  g_traveller -->|variant| g_cepheus_engine
  g_civilization_v -->|sequel| g_civilization_vi
  g_evolved_virtual_creatures -->|influence| g_evolution
  g_grow_home -->|sequel| g_grow_up
  g_clay -->|successor| g_tombs_of_tomeria
  g_endless_web -->|successor| g_tombs_of_tomeria
  g_minecraft -->|influence| g_vintage_story
  g_model_synthesis -->|based on| g_wavefunctioncollapse
  g_xcom_enemy_unknown -->|sequel| g_xcom_2
  g_alttp_vt_randomizer -->|influence| g_alttp_entrance_randomizer
  g_the_binding_of_isaac -->|influence| g_a_robot_named_fight
  g_mapgen2 -->|influence| g_azgaars_fantasy_map_generator
  g_spelunky -->|influence| g_dead_cells
  g_left_4_dead -->|influence| g_dead_cells
  g_endless_space -->|sequel| g_endless_space_2
  g_ftl -->|influence| g_everspace
  g_ghost_recon_future_soldier -->|successor| g_ghost_recon_wildlands
  g_hamurabi -->|remake| g_hammurabi
  g_shadow_of_mordor -->|sequel| g_shadow_of_war
  g_reigns -->|sequel| g_reigns_her_majesty
  g_ftl -->|influence| g_slay_the_spire
  g_the_binding_of_isaac -->|influence| g_star_of_providence
  g_monaco -->|influence| g_tooth_and_tail
  g_civilization_v -->|remake| g_unciv
  g_mapgen2 -->|rewrite| g_mapgen2_html5
  g_altos_adventure -->|successor| g_altos_odyssey
  g_the_witcher_3 -->|influence| g_assassins_creed_odyssey
  g_stalberg_planet -->|influence| g_bad_north
  g_wavefunctioncollapse -->|influence| g_bad_north
  g_sokoban -->|version| g_boxoban
  g_diablo -->|influence| g_chasm
  g_minecraft -->|influence| g_deep_rock_galactic
  g_slay_the_spire -->|influence| g_hades
  g_ftl -->|influence| g_into_the_breach
  g_super_mario_bros -->|based on| g_mario_gan
  g_musicvae -->|based on| g_multitrack_musicvae
  g_alttp_entrance_randomizer -->|based on| g_oot_randomizer
  g_powder_game -->|influence| g_sandspiel
  g_dust -->|influence| g_sandspiel
  g_king_of_dragon_pass -->|successor| g_six_ages
  g_canabalt -->|influence| g_sure_footing
  g_launchpad -->|influence| g_sure_footing
  g_cube_world -->|influence| g_veloren
  g_boxoban -->|based on| g_gym_sokoban
  g_mapgen2 -->|successor| g_mapgen4
  g_alttp_entrance_randomizer -->|based on| g_alttp_door_randomizer
  g_anno_2205 -->|sequel| g_anno
  g_horizon_zero_dawn -->|influence| g_astroneer
  g_dwarf_fortress -->|influence| g_barotrauma
  g_space_station_13 -->|influence| g_barotrauma
  g_borderlands_2 -->|sequel| g_borderlands_3
  g_talakat -->|influence| g_edd
  g_musicvae -->|variant| g_groovae
  g_sorcery_3 -->|successor| g_heavens_vault
  g_mini_metro -->|sequel| g_mini_motorways
  g_unexplored -->|influence| g_obstacle_tower
  g_ufo_enemy_unknown -->|influence| g_phoenix_point
  g_coinrun -->|successor| g_procgen_benchmark
  g_from_other_suns -->|based on| g_remnant_from_the_ashes
  g_risk_of_rain -->|sequel| g_risk_of_rain_2
  g_rogue_legacy -->|influence| g_sparklite
  g_spore -->|influence| g_the_sapling
  g_toejam_and_earl -->|sequel| g_back_in_the_groove
  g_train_fever -->|sequel| g_transport_fever_2
  g_ftl -->|influence| g_wildermyth
  g_angband_3_3 -->|version| g_angband_4_2
  g_alttp_entrance_randomizer -->|fork| g_archipelago
  g_talakat -->|influence| g_baba_is_yall
  g_brogue -->|continuation| g_brogue_ce
  g_cataclysm_dda -->|fork| g_cataclysm_bn
  g_gemini -->|based on| g_germinate
  g_outerra -->|influence| g_ghost_of_tsushima
  g_rise_of_the_tomb_raider -->|based on| g_marvels_avengers
  g_flight_simulator_x -->|sequel| g_microsoft_flight_simulator
  g_heavens_vault -->|successor| g_pendragon
  g_rogue_legacy -->|sequel| g_rogue_legacy_2
  g_outerra -->|influence| g_serious_sam_4
  g_stargen -->|fork| g_stargen_2
  g_watch_dogs_2 -->|sequel| g_watch_dogs_legion
  g_left_4_dead -->|spiritual successor| g_back_4_blood
  g_minecraft -->|influence| g_crafter
  g_darkest_dungeon -->|sequel| g_darkest_dungeon_2
  g_evolved_virtual_creatures -->|influence| g_ecosystem
  g_endless_legend -->|influence| g_humankind
  g_slay_the_spire -->|influence| g_luck_be_a_landlord
  g_pgdrive -->|successor| g_metadrive
  g_nethack -->|based on| g_minihack
  g_oblige -->|fork| g_obsidian
  g_heavens_vault -->|successor| g_overboard
  g_steep -->|successor| g_riders_republic
  g_dcss -->|influence| g_rift_wizard
  g_tales_of_maj_eyal -->|influence| g_rift_wizard
  g_reigns -->|influence| g_road_96
  g_keyforge -->|influence| g_solforge_fusion
  g_game_o_matic -->|influence| g_the_game_o_mat
  g_stalberg_planet -->|influence| g_townscaper
  g_bad_north -->|influence| g_townscaper
  g_wavefunctioncollapse -->|influence| g_townscaper
  g_magic_survival -->|based on| g_vampire_survivors
  g_race_the_sun -->|successor| g_whisker_squadron
  g_vampire_survivors -->|influence| g_brotato
  g_horizon_zero_dawn -->|sequel| g_horizon_forbidden_west
  g_master_of_orion -->|remake| g_remnants_of_the_precursors
  g_sandspiel -->|successor| g_sandspiel_studio
  g_spaceship_generator -->|fork| g_spaceship_generator_fork
  g_unexplored -->|sequel| g_unexplored_2
  g_20xx -->|sequel| g_30xx
  g_everspace -->|sequel| g_everspace_2
  g_super_mario_bros -->|based on| g_mario_gpt
  g_remnant_from_the_ashes -->|sequel| g_remnant_ii
  g_risk_of_rain -->|remake| g_risk_of_rain_returns
  g_six_ages -->|sequel| g_six_ages_2
  g_daggerfall -->|influence| g_starfield
  g_breath_of_the_wild -->|sequel| g_tears_of_the_kingdom
  g_the_powder_toy -->|influence| g_the_powder_box
  g_slay_the_spire -->|influence| g_balatro
  g_luck_be_a_landlord -->|influence| g_balatro
  g_craftax_classic -->|based on| g_craftax
  g_crafter -->|rewrite| g_craftax_classic
  g_vampire_survivors -->|based on| g_deep_rock_galactic_survivor
  g_deep_rock_galactic -->|based on| g_deep_rock_galactic_survivor
  g_microsoft_flight_simulator -->|sequel| g_microsoft_flight_simulator_2024
  g_minecraft -->|influence| g_oasis
  g_spelunky -->|influence| g_pacific_drive
  g_path_of_exile -->|sequel| g_path_of_exile_2
  g_the_sims -->|influence| g_the_crush_house
  g_townscaper -->|influence| g_tiny_glade
  g_wavespark -->|successor| g_wavespark_iii
  g_borderlands_3 -->|sequel| g_borderlands_4
  g_civilization_vi -->|sequel| g_civilization_vii
  g_ghost_of_tsushima -->|sequel| g_ghost_of_yotei
  g_townscaper -->|influence| g_island_architect
  g_vampire_survivors -->|influence| g_megabonk
  g_risk_of_rain_2 -->|influence| g_megabonk
  g_monaco -->|sequel| g_monaco_2
  g_tooth_and_tail -->|sequel| g_monaco_2
  g_spelunky -->|influence| g_mother_machine
  g_captive -->|influence| g_captive_3000
  g_endless_legend -->|sequel| g_endless_legend_2
  g_evolved_virtual_creatures -->|based on| g_lit_creature_forge
  g_slay_the_spire -->|sequel| g_slay_the_spire_2
  g_road_96 -->|successor| g_tides_of_tomorrow
  g_transport_fever_2 -->|sequel| g_transport_fever_3
  classDef page stroke-width:3px
  class g_rogue,g_nethack,g_angband,g_angband_3_3,g_angband_4_2,g_dcss,g_brogue,g_cogmind,g_brogue_ce,g_elite,g_frontier_elite_2,g_frontier_first_encounters,g_oolite,g_elite_dangerous,g_eve_online,g_spelunky,g_dead_cells,g_dwarf_fortress,g_rimworld,g_diablo,g_borderlands,g_borderlands_2,g_borderlands_3,g_borderlands_4,g_ftl,g_slay_the_spire,g_slay_the_spire_2,g_minecraft,g_deep_rock_galactic,g_left_4_dead,g_left_4_dead_2,g_warframe,g_sonancia,g_ultima_online,g_star_wars_galaxies,g_path_of_exile,g_shadow_of_mordor,g_rogue_legacy,g_sparklite,g_watch_dogs_legion,g_into_the_breach,g_darkest_dungeon,g_darkest_dungeon_2,g_wildermyth,g_luck_be_a_landlord,g_balatro,g_vampire_survivors,g_brotato,g_hades,g_risk_of_rain_2,g_openttd,g_train_fever,g_transport_fever_2,g_transport_fever_3,g_cube_world,g_veloren,g_cataclysm_dda,g_civilization,g_freeciv,g_luanti,g_vintage_story,g_crafter,g_oasis,g_obsidian,g_shattered_pixel_dungeon,g_age_of_empires_ii,g_0_ad,g_openxcom,g_xcom_2,g_phoenix_point,g_unciv,g_tales_of_maj_eyal,g_rift_wizard,g_star_control_ii,g_worm_run,g_pioneer,g_barotrauma,g_facade,g_versu,g_evolved_virtual_creatures,g_evolution,g_chasm,g_mini_metro,g_mini_motorways,g_space_station_14,g_freeorion,g_remnants_of_the_precursors,g_endless_space_2,g_30xx,g_unexplored,g_obstacle_tower,g_unexplored_2,g_game_o_matic,g_king_of_dragon_pass,g_infinite_refraction,g_supreme_commander_2,g_fear,g_quake_iii_arena,g_horizon_zero_dawn,g_astroneer,g_outerra,g_ghost_of_tsushima,g_grow_home,g_black_and_white,g_microsoft_flight_simulator,g_rise_of_the_tomb_raider,g_killzone_2,g_halo_ce,g_halo_2,g_halo_3,g_battlefield_bad_company,g_battlefield_3,g_wavefunctioncollapse,g_bad_north,g_townscaper,g_tiny_glade,g_audiosurf,g_audiosurf_2,g_simcity,g_micropolis,g_the_sims,g_the_crush_house,g_the_binding_of_isaac,g_star_of_providence,g_the_binding_of_isaac_rebirth,g_a_robot_named_fight,g_invisible_inc,g_ultima_ratio_regum,g_keeperrl,g_hyperrogue,g_megabonk,g_deep_rock_galactic_survivor,g_spore,g_the_sapling,g_noctis,g_mapgen1,g_mapgen2,g_mapgen4,g_azgaars_fantasy_map_generator,g_stargen,g_identicon,g_monsterid,g_wavatars,g_threes,g_canabalt,g_rathenn,g_endless_web,g_clay,g_tombs_of_tomeria,g_sure_footing,g_coinrun,g_procgen_benchmark,g_boxoban,g_infinite_mario_bros,g_mario_gan,g_mario_gpt,g_sandspiel,g_sandspiel_studio,g_the_powder_toy,g_openra,g_ghost_recon_wildlands,g_hammurabi,g_talk_of_the_town,g_bad_news,g_freecell,g_alttp_vt_randomizer,g_oot_randomizer,g_petz,g_gemini,g_germinate,g_talakat,g_baba_is_yall,g_edd,g_the_witcher_3,g_assassins_creed_odyssey,g_creatures,g_traveller,g_spaceship_generator,g_musicvae,g_metadrive,g_the_swindle,g_humankind,g_pacific_drive,g_mother_machine,g_everspace,g_everspace_2,g_remnant_ii,g_eldritch,g_downwell,g_riders_republic,g_breath_of_the_wild,g_tears_of_the_kingdom,g_reigns,g_reigns_her_majesty,g_road_96,g_race_the_sun,g_fallen_london,g_altos_adventure,g_altos_odyssey,g_80_days,g_heavens_vault,g_arena,g_daggerfall,g_starfield,g_anno,g_the_sentinel,g_rescue_on_fractalus,g_populous,g_starflight,g_strange_adventures,g_the_lords_of_midnight,g_doomdarks_revenge,g_midwinter,g_flames_of_freedom,g_seven_cities_of_gold,g_heart_of_africa,g_seven_cities_of_gold_1993,g_captive,g_liberation_captive_2,g_lander,g_zarch,g_toejam_and_earl,g_toejam_and_earl_3,g_back_in_the_groove,g_minihack,g_keyforge,g_gnome_mahjongg,g_kmahjongg,g_amaze,g_entombed,g_galactic_arms_race,g_team_blockhead_wars,g_super_hexagon,g_monaco_2,g_genetic_images,g_electric_sheep,g_tiny_wings,g_dungeons_of_dredmor,g_context_free,g_structure_synth,g_ecosystem page
```

<!-- /lineage-tree -->

## The families

<!-- lineage-families -->

| Family of | Games | Years | Table |
| --- | --- | --- | --- |
| Hamurabi (The Sumer Game) | 2 | 1968 to 2017 | [Hammurabi](hammurabi/README.md#family) |
| ACRETE (Dole) | 5 | 1969 to 2020 | [StarGen](stargen/README.md#family) |
| Traveller | 2 | 1977 to 2016 | [Traveller](traveller/README.md#family) |
| Free Cell (PLATO) | 2 | 1978 to 1992 | [Microsoft FreeCell](freecell/README.md#family) |
| Rogue | 25 | 1980 to 2021 | [Rogue](rogue/README.md#rogues-descendants) |
| Amaze (Minotaur) | 3 | 1981 to 1982 | [Entombed](entombed/README.md#family) |
| Sokoban | 3 | 1982 to 2018 | [Boxoban](boxoban/README.md#family) |
| Doomdark's Revenge | 4 | 1984 to 1991 | [The Lords of Midnight and Midwinter](lords-of-midnight/README.md#family) |
| Elite | 7 | 1984 to 2014 | [Elite](elite/README.md#elites-family) |
| Rescue on Fractalus! | 3 | 1984 to 1985 | [Rescue on Fractalus!](rescue-on-fractalus/README.md#family) |
| The Seven Cities of Gold | 3 | 1984 to 1993 | [The Seven Cities of Gold](seven-cities-of-gold/README.md#family) |
| Super Mario Bros. | 4 | 1985 to 2023 | [Infinite Mario Bros](infinite-mario-bros/README.md#family) |
| Starflight | 5 | 1986 to 2015 | [Starflight](starflight/README.md#family) |
| The Legend of Zelda | 5 | 1986 to 2017 | [The Binding of Isaac](the-binding-of-isaac/README.md#family) |
| The Sentinel | 3 | 1986 to 2005 | [The Sentinel](the-sentinel/README.md#family) |
| Lander | 5 | 1987 to 1998 | [Zarch and Lander](zarch/README.md#family) |
| Populous | 4 | 1989 to 2012 | [Populous](populous/README.md#family) |
| SimCity | 2 | 1989 to 2008 | [SimCity](simcity/README.md#family) |
| Captive | 3 | 1990 to 2026 | [Captive and Liberation](captive/README.md#family) |
| Damocles (Mercenary II) | 2 | 1990 to 2000 | [Noctis](noctis/README.md#family) |
| Civilization | 9 | 1991 to 2025 | [Civilization](civilization/README.md#family) |
| SimAnt | 5 | 1991 to 2024 | [The Sims](the-sims/README.md#family) |
| Star Control II | 2 | 1992 to 2002 | [Star Control II](star-control-ii/README.md#family) |
| Genetic Images | 4 | 1993 to 2000 | [Genetic Images](genetic-images/README.md#family) |
| Master of Orion | 5 | 1993 to 2022 | [FreeOrion](freeorion/README.md#family) |
| Evolved Virtual Creatures | 4 | 1994 to 2026 | [Evolved Virtual Creatures](evolved-virtual-creatures/README.md#family) |
| The Elder Scrolls: Arena | 5 | 1994 to 2023 | [Daggerfall and Arena](daggerfall/README.md#family) |
| UFO: Enemy Unknown (X-COM: UFO Defense) | 7 | 1994 to 2019 | [OpenXcom](openxcom/README.md#family) |
| Petz (Dogz) | 2 | 1995 to 1999 | [Petz](petz/README.md#family) |
| Transport Tycoon Deluxe | 5 | 1995 to 2026 | [OpenTTD](openttd/README.md#family) |
| Command & Conquer: Red Alert | 2 | 1996 to 2010 | [OpenRA](openra/README.md#family) |
| Creatures | 2 | 1996 to 1998 | [Creatures](creatures/README.md#family) |
| Diablo | 9 | 1996 to 2025 | [Diablo](diablo/README.md#diablos-family) |
| Omicron bot (Quake) | 3 | 1997 to 1999 | [Quake III Arena](quake-iii-arena/README.md#family) |
| Ultima Online | 2 | 1997 to 2003 | [Ultima Online](ultima-online/README.md#family) |
| GNOME Mahjongg | 2 | 1998 to 2001 | [Mahjong solitaire](mahjong-solitaire/README.md#family) |
| Age of Empires II | 3 | 1999 to 2010 | [Age of Empires](age-of-empires/README.md#family) |
| King of Dragon Pass | 5 | 1999 to 2023 | [King of Dragon Pass](king-of-dragon-pass/README.md#family) |
| Black & White | 2 | 2001 to 2005 | [Black & White](black-and-white/README.md#family) |
| Halo: Combat Evolved | 3 | 2001 to 2007 | [Halo](halo/README.md#family) |
| No One Lives Forever 2 | 3 | 2002 to 2009 | [F.E.A.R.](fear/README.md#family) |
| Space Station 13 | 2 | 2003 to 2015 | [Space Station 14](space-station-14/README.md#family) |
| Killzone | 2 | 2004 to 2009 | [Killzone 2's multiplayer bots](killzone-2/README.md#family) |
| Battlefield 2 | 3 | 2005 to 2011 | [Battlefield](battlefield/README.md#family) |
| Context Free | 2 | 2005 to 2007 | [Context Free](context-free/README.md#family) |
| Façade | 2 | 2005 to 2013 | [Versu](versu/README.md#family) |
| Dwarf Fortress | 4 | 2006 to 2019 | [Dwarf Fortress](dwarf-fortress/README.md#dwarf-fortresss-family) |
| Microsoft Flight Simulator X | 3 | 2006 to 2024 | [Microsoft Flight Simulator](microsoft-flight-simulator/README.md#family) |
| Identicon (Don Park) | 3 | 2007 | [Identicons](identicons/README.md#family) |
| Model synthesis (Paul Merrell) | 2 | 2007 to 2016 | [WaveFunctionCollapse](wavefunctioncollapse/README.md#family) |
| OBLIGE Level Maker | 2 | 2007 to 2021 | [Obsidian](obsidian/README.md#family) |
| Powder Game | 6 | 2007 to 2023 | [The Powder Toy](the-powder-toy/README.md#family) |
| Supreme Commander | 3 | 2007 to 2014 | [Supreme Commander 2](supreme-commander-2/README.md#family) |
| Audiosurf | 2 | 2008 to 2015 | [Audiosurf](audiosurf/README.md#family) |
| Left 4 Dead | 6 | 2008 to 2021 | [Left 4 Dead](left-4-dead/README.md#family) |
| Outerra | 4 | 2008 to 2025 | [Outerra](outerra/README.md#family) |
| Spelunky | 18 | 2008 to 2026 | [Spelunky](spelunky/README.md#spelunkys-family) |
| Spore | 2 | 2008 to 2019 | [Spore](spore/README.md#family) |
| Canabalt | 7 | 2009 to 2018 | [Canabalt](canabalt/README.md#family) |
| Galactic Arms Race | 2 | 2009 to 2013 | [Galactic Arms Race](galactic-arms-race/README.md#family) |
| Minecraft | 8 | 2009 to 2024 | [Minecraft](minecraft/README.md#minecrafts-family) |
| Cataclysm | 3 | 2010 to 2020 | [Cataclysm](cataclysm-dda/README.md#family) |
| Refraction | 3 | 2010 to 2015 | [Infinite Refraction](infinite-refraction/README.md#family) |
| Super Gravitron (in VVVVVV) | 3 | 2010 to 2013 | [Super Hexagon](super-hexagon/README.md#family) |
| Wavespark | 3 | 2010 to 2024 | [Tiny Wings](tiny-wings/README.md#family) |
| mapgen1 | 6 | 2010 to 2018 | [Realm of the Mad God](realm-of-the-mad-god/README.md#family) |
| Anno 2070 | 3 | 2011 to 2019 | [Anno](anno/README.md#family) |
| Game-O-Matic | 2 | 2012 to 2021 | [Game-O-Matic](game-o-matic/README.md#family) |
| Ghost Recon: Future Soldier | 2 | 2012 to 2017 | [Ghost Recon Wildlands](ghost-recon-wildlands/README.md#family) |
| Pixel Dungeon | 2 | 2012 to 2014 | [Shattered Pixel Dungeon](shattered-pixel-dungeon/README.md#family) |
| Ski Safari | 3 | 2012 to 2018 | [Alto's Adventure and Alto's Odyssey](altos-odyssey/README.md#family) |
| Super Metroid Randomizer | 7 | 2012 to 2020 | [A Link to the Past Randomizer](alttpr/README.md#family) |
| Cube World | 2 | 2013 to 2018 | [Veloren](veloren/README.md#family) |
| Monaco: What's Yours Is Mine | 3 | 2013 to 2025 | [Monaco 2](monaco-2/README.md#family) |
| Race the Sun | 2 | 2013 to 2021 | [Race the Sun](race-the-sun/README.md#family) |
| Risk of Rain | 3 | 2013 to 2023 | [Risk of Rain 2](risk-of-rain-2/README.md#family) |
| Rogue Legacy | 3 | 2013 to 2020 | [Rogue Legacy and Rogue Legacy 2](rogue-legacy/README.md#family) |
| Sorcery! | 6 | 2013 to 2021 | [80 Days](80-days/README.md#family) |
| 2048 | 2 | 2014 | [Threes!](threes/README.md#family) |
| Endless Legend | 3 | 2014 to 2026 | [Humankind](humankind/README.md#family) |
| Middle-earth: Shadow of Mordor | 2 | 2014 to 2017 | [Middle-earth](shadow-of-mordor/README.md#family) |
| Bad News | 2 | 2015 | [Bad News](bad-news/README.md#family) |
| Darkest Dungeon | 2 | 2015 to 2021 | [Darkest Dungeon](darkest-dungeon/README.md#family) |
| Grow Home | 2 | 2015 to 2016 | [Grow Home](grow-home/README.md#family) |
| Mini Metro | 2 | 2015 to 2019 | [Mini Metro](mini-metro/README.md#family) |
| Rise of the Tomb Raider | 2 | 2015 to 2020 | [Rise of the Tomb Raider](rise-of-the-tomb-raider/README.md#family) |
| The Witcher 3: Wild Hunt | 2 | 2015 to 2018 | [The Witcher 3](the-witcher-3/README.md#family) |
| Planet (Oskar Stålberg) | 5 | 2016 to 2025 | [Bad North](bad-north/README.md#family) |
| Reigns | 4 | 2016 to 2026 | [Reigns](reigns/README.md#family) |
| Spaceship Generator | 2 | 2016 to 2022 | [Spaceship Generator](spaceship-generator/README.md#family) |
| Steep | 2 | 2016 to 2021 | [Riders Republic](riders-republic/README.md#family) |
| Watch Dogs 2 | 2 | 2016 to 2020 | [Watch Dogs](watch-dogs-legion/README.md#family) |
| 20XX | 2 | 2017 to 2023 | [30XX](30xx/README.md#family) |
| From Other Suns | 3 | 2017 to 2023 | [Remnant II](remnant-ii/README.md#family) |
| Horizon Zero Dawn | 3 | 2017 to 2022 | [Horizon Zero Dawn](horizon-zero-dawn/README.md#family) |
| The Legend of Zelda: Breath of the Wild | 2 | 2017 to 2023 | [Tears of the Kingdom](tears-of-the-kingdom/README.md#family) |
| Unexplored | 3 | 2017 to 2022 | [Unexplored](unexplored/README.md#family) |
| CoinRun | 2 | 2018 to 2019 | [Procgen Benchmark](procgen-benchmark/README.md#family) |
| Gemini | 2 | 2018 to 2020 | [Gemini and Germinate](gemini-germinate/README.md#family) |
| KeyForge | 2 | 2018 to 2021 | [KeyForge](keyforge/README.md#family) |
| Magic Survival | 5 | 2018 to 2025 | [Vampire Survivors](vampire-survivors/README.md#family) |
| Multitrack MusicVAE | 3 | 2018 to 2019 | [MusicVAE](music-vae/README.md#family) |
| Talakat | 3 | 2018 to 2020 | [Talakat](talakat/README.md#family) |
| PGDrive | 2 | 2020 to 2021 | [MetaDrive](metadrive/README.md#family) |

<!-- /lineage-families -->
