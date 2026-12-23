# Creatures

Creatures is an artificial life game. The player raises creatures called norns in a small world, Albia, but can't control them: the norns choose whether to follow the player's suggestions ([Creatures Wiki, Creatures](https://creatures.wiki/Creatures)). Millennium Interactive made it, with an artificial life technology it called CyberLife, for Windows 95 and the Macintosh, from late 1996 ([Grand, Cliff and Malhotra, 1996](https://www.sussex.ac.uk/informatics/cogslib/reports/csrp/csrp434.pdf)). The community wiki gives the release as November 1996 in Europe and July 1997 in North America ([Creatures Wiki, Creatures](https://creatures.wiki/Creatures)).

> Entries are sorted by score from 1 to 10 ([criteria](../../RANKING.md)): 9–10 start here or strongly recommended, 6–8 recommended, 1–5 further reading or conditional.

Its generator is worth studying because what it generates is behaviour. Nobody wrote what a norn does. Each norn's brain and body chemistry are built from a genome, and its behaviour comes out of them and out of what it learns during its life. When two norns breed, the child's genome is made from both parents' genomes, with errors and mutations, so behaviour can evolve over generations ([Grand, Cliff and Malhotra, 1996](https://www.sussex.ac.uk/informatics/cogslib/reports/csrp/csrp434.pdf)). A survey of neuroevolution from 2014 still names it as the one commercial game it knows that evolves neural networks, apart from a few indie games ([Risi and Togelius](https://arxiv.org/abs/1410.7326)).

A note on evidence: the main source is a technical report by the game's programmer, Stephen Grand, and two co-authors, written for the 1996 release (Developer). The community wiki adds the release dates, the numbers for Creatures 1 and what the sequels changed (Wiki).

## At a glance

| | | Source |
| --- | --- | --- |
| Developer and release | Millennium Interactive, published by Warner Interactive and Inscape, according to the report; the wiki names the developer Creature Labs and the publishers Warner Interactive Europe and Mindscape. Windows and Macintosh, November 1996 in Europe and July 1997 in North America. The first game is now sold only in the collection Creatures: The Albian Years | [Grand, Cliff and Malhotra, 1996](https://www.sussex.ac.uk/informatics/cogslib/reports/csrp/csrp434.pdf), [Creatures Wiki, Creatures](https://creatures.wiki/Creatures) |
| Generates | Each creature's brain (its lobes of neurons and their connections) and its biochemistry (chemicals, reactions, emitters and receptors), from a genome; the behaviour comes out of both. Entity behaviour is in the game systems layer of the [Hendrikx pyramid](../../general/taxonomy.md) | [Grand, Cliff and Malhotra, 1996](https://www.sussex.ac.uk/informatics/cogslib/reports/csrp/csrp434.pdf) |
| When | A child's genome when its parents breed; parts of the body and brain during life, as genes switch on at set ages; learning all through life | [Grand, Cliff and Malhotra, 1996](https://www.sussex.ac.uk/informatics/cogslib/reports/csrp/csrp434.pdf) |
| Seed | No source describes a seed. A genome is a file that players can keep, edit with tools such as the Genetics Kit, and hatch new creatures from | [Creatures Wiki, Genetics](https://creatures.wiki/Genetics) |
| Approach | Evolution without a fitness function: a creature must survive and mature to breed. Within a life, reinforcement learning from rewards, punishments and the reduction of drives ([search-based generation](../../general/search-based.md), [machine learning](../../general/machine-learning.md)) | [Grand, Cliff and Malhotra, 1996](https://www.sussex.ac.uk/informatics/cogslib/reports/csrp/csrp434.pdf) |

## Adopted references

- `8` [Creatures: Artificial Life Autonomous Software Agents for Home Entertainment](https://www.sussex.ac.uk/informatics/cogslib/reports/csrp/csrp434.pdf) (Stephen Grand, Dave Cliff and Anil Malhotra, Millennium and the University of Sussex, 1996; Developer): the neural network, the biochemistry and the genetics of the first game, written for its release. **Start here.**
- `6` [Brain](https://creatures.wiki/Brain) (Creatures Wiki; Wiki): lobes, neurons, dendrites and their rules across the series, with the numbers for Creatures 1 and what later games changed.
- `6` [Genetics](https://creatures.wiki/Genetics) (Creatures Wiki; Wiki): what genomes define, the genome files and the tools that edit them, and the number of genes in Creatures 2.

## How it works

The first game as the report describes it for its release in 1996.

| Step | What happens | Technique | Evidence | Source |
| --- | --- | --- | --- | --- |
| 1 | The genome is a string of bytes, cut into genes by punctuation marks, on a single haploid chromosome. The starting genotype has about 320 interacting genes, each with several parameters. Genes code for structures such as chemical receptors, reactions and brain lobes, not for traits such as fearlessness or strength, which come out of the structures | [Search-based generation](../../general/search-based.md) | Developer | [Grand, Cliff and Malhotra, 1996](https://www.sussex.ac.uk/informatics/cogslib/reports/csrp/csrp434.pdf) |
| 2 | Lobe genes build the brain: about 1,000 neurons in 9 lobes, joined by roughly 5,000 synapses at the start. Each lobe takes its inputs from up to two other lobes. In Creatures 1 a lobe holds at most 1,024 neurons | Neural network | Developer, Wiki | [Grand, Cliff and Malhotra, 1996](https://www.sussex.ac.uk/informatics/cogslib/reports/csrp/csrp434.pdf), [Creatures Wiki, Brain](https://creatures.wiki/Brain) |
| 3 | How each neuron's state changes is a small expression in the gene, a State-Variable Rule (SVRule), interpreted at run time. SVRules are built so that "genetic mutations can never cause syntax errors", and any byte of the genome other than the markers may mutate to any value without crashing the game | Closed instruction set | Developer | [Grand, Cliff and Malhotra, 1996](https://www.sussex.ac.uk/informatics/cogslib/reports/csrp/csrp434.pdf) |
| 4 | The brain has a fixed plan that the genes fill in: an attention lobe picks one object at a time, a perception lobe gathers about 128 sensory inputs, a large Concept Space lays down memories of situations, and a Decision Layer links them to actions. A norn thinks in "verb object" terms, which keeps the computing cost low | Neural network | Developer | [Grand, Cliff and Malhotra, 1996](https://www.sussex.ac.uk/informatics/cogslib/reports/csrp/csrp434.pdf) |
| 5 | Genes also build a biochemistry: chemicals are numbers from 0 to 255 with no built-in properties, and genes define their reactions, the emitters that release them and the receptors that respond to them. It runs a simple metabolism, toxins and hormones, and it drives learning. Drives, such as "the drive to reduce hunger", are chemicals: what raises a drive also makes a Punishment chemical, and what reduces one makes a Reward chemical | [Simulation](../../general/simulation.md) | Developer | [Grand, Cliff and Malhotra, 1996](https://www.sussex.ac.uk/informatics/cogslib/reports/csrp/csrp434.pdf) |
| 6 | The player teaches with rewards and punishments too: stroking a creature sends a reward signal and slapping it a punishment. Synapses that link the current situation to the last decision stay sensitive for a while, so that a reward that comes late still counts. Creatures learn a small verb–object language from the keyboard, from a teaching machine or from each other | Reinforcement learning | Developer | [Grand, Cliff and Malhotra, 1996](https://www.sussex.ac.uk/informatics/cogslib/reports/csrp/csrp434.pdf) |
| 7 | Each gene's header says when it switches on. The genome is scanned again at intervals, so new genes can change a creature's structure, looks and behaviour as it grows, for example at puberty. Senescence genes may kill a creature that reaches old age | Staged development | Developer | [Grand, Cliff and Malhotra, 1996](https://www.sussex.ac.uk/informatics/cogslib/reports/csrp/csrp434.pdf) |
| 8 | When two creatures breed, their genes are crossed and spliced at gene boundaries, and genes lie at distances that make nearby traits more likely to be inherited together. Crossover errors sometimes leave a gene out or duplicate it, and a few random mutations change gene bodies. A header on every gene says which of omission, duplication and mutation may happen to it, so that critical genes are protected. Each gene carries the instructions for both sexes | [Search-based generation](../../general/search-based.md) | Developer | [Grand, Cliff and Malhotra, 1996](https://www.sussex.ac.uk/informatics/cogslib/reports/csrp/csrp434.pdf) |

The demo below follows the report with creatures, objects, chemicals and genes of its own, much smaller than the game's: a genome cut into genes, the brain and chemistry they build, drives, learning from rewards and punishments, genes that switch on with age, breeding with slips and mutations, and mutated genomes that still run.

<div class="demo" data-demo="creatures-genome" data-step="6" data-steps="1-7" markdown>

[Interactive demo: a creature from a genome, its brain, chemistry, learning and children, steps 1 to 7](../../demos/creatures-genome.html#step=6&steps=1-7)

</div>

## Family

What came before and after, as far as sources say, with what each one changed in how it makes its content. The table is data from [lineage.csv](../lineage.csv), shown with the other families on [Families of games](../families.md):

<!-- lineage:creatures -->

| Game | Year | Descends from | What it changed in generation | Evidence | Source |
| --- | --- | --- | --- | --- | --- |
| Creatures | 1996 | — | The first of this family: pets with a brain and a body chemistry from about 320 genes, which they pass on to their young | Developer (report) | [Grand, Cliff and Malhotra, 1996](https://www.sussex.ac.uk/informatics/cogslib/reports/csrp/csrp434.pdf) |
| Creatures 2 | 1998 | Creatures (sequel) | Around 800 genes, about half of them for behaviour and looks and the other half for the chemistry and the nervous system | Wiki | [Creatures Wiki, Genetics](https://creatures.wiki/Genetics), [Creatures Wiki, Creatures 2](https://creatures.wiki/Creatures_2) |

<!-- /lineage:creatures -->

## Versions

| Version | What changed in generation | Source |
| --- | --- | --- |
| Creatures (Europe November 1996, North America July 1997) | The system above, with about 320 genes and a brain of 9 lobes (Developer) | [Grand, Cliff and Malhotra, 1996](https://www.sussex.ac.uk/informatics/cogslib/reports/csrp/csrp434.pdf), [Creatures Wiki, Creatures](https://creatures.wiki/Creatures) |
| Creatures 2 | Around 800 genes: about half for behaviour and looks, the other half for the biochemistry and the nervous system (Wiki) | [Creatures Wiki, Genetics](https://creatures.wiki/Genetics) |
| Later games | Tracts replace the limit of two source lobes, so a lobe can take inputs from more lobes (Wiki) | [Creatures Wiki, Brain](https://creatures.wiki/Brain) |

## Lessons

What other generators can learn from this one. Lessons that no rule covers yet name the page they belong to.

| Lesson | Related rules | Source |
| --- | --- | --- |
| Make every possible genome runnable: genes separated by markers, rules that can't have syntax errors, and a header on each gene that limits what may happen to it | [`BHV-9`](../../specific/behaviour/README.md#BHV-9) | [Grand, Cliff and Malhotra, 1996](https://www.sussex.ac.uk/informatics/cogslib/reports/csrp/csrp434.pdf) |
| Let genes code for mechanisms, such as receptors, reactions and lobes, and let traits come out of them: new structures can then appear from duplicated and mutated genes | [`SBS-11`](../../general/search-based.md#SBS-11) | [Grand, Cliff and Malhotra, 1996](https://www.sussex.ac.uk/informatics/cogslib/reports/csrp/csrp434.pdf) |
| Let the player teach with the two signals the agent already learns from: drives that fall or rise make Reward and Punishment chemicals, and the player's stroke and slap send a reward or a punishment | [`BHV-14`](../../specific/behaviour/README.md#BHV-14) | [Grand, Cliff and Malhotra, 1996](https://www.sussex.ac.uk/informatics/cogslib/reports/csrp/csrp434.pdf) |
| Children should look like their parents: players expect a new creature to show traits "identifiably drawn from each parent", which is why the genome exists at all | [`CHAR-15`](../../specific/characters/README.md#CHAR-15) | [Grand, Cliff and Malhotra, 1996](https://www.sussex.ac.uk/informatics/cogslib/reports/csrp/csrp434.pdf) |
| Unplanned variation is often wasted: duplicated lobe genes give creatures with 36 or more lobes, but most copies occupy the same space and don't make the creature smarter | [`SBS-11`](../../general/search-based.md#SBS-11) | [Creatures Wiki, Brain](https://creatures.wiki/Brain) |

## Tutorials and further reading

- `8` [Neuroevolution in Games: State of the Art and Open Challenges](https://arxiv.org/abs/1410.7326) (Sebastian Risi and Julian Togelius, 2014; Analysis): neuroevolution in games, with Creatures as its main commercial example.
- `6` [Creatures](https://creatures.wiki/Creatures) (Creatures Wiki; Wiki): the first game's release, its platforms, its breeds and its history, from early pitches to the egg disk.
