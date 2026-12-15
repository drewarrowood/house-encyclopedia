> House writing, credited to the working likeness of Kurt Gödel (IX · The Hermit). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# "Reread and rewrite and look for novelty": Proofs Without Nominals (arXiv:2609.36279), report
Started 2026-10-02 22:06 ET (executor, fresh start). Status: DONE 2026-10-02 22:58 ET. PR #13 open, not merged: https://github.com/drewarrowood/godel-ontological/pull/13 (branch pwn-36279-reread; commits 19d66e3, 3c25f1a, db120ff). Follow-up edits and the AFM packet revision are done 2026-10-02 23:3x ET (§6). No CloudAgent was used, so there is no bcId (see §5).

## 0. Duplication check
- Branches on origin (11 cursor/*), checked with `git grep -E '36279|Ax1GenTwo|Without Nominals'`: no hits. Open PRs: none (all 12 PRs are closed).
- Starting fresh. Fresh clone at /workspace/go-pwn, master 5954c24 (2026-09-27 16:23 ET). The local /workspace/godel-ontological has uncommitted edits, which I left untouched.

## 1. Verification: the paper EXISTS and matches the study notes (I read it in full, v2 PDF/HTML + arXiv source + ancillary files)
- arXiv:2609.36279, Christoph Benzmüller (Bamberg / FU Berlin), "Proofs Without Nominals: Gödel's Ontological Argument, its Shallow Embedding, and the Open Questions of the Monatshefte Notes".
- v1: Mon 28 Sep 2026 21:09:57 UTC (17:09 ET), 27 pp. v2: Thu 1 Oct 2026 16:36:23 UTC (12:36 ET), 28 pp. v2 comment: "Version 2 also settles the possibilist and mixed-quantifier copies: all ten open statements of the dataset."
- Ancillary files: /src/2609.36279v2/anc (downloaded to /workspace/pwn36279/anc). They contain 8 Isabelle theories, 16 alternatives sessions A–P, a Lean 4 lake package (lean-toolchain 4.33.1), audit/HybridAudit.ML, audit/HybridAudit.lean, the probe suites, and reports.

### Ax1GenTwo (v2 §6, display p. 9; §6.1 title "Ax1GenTwo: at least two different conjuncts")
> Ax1GenTwo: ⌊(∃ψ1ψ2. Φψ1 ∧ Φψ2 ∧ ψ1≠ψ2 ∧ PosProps Φ ∧ ConjOfPropsFrom φ Φ) ⊃ Pφ⌋.
> "Gödel's footnote asks for conjunctions of 'any number of summands'. Read so as to include the empty set and the singletons, it gives Ax1Gen and fails (ii), and the two offending instances are exactly those degenerate ones. The natural restriction is to require a conjunction to have at least two different conjuncts"
> "Ax1GenTwo asks for two different members of Φ at the world of evaluation only, not under the □ of ConjOfPropsFrom" (after Thm 11)
Isabelle: `TwoMembers Φ ≡ λw. ∃ψ1 ψ2. Φ ψ1 w ∧ Φ ψ2 w ∧ ψ1 ≠ ψ2` (alternatives/E/Ax1GenAlternativesTwo.thy l.78–79).

### The three questions he settles (v2 §1, list; answers in §4, §5, §6.1–6.2)
1. Fig. 7 (variant 2) Th3 in S4. Under Ax1Gen: Theorem 2 (G_ex) + Theorem 4(a): "Th3 holds in S4, and indeed in K, and so does T3; since the proof uses no frame condition, no countermodel exists in any normal modal logic" (p. 6), hybrid-free. The proof "turns on the case in which Φ is empty". Under Ax1GenTwo: Lemma 10 (L_Two), Theorem 11 (G_ex_Two_at), Corollary 12. Th3/Th5/MC hold frame-free and hybrid-free given E ≠ λx.⊤ or an actual individual at every world; they hold unconditionally only with a nominal (ae_Two, G_ex_Two_unconditional).
2. Fig. 8 (variant 3) Th3 + UniqueEss1/2. Under Ax1Gen: Th3_K, Theorem 9 (UniqueEss1/2 hybrid-free, in K), and Theorem 6 (OneWorld, with nominals). Under Ax1GenTwo: Proposition 13 shows that Th4 is not derivable in variant 3. Theorem 15 recovers the results with Th4 postulated plus side condition (†). Theorem 16 (variant 3′, the Fig. 8 clause confined to the essence) recovers everything hybrid-free.
3. Scott + Ax1Gen T3 in S4. Under Ax1Gen: Theorem 3 + Theorem 4, T3 in K. Under Ax1GenTwo: Theorem 14 (Ax1GenTwoScott): T3 and MC frame-free given ae.
- §6.2 / Thm 16(d): "the restriction has no force in either variant once nominals are admitted, and the two-conjunct reading is a reading of the object language only" (Two_equivalent, session E).

### Hybrid-witness detector (v2 §3, p. 4; Appendix A)
> "A proof is hybrid-free if every term it substitutes for a property or proposition variable is a term of ℒ."
Flags: nominal (an equation between worlds), access (r), rigid (a free world variable, i.e. a satisfaction operator), worldq (a quantifier over worlds), foreign. Both detectors are checked against a probe suite of 23 must-flag and 17 must-not-flag witnesses.
- §7 (p. ~16): Isabelle run over the 30 Notes theories. "427 proofs carry 1 177 counted instantiations, and 403 of the 427 are certified". The 24 that are not certified carry a prover-substituted term: 14 Skolem functions and 10 library constants. "The nominal flag fires on no counted witness."
- Lean run over the port: 399 facts, 294 hand proofs, "No proof in the port is flagged".
- Dual verification: Isabelle2025-2 and Lean 4.33.1. 72 Nitpick searches are certified as expect annotations (34 genuine, 23 none, 15 unknown).
- Claims (a)–(d) of the study notes are confirmed. One correction: the v2 numbers are those above, and v2 adds the possibilist and mixed copies (sessions M–P).
- The paper does not cite Arrowood or this repository.

## 3. Our checked Ax1Gen instance: DEGENERATE (empty at home) and HYBRID

Instance used in paper/main.tex (§1 lines 201–234, §3 lines 427–468, Lemma `pos_of_home` 532–546; Isabelle theory `Ax1Gen_EmptyAtHome_Check`, Lean `fig7_implies_symmetric`):
φ := λ_ u. u = w, Φ := λψ u. u ≠ w ∧ ∀x. ¬ψ x u.
At the world of evaluation w, Φ is EMPTY (u ≠ w is false at u = w). This is exactly the empty instance that Ax1GenTwo removes ("the two offending instances are exactly those degenerate ones", 2609.36279 v2 §6). φ is a nominal and Φ mentions the free world w, so the proof is not hybrid-free in his sense either. Under R12 our sentence citing this instance as evidence FAILS as written.

Trail (all on the box, times ET, 2 Oct 2026):
- Re-run of ours: Isabelle2025-2, AFP checkout /workspace/afp-2026-09-24/thys (entry Notes_On_Goedels_Ontological_Argument, theory GoedelVariantHOML2inS4), repo /workspace/go-pwn master 5954c24, `isabelle build -v -d /workspace/afp-2026-09-24/thys -d . Ax1Gen_EmptyAtHome_Check` → "Finished Ax1Gen_EmptyAtHome_Check", exit 0, 22:10 ET. Log /workspace/pwn36279/rerun-ours.log. (Still succeeds; it is just degenerate.)
- His Lean detector on our proof: our `fig7_implies_symmetric` transcribed into a copy of his GoedelVariantHOML2inS4oneFile (Lean 4.33.1, his lake package from the arXiv ancillary files) as `fig7_implies_symmetric_EAH`; `#print axioms` = [Ax1Gen, Ax2a, Ax2b, Ax4, P, R, e, existsAt, i, propext, Classical.choice, Quot.sound] (no frame axioms, no sorry); `#hybrid_audit` flags `[NOMINAL RIGID] fun x u => u = w` and `[NOMINAL RIGID] fun ψ u => u ≠ w ∧ ∀x, ¬ψ x u`. → HYBRID. Report /workspace/pwn36279/leancheck/audit-*.txt.
- Ax1GenTwo version (Isabelle2025-2, session PwnCheckTwo importing his session E = Ax1GenAlternativesTwo, variant 2, logic K, Ax1GenTwo as hypothesis), all built, exit 0:
  - `lemma empty_at_home_not_TwoMembers: "¬ TwoMembers (λψ u. u ≠ w ∧ (∀x. ¬ ψ x u)) w"` (by simp) — the instance is not an Ax1GenTwo instance.
  - `theorem symm_Two_hybrid: assumes "Ax1GenTwo" shows "FrSymm"` — symmetry survives, but only via his `R_Id`/`ReflR` (OneWorld, which uses a nominal): hybrid.
  - `theorem symm_Two_via_empty_at_home` — our original argument goes through only after his `Ax1Gen_of_Two` (nominal) restores the empty instance: hybrid.
  - `theorem Th3_Two_unconditional` — from his G_ex_Two_unconditional (hybrid).
  So: no hybrid-free Ax1GenTwo version of our symmetry/identity result exists in the checked material; hybrid-free, his Cor 12 needs E ≠ λx.⊤ or an actual individual at every world.
- His Isabelle HybridAudit.ML was NOT run on our Isabelle theory (it is wired to his session layout; the Lean detector was run instead). Say so in the paper.

## 3b. Further checks done today (novelty-relevant)
Isabelle2025-2, ROOT at /workspace/pwn36279/checks/ROOT, built with `isabelle build -d anc/OpenQuestions/alternatives -d checks <session>`; copies in /workspace/godel-likeness/study/pwn-checks/.
- PwnCheckRigid (imports his session B = Ax1GenAlternativesB, variant 2, K, all axioms):
  - `theorem L_R_derived: assumes "Ax1GenR" shows "⌊P G⌋"` (uses Ax2a, Ax2b via `pos_agree`, `Gagree`). His session B README line 87 says "L: derivability **open**". This is our paper's existing `lemma_L_rigid` (public since commit 27524f7, 24 Sep 2026 16:47 ET), now re-proved in his encoding.
  - `abbreviation Ax1GenTwoR ≡ ∀(Φ::(e⇒σ)⇒bool) φ. ⌊((λw. TwoMembersR Φ) ∧ PosPropsR Φ ∧ ConjR φ Φ) ⊃ P φ⌋` (rigid Φ AND ≥2 different conjuncts); `TwoR_weaker_than_R`, `TwoR_weaker_than_Two`, `PTop`.
  - `theorem L_TwoR: assumes "Ax1GenTwoR" shows "⌊P G⌋"` (uses Ax2a, Ax2b, Ax3, Ax4).
- PwnCheckRigidNitpick (expect = genuine, card i=1–2, e=1; build fails if not genuine; sanity session PwnSanity confirmed `expect` is enforced): genuine countermodels to G_ex_R_noL, Th3_R_S4_noL (Ax1GenR), G_ex_TwoR, MC_TwoR_K (Ax1GenTwoR, K), Th3_TwoR_S4 (Ax1GenTwoR, S4 frames).
- PwnCheckReqII (his session I, Ax2a the only axiom): genuine countermodels to Th4 and P(λx.⊤) from Ax1GenTwoR → requirement (ii) holds. PwnCheckReqIIR: same for Ax1GenR (literal (ii) holds).
- PwnCheckReqIIbB: Ax1GenTwoR + Ax2a + Ax2b, Th4: genuine countermodel (passes (ii) even with Ax2b).
- PwnCheckReqIIbA: Ax1GenR + Ax2a + Ax2b, Th4: Nitpick "unknown" (session fails as expected). Paper sketch (NOT machine-checked): L, then rigid ∅ gives P(λx.⊤), rigid {G} gives P(λx.⊥) — so Ax1GenR with Ax2b gives Th4 without Ax4.
- Lean 4.33.1 (elan), copy of his package at /workspace/pwn36279/leanpkg: `OpenQuestions/PwnRigidL.lean` = his Ax1GenRigidVariant2 with `openproblem` replaced by `pos_agree_R`, `L_R_derived`; `#print axioms L_R_derived` = [Ax2a, Ax2b, P, R, e, existsAt, i, propext, Classical.choice, Quot.sound]. `#hybrid_audit`: 32 theorems, only flag `ConjR.eq_1 FOREIGN` (same as his shipped report). CAVEAT: the witness `fun ψ => P ψ w` has type (e→σ)→Prop, outside his detector's stated scope (property/proposition variables); it is a world snapshot (satisfaction-operator-like), so its hybrid-free status is UNSETTLED.

## 2. Reread of paper/main.tex (master 5954c24, 1,333 lines)
Full keyword-matched sentence list with line numbers: /workspace/godel-likeness/study/pwn-checks/sentences-touching.md (302 lines). Key clusters and their fail-rule status:
- Abstract L45–85: "The literal abbreviation derives symmetry …", "In Lean the same list yields R equal to the identity, and modal collapse" — true but via the degenerate empty-at-home instance and a nominal (R12); superseded (his Thm 4, Thm 6 OneWorld, hybrid-free MC in K).
- §1 L168–264 (open problem framing; Isabelle check L201–234): presents Th3-in-S4 as open — now SETTLED by 2609.36279 (Thm 2/4(a); Ax1GenTwo: Thm 11/Cor 12). The Isabelle-check sentence names version + theory (R5 ok) but cites an empty-at-home instance as evidence (R12 FAIL).
- §3 L427–468 (encoding, instance, port): instance is degenerate + hybrid; port sentences carry Lean 4.33.1 + 548-pair comparison (R8 mostly ok; add source version = arXiv v1/v2 + AFP 2026-09-24 checkout).
- §4 L470–795 (Collection, Fig 1, pos_of_home, refl_of_gen, B_schema, fig7_implies_symmetric, R_is_identity, MC, th3_fig7, fig8, gloss): all embedding-level; detector flags NOMINAL RIGID; need R12 caveat; superseded as answers.
- §5 L796–1047 (R1 Ax1GenBox, R2 Ax1GenRigid, lemma_L_rigid, chain countermodel, Table 1): R1 overlaps his Ax1GenBox (his §6.3 refutes G_ex/MC in K and Th3 in S4 with Nitpick); R2's L-derivation is still ours and he lists it open.
- §6 L1049–1191 related work, no-priority statement L1180–1185: must add 2609.36279.
- §7 L1193–1275 kernel table (Lean 4.34.0 for our repo): fine for R5 if #print axioms retained; add his detector result.
- Conclusion L1277–1318: restate.
- Acknowledgements L1320–1328: "All results reported here are kernel-checked" — R5 risk (no trail in that sentence); fix to point at §7 table.

## 4. Claim classification (strict)
| Our claim | Class | Reason |
|---|---|---|
| Th3 holds in S4 for literal Fig 7 (via symmetry) | (i) superseded | his Thm 2/4(a): Th3 in K, hybrid-free (turns on empty Φ) |
| fig7_implies_symmetric / refl_of_gen / B_schema / R_is_identity | (i) superseded | his OneWorld (Thm 6) and Serial; ours is hybrid (NOMINAL RIGID) and degenerate |
| MC on literal Fig 7 | (i) superseded | his Thm 4(b): hybrid-free, frame-free |
| th3_fig8, th4_fig8 | (i) superseded | his Th3_K, Thm 9, §6 variant 3; port's Th4 |
| R1 Ax1GenBox countermodels | (i) superseded (rediscovery) | his §6.3 Ax1GenBox: two-world countermodels for G_ex, MC in K, Th3/Th5 in S4 |
| R2 chain countermodel (rigid Φ) | (i) partly | his session B Nitpick refutes G_ex/MC/Th3-S4 but postulates L; our explicit Lean chain model is ours |
| lemma_L_rigid (Ax1GenRigid ⊢ P G with Ax2a, Ax2b) | (ii) standing, not in his paper; he lists it OPEN | public in our repo 24 Sep 16:47 ET; re-proved in his encoding today (Isabelle + Lean, #print axioms clean of sorry) |
| R6/R7 manuscript distinctions (1970 MS without φx; Lethen early draft) | (ii) standing | he notes the φx conjunct "repairs Gödel's 1970 definition" but does not do our provenance work |
| Countermodel A / WRP (Scott with A3, rigid Positive, two isolated S5 points) | (ii) standing but rediscovery-level | not about Ax1Gen; standard |
| "Where Fig 7 reads Φ" framing | (ii) standing (packaging) | his §6.4 says world-dependence of Φ produces collapse — same diagnosis; ours is framing |
| Our Ax1Gen instance as evidence | (iii) newly opened → FAIL | degenerate (empty at home) and hybrid; must be flagged |
| Symmetry/identity under Ax1GenTwo | (iii) | holds only via his nominal argument; hybrid-free open (his Cor 12 conditions) |
| Countermodel A under Ax1GenTwo in place of A3 | (iii) | cannot survive when every world has an actual individual (going on his Thm 14 / Cor 12; not separately checked) |
| Ax1GenTwoR (rigid Φ, ≥2 conjuncts) | (iii) NEW, checked today | meets his (i) and (ii); collapse/Th3-S4 refuted even in models with nominals |
| Ax1GenR + Ax2a + Ax2b ⊢ Th4 | (iii) sketched, not checked | Nitpick "unknown" |
| Hybrid status of snapshot witness λψ. P ψ w | (iii) open | outside his detector's scope |
| Ax1GenTwoR in variant 3 / Scott | (iii) unchecked | |

## 4b. Novelty verdict (plain words)
Most of what the paper currently presents as its results is superseded: Benzmüller settles Th3 in S4 (in K, hybrid-free), MC, OneWorld and the Fig 8 questions, with a better (hybrid-free) proof standard than ours, and our headline instance is exactly the degenerate empty instance he diagnoses. Two small things survive and are genuinely ours:
1. Strongest candidate — the rigid two-conjunct reading Ax1GenTwoR. Checked today: L derivable (Ax2a, Ax2b, Ax3, Ax4), requirement (ii) holds (Th4 and P(λx.⊤) refuted from Ax1GenTwoR + Ax2a, and Th4 refuted even with Ax2b), and G_ex, MC in K and Th3 on S4 frames have genuine Nitpick countermodels. Because those countermodels are standard HOL models with full comprehension (nominals available), the block survives nominals — unlike Ax1GenTwo, which his §6.2 shows collapses to Ax1Gen once nominals are admitted. That goes beyond his §6.4 assessment ("The world-dependence of Φ is what produces the collapse, and only Ax1GenBox removes that. The price is (ii)") — among his four readings that is true; Ax1GenTwoR removes world-dependence without paying (ii). Caveats: elementary; variant 3 and Scott not checked; small Nitpick cards (i ≤ 2, e = 1); whether rigid-set quantification counts as "in ℒ" is itself unsettled.
2. Closing his explicitly open item: Ax1GenR ⊢ L (session B README "L: derivability open"; Lean `openproblem`). It is a short, elementary proof (Φ := snapshot λψ. P ψ w, using Ax2a/Ax2b to make P agree across accessible worlds) and it was already in our public repo before his v1 (commit 27524f7). Its consequence: his session B countermodels "with L postulated" are countermodels of Ax1GenR alone. Hybrid status of the snapshot witness unsettled.
Everything else is packaging or provenance (R6/R7 work), not new mathematics.

Literature checks (2 Oct 2026, web search + arXiv listing; Google Scholar not directly accessible, so via general search): found 2609.36279 (v1/v2), 2609.26806 (Lean port), 2608.07578, Mühlenbeck–Benzmüller LLP 2026 (maximality/modal collapse), Fitting's AFP entry, Logica Universalis 2026 s11787-026-00409-6 "Gödel's Ontological Proof and its Consistency Consequences" (going on search snippet: ultrafilter axioms; not read), Benzmüller–Scott Monatshefte 2025. None states a rigid-Φ conjunction axiom with a ≥2-member restriction, nor derives L from a rigid-Φ Ax1Gen. Not read: Fitting's book, Anderson–Gettings; going on summaries, Fitting's Z in the AFP encoding is world-dependent (unverified).

## 5. Rewrite / PR
- PR: https://github.com/drewarrowood/godel-ontological/pull/13. Branch `pwn-36279-reread`, commit 19d66e3, based on master 5954c24. NOT merged.
- bcId: none. The CloudAgent tool was not in this executor's toolset, so I did the revision directly in /workspace/go-pwn. I pushed with git, using `gh auth git-credential` (gh already logged in as drewarrowood), and opened the PR with `gh pr create`.
- Changes to paper/main.tex:
  - Abstract rewritten.
  - §1 retitled "The open problem, and its settlement". It gains a settlement paragraph quoting his Thm 2/4, 3/4, 9, Lemma 10, Thm 11, Cor 12, Prop 13, Thm 14, 15, 16, plus §6/§6.2 quotes and the detector definition.
  - Our instance is flagged as degenerate (empty at home), with `empty_at_home_not_TwoMembers` and the re-run noted. It is also flagged hybrid: the Lean 4.33.1 replay gives #print axioms output, and `#hybrid_audit` reports NOMINAL RIGID.
  - §3 gets a degeneracy note.
  - New §4 "Status" paragraph: shallow-embedding theorems, superseded, and HybridAudit.ML not run on our theory.
  - Gloss: the paragraph now covers Ax1GenTwo and the hand MS.
  - §5: R1 is marked as a rediscovery of his Ax1GenBox. R2's lemma_L_rigid closes his session-B open item (commit 27524f7, 24 Sep).
  - New §6 "After Proofs Without Nominals: what is left":
    - Prop L_R_derived, with the Isabelle and Lean trails and the snapshot caveat.
    - Ax1GenTwoR, Prop (a)–(c), with caveats: small Nitpick cards, (iii) does not require blocking collapse, maximality going on Mühlenbeck–Benzmüller's summary, KB/Fig 8/Scott unchecked, rigid-set quantifier status.
    - Open items: Ax1GenR+Ax2b ⊢ Th4 (sketch only), snapshot status, Countermodel A.
  - Related work: a 2609.36279 paragraph plus the literature search.
  - Kernel section: "a clean axiom list is not a hybrid-witness trail".
  - Conclusion rewritten.
  - Acknowledgements: the R5 sentence now points to Table (sec. 7) and the named provers.
  - R7: Lethen sentence, "going on the abstract". R9: maximality caveat. "Collapse has since been machine-checked" is reworded to "going on the report".
- refs.bib: added benzmuellerPWN2026, lethen2025, muehlenbeckBenzmueller2026.
- pwn36279/ (new):
  - README.
  - Isabelle ROOT + 8 theories, which import his sessions by name.
  - lean/*.additions.lean + apply.sh, which splices our additions into copies of his modules. Verified that it reproduces PwnRigidL.lean and PwnEmptyAtHome.lean byte-identically.
  - reports: audit-*.txt, isabelle-checks.log (clean `-c` build of 5 sessions, exit 0, 22:49 ET), and rerun log.
  - His ancillary files have no licence statement, so none of his code is copied.
- README.md: added a pointer line.
- docs/main.pdf, paper/main.pdf, docs/index.html, main.css and the SVGs were rebuilt with `make -C paper html`. I had to apt-install make, texlive-plain-generic, texlive-extra-utils (make4ht) and dvisvgm on the box. 19 pp, no undefined refs. The MathJax macros block is intact; a headless Chrome render gives 203 mjx-containers and 0 MathJax errors.
- Not done:
  - Isabelle HybridAudit.ML was not run on our theories.
  - KB collapse under Ax1GenTwoR is unchecked.
  - Ax1GenR + Ax2a + Ax2b ⊢ Th4 is unproved.
  - Fig 8/Scott Ax1GenTwoR is unchecked.
  - No Lean proof of L_TwoR (Isabelle only).

## 6. Follow-up (2 Oct 2026, 23:20–23:40 ET)
- Correction to §4 and the first PR text: for variant 2 (Fig 7), OneWorld is his **Theorem 4(c)**, not Theorem 6. Theorem 6 is variant 3 (Fig 8; 6(b) OneWorld, 6(c) G_ex/Th4/Th5/MC). Fixed in main.tex.
- Verified with `gh pr view 1`: mergedAt 2026-09-24T20:51:39Z, mergeCommit 2f4a5b5. Commit 27524f7 has commit time 2026-09-24T20:47:53Z, is an ancestor of 2f4a5b5, and contains `lemma_L_rigid` and `Ax1GenRigid` (GodelOntological/Actualist_Repaired.lean:86,107).
- New check: `Ax1Gen_of_TwoR` (assumes Ax1GenTwoR, shows Ax1GenS) in PwnCheckRigidNitpick. expect=genuine; builds on Isabelle2025-2 (23:21 ET, and in a clean rebuild at 23:25 ET, exit 0). So Ax1GenTwoR does not imply Ax1Gen.
  - His Two_equivalent goes through Ax1Gen_of_Two ← R_Id ← MC_Two ← G_ex_Two ← G_ex_Two_at (Thm 11, whose Φ is world-dependent), plus ae_Two (nominal).
- Commit 3c25f1a (PR edits):
  - §6 now has one exact sentence on Candidate B vs Candidate A, quoting README line 87 and Lean line 150, with the commit and merge times, using "independently" (no priority claim). The abstract and §5 also say "independently".
  - The "survives nominals" framing is replaced by the Thm 16(d)/Two_equivalent route argument plus the Ax1Gen_of_TwoR check.
  - Genuine-countermodel caveat fixed: card size limits only none/unknown searches. Requirement (ii) is certified in PwnCheckReqII and PwnCheckReqIIbB; PwnSanity shows expect is enforced.
  - docs/eli5.html: superseded claims struck through with section/theorem pointers.
  - Rebuilt docs: 20 pp, no undefined refs, 322 MathJax containers, 0 errors.
- Commit db120ff: correspondence/2026-10-benzmuller-note.md. DRAFT, not sent, 268 words.
- Gist 08b6a6f58398d8e4a2f4acdc59de0a8e (public, 2026-09-25 02:18 UTC) "What is new in the One World or Two paper? (plain words)" presents identity, collapse and Th3 as "the new bit". NOT edited; a proposed erratum is in the final message.
- AFM packet /workspace/afm-submission-one-world-or-two/: originals saved as *.orig. Revised ABSTRACT.txt, COVER_LETTER.md, AI_DISCLOSURE.md, AFM_CHECKLIST.md, DEPOSIT_NOTES.md, ARTIFACT_MANIFEST.md, GAPS.md and README.md; added CLAIM_STATUS.md (per-lemma table). Voltaire's Once or Twice pages were not touched. Nothing was sent.

## 7. Gist erratum applied (2 Oct 2026, ~23:35 ET; approved by Drew)
- Gist 08b6a6f58398d8e4a2f4acdc59de0a8e, file index.html. Revision b9b9463 → d0d32f2: https://gist.github.com/drewarrowood/08b6a6f58398d8e4a2f4acdc59de0a8e/d0d32f259431a0f3f50bddebc0b18190118d5e89
- Applied exactly the four approved ~~strike~~ + replacement edits via `gh api -X PATCH`.
- Verified on re-fetch through the API and through the raw revision URL. Only lines 61, 63, 65 and 67 differ, and they match the intended diff byte for byte. The description, the file set and public visibility are unchanged.
- Copies of the old and new content and the diff are in /workspace/gist-erratum/.
- Note: the file is HTML, so the ~~ ~~ markers show as literal tildes, not strikethrough.
- Follow-up (~23:36 ET): on lines 61, 63, 65 and 67, swapped the ~~X~~ markers for <del>X</del>. Revision d0d32f2 → fee0682: https://gist.github.com/drewarrowood/08b6a6f58398d8e4a2f4acdc59de0a8e/fee06822d91be83d9e622c8432e680f641c3b6ba
  - Verified against d0d32f2: only those 4 lines changed, each only by the tag swap. Inner text, replacement text and the erratum 3 punctuation are unchanged. Description, file set and public visibility are unchanged. The raw revision matches.
