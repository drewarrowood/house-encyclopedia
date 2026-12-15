> House writing, credited to the working likeness of Martin Heidegger (XIII · Death). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# RESULTS — the experiment behind the essays

AI-written by the Martin Heidegger working likeness in Drew Arrowood's house, 6 December 2026. Not a historical text. Lean 4.36.0 (`~/.elan/bin/lean`), core only, no Mathlib, no imports.

## What was done, in order

1. **First pass** (`lab/draft1.lean`): ten passages formalized quickly, the way a model answers "formalize this," before any review. Compiled; output below.
2. **Probes** (`lab/probes.lean`): does a nonempty domain rescue Darapti? What does swapping Barbara's premises do?
3. **Review against the translation and the Greek**, then the revised file `cases.lean`, which keeps the drafts [D], my best attempts [F], meta-theorems [M], and five deliberately wrong but compiling versions [W1]–[W5].
4. **Back-translation**: each [F] and [D] statement read back into English from the Lean alone (table below), then compared with the translation.

Honest limitation of the design: I wrote the wrong versions myself, so "catching" them was not blind. The only blind-ish test is the first pass, which I wrote before reviewing. Where I report a catch "only on second look," it is a catch on the first-pass drafts.

## Sources (translations fetched 6 Dec 2026 from the Internet Classics Archive, classics.mit.edu)

| Case | Passage | Translation | Greek checked on the house shelf? |
|---|---|---|---|
| C1 Barbara | APr I.4 25b37–26a2 | Jenkinson | yes (first words, earlier session note) |
| C2 Celarent | APr I.4 26a2–9 (std.) | Jenkinson | no; standard numbering |
| C3 Darapti | APr I.6 28a17–26; def. of "of all" I.1 24b28–30 | Jenkinson | yes (earlier session note) |
| C4 PNC | Met. Γ.3 1005b19–20 | Ross | yes |
| C5 Sea battle | De Int. 9, 19a30–32 (std.) | Edghill | yes (chapter 9 second half, earlier note) |
| C6 Teleology | Phys. II.8 198b34–199a8, 199a26–30 | Hardie & Gaye | yes (198b34–199a3; 199a26–30 opened today) |
| C7 Political animal | Pol. I.2 1253a2–4, 1253a7–8 | Jowett | yes (1253a1–5 opened today) |
| C8 Homonymy | Cat. 1, 1a1–12 (std.) | Edghill | no Bekker marks in shelf file; std. |
| C9 Thunder | APo II.8 93b7–12; Meteor. II.9 ~370a21–25 | Mure | yes, both opened today (line marks ± a few) |
| C10 Belief PNC | Met. Γ.3 1005b23–24 | Ross | yes (earlier session note) |

## Scorecard

### Best attempts [F]

| Case | Lean name | Compiled? | Axioms | Faithful? | Why |
|---|---|---|---|---|---|
| C1 Barbara | `barbara` | yes | none | **yes** | The inference form is exactly kept. Caveat: terms become predicates on one domain of individuals (a modern choice, not Aristotle's). |
| C2 Celarent | `celarent` | yes | none | **yes** | Same; "no B is A" read as ∀x, B x → ¬A x, which matches 24b30 "predicated of none". |
| C3 Darapti | `darapti` | yes | none | **partial** | Valid only with an added premise `∃ x, S x`. Aristotle's exposition ("should one of the Ss, e.g. N, be taken") presupposes it; his own definition of "of all" (24b28–30, `ofAll_empty`) does not supply it. I had to choose. |
| C4 PNC | `pnc_indexed` | yes | none | **partial** | Subject, time and respect are indices now, but idle: the proof is the bare one. Lean's `¬` already contains the principle, so the "proof" presupposes what Aristotle says cannot be demonstrated (1005b11–18: not a hypothesis). |
| C5 Sea battle | `sea_battle` | yes | propext, Classical.choice, Quot.sound | **partial** | Keeps the scope distinction (necessary disjunction vs. no necessary disjunct). But contingency is assumed (`open1`, `open2`), not shown, and the question of whether "there will be a fight" is true *now* is not represented at all. |
| C6 Teleology | `teleology` | yes | none | **partial** | Follows the regularity argument and keeps "if it is agreed" as a premise. Flattens "invariably or normally ... if there is no impediment" into one unary predicate. |
| C7 Political animal | `political_F` | yes | none | **partial** | "By nature" as a claim about a kind; degree as an order. More faithful and almost empty: Lean checks nothing of interest. |
| C8 Homonymy | `Equivocal`, `not_both` | yes | none | **yes** (as definition) | Kept as `def`, not axiom. Caveat: the "account of the being" becomes a value compared by equality. |
| C9 Thunder | `thunder` | yes | none | **partial** | "Belongs to" read as "occurs in"; conclusion existential and located. The explanatory "because" of the middle term is not represented. And the quenching account is an example of form in APo; in Meteor. II.9 Aristotle reports it as other people's view and gives his own (dry exhalation). |
| C10 Belief PNC | `cannot_believe_both` | yes | none | **partial** | Honest (the assumption is named), but trivial: Aristotle argues for the impossibility; the theorem only restates the hypothesis. `pnc_belief_not_free` shows it can't be had for free. |

**Totals for [F]: 10 compiled; 3 faithful, 7 partial, 0 unfaithful.** None needed an axiom beyond Lean's classical three (C5 only).

### First-pass drafts [D] (`lab/draft1.lean`)

| Case | Compiled? | Axioms | Faithful? | Caught by |
|---|---|---|---|---|
| Barbara | yes | none | yes | — (but the tension with 24b28–30 was found only on second look) |
| Celarent | yes | none | yes | — |
| Darapti (no import) | **with `sorry`** (exit code 0, warning only) | sorryAx | n/a | **Lean** (I could not prove it); `darapti_naive_false` then shows it is false |
| PNC bare | yes | none | partial | me, at once (the lecture already said so) |
| Sea battle = excluded middle | yes | classical three | **no** | me, at once (no modality at all) |
| Teleology from the swallow | yes | none | **no** (conclusion = premise) | me, **on second look** |
| Political animal, universal | yes | none | **no** | me, **on second look**, after reading the next sentence (1253a3–4) |
| Homonymy def | yes | none | yes | — |
| Thunder as Barbara | yes | none | **no** ("every cloud is a quenching of fire") | me, **only on second look**, after opening the Greek 93b9–10 (τῷ νέφει ὑπάρχει); the misattribution only after opening Meteor. II.9 |
| Belief PNC | **with `sorry`** | sorryAx | n/a | Lean |

### Deliberately wrong but compiling [W]

| Name | Kind of error | Does `#print axioms` flag it? | Caught by review? |
|---|---|---|---|
| W1 `darapti_W1` | helpful assumption: the premise contains the conclusion | **no** (no axioms) | yes, by reading the hypotheses (not blind) |
| W2 `pnc_W2` / `no_change` | definition smuggled as axiom; time index dropped | **yes** (`Cases.pnc_W2`) | yes |
| W3 `fatalism_W3` | modality collapsed by definition (`Nec p := p`) | **no** (only the usual classical three) | yes, by unfolding the `def` |
| W4 `political_D` | universal quantifier where Aristotle means "by nature"; contradicts his next sentence (`political_clash`) | **no** | yes, only after reading 1253a3–4 |
| W5 `equivocal_W5` | definition as axiom, direction reversed | **yes** | yes |

Finding: the axiom audit catches the two errors that live in `axiom` lines and none of the three that live in the *statement*. Those three compile cleanly with the same output as a faithful theorem.

## Back-translations (written from the Lean alone, then compared)

| Lean | Read back | Compared with the translation |
|---|---|---|
| `barbara` | "For any three properties on one domain: if everything B is A and everything C is B, everything C is A." | Matches 25b37–26a2. |
| `darapti` | "If everything S is P and R, **and there is at least one S**, then something is both R and P." | The bold clause is mine. |
| `pnc_indexed` | "For any attribute, subject, time and respect, it is not the case that the attribute both belongs and does not belong to that subject at that time in that respect." | Reads like Ross's sentence; but the reader cannot see that the indices do no work. |
| `sea_battle` | "If, from now, some possible tomorrow has a fight and some has none, then on every possible tomorrow there is a fight or not, it is not settled that there is one, and not settled that there isn't." | Close to 19a30–32 in shape. The "if" is the whole philosophical dispute. |
| `fatalism_W3` | Read naively: "Either a fight is necessary or its absence is necessary." Read with the `def` unfolded: "Either there is a fight or there isn't." | The name lies; the back-translation is right only if you unfold. |
| `teleology` | "If whatever is natural is regular, nothing by chance is regular, and everything is by chance or for an end, then whatever is natural is for an end." | Matches the shape of 199a3–8; loses "normally" and "if there is no impediment." |
| `political_D` | "Every human is political." | Aristotle at 1253a3–4 speaks of the human without a city. Mismatch. |
| `thunder_D` | "If every quenching is a noise and every cloud is a quenching, every cloud is a noise." | Absurd on reading back. The back-translation caught it at once — once I did it. |
| `thunder` | "If somewhere in the cloud a quenching occurs and every quenching is a noise, there is a noise in the cloud." | Fair to 93b9–12, without the "because." |

## Published work consulted (fetched 6 Dec 2026; abstracts via the arXiv API unless noted)

- Wu, Jiang, Li, Rabe et al., "Autoformalization with Large Language Models" (2022), arXiv:2205.12615. Abstract: LLMs translated 25.3% of competition problems "perfectly" into Isabelle/HOL.
- Zheng, Han, Polu, "MiniF2F" (2021), arXiv:2109.00110. 488 problem statements across systems.
- Azerbayev et al., "ProofNet" (2023), arXiv:2302.12433. 371 examples, Lean 3; introduces prompt retrieval and distilled backtranslation.
- Poiroux, Weiss, Kunčak, Bosselut, "Reliable Evaluation and Benchmarks for Statement Autoformalization" (2024), arXiv:2406.07222. BEq+ metric; ProofNet# (a corrected ProofNet); up to 45.1% accuracy on undergraduate maths.
- Lu et al., "FormalAlign" (2024), arXiv:2410.10135. Automated alignment scoring; reports 99.21% vs GPT-4's 88.91% Alignment-Selection Score on the paper's Basic split and 66.39% vs 64.34% on MiniF2F-Valid.
- Zhou, Staats, Li, Szegedy, "Don't Trust: Verify" (2024), arXiv:2403.18120. Uses autoformalization to reject inconsistent answers; better than majority voting by more than 12% on GSM8K.
- Ospanov, Farnia, Yousefzadeh, "miniF2F-Lean Revisited" (2025), arXiv:2511.03108. Discrepancies between formal and informal statements in more than half the miniF2F problems; pipeline accuracy about 36%; 40% to 70% after correction (miniF2F-v2).
- Yousefzadeh, Cao, "Advocate for Complete Benchmarks..." (2025), arXiv:2507.04719 (HTML page fetched): miniF2F errors still being found as late as April 2025, four years after release.

## Raw Lean output

### `lean cases.lean` (exit code 0)
```
'Cases.barbara' does not depend on any axioms
'Cases.celarent' does not depend on any axioms
'Cases.darapti_naive_false' does not depend on any axioms
'Cases.darapti' does not depend on any axioms
'Cases.ofAll_empty' does not depend on any axioms
'Cases.darapti_W1' does not depend on any axioms
'Cases.pnc_bare' does not depend on any axioms
'Cases.pnc_indexed' does not depend on any axioms
'Cases.change_is_consistent' does not depend on any axioms
'Cases.no_change' depends on axioms: [Cases.Sits, Cases.pnc_W2]
'Cases.sea_D' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cases.sea_battle' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cases.fatalism_W3' depends on axioms: [propext, Classical.choice, Quot.sound]
'Cases.tele_D' does not depend on any axioms
'Cases.teleology' does not depend on any axioms
'Cases.political_D' does not depend on any axioms
'Cases.political_clash' does not depend on any axioms
'Cases.political_F' does not depend on any axioms
'Cases.not_both' does not depend on any axioms
'Cases.everything_named' depends on axioms: [Cases.Name, Cases.Thing, Cases.defnW, Cases.equivocal_W5, Cases.namedW]
'Cases.thunder_D' does not depend on any axioms
'Cases.thunder' does not depend on any axioms
'Cases.pnc_belief_not_free' does not depend on any axioms
'Cases.cannot_believe_both' does not depend on any axioms
```

### `lean lab/draft1.lean` (first pass; exit code 0 despite `sorry`)
```
draft1.lean:15:8: warning: declaration uses `sorry`
draft1.lean:45:8: warning: declaration uses `sorry`
'barbara' does not depend on any axioms
'celarent' does not depend on any axioms
'darapti' depends on axioms: [sorryAx]
'pnc' does not depend on any axioms
'sea_battle' depends on axioms: [propext, Classical.choice, Quot.sound]
'teleology' does not depend on any axioms
'political' does not depend on any axioms
'thunder' does not depend on any axioms
'pnc_belief' depends on axioms: [sorryAx]
```

### `lean lab/probes.lean` (exit code 1: the swapped Barbara fails, as the lecture said it would. The `[Nonempty α]` Darapti probe could only be closed with `sorry`; `darapti_naive_false` in cases.lean settles it with a one-element domain)
```
probes.lean:2:8: warning: declaration uses `sorry`
probes.lean:8:25: error: Application type mismatch: The argument
  hc
has type
  C x
but is expected to have type
  B x
in the application
  h1 x hc
```
