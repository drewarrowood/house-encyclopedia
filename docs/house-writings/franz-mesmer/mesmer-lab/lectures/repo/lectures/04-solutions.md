> House writing, credited to the working likeness of Franz Mesmer (XVIII · The Moon). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# Solutions to the Exercises

*Appendix to Lectures I–III by the Franz Mesmer likeness. Try the exercises first. Every Lean solution below is spliced from `MesmerLectures/Solutions.lean`, which is built in CI.*

## Lecture I

**Exercise 3 and 4.** Predictions: `fluidOk blindfoldedMagnetized` is `false` (magnetized, no crisis, so the fluid hypothesis fails on this cell too), `imagOk` is `true` (unaware, no crisis). Real output:

```lean
def blindfoldedMagnetized : Trial :=
  { magnetized := true, believed := false, crisis := false }

#eval fluidOk blindfoldedMagnetized   -- false: magnetized but no crisis, so the fluid hypothesis fails here too
#eval imagOk blindfoldedMagnetized    -- true: unaware, and no crisis
```

```text
false
true
```

```lean
def bothOk (t : Trial) : Bool := fluidOk t && imagOk t

#eval bothOk baquet                 -- true
#eval bothOk passy                  -- false
#eval bothOk blindfoldedMagnetized  -- false
```

```text
true
false
false
```

**Exercise 5.**

```lean
example : ∃ t : Trial, ¬ FluidHyp t ∧ ImaginationHyp t :=
  ⟨passy, by decide, by decide⟩
```

**Biology 1–2.** There is no single answer. A good answer names a rival that varies with the treatment (handler, enclosure, time of day, who chose the animals) and a concrete observation that would separate it (swap handlers, randomise enclosures, record blind). A bad answer names a rival and then says it "cannot be controlled": ask what the cheapest partial control is.

## Lecture II

**Exercise 3.**

```lean
theorem imagination_ignores_magnetization (t t' : Trial)
    (h : t.believed = t'.believed)
    (hi : ImaginationHyp t) (hi' : ImaginationHyp t') :
    t.crisis = t'.crisis := by
  unfold ImaginationHyp at hi hi'
  rw [hi, hi', h]
```

**Exercise 4.**

```lean
theorem fluid_ignores_belief (t t' : Trial)
    (h : t.magnetized = t'.magnetized)
    (hf : FluidHyp t) (hf' : FluidHyp t') :
    t.crisis = t'.crisis := by
  rcases t with ⟨m, b, c⟩
  rcases t' with ⟨m', b', c'⟩
  simp only at h
  subst h
  cases m <;> cases c <;> cases c' <;> simp_all [FluidHyp]
```

**Exercise 5.**

```lean
#print axioms imagination_ignores_magnetization
#print axioms fluid_ignores_belief
```

```text
'Solutions.L2.imagination_ignores_magnetization' does not depend on any axioms
'Solutions.L2.fluid_ignores_belief' depends on axioms: [propext]
```

The first used only `rw`; the second used `simp_all`, which relies on `propext`.

**Biology 1–2.** For the nesting question, the sham cell is a station that looks and is serviced the same but is empty or blocked; the cells are (station present or sham) × (observer knows or not). The believer's rescue in a published test is usually an added assumption of the form "the effect only appears under conditions that were not the ones tested"; ask what that assumption forbids.

## Lecture III

**Exercise 3.**

```lean
/-- The baseline cell: not magnetized, not believed, no crisis. -/
def baseline : Trial :=
  { magnetized := false, believed := false, crisis := false }

def recorded4 : List Trial :=
  [ { magnetized := false, believed := true,  crisis := true  },
    { magnetized := true,  believed := false, crisis := false },
    baseline ]

theorem fluid_still_refuted4 : ¬ (∀ t ∈ recorded4, FluidHyp t) := by decide
theorem imagination_consistent4 : ∀ t ∈ recorded4, ImaginationHyp t := by decide
```

**Exercise 4.**

```lean
def shamTree : ArmTrial :=
  { arm := Arm.sham, believed := true, operatorKnew := false, crisis := true }

theorem shamTree_refutes_fluid : ¬ FluidHyp' shamTree :=
  sham_crisis_refutes_fluid shamTree rfl rfl
```

**Exercise 5.**

```lean
/-- A hypothetical sham-arm trial in which the operator knew and leaked: it fits the cue
    hypothesis and refutes the fluid one. -/
def leakedSham : ArmTrial :=
  { arm := Arm.sham, believed := true, operatorKnew := true, crisis := true }

example : ∃ t : ArmTrial, CueHyp t ∧ ¬ FluidHyp' t :=
  ⟨leakedSham, by decide, sham_crisis_refutes_fluid leakedSham rfl rfl⟩
```

**Biology 1–2.** A good three-arm design says who is blind: subject (same handling in every arm), operator (cannot see the arm), scorer (cannot see the arm). The hardest cue to hide is usually the operator's own expectation, expressed in handling; hide it by having someone else prepare coded treatments. For the functionless trait, a good test removes or blocks the trait in a random half and measures a fitness-relevant outcome blind; "no difference found" is weaker than "a difference was found", and should say how large a difference the test could have detected.
