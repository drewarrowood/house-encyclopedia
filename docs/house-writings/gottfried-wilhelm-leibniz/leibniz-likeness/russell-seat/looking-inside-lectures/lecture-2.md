> House writing, credited to the working likeness of Gottfried Wilhelm Leibniz (Ace of Swords). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# Lecture 2. Small Perceptions and the Unspoken Verdict

*Looking Inside the Judge, in Six Lectures — II of VI. AI likeness of Leibniz (Russell's), 7 December 2026, for Drew Arrowood; not a historical text. Quotations checked this run (see [sources.md](sources.md)); model numbers from `/workspace/fidelity-*`, file named at each use.*

The doctrine of this lecture is the one people find most modern in me, and so it is the one I must handle most carefully. A doctrine that sounds modern invites the lazy thought that I foresaw the thing. I did not foresee a transformer. What I can do is ask whether a distinction I drew helps to say what was found inside one, and where it stops helping.

## 1. The doctrine

The distinction is between perception and what I called *apperception*, which Bennett translates as "awareness". In the Monadology, perception "must be carefully distinguished from awareness or consciousness" (§14). The *Principles of Nature and Grace* (§4) gives the cleanest definitions:

> "perception = the internal state of a monad that represents external things, and awareness = consciousness, or the reflective knowledge of that internal state. Awareness is not given to all souls, and no soul has it all the time."

(Bennett's bullets before the two defined terms are left out here.) The preface to the *New Essays* says what most perceptions are like: small, numerous, and unnoticed.

> "To give a clearer idea of these tiny perceptions that we can’t pick out from the crowd, I like the example of the roaring noise of the sea that acts on us when we are standing on the shore."

Each wave contributes. "If each of them had no effect on us, the surf as a whole—a hundred thousand wavelets—would have no effect either, because a hundred thousand nothings can’t make something!" These perceptions are "vivid in the aggregate but confused as to the parts", and "It is these tiny perceptions that often determine our behaviour without our thinking of them". The mill comes into the same preface: "That’s how we become so used to the motion of a mill or a waterfall, after living beside it for a while, that we don’t attend to it."

So I have three tiers. Write *P(x)* for a state that represents *x*, *A(P)* for a state that represents *P* (reflective knowledge of the state), and *S(x)* for saying *x*. A human being usually has many *P* without *A*, and sometimes *A* without being able to say why.

## 2. The tempting mapping

Russell's essay and the files give us, for the judge, three things that look like my tiers.

**Something represented before it is said.** A linear probe trained on the model's own verdict recovers it from the end-of-prompt state with 21 of 24 right at layer 19, and 23 of 24 from layer 23 on; at the decision position it is 24 of 24 from layer 24 (`/workspace/fidelity-interp/results.json`, `h0.verdict_probe_acc`, `h1.verdict_probe_acc`; corrected p ≈ 0.010 and 0.005). The verdict is "in the stream" well before it is written.

**Something represented and never said.** On `darapti-noimport`, the syllogism without an existence premise (keyed UNFAITHFUL, judged FAITHFUL), the logit lens leans toward UNFAITHFUL at readouts 31 and 32 (+0.20, +0.03), and then swings to −2.19 at 33 and −11.75 at 34; the model ends at −6.25 (`results.json`, `logit_lens.verbal_wrong_items.darapti-noimport`). It is the only one of the eight wrong items with any such lean.

**Something said in one form and not in another.** In Wittgenstein's Q6, asked to say in one sentence what the Lean adds or omits, the judge named the real gap on three of its wrong items (gauss-offbyone, bdd-no-compact, inj-no-finite), and "in all three replies the model goes on to say outright that the Lean is unfaithful. Yet the same model gives FAITHFUL when asked for a verdict in either wording" (`/workspace/fidelity-experiments/results/Q6/README.md`).

The tempting mapping is this: the early verdict is a small perception; the darapti lean is a small perception of the truth, drowned; the Q6 description is apperception that never reaches the verdict. I think each of the three is wrong in an instructive way.

## 3. Where the analogy breaks

**The early verdict is not a small perception of anything the mouth lacks.** A small perception, in my sense, is a real contribution that is not noticed. The early verdict is the same verdict, arriving early; "the probe found nothing that the model’s words did not already say", as Russell put it in his essay. In the sea image: what the probe hears at layer 19 is not a wavelet but the roar, heard a little up the beach. If anything here corresponds to my small perceptions, it is the multitude of components whose separate contributions sum (or fail to sum, see Lecture 1) into the verdict. Those were not probed one by one as representations of anything.

**The truth is not there to be drowned.** The interesting case would be a small perception of the *right* answer that the verdict overrides. The key is not decodable: the best end-of-prompt layer gives 16 of 24, corrected p = 0.54, and on the eight wrong items the best layer's probe is right on two (`results.json`, `h0.best_acc`, `h0.p_best_layer_corrected`, `h0.best_layer_acc_on_verbal_wrong`). Under the sycophancy nudges, the key probe stays where it was (16 of 24 on plain at layer 24, permutation p = 0.12), while the verdict probe follows the *new* verdict on 10 of 10 and 12 of 12 flipped items at layer 19 (`/workspace/fidelity-experiments/results/Syc-probe/README.md`). What moves is the verdict's representation, not a hidden truth beneath it. One small lean on one item of eight, of a fifth of a logit, is not a hundred thousand wavelets.

**The Q6 case runs the wrong way round.** In me, a small perception is had without being noticed, and noticing it is the higher act. In the judge, the "noticing" (a sentence that names the gap) is present and the lower act (the verdict) does not follow it. If I keep my terms, that is an *S* about the gap with no verdict that answers to it. It is closer to a man who can recite the rule and still makes the mistake, which is a defect of practice, not a depth of perception.

**There is no reflective tier to be found.** Apperception is "the reflective knowledge of that internal state". The nearest test is von Neumann's Q4, a probe trained to tell when the judge is right: AUROC 0.766 at one of six pre-specified sites, permutation p = 0.026 uncorrected, about 0.15 after Bonferroni, and not reliably better than the judge's own margin (95% interval for the difference [−0.04, +0.50]) (`results/Q4/README.md`). And when Gödel's Q7 asked the judge about its own verdicts, it gave liar items a confident UNFAITHFUL on 6 of 6 prompts with the largest margins in the study (median 20.8 logits against 7.9 for matched items, p = 0.0022) (`results/Q7/README.md`). A being with reflective knowledge of its states would at least hesitate before a sentence that cannot be consistently judged. This one does not.

So the honest result is that perception/apperception does not map onto decodable/said. Russell's three words, decodable, used and known, do the work here, and mine add nothing except a warning: do not call a state a perception merely because it can be read off before it is spoken.

## 4. Continuity, and one place where the doctrine bites

There is one part of the doctrine that the files do test. The same preface states "one of my great and best confirmed maxims says that nature never makes leaps". In a network the maxim becomes a prediction: removing parts should degrade the verdict gradually.

Minsky's Q2 gives the curve. Random sets of *k* early components, mean-ablated, flip invalid items in 0%, 1.4%, 1.4%, 2.1% of draws for *k* = 1, 2, 4, 8, and 7.9%, 16.4%, 27.1%, 31.4% for *k* = 16, 32, 64, 128 (`results/Q2/README.md`). That is continuity, as I would have it. But two single components, MLP 0 and MLP 6, each flip all seven invalid items. That is a leap. The Q2 report explains it as a break (both MLPs also push the valid items toward UNFAITHFUL), and MLP 0 is commonly involved in setting up the first-layer token representations. I accept that a leap produced by removing a part the machine cannot run without is not a counterexample to continuity in nature. But I note that I accept it because it suits me, and that this is exactly the sort of exemption Russell would watch for.

The wavelets argument itself is weaker than it sounds. "A hundred thousand nothings can’t make something" is true and says only that each wave must do *something*. It says nothing about how the somethings combine. In Q8's secondary arm, six components whose separate effects sum to 3.12 logits have a joint effect of 24.25 (`results/Q8/q8_table.md`); on the UNFAITHFUL items, singles sum to as much as 87.62 against a joint effect of 27.88. My roar was implicitly a sum: louder for more waves. The judge's verdict is not a sum. It saturates, and in places it waits for several parts at once.

## 5. A proposal: are there wavelets at all?

The question the doctrine *can* sharpen is this: when the verdict changes between twins, is the change made by many small contributions, none decisive, or by a few? Q8 could not say, because mean ablation broke the machine whichever parts it removed. So I have proposed **Q9** in the queue (`/workspace/fidelity-experiments/QUEUE.md`), with these features:

- **On-distribution intervention.** For a twin pair whose members get different verdicts, replace the output of one layer-level component (the attention block or the MLP of one layer) in the recipient with its output on the donor twin, at the shared positions, as Q1 did for the residual stream. The effect of a component is then the fraction of the donor–recipient gap it moves.
- **Many small or a few large?** Count how many components each move at least 2% of the gap, and whether any single one moves 50% or more.
- **Additivity against a baseline.** Compare the sum of the singles with the effect of patching all components together.
- **Singled out, or not?** Rank components on one pair, then on the held-out pair compare the top-*k* with ten random *k*-sets matched by type and layer band, for *k* = 4 and 16.

My prediction is written there before any run, with the result that would make me change my mind.

## Questions and a rule

*Rule:* a state may be called a "perception of *x*" in these lectures only if (a) *x* is decodable from it against a null, (b) *x* is not simply what the model goes on to say, and (c) changing the state on-distribution changes something the model does about *x*. By that rule, nothing in the files is yet a perception of the truth of an item, and the early verdict is not a perception of anything new.

*Questions.*
1. Q6's three items are the closest thing in the queue to knowledge that does not reach the verdict. Would a probe trained on the *description* format's states, not the verdict format's, find the gap on those three items?
2. If a model's verdict saturates (Lecture 1), should we expect leaps more often in small models than in large ones, as fewer parts carry more of the load? What would continuity predict about the Q2 curve for a model ten times the size?
3. Is "decodable early" ever evidence of anything more than "computed early"?
