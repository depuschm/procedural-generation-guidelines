# S.T.A.L.K.E.R.: people who live on when you turn away

S.T.A.L.K.E.R. is a series of shooters by GSC Game World, set in a contaminated zone around the power plant of Chornobyl. Armed scavengers, called stalkers, look for strange objects there, and so do bandits, soldiers and mutated animals. The first game, Shadow of Chernobyl, was due on 20 March 2007 ([Yavorsky, March 2007, page 1](https://www.gamesradar.com/stalker-part-two/)). Clear Sky followed in 2008 ([Steam, Clear Sky](https://store.steampowered.com/app/20510/)). Call of Pripyat has been on Steam since February 2010 ([Steam, Call of Pripyat](https://store.steampowered.com/app/41700/)), and S.T.A.L.K.E.R. 2: Heart of Chornobyl came out on 20 November 2024 ([Steam, S.T.A.L.K.E.R. 2](https://store.steampowered.com/app/1643320/)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

The makers call the life of these people and animals **A-Life**. Whoever is far from the player goes on walking, by simple rules, and becomes a full character when the player comes near. This page asks how that works, what became of it in the second game, and what a player gets from it. In short:

- **One person, two degrees of detail.** In the first game a character near the player has senses, plans and animations. Beyond about 150 metres it only walks along a coarse map towards its next task ([Iassenev, March 2008](https://www.gamedeveloper.com/game-platforms/interview-inside-the-ai-of-i-s-t-a-l-k-e-r-i-)).
- **The first plan was larger.** The makers planned characters who would solve the riddle of the Zone before the player could ([Iassenev, March 2008](https://www.gamedeveloper.com/game-platforms/interview-inside-the-ai-of-i-s-t-a-l-k-e-r-i-)).
- **The second game first made people up at the edge of sight.** Memory and computing time forced it, says the studio ([Levkovskyi, Edge, September 2025](https://pocketmags.com/edge-magazine/september-2025/articles/q-a)). Since June 2025 characters are no longer deleted behind the player ([1.5 showcase](https://www.stalker2.com/news/guns-and-looting-update-showcase)).
- **What the player gets is memory.** In [our model](#whom-does-one-meet-twice) it's enough to go on with the people who were seen, and to make up all others. That gives as many meetings with old acquaintances as a world in which everybody is simulated. But a careless version of it crowds the player's home.
- **The world forgets, too.** In [our model](#what-does-the-world-remember) an emptied camp is as full as ever after about an hour. An emptied region has nine tenths of its people back after two hours.

A note on evidence. The first game is known mostly from one long interview, which Dmitriy Iassenev, its AI programmer from 2002 on, gave to AIGameDev.com (Developer). We read the parts that Gamasutra reprinted in March 2008, and a Russian version that ixbt.games published in June 2008 with GSC's leave. For the second game there are the studio's patch notes and one interview with its director of AI, of which only the beginning is free to read (both Developer). An interview with Oleg Yavorsky at Eurogamer in 2008 also deals with A-Life. That site bars us, so it's missing here. Nothing on this page comes from the games' files, and we left out what players found in them. *Our model* is a small program of our own.

Related pages: [Rain World](../rain-world/README.md) has a board game in place of far rooms. [Project Zomboid](../project-zomboid/README.md) keeps its far zombies as numbers. [Watch Dogs: Legion](../watch-dogs-legion/README.md) fills in a passer-by when the player looks, and [Shadows of Doubt](../shadows-of-doubt/README.md) runs a whole small city.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | GSC Game World. Shadow of Chernobyl (2007), Clear Sky (Steam: 15 September 2008), Call of Pripyat (Steam: 11 February 2010), S.T.A.L.K.E.R. 2 (20 November 2024, version 2.1.5 of 21 December 2026) | [Yavorsky, March 2007, page 1](https://www.gamesradar.com/stalker-part-two/), [Steam, Clear Sky](https://store.steampowered.com/app/20510/), [Steam, Call of Pripyat](https://store.steampowered.com/app/41700/), [Steam, S.T.A.L.K.E.R. 2](https://store.steampowered.com/app/1643320/), [list of patches](https://www.stalker2.com/patch-notes) |
| Generates | What people and animals do and where they are, fights between them, and who holds a camp: [behaviour](../../specific/behaviour/README.md) and [ecosystems](../../specific/ecosystems-and-economies/README.md), the game systems layer of the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers) (our sorting) | [Iassenev, March 2008](https://www.gamedeveloper.com/game-platforms/interview-inside-the-ai-of-i-s-t-a-l-k-e-r-i-), [1.7 showcase](https://www.stalker2.com/news/expedition-update-showcase) |
| When | All the time during play. The land and the main story are made by people (our summary) | [Iassenev, June 2008](https://ixbt.games/articles/stalker-chistoe-nebo-intervyu-o-problemah-vyzhivaniya-iskustvennogo-intellekta-v-chernobylskoy-zone.html) |
| Seed | We found no source that names one | [Iassenev, June 2008](https://ixbt.games/articles/stalker-chistoe-nebo-intervyu-o-problemah-vyzhivaniya-iskustvennogo-intellekta-v-chernobylskoy-zone.html) |
| Approach | A simulation with two levels of detail ([technique](../../specific/ecosystems-and-economies/README.md#techniques)). The second game adds the "A-Life Director", which sets up fights near the player | [Iassenev, March 2008](https://www.gamedeveloper.com/game-platforms/interview-inside-the-ai-of-i-s-t-a-l-k-e-r-i-), [Levkovskyi, Edge, September 2025](https://pocketmags.com/edge-magazine/september-2025/articles/q-a) |

## Adopted references

- `7` [Interview on the survival of artificial intelligence in the Zone](https://ixbt.games/articles/stalker-chistoe-nebo-intervyu-o-problemah-vyzhivaniya-iskustvennogo-intellekta-v-chernobylskoy-zone.html) (Dmitriy Iassenev, by AIGameDev.com, on ixbt.games, June 2008, in Russian; Developer): the fullest account, with the graphs, the border, the far mind and the fence around the story. **Start here if you read Russian.**
- `6` [Interview: Inside the AI of S.T.A.L.K.E.R.](https://www.gamedeveloper.com/game-platforms/interview-inside-the-ai-of-i-s-t-a-l-k-e-r-i-) (Dmitriy Iassenev, by Alex J. Champandard and Mathew Kumar, Gamasutra, March 2008; Developer): highlights of the same interview in English. **Start here otherwise.**
- `5` [Q&A with Andrii Levkovskyi](https://pocketmags.com/edge-magazine/september-2025/articles/q-a) (Edge, September 2025; Developer): two frank answers on why the second game's system was made smaller; the rest is for subscribers.
- `5` [Guns & Looting Update Showcase](https://www.stalker2.com/news/guns-and-looting-update-showcase) (GSC Game World, June 2025; Developer): what changed when characters were no longer deleted. The page needs scripts.
- `5` [S.T.A.L.K.E.R., part two, page 2](https://www.gamesradar.com/stalker-part-two/2/) (Oleg Yavorsky, GamesRadar, March 2007; Developer): how a camp hands out its roles, and how the story opens to A-Life.
- `5` [Major Patch 1.1](https://store.steampowered.com/news/app/1643320/view/525329871842312365) (GSC Game World, December 2024; Developer): the first list of repairs.
- `4` [STALKER 2 devs explain why A-Life 2.0 is broken](https://www.windowscentral.com/gaming/stalker-2-devs-explain-why-a-life-is-broken-pledge-to-patch-it) (Brendan Lowry, Windows Central, December 2024): a report on an interview that Ievgen and Maria Grygorovych gave to IGN, whose site bars us.

## How it works

The table describes the first game, as its programmer told it a year after release. *Offline* is the word for the simple state and *online* for the full one.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **One entity for each character**, wherever it is. The designers wanted characters who move between levels and remember what they learned. Tricks could have imitated that. The team decided against them | Persistent characters | Developer | [Iassenev, June 2008](https://ixbt.games/articles/stalker-chistoe-nebo-intervyu-o-problemah-vyzhivaniya-iskustvennogo-intellekta-v-chernobylskoy-zone.html) |
| 2 | **Two states.** Offline, a character plays no animations or sounds, doesn't actively manage what it carries, and builds no smooth paths. "Thus, offline behavior can be considered the LoD (level of detail) of the online" | [Levels of detail](../../specific/ecosystems-and-economies/README.md#ECO-5) | Developer | [Iassenev, March 2008](https://www.gamedeveloper.com/game-platforms/interview-inside-the-ai-of-i-s-t-a-l-k-e-r-i-) |
| 3 | **A border around the player.** Everybody in another level is offline. In the player's own level only those within a set radius are online, "usually it is about 150 meters", or what a designer sets | Distance decides | Developer | [Iassenev, March 2008](https://www.gamedeveloper.com/game-platforms/interview-inside-the-ai-of-i-s-t-a-l-k-e-r-i-) |
| 4 | **Two radii, not one.** The radius for going offline is larger than the one for going online, so nobody flips to and fro at the border (the reason is our reading: Iassenev only speaks of the usual trick with inertia). How much larger isn't told | Hysteresis | Developer | [Iassenev, June 2008](https://ixbt.games/articles/stalker-chistoe-nebo-intervyu-o-problemah-vyzhivaniya-iskustvennogo-intellekta-v-chernobylskoy-zone.html) |
| 5 | **Two maps.** Each level has a detailed graph for walking. A coarser copy of it can be tied to the copies of other levels. All copies together are one graph of the whole world. Offline characters walk on it, and online ones plan long journeys with it | Coarse and fine graph | Developer | [Iassenev, June 2008](https://ixbt.games/articles/stalker-chistoe-nebo-intervyu-o-problemah-vyzhivaniya-iskustvennogo-intellekta-v-chernobylskoy-zone.html) |
| 6 | **Leaving the level.** Who walks to another level is moved there at the crossing point and goes offline. The crossing points of characters lie farther on than the player's, somewhere round the corner, so that nobody sees it | [Hide the change](../../general/simulation.md#SIM-12) | Developer | [Iassenev, June 2008](https://ixbt.games/articles/stalker-chistoe-nebo-intervyu-o-problemah-vyzhivaniya-iskustvennogo-intellekta-v-chernobylskoy-zone.html) |
| 7 | **The mind of a far character.** No task? Try to choose one. None to be had? Wander about. A task? Go there. It does nothing else, except that the place that has taken charge of it may send it on | A few rules | Developer | [Iassenev, June 2008](https://ixbt.games/articles/stalker-chistoe-nebo-intervyu-o-problemah-vyzhivaniya-iskustvennogo-intellekta-v-chernobylskoy-zone.html) |
| 8 | **Places give the tasks.** They are called smart terrains. A character picks a task from one, walks there and gets points. Then the place takes charge of it for a while and gives it a job that fits, such as sleeping. Yavorsky names others: to lead the camp, to guard it, to play the guitar. Bases and campfires come from this | Places that offer jobs | Developer | [Iassenev, March 2008](https://www.gamedeveloper.com/game-platforms/interview-inside-the-ai-of-i-s-t-a-l-k-e-r-i-), [Yavorsky, March 2007, page 2](https://www.gamesradar.com/stalker-part-two/2/) |
| 9 | **A camp fills its gaps.** If some of its people die, their jobs go to the others. If too many are missing, A-Life looks for "stalkers/monsters passing by to arrange a new camp, lair" | Refill from passers-by | Developer (a week before release) | [Yavorsky, March 2007, page 2](https://www.gamesradar.com/stalker-part-two/2/) |
| 10 | **A fence around the story.** Tasks of the story come first. Marked spaces keep its characters in and all others out. When the scene is over, the marks go, its people become ordinary, and the place joins the simulation | Reserved places | Developer | [Iassenev, June 2008](https://ixbt.games/articles/stalker-chistoe-nebo-intervyu-o-problemah-vyzhivaniya-iskustvennogo-intellekta-v-chernobylskoy-zone.html) |
| 11 | **Near the player, a full mind.** Sight, hearing and pain tell a character what is there. A planner then looks for a chain of actions towards a goal, out of about 70 kinds. Only the first action of the plan is used, and a new plan is made when a fact changes that the old one rests on. Monsters have state machines instead | [Planning](../fear/README.md) | Developer | [Iassenev, June 2008](https://ixbt.games/articles/stalker-chistoe-nebo-intervyu-o-problemah-vyzhivaniya-iskustvennogo-intellekta-v-chernobylskoy-zone.html) |
| 12 | **Jobs for the player.** Side quests follow from what happens in A-Life, and traders hand them out | Quests from a simulation | Developer (before release) | [Yavorsky, March 2007, page 2](https://www.gamesradar.com/stalker-part-two/2/), [GamesRadar, November 2006, page 2](https://www.gamesradar.com/bringing-the-zone-to-life/2/) |

**Why the fence was needed.** Without it any stranger could spoil a scene by drawing its people away. Forbidding them to react was no better: then a dog bit a story character who took no notice and died in full armour ([Iassenev, June 2008](https://ixbt.games/articles/stalker-chistoe-nebo-intervyu-o-problemah-vyzhivaniya-iskustvennogo-intellekta-v-chernobylskoy-zone.html)). So important people are kept safe by keeping others away. That any of them can't die is nowhere said in what we read.

**What the accounts don't agree on.** Before release Yavorsky said that stalkers "take rest, eat and sleep" ([March 2007, page 1](https://www.gamesradar.com/stalker-part-two/)). A year later Iassenev regretted that needs were never built. The places only hand out "sleeping" as one of their jobs, "which, of course, is not the same thing" ([March 2008](https://www.gamedeveloper.com/game-platforms/interview-inside-the-ai-of-i-s-t-a-l-k-e-r-i-)). Yavorsky also spoke of factions that fight for influence. In Iassenev's account a faction was no more than one smart terrain among a hundred, until Clear Sky ([June 2008](https://ixbt.games/articles/stalker-chistoe-nebo-intervyu-o-problemah-vyzhivaniya-iskustvennogo-intellekta-v-chernobylskoy-zone.html)).

## What was cut before the first release

| Early version or plan | What became of it | Source |
| --- | --- | --- |
| **Traders hand out quests.** They make them from a map of the dangers and from what outside buyers want. There is one kind: bring an artifact. A stalker takes it, searches, comes back, trades and takes the next | It worked: Iassenev followed one stalker through it. "Too bad this did not make it into the original game". Smart terrains took over (step 8) (Developer) | [Iassenev, March 2008](https://www.gamedeveloper.com/game-platforms/interview-inside-the-ai-of-i-s-t-a-l-k-e-r-i-) |
| **Fights far away by turns.** Each side makes a move, and a formula with "the random factor" decides. One may flee or die, or they don't notice each other. Friends trade | Told of the early versions. Whether the finished game settles far fights like this isn't said (Developer) | [Iassenev, March 2008](https://www.gamedeveloper.com/game-platforms/interview-inside-the-ai-of-i-s-t-a-l-k-e-r-i-) |
| **News.** A message is made if some character could see an event or its traces | Also told of the early versions (Developer) | [Iassenev, March 2008](https://www.gamedeveloper.com/game-platforms/interview-inside-the-ai-of-i-s-t-a-l-k-e-r-i-) |
| **Characters solve the mystery** before the player, if they gather enough information | "We also planned" it, says Iassenev, and not how far it got (Developer) | [Iassenev, March 2008](https://www.gamedeveloper.com/game-platforms/interview-inside-the-ai-of-i-s-t-a-l-k-e-r-i-) |
| **More kinds of quests, food and sleep** | Planned. Needs were replaced by jobs (Developer) | [Iassenev, March 2008](https://www.gamedeveloper.com/game-platforms/interview-inside-the-ai-of-i-s-t-a-l-k-e-r-i-) |
| **Ammunition runs out.** Two unarmed enemies race for a gun and then for its bullets | All characters got unlimited ammunition, so it no longer happens (Developer) | [Iassenev, March 2008](https://www.gamedeveloper.com/game-platforms/interview-inside-the-ai-of-i-s-t-a-l-k-e-r-i-) |

**Why?** Iassenev gives no single reason. Andrii Verpakhovskyi, a designer of the first game, gave one in 2025, as VideoGamer reports from an interview with Eurogamer. Iassenev was "thriving building AI agents that were smarter than an average human", and the others had to persuade Iassenev that "we should carve out some space for the player to have fun too". At that time, Verpakhovskyi says, the idea was a living world that "would be doing just fine without them" ([VideoGamer, March 2025](https://www.videogamer.com/news/original-stalker-a-life-so-advanced-that-players-were-constantly-outsmarted-by-ai/)).

## The second game: made up at the edge, then remembered

The second game has one land without loading screens, of more than 60 square kilometres ([GSC, questions and answers](https://www.stalker2.com/faq)). The studio's guide for beginners promised a far world that matters. Dogs and bandits may fight a kilometre away: "You may never know about it, but its outcome will affect what you encounter when you get there" ([GSC, beginner's guide](https://support.stalker2.com/en-US/kb/article/16/beginners-guide--faqs)).

The game that came out was different. Andrii Levkovskyi, director of AI, explained it ten months later. The old system was made for small, separate levels, and using it here "would have been impossible". The new one had to shrink the area around the player "in which A-Life 2.0 operates in its full simulation". People beyond it went into a "virtual" mode, "only spawning when the player approached". To manage what the player meets, a new part, the A-Life Director, drew up fights from nearby lairs and set the fighters down "at the edge of the player's visualisation range". Levkovskyi calls that "a directed approach, not the pure emergent simulation we ultimately strive for", and "a forced solution" ([Edge, September 2025](https://pocketmags.com/edge-magazine/september-2025/articles/q-a)).

Ievgen Grygorovych, head of the studio, had named the scarce thing in December 2024: "This system to work properly requires a much larger area for spawn NPCs, and it requires much more memory resources". There were also faults that had come in shortly before release ([Windows Central, December 2024](https://www.windowscentral.com/gaming/stalker-2-devs-explain-why-a-life-is-broken-pledge-to-patch-it)), such as people who appeared in the air and fell ([Inverse, December 2024](https://www.inverse.com/gaming/stalker-2-ai-a-life-2)).

| Version | What the notes say about people far away (Developer) | Source |
| --- | --- | --- |
| 1.1, 19 December 2024 | An "aggressive optimization issue" had kept characters from existing out of the player's range. Now they exist there and go on towards their goals, on a "global AI navigation map". They are seen from farther off, and no longer appear behind the player's back. Whoever walks the same way "may now have opportunities" to meet somebody again | [1.1 notes](https://store.steampowered.com/news/app/1643320/view/525329871842312365) |
| 1.2, 13 February 2025 | A-Life no longer puts corpses near the player, and soldiers no longer come without end at one village | [1.2 notes](https://www.stalker2.com/patch-notes?id=patch-1-2) |
| 1.3, 18 March 2025 | Encounters are "a bit more rare on average", and lairs take longer to refill. Repaired: people in full detail could die in a fight that was reckoned for far ones | [1.3 notes](https://www.stalker2.com/patch-notes?id=patch-1-3) |
| 1.4, 15 May 2025 | People no longer stop walking when they go offline, and far paths keep out of closed places | [1.4 notes](https://www.stalker2.com/patch-notes?id=patch-1-4) |
| **1.5, 25 June 2025** | "Instead of deleting characters after the player moves far away, we continuously simulate each character's life until they die." New ones appear far from the player, so that a cleared lair stays empty for a while. The Director sets up its fights "much further away" | [1.5 showcase](https://www.stalker2.com/news/guns-and-looting-update-showcase) |
| 1.7, 17 November 2025 | Factions and mutants can take places from each other and lose them, but not the hubs. Repaired once more: people behind the player's back | [1.7 showcase](https://www.stalker2.com/news/expedition-update-showcase), [1.7 notes](https://www.stalker2.com/patch-notes?id=update-1-7-patch-notes) |
| Sealed Truth, 14 April 2026 | Repaired: "overpopulation of strong mutant types in long campaigns" | [notes of April 2026](https://www.stalker2.com/patch-notes?id=sealed-truth-content-update) |
| 2.0, 20 August 2026 | More places to be, such as campfires and bus stops. Stalkers loot the dead also where nobody looks. The Zone "isn't one constant gunfight" | [2.0 notes](https://www.stalker2.com/patch-notes?id=update-2-0) |
| 2.1, 26 October 2026 | Players set how far away they see people. The studio advises the default. The range grows mainly for A-Life people. Those of the story are "different entities" | [2.1 showcase](https://www.stalker2.com/news/zone-lookout-update-showcase) |

**Three ways in seven months.** At first people were made up near the player and forgotten behind them. Then some lived on. Since 1.5 all do. The accounts of the beginning don't quite fit: Levkovskyi speaks of a virtual state, the notes to 1.1 of people who didn't exist at all when they were far. The notes give no numbers: not how many people there are, nor how far one sees, nor how often the far ones are moved.

### What players noticed

- **People out of nothing.** Issy van der Velde saw enemies "materialize out of thin air a few meters in front of me" and killed perhaps 30 in a base "that only started with a dozen or so" ([GamesRadar, November 2024](https://www.gamesradar.com/games/fps/stalker-2-sleuth-discovers-why-the-ai-feels-particularly-harsh-its-because-it-is-but-the-devs-say-theyre-already-working-to-fix-the-broken-monster-spawns/), Observed).
- **Nobody stays.** Brendan Lowry had "countless dynamic interactions" and still missed something: "an overall lack of permanence" ([Windows Central, December 2024](https://www.windowscentral.com/gaming/stalker-2-devs-explain-why-a-life-is-broken-pledge-to-patch-it), Observed).
- **One scene proves nothing.** In a review of the launch version a pack of dogs ran into a checkpoint and cleared it. A colleague at PC Gamer took that as proof that A-Life was there: "That, folks, is A-Life in action" ([PC Gamer, November 2024](https://www.pcgamer.com/games/fps/stalker-2-devs-reassure-players-yes-a-life-2-0-is-in-the-game-no-its-not-working-right-and-yes-fixes-are-on-the-way/), Observed). At that time the Director set up fights near the player. From one scene nobody can tell which it was (our remark).
- **What people miss from the first game** is somebody they know. A preview of 2006 promised "familiar faces in unusual places" ([GamesRadar, November 2006, page 2](https://www.gamesradar.com/bringing-the-zone-to-life/2/)). One player tells of saving a man, with a "low chance" to meet the same man hours later, still friendly, "Or you will meet his corpse" ([Steam forum, November 2024](https://steamcommunity.com/app/1643320/discussions/0/4626981579416142262/), Observed).
- **After 2.0** one can follow people "for hours", Lewis White reports. But the bubble seems to end "at around a five-minute sprint", and after loading a saved game a large fight may stand where nobody was ([FRVR, August 2026](https://frvr.com/blog/ive-played-stalker-2-heart-of-chornobyls-massive-2-0-update-and-its-a-transformative-experience-for-gscs-brilliant-open-world-shooter/), Observed, an early copy).

## How much of a far life does a player see?

GSC went from forgetting people to simulating everybody. The sources don't say what a player gets for each step, or whether something lies between. We built a toy for that. It isn't the game, and its numbers are ours: 8 by 8 kilometres, 100 places, straight roads between neighbours, and 100 squads on two hostile sides. A squad stays at a place for 20 minutes on average, picks a place within 3 kilometres and walks there. If it finds enemies, they fight in one case out of four, and one side dies. For each dead squad a new one appears far from the player. The player runs along the roads for 20 hours, twice as fast as the squads, and sees 150 metres. Three kinds of player take part. The **traveller** goes to places drawn by lot. The **homebody** returns home after every trip. The **explorer** always goes to the nearest place not yet visited.

The world can treat people out of sight in five ways:

- **Forget.** Make people up just before they come into sight, delete them behind the player ([1.5 showcase](https://www.stalker2.com/news/guns-and-looting-update-showcase), as it describes the time before).
- **List.** The same, but write down who was seen, and by lot when each will die. When somebody is needed, take now and then a name from the list who could have walked here since ([our model](#how-our-numbers-were-made)).
- **Keep.** Go on simulating those who were seen, and make up the rest ([our model](#how-our-numbers-were-made)).
- **Keep and count.** The same, but look how many known squads are near before new ones are made up ([our model](#how-our-numbers-were-made)).
- **All.** Simulate everybody, everywhere ([1.5 showcase](https://www.stalker2.com/news/guns-and-looting-update-showcase)).

*Forget*, *list* and *keep* know from a test run how many squads each place and road usually holds. That flatters them.

### Whom does one meet twice?

A meeting counts if the squad was out of sight for at least ten minutes. *Again* is the share of meetings with a squad that was met before.

| Way | Squads moved out of sight | Again: traveller | Again: explorer | Again: homebody | Homebody who remembers two hours | Homebody: squad-minutes in sight per hour | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **Forget** | 0 | 0 | 0 | 0 | 0 | 28 | [our model](#how-our-numbers-were-made) |
| **List** | 0 | 37% | 29% | 35% | 12% | 26 | [our model](#how-our-numbers-were-made) |
| **Keep** | 32 to 42 | 44% | 32% | 54% | 40% | 38 | [our model](#how-our-numbers-were-made) |
| **Keep and count** | 28 to 40 | 43% | 32% | 54% | 40% | 30 | [our model](#how-our-numbers-were-made) |
| **All** | 99 | 43% | 32% | 54% | 40% | 26 | [our model](#how-our-numbers-were-made) |

**Nearly all of the far life goes unseen.** Of all the time that squads live through, half a percent is in the player's sight. In 20 hours nearly 180 squads die. The player comes past 4 to 7% of these deaths within half an hour. Of the 130 squads that the traveller has met, 75 die ([our model](#how-our-numbers-were-made)). Without news or a trace they might as well not have happened ([`BHV-53`](../../specific/behaviour/README.md#BHV-53)).

**What counts is who was seen.** We had expected that *all* would win clearly. It doesn't. For meeting people again it's enough to go on with those whom the player knows. A list without any simulation comes near that for players who roam. It fails for people who were seen a short while ago, because it only asks who could be here, not who probably is. A homebody who remembers only two hours knows 12% of the squads that come, in place of 40%. So it depends on the player whether the cheap way is noticed ([our model](#how-our-numbers-were-made)).

**But *keep* crowds the player's home.** We hadn't expected that either. It makes up fewer strangers as more squads are known, but it does so everywhere alike, and the squads that a homebody knows are mostly around the home. So almost half as many people again are in sight there as in the full simulation. The cure is to count the known squads within two kilometres before adding strangers. Then about a tenth too many remain. In *all* new squads keep away from the player, which thins the home a little ([our model](#how-our-numbers-were-made)).

**How large may a world be, if one wants to meet people again?** Let a player have *m* meetings an hour, and let *d* people or squads be replaced in the whole world in that time. For somebody who roams, the share of old acquaintances climbs towards *m* / (*m* + *d*). In the toy that is 11.4 / (11.4 + 9.0), or 56%. Over the first 20 hours the average is 42% by the formula and 43% in the count. In none of our 32 variants do the two differ by more than 3 points ([table](#which-guesses-matter)). So it isn't the number of people that kills acquaintance, but how many the whole world replaces while the player meets one.

The demo asks the same of a hedgehog in a village of cats, with other rules and counts of its own. It comes to the same answer: if only the cats live on that the hedgehog has met, 36 of 100 meetings are with old friends, just as if all lived on.

<div class="demo" data-demo="the-bakers-cat-again" data-step="4" data-steps="1-7" markdown>

[Interactive demo: the baker's cat again, steps 1 to 7](../../demos/the-bakers-cat-again.html#step=4&steps=1-7)

</div>

### What does the world remember?

Two tests with a player who acts. In the first a squad leaves a place, and some minutes later the player goes after it, to the end of that road. In the second the player empties a place, goes away and comes back. With a *note* the program writes down when a place was emptied, and lets the usual number of people grow back over 20 minutes.

| | Forget | Forget, with a note | List | Keep and count | All | Source |
| --- | --- | --- | --- | --- | --- | --- |
| Trail: found after 5 minutes | 0 | as *forget* | under 1% | 84% | 85% | [our model](#how-our-numbers-were-made) |
| Trail: found after 10 minutes | 0 | as *forget* | 1% | 34% | 34% | [our model](#how-our-numbers-were-made) |
| Trail: found after 20 minutes | 0 | as *forget* | 1% | 24% | 24% | [our model](#how-our-numbers-were-made) |
| Emptied place: somebody there after 10 minutes | 38% | 18% | 38% | 35% | 19% | [our model](#how-our-numbers-were-made) |
| Emptied place: somebody there after 20 minutes | 38% | 28% | 39% | 37% | 26% | [our model](#how-our-numbers-were-made) |
| Emptied place: somebody there after 40 minutes | 37% | 33% | 37% | 39% | 34% | [our model](#how-our-numbers-were-made) |
| Emptied place: somebody there after 80 minutes | 38% | 38% | 36% | 39% | 37% | [our model](#how-our-numbers-were-made) |

**A trail needs a simulation, but a small one.** Forgetting loses everybody who has got beyond the border, here after 4 minutes. In the full simulation the trail also goes cold, because people walk on: after ten minutes the player finds one squad in three. This is what the notes of version 1.1 promise to those who walk "in the same direction" ([1.1 notes](https://store.steampowered.com/news/app/1643320/view/525329871842312365)).

**An emptied place needs only a note.** Usually somebody is there in 38 or 39 of 100 cases. Without a note that is so again after ten minutes. Keeping the known squads doesn't help, because those who come back are strangers. With the note the made-up world does what the full one does ([our model](#how-our-numbers-were-made)).

**Even the full world doesn't remember for long.** In it we let everybody within 1.5 kilometres of the centre die at once, and had the new squads appear only outside. After half an hour 55% of the usual number are back, after an hour 80%, after two hours 93%. Even if none of the dead is replaced, it's 69% after an hour: people simply walk in from next door. So it depends on how far they go for a job. If they only go to the next place, 58% are back after two hours, and if they go anywhere, all are back after one ([our model](#how-our-numbers-were-made)). If the player's deeds are to last, something must hold the place, as factions do since version 1.7 ([1.7 showcase](https://www.stalker2.com/news/expedition-update-showcase), our conclusion).

In the demo a falling bucket empties a village square. After ten minutes a village that forgets has 93% of its usual cats there again, one with a note 58%, and one where all live on 50%.

<div class="demo" data-demo="the-bakers-cat-again" data-step="8" data-steps="8-10" markdown>

[Interactive demo: the baker's cat again, steps 8 to 10](../../demos/the-bakers-cat-again.html#step=8&steps=8-10)

</div>

### What does refilling do to the balance?

The number of squads stays the same in all rows. What differs is who replaces the dead.

| Who is refilled | After 20 hours | After 100 hours | Source |
| --- | --- | --- | --- |
| One of the same side as the dead | 50 : 50 | 50 : 50 | [our model](#how-our-numbers-were-made) |
| Side by even lot | larger side 57% on average | larger side 68%, and at least three quarters in 27 of 100 worlds | [our model](#how-our-numbers-were-made) |
| Strong or weak by even lot, and the strong win 80% of their fights against the weak | 62% strong | 64% strong | [our model](#how-our-numbers-were-made) |
| The same, but the strong always win | 68% strong | 70% strong | [our model](#how-our-numbers-were-made) |

**Even chances don't keep a balance between two sides that only die in fights with each other.** Each fight costs both sides the same, however large they are. If each new squad joins a side by lot, the sides then drift apart, because nothing pulls them back. After 100 hours one side has at least three quarters of the squads in 27 of 100 worlds. And the more one side has, the fewer fights there are. **Strong kinds pile up**, but not without end: if the strong win 80% of their fights against the weak, their share climbs from 50% to 64%. That end comes only because strong squads fight each other, too. GSC repaired an "overpopulation of strong mutant types in long campaigns" in April 2026 and didn't say what caused it ([notes of April 2026](https://www.stalker2.com/patch-notes?id=sealed-truth-content-update)). This is one way in which it can come about, no more. In the toy the strong pile up within 20 hours, while the drift of the sides takes 100, and GSC speaks of more than 100 hours for a game ([GSC, questions and answers](https://www.stalker2.com/faq)). A short test misses it.

Our first version gave the lot alone the blame for the drift, and that was too simple. With a third hostile side the largest one is in more fights than any other and loses more, and no world in 400 tips, even after 200 hours. The same happens if squads also die of other causes. With 2.5 such deaths an hour beside the fights, 2 of 100 worlds tip in place of 27. And if the strong fight only the weak, the weak are gone after about 50 hours. The next demo shows why, in a rock pool with a fixed number of places ([demo](../../demos/heads-a-crab-tails-a-shrimp.html#step=3)).

<div class="demo" data-demo="heads-a-crab-tails-a-shrimp" data-step="3" data-steps="1-6" markdown>

[Interactive demo: Heads a crab, tails a shrimp, steps 1 to 6](../../demos/heads-a-crab-tails-a-shrimp.html#step=3&steps=1-6)

</div>

### Which guesses matter?

One setting is changed at a time. The first number is for *all*, the one in brackets for *keep and count*. *Crowd* says how many times as many people *keep* brings into the homebody's sight as *all*.

| What is changed | Traveller: again | By the formula | Homebody: again | Homebody, list | Crowd | Source |
| --- | --- | --- | --- | --- | --- | --- |
| **Nothing** | 43% (43%) | 42% | 54% (54%) | 35% | 1.5 | [our model](#how-our-numbers-were-made) |
| A game of 5 hours | 21% (22%) | 20% | 42% (40%) | 14% | 1.4 | [our model](#how-our-numbers-were-made) |
| A game of 100 hours | 53% (54%) | 53% | 61% (61%) | 47% | 1.4 | [our model](#how-our-numbers-were-made) |
| 50 squads | 51% (50%) | 50% | 60% (58%) | 44% | 1.3 | [our model](#how-our-numbers-were-made) |
| 400 squads | 23% (23%) | 21% | 39% (39%) | 16% | 1.5 | [our model](#how-our-numbers-were-made) |
| They fight in 1 case of 20 | 56% (56%) | 56% | 62% (63%) | 49% | 1.4 | [our model](#how-our-numbers-were-made) |
| Squads only go to the next place | 34% (35%) | 32% | 62% (62%) | 28% | 2.2 | [our model](#how-our-numbers-were-made) |
| Squads go anywhere | 54% (53%) | 54% | 50% (52%) | 47% | 1.3 | [our model](#how-our-numbers-were-made) |
| They stay an hour | 48% (49%) | 46% | 66% (65%) | 38% | 1.9 | [our model](#how-our-numbers-were-made) |
| The player walks as slowly as they do | 30% (29%) | 29% | 43% (45%) | 26% | 1.3 | [our model](#how-our-numbers-were-made) |
| The player is twice as fast | 55% (56%) | 56% | 61% (60%) | 47% | 1.5 | [our model](#how-our-numbers-were-made) |
| The player sees 300 metres (border at 450 and 540) | 46% (46%) | 46% | 54% (56%) | 38% | 1.5 | [our model](#how-our-numbers-were-made) |

**Three things decide whom one meets again**: how fast the player gets about, how many people the whole world loses in an hour, and how long the game is. With 400 squads on the same land 133 die in an hour in place of 9, and acquaintances become rare. *Keep and count* stays within 3 points of *all* in every variant, also in those that aren't shown. With 400 squads it moves up to 80 of them out of sight in place of 399. *Crowd* is rough, to about 0.2, and was above 1 in every variant ([our model](#how-our-numbers-were-made)).

**What the toy can't show.** Its people have no faces, and a player may not know a squad again. Nobody meets on the road. There is no story, no Director and no faction that wants to hold a place. A player who empties places all the time wasn't tried. And nothing here says what a squad costs to compute, only how many are moved.

## What changed from game to game

The first game is described [above](#how-it-works), and so is [the second](#the-second-game-made-up-at-the-edge-then-remembered). Of the two between them little is said.

| Game | What is said about A-Life | Source |
| --- | --- | --- |
| Clear Sky, 2008 | A faction is an entity of its own, with its own tasks. It fights others, and a player who helps sees the result at once (Developer, before release) | [Iassenev, June 2008](https://ixbt.games/articles/stalker-chistoe-nebo-intervyu-o-problemah-vyzhivaniya-iskustvennogo-intellekta-v-chernobylskoy-zone.html) |
| Call of Pripyat, 2010 on Steam | "A reworked A-Life life simulation system based on the best solutions of the previous parts". We found nothing on how it was reworked (Developer, advertising) | [Steam, Call of Pripyat](https://store.steampowered.com/app/41700/) |

## What the sources don't say

- **How often the far world is moved, and in what portions.** Iassenev says it only of the parts of a near character that steer its body: several times a second ([June 2008](https://ixbt.games/articles/stalker-chistoe-nebo-intervyu-o-problemah-vyzhivaniya-iskustvennogo-intellekta-v-chernobylskoy-zone.html)).
- **How far fights end** in any finished game, and with what odds. That they do end in the second game follows from a fault: people in full detail "could die due to offline combat" ([1.3 notes](https://www.stalker2.com/patch-notes?id=patch-1-3)).
- **How many characters there are.** In 2006 a journalist wrote of "hundreds" ([GamesRadar, November 2006](https://www.gamesradar.com/bringing-the-zone-to-life/)).
- **How the first game refilled its Zone** beyond step 9, and whether anybody important could be lost ([Yavorsky, March 2007, page 2](https://www.gamesradar.com/stalker-part-two/2/)).
- **What version 1.5 costs** in memory ([1.5 notes](https://www.stalker2.com/patch-notes?id=patch-1-5)).

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Keep everybody whom the player has met, and make up the rest. That gives the meetings that people miss, at the price of those few | [`CHAR-4`](../../specific/characters/README.md#CHAR-4), [`SIM-8`](../../general/simulation.md#SIM-8), [`ECO-5`](../../specific/ecosystems-and-economies/README.md#ECO-5) | [1.5 showcase](https://www.stalker2.com/news/guns-and-looting-update-showcase), [our model](#whom-does-one-meet-twice) |
| If you mix kept and made-up people, count who is near before you add strangers | Close to it: [`ECO-3`](../../specific/ecosystems-and-economies/README.md#ECO-3), a target for each population | [Our model](#whom-does-one-meet-twice) |
| Let nobody appear or vanish where the player looks. Put new people far away, and write down which places were emptied | [`DUNG-21`](../../specific/dungeons/README.md#DUNG-21), [`SIM-12`](../../general/simulation.md#SIM-12), [`SIM-17`](../../general/simulation.md#SIM-17) | [1.5 showcase](https://www.stalker2.com/news/guns-and-looting-update-showcase), [our model](#what-does-the-world-remember) |
| Tell the player what happened far away, or leave a trace. Else it costs time and nobody knows | [`BHV-53`](../../specific/behaviour/README.md#BHV-53), [`ECO-6`](../../specific/ecosystems-and-economies/README.md#ECO-6) | [Iassenev, March 2008](https://www.gamedeveloper.com/game-platforms/interview-inside-the-ai-of-i-s-t-a-l-k-e-r-i-), [our model](#whom-does-one-meet-twice) |
| Give the story places of its own while it needs them, and hand them back to the simulation afterwards | Close to it: [`TAX-1`](../../general/taxonomy.md#TAX-1), what is necessary must always work | [Iassenev, June 2008](https://ixbt.games/articles/stalker-chistoe-nebo-intervyu-o-problemah-vyzhivaniya-iskustvennogo-intellekta-v-chernobylskoy-zone.html) |
| Run the world for as long as people will play, not for an evening. Balances drift slowly | [`ECO-3`](../../specific/ecosystems-and-economies/README.md#ECO-3). Close to it: [`SIM-11`](../../general/simulation.md#SIM-11), tests over many seeds | [Notes of April 2026](https://www.stalker2.com/patch-notes?id=sealed-truth-content-update), [our model](#what-does-refilling-do-to-the-balance) |
| Before you announce a living world, measure what it needs on the weakest machine | [`TAX-3`](../../general/taxonomy.md#TAX-3) | [Levkovskyi, Edge, September 2025](https://pocketmags.com/edge-magazine/september-2025/articles/q-a) |

## How our numbers were made

**The land.** A square of 8 by 8 kilometres. 100 places are drawn by lot, one after another, each at least 500 metres from all earlier ones. Two places are joined by a straight road if no third one lies in the circle that has this road as its diameter. Everybody takes the shortest way by length.

**The squads.** There are 100, half on each side. A squad stays at a place for a time drawn from an exponential distribution with a mean of 20 minutes. Then it picks one of the places whose shortest way is at most 3 kilometres long, all with the same chance, or the nearest place if there is none. It walks there at 1.5 metres a second. It doesn't stop at places on the way, and on the road nobody meets anybody. On arrival it goes through the enemies who are staying there, one by one. With each a fight breaks out in one case out of four. One of the two dies, with even chances, and a dead squad fights no more. A dead squad is replaced at once by a new one of the same side with a new number. It begins a stay at a place drawn by lot among those more than 1 kilometre from the player. This world runs for 20 hours before the player comes. On average 9 squads die in an hour, so one lives for 11 hours.

**The player** runs on the same roads at 3 metres a second and waits 5 minutes at the start and at each goal. The traveller's goal is any other place, by lot. The homebody has a home, drawn by lot, goes from there to one of the places within 3 kilometres, by lot, and back. The explorer takes the place with the shortest way that hasn't been a goal yet, and starts again when all are done.

**What is near.** Roads are cut into equal pieces of at most 50 metres. A place, or the middle of a piece, becomes near at less than 300 metres from the player and far again at more than 360. In *all* this border plays no part except for the count of far squads.

**Made-up people.** A test run of 420 hours without a player, on the same land, gives four things: how many squads each place holds on average, how many enter each road in each direction, where these were going, and how many die in an hour. The first 20 hours aren't counted. When a place or a piece becomes near, a number of squads is drawn for it from a Poisson distribution with the average as its mean. At a place they begin a stay. On a piece they stand anywhere, with a goal drawn from those of the test run. Where near and far meet, new squads walk in at the rate of the test run. Their side is drawn by lot, and near the player they fight by the rules above. Squads that get to a far piece or place are deleted, except those who are kept or put on the list.

**List.** When a known squad gets to a far piece, the list takes down its number, its side, the place where it stood or to which it was walking, the time of its arrival there, and the time of its death, drawn from an exponential distribution with the average life of the test run. The dead are struck off. When a squad is needed at a spot, the candidates are all on the list who could have walked there since. The chance that one of them comes is their number divided by 100, and who it is falls by even lot. Who comes is struck off, and written down again on leaving. **Keep.** A squad that has been in sight once goes on by the rules of the full world. While it's far it doesn't fight but dies by lot, at the rate of the test run. Each new squad that would be made up is only made with the chance (100 − *known squads alive*) / 100. **Keep and count.** This chance is 1 − *known squads within 2 kilometres of the spot* / *usual number there*, and not below 0. So these ways use only what a program has at that moment: the test run, the player's place, and who has been in sight.

**What is counted.** A squad is in sight within 150 metres, as the crow flies; nothing blocks the view. A meeting is new if the squad wasn't in sight for more than 10 minutes. A player who remembers two hours knows a squad again only if it was last seen at most two hours before. A death is found if the player is within 150 metres of the spot when it happens or in the next 30 minutes. The first table rests on 100 lands with one game each for every kind of player and every way; shares can be off by one or two points.

**The tests.** For the trail the player stands at a place drawn by lot and waits for the first squad that leaves or passes through. After the given time the player runs to the other end of that road. The squad is found if it comes into sight on the way or on arrival. For the emptied place, all who stand at a place drawn by lot, or arrive there in 5 minutes, die. The player goes to a neighbouring place and comes back, and the look is taken at 150 metres from the place, at the given time after leaving. With a note, the mean for that place is multiplied by 1 − exp(−*time since* / 20 minutes). Each share rests on 4,000 trials, 40 in each of 100 lands. For the emptied region we took 100 lands with five tries each, and 30 lands for other journeys; the usual number is the average over three hours before. For the balance the sides start even, and so do strong and weak, in 100 lands.

**The formula.** The share *k* of known squads grows by *m* (1 − *k*) / *N* and shrinks by *d* *k* / *N* in an hour, with *N* squads in the world. So it climbs to *m* / (*m* + *d*), and it has done most of the way after *N* / (*m* + *d*) hours, here 5. That takes for granted that everybody is equally likely to be met, which isn't true for the homebody.

**Checks.** A second program, written anew in another language, goes from event to event and works out the times of closest approach exactly, where the first takes steps of 5 seconds. In 100 lands its shares differ from the first table by 1.2 points at most, and the tests agree to within 2 points. It finds one side with three quarters in 35 of 100 worlds in place of 27, but in 40 lands only. A third program, which takes its strangers from a second world that lives on beside the first, gives the first table again to within 2 points for *keep*, *keep and count* and *all*, and three quarters in 26 of 100. It also showed where the crowd comes from. If each stranger who becomes known is taken out of the second world, the homebody sees 29 squad-minutes an hour with *keep*, not 38. For strong and weak squads the end can be worked out with a pencil: 64% if the strong win 80% of the time, and 71% if they always win. Steps of 2 seconds and pieces of 25 metres change the shares by less than 2 points.

**Four errors of ours.** At first every new squad joined a side by lot. The sides drifted apart, the fights died out, and squads seemed to live twice as long. That led us to the table on balance. The first list never struck a name off, only made it less likely, and in long games it beat the full simulation. The second program at first forgot squads that stood still while they were seen, and later killed everybody who arrived anywhere before the player came.

