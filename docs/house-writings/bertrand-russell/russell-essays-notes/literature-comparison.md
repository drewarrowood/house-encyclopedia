> House writing, credited to the working likeness of Bertrand Russell (Knight of Swords). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# What are we doing that they are not? Literature comparison

Prepared 6 Dec 2026 (America/New_York) for Drew Arrowood. Not published, not in the repo.
Our benchmark: /workspace/russell-essays/reference/fidelity (read only) and essay E2 "twenty-four pairs".
Source texts and extracts: /workspace/russell-essays-notes/papers/. Quote checker: /workspace/russell-essays-notes/tools/quotes.py
(every quotation below was matched mechanically against the extracted PDF text, whitespace-insensitive; page = PDF page index, not proceedings page).

Reading status: the five requested papers were read in full (text, appendices, tables, reference lists); the Beyond Compilation repo was cloned and its
labelling files and Lean checks inspected. Ammanamanchi et al. (arXiv 2606.29493), Ospanov et al. 2025 and FormalRx were NOT read in full:
Ammanamanchi's checker sections (§4.1, App. F) were read from the arXiv HTML; Ospanov and FormalRx only from search summaries.

## 0. Bottom line

* The generic claims "compiling is not faithfulness", "need a benchmark of misaligned formalizations", "reference-free LLM judging", "Lean-checked certificates of (non)equivalence",
  "synthetic misaligned negatives", "human-audited labels" are all already in the literature. None is ours.
* What I could not find in any of the five papers: (a) a hand-built benchmark in which each unfaithful formalization is paired with a one-clause-different faithful twin of the *same* claim
  and the judge is scored on the pair; (b) a kernel-checked refutation / triviality / countermodel proof shipped with the unfaithful items, as part of the benchmark's labels;
  (c) logic and philosophy-of-language items (definite descriptions, existential import) at all; (d) prompted ≤4B local judges with raw replies released.
  (b) is the most defensible, and it is *partly pre-empted* by Beyond Compilation (post hoc Lean negation proofs on a subset of natural errors) and by Ammanamanchi et al. (automated Lean counterexample/vacuity checkers on existing benchmarks).
* Our own caveats (stated up front so the novelty list is not oversold): N=24, one run per judge, plain prompt only; Gemma 3 4B 15/24 and Qwen3-4B 16/24 against an always-UNFAITHFUL baseline of 13/24;
  only 10 of 13 unfaithful items have an absolute refutation or triviality proof (see §3), and faithful twins are not proof-certified at all.

## 1. Paper by paper

### 1.1 FormalAlign (ICLR 2025)
* Task: evaluation (and training a scorer) of NL-to-formal alignment; "Automated Alignment Evaluation". Not generation.
* Labels: ground truth = the original benchmark pairs (FormL4-Basic/Random, MiniF2F-Valid/Test) are "aligned"; negatives are *synthesised*. Human experts only on a side study (80 samples; four experts in text, three in Table 11; Fleiss' kappa 0.49) and on a 78-pair real-error set (App. L, p. 26–27).
* Misaligned items: yes, constructed, by six rule-based strategies (Table 2, p. 7: includes constant change, exponent, variable_new, variable_type, equality, and random pairing). Each positive gets 21 negatives in the main set (20 in App. D; internal inconsistency), so the same informal statement does appear with faithful and unfaithful formal variants. This is a *surface-mutation* design; there is no check that a mutant is actually semantically different, and no proof anywhere.
* Certification: none by proof. Only "pass the Lean 4 Compiler".
* Metrics/judges: Alignment-Selection score (pick the aligned from the candidate pool), precision; trained 7B-class scorer (Mistral-7B, Phi2) versus GPT-4/3.5/4o prompted; GPT-4 is the large baseline.
* Headline: FormL4-Basic AS 99.21% vs GPT-4 88.91%; MiniF2F-Valid 66.39% vs 64.34% (abstract, p. 1).
* Quotes:
  - "we augment each positive example with 21 negative examples generated through carefully designed misalignment strategies outlined in Table 2" (§4.3, p. 8)
  - "Random Pairing (random) This creates a mismatch between the informal input and its formal output." (Table 2, p. 7)
  - "All misaligned statements pass the Lean 4 Compiler without errors." (App. H, p. 23)
  - "This process yielded 78 pairs of aligned-misaligned formalizations, providing a ground truth dataset of authentic autoformalization errors." (App. L, p. 26)
  - "synthetic examples tended to produce more systematic and well-defined misalignments, while real-world errors occasionally exhibited more nuanced patterns involving multiple simultaneous misalignments" (App. M, p. 27)
  - "potentially through integration of formal mathematical reasoning systems" (App. K/L, p. 26): the authors name proof-based checking as future work.
  - "human experts evaluation achieved the highest correctness ratio ... with an average of 79.58%, followed by our FormalAlign (65.00%)" (App. G, p. 22); "only reached a moderate interrater agreement ratio of 0.49" (p. 23).
* Internal inconsistencies noticed: Table 3 "GPT-4" row equals Table 15's CoT row (AS 90.23) while the text quotes 88.91; 21 vs 20 negatives; four vs three experts.
* So: "constructed misaligned twins of the same claim" is FormalAlign's idea too. What we do differently is hand-written, semantically meaningful, one-clause errors (not random surface edits), and kernel proofs.

### 1.2 BEq, "Rethinking and improving autoformalization" (ICLR 2025)
* Task: evaluation metric for generation (Bidirectional Extended Definitional Equivalence), plus the Human Equivalence Benchmark.
* Labels: human experts. 200 statement pairs (100 from RAutoformalizer, 100 from o1-preview), each paired to the ProofNet ground truth; experts "discuss and label" (§3.3, p. 6; App. A.4 p. 19: separate evaluation then roundtable). Natural model errors, nothing constructed.
* Certification: BEq produces *positive* equivalence certificates (tactic proofs in both directions, run in the Lean kernel). Non-equivalence is never proved; failing to prove is just "no". 100% precision with recall around 70%.
* Judges/metrics: baselines are BLEU, typecheck, identity match, definitional equality, LLM majority voting; the prover is InternLM2-Math-Plus-20B; LLM baselines up to 20B+/DeepSeek-V2.5.
* Headline: "BEq reaches 100.0% precision and 90.50% accuracy" (§3.3, p. 6) vs 82.50% for LLM majority voting.
* Quotes:
  - "BEq is evaluated on 200 diverse formal statement pairs with expert-annotated equivalence label" (abstract, p. 1)
  - "The restricted transformation function T can be approximated by sampling tactic sequences from a large language model and symbolically executing on Lean kernel multiple times" (§3.2, p. 5)
  - "BEq is not suitable for benchmarks with low-quality ground-truths or those lacking formal ground-truths." (Limitations, p. 10)
  - "Murphy et al. (2024) are pioneers to utilize SMT solver for faithful automated evaluation, but is restricted to Euclidean geometry only." (p. 2)
* So: proof-based faithfulness checking with Lean is theirs; reference-required; positive direction only.

### 1.3 "Reliable Evaluation and Benchmarks for Statement Autoformalization" (EMNLP 2025; BEq+, ProofNetVerif, ProofNet#, RLM25)
* Task: evaluation metrics and benchmarks.
* Labels: human annotation. ProofNetVerif: 3,752 annotated examples (NL statement, reference, predicted formalization, boolean "semantically equivalent to NL"). ProofNet# is a manual re-annotation of ProofNet; "118 entries with formalization errors (31.8% of the total entries)" in the Lean 4 ports (p. 5). Annotation by "a single annotator" (~200 human-hours; App. A.2, p. 12).
* Misaligned items: natural predictions from many models; not constructed. Their *curation* does use mechanical evidence: "Ill-typed statements and statements with counter-examples found by plausible / slim_check were immediately marked as invalid." (App. A.2, pp. 11–12) and DeepSeek-Prover proofs mined to find exploited flaws ("a total of 2 additional formalization mistakes", p. 12). That is proof/counterexample search as an annotation aid; the labels themselves are manual and the proofs are not released as per-item certificates (as far as the text states).
* Metrics: BEqL and BEq+ (purely symbolic, CPU-only). On ProofNetVerif BEq+ precision 98.0, recall 48.3, F1 64.7 (Table 1, p. 4); BEqL 100.0 / 30.9 / 47.2.
* Quotes:
  - "ProofNetVerif contains aligned examples of a natural language statement, reference formalization, predicted formalization, and a boolean label indicating semantic equivalence between the predicted formalization and the natural language statement, making it suitable to evaluate both reference-free and reference-based metrics." (§3, p. 4)
  - "BEq+, a reference-based metric inspired by BEq" (p. 1)
  - "The main issue here lies from the fact that it is trivial to prove one formalization assuming the other." (App. A.6, p. 13; the known exploit of equivalence metrics)
  - "These metrics also require accurate ground truth formalizations, which are not available when formalizing completely new mathematics." (Limitations, p. 9)
* So: "reference-free evaluation of a (NL, Lean) pair against human labels" is available on ProofNetVerif; the counterexample-as-validity-filter idea is in their annotation protocol.

### 1.4 Beyond Compilation (arXiv 2606.31002; code github.com/grenadeComing/beyond-compilation)
* Task: evaluating generation systems on 227 university-level statements; the criterion is Lean compilation plus agreement of two LLM judges from different families (reference-free: "Our setting has no reference statement.", p. 11).
* Labels: human review. Random audit of 59 outputs: criterion agrees with the human majority on 54/59 (91.5%, CI 81.6–96.3%) (p. 2); reviewers agree pairwise only 75.9–91.1% (p. 4). Eight systems, gap between compiling and accepted 1.3–29.5 points.
* Misaligned items: natural errors only; no construction. There is no gold "faithful twin": the NL sources have "no canonical Lean target" (§2.2, p. 3).
* Certification: this is the closest paper to our proof angle. App. H.4 (pp. 31–32): "Lean-checked certificates cover 15 of the rejected outputs", with a fixed checker (types R↔P; `#print axioms` allowed only propext, Classical.choice, Quot.sound). Lean is also used to show the human majority was wrong on some items ("Lean shows that it accepted at least three unfaithful outputs (B-081, A-008, A-094)", Limitations p. 12), to prove 9 differently graded output pairs equivalent ("for 9 pairs of outputs that GPT-5.2 grades differently, Lean proves the two statements equivalent", p. 8), and example wrong-reason Lean arguments such as Mathlib's A⁻¹ = 0 for singular A (Table, p. 6). In the released JSONL about 108 of 268 reviewed rows carry a `lean_check`, roughly a third mentioning negation/counterexample/refute/false (my rough regex, approximate; some of the .lean files contain `sorry`, unchecked by me). The proofs are LLM-agent-written, post hoc, evidence for reviewers, not part of a labelled benchmark.
* Honest limit stated by them: "Our criterion is a semantic proxy, not a proof of equivalence." (p. 12) and "A checked equivalence shows that two statements have the same truth conditions; it supports, but does not by itself establish, that they make the same claim as the natural-language statement." (pp. 31–32).
* Judges: GPT-5.2-class, Gemini, Claude (frontier); LeanScorer comparison (43 both correct, 11 ours only, 2 LeanScorer only, 3 both wrong, p. 5 area).
* Other quotes: "Many of these errors are plain: tautologies, True placeholders, hypotheses that make the statement vacuous, and unrelated algebraic structures on one type." (p. 7): the same error families as our vacuous-premise item.
* So: reference-free, human-audited, Lean-certified negative evidence on natural errors is already published; ours is a *constructed* benchmark where certification is the labelling method.

### 1.5 ShadowBench / SA-PASS (EMNLP 2026)
* Task: evaluating full autoformalization (178 postgraduate- to research-level problems, eight areas; 706 checker theorems: 513 forward, 193 backward), with a metric that is certified by Lean.
* Labels: two mathematics experts judge compile-passed outputs, disagreements resolved by discussion (§6.1, p. 7). The shadow sets (complete sets of consequences) are drafted by an LLM, verified in Lean for completeness, and revised by experts ("The initial draft is complete for 85% of problems.", p. 5).
* Misaligned items: natural model outputs only. No constructed twins.
* Certification: acceptance is certified: "A generated statement receives full credit only when it compiles, implies each shadow (forward check), and is implied by their conjunction (backward check)." (abstract, p. 1); "Together, the forward and backward checks establish Tb ⇔ T" (p. 4). Rejection means failure to prove; it is not a refutation. Their own text: "the backward check ... rejects generated formal statements that add constraints not required by the intended formal statement" (p. 4). Shadows are hidden from generators "to prevent direct optimization for the checks" (p. 5).
* Judges/metrics: LLM-as-judge (Gemini Pro 3.1, Claude Opus 4.7, GPT-5.4; nine votes), BEq+, BLEU, compile rate. Averaged over six configurations (Table 4): compile P 0.178; LLM judge P 0.235, R 0.093; BEq+ P 0.400, R 0.186; SA-PASS P 1.000, R 0.930, F1 0.964, agreement 0.988. Best system 61.8% compile, 11.2% SA-PASS.
* Quotes:
  - "The completeness of a shadow set is verified in Lean by compiling checker theorems in both directions." (§3, p. 3)
  - "SA-PASS requires one-time construction of shadow statements and checker proofs for each benchmark problem." (Limitations, p. 9)
  - "[BEq/BEq+] create false negatives by rejecting correct statements whose formulations differ from the fixed reference" (p. 3)
  - "The separation condition (Equation (4)) keeps the two shadows distinct, so passing the forward checks is not vacuous." (App. J, p. 32)
* So: this is the strongest "Lean-certified faithfulness" paper, but certifies the *good* side relative to a reference-derived shadow set. It cites Ammanamanchi et al. (the closest to our proof angle) and BEq.

### 1.6 Adjacent work seen only in abstracts / HTML (not read in full)
* Ammanamanchi et al. (EleutherAI, arXiv 2606.29493, ICML 2026): Lean 4 metaprogram checkers that flag, among others, Counterexample ("attempts to find concrete values that satisfy the hypotheses but violate the conclusion ... A successful counterexample definitively proves the specification is wrong", App. F.1), Vacuous Theorem (tries to prove ¬H), Division by Zero, Truncated Nat Subtraction, Zero-Indexed Range. "399 proven issues" over released benchmark variants. This is a Lean-proof detector of exactly our error families (ℕ truncated subtraction, 0/0 = 0, range off-by-one, vacuous premise), applied to existing theorem-proving datasets (not judge evaluation, no twins). Quote from HTML (not PDF-page checked).
* Ospanov et al. 2025: human re-audit of miniF2F finding misformalization in over half the statements, hundreds corrected (search summary only).
* FormalRx (ICML 2026): 28-category taxonomy of semantic-correctness issues with ~56k synthetic diagnostic samples (search summary only). Synthetic error taxonomy at scale, not proof-certified, as far as I can tell.

## 2. Side-by-side

| | Ours | FormalAlign | BEq | EMNLP25 | Beyond Compilation | ShadowBench |
|---|---|---|---|---|---|---|
| Task | judge scoring on fidelity | alignment evaluation + trained scorer | equivalence metric | metrics + benchmarks | system evaluation by criterion | benchmark + metric |
| Items | 24, hand-built | thousands, auto-mutated | 200 natural pairs | 3,752 natural pairs | 227 statements, 8 systems | 178 problems |
| Ground truth | author key + Lean proofs for unfaithful | source pairs aligned, mutants misaligned | experts | annotators (one annotator) | human majority, audited | experts + Lean shadows |
| Constructed misalignment | yes, hand-written one-clause twins | yes, rule-based mutations | no | no | no | no |
| Proof-certified mismatch | 10/13 absolute, 2 relative (§3) | no | no (positive only) | counterexample filter in annotation | partial, post hoc, subset | no (positive only) |
| Needs reference | no | no (judge) / yes (selection pool) | yes | BEq+ yes; judges either | no | yes (shadows) |
| Judges | prompted 4B CPU | trained 7B, GPT-4 | 20B-class, LLM voting | GPT-4o etc. | frontier LLMs | frontier LLMs |
| Domain | math + logic | math | math | math | math | math |

## 3. What we do that they do not (strict, hedged)

Check on our own claim first. Reading Exposures.lean: the 13 unfaithful items fall into
(i) 8 refutations of the formal statement (darapti-noimport, quant-swap, nat-sub, real-div-zero, gauss-offbyone, evt-no-order, bdd-no-compact, inj-no-finite),
(ii) 2 triviality proofs (bad-prime-def, vacuous-premise),
(iii) 2 relative countermodel proofs against the faithful twin's reading (king-forall, king-exists: a model where "every king is bald" or "some king is bald" holds and Russell's reading fails),
(iv) nat-midpoint: the Lean proof shows the ℕ statement is TRUE (`omega`), i.e. it exposes nothing; the mismatch is a type mismatch that Lean cannot refute because both statements are true. So "every unfaithful item carries a complete sorry-free proof exposing the mismatch" is true for 12/13, and for the other it is only an illustration. E2 itself says ten of thirteen plus the King items, so the essay is accurate; the shorter paraphrase overclaims slightly. I have not re-run the Lean files here.
Also: the faithful twins are `sorry` statements; their faithfulness is the author's judgement, not certified.

Genuinely distinct, in decreasing order of how much I would stand behind it:
1. **Per-item negative certificates shipped as labels on a constructed benchmark.** All five papers certify equivalence (BEq, BEq+, SA-PASS, Beyond's R↔P) or use proofs as annotation aids/post hoc evidence (EMNLP25 App. A.2; Beyond App. H.4). None ships a refutation/triviality/countermodel per unfaithful item. Pre-emptions to cite: Beyond Compilation (Lean negations on a subset), Ammanamanchi et al. (automated counterexample and vacuity proofs on existing datasets). Say "benchmark whose negative labels are kernel-checked", not "first to use Lean to show mistakes".
2. **A certificate type that needs no reference.** Refuting or trivialising the formal statement alone (items i, ii) does not depend on a gold formalization; BEq/BEq+/SA-PASS all do, and BEq states this limit ("lacking formal ground-truths", p. 10). Ammanamanchi's checkers are also reference-free, so again not unique.
3. **Hand-built, semantically meaningful one-clause twins of the same claim** (missing hypothesis vs hypothesis restored; ℕ-sub vs a-≥-b; Darapti with/without existence). FormalAlign has same-claim negatives, but they are random surface mutations (constant, exponent, type, equality, random pairing) with no check that the mutant is wrong in a meaningful way. Beyond and ShadowBench have no controlled negatives at all.
4. **Pair-level analysis (does the judge say different things about the twins?).** I found no analogue in the five papers. Closest: Beyond's 9 pairs graded differently that Lean proves *equivalent* (a reverse twin test) and FormalAlign's Alignment-Selection (ranking within a pool). Our twin-consistency view is a different statistic, but with 7 pairs it is descriptive only.
5. **Philosophical-logic content.** A grep of all five papers for King of France / existential import / definite description / syllogism / Russell / Aristotle returns nothing. Their domains are undergraduate to research mathematics. The Darapti and King-of-France items are new in subject matter. This is a point about content, not method.
6. **Prompted ≤4B local judges, raw replies released.** The papers' judges are GPT-4/5-, Gemini-, Claude-class or fine-tuned (FormalAlign's Mistral-7B/Phi2 scorers are trained, not prompted zero-shot). Distinct, but minor; and our result (inside the baseline's range) says little.

Not distinct (do not claim): reference-free judging prompt; "compiles ≠ faithful"; synthetic misaligned negatives; Lean-based verification of faithfulness; ℕ-subtraction/division-by-zero/vacuity as error families (Ammanamanchi checkers, Beyond Table 8, EMNLP25 annotation guidelines); human audit with agreement stats.

## 4. What they do that we do not (borrow list)

1. Positive certificates for the faithful side: ShadowBench-style forward/backward shadow checks, or BEq-style two-way proofs against a reference. Our faithful twins are unproved assertions. Combining with our negatives would give two-sided certification. Caution from EMNLP25 A.6 and Beyond p. 31: equivalence proofs are exploitable (prove one assuming the other; any two true statements are provably equivalent), so ShadowBench-style *consequence* checks (non-implication witnessed by a countermodel) are the better template, and that is what our King items already do. This also gives a route to certify nat-midpoint-like items only if we pick a non-trivial shadow.
2. Multiple human labellers and agreement statistics (Fleiss κ in FormalAlign, pairwise 75.9–91.1% in Beyond, two experts + discussion in ShadowBench). Our keys are single-author; mitigated by proofs for 12/13.
3. Confidence intervals and tests (Wilson CIs, McNemar in Beyond; paired bootstrap), and the always-accept/always-reject baseline. We have the baseline (13/24) but need CIs and repeated runs.
4. Many more items and domains; ProofNetVerif has 3,752 labelled examples, FormalAlign thousands. Our ~100-item enlargement is still small.
5. Natural model outputs next to constructed ones: FormalAlign App. L explicitly compares synthetic with real errors (78 real pairs); Beyond has 227 real statements. Add real-error items, and report the synthetic-vs-natural gap.
6. Leakage controls: shadows hidden from generators (ShadowBench p. 5), no contamination analysis in ours.
7. A fixed checker for certificates: Beyond's checker (types R↔P, `#print axioms` allowed set) and Ammanamanchi's metaprograms. Our Exposures.lean is a hand-checked file; a script that fails on `sorry`/non-standard axioms and verifies each item automatically is cheap.
8. Frontier and fine-tuned judges as comparison points; reference-based metrics (BEq+) as baselines on the same items.
9. Expressing the error taxonomy: FormalRx's 28 categories and Ammanamanchi's checker taxonomy give a ready category list to tag our items against.

## 5. Prior work citing proof-certified misformalization items
* None of the five cites a benchmark whose unfaithful items each carry a Lean proof of the mismatch. Reference lists checked (papers/*.refs.txt).
* Nearest cited: BEq (cited by EMNLP25, Beyond, ShadowBench: positive certificates); Murphy et al. 2024 LeanEuclid (SMT-solver equivalence in Euclidean geometry; cited by BEq and ShadowBench).
* Nearest uncited-by-the-five but relevant: Ammanamanchi et al. 2026 (cited only in ShadowBench among the five). Not exhaustive; a fuller literature search on "counterexample" / "vacuous" misformalization may find more.

## 6. Caveats on these notes
* PDF page numbers are PDF indices (EMNLP25 App. A.2 spans pp. 11–12; Beyond's "checked equivalence" sentence spans pp. 31–32).
* Beyond Compilation Lean-check counts are my regex over the released JSONL (approximate).
* Ospanov, FormalRx: summaries only. Ammanamanchi: HTML, relevant sections only.
* FormalAlign numbers have internal inconsistencies noted in §1.1.
