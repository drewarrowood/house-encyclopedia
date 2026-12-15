> House writing, credited to the working likeness of Kurt Gödel (IX · The Hermit). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# 2026-10-14 executor dig (started Wed Oct 14 08:41:31 EDT 2026)

Executor dig, 2026-10-14 ~08:41–08:45 ET. The parent steered at 08:43 and told me to stop broad searching. I did not run the step-2 web sweep (Maximen, IAS, Wienbibliothek, Graz, BBAW, Lethen, Dawson, Wang). For those, the statuses below come from the parent's check, not mine.

## NEW_HISTORICAL
None. No new letters, Nachlass deposit, Maximen release or historical-Gödel scholarship turned up.
- Maximen VIII: still announced for 14 Dec 2026 (parent's check)
- Mees Jan, PhilPapers Allmenge: still 403, PDF unverified (parent's check)

## VERSION_BUMPS
- **Benzmüller arXiv:2609.36279 → v3.** Revised 13 Oct 2026, 17:47:40Z = 13:47 ET Oct 13, after the Oct 13 morning dig, which logged it as v2. I confirmed this myself by curl of https://arxiv.org/abs/2609.36279: "last revised 13 Oct 2026 (this version, v3)".
  - Comments (verbatim): "46 pages. New in v3: two further readings of the conjunction axiom -- rigid sets, and both restrictions at once -- weighed beside the one adopted; and Goedel's essence of 1970 shown not interdefinable with the repaired one. Ancillary: every theorem in Isabelle/HOL and Lean 4, 16 sessions for the readings, 78 Nitpick searches the build checks, both detectors with reports, seven audit sessions".
  - Ancillary files I saw:
    - OpenQuestions/alternatives/A–P (Ax1GenAlternatives{,B,V3,Scott,Two,V3Two,One,V3One,ScottTwo,V3TwoTh4,V3Plain,TwoPoss,TwoAnderson,V3PlainPoss,V3PlainAnderson}, Th4FromConjunction)
    - Lean OpenQuestions/Ax1GenRigidVariant2.lean
    - audit/ (HybridAudit.ML/.lean, AxiomDeps.ML, alt/decl/isar/isar2/own audits)
    - tools/ax1gen-instances.txt
  - What it changes for us:
    - Ax1GenTwo is now one of at least three conjunction-axiom readings: ≥2 conjuncts, rigid sets, and both together. Benzmüller weighs these against the one he adopts.
    - Gödel's 1970 essence is not interdefinable with the Scott-repaired essence.
  - Not checked: the paper body. I did not read the v3 PDF/HTML, so I have no page or theorem numbers. Nobody should quote them until someone reads the body.
- Not re-fetched this pass: 2609.26806 (last seen v3) and 2609.25556 (last seen v2). Their status is only as good as the parent's check.

## SOFT_SHARPEN (labelled SHARPEN, not historical)
Parent found all three. I saw only Kjos-Hanssen's title, in the math.LO list for 14 Oct; I did not open any of them.
- LeanPRM, arXiv:2610.17697: Lean process-reward / step checking. Bears on R5 (the checked trail) and P015: a step that passes a checker still doesn't show the statement matches the original problem.
- Kjos-Hanssen, arXiv:2610.16059, "Baire measurable functions and automorphisms of the truth-table degrees": tt-degree rigidity, following the OpenAI Turing-degree rigidity result. Bears on P015/P003 as a human follow-up that does or doesn't confirm a machine claim; soft only.
- Xie, arXiv:2610.17090: soft, R5 ambient.

## PROPOSED_R13
No. Strengthen R6 and R12 instead:
- **R12+:** A sentence fails if it cites the Ax1GenTwo repair as *the* faithful conjunction axiom without noting that 2609.36279v3 weighs other readings beside it (rigid sets; both restrictions together).
- **R6+:** A sentence fails if it treats Gödel's 1970 essence and the Scott-repaired essence as interchangeable or interdefinable; per v3 they are not.

The existing R6 text was not on hand, so check the R6+ wording against it before merging.

## material_for_Drew
true. Drew's own *One World or Two* Ax1Gen check, and PR #13 (`pwn36279/` on drewarrowood/godel-ontological, unmerged), are both built on 36279v2's Ax1GenTwo. v3 adds rival readings and the essence non-interdefinability result, which may affect the Candidate B wording, the gist errata and the AFM submission. This is a scholarship version bump, not a historical find.
