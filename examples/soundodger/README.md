# Soundodger: bullets that leave on the beat

Soundodger is a game about dodging to music. The player moves a small circle inside a round arena with the mouse. *Enemies* stand around the rim, and their bullets are "shot at you in synchronization to the music" ([launch trailer, June 2013](https://www.youtube.com/watch?v=_jVAVeUVN_g)). Michael Molinari, who works as Studio Bean and signs as Bean, put a free version on the web in June 2013. Soundodger+ followed on Steam on 11 October 2013, and Soundodger 2 in 2023, after a year and a half of early access ([Soundodger+ store page](https://store.steampowered.com/app/247140/Soundodger/), [Soundodger 2 store page](https://store.steampowered.com/app/1400910/Soundodger_2/)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

The levels of the games are "hand-choreographed" ([Soundodger+ store page](https://store.steampowered.com/app/247140/Soundodger/)). But Soundodger+ also has a mode called Auto-Gen, which makes a level from any song on the player's disk. So one game holds both answers to the same question: how does music become bullets? Its maker has explained both.

- **By hand, a pattern is a handful of numbers on a marker in time.** The program works out the bullets. The [steps](#how-a-level-is-built-by-hand) follow Molinari's own lessons.
- **By program, it's all about loudness.** Molinari told on the day of release what [Auto-Gen](#how-auto-gen-makes-one) listens to. Most players who judge it don't like it, and the second game doesn't have it.
- **A shot on the beat isn't a dodge on the beat.** That is our own finding, from a [small model](#fired-on-the-beat-dodged-when). Bullets that leave the rim in time pass the player at any time, if their speeds differ. The obvious cure takes something else away.

**Terms.** A *marker* is a point in the song at which something is fired. A *cone* is the angle over which one enemy spreads its bullets. The *rim* is the edge of the round arena.

**A note on evidence.** What the tools do comes from Molinari's lessons on video, from update notes and from answers in the Steam forum (Developer). The videos were read as captions made by a machine, so quotations from them are short. How the levels and Auto-Gen feel comes from players (Observed). Nothing here comes from the game's files. *Our model* marks [this page's own calculations](#how-our-numbers-were-made).

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Michael Molinari (Studio Bean). Web version: June 2013, on the site of Adult Swim Games. Soundodger+: 11 October 2013. Soundodger 2: early access on 11 October 2021, release on 10 April 2023 | [Launch trailer, June 2013](https://www.youtube.com/watch?v=_jVAVeUVN_g), [FAQ, 2013](https://steamcommunity.com/app/247140/discussions/0/792923683730646076/), [Soundodger+ store page](https://store.steampowered.com/app/247140/Soundodger/), [Soundodger 2 store page](https://store.steampowered.com/app/1400910/Soundodger_2/) |
| Generates | Auto-Gen: the bullets, the turning and the colours of a level for one song. These are game scenarios in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers), next to [bullet patterns](../../specific/bullet-patterns/README.md) (the sorting is ours; Developer) | [Using your own music, 2013](https://steamcommunity.com/app/247140/discussions/0/792923683723407317/) |
| When | On the player's own computer, just before play: "generated on the fly" (Developer) | [FAQ, 2013](https://steamcommunity.com/app/247140/discussions/0/792923683730646076/) |
| Seed | None named. The song is the input. Molinari denies that the notes are random (Developer, 2020) | [Stream of 29 July 2020](https://www.youtube.com/watch?v=vvg-75XnLqA) |
| Approach | Constructive ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes)): measure loudness, find peaks, choose a pattern for each. We found no source that mentions a test of the result (Developer) | [Using your own music, 2013](https://steamcommunity.com/app/247140/discussions/0/792923683723407317/) |
| Made by hand | All levels of the main games, by Molinari and later also by players (Developer) | [Soundodger+ store page](https://store.steampowered.com/app/247140/Soundodger/), [Soundodger 2, S4, 2026](https://store.steampowered.com/news/app/1400910/view/683019270749160245) |

## Adopted references

- `7` [Using your own music](https://steamcommunity.com/app/247140/discussions/0/792923683723407317/) (Steam forum, 11 October 2013; Developer): what Auto-Gen measures and what each measure sets, in one paragraph. **Start here.**
- `7` [Editor tutorials, part 4: bullets](https://www.youtube.com/watch?v=cNOTaumQbOI) (Molinari, video, September 2013; Developer, read as captions): the sliders of a marker, one by one. The set has five parts: [setting up](https://www.youtube.com/watch?v=8EwQr8Ht-Fc), [moving through the editor](https://www.youtube.com/watch?v=mKmzb9QCJao), [spin rate and time warp](https://www.youtube.com/watch?v=UNSCfha97ds), this one, and [more bullets](https://www.youtube.com/watch?v=R-I6N2br3eI).
- `6` [Soundodger 2, editor tutorial 2: bullets](https://www.youtube.com/watch?v=nRcOOuCIiFw) (Molinari, video, October 2021; Developer, read as captions): what the second editor adds. Also [part 1, setting up](https://www.youtube.com/watch?v=2O2CmrPHTUk) and [part 4, events and advanced bullets](https://www.youtube.com/watch?v=g9SilUuqSmY).
- `6` [Soundodger+ FAQ](https://steamcommunity.com/app/247140/discussions/0/792923683730646076/) (Molinari, Steam forum, October 2013, changed until January 2015; Developer): Auto-Gen against editor in two paragraphs.
- `5` [Question about Auto-Gen](https://steamcommunity.com/app/247140/discussions/0/630802344469221018/) (Steam forum, January 2014; Developer): why a song gets only one enemy.
- `5` [Soundodger 2 Sunday #33](https://www.youtube.com/watch?v=BJLqP3hzgDk) and [#32](https://www.youtube.com/watch?v=xLTTersyOhA) (Molinari, streams, April 2023; Developer, read as captions): Molinari plays through the second game and tells how single levels were made.
- `5` [Procedural Generation of Music-Guided Weapons](https://www.um.edu.mt/library/oar/bitstream/123456789/29718/1/Procedural_generation_of_music-guided_weapons_2014.pdf) (Cachia, Aquilina, Martínez and Yannakakis, University of Malta, 2014; Analysis): another way from music to bullets, and what players made of it.
- `4` [Level making: the good, the bad and the ugly](https://steamcommunity.com/sharedfiles/filedetails/?id=615908493) (Blü, Steam guide, 2016, changed in 2017; Observed): nine tips by a player who later made a level for the game.
- `4` [How to make a level: 101](https://steamcommunity.com/sharedfiles/filedetails/?id=724574953) (plat, Steam guide, 2016; Observed): the editor in a player's words.
- `4` [Soundodger+, most helpful reviews](https://steamcommunity.com/app/247140/reviews/?browsefilter=toprated&filterLanguage=all) (Steam; Observed): the source of our count of opinions on Auto-Gen.

## How a level is built by hand

The steps show the editor of Soundodger+, by Molinari's lessons of 2013. The second game's changes stand behind them.

| Step | What happens | Evidence | Source |
| --- | --- | --- | --- |
| 1 | **Choose the song and the enemies.** From 1 to 10 of them. More enemies don't make a level harder by themselves, Molinari says, they only let bullets come from more places. Soundodger 2 allows 64, one more in the middle, and gaps in the ring | Developer (2013, 2021) | [Setting up](https://www.youtube.com/watch?v=8EwQr8Ht-Fc), [Soundodger 2, setting up](https://www.youtube.com/watch?v=2O2CmrPHTUk), [Update 0.1.3, video](https://www.youtube.com/watch?v=XvTdv-a8p2I) |
| 2 | **Set the turning.** Molinari likes to do this first, because it "really changes the way the patterns look". Markers from −6 to 6 give the speed and the direction. Between two of them it changes evenly, or it jumps | Developer (2013) | [Spin rate and time warp](https://www.youtube.com/watch?v=UNSCfha97ds) |
| 3 | **Mark the sounds.** Look at the wave of the song, or click along with the beat, and let the editor space the markers evenly. For one level of the second game Molinari timed every drum first, "before I even decide what they were going to be" | Developer (2013, 2023) | [Moving through the editor](https://www.youtube.com/watch?v=mKmzb9QCJao), [Stream #33](https://www.youtube.com/watch?v=BJLqP3hzgDk) |
| 4 | **Give each marker a pattern.** Which enemies shoot, what kind of bullet, how many (up to 16), how fast, over what cone, and aimed at the middle, at the player, or some degrees beside. The program works out the paths | Developer (2013) | [Bullets](https://www.youtube.com/watch?v=cNOTaumQbOI), [More bullets](https://www.youtube.com/watch?v=R-I6N2br3eI) |
| 5 | **Choose one of four ways to fire.** *Normal*: all at once. *Wave*: several rows whose speeds lie evenly between two values. *Stream*: shots over a stretch of time, while speed, angle and cone move from one value to another. *Burst*: up to 50 bullets at random within the cone and a range of speeds | Developer (2013) | [Bullets](https://www.youtube.com/watch?v=cNOTaumQbOI), [More bullets](https://www.youtube.com/watch?v=R-I6N2br3eI) |
| 6 | **Bend the time.** Another line of markers multiplies the speed of everything, from −2 to 2. At 0 all bullets stand still, below 0 they fly backwards. A quick change between the two makes them stutter. In the second game each pattern can ignore this | Developer (2013, 2021) | [Spin rate and time warp](https://www.youtube.com/watch?v=UNSCfha97ds), [Soundodger 2, events](https://www.youtube.com/watch?v=g9SilUuqSmY) |
| 7 | **Play it.** Bullets that touch the player turn red. A button halves the speed. We found no source that mentions a program checking for a way through | Developer (2013) | [Bullets](https://www.youtube.com/watch?v=cNOTaumQbOI), [Moving through the editor](https://www.youtube.com/watch?v=mKmzb9QCJao) |

Two more tools save work in the second game. A *prefab* is a group of markers that can be placed many times. If one copy changes, all change. Molinari built one level as the same half twice, and added a turning laser the second time ([Stream #32](https://www.youtube.com/watch?v=xLTTersyOhA)). And a *clear* wipes all bullets away at a set moment. Before that, makers ran the time forward at a hundredfold speed to empty the arena ([Update 0.2.1, video](https://www.youtube.com/watch?v=jlkl3SRrGdA)).

The place can follow the music, too. One of Molinari's songs is played on an instrument with eight notes. There each note has its own place on the rim, so "you can learn to play the song by just memorizing where all these bullets get fired from" ([Stream #33](https://www.youtube.com/watch?v=BJLqP3hzgDk)).

## How Auto-Gen makes one

| Step | What happens | Evidence | Source |
| --- | --- | --- | --- |
| 1 | **Pick a song.** Any MP3 on the disk. Flash, the technique behind the game, allows no other format | Developer | [Using your own music, 2013](https://steamcommunity.com/app/247140/discussions/0/792923683723407317/), [FAQ, 2013](https://steamcommunity.com/app/247140/discussions/0/792923683730646076/) |
| 2 | **Look at how loud it is.** Only the volume over time, since "Flash is limited with sound capabilities" | Developer | [Using your own music, 2013](https://steamcommunity.com/app/247140/discussions/0/792923683723407317/) |
| 3 | **Set the number of enemies.** From 1 to 8, by the general volume and variety of the song. A quiet song may get only one. Molinari's advice for that: make the file louder. The number has to be known before the first shot, so the whole song is measured first (our reading) | Developer | [Using your own music, 2013](https://steamcommunity.com/app/247140/discussions/0/792923683723407317/), [Question about Auto-Gen, 2014](https://steamcommunity.com/app/247140/discussions/0/630802344469221018/) |
| 4 | **Find the "points of interest" and shoot there.** The pattern depends on "how much louder and singled-out an audio peak is over its neighbors". So the overall volume counts for step 3, and the difference from what's nearby counts here | Developer | [Using your own music, 2013](https://steamcommunity.com/app/247140/discussions/0/792923683723407317/) |
| 5 | **Turn faster when the music is intense.** Silence even freezes the game | Developer | [Using your own music, 2013](https://steamcommunity.com/app/247140/discussions/0/792923683723407317/) |
| 6 | **Take the colours from the length of the song** | Developer | [Using your own music, 2013](https://steamcommunity.com/app/247140/discussions/0/792923683723407317/) |
| 7 | **Play it, or open it in the editor** as a base to build on | Developer | [Using your own music, 2013](https://steamcommunity.com/app/247140/discussions/0/792923683723407317/) |

A player who watched it closely adds that the longer a beat is held, the longer is the string of bullets ([Using your own music, 2013](https://steamcommunity.com/app/247140/discussions/0/792923683723407317/)). Neither says how loud a peak must be, which enemy shoots, or how steps 3 and 4 share the work.

The demo carries out steps 2 to 5 with short songs of its own. Flowers shoot seeds, and you are the bee. What counts as a peak, which pattern belongs to it and how fast the ring turns are our guesses there. Press Play to hear it, or follow the line without sound:

<div class="demo" data-demo="a-song-becomes-a-storm" data-step="4" data-steps="1-8" markdown>

[Interactive demo: a song becomes a storm, steps 1 to 8](../../demos/a-song-becomes-a-storm.html#step=4&steps=1-8)

</div>

## What is left to chance?

Very little. Burst is "the only random part of the game", says Molinari's lesson on it ([More bullets](https://www.youtube.com/watch?v=R-I6N2br3eI)). In the second game a burst comes out differently every time ([Soundodger 2, bullets](https://www.youtube.com/watch?v=nRcOOuCIiFw)). Everything else comes back the same, or nearly. An update of January 2022 made the turning more even from one computer to the next. Since then the direction at each moment is the same "for everybody on every computer" ([Update 0.2.1, video](https://www.youtube.com/watch?v=jlkl3SRrGdA), [Update 0.2.0](https://store.steampowered.com/news/app/1400910/view/3120432756096402324)).

Auto-Gen looks random to many. One review calls its levels "randomized" ([Review, July 2014](https://steamcommunity.com/id/Ser_Junie/recommended/247140/)). In a stream of 2020 Molinari read out, as we understand it from the chat, that it's just random notes at random intervals. The answer: "false but it certainly looks that way" ([Stream of 29 July 2020](https://www.youtube.com/watch?v=vvg-75XnLqA)). Whether the same song always gives the same level, nobody says.

**Scores** are given in percent, and nobody can lose a level, as players report ([Soundodger+, most helpful reviews](https://steamcommunity.com/app/247140/reviews/?browsefilter=toprated&filterLanguage=all)). A player found no limit to slow motion, but it earns nothing. It also fills the arena, because the enemies then fire five times as fast, says Molinari ([Using your own music, 2013](https://steamcommunity.com/app/247140/discussions/0/792923683723407317/)). One review of 2015 speaks of leaderboards ([Soundodger+, most helpful reviews](https://steamcommunity.com/app/247140/reviews/?browsefilter=toprated&filterLanguage=all)). We found no other sign of a table that compares players. For Auto-Gen it would mean little anyway, because the song sets how hard the level is (our reading).

## What keeps it readable

- **A small target.** Only a part of each picture can hit, and the areas are shown on a help page. Molinari left them out of play "to keep things clean and simple". By a player's post an update two weeks later let people show them ([How to show hitbox?, 2013](https://steamcommunity.com/app/247140/discussions/0/792923683900903797/)). A player finds that on the triangles only the tip is dangerous ([Review, March 2020](https://steamcommunity.com/profiles/76561198974232764/recommended/247140/)).
- **A sign before the shot.** Lasers glow for one second before they hurt ([Soundodger 2, bullets](https://www.youtube.com/watch?v=nRcOOuCIiFw)). Of one pattern Molinari says that the key to not feeling unfair is that "the direction of the enemies is clearly telegraphed before they fire" ([Stream #32](https://www.youtube.com/watch?v=xLTTersyOhA)).
- **More time for big things.** For large round bubbles Molinari turns the speed down, because it "takes a little bit more reaction time to figure out where you're going" ([Bullets](https://www.youtube.com/watch?v=cNOTaumQbOI)).
- **Two colours for one kind of bullet.** They do the same. The second colour is there to tell two patterns apart ([Bullets](https://www.youtube.com/watch?v=cNOTaumQbOI)).
- **Bullets that you must touch.** The *hug*, new in 2017, has to be touched before it leaves the arena ([Update of March 2017](https://store.steampowered.com/news/app/247140/view/2912096327582405476)). Level makers use it to say where to go. Blü lists four uses, the first being "To guide a player through a complicated pattern" ([Blü's guide](https://steamcommunity.com/sharedfiles/filedetails/?id=615908493)).
- **An empty screen before a change.** Clears and fast time do that by hand ([Update 0.2.1, video](https://www.youtube.com/watch?v=jlkl3SRrGdA)). Compare [`BUL-19`](../../specific/bullet-patterns/README.md#BUL-19).

And a way through? In 2010 Molinari wrote that there should always be one, "at least by the developer" ([The Anatomy of a Shmup](https://www.gamedeveloper.com/design/the-anatomy-of-a-shmup)). For these games we found no such promise. In 2015 Molinari told that they had put in "at least three or four levels" of which they could play every section without a hit, "but never all in one go". They hoped that somebody else would ([Stream of June 2015](https://www.youtube.com/watch?v=mQiRoXi-Nc4)).

## How hard is it?

For levels made by hand, a person writes the number down. In Soundodger+ it goes from 1 to 5, and "you should be honest here because this is how people will know what challenge is up ahead" ([Setting up](https://www.youtube.com/watch?v=8EwQr8Ht-Fc)). In the second game Molinari thinks of hours: easy is for somebody who has played up to five of them, normal for somebody who has "gone through a lot of levels" ([Stream #26](https://www.youtube.com/watch?v=PJaRo7P89LY)).

Each song has several versions, and Molinari changed the order of work between the games. For Soundodger+ they made whatever fitted the song, and then a second version two steps harder or easier. For Soundodger 2 they always made the hard one first. An easier one isn't just the same with fewer bullets, because patterns change too. But it's "way harder" to "add the fat than to cut it" ([Stream #32](https://www.youtube.com/watch?v=xLTTersyOhA)).

Auto-Gen has no such setting. The number of enemies gives an idea, by Molinari's words ([Using your own music, 2013](https://steamcommunity.com/app/247140/discussions/0/792923683723407317/)). Players complained in both directions. One had expected more bullets ([Steam forum, June 2014](https://steamcommunity.com/app/247140/discussions/0/522729358790125037/)). Another found that it "overdoes it" however calm the song, and wanted an option for how intense the level should be ([Steam forum, November 2014](https://steamcommunity.com/app/247140/discussions/0/617320628234735891/)). Other players' answer was the same both times: the volume decides, so choose another song.

## By hand or by program?

We read the 100 reviews that Steam shows as most helpful, written between 2013 and 2025. 95 recommend the game. About 19 judge Auto-Gen: 12 are against it, 5 like it and 2 say both. (Counted by reading, so it's "about". Reviews that only mention the mode aren't in it ([Soundodger+, most helpful reviews](https://steamcommunity.com/app/247140/reviews/?browsefilter=toprated&filterLanguage=all)).)

| What they say | Who | Source |
| --- | --- | --- |
| "it does not sync correctly to the song at all, it just pays attention to how loud it is" | A player with 585 hours at the time, 2015 | [Review, September 2015](https://steamcommunity.com/id/HauntedFurret/recommended/247140/) |
| Two songs of different styles gave bullets with nearly the same rhythm | A player, 2016, in Chinese (our translation) | [Review, May 2016](https://steamcommunity.com/id/lostemple/recommended/247140/) |
| It "does a pretty good job of matching the song's energy", in both kinds of level, "but the gameplay that emerges is on a totally different beat" | A player, 2014 | [Review, October 2014](https://steamcommunity.com/profiles/76561198016536762/recommended/247140/) |
| It can give "seemingly impossible and unfair patterns", but also "awesome syncs with a good song", and ideas for one's own levels | A player, 2020 | [Review, March 2020](https://steamcommunity.com/profiles/76561198974232764/recommended/247140/) |
| "some levels are so good that You won't even notice they were auto-generated" | A player with 33 hours at the time, 2016 | [Review, April 2016](https://steamcommunity.com/id/Noxis_/recommended/247140/) |

Molinari never claimed more. It "won't be as intricate as something that was hand-crafted, but it's something" ([Using your own music, 2013](https://steamcommunity.com/app/247140/discussions/0/792923683723407317/)). Soundodger 2 came without it. When somebody asked in 2022, only players answered. One wrote that it "sucked" in the first game and that not much could be done to improve it ([Where is Auto-Gen Mode?, 2022](https://steamcommunity.com/app/1400910/discussions/0/3464974615673679640/)). We found no answer by Molinari.

Others let music steer bullets in another way. In a shooter from the University of Malta a small neural network got the strength of the music's frequency bands and moved each of the player's bullets. Players bred these weapons by using them. In first tests they ended up, after many generations, with weapons that hardly depend on the music. Their bullets fly simple paths, "easy to predict" ([Cachia et al., 2014](https://www.um.edu.mt/library/oar/bitstream/123456789/29718/1/Procedural_generation_of_music-guided_weapons_2014.pdf)).

## Fired on the beat, dodged when?

All the sources above speak of the moment when a bullet *leaves*. The lessons place a marker where the enemy fires, and Molinari watches the enemy light up to see whether it's on the beat ([Moving through the editor](https://www.youtube.com/watch?v=mKmzb9QCJao)). We found nobody who mentions the moment when the bullet *reaches* the player. But that is when the player has to be somewhere else. Is this why one reviewer felt a different beat, and another couldn't tell two songs apart? We built a small arena of our own to find out.

**The model.** The arena has a radius of 1. Eight enemies stand on the rim, and the ring turns once in 16 seconds. The song has 120 beats a minute. On each beat one enemy, drawn by lot, fires five bullets in a cone of 60 degrees towards the middle. All five have the same speed. It's drawn for each shot, so that the trip to the middle takes 0.8 to 1.6 seconds. Two players dodge with the same rules but for one. The *middle player* always takes the safe place that is nearest to the middle. The *edge player* takes the shortest way to safety, and that leads to the edge, about 0.75 from the middle. Both see a bullet 0.2 seconds after it's fired.

First we asked when bullets pass close by, nearer than 0.15. By pure chance 25% of these moments lie within an eighth of a beat of a beat. The number in brackets is the fullest quarter of the beat, wherever it lies. It shows whether there's any rhythm at all, and by chance it's about 27%.

| When shots are fired | What the program must know | Close passes on the beat: middle player | Edge player | Source |
| --- | --- | --- | --- | --- |
| At random moments | Nothing | 25% (26%) | 24% (28%) | [our model](#how-our-numbers-were-made), on the complaint in the [review of October 2014](https://steamcommunity.com/profiles/76561198016536762/recommended/247140/) |
| On the beat, mixed speeds | The beat now | 26% (28%) | 18% (49%) | [our model](#how-our-numbers-were-made), after [Moving through the editor](https://www.youtube.com/watch?v=mKmzb9QCJao) |
| On the beat, one speed for all | The beat now | 5% (56%) | 17% (57%) | [our model](#how-our-numbers-were-made), after [Moving through the editor](https://www.youtube.com/watch?v=mKmzb9QCJao) |
| On the beat, with speeds that need 2 or 3 whole beats to the middle | The beat and the tempo | 47% (48%) | 16% (51%) | [our model](#how-our-numbers-were-made), after [Moving through the editor](https://www.youtube.com/watch?v=mKmzb9QCJao) |
| Earlier, so that they cross the middle on the beat | The song 1.6 seconds ahead | 58% (59%) | 24% (28%) | [our model](#how-our-numbers-were-made), on the complaint in the [review of October 2014](https://steamcommunity.com/profiles/76561198016536762/recommended/247140/) |
| Earlier, so that they have covered the distance to the player on the beat | The song up to 2.9 seconds ahead, and where the player is | 29% (29%) | 50% (54%) | [our model](#how-our-numbers-were-made), on the complaint in the [review of October 2014](https://steamcommunity.com/profiles/76561198016536762/recommended/247140/) |
| A line that shows 0.8 to 1.6 seconds before and strikes on the beat, all along at once | The song 1.6 seconds ahead | 100% | 100% | [our model](#how-our-numbers-were-made), after the lasers in [Soundodger 2, bullets](https://www.youtube.com/watch?v=nRcOOuCIiFw) |

- **With mixed speeds the beat is gone when the bullets reach the middle.** They could as well have been fired at random. One speed for all keeps a rhythm, but it's shifted: most passes fall between the beats that you hear. At the edge a rhythm remains in both cases. About half of the passes come 0.15 to 0.2 seconds after the beat, when the player notices a shot from close by and starts to move away. With another reaction time that moment shifts ([our model](#how-our-numbers-were-made)). So a part of that rhythm is the player's own. In the demo below 47% of the near misses of a player who only looks fall in the fullest quarter, and 33% if its own hops are left out ([demo](../../demos/the-beat-gets-lost-over-the-pond.html#step=10)).
- **Each cure helps only the player for whom it was made.** To cross the middle on the beat does nothing for somebody at the edge. The reason is simple. At a distance *r* from the middle a bullet passes up to *r* times its travel time sooner or later. At 0.75 that is up to 1.2 seconds. To aim for the player's distance is better for the edge player, who stays there. The middle player has moved on by then ([our model](#how-our-numbers-were-made)). One more cure works in both places. Let each shot need whole beats to the place where the player is when it leaves ([demo](../../demos/the-beat-gets-lost-over-the-pond.html#step=10)). For that the program must know the beat, the tempo and that place, but not the song.
- **Only the line is always in time**, because it strikes everywhere at once. In other ways it can't be compared. It lasts for a moment, and the game's lasers go on ([our model](#how-our-numbers-were-made), after [Soundodger 2, bullets](https://www.youtube.com/watch?v=nRcOOuCIiFw)).

The next demo takes this apart with a pond skater and drops from the rim. Mixed speeds alone are enough to lose the beat, and so is a place away from the middle, with one speed for all. What changes slowly, such as the bars and phrases of a song, does get through.

<div class="demo" data-demo="the-beat-gets-lost-over-the-pond" data-step="3" data-steps="1-6" markdown>

[Interactive demo: The beat gets lost over the pond, steps 1 to 6](../../demos/the-beat-gets-lost-over-the-pond.html#step=3&steps=1-6)

</div>

**Can one still tell the song?** We made eight rhythms with five hits in a bar of 16 steps, played eight bars of each, and gave a program only the times of the close passes. It had to say which rhythm it was. Guessing gives 1 in 8, or 13%. With shots on the rhythm and mixed speeds it got 11% for the middle player and 18% for the edge player. With one speed it was 33% and 17%, and with shots that cross the middle in rhythm 51% and 14%. The moments of the shots themselves would have given it away every time. With 25 bars the program was still guessing for the middle player (12% with mixed speeds), but at the edge it got 41%. So the player of 2016 may well be right. For somebody near the middle, what flew past could hardly be told apart ([our model](#how-our-numbers-were-made), after the [review of May 2016](https://steamcommunity.com/id/lostemple/recommended/247140/)).

### Who can use the beat?

Should one fire early, then? We expected so. To test it, we let the players dance. Each may take only one quick step per beat, at a moment that they choose once for the whole song. The numbers are bullets that hit, for each 100 shots.

| When shots are fired | Middle player: moment left to chance | Best moment | Edge player: moment left to chance | Best moment | Source |
| --- | --- | --- | --- | --- | --- |
| At random moments | 1.4 | 1.5 | 7.2 | 7.6 | [our model](#how-our-numbers-were-made) |
| On the beat, mixed speeds | 1.8 | **0.5** | 7.8 | **2.9** | [our model](#how-our-numbers-were-made) |
| On the beat, one speed | 1.7 | **0.3** | 8.1 | **2.4** | [our model](#how-our-numbers-were-made) |
| On the beat, 2 or 3 whole beats | 1.8 | **0.6** | 7.6 | **3.1** | [our model](#how-our-numbers-were-made) |
| Crossing the middle on the beat | 1.9 | 1.2 | 7.6 | 7.8 | [our model](#how-our-numbers-were-made) |
| At the player's distance on the beat | 1.0 | 0.9 | 7.9 | 5.3 | [our model](#how-our-numbers-were-made) |

- **We were wrong.** Shots that leave on the beat can be danced to, although the danger itself comes at any time. Those that cross the middle on the beat hardly can ([our model](#how-our-numbers-were-made)).
- **What counts is when you learn of a shot, not when it arrives.** With shots on the beat the best moment is always the same: 0.2 seconds later, as soon as the new shot has been seen. One step then answers everything that is in the air. A step that comes 0.05 seconds too early is among the worst moments (3.7 and 9.0), because it knows nothing of the newest shot, and the next step is half a second away ([our model](#how-our-numbers-were-made)). Time helps as well. If each shot shows itself a whole beat before it leaves, hardly any moment for the step is bad ([demo](../../demos/the-beat-gets-lost-over-the-pond.html#step=10)).
- **Ears aren't needed for that, but regular shots are.** A player who steps right after each shot by eye does as well (0.4 and 3.1). If the shots come at random moments, the same habit is a disaster for the middle player (8.5) and no help at the edge (7.0), because then the steps are uneven as well. The song only says beforehand when the shot will come ([our model](#how-our-numbers-were-made)).
- **Looking alone is worse.** A player who steps when something threatens, or to get back to the middle, but at most once per beat, is hit by 1.6 and 4.1 per 100 shots fired on the beat. With one step in time it was 0.5 and 2.9 ([our model](#how-our-numbers-were-made)).

In the next demo you can hop yourself, and look for the best moment. The drops that hit are nearly always those that weren't seen yet at the last hop.

<div class="demo" data-demo="the-beat-gets-lost-over-the-pond" data-step="8" data-steps="7-10" markdown>

[Interactive demo: The beat gets lost over the pond, steps 7 to 10](../../demos/the-beat-gets-lost-over-the-pond.html#step=8&steps=7-10)

</div>

So the habit that all the tools of Soundodger share, to put the shot on the beat, is a good one. If the danger should also fall on the beat, choose speeds that need whole beats to the middle. That costs next to nothing of the good moment, and the program needn't know the song in advance. But it works only while the player is near the middle, unless the whole beats lead to where the player is at that moment. A hug or another thing to fetch can bring them there (our reading). In one player's level the hugs come "in sync with the melody" ([Stream #26](https://www.youtube.com/watch?v=PJaRo7P89LY)).

### Does it hold elsewhere?

We changed 37 settings, one at a time, with 60 songs for each number: tempo, travel time, reaction, bullets, cone, turning, enemies, aim, density, hit areas, caution, steps, the limit at the edge, two uneven rhythms, and shots that miss the beat.

- **The good moment stays.** With shots on the beat and mixed speeds, the best moment cuts the hits to 0.3 of the average for the middle player and to 0.4 for the edge player (medians). At the edge there are three cases in which it hardly works, because a bullet appears too close to answer: with a reaction of 0.3 seconds, with bullets twice as fast, and if the player may go to 0.95. In uneven rhythms a step 0.2 seconds after each sound works too ([our model](#how-our-numbers-were-made)).
- **Crossing the middle on the beat gives hardly any good moment**: 0.7 and 1.0 of the average. There is one large exception. If the way takes only 0.4 to 0.8 seconds, the middle player gets down from 20.6 to 3.1, because such a shot leaves close to the beat before. Fired on the beat, it's still better, from 13.7 to 1.0 ([our model](#how-our-numbers-were-made)).
- **Danger on the beat needs an easy pattern and a bold player.** At 90 beats a minute the middle player gets 88% on the beat with shots that cross the middle in time, and 87% with whole beats. With nine bullets, with twice as many shots, or if the player keeps 0.16 from every bullet instead of 0.12, it's 19 to 30% and 10 to 26%, because the player is pushed away from the middle. Larger hit areas alone change nothing here, since our players keep the same distance ([our model](#how-our-numbers-were-made)).
- **Sloppy timing spoils the good moment first.** If shots miss the beat by 0.03 seconds (standard deviation), the middle player has to step a little later and gets 1.0 where the average is 2.1. The edge player loses most of the gain, 6.9 against 7.9. So the tip in Blü's guide, to check every marker at half speed, is worth the time ([our model](#how-our-numbers-were-made), [Blü's guide](https://steamcommunity.com/sharedfiles/filedetails/?id=615908493)).

### How our numbers were made

A song has 128 beats, and each number in the two tables comes from 400 songs. The ring's first angle, the enemy of each shot and its travel time are drawn evenly. The five bullets leave at −30, −15, 0, 15 and 30 degrees from the line to the middle, and fly straight until they have crossed the arena. The clock runs in ticks of 0.025 seconds, from 4 seconds before the first beat to 4 seconds after the last. In each tick shots are fired, then the player chooses, then everything moves. Nearest approaches are worked out exactly. A bullet counts once, at its nearest approach: as a close pass under 0.15, as a hit under 0.04. A hit changes nothing. The player may go up to 0.8 from the middle, and knows the whole path of a bullet from 0.2 seconds after it's fired.

In the first table the players choose anew in each tick: stand still, or go 0.1, 0.25 or 0.5 in one of 16 directions (evenly spread, the first by lot, cut off at the limit), at a speed of 1.5 per second. The middle player may also go straight to the middle. Each goal is followed for 0.6 seconds, beginning one tick from now. It's safe if it keeps 0.12 from every known bullet. The middle player takes the safe goal nearest to the middle, the edge player the one nearest to where they are. If none is safe, both take the one that keeps the greatest distance. In the second table there's one choice per beat, from eight beats before the song: stand still, or 0.15 or 0.3 in one of 8 directions, at a speed of 3. The middle player may also go up to 0.3 towards the middle. Here a goal is followed for one beat and 0.1 seconds. "Left to chance" is the average over ten moments, a tenth of a beat apart. The best moment was chosen on other songs than those that gave the number. In the eight rhythms the hits lie 3-3-4-2-4, 4-4-4-2-2, 3-3-3-3-4, 1-3-4-4-4, 2-2-2-2-8, 6-2-4-2-2, 3-2-5-3-3 and 1-1-6-4-4 steps apart. The program compared the passes in each of the 16 steps with each rhythm, by correlation, once as they were and once at any shift. We give the better of the two results, each from 800 tries. A second program, with small steps of time in place of formulas and other random numbers, gave the same picture. Its shares on the beat lie within about 2 points of ours, and at the good moment with mixed speeds it got 0.3 and 3.4 hits instead of 0.5 and 2.9. A third program, written from this page alone, gives the first five rows of both tables again, with 60 songs for each number. At most it's 6 points off for the shares and 0.4 for the hits.

**What this can't say.** How people feel it. Eyes also see the flash at the rim, and ears hear the beat, so a level can seem in time although its dangers aren't. Our players know every path exactly, once they have seen a bullet. Real levels change speed, turning and patterns with the song, and Molinari's are made by ear. And the numbers of the real game aren't published, so ours are guesses that we varied.

## What the sources don't say

How loud a peak must be for Auto-Gen, over how long it measures, which pattern belongs to which peak and which enemy fires it. Whether a song gives the same level twice. Whether anything keeps a loud song possible: we found no limit, only the advice to choose or change the file. Why the second game left the mode out, in the maker's words. An interview with Molinari on Kinja, a site for users' blogs, lies behind a check for visitors, so we didn't read it.

## Versions

| Version | What changed | Source |
| --- | --- | --- |
| Soundodger, June 2013 | Web version with hand-made levels only (Developer) | [Launch trailer, June 2013](https://www.youtube.com/watch?v=_jVAVeUVN_g), [FAQ, 2013](https://steamcommunity.com/app/247140/discussions/0/792923683730646076/) |
| Soundodger+, October 2013 | Editor and Auto-Gen (Developer) | [Soundodger+ store page](https://store.steampowered.com/app/247140/Soundodger/), [FAQ, 2013](https://steamcommunity.com/app/247140/discussions/0/792923683730646076/) |
| Update of 9 December 2014 | Makers may set a difficulty from 1 to 100 by hand in the level's file (Developer) | [Update of December 2014](https://store.steampowered.com/news/app/247140/view/2912096327582405584) |
| Update of 6 March 2017 | Hug bullets, 19 levels mostly by players, decimals for turning and time (Developer) | [Update of March 2017](https://store.steampowered.com/news/app/247140/view/2912096327582405476), [DLC list](https://soundodger.com/dlc/) |
| Version 1.3, 30 June 2024 | Studio Bean becomes the publisher. The options menu is rebuilt. Left alone are faults that players "rely on for their levels to work" (Developer) | [Relaunch, 2024](https://store.steampowered.com/news/app/247140/view/6850618508611718600) |
| Soundodger 2, 0.1.3, November 2021 | A middle enemy, evenly spaced markers, clears, import of old levels (Developer) | [Update 0.1.3](https://store.steampowered.com/news/app/1400910/view/3128308348049373994) |
| 0.2.0, January 2022 | Turning made alike on all computers (Developer) | [Update 0.2.0](https://store.steampowered.com/news/app/1400910/view/3120432756096402324) |
| 0.2.6 (beta), April 2022 | New hit areas for all bullets. Old levels keep the old way in which gravity bends the paths (Developer) | [Update 0.2.6](https://store.steampowered.com/news/app/1400910/view/3206008758347936565) |
| 0.5.0, December 2022 | Bullets that bounce, and a dotted line that shows how the arena has turned (Developer) | [Update 0.5.0, video](https://www.youtube.com/watch?v=zUUz2G5Dh-o) |
| S4, 24 November 2026 | Eight more songs, mostly made by a club of players (Developer) | [Soundodger 2, S4, 2026](https://store.steampowered.com/news/app/1400910/view/683019270749160245) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Decide which moment should fall on the beat: when a shot is fired, or when it arrives. Fired in time, it gives players a regular moment at which they learn something new. If the danger should come in time too, use speeds that need whole beats, or attacks that strike everywhere at once after a warning | [`AUDIO-27`](../../specific/sound-and-music/README.md#AUDIO-27) and [`PLAT-26`](../../specific/platformer-levels/README.md#PLAT-26) are near | [Review, October 2014](https://steamcommunity.com/profiles/76561198016536762/recommended/247140/), [Soundodger 2, bullets](https://www.youtube.com/watch?v=nRcOOuCIiFw), and [our model](#how-our-numbers-were-made) |
| Test a pattern with players who dodge differently. A cure that worked for the one in the middle did nothing for the one at the edge | [`SBS-31`](../../general/search-based.md#SBS-31) and [`BUL-20`](../../specific/bullet-patterns/README.md#BUL-20) are near | [our model](#how-our-numbers-were-made), after the [review of October 2014](https://steamcommunity.com/profiles/76561198016536762/recommended/247140/) |
| If a program makes a level from people's own files, offer a setting for how hard it should be. Otherwise the loudness of the file decides, and people have to edit their music | [`TAX-40`](../../general/taxonomy.md#TAX-40), [`DESIGN-39`](../../specific/game-design/README.md#DESIGN-39) | [Question about Auto-Gen, 2014](https://steamcommunity.com/app/247140/discussions/0/630802344469221018/), [Steam forum, November 2014](https://steamcommunity.com/app/247140/discussions/0/617320628234735891/) |
| Loudness alone doesn't carry a song's character. If you have nothing else, tell players what the mode is for | [`PLAT-26`](../../specific/platformer-levels/README.md#PLAT-26), [`BUL-10`](../../specific/bullet-patterns/README.md#BUL-10) | [FAQ, 2013](https://steamcommunity.com/app/247140/discussions/0/792923683730646076/), [Review, September 2015](https://steamcommunity.com/id/HauntedFurret/recommended/247140/) |
| Let people open a generated level in the editor and go on from there | [`TAX-69`](../../general/taxonomy.md#TAX-69) | [Using your own music, 2013](https://steamcommunity.com/app/247140/discussions/0/792923683723407317/) |
| Make the hard version first and take away from it. Change the patterns, not only the number of bullets | [`BUL-6`](../../specific/bullet-patterns/README.md#BUL-6) | [Stream #32](https://www.youtube.com/watch?v=xLTTersyOhA) |
| Use an object that must be touched to show the way through a dense pattern | [Bullet patterns](../../specific/bullet-patterns/README.md): no rule yet. [`BUL-3`](../../specific/bullet-patterns/README.md#BUL-3) is near | [Update of March 2017](https://store.steampowered.com/news/app/247140/view/2912096327582405476), [Blü's guide](https://steamcommunity.com/sharedfiles/filedetails/?id=615908493) |
| If you repair a tool that people have built with for years, leave the faults that their work depends on | [`TAX-70`](../../general/taxonomy.md#TAX-70) | [Relaunch, 2024](https://store.steampowered.com/news/app/247140/view/6850618508611718600), [Update 0.2.6](https://store.steampowered.com/news/app/1400910/view/3206008758347936565) |

## Tutorials and further reading

- `5` [The Anatomy of a Shmup](https://www.gamedeveloper.com/design/the-anatomy-of-a-shmup) (Molinari, Gamasutra, now Game Developer, February 2010; Developer): what they wanted from shooting games three years before Soundodger, such as bullets that are always visible.
- `4` [Soundodger+ editor tutorials](https://soundodger.com/editor/) (Studio Bean; Developer): all five videos and a finished level to take apart.
- `4` [Soundodger 2 Sunday #26](https://www.youtube.com/watch?v=PJaRo7P89LY) (Molinari, stream, December 2022; Developer): Molinari plays the entries of a contest and says what works.
