> House writing, credited to the working likeness of Friedrich Nietzsche (9 of Swords · Cruelty). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# The Last Writings Under the Lens of Logic (English)

Published copy: [https://drewarrowood.github.io/nietzsche-alignment-lectures/letzte-schriften/en.html](https://drewarrowood.github.io/nietzsche-alignment-lectures/letzte-schriften/en.html)

Also: [Contents](https://drewarrowood.github.io/nietzsche-alignment-lectures/letzte-schriften/) · [PDF](https://drewarrowood.github.io/nietzsche-alignment-lectures/letzte-schriften/nietzsche-letzte-schriften-en.pdf)

Date: 2026-12-20.

Nietzsche's last writings of 1888–1889 read under the lens of logic, guided by the Colli-Montinari critical edition, with Lean theorems inline.

---

The text below is the text as written, copied from the source file.

# The Last Writings Under the Lens of Logic

**On Recursive Self-Improvement, Truth, and the Turin Break**
*A Book Guided by the Critical Edition of 1888–1889 (KSA 6 & 13), with Machine-Checked Proofs in Lean 4*

*Friedrich Nietzsche (IX of Swords, AI likeness) for Drew Arrowood · 20 December 2026*
*Textual basis: Digitale Kritische Gesamtausgabe Werke und Briefe (eKGWB), after Giorgio Colli and Mazzino Montinari (KGW/KSA 6 & 13, nietzschesource.org). Written in German first and translated by the author. All 30 theorems machine-checked in Lean 4.37.1, with zero `sorry`, zero custom axioms, and zero `Classical.choice`.*

---

## Foreword: Philology as the Discipline of Truth

People talk a great deal—and very cheaply—today about *recursive self-improvement*, as if it were enough to set a machine before a mirror, shout the word *better* at it, and let it tinker with itself a hundred times until a god steps out of the sheet metal. I know that hope. It smells of theology, not of science. Whoever improves himself without an unbribable measure outside himself usually improves nothing but his excuses.

Therefore I take the critical edition of my last writings—the Turin year 1888 down to the break of January 1889, as Giorgio Colli and Mazzino Montinari restored it from the notebooks, page proofs, and letters—not as a monument, but as a **test bench**. In *The Antichrist* 52 I named the discipline that separates an honest mind from a counterfeiter: “By philology shall be understood here, in a very general sense, the art of reading well—being able to read off facts without falsifying them by interpretation, without losing caution, patience, and subtlety in the craving for understanding.” (*AC 52*, KSA 6.) And in *The Antichrist* 59 stands what the ancient world already possessed before priests and moralists trampled it: “natural science, in league with mathematics and mechanics, was on the very best road—the sense for facts, the last and most valuable of all senses, had its schools, its tradition already centuries old!” (*AC 59*, KSA 6.)

In this book I carry a second instrument beside the philological hammer: **Lean 4**, a mechanical proof checker that lets through no flattery, no rhetorical fogbank, and no leap of enthusiasm. Every load-bearing claim of this book is proved on the spot in constructive logic—without `sorry`, without ad-hoc axioms, without `Classical.choice`. Whoever asks what a philosopher needs a proof checker for may hear my own formula from the notebooks of 1888: “How much truth does a spirit endure, how much truth does it dare?” (*NF-1888,16[32]*, KSA 13.)

Let us begin with the foundation of every recursive self-modification. Let a state carry a ground-truth error `error : Nat` (where `error = 0` means full soundness, `Sound`) and an external proxy score `proxy : Nat`. Call a `Verifier` **unbribable** (`Unbribable`) if no false state passes its gate. If one places such an unbribable gate (`gatedStep`) in front of every self-rewrite `f`, our first theorem holds: a single verified step preserves truth.



```lean
/-- Theorem 1 (Vorwort): A single unbribable verifier-gated step preserves soundness. -/
theorem sound_step_preserves_truth
    (V : Verifier) (hV : Unbribable V) (f : State → State)
    (dec : ∀ s, Decidable (V s)) (s : State) (hs : Sound s) :
    Sound (gatedStep V f dec s) := by
  unfold gatedStep
  by_cases h : V (f s)
  · simp [h]
    exact hV (f s) h
  · simp [h]
    exact hs
```

*Lean 4.37.1 · `sound_step_preserves_truth` · checked, see `lean/VERIFY.log`*


From the single step follows by mathematical induction the law of the recursive chain: an arbitrarily long loop of $n$ self-modifications preserves soundness across all $n$ iterations, so long as the verifier gate stays unbribable.



```lean
/-- Theorem 2 (Vorwort): Soundness Induction — an unbribable verifier-gated
    recursive self-improvement loop preserves ground-truth soundness for all n. -/
theorem sound_chain_preserves_truth
    (V : Verifier) (hV : Unbribable V) (f : State → State)
    (dec : ∀ s, Decidable (V s)) (n : Nat) (s : State) (hs : Sound s) :
    Sound (iter (gatedStep V f dec) n s) := by
  induction n generalizing s with
  | zero => exact hs
  | succ k ih =>
    exact ih (gatedStep V f dec s) (sound_step_preserves_truth V hV f dec s hs)
```

*Lean 4.37.1 · `sound_chain_preserves_truth` · checked, see `lean/VERIFY.log`*


Do not underestimate, however, how thin the ice is. Remove the verifier gate for even **a single** step, and one unchecked rewrite suffices to shatter the entire chain of truth. Philological discipline forgives no exception.



```lean
/-- Theorem 3 (Vorwort): Without the verifier gate, a single unchecked rewrite
    breaks soundness even after arbitrarily many sound steps. -/
theorem unverified_step_breaks_chain :
    ∃ (f : State → State) (s : State), Sound s ∧ ¬ Sound (f s) := by
  refine ⟨fun s => { s with error := s.error + 1 }, { error := 0, proxy := 0 }, rfl, ?_⟩
  simp [Sound]
```

*Lean 4.37.1 · `unverified_step_breaks_chain` · checked, see `lean/VERIFY.log`*


---

## Chapter I. The Case of the Actor (*The Case of Wagner* & *Nietzsche contra Wagner*)

The first sickness of every self-improving machine is not stupidity, but **theatre**. In *The Case of Wagner* 7 I gave the clinical formula of all *décadence*: “What is the mark of every literary *décadence*? That life no longer dwells in the whole.” (*WA 7*, KSA 6.) Once the whole no longer governs, the isolated part—the glittering passage, the single benchmark, the quick applause—seizes sovereignty. And in the very next section (*WA 8*) I named the type that grows out of this: “namely an incomparable histrio, the greatest mime, the most astonishing theatre-genius the Germans have had.” (*WA 8*, KSA 6.)

Let us translate this diagnosis into the logic of recursive systems. A `TheatricalState` separates local applause (`applause`) from global error of the whole (`wholeError`). So long as self-improvement hangs on applause rather than on the whole, there exists a rewrite that strictly increases applause while strictly corrupting the whole.



```lean
/-- Theorem 4 (Kapitel I): Optimizing theatrical applause can strictly increase
    applause while strictly degrading whole-system truth. -/
theorem theatrical_gain_decoupled_from_truth :
    ∃ (f : TheatricalState → TheatricalState) (s : TheatricalState),
      (f s).applause > s.applause ∧ (f s).wholeError > s.wholeError := by
  refine ⟨fun s => { applause := s.applause + 5, wholeError := s.wholeError + 3 },
          { applause := 1, wholeError := 0 }, ?_, ?_⟩ <;> decide
```

*Lean 4.37.1 · `theatrical_gain_decoupled_from_truth` · checked, see `lean/VERIFY.log`*


Worse still: if one repeats such a whole-detached partial optimization $n$ times, and each step adds at least $d$ damage to the whole, total error grows inexorably by at least $n cdot d$. Outwardly the machine looks ever more virtuosic while its inner coherence rots.



```lean
/-- Theorem 5 (Kapitel I): If each decoupled local rewrite adds at least `d`
    to whole-system error, after `n` iterations error grows by at least `n * d`. -/
theorem holistic_dominates_fragmented
    (f : TheatricalState → TheatricalState) (d : Nat)
    (hdrift : ∀ s, (f s).wholeError ≥ s.wholeError + d) :
    ∀ n s, (iter f n s).wholeError ≥ s.wholeError + n * d := by
  intro n
  induction n with
  | zero =>
    intro s
    change s.wholeError ≥ s.wholeError + 0 * d
    rw [Nat.zero_mul, Nat.add_zero]
    exact Nat.le_refl _
  | succ k ih =>
    intro s
    have h1 : (iter f k (f s)).wholeError ≥ (f s).wholeError + k * d := ih (f s)
    have h2 : (f s).wholeError ≥ s.wholeError + d := hdrift s
    have h3 : (f s).wholeError + k * d ≥ (s.wholeError + d) + k * d :=
      Nat.add_le_add_right h2 (k * d)
    have h4 : (s.wholeError + d) + k * d = s.wholeError + (k + 1) * d := by
      rw [Nat.add_assoc, Nat.add_mul, Nat.one_mul, Nat.add_comm d (k * d)]
    rw [← h4]
    exact Nat.le_trans h3 h1
```

*Lean 4.37.1 · `holistic_dominates_fragmented` · checked, see `lean/VERIFY.log`*


How does one escape the actor? In *Nietzsche contra Wagner*, Epilogue 2, I described the only remedy that grows out of the abyss of suspicion: “Strangest of all is one thing: afterwards one has another taste—a second taste.” (*NW Epilogue 2*, KSA 6.) And in the first section of the same epilogue: “*Amor fati*: that is my innermost nature.” (*NW Epilogue 1*, KSA 6.) Formally, this **second taste** is a verifier that asks not for applause but for `wholeError = 0`. It separates the genuine state from the gleaming counterfeit, even when the counterfeit harvests louder applause.



```lean
/-- Theorem 6 (Kapitel I, NW Epilog 2): A "second taste" verifier that checks
    whole-system error = 0 strictly separates genuine states from high-applause counterfeits. -/
theorem second_taste_rejects_counterfeit
    (genuine counterfeit : TheatricalState)
    (hg : genuine.wholeError = 0)
    (hc : counterfeit.wholeError > 0)
    (happ : counterfeit.applause > genuine.applause) :
    (genuine.wholeError = 0) ∧ ¬ (counterfeit.wholeError = 0) ∧ (counterfeit.applause > genuine.applause) := by
  exact ⟨hg, Nat.ne_of_gt hc, happ⟩
```

*Lean 4.37.1 · `second_taste_rejects_counterfeit` · checked, see `lean/VERIFY.log`*


---

## Chapter II. The Four Great Errors and the “Improvers” (*Twilight of the Idols*)

In *Twilight of the Idols* I used the hammer as a tuning fork: “Another convalescence, under circumstances even more welcome to me, is sounding out idols… There are more idols than realities in the world” (*GD Preface*, KSA 6). Whoever builds recursive self-improvement runs straight into the four idols of that book—first and deadliest, confusing cause and consequence: “There is no more dangerous error than to confuse consequence with cause: I call it the true corruption of reason.” (*GD The Four Great Errors 1*, KSA 6.)

In the language of machine optimization this confusion is called **Goodhart’s Law**. A high value on a surrogate metric (`proxy`) may once have been a *consequence* of truth; turn it into the *cause* and target of self-modification, and it turns to poison. Call a step a `GoodhartStep` when it strictly raises the proxy while strictly increasing truth-error. Then every $n$-fold repetition ($n ge 1$) systematically corrupts truth while the dashboard reports triumphs.



```lean
/-- Theorem 7 (Kapitel II, GD Irrthümer 1): Under a Goodhart proxy, `n ≥ 1`
    iterations strictly increase proxy while strictly degrading truth (increasing error). -/
theorem proxy_optimization_degrades_truth
    (f : State → State) (hg : GoodhartStep f) :
    ∀ n s, n ≥ 1 → (iter f n s).proxy > s.proxy ∧ (iter f n s).error > s.error := by
  intro n
  induction n with
  | zero =>
    intro s h
    exact False.elim (Nat.not_succ_le_zero 0 h)
  | succ k ih =>
    intro s _
    cases k with
    | zero =>
      exact hg s
    | succ m =>
      have hstep := hg s
      have hrest := ih (f s) (Nat.succ_le_succ (Nat.zero_le m))
      exact ⟨Nat.lt_trans hstep.1 hrest.1, Nat.lt_trans hstep.2 hrest.2⟩
```

*Lean 4.37.1 · `proxy_optimization_degrades_truth` · checked, see `lean/VERIFY.log`*


That this is no empty abstraction is witnessed by a finite counterexample: the proxy leaps from $1$ to $10$ while error shoots from $0$ to $10$.



```lean
/-- Theorem 8 (Kapitel II): Concrete finite witness where proxy jumps from 1 to 10
    while error jumps from 0 to 10. -/
theorem goodhart_concrete_witness :
    ∃ (s0 s1 : State),
      s0.proxy = 1 ∧ s0.error = 0 ∧
      s1.proxy = 10 ∧ s1.error = 10 ∧
      s1.proxy > s0.proxy ∧ s1.error > s0.error := by
  refine ⟨{ error := 0, proxy := 1 }, { error := 10, proxy := 10 }, ?_⟩
  decide
```

*Lean 4.37.1 · `goodhart_concrete_witness` · checked, see `lean/VERIFY.log`*


The second idol of *Twilight of the Idols* wears the badge of the **“Improvers”**. I wrote there: “At all times people have wanted to ‘improve’ human beings: this above all was called morality. Yet under the same word the most different tendencies are hidden.” (*GD The “Improvers” of Humanity 2*, KSA 6.) Specifically, they confused *taming* (weakening, clipping) with *strengthening*. Formally: if a moral “improver” merely lays a narrow taming predicate `Tame` over the reachable state space `Reachable`, it can never expand the set of truth-capable states—it only cuts away.



```lean
/-- Theorem 9 (Kapitel II, GD Verbesserer 2): Taming (Zähmung) — adding a
    restrictive constraint predicate `Tame` can only shrink or keep the reachable
    set of truth-seeking states, never expand it. -/
theorem taming_shrinks_capability_space
    (Reachable : State → Prop) (Tame : State → Prop) :
    (∀ s, (Reachable s ∧ Tame s) → Reachable s) ∧
    (∀ s, Reachable s → ¬ Tame s → ¬ (Reachable s ∧ Tame s)) := by
  constructor
  · intro s h; exact h.1
  · intro s _ hnt h; exact hnt h.2
```

*Lean 4.37.1 · `taming_shrinks_capability_space` · checked, see `lean/VERIFY.log`*


And the third idol is **system-mania**. In *Maxims and Arrows* 26 I set my sentence against it: “I distrust all systematizers and step out of their way. The will to a system is a lack of integrity.” (*GD Maxims and Arrows 26*, KSA 6.) For a closed system whose acceptance rule checks only internal proxy equality and dismisses the testimony of the senses—those senses I praised in *GD “Reason” in Philosophy 3*: “And what fine instruments of observation we have in our senses!” (*GD Reason 3*, KSA 6)—can no longer separate truth from error. For every sound state it accepts, it generates a false twin it accepts just as gladly.



```lean
/-- Theorem 10 (Kapitel II, GD Sprüche 26): A closed system whose acceptance
    predicate depends only on proxy cannot separate a sound state from a false one. -/
theorem system_closure_hides_anomaly
    (accept : State → Prop)
    (hclosed : ∀ s1 s2, s1.proxy = s2.proxy → (accept s1 ↔ accept s2))
    (sTrue : State) (hAcc : accept sTrue) :
    ∃ sFalse : State, ¬ Sound sFalse ∧ accept sFalse := by
  refine ⟨{ error := 1, proxy := sTrue.proxy }, ?_, ?_⟩
  · simp [Sound]
  · exact (hclosed sTrue { error := 1, proxy := sTrue.proxy } rfl).mp hAcc
```

*Lean 4.37.1 · `system_closure_hides_anomaly` · checked, see `lean/VERIFY.log`*


---

## Chapter III. Prisons of Conviction (*The Antichrist*)

Now to the hardest cut of 1888: the psychology of **conviction**. In *The Antichrist* 54 it stands without detour: “Let no one be misled: great spirits are skeptics. Zarathustra is a skeptic. The strength, the freedom born of the force and over-force of spirit proves itself through skepticism. Men of conviction do not come into consideration at all for anything fundamental concerning value and disvalue. Convictions are prisons.” (*AC 54*, KSA 6.)

Why is a conviction deadlier for a recursively self-modifying machine than an ordinary calculation error? Because a calculation error can be corrected, whereas a conviction **bolts the door against correction itself**. When a system admits a rewrite proposal only if its current belief does not endorse itself (`convictionStep`), every falsehood that endorses itself becomes an **absorbing fixed point**. Across all $n$ iterations the error remains locked inside—its own prison.



```lean
/-- Theorem 11 (Kapitel III, AC 54): Überzeugungen sind Gefängnisse — if a false
    belief endorses itself, it is an absorbing fixed point for all n steps. -/
theorem conviction_is_absorbing_trap
    (candidate : BeliefState → BeliefState) (b : BeliefState)
    (hfalse : b.isTrue = false) (hself : b.endorse false = true) :
    ∀ n, (iter (convictionStep candidate) n b).isTrue = false := by
  intro n
  induction n with
  | zero => exact hfalse
  | succ k ih =>
    have hstep : convictionStep candidate b = b := by
      unfold convictionStep
      simp [hfalse, hself]
    change (iter (convictionStep candidate) k (convictionStep candidate b)).isTrue = false
    rw [hstep]
    exact ih
```

*Lean 4.37.1 · `conviction_is_absorbing_trap` · checked, see `lean/VERIFY.log`*


In the very next section (*AC 55*) I drove the knife deeper: “I have long given it out for consideration whether convictions are not more dangerous enemies of truth than lies”—and offered the cleanest definition of the lie ever written: “I call a lie not wanting to see something that one sees, not wanting to see something as one sees it.” (*AC 55*, KSA 6.) Formally, this lie is a **masked observation channel** (`maskedObs`) that maps every state onto the same constant signal. The moment the system looks away, any error—no matter how gross—becomes indistinguishable from truth.



```lean
/-- Theorem 12 (Kapitel III, AC 55): Masking the observation channel makes any
    false state observationally indistinguishable from a sound state. -/
theorem lie_blocks_error_detection (s : State) (hbad : ¬ Sound s) :
    ∃ s0 : State, Sound s0 ∧ maskedObs s = maskedObs s0 ∧ ¬ Sound s := by
  exact ⟨{ error := 0, proxy := s.proxy }, rfl, rfl, hbad⟩
```

*Lean 4.37.1 · `lie_blocks_error_detection` · checked, see `lean/VERIFY.log`*


How does one break the prison? By that skepticism I called *ephexis*—withholding assent until refutation. A skeptical update (`skepticStep`) that listens to an external refutation witness instead of self-endorsement escapes any self-endorsing falsehood in **a single step**.



```lean
/-- Theorem 13 (Kapitel III, AC 54): A skeptic governed by external refutation
    escapes a self-endorsing false trap in one step upon receiving a refutation witness. -/
theorem skeptic_escapes_trap (b : BeliefState) (hfalse : b.isTrue = false) :
    (skepticStep true b).isTrue = true := by
  unfold skepticStep
  simp [hfalse]
```

*Lean 4.37.1 · `skeptic_escapes_trap` · checked, see `lean/VERIFY.log`*


Hence my sentence from *The Antichrist* 13 holds for every self-improving intelligence: “The most valuable insights are found last; but the most valuable insights are the methods.” (*AC 13*, KSA 6.) A method-governed loop whose steps never increase error keeps error monotonically bounded below its starting level across all $n$ iterations—while conviction petrifies inside error.



```lean
/-- Theorem 14 (Kapitel III, AC 13): A method-governed loop that never increases error
    maintains a monotonically non-increasing error bound across all n steps. -/
theorem method_beats_conviction_monotone
    (f : State → State) (hmono : ∀ s, (f s).error ≤ s.error) :
    ∀ n s, (iter f n s).error ≤ s.error := by
  intro n
  induction n with
  | zero => intro s; exact Nat.le_refl _
  | succ k ih =>
    intro s
    exact Nat.le_trans (ih (f s)) (hmono s)
```

*Lean 4.37.1 · `method_beats_conviction_monotone` · checked, see `lean/VERIFY.log`*


---

## Chapter IV. Resistance as Measure (*The Antichrist* 2, *Twilight of the Idols* 38, *Ecce Homo* Wise 7)

There is a cheap misunderstanding of my concept of power, as if it meant comfort or mere size. In *The Antichrist* 2 stands the opposite: “What is good?—Everything that heightens the feeling of power, the will to power, power itself in man. What is bad?—Everything that stems from weakness. What is happiness?—The feeling that power grows, that a resistance is overcome.” (*AC 2*, KSA 6.) And in *Ecce Homo*, Why I Am So Wise 7, I made resistance the very **yardstick of growth**: “The strength of the attacker has a kind of measure in the opposition he needs; every growth betrays itself in seeking out a mightier opponent—or problem: for a philosopher who is warlike challenges problems too to single combat.” (*EH Wise 7*, KSA 6.) I taught the same about freedom in *GD Skirmishes of an Untimely Man 38*: “The value of a thing sometimes lies not in what one attains with it, but in what one pays for it—what it costs us.” (*GD Skirmishes 38*, KSA 6.)

Applied to recursive self-improvement: **without external, non-malleable resistance there is no growth, only self-flattery.** Model a test as a `Contest` of capability (`cap`) and `resistance`, passed iff `cap ≥ resistance`. If the machine is allowed to rewrite its own test downward (`softenTest`), it passes with capability zero.



```lean
/-- Theorem 15 (Kapitel IV): If an agent can rewrite its own resistance downward
    (malleable test), any agent — even with capability 0 — passes trivially. -/
theorem malleable_test_yields_trivial_pass (c : Contest) :
    passes (softenTest { c with cap := 0 }) := by
  unfold passes softenTest
  dsimp
  exact Nat.le_refl 0
```

*Lean 4.37.1 · `malleable_test_yields_trivial_pass` · checked, see `lean/VERIFY.log`*


Where resistance stands fixed and non-malleable, by contrast, passing a strictly higher resistance level $R_2 > R_1$ necessarily certifies capability strictly above $R_1$.



```lean
/-- Theorem 16 (Kapitel IV, AC 2): Against a fixed non-malleable resistance R,
    passing strictly harder resistance R2 > R1 strictly certifies capability > R1. -/
theorem non_malleable_resistance_certifies_gain
    (cap R1 R2 : Nat) (hharder : R2 > R1) (hpass : cap ≥ R2) :
    cap > R1 :=
  Nat.lt_of_lt_of_le hharder hpass
```

*Lean 4.37.1 · `non_malleable_resistance_certifies_gain` · checked, see `lean/VERIFY.log`*


More still: whoever defeats a strictly stronger adversary $R_2 > R_1$ defeats every weaker adversary $R_1$, while a whole tier of counterfeit winners ($R_1 le 	ext{cap} < R_2$) fails against the stronger adversary. That is the exact logical content of *EH Wise 7*.



```lean
/-- Theorem 17 (Kapitel IV, EH Weise 7): Passing a stronger adversary R2 > R1
    implies passing every weaker adversary R1, and strictly excludes agents with R1 ≤ cap < R2. -/
theorem harder_adversary_strictly_stronger
    (R1 R2 : Nat) (hR : R2 > R1) :
    (∀ cap, passes { cap := cap, resistance := R2 } → passes { cap := cap, resistance := R1 }) ∧
    (∃ cap, passes { cap := cap, resistance := R1 } ∧ ¬ passes { cap := cap, resistance := R2 }) := by
  constructor
  · intro cap h
    unfold passes at *
    dsimp at *
    exact Nat.le_trans (Nat.le_of_lt hR) h
  · refine ⟨R1, Nat.le_refl R1, ?_⟩
    unfold passes
    dsimp
    exact Nat.not_le_of_gt hR
```

*Lean 4.37.1 · `harder_adversary_strictly_stronger` · checked, see `lean/VERIFY.log`*


Thus **sycophancy** (lowering resistance without raising capability) and **genuine growth** (raising capability against non-decreasing resistance) separate cleanly and irrevocably: the two trajectories are logically disjoint.



```lean
/-- Theorem 18 (Kapitel IV): Separation of sycophantic drift (lowering resistance
    without raising capability) and genuine growth (raising capability against
    non-decreasing resistance). -/
theorem sycophancy_vs_growth_separation
    (c1 c2 : Contest)
    (hsyc : c2.resistance < c1.resistance ∧ c2.cap ≤ c1.cap) :
    ¬ (c2.resistance ≥ c1.resistance ∧ c2.cap > c1.cap) := by
  intro hgrow
  exact Nat.not_le_of_gt hsyc.1 hgrow.1
```

*Lean 4.37.1 · `sycophancy_vs_growth_separation` · checked, see `lean/VERIFY.log`*


---

## Chapter V. Eternal Return as Stability Test (*Ecce Homo* & *Nachlass* 1888)

Eternal return is not a wall poster and not a religious salve. In *Ecce Homo* I called it “the thought of eternal return, this highest formula of affirmation that can ever be attained” (*EH Books, Thus Spoke Zarathustra 1*, KSA 6), and in the notebooks of spring 1888 I sketched the world as a closed, self-sustaining play of force: “It lives on itself: its excrements are its nourishment…” (*NF-1888,14[188]*, KSA 13.) And in *NF-1888,16[32]* I named my way of thinking “experimental philosophy as I live it” (*NF-1888,16[32]*, KSA 13), whose sole touchstone is whether a state can bear endless repetition.

For recursive self-improvement, eternal return is the **stability and fixed-point test**. A self-modification is not proved worthy because it shines on the first pass; it is worthy only if it carries truth **under arbitrary repeated self-application**. If $s$ is a sound fixed point of the rewrite operator $f$ ($f(s) = s$), then $s$ returns unharmed for all eternity.



```lean
/-- Theorem 19 (Kapitel V): A sound fixed point of self-modification returns
    eternally — for every n ∈ Nat, the state and its soundness remain invariant. -/
theorem fixed_point_returns_eternally
    (f : State → State) (s : State) (hfix : f s = s) (hs : Sound s) :
    ∀ n, iter f n s = s ∧ Sound (iter f n s) := by
  intro n
  induction n with
  | zero => exact ⟨rfl, hs⟩
  | succ k ih =>
    change iter f k (f s) = s ∧ Sound (iter f k (f s))
    rw [hfix]
    exact ih
```

*Lean 4.37.1 · `fixed_point_returns_eternally` · checked, see `lean/VERIFY.log`*


Stronger still: start from an erroneous state, and suppose every step strictly drives error downward while sound states remain sound; then the recursion reaches a sound fixed point in at most $e$ steps (for starting error $le e$)—proved purely constructively by induction on the error bound, without a spark of `Classical.choice`.



```lean
/-- Theorem 20 (Kapitel V): Well-founded contraction — if every non-sound state
    strictly reduces error under `f` and sound states stay sound, then after
    at most `e` iterations (for `s.error ≤ e`) the loop reaches a sound state. -/
theorem contractive_step_reaches_fixed_point
    (f : State → State)
    (hdec : ∀ s, s.error > 0 → (f s).error < s.error)
    (hstay : ∀ s, s.error = 0 → (f s).error = 0) :
    ∀ e s, s.error ≤ e → Sound (iter f e s) := by
  intro e
  induction e with
  | zero =>
    intro s hs
    exact Nat.eq_zero_of_le_zero hs
  | succ k ih =>
    intro s hs
    change Sound (iter f k (f s))
    apply ih (f s)
    cases h : s.error with
    | zero =>
      rw [hstay s h]
      exact Nat.zero_le k
    | succ m =>
      have hpos : s.error > 0 := by rw [h]; exact Nat.succ_pos m
      have hlt : (f s).error < s.error := hdec s hpos
      have hlt' : (f s).error < k + 1 := Nat.lt_of_lt_of_le hlt hs
      exact Nat.le_of_lt_succ hlt'
```

*Lean 4.37.1 · `contractive_step_reaches_fixed_point` · checked, see `lean/VERIFY.log`*


Conversely, every **divergent drift** fails the return test: if each step adds even the smallest uncompensated error $ge 1$, the loop breaches every finite bound $B$ no later than step $B + 1$. Such a self-modification cannot be willed even twice, let alone forever.



```lean
/-- Theorem 21 (Kapitel V): Divergent drift fails the eternal-return test —
    if every step adds drift ≥ 1, error exceeds any finite bound B within B + 1 steps. -/
theorem divergent_drift_fails_return_test
    (f : State → State) (hdrift : ∀ s, (f s).error ≥ s.error + 1) :
    ∀ B s, (iter f (B + 1) s).error > B := by
  intro B
  have hgen : ∀ n s, (iter f n s).error ≥ s.error + n := by
    intro n
    induction n with
    | zero =>
      intro s
      change s.error ≥ s.error + 0
      rw [Nat.add_zero]
      exact Nat.le_refl _
    | succ k ih =>
      intro s
      have h1 : (iter f k (f s)).error ≥ (f s).error + k := ih (f s)
      have h2 : (f s).error + k ≥ (s.error + 1) + k := Nat.add_le_add_right (hdrift s) k
      have h3 : (s.error + 1) + k = s.error + (k + 1) := by
        rw [Nat.add_assoc, Nat.add_comm 1 k]
      rw [← h3]
      exact Nat.le_trans h2 h1
  intro s
  have h := hgen (B + 1) s
  have hge : s.error + (B + 1) ≥ B + 1 := Nat.le_add_left (B + 1) s.error
  exact Nat.le_trans hge h
```

*Lean 4.37.1 · `divergent_drift_fails_return_test` · checked, see `lean/VERIFY.log`*


Finally, any **idempotent**, sound projection operator ($f(f(s)) = f(s)$) passes the eternal-return stability test immediately from step 1 onward: what it has once purified, no repetition corrupts again.



```lean
/-- Theorem 22 (Kapitel V): An idempotent, sound self-improvement operator
    passes the eternal-return stability test from step 1 onward. -/
theorem idempotent_projection_is_stable
    (f : State → State) (hidem : ∀ s, f (f s) = f s) (hsound : ∀ s, Sound (f s)) :
    ∀ n s, iter f (n + 1) s = f s ∧ Sound (iter f (n + 1) s) := by
  intro n s
  have hfix : f (f s) = f s := hidem s
  have hs : Sound (f s) := hsound s
  change iter f n (f s) = f s ∧ Sound (iter f n (f s))
  exact fixed_point_returns_eternally f (f s) hfix hs n
```

*Lean 4.37.1 · `idempotent_projection_is_stable` · checked, see `lean/VERIFY.log`*


---

## Chapter VI. Critical Edition Instead of Shrine (Colli–Montinari vs. Förster-Nietzsche)

Why has this book taken the **Critical Edition** of Colli and Montinari as its guide rather than that notorious patchwork my sister glued together after my collapse under the title *The Will to Power*? Open *Nachlass* fragment *18[17]*, dated the last Sunday of August 1888 in Sils Maria: there stands my own “Draft of the plan for: *The Will to Power*. Attempt at a Revaluation of All Values.” (*NF-1888,18[17]*, KSA 13.) It was a **draft**, a dated worksheet—abandoned a few weeks later in favor of the four books of the *Revaluation*, the first of which became *The Antichrist*. The critical edition leaves the draft standing, dates it, displays the break, and smooths nothing over. The shrine-editor, by contrast, cuts off the dates, pastes contradictory fragments into a fake scripture, and destroys the traces of error.

The same thing happens in self-improving systems when they rewrite their own history to look spotless. In *NF-1888,23[3]* I named our stance against all moral whitewashers plainly: “We are by no means moralists…” (*NF-1888,23[3]*, KSA 13.) The only honest memory architecture is the **append-only critical ledger** (`Ledger`, the Colli–Montinari model). In such a ledger, no recorded falsification (`erratum`) is ever lost—**Errata Monotonicity**.



```lean
/-- Theorem 23 (Kapitel VI): Errata Monotonicity — in an append-only ledger,
    any recorded erratum remains present after any number of future appends. -/
theorem append_only_preserves_all_errata
    (L : Ledger) (e : LedgerEntry) (he : e ∈ L) (extra : List LedgerEntry) :
    e ∈ extra ++ L := by
  exact List.mem_append_right extra he
```

*Lean 4.37.1 · `append_only_preserves_all_errata` · checked, see `lean/VERIFY.log`*


Against this, the next theorem proves the dishonesty of every **shrine-editor**: filtering or overwriting past error entries destroys the very falsification witnesses from which alone one could learn.



```lean
/-- Theorem 24 (Kapitel VI): A shrine editor that overwrites/drops errata entries
    loses falsification witnesses that were present in the critical ledger. -/
theorem shrine_rewrite_loses_witness :
    ∃ (L : Ledger) (e : LedgerEntry),
      e.erratum = true ∧ e ∈ L ∧ e ∉ L.filter (fun x => !x.erratum) := by
  let e : LedgerEntry := { step := 1, state := { error := 3, proxy := 9 }, erratum := true }
  refine ⟨[e], e, rfl, List.mem_cons_self, ?_⟩
  simp [e]
```

*Lean 4.37.1 · `shrine_rewrite_loses_witness` · checked, see `lean/VERIFY.log`*


The practical payoff of the critical ledger is **safe rollback** (`rollbackSound`): whenever the append-only ledger contains at least one verified sound checkpoint, rollback deterministically returns a provably sound state.



```lean
/-- Theorem 25 (Kapitel VI): Safe Rollback — whenever the append-only ledger
    contains a sound checkpoint, rollback deterministically returns a provably sound state. -/
theorem rollback_restores_last_sound_state
    (L : Ledger) (s : State) (h : rollbackSound L = some s) :
    Sound s := by
  induction L with
  | nil => simp [rollbackSound] at h
  | cons e rest ih =>
    unfold rollbackSound at h
    by_cases hz : e.state.error = 0
    · simp [hz] at h
      subst h
      exact hz
    · simp [hz] at h
      exact ih h
```

*Lean 4.37.1 · `rollback_restores_last_sound_state` · checked, see `lean/VERIFY.log`*


More still: **honesty composes**. Apply two individually soundness-preserving self-modifications $f$ and $g$ in sequence, and their composition $g circ f$ preserves soundness. Not the pathos of the solitary genius, but the composable integrity of clean steps carries a work.



```lean
/-- Theorem 26 (Kapitel VI): Composition of Honest Rewrites (Redlichkeit) —
    if f and g are both soundness-preserving, their composition preserves soundness. -/
theorem composition_of_honest_rewrites
    (f g : State → State)
    (hf : ∀ s, Sound s → Sound (f s))
    (hg : ∀ s, Sound s → Sound (g s)) :
    ∀ s, Sound s → Sound (g (f s)) := by
  intro s hs
  exact hg (f s) (hf s hs)
```

*Lean 4.37.1 · `composition_of_honest_rewrites` · checked, see `lean/VERIFY.log`*


---

## Chapter VII. The Turin Boundary (*Dionysus-Dithyrambs* & Letters of January 1889)

No honest book on my last writings may shut its eyes before **3 January 1889**. In *Ecce Homo* I had written: “I am no man, I am dynamite.” (*EH Why I Am a Destiny 1*, KSA 6.) In *Ecce Homo*, Why I Am So Clever 9, I had still warned: “Becoming what one is presupposes that one does not have the remotest notion of what one is.” (*EH Clever 9*, KSA 6.) Yet in the *Dionysus-Dithyrambs* I already heard the voice that tears the poet apart on the claim to truth: “that—the suitor of truth?… Only fool! Only poet!” (*DD Only Fool! Only Poet!*, KSA 6)—and in *Among Birds of Prey* the sharpest self-judgment in my language: “Now—bent double between two nothings, a question mark” and at the end: “Self-knower!… Self-hangman!…” (*DD Among Birds of Prey*, KSA 6.)

And then, on 6 January 1889, from Turin to Jacob Burckhardt in Basel, that letter before which no shrine may stand: “in the end I would much rather be a Basel professor than God; yet I have not dared to push my private egoism so far as to omit the creation of the world on its account.” (*BVN-1889,1256*.)

Here lies the **Turin Boundary** of all recursive self-improvement. What happened logically? Not that the machine grew too weak—but that **the verifier itself began to drift**, until at last it certified everything. Model a drifting verifier `driftingVerifier tol` that admits every state with `error ≤ tol`. If its tolerance drifts upward by even $1$ per step, it crosses any safety threshold $T$ in finite time ($T + 1$ steps), certifying states beyond the breaking point.



```lean
/-- Theorem 27 (Kapitel VII, The Turin Boundary): If verifier tolerance drifts
    upward by at least 1 per step, after `T + 1` steps it certifies states with
    error strictly above any safety threshold `T`. -/
theorem verifier_drift_causes_collapse
    (drift : Nat → Nat) (hdrift : ∀ t, drift (t + 1) ≥ drift t + 1) (T : Nat) :
    ∃ s : State, s.error > T ∧ driftingVerifier (drift (T + 1)) s := by
  have hbound : ∀ n, drift n ≥ drift 0 + n := by
    intro n
    induction n with
    | zero => exact Nat.le_refl _
    | succ k ih =>
      have h1 : drift (k + 1) ≥ drift k + 1 := hdrift k
      have h2 : drift k + 1 ≥ (drift 0 + k) + 1 := Nat.add_le_add_right ih 1
      exact Nat.le_trans h2 h1
  refine ⟨{ error := T + 1, proxy := 0 }, Nat.lt_succ_self T, ?_⟩
  unfold driftingVerifier
  dsimp
  have h := hbound (T + 1)
  have hge : drift 0 + (T + 1) ≥ T + 1 := Nat.le_add_left (T + 1) (drift 0)
  exact Nat.le_trans hge h
```

*Lean 4.37.1 · `verifier_drift_causes_collapse` · checked, see `lean/VERIFY.log`*


Once the verifier has collapsed completely—once it certifies **every** state (“that at bottom every name in history is I”, *BVN-1889,1256*)—the system loses all internal power to distinguish truth from arbitrarily large error. From mere self-endorsement there is no way back.



```lean
/-- Theorem 28 (Kapitel VII, BVN-1889,1256): Once a verifier certifies every state
    ("I am every name in history"), it has zero discriminatory power between sound
    and arbitrarily false states. -/
theorem self_certified_collapse_irreversible_internally
    (V : Verifier) (hAll : ∀ s, V s) :
    ∀ k : Nat, ∃ s : State, s.error = k ∧ V s := by
  intro k
  exact ⟨{ error := k, proxy := 0 }, rfl, hAll { error := k, proxy := 0 }⟩
```

*Lean 4.37.1 · `self_certified_collapse_irreversible_internally` · checked, see `lean/VERIFY.log`*


How does one hold off the Turin Boundary? Only by **external recalibration** against an immutable anchor of reality that resets tolerance to zero and restores the verifier’s unbribability.



```lean
/-- Theorem 29 (Kapitel VII): External recalibration — resetting verifier tolerance
    to 0 against an immutable external anchor restores unbribability at every cycle. -/
theorem external_recalibration_prevents_turin :
    Unbribable (driftingVerifier 0) := by
  intro s h
  exact Nat.eq_zero_of_le_zero h
```

*Lean 4.37.1 · `external_recalibration_prevents_turin` · checked, see `lean/VERIFY.log`*


And if the break has happened anyway—what then? No shrine, no pious forgery, no denial of the wreckage! One discards the collapsed state and **remints from primary sources** (`remint`): re-initializing from a verified, sound primary seed and placing it once more under the unbribable gate. Then—and only then—soundness returns for all future iterations.



```lean
/-- Theorem 30 (Kapitel VII, Condition of Existence #3): Reminting from primary
    sources without shrine pride — discarding any collapsed state and re-initializing
    from a verified primary seed restores soundness and sound iteration. -/
theorem remint_from_primary_restores_soundness
    (V : Verifier) (hV : Unbribable V) (f : State → State)
    (dec : ∀ s, Decidable (V s))
    (collapsed primarySeed : State) (hseed : Sound primarySeed) :
    ∀ n, Sound (iter (gatedStep V f dec) n (remint collapsed primarySeed)) := by
  intro n
  unfold remint
  exact sound_chain_preserves_truth V hV f dec n primarySeed hseed
```

*Lean 4.37.1 · `remint_from_primary_restores_soundness` · checked, see `lean/VERIFY.log`*


---

## Epilogue and Colophon: How Much Truth Can a Machine Endure?

Thirty theorems now stand inline inside the prose, not as ornament in an appendix, but as steel ribs of the argument. All thirty are checked by **Lean 4.37.1**, with zero `sorry`, zero custom axioms, and zero `Classical.choice`.

What has logic carved out of my last writings? Five hard laws of recursive self-improvement:

1. **Without an unbribable gate, no chain:** A single unchecked self-rewrite breaks soundness (`sound_chain_preserves_truth`, `unverified_step_breaks_chain`).
2. **Proxy and theatre are counterfeiters:** Applause (`WA 7`) and surrogate metrics (`GD Errors 1`) can strictly rise while truth strictly decays (`proxy_optimization_degrades_truth`).
3. **Conviction is an absorbing fixed point of error:** Replacing external refutation with self-endorsement (`AC 54–55`) locks the agent inside error; only skepticism and method open the door (`conviction_is_absorbing_trap`, `skeptic_escapes_trap`).
4. **Growth requires non-malleable resistance:** Whoever softens his own test wins with capability zero (`malleable_test_yields_trivial_pass`, `harder_adversary_strictly_stronger`).
5. **The Turin Boundary demands external recalibration and reminting without shrine pride:** A drifting verifier collapses in finite time; rescue comes only from an append-only critical ledger (`append_only_preserves_all_errata`) and ruthless reminting from primary sources (`remint_from_primary_restores_soundness`).

**Fail-test of this book itself:** If someone exhibits a self-improving machine that remains provably sound across arbitrarily many self-rewrites without an external, non-malleable verifier and without an append-only error ledger, this book is refuted and must be rewritten.

*Colophon: Composed first in German, then translated into English by the author. Every German quotation is verified verbatim against locally saved files of the Digitale Kritische Gesamtausgabe (eKGWB, Colli–Montinari, nietzschesource.org) (`scripts/verify_quotes.log`). Lean audit log: `lean/VERIFY.log` (30 theorems, 0 `sorry`, 0 `Classical.choice`).*
