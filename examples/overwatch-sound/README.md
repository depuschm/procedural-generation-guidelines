# Overwatch: a mix that asks who is most dangerous

Overwatch is a team shooter by Blizzard, first released on 24 May 2016. Two teams of six fight over a place or escort a vehicle. Each player picks a hero, one of 21 at the time, with weapons, footsteps and a voice of their own, and may take another one during the match ([GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 5](https://www.youtube.com/watch?v=7x1qpTzsDuQ)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

Twelve people shoot, run and shout at once. Early on, the game director Jeff Kaplan asked for a game that one could practically play with the monitor turned off ([GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA)). More sound doesn't help with that. The right sound does. So this page asks: how does the game decide, in every moment and for each of the twelve, what should be heard?

The answer in short, for the game of 2016:

- **It ranks people, not sounds.** Every enemy gets points for how dangerous they are to this player right now. The list is sorted. One enemy gets the most room, two come next, and nobody else gets a boost ([GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 3](https://www.youtube.com/watch?v=2M5cWHswQsM)).
- **It asks for the way round.** The game measures how far one would have to go round the walls to get to a sound, and muffles the sound by the detour ([GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 4](https://www.youtube.com/watch?v=F2N8bbzhHd8)).
- **It tells each player something else.** The server chooses what a hero says, and sets who may hear it. An enemy, a friend and the hero's own player can get different lines for the same moment ([GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 2](https://www.youtube.com/watch?v=m9lHI3hD3fQ)).

**Is this generation?** Only in part. People recorded the sounds and wrote the lines, and no source found speaks of a seed. What the game makes itself is the mix: the loudness, the colour and the echo of each sound, for one pair of ears, all the time. The section [Made, chosen or mixed?](#made-chosen-or-mixed) takes this apart. The page is here because every generator that runs during play has the same problem: it must decide from the state of the game what this player needs next. Three things can be learned from this one. The makers tried the usual way and can say why it failed. They gave their numbers. And where sound designers usually add variety, they took some away on purpose.

A note on evidence. Nearly everything about 2016 comes from the same two people, the audio director Scott Lawlor and the engineer Tomas Neumann: a talk at the Game Developers Conference (GDC) in March 2016, when the game was in beta, and one in Montreal in June, a month after the release, published in seven parts. This page read both in machine-made captions, and it didn't see the pictures with the curves. The numbers are what the two say aloud, often with a "maybe". They also say that they keep changing them. Later facts come from Blizzard's patch notes, from posts and interviews (Developer, Official data), and from players in Blizzard's forum (Observed). Here "Overwatch" means the game of 2016 and its updates until 2022, and "Overwatch 2" the version that followed in October 2022. Since early 2026 the 2 is gone from its name ([Patch notes, February 2026](https://overwatch.blizzard.com/en-us/news/patch-notes/live/2026/02/), [PC Gamer, 2026](https://www.pcgamer.com/games/fps/i-am-obsessed-with-these-deep-dives-into-how-overwatch-cultivates-its-incredible-sound-design-for-each-hero/)). No source found gives the numbers of today.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Blizzard, 24 May 2016. Overwatch 2 followed on 4 October 2022. In 2016 the sound team had six sound designers, besides people for music, code, production and testing (Developer, Official data) | [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 1](https://www.youtube.com/watch?v=fGDOgn2WXLs), [Patch notes, October 2022](https://overwatch.blizzard.com/en-us/news/patch-notes/live/2022/10/) |
| Generates | The mix for each player: loudness, filters, pitch and echo of recorded sounds, and which voice line plays for whom ([sound and music](../../specific/sound-and-music/README.md), [dialogue and text](../../specific/dialogue-and-text/README.md); game bits in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers), this page's sorting) | [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 2](https://www.youtube.com/watch?v=m9lHI3hD3fQ) |
| When | During play. The echo sends out one test ray per frame. How often the list of enemies is sorted isn't said (Developer) | [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA) |
| Seed | No source found mentions one. Some variation is random, for example that of one hero's skates (Developer) | [Montreal, part 5](https://www.youtube.com/watch?v=7x1qpTzsDuQ) |
| Approach | Online ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes)): recordings, mixed and chosen by rules from the state of the game (Developer) | [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 3](https://www.youtube.com/watch?v=2M5cWHswQsM) |
| Tools | Wwise, a ready-made sound engine for games, with an echo effect of the team's own, and the game's own system for voices (Developer) | [Montreal, part 2](https://www.youtube.com/watch?v=m9lHI3hD3fQ), [Montreal, part 7](https://www.youtube.com/watch?v=-XZO9PgHmFA) |
| Size in 2016 | About 5,400 sounds made of about 14,000 files on each platform, and about 9,400 files of speech in each language (Developer) | [Montreal, part 1](https://www.youtube.com/watch?v=fGDOgn2WXLs), [Montreal, part 2](https://www.youtube.com/watch?v=m9lHI3hD3fQ) |

## Adopted references

- `8` [Overwatch: The Elusive Goal: Play by Sound](https://www.youtube.com/watch?v=zF_jcrTCMsA) (Scott Lawlor and Tomas Neumann, GDC, March 2016, on the GDC's YouTube channel; Developer talk, 61 minutes): all of it in one hour: the ranking, the way round walls, the echo, the heroes' voices, and questions about the cost. The [session page](https://gdcvault.com/play/1023010/Overwatch-The-Elusive-Goal-Play) has the abstract. **Start here.**
- `7` [Wwise Tour 2016, part 3: A Clear Mix](https://www.youtube.com/watch?v=2M5cWHswQsM) (Lawlor and Neumann, Montreal, 20 June 2016, on Audiokinetic's YouTube channel; Developer talk, 16 minutes): the points, the places in the ranking and the numbers for gunfire and footsteps, read out from the tool.
- `7` [Wwise Tour 2016, part 4: Pinpoint Accuracy](https://www.youtube.com/watch?v=F2N8bbzhHd8) (same talk, 19 minutes; Developer): the way round walls, what went wrong with carpets, the echo and sound from above.
- `7` [Wwise Tour 2016, part 2: Informative Hero VO](https://www.youtube.com/watch?v=m9lHI3hD3fQ) (same talk, 15 minutes; Developer): how lines are written, imported, chosen and sent. "VO" is short for voice-over.
- `6` [Wwise Tour 2016, part 5: Gameplay Information](https://www.youtube.com/watch?v=7x1qpTzsDuQ) (same talk, 15 minutes; Developer): sounds that follow numbers of the game.
- `6` [Wwise Tour 2016, part 1: Audio in Overwatch](https://www.youtube.com/watch?v=fGDOgn2WXLs) (same talk, 26 minutes; Developer): how the project is ordered, and its size.
- `5` [Wwise Tour 2016, part 6: Pavlovian Response](https://www.youtube.com/watch?v=ojlqmkoLvHg) (same talk, 4 minutes; Developer): why some sounds have no variations.
- `5` [Wwise Tour 2016, part 7: Extending Wwise Tech](https://www.youtube.com/watch?v=-XZO9PgHmFA) (same talk, 12 minutes; Developer): changes to the tool, what the team still struggled with, and a match played twice, with and without its systems.
- `5` [How Overwatch uses sound to pinpoint threats you can't see](https://www.pcgamer.com/how-overwatch-uses-sound-to-pinpoint-threats-you-cant-see/) (Steven Messner, PC Gamer, 21 March 2016; Developer talk, as reported): a short report of the GDC talk.
- `5` [There is a problem with sounds in Overwatch and it needs to be looked at](https://us.forums.blizzard.com/en/overwatch/t/there-is-a-problem-with-sounds-in-overwatch-and-it-needs-to-be-looked-at/450500) (Overwatch Forums, January to August 2020; Observed, with an answer by Lawlor, Developer): a player's test that led to a fault in the system for walls.
- `5` [Overwatch 2 PvP Beta Patch Notes, April 2022](https://overwatch.blizzard.com/en-us/news/patch-notes/beta/2022/04/) (Blizzard; Official data): the longest list of changes to the sound that Blizzard published, as far as this page found.

## How it works

The table follows a sound from its cause to the ear. It describes the game of March to June 2016. The talks go by topics and don't give the order in which the program works. All rows are Developer.

| Step | What happens | Technique | Source |
| --- | --- | --- | --- |
| 1 | **Something happens, and an effect plays.** The game itself never asks for a sound. It asks for an effect, a short timeline that may hold particles, an animation, a shaking camera and sounds | One place for all that belongs to an event | [Montreal, part 1](https://www.youtube.com/watch?v=fGDOgn2WXLs) |
| 2 | **The sound belongs to a kind.** Shots, footsteps and abilities each have a folder, once as heard by the one who acts and once as heard by others. All curves for loudness and filters sit at the top of the folder. The team had first ordered sounds by hero, and made mistakes all the time | [A common parent](../../specific/characters/README.md#CHAR-32) for shared settings | [Montreal, part 1](https://www.youtube.com/watch?v=fGDOgn2WXLs) |
| 3 | **Every enemy gets points** for the danger to this player, and so does every turret. Points fade after a while | [State sent to the audio system](../../specific/sound-and-music/README.md#AUDIO-7) | [Montreal, part 3](https://www.youtube.com/watch?v=2M5cWHswQsM), [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA) |
| 4 | **The list is sorted and cut into four groups.** One enemy fits into the first, two into the second. The other enemies and all friends share the third. What doesn't fit there goes into the fourth | [Ranked by what matters now](../../specific/sound-and-music/README.md#AUDIO-45) | [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 3](https://www.youtube.com/watch?v=2M5cWHswQsM) |
| 5 | **The group sets the sound.** Each kind of sound has its own curves for loudness, bass, pitch and for the priority that says which sounds go first when there are too many | Curves for each kind | [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 3](https://www.youtube.com/watch?v=2M5cWHswQsM) |
| 6 | **Measure the way round the walls.** The game sends a test ray to the sound, and asks how long a path to it would be. The detour, in per cent, says how muffled the sound is | Path length instead of yes or no | [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 4](https://www.youtube.com/watch?v=F2N8bbzhHd8) |
| 7 | **The detour sets the sound, too**, again with other curves for each kind. Footsteps behind a wall vanish soon, shots stay audible | Curves for each kind | [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 4](https://www.youtube.com/watch?v=F2N8bbzhHd8) |
| 8 | **Distance and place change it.** Near, middle and far layers fade into each other, far sounds get duller, and a shot rings out differently indoors and outdoors | Layers by distance | [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 4](https://www.youtube.com/watch?v=F2N8bbzhHd8) |
| 9 | **Work out an echo.** Test rays to the front left, front right, rear left and rear right find how far the walls are. Four delays, one for each side, follow from that | [A few rays in every frame](../../specific/behaviour/README.md#BHV-50) | [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 4](https://www.youtube.com/watch?v=F2N8bbzhHd8) |
| 10 | **Let numbers of the game bend the sound**, for example how far an ability has run | [Named values](../../specific/sound-and-music/README.md#AUDIO-7) | [Montreal, part 5](https://www.youtube.com/watch?v=7x1qpTzsDuQ), [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA) |
| 11 | **Choose what the heroes say**, on the server, and send each line only to those who should hear it | [The most specific rule wins](../../specific/dialogue-and-text/README.md#DIAL-1) | [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 2](https://www.youtube.com/watch?v=m9lHI3hD3fQ) |
| 12 | **Put it in its place around the head.** Wide, film-like sounds were made narrow, because it is better for the game to say "this person's right there". On the PC, a technique by Dolby could also place sounds above and behind the player for ordinary headphones | Accuracy before beauty | [Montreal, part 4](https://www.youtube.com/watch?v=F2N8bbzhHd8), [Tom's Guide, 2016](https://www.tomsguide.com/us/overwatch-sound,news-22801.html) |

## Who is the greatest threat?

### What gives points

All rows are Developer, from June and March 2016.

| Question that the game asks | What the talks say about its weight | Source |
| --- | --- | --- |
| How large is the enemy on my screen? | 10 points. The value holds for a certain time and then dies out | [Montreal, part 3](https://www.youtube.com/watch?v=2M5cWHswQsM) |
| How large am I on the enemy's screen? | No number. If a sniper looks at me through a telescopic sight, I am large on their screen, and the value peaks | [Montreal, part 3](https://www.youtube.com/watch?v=2M5cWHswQsM), [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA) |
| Am I being shot at? | 60 points, the biggest driver. After two seconds the peak is still there, and then it slowly fades | [Montreal, part 3](https://www.youtube.com/watch?v=2M5cWHswQsM) |
| Who is close, who shoots near me, who uses a dangerous ability, who does damage to me? | Named as questions that the game can answer, without weights | [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 3](https://www.youtube.com/watch?v=2M5cWHswQsM) |

The second question is the clever one. By this page's reading, one number covers three things: how near the enemy is, whether they look this way, and whether they aim through a scope. So snipers need no rule of their own. The team can change the weight of each question, and kept doing so, for example when a new hero came ([GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA)).

### What a place in the list is worth

The first idea was to pass the points on to the mixer. But if five enemies all shoot at the player, all five are important, and the player is "drowned in the mix" again ([GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA)). So the mixer gets only the number of the group. All rows are Developer, as read out in June 2016.

| Group | Who is in it | Gunfire: loudness and priority | Footsteps: loudness and priority | Source |
| --- | --- | --- | --- | --- |
| High | 1 enemy | about +7 dB, priority 95 | +12 dB, priority 99 | [Montreal, part 3](https://www.youtube.com/watch?v=2M5cWHswQsM) |
| Medium | 2 enemies | +2 or +3 dB, priority 60 | +9 dB, priority 90 | [Montreal, part 3](https://www.youtube.com/watch?v=2M5cWHswQsM), [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA) |
| Low | most other enemies, and all friends | unchanged, priority 40 | −4 dB, priority 40 | [Montreal, part 3](https://www.youtube.com/watch?v=2M5cWHswQsM) |
| Cull | what is left over, if anything | about −7 or −8 dB, priority 0: "you probably will never hear the sound" | not read out | [Montreal, part 3](https://www.youtube.com/watch?v=2M5cWHswQsM) |

A decibel (dB) is a measure of loudness; 3 dB more is about twice the power. The priority isn't about loudness. It says which sound may be cut off when too many play at once. The talks don't say how many that is.

Three things about these numbers:

- **They change more than loudness.** Shots further down the list also lose some bass, and in the third group they get a slightly lower pitch ([Montreal, part 3](https://www.youtube.com/watch?v=2M5cWHswQsM)).
- **They differ by kind.** Footsteps have the steepest curve, because a quiet step behind the player can matter more than a loud gun. The strongest abilities, called ultimates, have a flat one. They are important wherever and whenever they happen ([GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 3](https://www.youtube.com/watch?v=2M5cWHswQsM)).
- **Friend and foe use the same recordings.** Friends always sit in the third group, so their sounds have less volume, less bass and a slightly different pitch. The makers hope that players tell them apart without thinking about it ([GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 3](https://www.youtube.com/watch?v=2M5cWHswQsM)).

The player's own gun isn't ranked. After years of making games, the talk says, one always thinks that the player's weapon must be the loudest thing. Here it was pulled back a good deal, to leave room for the others ([GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA)).

**Why places and not points?** A small sum shows it (this page's own; it takes six equally loud guns and leaves out distance, walls, filters and friends). Without any system, each gun is 7 dB weaker than the other five together. If all six are dangerous and all six are raised by 7 dB, that is still so: when everybody is important, nobody is. With one at +7, two at +2 and three unchanged, the first gun is only 1 dB below all the others together. The starting numbers are those of the table above ([Montreal, part 3](https://www.youtube.com/watch?v=2M5cWHswQsM), [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA)).

Real sounds aren't equally loud. The demo counts with a school yard of twelve sounds that differ by about 5 dB. If five of them matter at once, plain points let one stand out in 56 of 100 moments, no more often than if the loudest wins. Places do it in 89. They aren't the only cure: points work as well if the loudness follows how far each one lies behind the first.

<div class="demo" data-demo="three-places-at-the-front" data-step="5" data-steps="5-8" markdown>

[Interactive demo: Three places at the front, steps 5 to 8](../../demos/three-places-at-the-front.html#step=5&steps=5-8)

</div>

## Why the loudest shouldn't win

A common answer to a crowded mix has a long name: high dynamic range audio, or HDR. When a loud sound comes, the game carves out room for it and turns the others down. DICE built a system of this kind for Battlefield: Bad Company in 2008, because fixed rules for what gives way to what would have been needed by the thousands ([MCV, 2008](https://mcvuk.com/development-news/heard-about-battlefield-bad-company/), [`AUDIO-49`](../../specific/sound-and-music/README.md#AUDIO-49)). Lawlor calls it a great system, and Overwatch tried it. But it has one basic rule: "the loudest sound wins" ([GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA)). Two things went wrong:

- **The quiet clue got lost.** An enemy walked up from behind, their steps drowned in the noise, and the player was shot in the back without a chance to react. The complaints came from the design team ([GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 3](https://www.youtube.com/watch?v=2M5cWHswQsM)).
- **The loudness became a weapon.** A sound designer wanted the breaking of Reinhardt's shield to be heard, and raised it, and raised it again. In the end it pushed voices and everything else down, which nobody had meant ([Montreal, part 3](https://www.youtube.com/watch?v=2M5cWHswQsM)).

Then a visitor from the maker of Wwise remarked that HDR only knows the volume, and that one could give it better information. The team called a meeting and collected questions. The main one became: who is my greatest threat? ([GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 3](https://www.youtube.com/watch?v=2M5cWHswQsM))

A second idea is older. Lawlor names an essay by the film sound designer Walter Murch. People can only take in a few things at once, and fewest of all if the sounds carry a code, like speech. In a film, Murch took sounds out that one would expect, and nobody noticed. The groups are built like that: three enemies on the important side, and everybody else on the other ([GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 3](https://www.youtube.com/watch?v=2M5cWHswQsM)).

## The way round the wall

At first the game did what others do. A ray from the ear to the sound says whether something stands between. That gave little more than yes or no. Two cases showed the trouble. A palm tree in the way counted like a wall, though only the wall makes the player safe. And an enemy on the floor above was three metres away, so that their steps were loud, and players turned round and round and found nobody ([GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 4](https://www.youtube.com/watch?v=F2N8bbzhHd8)). Zones and portals didn't solve it either ([GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA)).

The help came from another team. The gameplay programmers were working on flight paths for computer-controlled characters, with a huge database of small cubes of space (voxels). The sound people asked: what if we knew how long the path to a sound is? ([GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA)) The talks give three examples (Developer):

| Straight line | Way round | Detour | Result | Source |
| --- | --- | --- | --- | --- |
| 20 m | 21 m | 5% | hardly muffled | [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA) |
| 20 m | 26 m | 30% | partly muffled | [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 4](https://www.youtube.com/watch?v=F2N8bbzhHd8) |
| 20 m | 40 m | 100% | fully muffled | [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 4](https://www.youtube.com/watch?v=F2N8bbzhHd8) |

One thing stays open. All three examples start from 20 metres, and Neumann also names 20 metres as "our range". So the detour may be compared with the straight line, or always with 20 metres. For the enemy upstairs it matters a lot: three metres away and three metres of detour would be 100% in one reading and 15% in the other (this page's sums, from [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA)). In the houses of the demo below, the two readings differ most close to the ear. There only the comparison with the straight line makes such a neighbour quiet enough.

The result is a smooth value instead of a switch. As an enemy comes nearer to the corner, their steps grow clearer, so that one can tell when they will appear. In a hiding place the world goes quiet, and that is information too. Lawlor calls it maybe the most important feature for playing by sound: one can almost "listen to the walls" ([GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 4](https://www.youtube.com/watch?v=F2N8bbzhHd8)). A line such as the one that comes with McCree's deadly ultimate more or less ignores walls on purpose, because everybody must take cover at once ([Montreal, part 4](https://www.youtube.com/watch?v=F2N8bbzhHd8)).

In the demo an old dog listens to a cat with a bell. With a ray the bell jumps by 15 dB as the cat comes round a corner. With the way round it changes by less than 1 dB at a time, and grows before the cat can be seen.

<div class="demo" data-demo="how-far-round-the-wall" data-step="6" data-steps="1-9" markdown>

[Interactive demo: How far is it round the wall?, steps 1 to 9](../../demos/how-far-round-the-wall.html#step=6&steps=1-9)

</div>

**Where it got in its own way.** To save data, steps on carpet were steps on concrete with a filter that takes away the high tones. The filter for walls did the same, and in Wwise the two add up. A step on carpet, barely behind a corner, vanished altogether. The team had to go through all carpet steps and give them another kind of filter ([Montreal, part 4](https://www.youtube.com/watch?v=F2N8bbzhHd8)). Each part was right, and the sum was wrong ([`TAX-19`](../../general/taxonomy.md#TAX-19)). In step 9 of the demo, a rug and a wall do the same to somebody in clogs.

Other games on this site answer the same question in other ways. In [NieR:Automata](../nier-automata/README.md) people drew the zones for muffled sound by hand. In the demo this comes close to the way round if each room gets its best value, but the sound jumps in every doorway. [Tears of the Kingdom](../tears-of-the-kingdom/README.md) of 2023 looks for a path through voxels, as Overwatch does, but there each sound has one loudness, near that of the real thing, and the rest follows from the place.

## An echo from four rays

Reverb, the long tail of a room, was set by hand: designers placed zones in each map, with their background noise, their reverb and the choice between indoor and outdoor tails for guns ([Montreal, part 1](https://www.youtube.com/watch?v=fGDOgn2WXLs)). The first reflections come from the game itself. Four test rays run out from the player, towards the four loudspeakers of a surround system. One is sent per frame, in turn, up to 170 metres far, which the talk calls "super cheap" ([GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA)). A near wall sends back a bright reflection, a far one a dull and late one, on the side where it stands. One version is for loud sounds and one for quiet ones such as steps ([Montreal, part 4](https://www.youtube.com/watch?v=F2N8bbzhHd8)). By the makers' account it isn't exactly the real world but close enough to feel like the place, and nobody has to adjust it from map to map ([Montreal, part 4](https://www.youtube.com/watch?v=F2N8bbzhHd8)).

## Which hero is that?

Once you hear where somebody is, you want to know who, and what they are up to. The makers put that into the recordings and then let numbers of the game bend them.

| Sound | What bends it | What a player can learn | Source |
| --- | --- | --- | --- |
| Footsteps | Each hero has their own, with boots, leather, a peg leg or spurs, and other ones for each ground | Who comes round the corner. A player made a film with the steps of all heroes, and the team copied the idea for its talk (Developer) | [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Blizzard, Echo's audio, 2020](https://overwatch.blizzard.com/en-us/news/23411614/from-zero-hour-to-hero-inside-echos-audio/) |
| The hovering of Echo, a hero of 2020 | She has no steps, so she got tones that "act, in a way, like her footstep presence" | The same, for somebody who flies (Developer) | [Blizzard, Echo's audio, 2020](https://overwatch.blizzard.com/en-us/news/23411614/from-zero-hour-to-hero-inside-echos-audio/) |
| Tracer's short jumps through space | The pitch rises with each jump | How many jumps are left (Developer, in a public question round, as reported) | [GosuGamers, 2016](https://www.gosugamers.net/overwatch/news/41149-icymi-blizzard-audio-team-ama) |
| Mercy's healing staff | The health of the person she heals | How well they are doing, without looking (Developer) | [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA) |
| Soldier: 76's ultimate | How far the ability has run | When it begins and, as important, when it ends (Developer) | [Montreal, part 5](https://www.youtube.com/watch?v=7x1qpTzsDuQ), [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA) |
| Junkrat's rolling bomb | Speed, time in the air, time on a wall, time since the start | That it is near, and that it is running out: it sputters at the end (Developer) | [Montreal, part 5](https://www.youtube.com/watch?v=7x1qpTzsDuQ) |
| Tracer's pistols | How fast she turns | Nothing that the talk names. A small extra, hooked up in 30 seconds (Developer) | [Montreal, part 5](https://www.youtube.com/watch?v=7x1qpTzsDuQ) |

Most of these numbers come through one system, which lets sound designers pick any published number of the game and connect it to any sound without a programmer ([Montreal, part 5](https://www.youtube.com/watch?v=7x1qpTzsDuQ), [`AUDIO-7`](../../specific/sound-and-music/README.md#AUDIO-7)). It paid off in an unexpected way. Designers changed the length of an ultimate from week to week. The sound follows the ability and not a clock of its own, so it fitted each time by itself ([Montreal, part 5](https://www.youtube.com/watch?v=7x1qpTzsDuQ)).

### Less variety, on purpose

A sound that comes often should vary a little, says the usual advice ([`AUDIO-4`](../../specific/sound-and-music/README.md#AUDIO-4)). Overwatch follows it in one place and breaks it in another.

| Sound | How much it varies | Why | Source |
| --- | --- | --- | --- |
| Lúcio's skates | Much, although one layer has only a single recording. Loudness, pitch, attack and decay are drawn at random each time | It plays all the time and means little (the reason is this page's) | [Montreal, part 5](https://www.youtube.com/watch?v=7x1qpTzsDuQ) |
| Words after a kill | Many lines, some of them only for one opponent or one map | A small reward | [GosuGamers, 2016](https://www.gosugamers.net/overwatch/news/41149-icymi-blizzard-audio-team-ama), [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA) |
| Ultimates and their lines | Hardly at all. When the hostile Pharah fires her rockets, she always says the same sentence | With five versions it would be much harder to learn. Players need only the first word to know what to do | [Montreal, part 6](https://www.youtube.com/watch?v=ojlqmkoLvHg), [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA) |

The team calls the aim a Pavlovian response: hear, and react. The sound designers had to work against their habits for it ([GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 6](https://www.youtube.com/watch?v=ojlqmkoLvHg)). What happens without it showed years later. Some costumes gave a hero another ultimate line. Players told Blizzard that this made the game harder when an enemy wore one, so in Overwatch 2 such lines were at first kept to special modes. Since February 2025 the player hears the special line, and the enemies still hear the usual one ([Patch notes, February 2025](https://overwatch.blizzard.com/en-us/news/patch-notes/live/2025/02/)).

## What a hero says, and to whom

The heroes speak for players who don't want to talk to strangers, or have no microphone. They call out turrets, attackers from behind, and a vehicle that nobody escorts ([GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 2](https://www.youtube.com/watch?v=m9lHI3hD3fQ)). The method is close to that of [Left 4 Dead 2](../left-4-dead/README.md#the-survivors-lines), and the team names talks by Valve among its models ([Montreal, part 2](https://www.youtube.com/watch?v=m9lHI3hD3fQ)). All of it is Developer:

1. **A moment is reported**, such as a jump, a kill or a point that is being taken. If several fall into one frame, the server takes the most important one and drops the rest ([GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA)).
2. **The lines for that moment are compared with the state of the game**: which map, which team, who was involved. A line counts only if its conditions hold, and the more of them it has, the better. Without a special line a plain one plays ([GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA)). A writer can add a condition without help. So Tracer mocks Reaper after killing him, and Genji remembers his youth as he arrives to attack in Hanamura ([GosuGamers, 2016](https://www.gosugamers.net/overwatch/news/41149-icymi-blizzard-audio-team-ama)). That is how relations between heroes come in: as conditions on single lines, by this page's reading.
3. **The server sends the line** to the players for whom it is meant. Everybody in the team hears the same talk between two heroes before a match. That was the reason for doing it on the server ([Montreal, part 2](https://www.youtube.com/watch?v=m9lHI3hD3fQ)).
4. **Each player's machine has the last word.** If the hero is already speaking, a less important line is dropped, and a more important one cuts in. Heroes who stand low in the ranking of threats skip their small talk ([GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA)).

What this means for one short scene, which the team recorded from three seats at once (Developer):

| Moment | Who hears a line | Source |
| --- | --- | --- |
| Pharah jumps | Only her own player: a small noise that makes the jump feel like one's own | [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA) |
| Reinhardt raises his shield | He and his team. The enemy Pharah doesn't | [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 2](https://www.youtube.com/watch?v=m9lHI3hD3fQ) |
| Pharah fires her ultimate | She and her enemies hear the famous line. Her own team gets a slightly different one, so that nobody runs for cover without need | [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA) |
| Widowmaker shoots Pharah and praises herself | Only her own player. The victim isn't told, because the team didn't want taunts | [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 2](https://www.youtube.com/watch?v=m9lHI3hD3fQ) |
| Pharah dies | Everybody | [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 2](https://www.youtube.com/watch?v=m9lHI3hD3fQ) |
| Reinhardt's shield is almost broken | Only his own player, as a hint to step back | [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 2](https://www.youtube.com/watch?v=m9lHI3hD3fQ) |
| Reinhardt charges and hits nobody | The charge: everybody. His joke about the miss: only his own player | [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 2](https://www.youtube.com/watch?v=m9lHI3hD3fQ) |

## Music as a signal

Music hardly plays during a match. The composers Adam Burgess and Derek Duke say why: people will spend hundreds of hours with the game, and would tire of it. So it only tells them that something important happens, for example that 30 seconds are left, that the doors of the starting room open, or that the match has gone into overtime ([What's A Geek, 2020](https://whatsageek.com/video-games/overwatch-cities-countries-soundtrack), interview of 2020; Developer). The rest was easy, by their account, because a match nearly always has the same structure, with known lengths ([What's A Geek, 2020](https://whatsageek.com/video-games/overwatch-cities-countries-soundtrack)). In Wwise there were two switches, one for the state of the game and one for short pieces laid over it ([Montreal, part 1](https://www.youtube.com/watch?v=fGDOgn2WXLs)). None of the sources says how these pieces are joined. [`AUDIO-12`](../../specific/sound-and-music/README.md#AUDIO-12) is the rule behind it.

## Made, chosen or mixed?

The sorting is this page's. The facts are from the sources in the last column.

| Part | What it is | Source |
| --- | --- | --- |
| Recordings, lines and music | Made by people, before release | [Montreal, part 1](https://www.youtube.com/watch?v=fGDOgn2WXLs), [Montreal, part 2](https://www.youtube.com/watch?v=m9lHI3hD3fQ), [What's A Geek, 2020](https://whatsageek.com/video-games/overwatch-cities-countries-soundtrack) |
| Points, ranking, loudness, filters | **Mixed by rules.** Worked out anew for each player from the state of the game. Nothing is drawn at random, as far as the talks say | [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 3](https://www.youtube.com/watch?v=2M5cWHswQsM) |
| Muffling behind walls | **Measured, then mixed.** The number comes from the shape of the map and the places of two players. No designer wrote it down | [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 4](https://www.youtube.com/watch?v=F2N8bbzhHd8) |
| Echo of the nearest walls | **Computed.** New sound that depends on where one stands. This comes closest to generation | [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 4](https://www.youtube.com/watch?v=F2N8bbzhHd8) |
| Sounds bent by game values | **Shaped** from recordings, by curves that people drew | [Montreal, part 5](https://www.youtube.com/watch?v=7x1qpTzsDuQ) |
| Lúcio's skates | **Varied** at random from one recording | [Montreal, part 5](https://www.youtube.com/watch?v=7x1qpTzsDuQ) |
| What heroes say | **Chosen** from written lines, by conditions | [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 2](https://www.youtube.com/watch?v=m9lHI3hD3fQ) |
| Music in a match | **Started** by the clock and the state of the match | [What's A Geek, 2020](https://whatsageek.com/video-games/overwatch-cities-countries-soundtrack), [Montreal, part 1](https://www.youtube.com/watch?v=fGDOgn2WXLs) |
| Background noise and reverb of a room | Placed by hand | [Montreal, part 1](https://www.youtube.com/watch?v=fGDOgn2WXLs) |

So the game invents no sound. But nobody has ever recorded what a player hears in a given second, and the player in the next seat hears something else.

## How it was tested

- **Play every night, and write down what was unfair.** Lawlor says that people at Blizzard played for hours each evening. They recorded their matches and looked for moments in which they couldn't hear an enemy come ([Tom's Guide, 2016](https://www.tomsguide.com/us/overwatch-sound,news-22801.html); Developer).
- **Let others send the proof.** When somebody in the office felt cheated, they sent the film of it. The sound team rebuilt the scene, looked at the values and changed them ([Montreal, part 3](https://www.youtube.com/watch?v=2M5cWHswQsM); Developer). The case of the enemy upstairs was found in this way ([Montreal, part 4](https://www.youtube.com/watch?v=F2N8bbzhHd8)).
- **Try it with twelve before anybody else gets it.** A sound designer could start a match from their own machine, with ten or twelve colleagues and the new sounds, before the change went to the whole team ([Montreal, part 1](https://www.youtube.com/watch?v=fGDOgn2WXLs); Developer).
- **Show the numbers in the game.** For the talk, a film showed each enemy with their points, coloured by group. One sees Widowmaker jump to the top as she turns and raises her scope ([Montreal, part 3](https://www.youtube.com/watch?v=2M5cWHswQsM); Developer).
- **Play the same match twice.** The game has a replay for the scene that shows players how they died. The two speakers played about 40 unplanned seconds, partly against bots, and ran the replay once without all of their systems and once with them. The first still sounds good, they find, but is harder to follow ([Montreal, part 7](https://www.youtube.com/watch?v=-XZO9PgHmFA); Developer).

A test with outside players, with numbers, is in none of the sources. The two makers end their talk by saying that they don't know whether they have reached the goal. That is why they called it elusive ([GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA)).

## Where players found it failing

| When | What players heard | What Blizzard said or did | Source |
| --- | --- | --- | --- |
| June 2018 | One player films a match on the PlayStation 4: McCree's steps next to them are almost silent, those of a Widowmaker further away are loud. The player knows the GDC talk and suspects a wrong place in the ranking (Observed) | No answer in the part of the thread that was read | [Forum, June 2018](https://us.forums.blizzard.com/en/overwatch/t/audio-priorities-issue-bug/140900) |
| October 2018 | | With more heroes and features the mix "has become more complex", so all of it is balanced again (Official data) | [Patch notes, October 2018](https://overwatch.blizzard.com/en-us/news/patch-notes/live/2018/10/) |
| January and February 2020 | Enemies behind walls can't be heard. A player tests it with a training bot and writes down how (Observed) | Lawlor: the test led to a fault in the system for walls. It came in while that system was made faster for the Nintendo Switch, "and we were muffling sounds much more than was intended". The repair was planned for version 1.45 (Developer) | [Forum, January 2020](https://us.forums.blizzard.com/en/overwatch/t/there-is-a-problem-with-sounds-in-overwatch-and-it-needs-to-be-looked-at/450500) |
| Until July 2020 | Echo is too quiet in combat, players say, and after a first change too loud (as Blizzard sums it up) | Blizzard calls its first changes "too drastic" and takes part of them back (Official data) | [Patch notes, July 2020](https://overwatch.blizzard.com/en-us/news/patch-notes/live/2020/07/) |
| August 2020 | Some still report silent flankers (Observed) | | [Forum, August 2020](https://us.forums.blizzard.com/en/overwatch/t/the-audio-occlusion-bug-is-ruining-games/542321) |
| 15 December 2020 | People behind walls now sound "like they're standing an inch away", says one. Another can't sneak up on anybody any more (Observed) | Footsteps of others get "more prominence" in the mix (Official data) | [Patch notes, December 2020](https://overwatch.blizzard.com/en-us/news/patch-notes/live/2020/12/), [Forum, December 2020](https://us.forums.blizzard.com/en/overwatch/t/i-appreciate-the-workaround-for-the-audio-filtering-issue/572955) |
| January to March 2023, Overwatch 2 | In February enemy steps seem close wherever they are (Observed) | January: enemy steps more audible. February: another range for them, which the notes forgot to mention. 7 March: "a nice middle ground" between the two (Official data) | [Patch notes, January 2023](https://overwatch.blizzard.com/en-us/news/patch-notes/live/2023/01/), [Forum, February 2023](https://us.forums.blizzard.com/en/overwatch/t/footstep-audio-not-working-correctly-known-issue/784111), [Patch notes, March 2023](https://overwatch.blizzard.com/en-us/news/patch-notes/live/2023/03/) |
| March 2026 | A new hero, Jetpack Cat, is criticised as very quiet (reported by PC Gamer) | On another hero, 10 March: the sound of Mizuki's ultimate was too much like the sound for a fallen teammate, and is changed (Official data) | [PC Gamer, 2026](https://www.pcgamer.com/games/fps/i-am-obsessed-with-these-deep-dives-into-how-overwatch-cultivates-its-incredible-sound-design-for-each-hero/), [Patch notes, March 2026](https://overwatch.blizzard.com/en-us/news/patch-notes/live/2026/03/) |

The players here are single voices from a forum, and nobody has counted how many heard the same. Two patterns are still worth noting (this page's reading). A step that is too quiet kills the one who listens, and a step that is too loud kills the one who sneaks, so its loudness belongs to the balance of the game as much as a weapon's damage does. And twice, with Echo in 2020 and with footsteps in 2023, a first correction went too far and the next one went part of the way back ([Patch notes, July 2020](https://overwatch.blizzard.com/en-us/news/patch-notes/live/2020/07/), [Patch notes, March 2023](https://overwatch.blizzard.com/en-us/news/patch-notes/live/2023/03/)).

## Versions

| Version | What changed in the sound | Source |
| --- | --- | --- |
| Beta, March 2016 | Ranking, way round the walls, echo from rays and the voice system are in. Dolby Atmos for headphones comes to the beta on the PC (Developer) | [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA) |
| Overwatch, May 2016 | As described on this page (Developer) | [Montreal, part 3](https://www.youtube.com/watch?v=2M5cWHswQsM) |
| 9 October 2018 | New balance of the whole mix. Shots of others carry further (Official data) | [Patch notes, October 2018](https://overwatch.blizzard.com/en-us/news/patch-notes/live/2018/10/) |
| 15 December 2020 | Footsteps of others stand out more (Official data) | [Patch notes, December 2020](https://overwatch.blizzard.com/en-us/news/patch-notes/live/2020/12/) |
| Overwatch 2, first beta, April 2022 | New shots for all heroes. Reverb now also follows the place where the enemy shoots, not only the listener's, "giving more gameplay information". Guns and explosions ring out as their surroundings demand. Different impact sounds for health, armour and shields. Mixes to choose from, for example for headphones or a television. In most modes there are now ten players instead of twelve, and the notes name fewer sounds at once as one advantage (Official data) | [Beta patch notes, April 2022](https://overwatch.blizzard.com/en-us/news/patch-notes/beta/2022/04/) |
| 5 May 2022, beta | Less bass in the shots of others, and a repair: the new reverb had come from all sides instead of from the direction of the sound (Official data) | [Beta patch notes, May 2022](https://overwatch.blizzard.com/en-us/news/patch-notes/beta/2022/05/) |
| Overwatch 2, 4 October 2022 | 3D audio on all platforms, new combat sounds, "over 44,000 lines of dialog" and lines that react more to what happens (Official data) | [Patch notes, October 2022](https://overwatch.blizzard.com/en-us/news/patch-notes/live/2022/10/) |
| 13 June 2023 | "Due to a bug", the reverb runs for a while by another method (Official data) | [Patch notes, June 2023](https://overwatch.blizzard.com/en-us/news/patch-notes/live/2023/06/) |
| 18 February 2025 | Special ultimate lines for the player, the usual ones for enemies (Official data) | [Patch notes, February 2025](https://overwatch.blizzard.com/en-us/news/patch-notes/live/2025/02/) |
| 10 February 2026, without the 2 | Heroes notice more: they warn the team of an invisible enemy near by, and more often of a vehicle that somebody pushes in secret. The first uses the same pause between two warnings as the older call for snipers (Official data) | [Patch notes, February 2026](https://overwatch.blizzard.com/en-us/news/patch-notes/live/2026/02/) |

**What the sources don't say.** Nothing found tells whether Overwatch 2 kept the four groups when the teams became smaller, or what the numbers are today. Nor is it said how many sounds may play at once, how many enemies fit into the third group, how often the list is sorted, whether the voxels are made in advance, whether there is a delay before two enemies change places, what the search for paths costs, or how a conversation between two heroes is picked. For cost there is one honest remark: values change all the time at the top of every sound, and Lawlor doesn't know whether that is why the processor load is "somewhat high" ([Montreal, part 7](https://www.youtube.com/watch?v=-XZO9PgHmFA)). How the lines of Overwatch 2 are put in order was the subject of articles that this page couldn't read.

## Lessons

What other generators can learn from this one. Lessons that no rule covers yet name the page they belong to.

| Lesson | Related rules | Source |
| --- | --- | --- |
| Rank by what matters to this player now, and give out places, not points. If five things may all be important at once, none of them stands out | [`AUDIO-45`](../../specific/sound-and-music/README.md#AUDIO-45) | [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 3](https://www.youtube.com/watch?v=2M5cWHswQsM) |
| To know how much of a sound gets round a wall, measure the way round it, not whether a ray gets through. The paths that your characters use may already have the answer | [`AUDIO-51`](../../specific/sound-and-music/README.md#AUDIO-51); [`BHV-50`](../../specific/behaviour/README.md#BHV-50) is about rays | [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 4](https://www.youtube.com/watch?v=F2N8bbzhHd8), [Tears of the Kingdom, GDC 2024](https://www.youtube.com/watch?v=N-dPDsLTrTE) |
| Keep a sound the same every time if players must react to it, and vary the ones that only fill the world | [`AUDIO-52`](../../specific/sound-and-music/README.md#AUDIO-52). [`AUDIO-4`](../../specific/sound-and-music/README.md#AUDIO-4) and [`DIAL-4`](../../specific/dialogue-and-text/README.md#DIAL-4) ask for variety; [`TAX-66`](../../general/taxonomy.md#TAX-66) for signs that are always true | [Montreal, part 6](https://www.youtube.com/watch?v=ojlqmkoLvHg), [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Patch notes, February 2025](https://overwatch.blizzard.com/en-us/news/patch-notes/live/2025/02/) |
| Decide for each message who should get it. The same moment can be a warning for one player, a comfort for another and nothing for a third | [`DIAL-1`](../../specific/dialogue-and-text/README.md#DIAL-1) chooses the line, and mentions the listener | [GDC 2016](https://www.youtube.com/watch?v=zF_jcrTCMsA), [Montreal, part 2](https://www.youtube.com/watch?v=m9lHI3hD3fQ) |
| Tie a sound to the number it stands for, such as the time that is left, and not to a length in seconds. Then it still fits when somebody changes the number | [`AUDIO-7`](../../specific/sound-and-music/README.md#AUDIO-7), [`DIAL-28`](../../specific/dialogue-and-text/README.md#DIAL-28) says it of gestures | [Montreal, part 5](https://www.youtube.com/watch?v=7x1qpTzsDuQ) |
| If several rules change the same value, try them together. A dull floor and a wall were each right, and together they made a step vanish | [`TAX-19`](../../general/taxonomy.md#TAX-19) | [Montreal, part 4](https://www.youtube.com/watch?v=F2N8bbzhHd8) |
| Keep scenes in which something felt unfair, and play them again with your system off and on, and also after you have made it faster. The fault of 2020 came in with a faster version, and a player's simple test showed it | [`TAX-81`](../../general/taxonomy.md#TAX-81) on reports with everything needed to go back; [`TAX-57`](../../general/taxonomy.md#TAX-57) on changing one thing at a time | [Montreal, part 3](https://www.youtube.com/watch?v=2M5cWHswQsM), [Montreal, part 7](https://www.youtube.com/watch?v=-XZO9PgHmFA), [Forum, January 2020](https://us.forums.blizzard.com/en/overwatch/t/there-is-a-problem-with-sounds-in-overwatch-and-it-needs-to-be-looked-at/450500) |
| If a sound tells players where an enemy is, treat its loudness as a number of the game's balance, and change it in small steps | [Game design](../../specific/game-design/README.md): no rule yet. [`TAX-13`](../../general/taxonomy.md#TAX-13) on tuning with players after release | [Patch notes, July 2020](https://overwatch.blizzard.com/en-us/news/patch-notes/live/2020/07/), [Patch notes, March 2023](https://overwatch.blizzard.com/en-us/news/patch-notes/live/2023/03/), [Forum, December 2020](https://us.forums.blizzard.com/en/overwatch/t/i-appreciate-the-workaround-for-the-audio-filtering-issue/572955) |

## Tutorials and further reading

- `5` [How Overwatch's Sound Design Gives You an Edge](https://www.tomsguide.com/us/overwatch-sound,news-22801.html) (Michael Andronico, Tom's Guide, 2016; Developer interview with Lawlor and a director of Dolby): sound from above through ordinary headphones, and how the team tested.
- `5` [Orchestrating Overwatch](https://whatsageek.com/video-games/overwatch-cities-countries-soundtrack) (Emile Josef, What's A Geek, 5 September 2020; Developer interview with Adam Burgess and Derek Duke): when music may play in a match.
- `5` [Blizzard audio team AMA](https://www.gosugamers.net/overwatch/news/41149-icymi-blizzard-audio-team-ama) (GosuGamers, 2016; Developer, as reported): questions from players, with answers on Tracer's jumps and on lines with conditions.
- `5` [From Zero Hour to Hero: Inside Echo's Audio](https://overwatch.blizzard.com/en-us/news/23411614/from-zero-hour-to-hero-inside-echos-audio/) (Blizzard, 2020; Developer): a voice for footsteps that don't exist, and a hero who borrows the lines of others.
- `4` [Talent Tree: Sound Designer, Overwatch 2](https://news.blizzard.com/en-us/article/24226699/talent-tree-sound-designer-overwatch-2) (Caitlin Dodson, Blizzard, 2025; Developer): what has to be recorded for one hero, seen from the first and the third person.
- `4` [Deep dives into the sound of each hero](https://www.pcgamer.com/games/fps/i-am-obsessed-with-these-deep-dives-into-how-overwatch-cultivates-its-incredible-sound-design-for-each-hero/) (Mollie Taylor, PC Gamer, 29 March 2026, title shortened; Analysis): where sound designers show on film how they make the recordings.
