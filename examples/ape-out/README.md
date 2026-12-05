# Ape Out

Ape Out is a top-down action game by Gabe Cuzzillo, published by Devolver Digital for Windows and the Nintendo Switch on 28 February 2019. Bennett Foddy contributed to the art, and Maxi Boch made the music system and the sound design ([Wikipedia, Ape Out](https://en.wikipedia.org/wiki/Ape_Out)). A gorilla smashes its way out of captivity, through levels that Cuzzillo described in 2016 as procedural, with "a frenetic jazz soundtrack" ([Game Developer, 2016](https://www.gamedeveloper.com/design/road-to-the-student-igf-gabe-cuzzillo-s-i-ape-out-i-)). That soundtrack is a drummer simulated by the game, who improvises to what the player does, so that no two playthroughs sound the same ([MusicTech, 2019](https://musictech.com/features/interviews/ape-out-matt-boch-game-soundtrack/)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

Its generator is worth studying for three reasons. First, it splits the work in two. Machine learning made a large pool of drum patterns before release, and simple rules pick from that pool during play. Second, every pattern in the pool knows which others are most and least like it, so the music can change a little or a lot as play changes. Third, it shows how to make the music feel responsive when the next pattern can't start yet: the drummer hits the current one harder ([MusicTech, 2019](https://musictech.com/features/interviews/ape-out-matt-boch-game-soundtrack/)).

A note on evidence: the music system is described by Boch in an interview with MusicTech from April 2019, shortly after release (Developer). The article's writer adds some details of their own, such as that the levels are generated algorithmically. Cuzzillo called the levels procedural in an email interview in 2016, during development (Developer). No source found for this page explains how the levels themselves are made. Release facts and credits are from Wikipedia (Wiki).

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Gabe Cuzzillo, in Unity, with art by Bennett Foddy and the music system and sound design by Maxi Boch. A playable trailer in March 2017; release by Devolver Digital on 28 February 2019 for Windows and the Nintendo Switch | [Wikipedia, Ape Out](https://en.wikipedia.org/wiki/Ape_Out), [MusicTech, 2019](https://musictech.com/features/interviews/ape-out-matt-boch-game-soundtrack/) |
| Generates | The drum score of every level, played live ([sound and music](../../specific/sound-and-music/README.md), game bits in the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers)). The layout of each level and where enemies appear | [MusicTech, 2019](https://musictech.com/features/interviews/ape-out-matt-boch-game-soundtrack/), [Game Developer, 2016](https://www.gamedeveloper.com/design/road-to-the-student-igf-gabe-cuzzillo-s-i-ape-out-i-) |
| When | The drum patterns: before release, with a neural network. The score: during play, from moment to moment. Apart from the introduction of each level, nothing is scripted | [MusicTech, 2019](https://musictech.com/features/interviews/ape-out-matt-boch-game-soundtrack/) |
| Seed | No source describes a seed. Every player's soundtrack is unique to their playthrough | [MusicTech, 2019](https://musictech.com/features/interviews/ape-out-matt-boch-game-soundtrack/) |
| Approach | Rule-based selection from a pool of MIDI drum patterns, by intensity, density and similarity, played on a sampler with many versions of every hit. The pool was made with a variational autoencoder trained on performance data | [MusicTech, 2019](https://musictech.com/features/interviews/ape-out-matt-boch-game-soundtrack/), [machine learning](../../general/machine-learning.md) |
| Data-driven | Drum parts that Boch composed and sourced, and dozens of hours of patterns generated from existing performance data. Kits from sound libraries, Boch's own earlier recordings and software instruments | [MusicTech, 2019](https://musictech.com/features/interviews/ape-out-matt-boch-game-soundtrack/) |

## Adopted references

- `7` [Algorithms, apes and improv: the new world of reactive game music](https://musictech.com/features/interviews/ape-out-matt-boch-game-soundtrack/) (Will Betts, MusicTech, April 2019; Developer: interview with the game's sound designer): the drum system from the first prototype to release, the patterns made by a neural network, how they are chosen, how the drummer reacts to play, and the tools. **Start here.**
- `5` [Road to the Student IGF: Gabe Cuzzillo's Ape Out](https://www.gamedeveloper.com/design/road-to-the-student-igf-gabe-cuzzillo-s-i-ape-out-i-) (Chris Baker, Game Developer, February 2016; Developer: email interview): the game during development, with procedural levels, restricted visibility and a soundtrack of jazz drum solos.
- `5` [Ape Out](https://en.wikipedia.org/wiki/Ape_Out) (Wikipedia; Wiki): the release, the credits, and the game's chapters presented as jazz albums.

## How it works

The music system as Boch describes it for the released game of 2019, from the level the player is in down to a single drum hit.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | The level. Each chapter is presented as a jazz album, with an A and a B side, and each level as a track. The four albums are set in an office block, a container ship, a research laboratory and a zoo. The layout of a level, and so where enemies appear, differs each time the game is played, and Cuzzillo designed the levels. Boch's aim was a music system that would suit any fight the game might generate | [Sound and music: music](../../specific/sound-and-music/README.md#music) | Developer | [MusicTech, 2019](https://musictech.com/features/interviews/ape-out-matt-boch-game-soundtrack/), [Wikipedia, Ape Out](https://en.wikipedia.org/wiki/Ape_Out) |
| 2 | Why not loops. The first score was three drum solos and a cymbal for every kill. The playable trailer of 2017 used composed drum loops that repeated. A version with many loops and a system to pick them followed, but enough loops to sound reactive would have made the game too large and too slow to load | [Sound and music: music](../../specific/sound-and-music/README.md#music) | Developer | [MusicTech, 2019](https://musictech.com/features/interviews/ape-out-matt-boch-game-soundtrack/) |
| 3 | A sampler instead. The game plays MIDI on its own sampler, written in C# for Unity, with parts of the Audio Helm and SECTR assets. Every kit has seven velocity levels, with 12 recordings of each (round robins), so that repeated hits don't sound mechanical. The dozen or so kits came from sound libraries, Boch's own earlier recordings and software instruments; nothing new was recorded | [Sound and music: sound effects](../../specific/sound-and-music/README.md#sound-effects) | Developer | [MusicTech, 2019](https://musictech.com/features/interviews/ape-out-matt-boch-game-soundtrack/) |
| 4 | The pool of patterns, made before release. Boch composed and sourced drum parts at first. To get far more, Boch used a variational autoencoder, built with TensorFlow, to generate MIDI clips from existing performance data: dozens of hours of drumming. Python scripts prepared and cleaned the MIDI. Boch's estimate is that a player hears about one hundredth of the patterns in a playthrough | [Machine learning](../../general/machine-learning.md) | Developer | [MusicTech, 2019](https://musictech.com/features/interviews/ape-out-matt-boch-game-soundtrack/) |
| 5 | Choosing the next pattern. At first the game moved between clips at random. Boch then wrote an algorithm that steers the choice by intensity, density and similarity: every pattern knows which others are most like it and which least, so the drums can change in direct response to the player | [Sound and music: music](../../specific/sound-and-music/README.md#music) | Developer | [MusicTech, 2019](https://musictech.com/features/interviews/ape-out-matt-boch-game-soundtrack/) |
| 6 | Responding before the next pattern. The game can change the velocity of hits with the player's actions. When a new pattern can't start for a second or so, the remaining hits of the current one are played much harder | [Sound and music: music](../../specific/sound-and-music/README.md#music) | Developer | [MusicTech, 2019](https://musictech.com/features/interviews/ape-out-matt-boch-game-soundtrack/) |
| 7 | Reacting to events. When the player gets shot, the drummer stops for a couple of beats, then plays something different. In a long fight, the drummer stays on a similar motif until the level ends, the player is shot or the intensity falls. Each kill crashes a cymbal chosen by where the enemy was on screen, mapped onto a drum kit as the drummer sees it: a kill at the bottom left of the screen sounds an open hi-hat | [Sound and music: music](../../specific/sound-and-music/README.md#music) | Developer | [MusicTech, 2019](https://musictech.com/features/interviews/ape-out-matt-boch-game-soundtrack/) |
| 8 | The feel. At high intensity the drummer plays ahead of the beat, and at low intensity behind it, to unsettle the player in a fight. The team meant the most bombastic version of the score to be the one that a skilled player hears | [Sound and music: music](../../specific/sound-and-music/README.md#music) | Developer | [MusicTech, 2019](https://musictech.com/features/interviews/ape-out-matt-boch-game-soundtrack/) |
| 9 | Each album sounds different. Many choices in the first album follow the drum solos that Cuzzillo had chosen, and the first four levels mostly use a heavily compressed room microphone on a drum kit, for a live, garage feel. The office uses bucket drumming, then stomps and claps mixed with power tools and hammers once the player reaches the part under construction, with beats closer to rock and funk than to jazz | [Sound and music: music](../../specific/sound-and-music/README.md#music) | Developer | [MusicTech, 2019](https://musictech.com/features/interviews/ape-out-matt-boch-game-soundtrack/) |

The demo below follows [what Maxi Boch told MusicTech](https://musictech.com/features/interviews/ape-out-matt-boch-game-soundtrack/), with a pool of patterns, a fight and a kit of its own, and a simpler generator in place of the neural network. It shows a bar as a grid of hits, why a library of loops wasn't enough, the pool and each pattern's nearest and farthest neighbours, the fight as a curve of intensity, the choice of the next pattern at each bar line, harder hits before the next bar can start, the shot and the motif, kills mapped onto the kit, velocity levels and round robins, and playing ahead of or behind the beat. It can also play the drums through the browser.

<div class="demo" data-demo="drum-patterns" data-step="6" data-steps="1-11" markdown>

[Interactive demo: drum patterns picked bar by bar, steps 1 to 11](../../demos/drum-patterns.html#step=6&steps=1-11)

</div>

## Versions

| Version | What changed in generation | Source |
| --- | --- | --- |
| Student IGF finalist (2016) | Procedural levels and a soundtrack of jazz drum solos | [Game Developer, 2016](https://www.gamedeveloper.com/design/road-to-the-student-igf-gabe-cuzzillo-s-i-ape-out-i-) |
| Playable trailer (March 2017) | Composed drum loops that repeated, Boch's first version of the score | [MusicTech, 2019](https://musictech.com/features/interviews/ape-out-matt-boch-game-soundtrack/), [Wikipedia, Ape Out](https://en.wikipedia.org/wiki/Ape_Out) |
| Release (28 February 2019) | The sampler, the pool of generated patterns and the selection by intensity, density and similarity described above | [MusicTech, 2019](https://musictech.com/features/interviews/ape-out-matt-boch-game-soundtrack/), [Wikipedia, Ape Out](https://en.wikipedia.org/wiki/Ape_Out) |

## Lessons

What other generators can learn from this one. Lessons that no rule covers yet name the page they belong to.

| Lesson | Related rules | Source |
| --- | --- | --- |
| Build the score from written patterns and rules for choosing them when recorded loops can't cover enough situations | [`AUDIO-6`](../../specific/sound-and-music/README.md#AUDIO-6) | [MusicTech, 2019](https://musictech.com/features/interviews/ape-out-matt-boch-game-soundtrack/) |
| Use machine learning offline to enlarge a pool of material, trained on performances whose provenance you know, and clean up what it makes before it ships | [`ML-1`](../../general/machine-learning.md#ML-1), [`ML-4`](../../general/machine-learning.md#ML-4) | [MusicTech, 2019](https://musictech.com/features/interviews/ape-out-matt-boch-game-soundtrack/) |
| Drive the music from a few measures of play, such as intensity, and let the composer write the rules that use them | [`AUDIO-7`](../../specific/sound-and-music/README.md#AUDIO-7) | [MusicTech, 2019](https://musictech.com/features/interviews/ape-out-matt-boch-game-soundtrack/) |
| Index the pool by how alike its pieces are, so the music can move to a near or a distant pattern as play changes | [Sound and music](../../specific/sound-and-music/README.md): no rule yet | [MusicTech, 2019](https://musictech.com/features/interviews/ape-out-matt-boch-game-soundtrack/) |
| When the next piece can't start yet, respond within the current one, such as by playing its remaining hits harder | [`AUDIO-15`](../../specific/sound-and-music/README.md#AUDIO-15) | [MusicTech, 2019](https://musictech.com/features/interviews/ape-out-matt-boch-game-soundtrack/) |
| Record several versions of every hit at several strengths, so that repeated notes don't sound mechanical | [`AUDIO-4`](../../specific/sound-and-music/README.md#AUDIO-4) | [MusicTech, 2019](https://musictech.com/features/interviews/ape-out-matt-boch-game-soundtrack/) |
| Let the music tell players how well they are doing: the most bombastic score is the one a skilled player hears | [`AUDIO-12`](../../specific/sound-and-music/README.md#AUDIO-12) | [MusicTech, 2019](https://musictech.com/features/interviews/ape-out-matt-boch-game-soundtrack/) |
