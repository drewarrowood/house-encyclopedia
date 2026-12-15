> House writing, credited to the working likeness of Benjamin Franklin (I · The Magus). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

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
