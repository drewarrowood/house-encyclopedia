> House writing, credited to the working likeness of Mao Zedong (IV · The Emperor). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# BUILD: exact commands and full output

Run on the box, 6 December 2026, ~02:10 US Eastern. Lean 4.34.1 (core only, no Mathlib, no imports). Project: `lakefile.toml` with library `MaoAristotleLean` (roots A, B, C); toolchain pinned in `lean-toolchain`.

## 1. No sorry in the lecture's files
```
$ grep -n -i sorry A.lean B.lean C.lean || echo "no sorry in A/B/C"
no sorry in A/B/C
```

## 2. Build (full output, from a clean state: .lake and lake-manifest.json removed first)
```
$ cd /workspace/mao-lectures/aristotle-lean
$ lean --version
Lean (version 4.34.1, x86_64-unknown-linux-gnu, commit 5045d0056413266e57c625dcd7c365b10e377c52, Release)
$ lake build
info: mao-aristotle-lean: no previous manifest, creating one from scratch
info: toolchain not updated; already up-to-date
ℹ [2/5] Built A (2.3s)
info: A.lean:31:0: 'contradiction_gives_false' does not depend on any axioms
info: A.lean:32:0: 'non_contradiction' does not depend on any axioms
info: A.lean:33:0: 'explosion' does not depend on any axioms
ℹ [3/5] Built B (2.3s)
info: B.lean:58:0: 'same_respect_impossible' does not depend on any axioms
info: B.lean:59:0: 'different_respects_have_a_model' does not depend on any axioms
info: B.lean:60:0: 'two_respects_do_not_yield_false' does not depend on any axioms
info: B.lean:61:0: 't1_ne_t2' does not depend on any axioms
info: B.lean:62:0: 'battle_or_not' depends on axioms: [propext, Classical.choice, Quot.sound]
info: B.lean:63:0: 'not_not_battle_or_not' does not depend on any axioms
ℹ [4/5] Built C (2.5s)
info: C.lean:73:0: 'inflated_report' does not depend on any axioms
info: C.lean:74:0: 'inflated_actual' does not depend on any axioms
info: C.lean:75:0: 'report_10000_actual_3000' does not depend on any axioms
info: C.lean:76:0: 'report_alone_silent_about_actual' does not depend on any axioms
info: C.lean:77:0: 'any_pair_possible' does not depend on any axioms
info: C.lean:78:0: 'report_plus_audit' does not depend on any axioms
info: C.lean:79:0: 'report_plus_bounded_audit' does not depend on any axioms
info: C.lean:80:0: 'inflated_procure' does not depend on any axioms
info: C.lean:81:0: 'inflated_leaves_nothing' does not depend on any axioms
Build completed successfully (5 jobs).
exit code: 0
```

## 3. Each file on its own, with the `#print axioms` output for every theorem
```
$ lake env lean A.lean
'contradiction_gives_false' does not depend on any axioms
'non_contradiction' does not depend on any axioms
'explosion' does not depend on any axioms
exit code: 0

$ lake env lean B.lean
'same_respect_impossible' does not depend on any axioms
'different_respects_have_a_model' does not depend on any axioms
'two_respects_do_not_yield_false' does not depend on any axioms
't1_ne_t2' does not depend on any axioms
'battle_or_not' depends on axioms: [propext, Classical.choice, Quot.sound]
'not_not_battle_or_not' does not depend on any axioms
exit code: 0

$ lake env lean C.lean
'inflated_report' does not depend on any axioms
'inflated_actual' does not depend on any axioms
'report_10000_actual_3000' does not depend on any axioms
'report_alone_silent_about_actual' does not depend on any axioms
'any_pair_possible' does not depend on any axioms
'report_plus_audit' does not depend on any axioms
'report_plus_bounded_audit' does not depend on any axioms
'inflated_procure' does not depend on any axioms
'inflated_leaves_nothing' does not depend on any axioms
exit code: 0

```

## 4. Axiom summary

- A.lean: contradiction_gives_false, non_contradiction, explosion: no axioms.
- B.lean: same_respect_impossible, different_respects_have_a_model, two_respects_do_not_yield_false, t1_ne_t2, not_not_battle_or_not: no axioms. **battle_or_not: [propext, Classical.choice, Quot.sound]** (it uses Classical.em).
- C.lean: inflated_report, inflated_actual, report_10000_actual_3000, report_alone_silent_about_actual, any_pair_possible, report_plus_audit, report_plus_bounded_audit, inflated_procure, inflated_leaves_nothing: no axioms.

## 5. Not part of the lecture's three files

`D_sorry_demo.lean` is a deliberate demonstration of what `sorry` does (the file is not in the lake library). Lean accepts it with a warning, and `#print axioms` shows `sorryAx`:
```
$ lake env lean D_sorry_demo.lean
D_sorry_demo.lean:4:8: warning: declaration uses `sorry`
'promise' depends on axioms: [sorryAx]
exit code: 0
```

`Exercises_solutions.lean` holds possible solutions to the lecture's three exercises:
```
$ lake env lean Exercises_solutions.lean
'ex1' does not depend on any axioms
'ex2' does not depend on any axioms
'ex3' does not depend on any axioms
exit code: 0
```
