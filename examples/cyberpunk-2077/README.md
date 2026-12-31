# Cyberpunk 2077: faces that talk in ten languages

Cyberpunk 2077 is a role-playing game with an open world, a city full of people who talk. The studio CD PROJEKT RED released it on 10 December 2020 ([CD PROJEKT RED, December 2020](https://www.cdprojekt.com/en/media/news/cyberpunk-2077-is-out-now/)), with voices in ten languages ([Holt, Engadget, October 2020](https://www.engadget.com/cyberpunk-2077-dialogue-language-lip-sync-artificial-intelligence-dubbing-154523977.html)). In 2023 there were eleven ([Radkevich in PC Gamer, June 2023](https://www.pcgamer.com/cyberpunk-2077s-massive-credits-roll-gets-even-bigger-with-the-addition-of-more-than-1600-voice-actors/)). The studio didn't record the actors' faces for it. A program makes the movement of lips, brows, eyes and neck from the recorded voice and the written line ([Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE)).

The program is JALI, short for Jaw and Lip Integration. Pif Edwards, Chris Landreth, Eugene Fiume and Karan Singh described it in a research paper at the University of Toronto in 2016, and in the same year a company was founded on it ([Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf), [Kalvapalle, U of T News, April 2021](https://www.utoronto.ca/news/u-t-startup-draws-ai-linguistics-power-facial-animation-video-games)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

This page asks why the studio didn't record faces, how a line of text and sound becomes a talking face, what people still do, and what nobody tells. In short:

- **There were too many lines.** The studio counts more than 80,000 lines and 11 languages ([below](#why-no-faces-were-recorded)).
- **Rules move the mouth. Learned models only find the sounds in the voice.** The paper lists the rules one by one ([below](#who-gives-way-to-whom)).
- **Two dials make a whisper or a shout.** One is for the jaw and one for the lips, and the voice turns both ([below](#two-dials-jaw-and-lips)).
- **For brows and blinks there's a talk with the idea and a patent with numbers.** Whether the game used those numbers isn't told ([below](#brows-blinks-looks-and-nods)).
- **The curves of neighbouring sounds overlap so much that the lips would hardly ever close.** In a small model of ours they close for 1.5% of all m, b and p. A rule that forces them shut mends that at once, and as long as every curve keeps a fixed length, the vowels beside them pay ([below](#who-closes-the-lips-a-small-model)).

**Terms.** A *phoneme* is a single sound of speech, such as the m in *move*. This page just says *sound*. A *viseme* is the shape of the mouth that belongs to one or more sounds. A *closer* is our word for m, b and p, the three sounds for which the lips must meet. A *rig* is the set of controls that moves a 3D face. *Facial capture* records the movement of a real face. A *key* is a point that an animator, or a program, sets on a curve of movement.

**A note on evidence.** Four kinds of sources speak here, and they aren't equally close to the game.

- **A talk by both sides.** Edwards and Landreth from JALI and Mateusz Popławski, the game's lead character technical director ([Holt, Engadget, October 2020](https://www.engadget.com/cyberpunk-2077-dialogue-language-lip-sync-artificial-intelligence-dubbing-154523977.html)), spoke together at SIGGRAPH 2020, before the release ([Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE)). It's the best source on the game. We read it as captions made by a machine, which garble names and some words, and checked them against a Russian transcript of the same talk ([Russian transcript of the talk, October 2020](https://habr.com/en/articles/525056/)). Only clear words are quoted.
- **Papers and patents by the makers.** They are more exact, but they describe a method, not the game. The paper is four years older than the game ([Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf)). The patent on brows and blinks was first filed in August 2020, four months before the release ([Edwards et al., patent on brows and blinks, 2022](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11488339)).
- **Others at the studio speak briefly:** Sebastian Kalemba on why, David Cordero Iglesias on famous faces, the localisation team on numbers ([Kalemba at 80 Level, October 2020](https://80.lv/articles/cyberpunk-2077-uses-jali-to-automate-facial-animation), [Cordero Iglesias at GamesRadar, March 2025](https://www.gamesradar.com/games/cyberpunk/a-cyberpunk-2077-phantom-liberty-cinematic-lead-endured-a-personal-nightmare-bringing-idris-elba-to-life-because-of-his-very-specific-eyebrows-how-he-moves-them-is-amazing/), [Nykopp and Szwed, GDC 2023, abstract](https://gdcvault.com/play/1029219/Localization-of-Cyberpunk-2077-Technology)).
- **Advertising.** A product page and university news praise a product ([JALI, product page, 2018](https://www.dgp.toronto.edu/~karan/jali/index.html), [Kalvapalle, U of T News, April 2021](https://www.utoronto.ca/news/u-t-startup-draws-ai-linguistics-power-facial-animation-video-games)). Such numbers are claims.

Related pages: [The Witcher 3](../the-witcher-3/README.md), by the same studio, generates cameras, gestures and looks for its dialogues. [Assassin's Creed Odyssey](../assassins-creed-odyssey/README.md) lets lips follow sounds as well. [FaceGen](../facegen/README.md) makes the face itself, not its movement. *Our own* marks sums and models of this page. Nothing here comes from the files of the game.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | CD PROJEKT RED, 10 December 2020, later with the expansion Phantom Liberty. JALI is a company that grew out of the University of Toronto, founded in 2016 (Official data, press) | [CD PROJEKT RED, December 2020](https://www.cdprojekt.com/en/media/news/cyberpunk-2077-is-out-now/), [Cordero Iglesias at GamesRadar, March 2025](https://www.gamesradar.com/games/cyberpunk/a-cyberpunk-2077-phantom-liberty-cinematic-lead-endured-a-personal-nightmare-bringing-idris-elba-to-life-because-of-his-very-specific-eyebrows-how-he-moves-them-is-amazing/), [Kalvapalle, U of T News, April 2021](https://www.utoronto.ca/news/u-t-startup-draws-ai-linguistics-power-facial-animation-video-games) |
| Generates | Movement of lips, jaw, tongue, brows, eyelids, eyes and neck for spoken lines ([animation](../../specific/animation/README.md); [game bits](../../general/taxonomy.md#what-is-generated-the-six-layers)). Not the words, not the voice, not the face (Developer) | [Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE) |
| From | The recording, the written line, and marks in the text if somebody sets them (Developer) | [Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE) |
| When | In the studio: the talk shows a node in Maya, an animation program. Whether the game stores finished curves or works anything out during play isn't told (Developer) | [Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE) |
| Seed | None named. For the eyes the talk speaks of a statistical model, and the later patent proposes slight random changes (Developer) | [Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE), [Edwards et al., patent on brows and blinks, 2022](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11488339) |
| Approach | Constructive, from hand-written rules, without a test of the result ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes); our reading). Models trained on speech find the sounds first (Developer) | [Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE), [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf) |
| Size of the task | More than 80,000 lines of dialogue, 11 languages with voices, over a million words of text (Developer) | [Nykopp and Szwed, GDC 2023, abstract](https://gdcvault.com/play/1029219/Localization-of-Cyberpunk-2077-Technology) |

## Adopted references

- `7` [JALI: An Animator-Centric Viseme Model for Expressive Lip Synchronization](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf) (Pif Edwards, Chris Landreth, Eugene Fiume and Karan Singh, SIGGRAPH 2016; Developer of the tool): the rules for the mouth, the times, the two dials and a small test with animators. **Start here.**
- `7` [JALI Driven Expressive Facial Animation & Multilingual Speech in CYBERPUNK 2077 with CDPR](https://www.youtube.com/watch?v=uFIxiz0jwRE) (Pif Edwards, Chris Landreth and Mateusz Popławski, SIGGRAPH 2020, video, 19 minutes; Developer): what was added for the game, with examples in four languages.
- `7` [VisemeNet: Audio-Driven Animator-Centric Speech Animation](https://www.dgp.toronto.edu/~karan/papers/visemenetSIG18.pdf) (Yang Zhou, Zhan Xu, Chris Landreth, Evangelos Kalogerakis, Subhransu Maji and Karan Singh, SIGGRAPH 2018; Developer): the same curves learned from sound alone, without a text.
- `6` [System and method for triggering animated paralingual behavior from dialogue, US 11,488,339 B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11488339) (Pif Edwards, Chris Landreth, Karan Singh and Eugene Fiume, patent, first filed in August 2020, granted in November 2022, a scan; Developer of the tool): brows, blinks and nods from the ups and downs of a voice.
- `6` [System and method for animated lip synchronization, US 10,839,825 B2](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10839825) (Edwards, Landreth, Fiume and Singh, patent, granted in November 2020, a scan; Developer of the tool): the paper once more, with the order of the rules as pseudocode and one word worked through.
- `6` [The Natural Statistics of Audiovisual Speech](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1000436) (Chandramouli Chandrasekaran and others, PLoS Computational Biology, 2009; Analysis): how long before a sound real lips begin to move.
- `6` [On the Role of Lip Articulation in Visual Speech Perception](https://arxiv.org/abs/2203.10117) (Zakaria Aldeneh and others, Apple, 2022; Analysis): people like lips that move too much better than lips that move too little.
- `5` [New technology that let CD Projekt Red create realistic speech for the characters of Cyberpunk 2077](https://habr.com/en/articles/525056/) (Habr, 28 October 2020, in Russian; Developer, a translation of the whole talk by a user): easier to read than the captions, with the marks in the text written out.
- `5` [Cyberpunk 2077 Uses JALI to Automate Facial Animation](https://80.lv/articles/cyberpunk-2077-uses-jali-to-automate-facial-animation) (Arti Sergeev, 80 Level, 20 October 2020; Developer, words of Sebastian Kalemba): why the studio didn't record faces.
- `5` [LibriSpeech Alignments](https://zenodo.org/records/2619474) (Loren Lugosch, Zenodo, 2019, CC BY 4.0): start and end of every sound in about 980 hours of read books, the input of our model.

## Why no faces were recorded

Popławski gives the reason in the talk. After The Witcher 3 the team asked how to push the quality "without investing hundreds of hours into animation time". They wanted feelings in the faces, in every character of an open world, in ten languages. For a task of that size, they say, facial capture was impossible ([Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE), [Russian transcript of the talk, October 2020](https://habr.com/en/articles/525056/)).

Kalemba, head of animation on the game, names what else stood against it: "massive amounts of lines with numerous actors across different localizations", studios all over the world, and new recordings "all the way until the very last moments sometimes" ([Kalemba at 80 Level, October 2020](https://80.lv/articles/cyberpunk-2077-uses-jali-to-automate-facial-animation)).

The localisation team later counted more than 80,000 lines and 11 languages with voices ([Nykopp and Szwed, GDC 2023, abstract](https://gdcvault.com/play/1029219/Localization-of-Cyberpunk-2077-Technology)). If every line exists in every language, that's some 880,000 recordings (our sum). In 2023 the studio added more than 1,600 names of voice actors, from all languages, to the credits ([Radkevich in PC Gamer, June 2023](https://www.pcgamer.com/cyberpunk-2077s-massive-credits-roll-gets-even-bigger-with-the-addition-of-more-than-1600-voice-actors/)). Whoever films faces needs each of these people in front of a camera, and again for each changed line (our reading).

Many games take a middle way. They record the face for one language, and the other voices speak over it ([Holt, Engadget, October 2020](https://www.engadget.com/cyberpunk-2077-dialogue-language-lip-sync-artificial-intelligence-dubbing-154523977.html)). Sarah Watling, head of JALI, sets the game apart from "just dubbing over English animation" ([Kalvapalle, U of T News, April 2021](https://www.utoronto.ca/news/u-t-startup-draws-ai-linguistics-power-facial-animation-video-games)).

Popławski found the paper of 2016 at SIGGRAPH. What caught their eye was that one method covers all styles of speech, from a whisper to a shout. JALI had a technology and no game, so the studio helped to turn it into a tool ([Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE)).

## How it works

The steps follow the talk of 2020. Where the paper of 2016 or a patent gives more detail, the row says so. For those details no source confirms that the game used them unchanged.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | **Collect three things.** The text of the line, the recording, and if needed marks in the text for language or feeling | | Developer (talk, 2020) | [Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE) |
| 2 | **Cut the voice into sounds.** For each language a trained model matches sound and text. A dictionary of the company gives every way to say a word. A third model guesses how to say what isn't in it, such as names. In the paper's tests of 2016, with a ready-made tool, the cuts were within 15 ms of the truth | Alignment of text and sound | Developer (talk, 2020; paper, 2016) | [Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE), [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf) |
| 3 | **Measure the voice.** Pitch, loudness and speed of speech, sound by sound | | Developer (talk, 2020; paper, 2016) | [Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE), [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf) |
| 4 | **Give each sound a mouth.** In the paper about 40 sounds share 14 shapes. All of m, b and p get the same one | Table from sounds to shapes | Developer (paper, 2016) | [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf) |
| 5 | **Decide how strong it is.** Stressed vowels get a high value, such as 9 of 10. Small words such as *of* get a low one, such as 3. The rest gets 6 | | Developer (paper, 2016) | [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf) |
| 6 | **Let neighbours merge.** Rules say who keeps the lips and who gives way ([below](#who-gives-way-to-whom)) | Hand-written rules | Developer (paper, 2016) | [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf) |
| 7 | **Draw a curve for each shape.** It starts 120 ms before its sound, is full when the sound begins, holds until three quarters of it are over, and needs 120 ms to fade | [Key only what carries the motion](../../specific/animation/README.md#ANIM-15) | Developer (paper, 2016) | [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf) |
| 8 | **Turn the two dials.** How much jaw and how much lip follows from the voice ([below](#two-dials-jaw-and-lips)) | | Developer (talk, 2020; paper, 2016) | [Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE), [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf) |
| 9 | **Move brows, lids, eyes and neck** ([below](#brows-blinks-looks-and-nods)) | [Layers that move on their own](../../specific/animation/README.md#ANIM-35) | Developer (talk, 2020) | [Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE) |
| 10 | **Lay the feeling on top.** One expression stays in the background, and stronger ones flash up when the voice is excited ([below](#feelings-on-top)) | | Developer (talk, 2020) | [Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE) |
| 11 | **Let people correct it,** with a setting in Maya or a mark in the text | | Developer (talk, 2020) | [Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE) |

The sources don't say in which order the program itself runs steps 8 to 10, and nobody tells how the result gets into the game.

### Two dials: jaw and lips

An *oo* in a whisper and an *oo* in a scream are the same sound and don't look alike. The paper explains most of the difference with two things that people can move almost independently of each other, the jaw and the muscles around the lips. So every mouth shape is split into a jaw part and a lip part, and each part has a dial ([Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf)). In the talk Landreth calls the pair a joystick, and stresses that it can move in the middle of a line. One line of Placide, a hacker, runs twice on exactly the same curves for the sounds. With the dials it goes from hushed to a yell. Without them it doesn't ([Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE)).

| Jaw | Lips | How the paper describes the result | Source |
| --- | --- | --- | --- |
| Little | Little | Like a poor ventriloquist. A mumble | [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf), section 3.1 |
| Much | Little | Loud and drunk talk | [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf), section 3.1 |
| Little | Much | As if speaking through the teeth | [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf), section 3.1 |
| Much | Much | Like singing in an opera. Screaming lies at this end | [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf), sections 3 and 3.1 |
| Middle | Middle | Normal conversation | [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf), section 3.1 |

The voice sets the dials by comparison with itself. A vowel that is as loud as the average of the clip opens the jaw by 0.3 to 0.6 of the full way. One standard deviation louder gives 0.7 to 0.9, and one softer 0.1 to 0.2. For the lips the paper uses the pitch and loudness of vowels, and for sounds such as s, f, t or p how strong their high hiss is. It only looks at stressed vowels and their neighbours, so that the face doesn't get restless ([Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf), section 4.3). For an actor who shouts all the time, the paper finds this unnecessary: set the jaw high for the whole line.

### Who gives way to whom

People don't form one mouth after the other. The next shape begins while the last one is still there. The paper has four rules that must hold, three that nearly always do, and nine habits ([Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf), section 4.2). The ones that decide about the lips:

| Rule in the paper | What it means for the lips | Source |
| --- | --- | --- |
| m, b and p must close the lips | Must hold | [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf), section 4.2 |
| f and v must bring the lower lip to the upper teeth | Must hold | [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf), section 4.2 |
| s, z and the sounds in *ship*, *measure*, *chess* and *jump* bring the teeth close together | Must hold. This is about the jaw | [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf), section 4.2 |
| Every sound but m, n and *ng* must open the lips at some point | Must hold | [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf), section 4.2 |
| Two sounds with the same shape in a row are one shape | One long closure in *pop man* | [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf), section 4.2 |
| Sounds that need the lips (*oo*, *oh*, *oy*, w, *sh* and their like) start early and end late | 150 ms instead of 120 on both sides | [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf), section 4.2 |
| They replace the lips of their neighbours, but not of m, b, p, f and v | Those two shapes are made at the same time | [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf), section 4.2 |
| l, n, t, d, g, k and *ng* are made by the tongue and have no lips of their own | They take the lips of what comes next in the word. At its end they take what came before | [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf), section 4.2 |
| A pause leaves the mouth open | Nearly always | [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf), section 4.2 |

The patent gives the same rules as a list of steps that a program goes through for each sound. Its last step for m, b and p is a routine that makes sure the lips close. How it does so, and what happens to the vowels around it, isn't written there ([Edwards et al., patent on lips, 2020](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10839825)). Our model below asks this.

**How long before a sound does the mouth begin?** The paper takes 120 ms as its general value. For m, b, p and f it uses times measured on real people instead, 127 to 188 ms after a vowel and 137 to 240 ms after a pause, and says that no rule-based method had done so before ([Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf)). In the study that it cites, these averages run from the moment when the mouth is already *half* closed to the beginning of the sound ([Chandrasekaran et al., 2009](https://journals.plos.org/ploscompbiol/article?id=10.1371/journal.pcbi.1000436), figures 8 and 9). So real lips set out earlier than a curve that only starts at that moment (our reading of the two papers).

The rules can be switched. For a line in which a speaker stumbles over *she*, Popławski wanted the *sh* to hold on over its neighbours, and by the next afternoon the tool had a switch for it ([Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE)). The makers name this as the advantage over machine learning: "rule-based methods are open to customization" ([Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE)).

### Brows, blinks, looks and nods

The talk names what decides each movement. The patent on the same subject, by the same four authors, was first filed in August 2020 and gives examples with numbers. It calls them examples, and doesn't mention the game ([Edwards et al., patent on brows and blinks, 2022](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11488339)).

| Movement | What the talk says about the game | Example in the patent | Source |
| --- | --- | --- | --- |
| Brows | They go with the speaker's emphasis. Pitch, loudness and speed say when and how strongly. The feeling says which way: "negative emotions furrow and tighten the brow positive emotions raise and relax the brow" | Raised when the pitch is one standard deviation above the average of this voice, and higher at two. Drawn together when it falls to one below. The movement starts at least 120 ms before the sound | [Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE), [Edwards et al., patent on brows and blinks, 2022](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11488339) |
| Blinks | Three influences are added up: the voice, the words, and the time since the last blink | Candidates at emphasis and punctuation, then more where too much time has passed, for instance after 4.8 seconds. The lid closes in about 105 ms, stays shut for 41 and opens in 95 | [Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE), [Edwards et al., patent on brows and blinks, 2022](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11488339) |
| Small eye movements | A statistical model adds the twitches of a living eye around the point that a character looks at | | [Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE) |
| Where to look | Not decided here: "we do not select a look at point" | The patent names looking away in thought, without a rule | [Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE), [Edwards et al., patent on brows and blinks, 2022](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11488339) |
| Head and neck | Small movement, "primarily ambient in nature", from the premise that "something is better than nothing" | A nod or a shake can be set off by the voice, or by a long silence | [Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE), [Edwards et al., patent on brows and blinks, 2022](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11488339) |

So for the question when somebody nods or looks away in Cyberpunk 2077, we found no answer. What the talk shows is a neck that is never quite still, and eyes that quiver around a point that somebody or something else has chosen.

The demo adds up the three influences on a blink for an owl of its own. By the clock, about half of the blinks begin in the middle of a word. By lot, two blinks run into each other in 43 of 100 draws. The points, the threshold and the voice are the demo's own.

<div class="demo" data-demo="the-owl-blinks-at-the-comma" data-step="6" data-steps="1-6" markdown>

[Interactive demo: the owl blinks at the comma, steps 1 to 6](../../demos/the-owl-blinks-at-the-comma.html#step=6&steps=1-6)

</div>

**Each voice is measured against itself.** Some actors speak high, some fast, some softly. For each character the tool makes a profile from "minutes or hours of their performances", and tunes the movement with it ([Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE)). The patent says why: the high note of a deep voice may lie below the average of other people ([Edwards et al., patent on brows and blinks, 2022](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11488339)).

In the next steps three owls say the same line, one of them with a deep voice. Measured against the average of all three, the deep owl doesn't lift a brow once in 200 evenings. Measured against itself, it does.

<div class="demo" data-demo="the-owl-blinks-at-the-comma" data-step="8" data-steps="7-10" markdown>

[Interactive demo: the owl blinks at the comma, steps 7 to 10](../../demos/the-owl-blinks-at-the-comma.html#step=8&steps=7-10)

</div>

### Feelings on top

The paper of 2016 left feelings out on purpose ([Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf), section 7). For the game they were added in two parts. A background expression is "held until changed". Accents come on top when the voice gets more excited than a threshold, and go when it falls below one ([Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE)).

A person can set the background with marks in the text that look like XML: a feeling and its strength in percent. The example of the talk goes from 50% happy over a little fear to a scream at 130% fear, within one line ([Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE), [Russian transcript of the talk, October 2020](https://habr.com/en/articles/525056/)).

The mouth keeps its right of way. A smirk "should not interfere" with the lips of a *no*, says Edwards ([Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE)). Real faces aren't so strict. A smile pulls the lips apart, and in first results of an experiment people who smiled harder more often made such sounds with the lower lip on the teeth, above all the gentler ones ([Chan, Taylor and Gick, 2019](https://jcaa.caa-aca.ca/index.php/jcaa/article/view/3243), abstract).

### Ten languages, sometimes in one sentence

- **Three parts for each language.** The model for the sounds was trained on "tens sometimes hundreds of hours of recorded speech" with text. The dictionaries were made in the company. The third part guesses unknown words, which matters most for writing systems such as the Japanese one ([Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE)).
- **The rules for the mouth** aren't listed by language. The talk doesn't say whether the rules or the shapes were changed for Polish, Japanese or Mandarin ([Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE)).
- **Brows follow the melody of each language.** The talk stops the same line in four languages. In English the brows move on *cortisol*, in French on another part of the sentence, in German strongly. In Japanese they hardly move. Landreth puts this down to the melody of the language ([Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE)).
- **Two languages in one line** are solved by hand. Placide mixes English with what the talk calls French, and a mark in the text says which piece is to be read in which language ([Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE)).

The ten languages of 2020 were English, German, Spanish, French, Italian, Polish, Brazilian Portuguese, Russian, Mandarin and Japanese ([Holt, Engadget, October 2020](https://www.engadget.com/cyberpunk-2077-dialogue-language-lip-sync-artificial-intelligence-dubbing-154523977.html)). The studio's help page for Nintendo Switch 2 also lists a Korean voice, which would make eleven ([CD PROJEKT RED support, language support](https://support.cdprojektred.com/en/cyberpunk/nintendo-switch-2/sp-technical/issue/2810/language-support-1), our reading). It has no Russian voice, so the number also depends on the machine.

## What people still do

| Work | Who does it | Evidence | Source |
| --- | --- | --- | --- |
| The clips of the talk | Nobody. Popławski first presents them as handmade models that the program had to match, and then admits that all are "fully procedural generated animations without even single touch of an animator" | Developer (talk, 2020) | [Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE) |
| The rules | Edwards writes and changes them, also on wishes from the studio | Developer (talk, 2020) | [Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE) |
| Marks for feeling and language | People, in the text of a line. How many lines have some isn't told | Developer (talk, 2020) | [Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE) |
| Corrections | Possible at each curve. How often it was done for the game isn't told | Developer (talk, 2020; paper, 2016) | [Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE), [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf) |
| Famous faces | Keanu Reeves and Idris Elba got pieces of their own. For Elba in Phantom Liberty the team studied how the actor's face moves, "and we were not doing facial capture". The brows needed more range, which Cordero Iglesias calls a "personal nightmare" | Developer (interview, 2025) | [Cordero Iglesias at GamesRadar, March 2025](https://www.gamesradar.com/games/cyberpunk/a-cyberpunk-2077-phantom-liberty-cinematic-lead-endured-a-personal-nightmare-bringing-idris-elba-to-life-because-of-his-very-specific-eyebrows-how-he-moves-them-is-amazing/) |
| Repairs after release | Update 1.2 "Fixed several issues with missing lipsync". Update 1.3 gave Jackie moving lips back in one scene on stairs. Update 2.31, almost five years after release, "Fixed several localization and lipsync issues in various languages" | Official data | [Patch 1.2, March 2021](https://www.cyberpunk.net/en/news/37801/patch-1-2-list-of-changes), [Patch 1.3, August 2021](https://www.cyberpunk.net/en/news/39092/patch-1-3-list-of-changes), [Patch 2.31, September 2025](https://www.cyberpunk.net/en/news/51794/patch-2-31) |

**Few keys are the point.** The makers want curves that an animator likes to touch. For the word *water* their method set 20 points and facial capture recorded 648 ([Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf), figures 7 and 8). In slides of 2024 Singh compares 5 curves with 19 keys against 29 curves with 2,252 ([Singh, slides, 2024](https://www.dgp.toronto.edu/~karan/papers/sca-faces24.pdf)).

## Time and size

| Number | Who says it, and when | What it counts | Source |
| --- | --- | --- | --- |
| 6.5 seconds for 10 seconds of speech | The makers, 2016 | Running the scripts on an iMac of 2010. That's about 39 seconds for each minute of speech (our sum) | [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf), section 5 |
| 0.5 ms for each sound, 1 MB | Product page, 2018 | Only the part that turns sounds into curves. With 12 sounds a second, as in the recordings of our model, that's less than half a second for each minute of speech (our sum) | [JALI, product page, 2018](https://www.dgp.toronto.edu/~karan/jali/index.html), [LibriSpeech Alignments](https://zenodo.org/records/2619474) |
| 200 ms delay | Product page, 2018 | The part that cuts the voice into sounds | [JALI, product page, 2018](https://www.dgp.toronto.edu/~karan/jali/index.html) |
| Up to 2.9 GB for a language | The studio's help page | Download of one more voice language on Nintendo Switch 2. What share is sound and what share is movement isn't told | [CD PROJEKT RED support, language support](https://support.cdprojektred.com/en/cyberpunk/nintendo-switch-2/sp-technical/issue/2810/language-support-1) |

None of these numbers was measured on Cyberpunk 2077 while it runs. A patent of the makers mentions "the precomputation of many hours of character animation for games" as one use ([Edwards et al., patent on brows and blinks, 2022](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11488339)).

## How the results were judged

| Test | What came out | What it can't tell | Source |
| --- | --- | --- | --- |
| One actor, 7 seconds of film. The face is tracked and compared with what three methods made of the same speech, JALI among them (2016) | JALI and a method that learned from films came "significantly" closer than an older method with overlapping curves, which failed to close the lips for an f. JALI moved the lower lip too far for the *ah* in *darkness* | One short clip, measured by its makers | [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf), section 6.3 |
| Three professional animators and a student edit curves (2016) | All four put facial capture last. They preferred JALI's curves 77% of the time, but saw handmade ones as largely equal | The makers call it short and informal | [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf), section 6.5 |
| The studio's own benchmark (2020) | The team speaks of handmade clips as its target. The talk shows no comparison of the two, only generated clips | No outside audience is mentioned | [Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE) |
| A magazine before the release (2020) | The movement "might not be quite as detailed or as expressive" as in some other big games, but helps people who play in another language | Seen in the talk's video, not in the game (Observed) | [Holt, Engadget, October 2020](https://www.engadget.com/cyberpunk-2077-dialogue-language-lip-sync-artificial-intelligence-dubbing-154523977.html) |

The paper also names what goes wrong. The cuts between sounds can be off by up to 30 ms. A sound that is missed can shift the rest of the word. A text that doesn't match the recording spoils a phrase. Many such faults go unseen, the makers say, because people read lips badly, neighbours blur, and many sounds share a mouth ([Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf), section 6.4).

Which faults do people see? For Aldeneh and colleagues, a mouth that stays open for a b weighs more than lips that part a little too far for a k. In their experiments viewers consistently liked lips that move too much better than lips that move too little ([Aldeneh et al., 2022](https://arxiv.org/abs/2203.10117)).

## Who closes the lips? A small model

The paper gives the length of every curve, and the patent has a step that makes sure the lips close. Neither says how much work this step has to do, or who pays for it. The paper does say that an older method, in which overlapping curves share the mouth, often fails here: it calls that "a common weakness" ([Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf), section 2). The paper adds that it takes no account of how fast somebody speaks ([Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf), section 7). So we took real times of sounds and drew the curves. The model has one number, the gap between the lips. It isn't JALI's program, which isn't public.

| Part of the model | Value | Could you know it, with a list of sounds and times? | Source |
| --- | --- | --- | --- |
| Sounds and times | 2,703 recordings by 40 people who read books aloud (the part "dev-clean"), cut into 193,644 sounds by a program, in steps of 10 ms and never shorter than 30. An average sound lasts 83 ms | Yes, it is the list | [LibriSpeech Alignments](https://zenodo.org/records/2619474) |
| Gap for each vowel | *Father*, *cat*, *caught*, *cow*, *eye*: 1. *Cut*, *bed*, *day*, *bird*, *go*, *boy*: 0.7. *Sit*, *see*, *book*, *too*: 0.4 | Yes, from your own rig. These values are ours | our own, for the sounds of [LibriSpeech Alignments](https://zenodo.org/records/2619474) |
| Strength | The gap of a vowel is multiplied by 0.9 if it has the main stress of a word that isn't small, by 0.3 if it's unstressed in a small word, and by 0.6 otherwise | Yes, stress is in a dictionary. The list of small words is ours, see below | after [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf) |
| Gap for other sounds | f and v 0.1, w 0.2. S, z, *sh*, *measure*, *ch*, j, both *th*, r and y 0.3. No strength is applied | Yes, from your own rig. These values are ours | our own, for the sounds of [LibriSpeech Alignments](https://zenodo.org/records/2619474) |
| Sounds without lips | l, n, t, d, g, k, *ng*, and h, which we added. Their time goes to the next sound with lips in the same word, else to the one before. If that is a closer, the time is lost | Yes | after [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf) |
| Closers | m, b and p, gap 0. Several in a row are one, also across words | Yes | after [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf) |
| Curves | Straight lines: up in the 120 ms before the sound, full until 75% of it are over, down in 120 ms. 150 ms for *too*, *go*, *boy*, w, *sh*, *measure*, *ch* and j | It's a choice, the thing we test | after [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf) |
| Rest | In a pause the gap falls to 0, like the closed lips of the paper's neutral face | It's a choice | after [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf) |

Each curve has a height from 0 to 1. The gap at any moment is the sum over all curves: height times the gap of the sound, strength included. Recordings are treated one by one, and noises count as pauses. We call a closer *shut* if the gap falls to 0.05 or less at some moment between its start and its end. Closers have no curve in this sum, because their gap is 0. A vowel *opens far enough* if the gap reaches 80% of the vowel's own value at some moment while it sounds, without the time that it got from others. It's *far too wide* from 120% on. The *quickest movement* is the largest change of the gap within 10 ms, from 250 ms before a closer to its end, in full gaps a second. We count the 10,843 closers that have a sound directly before and after them, and not the 1,378 beside a pause. The neighbours are the 15,442 vowels directly beside a closer, out of 75,451. For quick speech we divided all times of the sounds by 1.5 and left the curves alone.

| Way | Closers shut | Neighbours open far enough | All vowels far too wide | Quickest movement: middle, and top 5% | Quick speech: shut, neighbours, movement | Source |
| --- | --- | --- | --- | --- | --- | --- |
| A: add up the curves as they are | 1.5% | 100% | 87% | 6.0 and 10.0 | 0.1%, 100%, 7.0 and 10.6 | our own model, times from [LibriSpeech Alignments](https://zenodo.org/records/2619474) |
| B: like A, but where the heights of the curves add up to more than 1, divide by their sum. Closers aren't part of the sum | 1.5% | 94% | 23% | 3.9 and 7.5 | 0.1%, 81%, 3.0 and 7.1 | our own model, times from [LibriSpeech Alignments](https://zenodo.org/records/2619474) |
| C: like B, and closing wins: 120 ms to close, 120 ms to open | 100% | 28% | 20% | 5.4 and 9.4 | 100%, 10%, 4.9 and 8.3 | our own model, times from [LibriSpeech Alignments](https://zenodo.org/records/2619474) |
| D: like C, but begin to close 256 ms before | 100% | 18% | 18% | 4.5 and 8.2 | 100%, 7%, 4.2 and 6.9 | our own model, times from [LibriSpeech Alignments](https://zenodo.org/records/2619474) |
| E: like C, but close in 60 ms | 100% | 50% | 21% | 7.6 and 16.7 | 100%, 25%, 7.6 and 14.1 | our own model, times from [LibriSpeech Alignments](https://zenodo.org/records/2619474) |
| F: like C, but open in 60 ms | 100% | 50% | 21% | 8.3 and 16.3 | 100%, 28%, 7.9 and 13.3 | our own model, times from [LibriSpeech Alignments](https://zenodo.org/records/2619474) |
| G: like C, but close and open in 60 ms | 100% | 74% | 21% | 10.1 and 17.8 | 100%, 44%, 9.0 and 15.1 | our own model, times from [LibriSpeech Alignments](https://zenodo.org/records/2619474) |
| H: like C, but close and open in 40 ms | 100% | 88% | 22% | 14.5 and 25.0 | 100%, 67%, 13.2 and 21.8 | our own model, times from [LibriSpeech Alignments](https://zenodo.org/records/2619474) |
| I: like C, but close from the middle of the vowel before, and be open by the middle of the vowel after, each in at least 40 and at most 120 ms | 100% | 83% | 22% | 9.8 and 17.6 | 100%, 64%, 11.0 and 17.8 | our own model, times from [LibriSpeech Alignments](https://zenodo.org/records/2619474) |
| J: like A, with all times of the curves halved | 43% | 100% | 64% | 10.5 and 15.5 | 8%, 100%, 12.2 and 19.2 | our own model, times from [LibriSpeech Alignments](https://zenodo.org/records/2619474) |
| K: like A, but vowels without main stress have no lips of their own, like an l or a t | 13% | 100% | 71% | 6.3 and 10.0 | 3%, 100%, 7.4 and 10.5 | our own model, times from [LibriSpeech Alignments](https://zenodo.org/records/2619474) |

*Closing wins* means that the gap is multiplied by one minus the curve of the closer. That curve is a straight line up, full until 75% of the closer are over, and a straight line down. Where two overlap, the larger one counts. Row I measures from the last vowel that begins before the closer and from the first one that begins after it. In row K the shares are for the stressed vowels that are left. Row D takes its 256 ms from the study above: if real lips are half closed 128 ms before the sound, a straight line through that point sets out at 256. The paper's own values for closers after a vowel, 127 to 129 ms in the study, hardly differ from 120, so row C stands for them as well.

The 63 small words are *a, an, the, of, to, and, in, on, at, for, from, by, with, as, is, was, are, were, be, been, am, or, but, if, that, than, so, i, he, she, it, we, they, you, his, her, him, its, my, your, our, their, them, me, us, had, has, have, do, does, did, will, would, shall, should, can, could, may, might, must, not, no* and *nor*.

What we read from it:

- **The step that closes the lips is no finishing touch. It does all the work.** A curve lasts 338 ms on average, and a sound 83. For the lips to meet by themselves, the vowel before must have let go and the vowel after mustn't have begun. With the paper's times each of the two needs 120 ms, and more than six in ten closers last 80 ms or less (our own model, times from [LibriSpeech Alignments](https://zenodo.org/records/2619474)).
- **The vowels pay.** With closing on top, only 28% of the neighbours still open far enough, against 94% before. We had expected a loss of a few points. Closing and opening cost about the same, as rows E and F show (our own model, times from [LibriSpeech Alignments](https://zenodo.org/records/2619474)).
- **An earlier start helps nobody here.** The closers are shut anyway. It takes another ten points from the vowels, and all it gives is softer movement. It does harm as well. For 8% of the vowels beside a closer the lips then don't open at all, and the paper demands that they do at some point. This was counted later, for the [demo](../../demos/who-closes-the-lips.html) (our own model, times from [LibriSpeech Alignments](https://zenodo.org/records/2619474)).
- **A shorter time for closers alone gives the vowels back,** and the price is speed. With 60 ms instead of 120 the lips move nearly twice as quickly, with 40 ms almost three times (our own model, times from [LibriSpeech Alignments](https://zenodo.org/records/2619474)).
- **Looking at the neighbours is a little better than one time for all.** Row I lets 83% of the neighbours open far enough and row G 74%, at the same speed. In quick speech it's 64% against 44%, but there the movement gets quicker as well. It needs the length of the next vowel, so it suits lines that are recorded, not speech that is still going on. If closing and opening may use the whole vowel, and not only half of it, 73% open at a speed of 7.3: as many as in row G, and calmer (our own model, times from [LibriSpeech Alignments](https://zenodo.org/records/2619474)).
- **Shorter curves for everything, or fewer vowels, don't save the closers.** Rows J and K leave most of them open (our own model, times from [LibriSpeech Alignments](https://zenodo.org/records/2619474)).
- **From pose to pose nothing is lost.** We tried one more way for the [demo](../../demos/who-closes-the-lips.html). Each sound with lips gets one key and each closer two, at its start and at three quarters of it, with straight lines between. A key lies where both of its sides are equally steep, but within its sound. All closers are shut and all neighbours open, at a middle speed of 6.9 (row G: 10.1). The quickest twentieth is 14 (row G: 18). So it isn't the closing that costs the vowels, but curves of a fixed length. The price is that nothing overlaps any more, and that the next pose must be known. Whether a face looks right that way, one number can't tell (our own model, times from [LibriSpeech Alignments](https://zenodo.org/records/2619474)).

The demo lets a catfish speak a language of its own. It shows the curves, their sum, what closing takes from the vowels, and what the other ways cost:

<div class="demo" data-demo="who-closes-the-lips" data-step="6" data-steps="3-10" markdown>

[Interactive demo: Who closes the lips?, steps 3 to 10](../../demos/who-closes-the-lips.html#step=6&steps=3-10)

</div>

**Sharing with the closers doesn't close the lips either.** If closers take part in row B with a curve of their own, like any other sound, they are shut for 1.9% instead of 1.5%, and only 45% of the neighbours open far enough instead of 94% (our own model, times from [LibriSpeech Alignments](https://zenodo.org/records/2619474)). If they count twenty times as much as other sounds, nearly all are shut, but only 19% of the neighbours open far enough, and the lips move three times as quickly as in row C ([demo](../../demos/who-closes-the-lips.html), our own model, times from [LibriSpeech Alignments](https://zenodo.org/records/2619474)).

**The way of adding matters as well.** Put *closing wins* on row A instead of row B, and 70% of the neighbours open far enough, not 28%. There the sounds around them help to push them open, and 77% of all vowels are far too wide. On both bases an earlier start costs vowels, and shorter times give them back (our own model, times from [LibriSpeech Alignments](https://zenodo.org/records/2619474)).

**A last pass can undo it.** Take row G, and smooth the finished line with a mean over 100 ms. Then the lips move about half as quickly, but only 74% of the closers are still shut. If the closing comes after the smoothing, all of them are ([demo](../../demos/who-closes-the-lips.html), our own model, times from [LibriSpeech Alignments](https://zenodo.org/records/2619474)).

**Quick speakers, not only quick clocks.** We also took the first 25 recordings of each of 331 readers (the parts "dev-clean", "test-clean" and "train-clean-100"), and compared the slowest fifth with the quickest, 10.4 against 13.4 sounds a second. In row C 38% of the slow readers' neighbours open far enough and 21% of the quick readers'. In row G it's 82% and 68% (our own model, times from [LibriSpeech Alignments](https://zenodo.org/records/2619474)).

**What we changed, one at a time.** We moved the limits for *shut* (0.02 to 0.2) and *far enough* (60% to 90%), let curves hold until 70%, 80% or 100% of the sound, dropped the 150 ms, gave all vowels one gap or one strength or both, set the other sounds to 0.1, 0.2 or 0.5, and counted closers beside pauses. In row A between 0.6% and 9% of the closers were shut. In row C 20% to 53% of the neighbours opened far enough, in row G 55% to 95%. We ran these 17 changes on every third recording. The order D, C, E and F, G, H never changed. We had also feared that a closure could fall between two pictures of a game. It hardly happens: at 30 pictures a second, more than 98% of the closures in rows C to I would show, also in quick speech. At 12 pictures it would be 94% in row C and 83% in row G (time shut, divided by the time from one picture to the next, at most 1).

**What the model can't show.** It has no jaw, no tongue and no rounded lips, and its lines are straight. It counts how far a mouth opens, not whether somebody notices. The voices read books and don't act in a game. Real people also open less when they speak quickly: "it is typical for articulators to undershoot targets" ([Taylor, Theobald and Matthews, 2014](https://ueaeprints.uea.ac.uk/id/eprint/48553/1/main.pdf)). So a lost vowel isn't always a fault. And it says nothing about how Cyberpunk 2077 or today's JALI solves this. 40 other readers gave the same picture (row C: 28%, row G: 75%). A second program, written from the description above in another language, gave every number of the table and the numbers on slow and quick readers to within half a point. A third program, also written from this text alone, came within two points for rows A, B, C, D and G. The 17 changes and the 40 other readers come from the first program alone.

## What came after

- **Learning the curves from sound alone.** In VisemeNet (2018) a network predicts JALI's curves and both dials without a text. It was trained on 15 hours of speech and then on one hour that an animator had set by hand. It lags 120 ms behind the voice and moves only the lower face. On its makers' test it found the right controls slightly more often than a way through speech recognition ([Zhou et al., 2018](https://www.dgp.toronto.edu/~karan/papers/visemenetSIG18.pdf)). No source says that the game used it, and the talk stands up for rules ([Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE)).
- **Singing, head and gaze.** Singh's slides of 2024 list later work: singing (2022), and a system of 2024 that predicts from the voice when a character looks away, and the path of the eyes from script and scene. That is the part that the talk of 2020 had left open ([Singh, slides, 2024](https://www.dgp.toronto.edu/~karan/papers/sca-faces24.pdf)).
- **Another game.** In 2023 the University of Toronto named Call of Duty: Modern Warfare II as a game with JALI, and wrote of 25 new client studios within a year, without a list ([U of T Entrepreneurship, June 2023](https://entrepreneurs.utoronto.ca/toronto-based-ai-facial-animation-solution-developer-jali-inc-is-headed-to-collision-to-share-insights-on-global-entertainment-technologies-and-local-ecosystems/)).

## The game, or only the tool?

| Statement | For the game | Only for the tool | Source |
| --- | --- | --- | --- |
| No facial capture, all characters, ten languages | Yes, the studio says so | | [Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE), [Kalemba at 80 Level, October 2020](https://80.lv/articles/cyberpunk-2077-uses-jali-to-automate-facial-animation) |
| Rules for the mouth, dials for jaw and lips | Yes, in outline | The full list, the 120 ms and the tables | [Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE), [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf) |
| Blinks from voice, words and time | Yes, in outline | The 4.8 seconds and the lengths of a blink | [Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE), [Edwards et al., patent on brows and blinks, 2022](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11488339) |
| Brows from pitch, loudness and speed | Yes, in outline | One and two standard deviations | [Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE), [Edwards et al., patent on brows and blinks, 2022](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11488339) |
| Background feeling and accents | Yes | | [Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE) |
| Nods set off by the voice | Not told | Yes, as an example | [Edwards et al., patent on brows and blinks, 2022](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11488339) |
| Computing time and size | Not told | Yes, of 2016 and 2018 | [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf), [JALI, product page, 2018](https://www.dgp.toronto.edu/~karan/jali/index.html) |
| Animators find the curves easy to edit | Not told | Four people in 2016 | [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf) |

## Where the accounts differ

- **Recorded or not?** GamesRadar wrote in October 2020 of "full facial motion capture for every dubbed language" ([GamesRadar, October 2020](https://www.gamesradar.com/cyberpunk-2077-has-motion-captured-a-lot-of-dubbed-language/)). The studio's own people say the opposite ([Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE), [Kalemba at 80 Level, October 2020](https://80.lv/articles/cyberpunk-2077-uses-jali-to-automate-facial-animation)).
- **Learned or written?** 80 Level calls JALI "machine-learning-based" ([Kalemba at 80 Level, October 2020](https://80.lv/articles/cyberpunk-2077-uses-jali-to-automate-facial-animation)), and Engadget wrote that artificial intelligence did the lips ([Holt, Engadget, October 2020](https://www.engadget.com/cyberpunk-2077-dialogue-language-lip-sync-artificial-intelligence-dubbing-154523977.html)). Edwards sets the rules for the face against machine learning. Learned models do take part, where the voice is cut into sounds ([Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE)).
- **Ten or eleven languages?** Ten in 2020 ([Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE), [Holt, Engadget, October 2020](https://www.engadget.com/cyberpunk-2077-dialogue-language-lip-sync-artificial-intelligence-dubbing-154523977.html)). Eleven in 2023 ([Nykopp and Szwed, GDC 2023, abstract](https://gdcvault.com/play/1029219/Localization-of-Cyberpunk-2077-Technology), [Radkevich in PC Gamer, June 2023](https://www.pcgamer.com/cyberpunk-2077s-massive-credits-roll-gets-even-bigger-with-the-addition-of-more-than-1600-voice-actors/)).
- **What turns the brows down?** In the talk it's the feeling. In the patent's first example it's a low pitch, and a feeling can be given by hand ([Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE), [Edwards et al., patent on brows and blinks, 2022](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11488339)).

## What the sources don't say

- **How the movement gets into the game:** as stored curves or worked out, and how large it is ([Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE)).
- **How many lines people touched,** and how many have marks ([Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE), [Nykopp and Szwed, GDC 2023, abstract](https://gdcvault.com/play/1029219/Localization-of-Cyberpunk-2077-Technology)).
- **Who chooses where a character looks,** and when it looks away or nods ([Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE)).
- **What was changed for a language** besides the three parts that find the sounds ([Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE)).
- **How the lips are kept shut** when neighbours or a smile pull at them. The paper demands it of neighbours, the talk of feelings, and the patent only names the step ([Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf), [Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE), [Edwards et al., patent on lips, 2020](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/10839825)).
- **What players thought of the lips** in their own language. We found announcements and no study ([Holt, Engadget, October 2020](https://www.engadget.com/cyberpunk-2077-dialogue-language-lip-sync-artificial-intelligence-dubbing-154523977.html)).

JALI's own site shows a check for visitors, so we didn't read it. A page of Simon Fraser University that reported on the project in 2020 is gone.

## Versions

| Version | What changed | Source |
| --- | --- | --- |
| JALI, the paper (2016) | Lips, jaw and tongue from voice and text, shown in English. No feelings, and no head, neck or eyes yet | [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf) |
| JALI, the product page (2018) | English, French, German, Japanese, Polish, Portuguese and Russian. For Maya, with plug-ins for Unity and Unreal in a test version | [JALI, product page, 2018](https://www.dgp.toronto.edu/~karan/jali/index.html) |
| Cyberpunk 2077, shown before release (2020) | Ten languages, two languages in one line, blinks, eye movement, brows, feelings and neck | [Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE) |
| Updates 1.2 (March 2021) and 1.3 (August 2021) | Missing lip movement repaired | [Patch 1.2, March 2021](https://www.cyberpunk.net/en/news/37801/patch-1-2-list-of-changes), [Patch 1.3, August 2021](https://www.cyberpunk.net/en/news/39092/patch-1-3-list-of-changes) |
| Phantom Liberty, the expansion | Idris Elba's face, with a wider range for the brows, without facial capture | [Cordero Iglesias at GamesRadar, March 2025](https://www.gamesradar.com/games/cyberpunk/a-cyberpunk-2077-phantom-liberty-cinematic-lead-endured-a-personal-nightmare-bringing-idris-elba-to-life-because-of-his-very-specific-eyebrows-how-he-moves-them-is-amazing/) |
| Update 2.31 (September 2025) | More repairs of lip movement in various languages | [Patch 2.31, September 2025](https://www.cyberpunk.net/en/news/51794/patch-2-31) |

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Multiply lines by languages before you decide how faces get their movement, and count late changes, too | [`TAX-82`](../../general/taxonomy.md#TAX-82) | [Nykopp and Szwed, GDC 2023, abstract](https://gdcvault.com/play/1029219/Localization-of-Cyberpunk-2077-Technology), [Kalemba at 80 Level, October 2020](https://80.lv/articles/cyberpunk-2077-uses-jali-to-automate-facial-animation) |
| When movements overlap, write down the few poses that must be reached, and let them win. Then look at what their neighbours lose | [`ANIM-57`](../../specific/animation/README.md#ANIM-57). [`TAX-19`](../../general/taxonomy.md#TAX-19) asks to check the combined result | [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf), [Aldeneh et al., 2022](https://arxiv.org/abs/2203.10117) |
| Lay feelings on last, and check afterwards that the mouth still does what the sound demands | [`TAX-51`](../../general/taxonomy.md#TAX-51) | [Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE), [Chan, Taylor and Gick, 2019](https://jcaa.caa-aca.ca/index.php/jcaa/article/view/3243) |
| Judge loud, high and fast by each voice's own average | [`TAX-40`](../../general/taxonomy.md#TAX-40) says it of input from players | [Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE), [Edwards et al., patent on brows and blinks, 2022](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11488339) |
| Keep eyes and neck a little in motion with layers of their own, also when nothing is said | [`ANIM-35`](../../specific/animation/README.md#ANIM-35) | [Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE) |
| Set few keys on plain curves if people are to correct the result | [`ANIM-15`](../../specific/animation/README.md#ANIM-15), [`TAX-76`](../../general/taxonomy.md#TAX-76) | [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf), [Singh, slides, 2024](https://www.dgp.toronto.edu/~karan/papers/sca-faces24.pdf) |
| Keep what is said apart from how it's said, so that a whisper and a shout can share the same curves | [Procedural animation](../../specific/animation/README.md): no rule yet | [Edwards et al., 2016](https://www.dgp.toronto.edu/~elf/JALISIG16.pdf), [Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE) |
| Let people write into the text what the sound can't tell, such as a change of language in the middle of a line | [Dialogue and text](../../specific/dialogue-and-text/README.md): no rule yet | [Edwards, Landreth and Popławski, talk, 2020](https://www.youtube.com/watch?v=uFIxiz0jwRE) |
| Spend the hand work on the faces that everybody knows | [`DIAL-29`](../../specific/dialogue-and-text/README.md#DIAL-29) says it of scenes | [Cordero Iglesias at GamesRadar, March 2025](https://www.gamesradar.com/games/cyberpunk/a-cyberpunk-2077-phantom-liberty-cinematic-lead-endured-a-personal-nightmare-bringing-idris-elba-to-life-because-of-his-very-specific-eyebrows-how-he-moves-them-is-amazing/) |
