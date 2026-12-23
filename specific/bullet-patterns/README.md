<!-- rule-prefix: BUL -->
# Bullet patterns and attacks

Scope: attacks that a game puts together from parts: the patterns of bullets in shooting games, and which attack a boss makes next. In a shooter whose whole challenge is dodging, the patterns are the level: Talakat, the first research generator for them, calls what it makes "levels for bullet hell games" ([Khalifa et al., 2018](https://arxiv.org/abs/1806.04718)). They belong to the game scenarios layer of the [Hendrikx pyramid](../../general/taxonomy.md). Weapons that players find are covered in [items and loot](../items/README.md), and opponents that learn in [generated behaviour](../behaviour/README.md).

A few words that this page uses: *bullet hell*, or *danmaku* in Japanese ("bullet curtain"), is the kind of shooter that fills the screen with slow bullets. A *spawner* or *emitter* is the invisible point that bullets come from. The *hitbox* is the part of the player's ship that a bullet has to touch.

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

## Adopted references

- `7` [Shooting methodology, part 2: an interview with ZUN](https://www.4gamer.net/specials/shanghai_alice/zone_t.shtml) (4Gamer, in Japanese, Developer): how the maker of [Touhou](../../examples/touhou/README.md) uses chance in bullet patterns, what may be random and what may not, and why more bullets aren't harder. **Start here** if you read Japanese; the Touhou page sums it up in English.
- `7` [Talakat: Bullet Hell Generation through Constrained Map-Elites](https://arxiv.org/abs/1806.04718) (Khalifa, Lee, Nealen and Togelius, GECCO 2018): a small language for bullet patterns, a search that fills a map of different kinds of levels, and a simulated player with limited reactions and planning that tests every one.
- `7` [BulletML reference](https://www.asahi-net.or.jp/~cs8k-cyu/bulletml/bulletml_ref_e.html) (Kenta Cho, ABA Games, Developer): the language for bullet patterns that the maker of [rRootage](../../examples/rrootage/README.md) wrote. The whole vocabulary fits on one page.
- `7` [Boghog's bullet hell shmup 101](https://shmups.wiki/library/Boghog's_bullet_hell_shmup_101) (Shmups Wiki): the best single text on the design: aimed, static and random patterns, lanes, what makes bullets readable, enemy roles and the flow of a level. It leans towards the games of the Japanese studio Cave.
- `6` [Sparen's Danmaku Design Studio](https://sparen.github.io/ph3tutorials/danmakudesign.html): a course with small live examples: kinds of angles, rings, spreads and stacks, density, and spirals.
- `6` [Keiki: Towards Realistic Danmaku Generation via Sequential GANs](https://arxiv.org/abs/2107.02991) (Wang, Liu and Yannakakis, IEEE CoG 2021): patterns as sequences of parameters, learned from 34 examples made by hand. The authors call their results preliminary.

## How it works

**A pattern is a tree of simple shapes.** Bullets that leave one point at the same moment make a *ring* (all around) or a *spread* (a fan). Bullets with the same angle and different speeds make a *stack*. Groups repeat over time, and several groups together make the pattern ([Sparen, guide A3](https://sparen.github.io/ph3tutorials/ddsga3.html)). What gives a pattern its character is how each new shot chooses its angle. BulletML names four ways: at the player, at a fixed angle, relative to the bullet that fires, or relative to the shot before ([BulletML reference](https://www.asahi-net.or.jp/~cs8k-cyu/bulletml/bulletml_ref_e.html)). The last one, a small turn after each shot, makes spirals.

**A small language keeps patterns short.** Cho wanted patterns like those of Cave's Progear, in which "the bullets fire other bullets and the firing direction changes dynamically", and wrote BulletML to describe them ([Game Developer roundtable](https://www.gamedeveloper.com/design/the-indie-shooter-roundtable-mak-cho-and-omega-fire-at-will)). Any number in it can be a formula with a random part and with the current difficulty, both from 0 to 1. Talakat's scripts work in a similar way: a spawner makes bullets or other spawners, and its angle, speed and number may each change over time between two limits ([Khalifa et al.](https://arxiv.org/abs/1806.04718)).

<div class="demo" data-demo="one-budget-many-guns" data-step="6" data-steps="6-8" markdown>

[Interactive demo: a drop that becomes a pattern, and a limit, steps 6 to 8](../../demos/one-budget-many-guns.html#step=6&steps=6-8)

</div>

**Chance has a place, and limits.** ZUN calls chance a double-edged sword. Without it, players feel that every try is the same. With too much of it, they die by bad luck, and learn nothing. So Touhou lets the direction of single bullets vary, but not what a boss does or which stage comes next, and even a random spray has a set share for each part of the circle ([ZUN, 4Gamer](https://www.4gamer.net/specials/shanghai_alice/zone_t.shtml)). Other games choose differently. In Cuphead the next attack, the wait before it and sometimes the whole set of attacks are random, and Jeff Vogel, a designer of role-playing games, still found most situations "fair and survivable" ([Vogel, 2018](https://www.gamedeveloper.com/design/cuphead-cruelty-and-selling-unfairness-to-you-)).

<div class="demo" data-demo="chance-with-gaps" data-step="4" data-steps="4-8" markdown>

[Interactive demo: chance with a gap in it, steps 4 to 8](../../demos/chance-with-gaps.html#step=4&steps=4-8)

</div>

**One study compared the two.** Manuel Correia changed a boss of [Enter the Gungeon](../../examples/enter-the-gungeon/README.md) into three versions: one with a fixed order of attacks, one that chose at random, and one that moved between the two depending on who was winning. Twenty people played all three. They felt more competent against the fixed order than against the random one. The version that adapted made them feel more able to improve than the random one, but the study found no conclusive evidence that adapting is better overall ([Correia](https://fenix.tecnico.ulisboa.pt/downloadFile/844820067127381/86470-Manuel-Correia-resumo.pdf)).

**Generating whole patterns.** Three ways have been tried:

- `7` **From hand-made parts.** [rRootage](../../examples/rrootage/README.md) draws a ready-made pattern file for each group of a boss's guns and splits one amount of difficulty among them. A share sets how dense the pattern is, how fast its bullets fly, and how often a bullet may turn into a pattern of its own ([boss.cc](https://github.com/abagames/rrootage/blob/1a4e316f0791b16492597f502426352bcacd1f89/src/boss.cc)).
- `7` **By search.** Talakat breeds scripts, and a simulated player tries to survive each one. Results are kept in a map with three axes (how much input the simulated player needs, how close the bullets come to it, and how much of the screen they fill), so that the search finds many kinds of levels and not one best level ([Khalifa et al.](https://arxiv.org/abs/1806.04718)).
- `6` **By learning.** Keiki trains networks on 34 patterns that its first author wrote, mostly after Touhou. Its authors find that patterns made by search "often look non-realistic" ([Wang, Liu and Yannakakis](https://arxiv.org/abs/2107.02991)).

<div class="demo" data-demo="ask-the-dodger" data-step="3" data-steps="2-10" markdown>

[Interactive demo: ask a dodger how hard a pattern is, steps 2 to 10](../../demos/ask-the-dodger.html#step=3&steps=2-10)

</div>

A small game shows what can go wrong with chance alone. Dead Petals, made for a game jam on procedural generation, makes 12 enemies for each run, one harder than the last. The difficulty of an enemy raises the limits between which its speed, spread and bullet size are drawn, and lets its tree of patterns grow deeper. Because each property is drawn by itself, an enemy can get the highest value in all of them; its developer would now give each enemy a set number of points to share out ([bandaloo, on the game's page](https://bandaloo.itch.io/dead-petals)).

A game can also generate everything around the fights and leave the fights to people. Monolith shuffles hand-made rooms, so that "no unbeatable rooms can fall out of the algorithms" ([Miller, in Game Developer](https://www.gamedeveloper.com/design/mixing-bullet-hell-shmup-with-roguelike-in-team-d-13-s-i-monolith-i-)).

## Techniques

| Technique | What it does | Good for | Source |
| --- | --- | --- | --- |
| Aimed shots | The angle is measured from the direction to the player | Putting pressure on players, and letting them lead the bullets away | [Boghog's guide](https://shmups.wiki/library/Boghog's_bullet_hell_shmup_101) |
| Fixed patterns | Angles are set in advance or turn by a set step | Obstacles, beautiful figures and patterns to learn | [Boghog's guide](https://shmups.wiki/library/Boghog's_bullet_hell_shmup_101) |
| A random start angle | Only the first bullet of a ring gets a random angle, and the others keep their distances | Repeating rings that leave no blind spots | [Sparen, guide A2](https://sparen.github.io/ph3tutorials/ddsga2.html) |
| Shares per direction | A random spray gets a set percentage for each part of the circle | Sprays that look wild and have gaps | [ZUN, 4Gamer](https://www.4gamer.net/specials/shanghai_alice/zone_t.shtml) |
| [Pattern language](../../general/grammars.md) | A script describes spawners, shots, turns and waits, with chance and difficulty as variables | Many patterns from little text, and generators that write scripts | [BulletML reference](https://www.asahi-net.or.jp/~cs8k-cyu/bulletml/bulletml_ref_e.html) |
| [MAP-Elites with constraints](../../general/search-based.md) | Breeds scripts and keeps the best of each kind | Levels for a wanted mix of reaction and planning | [Khalifa et al.](https://arxiv.org/abs/1806.04718) |
| [Sequence models](../../general/machine-learning.md) | Learn sequences of shots from examples made by hand | Patterns in the style of the examples | [Wang, Liu and Yannakakis](https://arxiv.org/abs/2107.02991) |
| Attack selection with conditions | A boss shuffles its attacks and takes the first one whose conditions hold | Bosses that vary and still react to the player | [Olivier, 2015](https://www.gamedeveloper.com/programming/using-behavior-trees-to-create-retro-boss-ai) |
| Bullet pools | All bullets are made while the level loads, and are reused | Large attacks without a stutter in the middle of the fight | [Luna Abyss, in Game Developer](https://www.gamedeveloper.com/design/building-the-bullet-hell-systems-of-luna-abyss) |

## Key rules

### Chance

- `7` `BUL-1` **Give random bullets a frame: set how many go in each direction, or scatter them narrowly around the player, so that there are gaps and the player can lead them away.** Touhou sets a share for each part of the circle, and in Phantasmagoria of Flower View most random bullets fly roughly at the player, with a narrower scatter for bullets that can't be cleared away. Aimed bullets allow "conscious manipulation by the player"; fully random ones "can create unfair situations". ([ZUN, 4Gamer](https://www.4gamer.net/specials/shanghai_alice/zone_t.shtml), [Boghog's guide](https://shmups.wiki/library/Boghog's_bullet_hell_shmup_101), [Sparen, guide A2](https://sparen.github.io/ph3tutorials/ddsga2.html))
- `7` `BUL-3` **Make sure that a player who was hit can see where the way out was.** ZUN wants random patterns to leave a visible answer, "I should have gone there", so that nobody blames bad luck. Molinari asks for a way through every situation that at least the developer can take. Kenta Cho warns that patterns made like a maze are risky for a generator: laid over each other only a little, two of them can leave no way out. ([ZUN, 4Gamer](https://www.4gamer.net/specials/shanghai_alice/zone_t.shtml), [Molinari, 2010](https://www.gamedeveloper.com/design/the-anatomy-of-a-shmup), [Cho, 2 November 2008](https://aba.hatenablog.com/entry/20081102/p1), [Vogel, 2018](https://www.gamedeveloper.com/design/cuphead-cruelty-and-selling-unfairness-to-you-))
- `6` `BUL-2` **Let chance change small things more freely than big ones: a bullet's angle before the choice of an attack, and the choice of an attack before a whole stage.** ZUN accepts random directions, but warns that random boss attacks and stages make the runs of two players too different to compare their scores. In a study with 20 players, a boss with a fixed order of attacks made people feel more competent than a random one. ([ZUN, 4Gamer](https://www.4gamer.net/specials/shanghai_alice/zone_t.shtml), [Correia](https://fenix.tecnico.ulisboa.pt/downloadFile/844820067127381/86470-Manuel-Correia-resumo.pdf))
- `5` `BUL-4` **Use chance to ask for a different answer from the player, not only to make an attack look different.** In Crashlands a small wobble in where creatures land wasn't enough, because players still reacted in the same way; a second attack for each creature, chosen by chance, was. One boss in Cuphead picks one of three attacks from the air and one of three from the water, which makes nine situations. ([Coster, 2015](https://www.gamedeveloper.com/design/randomly-interesting-combat), [Vogel, 2018](https://www.gamedeveloper.com/design/cuphead-cruelty-and-selling-unfairness-to-you-))
- `5` `BUL-5` **Let a boss choose by chance only among the attacks that fit the moment, and keep it from repeating one too often.** The bosses of FireFight shuffle their attacks and take the first whose conditions hold, such as the distance to the player. A boss in Evil Wizard first checks that it doesn't "repeat the same attack too many times" and that there aren't too many helpers on the field. ([Olivier, 2015](https://www.gamedeveloper.com/programming/using-behavior-trees-to-create-retro-boss-ai), [Rubber Duck Games, 2023](https://unity.com/blog/games/how-rubber-duck-games-developed-evil-wizard-boss-fight))

### Difficulty

- `8` `BUL-6` **Don't measure difficulty by the number or the speed of bullets.** ZUN calls it a common mistake that more or faster bullets are harder. Khalifa et al. note that a "higher bullet count does not guarantee a more difficult level", and Sparen gives a chapter to the point that fewer bullets don't mean less difficulty. The authors of Talakat (Khalifa et al.) also doubt a third number, how much of the screen holds bullets: as it rose, the number of levels that their simulated player survived didn't fall. Measure what the player has to do, such as how much they must steer and how close the bullets come. ([ZUN, 4Gamer](https://www.4gamer.net/specials/shanghai_alice/zone_t.shtml), [Khalifa et al.](https://arxiv.org/abs/1806.04718), [Sparen, guide A4](https://sparen.github.io/ph3tutorials/ddsga4.html))
- `6` `BUL-15` **Make the part of the player that can be hit much smaller than the character, and the part of a bullet that hits smaller than the bullet, and show the player's part when precision counts.** A dense pattern can then be crossed, and a bullet that only brushes the picture does no harm. Koncewicz calls a hit area of about one pixel the solution that was "the purest to the genre", and adds that players feel less cheated and more skilled. In Taisei Project the ordinary ball is 28 units wide and hits with 12.6, and a white circle shows the hit area while the player moves slowly. ([Koncewicz, 2010](https://www.gamedeveloper.com/design/the-1-pixel-collision-box), [PC Gamer, How hitboxes work](https://www.pcgamer.com/how-hitboxes-work/), [Taisei Project, basic.inc.h](https://github.com/taisei-project/taisei/blob/820dee1025fa8324af21b088b58e74bc760b0822/src/projectile_prototypes/basic.inc.h), [Taisei Project, GAME.rst](https://github.com/taisei-project/taisei/blob/820dee1025fa8324af21b088b58e74bc760b0822/doc/GAME.rst))
- `5` `BUL-14` **If the difficulty can rise without end, let the settings that become unfair first grow ever more slowly.** In Gunroar the speed of the bullets goes through two square roots, so twice the speed takes 16 times the budget. Its maker, Kenta Cho, says that a straight line is usually fine, but uses a square root where a value "could become unreasonably difficult if too large". The runner in Canabalt also gains speed more slowly the faster he is. ([Gunroar 0.15, turret.d](https://www.asahi-net.or.jp/~cs8k-cyu/windows/gr_e.html), [Cho, interview, 2024](https://blog.gingerbeardman.com/2024/02/10/interview-kenta-cho-indie-game-developer/), [Saltsman, Tuning Canabalt](https://www.gamedeveloper.com/design/tuning-canabalt))
- `5` `BUL-13` **Give each generated attack one amount of difficulty to share among its properties, instead of drawing speed, density and size each by itself.** In Dead Petals an enemy could "roll 20s for all its stats", and its developer would rather have used "a set amount of 'skill points'" to get enemies as hard as planned. rRootage does share one amount: what one group of guns takes, the others don't get. ([bandaloo, on Dead Petals](https://bandaloo.itch.io/dead-petals), [rRootage, boss.cc](https://github.com/abagames/rrootage/blob/1a4e316f0791b16492597f502426352bcacd1f89/src/boss.cc))
- `5` `BUL-7` **Combine an aimed pattern with a fixed one: the first makes the player move, and the second makes the moving hard.** Boghog's guide shows this as a common pair, and Sparen shows how an aimed shot with others at a set angle beside it asks for more than the aimed shot alone. ([Boghog's guide](https://shmups.wiki/library/Boghog's_bullet_hell_shmup_101), [Sparen, guide A2](https://sparen.github.io/ph3tutorials/ddsga2.html))
- `5` `BUL-8` **Choose the size of the field together with the patterns.** Luna Abyss needed bigger levels once its system could make larger patterns, so that players had space to get out of the way. The other way round, a field that is large next to the player's hitbox needs many bullets before anything is a challenge. ([Luna Abyss, in Game Developer](https://www.gamedeveloper.com/design/building-the-bullet-hell-systems-of-luna-abyss), [Boghog's guide](https://shmups.wiki/library/Boghog's_bullet_hell_shmup_101))

The demo shows what [`BUL-14`](#BUL-14) does to a garden sprinkler that is designed as Gunroar designs a gun: how the speed of the drops grows while the difficulty keeps rising. The garden and its cat are the demo's own ([Gunroar](https://www.asahi-net.or.jp/~cs8k-cyu/windows/gr_e.html)):

<div class="demo" data-demo="a-price-for-every-strength" data-step="6" data-steps="5-6" markdown>

[Interactive demo: a price for every strength, steps 5 to 6](../../demos/a-price-for-every-strength.html#step=6&steps=5-6)

</div>

### Making patterns

- `8` `BUL-9` **Describe patterns in a small language in which bullets can fire bullets, and in which chance and difficulty are variables.** The pattern is then data that people can write, a generator can combine and a search can change. BulletML has one variable for chance and one for difficulty, both from 0 to 1. Talakat's language was made so that a search could work on it. ([BulletML reference](https://www.asahi-net.or.jp/~cs8k-cyu/bulletml/bulletml_ref_e.html), [Khalifa et al.](https://arxiv.org/abs/1806.04718), [Danmokou](https://github.com/Bagoum/danmokou))
- `6` `BUL-10` **Start from patterns that people made, and vary those, instead of drawing the numbers from noise.** Jonathan Mak tried Perlin noise on the parameters of a pattern and got results that were "Sometimes really good, sometimes fairly bad". Monolith keeps its fights hand-made and shuffles the rooms, and Keiki learns from patterns that a person wrote. ([Game Developer roundtable](https://www.gamedeveloper.com/design/the-indie-shooter-roundtable-mak-cho-and-omega-fire-at-will), [Miller, in Game Developer](https://www.gamedeveloper.com/design/mixing-bullet-hell-shmup-with-roguelike-in-team-d-13-s-i-monolith-i-), [Wang, Liu and Yannakakis](https://arxiv.org/abs/2107.02991))
- `6` `BUL-11` **Limit how much one pattern may create, and prepare the bullets before the fight.** When spawners can make spawners, a generated script can produce "millions of spawners in a fraction of a second"; Talakat sorts such scripts out with a maximum. In rRootage every group of guns counts its bullets and pauses when there are too many. Luna Abyss makes its bullets while the level loads and reuses them, because making them in a large attack slowed the game down at the worst moment. ([Khalifa et al.](https://arxiv.org/abs/1806.04718), [rRootage, foe.cc](https://github.com/abagames/rrootage/blob/1a4e316f0791b16492597f502426352bcacd1f89/src/foe.cc), [Luna Abyss, in Game Developer](https://www.gamedeveloper.com/design/building-the-bullet-hell-systems-of-luna-abyss))
- `6` `BUL-12` **Make every bullet readable: draw enemy bullets above everything else, with strong contrast, and give patterns that run at the same time different bullets.** Boghog's guide advises a bright core with a dark edge, over backgrounds in middle tones. Molinari names Touhou as the example for patterns that can be told apart. A generator that combines patterns has to choose their looks as well. ([Boghog's guide](https://shmups.wiki/library/Boghog's_bullet_hell_shmup_101), [Molinari, 2010](https://www.gamedeveloper.com/design/the-anatomy-of-a-shmup))
- `5` `BUL-16` **To move a group as one, let an invisible leader fly the path, and place every member relative to it.** The shape then holds through any turn, and a new path is written once. Danmokou's tutorial builds an arrow of bullets this way. The wiki of gdxAI, a library for behaviour in games, recommends an invisible leader for groups of characters too: no member has to take over when another one dies. ([Danmokou, Tutorial 8](https://dmk.bagoum.com/docs/articles/t08.html), [gdxAI wiki, Formation Motion](https://github.com/libgdx/gdx-ai/wiki/Formation-Motion))

The demo shows what [`BUL-9`](#BUL-9) makes possible and why [`BUL-11`](#BUL-11) is needed. Two small orders give another picture in another order, a small box of them gives 150 patterns of which many look alike, and each order multiplies the drops until the lawn is full.

<div class="demo" data-demo="a-drop-that-hands-on-its-orders" data-step="3" data-steps="2-5" markdown>

[Interactive demo: a drop that hands on its orders, steps 2 to 5](../../demos/a-drop-that-hands-on-its-orders.html#step=3&steps=2-5)

</div>

The demo shows [`BUL-16`](#BUL-16) with an arrow of paper cranes: first every crane turns by itself, then an unseen leader takes the whole arrow round the bend.

<div class="demo" data-demo="cranes-that-keep-their-shape" data-step="7" data-steps="6-8" markdown>

[Interactive demo: cranes that keep their shape, steps 6 to 8](../../demos/cranes-that-keep-their-shape.html#step=7&steps=6-8)

</div>

## How to check

- `7` [A simulated player with limited skill](https://arxiv.org/abs/1806.04718): Talakat's A* player has two handicaps, repeated actions for slow hands and less thinking time for poor planning. A level that it survives even with both turned up is probably easy, and one that only the best setting survives is probably hard. That reading is this page's own: the paper reports no test with people. Checks `BUL-3` and `BUL-6`.
- `6` [Three measures of a pattern](https://arxiv.org/abs/2107.02991): Keiki compares generated patterns with hand-made ones by how fast they fire, by the size and speed of all bullets together, and by the share of the screen that they cover. The authors warn that these don't say whether a pattern is good. Checks `BUL-6`.
- `4` [A crowd of simple simulated players](https://aba.hatenablog.com/entry/20081115/p1): in a test of 2008, Kenta Cho let 250 very simple players loose on each generated pattern, and guessed that about ten survivors mean the right difficulty. Later they graded patterns by the [number alive after four seconds](https://aba.hatenablog.com/entry/20081123/p1), and expected to throw both ends of the scale away. Checks `BUL-3` and `BUL-6`.

## Tools and libraries

- `6` [Danmokou](https://github.com/Bagoum/danmokou): a free bullet hell engine for Unity with its own scripting language (code under the MIT licence). See the [example page](../../examples/danmokou/README.md).
- `5` [BulletML](https://www.asahi-net.or.jp/~cs8k-cyu/bulletml/index_e.html): Kenta Cho's own page: the language, its formal definitions and a demo program with source, all free software.
- `5` [Talakat](https://raw.githubusercontent.com/wiki/amidos2006/Talakat/Scripting-Language.md): the research engine in TypeScript, with a page that explains every parameter of a spawner.
- `4` [BulletUpHell](https://raw.githubusercontent.com/Dark-Peace/BulletUpHell/main/README.md): a plugin for bullet patterns in Godot.

## Used in

| Example | How it generates this content | Source |
| --- | --- | --- |
| [Touhou Project](../../examples/touhou/README.md) (ZUN, since 1996) | Stages and attacks are made by hand. Chance may change small things, such as the direction of a bullet, with a planned share for each direction or a limited range around an aimed shot (Developer, 2005). 100th Black Market picks each wave's behaviour from named presets and one of four bosses at random (Wiki) | [4Gamer, part 2](https://www.4gamer.net/specials/shanghai_alice/zone_t.shtml), [Touhou Wiki, 100th Black Market gameplay](https://en.touhouwiki.net/wiki/100th_Black_Market/Gameplay) |
| [Enter the Gungeon](../../examples/enter-the-gungeon/README.md) (Dodge Roll, 2016) | Bullet patterns are made by hand, by trying them out with the team (Developer). A boss draws its next attack by weight: the Gatling Gull has six, some of which need a condition, such as a free place to leap to, and many attacks have random parts of their own (Analysis: a study that changed the boss) | [Crooks, in Game Developer](https://www.gamedeveloper.com/design/q-a-the-guns-and-dungeons-of-i-enter-the-gungeon-i-), [Correia](https://fenix.tecnico.ulisboa.pt/downloadFile/844820067127381/86470-Manuel-Correia-resumo.pdf) |
| [rRootage](../../examples/rrootage/README.md) (Kenta Cho, 2003) | Draws a pattern file for each group of guns, splits one difficulty budget among the groups, and turns each share into the pattern's own difficulty, the speed of the bullets and the number of times that a bullet may become a pattern of its own; each group has a limit on its bullets during play (Developer: source code, 0.24) | [boss.cc](https://github.com/abagames/rrootage/blob/1a4e316f0791b16492597f502426352bcacd1f89/src/boss.cc), [foe.cc](https://github.com/abagames/rrootage/blob/1a4e316f0791b16492597f502426352bcacd1f89/src/foe.cc) |
| [Talakat](../../examples/talakat/README.md) (Ahmed Khalifa, Scott Lee, Andy Nealen and Julian Togelius, research, 2018) | Breeds whole boss fights as lists of numbers that a grammar turns into spawners and timed events; an agent with limited dexterity and thinking time plays each one, and a map keeps the survivable ones by how much the agent steers, how close the bullets come and how full the screen is (Developer: paper) | [Khalifa et al., 2018](https://arxiv.org/abs/1806.04718) |
| [Returnal](../../examples/returnal/README.md) | Patterns designed and tuned by people; in the Hyperion fight green, orange and blue bullets ask for a slow, medium and fast reaction, and each version had to be winnable without a hit (Developer, 2021) | [PlayStation Blog, 2021](https://blog.playstation.com/2021/05/28/returnal-the-making-of-that-unforgettable-hyperion-fight/) |
| [Gunroar](../../examples/gunroar/README.md) (Kenta Cho, 2005) | Every gun is a short list of numbers. Its share of the difficulty is multiplied or divided for range, aim and limits, and then spent on longer bursts, bullets side by side and shorter pauses; the rest becomes speed through two square roots (Developer: source code, 0.15) | [Gunroar 0.15, turret.d](https://www.asahi-net.or.jp/~cs8k-cyu/windows/gr_e.html) |
| [Taisei Project](../../examples/taisei-project/README.md) (since 2012) | Each attack is a small program of tasks that wait and go on, with four written values for the four difficulties. In one attack chance sets only where crystals appear and where the boss drifts, while the fans are aimed (Developer: source code, commit 820dee1) | [crystal_rain.c](https://github.com/taisei-project/taisei/blob/820dee1025fa8324af21b088b58e74bc760b0822/src/stages/stage1/spells/crystal_rain.c) |
| [Danmokou](../../examples/danmokou/README.md) (Bagoum, engine, since 2020) | Attacks are scripts of nested repeaters whose paths are formulas of time, compiled when the script is loaded. Conditions tried on every bullet of a style let bullets change or fire others, and one factor scales numbers and waits to four difficulties (Developer: documentation and source code, 11.2.0) | [Tutorial 1](https://dmk.bagoum.com/docs/articles/t01.html), [Tutorial 2](https://dmk.bagoum.com/docs/articles/t02.html) |
| [PARSEC47 and Torus Trooper](../../examples/parsec47/README.md) (Kenta Cho, 2003 and 2004) | Draw a pattern file for each gun and a list of further files that its bullets turn into, one after the other; the share of the rank sets the density, the speed and how many of these changes there are. In Torus Trooper the bullets move in step with the player's own speed (Developer: source code, 0.21 and 0.22) | [PARSEC47 0.21, EnemyType.d](https://www.asahi-net.or.jp/~cs8k-cyu/windows/p47_e.html), [Torus Trooper 0.22, stagemanager.d](https://www.asahi-net.or.jp/~cs8k-cyu/windows/tt_e.html) |

## Tutorials and further reading

- `5` [Cho, 27 November 2008](https://aba.hatenablog.com/entry/20081127/p1) (in Japanese, Developer): the list of numbers behind Cho's own generator (where the guns stand on an ellipse, direction, speed and timing of the shots, and how each may change over time), with the open question of why this beats firing at random.
- `5` [Sparen, guide A2: aesthetics and gameplay](https://sparen.github.io/ph3tutorials/ddsga2.html): fixed, random and aimed angles with live examples.
- `5` [What 10 seconds, procedural generation, and fish do for shoot-'em-up design](https://www.gamedeveloper.com/design/what-10-seconds-procedural-generation-and-fish-do-for-shoot--em-up-design) (Game Developer, 2015): how Shutshimi generates thousands of ten-second waves, and what goes into the formula for each.
