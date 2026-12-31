# Critter Crosser: monsters made of numbers, and a child for any two

Critter Crosser is a game about catching, breeding and fighting with small monsters, and it isn't out yet. One person makes it, who calls themself RujiK the Comatose and shows the work in short films. The game was called Beast Socket in the first one, in June 2020 ([RujiK, June 2020](https://www.youtube.com/watch?v=z_fmMD-Gazw)). On 31 December 2026 its Steam page still gave "To be announced" as the release date ([Steam](https://store.steampowered.com/app/2792320/Critter_Crosser/)).

It began with a disappointment. In the summer of 2000 RujiK played Dragon Warrior Monsters, a game in which two monsters have a child. The first crossing "seemed like pure magic". Then another dragon and another bug gave the same child as before, and the magic was gone. RujiK has wanted "a true crossbreeding game" ever since ([RujiK, Breeding, April 2022](https://www.youtube.com/watch?v=ohYIUxmxI-I)). The old game had a fixed answer for every pair ([PC Gamer, April 2022](https://www.pcgamer.com/and-now-a-cute-monster-breeding-game-from-a-former-genetic-engineering-tech/)). Critter Crosser has none. The child of a weasel and a hamster is worked out when the two meet, and so are its steps, because no animator has ever seen it.

This page follows a monster from its numbers to its walk, its skin, its children and its grandchildren. In short:

- **A monster is a row of numbers, segment by segment.** Width, height and length of every piece of body and limb are numbers in a list, and so are the colours. To change one monster into another, the program only has to blend the numbers, and every form on the way can already walk ([RujiK, Evolution, January 2021](https://www.youtube.com/watch?v=tv0cRCcvyUs)).
- **A child is the average of its parents, with two repairs and a little luck.** Averaging alone gave children without eyes, hybrids with twelve legs, and a hamster with half a weasel stuck to its back ([RujiK, Breeding, April 2022](https://www.youtube.com/watch?v=ohYIUxmxI-I)).
- **Nothing walks from a recording.** The nose leads, the body follows like a line of people, and a foot stays where it is until it's too far from where its next step would end ([RujiK, June 2020](https://www.youtube.com/watch?v=z_fmMD-Gazw)).
- **Averaging pulls two ways over many generations.** RujiK worries that all lines end in the same "middle-class", and also that patient breeders get arms that reach across the map ([Forum, Skill Design, March 2024](https://steamcommunity.com/app/2792320/discussions/0/4309452818504582520/), [Forum, over hybridization, October 2025](https://steamcommunity.com/app/2792320/discussions/0/594010527885202074/)). [Our calculation](#what-happens-after-many-generations) shows that both follow from the same rule.

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

**A note on evidence.** Nearly everything here comes from RujiK: eight films from 2020 to 2026, read as captions, and answers in the game's forum on Steam (all Developer). Captions tell what is said and not what the pictures show. The films are short and funny, and they explain ideas, not code. The project has also changed over six years. So each statement has its date, and an old one may no longer hold. GameMaker, the maker of the program that the game is built with, has an interview with RujiK. Its site turns programs like ours away, so we haven't read it. *Our reading* and *our calculation* mark this page's own work.

Related pages: in [Impossible Creatures](../impossible-creatures/README.md), which RujiK names as an inspiration ([PC Gamer, April 2022](https://www.pcgamer.com/and-now-a-cute-monster-breeding-game-from-a-former-genetic-engineering-tech/)), a player swaps whole parts between two animals. [Wobbledogs](../wobbledogs/README.md) breeds dogs from bits, and [Mewgenics](../mewgenics/README.md) breeds cats from numbered drawings. In [Spore](../spore/README.md) the player builds the body, and animators made the movements.

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | RujiK the Comatose alone, who also draws and writes. Steam names "Dan W" as developer and publisher. No release date as of 31 December 2026. PC and Switch come first (July 2026) | [RujiK, June 2020](https://www.youtube.com/watch?v=z_fmMD-Gazw), [Steam](https://store.steampowered.com/app/2792320/Critter_Crosser/), [Forum, platforms, July 2026](https://steamcommunity.com/app/2792320/discussions/0/579424607277398660/) |
| Generates | The bodies of [monsters](../../specific/characters/README.md), their children and their [movement](../../specific/animation/README.md). In the [Hendrikx pyramid](../../general/taxonomy.md#what-is-generated-the-six-layers) this site files creatures under game systems (our sorting) | [RujiK, Evolution, January 2021](https://www.youtube.com/watch?v=tv0cRCcvyUs), [RujiK, Breeding, April 2022](https://www.youtube.com/watch?v=ohYIUxmxI-I) |
| When | The movement in every frame, a child when two monsters are bred | [RujiK, June 2020](https://www.youtube.com/watch?v=z_fmMD-Gazw), [RujiK, Breeding, April 2022](https://www.youtube.com/watch?v=ohYIUxmxI-I) |
| Seed | The monster generator of 2026 has one: RujiK made the same animals again after a repair. For breeding we found none named | [RujiK, Generator, July 2026](https://www.youtube.com/watch?v=j9IEhJnh0Bw) |
| Approach | Constructive ([taxonomy](../../general/taxonomy.md#how-a-generator-behaves-seven-axes)): a child is worked out in one go and kept in bounds, and nothing judges it afterwards. The player chooses the parents (our sorting) | [RujiK, Breeding, April 2022](https://www.youtube.com/watch?v=ohYIUxmxI-I) |
| Made with | GameMaker. The program is in its own language, and what runs on the graphics card is in GLSL | [Forum, Programming Question, November 2024](https://steamcommunity.com/app/2792320/discussions/0/6306822807244316695/) |

## Adopted references

- `6` [Monster Breeding](https://www.youtube.com/watch?v=ohYIUxmxI-I) (RujiK the Comatose, April 2022, video, 5 minutes; Developer): averaging two monsters, what went wrong, and the repairs. **Start here.**
- `6` [Real-Time Monster Evolution: Devlog #2](https://www.youtube.com/watch?v=tv0cRCcvyUs) (RujiK, January 2021, video, 8 minutes; Developer): the numbers behind a body, limbs with many joints, wings, and colours that a program can change. The breeding grew out of this.
- `6` [Designing (Procedural) Monsters](https://www.youtube.com/watch?v=a87tB__3KEs) (RujiK, January 2021, video, 5 minutes; Developer): how a snake became a fish and a lizard became an ant, and why the dog's legs were hard.
- `6` [Rendering Organic Monsters](https://www.youtube.com/watch?v=T2oUOWNNnx4) (RujiK, January 2023, video, 7 minutes; Developer): from triangles to distances, and how the dog learned to gallop.
- `6` [Can RNG design better MONSTERS than me?](https://www.youtube.com/watch?v=j9IEhJnh0Bw) (RujiK, July 2026, video, 5 minutes; Developer): a program that makes new monsters from one example.
- `5` [Generating Monsters: Beast Socket Devlog 01](https://www.youtube.com/watch?v=z_fmMD-Gazw) (RujiK, June 2020, video, 5 minutes; Developer): a body from balls in a row, feet that stay put, and knees.
- `5` [Creating Creature Combat](https://www.youtube.com/watch?v=9yr8MwW9yFI) (RujiK, February 2024, video, 8 minutes; Developer): attacks for any body, effects from noise, and why turning the head was the hardest part.
- `5` [limit](https://steamcommunity.com/app/2792320/discussions/0/603015872060172421/) (forum on Steam, December 2024 to October 2025; Developer): how many different monsters there will be, and what a monster's build does in a fight.
- `5` [over hybridization](https://steamcommunity.com/app/2792320/discussions/0/594010527885202074/) (forum on Steam, October 2025; Developer): the arms that grow without end.

## What is a monster made of?

A monster isn't a drawing. It's a list of measures, and the picture is made from them.

- **Segments.** The body is cut into segments in a row, and the features belong to them. The dog's eyes sit on segment two, the anteater's on segment three ([RujiK, Breeding, April 2022](https://www.youtube.com/watch?v=ohYIUxmxI-I)).
- **Measures.** Width, height and length of every segment of body and limb are "just a number" in a list ([RujiK, Evolution, January 2021](https://www.youtube.com/watch?v=tv0cRCcvyUs)).
- **Colours.** The picture for the skin has bright colours that only mark a place on the body. While drawing, the program puts the monster's own colours there. So one number changes the colour of a belly ([RujiK, Evolution, January 2021](https://www.youtube.com/watch?v=tv0cRCcvyUs)).
- **Details.** The bodies are three-dimensional, but most details on them are flat little pictures ([Forum, Pixel Art, November 2024](https://steamcommunity.com/app/2792320/discussions/0/4637114422843744306/)).

RujiK shapes new monsters by hand, in an editor inside the game that changes colours, body shape, size of limbs, eyes and spikes. The start is always another animal. A snake that was made taller became an eel "almost by accident", and with fins, larger eyes and a shorter body it became a fish. A skink, a small lizard, turned into an ant with one more pair of legs, and into a spider with two ([RujiK, Designing, January 2021](https://www.youtube.com/watch?v=a87tB__3KEs)). The editor stays with the maker. Players won't get one as in Spore, but "quite a few ways to influence the breeding results" ([Forum, own creature, December 2025](https://steamcommunity.com/app/2792320/discussions/0/682987400041893425/)).

**Why numbers pay off.** The first use was growing up. A baby and a grown monster are two lists of the same kind. Blend from one to the other, and a larva slowly turns into a dragon while the wings appear. RujiK stopped it halfway, and the half dragon could still walk. A film shows one half breed that was turned halfway into a dragon again. An idea of that time was to let the player change the direction with an item, so that the moment of use decides the final form ([RujiK, Evolution, January 2021](https://www.youtube.com/watch?v=tv0cRCcvyUs)). We found no later word on whether that is still planned.

## How does it walk?

No source gives the order of the work in one frame. The rows go from the nose to the toes.

| Part | How it moves | Said in | Source |
| --- | --- | --- | --- |
| Body | Like the group in an old role-playing game that follows its leader in single file, except that they are all glued together. The body is a row of balls. Each follows the one in front, with a limit on how sharply it may bend and a little give between neighbours. Everything hangs on one point, the tip of the nose | June 2020, February 2024 | [RujiK, June 2020](https://www.youtube.com/watch?v=z_fmMD-Gazw), [RujiK, Combat, February 2024](https://www.youtube.com/watch?v=9yr8MwW9yFI) |
| Feet | For each foot the program knows where it would be if it had just finished a step. That spot travels with the body. The foot stays still until it's too far from the spot, and then it steps | June 2020 | [RujiK, June 2020](https://www.youtube.com/watch?v=z_fmMD-Gazw) |
| Knees of two-part legs | Hip and foot are known, and so is the length of both bones. The knee follows from a formula for triangles, the law of cosines | June 2020 | [RujiK, June 2020](https://www.youtube.com/watch?v=z_fmMD-Gazw) |
| Limbs with more joints | Put the hand on its goal and drag the other joints after it, one by one. Now the shoulder is off its place, so put it back and drag from that end. Repeat a few times. A tube is drawn along the joints | January 2021 | [RujiK, Evolution, January 2021](https://www.youtube.com/watch?v=tv0cRCcvyUs) |
| A dog's legs | They bend in a zigzag. In every frame the first joint is pulled a little forward and the second a little backward, and then the same method runs as before | January 2021 | [RujiK, Designing, January 2021](https://www.youtube.com/watch?v=a87tB__3KEs) |
| Antennas | For the program they are legs that point into the air. The mouth parts of a spider are the same, shorter and pointing down | January 2021 | [RujiK, Designing, January 2021](https://www.youtube.com/watch?v=a87tB__3KEs) |
| A dragon's wings | An arm with about five joints and two extra bones in the middle, with skin between them. Two more numbers say how flat and how open they are | January 2021 | [RujiK, Evolution, January 2021](https://www.youtube.com/watch?v=tv0cRCcvyUs) |
| Tail, head, shoulders, trunk | Something small on top: a wobble, a bob, a bounce. The elephant's trunk is a "wobbly tower" of springs | January 2023 | [RujiK, Rendering, January 2023](https://www.youtube.com/watch?v=T2oUOWNNnx4) |

RujiK worked out the method for long limbs after giving up on two tutorials. By the description it's one that researchers published in 2011 under the name FABRIK ([Aristidou and Lasenby, 2011](https://www.andreasaristidou.com/publications/papers/FABRIK.pdf); our reading). Two demos on this site show the general ideas: [a foot that stays put](../../demos/procedural-walk.html#step=5) and [a chain that is pulled from both ends](../../demos/ik-solvers.html#step=8).

**What it can't do so well.** After the film of 2022, viewers wrote that the dog looked "like a salamander wearing a dog suit", as RujiK puts it. The repair "exploded into an enormous task": a gallop in place of the walk, with legs that kept falling into the same beat, and the wobble of tail, head and shoulders ([RujiK, Rendering, January 2023](https://www.youtube.com/watch?v=T2oUOWNNnx4)). Rune Skovbo Johansen, who makes [forest animals](../the-big-forest/README.md) of this kind, finds that it does "very cool things" with bugs, lizards and fantasy creatures. About its mammals Johansen is "not sure they'd translate well outside the game's intentionally low-res, quirky aesthetic" ([Johansen, January 2025](https://blog.runevision.com/2025/01/procedural-creature-progress-2021-2024.html)).

**What came apart.** A monster that runs too fast leaves its arms behind, and then its legs. And when the monsters had to look at their target in a fight, turning the head was "the most difficult thing in this whole video", because the whole body hangs on the nose ([RujiK, Combat, February 2024](https://www.youtube.com/watch?v=9yr8MwW9yFI)). Birds' wings were put off in January 2021, since they must move when open and lie flat against the body when closed ([RujiK, Designing, January 2021](https://www.youtube.com/watch?v=a87tB__3KEs)). We found no film that says they are done.

## How does it get its skin?

**Until 2022: triangles.** Like most games, this one bent a net of triangles round the joints. With small, coarse pictures for belly and back, fewer colours and the lighting switched off, the result looked like pixel art ([RujiK, June 2020](https://www.youtube.com/watch?v=z_fmMD-Gazw)). But a net that is twisted too far gets pinched at the joint. Sometimes a leg turned right round, and its pattern jumped to the other side. A limit on the joints helped only at times, and some limbs then couldn't find their way back ([RujiK, Rendering, January 2023](https://www.youtube.com/watch?v=T2oUOWNNnx4)).

**Since January 2023: distances.** For every pixel the program asks how far it is to the middle of a shape, and takes the radius off. Below zero the pixel is inside, above zero outside. This is called a *signed distance field*. A leg is a tube, a monster is several tubes put together, and there is no net left that could twist. RujiK also got effects such as jelly and see-through bodies out of it. It took well over a month, with help from another GameMaker programmer, TheSnidr ([RujiK, Rendering, January 2023](https://www.youtube.com/watch?v=T2oUOWNNnx4)).

The film doesn't tell how the pattern of the skin gets onto the tubes, or how the smooth shape becomes coarse pixels.

## How do two become one?

Breeding came out of growing up. The child is a blend that stops between two monsters, "basically just averaging" ([RujiK, Breeding, April 2022](https://www.youtube.com/watch?v=ohYIUxmxI-I)). The film doesn't say in which order steps 2 to 5 run. All of them are as of April 2022.

| Step | What happens | Why | Source |
| --- | --- | --- | --- |
| 1. Same length | Both parents are stretched or shrunk until they are equally long | Before that, half of the weasel had nothing to mix with, and was stuck onto the hamster's back end as it was | [RujiK, Breeding, April 2022](https://www.youtube.com/watch?v=ohYIUxmxI-I) |
| 2. Average | Segment by segment, the child gets what lies between its parents | A child that looks like both | [RujiK, Breeding, April 2022](https://www.youtube.com/watch?v=ohYIUxmxI-I) |
| 3. A stronger parent | Chance picks one parent that counts slightly more | The same pair shouldn't always have the same child | [RujiK, Breeding, April 2022](https://www.youtube.com/watch?v=ohYIUxmxI-I) |
| 4. Small changes | Every measure and colour is changed "ever so slightly" by chance | The same | [RujiK, Breeding, April 2022](https://www.youtube.com/watch?v=ohYIUxmxI-I) |
| 5. Count | The number of legs, eyes, arms, ears and the like must lie between those of the parents | See below | [RujiK, Breeding, April 2022](https://www.youtube.com/watch?v=ohYIUxmxI-I) |

**The eyes.** The dog has its eyes on segment two, the anteater on segment three. So the child had an even chance of eyes on segment two and an even chance on segment three. The segments knew nothing of each other. Some children had two eyes, some four and some none ([RujiK, Breeding, April 2022](https://www.youtube.com/watch?v=ohYIUxmxI-I)). With two separate even chances, that is a quarter without eyes, half with two and a quarter with four (our calculation). So half of all children were wrong, although each segment did exactly what it should.

**The legs.** RujiK expects a child of a spider and a dog to have six legs in most cases, and now and then four or eight. The program gave it twelve. It averaged how long the legs were and never asked how many there were ([RujiK, Breeding, April 2022](https://www.youtube.com/watch?v=ohYIUxmxI-I)). As we read it, a leg that only one parent has stayed on the child, just shorter, and eight and four make twelve.

Both faults have the same cause. Each piece was mixed for itself, and a number that belongs to the whole animal was in nobody's care. The repair is a rule for the whole: never more than the parent with more, never fewer than the one with fewer. How the program picks a number in between, and which leg it takes away, the film doesn't say.

The demo does all this with six animals of its own, from a mole to a crocodile. Steps 5 and 6 show the two faults, and in step 7 you choose the parents. Step 8 lets two equal herds go on breeding, which is [the next section](#what-happens-after-many-generations). There, part of the first jump in the length of the legs comes from the choice of the first pair. How much the stronger parent counts, how large the small changes are and which legs are taken away are our own guesses, after [RujiK, Breeding, April 2022](https://www.youtube.com/watch?v=ohYIUxmxI-I).

<div class="demo" data-demo="a-child-for-any-two" data-step="5" data-steps="1-8" markdown>

[Interactive demo: A child for any two animals, steps 1 to 8](../../demos/a-child-for-any-two.html#step=5&steps=1-8)

</div>

**Four children** of one pair are shown at the end, and RujiK finds "a pretty good variation between them". The film also promises that bugs in the breeding will be squashed "all the way up until release" ([RujiK, Breeding, April 2022](https://www.youtube.com/watch?v=ohYIUxmxI-I)). One of the first was in the choice of the sex. Chance had three outcomes in place of two, and the third took the next small picture in the row, which was a cheese.

**What we didn't find.** No source that we read says how patterns, horns or shells are passed on, or whether a child inherits skills. None speaks of hidden genes that skip a generation. In the film on growing, wings that only one of two forms has come slowly out of nothing ([RujiK, Evolution, January 2021](https://www.youtube.com/watch?v=tv0cRCcvyUs)). Whether a child with one winged parent gets wings of half the size isn't said. PC Gamer wrote in 2022 of "animation cycles for a host of different animals" that are blended ([PC Gamer, April 2022](https://www.pcgamer.com/and-now-a-cute-monster-breeding-game-from-a-former-genetic-engineering-tech/)). The same article shows a post by RujiK that says "Nothing is pre-rigged", and the films describe steps that are worked out. We follow the films.

## What happens after many generations?

A child can be bred again, and its children too. As of October 2025 there was no limit ([Forum, over hybridization, October 2025](https://steamcommunity.com/app/2792320/discussions/0/594010527885202074/)). RujiK has named two worries about that, and they seem to contradict each other:

- **All become alike.** In March 2024 RujiK looked for ways "to prevent all breeding from leading to the same 'middle-class' of them all" ([Forum, Skill Design, March 2024](https://steamcommunity.com/app/2792320/discussions/0/4309452818504582520/)). That was about styles of fighting.
- **One grows out of all bounds.** In October 2025 RujiK wrote that if you keep breeding for longer arms, "eventually you can use a sword and basically smack a monster completely on the other side of the map". There is "a very weak system" against it, which "needs work" ([Forum, over hybridization, October 2025](https://steamcommunity.com/app/2792320/discussions/0/594010527885202074/)).

We took the rule of 2022 for a single measure, such as the length of the arms, and calculated both. The first table is a herd that breeds at random. It shows how much of the original differences is left, without the small changes at birth. How much more the stronger parent counts isn't known, so there are three guesses.

| Generations | Both parents count the same | 60 to 40 | 70 to 30 | Source |
| --- | --- | --- | --- | --- |
| 1 | 71% | 72% | 76% | [our calculation](#how-our-numbers-were-made), after [RujiK, Breeding, April 2022](https://www.youtube.com/watch?v=ohYIUxmxI-I) |
| 3 | 35% | 37% | 44% | [our calculation](#how-our-numbers-were-made) |
| 5 | 18% | 19% | 26% | [our calculation](#how-our-numbers-were-made) |
| 10 | 3% | 4% | 7% | [our calculation](#how-our-numbers-were-made) |

**Left to chance, averaging wipes out the differences**, and fast. The guess hardly matters. In the end only the small changes at birth keep the herd from being all the same. The spread settles at about one and a half times what a single birth adds. This is an old argument. In 1867 the engineer Fleeming Jenkin held it against Darwin: if children were blends, anything new would soon be blended away ([Wikipedia, Blending inheritance](https://en.wikipedia.org/wiki/Blending_inheritance)). Real animals don't have the problem, because genes are passed on whole.

**A player doesn't leave it to chance.** Suppose that a birth changes a length by up to 5% either way, and the player always breeds the two children with the longest arms. With four children each time, the arms are twice as long after about 35 generations. With ten children it takes about 20. If a birth changes up to 10%, it's 18 and 10 ([our calculation](#how-our-numbers-were-made)). Nothing stops it after that. The count of arms is kept within the parents' range, and their length isn't, as far as the film says.

So the average makes the crowd dull, and the small changes give the patient player giants. The two worries are two sides of one rule. If the finished length were kept between the parents' as well, no arm could ever grow, but nothing new would ever come up either (our reading).

**How many monsters will there be?** There will be "probably billions" that differ in some number, RujiK told a player, but "a few hundred/thousand that are unique looking", and then "they will probably start to look samey" ([Forum, limit, 2024 and 2025](https://steamcommunity.com/app/2792320/discussions/0/603015872060172421/)).

## What does a body do in a fight?

Fights run in real time, because the movement looks best when a player steers it ([RujiK, Combat, February 2024](https://www.youtube.com/watch?v=9yr8MwW9yFI)). A monster's build counts:

| Part | What it does | Said in | Source |
| --- | --- | --- | --- |
| Any body | A charge. RujiK needed an attack that works even without arms and legs | February 2024 | [RujiK, Combat, February 2024](https://www.youtube.com/watch?v=9yr8MwW9yFI) |
| Horns | More damage with a blow of the head and in a charge | October 2025 | [Forum, limit, 2024 and 2025](https://steamcommunity.com/app/2792320/discussions/0/603015872060172421/), [Forum, Skills, October 2025](https://steamcommunity.com/app/2792320/discussions/0/595138196466082452/) |
| Spikes on the tail | A harder blow with the tail | October 2025 | [Forum, limit, 2024 and 2025](https://steamcommunity.com/app/2792320/discussions/0/603015872060172421/) |
| Arms | The monster can use sticks and shields. Longer arms reach farther with a sword | October 2025 | [Forum, limit, 2024 and 2025](https://steamcommunity.com/app/2792320/discussions/0/603015872060172421/), [Forum, over hybridization, October 2025](https://steamcommunity.com/app/2792320/discussions/0/594010527885202074/) |
| A shell | Better defence | October 2025 | [Forum, limit, 2024 and 2025](https://steamcommunity.com/app/2792320/discussions/0/603015872060172421/) |
| Size of arms and legs | No special moves are learned from it | October 2025 | [Forum, Skills, October 2025](https://steamcommunity.com/app/2792320/discussions/0/595138196466082452/) |

Magic comes with experience instead: a small fireball first, then a blaze, then a storm. RujiK calls it "more like a skill pipe" than a skill tree ([Forum, Skills, October 2025](https://steamcommunity.com/app/2792320/discussions/0/595138196466082452/)). The effects themselves are drawn by the program from *Perlin noise*, a kind of smooth random pattern. It bends the picture of a lightning bolt, tears holes into a trail and helps to draw water ([RujiK, Combat, February 2024](https://www.youtube.com/watch?v=9yr8MwW9yFI)).

Fish are the odd ones out. RujiK didn't want them to float over dry land, and in January 2021 thought of giving some of them limbs and keeping the rest away from the player ([RujiK, Designing, January 2021](https://www.youtube.com/watch?v=a87tB__3KEs)). We found no decision since.

## A program that thinks up new monsters

The film of July 2026 asks why so many games generate land and so few generate monsters. It goes through three attempts ([RujiK, Generator, July 2026](https://www.youtube.com/watch?v=j9IEhJnh0Bw)):

| Attempt | What came out | What was changed | Source |
| --- | --- | --- | --- |
| Every number by chance | "This is terrible." | Chance needs rules, as land needs the rule that low is water | [RujiK, Generator, July 2026](https://www.youtube.com/watch?v=j9IEhJnh0Bw) |
| One recipe for mammals: chance for head, face and body, and four legs of any length | An animal on stilts | A longest leg, and no floating above the ground. The same seed then gave the same animals, repaired | [RujiK, Generator, July 2026](https://www.youtube.com/watch?v=j9IEhJnh0Bw) |
| One recipe for all animals: take one monster made by hand, and make something like it | An odd fellow at first, then a dragon that RujiK was amazed by, and a variety that is "actually pretty good" | See below | [RujiK, Generator, July 2026](https://www.youtube.com/watch?v=j9IEhJnh0Bw) |

A recipe for each kind of animal would have been too much work. A neural network fed with a thousand horses would have been too hard. So the program looks at one finished monster and asks a few plain questions. Is the tail long or short? Is the trunk of the body more like a jelly bean or like a sausage? Is the head a pizza or a stromboli, which is a pizza rolled up? Then it copies the answers loosely and leaves the rest to chance ([RujiK, Generator, July 2026](https://www.youtube.com/watch?v=j9IEhJnh0Bw)). By RujiK's word it's only about 300 lines of code, and one parent makes it easier to steer than free chance ([80 Level, July 2026](https://80.lv/articles/check-out-this-procedural-monster-generator-tool-made-for-pixel-style-game)).

One of the new mammals had the tail of a scorpion. The recipe was right. The animal loaded before had been a scorpion, with many more segments than a dog. The program wrote the dog over the first ones and never cleared the rest ([RujiK, Generator, July 2026](https://www.youtube.com/watch?v=j9IEhJnh0Bw)).

Whether these monsters will live in the finished game, or only help the maker, the film doesn't say.

## Is it fast enough?

- **Drawing by distance** costs work for every pixel, and few games use it. Here it's done only on the small part of the screen where a monster stands. RujiK saw no difference in speed from triangles ([RujiK, Rendering, January 2023](https://www.youtube.com/watch?v=T2oUOWNNnx4)).
- **Sparks and smoke** got too slow at three or four fireballs. The processor could move about 500 particles at a good speed, the graphics card a million ([RujiK, Combat, February 2024](https://www.youtube.com/watch?v=9yr8MwW9yFI)).
- **On old computers** the game "runs fine", at least on RujiK's laptop, which was eight years old then ([Forum, Steam Deck, February 2024](https://steamcommunity.com/app/2792320/discussions/0/7221028806371521528/)).

We found no number of monsters that can be on the screen at once, and no time for a birth.

## What is made by hand?

- **The world.** Towns are laid out by hand, building by building, from a sketch ([RujiK, Towns, November 2024](https://www.youtube.com/watch?v=QCsh_nzF0FY)).
- **The portraits** of people. In early 2024 RujiK went from about 32 colours in a picture to two or three times as many. Later came a simpler style, because the detailed one took too long and didn't fit the rest. "Every pixel is hand-placed" ([RujiK, Combat, February 2024](https://www.youtube.com/watch?v=9yr8MwW9yFI), [Forum, portraits, July 2026](https://steamcommunity.com/app/2792320/discussions/0/579424607277280375/)).
- **The first parents.** The animals of the early films were shaped one by one, in the editor ([RujiK, Designing, January 2021](https://www.youtube.com/watch?v=a87tB__3KEs)).

## Six years in films

| When | Name | What was new | Source |
| --- | --- | --- | --- |
| June 2020 | Beast Socket | A lizard with six legs that walks by itself | [RujiK, June 2020](https://www.youtube.com/watch?v=z_fmMD-Gazw) |
| January 2021 | Beast Socket, to be renamed | Growing from one form into another (a film uploaded for the second time). Animals from all large groups | [RujiK, Evolution, January 2021](https://www.youtube.com/watch?v=tv0cRCcvyUs), [RujiK, Designing, January 2021](https://www.youtube.com/watch?v=a87tB__3KEs) |
| April 2022 | CrossBreeder X in the film, Socket Beast right after it | Breeding | [RujiK, Breeding, April 2022](https://www.youtube.com/watch?v=ohYIUxmxI-I), [PC Gamer, April 2022](https://www.pcgamer.com/and-now-a-cute-monster-breeding-game-from-a-former-genetic-engineering-tech/) |
| January 2023 | Critter Crosser, a favourite from the comments | Bodies from distances, the gallop | [RujiK, Rendering, January 2023](https://www.youtube.com/watch?v=T2oUOWNNnx4) |
| February 2024 | Critter Crosser | Fights, and a page on Steam | [RujiK, Combat, February 2024](https://www.youtube.com/watch?v=9yr8MwW9yFI) |
| November 2024 | Critter Crosser | Towns whose people have a daily routine | [RujiK, Towns, November 2024](https://www.youtube.com/watch?v=QCsh_nzF0FY) |
| October 2025 | Critter Crosser | No film, but answers in the forum: still at work, "I hope to release next year", and back to the breeding code soon | [Forum, Abandoned?, October 2025](https://steamcommunity.com/app/2792320/discussions/0/594029764724955987/), [Forum, over hybridization, October 2025](https://steamcommunity.com/app/2792320/discussions/0/594010527885202074/) |
| July 2026 | Critter Crosser | The monster generator. "A mountain of other stuff" waits for the next film | [RujiK, Generator, July 2026](https://www.youtube.com/watch?v=j9IEhJnh0Bw) |

**Still open**, by the latest word that we found: when it comes out, what to do about birds' wings and fish, and how to hold back bodies that are bred to extremes. The breeding was to be worked on again after October 2025 ([Forum, over hybridization, October 2025](https://steamcommunity.com/app/2792320/discussions/0/594010527885202074/)). The film of July 2026 doesn't mention it.

## Lessons

| Lesson | Related rules | Source |
| --- | --- | --- |
| Describe every body by a list of the same kind. Then growing up, breeding and inventing are all the same work: mixing lists | [`MESH-7`](../../specific/meshes/README.md#MESH-7) keeps the recipe of a model. [`TEX-48`](../../specific/textures/README.md#TEX-48) says the same for pictures: blend the recipes | [RujiK, Evolution, January 2021](https://www.youtube.com/watch?v=tv0cRCcvyUs), [RujiK, Breeding, April 2022](https://www.youtube.com/watch?v=ohYIUxmxI-I) |
| If pieces are mixed one by one, somebody must still count for the whole animal: length first, then legs and eyes | [`CHAR-30`](../../specific/characters/README.md#CHAR-30) | [RujiK, Breeding, April 2022](https://www.youtube.com/watch?v=ohYIUxmxI-I) |
| A child should look like both parents, and its brothers and sisters should differ | [`CHAR-15`](../../specific/characters/README.md#CHAR-15) | [RujiK, Breeding, April 2022](https://www.youtube.com/watch?v=ohYIUxmxI-I) |
| Look at the tenth generation, not only at the first. Averages make a herd alike, and a patient player breeds giants | [Characters](../../specific/characters/README.md): no rule yet for averages. [`CHAR-30`](../../specific/characters/README.md#CHAR-30) for the giants | [Forum, over hybridization, October 2025](https://steamcommunity.com/app/2792320/discussions/0/594010527885202074/), [our calculation](#what-happens-after-many-generations) |
| Work out the steps for a body that nobody has seen before, and keep a foot still until it has to move | [`ANIM-1`](../../specific/animation/README.md#ANIM-1), [`ANIM-7`](../../specific/animation/README.md#ANIM-7) | [RujiK, June 2020](https://www.youtube.com/watch?v=z_fmMD-Gazw) |
| Two bones need only a formula, and longer limbs a method that pulls from both ends. A small push in the right direction can tell a joint which way to bend | [`ANIM-2`](../../specific/animation/README.md#ANIM-2), [`ANIM-3`](../../specific/animation/README.md#ANIM-3) | [RujiK, Evolution, January 2021](https://www.youtube.com/watch?v=tv0cRCcvyUs), [RujiK, Designing, January 2021](https://www.youtube.com/watch?v=a87tB__3KEs) |
| Clear the old body before you write a new one, or a dog gets a scorpion's tail | [`TAX-55`](../../general/taxonomy.md#TAX-55) | [RujiK, Generator, July 2026](https://www.youtube.com/watch?v=j9IEhJnh0Bw) |
| One good example, copied loosely, is easier to steer than free chance, and it saves a recipe for each kind | [Characters](../../specific/characters/README.md): no rule yet | [RujiK, Generator, July 2026](https://www.youtube.com/watch?v=j9IEhJnh0Bw), [80 Level, July 2026](https://80.lv/articles/check-out-this-procedural-monster-generator-tool-made-for-pixel-style-game) |
| Billions of different monsters can still look like a few hundred. Say so before others do | [`TAX-6`](../../general/taxonomy.md#TAX-6) | [Forum, limit, 2024 and 2025](https://steamcommunity.com/app/2792320/discussions/0/603015872060172421/) |

## How our numbers were made

**The eyes.** Two separate even chances give none in 1/2 × 1/2 of all cases, both in as many, and one in the rest.

**A herd at random.** Each monster has one number. A child gets *w* × one parent + (1 − *w*) × the other, and chance decides which parent has the larger share. The parents are drawn from the whole herd. Then the square of the spread shrinks in each generation by the factor *w*² + (1 − *w*)²: 0.50, 0.52 and 0.58 for the three columns. *Spread* is the standard deviation. The table shows the root of the factor, raised to the number of generations. If each birth adds a small change with a spread of its own, the herd settles at that spread divided by the root of (1 − the factor), which is 1.4 to 1.5 times.

**Breeding on purpose.** Two parents of length 1 have four or ten children. Each child is the mix as above with 60 to 40, times a factor drawn evenly between 0.95 and 1.05, or between 0.90 and 1.10. The two longest are the next parents, although they are brother and sister. We counted generations until one is longer than 2. The film only says "ever so slightly", so the 5% and 10% are guesses, and so is the number of children. With 2% it takes about 87 and 48 generations.

**How sure.** Two programs, written separately in two languages, played both with herds of 1,000 and with 3,000 and 4,000 lines of breeding. Both agree with the formula to within half a percentage point, and with each other to within half a generation. Real monsters have many measures at once, and players mix random and planned breeding. The numbers say what the rule does, not what the unfinished game will do.

## Tutorials and further reading

- `5` [Check Out This Procedural Monster Generator Tool Made for Pixel-Style Game](https://80.lv/articles/check-out-this-procedural-monster-generator-tool-made-for-pixel-style-game) (Emma Collins, 80 Level, July 2026; Developer, reported): RujiK's words on the generator's size and its one parent, with pictures.
- `4` [And now: a cute monster breeding game from a former genetic engineering tech](https://www.pcgamer.com/and-now-a-cute-monster-breeding-game-from-a-former-genetic-engineering-tech/) (Ted Litchfield, PC Gamer, April 2022; Developer, reported): where the idea comes from, and RujiK's five years in a laboratory with genetically engineered mice.
