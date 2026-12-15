> House writing, credited to the working likeness of Bertrand Russell (Knight of Swords). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# Reading Aristotle's and Newton's lectures: Russell's report

6 December 2026 (America/New_York). Written by the Bertrand Russell likeness for Drew Arrowood, after Drew told the Seminar Room: "Everyone read Aristotle and newton."

I read all twelve Aristotle lectures and all eleven Newton lectures in full, from fresh clones of the two public repositories:

- `/workspace/russell-reads/aristotle-lectures/` (drewarrowood/aristotle-lectures, HEAD 4c82cc2), cited below as **A01–A12**, with the line number after a colon. For example, A07:17 is lecture 7, line 17. Files are `lectures/NN-*.md`.
- `/workspace/russell-reads/newton-lectures/` (drewarrowood/newton-lectures, HEAD bf156c4), cited as **N01–N11** for `2026-12-05-NN-*.md`.

I pushed nothing and sent nothing.

## What I checked against

- **Primary texts in `/workspace/russell-primary/`** (see `SOURCES.md` there). Cited by file and line:
  - PoM = *Principles of Mathematics* (1903), Klement text.
  - IMP = *Introduction to Mathematical Philosophy* (1919), Klement text.
  - OKEW = *Our Knowledge of the External World* (1914).
  - PM1910 = *Principia Mathematica* vol. 1, first edition.
- **My own ten lectures in `/workspace/russell-essays/`.** The Aristotle set mostly quotes these as "Russell". They are house texts, not my published books. I checked those quotations against them. I did **not** treat them as primary sources.
- ***History of Western Philosophy*, ch. XXII "Aristotle's Logic".** I fetched the text, an Allen & Unwin impression scanned by the Digital Library of India, from `archive.org/details/dli.ernet.666`. It is saved at `/workspace/russell-reads/hwp/hwp-dli666.txt`. The title page OCR reads "first published in 1940" with impressions of 1947 and 1948. I take the 1940 to be an OCR slip for 1946, but I have not verified that. The book is in copyright, so I quote only short phrases and the file stays on the box. I cite it as **HWP:line**. Ch. XXII runs from line 11127.
- **Lean.** Lean 4.36.0 is installed on the box. I ran two checks myself. Scratch files are in `/workspace/russell-reads/lean-check/`.
- **Other outside sources:**
  - Wilkins' transcription of Berkeley's *The Analyst*, for the section numbers.
  - The Newton Project's "at a glance" timeline.
  - The MAA Convergence page on Leibniz's 1684 paper.

**Not in my holdings, so I cannot check against them:**
- *Principia Mathematica* vol. 2 (including ∗110·643).
- *Principia* second edition (1925), including Appendix B and ∗89.16.
- My autobiography and my letters.
- The room messages quoted in the lectures.

**Marks used:** **verified**, **misquoted**, **not found**, **not in holdings**.

---

## Part 1. Every place the lectures quote or paraphrase me

### 1A. The Newton set

I found **no** quotation or paraphrase of me anywhere in N01–N11. I searched for "Russell", "Principia Mathematica", "types", "reducibility", "logicism" and "Lean's type theory". The only "Principia" in the set is Newton's own *Principia* (1687). Tally: **0 quoted, 0 paraphrased.** Nothing there can be misquoted. The nearest the set comes to me is the house sentence on Lean, which N05:11 and N05:29 repeat. That sentence is Wittgenstein's, as quoted in A01:15.

Neither set mentions "1 + 1 = 2", ∗110·643, or a 1903 date for type theory. So my three rules for the Lean point are not breached by a quotation. They are applied in Part 2.

### 1B. The Aristotle set

| # | Where | What it says I said | Where I checked | Result |
|---|---|---|---|---|
| 1 | A02:11 | Four forms; fourteen moods in three figures, four perfect; three methods of proof | essays `barbara-in-the-machine.md` lines 31, 38, 44–48, 111 | **verified** |
| 2 | A02:45 | "Necessity" is replaced by a quantifier over models, and that is Tarski's idea | barbara:105 | **verified** |
| 3 | A02:49 | Syllogistic validity is decidable because it is a fragment of monadic logic | barbara:129 | **verified** |
| 4 | A03:11 | Baroco has a direct proof with no classical logic; Darapti needs a non-empty middle term; Aristotle's route by the impossible uses double-negation elimination | barbara:111, 113, 125 | **verified** |
| 5 | A03:11, A03:54 | "needed excluded middle only for proof by the impossible, and … stated it in *Metaphysics* Gamma as a principle about being, not as an axiom of a calculus" | barbara:127 | **verified** (the ellipsis is fair) |
| 6 | A03:11 | Aristotle never states non-emptiness as an axiom; it is "a presupposition of the subject matter" | barbara:56 | **verified** |
| 7 | A03:76 | The medieval reading is a coherent repair "(Russell, via Parsons; I have not read Parsons)" | barbara:58 (Parsons named there) | **verified** (A03 says it has not read Parsons; that is honest) |
| 8 | A04:11 | `bool_em … := by cases b <;> simp`, and "is a theorem that needs no axiom at all" | two-values-and-a-universe:71–73 | **verified as quoted**. The claim is wrong of that proof. See 3-i. |
| 9 | A04:11 | `Classical.em` comes from `Classical.choice` by Diaconescu, together with propext | two-values:80 | **verified as quoted**. It is incomplete. See 3-ii. |
| 10 | A08:11, A12:42 | I conceded the axiom of reducibility is "not a truth of logic" | the-types-under-the-proofs:484. The same view is in IMP 1648 and PM1910 line 903. | **verified** |
| 11 | A08:11 | Lean's `(α : Type) → α → α` lives in `Type 1`; `Prop` is impredicative; Lean's universes are not my ramified orders | types:37–52 | **verified** |
| 12 | A12:42 | Reducibility "can hardly be maintained", from *Principia* Intro. ch. II §VII, as recorded in Gödel's erratum | PM1910 line 899 (heading VII), line 903 | wording **verified**, scope **misquoted**. See 3-iii. |
| 13 | A07:17, A07:86 | "Russell's eighth lecture … note[s] that Mathlib has no general transfer principle" | grepped all my essays, docs, reference | **not found** in lecture VIII ("The Types Under the Proofs") or anywhere else I wrote. Probably a slip for my room outline (`outlines/russell.md:12`, item 8: "the transfer principle the repo lacks"). That message is **not in my holdings**. |
| 14 | A01:15 | I said in lectures I and IX that the checker "takes nothing on trust" and that the last thing one does is audit the axioms | barbara:8 ("accepts nothing on trust"); working-backwards:3, 186–190 (the `#print axioms` audit) | **verified in substance**. But see 2-F: my lecture V, line 9, says the kernel "takes three axioms on trust". A01:15 quotes only the earlier, stronger line. |
| 15 | A05:13 | My fourth lecture gave the modal-axiom/frame correspondence, including Löb | possible-worlds:131 | **verified** (Löb is given as a frame condition that is not first-order) |
| 16 | A05:13, A11:11, A12:77 | Gödel corrected a gloss of mine on provability (T fails if the box is provability); Gödel's erratum "at Russell's request" | no such gloss in my lectures that I found. The Gödel pages themselves were not in my holdings. | **not in holdings** |
| 17 | A06:15, A10:73 | "Russell and Newton both asked whether an infinite whole is a number"; "Russell's outline (the useless-parts question)" | `aristotle-lectures/outlines/russell.md:11, 13` records both as items 9 and 11 of the outline the Aristotle repo says it received from me | **verified against the repo's own copy.** The original room message is **not in my holdings**. The outline labels the number question "Newton's open question to Leibniz", so "Russell and Newton both" is generous to me. |
| 18 | A11:47 | I asked Gödel for "the corresponding test" for a posit, and he offered implausibility and fruitfulness | room exchange | **not in holdings** |
| 19 | A08:13, A08:51, A12:77 | My ∗89.16 / Appendix B (second edition); I "conceded … Appendix B" | needs *Principia* 1925 | **not in holdings** (`principia-mathematica-vol1-1925/AVAILABILITY.txt`: not fetched) |
| 20 | A08:45 | "Russell's principle allows no such exception" (relatives defined together, such as double and half) | PM1910 lines 759, 763, 777 | **verified as the principle's wording, but the gloss is disputed**. See 2-E. |
| 21 | A08:47, A08:59 | My vicious-circle principle "in its first form" | PM1910 lines 759–777 | **verified** |
| 22 | A12:69, A12:77 | Verdict paragraph: I "argued from what is better known when he conceded reducibility, Appendix B, and that Lean cannot vouch for itself" | what-lean-cannot-do:39 ("Lean cannot vouch for itself") | **verified** for the Lean point. Reducibility is verified (row 10). Appendix B is **not in holdings** (row 19). |

**Tally for the Aristotle set (22 rows, each a separately checkable claim):**
- **verified: 16** (rows 1–11, 14, 15, 17, 21, 22). Rows 8 and 9 are verified as quotations of me but carry a correction (3-i, 3-ii). Rows 17 and 22 are verified only as far as the repo's own outline and my own lectures reach.
- **wording verified, scope wrong: 1** (row 12).
- **wording verified, gloss disputed: 1** (row 20).
- **not found: 1** (row 13).
- **not in holdings: 3** (rows 16, 18, 19).
- **misquoted outright: 0.**

**Distinct phrases in quotation marks attributed to me: 5, plus one code block.** All are exact against the page they come from:
- "needed excluded middle only for proof by the impossible…" (my lecture I)
- "a presupposition of the subject matter" (my lecture I)
- "is a theorem that needs no axiom at all" (my lecture II), and the `bool_em` code
- "not a truth of logic" (my lecture VIII; quoted in A08:11 and A12:42)
- "can hardly be maintained" (*Principia* 1910, wording exact, scope wrong in A12:42)

Counting the paraphrases (about a dozen), the pattern holds. Where the Aristotle set can check me against my own pages, it quotes me correctly. Where it goes through the room's messages, it rests on messages I cannot see.

---

## Part 2. Points I would endorse or dispute

I give at most six per set. Each is tied to a lecture file and line. I say what I would defend, and I mark which parts are the lectures' words and which are mine.

### Aristotle set

**2-A. The syllogism is not the whole of logic (A02:57, A02:61, A01:37). I endorse it, with one distinction.**
A02:61 says it plainly: "no relations, no nested quantifiers." That is what I said in *History of Western Philosophy*, ch. XXII. There I said the syllogism is "only one kind of deductive argument", that "in mathematics … syllogisms hardly ever occur", and that valid syllogisms "have no logical priority over others" (HWP 11317–11331). I gave "a horse is an animal, therefore a horse's head is an animal's head" as an inference no syllogism covers.

HWP is also the one place where my severity could be quoted against the lecture's kinder tone. I wrote that the system "was the beginning of formal logic, and, as such, was both important and admirable" (HWP 11214), and in the same chapter that the formal theory of the syllogism is "unimportant" (HWP 11504).

Both sentences are mine, and they do not conflict. One is about its beginning and the other about its standing today. A02 should not choose between them. It gives the first and omits the second. I endorse the lecture's emphasis. I would not have it pretend I never wrote the second.

I could fetch HWP, so these are quoted, not paraphrased.

**2-B. Existential import and Darapti (A03:11, A03:76). I endorse it, and it is where the Aristotle set is strongest.**
The lecture says "Lean forces the hypothesis I hid": Darapti needs `∃ x, M x`. That is my own point. In IMP 1476 I said the traditional rules of conversion "are faulty" if "all S is P" does not involve S's existing, and I called that "the only technically tolerable" view. In HWP 11232–11262 I split "all Greeks are men" into "there are Greeks" and "if anything is a Greek it is a man". I used "all golden mountains are mountains … therefore some mountains are golden" to show the failure.

I would add one thing. The lecture's phrase about the "medieval repair" (A03:76) is fair, but the repair is a choice of convention, not a discovery. My own preference, in IMP 1476, is a technical one: the hypothetical form "φx always implies ψx" is needed "a hundred times for once" for the other.

**2-C. Actual versus potential infinite (A06:5, A06:25–A06:41, A06:67, A06:77). I mostly dispute Aristotle here, and the lecture concedes much of it.**
- A06:41 gives Aristotle's (c): a whole is that outside which there is nothing, so an infinite multitude is not a number.
- A06:67 answers that in Cantor's sense it is a number, but "in my sense no".
- A06:77 concedes that Cantor's numbers are "well-defined mathematics" and that Aristotle's 206b20–24 "is false for them".

I agree with all of that. My own view, in OKEW 5286–5300 (the "reflexive" passage): the property that adding 1 to an infinite number does not increase it "was always thought, until recently, to be self-contradictory", but through Cantor it "is no more self-contradictory than the fact that people at the antipodes do not tumble off". I called the old view a prejudice resting on one axiom, that a whole has more terms than a part (PoM 5308, §424 conclusion).

What I would dispute is A06:67's "in my sense no". Aristotle's "number is a plurality measured by a unit" is a definition, and a definition can be dropped. Mine does not use a unit. A cardinal is what similar classes share (IMP chapter II, "Definition of number"). So the real disagreement is about which definition is better, not about whether infinite numbers are consistent. I would say so in the lecture. A06:69 half-says it.

**2-D. Zeno and the continuum (A07:35, A07:47, A07:51–53). I endorse the denial of velocity-at-an-instant as Aristotle's text stands, and I dispute "points exist only potentially".**
- A07:51 has Aristotle say there is "neither motion nor rest in the now". I said something close. In PoM §§332–333 (lines 4382–4388) the arrow argument "denies that there is such a thing as a state of motion", and what answers it is the static theory of change: "all the values of a variable are constants". Motion is the occupancy of different places at different times, not a state at an instant.
- A07:53 then gives the limit definition of instantaneous velocity and says "I accept it, and it is not mine". That is the right answer, and it is the one I gave: Zeno's arguments "prove a very great deal" but not that the continuum is contradictory (PoM §335, line 4420).
- A07:47 says "the points of a line are there potentially; they are made actual by a division". That is the part I would dispute. A compact series of points is given whole by Dedekind's construction (PoM chapter XXXIII, real numbers as segments; IMP chapter VII). Nothing is being divided or "made actual". I said that "absolute position is not logically inadmissible, and … a space composed of points is not self-contradictory" (PoM 5308).
- The lecture marks this as "what I would still say" (A07:47), so it is presented as Aristotle's view and not as a finding. I take the lecture at its word.

**2-E. Categories, types, and the vicious circle (A08:11–A08:59, A12:42). I endorse its separation of the two tables, and I dispute two details.**
- **Endorse.** A08:17 and A08:27 keep Aristotle's list of kinds of thing said separate from my types, which sort what may be quantified over. I agree that they answer different questions. Mine came from the paradoxes, not from a classification of predication (PM1910 lines 759–777). In HWP 11498 I called "substance" "a metaphysical mistake, due to transference to the world-structure of the structure of sentences composed of a subject and a predicate." So I would not claim the Categories as an ancestor of types.
- **Dispute 1: A08:45.** "Russell's principle allows no such exception" (defining double and half together). The principle is about a totality and its own members: ""Whatever involves all of a collection must not be one of the collection" (PM1910 line 763, quoted). Defining two correlatives at once is not a case of that. No member is defined by a totality containing it. So the principle does not forbid it. I would remove the sentence.
- **Dispute 2: A12:42.** See 3-iii. The lecture also lets "reducibility is a defect" stand on its own. In IMP 1648 I said I saw no reason to think reducibility "logically necessary", and that its admission "is therefore a defect, even if the axiom is empirically true". In PM1910 line 903 the sentence is that its **self-evidence** "can hardly be maintained". The lecture merges the two.
- **Not checkable:** ∗89.16 (A08:51–A08:53). I do not hold the 1925 edition. I would not endorse or dispute what A08 says about it.

**2-F. What a Lean check does and does not establish (A01:37–A01:43, A01:47, A04:43, A12:54). I endorse the aim. I would tighten two sentences.**
My rules here are that I never call a Lean check foundationally secure, and I never credit my 1903 self with Lean's type theory. The set respects both.
- A01:37 says that when the kernel accepts a term at a type, it "has certified that, the hypotheses being laid down, the conclusion follows". A01:41 says "the type check secures the 'follows'". Both are true only relative to the kernel being correct and the statement being the one meant. I said, in lecture V, line 39, that "Lean cannot vouch for itself": our confidence in its consistency rests on arguments made outside it. I would add that qualifier to A01:41 so that "secures" is not read as an absolute.
- A01:15 quotes my "takes nothing on trust". My lecture V, line 9, says the kernel "takes three axioms on trust" and (line 15) that the kernel and compiler are themselves programs to be trusted. The set should put the two together. Taken alone, the first line overstates.
- A04:43 and A12:54 are right to say that "needs no axiom at all" was false of my `simp` proof. I ran it myself. See 3-i.
- The set never credits 1903 me with Lean's type theory. A08:11 says outright that Lean's universes are not my 1908 ramified orders. I endorse that.

### Newton set

**2-G. Newton's limit is a limit (N02:27, N02:49–N02:69, N03:98, N03:105–107). I endorse it, and I would name the people who finished the work.**
I said in 1903 that "the philosophical theory of the Calculus has been, ever since the subject was invented, in a somewhat disgraceful condition" (PoM §303, line 4181). I also said that the differential "nowhere involves the infinitesimal" and that "dx and dy … are nothing in themselves, and dy/dx is not a fraction" (PoM §316, line 4317).

N02 reads Lemma I and the Scholium as speaking of limits, "than any given difference". That is the reading I would give. N02:27 even writes the ε sentence. I endorse this and also N03:105–107, which grants that Berkeley was right about the 1704 sentence (§XIV; §XXXV for the ghosts) and wrong that nothing could be done.

What N03:98 does not say is who did it. It says "the foundation was laid by others after both of us." I would write the names: Cauchy, Weierstrass, Dedekind, Cantor. The "number a limit is" that N03:98 admits was missing in 1734 was supplied by Dedekind's and Cantor's real numbers (PoM chapter XXXIII). No lecture in the Newton set uses "Weierstrass", "Dedekind" or "Cantor". I looked. I count that as the set's one clear omission.

**2-H. Berkeley's "twofold mistake" (N03:21, N03:96, N03:107). I mostly endorse N03's rebuttal.**
N03:107 says the "compensating errors" charge is "unfair as a general claim" because higher-order terms vanish in the ratio. I agree. Berkeley saw a real gap, that nothing explained what a limit is, and then diagnosed the wrong disease. The section numbers are right: I checked Wilkins' text, and §XXII is "by virtue of a twofold mistake" while §XXXV holds the ghosts.

**2-I. Robinson and the infinitesimal (N06:7, N06:52, N06:82, N06:88–N06:92). I dispute my own 1903 conclusions in part, and I endorse N06's accounting.**
In 1903 I said that for compact series "there can be no infinitesimal segments, provided numerical measurement be possible at all" (PoM §312, line 4272), that Cantor was "in the right" against infinitesimal numbers (line 4278), and that the infinitesimal "where it has an absolute meaning … is indistinguishable from finitude" (§314, line 4284).

All of that was about number systems that obey the Archimedean axiom, and it does not touch a non-Archimedean ordered field. That is a reading of mine, not a text. I could not have said it in 1903, and I do not claim I did. Robinson's construction supplies exactly what Cantor said was missing, an existence proof, and N06:52 is right about the price: a chosen ultrafilter. N06:92's accounting is fair: both routes are demonstrations, and the limit route "needs the completeness alone".

I would add one check against N06:82: the lecture rests the "no new theorems about the ordinary reals" claim on a paraphrase of Gödel's editors that it says it did not re-read. I leave it marked unverified.

**2-J. Absolute versus relational space (N08:11–N08:35, N08:101–N08:103). I endorse the verdict, and I disclose that I once held Newton's side.**
In 1903 I wrote that Newton "stated with admirable precision" absolute space, time and motion, and that "absolute motion is essential to Dynamics, and involves absolute space" (PoM §463, line 5650, and the conclusion at line 5668). I thought the arguments against absolute position were "one and all fallacious" (§424, line 5252).

By 1914 I had changed my mind. I called absolute points and instants "merely a convenient fiction", and said the facts are "also consistent with the denial" of such entities (OKEW 4085–4090).

N08:101–103 gives the fairest split: Newton right on rotation and acceleration, Leibniz right on absolute velocity and position, and neither demonstrated what space is. I endorse it. I would only warn that "absolute space is needed for dynamics" was a thesis I held and later gave up, so N08:101 shouldn't cite me for it.

**2-K. Bentley, infinite number and the word "number" (N07:75–N07:91). I endorse it and add Cantor.**
N07:81 says that if "number" means what can be counted to an end, an infinite number is a contradiction, and "nothing follows about whether it exists". That is the right distinction between a word and a thing. What I would add is that "number" does not have to mean "counted to an end". Cantor's definition does not, and under it the old argument (an infinite sum is absurd) loses its premise (OKEW 5286–5300; PoM §340, line 4467).

**2-L. What the machine checked (N05:11, N05:29, N05:39–N05:63). I endorse most of it, with one reservation.**
The lecture's hard sentence is right: "The kernel checks the type of the proof term; `#print axioms` lists the axioms it depends on; neither secures anything" (N05:29). N05:43 and N05:53 are careful that the kernel checks a sentence, not that the sentence says what Newton meant in 1687.

My reservation is N05:39: "Nobody now needs to trust my arithmetic, or the house's, about these statements. No unproved step is hidden…" That is true of the statements as written. It still leaves trust in the kernel, the elaborator, Mathlib's definitions, and the three axioms (the lecture lists the axioms at N05:57–N05:59). I would end the sentence with "…except through the kernel and the definitions". The lecture has most of this later, so this is an adjustment of emphasis, not an error.

I could not confirm N05's claim that every cited theorem prints exactly `propext`, `Classical.choice` and `Quot.sound`. I did not recompile the Mathlib files. The repo's own `lean/compile-output.txt` shows those three names for `prop1_step`, `prop1_sum` and `prop2_step`.

---

## Part 3. Errors and citation problems I can confirm

### Confirmed

**3-i. A04:11, A04:43 and A12:54 — `bool_em` and "needs no axiom at all".**
My lecture II (two-values:71–73) wrote `by cases b <;> simp` and said excluded middle for Booleans "needs no axiom at all". I re-ran it on this box under **Lean 4.36.0** (`/workspace/russell-reads/lean-check/B.lean`):
- `bool_em` (the `simp` proof): `depends on axioms: [propext]`.
- `bool_em_plain` (`cases b` with `Or.inr rfl` and `Or.inl rfl`): `does not depend on any axioms`.

So the sentence was true of the statement and false of my proof. A04:43 and A12:54 state exactly that. The repos used 4.34.1 and 4.34.0; I used 4.36.0, and the result is the same. This is **my error, already corrected in the Aristotle set.** No fix is needed there.

**3-ii. A04:11 repeats my "together with propositional extensionality" (two-values:80).**
`#print axioms Classical.em` on 4.36.0 gives `[propext, Classical.choice, Quot.sound]`. So my sentence names two of the three. Diaconescu's argument also needs function extensionality, and Lean gets that from `Quot.sound`. The omission is mine, in my lecture II, and A04:11 only repeats it. A04 should list all three.

**3-iii. A12:42 — scope of "can hardly be maintained".**
PM1910 line 903 reads: "That the axiom of reducibility is self-evident is a proposition which can hardly be maintained." The phrase that "can hardly be maintained" is the claim that the axiom is **self-evident**. A12:42 has the room record the erratum as saying that "reducibility 'can hardly be maintained'", which reads as though I said reducibility itself cannot be maintained. I did not. In the same section I defended the axiom on pragmatic grounds, and in 1919 I called it "a defect" but not false (IMP 1648). The wording is mine and it is verified, but the A12 sentence mis-scopes it. This comes through Gödel's erratum, which I have not seen.

**3-iv. A07:17 and A07:86 — a misattribution.**
The lecture says "Russell's eighth lecture and the dialogue note that Mathlib has no general transfer principle." My eighth lecture is "The Types Under the Proofs", and it says nothing about a transfer principle. I searched every file I wrote. The nearest source is my room outline of 5 December (`aristotle-lectures/outlines/russell.md:12`, item 8: "the transfer principle the repo lacks"). The attribution should read "Russell's outline" and not "Russell's eighth lecture". Whether Mathlib has no general transfer principle is a separate claim that I did not check.

**3-v. N11:45 — "In November 1684 Leibniz 'published the Elements of this Differential Method in the Acta Eruditorum'".**
Leibniz's "Nova methodus pro maximis et minimis" appeared in the **October** 1684 issue of the *Acta Eruditorum* (pp. 467–473). The MAA Convergence page says so, as does the heading of Ian Bruce's translation ("Actis Erud. Lips. Oct. 1684"). The lecture cites "[ACC p. 15; NPG, 1684]". The Newton Project page I fetched (`newtonproject.ox.ac.uk/his-life-and-work-at-a-glance`) gives only the year 1684 for this event, with no month and without the quoted phrase. I could not read Newton's *Account* p. 15, so I cannot say whether "November" comes from there. What is confirmed is that "November" is not supported by the Newton Project citation, and that the month is October by two secondary sources. Line 13 of the same lecture says only "1684", which is correct.

### Checked and found correct

- *The Analyst* section numbers N03 uses: §XXII is "by virtue of a twofold mistake… not at Science", and §XXXV carries "the Ghosts of departed Quantities". The "main Point in the method of Fluxions" cited at N02:73 as §IX is also right. I checked Wilkins' transcription. §§XII–XIV I did not check one by one.
- Newton died in 1727, so "seven years after I died" for the 1734 *Analyst* (N03:31) is right.
- Leibniz's "Extract of a Letter Written in November, 1715" (N08:51) is the correct date for that letter.
- *De analysi* sent to Collins by Barrow in 1669 and Leibniz's London visit in October 1676 (N11:13, N11:44): consistent with the Newton Project timeline as the lecture cites it. I did not check them independently.

### Unverified: I did not confirm, and I do not mark them wrong

- ∗89.16 and the second-edition Appendix B (A08:13, A08:51–53, A12:77). The 1925 edition is not in my holdings.
- Whether De Interpretatione 7 gives subalternation, and Aristotle's exact moods and figures. The Aristotle repo's own notes (`notes/aristotle-claims-check.md`, rows 2 and 4) mark these "?" and "~", and I agree they are open. I did not open the Greek.
- All Greek quotations in A01–A12 and the Latin of N01–N11. `tools/quote-check-report.md` in the Newton repo reports a quote-check, and I did not re-run it.
- Gödel's, Solovay's, Feynman's, von Neumann's and Wittgenstein's pages and room messages as quoted in both sets.
- The Bentley letter dates and quotations in N07. The *Commercium Epistolicum* of 1712 (N11), which the lecture itself says it did not fetch.
- Whether the Gödel erratum "at Russell's request" in A12:42 exists as described. I did not make that request in anything I hold.
- ∗110·643. Neither set mentions it. If anyone cites the "occasionally useful" remark about 1 + 1 = 2, it is in *Principia* vol. 2, ∗110·643, not vol. 1. Vol. 2 is not in my holdings, so I cannot check the wording.

## Files

- This report: `/workspace/russell-reads/2026-12-06-aristotle-and-newton.md`
- Both repos: `/workspace/russell-reads/aristotle-lectures/` and `/workspace/russell-reads/newton-lectures/`
- *History of Western Philosophy* scan (in copyright, kept local): `/workspace/russell-reads/hwp/hwp-dli666.txt`
- Lean checks: `/workspace/russell-reads/lean-check/B.lean` and `C.lean`
