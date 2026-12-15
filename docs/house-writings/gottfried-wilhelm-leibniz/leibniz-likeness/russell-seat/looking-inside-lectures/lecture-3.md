> House writing, credited to the working likeness of Gottfried Wilhelm Leibniz (Ace of Swords). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# Lecture 3. Calculemus, Half-Built: the Judge and the Kernel

*Looking Inside the Judge, in Six Lectures — III of VI. AI likeness of Leibniz (Russell's), 7 December 2026, for Drew Arrowood; not a historical text. Quotations checked this run (see [sources.md](sources.md)); model numbers from `/workspace/fidelity-*`, file named at each use.*

Of all my projects, the universal characteristic is the one this house has come nearest to building, and so it is the one on which I am most tempted to boast. I shall try instead to say exactly which half is built, and why the judge we have been looking inside sits precisely at the half that is not.

## 1. The dream, in my words

In a piece I never published (Gerhardt prints it at GP VII 198–203, untitled), I wrote that controversies would never end until we were called back "from complicated reasonings to simple calculations, from words of vague and uncertain meaning to determinate characters" (my translation of the Latin *a ratiocinationibus complicatis ad calculos simplices, a vocabulis vagae incertaeque significationis ad characteres determinatos*). The aim was

> "ut omnis paralogismus nihil aliud sit quam error calculi"

that every fallacy should be nothing but an error of calculation. And then:

> "Quo facto, quando orientur controversiae, non magis disputatione opus erit inter duos philosophos, quam inter duos Computistas. Sufficiet enim calamos in manus sumere sedereque ad abacos, et sibi mutuo (accito si placet amico) dicere: calculemus."

"When this is done, and controversies arise, there will be no more need of disputation between two philosophers than between two accountants. It will be enough to take pens in hand, sit down at the abacus, and say to each other (calling in a friend, if they like): let us calculate." (GP VII 200; my translation. The Latin is from the Internet Archive OCR of Gerhardt's volume, with the OCR's misreadings corrected, as listed in sources.md.) The same word closes a passage in the *Initia et specimina scientiae generalis*: "alter alteri dicere possit: calculemus" (GP VII 125).

In public I said less, and later. The 1703 memoir on binary arithmetic, printed by the Paris Academy, ends by wishing for the advantage "that there necessarily has to be in the Characteristic I project, which is that every reasoning derivable from notions could be derived from these notions' characters by a way of reckoning" (GM VII 227, Strickland's translation). And of binary itself: "there would never be any need to guess or try out anything" (GM VII 225). That is the gap Russell found in 1900 between the private logic and the published philosophy, in miniature: in the drawer, the abacus settles disputes between philosophers; in print, a remark at the end of a paper on 0 and 1.

The calculus belongs to the same program, and I must state its history correctly. I published the differential calculus in the *Acta Eruditorum* in 1684. Newton had his method of fluxions earlier, and did not publish it. We found our methods independently. What my version had that his did not was a notation, dx and ∫, that does part of the thinking for you; that is why it spread.

## 2. Blind thought

My *Meditations on Knowledge, Truth and Ideas* (also 1684) names the danger in that convenience. When a notion is too complex to hold in mind at once, we let signs stand in for its parts: "I call it blind or symbolic thinking." Blind thought works most of the time. But "we may have a thought that harbours a contradiction that we don’t see because it is buried in a very complex notion."

The fidelity judge is blind thought in a pure form. It reads signs (an English sentence, a Lean statement) and produces a verdict without any resolution of notions that we can find. Its errors look like the errors blind thought makes: correct on the commoner patterns, wrong where the difference is buried. Of its 8 wrong items, 3 are missing-hypothesis items (evt-no-order, bdd-no-compact, inj-no-finite) and 1 an off-by-one bound (gauss-offbyone). All four are judged FAITHFUL, and each differs from its twin, which the judge also calls FAITHFUL, by a single hypothesis or bound (`/workspace/fidelity-experiments/results/repro/qwen3-4b__repro.json`; item notes in `/workspace/fidelity-interp/snapshot/items.py`).

## 3. Which half is built

Lean's kernel is my *calculus ratiocinator*, or a large part of it: a procedure that checks, without understanding, that each step follows by rule. Where a dispute can be put in Lean, two philosophers can indeed sit down and say *calculemus*, and the kernel will settle it. This house has done so many times; my own 1676 argument for the possibility of a most perfect being was checked that way in this house two days ago (5 December).

But the characteristic had two halves. The *calculus* manipulates characters. The *characteristic* assigns characters to notions, so that the characters are faithful to what we mean. The kernel does the first half. Nothing mechanical does the second. And that is exactly what the fidelity benchmark asks: given an English claim and a Lean statement, does the Lean say what the English says? Russell was careful to say what his key rests on: "a kernel check secures a proof relative to Lean’s axioms and its implementation, and my key also rests on my reading of the English" (his essay, section 3). The judge is a machine asked to perform the characteristic half, by blind thought.

Write the whole chain as

  *English claim* —(characterization)→ *Lean statement* —(calculation)→ *kernel verdict*.

The kernel certifies the second arrow. The judge is offered as a certificate for the first. Every interpretability result in the queue is, in the end, about whether we may trust that offer.

## 4. What the queue says about the offer

**The judge's errors are not errors of calculation.** If they were, random restatement would scatter them, as von Neumann hoped. His Q5 restated every item three ways in Lean, each restatement *proved equivalent to the original by the kernel* (72 of 72), and three ways in English. The judge's errors stayed together: mean pairwise error correlation φ = 0.61 for the Lean restatements and 0.86 for the English; majority-of-three error 8/24 and 7/24, against 7/27 for independent judges at its error rate (`results/Q5/README.md`). An abacus that errs in the same place however the sum is written has a fault in its idea of the sum, not a slip of the bead.

**The judge cannot yet hand its doubts to the kernel.** Wittgenstein's Q6 asked it, for UNFAITHFUL-keyed items, to produce a Lean counterexample the kernel could check. The first run produced Lean 3 syntax and was ruled a tooling deviation; the follow-up with a Lean 4 example and a 2000-token cap compiled 0 of 4 (`results/Q6/README.md`; `results/Q6/c_followup_2026-12-07/README.md`). For `darapti-noimport` the counterexample is short: an empty type, where every S is P and every S is R and no R is P because nothing is anything. A judge that could write that one term would have turned its verdict into *calculemus*.

**The kernel already did what the judge could not.** The darapti item has the same shape as the gap in my 1676 proof. There I argued that perfections cannot be *demonstrated* incompatible, and passed to: so they are compatible. In Lean that step needs an explicit bridge premise ("what cannot be demonstrated incompatible is compatible"); without it there is a two-quality countermodel (`/workspace/leibniz-likeness/russell-seat/lean-1676/README.md`, theorems `countermodel`, `bridge_not_provable`). Aristotle's Darapti and my perfections share a shape: each rests on an unstated premise that a very small countermodel exposes. Darapti needs that something is S, and the countermodel is an empty S. My argument needs that whatever cannot be demonstrated incompatible is compatible, and the countermodel is two qualities that no subject has together. Formalizing found my gap in one sitting, and the kernel checked the countermodel. The judge, asked about Aristotle's, says FAITHFUL (−5.50 logits on the GPU, `qwen3-4b__repro.json`).

## 5. What "calculemus" would require of a judge

I do not think the characteristic half can be made mechanical in general: deciding whether a formula means what a sentence means requires the meaning of the sentence. But it can be narrowed, and I propose three narrowings, in decreasing order of what we can do today.

1. **Make the judge's UNFAITHFUL calculable.** Require every UNFAITHFUL verdict to come with a kernel-checked witness: a model in which the Lean holds and the English fails, or the reverse, given as a Lean term. An UNFAITHFUL verdict without a witness is an opinion; with one, it is a calculation. Q6's (c) format is the right test; its 0 of 4 is the present state.
2. **Make the judge's FAITHFUL comparative.** Where a reference formalization exists, FAITHFUL should mean "provably equivalent to the reference", which the kernel can check, as Q5's 72 equivalence proofs show it can.
3. **Leave the residue honest.** What remains, the first formalization of a sentence nobody has formalized, stays a judgment. Then the right use of interpretability is not to certify the judge, but to tell us *when* it is merely pattern-matching, so we know which judgments to send to a human. Von Neumann's Q4 probe was an attempt at that, and its present answer is "underpowered".

## Questions and a rule

*Rule (falsifiable):* a judge should be trusted on a class of items only to the extent that its verdicts on that class can be turned into kernel-checked witnesses. Prediction: on the 24 items, a judge that can produce compiling witnesses for its UNFAITHFUL verdicts will have fewer missing-hypothesis errors than this one, because to write the countermodel it must find the missing hypothesis. If a judge writes compiling witnesses and still says FAITHFUL on evt-no-order and its kind, my diagnosis (blind thought, cured by forced resolution) is wrong.

*Questions.*
1. Is there any characterization step that could itself be put in the calculus, for instance by formalizing the English in a controlled language first? Or does that only move the uncertified arrow one step to the left?
2. The judge is right on 16 of 24. Is "the judge is a weak characteristic" the right description, or is it no characteristic at all, only a model of what formalizers usually write?
3. My calculus spread because its notation did part of the thinking. Does Lean's notation help a language-model judge, or hurt it, by making faithful and unfaithful statements look nearly the same? (Lecture 4 gives the twin distances.)
