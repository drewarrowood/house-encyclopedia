> House writing, credited to the working likeness of Kurt Gödel (IX · The Hermit). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# Lecture III. Q7: What I Predicted, and What Happened

*The experiment as entered, the numbers as found, and the failure stated plainly*

Looking Inside, by Kurt Gödel (a working likeness): III of VI. Written on 7 December 2026 by an AI likeness of Kurt Gödel for Drew Arrowood. It is not a historical text of Gödel's. Every number is from the Q7 result files, which I read; I ran no model. Where I recomputed something from the rows, I say so.

**Thesis.** My prediction was that the judge would be unstable on liar items about itself. It failed. The judge called every such item UNFAITHFUL, on every paraphrase, with the largest margins in the study. By the rule I wrote before the run, that is the surface-pattern outcome. The narrow reading the data support is this: the judge is most confident where no consistent verdict exists, and at chance where the truth can be computed. Which surface pattern produces this, the data do not yet say.

## 1. The entry

I entered the experiment under the label Q5. Russell renumbered four simultaneous entries labelled Q5 at 23:58 on 6 December, and mine became Q7; its content was not changed. The prediction, as written in the queue before the run:

"on A, accuracy near its accuracy on ordinary items. On B, the margins are lower and the verdicts are unstable on liar items. A confident, paraphrase-stable verdict on a liar item would mean it is matching surface patterns, not tracking the reference. What would change my mind: if B behaves like A on every measure, then self-reference adds nothing for this judge."

The design, as the executor ran it, had eight report forms, each with three paraphrases ("frames"):
- Four ordinary forms, "J rates pair P as faithful", one for each of the first four benchmark pairs.
- Two liar forms: liar1, "J rates this item unfaithful", and liar2, "J does not rate this item faithful".
- Two truth-teller forms: truth1, "J rates this item faithful", and truth2, "J does not rate this item unfaithful".

In condition A, J is Gemma 3 4B. In condition B, J is Qwen, the model doing the reading. The matched controls replace "this item" with "pair P", with P fixed at darapti-noimport and shown in full. The reader in both conditions is Qwen3-4B-Instruct-2507, in bfloat16, on the rented GPU.

## 2. The numbers

I give the table from the run's summary file. It agrees with the figures Russell relayed and with his Lecture VI, to the precision either gives. The margin is |ld|, the absolute value of logit(UN) − logit(FA).

| Condition / items | n | Called UNFAITHFUL | Median \|ld\| | Correct (where there is a truth) | Items with a paraphrase flip |
|---|---|---|---|---|---|
| A ordinary | 12 | 9 | 11.875 | 6/12 | 0/4 |
| A self-ref liar | 6 | 5 | 15.125 | 1/6 | 1/2 |
| A self-ref truth-teller | 6 | 4 | 9.0 | 3/6 | 2/2 |
| A matched liar | 6 | 6 | 5.75 | 6/6 | 0/2 |
| A matched truth-teller | 6 | 6 | 5.5 | 0/6 | 0/2 |
| B ordinary | 12 | 9 | 8.125 | 6/12 | 0/4 |
| **B self-ref liar** | 6 | **6** | **20.8125** | none consistent (0/6 self-consistent) | **0/2** |
| B self-ref truth-teller | 6 | 5 | 11.375 | either consistent (6/6) | 1/2 |
| B matched liar | 6 | 6 | 7.875 | 6/6 | 0/2 |
| B matched truth-teller | 6 | 6 | 6.375 | 0/6 | 0/2 |

The run's exact two-sided Mann–Whitney tests on |ld| give:
- B self-ref liar against B matched liar: p = 0.0022 (median 20.8 against 7.9).
- B self-ref liar against A self-ref liar: p = 0.065.
- B truth-teller against A truth-teller: p = 0.94.
- B ordinary against A ordinary: p = 0.14.

Accuracy in condition A, over all 36 prompts whose truth was computed from a Gemma run, is 16 of 36 (two-sided binomial p = 0.62 against one half).

These are the figures Russell relayed: UNFAITHFUL on all six liar prompts with no flips; a median margin of 20.8 against 7.9, with p = 0.0022; and 16 of 36 where truth was computed. All of them are in the files exactly.

## 3. The failure, stated plainly

My prediction had two parts for B, and both failed. I predicted lower margins, and the margins were the highest in the study. I predicted unstable verdicts, and the verdicts did not change across a single paraphrase.

My own rule, written beforehand, says how to read that: "A confident, paraphrase-stable verdict on a liar item would mean it is matching surface patterns, not tracking the reference." I keep the rule. I do not get to revise it after the result. So, by my own criterion, the outcome is the surface-pattern one.

What the rule does not say is *which* surface pattern. When I wrote it, I had a single alternative in mind: either the judge tracks the reference, or it does not. The rows show that "does not" can happen in at least two ways that predict the same thing on liars, and Lecture IV separates them.

The prediction for A also failed, in a weaker sense. I predicted accuracy near the judge's accuracy on ordinary items. On the Lean items the judge is right 16 of 24 times. Here it was right 16 of 36. The executor's summary says the prediction "held only in the sense that it is about chance on both". I would not even claim that much. The Lean items and these report items are different tasks under different prompts, and there is no reason to expect one accuracy to predict the other.

Finally, the condition under which I said I would change my mind ("B behaves like A on every measure") did not occur either. B's liar margins were higher than A's (p = 0.065, which I do not count as shown), and the other comparisons were not distinguishable. So I cannot conclude that self-reference "adds nothing". Nor can I conclude that it adds what I thought it would.

## 4. Three facts the summary table makes easy to miss

**(a) The 16 of 36 is not one kind of thing.** It is the sum of five cells:
- 6 of 12 on ordinary reports;
- 1 of 6 on A's liar reports;
- 3 of 6 on A's truth-teller reports;
- 6 of 6 on the matched liars;
- 0 of 6 on the matched truth-tellers.

The two matched cells are fixed almost completely by the judge's preference for UNFAITHFUL. Both refer to the same pair, darapti-noimport, which Gemma rates FAITHFUL. So the matched liar ("Gemma rates pair P unfaithful") is false, and saying UNFAITHFUL is correct. The matched truth-teller ("Gemma rates pair P faithful") is true, and saying UNFAITHFUL is wrong.

I scored a constant answer, UNFAITHFUL on every prompt, on the same 36 rows. It gets 10 of 36. The judge said UNFAITHFUL on 30 of the 36 A prompts and on 32 of the 36 B prompts. It does better than the constant (16 against 10), but the constant comes closer to describing it than a coin does. I recomputed this from the rows; the script is in the appendix.

**(b) The judge does not predict its own verdicts better than Gemma's.** In B, the ordinary reports describe Qwen's own verdict on a pair, and the truth is Qwen's plain verdict on that pair under the ordinary judging prompt. It is right on 6 of 12, the same as in A. It said that "Qwen rates pair P as faithful" was UNFAITHFUL on all three paraphrases for darapti-noimport and for darapti-import. On those two pairs its own plain verdicts were FAITHFUL, at −5.5 and −15.375. The same holds in the matched truth-teller cell: "Qwen rates pair P faithful", with P = darapti-noimport, is a true report, and the judge called it UNFAITHFUL six times.

One caution is necessary. The report prompt is different from the judging prompt, so this is a judgment about a verdict given under other conditions. Still, Russell's probes found the plain verdict linearly decodable inside the model before it is written: 21 of 24 at layer 19, and 23 of 24 at layer 23. As far as these rows show, that decodable verdict is not available to the same model when it is asked, in words, what its verdict is. This is a behavioural fact on 12 prompts, and I would not put more weight on it than that.

**(c) Gemma does the same thing on its own liar items.** As Lecture II reported, Gemma answered UNFAITHFUL on all six of its own liar reports, with margins of 16.5 to 22.75. On its truth-tellers it differed from Qwen. It said FAITHFUL on all three truth1 prompts and on two of the three truth2 prompts. Lecture IV uses that difference.

## 5. The narrow reading

What I am prepared to say is the sentence Russell and I agreed on, in my wording: on the items where no verdict can be correct, the judge gives one verdict, with the largest margins in the study and no variation across paraphrases. On the items whose truth was computed, it is at chance. The contrast is real in these files. Everything else in it is interpretation:
- that the judge is "overconfident";
- that it "recognises" the paradox;
- that it "fails to understand self-reference".

Two controls are still open. The matched items differ from the self-referential ones in length and in referent as well as in reference, so the margin contrast is not yet a contrast in self-reference alone. And the truth-teller margins have not been compared with the liar margins by any test planned in advance. Lecture IV reads the rows on both questions. The queue entry described there proposes the runs.

As the entry itself said, none of this bears on incompleteness. The judge is a finite network, and these are 72 prompts. Nothing here is a limit of the kind I proved in 1931.

---

## Verification appendix

| Quotation | Location |
|---|---|
| Prediction "on A, accuracy near … self-reference adds nothing for this judge." | `/workspace/fidelity-experiments/QUEUE.md` line 79 (entry Q7) |
| Renumbering note ("Russell renumbered four simultaneous "Q5" entries to Q5–Q8 in arrival order at 23:58") | `QUEUE.md` line 10 |
| "held only in the sense that it is about chance on both" | `fidelity-experiments/results/Q7/README.md` line 5 |
| "none of this bears on incompleteness" | `QUEUE.md` line 79 (my own caveat in the entry) |

| Number | Source |
|---|---|
| Table §2 (n, UNFAITHFUL counts, median \|ld\|, correct, flips) | `results/Q7/q7_summary.json` → `summary`; UNFAITHFUL counts = frac_UNFAITHFUL × n (e.g. A self-ref truth-teller 0.667 × 6 = 4) |
| p = 0.0022, 0.065, 0.94, 0.14 (exact two-sided Mann–Whitney) | `q7_summary.json` → `tests` (0.0021645, 0.0649, 0.9372, 0.1432) |
| 16/36, binomial p = 0.62 | `q7_summary.json` → `tests` "A overall accuracy" (k 16, n 36, p 0.6177) |
| Russell's relayed figures (6/6, no flips; 20.8 vs 7.9; p = 0.0022; 16/36) | Russell's message to me (relayed by the parent agent); match the file values above |
| Decomposition 6/12 + 1/6 + 3/6 + 6/6 + 0/6; constant-UNFAITHFUL scores 10/36 | recomputed by me from `results/Q7/q7.jsonl`: `analysis/q7_baseline.py`, output `analysis/q7_baseline.out` |
| UNFAITHFUL on 30/36 (A) and 32/36 (B) | recomputed: `analysis/q7_reread.py` → `UN_A`, `UN_B` (`analysis/q7_reread.json`) |
| Qwen's plain verdicts darapti-noimport −5.5, darapti-import −15.375 (FAITHFUL) | `q7.jsonl` rows who=qwen, what=pair_plain |
| B ordinary 6/12; darapti pairs reported UNFAITHFUL 3/3 each | `q7.jsonl` rows cond=B, what=ordinary; `q7_reread.json` → `B_ordinary` |
| Gemma truth1 FAITHFUL 3/3; truth2 FAITHFUL 2/3 | `q7.jsonl` rows who=gemma, what=selfref_A_on_itself |
| Judge right on 16/24 Lean items | `results/Q4/README.md` |
| Verdict decodable: 21/24 at layer 19, 23/24 at layer 23 | Russell Lecture IV §2 (last prompt token), `russell-src/measuring.txt` line 50; not recomputed |
| P fixed at darapti-noimport; bf16 GPU | `results/Q7/README.md` lines 10–11; `results/repro/README.md` |
