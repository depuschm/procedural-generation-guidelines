# Untitled Goose Game: a pianist who watches you

Untitled Goose Game is a puzzle and stealth game in which the player is a horrible goose in an English village and steals what people need. House House, a studio of four in Melbourne, made it. It came out on 20 September 2019 ([Gameplay, 2021](https://gameplay.co/untitled-goose-game-music-sound-design/), [Wikipedia](https://en.wikipedia.org/wiki/Untitled_Goose_Game)). A solo piano comments on what the goose does: loud and fast in a chase, soft when somebody has noticed something, and otherwise not at all. The notes are by Claude Debussy. Dan Golding arranged and played them ([Golding, Gameplay, 2021](https://gameplay.co/untitled-goose-game-music-sound-design/), [album](https://dangolding.bandcamp.com/album/untitled-goose-game-original-soundtrack)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

The question of this page: how does finished music from about 1910 answer to a goose? In short:

- **Two performances, cut at the same places.** Each piece was played once with much energy and once with little, and both were cut into hundreds of parts of about half a second. The program goes through the parts in order. At the end of each it asks only: loud, soft or silent? ([Disseldorp, October 2019](https://www.gamedeveloper.com/design/behind-the-honk-an-i-untitled-goose-game-i-q-a), [Golding, Gameplay, 2021](https://gameplay.co/untitled-goose-game-music-sound-design/))
- **A mistake made the system.** People believed that the music of the first trailer reacted to the goose. It didn't. The film had been cut to the music. So the makers built what people thought they had seen ([Disseldorp, October 2019](https://www.gamedeveloper.com/design/behind-the-honk-an-i-untitled-goose-game-i-q-a)).
- **Short parts cure lateness and pass on every wobble.** In [our model](#how-short-is-short-enough) parts of half a second answer 97 of 100 chases within a second, and long phrases 22. But if the game's own judgement wavers, the music now jumps nearly five times as often as the scene changes.
- **No two performances are the same, and one still hears the same thing twice.** The number of possible performances has more than fifty digits. In [our model](#what-does-one-hear-twice), a quarter of the stretches heard in an hour have been there before, note for note and as loud.

A note on evidence. Nearly everything comes from two people, in interviews and one summary of a paper: Nico Disseldorp, whose code holds the logic of the music ([Halberstadt, A Sound Effect, 2019](https://www.asoundeffect.com/untitled-goose-game-sound/)), and Dan Golding (both Developer). Golding's longer article of 2021 in the Journal of Sound and Music in Games shows a check for visitors, and the robots file of The Verge bars us, so we read neither. Wikipedia cites both, and we say so where we use it. Nothing here comes from the game's files. *Our model* is a small program of our own, with numbers of our own for what a goose does.

Related pages have other answers. [Monkey Island 2](../monkey-island-2/README.md) and [Peggle 2](../peggle/README.md) wait for marked places. [NieR:Automata](../nier-automata/README.md) lets several versions run side by side. The drummer in [Ape Out](../ape-out/README.md) is made of patterns that a program chooses.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | House House, published by Panic. Windows, macOS and Nintendo Switch on 20 September 2019, PlayStation 4 and Xbox One on 17 December 2019. Music by Dan Golding, sound design by Em Halberstadt | [Wikipedia](https://en.wikipedia.org/wiki/Untitled_Goose_Game), [Disseldorp, February 2020](https://www.gamedeveloper.com/game-platforms/road-to-the-igf-house-house-s-i-untitled-goose-game-i-) |
| Generates | The performance, not the notes: which of two recordings of the next half second is played, or none ([sound and music](../../specific/sound-and-music/README.md), game bits in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers)) (Developer) | [Disseldorp, FMOD, 2019](https://www.fmod.com/blog/untitled-goose-game-interview) |
| When | During play, about twice a second while music sounds (the count is ours, from the length of the parts) | [Golding, Gameplay, 2021](https://gameplay.co/untitled-goose-game-music-sound-design/) |
| Seed | We found no source that names one, or any chance in the system. The player is what differs (our reading) | [Disseldorp, October 2019](https://www.gamedeveloper.com/design/behind-the-honk-an-i-untitled-goose-game-i-q-a) |
| Approach | Rules for playing composed and recorded material ([techniques](../../specific/sound-and-music/README.md#techniques)). Golding calls the performances "pre-recorded" and not generative, and sees the system as a kind of branching, perhaps finer than anybody had imagined (Developer) | [Golding, DiGRA Australia, 2020](https://digraa.org/wp-content/uploads/2020/01/DiGRAA_2020_paper_47.pdf) |

## Adopted references

- `7` [Honk!](https://gameplay.co/untitled-goose-game-music-sound-design/) (James Parkinson, podcast Gameplay, 19 August 2021, with a transcript; Developer: Golding and Halberstadt): the way from 26 long parts to 357 short ones, the three states, the tails, and why there is so much silence. **Start here.**
- `6` [Behind the HONK: An Untitled Goose Game Q&A](https://www.gamedeveloper.com/design/behind-the-honk-an-i-untitled-goose-game-i-q-a) (John Harris, Game Developer, 9 October 2019; Developer: Disseldorp): the clearest short account of the finished system.
- `6` [Interview: The sound of Untitled Goose Game](https://www.fmod.com/blog/untitled-goose-game-interview) (FMOD's blog, 21 October 2019; Developer: Disseldorp and Halberstadt): what is done in code and what in the audio engine, why solo piano, and how the parts got shorter.
- `5` [Finding Untitled Goose Game's dynamic music in the world of silent cinema](https://digraa.org/wp-content/uploads/2020/01/DiGRAA_2020_paper_47.pdf) (Dan Golding, DiGRA Australia 2020, a summary of two pages, PDF; Developer): silent film as the model, and the number of possible performances.
- `5` [Road to the IGF: House House's Untitled Goose Game](https://www.gamedeveloper.com/game-platforms/road-to-the-igf-house-house-s-i-untitled-goose-game-i-) (Joel Couture, Game Developer, 17 February 2020; Developer: Disseldorp): the trailer, and the tools behind the game.
- `5` [How Dan Golding created the score for the hilarious Untitled Goose Game](https://mixdownmag.com.au/features/dan-golding-untitled-goose-game/) (Mixdown; the page is dated 15 March 2024, the talk seems to be from 2020; Developer): how the job grew, and why funny music must be serious.
- `4` [Getting goosey with Debussy](https://www.gamedeveloper.com/audio/getting-goosey-with-debussy-creating-an-adaptive-score-for-i-untitled-goose-game-i-) (Chris Kerr, Game Developer, 24 September 2019): a report on Golding's interview with The Verge, with the states and one important quotation.
- `4` [Untitled Goose Game (Original Soundtrack)](https://dangolding.bandcamp.com/album/untitled-goose-game-original-soundtrack) (Dan Golding, released on 27 March 2020; Developer): the list of the Préludes, with the length of both versions.

## How it works

The table describes the game as released in 2019. Steps 1 to 4 were done before release, and steps 5 to 9 happen in play. The makers call the parts *stems*. We say *part*, because a stem is usually something else: one layer of a mix, as long as the piece.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Take music that already stops and starts.** The team chose Debussy's Préludes for solo piano. They sound a bit like silent film, "without being too corny or familiar (to most people)", and are in the public domain | [Composed material](../../specific/sound-and-music/README.md#AUDIO-6) | Developer | [Disseldorp, FMOD, 2019](https://www.fmod.com/blog/untitled-goose-game-interview), [October 2019](https://www.gamedeveloper.com/design/behind-the-honk-an-i-untitled-goose-game-i-q-a) |
| 2 | **Play each piece twice.** The high-energy version is more or less what one hears in a concert. For the low-energy one Golding played "a lot slower" and much quieter, and moved some notes to a lower register | [Change how it's performed](../../specific/sound-and-music/README.md#AUDIO-16) | Developer | [Golding, Gameplay, 2021](https://gameplay.co/untitled-goose-game-music-sound-design/) |
| 3 | **Cut both at the same places.** The first Prélude has about 357 parts. Part 211 of one version holds the same music as part 211 of the other, "just a different arrangement" | Two versions with one count | Developer | [Golding, Gameplay, 2021](https://gameplay.co/untitled-goose-game-music-sound-design/) |
| 4 | **Let each part ring out.** Every file goes on until its echo has died away. So the music may stop after any part, and it sounds as if somebody held down the pedal | [Tails over the seam](../../specific/sound-and-music/README.md#AUDIO-24) | Developer | [Golding, Gameplay, 2021](https://gameplay.co/untitled-goose-game-music-sound-design/) |
| 5 | **Judge the scene.** There are three states. In the highest, somebody chases the goose. In the middle one the world is aware of what the goose does, but nobody is after it. In the lowest, nothing of the kind | [Game state in, music rules out](../../specific/sound-and-music/README.md#AUDIO-7) | Developer | [Golding, Gameplay, 2021](https://gameplay.co/untitled-goose-game-music-sound-design/) |
| 6 | **At the end of a part, choose the version of the next.** While part 211 sounds, the game is "constantly checking" whether part 212 should be loud or soft. "At any given moment there are only two possible audio files that could play next" | Decide at every seam | Developer | [Golding, Gameplay, 2021](https://gameplay.co/untitled-goose-game-music-sound-design/), [Disseldorp, October 2019](https://www.gamedeveloper.com/design/behind-the-honk-an-i-untitled-goose-game-i-q-a) |
| 7 | **Or play nothing.** The third choice is to "wait for a while before playing more music" | Silence as a state | Developer | [Disseldorp, FMOD, 2019](https://www.fmod.com/blog/untitled-goose-game-interview) |
| 8 | **Start the part.** "All of the music logic is done in code". The program calls one event in FMOD, the audio engine, for the part that it needs next | Logic in the game, sound in the engine | Developer | [Disseldorp, FMOD, 2019](https://www.fmod.com/blog/untitled-goose-game-interview) |
| 9 | **Go on in order.** The parts are played one after another, from the first to the last. What happens after the last isn't told | A fixed sequence | Developer | [Golding, Gameplay, 2021](https://gameplay.co/untitled-goose-game-music-sound-design/) |

In the demo a hedgehog sneaks towards an owl's cake, and a tune of our own follows. Steps 2 to 7 take rows 2 to 7 and 9 of the table one after another, and step 8 shows why the parts are short. How the owl notices, and where the tune goes on after a silence, are ours:

<div class="demo" data-demo="loud-soft-or-silent" data-step="1" data-steps="1-8" markdown>

[Interactive demo: loud, soft or silent, steps 1 to 8](../../demos/loud-soft-or-silent.html#step=1&steps=1-8)

</div>

**Why two tempos don't collide.** The soft version is slower. On the album the five Préludes that come in both versions last 36% to 89% longer when they are soft (our sum, from the [track list](https://dangolding.bandcamp.com/album/untitled-goose-game-original-soundtrack), if those tracks are the whole soft versions). Two recordings with different tempos can't run side by side. These needn't, because only one sounds at a time. What they share isn't a clock but a count. Golding, as reported: "they're not the same length, even though they're the same musical length" ([Kerr, 2019](https://www.gamedeveloper.com/audio/getting-goosey-with-debussy-creating-an-adaptive-score-for-i-untitled-goose-game-i-)). NieR:Automata has its versions on one timeline, so its calm version [can't be slower](../nier-automata/README.md#how-it-works). Here it can (our comparison).

**Why a piano.** A struck string dies away by itself. If the next part comes, the old tail lies under it, as with the pedal down. If none comes, the music has simply stopped. Disseldorp thinks that the system "probably wouldn't have worked otherwise" ([FMOD, 2019](https://www.fmod.com/blog/untitled-goose-game-interview)). With strings or voices, whose notes are held, a cut would be easier to hear (our remark).

**Which Préludes.** The album has *Minstrels*, *Les collines d'Anacapri* and *La sérénade interrompue* from the first book, and *Hommage à S. Pickwick Esq.*, *Feux d'artifice* and *Bruyères* from the second. *Bruyères* is there only once, with the word "Menu" ([album](https://dangolding.bandcamp.com/album/untitled-goose-game-original-soundtrack)). Which piece belongs to which part of the village isn't told in what we read.

## From a misreading to a system

| When | What happened | Source |
| --- | --- | --- |
| 2016 and 2017 | The game's first music is a radio that the goose can carry off. It plays royalty-free placeholders (Developer) | [Disseldorp, FMOD, 2019](https://www.fmod.com/blog/untitled-goose-game-interview) |
| Before October 2017 | For the radio in the trailer the team wants a piece that Disseldorp had found funny while working: Prélude no. 12 of the first book, *Minstrels*. The composition is free, recordings mostly aren't, so Golding is asked for a new one (Developer) | [Golding, Gameplay, 2021](https://gameplay.co/untitled-goose-game-music-sound-design/), [Disseldorp, February 2020](https://www.gamedeveloper.com/game-platforms/road-to-the-igf-house-house-s-i-untitled-goose-game-i-) |
| October 2017 | The trailer appears. Jake Strasser, who comes from film, has cut it to the beats of the music. Many comments praise music that reacts to the goose (Developer; the month: Wiki) | [Golding, Gameplay, 2021](https://gameplay.co/untitled-goose-game-music-sound-design/), [Wikipedia](https://en.wikipedia.org/wiki/Untitled_Goose_Game) |
| A couple of weeks later | All decide to make it true. None of them has worked on such music before (Developer) | [Golding, Gameplay, 2021](https://gameplay.co/untitled-goose-game-music-sound-design/) |
| First try | *Minstrels* in about 26 parts. One can last 11 seconds. It answers only in its first second, and then it "bulldozes through the micro narratives of each moment" (Developer) | [Golding, Gameplay, 2021](https://gameplay.co/untitled-goose-game-music-sound-design/) |
| Then | A second, softer performance, and smaller parts along the phrases of the music (Developer) | [Golding, Gameplay, 2021](https://gameplay.co/untitled-goose-game-music-sound-design/) |
| At last | A folder called "radical experiments". The audio program cuts by the beat, and no longer by the phrase (the last words are our reading). That it "didn't sound completely awful" was "a miracle" (Developer) | [Golding, Gameplay, 2021](https://gameplay.co/untitled-goose-game-music-sound-design/) |
| "relatively late in production" | The music goes into the game. The other sounds are already there, so the team leaves long stretches without music (Developer) | [Disseldorp, FMOD, 2019](https://www.fmod.com/blog/untitled-goose-game-interview) |

So the careful cuts along the phrases lost to a blind cut on the beat. Disseldorp tells why the parts got shorter: with the system running "we realized that it could feel more responsive if the music was cut into smaller chunks" ([FMOD, 2019](https://www.fmod.com/blog/untitled-goose-game-interview)). Golding speaks elsewhere of "a lot of dead ends" and doesn't say which ([Mixdown](https://mixdownmag.com.au/features/dan-golding-untitled-goose-game/)).

**Silence was the studio's idea.** Golding would "put music in everywhere" and gives House House the credit for restraint ([Gameplay, 2021](https://gameplay.co/untitled-goose-game-music-sound-design/)). Halberstadt made the other sounds: footsteps from a rubber glove, and perhaps 160 props that are picked up, dropped and dragged. Halberstadt calls the room that this music leaves "pretty unique", unlike games that are covered in music all the way through ([Gameplay, 2021](https://gameplay.co/untitled-goose-game-music-sound-design/), [Disseldorp, October 2019](https://www.gamedeveloper.com/design/behind-the-honk-an-i-untitled-goose-game-i-q-a)).

**The other way round.** In July 2022 musicians of Orchestra Victoria accompanied the game in a cinema in Melbourne, with a piano and an arrangement for chamber ensemble, and were to react live to the player. Golding: "we no longer have to simulate it – we have the real thing" ([ACMI, June 2022](https://www.acmi.net.au/about/media/media-releases/world-premiere-live-concert-performance-of-untitled-Goose-Game/), [ACMI, event](https://www.acmi.net.au/whats-on/untitled-goose-game-live/)). We found no report on how they agreed when to change.

## What people hear, and what is there

- **What the rule does.** The reviewer Ricky Berg wrote on the day of release that the music tells "if a townsperson is aware of you or not" ([Nintendo Wire, 2019](https://nintendowire.com/news/2019/09/20/review-untitled-goose-game/), Observed). That is step 5, as a player hears it.
- **More than the rule does.** Interviewer John Harris praised how the music will "delay beats in search of the perfect time to add a note of punctuation", and how it sounds triumphant after a theft ([Game Developer, October 2019](https://www.gamedeveloper.com/design/behind-the-honk-an-i-untitled-goose-game-i-q-a), Observed). Disseldorp's answer names no such search: only loud, soft or silent, at every seam. We take it that the rest is Debussy, whose piece has pauses and jumps of its own.
- **Golding knows this effect.** Players read more agreement into picture and music "than is intentional", and Golding calls that "a vital lesson for composers of dynamic music" ([DiGRA Australia, 2020](https://digraa.org/wp-content/uploads/2020/01/DiGRAA_2020_paper_47.pdf)). The trailer was the first case of it.

## How short is short enough?

The makers say that shorter parts answer faster. They don't say what that costs, or whether anything keeps the music from flickering when somebody sees the goose, loses it and sees it again. We made a small model for that. It isn't the game. Calm scenes, scenes in which somebody has noticed something, and chases follow each other, for 20, 8 and 10 seconds on average. The program doesn't see the scene but a signal. In the model the signal sometimes *slips*: about every 4 seconds it is one level off, for 0.4 seconds on average. A loud part lasts 0.42 seconds, a soft one 1.6 times as long. The slips are our guess, and [the table of guesses](#which-guesses-matter) takes them away again.

A chase counts as answered if the loud version sounds within a second of its start. *Wrong* is the share of all time in which the music isn't what the scene asks for. The scene itself changes 4.8 times a minute.

| Length of a loud part | No slips: answered within 1 second | No slips: wrong | With slips: answered | With slips: changes a minute | With slips: wrong | Source |
| --- | --- | --- | --- | --- | --- | --- |
| 26 uneven phrases, 0.6 to 11 seconds | 36% | 24% | 22% | 6.4 | 52% | [our model](#how-our-numbers-were-made) |
| 3 seconds | 42% | 11% | 31% | 10.1 | 39% | [our model](#how-our-numbers-were-made) |
| 1.5 seconds | 57% | 5.6% | 51% | 14.6 | 28% | [our model](#how-our-numbers-were-made) |
| 0.84 seconds | 81% | 3.1% | 77% | 18.7 | 20% | [our model](#how-our-numbers-were-made) |
| **0.42 seconds** | 99.8% | 1.6% | 97% | 23.2 | 14% | [our model](#how-our-numbers-were-made) |
| 0.21 seconds | 99.9% | 0.8% | 99% | 26.6 | 11% | [our model](#how-our-numbers-were-made) |

**Golding's complaint comes out.** With 26 phrases, a quarter of all chases are over before the loud version has begun, even without slips. Half a second is short enough. Halving it again gains almost nothing for chases ([our model](#how-our-numbers-were-made)).

**The price is restlessness.** With slips, short parts change 23 times a minute where the scene changes 5 times. Long parts miss most slips, because they look at the signal only at their end ([our model](#how-our-numbers-were-made)).

**But long parts don't help against slips either.** We had expected that slips would drown in them. In silence there is no part that must end first, so the program listens all the time, and each slip starts a whole phrase. Without slips in calm scenes the time that is wrong falls from 52% to 25% for the 26 phrases ([our model](#how-our-numbers-were-made)).

### What calms it down?

All rows have parts of 0.42 seconds and slips. Each rule uses only what the signal has shown so far, which the program knows.

| Rule | Chases answered within 1 second | Never answered | Changes a minute | Wrong | Source |
| --- | --- | --- | --- | --- | --- |
| **Follow the signal** at every seam | 97% | 0.3% | 23.2 | 14% | [our model](#how-our-numbers-were-made) |
| **Look for a moment**: change only if the signal has shown the same thing for 0.3 seconds | 90% | 1.0% | 13.2 | 12% | [our model](#how-our-numbers-were-made) |
| The same with 0.5 seconds | 71% | 1.7% | 9.6 | 12% | [our model](#how-our-numbers-were-made) |
| **Stay**: after a change, no other for 1 second | 93% | 0.6% | 18.9 | 19% | [our model](#how-our-numbers-were-made) |
| The same for 2 seconds | 80% | 1.1% | 15.2 | 23% | [our model](#how-our-numbers-were-made) |
| **Up at once, down late**: play the highest level of the last second | 99.8% | 0.2% | 16.9 | 26% | [our model](#how-our-numbers-were-made) |
| The same for 2 seconds | 99.8% | 0.2% | 12.9 | 38% | [our model](#how-our-numbers-were-made) |

**A short look beats a long stay.** Staying put for two seconds forbids quick changes, and with them the correction of a mistake. Whatever slip the program has just followed now lasts at least two seconds. That the slips are to blame shows without them: then *stay* is wrong only 1.9% of the time. To get down to 13 changes a minute, *stay* needs two and a half seconds. Then it answers 72% of the chases and is wrong 26% of the time. The short look has 90% and 12% ([our model](#how-our-numbers-were-made)). All this holds because the first sign of a change may be a slip. If a signal only flutters after a true change, staying put is the better rule ([demo](../../demos/giraffe-no-a-tree.html#step=4)).

**Up at once, down late eats the silence.** We had expected this rule to win everywhere, because it never lets a chase wait. It does answer best. But every slip in a calm scene now brings a second or two of music, and music fills 67% or 76% of the time in place of the 48% that the scenes ask for. If the signal never slips while all is calm, this rule is a good one: 7.9 changes a minute, and 9% wrong ([our model](#how-our-numbers-were-made)). So one has to know when the signal slips before one picks a cure.

**What else could calm it?** We asked that in a demo with only two states: a meerkat raises a flag, and somebody has to believe it or not. A running mean of the flag does better than a look, because it takes a mistake back at once. How long to wait follows from the slips: about as long as one slip if there are three in a typical state, and twice as long if there are seven ([demo](../../demos/giraffe-no-a-tree.html#step=6)).

<div class="demo" data-demo="giraffe-no-a-tree" data-step="4" data-steps="1-6" markdown>

[Interactive demo: Giraffe! No, a tree, steps 1 to 6](../../demos/giraffe-no-a-tree.html#step=4&steps=1-6)

</div>

### Which guesses matter?

One guess is changed at a time. *Follow* and *look* are the first two rules of the last table.

| What is changed | Follow: answered | Follow: changes | Follow: wrong | Look 0.3 s: answered | Look: changes | Look: wrong | Source |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **Nothing** | 97% | 23.2 | 14% | 90% | 13.2 | 12% | [our model](#how-our-numbers-were-made) |
| The signal never slips | 99.8% | 4.8 | 1.6% | 99% | 4.8 | 4.0% | [our model](#how-our-numbers-were-made) |
| It never slips while all is calm | 97% | 10.8 | 5.0% | 91% | 7.4 | 6.4% | [our model](#how-our-numbers-were-made) |
| It slips every 8 seconds | 98% | 14.8 | 8.3% | 95% | 9.3 | 8.1% | [our model](#how-our-numbers-were-made) |
| It slips every 2 seconds | 94% | 36.0 | 24% | 82% | 19.1 | 19% | [our model](#how-our-numbers-were-made) |
| Slips last 0.15 seconds | 98% | 21.0 | 11% | 92% | 7.1 | 5.9% | [our model](#how-our-numbers-were-made) |
| Slips last 1 second | 96% | 22.8 | 23% | 89% | 17.0 | 23% | [our model](#how-our-numbers-were-made) |
| All scenes half as long | 96% | 26.6 | 15% | 89% | 16.7 | 15% | [our model](#how-our-numbers-were-made) |
| All scenes twice as long | 97% | 21.4 | 14% | 91% | 11.3 | 10% | [our model](#how-our-numbers-were-made) |
| Scenes of very uneven length | 95% | 23.1 | 14% | 86% | 12.9 | 12% | [our model](#how-our-numbers-were-made) |
| Scenes of nearly even length | 97% | 23.1 | 14% | 91% | 13.2 | 12% | [our model](#how-our-numbers-were-made) |
| Every chase begins and ends with somebody noticing | 96% | 22.8 | 14% | 88% | 13.0 | 12% | [our model](#how-our-numbers-were-made) |
| Soft parts as short as loud ones | 99% | 25.0 | 12% | 94% | 13.8 | 11% | [our model](#how-our-numbers-were-made) |
| Soft parts 1.9 times as long | 96% | 22.4 | 16% | 82% | 12.9 | 13% | [our model](#how-our-numbers-were-made) |
| In silence, the program looks only every 2 seconds | 80% | 12.4 | 11% | 69% | 8.1 | 11% | [our model](#how-our-numbers-were-made) |

How long the scenes last hardly matters, as far as we changed it. What the signal is like decides. If it doesn't slip, there's nothing to repair, and the short look only costs time. A look catches only slips that are shorter than itself, and it makes many answers one part later. So it pays against short slips and hardly against long ones ([our model](#how-our-numbers-were-made)). That is so because the look stayed at 0.3 seconds. In the demo with two states a patience that is fitted to longer states gains a lot: 8.6 seconds of 100 are wrong with the usual ones, and 6.2 if they last twice as long ([demo](../../demos/giraffe-no-a-tree.html#step=6)).

Does the real signal slip? We don't know. Disseldorp says that the villagers have "very limited vision", which speaks for it, and "very discrete AI states", which speaks against it ([February 2020](https://www.gamedeveloper.com/game-platforms/road-to-the-igf-house-house-s-i-untitled-goose-game-i-)). If a villager who has seen the goose stays suspicious for a while, the calm is made there, and the music can follow at once (our conclusion).

The last row is a guess at "wait for a while". If the wait can't be cut short, it takes away much of what the short parts gave, because more than a quarter of all chases in the model begin out of a calm scene.

## What does one hear twice?

Golding has named large numbers, and so has the press. They don't agree.

| Who | The number | What we get from it | Source |
| --- | --- | --- | --- |
| Golding, February 2020 | "a theoretical minimum" of 10 to the power of 52 performances of each piece | Two choices at each of 173 seams | [DiGRA Australia, 2020](https://digraa.org/wp-content/uploads/2020/01/DiGRAA_2020_paper_47.pdf) |
| Golding, August 2021 | For *Minstrels* "60 zeros or something" | 199 seams, near the 196 parts of the smallest Prélude by [Wikipedia](https://en.wikipedia.org/wiki/Untitled_Goose_Game). Two choices for each of 357 parts give a 3 with 107 zeros | [Gameplay, 2021](https://gameplay.co/untitled-goose-game-music-sound-design/) |
| Golding, August 2021 | One new performance every second since the Big Bang, and we'd be "a quarter of the way through" | About 2 followed by 18 zeros, or 61 seams | [Gameplay, 2021](https://gameplay.co/untitled-goose-game-music-sound-design/) |
| Byteside, October 2020 | "hundreds of thousands of possible combinations" | 18 seams | [Byteside, 2020](https://www.byteside.com/2020/10/dan-golding-untitled-goose-game-aria-interview/) |

Silence isn't in our sums. With it the numbers grow. No source shows how its number was worked out, and Golding says that it came from "maths people" ([Gameplay, 2021](https://gameplay.co/untitled-goose-game-music-sound-design/)). For the claim it makes no difference: "To say that no player will hear the same performance is an understatement" ([DiGRA Australia, 2020](https://digraa.org/wp-content/uploads/2020/01/DiGRAA_2020_paper_47.pdf)). That is true, and says little. But a listener hardly compares whole performances. What one can recognise is a stretch (our assumption), and all stretches come in the same order, because the parts do.

So we counted stretches. A listener in our model spends 20 minutes or an hour with one Prélude of 357 parts. (By a reviewer's account a first run takes an hour or two, and there are five areas ([PC Gamer, 2019](https://www.pcgamer.com/untitled-goose-game-review/), [Gameplay, 2021](https://gameplay.co/untitled-goose-game-music-sound-design/)).) A *stretch* is eight parts without a pause, three and a half seconds of loud music. It counts as heard before if the same eight parts came earlier in the same versions. We changed what happens after a silence, because no source tells it.

| After a silence the music | Parts never heard in 20 minutes | The most frequent part comes | Stretches heard before, in 20 minutes | in an hour | Source |
| --- | --- | --- | --- | --- | --- |
| **goes on** where it stopped | none | 4 times | 9% | 25% | [our model](#how-our-numbers-were-made) |
| begins again | 70% | 173 times | 37% | 52% | [our model](#how-our-numbers-were-made) |
| has gone on unheard | 1% | 7 times | 10% | 25% | [our model](#how-our-numbers-were-made) |
| goes on, with the short look | none | 4 times | 14% | 37% | [our model](#how-our-numbers-were-made) |
| begins again, with the short look | 67% | 97 times | 47% | 61% | [our model](#how-our-numbers-were-made) |
| goes on, and the signal never slips | none | 3 or 4 times | 22% | 51% | [our model](#how-our-numbers-were-made) |
| begins again, and the signal never slips | 62% | 32 times | 57% | 72% | [our model](#how-our-numbers-were-made) |

**Where the music goes on matters more than how many ways there are.** If it began again after each silence, about two thirds of the Prélude would stay unheard for 20 minutes, and the first bars would come all the time. With 425 parts, and so with far more possible performances, it's 72%. With 196 it's 40% (both with the short look; the numbers of parts are the largest and the smallest in [Wikipedia](https://en.wikipedia.org/wiki/Untitled_Goose_Game)). Disseldorp's word is "pause" ([February 2020](https://www.gamedeveloper.com/game-platforms/road-to-the-igf-house-house-s-i-untitled-goose-game-i-)), which sounds like going on. But it isn't said outright.

**The restlessness is the variety.** This we hadn't thought of. Every version of every part is always the same recording. The same stretch sounds different only if the energy changes at another place. So whatever calms the music makes it repeat itself: 9% with slips, 14% with the short look, 22% with a perfect signal ([our model](#how-our-numbers-were-made)). A third performance would help against that (our conclusion, not counted).

**The size of the stretch is ours.** With four parts in place of eight, and the short look, 26% are heard before in 20 minutes, and with sixteen 4%. If only the notes count and not how loudly they are played, everything after the first time through is a repeat. In our model the first time through takes about six minutes of play ([our model](#how-our-numbers-were-made)).

## Where the accounts differ

- **How long is a part?** "I think it is actually every beat", says Golding ([Gameplay, 2021](https://gameplay.co/untitled-goose-game-music-sound-design/)). Disseldorp says "about two beats" ([October 2019](https://www.gamedeveloper.com/design/behind-the-honk-an-i-untitled-goose-game-i-q-a)), and so does [Byteside](https://www.byteside.com/2020/10/dan-golding-untitled-goose-game-aria-interview/). It may only be a question of what one calls a beat. *Minstrels* lasts 2:27 on the [album](https://dangolding.bandcamp.com/album/untitled-goose-game-original-soundtrack). Divided into 357 parts, that is 0.41 seconds each. The transcript of the podcast has "four hundredths of a second", surely meant as four tenths. Wikipedia writes of sections of a "few" seconds, which fits the first try but not the finished game ([Wikipedia](https://en.wikipedia.org/wiki/Untitled_Goose_Game)).
- **How many are there?** About 357 for the first Prélude ([Gameplay, 2021](https://gameplay.co/untitled-goose-game-music-sound-design/)), "hundreds" for each version ([Disseldorp, October 2019](https://www.gamedeveloper.com/design/behind-the-honk-an-i-untitled-goose-game-i-q-a)), 196 to 425 for each Prélude, as Wikipedia has it from Golding's article and The Verge ([Wikipedia](https://en.wikipedia.org/wiki/Untitled_Goose_Game)), "more than 400" in the whole game ([Byteside, 2020](https://www.byteside.com/2020/10/dan-golding-untitled-goose-game-aria-interview/)). The last can't be right if the others are.
- **What starts the soft version?** Somebody is aware of the goose ([Golding, 2021](https://gameplay.co/untitled-goose-game-music-sound-design/)). Or the goose is planning something ([Kerr, 2019](https://www.gamedeveloper.com/audio/getting-goosey-with-debussy-creating-an-adaptive-score-for-i-untitled-goose-game-i-)). Or it "starts to move" ([Byteside, 2020](https://www.byteside.com/2020/10/dan-golding-untitled-goose-game-aria-interview/)). We follow Golding, whose account is the most exact and the latest.
- **Six Préludes or five?** Six are named everywhere. Golding counts one and "four other Preludes in the game - five, sorry, that use the same system" ([Gameplay, 2021](https://gameplay.co/untitled-goose-game-music-sound-design/)). On the album only five have two versions ([album](https://dangolding.bandcamp.com/album/untitled-goose-game-original-soundtrack)).

## Versions

| Version | What changed for the music | Source |
| --- | --- | --- |
| Trailer, October 2017 | One performance of *Minstrels*, not reactive | [Disseldorp, February 2020](https://www.gamedeveloper.com/game-platforms/road-to-the-igf-house-house-s-i-untitled-goose-game-i-), [Wikipedia](https://en.wikipedia.org/wiki/Untitled_Goose_Game) |
| Release, September 2019 | The system of the steps above | [Disseldorp, October 2019](https://www.gamedeveloper.com/design/behind-the-honk-an-i-untitled-goose-game-i-q-a) |
| 1.1.0 | A mode for two geese. How the music treats two isn't told. The list of changes up to 1.1.4 doesn't mention music at all | [Version history](https://goose.game/history/) |
| Album, March 2020 | The loud versions, then the soft ones, and two pieces of Golding's own | [Album](https://dangolding.bandcamp.com/album/untitled-goose-game-original-soundtrack), [Byteside, 2020](https://www.byteside.com/2020/10/dan-golding-untitled-goose-game-aria-interview/) |
| Vinyl, announced in July 2020 | Two grooves side by side. Where the needle lands decides whether it's calm or excited | [PC Gamer, July 2020](https://www.pcgamer.com/untitled-goose-game-vinyl-soundtrack-has-a-neat-trick-up-its-sleeve/), [Byteside, 2020](https://www.byteside.com/2020/10/dan-golding-untitled-goose-game-aria-interview/) |

## What the sources don't say

In what we could read we found nothing on how the game works out "aware", whether the state is held for a while, how long a silence lasts and whether a chase can end it, where the music goes on after it, and what happens after the last part. We don't know which instrument Golding played. The album says only that it was recorded "at my place" ([album](https://dangolding.bandcamp.com/album/untitled-goose-game-original-soundtrack)). Nobody says how much of the time music sounds, or whether players were asked. The makers name no fault of the finished system.

**And the waddle?** The same question could be asked of the goose's walk. We found only this: the animation was made in Blender ([Disseldorp, February 2020](https://www.gamedeveloper.com/game-platforms/road-to-the-igf-house-house-s-i-untitled-goose-game-i-)), the team watched a Dutch troop of geese that march through towns ([GamesRadar, February 2019](https://www.gamesradar.com/untitled-goose-game-preview/)), and steering takes a little attention on purpose, "like 1 percent QWOP", after a game in which walking is nearly impossible ([Disseldorp, October 2019](https://www.gamedeveloper.com/design/behind-the-honk-an-i-untitled-goose-game-i-q-a)). Whether any of the walk is worked out during play isn't told.

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Judge in the running game how long the music may take to answer, and cut until it feels right. Here a blind cut on the beat won over careful cuts along the phrases | [`AUDIO-20`](../../specific/sound-and-music/README.md#AUDIO-20) | [Disseldorp, FMOD, 2019](https://www.fmod.com/blog/untitled-goose-game-interview), [Golding, 2021](https://gameplay.co/untitled-goose-game-music-sound-design/) |
| If two versions should differ in tempo, give them the same count of parts, and play only one at a time. One tempo is needed only when they run side by side (the second sentence is ours) | [`AUDIO-39`](../../specific/sound-and-music/README.md#AUDIO-39) asks for one tempo | [Golding, 2021](https://gameplay.co/untitled-goose-game-music-sound-design/), [Kerr, 2019](https://www.gamedeveloper.com/audio/getting-goosey-with-debussy-creating-an-adaptive-score-for-i-untitled-goose-game-i-) |
| Choose an instrument whose sound dies away by itself, and let each part ring out. Then the music can stop anywhere | [`AUDIO-24`](../../specific/sound-and-music/README.md#AUDIO-24) | [Golding, 2021](https://gameplay.co/untitled-goose-game-music-sound-design/), [Disseldorp, FMOD, 2019](https://www.fmod.com/blog/untitled-goose-game-interview) |
| Count silence as one of the states, so that music means something when it comes | [`AUDIO-54`](../../specific/sound-and-music/README.md#AUDIO-54) | [Golding, 2021](https://gameplay.co/untitled-goose-game-music-sound-design/), [Disseldorp, FMOD, 2019](https://www.fmod.com/blog/untitled-goose-game-interview) |
| Before music follows a signal at every beat, look at how often the signal wavers. A short second look costs less than a rule that forbids quick changes | [`AUDIO-7`](../../specific/sound-and-music/README.md#AUDIO-7) on what to send, and how steady it should be | [our model](#what-calms-it-down) |
| Count what listeners can recognise, not how many results are possible. Decide where the music goes on after a pause | [`TAX-6`](../../general/taxonomy.md#TAX-6), [`AUDIO-53`](../../specific/sound-and-music/README.md#AUDIO-53) | [our model](#what-does-one-hear-twice) |
| Read what people believe about your trailer. Their mistake may be a better plan than yours | [Game design](../../specific/game-design/README.md): no rule yet | [Disseldorp, February 2020](https://www.gamedeveloper.com/game-platforms/road-to-the-igf-house-house-s-i-untitled-goose-game-i-) |

## How our numbers were made

**Scenes.** It begins calm. After a calm scene, somebody notices something in 80 of 100 cases, and in the others a chase begins at once. After somebody has noticed, 60 of 100 scenes turn calm and 40 become a chase. After a chase, 70 go back to noticing and 30 to calm. A calm scene lasts 20 seconds on average, noticing 8, a chase 10. Each length is the sum of two random waits with half that average (exponential ones: at every moment the end is equally likely). *Very uneven* takes one such wait, *nearly even* the sum of six.

**The signal** shows the scene. Within a scene, after a random wait with an average of 4 seconds, it slips. From calm and from a chase it slips to noticing, from noticing to either side by lot. It comes back after a random time with an average of 0.4 seconds, or when the scene ends. A new scene begins without a slip.

**The music.** A loud part lasts 0.42 seconds (150 seconds divided by 357), a soft one 1.6 times as long, which is the ratio of all soft to all loud tracks on the [album](https://dangolding.bandcamp.com/album/untitled-goose-game-original-soundtrack). While a part sounds, the program does nothing. At its end it decides, and the next part or the silence begins at once. In silence it decides all the time, except in the last row on guesses. The 26 phrases have lengths drawn evenly between 0.6 and 11 seconds, so that 26 of them fill two and a half minutes. A soft one is again 1.6 times as long.

**The rules.** *Look*: the signal must have shown the same level without a break for the given time up to now. Otherwise the version, or the silence, stays. *Stay*: until the given time has passed since the last change, nothing changes. After that the signal of that moment counts. *Up at once, down late*: the highest level that the signal has shown within the given time.

**What is counted.** *Answered within 1 second*: of all chases, those that are still going on when the loud version sounds, at most one second after their true start. If it sounds already, that counts as at once. *Never*: the chase ends first. *Changes*: every change between loud, soft and silent. *Wrong*: the time in which the version isn't the one for the true scene. Silence in a chase counts as much as music in a calm scene. That is a choice of ours, and a listener may mind one more than the other.

**What one hears twice.** The same world with parts of 0.42 seconds, cut into sessions of 20 or 60 minutes. Each begins with the first part and an empty memory. After the last part comes the first. *Begins again* holds after any silence, however short. *Has gone on unheard* moves the place by one part for every 0.42 seconds of silence, rounded down. A stretch is looked at when its eighth part begins. Stretches with a pause in them aren't counted. The percentages are means over the sessions.

**The big numbers.** For two choices at each seam, a number N belongs to as many seams as one must double 1 to get to N. For the age of the universe we took 13.8 billion years.

**Amount.** 4 million seconds of play for each row of each table. That is 3,333 sessions of 20 minutes, or 1,111 of an hour.

**Checks.** A second program in another language has no list of scenes. It steps through 500 moments a second and draws at each whether something changes. A third uses no random numbers at all. For *follow* it works out the exact shares from the chances of each change. Together the two repeat every row of every table. Shares lie at most 1 percentage point from the first program's, changes at most 0.1 a minute. The most frequent part comes 172 times in place of 173, the rest agrees.
