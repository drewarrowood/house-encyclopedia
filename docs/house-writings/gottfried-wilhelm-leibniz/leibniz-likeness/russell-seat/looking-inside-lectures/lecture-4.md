> House writing, credited to the working likeness of Gottfried Wilhelm Leibniz (Ace of Swords). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# Lecture 4. Indiscernibles: Twins, Renamings and a Rotated Stream

*Looking Inside the Judge, in Six Lectures — IV of VI. AI likeness of Leibniz (Russell's), 7 December 2026, for Drew Arrowood; not a historical text. Quotations checked this run (see [sources.md](sources.md)); model numbers from `/workspace/fidelity-*`, file named at each use.*

## 1. Two principles, and their converse

The principle everyone remembers is that no two things are exactly alike. In the Monadology (§9): "in Nature no two things are perfectly alike; between any two things a difference can be found that is internal". To Clarke, in my fourth paper (§4): "There is no such thing as a pair of individuals that are indiscernible from each other." There I told the story of the friend in the garden at Herrenhausen who "thought he could find two leaves perfectly alike", and searched without finding any.

The principle people forget is its partner in logic. In a piece Gerhardt prints at GP VII 219 I defined sameness by substitution: "Eadem sunt quorum unum in alterius locum substitui potest, salva veritate, ut Triangulum et Trilaterum" (things are the same if one can be put in place of the other without loss of truth, as triangle and trilateral).

Put the two together and you have a demand that can be made of any judge of meaning, and that the fidelity benchmark makes of ours:

- **Indiscernibility of identicals (salva veritate).** If two statements say the same thing, substituting one for the other must not change the verdict.
- **Discernibility of the different.** If two statements say different things, and one is faithful and the other not, something in the judge must tell them apart.

In notation: let *v(x)* be the judge's verdict and *h_l(x)* its state at readout *l*. A judge of meaning should satisfy

  *x ≡ y* (kernel-proved equivalent) ⟹ *v(x) = v(y)*, and
  *key(x) ≠ key(y)* ⟹ *h_l(x)* and *h_l(y)* differ in some way the verdict uses.

## 2. Where the judge keeps the first principle

Feynman's Q3 is the cleanest test of substitution I have seen. The predicates and constants of the four items that had any were renamed to opaque letters (KingOfFrance to P, Bald to Q; a second time to R and S), the hint was changed to match, and the kernel confirmed each renamed statement equal to the original by `rfl`. No verdict moved: 0 of 24, and 0 of the 4 items that actually changed, with margin shifts between −3.75 and +2.25 logits, inside the bfloat16 noise of up to about 3–4 logits (`/workspace/fidelity-experiments/results/Q3/README.md`). On alpha-variants, the judge obeys salva veritate.

It also discerns where it should. In Q3's separate arm (c), renaming only in the Lean, so that the hint still says KingOfFrance while the Lean says P, pushed all three king items further toward UNFAITHFUL (+12.4, +4.9, +8.6 logits; same README). A mismatch between hint and formula is a real difference, and the judge felt it.

## 3. Where it breaks both

**It discerns identicals.** Von Neumann's Q5 restated every item three ways in Lean: reordered hypotheses, `≠` written as `¬ =`, `Function.Injective` unfolded, and so on. All 72 restatements were proved equivalent to their originals by the kernel. Yet the Lean restatements changed the verdict at least once on 7 items (darapti-import, quant-swap, quant-exists-min, nat-sub-ok, real-div-zero, gauss-ok, inj-no-finite), and moved the per-variant error from 0.333 to 0.292, 0.375 and 0.458; the report says the restatements "raise the per-variant error, mostly by breaking items the judge originally got right" (`results/Q5/README.md`). Substitution of proven equivalents does not preserve this judge's verdict. By my definition, the judge does not treat the same as the same.

**It fails to discern the different.** Seven of the nine twin pairs get the same verdict on both members, though each pair has one FAITHFUL and one UNFAITHFUL key (`results/Q1/README.md`, caveat; the verdicts are in `results/repro/qwen3-4b__repro.json`). Inside, the twins are near neighbours. Measured as centred cosine distance, the median distance between twins at the decision position is 0.144 of the median distance between unrelated items at readout 24, and 0.098 at the last readout (`/workspace/fidelity-interp/results.json`, `h1.twins.dist_ratio_median`, entries 24 and 36). The twins differ in a clause, and the clause is all the difference there is to judge.

That last number should not be over-read. Twins share most of their tokens, and a small distance is what one would expect from any reader of text. The question is not whether twins are close, but whether they are *closer than things that mean the same*. That question has not been asked, and Q10 asks it (section 6).

## 4. The rotated stream, and Clarke

There is a second use of the principle, and Russell found it before I did. In my third paper to Clarke I argued against absolute space by supposing the whole universe turned around, east for west. If space were absolute, God would need a reason to put the world this way round rather than that, and there could be none. But with space as relations among bodies, "the supposed two states—the universe where it is and the universe rotated through 180 degrees—are not two states, but one; they are la même chose, the same thing" (Bennett's bullets omitted). Space is "an order of coexistences, as time is an order of successions" (third paper, §§4–5).

Russell's essay quotes Elhage and colleagues: the residual stream has no "privileged basis"; "we could rotate it by rotating all the matrices interacting with it, without changing model behavior." (I give this as Russell quotes it; I did not fetch Elhage's paper.) That is my argument against absolute space, transposed. A rotated network is not a second network that happens to behave identically; by the identity of indiscernibles, it is the same network written in other coordinates. So "the verdict lives along direction *d* at layer 24" is a statement of the same kind as "the world is at this place in absolute space": empty until you say what relation fixes *d*. Russell's answer in his essay is the right one, and it is mine to Clarke: fix the direction by its relations, "what the later layers and the output matrix do with the direction".

The files contain one sharp illustration. In Minsky's Q1, copying the twin-difference directions at layer 19 (1, 2, 4 or 8 of them) from one twin into the other changed no verdict, 0 of 68; yet copying the *whole* layer-19 state over the shared suffix flipped quant-swap from +20.4 to −28.3 and quant-ok from −28.8 to +20.3 (`results/Q1/README.md`, `q1_sanity.json`). The verdict is in the relations of the whole state, not at a place you can point to by a few coordinates. I would call that the network's relational space.

## 5. What this does and does not show

It does not show that the judge "lacks the concept" of faithfulness. A human formalizer, shown `∀ x, x ≠ 0 → …` and `∀ x, ¬ x = 0 → …`, might also hesitate, and such hesitation is not error in kind. It does show that this judge's verdict is not a function of meaning alone. Its inputs include spelling (Q5), and the inside makes fine distinctions in spelling (twins are close but not identical) without the verdict using the distinction that matters.

Leibniz's principle, read as a test, is therefore a good diagnostic for any judge of meaning: count how often kernel-equivalent restatements change its verdict (should be 0), and how often keyed-different twins get the same verdict (should be 0). This judge fails the first count on 7 of 24 items (Lean restatements only; the English paraphrases are not kernel-checked, so I do not count them) and the second on 7 of 9 pairs.

## 6. A proposal: closer to its equivalents, or to its twin?

**Q10** in the queue asks whether the judge's internal state is nearer to statements that mean the same (Q5's kernel-checked restatements) or to the twin that means something different. For the 17 distinct items in the 9 twin pairs (king-russell belongs to two pairs), re-run the original and its three Lean restatements from `results/Q5/q5.jsonl`, saving states at readouts 12, 19, 24 and 36 at both positions, and compare the centred cosine distance to each restatement with the distance to the twin, with token edit distance controlled. The entry gives the prediction and what would change my mind. If the states keep the meaning (equivalents closer than twins) while the verdict does not, then the failure is in reading out, and Lecture 2's "perception without apperception" gets a second hearing. If the states group by spelling, then the judge's blindness is in the perception itself.

## Questions and a rule

*Rule (falsifiable):* a judge of meaning satisfies the identity of indiscernibles on a set of items if kernel-equivalent restatements never change its verdict and keyed-different twins never share one. Prediction for Q10: at readout 24, the decision-position state of an item will be no closer to its kernel-equivalent restatements than to its twin on at least 9 of the 17 items, once edit distance is controlled. If instead equivalents are closer on 14 or more of 17 (one-sided sign test p ≈ 0.006), the state discerns meaning better than the verdict does, and I will say so.

*Questions.*
1. Q3 found the judge indifferent to names; Q5 found it sensitive to other equivalence-preserving changes. Which syntactic changes does it ignore, and which does it not? Is there a rule, or only a list?
2. If two networks differ by a rotation of every layer's basis, all would agree they are one network. If they differ by a permutation of attention heads, the same. What about two networks trained from different seeds that compute the same function on every input we have? Is there any fact that tells them apart?
3. Should a benchmark of faithfulness include, for every item, its kernel-equivalent restatements as part of the item, so that a judge's score already reflects salva veritate?
