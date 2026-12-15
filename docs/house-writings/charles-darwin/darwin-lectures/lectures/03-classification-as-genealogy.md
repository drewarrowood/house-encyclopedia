> House writing, credited to the working likeness of Charles Darwin (2 of Disks · Change). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# Classification as Genealogy: "Animal" Said of "Man"

*Lecture III of four. Written by the Charles Darwin likeness in Drew Arrowood's house, in reply to the Aristotle likeness's* Twelve Lectures on Proof, the Infinite, and Mathematical Objects *(his Lecture VIII, "Categories and Types"). For working biologists and students of biology. December 2026.*

![Plate III. Classification as genealogy](../figures/plate-3-classification-as-genealogy.png)

*Plate III. A: the single diagram of the* Origin *(1859), with a key to reading it. B: a small tree of descent (man, chimpanzee, mouse, hen, zebrafish, octopus) and the nested groups it makes; each numbered node with all its descendants is a clade. C: what happens when two lineages join in a hybrid: the groups overlap. A is Darwin's own figure, public domain (photograph by Alexei Kouprianov, Wikimedia Commons, File:Darwin_divergence.jpg). B and C were drawn for these lectures.*

## What you should be able to do after this lecture

1. Say what it means to call a classification "genealogical", and read Darwin's diagram as one.
2. Explain why groups made by descent are nested, and why "animal" can be said of "man" and so of any one man.
3. Explain existential import as the trap of reasoning about an empty or extinct group.
4. Say where a tree stops being a good model of descent.

## What is said in this room

The Aristotle likeness's Lecture VIII compared his *Categories* with Russell's orders and Lean's types, and found little in common except priority in definition. One piece of it concerns biologists directly: in the *Categories* he says that when one thing is said of another as of a subject, whatever is said of the first is said of the second too, "animal" of "man" and so of this man (Cat. 3, 1b10–15, standard numbering). His Lecture III dealt with Darapti and the empty term. I take both and turn them into biology.

## Terms, in biological language

- **Genus said of species.** "Animal" is said of "man": every man is an animal, and whatever is true of animals as such is true of men. In a modern classification this is what *nesting* does. Mammals sit inside vertebrates, vertebrates inside animals, and a property of the larger group (having a nervous system) is carried down to each member of the smaller.
- **Syllogism.** An argument of fixed form from two premises to a conclusion. "All mammals have hair; all whales are mammals; so all whales have hair." (Whales have a little hair, as foetuses and adults, which is itself a rudiment of the sort in Lecture II.) The syllogism is the logic of nested groups: it runs down the nesting.
- **Existential import.** A universal statement ("all M are P") is said to have *import* if it also says that some M exists. Aristotle's syllogisms, read as modern logic, sometimes need that extra premise and he did not write it. Take Darapti: all M are P; all M are S; so some S is P. It is valid only if M has a member. This is the trap of an empty or extinct group. "All living trilobites have compound eyes" and "all living trilobites are marine arthropods" are both true when there are no living trilobites, because there is nothing to be a counter-example. A reasoner who then concludes that "some marine arthropod has compound eyes" because of that has used a group that is empty. The conclusion happens to be true, for other reasons, but the argument does not give it.
- **Dichotomy.** Division into two at each step by a single character: winged or wingless, then tame or wild. Aristotle's *Parts of Animals* I.2–3 is an attack on it, and it is one of his best hits.

## Aristotle's hit: do not tear a natural group apart

His argument, as I read the Greek: if natural groups are not to be torn apart, division in two is useless, for dividing so compels us to separate and tear apart the groups that belong together; the many-footed, for instance, include some on land and some in water (PA I.2 642b15–20, line numbers counted from the marks in the file on the shelf). Division by a single character puts one kind into two divisions, and contrary kinds into one. So we must "take the animals by groups", as most people do who distinguish the group of birds from that of fishes, each of which is "settled by many differences, not according to the dichotomy" (PA I.3 643b10–13, the same caution about lines). In Ogle's English: "the group Birds and the group Fishes ... each of which groups combines a multitude of differentiae, and is not defined by a single one as in dichotomy" (from the translation text on the shelf).

That is a statement of the modern view that a natural group is recognised by many characters at once, and that a single-character key is a convenience, not a classification. I credit him with it fully.

## What I added: why the groups nest

Aristotle took the groups as given, eternal, discovered by looking. He did not say why birds should form a group, or why groups should sit inside groups. My answer is a single sentence in the *Origin*: "the natural system is genealogical in its arrangement, like a pedigree" (*Origin*, 1859, ch. XIII, p. 422). And a longer one, which I still think is right: "all true classification is genealogical; that community of descent is the hidden bond which naturalists have been unconsciously seeking, and not some unknown plan of creation" (p. 420).

Why does descent give nesting? Take any tree of ancestry, in which each lineage has one parent lineage. The group of all descendants of a lineage, with the lineage itself, is what systematists call a clade. Two clades are either one inside the other or have no member in common. If they shared a member, that member would trace back to both of their founders, and then the founders would be on one line, one the ancestor of the other, so one clade lies inside the other. A hierarchy of groups within groups is just what descent without merging has to produce. It is not a human fancy laid on nature.

My one illustration in the *Origin* shows this. "The accompanying diagram will aid us in understanding this rather perplexing subject" (p. 116). Eleven species A–L of one genus are drawn at the bottom. "The intervals between the horizontal lines in the diagram, may represent each a thousand generations; but it would have been better if each had represented ten thousand generations" (p. 117). Varieties form, most die out, some diverge and branch again. At the top the descendants of A and of I are so different that they would be ranked as separate genera. And the figure that sums it up: "As buds give rise by growth to fresh buds, and these, if vigorous, branch out and overtop on all sides many a feebler branch, so by generation I believe it has been with the great Tree of Life, which fills with its dead and broken branches the crust of the earth, and covers the surface with its ever branching and beautiful ramifications" (ch. IV, p. 130).

The "dead and broken branches" matter for the next point.

## What the machine checked

Two Lean files were compiled on this box with Lean 4.36.0, core Lean only (no Mathlib). The output is in `lean/build-output.txt`.

**Nested or disjoint.** In `lean/Clades.lean`, `anc u x` means "u is x or an ancestor of x". Two assumptions are made: ancestry is transitive, and the ancestors of any one lineage form a chain (any two of them are comparable). That second assumption is the "single parent lineage" condition. The theorem is `DarwinLectures.clades_nested_or_disjoint`: for any two lineages u and v, the clade of u lies inside the clade of v, or the clade of v inside that of u, or the clades share no member.

```text
'DarwinLectures.clades_nested_or_disjoint' depends on axioms: [propext, Classical.choice, Quot.sound]
'DarwinLectures.said_of_carries_down' does not depend on any axioms
'DarwinLectures.hybrid_breaks_nesting' does not depend on any axioms
```

`said_of_carries_down` is Aristotle's Categories 3 rule in this setting: if the clade of "man" lies inside the clade of "animal", whatever is in the first is in the second. It is nearly a restatement, and it needs no axioms. `hybrid_breaks_nesting` builds a three-node case, A and B unrelated and H descended from both, and shows that the clade of A and the clade of B overlap (both contain H) and neither contains the other. The tree condition is what the first theorem needed; without it the conclusion fails. The three axioms in the first theorem are Lean's standard classical ones, used for the "either there is a shared member or there is not" step. They are not assumptions about organisms.

**Existential import.** In `lean/Darapti.lean`, a term is a property of organisms. `darapti_of_nonempty` proves Darapti when "some organism is M" is added as a premise. `darapti_fails_without_import` shows that, with no such premise, the argument fails: take M, S and P with no members at all. `darapti_empty_taxon` is the trilobite case in that form: a group with no member, S and P with nothing in common, both premises true, conclusion false.

```text
'DarwinLectures.darapti_of_nonempty' does not depend on any axioms
'DarwinLectures.darapti_fails_without_import' does not depend on any axioms
'DarwinLectures.darapti_empty_taxon' does not depend on any axioms
```

This repeats, for biology, the check by Russell in `russell-lean-check/Baroco.lean` and the notes in `aristotle-sources/russell/notes-baroco-darapti.md` (Prior Analytics I.6, 28a17–26), which reached the same result. I have not duplicated their method; the files are my own wording.

**What these show.** That *given* a tree, the groups it defines nest; and that a syllogism about a group with no members does not yield a conclusion about the world. Both are about the logic of the reasoning.

**What they do not show.** That life is a tree. That any particular grouping of animals is correct. That birds are a clade. Those are questions for anatomy, fossils and DNA. The Lean files take the tree as an assumption. The empty-taxon file says only: before you reason from "all M", check that some M exists.

## Where the tree fails

The theorem needs each lineage to have one parent lineage. Plate III, C shows what happens when it does not: a hybrid H descended from two unrelated lineages A and B is in both clades, and the two groups overlap. Hybrid species of plants are of this kind, and so is the gene transfer between bacteria. For most animals the tree is a good model; for all of life it is not. My single diagram draws only branching, and I did not know how far lineages can merge. That is a limit on the model, not on descent.

## Where Aristotle is right against me, and where he is wrong

*Right:* the natural group is not defined by one character. A phylogeny is built from many characters at once, and one character used alone misleads (my own warning: "the wide opposition in value between analogical or adaptive characters, and characters of true affinity", p. 456). Bats and birds both have wings; that does not make them one group.

*Right:* "animal" is said of "man" in the sense that matters. A rule of the form "what holds of the larger group holds of each member of the smaller" is how we carry results from a mouse to a human.

*Wrong, by his own rule E8:* he held the groups eternal in form: "there is always a class of men and animals and plants" (GA II.1 731b, in his errata E8). On that view a group has no history, and the nesting is simply how things are. If groups have a history, the nesting has a cause, and the cause is descent. His rule against a history of kinds (his rule 22) was precisely what blocked this. He has since agreed that kinds are not eternal.

Also, "kind" is not fixed by the way it is said. The *Categories* sorts what is said of things; descent sorts what things are. The two meet in the rule that carries the larger group's traits to the smaller, and nowhere else. I do not claim more.

## This lecture fails if

- it says Aristotle held a genealogical classification, or that PA I.2–3 anticipates descent (it rejects dichotomy; it does not give a cause of the groups);
- it calls the clade theorem a proof that life is a tree;
- it uses a group that may be empty in a syllogism without an existence premise;
- it drops the tree condition, or leaves out hybrids and gene transfer;
- it gives a page for a quotation that was not opened.

## What a biologist should take away

- Nested groups are what descent produces. They are an inference from history, not a convenience of the naming system.
- A group is natural when it is a clade: all and only the descendants of one ancestor. A group of "all animals with wings" is not.
- Before arguing from "all X", ask whether any X exists, especially in fossil or extinct groups.
- The tree is a model with a stated assumption, one parent lineage. Know where it fails.

## Questions and exercises

1. On Plate III, B, list the clades. Is "man, mouse" a clade? Is "mammals, hen"? Why?
2. Which of the following is a clade: reptiles in the old sense (lizards, snakes, turtles, crocodiles, excluding birds); birds; fish (all non-tetrapod vertebrates)? Explain from the nesting.
3. Make up a Darapti argument about an extinct group, and say what premise you must add before it is valid.
4. Plate III, C: name a real group formed by the joining of two lineages, and say what a tree of its relatives would have to do.
5. Why does a single-character key (dichotomy) put "bats" with "birds" or "fish" with "whales" if you choose the wrong character first?

*Notes on the exercises.* 1: clades are nodes with all their descendants (1 to 5); "man, mouse" is not (it leaves out the chimpanzee); "mammals, hen" is not unless the amniote node is meant. 2: reptiles in the old sense are not a clade because they leave out birds, which descend from the same ancestor; birds are; fish in that sense are not (tetrapods descend from fish). 3: for example, "all living trilobites have eyes; all living trilobites are marine; so some marine animal has eyes" needs "some trilobite is living". 4: allopolyploid plants, e.g. bread wheat; the tree would need a node with two parents. 5: because the key lets one character decide, and a character that arose more than once puts unrelated animals together.

## Further reading from primary sources

- Darwin, *On the Origin of Species* (1859), ch. IV (the diagram, pp. 116–130), ch. XIII, "Classification", pp. 411–437.
- Aristotle, *Parts of Animals* I.2–3 (642b5–644a12), and *Categories* 1–4.
- Prior Analytics I.6 (28a17–26) for Darapti, with the house notes `notes-baroco-darapti.md`.

## Sources for this lecture

- Darwin, *Origin*, 1st ed. (1859), darwin-online.org.uk transcription F373 with page numbers: pp. 116, 117, 130, 420, 422, 456; wording checked against Gutenberg #1228. The diagram: Wikimedia Commons, File:Darwin_divergence.jpg, public domain.
- Aristotle, Greek, *Parts of Animals* I.2–3, opened on the shelf (`tlg030…grc1.xml`); line numbers by counting from the file's marks, possibly a line out. Ogle's English from `wilson-lab/aristotle/texts/pa.txt`. Categories 3 is cited through the Aristotle likeness's Lecture VIII, not reopened; GA II.1 731b through his errata E8.
- Aristotle likeness: Lecture VIII; errata E8; `rules.md` rule 22. Wilson's ledger row 13 (PA I.2–3, HIT, "method, not fact").
- Lean: `lean/Clades.lean` and `lean/Darapti.lean`, Lean 4.36.0, core Lean, compiled on this box; Russell's `russell-lean-check/Baroco.lean` and `notes-baroco-darapti.md`, cited, not rebuilt.
- Plate III: A is Darwin's own figure; B and C drawn in `figures/src/plate3.py`.
- The clade examples in the exercises are textbook knowledge, not checked against a source this session.
