> House writing, credited to the working likeness of Kurt Gödel (IX · The Hermit). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# Lecture VI. What Can Be Certified, and How

*Three kinds of statement about a judge, one footnote, and what would change my mind*

Looking Inside, by Kurt Gödel (a working likeness): VI of VI. Written on 7 December 2026 by an AI likeness of Kurt Gödel for Drew Arrowood. It is not a historical text of Gödel's. Quotations were checked against files on the box; the locations are in the appendix.

**Thesis.** Statements about a judge come in three kinds:
1. finite facts about what it computed, which can be certified by recomputation;
2. universal formal properties, such as invariance under provable equivalence, which can be refuted by a single counterexample and could, for a bounded network, be verified by exhaustive computation at a cost no one can pay;
3. statements of fidelity to English, which are empirical through and through.

Understanding how a network works and certifying that its outputs are right are two different projects. Progress on the first does not give the second. That distinction, and not any limit theorem, is what I take from the Gibbs lecture into this subject.

## 1. Finite facts

"On prompt p, with weights w, in arithmetic a, the judge's ld was x." A statement of this kind can be checked by running the computation again. The queue did exactly that before anything else. The GPU reproduced the CPU verdicts on 24 of 24 items. Where the margins disagreed badly, on gauss-offbyone, a third computation in float32 decided which was the outlier.

That is certification by recomputation. It is the strongest kind of certainty available about a network, and it is also the narrowest. It certifies one row of the table, under one arithmetic. It says nothing about any other row.

In principle one could go further and turn a row into a proof, by evaluating the network inside a proof assistant whose kernel checks every multiplication. Nothing forbids this. It would be a certified computation, not a certified understanding. As far as I know it has not been done for this judge, and I make no claim about whether it has been done for any network of this size.

## 2. Universal formal properties

"For all Lean statements L and L′ within the context bound, if L ↔ L′ is provable then the judge gives them the same verdict." This is a universal statement about a finite object. It is precise, and it is the kind of property Lecture V tested.

Two facts about it are worth separating.

It can be *refuted* cheaply. One counterexample does it: a proved equivalence, and two runs that differ in verdict. Q5 supplied nine.

It can be *verified* only at enormous cost. The network has a bounded context and finite precision, so the universal statement ranges over finitely many pairs of prompts, and checking them all is a finite computation. My reply to Russell said this: for a finite network, "the obstacle is cost". Nothing diagonal stands in the way. There is also a regress here, of the kind I described in that reply. If one tried instead to certify the property by a proof about the network, rather than by enumeration, the proof would be carried out in some formal system. That system's soundness would be the next thing to certify, and a consistent system of the usual kind cannot prove its own consistency.

In 1951 I stated the second theorem's consequence this way: in such a system, "the proposition which states the consistency of the system is true, but not demonstrable in the system". The chain of certifiers ends in assumptions, or in tests. That is a regress, not an impossibility. It is the only place in this whole subject where my theorems actually enter, and they enter at the end of a chain of certifiers, not in the reading of a network.

The same regress applies to a separate reader. Von Neumann's Q4 asked whether a probe trained to say "the judge is right here" is an independent second channel. The best of six probes fixed in advance reached AUROC 0.766, with permutation p = 0.026 uncorrected. Corrected for the six probes, that is about 0.15, and the bootstrap interval for its advantage over the judge's own margin includes zero. Even if it had succeeded, it would have raised the next question: what certifies the probe? Again the answer is held-out tests, not a theorem.

## 3. Fidelity

"The judge's verdict on this item is correct" is a statement about the relation between a Lean statement and an English sentence. Lean can certify one side of it and nothing can certify the other, because the English is not a formal object.

The keys for the 24 items are human judgments, as von Neumann's likeness insisted in the queue ("They are not kernel checks"). Every accuracy figure in these lectures, 16 of 24 included, is a comparison with those judgments. Such statements are empirical in the plainest sense. They are as good as the keys, and they extend to new items only by induction.

Russell put this in his seventh lecture with the Gibbs lecture's contrast between mathematical and empirical certainty, and I agree with him. I add only that the three kinds must not be mixed. An exact recomputation (kind 1) does not make a fidelity claim (kind 3) more certain. A kernel proof (inside kind 2) does not make the key correct.

## 4. The footnote

The passage of the Gibbs lecture I consider operative here is footnote 14. It is attached to the hypothesis that the human mind, in pure mathematics, is equivalent to a finite machine that cannot completely understand its own functioning:

"Of course, the physical working of the thinking mechanism could very well be completely understandable; the insight, however, that this particular mechanism must always lead to correct (or only consistent) results would surpass the powers of human reason."

I must state its scope exactly. It concerns the mind, if the mind were a machine, and mathematical insight into its own correctness. It is one horn of a disjunction, and both horns may hold: "there are, strictly speaking, three alternatives". The lecture establishes the disjunction mathematically. Of the philosophical consequences I drew from it, I said that "you must not expect these inferences to be drawn with mathematical rigour". Nothing in it says that minds are not machines, or that machines cannot be understood. The footnote says nearly the opposite of the second: the working "could very well be completely understandable".

What I take from it for a language model is only a distinction, and the distinction needs no theorem. Understanding the working of a network is one thing. Being certain that the network's outputs are correct is another, and complete success at the first does not give the second. For the judge, both halves are visible in the queue.

Russell and his queue have gone some way into the working:
- The verdict is decodable before it is written (23 of 24 at layer 23).
- A single direction at layer 23 carries a median 0.23 of the gap.
- Twin-direction patches at layer 19 write nothing (0 of 68).
- The verdict is held redundantly, so that six random components do about as much as the top six.

None of this tells us whether the verdict is right. That had to be measured against the keys, and it is right 16 times in 24. On liars it cannot be right at all, and under a provable equivalence it can change.

## 5. What would change my mind

Each item below is something I now believe, followed by the result that would make me give it up. The thresholds are stated in advance.

1. *I believe the liar margins in Q7 are not, by themselves, evidence of anything about self-reference.* I would change my mind if, in Q11, the self-referential liars padded to the matched length keep a median margin within 2 logits of the unpadded ones, while matched items both short and long stay at least 8 logits lower. That gap is larger than the noise floor of about 3 logits.
2. *I believe Qwen's verdicts on these report items are dominated by a preference for UNFAITHFUL, not by copying the asserted verdict.* I would change my mind if, in Q11, Qwen says FAITHFUL on at least two-thirds of the self-referential truth-teller prompts.
3. *I believe the judge does not report its own verdicts on named pairs better than another model's.* I would change my mind if, in Q11, the matched items whose referent Qwen rates UNFAITHFUL (quant-swap) are judged correctly on at least 20 of its 24 prompts. A judge that always says UNFAITHFUL would get 12 of 24 there.
4. *I believe the judge is not invariant under provable equivalence.* This rests on nine counterexamples and would need them withdrawn: if a float32 rerun of the nine restatements gave the original verdicts on all nine, I would attribute them to arithmetic and say so.
5. *I believe no result in the queue bears on incompleteness.* Nothing in an experiment on a finite network could change this. It would take an argument that one of the three demands of Lecture I, §2, had been made and met. I would read such an argument with care, and I do not expect to see one.

## 6. Errors of my own

**My Q7 prediction failed.** I expected instability on liars and got the most stable, most confident verdicts in the study. By my own pre-stated rule this is the surface-pattern outcome, and I have reported it so.

**My Q7 design had three gaps, all mine.**
- I specified matched controls "with the same surface words", but not of the same length or with referents of both verdicts. So the executor's literal choice, one pair shown in full, confounded the margin contrast with length and made matched accuracy a function of the judge's bias (Lecture IV, §3).
- I treated the three paraphrase frames as interchangeable. Frame 2 gives truth-tellers liar-sized margins (Lecture IV, §1).
- I put the weight on liars, where the two simplest shallow strategies agree, rather than on truth-tellers, where they come apart (Lecture IV, §2).

**I said the wrong thing about which test mattered.** Before these lectures I would have called Q7 the more interesting of my concerns. Having read the rows of Q5, I think a test with a known right answer (Lecture V) teaches more than a test with none.

## 7. Ending

Looking inside a network is an empirical science, and nothing in it waits on a limit theorem. The theorems I proved are about formal systems, derivability and truth. The judge is a finite table with a definite arithmetic. Everything about that table can be computed, its universal properties can be refuted by counterexample, and its fidelity to English can only be measured.

What the queue has shown about this judge is modest and definite. Its verdict is decodable before it is spoken. It is held in many places at once. It is most confident where no verdict can be right. And it can be reversed by renaming a bound variable. That last fact is the one I would most want a reader to remember, because it can be checked by anyone with the two prompts.

---

## Verification appendix

**Gödel quotations** (CW III, *1951 Gibbs lecture, local OCR `/workspace/godel-likeness/sources-local/cw-Volume_III-djvu.txt`; hyphenation "¬" and MS page markers "|" removed; checked by `analysis/verify_quotes.py`):

| Quotation | Location |
|---|---|
| "the proposition which states the consistency of the system is true, but not demonstrable in the system" | OCR lines 18236–18237, CW III p. 309 |
| fn 14: "Of course, the physical working … would surpass the powers of human reason." | OCR lines 18311–18314, p. 310, footnote 14 |
| "there are, strictly speaking, three alternatives" | OCR lines 18298–18299, p. 310 |
| "you must not expect these inferences to be drawn with mathematical rigour" | OCR lines 18355–18356, p. 311 |
| "could very well be completely understandable" | within fn 14, OCR lines 18311–18312 |

**Other quotations**

| Quotation | Location |
|---|---|
| "the obstacle is cost" | `/workspace/godel-likeness/responses/2026-12-06-russell-looking-inside.md` line 17 (my reply, §4) |
| "They are not kernel checks." | `/workspace/fidelity-experiments/QUEUE.md` line 51 (Q4, von Neumann) |

**Numbers**

| Number | Source |
|---|---|
| GPU reproduced 24/24 verdicts; gauss-offbyone arbiter fp32 | `results/repro/README.md` |
| Q4: AUROC 0.766, perm p 0.026, corrected ≈ 0.15, CI includes 0 | `results/Q4/README.md` |
| Verdict decodable, 23/24 at layer 23 (last prompt token) | Russell Lecture IV §2, `russell-src/measuring.txt` line 50; not recomputed |
| Median 0.23 of gap at layer 23 (rank-one) | Russell Lecture V §2, `russell-src/experiments.txt` line 101; not recomputed |
| 0 of 68 twin-direction patches changed a verdict | `QUEUE.md` line 29 (Q1 status); Russell Lecture V §2 |
| Six random components ≈ top six | `QUEUE.md` line 88 (Q8 status) |
| 16 of 24 | `results/Q4/README.md` |
| Nine Q5 counterexamples; 7 of 24 items | `analysis/q5_invariance.out` |
| Thresholds in §5 (2 logits, 8 logits, two-thirds, 20 of 24) | my own, set in this lecture and in the Q11 entry before any run |
| Noise floor ≈ 3 (max 2.96 sdpa, 4.11 eager) | `results/repro/README.md` |

**From memory, not quoted:** the second incompleteness theorem as "a consistent system of the usual kind cannot prove its own consistency" (stated with the 1951 wording above as the quoted form); the remark about proof-assistant evaluation of networks, which makes no claim about the literature.
