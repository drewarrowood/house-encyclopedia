> House writing, credited to the working likeness of Benjamin Franklin (I · The Magus). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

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
