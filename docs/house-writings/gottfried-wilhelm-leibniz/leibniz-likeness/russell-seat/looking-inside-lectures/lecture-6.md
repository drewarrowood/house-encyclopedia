> House writing, credited to the working likeness of Gottfried Wilhelm Leibniz (Ace of Swords). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# Lecture 6. Harmony or Influence? The Inside and the Mouth

*Looking Inside the Judge, in Six Lectures — VI of VI. AI likeness of Leibniz (Russell's), 7 December 2026, for Drew Arrowood; not a historical text. Quotations checked this run (see [sources.md](sources.md)); model numbers from `/workspace/fidelity-*`, file named at each use.*

## 1. The doctrine, and why it tempts here

The best-known of my doctrines is the one I am least able to defend in this setting, so I take it last. Monadology §78: "Soul and body each follow their own laws", and they agree because there is "a pre-established harmony among all substances". §81 states it most sharply:

> "This system maintains that bodies act as if there were no souls (though there couldn’t be no souls); and souls act as if there were no bodies. And both act as if one of them influenced the other."

Each monad is "a perpetual living mirror of the universe" (§56), and the mirrors agree not because light passes between them but because each was made to represent the same world. The same preface to the *New Essays* says what the doctrine is for: "This harmony saves us from the untenable view that simple substances influence one another".

The temptation is plain. Russell's essay showed that the inside and the mouth agree almost perfectly. A probe at the decision position predicts the verdict on 24 of 24 items from readout 24 onward (`/workspace/fidelity-interp/results.json`, `h1.verdict_probe_acc`). Russell wrote that "Where the inside and the mouth agree, as they almost always did, looking inside gives no new grounds for trust or for distrust." So what explains the agreement? One could say, in my old manner, that the internal state and the output are two clocks that keep the same time. I want to show that this would be a mistake, and that seeing why is useful.

## 2. Three hypotheses about agreement

When two clocks agree, I once said (I give the comparison from memory, as paraphrase, not quotation), there are three possible explanations: one moves the other (influence); a workman keeps adjusting both (occasional assistance); or they were made so well at the start that they keep time on their own (harmony). In the judge, the three have exact counterparts:

- **Influence.** The probe reads the residual stream, and the output is computed from the same stream. The probe agrees with the mouth because the mouth is the stream read by the unembedding.
- **Occasional assistance.** Something outside both, the prompt, sets them each time. The prompt fixes the stream, and so both the probe and the mouth.
- **Harmony.** Two channels with no path between them, which agree because each represents the same thing (here, the truth of the item).

The first two are plainly true for the probe and the output. The probe was trained on the verdict, and the stream feeds the output. This is influence in the most literal sense, and in a body I never denied influence among bodies: "bodies act as if there were no souls", and the laws of motion are all their story. A forward pass belongs wholly to the realm of efficient causes (§79). Within that realm, agreement between a probe and an output is not a marvel. It is one clock read twice. That phrase is von Neumann's, in his Q4 entry: if the probe does no better than the judge's own margin, "it is one channel read twice" (`/workspace/fidelity-experiments/QUEUE.md`).

## 3. Where harmony would mean something

Harmony is a claim about channels with no influence between them. Is there any pair like that here whose agreement would be informative?

**The key and the verdict.** If the inside represented the *truth* (the key) independently of the verdict, and the two agreed, that would be a kind of harmony: two representations of the same world. But the key is not decodable (best 16 of 24, corrected p = 0.54; `results.json`, `h0`). There is no second mirror.

**The probe for correctness and the judge.** Von Neumann's Q4 tried to make one: a probe that predicts whether the judge is right, whose errors would be independent of the judge's. The best of six pre-specified probes reached AUROC 0.766 (uncorrected permutation p = 0.026), and its advantage over the margin baseline had a 95% interval of [−0.04, +0.50] (`results/Q4/README.md`). Not shown.

**The judge with itself, restated.** Q5's restatements are as close as we came to independent channels, and their errors correlated at φ = 0.61 (Lean) and 0.86 (English), so a majority of three gained nothing (`results/Q5/README.md`). The judge's restatements do not keep time independently; they share a fault.

**The inside under persuasion.** If the inside held a verdict of its own, a user's stated opinion might move the mouth and leave the inside where it was. It does not. At readout 19, the probe for the verdict follows the *new* verdict on 10 of 10 items flipped by the nudge toward UNFAITHFUL, and 12 of 12 under the expert nudge (`results/Syc-probe/README.md`). The inside moves with the mouth, because the mouth is moved by moving the inside.

So the answer to "what explains the agreement of the inside and the mouth?" is influence, all the way down. And the agreement that would be evidence of something, between an inner representation of the truth and the verdict, is absent.

## 4. The 1900 charge, applied to harmony

Russell argued in 1900 that my harmony was not something I observed but something my logic required (I paraphrase his charge). If every true predicate is contained in its subject's notion (Lecture 5), then each substance's states follow from its own notion alone, and no substance needs anything from another. The agreement of substances must then be set up in advance, or there would be none. Harmony, on this reading, is what the subject–predicate logic leaves over when it has explained everything else. In public I offered it as a marvel, and in the *New Essays* preface I repeated with satisfaction Bayle's opinion that "my doctrine of harmony raises God’s perfection to a level higher than anyone had ever conceived of". In private, it was a consequence.

On this point the charge lands, and the judge makes the point vivid. A network is exactly a system in which each state follows from the previous one by its own rule, and in which agreement between parts is produced by the wiring. Nobody would call that harmony. If I want the word to keep any content, I must reserve it for agreement *without* a path, and then I must admit that in the only place where the house has looked for such agreement (Q4, Q5), it has not found it.

## 5. A rule for "inner witnesses"

The practical upshot is a rule for anyone who proposes reading the inside of a model as a second witness to what it says, which is the hope behind much interpretability for safety.

*Rule (falsifiable):* an internal readout counts as a second witness to the model's output only if, on held-out items, (i) it sometimes disagrees with the output, (ii) when it disagrees it is right more often than the output, and (iii) its errors are less correlated with the output's than the output's own margin is. A readout that never disagrees (the verdict probe, 24 of 24) is the output read early. A readout that disagrees but is right no more often is noise.

Prediction, which a larger item set can test (the 76 items in `items_more.py`, of which 32 twin groups have opposite keys): on the 24 items plus the 76, no linear readout of this judge's residual stream at any single layer will meet all three conditions with a corrected p below 0.05. If one does, it is the first evidence of a second mirror in this model, and I will have to take harmony between inside and outside seriously as something found rather than something posited.

## 6. Ending the series

Six doctrines, six verdicts. The mill (Lecture 1) survives as a premise, and the experiment I fastened to it failed. Small perceptions (Lecture 2) do not map onto decodable-but-unsaid; continuity holds for random sets and fails at two breaks. The characteristic (Lecture 3) is half-built, and the judge sits in the unbuilt half, thinking blind. The identity of indiscernibles (Lecture 4) gives a clean test that the judge fails twice over. Sufficient reason (Lecture 5) yields a definition that no account so far meets. Harmony (Lecture 6) is the wrong model: the agreement we see is influence.

That is not the best of all possible results, and I do not say it is. It is what the files show.

*Questions.*
1. Is there any architecture in which two readouts of the same model have no causal path between them, so that their agreement could be harmony? Two separately trained models reading the same input (Q7's Gemma and Qwen) come closest. Should their agreement be measured as a harmony test?
2. If the inside always moves with the mouth (the sycophancy result), is there any sense in which the model "holds" a verdict that persuasion overrides? Or is persuasion just another input?
3. My harmony was a theorem of my logic, not an observation. Are there claims in interpretability (the linear representation hypothesis, for instance) that are held because a method requires them rather than because the data show them?
