> House writing, credited to the working likeness of Marvin Minsky (8 of Swords · Interference). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

### 2.1 The Lisp versions and how they compare with Python

The lectures show their checks in Common Lisp. Every Python check `reference/checks/lNN_name.py` has a port `reference/checks/lisp/lNN_name.lisp`, run with `sbcl --script` (SBCL 2.5.2), whose output is saved as `reference/checks/lisp/lNN_name_lisp_output.txt`. The Python files are unchanged. Each Lisp output was compared with the Python output by `diff`:

| Lisp file | Same output as Python? |
|---|---|
| `l00_dates.lisp` | identical |
| `l01_snarc.lisp` | identical (same MT19937 stream as Python's `random`) |
| `l02_cycles.lisp` | identical (eigenvalues by Hessenberg QR, printed to the same digits) |
| `l03_steps.lisp` | identical |
| `l04_confocal.lisp` | identical (Bessel J1 and Airy computed in Lisp) |
| `l05_machines.lisp` | identical |
| `l05_spheres.lisp` | E1, E3 and the 8/8 count identical; E2's two residuals differ in rounding noise (Lisp 5.61e-31 and 8.84e-30, Python 6.71e-31 and 6.20e-30), both far below any tolerance |
| `l06_euler.lisp` | identical (22 min 38 s wall clock, 4 min 49 s CPU, on a loaded box) |
| `l06_theorems.lisp` | identical (part B computed in exact rationals) |
| `l07_rosenblatt.lisp` | identical (the first port stalled in part D on a quadratic list-to-array conversion; after filling the design matrices directly into double-float arrays, the whole check ran in 9 min 12 s wall, 2 min 37 s CPU, on a loaded box, same sizes as the Python) |
| `l08_frames.lisp` | identical |
| `l09_klines.lisp` | identical |
| `l10_critics.lisp` | identical |
| `l11_neat_scruffy.lisp` | identical (435 trials of part B have a score tie at the cut; the printed rates are unaffected) |
| `l12_self_model.lisp` | B and C identical. A: the self-printing program is 296 characters in Lisp, 279 in Python, and its comment starts `;;` instead of `#`. D: same answer and same 15,003 steps; the interpreter-to-direct time ratio is 2.2x, 3.0x and 5.0x over three runs on a loaded box (3.3x, 5.2x, 7.1x with the trace; the file keeps the last run), against Python's 108.9x and 171.9x. Lecture XII discusses the difference. |

Three Lisp examples have no Python twin and were written for the lectures: `l00_xor.lisp` (Introductory Lecture), `l08_party_frame.lisp` (Lecture VIII) and `l09_red_paint.lisp` (Lecture IX). Their outputs are saved beside them.

The random checks match because `random-streams.lisp` reproduces Python's Mersenne Twister and NumPy's PCG64 with SeedSequence (and its normal and bounded-integer draws) bit for bit. The NumPy C and Cython source read for that port is kept locally in `reference/sources/numpy-src/` and not committed (see `.gitignore`); it is NumPy's own BSD-licensed code. The linear programs (the perceptron-order checks in Lectures VI, VII and XI) are solved by `linear-programs.lisp`, a phase-1 simplex on the Farkas system with Dantzig pricing, Bland's rule after long degenerate runs, a Harris ratio test and a small right-hand-side perturbation; it gives the same yes/no answers as SciPy's HiGHS on every case printed.

### 2.2 Lean next to the Lisp

Each Lisp example in a lecture that has a Lean counterpart has the Lean statement quoted beside it, copied from `reference/checks/lean/`, with how Lean checks it:

- **Introductory Lecture:** `xor_not_order_one` (proved); `ageOn`, `age_at_death` (`decide`; checks the arithmetic of the ages, not the sources).
- **I:** `reward_up`, `reward_le_one` (proved); the reward table is computed with `#eval` on Lean's own generator.
- **II:** `minsky_5_18` excerpt, `rep_of_ge`, `not_rep` (proved for every s); `cycles_ten` (proved by a general lemma plus `decide`); `typed_examples_same` (`decide`).
- **III:** `mesa_flat`, `islands_factor`, `worst_cases` (`decide`).
- **IV:** `rel`, `table`, `rel_antitone` (proved); `slabFraction` (`#eval` only).
- **V:** `borsuk_ulam_circle` (proved); `tagStep`, `wiki_example` (`decide`); `de_mol_collatz` (`native_decide`).
- **VI:** `theorem_0_8` (proved for every m); `parity_order_ge`, `parity_order_le` (proved for every n); `gamba_parity` (proved for every n); `connected_or_hole_not_order_two` (3 × 3 retina only, `native_decide`).
- **VII:** `epoch`, `rule_on_xor` (`decide`); `xor_not_order_one` (proved).
- **VIII:** `most`, `all'`, `most_fails` (`decide`); `all_holds` (proved).
- **IX:** `accumulate_box_chair_table` (`decide`); `accumulate_antitone` (proved).
- **X:** `must_repeat` (proved for every finite type); `brent` (`#eval` only).
- **XI:** `differences` (`decide`).
- **XII:** `contrary_wins`, `no_universal_predictor` (proved).

Lisp examples with **no Lean counterpart**, because they are numerical, random or timed, or have not been formalised: the eigenvalues, Laplacian map and spread of Lecture II (parts A–C); the hill-climber runs of Lecture III (A); the Airy and Bessel computations of Lecture IV; the Nelder–Mead sphere runs E1–E3 (only the circle case of Borsuk–Ulam is proved), the Post tag runs (C) and the two-counter machines (D, F) of Lecture V; the polynomial of Lecture VI part B, the 3 × 4 retina results of `l06_euler`, and the fact that order 3 is enough (an LP only); Lecture VII parts A, C and D; Lecture VIII parts A, C and D and the party frame; Lecture IX parts A, C and D and the red-paint K-line; Lecture X parts B, C and D; Lecture XI parts B, C and D; Lecture XII parts A, B and D. Lecture I's Lisp table and the Introductory Lecture's date check have Lean files that check only their arithmetic, not the same run.
