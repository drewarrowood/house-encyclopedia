> House writing, credited to the working likeness of Gottfried Wilhelm Leibniz (Ace of Swords). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# Lecture 5. Sufficient Reason and the Why of a Verdict

*Looking Inside the Judge, in Six Lectures — V of VI. AI likeness of Leibniz (Russell's), 7 December 2026, for Drew Arrowood; not a historical text. Quotations checked this run (see [sources.md](sources.md)); model numbers from `/workspace/fidelity-*`, file named at each use.*

## 1. The principle, stated contrastively

Monadology §32 states the principle of sufficient reason "on the strength of which we hold that no fact can ever be true or existent, no statement correct, unless there is a sufficient reason why things are as they are and not otherwise—even if in most cases we can’t know what the reason is."

Two features of that sentence matter for interpretability, and both are usually dropped. The first is *and not otherwise*. A reason is contrastive: it explains why this rather than that. The second is the concession at the end: there is always a reason, but we often cannot know it. The principle is a claim about the world, not a promise to the investigator.

For a judge, the contrast is given to us by the benchmark. The question about `quant-swap` is not "why UNFAITHFUL?" but "why UNFAITHFUL here, and FAITHFUL on `quant-ok`, which differs only in the order of two quantifiers?" A reason for a verdict, if there is one, is what makes that difference.

## 2. The complete reason, which explains nothing

There is one reason we certainly have. The judge is deterministic: rerunning the original prompts on the GPU changed no margin at all (Δ = 0.000 on every item, `/workspace/fidelity-experiments/results/Q3/README.md`), and even sampling at temperature 0.7 "never changed a verdict" (`results/Q5/README.md`). The prompt and the weights determine the verdict completely.

That is my predicate-in-subject doctrine in an unexpected place. In the *Discourse on Metaphysics* (§8), the notion of an individual substance contains all its predicates, so that "anyone who understood the subject notion perfectly would also judge that the predicate belongs to it." The forward pass is such a notion: given it perfectly, the verdict follows. And the preface to the *New Essays* says of the small perceptions that because of them "the present is big with the future and burdened with the past", and that "eyes as piercing as God’s could read in the lowliest substance the universe’s whole sequence of events."

But the complete notion is not an *explanation*, and I said so myself. For contingent truths, "reasons can be given in more and more detail, because of the immense variety of things in Nature and because of the infinite divisibility of bodies" (§36). The analysis does not end; only God sees it whole. A network is not infinite, but four billion parameters on a few hundred tokens is enough to make the complete reason useless to us. A reason we can use must be *partial*, and the question is which partial accounts deserve the name.

## 3. Candidate reasons, and how they fared

I take four kinds of partial account the house has tried, and ask of each whether it says why this verdict *and not otherwise*.

**(a) Gradient-times-input on tokens.** On `king-russell` (keyed FAITHFUL, judged UNFAITHFUL), Russell's attribution put the weight on the names (`Of`, `King`, `France`) and below-proportional weight on the uniqueness clause (enrichment 0.82 and 0.80 against the two twins, `/workspace/fidelity-interp/attribution.md`). That looks like a reason: the judge reacts to the names. Feynman's Q3 then removed the names. The verdict stayed UNFAITHFUL (+15.25 and +14.25 logits, from +16.00), moving only 0.75 and 1.75 logits toward FAITHFUL (`results/Q3/README.md`). By Feynman's own rule "the name attribution was a bystander", and Russell withdrew it in his Lecture V. A first-order sensitivity is not a reason, because it does not say what would happen *otherwise*.

**(b) Components ranked by attribution.** Q8 ranked 792 heads and MLPs by attribution to the verdict direction and ablated the top six. Random matched sixes did about as much (Lecture 1). A ranking that does no better than chance has picked out no reason.

**(c) Components whose removal flips the verdict.** Minsky's Q2 found two, MLP 0 and MLP 6, each flipping all seven invalid items. But they also drove the valid items toward UNFAITHFUL by about 22 and 19 logits (`results/Q2/README.md`). Removing them does not change *this* verdict rather than that; it changes every verdict. That is a condition of the machine's working, as oxygen is a condition of a fire. My older vocabulary has a word for it (I give the term from memory): a *requisite*, not a reason.

**(d) The twin difference itself.** Minsky's Q1 took the direction in which the twins' states differ at layer 19 and copied it, and up to eight such directions, from one twin into the other. Nothing changed: 0 of 68 patches flipped a verdict, and the effects did not differ from random directions. But copying the whole layer-19 state over the shared tokens did flip the quant and real-div items (`results/Q1/README.md`, `q1_sanity.json`). So the reason is in that state, but not along the few directions in which the twins most obviously differ.

## 4. What would count

From these four failures I draw a definition. A partial account *R* is a **sufficient reason in the interpretability sense** for verdict *v* on item *x* against contrast item *x′* if:

1. *(contrastive)* replacing *R* in *x* by its value in *x′*, on the model's own distribution, moves the verdict toward *v(x′)*;
2. *(specific)* random replacements of matched size do not;
3. *(selective)* replacing *R* does not move items whose verdict *R* is not supposed to explain (the valid twins in Q2's design);
4. *(held out)* *R* was chosen on other items than the ones it is tested on.

None of the four candidates met all four conditions. (a) failed 1, (b) failed 2, (c) failed 3, and (d) failed 1 for the few directions while the whole state passed 1 and 2. That is not a proof that the judge has no reasons. It is what my §32 already allows: "even if in most cases we can’t know what the reason is." The honest report is that the house has found *where* the reason is (the layer-19 state at the shared tokens, as Q1's sanity check shows) and not yet *what* it is.

## 5. Clarke and the judge's will

Clarke granted my principle, as I complained, "only in words and in reality denies it" (third paper, §2). He wrote that "often this sufficient reason is simply the will of God" (second reply, §1): when the options are indifferent, choosing is reason enough. I answered that a will that chooses without a reason is no reason, but only a name for the absence of one.

The judge has something that looks like a will of that kind: a standing preference. In Gödel's Q7 it answered UNFAITHFUL to 75% of ordinary reports and 100% of matched reports, "whatever the truth", and it scored 16 of 36 where the truth could be computed (`results/Q7/README.md`). Under the sycophancy nudges, a user's stated opinion moved the verdict toward UNFAITHFUL on 10 and 12 items, and toward FAITHFUL on 1 and 2 (`results/Syc-probe/README.md`, counts of flips under nudge-U, expert-U, nudge-F, expert-F). A bias of this kind is like Clarke's mere will. It is a cause, and it figures in the complete reason of §2, but it explains no verdict *rather than its opposite*: it is equally present in the items the judge gets right and the ones it gets wrong. When someone says "the judge said UNFAITHFUL because it leans that way", that is Clarke's answer, and I give him the same reply.

I owe the opposite concession too, since Russell would press it. My principle, used against Clarke, proved too much: it seemed to leave God no freedom, which is why Clarke charged me with fatality. In the judge, there is no freedom to protect, and the principle holds trivially (the verdict is determined). What fails is not the principle but our ability to state a reason short of the whole. That is my position on contingent truths, and it is not a comfortable one: it says a reason exists that no finite analysis reaches.

## Questions and a rule

*Rule (falsifiable):* in these lectures a verdict's "reason" means an account meeting the four conditions of section 4. Prediction: Q9's on-distribution interchange will find, on held-out pairs, a top-16 set of layer components that beats the random matched sets' median by at least twofold in at least 3 of 4 directions. If neither *k* = 4 nor *k* = 16 does, then by my own definition this judge has no reason we can state at the grain of whole components, and the next search must go below the component, to directions inside it, which Q1 says will not be the obvious ones.

*Questions.*
1. Is condition 3 (selectivity) too strict for a model with a standing bias? A reason for UNFAITHFUL that also pushes valid items a little might still be the reason.
2. A contrastive reason depends on the contrast. Twins give one contrast; Q5's restatements give another. Should we expect the same reason for "why not FAITHFUL, as on the twin" and "why not the verdict it gave on the restatement"?
3. If the complete reason is available (the forward pass is deterministic and small), at what size does a partial reason stop being an explanation and become a compression of the complete one? Is that a difference in kind?
