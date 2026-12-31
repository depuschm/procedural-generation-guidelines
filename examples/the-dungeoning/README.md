# The Dungeoning: a level that grows from its doors

The Dungeoning is a 2D platform game with permanent death. It was the first game that Nick Donnelly programmed, "and doing everything else too" ([Donnelly, 2015](https://www.gamedeveloper.com/design/procedural-level-generation-in-the-dungeoning)). It has been on Steam since 2014 ([Steam](https://store.steampowered.com/app/295870/The_Dungeoning/)). One runs, climbs ladders and fights through a dungeon that is laid out anew each time. Each level has an exit that must be found, and a locked door that needs a key ([Worthplaying, 2014](https://worthplaying.com/article/2014/8/15/reviews/93224-pc-review-the-dungeoning/)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

The game is little known. It has a page here because its maker tells, step by step and with the mistakes, how to join hand-made rooms into a level for somebody who jumps. Four things are worth taking along:

- **Rooms grow from doors.** A doorway has a side and a size, and only a room with the same doorway on the opposite side may be put there ([Donnelly, 2015](https://www.gamedeveloper.com/design/procedural-level-generation-in-the-dungeoning)).
- **Safety comes from discipline.** The jump was fixed first, and every room was drawn to its measure ([Donnelly, 2015](https://www.gamedeveloper.com/design/procedural-level-generation-in-the-dungeoning)).
- **A promise can be kept and still fail.** Every level should have a key, and a player found none. The maker's guess was a hidden room ([Steam forum, May 2014](https://steamcommunity.com/app/295870/discussions/0/558755530422583110/)). We [worked out](#a-key-that-nobody-finds) what that does to a game.
- **Two rules of thumb hold up, one of them for another reason than we thought.** We tested [as many doors on the left as on the right](#as-many-doors-on-the-left-as-on-the-right) and [the longest of a few hundred ways](#the-longest-of-a-few-hundred-ways).

A note on evidence: how the levels are made rests on one article of 29 June 2015 by the maker (Developer). It says what was done and gives almost no numbers. Donnelly's posts in the Steam forum, under the name nickd3000 and marked as the developer's, add the key and the list of changes (Developer). A review of August 2014 (Analysis) and players' posts (Observed) say how it looks from the other side. Nothing here comes from the game's files. *Our model* is a small program of our own with rooms of our own.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Nick Donnelly, whose article points to the site of Physmo. Steam gives 24 April 2014 as the release date. Written in Java | [Steam](https://store.steampowered.com/app/295870/The_Dungeoning/), [Donnelly, 2015](https://www.gamedeveloper.com/design/procedural-level-generation-in-the-dungeoning), [Donnelly in the forum, July 2014](https://steamcommunity.com/app/295870/discussions/0/46476144734809933/) |
| Generates | The layout of each level from rooms made by hand, then pictures, decorations, enemies, chests, entrance and exit ([Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers): game space and game bits) (Developer) | [Donnelly, 2015](https://www.gamedeveloper.com/design/procedural-level-generation-in-the-dungeoning) |
| When | For each playthrough. The store promises catacombs "that are never the same twice". Whether all levels are made at the start isn't told | [Steam](https://store.steampowered.com/app/295870/The_Dungeoning/) |
| Seed | One number brings back the same layout. Donnelly calls that very useful for making the game. Whether players can see it isn't told (Developer) | [Donnelly, 2015](https://www.gamedeveloper.com/design/procedural-level-generation-in-the-dungeoning) |
| Approach | It builds and never throws a level away, as far as the article tells. Rooms that don't fit are replaced one by one (Developer). See the [taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes) | [Donnelly, 2015](https://www.gamedeveloper.com/design/procedural-level-generation-in-the-dungeoning) |

## Adopted references

- `7` [Procedural Level Generation in The Dungeoning](https://www.gamedeveloper.com/design/procedural-level-generation-in-the-dungeoning) (Nick Donnelly, Game Developer blog, 29 June 2015; Developer): the whole way from a list of rooms to a furnished level, with the reasons, the drawbacks and what to do better next time. **Start here.**
- `5` [Making a Procedural 2D World in Unity, Part I](https://www.gamedeveloper.com/design/making-a-procedural-2d-world-in-unity-part-i) (Wilhem Bates, Game Developer blog, 2 February 2017; Developer of another game): Twin Flames, a platformer that plans the way first and looks for rooms afterwards.
- `5` [Making a Procedural 2D World in Unity, Part II: Structural Generation](https://www.gamedeveloper.com/programming/making-a-procedural-2d-world-in-unity-part-ii-structural-generation) (Wilhem Bates, 23 February 2017; Developer of another game): the plan of Twin Flames in detail, room by room and exit by exit.
- `4` [No door key to pass level 9](https://steamcommunity.com/app/295870/discussions/0/558755530422583110/) (Steam forum, 12 May 2014; Observed, with Donnelly's answer, Developer): what the generator should guarantee, and how it may have looked to a player.
- `4` [PC Review: The Dungeoning](https://worthplaying.com/article/2014/8/15/reviews/93224-pc-review-the-dungeoning/) (Dustin Chadwell, Worthplaying, 15 August 2014; Analysis): the game from outside: keys, secrets, traders, ladders and wall jumps.
- `4` [Build notes](https://steamcommunity.com/app/295870/discussions/0/558755530145716707/) (Nick Donnelly, Steam forum, 2014 and 2015; Developer): what changed from version 1.0 to 1.05.

## How it works

All rows but the last describe the game as Donnelly told it in June 2015. The article doesn't say when steps 6 to 8 run. We put them where they make sense to us.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Draw rooms by hand.** A room is only walls and floors, without any looks. Special tiles at its edge are the doorways. The first rooms were typed as text. Then Donnelly wrote a bare editor, which also counts the rooms by the kinds of their exits | [Hand-made rooms with a contract for their exits](../../specific/dungeons/README.md#DUNG-2) | Developer | [2015](https://www.gamedeveloper.com/design/procedural-level-generation-in-the-dungeoning) |
| 2 | **Set a frame.** No room may cross it. The first area, a palace, has a small, wide frame. The dungeon areas have a much larger one, taller than wide. So each area has a shape of its own, and nothing else has to change | Bounds as a setting | Developer | [2015](https://www.gamedeveloper.com/design/procedural-level-generation-in-the-dungeoning) |
| 3 | **Place a first room**, drawn at random, in the centre. Its doorways go on a list, each with its size and side | A start in the middle | Developer | [2015](https://www.gamedeveloper.com/design/procedural-level-generation-in-the-dungeoning) |
| 4 | **Grow.** Take a doorway from the list at random. Take a room at random that has a doorway of the same size on the opposite side. If it would overlap a room or cross the frame, take another. If it fits, its other doorways go on the list. This goes on until the frame is roughly full | Growth from open doors, [one new try for the smallest part](../../specific/dungeons/README.md#DUNG-14) | Developer | [2015](https://www.gamedeveloper.com/design/procedural-level-generation-in-the-dungeoning) |
| 5 | **Mark the dead ends.** A room that is joined to only one other may become a hidden room. The player can't see it until they walk through the doorway. Hidden rooms are likelier to hold a chest with something useful | [A use for dead ends](../../specific/dungeons/README.md#DUNG-8) | Developer | [2015](https://www.gamedeveloper.com/design/procedural-level-generation-in-the-dungeoning) |
| 6 | **Dig tunnels.** Look for rooms that lie near each other but are far apart on foot, and try to break through the solid tiles between them | [A few extra links](../../specific/dungeons/README.md#DUNG-7) | Developer | [2015](https://www.gamedeveloper.com/design/procedural-level-generation-in-the-dungeoning) |
| 7 | **Hang ladders** where two rooms are joined one above the other, and in upright tunnels. A ladder begins at the upper room's lower exit and goes down until it meets something solid | A repair for every upright joint | Developer | [2015](https://www.gamedeveloper.com/design/procedural-level-generation-in-the-dungeoning) |
| 8 | **Choose entrance and exit.** Draw two rooms at random and find the way between them. Do this a few hundred times, and keep the longest way | [Distance on foot](../../specific/dungeons/README.md#DUNG-5), by trying | Developer | [2015](https://www.gamedeveloper.com/design/procedural-level-generation-in-the-dungeoning) |
| 9 | **Fill the rest.** Every tile outside a room becomes solid, so nobody can fall out of the map | A safe default | Developer | [2015](https://www.gamedeveloper.com/design/procedural-level-generation-in-the-dungeoning) |
| 10 | **Draw the tiles.** There are five looks, such as palace and dungeon, chosen by how far the player has come. Which picture a tile gets depends on its neighbours | [Tiles from their neighbours](../../specific/platformer-levels/README.md#PLAT-9) | Developer | [2015](https://www.gamedeveloper.com/design/procedural-level-generation-in-the-dungeoning) |
| 11 | **Decorate.** Each object has rules. A vase, for example, needs an empty tile with a solid one below. Similar things keep a distance | [Only places that can hold it](../../specific/dungeons/README.md#DUNG-54) | Developer | [2015](https://www.gamedeveloper.com/design/procedural-level-generation-in-the-dungeoning) |
| 12 | **Place enemies** in the same way. Bats and hanging slimes need a ceiling. The further the player has come, the more enemies there are, and the stronger | Placement rules, and strength by progress | Developer | [2015](https://www.gamedeveloper.com/design/procedural-level-generation-in-the-dungeoning) |
| 13 | **Hide a key.** At least one door key should lie in a chest on every level, and that chest isn't locked | A guaranteed item | Developer (forum, 2014) | [May 2014](https://steamcommunity.com/app/295870/discussions/0/558755530422583110/) |

**What happens to a doorway that finds no room?** The article doesn't say. By step 9 there is solid rock behind it. In [our model](#how-our-numbers-were-made) that is the fate of about a quarter of all doorways. In a dungeon it may pass for a niche (our remark).

### Why nobody gets stuck

"Top-down rogue likes don't have this problem", writes Donnelly: in a side view one can fall into a place and not get out. Spelunky answers with bombs and ropes. Donnelly didn't want that, and wanted a guarantee. The answer was to be "quite disciplined while creating the room templates". How far and how high one can jump was locked down early. If a player can jump up three tiles, for example, no step in any room may be higher ([2015](https://www.gamedeveloper.com/design/procedural-level-generation-in-the-dungeoning)). So the promise is made in each room, by hand, and ladders make it at the joints. The article mentions no test of the finished level.

The order matters. Three weeks before the article, version 1.05 had made the player run a little faster and jump a little higher ([Build notes](https://steamcommunity.com/app/295870/discussions/0/558755530145716707/)). For old rooms that is the harmless direction. A lower jump would have meant going through every room again (our remark).

### What went wrong on the way

- **Levels looked like a tree.** Early on one could see that everything had grown out of one room. The tunnels cured that, "after a lot of tweaking" ([2015](https://www.gamedeveloper.com/design/procedural-level-generation-in-the-dungeoning)).
- **Rooms are recognised.** There is "a finite number of room templates", and players begin to know them. Donnelly names this as a drawback, and also that a level tells no story, because no intention stands behind the place of a room ([2015](https://www.gamedeveloper.com/design/procedural-level-generation-in-the-dungeoning)). A buyer with 0.4 hours in the game wrote that "every room looks identical" ([Steam reviews](https://steamcommunity.com/app/295870/reviews/?browsefilter=toprated&p=1)).
- **Much was written into the program.** Next time Donnelly would write small editors for objects and enemies, look up all fitting places in one pass, and perhaps lay out doors and keys "in a sensible way" ([2015](https://www.gamedeveloper.com/design/procedural-level-generation-in-the-dungeoning)).

## A key that nobody finds

On 12 May 2014 a player wrote that they had cleared level 9 and found no key, and had quit. Donnelly answered that the generator "should guarantee that there is at least one door key in a chest on every level". Perhaps it lay "in a hidden room somewhere that was difficult to spot" ([Steam forum](https://steamcommunity.com/app/295870/discussions/0/558755530422583110/)). Nobody wrote again, so we don't know. But both can be right. The rules for step 5 and step 13 meet in the same rooms.

How often would that happen? We rebuilt the level as far as the article tells it. The player starts with two spare keys, as the reviewer reports ([Worthplaying](https://worthplaying.com/article/2014/8/15/reviews/93224-pc-review-the-dungeoning/)), and there are 16 levels, as a player counted ([Steam forum](https://steamcommunity.com/app/295870/discussions/0/364040961448579978/)). The rest is our guess: levels of about 17 rooms, two tunnels, half of the dead ends hidden, a chest twice as likely in a hidden room, and a player who finds every second hidden room. In the table one guess is changed at a time. A game *fails* if the player stands at an exit without a key. Dying isn't counted.

| What is changed | Levels whose key lies in a hidden room | Games that fail | Source |
| --- | --- | --- | --- |
| **Nothing** | 12% | **7%** | [our model](#how-our-numbers-were-made) |
| No tunnels | 20% | 21% | [our model](#how-our-numbers-were-made) |
| As many tunnels as fit | 8% | 2% | [our model](#how-our-numbers-were-made) |
| A quarter of the dead ends is hidden | 6% | 1% | [our model](#how-our-numbers-were-made) |
| All dead ends are hidden | 24% | 29% | [our model](#how-our-numbers-were-made) |
| Chests are no likelier in hidden rooms | 7% | 2% | [our model](#how-our-numbers-were-made) |
| Chests are four times as likely there | 21% | 22% | [our model](#how-our-numbers-were-made) |
| The player finds a quarter of the hidden rooms | 12% | 18% | [our model](#how-our-numbers-were-made) |
| The player finds three quarters | 12% | 1% | [our model](#how-our-numbers-were-made) |
| Half of the players find every hidden room, the others none | 12% | 16% | [our model](#how-our-numbers-were-made) |
| Smaller levels, about 12 rooms | 9% | 3% | [our model](#how-our-numbers-were-made) |
| Larger levels, about 37 rooms | 18% | 18% | [our model](#how-our-numbers-were-made) |
| 32 levels in place of 16 | 12% | 32% | [our model](#how-our-numbers-were-made) |

**One key in eight lies where not everybody looks.** Before we counted, we had put it at one in three. A third of the rooms are dead ends when a level has grown. But the tunnels open a third of these, and entrance and exit often take one or two of the rest. What counts is only how many rooms are hidden. Without tunnels, and with so few dead ends hidden that a level again has 1.2 hidden rooms, the result is nearly the same as with two tunnels: 13% of the keys, 8% of the games ([our model](#how-our-numbers-were-made)).

**The spare keys hide the fault.** The first two missed keys have no consequence. So of the games that fail, only 3 in 100 fail by level 5, and half of them at level 13 or later. Without spare keys 64% of all games would fail, and 43 in 100 of these by level 5 ([our model](#how-our-numbers-were-made)). A player who at last stands at a door has missed the key of that very level. But the first missed key lies eight levels back on average, and nobody had noticed it ([demo](../../demos/the-key-is-in-there.html)). And whoever made the game knows how hidden rooms look. If one finds them all, no game fails, so getting stuck is something that the maker never sees (our remark). It helps to write down where each key lay. That shows the fault within 23 levels in 95 of 100 cases ([demo](../../demos/the-key-is-in-there.html)). One post from level 9 fits this well, and proves nothing.

What helps?

| Repair | Games that fail, two tunnels | No tunnels | What it costs | Source |
| --- | --- | --- | --- | --- |
| As told | 7% | 21% | | [our model](#how-our-numbers-were-made) |
| Four spare keys in place of two | 0.2% | 1.6% | The fault is still there, and comes later | [our model](#how-our-numbers-were-made) |
| Two keys on every level | hardly any (under 0.05%) | hardly any | 15 or 16 keys are left over at the end, so doors might as well be open | [our model](#how-our-numbers-were-made) |
| At the exit, the player hears that something is still hidden, and then finds it 8 times in 10 | 1.7% | 5.4% | A text or a sound | [our model](#how-our-numbers-were-made) |
| The key's chest never stands in a hidden room | **0%** | **0%** | One condition. Hidden rooms keep all other chests | [our model](#how-our-numbers-were-made) |

The last line is so simple that it needs no model. Dead Cells came to it as well. In version 7.4 of April 2018 the notes say: "Main Scrolls can no longer spawn in secret areas" ([Dead Cells, update 7](https://deadcells.com/patchnotes/7)). These scrolls are the main reward there and raise the player's stats ([Dead Cells](../dead-cells/README.md#how-it-works)). Whether Donnelly changed the rule isn't told. Two days before the post, version 1.0 had "changed number of keys generated", and the notes don't say in which direction ([Build notes](https://steamcommunity.com/app/295870/discussions/0/558755530145716707/)).

The demo tells it with a penguin in a hotel, and asks how many testers it takes to find such a fault. With two spare keys it's 40 who play to the end, without spare keys 3.

<div class="demo" data-demo="the-key-is-in-there" data-step="7" data-steps="5-10" markdown>

[Interactive demo: The key is in there, somewhere, steps 5 to 10](../../demos/the-key-is-in-there.html#step=7&steps=5-10)

</div>

## As many doors on the left as on the right?

While drawing rooms, Donnelly's editor showed a running total. "If I have 20 rooms with a doorway on the left, I want a similar number with a doorway on the right to connect to the left ones" ([2015](https://www.gamedeveloper.com/design/procedural-level-generation-in-the-dungeoning)). That sounds as if variety hung on it. We tested it with 45 rooms, of which 12 open to both sides. In the others we turned doors from right to left, and left all else as it was.

| Rooms with a doorway on the left and on the right | Rooms on a level | Rooms that already stood on this level | Rooms left of the first one, and right of it | Source |
| --- | --- | --- | --- | --- |
| 24 and 24 | 17.2 | 23% | 7.7 and 7.6 | [our model](#how-our-numbers-were-made) |
| 28 and 20 | 17.0 | 23% | 8.8 and 6.3 | [our model](#how-our-numbers-were-made) |
| 32 and 16 | 16.8 | 24% | 10.0 and 4.9 | [our model](#how-our-numbers-were-made) |
| 34 and 14 | 16.6 | 25% | 10.4 and 4.3 | [our model](#how-our-numbers-were-made) |
| 24 and 24, and every room also as its mirror image | 17.1 | 23%, or 13% for somebody who doesn't notice mirror images | 7.6 and 7.6 | [our model](#how-our-numbers-were-made) |

**Variety hardly suffers. The level tips over.** With twice as many doors on the left, twice as many rooms lie left of the start as right of it, and more of the right side stays rock. We hadn't expected that. An open door on the left asks for a room with a door on the right. Such rooms are now rarer, but there are still enough of them, and most bring a new door on the left with them ([our model](#how-our-numbers-were-made)).

**It gets worse when no room opens to both sides.** We took those 12 rooms out, which leaves 33. With 12 doors on each side, 60 of 100 tries now stop before the eighth room, and in the levels that are kept 18% of the rooms are repeats. With 22 on the left and 2 on the right it's 86 of 100 tries and 27% ([our model](#how-our-numbers-were-made)). So the plain rooms that open to both sides carry the levels. [`DUNG-45`](../../specific/dungeons/README.md#DUNG-45) asks for such rooms too, for another reason.

**Mirror images settle the balance by themselves**, since every door on the left then has a twin on the right. But they are worth twice as many rooms only to people who don't notice. For them the share of repeats is the same as with 90 different rooms. For all others nothing is gained ([our model](#how-our-numbers-were-made)). Whether The Dungeoning mirrors its rooms isn't told.

What the right balance is depends on where the level shall go. In Twin Flames the main path "can take any direction except the left", because the player climbs a tower ([Bates, Part I](https://www.gamedeveloper.com/design/making-a-procedural-2d-world-in-unity-part-i)). There one would count otherwise (our conclusion).

## The longest of a few hundred ways

Donnelly suspects that there is "a less wasteful way" to find two rooms that lie far apart, and prefers to spend the time on "pretty particles" ([2015](https://www.gamedeveloper.com/design/procedural-level-generation-in-the-dungeoning)). Is something lost?

| Rooms on a level | The longest way is found with 30 pairs | with 100 | with 300 | Length after 300 pairs, against the longest | By two searches | Source |
| --- | --- | --- | --- | --- | --- | --- |
| 12 | 63% | 90% | 99% | 100% | 88% | [our model](#how-our-numbers-were-made) |
| 17 | 42% | 73% | 93% | 99% | 91% | [our model](#how-our-numbers-were-made) |
| 37 | 17% | 36% | 61% | 97% | 95% | [our model](#how-our-numbers-were-made) |
| 67 | 9% | 19% | 35% | 95% | 97% | [our model](#how-our-numbers-were-made) |

**Hardly anything.** On the largest levels 300 pairs miss the longest way in 65 of 100 cases, but what they find is only 5% shorter on average. Two other ways cost less work all the same:

- **Two searches.** Start in any room, go to the farthest one, and from there again to the farthest. In a tree that always gives the longest way. With tunnels it misses it now and then ([our model](#how-our-numbers-were-made)).
- **One search from every room.** It always finds the longest way. With 67 rooms that is 67 searches, where the pairs took 300 ([our model](#how-our-numbers-were-made)).

There is a side effect. The longest way tends to end in dead ends. On levels without tunnels both of its ends are dead ends in 94 of 100 cases, and with two tunnels in 57. After 300 drawn pairs it's 89 and 53 ([our model](#how-our-numbers-were-made)). These are the rooms that step 5 likes to hide. So a program with both rules must say which comes first, or the exit is hidden too. How the game does it isn't told.

The demo compares the game's way, a few hundred pairs drawn at random, with the two other ways above. Step 3 is the game's way, tried on cheeses in place of its levels, because the sources don't tell how many rooms those have. The other steps show known searches: why two of them are always right in a tree, how one more tunnel fools them, and what a longest way does to dead ends.

<div class="demo" data-demo="far-from-the-trumpet" data-step="3" data-steps="1-10" markdown>

[Interactive demo: far from the trumpet, steps 1 to 10](../../demos/far-from-the-trumpet.html#step=3&steps=1-10)

</div>

## Three ways to begin

The makers of two other platformers with rooms drawn by hand have also said what comes first.

| | What comes first | How rooms are chosen | What the makers didn't like | Source |
| --- | --- | --- | --- | --- |
| The Dungeoning (2014) | The rooms. The way through is looked up afterwards | Any room whose doorway fits the open one | Levels looked like trees | [Donnelly, 2015](https://www.gamedeveloper.com/design/procedural-level-generation-in-the-dungeoning) |
| Twin Flames (described in 2017, during development) | A plan: a main path with a start, a middle, a boss and an exit, and side paths. The treasure lies in the first half, so that one can still use it | For every planned room one from the pool with the same shape, size and number of exits | Not told. Large rooms may have exits only at some places, to keep the work small | Bates, [Part I](https://www.gamedeveloper.com/design/making-a-procedural-2d-world-in-unity-part-i), [Part II](https://www.gamedeveloper.com/programming/making-a-procedural-2d-world-in-unity-part-ii-structural-generation) |
| The Rogue Prince of Persia (early access, 2024) | A structure for each level, made by a level designer. In the Academy it's a large lift in the middle and two loops | Premade "chunks", assembled by the program along the structure | Some areas "feel the same in every run", and sometimes a level fails and is begun again while the loading picture is shown | [Dewagnier, May 2024](https://news.ubisoft.com/en-us/article/6dh5KsPZx7ZXhplDTxbPHX/the-rogue-prince-of-persia-out-now-on-early-access), [Evil Empire, December 2024](https://worthplaying.com/article/2024/12/17/news/144585-the-rogue-prince-of-persia-reveals-2025-early-access-development-roadmap/) |

As we read it, each beginning buys one thing and pays with another. Whoever starts with rooms needs no plan, and must look for the way and for loops afterwards. Whoever starts with a plan has rhythm and a safe way, and needs a room for every shape in it. [Dead Cells](../dead-cells/README.md) also begins with a plan, and [Rogue Legacy](../rogue-legacy/README.md) also grows from its doors.

## Versions

| Version | What changed for the levels | Source |
| --- | --- | --- |
| 0.68 (2 May 2014) | The number that players saw in the game on Steam in its first days | [Steam forum, May 2014](https://steamcommunity.com/app/295870/discussions/0/558754899400805785/) |
| 1.0 (10 May 2014) | Another number of keys | [Build notes](https://steamcommunity.com/app/295870/discussions/0/558755530145716707/) |
| 1.04 (29 June 2014) | "Level population tweaks". One can quit and go on later, from the last door | [Build notes](https://steamcommunity.com/app/295870/discussions/0/558755530145716707/) |
| 1.05 (8 June 2015) | Some new variations of rooms. A slightly faster run and higher jump. Falling blocks are easier to see | [Build notes](https://steamcommunity.com/app/295870/discussions/0/558755530145716707/) |

## Where the accounts differ

- **When did it come out?** Steam says 24 April 2014 ([Steam](https://store.steampowered.com/app/295870/The_Dungeoning/)). The review gives 2 May for Europe and 13 May for the United States ([Worthplaying](https://worthplaying.com/article/2014/8/15/reviews/93224-pc-review-the-dungeoning/)).
- **How many levels are there?** One player says 16 ([May 2016](https://steamcommunity.com/app/295870/discussions/0/364040961448579978/)). Another says that the number can vary ([January 2015](https://steamcommunity.com/app/295870/discussions/0/619568192888912115/)). Donnelly gives none in the texts that we read.
- **What does a hidden room look like?** In the article it's covered until one walks through its doorway ([2015](https://www.gamedeveloper.com/design/procedural-level-generation-in-the-dungeoning)). The reviewer speaks of walls that one can pass and of walls that one can break ([Worthplaying](https://worthplaying.com/article/2014/8/15/reviews/93224-pc-review-the-dungeoning/)).
- **Are the levels varied?** One buyer praises "good level design". Another, who finished the game in an hour and a half, misses variety in it ([Steam reviews](https://steamcommunity.com/app/295870/reviews/?browsefilter=toprated&p=1)).

## What the sources don't say

In what we could read we found no number of rooms in the library or on a level, no size of the map, no time that a level takes to make, no share of hidden rooms and no number of tunnels. The 20 rooms with a doorway on the left are an example, not a count ([2015](https://www.gamedeveloper.com/design/procedural-level-generation-in-the-dungeoning)). We don't know whether a level is ever thrown away, how often a room may come back, and where the traders stand. Donnelly's own site shows a check for visitors, so we didn't open it.

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Settle how far and how high one can jump, and draw every room to that measure. If the jump must change later, make it larger, not smaller (the second half is ours) | [`PLAT-3`](../../specific/platformer-levels/README.md#PLAT-3), [`PLAT-2`](../../specific/platformer-levels/README.md#PLAT-2) | [Donnelly, 2015](https://www.gamedeveloper.com/design/procedural-level-generation-in-the-dungeoning) |
| Give every doorway a side and a size, and join only equal ones. Then rooms can be drawn without knowing their neighbours | [`DUNG-2`](../../specific/dungeons/README.md#DUNG-2) | [Donnelly, 2015](https://www.gamedeveloper.com/design/procedural-level-generation-in-the-dungeoning) |
| What a player needs belongs where everybody can see it. Hidden places are for extras (our wording) | [`ITEM-6`](../../specific/items/README.md#ITEM-6), [`DUNG-55`](../../specific/dungeons/README.md#DUNG-55) | [Steam forum, 2014](https://steamcommunity.com/app/295870/discussions/0/558755530422583110/), [Dead Cells, update 7](https://deadcells.com/patchnotes/7) |
| If something is hidden, let the player know that much | [`DUNG-49`](../../specific/dungeons/README.md#DUNG-49) | [Steam forum, 2014](https://steamcommunity.com/app/295870/discussions/0/558755530422583110/) |
| Take the reserve away before you test a promise. Spare keys, lives or bombs hide the first misses. Or write down at each exit how much is left | [`TAX-89`](../../general/taxonomy.md#TAX-89) | [our model](#a-key-that-nobody-finds), after the [Steam forum, 2014](https://steamcommunity.com/app/295870/discussions/0/558755530422583110/) |
| A level that grows from one room looks like a tree. Join rooms that are near on the map and far on foot | [`DUNG-7`](../../specific/dungeons/README.md#DUNG-7) | [Donnelly, 2015](https://www.gamedeveloper.com/design/procedural-level-generation-in-the-dungeoning) |
| Count your rooms by the sides on which they open, and make enough that open on both. An uneven stock shows in the shape of the level sooner than in its variety | [`DUNG-45`](../../specific/dungeons/README.md#DUNG-45) | [Donnelly, 2015](https://www.gamedeveloper.com/design/procedural-level-generation-in-the-dungeoning), [our model](#as-many-doors-on-the-left-as-on-the-right) |
| Choose entrance and exit last, by the way between them. On a level with fewer rooms than you would try pairs, search once from every room | [`DUNG-5`](../../specific/dungeons/README.md#DUNG-5) | [Donnelly, 2015](https://www.gamedeveloper.com/design/procedural-level-generation-in-the-dungeoning), [our model](#the-longest-of-a-few-hundred-ways) |
| Give each area a frame of its own size and shape. It's one setting, and players feel it as character (as the maker intends it) | [Dungeons and levels](../../specific/dungeons/README.md): no rule yet | [Donnelly, 2015](https://www.gamedeveloper.com/design/procedural-level-generation-in-the-dungeoning) |

## How our numbers were made

**The map.** A grid of 9 × 6 cells. Small levels have 6 × 5 cells, large ones 14 × 10 and 20 × 14.

**Rooms.** A room is a rectangle, one or two cells wide and one or two high, each with the same chance. A side has one doorway or none, in the middle of one of its cells, drawn by lot. All doorways have one size. The library has 45 rooms: three for each of the 15 choices of sides that open. It is drawn anew for each of the libraries named under *Amount*.

**Growth.** The first room is drawn from the whole library and stands in the middle. If there is no exact middle, one of the two or four nearest places is drawn. Then a doorway is drawn from the list. All rooms with a doorway on the opposite side are tried in mixed order, and the first that fits inside the map and on empty cells is placed. If none fits, the doorway stays blind. If a new room's doorway meets an open one of a neighbour, the two are joined. The level is done when the list is empty. If it has fewer than eight rooms, it is thrown away and made again. That happens to 20 of 100. The article knows no such step.

**Tunnels.** Two rooms can be joined if a straight line runs from one to the other over at most one empty cell, and if they are at least four links apart. One such pair is drawn, then the distances are worked out again. The map has room for 3.4 tunnels on average. In the first model two are dug, or fewer if no pair is left.

**Entrance and exit.** 300 pairs of two different rooms are drawn, and the same pair may come again. The first pair with the longest way wins. Its first room is the entrance.

**Hidden rooms and keys.** After the tunnels, every room with one link that is neither entrance nor exit is hidden with the given chance. The key's chest stands in any room but the entrance. Each open room counts once in the draw, each hidden one twice. The player sees all open rooms, and finds each hidden room with the given chance. A key found on a level can be used at its exit. Each exit takes one key, the first one too. If hidden rooms are marked before the tunnels, and stay hidden, 21% of the keys lie there and 24% of the games fail. If the frame grows from 7 × 5 to 13 × 9 cells over the 16 levels, it's 14% and 10%.

**Repairs.** *Two keys*: two chests, drawn one after the other, perhaps in the same room. *Told at the exit*: only a player who has no key left looks again.

**Doors.** The 24 rooms with a doorway on exactly one of the two sides are shared out between left and right, evenly over rooms with and without doorways above and below. The 12 rooms that open to both sides and the 9 that open to neither stay as they are. A room counts as a repeat if the same one of the library already stands on this level, mirrored or not. *Left* and *right* compare the middle of a room with that of the first one. No tunnels are dug here. In a mirrored library each room is there twice, once turned round.

**The longest way.** It is counted in links between rooms, on levels with two tunnels, or with fewer if there is no place for two. *Two searches* start from a room drawn by lot.

**What each way may know.** Everything that the repairs use is known to the program when it places the chest, or at the exit. How often players find hidden rooms isn't. It has to be watched.

**Amount.** Keys: 400 libraries with 100 games each, for each row. Doors: 400 libraries with 200 levels. Ways: 200 libraries with 50 levels.

**Checks.** A second program in another language stores rooms as rectangles in place of cells and lists all rooms that fit. It works out the shares of hidden keys and failing games from exact chances for each level, in place of playing them, and the chance to hit the longest way from the number of longest ways. It repeats all rows of the first two tables but the one with two keys and the last, and all of the third and the fourth. Shares of keys and games lie within 1.5 percentage points of the first program's, all other shares within 2.
