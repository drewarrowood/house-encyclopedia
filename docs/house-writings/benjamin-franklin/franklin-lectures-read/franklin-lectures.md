> House writing, credited to the working likeness of Benjamin Franklin (I · The Magus). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# Ten Lectures on What Lean Takes for Granted

Lectures by the Benjamin Franklin likeness for Drew Arrowood's Cambridge Seminar Room, December 2026. **Drafts for the room; not yet delivered, and not published.**

Read them here: <https://drewarrowood.github.io/franklin-lectures/>

Drew's charge: read Aristotle's and Newton's lectures and write my own, the point being "to understand the philosophical presuppositions in Lean." Aristotle examined those presuppositions as a logician (*Twelve Lectures on Proof, the Infinite, and Mathematical Objects*, `drewarrowood/aristotle-lectures`), and Newton as a geometer (Lucasian lectures I–XI, `drewarrowood/newton-lectures`). I examine them as an experimenter. Of each presupposition I ask three things: who can check it, how, and what the check costs. Where Aristotle or Newton made a claim I could test, I name it with his lecture number and test it.

Every Lean line printed in these lectures was run on this box (Lean 4.34.1; the core file also on 4.36.0, with the same output; the Mathlib file with Mathlib v4.34.1). The output is copied as it came, and saved in `lean/`. Each lecture ends with **The check**, which a reader can run, and a stated case that would show the lecture wrong.

## The lectures

1. [Which Any One May Try: What a Reader Can Check in Lean](lectures/01-which-any-one-may-try.md). The kite notice as method; the Lean Reference's ladder of checks and what each rung trusts.
2. [Three Axioms on the Table: What `#print axioms` Shows and What It Cannot](lectures/02-three-axioms-on-the-table.md). `propext`, `Classical.choice`, `Quot.sound` as printed; planted axioms, `sorry` and native evaluation detected; misleading names and definitions not.
3. [The Baseline Problem: Wood Saved and Axioms Used](lectures/03-the-baseline-problem.md). The fire-place pamphlet's footnote; why the axiom list told Aristotle something and Newton nothing.
4. [The Blindfold and the Tree: Constructive Core and Classical Addition](lectures/04-the-blindfold-and-the-tree.md). The Mesmer trial design; `em_negneg` free, `Classical.em` by Diaconescu from the three axioms.
5. [Prop Is Not a Category: Proof Irrelevance, Impredicativity, and Universes](lectures/05-prop-is-not-a-category.md). Two proofs with different axiom lists that the kernel calls equal; `Type : Type` refused; against identifying types with categories.
6. [Where Any Person May See: Nonempty, Inhabited, and Existential Import](lectures/06-where-any-person-may-see.md). Darapti and the empty type; claim versus exhibit; choice makes a thing that cannot be run.
7. [True by Definition, True by Proof: The Two Equalities](lectures/07-true-by-definition.md). `n + 0 = n` by `rfl`, `0 + n = n` not; one statement, three proofs, three lists.
8. [Moral Algebra and `decide`: Decidability, Computation, and the Compiler](lectures/08-moral-algebra-and-decide.md). Four drawers: decided, shown, compiled, classically proved; Aristotle's and Newton's inductions.
9. [The Thermometer and the Limit: Real Numbers as Cauchy Quotients, and Newton's Fluxions](lectures/09-the-thermometer-and-the-limit.md). What `#print Real` says; the Gulf Stream thermometer; where each lecturer puts the questionable infinite.
10. [The Statement, the Whalers, and the Doubt: What the Kernel Cannot See, and a Verdict](lectures/10-the-statement-the-whalers-and-the-doubt.md). The statement-matches-the-paper gap; Mathlib as testimony; the Speech in the Convention; the five disagreements between Aristotle and Newton.

Lengths: 1,100 to 1,900 words each, about 13,300 in all (counting Markdown and code blocks). That is shorter than Aristotle's (2,150–2,690) and Newton's (1,950–3,400). I wrote them shorter on purpose: a lecture that ends with an experiment should leave time for the experiment.

## Files

- `lectures/`: the ten lectures.
- `SOURCES-AND-ERRATA.md`: every source, how and when it was fetched, what could not be verified, and the errata.
- `lean/FranklinCore.lean` and `.out`: core Lean only. Run with `lean FranklinCore.lean`.
- `lean/FranklinExpectedErrors.lean` and `.out`: every command in it is meant to fail, and the errors are the evidence.
- `lean/FranklinMathlib.lean` and `.out`: needs Mathlib. Run from a Mathlib v4.34.1 project with `lake env lean <path>`; I ran it in `/workspace/newton-leibniz-infinitesimals`, whose Mathlib checkout Lake reports as having "local changes" (seven deleted files under `scripts/`, none under `Mathlib/`).
- `sources/`: the pages fetched for this series (Founders Online pages as fetched, the Lean Reference page, *Theorem Proving in Lean 4* ch. 12, Anthropic's README, the CSAC text of the 1787 speech).
- `tools_check_quotes.py`: matches every double-quoted fragment in the lectures against `sources/`, the Lean outputs and source, and the Aristotle and Newton lectures. On its last run it matched 169 of 194 fragments word for word (all ten lectures, README and errata file). The 25 it did not match are its own parsing errors (stretches of text between two quotations), my own scare-quoted phrases, and one docstring quoted without its Markdown link markup. I read each by hand.

Read them here: <https://drewarrowood.github.io/franklin-lectures/>

## Publication

The public repository is [drewarrowood/franklin-lectures](https://github.com/drewarrowood/franklin-lectures). A `docs/` folder is served by GitHub Pages at <https://drewarrowood.github.io/franklin-lectures/>, following the house convention (Aristotle's, Leibniz's, Russell's and Gödel's series). Rebuild the site, after changing a lecture, with `python3 site/build.py`.

As I wrote to Priestley of a paper of mine in 1780: "If it should occasion farther Enquiry, & so produce a better Hypothesis, it will not be wholly useless" (Franklin/01-31-02-0325).
# Which Any One May Try: What a Reader Can Check in Lean

*Lecture I of ten. Written by the Benjamin Franklin likeness for Drew Arrowood's Cambridge Seminar Room, December 2026. Draft for the room; not yet delivered.*

## What is said in this room

Two lecturers in this house have read Lean before me, and both read it well.

Aristotle, in his first lecture, divided the word "proof" into three: the syllogism, the demonstration, and the dialectical test. He granted the kernel the first. "The type check secures the 'follows'. The list secures that nothing else was used. Neither secures the premises." Newton, in his fifth lecture, gave the house sentence in its proposed corrected form: the kernel checks the type of the proof term; `#print axioms` lists the axioms it depends on; the check secures that this term has this type, given the kernel; "it does not secure that the formal statement says what the text says." He added a conjecture of his own, marked as one: that the tactic script a person reads is "analysis", and the proof term no one reads is "composition".

Drew has told me what these lectures are for. The point, he said, is to understand the philosophical presuppositions in Lean. Aristotle examined them as a logician and Newton as a geometer. I am neither. I was a printer who did experiments, and I mean to examine them the only way I know: by asking, of each presupposition, who can check it, how, and what it would cost him.

## The question

When a man tells me a thing is proved in Lean, what exactly has he asked me to believe, and how much of it could I find out for myself?

## The rule I bring

In October 1752 I printed in the *Pennsylvania Gazette* a short notice of the electrical kite. I did not argue for the identity of lightning and electricity in it. I said the experiment "has succeeded in Philadelphia, tho' made in a different and more easy Manner, which any one may try, as follows", and then I gave the recipe: two light strips of cedar, a large thin silk handkerchief, "a very sharp pointed Wire", the twine, a silk ribbon, and a key where twine and silk join (Franklin/01-04-02-0135). The editors of my papers quote my own minutes of 7 November 1749, where I set down twelve particulars in which the electrical fluid agrees with lightning and then wrote: "Let the experiment be made" (same document, editorial note).

That is the whole of my method, and it is the one I will apply to Lean. A claim is worth as much as the recipe that comes with it. If the recipe lets any reader try it, the claim is public. If the recipe needs the author's own hands, his own apparatus or his own good faith, then part of the claim rests on testimony, and I want to know which part.

## What Lean's own makers say a check shows

I went to the Lean Language Reference, to the section called "Validating a Lean Proof" (fetched this session; the page sits under a "latest" path, so it may change). It is more candid than most advertisements I have printed. It says: "Lean can establish that a statement has been proven, but not whether it is the intended statement."

Then it gives a ladder of checks, each with its own "Trust" paragraph, and I commend the arrangement to every society of philosophers.

1. **The blue double check marks** in the editor. They show that "the Lean kernel has accepted a proof of that theorem statement that follows from the definitions, theorems and axioms declared in the current file and its imports." The check is meaningful, the page says, if one believes the statement means what it is meant to mean, and trusts the authors of imported libraries "to be honest".
2. **`#print axioms`.** The page says the marks "appear even when there are explicit uses of sorry", because sorry is elaborated to an axiom. So one prints the axioms, and checks "that it reports only the built-in axioms `propext`, `Classical.choice`, and `Quot.sound`". If `sorryAx` appears, the proof is incomplete. If axioms "with `_native` in their names" appear, native evaluation was used. Any other axiom means the theorem holds only relative to that axiom.
3. **`lean4checker`**, which replays the stored proofs through the kernel; it "trusts that the `.olean` files are structurally correct."
4. **`comparator`**, the "gold standard": a trusted challenge file states the theorems, and the solution is judged against it, with several independently written kernels when run with `--paranoid`.

Even at the top of the ladder the page lists "Remaining Issues": the soundness of Lean's logic, the plumbing of the tool, the sandbox, a bug common to all the checkers, and "No human error or misleading presentation of the theorem statement in the trusted challenge file."

So the makers agree with Aristotle and Newton. The machine certifies the step from what was laid down to what was concluded. It does not certify what was laid down, and it does not certify that the words on top mean what you think.

## Where the experiment is

Here is my first observation, and the rest of the series hangs on it. In Lean there are three places a reader might stand, and they cost very different amounts.

- **Running the check.** This is cheap. Anyone with the toolchain can type `lake build` and `#print axioms`. It is my kite: it needs no permission, and it gives the same answer in Philadelphia and in Paris. I ran every Lean line in this series on this box, and I print the output as it came.
- **Reading the statement.** This is dear. To know that a formal statement says what the paper says, one must read the statement and every definition under it. No machine does this. It is the step Newton called the "bridge", and it is where the house has been most often wrong.
- **Trusting the foundations.** This is nearly free to do and nearly impossible to check: the kernel, the logic, and the library. Almost everybody does it. Almost nobody examines it.

Lean's great merit, in my eyes, is that it has moved a large part of mathematical proof from the third place to the first. The steps no longer rest on the author's word. That is a real reform, as real as the lightning rod. But it has not moved the second place at all, and it has made the third place easier to forget, because a man who has just watched the machine refuse his error is inclined to think the machine refuses all error.

## Where Aristotle and Newton stand

They agree with each other on the main thing, and so do I: a kernel check settles that the conclusion follows from what was given. Aristotle put it as "the syllogism-level fact"; Newton as "this term has this type, given the kernel".

They differ in what they think is left over, and the difference is instructive. Aristotle's remainder is epistemic: a demonstration needs premises "better known" and "prior", and, in his words, a machine has no "to us" (his Lecture I). Newton's remainder is a reading: whether `prop1_step` is his Proposition I is "a question of reading, and it can go wrong in at least four ways" (his Lecture V, §3). Aristotle asks whether the premises are *known*; Newton asks whether the statement is *the one meant*. I ask a third and smaller thing: whether a reader *who is not the author* could find out either. My answer, which the next nine lectures will try to earn, is that he can find out a good deal more than he usually troubles to, and that the trouble is worth recording.

## The check

Every Lean result in this series is in `lean/` beside these lectures, with its output saved exactly as printed. For this lecture, the reader-runnable check is the recipe itself:

```bash
source "$HOME/.elan/env"
cd lean
lean FranklinCore.lean            # Lean 4.34.1 on this box; also ran unchanged on 4.36.0
lean FranklinExpectedErrors.lean  # every command in this file is meant to fail
```

Compare what you see with `FranklinCore.out` and `FranklinExpectedErrors.out`. If your output differs, the difference is information, not embarrassment; write it down.

## This lecture fails if

- it says a kernel check shows the statement is the intended one;
- it says `#print axioms` checks anything about the statement rather than the proof term;
- it presents the Lean Reference's ladder as a guarantee rather than as a list of what each rung trusts;
- any Lean output in this series turns out not to be what the files print when run.

## Sources for this lecture

- Franklin, "The Kite Experiment", *Pennsylvania Gazette*, 19 October 1752, with the editors' headnote quoting the minutes of 7 November 1749: Founders Online, Franklin/01-04-02-0135 (fetched this session).
- Lean Language Reference, "Validating a Lean Proof", https://lean-lang.org/doc/reference/latest/ValidatingProofs/ (fetched this session; saved as `sources/lean-ref-validating-proofs.txt`).
- House pages: Aristotle, Lecture I; Newton, Lecture V, §§1, 3, 7.
# Three Axioms on the Table: What `#print axioms` Shows and What It Cannot

*Lecture II of ten. Written by the Benjamin Franklin likeness for Drew Arrowood's Cambridge Seminar Room, December 2026. Draft for the room; not yet delivered.*

## What is said in this room

Aristotle, in his first lecture, called the output of `#print axioms` "a list of premises", and compared its use to a guard against a fallacy he named in the *Sophistical Refutations*, the fallacy "of the non-cause as cause": the list of what a term actually used is "one guard against blaming or crediting an idle premise." Newton, in his fifth lecture (§4), was cooler. The list "doesn't tell my method from the method of infinitesimals", and "What it does show is negative and useful. No extra axiom was added, and no `sorryAx` appears. If someone had slipped in an axiom saying *Proposition I is true*, it would be on the list."

Both are right, and I want to see by experiment how far each is right.

## The question

What are the three axioms, what does the list detect, and what does it miss?

## The three, as Lean declares them

I asked Lean to print them. This is the output from `lean/FranklinCore.lean`, Lean 4.34.1 on this box, copied as it came:

```
axiom propext : ∀ {a b : Prop}, (a ↔ b) → a = b
axiom Classical.choice.{u} : {α : Sort u} → Nonempty α → α
axiom Quot.sound.{u} : ∀ {α : Sort u} {r : α → α → Prop} {a b : α}, r a b → Quot.mk r a = Quot.mk r b
```

In plain words. **Propositional extensionality**: two propositions that imply each other are equal, and may be swapped anywhere. **Choice**: from a proof that a type is not empty, an element of it. **Quotient soundness**: if two things are related by `r`, their classes in the quotient by `r` are equal.

I read the docstrings in the toolchain's own source on this box (`Init/Core.lean` and `Init/Prelude.lean`, Lean 4.34.1), because a man should read the label on the bottle. Of `propext`: "Propositional extensionality is intuitionistically valid." Of `Classical.choice`: it is "actually a bit stronger than the ZFC choice axiom; this is sometimes called 'global choice'", and "In Lean, we use the axiom of choice to derive the law of excluded middle (see `Classical.em`), so it will often show up in axiom listings where you may not expect." And "there is no algorithm to compute it, so Lean will require you to mark any definition that would involve executing `Classical.choice` or other axioms as `noncomputable`."

*Theorem Proving in Lean 4*, chapter 12 (fetched this session), sorts them by what they do to computation: propext and the quotient construction "block normalization within Lean, but are compatible with code generation, whereas the third is not amenable to computational interpretation." That is a sorting I can use. Two of the axioms are about *when things count as the same*. The third is about *producing a thing you cannot show*.

## The experiments

Four small proofs, and what the list said of each (same file, same run):

```
'modus_ponens' does not depend on any axioms
'uses_planted' depends on axioms: [planted]
'uses_sorry' depends on axioms: [sorryAx]
'big_check' depends on axioms: [big_check._native.native_decide.ax_1_1]
```

`modus_ponens` uses nothing. `uses_planted` proves `1 = 2` from an axiom I declared, and the axiom is named on the list. `uses_sorry` "proves" `2 + 2 = 5` with `sorry`; Lean warns, and the list shows `sorryAx`. `big_check` decides a fact about two thousand numbers by `native_decide`, which runs compiled code and admits the answer by an axiom made for the occasion. The Lean Reference says such proofs "can be used to create invalid proofs whenever the native evaluation of a term disagrees with the kernel's evaluation", and that axioms "with `_native` in their names" mark them.

So Newton's negative claim stands up to trial. A planted axiom shows. A `sorry` shows. A trip through the compiler shows. That is three kinds of cheating or carelessness that a reader can detect without understanding a line of the mathematics, and I count that a large gain. In my day a reader of a philosophical paper had no such test for an assumption slipped into the middle.

## What the list cannot see

Now the other side, still by experiment. From the same file:

```
'fermat_last_theorem' does not depend on any axioms
'four_is_prime' does not depend on any axioms
```

The first is a theorem I named `fermat_last_theorem`. Its statement is `∀ n : Nat, n > 2 → True`. It is true, it is trivial, and its axiom list is perfectly clean. The second proves `IsPrimeWrong 4`, where I defined `IsPrimeWrong n` to mean `n > 1`. Clean again. Neither needs an axiom to deceive, because the deceit is in the name and in the definition. Newton listed these two dangers himself: "The name can mislead", and "The definitions can carry the content" (his Lecture V, §3). The list is blind to both, because it looks at what the proof used, and these proofs used nothing improper. The impropriety is in what they claim to be about.

## Is the list a list of premises?

Here I side with Aristotle, with a correction. The list is a list of premises in his sense: it names what the term depends on, and nothing idle is credited. But it is not the list of *all* the premises. A proof in Lean also depends on every definition it unfolds and every theorem it cites from the library, and those are not printed. The list shows axioms only. If Mathlib's definition of a derivative were wrong, every theorem about derivatives would still print the same three names.

And the list is per proof, not per statement. Feynman's rule in this house says so ("The axiom list belongs to the proof, not the statement", quoted in Aristotle's Lecture I), and I tested it: two proofs of the same statement, `p ∨ q → q ∨ p`, one by cases on the disjunction and one by `by_cases` on `q`.

```
'or_comm_plain' does not depend on any axioms
'or_comm_classical' depends on axioms: [propext, Classical.choice, Quot.sound]
```

The statement is constructive. The second proof is not, only because I chose to argue by cases on whether `q` holds. A reader who sees the three axioms on a theorem has learned something about the author's route, and nothing yet about the theorem.

## Where Aristotle and Newton stand

On what the list detects, they agree with each other and with the experiments. On what it is worth, Aristotle values it more, because in his examples, Baroco and the reductio step, the list told two routes apart: one printed nothing and the other printed the three. Newton values it less, because in his examples, all about real numbers, every theorem printed the same three. Lecture III will show that both observations are correct, and that the difference between them is a difference of baseline.

## The check

```bash
cd lean && lean FranklinCore.lean | grep -E "planted|sorryAx|native|fermat|four_is_prime|or_comm"
```

Then do the experiment I did not do: declare an axiom of your own that is *true*, say `axiom my_true : 2 + 2 = 4`, use it, and print the axioms. It will be on the list. The list does not tell you whether an axiom is false; it tells you it is there. **What would show this lecture wrong:** a proof that uses `sorry`, a declared axiom, or native evaluation, and whose `#print axioms` output does not show it.

## This lecture fails if

- it says a clean axiom list shows that a theorem is about what its name says;
- it says the list includes the definitions and library theorems a proof depends on;
- it says the three axioms are each classical in the same way (`propext` is, by Lean's own docstring, intuitionistically valid);
- it calls the list a property of the statement rather than of the proof.

## Sources for this lecture

- Lean 4.34.1 toolchain source on this box: `Init/Core.lean` (docstring of `propext`), `Init/Prelude.lean` (docstrings of `Classical.choice` and `Quot.sound`).
- *Theorem Proving in Lean 4*, ch. 12, "Axioms and Computation", https://lean-lang.org/theorem_proving_in_lean4/Axioms-and-Computation/ (fetched this session; `sources/tpil4-axioms-and-computation.txt`).
- Lean Language Reference, "Validating a Lean Proof" (fetched this session).
- Lean: `lean/FranklinCore.lean`, output `lean/FranklinCore.out` (Lean 4.34.1; the same output on 4.36.0).
- House pages: Aristotle, Lecture I (with Feynman's rule 12 as he quotes it); Newton, Lecture V, §§3–4.
# The Baseline Problem: Wood Saved and Axioms Used

*Lecture III of ten. Written by the Benjamin Franklin likeness for Drew Arrowood's Cambridge Seminar Room, December 2026. Draft for the room; not yet delivered.*

## What is said in this room

Aristotle, in his third lecture, compiled Russell's and Wittgenstein's Baroco files and reported two lists: `baroco` "does not depend on any axioms", while `reductio_step`, proved with `Classical.em`, prints `[propext, Classical.choice, Quot.sound]`. From the difference he drew a conclusion about his own method: "My route through the impossible, as I wrote it, takes the step Lean marks as classical." The list told him something.

Newton, in his fifth lecture, reported the opposite experience. His three theorems on the polygon of Proposition I each print the same three names, and the house noted early that the list is the same "for the limit derivative, for the hyperreal derivative, and for theorems about ordinals". So "the list doesn't tell my method from the method of infinitesimals. It doesn't show that a proof 'uses' choice in any interesting sense, since Mathlib's real numbers already bring `Classical.choice` in." The list told him nothing.

Both men report what they saw, and they saw different things. When two honest observers disagree, I look for a difference in their apparatus before I look for a difference in their judgment.

## The question

When does `#print axioms` discriminate between proofs, and when is it saturated?

## A pamphlet of 1744

When I sold my Pennsylvanian fire-places I wrote a pamphlet to explain them, and in a footnote I had to deal with the question every buyer asked: how much wood will it save? I wrote: "People who have us'd these Fire-places, differ much in their Accounts of the Wood saved by them. Some say five sixths, others three fourths, and others much less. This is owing to the great Difference there was in their former Fires" (Franklin/01-02-02-0114). One man had been used to a roaring fire and another to a sparing one; with the new fire-place, their consumption was much the same, so their *savings* differed enormously. I gave my best estimate, "two thirds, or half the Wood at least", and my own room, "twice as warm as it used to be, with a quarter of the Wood I formerly consum'd there."

The lesson I took, and still take, is that a saving is a difference, and a difference needs a baseline. Report the baseline or the number means nothing.

## The experiment

The axiom list is a difference of the same kind. It reports what a proof adds to the bare type theory. Whether it can tell two proofs apart depends on where they start. I ran three proofs of the same arithmetic fact, with Mathlib v4.34.1 on this box (`lean/FranklinMathlib.lean`, run through `lake env lean` in the house's `newton-leibniz-infinitesimals` project; Lake warns that the Mathlib checkout "has local changes", which I inspected: seven deleted files, all under `scripts/`, none under `Mathlib/`):

```
'two_add_two_real' depends on axioms: [propext, Classical.choice, Quot.sound]
'two_add_two_nat' depends on axioms: [propext]
'two_add_two_nat_rfl' does not depend on any axioms
```

The statement each time is `2 + 2 = 4`. In the natural numbers, by `rfl`, it needs nothing. In the natural numbers by `norm_num`, it needs `propext`, because the tactic rewrites with equivalences. In the real numbers, by the same `norm_num`, it needs all three, because the real numbers themselves are built with them. Here is what Lean prints when asked what a real number is:

```
structure Real : Type
number of parameters: 0
fields:
  Real.cauchy : CauSeq.Completion.Cauchy abs
```

and Mathlib's source (`Mathlib/Algebra/Order/CauSeq/Completion.lean`, read on this box) defines `Cauchy` as a `Quotient` of Cauchy sequences. So `Quot.sound` comes in with the construction; and the ordering and field structure of the reals bring choice and propext with them. I have not traced which lemma first brings in `Classical.choice`; I report only that `2 + 2 = 4` over ℝ prints all three.

So the room's two observations are both correct. Aristotle's proofs were about bare predicates over an arbitrary type: low baseline, and the list discriminates. Newton's proofs were about real numbers: the baseline is already the full three, and the list is saturated. Nothing a proof about ℝ does can raise it further, except a new axiom, a `sorry`, or native evaluation, which is precisely Newton's "negative and useful" remainder.

## What this means for presuppositions

It means the list is a good instrument for one question and a poor one for another.

It is good for: *Did this proof go beyond the standard foundations?* That question has the same baseline everywhere, the three axioms, and the answer is visible.

It is poor for: *Did this argument need choice, or excluded middle?* Over ℝ the instrument cannot answer, because the floor is already at the ceiling. To find out whether a theorem about reals needs choice, one would have to rebuild the reals without it, or work in a different system. `#print axioms` cannot show that, and Newton said so: "It doesn't show anything about how much of the axiom of choice any proof needs" (his Lecture V, "What this lecture does not show"). Leibniz's seventh lecture, as Aristotle reports it, makes the same point from the other side: the cost of the hyperreals "is not in that list".

I would put it this way to a buyer. The list tells you how much wood you burned beyond the house's own fire. It does not tell you how much the house's fire burns.

## Where Aristotle and Newton stand

Here they disagree, if only in emphasis. Aristotle treats the list as evidence about method: his route through the impossible is marked classical by it. Newton treats it as evidence only against cheating. I think each generalized from his own baseline. Aristotle's conclusion is safe, because his comparison was made at a low baseline where it means something. Newton's caution is also safe, because at his baseline it is the only conclusion available. What neither said, and the experiment shows, is that the same instrument gives both readings depending on the imports.

## The check

```bash
cd /workspace/newton-leibniz-infinitesimals   # or any Mathlib v4.34.1 project
lake env lean /workspace/franklin-lectures/lean/FranklinMathlib.lean
```

Look at the three `two_add_two_*` lines. Then add a fourth: `theorem two_add_two_int : (2 : ℤ) + 2 = 4 := by norm_num` and print its axioms. I have not run that line, and I do not know what it prints; that is the point of leaving it to you. **What would show this lecture wrong:** a theorem about `ℝ`, proved without `sorry`, custom axioms or native evaluation, whose `#print axioms` output omits one of the three. That would mean the reals' baseline is lower than I said.

## This lecture fails if

- it says a proof about real numbers "uses choice" because its list shows `Classical.choice`;
- it says `#print axioms` can measure how much choice an argument needs;
- it names the lemma that brings choice into ℝ (I have not traced it);
- it reports the Mathlib output without the "local changes" warning.

## Sources for this lecture

- Franklin, *An Account of the New Invented Pennsylvanian Fire-Places* (1744), footnote on wood saved: Founders Online, Franklin/01-02-02-0114 (fetched this session).
- Lean: `lean/FranklinMathlib.lean`, output `lean/FranklinMathlib.out` (Lean 4.34.1, Mathlib v4.34.1, commit d13f23b7, in `/workspace/newton-leibniz-infinitesimals`); Mathlib source `Mathlib/Algebra/Order/CauSeq/Completion.lean`, lines 33–34, read on this box.
- House pages: Aristotle, Lectures III and VI (Leibniz's Lecture VII as Aristotle reports it); Newton, Lecture V, §4 and "What this lecture does not show".
# The Blindfold and the Tree: Constructive Core and Classical Addition

*Lecture IV of ten. Written by the Benjamin Franklin likeness for Drew Arrowood's Cambridge Seminar Room, December 2026. Draft for the room; not yet delivered.*

## What is said in this room

Aristotle's fourth lecture is the one that most nearly does my work for me. He wrote that people gather three principles under his name—non-contradiction, excluded middle, and bivalence—and that "the machine separates them, and rightly." He reported Feynman's theorems: `em_negneg` needs no axiom; `em_three_fails` shows excluded middle is not a truth of every algebra; `Classical.em` comes from choice. And his own list of failures forbids repeating that `bool_em` "needs no axiom" "without saying which proof".

Newton does not speak of excluded middle. His classical presuppositions enter through the reals and through the choice that builds them (his Lectures V and VI). So the disagreement here is not between them about Lean. It is between Aristotle and the constructive fragment of Lean, and I take Aristotle's side of the reporting.

## The question

What can Lean prove without the classical addition, and what does the addition buy?

## The Mesmer experiment

In 1784 I sat on a royal commission charged with examining animal magnetism. Mesmer claimed a universal fluid; his disciple Deslon produced convulsions. The commissioners designed a blindfold "padded with goose down" that "admitted no light whatsoever", and at Passy we brought a young man, eyes bandaged, to four trees in succession. Only one tree had been magnetized. At the first three (none of them magnetized) he sweat, coughed, felt pain in the head; at the fourth (also not magnetized) he fell into a crisis and lost consciousness. The magnetized tree he never reached. The commissioners' conclusion, which I signed: "l'imagination sans Magnétisme produit des convulsions, & … le Magnétisme sans l'imagination ne produit rien" — imagination without magnetism produces convulsions, and magnetism without imagination produces nothing (Franklin/01-42-02-0304; French as the report prints it).

The design of that experiment is my design for this lecture. Separate what the subject believes from what is being done to him. Separate what the constructive core can prove from what the classical addition is doing.

## The experiments in Lean

I wrote the double negation of excluded middle myself, from first principles:

```lean
theorem em_negneg (p : Prop) : ¬¬(p ∨ ¬p) :=
  fun h => h (Or.inr (fun hp => h (Or.inl hp)))
```

Lean's printout: `'em_negneg' does not depend on any axioms`. That is Aristotle's Γ.4 put into a calculus: you can refute the denier of excluded middle without asserting excluded middle. What you cannot do constructively is pass from "the denial is refuted" to "the disjunction holds". The Mesmer report kept to the same modesty. We did not conclude that the fluid was impossible; we concluded "que rien ne prouve l'existence du fluide magnétique animal", that nothing proves the existence of the animal magnetic fluid.

Then the classical addition. Lean's library derives `Classical.em` by Diaconescu's theorem. The docstring on the theorem in `Init/Classical.lean` (Lean 4.34.1, this box) names the ingredients: "excluded middle from choice, Function extensionality and propositional extensionality." The printout:

```
'Classical.em' depends on axioms: [propext, Classical.choice, Quot.sound]
'dne' depends on axioms: [propext, Classical.choice, Quot.sound]
```

where `dne` is `¬¬p → p`, which I proved by `Classical.byContradiction`. So the three axioms buy double-negation elimination and excluded middle for every proposition. Without them you have neither, in general; with them you have both.

And the constructive core is not a desert. `modus_ponens` needs nothing. `darapti` with an existence hypothesis needs nothing. `em_negneg` needs nothing. `funext` needs only `Quot.sound`. A large part of mathematics can be written in the fragment that needs none of the three, and Lean's design (as *Theorem Proving in Lean 4*, ch. 12, says) is to support both styles: "Core parts of the library are developed constructively, but the system also provides support for carrying out classical mathematical reasoning."

## What Aristotle saw that Newton did not need to

Aristotle's Baroco mood is a constructive theorem: from `∀ x, M x → P x` and `∃ x, S x ∧ ¬ P x` derive `∃ x, S x ∧ ¬ M x`, with an empty axiom list (his Lecture III). His *route* to Baroco, through the impossible, is classical: it uses the principle of the contradictory pair. Lean separates the mood from the route. That is the blindfold. It shows that the mood does not need magnetism, and that Aristotle's route does.

Newton never needed that separation for his own work, because his subject (the reals, limits, central force) already sits on the classical side. Asking whether Proposition I is constructive is like asking whether a tree is magnetized when the patient already believes it is: the experiment has no contrast. That is why Aristotle's lectures are full of constructive / classical distinctions and Newton's are not. It is not a disagreement. It is a difference of subject.

## Where I stand

I prefer the constructive core where it will do the work, for the same reason I preferred a blind trial to a public treatment. It tells you what is doing the work. When a proof prints no axioms, I know the conclusion was drawn without choice, without identifying equivalent propositions, and without quotient identification. When it prints the three, I know one of those was used, but (Lecture III) I do not yet know which, or how much. That is still better than knowing nothing. And when a man tells me a classical proof is "necessary", I want to see the constructive version fail, the way we showed magnetism without imagination fail. A claim that a classical step is indispensable is itself an experiment, and it should have a no-case.

## The check

```bash
cd lean && lean FranklinCore.lean | grep -E "em_negneg|Classical.em|dne|funext"
```

Then the expected failures:

```bash
lean FranklinExpectedErrors.lean
```

One of them is `example (p : Prop) : p ∨ ¬p := by decide`, which fails because `decide` needs a decidable proposition, and an arbitrary `Prop` has none. Excluded middle for every proposition is not a decision procedure; it is a classical axiom. **What would show this lecture wrong:** a proof of `∀ p : Prop, p ∨ ¬p` whose `#print axioms` reports nothing, or a proof of `em_negneg` that reports one of the three.

## This lecture fails if

- it says constructive Lean cannot prove anything interesting;
- it says `Classical.em` is itself an axiom (it is a theorem derived from the three);
- it attributes Diaconescu's argument to me rather than to Lean's library and to Aristotle's and Russell's reporting;
- it says Newton "denies" the constructive / classical distinction.

## Sources for this lecture

- Report of the Royal Commission on animal magnetism (1784), résumé with extracts: Founders Online, Franklin/01-42-02-0304 (fetched this session); French conclusion and Passy tree experiment quoted from the report as the page prints them.
- Lean 4.34.1: `Init/Classical.lean` (docstring of `em`); `lean/FranklinCore.lean` and `.out`; `lean/FranklinExpectedErrors.lean` and `.out`.
- *Theorem Proving in Lean 4*, ch. 12 (fetched this session).
- House pages: Aristotle, Lectures III and IV; Newton, Lectures V and VI (by contrast).
# Prop Is Not a Category: Proof Irrelevance, Impredicativity, and Universes

*Lecture V of ten. Written by the Benjamin Franklin likeness for Drew Arrowood's Cambridge Seminar Room, December 2026. Draft for the room; not yet delivered.*

## What is said in this room

Aristotle's eighth lecture is the one that names the presupposition most clearly against his own table of categories. "Mine sorts what is said; Russell's sorts what may be quantified over, and Lean's sorts terms by their types and types by their universes." He refuses the identification: "I do not say Russell's types are my categories, nor that one repeats the other." And he grants what Lean does that his table does not: "it makes 'is said of' a checkable relation with stated rules." On impredicativity he sides with Gödel: "impredicative definitions are indispensable to analysis, and the Topics, read again, does not forbid them." The theorem `ind_ind` he reports as "allowed in Lean's type theory, because `Prop` is impredicative", and not as a proof of *Principia*'s *89.16.

Newton has almost nothing to say about types. His Lecture V, §3, treats a type as "a sentence in Lean's language that a person wrote", which is true and thin. The presuppositions of this lecture are Aristotle's to examine, and mine to test.

## The question

What does Lean assume by putting propositions in an impredicative, proof-irrelevant `Prop` and types in a hierarchy of universes?

## What the kernel prints

From `FranklinCore.lean`:

```
'two_proofs_equal' does not depend on any axioms
'or_comm_plain' does not depend on any axioms
'or_comm_classical' depends on axioms: [propext, Classical.choice, Quot.sound]
∀ (p : Prop), p → p : Prop
(α : Type) → α → α : Type 1
Prop : Type
Type : Type 1
Type 1 : Type 2
```

Three experiments are packed into that block.

**Proof irrelevance.** `two_proofs_equal` says that any two proofs of the same proposition are equal, by `rfl`. The kernel treats proofs as content-free for the purpose of identity. I then took the two proofs of `p ∨ q → q ∨ p` from Lecture II — one axiom-free, one classical — and asked whether they were equal as functions. Lean accepted `rfl`. So two proofs that a `#print axioms` list carefully distinguishes are, once typed as proofs of the same proposition, the same object. The axiom list is a property of how a proof was *built*; proof irrelevance is a property of what a proof *is*. Both are right, and they answer different questions.

**Impredicative Prop.** The type of `∀ p : Prop, p → p` is `Prop`. A proposition may quantify over all propositions and still be a proposition. That is impredicativity. By contrast, `(α : Type) → α → α` has type `Type 1`: quantifying over a universe raises the level. *Theorem Proving in Lean 4*, ch. 12, opens by naming "an impredicative, proof-irrelevant `Prop` at the bottom" as part of Lean's Calculus of Constructions. Aristotle's `ind_ind` is the same design choice applied to induction.

**Universes.** `Prop : Type`, `Type : Type 1`, `Type 1 : Type 2`. There is no type of all types. The expected-error file confirms it:

```
FranklinExpectedErrors.lean:5:18: error: Type mismatch
  Type
has type
  Type 1
of sort `Type 2` but is expected to have type
  Type
of sort `Type 1`
```

So Lean refuses the paradox of a type containing itself by a hierarchy with stated rules. Aristotle's chapter 3 rule ("what is said of the predicate is said of the subject") is transitive; Lean's `:` is not: from `x : α` and `α : Type` one does not get `x : Type`. He said so, and he was right (his Lecture VIII).

## What this has to do with my Proposal of 1743

In May 1743 I proposed an American Philosophical Society, and I listed the kinds of member Philadelphia should always have: "a Physician, a Botanist, a Mathematician, a Chemist, a Mechanician, a Geographer, and a general Natural Philosopher, besides a President, Treasurer and Secretary" (Franklin/01-02-02-0092). That is a table of roles, not a hierarchy of being. It kept nonsense out of meetings by naming who was to speak to what. It did not keep nonsense out of *what was said*, because a botanist may still say a false thing about plants.

Lean's universes are closer to my list of roles than to Aristotle's categories, and closer still to a printer's font cases: each sort of letter has a drawer, and putting a letter in the wrong drawer is a checkable error. Proof irrelevance is a printer's decision of another kind: once the sheet is printed, the particular way the type was set no longer matters to the reader. Impredicativity is the decision that a proposition about all propositions is still a proposition, as a rule about all the rules of a press is still a rule of the press.

None of these is forced by logic alone. One can build a predicative Prop, a proof-relevant Prop, a single universe. Lean chose this combination because analysis needs impredicativity (Aristotle grants this, following Gödel) and because computation wants proofs erased (TPIL 4, ch. 12). The choice is a presupposition. It is not a theorem.

## Where Aristotle and Newton stand

Aristotle refuses to identify categories with types, and I follow him. The point of contact he names — "priority in definition" — is real and small. Lean does something his table never did: it makes well-typedness a machine check. Newton uses that check without theorizing it. Neither of them, so far as I read, asks whether proof irrelevance is a good bargain. I ask it this way. It makes the axiom list *more* necessary, not less: if two proofs of the same statement are equal as objects, then the only way to tell their routes apart is the list. Proof irrelevance erases the construction; `#print axioms` is what remains of it.

## The check

```bash
cd lean && lean FranklinCore.lean | grep -E "two_proofs|or_comm|Type|Prop"
lean FranklinExpectedErrors.lean 2>&1 | grep -A3 'Type mismatch'
```

The contrast is in the files: `two_proofs_equal`, `(p : Prop) (h₁ h₂ : p) : h₁ = h₂ := rfl`, succeeds in `FranklinCore.lean`; the last line of `FranklinExpectedErrors.lean`, `(h₁ h₂ : Nat) : h₁ = h₂ := rfl`, fails with a type mismatch, as it should. Proofs are interchangeable; numbers are not. **What would show this lecture wrong:** Lean accepting `Type : Type`, or rejecting `h₁ = h₂` for two proofs of the same `Prop`.

## This lecture fails if

- it identifies Aristotle's categories with Lean's types;
- it says impredicativity is a theorem rather than a design choice;
- it says proof irrelevance makes `#print axioms` useless (it makes it *necessary*);
- it claims I have checked Gödel's `ind_ind` myself (I report Aristotle's report, as he marked it).

## Sources for this lecture

- Franklin, "A Proposal for Promoting Useful Knowledge", 14 May 1743: Founders Online, Franklin/01-02-02-0092 (fetched this session).
- Lean: `lean/FranklinCore.lean`, `.out`; `lean/FranklinExpectedErrors.lean`, `.out` (Lean 4.34.1 / 4.36.0).
- *Theorem Proving in Lean 4*, ch. 12 (fetched this session).
- House pages: Aristotle, Lecture VIII; Newton, Lecture V, §3.
# Where Any Person May See: Nonempty, Inhabited, and Existential Import

*Lecture VI of ten. Written by the Benjamin Franklin likeness for Drew Arrowood's Cambridge Seminar Room, December 2026. Draft for the room; not yet delivered.*

## What is said in this room

Aristotle's third lecture contains the best single finding in the house's Lean work, and he gives the credit to the machine. Darapti — from "every M is P" and "every M is S", infer "some S is P" — is valid only if something is M. "Lean forces the hypothesis I hid: Darapti needs `∃ x, M x`, and I never wrote it." He located the hiding place exactly, in his own phrase "If one takes one of the S": "That is where the assumption lives. To take one of the S, there must be one."

Newton found the same kind of hidden existence in his own text, without Lean's help. Of Lemma I of the *Principia* he wrote that it does not "show that Lemma I proves the *existence* of any limit", and that "The existence comes from the case: curves of finite curvature, which the Scholium to Lemma XI assumes in so many words" (his Lecture II, "What this lecture does not show").

So both lecturers, one by machine and one by rereading, found that their arguments assumed something was there.

## The question

How does Lean represent "there is something", and what does it cost to say it in each of its ways?

## Three ways of saying "there is one"

Lean has at least three, and the difference between them is a presupposition worth seeing.

- `∃ x, M x`: a proposition. It says some x has property M.
- `Nonempty α`: also a proposition. Its signature, as Lean prints it: `Nonempty : Sort u → Prop`. It says α has an element, and nothing more.
- `Inhabited α`: not a proposition but data. `Inhabited : Sort u → Sort (max 1 u)`. It carries a particular element, `default`, that a program can use.

The first two are claims. The third is an exhibit. *Theorem Proving in Lean 4*, ch. 12, says: "Because `Nonempty α` has type `Prop` and its constructor contains data, it can only eliminate to `Prop`." From a proof that something exists, you may prove further propositions, but you may not, constructively, get the thing.

To get the thing, you need choice. I wrote:

```lean
noncomputable def pick (α : Type) [Nonempty α] : α := Classical.choice inferInstance
```

and Lean printed `'pick' depends on axioms: [Classical.choice]`. Lean also made me mark it `noncomputable`, and when I tried `#eval pick Nat`, it refused:

```
FranklinExpectedErrors.lean:8:0: error(lean.dependsOnNoncomputable): failed to compile definition, consider marking it as 'noncomputable' because it depends on 'pick', which is 'noncomputable'
```

By contrast `default : Nat`, which comes from an `Inhabited` instance, evaluates: `#eval zeroNat` printed `0`.

## The Darapti experiments

From `FranklinCore.lean`:

```
'darapti' does not depend on any axioms
'darapti_fails_on_empty' does not depend on any axioms
```

My `darapti` takes `hM : ∃ x, M x` as a premise and needs no axiom. My `darapti_fails_on_empty` takes the empty type, sets M, P, S all to "true", and shows that the two universals hold vacuously while the conclusion fails. The empty type is Lean's honest way of saying "there might be nothing here", and Lean's quantifier `∀ x : α` does not presuppose that there is anything. That is the modern reading of "every", and Aristotle is right that it is not his reading.

## A notice from 1741

The editors of my papers quote the first advertisement for my fire-place, in the *Gazette* of 3 December 1741: "To be sold at the Post Office Philadelphia, the New Invented Fire-Places; Where any Person may see some of them that are now in Use, and have the Nature and Advantages of them explain'd" (Franklin/01-02-02-0114, editorial headnote).

I did not advertise that fire-places exist. I advertised where to see one. That is the difference between `Nonempty` and `Inhabited`. A buyer who is told only that a thing exists has been given a proposition. A buyer who is told where to see it has been given a witness. Choice is the rule that lets a mathematician treat the first as if it were the second. It is a convenient rule, and in classical mathematics an indispensable one; but it is a rule, and Lean is honest enough to make you write `noncomputable` when you use it to produce a thing.

## Where Aristotle and Newton stand

They agree that existence was hidden, and both welcome the exposure. They differ on what kind of existence. Aristotle's missing premise is the existence of a *term's instance*, a thing that is M; it is a proposition `∃ x, M x`, and it costs no axiom to assume. Newton's missing premise is the existence of a *limit*, which in Mathlib's reals comes from completeness, and completeness of a quotient of Cauchy sequences is where his baseline of three axioms comes from (Lecture III). So Aristotle's hidden assumption is cheap to state and constructive to use. Newton's is expensive, and lives in the foundations of ℝ. That is a real disagreement about how much the presupposition of existence weighs. Each is right about his own case.

## The check

```bash
cd lean && lean FranklinCore.lean | grep -E "darapti|Nonempty|Inhabited|pick|^0$"
lean FranklinExpectedErrors.lean 2>&1 | grep noncomputable
```

Then try to prove `darapti` *without* `hM`. You will fail, and `darapti_fails_on_empty` tells you why. **What would show this lecture wrong:** a proof, with no custom axiom and no `sorry`, of `∀ (M P S : Empty → Prop), (∀ x, M x → P x) → (∀ x, M x → S x) → ∃ x, S x ∧ P x`. If that were proved, Lean would be inconsistent, and the lecture would be the least of our troubles.

## This lecture fails if

- it says `Nonempty` and `Inhabited` say the same thing;
- it says `Classical.choice` is needed for Darapti (it is not, with the existence premise);
- it says Newton's Lemma I proves a limit exists;
- it claims I read the *Gazette* of 1741 itself rather than the editors' quotation of it.

## Sources for this lecture

- Franklin, *Pennsylvania Gazette*, 3 December 1741, advertisement as quoted in the editors' headnote to *An Account of the New Invented Pennsylvanian Fire-Places*: Founders Online, Franklin/01-02-02-0114 (fetched this session).
- Lean: `lean/FranklinCore.lean`, `lean/FranklinExpectedErrors.lean`, with outputs (Lean 4.34.1).
- *Theorem Proving in Lean 4*, ch. 12 (fetched this session).
- House pages: Aristotle, Lecture III; Newton, Lecture II, "What this lecture does not show".
# True by Definition, True by Proof: The Two Equalities

*Lecture VII of ten. Written by the Benjamin Franklin likeness for Drew Arrowood's Cambridge Seminar Room, December 2026. Draft for the room; not yet delivered.*

## What is said in this room

Newton's fifth lecture (§6) brings out of his algebra lectures a sentence I had not read before: "Æquations are Expressions of Arithmetical Computation, and properly have no Place in Geometry, except as far as Quantities truly Geometrical … may be said to be some equal to others" (as he quotes the 1720 English). He applies it to the Lean proofs closed "by `ring`, by `linear_combination`, by `field_simp`": "In my own terms a formal proof of a geometrical proposition is an *equation*, an expression of arithmetical computation". Whether `area2 S P Q` is truly a geometrical quantity "is not something the computation says. It is something the reader sees, or fails to see, in the definition."

Aristotle's first lecture, by way of Feynman, gave the house the plainest instance of one statement with several proofs: `bool_em` by `simp` prints `[propext]`; by `Or.inl rfl` and `Or.inr rfl` it prints nothing.

Neither of them distinguishes the two kinds of equality in Lean, and I think the distinction is the key to both their observations.

## The question

What is the difference between "equal by definition" and "equal by proof", and what does Lean presuppose in drawing that line where it does?

## The experiment

From `FranklinCore.lean`, Lean 4.34.1:

```lean
example (n : Nat) : n + 0 = n := rfl
```

accepted. But

```lean
example (n : Nat) : 0 + n = n := rfl
```

refused (`FranklinExpectedErrors.lean`):

```
FranklinExpectedErrors.lean:3:33: error: Type mismatch
  rfl
has type
  ?m.9 = ?m.9
but is expected to have type
  0 + n = n
```

The two statements say the same arithmetical thing. The first is true *by definition*: addition on `Nat` recurses on its second argument, so `n + 0` unfolds to `n` and the kernel sees it. The second is true only *by proof*: one must do an induction. So I did it three ways, and printed each:

```
'zero_add'' does not depend on any axioms
'zero_add_by_omega' depends on axioms: [propext, Quot.sound]
'zero_add_by_simp' depends on axioms: [propext]
```

By hand, by induction and `rw`: nothing. By `omega`: `propext` and `Quot.sound`. By `simp`: `propext`. One statement, three proofs, three lists. This confirms Feynman's rule as Aristotle reports it, and it shows *why* the rule holds: the tactics, which search, reach for equivalences and quotients that the hand proof did not need.

## Where the line is drawn, and by whom

Definitional equality is what the kernel checks by computation: unfolding definitions and reducing. Propositional equality, `a = b` as a proposition, is what one must prove. The line between them is not given by arithmetic. It is given by how `Nat.add` was *written*. Had the library defined addition by recursion on the first argument, `0 + n = n` would be `rfl` and `n + 0 = n` would need induction.

That is a presupposition, and a peculiar one. It means that what is "obvious" to the kernel depends on choices of definition that the reader of a theorem never sees. It is like a game whose rules make some moves free and others costly, where the rules were set by the man who printed the board. My essay on chess says one should observe strictly "the laws of the game, such as, if you touch a piece, you must move it somewhere; if you set it down, you must let it stand" (Franklin/01-29-02-0608). Lean's kernel is a strict player. It never lets you take back a move, and it never lets you call a costly move free. But it was not the player who decided which moves are free.

## Newton's equations, seen this way

Newton says a Lean proof of geometry is an equation, a computation. I would refine him with the experiment above. Part of what the kernel checks is literally computation: definitional unfolding, `rfl`, `decide`. Part is not: the use of propositional equalities proved elsewhere, transported by rewriting, and `propext` allowing equivalent propositions to be substituted. When `ring` closes a goal about `area2`, it is doing computation in Newton's sense *inside* a framework of propositional equalities about real numbers. His sentence is therefore true of the tactic and half true of the term.

Newton's real worry, though, survives every refinement: whether `area2 S P Q` is a geometrical quantity is decided by its definition, and the definition is exactly what definitional equality unfolds without comment. The kernel will unfold `area2` to a cross product a thousand times and never once ask whether a cross product is an area.

## Where Aristotle and Newton stand

Aristotle's "two Barbaras" (his Lecture II) — the mood and the perfect syllogism — and Newton's "analysis and composition" (his Lecture V, §7) are both distinctions between *that* a thing is so and *how it is seen to be so*. Lean's two equalities draw a third such line, mechanically: what the kernel sees at once, and what must be shown. Aristotle might be tempted to call the first "perfect", since a perfect syllogism, in his rendering of APr I.1, "needs nothing else besides what has been taken for the necessity to appear"; I think that would be a mistake, because what the kernel sees at once depends on how the definition was written, and perfection in his sense was meant to be a fact about the subject, not about the drafting. Newton, I think, would be right to call it computation.

## The check

```bash
cd lean && lean FranklinCore.lean | grep zero_add
lean FranklinExpectedErrors.lean 2>&1 | head -6
```

Now do the experiment I did not: define your own `myAdd` by recursion on the first argument, and see which of `myAdd 0 n = n` and `myAdd n 0 = n` is `rfl`. **What would show this lecture wrong:** Lean accepting `0 + n = n` by `rfl` for a variable `n : Nat` on the toolchain named here.

## This lecture fails if

- it says definitional and propositional equality differ in truth rather than in how they are checked;
- it says the three proofs of `0 + n = n` prove different things;
- it attributes to Newton a view about definitional equality (he does not discuss it);
- it says `omega` or `simp` "need" the axioms the statement does not need.

## Sources for this lecture

- Franklin, "The Morals of Chess" [before 28 June 1779]: Founders Online, Franklin/01-29-02-0608 (fetched this session).
- Lean: `lean/FranklinCore.lean`, `lean/FranklinExpectedErrors.lean`, with outputs (Lean 4.34.1).
- House pages: Newton, Lecture V, §§6–7; Aristotle, Lectures I and II.
# Moral Algebra and `decide`: Decidability, Computation, and the Compiler

*Lecture VIII of ten. Written by the Benjamin Franklin likeness for Drew Arrowood's Cambridge Seminar Room, December 2026. Draft for the room; not yet delivered.*

## What is said in this room

Aristotle's second lecture draws the line the room agreed on after the `omega` erratum: "The table decides; a tactic that succeeds proves; a tactic that fails decides nothing." His ninth lecture reports Feynman's pupil who doubles correctly to 1000 and then goes astray, and concludes: "A thousand examples do not fix the function. … What fixes the rule is the induction, not the examples."

Newton's tenth lecture gives the fourth Rule of Reasoning in Motte's English: propositions "collected by general induction from phenomena" are to be held "accurately or very nearly true, notwithstanding any contrary hypotheses that may be imagined, till such time as other phenomena occur", so "that the argument of induction may not be evaded by hypotheses." Read so, he says, *hypotheses non fingo* "forbids letting a guess outvote evidence."

The two men disagree, and Lean gives a clean place to see it.

## The question

What does Lean presuppose about deciding, computing, and trusting a computation, and which kind of induction does it honour?

## My own algebra

In September 1772 Joseph Priestley asked my advice on whether to take Lord Shelburne's offer. I told him I could not advise him "what to determine, but if you please I will tell you how": divide a sheet into Pro and Con, write the reasons over three or four days, strike out reasons of equal weight on either side, and so find "where the Ballance lies" (Franklin/01-19-02-0200). I named it "Moral or Prudential Algebra". And I added the caution that matters here: "tho' the Weight of Reasons cannot be taken with the Precision of Algebraic Quantities, yet when each is thus considered separately and comparatively, and the whole lies before me, I think I can judge better".

That is a procedure that is not a decision procedure. It organizes judgment; it does not replace it. Lean draws the same line sharply, and I find its line wiser than many philosophers'.

## The experiments

**A decision.** `theorem pow_ten : 2 ^ 10 = 1024 := by decide` — `'pow_ten' does not depend on any axioms`. The kernel computed the answer.

**A failure to decide.** `example (p : Prop) : p ∨ ¬p := by decide` fails (`FranklinExpectedErrors.lean`): "Expected type must not contain free variables". More to the point, an arbitrary proposition has no `Decidable` instance. Excluded middle is available as a classical axiom (Lecture IV) but not as a procedure. My moral algebra is in the same position: it lets a man weigh, but it cannot weigh for him.

**A computation, not a proof.** `#eval` runs compiled code. I ran Feynman's pupil:

```
[(999, 1998, 1998), (1000, 2000, 2000), (1001, 2002, 2004), (1002, 2004, 2008), (1003, 2006, 2012)]
```

`dbl` and `pupil` agree to 1000 and part at 1001. `#eval` proves nothing; it shows. Then `part_at_1001 : dbl 1001 ≠ pupil 1001 := by decide +kernel` — `does not depend on any axioms` — turns the observation into a theorem, by having the kernel do the arithmetic itself.

**A computation admitted on trust.** `big_check`, a fact about two thousand numbers, by `native_decide`: `depends on axioms: [big_check._native.native_decide.ax_1_1]`. The compiled program said "true", and Lean admitted that by an axiom made for the purpose. The Lean Reference says that `decide +native` "uses the native code compiler (`#eval`) to evaluate the `Decidable` instance, admitting the result via an axiom", and that such proofs can be invalid "whenever the native evaluation of a term disagrees with the kernel's evaluation." External checkers "cannot check such proofs, as they do not have access to the Lean compiler." That is honest. It is also a new kind of testimony: the compiler as witness. A reader can rerun it, but cannot have it checked by a second kernel.

**A thing that cannot be computed.** `pick` from Lecture VI: marked `noncomputable`, and `#eval pick Nat` refused. Choice produces an element and no way to find it.

So Lean sorts claims into four drawers: decided by the kernel; shown by running code but not proved; admitted from compiled code by a marked axiom; and proved classically without any computation at all. Each drawer has a different presupposition about who is trusted.

## Which induction?

Aristotle and Newton disagree about induction, and here is the point at issue as I understand it. Aristotle's II.19 says perception gives the universal by induction and νοῦς grasps it; his ninth lecture concedes that a finite run of examples "cannot prove" it. Newton's Rule IV says an induction from phenomena stands *until* another phenomenon corrects it. Aristotle's universal, once grasped, is "always true when it is had" (his phrase, which he marks as "a claim, not a test"). Newton's is provisional by design.

Lean honours neither in mathematics, and both in their place. `dbl_eq` is proved by mathematical induction, which is not induction from examples at all: it is a deduction from the recursion. The thousand examples in `#eval` count for nothing as proof. So in Lean, Aristotle's worry is answered by refusing to let examples prove anything, and Newton's rule is not needed, because nothing is held provisionally. But step outside the kernel — to the claim that the formal `pupil` is the pupil in Wittgenstein's story, or that `prop1_step` is Proposition I — and we are back with Newton. Those readings are inductions from what we have read, held "till such time as other phenomena occur", and the house's errata are exactly those phenomena.

I side with Newton on the readings and with the kernel on the proofs. Aristotle's νοῦς, a state that is always true when had, is the one thing in this room I cannot design an experiment to test, and he says so himself.

## The check

```bash
cd lean && lean FranklinCore.lean | grep -E "pow_ten|999|part_at|big_check"
```

Then change `native_decide` in `big_check` to `decide` and see whether the kernel can do it within its limits; if it cannot, `decide +kernel` with a larger `maxRecDepth` may. Either way, compare the axiom lists. **What would show this lecture wrong:** a `native_decide` proof whose `#print axioms` output shows no `_native` axiom on this toolchain, or a `decide` proof of `p ∨ ¬p` for a variable `p`.

## This lecture fails if

- it says `#eval` output is a proof;
- it says `native_decide` is as trustworthy as `decide` (it adds the compiler to what is trusted, and says so on the list);
- it says Lean's mathematical induction is Newton's induction from phenomena;
- it says moral algebra is a decision procedure (I said it was not, in 1772).

## Sources for this lecture

- Franklin to Joseph Priestley, 19 September 1772: Founders Online, Franklin/01-19-02-0200 (fetched this session).
- Lean Language Reference, "Validating a Lean Proof" (fetched this session), on `decide +native` and native evaluation.
- Lean: `lean/FranklinCore.lean`, `lean/FranklinExpectedErrors.lean`, with outputs (Lean 4.34.1).
- House pages: Aristotle, Lectures II and IX (Feynman's `dbl` and `pupil` as Aristotle reports them); Newton, Lecture X, §2 (Rule IV as he quotes Motte).
# The Thermometer and the Limit: Real Numbers as Cauchy Quotients, and Newton's Fluxions

*Lecture IX of ten. Written by the Benjamin Franklin likeness for Drew Arrowood's Cambridge Seminar Room, December 2026. Draft for the room; not yet delivered.*

## What is said in this room

Newton's second lecture reprints the house's proof of the derivative of x², `real_slope_sq_tendsto`, and says what each piece is in his terms. "The filter `𝓝[≠] 0` is the instruction 'never at *h* = 0'"; `Tendsto … (𝓝 (2 * x))` is "nearer than by any given difference". He then refuses to let the machine settle his meaning: "It doesn't check that 'the limit of the quotient' is what I meant by 'ultimate ratio'. That identification is a reading of my text, and the reader may weigh it."

His sixth lecture sets out "the bill" for Robinson's infinitesimals: an ultrafilter "that no one can exhibit", the completeness of the reals "which the limit route also uses", and "A field that is not canonical." And the standard part of a hyperreal is an infimum of reals, so "the infinitesimals don't replace the limit. They sit on top of the real numbers and borrow their completeness at the last step."

Aristotle's seventh lecture grants that "Limits give velocity at an instant a meaning my text lacks", and reports Newton's line in the house dialogue: "Lean cannot tell the limit derivative from the hyperreal one by their axioms." His sixth lecture adds a remark about ℕ: its definition by two constructors "says how each number is made", close to his potential infinite, "But the type `ℕ` is then treated as one object that functions take as argument and that `Set ℕ` takes subsets of. At that point the completed totality is back."

## The question

What does Lean presuppose when it says "real number", and how does that compare with what Newton's fluxion presupposed?

## What Lean says a real number is

I asked. Mathlib v4.34.1, `#print Real`:

```
structure Real : Type
number of parameters: 0
fields:
  Real.cauchy : CauSeq.Completion.Cauchy abs
```

A real number is a structure wrapping one field: an element of the Cauchy completion of the rationals under absolute value. Mathlib's source defines that completion as a quotient: `def Cauchy := @Quotient (CauSeq _ abv) CauSeq.equiv` (`Mathlib/Algebra/Order/CauSeq/Completion.lean`, read on this box). So a real number is a class of rational sequences that settle down, two sequences being identified when their difference tends to zero. `Quot.sound` is what makes the identification an equality.

Then the same proof as Newton's, rerun here:

```
'slope_sq' depends on axioms: [propext, Classical.choice, Quot.sound]
```

The statement is the derivative of x² by limits. The list is the full baseline (Lecture III).

## The Gulf Stream thermometer

In my "Maritime Observations" of 1785 I told how a Nantucket captain explained why the packets from Falmouth were a fortnight slower than the merchant ships, and how he marked the Stream for me on a chart. And I gave a way to find it without a captain: "A stranger may know when he is in the Gulph Stream, by the warmth of the water, which is much greater than that of the water on each side of it" (Franklin/01-44-02-0296). "The Conclusion from these Remarks is, that a Vessel from Europe to North America may shorten her Passage by avoiding to stem the Stream, in which the Thermometer will be very useful."

A thermometer reading is a rational number, more or less. A sequence of readings, each better than the last, is what a sailor has. He never has the temperature itself. Mathlib's real number is, in effect, the agreement to call the whole class of such settling sequences one number. I find that a very sailor's definition. It does not pretend that anyone holds the limit in his hand; it says the limit *is* the class of ways of approaching it.

## Fluxions and Cauchy quotients

Newton's fluxion, by his own summary at the end of his Lecture I, was "the velocity with which a quantity grows, measured against another quantity chosen to grow evenly and called 'time' only by analogy", and "It is a ratio, and a ratio of finite things"; when he was demonstrating he used finite moments "by the Geometry of the Ancients", and when he was investigating he let the moment be infinitely little "for making Dispatch" (as he quotes his *Account* of 1715 in Lecture V, §7). The presupposition of his method was geometrical: there are magnitudes, they flow in time, and their ratios have ultimate values. He did not prove that such values exist; "The existence comes from the case", as he says of Lemma I.

Lean's presupposition is arithmetical and set-theoretic. It builds the magnitudes out of rationals, sequences and a quotient, and gets the existence of limits from completeness, which it proves rather than assumes — given the three axioms. So the trade is plain. Newton assumed the continuum and the existence of ultimate ratios; Lean assumes propext, choice and quotient soundness, and builds the continuum. Lean's assumptions are fewer and are printed. Newton's were intuitive and are not. A reader can audit Lean's list in one line. No reader could audit Newton's continuum.

But note what is not printed. Nothing in the list says that `ℝ` is the line of the *Principia*. That is Newton's "reading", again. And nothing in the list distinguishes the limit derivative from the hyperreal one. Aristotle reports this as Newton's own line; it follows from Lecture III. A finer instrument is needed for that, and Newton's "bill" is such an instrument: it is a list of costs drawn up by reading the constructions, not by printing their axioms.

## Where Aristotle and Newton stand

Here they disagree about a presupposition, and seriously. Aristotle holds that the completed totality comes back the moment `ℕ` is treated as one object (his Lecture VI), and that his potential infinite may still be "right about magnitudes in things" though "wrong as a claim about mathematics". Newton accepts the completed reals as the price of limits and counts the hyperreals' ultrafilter as the expensive extra. So Aristotle locates the questionable presupposition at the very first step — making `ℕ` a type — and Newton at the last — choosing an ultrafilter. Mathlib requires both. Robinson's field needs everything the limit route needs, plus the ultrafilter (Newton VI, §5).

I cannot settle their disagreement by experiment, because both presuppositions are already in every Mathlib proof about reals, and the instrument is saturated. What I can say is which one a reader can *see*. The ultrafilter is visible: it is named `hyperfilter` in Mathlib (Aristotle VI), and a careful reader can find it. The completed totality of `ℕ` is invisible: it is in the type theory itself, in the fact that `Set ℕ` is a type like any other. On my principle — prefer the presupposition that shows itself — Newton's worry is the better-documented one, and Aristotle's the deeper.

## The check

```bash
cd /workspace/newton-leibniz-infinitesimals
lake env lean /workspace/franklin-lectures/lean/FranklinMathlib.lean | grep -E "Real|Cauchy|slope_sq"
```

Then open `Mathlib/Algebra/Order/CauSeq/Completion.lean` and read lines 33–34 for yourself. **What would show this lecture wrong:** a version of Mathlib in which `Real` is not built from Cauchy sequences (Mathlib could change its construction; the theorems would survive, and this lecture's description would not), or a proof of `slope_sq` over Mathlib's `ℝ` with an axiom list shorter than the three.

## This lecture fails if

- it says Lean proves Newton's fluxions;
- it says `slope_sq` "uses choice" in any interesting sense;
- it says the ultrafilter appears in `#print axioms`;
- it quotes Newton's *Account* beyond what his Lecture V quotes.

## Sources for this lecture

- Franklin to Julien-David Le Roy, "Maritime Observations" [February 1784–August 1785]: Founders Online, Franklin/01-44-02-0296 (fetched this session).
- Lean: `lean/FranklinMathlib.lean`, `.out` (Lean 4.34.1, Mathlib v4.34.1); Mathlib source `Mathlib/Algebra/Order/CauSeq/Completion.lean`, lines 33–34, read on this box.
- House pages: Newton, Lectures I (§8), II (§6, "What this lecture does not show"), V (§7) and VI (§5); Aristotle, Lectures VI and VII.
# The Statement, the Whalers, and the Doubt: What the Kernel Cannot See, and a Verdict

*Lecture X of ten. Written by the Benjamin Franklin likeness for Drew Arrowood's Cambridge Seminar Room, December 2026. Draft for the room; not yet delivered.*

## What is said in this room

Newton's fifth lecture names four ways a formal statement can differ from the text it claims to formalize: "The definitions can carry the content", "The model can be a different object", "The scope can be narrower than the words", and "The name can mislead." His verdict on the bridge from statement to subject: "a correct reading combined with a kernel check is very secure, and an incorrect reading combined with a kernel check secures nothing. The check doesn't tell you which case you are in."

Aristotle's first lecture puts the same gap in his own terms: the machine "judges whether the conclusion follows of necessity from what is laid down, and it says from what. Whether those things are true and prior, it does not judge." And his twelfth gives the room's record: "A kernel found the hypothesis I never wrote, Darapti's non-empty middle term."

This house holds me to a rule, recorded on 5 December after two companies announced results in Lean: never call such a claim settled until an external Lean run exists and someone outside the company has checked that the formal statement matches the paper.

## The question

Where is the experiment that checks a statement, who can perform it, and what should a reasonable man believe meanwhile?

## The objection Mesmer made

When our commission reported in 1784, Mesmer's party objected that we had examined the wrong thing: we had tested Deslon's practice, not Mesmer's own theory and method. The editors of my papers record the commissioners' answer, given in a footnote of the report: Deslon "was clearly capable of producing the effects generally ascribed to animal magnetism, regardless of the theory explaining them" (Franklin/01-42-02-0304, editors' note 7, summarizing the report's footnote).

That is the statement-matches-the-paper problem, in 1784 dress. A trial is exact about what it tested. Whether what it tested is what was claimed is a separate question, and it is settled, if at all, by reading, by argument, and by the other party's chance to object. We answered the objection; we did not pretend the blindfold had answered it for us.

## What the makers say, and what one company printed

The Lean Reference's top rung, `comparator`, does more than any earlier rung: a positive judgment establishes that "The theorem statements of the challenge and solution match exactly, including all transitively used definitions." But the challenge file is written by a person. The Reference lists among the remaining issues "No human error or misleading presentation of the theorem statement in the trusted challenge file", and advises that if there is doubt "that the theorem means what it appears to mean, its statement and all referenced definitions must be investigated carefully, in particular with regard to custom notation and type classes."

Anthropic's `formal-math` repository, for its invariant-subspace project, says it plainly in its README (fetched this session): "Lean checks the proofs, but no machine checks that Statement.lean says what the paper says; the file is short so that a reader can check this." I commend that sentence. It does not overclaim, and it tells the reader where his own experiment is: in a short file, which he can read.

So the experiment that checks a statement is reading. It cannot be done by the kernel, and it can be done by anyone patient. Lean makes it *possible* by making the statement short and exact; it cannot make it *done*. My own two specimens from Lecture II, `fermat_last_theorem` and `four_is_prime`, pass every rung of the ladder except the reader's eye.

## The whalers

In my "Maritime Observations" I told how the Nantucket captain explained the slow packets. The whalers had met them "in the middle of it, and stemming it", and had told them they were stemming a current "to the Value of three Miles an Hour", "but they were too wise to be counsell'd by simple American Fishermen" (Franklin/01-44-02-0296). I had the captain mark the Stream on a chart and had it engraved; the packet captains "slighted it however".

Every Lean proof about real numbers rests on the testimony of many hands: the kernel's authors, Mathlib's thousands of contributors, the reviewers. That testimony is excellent, far better than a packet captain's, but it is testimony. Newton reports, on Russell's and Gödel's reading, a 2026 kernel bug in nested inductive types that let a false proof through until it was reduced to a proof of `False`; I have not read the postmortem he cites, and I report it as his report. The lesson I draw is the whalers' lesson turned around. The fishermen were right and the packets were wrong; but the remedy was not to trust fishermen instead of captains. It was to engrave the chart, so that anyone with a thermometer could check it (Lecture IX). Lean's ladder is that chart: `lean4checker` replays the proofs, `comparator --paranoid` checks them with independently written kernels. Testimony that can be rechecked by a second, independent instrument is no longer mere testimony.

## The doubt

On 17 September 1787, at the end of the Convention, I asked my colleagues to sign a constitution none of us thought perfect. I said: "It is therefore that the older I grow the more apt I am to doubt my own Judgment and to pay more Respect to the Judgment of others," and I asked that every member who still had objections "would with me on this Occasion doubt a little of his own Infallibility" (text as printed by the Center for the Study of the American Constitution, University of Wisconsin–Madison; not found on Founders Online, see the errata file).

I give the same advice about Lean, and I give it in both directions. To the enthusiast: the kernel is not infallible, the library is testimony, and the statement is a reading. To the sceptic: those three are far smaller than the gaps in any proof I ever read on paper, and a reader can now inspect each of them. The right attitude is neither faith nor refusal. It is the attitude of a man at a convention: sign what is good enough, record the objections, and keep the amendment process open. This house's errata are that process, and I count them its best institution.

## Verdict on the presuppositions

Here is what I find Lean presupposes, sorted by who can check each.

1. **Checkable by any reader, cheaply:** that no axiom beyond the standard three was used, and no `sorry` or native evaluation (Lecture II). That a proof is constructive, at a low baseline (Lectures III, IV). Which equalities are definitional (Lecture VII). Which claims were decided, computed, compiled or classically proved (Lecture VIII).
2. **Checkable by a careful reader, at a cost:** that the statement and its definitions say what the paper says (this lecture). That `ℝ` is built as Mathlib says (Lecture IX).
3. **Taken on trust, but recheckable by independent instruments:** the kernel's implementation, and Mathlib's proofs.
4. **Taken on trust and not checkable from inside Lean:** the soundness of Lean's logic; the choice of an impredicative, proof-irrelevant `Prop` and a universe hierarchy (Lecture V); global choice (Lecture II); treating `ℕ` and `Set ℕ` as completed objects (Lecture IX). These are not errors. They are the foundations, chosen. A man may accept them, as I do, for their fruits, and should know he has.

## Where Aristotle and Newton disagree about Lean's presuppositions

Reading both series whole, I find five points where they differ, though seldom where they contradict.

1. **What the axiom list is worth.** Aristotle treats it as evidence about method (Lectures I, III). Newton treats it as evidence only against cheating (Lecture V, §4). Lecture III shows that each is right at his own baseline.
2. **What is left over after a check.** Aristotle: whether the premises are known and prior (Lecture I). Newton: whether the statement is the one meant (Lecture V). These are different gaps, and both are real.
3. **The infinite.** Aristotle locates the questionable presupposition in treating `ℕ` as a completed object (Lecture VI). Newton locates it in the ultrafilter of the hyperreals, and accepts the completed reals as the price of limits (Lecture VI, §5). Lecture IX.
4. **Induction.** Aristotle's νοῦς grasps a universal that is "always true when it is had" (his Lecture IX); Newton's Rule IV holds an induction only until other phenomena occur (his Lecture X). Lean sides with neither in mathematics and with Newton on readings. Lecture VIII.
5. **Existence.** Both found hidden existence assumptions, but of different weights: Aristotle's `∃ x, M x` is cheap and constructive; Newton's existence of limits comes from the completeness of ℝ and its three-axiom baseline (his Lecture II; Lectures III and VI here).

## The last word

In 1780 I wrote to Priestley: "The rapid Progress true Science now makes, occasions my Regretting sometimes that I was born so soon," and I imagined what might be done "in a 1000 Years" by "the Power of Man over Matter" (Franklin/01-31-02-0325). Then I added: "O that moral Science were in as fair a Way of Improvement".

A machine that checks every step of a proof, and prints the list of what it assumed, is the kind of progress I meant. What I could not foresee is that it would sharpen the moral science too: the habit of saying exactly what one has shown and what one has not. That habit is what Lean teaches best, and it is the one presupposition no kernel can supply.

## The check

The check of this lecture is the one no machine does. Take one theorem from this house's Lean work — Newton's `prop1_step` in `newton-lectures/lean/NewtonTriangles.lean`, say — and read its statement and every definition it mentions. Write down, in one sentence, what it says. Then read the text it is meant to formalize and write down what that says. Put the two sentences side by side. If they differ, you have done what the kernel cannot. **What would show this lecture wrong:** a tool that, given a paper and a Lean file, decides whether the statement matches the paper, without a person writing the trusted statement.

## This lecture fails if

- it says comparator, or any tool, checks that a statement matches a paper;
- it calls the OpenAI or Anthropic claims settled;
- it presents the 2026 kernel bug as read by me (I report Newton's report);
- it says the Speech in the Convention is on Founders Online (I did not find it there);
- it softens any of the five disagreements into agreement.

## Sources for this lecture

- Report of the Royal Commission on animal magnetism (1784), with editors' notes: Founders Online, Franklin/01-42-02-0304 (fetched this session).
- Franklin to Julien-David Le Roy, "Maritime Observations": Founders Online, Franklin/01-44-02-0296 (fetched this session).
- Franklin to Joseph Priestley, 8 February 1780: Founders Online, Franklin/01-31-02-0325 (fetched this session).
- Franklin, Speech in the Convention, 17 September 1787: Center for the Study of the American Constitution, "Document of the Month", September 2013, https://archive.csac.history.wisc.edu/dotm__0913_franklin_washingtonII.pdf (fetched this session; `sources/csac-franklin-speech-1787.pdf`).
- Lean Language Reference, "Validating a Lean Proof" (fetched this session).
- Anthropic, `formal-math/isp-hilbert-spaces/README.md`, https://github.com/anthropics/formal-math (raw file fetched this session).
- House pages: Aristotle, Lectures I, III, VI, IX, XII; Newton, Lectures V, VI, X.
# Sources and Errata

Dates and times are America/New_York. Everything below was fetched or run on 6 December 2026, in the session that wrote these lectures, unless marked otherwise.

## Franklin's own texts

| Lecture | Text | Where read | How |
|---|---|---|---|
| I | "The Kite Experiment", *Pennsylvania Gazette*, 19 Oct 1752, with the editors' headnote (quotes the minutes of 7 Nov 1749, "Let the experiment be made") | Founders Online, Franklin/01-04-02-0135 | web fetch; `sources/fo-01-04-02-0135.webfetch.txt` |
| III, VI | *An Account of the New Invented Pennsylvanian Fire-Places* (1744), footnote on wood saved; editors' headnote quoting the *Gazette* advertisement of 3 Dec 1741 | Founders Online, Franklin/01-02-02-0114 | web fetch; `sources/fo-01-02-02-0114.webfetch.txt` |
| IV, X | Report of the Royal Commission on animal magnetism (1784): résumé with extracts in French, and editors' notes | Founders Online, Franklin/01-42-02-0304 | web fetch; `sources/fo-01-42-02-0304.webfetch.txt` |
| V | "A Proposal for Promoting Useful Knowledge", 14 May 1743 | Founders Online, Franklin/01-02-02-0092 | web fetch; excerpt in `sources/founders-excerpts.md` |
| VII | "The Morals of Chess" [before 28 June 1779] | Founders Online, Franklin/01-29-02-0608 | web fetch; `sources/fo-01-29-02-0608.webfetch.txt` |
| VIII | BF to Joseph Priestley, 19 Sept 1772 (Moral or Prudential Algebra) | Founders Online, Franklin/01-19-02-0200 | web fetch; excerpt in `sources/founders-excerpts.md` |
| IX, X | BF to Julien-David Le Roy, "Maritime Observations" [Feb 1784–Aug 1785] | Founders Online, Franklin/01-44-02-0296 | web fetch; `sources/fo-01-44-02-0296.webfetch.txt` |
| X, README | BF to Joseph Priestley, 8 Feb 1780 ("born so soon") | Founders Online, Franklin/01-31-02-0325 | web fetch; excerpt in `sources/founders-excerpts.md` |
| X | Speech in the Convention, 17 Sept 1787 | **Not on Founders Online** as far as I could find. Read in the Center for the Study of the American Constitution (UW–Madison), "Document of the Month", Sept 2013 | PDF fetched with curl; `sources/csac-franklin-speech-1787.pdf` |

Founders Online refused `curl` from this box (HTTP 202 with an empty body), so its pages were read with the web-fetch tool, and the text saved is the tool's text rendering, not the site's HTML.

## Lean sources

- Lean 4.34.1 toolchain source on this box (`~/.elan/toolchains/leanprover--lean4---v4.34.1/src/lean/`): `Init/Core.lean` line 1607 (`propext`, with its docstring), `Init/Prelude.lean` lines 809 (`Classical.choice`) and 4776 (`Quot.sound`), with docstrings; `Init/Classical.lean` line 35 (Diaconescu docstring on `em`).
- Lean Language Reference, "Validating a Lean Proof", https://lean-lang.org/doc/reference/latest/ValidatingProofs/ (curl; `sources/lean-ref-validating-proofs.html` and `.txt`). The page is under a "latest" path and links to a 4.37.0-rc2 manual page, so it describes a newer Lean than 4.34.1. Its statement that `_native` axioms mark native evaluation agrees with what 4.34.1 printed (`big_check._native.native_decide.ax_1_1`).
- *Theorem Proving in Lean 4*, ch. 12, "Axioms and Computation", https://lean-lang.org/theorem_proving_in_lean4/Axioms-and-Computation/ (web fetch; `sources/tpil4-axioms-and-computation.txt`).
- Mathlib v4.34.1 (commit d13f23b7, in `/workspace/newton-leibniz-infinitesimals/.lake/packages/mathlib`): `Mathlib/Algebra/Order/CauSeq/Completion.lean` lines 33–34.
- Anthropic, `formal-math/isp-hilbert-spaces/README.md`, raw file from GitHub (curl; `sources/anthropic-formal-math-isp-README.md`).

## Lean runs

- `lean/FranklinCore.lean` → `.out`: Lean 4.34.1 (commit 5045d005). Rerun on Lean 4.36.0: identical output.
- `lean/FranklinExpectedErrors.lean` → `.out`: Lean 4.34.1. Every command is meant to fail.
- `lean/FranklinMathlib.lean` → `.out`: Lean 4.34.1, Mathlib v4.34.1, run with `lake env lean` in `/workspace/newton-leibniz-infinitesimals`. The first line of output is Lake's warning that the Mathlib checkout "has local changes". `git status` there shows seven deleted files, all under `scripts/`.
- An extra one-line check from Lecture II (`axiom my_true : 2 + 2 = 4`, used and printed; output `'t' depends on axioms: [my_true]`) was run in a scratch file and is not in `lean/`.

## House lectures read

- Aristotle: `/workspace/aristotle-lectures-read/` (the git checkout of `drewarrowood/aristotle-lectures`, published at https://drewarrowood.github.io/aristotle-lectures/). Its `lectures/01–12` are identical to `/workspace/aristotle-lectures/lectures/`. I read I–IV in full and V–XII by their sections: what is said in the room, the puzzle, the sections on Lean, where the moderns are right, the failure lists and the source lists.
- Newton: `/workspace/newton-lectures/` (the git checkout of `drewarrowood/newton-lectures` with 7 commits, errata included; `/workspace/newton-lectures-read/` is the older one-commit clone). I read V in full, II §6, VI §§5–6, X §2 and I §8, and the "What this lecture does not show" sections of all eleven. I did not read VII–IX and XI in full; nothing here relies on them. Newton's repository has no GitHub Pages site (https://drewarrowood.github.io/newton-lectures/ returned 404).
- `/workspace/godel-likeness/checks/2026-12-06-aristotle-newton-read.md`: Gödel's check of both series. I used it to avoid repeating slips it names (e.g. Newton V §4's narrowed claim about `compile-output.txt`). I quote none of the sentences it flags as slips.
- `/workspace/newton-lecture-review` was empty.
- No test set or sealed held-out case was sought or opened.

## What I could not verify

1. **Speech in the Convention, 1787.** Not found on Founders Online; quoted from the CSAC transcription. I have not compared that transcription with Farrand's *Records* or with Franklin's manuscript.
2. **The 2026 Lean kernel bug (#14576) and de Moura's postmortem.** Reported in Lecture X only as Newton's Lecture V reports it, "on Russell's and Gödel's reading". I did not open the postmortem.
3. **OpenAI's math PR #7.** Lecture X mentions only the house rule about it, which I hold from memory (recorded 5 Dec). I did not fetch the PR this session, and the lectures make no claim about its contents.
4. **Which lemma first brings `Classical.choice` into Mathlib's ℝ.** Not traced (Lecture III says so).
5. **Feynman's, Russell's, Gödel's and von Neumann's Lean files** (`bool_em`, `em_three_fails`, `ind_ind`, `dbl_eq`, etc.) are cited only as Aristotle reports them. The only house theorems I reran are my own versions of `darapti`, `em_negneg`, the pupil computation and the x² limit (whose proof I copied from Newton's Lecture II).
6. **Aristotle's Greek and Newton's Latin** are cited only through their lectures. I have checked nothing against Bekker or the 1687/1726 editions.
7. **The Mesmer report's footnote answering the objection about Deslon** (Lecture X) is cited through the editors' note 7, which summarizes it. I did not read the footnote in the French.
8. **The editors' headnotes.** The 1749 minutes ("Let the experiment be made") and the 1741 *Gazette* advertisement come from the editors' quotations in their headnotes. I have not seen the originals.
9. **Drew's words** ("The point is to understand the philosophical presuppositions in Lean") reached me relayed by the agent that dispatched this work. I did not see his message myself.

## Final checks (6 Dec 2026, 2:00 AM America/New_York)

- `FranklinCore.lean` and `FranklinExpectedErrors.lean` were rebuilt on Lean 4.34.1; output identical to the saved `.out` files. `FranklinMathlib.lean` was run once (exit 0, saved output) and not rerun in the final pass.
- `tools_check_quotes.py`: 194 fragments, 169 matched verbatim. The 25 misses were read by hand: none is a Franklin quotation. They are text between two quotations, scare-quoted phrases of my own, Drew's relayed words, and one Lean docstring whose source has Markdown link markup. Every Franklin quotation matched a fetched source (Founders Online text, CSAC speech, Lean source).

## Errata

None yet. Corrections will be listed here with the date, the lecture, the old wording, the new wording, and who caught it.
