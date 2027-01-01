# Dungeons of Dredmor: rooms written as text, and a weight that nobody wrote down

Dungeons of Dredmor is a comic roguelike: a turn-based dungeon crawl with one life, piles of silly loot and a hero with large eyebrows. The player goes down floor by floor to defeat Lord Dredmor. It was made by Gaslamp Games, above all by Nicholas Vining (code), David Baumgart (art, and much of the content) and Daniel Jacobsen (game systems), and came out on Steam on 13 July 2011 ([Jacobsen, March 2010](https://archive-gaslamp.dredmor.com/2010/03/26/from-rogue-like-to-something-unlike-you%e2%80%99re-used-to/), [Engadget, 2011](https://www.engadget.com/2011-10-22-the-joystiq-indie-pitch-dungeons-of-dredmor.html), [Steam](https://store.steampowered.com/app/98800/)). Vining had begun it years before the studio existed, in 2004 or 2005: he names both ([March 2010](https://archive-gaslamp.dredmor.com/2010/03/28/really-this-is-all-my-fault/), [April 2011](https://archive-gaslamp.dredmor.com/2011/04/24/on-the-commercialization-of-roguelikes/)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

Its floors are put together from rooms that people wrote by hand, as rows of letters in a text file. That makes a new room cheap: the makers added some in many updates, and an expansion of 2012 brought more than a hundred that players had written. The question of this page: who decides how often such a room comes? In short:

- **The makers changed from a random dungeon to written rooms**, because the first dungeons "felt too generic", as Baumgart recalls ([Baumgart, 2010](https://archive-gaslamp.dredmor.com/2010/07/08/dungeon-creation-and-beautification/)). Rooms with small scripts came late, in spring 2011, to "break up the dungeon's monotony" ([Vining, April 2011](https://archive-gaslamp.dredmor.com/2011/04/24/on-the-commercialization-of-roguelikes/)).
- **Rooms still came too often.** One room with levers needed a repair of its own ([patch 1.0.9](https://archive-gaslamp.dredmor.com/2011/12/22/dredmor-patch-1-0-9-the-lord-dredmor-diggle-mas-special/)). When the first expansion added five floors, a player found the same rooms on six floors in a row, and Baumgart answered: "Oh, that is damning. And fair." ([forum, February 2012](https://archive-community.dredmor.com/threads/concerns-about-floors-11-15-and-high-end-gameplay.2517/)).
- **People who wrote rooms steered them by their doors.** If a room came too often, they took doors away ([forum, March 2012](https://archive-community.dredmor.com/threads/room-modding-question.2823/)).
- **Our model shows how strong that is.** If rooms are drawn by lot and must fit, a small room with four doors comes 26 times as often as a large one with a single door, although both are in the library once ([our model](#one-room-changed-alone)).
- **And it shows a trap.** Whoever evens this out gets a smaller dungeon, 17 rooms in place of 31, because rooms with many doors were what kept it growing. The cure is a library with more doors ([our model](#evening-it-out-has-a-price)).

**Terms.** *XML* is a plain text format in which each entry has a name and values. A *library* is all the rooms that the program may draw from. A *dead end* is here a room with a single door. A *modder* is a player who adds content to a finished game.

**A note on evidence.** The makers never described the generator from start to end, in any source that we could read. This page is put together from their weblog, their patch notes and their posts in their own forum (Developer). Both sites are closed to new posts and kept as archives. What modders report from rooms of their own, tried out in the game, is marked Observed. The most careful of them, who signs as r_b_bergstrom, also counts as a maker in part: rooms of their mod went into an official expansion ([Baumgart, June 2012](https://archive-gaslamp.dredmor.com/2012/06/04/dredmor-expansion-you-have-to-name-the-expansion-pack-screenshots/)). Nothing here comes from the game's own files. Numbers marked as ours come from a small model of our own (Analysis), which isn't the game's program.

Related pages: [Streets of Rogue](../streets-of-rogue/README.md) scatters hand-made buildings and limits how many of a kind a floor may hold. [Enter the Gungeon](../enter-the-gungeon/README.md) and [Dead Cells](../dead-cells/README.md) draw a plan first and look for rooms that fit it. [NetHack](../nethack/README.md) and [Dungeon Crawl Stone Soup](../dungeon-crawl-stone-soup/README.md), which Vining names as measures of depth ([April 2011](https://archive-gaslamp.dredmor.com/2011/04/24/on-the-commercialization-of-roguelikes/)), mix hand-made places with generated ones. General advice is in [dungeons and levels](../../specific/dungeons/README.md#rooms).

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Gaslamp Games, 13 July 2011. Expansions: Realm of the Diggle Gods (December 2011), the free You Have To Name The Expansion Pack (June 2012), Conquest of the Wizardlands (August 2012) (Developer) | [Steam](https://store.steampowered.com/app/98800/), [December 2011](https://archive-gaslamp.dredmor.com/2011/12/15/realm-of-the-diggle-gods-released-for-dungeons-of-dredmor/), [June 2012](https://archive-gaslamp.dredmor.com/2012/06/05/dungeons-of-dredmor-free-expansion-available-now/), [August 2012](https://archive-gaslamp.dredmor.com/2012/08/01/conquest-of-the-wizardlands-launched-for-dungeons-of-dredmor/) |
| Generates | Floors from hand-made rooms, the names of all rooms, what lies and lives in them, artifacts and quests ([Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers): game bits, game space, game scenarios) (Developer; the sorting is ours) | [Baumgart, 2010](https://archive-gaslamp.dredmor.com/2010/07/08/dungeon-creation-and-beautification/), [Jacobsen, 2010](https://archive-gaslamp.dredmor.com/2010/03/26/from-rogue-like-to-something-unlike-you%e2%80%99re-used-to/) |
| Made by people | Every room, its scripts, and "upwards of 500 unique items" in October 2011 (Developer) | [Engadget, 2011](https://www.engadget.com/2011-10-22-the-joystiq-indie-pitch-dungeons-of-dredmor.html) |
| When | A floor is made when the player first gets there. A mod that is added during a game changes only floors not yet visited (Observed) | [Interior Dredmorating, first post](https://archive-community.dredmor.com/threads/interior-dredmorating-version-1-2-6-4.2158/) |
| Seed | We found none for the main dungeon. The Wizardlands of the last expansion open with a code that players can share (Developer) | [June 2012](https://archive-gaslamp.dredmor.com/2012/06/19/dungeons-of-dredmor-conquest-of-the-wizardlands/) |
| Approach | Constructive ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes)): room templates "randomly assembled into a dungeon layout" (Developer) | [Baumgart, 2010](https://archive-gaslamp.dredmor.com/2010/07/08/dungeon-creation-and-beautification/) |
| Open to mods | Rooms, items, skills, spells, monsters and a file of settings, all in XML, since patch 1.0.8 of December 2011 (Developer) | [Vining, June 2011](https://archive-gaslamp.dredmor.com/2011/06/08/on-mod-support/), [patch 1.0.8](https://archive-gaslamp.dredmor.com/2011/12/12/patch-1-0-8-is-up-the-dlc-is-not/) |

## Adopted references

- `6` [Dungeon Creation and Beautification](https://archive-gaslamp.dredmor.com/2010/07/08/dungeon-creation-and-beautification/) (David Baumgart, July 2010; Developer): the change from a random dungeon to rooms in XML, with the first room as an example. **Start here.**
- `5` [On the Commercialization of Roguelikes (And Some Other Stuff)](https://archive-gaslamp.dredmor.com/2011/04/24/on-the-commercialization-of-roguelikes/) (Nicholas Vining, April 2011; Developer): six years of tries, among them the shops and the scripted rooms.
- `5` [The State of the Dungeon](https://archive-gaslamp.dredmor.com/2011/04/21/the-state-of-the-dungeon/) (Baumgart, April 2011; Developer): scripted rooms, and in the comments Vining on how items and monsters are drawn.
- `5` [Concerns about Floors 11-15 and high-end gameplay](https://archive-community.dredmor.com/threads/concerns-about-floors-11-15-and-high-end-gameplay.2517/) (forum thread, February 2012; Observed, with answers by Baumgart and Vining): what happens when five floors are added and the content isn't. **The best account of what goes wrong.**
- `5` [Interior Dredmorating](https://archive-community.dredmor.com/threads/interior-dredmorating-version-1-2-6-4.2158/) (forum thread begun by r_b_bergstrom in January 2012; Observed): a workshop report of 18 pages on dozens of new rooms, with players' complaints and what was done about them.
- `4` [Room Modding Question](https://archive-community.dredmor.com/threads/room-modding-question.2823/) (forum thread, March and April 2012; Observed): how to make a room come more often, or for certain.
- `4` [DoD Modders Handbook, page 2](https://archive-community.dredmor.com/threads/dod-modders-handbook-diggle-edition.1812/page-2) (forum thread, January 2012; Observed): what the letters in a room do, tested one by one.
- `4` [Of Stairs And Such Twisted Architectures](https://archive-gaslamp.dredmor.com/2011/04/28/of-stairs-and-such-twisted-architectures/) (Baumgart, April 2011; Developer): three ways to put stairs into a generated floor.
- `4` [Generation Proc](https://www.pcgamer.com/generation-proc/) (Daniel Griliopoulos, PC Gamer, November 2015; Developer, interview): Vining on why a small studio generates.

## From a random dungeon to written rooms

The first version was "some kind of traditionally roguelike random dungeon generation", which had "varying success". It mixed kinds of walls, and floors were lit or unlit by a system that "only Nicholas knows about" ([Baumgart, 2010](https://archive-gaslamp.dredmor.com/2010/07/08/dungeon-creation-and-beautification/)). More about it we didn't find. Why it went, Baumgart tells from memory: "I believe the objection was that the dungeons felt too generic" ([Baumgart, 2010](https://archive-gaslamp.dredmor.com/2010/07/08/dungeon-creation-and-beautification/)).

In its place came rooms as text. In the example a # is a wall, a dot is floor, and d and D are doors ([Baumgart, 2010](https://archive-gaslamp.dredmor.com/2010/07/08/dungeon-creation-and-beautification/)). Letters are taller than wide, so a room looks squeezed while one types it. Baumgart wrote a small program that turns a tiny picture into rows of letters, because "I pretty much think in Photoshop anyway" ([Baumgart, 2010](https://archive-gaslamp.dredmor.com/2010/07/08/dungeon-creation-and-beautification/)).

Nobody has to program anything for a new room, but a wrong letter also goes unnoticed. In March 2012 a player who wrote many rooms mentioned one among the game's own "that has no doors". By their understanding "rooms without doors don't spawn", and they had been told that it would be mended ([r_b_bergstrom, March 2012](https://archive-community.dredmor.com/threads/interior-dredmorating-version-1-2-6-4.2158/page-9), Observed). In the demo you write a room yourself, for mice under a kitchen floor, and look for it in the finished house. One of the other rooms has no door: in 100 houses the program picks it 18,108 times and never builds it. How rooms are picked and joined is ours, because the makers haven't told it.

<div class="demo" data-demo="a-room-written-with-letters" data-step="2" data-steps="1-7" markdown>

[Interactive demo: How a room written with letters gets into a building, steps 1 to 7](../../demos/a-room-written-with-letters.html#step=2&steps=1-7)

</div>

That didn't end the sameness. In January 2011 Baumgart wished for places that break the rules of the game, "if only to break the gray noise of completely random gameplay topology up into some peaks and valleys" ([Baumgart, comment, January 2011](https://archive-gaslamp.dredmor.com/2011/01/23/gameplay-as-a-hierarchy-of-cycles/)). In April came rooms with scripts ([Beta 0.94.1](https://archive-gaslamp.dredmor.com/2011/04/11/dredmor-beta-v0-94-1/)). Vining calls them "scriptable ones, driven by XML used as a domain-specific language", which means a small language for one purpose ([Vining, April 2011](https://archive-gaslamp.dredmor.com/2011/04/24/on-the-commercialization-of-roguelikes/)).

## How it works

The sources don't give the order in which the program works, except where a step says so. The order here goes from the room to the floor to its contents.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Take the library.** Each room is an entry with a width, a height and rows of letters. Numbers in the entry say on which floors it may come. A mark lets it come only once on a floor. Mods add their rooms to the list | [Hand-made rooms in a generated layout](../../specific/dungeons/README.md#DUNG-9), [pools by depth](../../specific/dungeons/README.md#DUNG-10) | Developer (floors, 2012); Observed (the mark, December 2011) | [Forum, February 2012](https://archive-community.dredmor.com/threads/concerns-about-floors-11-15-and-high-end-gameplay.2517/), [Handbook, page 1](https://archive-community.dredmor.com/threads/dod-modders-handbook-diggle-edition.1812/), [stairs thread](https://archive-community.dredmor.com/threads/question-about-stair-placement.7715/) |
| 2 | **Join rooms at their doors.** The dungeon begins with the same room in each game, the one with the entry stairs. Other rooms are put together at random. A marked door may be used or not. One that isn't used can't be told from wall | Growth from door to door | Developer (2010, 2011); the last sentence is our reading of the first post | [Baumgart, 2010](https://archive-gaslamp.dredmor.com/2010/07/08/dungeon-creation-and-beautification/), [June 2011](https://archive-gaslamp.dredmor.com/2011/06/22/dredmor-rc4-teaser-shots-rpgwatch-interview/) |
| 3 | **Cut into the walls.** The same code cuts doorways, nooks for secret rooms and, since spring 2011, the stairs | One tool for three jobs | Developer (April 2011) | [Baumgart, stairs](https://archive-gaslamp.dredmor.com/2011/04/28/of-stairs-and-such-twisted-architectures/) |
| 4 | **Name each room**, such as "The Disquieting Chamber of Fruit". The names were meant for some rooms only, "but the results were so fun that we give every room in the game its own name" | Words drawn from lists | Developer (2010) | [Baumgart, 2010](https://archive-gaslamp.dredmor.com/2010/07/08/dungeon-creation-and-beautification/) |
| 5 | **Let the name bring the decoration.** An object can be tied to a word, so a chamber of fruit may get a carving of fruit. A room can mark places for a statue, a picture or a pattern on the floor. They stay plain if the name has no word with a picture | [Draw together what must fit](../../general/randomness.md#SEED-46) | Developer (2010); Observed (the marked places, January 2012) | [Baumgart, 2010](https://archive-gaslamp.dredmor.com/2010/07/08/dungeon-creation-and-beautification/), [Handbook, page 2](https://archive-community.dredmor.com/threads/dod-modders-handbook-diggle-edition.1812/page-2) |
| 6 | **Place what the room itself asks for**: shops with pedestals, levers, crowds of monsters, single things with a chance in percent (since 1.0.8), and scripts that watch where the player stands or which lever is pulled | [Slots in hand-made rooms](../../specific/dungeons/README.md#DUNG-22) | Developer (1.0.8); Observed (2012) | [Patch 1.0.8](https://archive-gaslamp.dredmor.com/2011/12/12/patch-1-0-8-is-up-the-dlc-is-not/), [Handbook, page 2](https://archive-community.dredmor.com/threads/dod-modders-handbook-diggle-edition.1812/page-2), [Room Modding Question](https://archive-community.dredmor.com/threads/room-modding-question.2823/) |
| 7 | **Scatter the rest over the floor**, after the rooms are made: loot, machines, traps, teleporters. Large rooms with free space away from the walls get more of it | Placement after the layout | Observed (modder's tests, 2011 and 2012) | [Handbook, page 1](https://archive-community.dredmor.com/threads/dod-modders-handbook-diggle-edition.1812/), [page 2](https://archive-community.dredmor.com/threads/dod-modders-handbook-diggle-edition.1812/page-2) |
| 8 | **Draw items and monsters around a level.** The program takes a random number on a bell curve around a chosen level, so that things from neighbouring levels come at times and distant ones seldom. The curve can be changed in a file | [Item level by depth](../../specific/items/README.md#ITEM-2) | Developer (April 2011) | [Vining, comment](https://archive-gaslamp.dredmor.com/2011/04/21/the-state-of-the-dungeon/) |

The demo tries steps 4 and 5 in a guest house of its own. If names and furniture are drawn apart, 75 of 100 plates promise something, and only 8 of these rooms keep it. If the words furnish the rooms, somebody who knows them all finds the right one of three rooms for 92 of 100 plates. The words, the pictures and the rules are the demo's own.

<div class="demo" data-demo="no-duck-in-the-parlour-of-ducks" data-step="3" data-steps="1-10" markdown>

[Interactive demo: no duck in the parlour of ducks, steps 1 to 10](../../demos/no-duck-in-the-parlour-of-ducks.html#step=3&steps=1-10)

</div>

### What else is drawn

- **Artifacts** get names from random syllables ([January 2012](https://archive-gaslamp.dredmor.com/2012/01/27/community-spotlight-3/)) and random extra abilities. A number called quality says how many (Observed). By February 2012 kinds of damage piled up on one weapon while a mage's values hardly came, and Baumgart agreed that the mix was wrong ([Handbook, page 2](https://archive-community.dredmor.com/threads/dod-modders-handbook-diggle-edition.1812/page-2), [forum, February 2012](https://archive-community.dredmor.com/threads/concerns-about-floors-11-15-and-high-end-gameplay.2517/)).
- **Quests** come from statues of Inconsequentia, the goddess of pointless side quests. In a screenshot of January 2011 the player has to find a monolith for a quest item called "Zanfronus, the Night's Cod" ([Baumgart, January 2011](https://archive-gaslamp.dredmor.com/2011/01/10/dredmor-v0-90-screenshots/), [Steam](https://store.steampowered.com/app/98800/)). Jacobsen called the method for dungeons, monsters, items and quests "slightly insane mad-lib style", after a party game in which people fill the gaps of a text with random words ([Jacobsen, 2010](https://archive-gaslamp.dredmor.com/2010/03/26/from-rogue-like-to-something-unlike-you%e2%80%99re-used-to/)).
- **Crowds in a "monster zoo"** depend on the doors. Each square of the room holds a monster with a high chance, except the three beside a door. So one more door means fewer monsters (Observed: the modder's own account of what they see) ([Interior Dredmorating, page 7](https://archive-community.dredmor.com/threads/interior-dredmorating-version-1-2-6-4.2158/page-7), [page 17](https://archive-community.dredmor.com/threads/interior-dredmorating-version-1-2-6-4.2158/page-17)).
- **Wizardlands**, small extra worlds of the last expansion, open with a word that somebody found on a wall. The same word gives the same place, by the players' accounts. In August 2012 the makers added more of these worlds and rooms "so we don't keep running into that room with the Evil Clones all the time", and warned that the plan of a place "may slightly change as a result" ([patch 1.1.2](https://archive-gaslamp.dredmor.com/2012/08/23/dungeons-of-dredmor-patch-1-1-2/), [Steam forum](https://steamcommunity.com/app/98800/discussions/0/864944465800133068/)).

**What is guaranteed?** Little is said. Keys to the pocket dimension, a store room that came in 2012, turn up until the player takes one: "the game will make sure you keep finding keys until you pick the stupid things up" ([Baumgart, June 2012](https://archive-gaslamp.dredmor.com/2012/06/27/conquest-of-the-wizardlands-pocket-dimensions-banksters/)). For ways through the dungeon there is a policy: "to never actually require teleportation to meaningfully explore the dungeon" ([Baumgart, forum, June 2012](https://archive-community.dredmor.com/threads/dear-room-modders.3622/)). A policy for people who write rooms isn't a test by the program, and we found no such test. In 2016 a player sat in a closed room behind a portal and got out with a potion that teleports ([forum, 2016](https://archive-community.dredmor.com/threads/stuck-in-tiny-mysterious-dimension.17124/)).

## What went wrong, and what was done

| What players met | What the makers did | Evidence | Source |
| --- | --- | --- | --- |
| Anvils stood in corridors "for no good reason" | Repaired in the first week after release | Developer (July 2011) | [What's In The Next Patch](https://archive-gaslamp.dredmor.com/2011/07/16/whats-in-the-next-patch/) |
| In one room a trap was set behind the food machine every time | The room's entry was wrong, and was mended | Developer (1.0.6) | [Patch 1.0.6](https://archive-gaslamp.dredmor.com/2011/09/29/patch-1-0-6-changelist/) |
| A game took too long. A reader asked for a mode with half of everything and double experience | Baumgart: "I wouldn't mind this myself." Four days later the option No Time To Grind was shown: shorter floors, more experience for each monster | Developer (31 October and 4 November 2011, 1.0.8) | [Comments, October 2011](https://archive-gaslamp.dredmor.com/2011/10/19/expansion-news-diggle-construction-crew-begins-digging-deeper/), [4 November 2011](https://archive-gaslamp.dredmor.com/2011/11/04/a-bit-more-of-dredmor-1-0-7-and-beyond/), [patch 1.0.8](https://archive-gaslamp.dredmor.com/2011/12/12/patch-1-0-8-is-up-the-dlc-is-not/) |
| One room came several times on a floor | "That blasted lever room will only show up once per level. It was getting to be a bit of an issue" | Developer (1.0.9) | [Patch 1.0.9](https://archive-gaslamp.dredmor.com/2011/12/22/dredmor-patch-1-0-9-the-lord-dredmor-diggle-mas-special/) |
| A script filled its room with moustached fighters without end, another set monsters below the edge of the map | Both repaired | Developer (1.0.9) | [Patch 1.0.9](https://archive-gaslamp.dredmor.com/2011/12/22/dredmor-patch-1-0-9-the-lord-dredmor-diggle-mas-special/) |
| Floors 10 to 15 had the same rooms, the same two traps and the same armour | Baumgart wanted to "double check the min-max flags", the floors on which a room may come. Items for floors 11 to 15 had hardly turned up outside shops. Patch 1.0.10 mended that, and brought "some new rooms" and many traps | Observed, then Developer (February 2012) | [Forum, February 2012](https://archive-community.dredmor.com/threads/concerns-about-floors-11-15-and-high-end-gameplay.2517/), [patch 1.0.10](https://archive-gaslamp.dredmor.com/2012/02/16/patch-1-0-10-changelog/) |
| On short floors crafters and archers ran out of supplies | A modder wrote more than 20 rooms that hold them. Vining thought of a set of rooms "only when the player selects NTTG mode", and put it on his wish list | Observed, Developer (March and April 2013) | [Forum, 2013](https://archive-community.dredmor.com/threads/yttg-alleviates-resource-issues-in-nttg-mode.5902/) |
| Now and then a modder's shop had neither goods nor shopkeeper | Not explained. Vining looked at the room and wrote: "That looks totally fine. Bizarre." | Observed, Developer (April 2013) | [Forum, 2013](https://archive-community.dredmor.com/threads/yttg-alleviates-resource-issues-in-nttg-mode.5902/) |

Two of these rows have one cause. The program still did what it had done before, but around it something else had changed: five more floors, or shorter ones. A pool that was large enough for ten floors wasn't made for that (our reading).

A listener of the podcast Roguelike Radio put it harshly in October 2011, before the expansions: "Once you've seen one level, you've seen 'em all" ([comment, October 2011](https://www.roguelikeradio.com/2011/10/interview-with-gaslamp-games-developers.html)). Over the next year the makers added more rooms: over 100 came with the free expansion, with r_b_bergstrom credited for the rooms ([June 2012](https://archive-gaslamp.dredmor.com/2012/06/05/dungeons-of-dredmor-free-expansion-available-now/)).

## Doors as a hidden weight

In the modders' threads nobody names a number that says how often a room should come. They used what they had:

- **Take doors away.** "If the current kitchen rate is annoying, I could drop a few doors off. That should make it spawn less often" ([r_b_bergstrom, 30 March 2012](https://archive-community.dredmor.com/threads/room-modding-question.2823/)). Another modder planned to "tweak the spawn rate with the number of doors" ([lccorp2, 12 March 2012](https://archive-community.dredmor.com/threads/interior-dredmorating-version-1-2-6-4.2158/page-7)).
- **Make it small, with a door on each side.** Then "it should spawn fairly often" ([r_b_bergstrom, 30 March 2012](https://archive-community.dredmor.com/threads/room-modding-question.2823/)). This had gone wrong before. A tiny shop with four doors and only two things to sell came again and again, and felt worst on short floors. By 22 April 2012 it was replaced by larger shops ([page 6](https://archive-community.dredmor.com/threads/interior-dredmorating-version-1-2-6-4.2158/page-6), [page 12](https://archive-community.dredmor.com/threads/interior-dredmorating-version-1-2-6-4.2158/page-12)).
- **Limit the floors, or allow it once on a floor.** That sets an upper limit, not a lower one. A modder who needed a room to come for certain wrote that they couldn't get "a minimum of once per floor" without touching the game's own file ([FaxCelestis, 2 April 2012](https://archive-community.dredmor.com/threads/room-modding-question.2823/)).

Nobody measured any of this, as far as we found. So we did, in a model.

### One room, changed alone

The model joins rooms door to door in a closed square of 100 × 100 tiles, the size that a modder names for a floor without being sure ([forum, 2013](https://archive-community.dredmor.com/threads/how-many-tiles-in-a-dungeon-level.6973/)). At an open door it draws one of 61 rooms, each with the same chance. If the room has no door on the side that is needed, or doesn't fit, it draws again, up to 20 times. Then the door becomes wall ([how it was made](#how-our-numbers-were-made)). 60 rooms are a mixture of all sizes and doors. The last one is changed, and nothing else.

| The one room | Comes on a floor, on average | Floors that have it | Missing in a whole game of ten floors | The same with floors of half the area | Source |
| --- | --- | --- | --- | --- | --- |
| 13 × 13 tiles, four doors | 0.82 times | 54% | 0.1% | 1.3% | [our model](#how-our-numbers-were-made) |
| three doors | 0.60 | 44% | 0.4% | 3.7% | [our model](#how-our-numbers-were-made) |
| two doors, opposite | 0.40 | 33% | 2% | 11% | [our model](#how-our-numbers-were-made) |
| one door | 0.20 | 18% | 15% | 33% | [our model](#how-our-numbers-were-made) |
| two copies, two doors each | 0.79 | 54% | 0.1% | 1.3% | [our model](#how-our-numbers-were-made) |
| 7 × 7 tiles, four doors | **2.83** | 87% | 0.0% | 0.0% | [our model](#how-our-numbers-were-made) |
| 7 × 7 tiles, one door | 0.58 | 44% | 0.5% | 3% | [our model](#how-our-numbers-were-made) |
| 19 × 19 tiles, four doors | 0.45 | 36% | 1.4% | 13% | [our model](#how-our-numbers-were-made) |
| 19 × 19 tiles, one door | **0.11** | 10% | 35% | 60% | [our model](#how-our-numbers-were-made) |

An even share would be 0.5 times on a floor.

- **Four doors count four times as much as one.** The modders were right, and the reason is plain arithmetic: a room with one door fits only one of the four sides from which an open door can ask. A second copy in the list does the same as twice the doors ([our model](#how-our-numbers-were-made)).
- **Size works on top of that.** The small room comes five to six times as often as the large one with the same doors. Together the two make a factor of 26 ([our model](#how-our-numbers-were-made)). That is worst for the room that a designer cares about most, a large treasure room with one entrance.
- **Short floors hit rare rooms hardest.** With half the area a floor has 18 rooms in place of 31. The large room with one door is then missing in 60% of all games of ten floors, and no longer in 35%. The small one with four doors is still in every one ([our model](#how-our-numbers-were-made)).
- **Trying harder makes it more uneven.** With one try for each door small rooms (the smallest third) come 1.2 times as often as large ones, with 20 tries 2.4 times and with 200 tries 2.9 times. A crowded floor has only small gaps left, and patience fills them with small rooms ([our model](#how-our-numbers-were-made)). The rule on [counting what was placed](../../specific/dungeons/README.md#DUNG-29) has more on size.

The next demo lets you take doors away from a room, or make it larger, and shows how often it then comes. It has a tree house in place of a dungeon, and a smaller library.

<div class="demo" data-demo="the-tree-house-that-stopped-growing" data-step="3" data-steps="2-4" markdown>

[Interactive demo: The tree house that stopped growing, steps 2 to 4](../../demos/the-tree-house-that-stopped-growing.html#step=3&steps=2-4)

</div>

### Evening it out has a price

Now all 60 rooms are the mixture: four of each of the 15 ways to have doors on one to four sides, with sizes from 7 to 19 tiles. We change how the program chooses. *Smallest* and *largest third* sort the rooms by area.

| How a room is chosen | Rooms on a floor | Floors with fewer than ten rooms | Four doors against one | Smallest against largest third | Source |
| --- | --- | --- | --- | --- | --- |
| **By lot, try whether it fits** | 31 | 2% | 4.1 times | 2.4 times | [our model](#how-our-numbers-were-made) |
| The same, rooms may be turned, each room with each of its doors is one ticket | 35 | 2% | 4.1 | 2.7 | [our model](#how-our-numbers-were-made) |
| The same, rooms may be turned, first a room, then one of its doors | 19 | 15% | 1.0 | 2.0 | [our model](#how-our-numbers-were-made) |
| By lot, and a room with *n* doors gets a chance of 1/*n* | 17 | 18% | 1.1 | 1.8 | [our model](#how-our-numbers-were-made) |
| By lot, with chances corrected in 2,400 test floors until all rooms come equally often | 15 | 21% | 1.0 | 1.0 | [our model](#how-our-numbers-were-made) |
| By shuffled list, each room at most once on a floor | 22 | 4% | 1.5 | 1.6 | [our model](#how-our-numbers-were-made) |
| Of the rooms that fit, one that came least often in this game | 19 | 16% | 1.1 | 1.1 | [our model](#how-our-numbers-were-made) |
| **The same, but dead ends only after the tenth room** | 22 | 0.1% | 1.3 | 1.1 | [our model](#how-our-numbers-were-made) |

The last three ways look through the whole library at every door. That helps them: with 200 tries in place of 20 the lot makes 37 rooms ([our model](#how-our-numbers-were-made)).

**We didn't expect the second column.** The fairer the draw, the smaller the dungeon. An exactly even one has half as many rooms, and every fifth floor stops before the tenth room. That holds for a floor of this size. On a small one the gap nearly closes, and on a large one it grows. Drawn by lot, a floor of 49 × 49 tiles gets 9 rooms and one of 200 × 200 gets 90. With a chance of 1/*n* they get 8 and 25 ([our model](#how-our-numbers-were-made)). A fair floor doesn't stop at the edge, but at its own rooms.

The reason is again in the doors. Each room uses one door to come in and offers the others to the next ones. In this library a room has 2.13 doors on average. Drawn by lot, the rooms that get placed have 2.5, because those with many doors are taken more often. The hidden weight had kept the dungeon growing. Without it there is hardly more than one new door for each room, and a few doors that end at a wall stop everything ([our model](#how-our-numbers-were-made)).

Evenness as such isn't the cause. If only the size is evened out, by a chance in proportion to the area, small and large rooms come about equally often. A floor then has 26 rooms, and they cover 40% of the ground, as much as before ([our model](#how-our-numbers-were-made)).

One line of a program decides which of the two happens. If rooms may be turned, *a room, then one of its doors* and *one of all doors in the library* sound alike. The first gives every room the same chance, the second gives four doors four chances.

**More doors in the library help.** The next table changes the library. Here the sides of the doors are drawn by lot as well.

| Rooms with one, two, three and four doors | Doors on average | By lot: rooms on a floor | Least often first: rooms (floors under ten) | The same, dead ends late: rooms (floors under ten) | Source |
| --- | --- | --- | --- | --- | --- |
| 16, 24, 16, 4 | 2.13 | 31 | 19 (13%) | 23 (0.1%) | [our model](#how-our-numbers-were-made) |
| 8, 24, 20, 8 | 2.47 | 45 | 30 (2%) | 32 (0%) | [our model](#how-our-numbers-were-made) |
| 4, 24, 22, 10 | 2.63 | 50 | 37 (0.3%) | 38 (0%) | [our model](#how-our-numbers-were-made) |
| 0, 16, 28, 16 | 3.00 | 59 | 49 (0%) | 49 (0%) | [our model](#how-our-numbers-were-made) |
| 30, 0, 0, 30 | 2.50 | 58 | 25 (17%) | 36 (0%) | [our model](#how-our-numbers-were-made) |

A fair draw needs about two and a half doors for each room to reach the 31 rooms of the unfair one. That is no number of its own: it's about as many as the rooms have that the lot puts down. The average isn't everything. With half dead ends and half crossings it is 2.5 as well, and a fair draw makes 25 rooms from it, while the lot makes 58, mostly crossings. So whoever counts rooms in a library should count their doors, too.

**Or look before you build.** There is a cure without new doors. Before each room the program tries all rooms with the lowest count at all open doors. It takes the place after which the fewest doors are blocked, which means that no room of the library would fit there any more. With the first library of the table that gives 27 to 28 rooms in place of 19, still with nearly even shares. If a room may be one above the lowest count, it's about 31 ([demo](../../demos/the-tree-house-that-stopped-growing.html), and repeated in [our model](#how-our-numbers-were-made)). The price is work, because some hundred places are compared for each floor.

<div class="demo" data-demo="the-tree-house-that-stopped-growing" data-step="9" data-steps="5-9" markdown>

[Interactive demo: The tree house that stopped growing, steps 5 to 9](../../demos/the-tree-house-that-stopped-growing.html#step=9&steps=5-9)

</div>

### Six floors from one pool

The complaint of 2012 was about floors 10 to 15: six floors, one set of rooms. We let the model make six floors of exactly 15 rooms each and ask how many rooms the player has already met on an earlier floor of the same game. (How soon the first room comes back at all is counted on the page about [A Valley Without Wind](../a-valley-without-wind/README.md#why-it-looked-alike).)

| How rooms are chosen | Known on the 2nd floor | 3rd | 4th | 5th | 6th | Twice on one floor | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 60 rooms, by lot | 27% | 45% | 59% | 68% | 75% | 13% | [our model](#how-our-numbers-were-made) |
| 60 rooms, at most once on a floor | 27% | 46% | 60% | 70% | 77% | 0% | [our model](#how-our-numbers-were-made) |
| 60 rooms, least often first, dead ends late | 2% | 8% | 47% | 82% | 86% | 2% | [our model](#how-our-numbers-were-made) |
| 120 rooms, by lot | 15% | 27% | 36% | 45% | 52% | 7% | [our model](#how-our-numbers-were-made) |
| 120 rooms, at most once on a floor | 14% | 26% | 35% | 44% | 51% | 0% | [our model](#how-our-numbers-were-made) |
| 120 rooms, least often first, dead ends late | 0% | 1% | 2% | 4% | 8% | 0% | [our model](#how-our-numbers-were-made) |

- ***Once on a floor* helps on that floor only.** It is what patch 1.0.9 did for the room with levers. Over six floors as many rooms are old friends as before ([our model](#how-our-numbers-were-made)).
- **The hidden weight is the smaller part.** With exactly even chances 22% of the second floor and 72% of the sixth would be known (worked out by hand: 1 − (59/60)^15 and 1 − (59/60)^75). The lot itself does the rest ([our model](#how-our-numbers-were-made)).
- **A memory doesn't make rooms.** Six floors need 90 rooms. With 60 in the pool the least-often rule keeps the first floors fresh, and the last two are then almost wholly known. Twice as many rooms without a memory bring the sixth floor from 75 to 52%. Both together bring it to 8% ([our model](#how-our-numbers-were-made)). The game has to store one small number for each room in the saved game.

**Does it hang on our guesses?** We changed the size and shape of the floor, the sizes of the rooms, the places of their doors, the number of rooms, the place of the start, and the order in which open doors are used. By lot, four doors stay 4.0 to 4.3 times as frequent as one. The gap between small and large rooms varies more, from 1.7 times with rooms of 7 to 13 tiles to 3.9 times with rooms of 7 to 31. A chance of 1/*n* costs 31 to 62% of the rooms. Dead ends after the tenth room keep small floors at 1% or below, and at 3% if the start may lie at the edge ([our model](#how-our-numbers-were-made)).

**What it doesn't show.** This isn't Dredmor's program. We don't know whether the game draws a room first, how often it tries, or what it does when nothing fits. That its modders saw fewer rooms with fewer doors fits the model, and would fit other programs too. The model also knows nothing about corridors, loops, contents, or how well a room is remembered.

## Versions

| Version | What changed in generation | Source |
| --- | --- | --- |
| Before July 2010 | A random dungeon of the old kind, then rooms in XML (Developer) | [Baumgart, 2010](https://archive-gaslamp.dredmor.com/2010/07/08/dungeon-creation-and-beautification/) |
| Beta 0.94.1 (April 2011) | Scripted rooms, stairs cut into the walls (Developer) | [Beta 0.94.1](https://archive-gaslamp.dredmor.com/2011/04/11/dredmor-beta-v0-94-1/) |
| Release (13 July 2011) | The first public version (Developer) | [July 2011](https://archive-gaslamp.dredmor.com/2011/07/13/dungeons-of-dredmor-available-now-on-steam/) |
| 1.0.5 (September 2011) | More rooms, empty tiles in some rooms repaired (Developer) | [Patch 1.0.5](https://archive-gaslamp.dredmor.com/2011/09/06/patch-1-0-5-is-now-up/) |
| 1.0.8 (December 2011) | Mods, "room scripting support", a chance for single things in a room, No Time To Grind (Developer) | [Patch 1.0.8](https://archive-gaslamp.dredmor.com/2011/12/12/patch-1-0-8-is-up-the-dlc-is-not/) |
| Realm of the Diggle Gods (December 2011) | Five more floors, puzzle rooms, portals to extra places (Developer) | [December 2011](https://archive-gaslamp.dredmor.com/2011/12/15/realm-of-the-diggle-gods-released-for-dungeons-of-dredmor/) |
| 1.0.9 (December 2011) | One room at most once on a floor, room mods load correctly (Developer) | [Patch 1.0.9](https://archive-gaslamp.dredmor.com/2011/12/22/dredmor-patch-1-0-9-the-lord-dredmor-diggle-mas-special/) |
| 1.0.10 (announced in February 2012) | Items of floors 11 to 15 are drawn at last. New rooms and traps (Developer) | [Patch 1.0.10](https://archive-gaslamp.dredmor.com/2012/02/16/patch-1-0-10-changelog/) |
| You Have To Name The Expansion Pack (June 2012) | More than 100 rooms, built on modders' work (Developer) | [June 2012](https://archive-gaslamp.dredmor.com/2012/06/05/dungeons-of-dredmor-free-expansion-available-now/) |
| Conquest of the Wizardlands and 1.1.2 (August 2012) | Extra worlds from shared words, then more rooms for them, some by modders (Developer) | [August 2012](https://archive-gaslamp.dredmor.com/2012/08/13/impending-patch-changelog/), [patch 1.1.2](https://archive-gaslamp.dredmor.com/2012/08/23/dungeons-of-dredmor-patch-1-1-2/) |

## Where the accounts differ

| Question | One account | Another account | Source |
| --- | --- | --- | --- |
| Were deep floors made from other rooms? | "The rooms are supposed to be mixed up rather better than that" (Baumgart) | Floors 11 to 15 use the rooms of floor 10 (the player Marak, after two finished games). Which of the two the files say, we don't know | [Forum, February 2012](https://archive-community.dredmor.com/threads/concerns-about-floors-11-15-and-high-end-gameplay.2517/) |
| Does one ever need a teleport? | Never to explore the dungeon in a way that matters (Baumgart's policy) | Two rooms "require" one to reach treasure on an island, both by Vining (Baumgart, same post). Modders added more | [Forum, June 2012](https://archive-community.dredmor.com/threads/dear-room-modders.3622/) |
| Can the zoo's crowd be known? | More than nine of ten squares hold a monster (r_b_bergstrom, "as I understand it") | The makers don't say | [Interior Dredmorating, page 17](https://archive-community.dredmor.com/threads/interior-dredmorating-version-1-2-6-4.2158/page-17) |

## What the makers said later

In 2015 Vining named the reason for generating: players expect large games, and a small studio can't fill them by hand. "Being indies, we have to cheat. And frankly, hand-massaging 100 hours of content is more laborious than it needs to be" ([PC Gamer, 2015](https://www.pcgamer.com/generation-proc/)). Dredmor cheated less than that sounds. Its rooms, items, scripts and jokes were written by hand, and the program shuffled them (our remark). We found no later text in which the makers judge the generator of its floors.

## What the sources don't say

In what we could read, nobody tells how the program looks for a place for a room, whether rooms may be turned, how many it tries, how many make a floor, or how short the short floors are. Nobody says whether the game checks that all rooms can be reached, or how it makes sure of shops. The makers' reference on rooms stood in a wiki that Jacobsen began in June 2012 ([forum, June 2012](https://archive-community.dredmor.com/threads/help-fill-out-the-mod-wiki.3418/)). Its address now belongs to somebody else, so we didn't use it. Two talks with the makers that we know of exist only as sound, and we didn't hear them.

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Rooms by hand cure sameness inside a room, not between floors. Plan how many rooms each floor can draw from | [`DUNG-9`](../../specific/dungeons/README.md#DUNG-9), [`TAX-79`](../../general/taxonomy.md#TAX-79) | [Baumgart, 2010](https://archive-gaslamp.dredmor.com/2010/07/08/dungeon-creation-and-beautification/), [forum, February 2012](https://archive-community.dredmor.com/threads/concerns-about-floors-11-15-and-high-end-gameplay.2517/) |
| Doors and size are weights. Make a few thousand floors and count how often each room was placed, before players do | [`DUNG-29`](../../specific/dungeons/README.md#DUNG-29), [`TAX-33`](../../general/taxonomy.md#TAX-33) | [Room Modding Question](https://archive-community.dredmor.com/threads/room-modding-question.2823/), [our model](#one-room-changed-alone) |
| If you even the shares out, look at the size of the floors in the same test. Give rooms more doors, hold dead ends back at first, or let the program look which place blocks the fewest doors | [`DUNG-45`](../../specific/dungeons/README.md#DUNG-45) | [our model](#evening-it-out-has-a-price) |
| When you add floors, or shorten them, count anew what each floor can draw: rooms, items and traps | [`TAX-33`](../../general/taxonomy.md#TAX-33), [`DUNG-10`](../../specific/dungeons/README.md#DUNG-10) | [Forum, February 2012](https://archive-community.dredmor.com/threads/concerns-about-floors-11-15-and-high-end-gameplay.2517/), [forum, 2013](https://archive-community.dredmor.com/threads/yttg-alleviates-resource-issues-in-nttg-mode.5902/) |
| Let striking rooms come only once on a floor, and remember them over floors as well | [`DUNG-11`](../../specific/dungeons/README.md#DUNG-11), [`DUNG-51`](../../specific/dungeons/README.md#DUNG-51) | [Patch 1.0.9](https://archive-gaslamp.dredmor.com/2011/12/22/dredmor-patch-1-0-9-the-lord-dredmor-diggle-mas-special/), [our model](#six-floors-from-one-pool) |
| What a player needs to go on with a build shouldn't hang on a rare room. Put it down first, or let it come again and again until the player takes it, as with the keys | [`ITEM-6`](../../specific/items/README.md#ITEM-6), [`SEED-54`](../../general/randomness.md#SEED-54) | [Baumgart, June 2012](https://archive-gaslamp.dredmor.com/2012/06/27/conquest-of-the-wizardlands-pocket-dimensions-banksters/), [forum, 2013](https://archive-community.dredmor.com/threads/yttg-alleviates-resource-issues-in-nttg-mode.5902/) |
| Let a generated name reach into the room. One word that also sets a statue makes a plain room worth a look | [`SEED-46`](../../general/randomness.md#SEED-46) | [Baumgart, 2010](https://archive-gaslamp.dredmor.com/2010/07/08/dungeon-creation-and-beautification/), [Handbook, page 2](https://archive-community.dredmor.com/threads/dod-modders-handbook-diggle-edition.1812/page-2) |
| If players share a word that stands for a place, new rooms in the pool change the place. Say so, as the makers did, or keep the version | [`SEED-8`](../../general/randomness.md#SEED-8) | [Patch 1.1.2](https://archive-gaslamp.dredmor.com/2012/08/23/dungeons-of-dredmor-patch-1-1-2/) |

## How our numbers were made

**The floor.** A square of 100 × 100 tiles. The first room stands in the middle (its corner at tile 44, 44). It has 11 × 11 tiles with a door in the middle of each side, and isn't counted among the rooms. *Half the area* is 71 × 71 tiles.

**Rooms.** A room is a rectangle with walls inside its measures. Width and height are drawn apart, each from 7 to 19 tiles with the same chance. A side has one door or none, on any tile of the side but the corners, each with the same chance. The library has four rooms for each of the 15 choices of sides: 16 with one door, 24 with two, 16 with three, 4 with four. The library is drawn anew for every test, as told under *Amount*, and stays the same for all floors of a test. Smallest and largest thirds are cut in the list of all 169 pairs of width and height, sorted by area. The one room that is changed comes on top of the 60. Its sides are turned by lot, and its doors stand on tiles drawn by lot.

**Joining.** Two neighbours share a wall, and their doors lie on the same tile. A room fits if it lies inside the square and has at most one row or one column of tiles in common with any other room, which is then wall on wall. A door that another room's wall has closed stays in the list and is tried in vain. Open doors wait in a list, and one is taken by lot. If another open door lies on the same tile and faces it, both are joined. Otherwise a room is chosen. If none is placed, the door is closed for good. The floor is done when the list is empty. There is no limit on rooms and no second try for a floor.

**The ways to choose.** *By lot*: draw a room, and see whether it has a door on the side that is needed and fits there. If not, draw again, 20 times in all. The same room may be drawn twice.

*Turned*: the room is turned by quarters until its chosen door faces the open one. In one way a room is drawn and then one of its doors. In the other all doors of the library are tickets with the same chance. Either draw is one of the 20 tries.

*Corrected chances*: 12 rounds of 200 floors by lot. After each round the chance of a room is multiplied by (planned number / counted number) to the power of 0.7. A count of 0 is taken as 1.

*At most once on a floor*: for each floor the 60 rooms are shuffled. At each door the first in the list that fits is taken, and leaves the list. The others keep their order.

*Least often first*: all rooms that fit are looked up. Among those used least often since the game began one is drawn by lot. The counts go back to 0 after ten floors, and after six in the table on six floors.

*Dead ends late*: rooms with one door are left out until ten rooms stand. A door where nothing else fits waits. When ten rooms stand, or no other door is open, the waiting doors come back and all rooms are allowed.

*Look first*: every room with the lowest count is tried at every open door. For each place that fits, the program counts the open doors, old and new, at which no room of the library would fit afterwards. It takes a place with the fewest, by lot among equals. Doors that were blocked before don't count.

**Six floors.** A floor stops at 15 rooms. One with fewer is thrown away and made again, with the counts as they were. For the rows with the least-often rule dead ends wait until the eleventh room, since four of 15 rooms are dead ends in the library. Without that the rule can get stuck: unused dead ends collect, come first on the next floor and close it. *Known* is a room whose kind was on an earlier floor of this game.

**What each way may know.** Doors and sizes stand in the entry of the room. Counts of a game need a place in the saved game. Corrected chances need test floors, and a mod makes them wrong again, unless the program repeats the test when it starts. Nothing uses what the player thinks or has seen in earlier games.

**Amount.** A test has one library. The tables on ways and on one room rest on 400 libraries with 200 and 300 floors each, the one on doors and the changed settings on 200 libraries with 200 floors, the one on six floors on 100 libraries with 40 games. The shares of games without a room are worked out for each library from its share of floors without it, to the power of ten. The other sizes of floor rest on 60 libraries with 40 floors. *Look first* was counted by two programs written for the demo, and repeated by a third one on 40 libraries with 20 floors.

**Checks.** A second program in another language does without tries. It lists all rooms that fit at a door, and the chance that one of 20 draws would hit any of them is worked out exactly. It stores rooms as rectangles, where the first one marks tiles. It repeats the rows of all four tables except the corrected chances, with 60 to 200 libraries. Its numbers of rooms lie within 0.7, its factors for doors and size within 0.2, and its percentages within 2 points of the first program's.
