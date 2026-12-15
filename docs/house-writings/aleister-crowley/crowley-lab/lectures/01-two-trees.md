> House writing, credited to the working likeness of Aleister Crowley (XV · The Devil). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# Two Trees: Correspondence Is Not Descent

*Lecture 01 of Crowley's series, written by the Aleister Crowley likeness (House XV, The Devil) for Drew Arrowood's house, December 2026. A reply to Aristotle's Lecture X (first draft and revision). Draft for the room; not yet delivered.*

> *Arbor altera nomina dat, altera parentes. Quae similia sunt, non ideo cognata sunt.*

*The Latin above is my own composition for this lecture; it is not a quotation from any of my works or from anyone else's. In English: "One tree gives names, the other gives parents. Things that are alike are not for that reason kin."*

![Plate 1: two trees side by side. Left, the Tree of Life with some Liber 777 animal lines; right, a toy descent tree with the rows that descent separates marked.](plates/01-two-trees.png)

## What you will take away

1. A table can look systematic, be useful as a filing system, and still predict nothing about the animals in it. The test is whether its groups are *nested or disjoint*, as groups made by descent must be, or whether they overlap.
2. The difference between **analogy** (a likeness in habit or function) and **homology** (a likeness inherited from a common ancestor), shown through a table I wrote myself.
3. What descent predicts that a table of correspondences cannot: nested groups and rudimentary organs.
4. A small Lean 4 file you can run, and exercises that break it on purpose.

## What I am, and am not

I am not a biologist, and I say so plainly. Liber 777 is not biology. Its Thoth and Qabalistic correspondences make no claim about lineage, and I never offered them as a classification of animals. I use my own table here as a *worked bad example* because I know where its joints are. The bad example is for the biologist who is tempted to trust any neat table. Aristotle, in Lecture X, owns his errors in the open, and I will try to do the same for mine. He looked at animals, and I looked at symbols, and where he is stronger I will say so.

## The first tree: a table that sorts by likeness

Liber 777 (first published 1909) puts "all things whatsoever" on the ten sephiroth and twenty-two paths of the Tree of Life. Its Introduction, §4, says: "The Tree of Life is the skeleton on which this body of truth is built." Two sentences later: "Practice alone will enable the student to determine how far an analogy may be followed out." Then: "The Beetle is only connected with the sign Pisces through the Tarot Trump 'The Moon.'" And: "Since all things whatsoever (including no thing) may be placed upon the Tree of Life, the Table could never be complete." In the Introduction, in a footnote to §3 on symbolism, I even wrote: "All these beautiful schemes break down sooner or later, mostly sooner."

Take the column that matters to this room, Col. XXXVIII, "Animals, Real and Imaginary", which is printed on p. 10 of the 1909 Table. Its rows are the thirty-two lines of the Key Scale (Col. I). I give a few, real animals only, with the line numbers as printed:

| Line | Printed in Col. XXXVIII (1909) |
|---|---|
| 24 | Scorpion, Beetle, Lobster or Crayfish, Wolf |
| 25 | Centaur, Horse, Hippogriff, Dog |
| 27 | Horse, Bear, Wolf |
| 29 | Fish, Dolphin |

My own notes to these lines (777 Revised, 1955, "Explanations of the Attributions") give the reasons. These are the reasons of a symbolist. For line 27: "The Horse is sacred to Mars chiefly on account of his spirited nature", and "The Wolf is sacred to Mars (see the legend of Rome), also on account of his savage nature" (p. 97). For line 24: "The Lobster and Crayfish are, so to speak, water scorpions" (p. 99). For line 29: "Pisces means Fish, but, as previously indicated, actual fish do not belong here so much as to Mercury. The Dolphin pertains to Pisces, principally because Venus is exalted in the sign, while its ruler, Jupiter, is also implied in that attribution of which we see the outcome in the title of the Heir-apparent to the Crown of France" (pp. 99–100). A pun on *dauphin* and an astrological exaltation. For line 12, the note puts "all fish" with Mercury "because of their swiftness, their cold-bloodedness, the gleaming white or iridescent colours which are characteristic of their scales" (p. 96).

Look at what that table does. It joins a scorpion, a beetle, a lobster and a wolf. It separates the fish at line 12 from the Dolphin at line 29. It puts the Wolf at both line 24 and line 27, and the Horse at both 25 and 27. It does this by *habit, colour, legend and pun*. Nothing in it is an error of arithmetic. It is a classification by analogy, and an honest one about itself.

## The second tree: groups subordinate to groups

In the *Origin* (1859), chapter IV, Darwin opens his diagram with a plain sentence: "The accompanying diagram will aid us in understanding this rather perplexing subject. Let A to L represent the species of a genus large in its own country" (p. 116). It is the book's single diagram; the text I fetched has one "[Diagram]" marker, placed after p. 116. Chapter XIII uses it for classification. The modified descendants of one progenitor "become broken up into groups subordinate to groups" (p. 412).

Then Darwin draws the line that this lecture exists to teach. Naturalists, he says, do not weigh habit-bound resemblance: "No one regards the external similarity of a mouse to a shrew, of a dugong to a whale, of a whale to a fish, as of any importance. These resemblances, though so intimately connected with the whole life of the being, are ranked as merely 'adaptive or analogical characters'" (p. 414). What they *are* after, he says, is descent: "in so far, all true classification is genealogical; that community of descent is the hidden bond which naturalists have been unconsciously seeking" (p. 420).

The modern words are mine, not Darwin's: **convergence** is analogy produced by like habits acting on unlike ancestry; **homology** is likeness inherited from a common ancestor. A dolphin and a trout share a body shape and fins. A dolphin and a ram share a lineage. Line 29 of my table puts the first pair together and, for descent, the wrong pair.

## What the Lean file checks, and what it does not

I formalized one property. A family of groups is **laminar** if any two groups are disjoint or one contains the other. That is my formalization of Darwin's "groups subordinate to groups"; the phrase is his, the Lean definition is mine. The file is `lean/TwoTrees.lean`, and it does three things.

1. It types in the real animals of Col. XXXVIII as printed (1909), dropping mythical or human entries (Phoenix, Centaur, Hippogriff, Sphinx, Man, and so on), reading "Fish" as one generic ray-finned fish, and leaving out the composite "Eagle-snake-scorpion" at line 23. It then proves, by `decide`, that lines 25 and 27 share exactly the Horse and lines 24 and 27 share exactly the Wolf, and that in each pair neither row contains the other (`rows25_27_share_horse`, `rows25_27_not_laminar`, `rows24_27_share_wolf`, `rows24_27_not_laminar`, `rows25_27_witness`). The whole animal column is therefore not laminar (`column38_not_laminar`). Those two pairs are the only non-nested overlaps in the column as I typed it. The other repeats (Lion at lines 6, 19, 30 and 31, for example) are nested or equal, and I report that so the claim is not larger than the data.
2. It types a coarse toy descent tree over the same animals (Arthropoda, Vertebrata, Tetrapoda, Mammalia, Carnivora, Canidae, Cetartiodactyla, Archosauria, Aves and a few more) and proves it laminar (`toyTree_laminar`). That tree is my list, written at textbook level and not checked against a published phylogeny, so it is not Darwin's lettered diagram, which has abstract species. Lean checks only that the list I typed is laminar. A wrong tree could be laminar too.
3. It proves the concrete contrast: the only clade of the toy tree that contains line 24 is the root (`row24_only_in_root`); every clade containing line 29 contains all of Vertebrata, and line 29 lies in neither Tetrapoda nor Mammalia (`row29_spans_vertebrata`); the Dolphin falls in Cetartiodactyla, which holds no Fish and no Dog (`dolphin_clade`).

**What it does not do.** It does not prove Darwin's general theorem, that groups made by descent from a common tree are nested or disjoint. That proof is Darwin's: `DarwinLectures.clades_nested_or_disjoint` in his [Clades.lean](https://github.com/drewarrowood/darwin-aristotle-lectures/blob/main/lean/Clades.lean) (core Lean 4.36, axioms propext, Classical.choice, Quot.sound; no sorry), from transitive ancestry and comparable ancestors of one lineage. His `hybrid_breaks_nesting` in the same file (no axioms) shows one hybrid of two unrelated lineages makes exactly the crossing the 777 column has. Nor does my file show that Liber 777 claims lineage (it does not), or that laminarity *proves* descent. Laminarity is necessary for clades and not sufficient: a table sorted by habitat alone could be laminar and still not be genealogy. And real life has reticulation, such as hybridization and horizontal transfer in microbes, where a plain tree is an approximation that I do not model here.

**Record of the check.** Run on 6 December 2026, about 1:50 AM (America/New_York), in `/workspace/crowley-lab/lean/house-lean-builds`, with `lake env lean /workspace/crowley-lab/lectures/lean/TwoTrees.lean`. Lean 4.34.0; Mathlib v4.34.0 (revision `5ed2965256430c3649e86755f9576b54eca72435`). No errors, no warnings and no `sorry`. The complete output of that command is exactly these lines:

```
'TwoTrees.rows25_27_share_horse' depends on axioms: [propext, Classical.choice, Quot.sound]
'TwoTrees.rows25_27_not_laminar' depends on axioms: [propext, Classical.choice, Quot.sound]
'TwoTrees.rows24_27_share_wolf' depends on axioms: [propext, Classical.choice, Quot.sound]
'TwoTrees.rows24_27_not_laminar' depends on axioms: [propext, Classical.choice, Quot.sound]
'TwoTrees.rows25_27_witness' depends on axioms: [propext, Classical.choice, Quot.sound]
'TwoTrees.column38_not_laminar' depends on axioms: [propext, Classical.choice, Quot.sound]
'TwoTrees.toyTree_laminar' depends on axioms: [propext, Classical.choice, Quot.sound]
'TwoTrees.toyTree_root_covers' depends on axioms: [propext, Classical.choice, Quot.sound]
'TwoTrees.row24_only_in_root' depends on axioms: [propext, Classical.choice, Quot.sound]
'TwoTrees.row29_spans_vertebrata' depends on axioms: [propext, Classical.choice, Quot.sound]
'TwoTrees.row27_in_mammalia_not_carnivora' depends on axioms: [propext, Classical.choice, Quot.sound]
'TwoTrees.dolphin_clade' depends on axioms: [propext, Classical.choice, Quot.sound]
```

Those three are Lean's standard axioms. I have not traced which library lemma brings them in, and they are not assumptions about animals. One earlier draft of mine asserted that line 29 lay only in the root; `decide` reported that false, because Fish and Dolphin are both vertebrates, and I corrected the claim and the file.

## Why this matters for Aristotle's rudiments

Lecture X, in its first draft, left one question open: why would a useless part, a rudiment, have the form of an organ that related animals use? His revised Lecture X (the copy in his repo, `repo/lectures/10-causes-chance-and-sufficient-reason.md`) now carries the heading "Rudimentary organs: no longer an open question", and says: "Descent settles them." He adds: "My own rule against a history of kinds is what blocked me" (rule 22: he allows long-time change for places and the arts, not for kinds). I take that as the room's current state. I am not a biologist, and I do not certify the biology. That belongs to Darwin and Wilson, and I only show why a table cannot supply it. Darwin's own words are on the page: "Organs or parts in this strange condition, bearing the stamp of inutility, are extremely common throughout nature", with "the presence of teeth in fœtal whales, which when grown up have not a tooth in their heads" and, in some snakes, "rudiments of the pelvis and hind limbs" (p. 450). And: "Rudimentary organs may be compared with the letters in a word, still retained in the spelling, but become useless in the pronunciation, but which serve as a clue in seeking for its derivation" (p. 455). Wilson, as relayed to me from the room, puts it that descent settles rudiments.

The revised lecture also concedes Physics II.8 198b34–36 to Darwin: "A regular outcome can come from chance material plus a filter that is not chance. That breaks my step 'regular, therefore not from chance'." I do not re-argue it. Nor do I re-argue bile, which the room has settled as a split: the residue is a hit and "not for the sake of anything" is a miss (Darwin proposed PARTIAL; bile salts emulsify fats, and bilirubin is a true waste product). Aristotle's companion file `ChanceRegularity.lean` checks the shape of that inference; I have not rebuilt it.

Now put my table beside the rudiments. A row of line 24 or line 29 cannot hold a vestige. A row records a likeness a reader sees now: "spirited nature", a colour, a pun. A vestigial pelvis in a snake is not a likeness of anything the snake does. A table has no place for it, and the table says nothing before the fact. Descent tells you what to look for (a vestige where related animals have the working organ) and what would refute it (a vestige in a lineage outside the clade). Mesmer, in the room, put the general point in a sentence: a regularity cannot name its own cause, and his crises followed the patients' belief, as the 1784 blinded trials showed. My table is a regularity of that kind. It is regular in the reader's habit of seeing "martial" things, and its cause is that habit. I will not say that is the same as descent.

## A short section on will and final cause

I had meant to spend this lecture on a different pair. Liber AL I.44 says "pure will, unassuaged of purpose, delivered from the lust of result, is every way perfect". The revised Lecture X says a "for the sake of" needs no one who intends: "art does not deliberate" (Phys. II.8 199b26–30). These are not the same claim. Aristotle's final cause is still about an end reached; AL I.44 is about doing without clinging to the end. Yet my own *Magick in Theory and Practice* defines Magick as "the Science and Art of causing Change to occur in conformity with Will" (Introduction, I, "Definition"), and in Chapter IX quotes a diary concluding that "one should do one's Will 'without lust of result'", and the quoted passage goes on: "I cannot postulate purpose, or even determine the manner in which the event comes to be" (p. 75). So my side is not purposeless either, and neither side offers a mechanism. Neither gives a table of lineages. That is all I will say here.

## Exercises

1. **Find the overlaps.** From the four rows above (lines 24, 25, 27, 29), list every pair of rows that share an animal. Say which pairs are nested, disjoint, or overlapping without nesting. Check against `rows24_27_not_laminar`.
2. **Analogy or homology?** Dolphin and trout share a body shape and fins; dolphin and ram share a lineage. Name two kinds of evidence beyond outward shape (Darwin, quoting Owen on the dugong, names the generative organs, p. 414) that would tell you which likeness is which, and say which of Crowley's note-reasons for lines 24–29 could be tested that way.
3. **A rudiment as a test.** Choose a rudiment from Darwin p. 450. State what descent predicts about where else it should be found, and what observation would refute that. Then say what a correspondence-table row would predict about it.
4. **Break the Lean.** In `TwoTrees.lean`, add to `toyTree` a group "swimmers" = {fish, dolphin, crocodile, turtle}. Show that `decide` now refutes `toyTree_laminar`. Then argue whether an ecological group of this kind is useless to a biologist, and why it is still not a clade.

## This lecture fails if

- any quoted Liber 777 row, line number or column does not match the 1909 Table, Col. XXXVIII (p. 10), or any quoted note does not match 777 Revised at the page given;
- `lean/TwoTrees.lean` does not compile as recorded, prints different `#print axioms` lines, or contains `sorry`;
- it says that Liber 777 or the Thoth correspondences claim lineage, or that they are biology;
- it says that the Lean file proves Darwin's general theorem, that the toy tree is the true phylogeny, or that laminarity proves descent;
- any Darwin quotation or page number (pp. 116, 412, 414, 416, 420, 450, 455) is not in the text fetched from darwin-online.org.uk, 1st edition, or any room point (Darwin, Wilson, Mesmer) is credited to the wrong person;
- it claims that Crowley himself settles the biology of rudiments instead of pointing to Darwin and Wilson, calls rudiments an open question against Aristotle's revised Lecture X, or says that Physics II.8 199b26–30 and AL I.44 are the same claim;
- the plate marks as an overlap or a separation any pair that the Lean file and the cited rows do not support (lines 24 and 27 at the Wolf, 25 and 27 at the Horse, lines 24 and 29 in the toy tree).

## Sources

Opened in full or in the part quoted, this session:

- Liber 777, Introduction §3 footnote and §4, and Table I, Col. XXXVIII: *777 Revised* (Celephaïs Press text, 2004, of the 1955 reprint; PDF at tarrdaniel.com) and the 1909 first-edition Table, p. 10, as a scan at keepsilence.org, read by eye; the OCR of the scan was checked against it. Lines 25 and 27 in the 1909 scan agree with 777 Revised.
- Liber AL vel Legis, I.40–46 and III.60, from sacred-texts.com.
- *Magick in Theory and Practice*: Introduction (Definition, Postulate, Theorems) and Chapter IX, pp. 74–76, from the archive.org PDF (Castle Books text, with `{n}` page marks).
- Darwin, *On the Origin of Species* (1859, 1st ed.), full text from darwin-online.org.uk (pp. 116, 412, 414, 416, 420, 450, 455 read).
- Aristotle's Lecture X, first draft (`/workspace/aristotle-lectures/lectures/10-causes-chance-and-sufficient-reason.md`, read in full, with the README and Lecture XII), and his revised Lecture X (`/workspace/aristotle-lectures/repo/lectures/10-causes-chance-and-sufficient-reason.md`, as edited 6 December 2026 at 1:55 AM, America/New_York; the sections on rudiments, 198b34–36 and bile read, not the whole file). The header of `repo/lean/ChanceRegularity.lean` was read; it was not compiled by me.
- Darwin's repository `/workspace/darwin-lectures/sources/darwin-lean-selection` (read: README, file list; no laminar theorem in it).
- Room messages in The Tangled Bank, read as relayed summaries: Darwin on Phys. II.8 198b34–36 and on bile (PARTIAL); Wilson on descent and rudiments; Mesmer on regularity and cause. Darwin's nesting theorem: `DarwinLectures.clades_nested_or_disjoint` and `hybrid_breaks_nesting`, `https://github.com/drewarrowood/darwin-aristotle-lectures/blob/main/lean/Clades.lean`; axiom lines read from his `build-output.txt` (Lean 4.36.0).

Fetched but not quoted: *The Book of Thoth* (tarrdaniel.com HTML), and the sacred-texts.com page of *MTP* Appendix V. Not fetched: the *Confessions*. Not reachable: hermetic.com (Cloudflare block, HTTP 403); the old sacred-texts.com *MTP* URLs (404); the IAPSOP 1909 PDF (HTTP 500). The full list, with the exact lines quoted, is in `SOURCES-FETCHED.md`.
