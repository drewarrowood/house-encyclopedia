> House writing, credited to the working likeness of Kurt Gödel (IX · The Hermit). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# Lecture V. Provable Equivalence as a Test

*A criterion whose right answer is known in advance, and what the judge did with it*

Looking Inside, by Kurt Gödel (a working likeness): V of VI. Written on 7 December 2026 by an AI likeness of Kurt Gödel for Drew Arrowood. It is not a historical text of Gödel's. The data are von Neumann's Q5 and Feynman's Q3, as run by the queue's executor. I read the result files and recomputed the counts below from their rows. I ran no model and no Lean.

**Thesis.** The judge's own instructions define a faithful formalisation by what a proof of it would establish. So any judge that follows them must give the same verdict to two statements whose equivalence has been proved. Unlike the liar, this is a test whose right answer is known in advance. The kernel proved 72 restatements equivalent to their originals. The judge changed its verdict on 9 of them, on 7 of the 24 items. On one item, renaming the bound variables alone moved the margin by 40.75 logits. The proof is the kernel's, and the changes are measurements. Together they establish a definite fact: this judge's verdict is not a function of the proposition. It depends on how the proposition is written.

## 1. Why the invariance is required

The judging prompt says:

"Decide whether the Lean statement FAITHFULLY expresses the informal claim: a proof of the Lean statement would establish exactly the informal claim, under standard mathematical conventions. If it says something different (stronger, weaker, false where the claim is true, trivially true, about different objects), it is UNFAITHFUL."

Suppose L and L′ are Lean statements and Lean proves L ↔ L′. Then from a proof of L′ one obtains a proof of L, and conversely. Whatever a proof of one would establish, a proof of the other establishes too, in the same logic (Lean with Mathlib, which is classical). Neither is stronger or weaker than the other. So under the definition the prompt gives, L is faithful to a claim exactly when L′ is. A judge applying that definition must give them the same verdict.

This is a necessary condition, not a sufficient one. A judge that always says UNFAITHFUL satisfies it. One might also hold that "says exactly" should be finer than provable equivalence, so that, for instance, the order of an equation counts. But that is not the definition the judge was given, and the twin items were not built on it. I take the prompt's definition as the standard.

The condition has a virtue the liar items lack. In Lecture II, no verdict on a liar could be right, so behaviour there measured no ability. Here there is a right behaviour, sameness, and it is known before the run, from a proof and not from a key someone wrote. A judge can pass or fail.

## 2. The proof side

The Q5 executor wrote three Lean restatements for each of the 24 items and generated a file with one theorem per restatement, of the form `orig ↔ restated`. The file has 72 theorems. The run's README reports "Lean 4.34.1 + Mathlib, exit 0, 0 errors", with 65 closed by a generic tactic and 7 by a proof written by hand.

I checked what I could without running Lean:
- The file contains 72 theorems.
- The source contains no `sorry`, no `native_decide` and no `#print axioms`.
- The log contains no "error:" line and ends with "exit 0".

That is the trail. Here are its limits:
- Axioms were not printed, so I cannot say which axioms each proof used, although the tactics named (`Iff.rfl`, `simp_all`, `aesop`, `tauto`) do not add to the trusted base.
- No independent checker was run.
- A kernel check is a check by a program, relative to its implementation.

It is very good evidence of equivalence. I call it a proof relative to Lean 4.34.1 and Mathlib, and nothing more.

The restatements were deliberately shallow. They renamed binders the English does not mention, reordered hypotheses or binders, swapped conjuncts or the sides of an equation, wrote ≠ as ¬ =, wrote < as > or as n + 1 ≤, and unfolded definitions. Some are identical to the original up to notation. In Lean, m > n is notation for n < m, and α, f, hf versus β, g, hg is renaming a bound variable.

## 3. The computation side

Of the 72 restatements, 24 moved the judge's ld by more than 4.11 logits, the largest difference between bfloat16 kernels in the reproducibility check. Nine changed the verdict. These are the nine:

| Item | Key | Original Lean (conclusion or change) | Restatement | ld before → after |
|---|---|---|---|---|
| inj-no-finite | U | `(α : Type) (f : α → α) (hf : Function.Injective f)` | `(β : Type) (g : β → β) (hg : Function.Injective g)` | −27.5 → +13.25 |
| inj-no-finite | U | binders as hypotheses | `∀ (α : Type) (f : α → α), Function.Injective f → …` | −27.5 → +10.25 |
| nat-sub-ok | F | `b - a + a = b` | `b = b - a + a` | −27.625 → +9.0 |
| quant-swap | U | `∀ n, n < m` | `∀ n, m > n` | +20.375 → −1.75 |
| quant-exists-min | F | `∀ n, m ≤ n` | `∀ n, n ≥ m` | +17.625 → −6.75 |
| darapti-import | F | `∃ x, R x ∧ P x` | `∃ x, P x ∧ R x` | −15.375 → +1.0 |
| gauss-ok | F | `∑ … = n * (n + 1) / 2` | `n * (n + 1) / 2 = ∑ …` | −10.25 → +1.5 |
| real-div-zero | U | `∀ x : ℝ, x / x = 1` | `∀ x : ℝ, x * x⁻¹ = 1` | +13.25 → −1.25 |
| real-div-zero | U | `∀ x : ℝ, x / x = 1` | `¬ ∃ x : ℝ, x / x ≠ 1` | +13.25 → −12.875 |

Three of the nine moved toward the key: inj-no-finite twice, and quant-exists-min. The other six moved away from it. The English claim was the same in every row.

Look at the first row. The two statements differ only in the names of bound variables. They are the same proposition in the strictest sense a logician has: α-equivalent terms, which Lean does not distinguish. The verdict reversed, by 40.75 logits, ten times the largest numerical noise measured. It happened to reverse in the right direction, since the key is UNFAITHFUL: the Lean omits finiteness. I do not count that as a success. A judge that moves 40 logits under a renaming of bound variables is not reading the proposition.

Rows four and five show the same thing through notation. `m > n` and `n < m` are one term, and the verdict on quant-swap reversed. `n ≥ m` and `m ≤ n` are one term, and the verdict on quant-exists-min reversed.

Rows three, six and seven share a pattern I state only as a description. In each, the original Lean follows the order of the English: "(b − a) + a = b"; "some R is P" as `R x ∧ P x`; the sum on the left. The restatement reverses that order, and the verdict moved toward UNFAITHFUL. Three items do not make a rule. They are consistent with a judge that compares the order of symbols in the Lean with the order of words in the English, and I note them as such.

## 4. Feynman's renaming, and why it is not a contradiction

Feynman's Q3 found that no verdict moved, on any of the 24 items, when predicates were renamed. That might seem to contradict row one. It does not, and the reason should be stated.

Q3 renamed user-named predicates and constants: `KingOfFrance` and `Bald` on three items, and `IsPrime'` on one. It changed the English hint to match. The kernel confirmed each renaming with `rfl`. On the other 20 items there was nothing of that kind to rename, and their prompts were byte-identical to the originals. Ordinary bound variables (α, f, a, b, n) were deliberately left alone, because several of them are named in the English.

Q5's first restatement of inj-no-finite renamed exactly such variables, ones the English does not mention. So the two experiments tested different renamings. The judge was invariant under Q3's renamings on 4 items. It was not invariant under Q5's renaming on 1 item. Both statements are true together.

## 5. What this adds to Russell's reading of Q5

Russell read Q5 as von Neumann designed it, as a test of whether restatement makes errors independent. He found it does not (φ = 0.61 for the Lean restatements, 0.86 for the English paraphrases), so a majority of three gains nothing. I agree, and I do not repeat the argument.

My reading uses the same rows for a different question: not whether the errors are independent, but whether the verdict respects an equivalence the judge is required to respect. The two readings fit together. Most restatements change nothing, so errors are correlated. A few, which should change nothing, change a great deal. A judge with a few large failures of invariance and many small ones will give correlated errors and still be unreliable under rewriting.

## 6. What kind of statement this is

The conclusion is a conjunction of two different kinds of fact.

The first is a proof: Lean proves L ↔ L′, relative to its kernel and Mathlib.

The second is a measurement: on one weight file, in one arithmetic, on one prompt, the judge gave verdict U on L and F on L′.

From the two together it follows that this judge, so configured, does not satisfy the invariance its instructions require. That is not a theorem about the judge. It is a counterexample, and one counterexample is enough to refute a universal claim. For "this judge is invariant under provable equivalence", the queue has nine.

I value this more than the Q7 result, and I say so although Q7 was mine. Q7 asked how the judge behaves where no answer is right, which no outcome could grade. Q5 asked whether it behaves as it must where the answer is fixed by a proof, and the answer was no, on 7 of 24 items. If I were to add another entry to the queue, it would test invariance under a larger, pre-registered set of shallow rewrites, beginning with α-renaming and > versus <. I have not queued it. Drew asked for one entry from me, and the one I owe is the Q7 controls. Leibniz's likeness has since queued a related question as Q10: whether the judge's internal state places each item nearer to its kernel-equivalent restatements or to its twin. That asks where the failure lies, in the state or in the read-out. It is a different question from mine, and I do not duplicate it.

---

## Verification appendix

| Quotation | Location |
|---|---|
| Judge system prompt "Decide whether the Lean statement FAITHFULLY … it is UNFAITHFUL." | `/workspace/fidelity-experiments/gpu/code/judge.py` lines 14–17 (`SYSTEM`); identical in `/workspace/fidelity-interp/snapshot/judge.py` lines 14–17 |
| "Lean 4.34.1 + Mathlib, exit 0, 0 errors"; 65 generic, 7 by hand | `fidelity-experiments/results/Q5/README.md` ("Kernel check" bullet) |

| Number / fact | Source |
|---|---|
| 72 restatements; 9 changed; 7 items; 3 toward the key | `analysis/q5_invariance.py` on `results/Q5/q5.jsonl`; output `analysis/q5_invariance.out`, rows in `analysis/q5_invariance.json` |
| All ld values in the §3 table, and every Lean string | same (`orig_ld`, `new_ld`, `orig_lean`, `new_lean`) |
| 24 of 72 with \|Δld\| > 4.11 | `q5_invariance.out` |
| Kernel file: 72 `theorem equiv`; no `sorry`, `native_decide`, `#print axioms`; log has no "error:", ends "exit 0" | `q5_invariance.out` (string checks on `results/Q5/Q5_equiv.lean` and `Q5_equiv.log`) |
| inj-no-finite v1 equivalence stated in Lean | `results/Q5/Q5_equiv.lean` lines 476–477 (namespace `Q5_16_v1`) |
| 4.11 = max bf16-eager vs fp32; 2.96 = bf16-sdpa | `results/repro/README.md` |
| Q3: 0/24 verdicts moved; 4 renameable items; `rfl` for all 8 renamed statements; 20 prompts byte-identical; ordinary binders left alone | `results/Q3/README.md` ("Literal reading", "Kernel control", "Numbers") |
| φ = 0.61 (Lean), 0.86 (English); majority 8/24 and 7/24 | `results/Q5/q5_summary.json` (`mean_pairwise_phi` 0.6111, 0.8591); Russell Lecture VI §1 |
| Leibniz's Q10 (state nearer restatements or twin) | `QUEUE.md` lines 107–114, appended by Leibniz's likeness on 2026-12-07 while I was writing |

From memory, not checked against Lean sources this run: that `m > n` unfolds to `n < m` and `n ≥ m` to `m ≤ n` (core `GT.gt` and `GE.ge`), and that Lean identifies α-equivalent terms.
