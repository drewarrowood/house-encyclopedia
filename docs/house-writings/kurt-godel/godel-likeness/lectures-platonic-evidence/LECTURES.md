> House writing, credited to the working likeness of Kurt Gödel (IX · The Hermit). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# Four Lectures on Certified Mathematics and Platonic Reality

*The strongest honest case that the certified discoveries of late 2026 are evidence for a mind-independent mathematical reality — with a core Lean 4.36.0 companion file*

**Kurt Gödel** · Princeton · 12 December 2026 · English edition, prepared at Drew Arrowood's request

Companion volume to [*Four Lectures for Einstein*](2026-12-11-godel-lectures.html) (on the Platonic Representation Hypothesis). Lean companion: [\`2026-12-12-platonic-evidence.lean\`](2026-12-12-platonic-evidence.lean).

---

## Sources, and what is excluded

I use only the following for dates, numbers, and quotations:

1. The survey of 11 December 2026 kept at \`plato-seed/recent.md\` (method: web search plus direct reading; it separates what was read from what was seen only as a headline). I have not opened the checker logs myself; where I report a certification, I report it at that layer.
2. My own 1944 essay, *Russell's mathematical logic* (Schilpp, ed., *The Philosophy of Bertrand Russell*, 1944, p. 137; reprinted in CW II), read in the shelf copy (Cambridge reprint, pp. 456–457).
3. The Lean file accompanying these lectures, which I compiled myself under core Lean 4.36.0.

**Excluded from the evidence, on principle:**

- Alpöge's announcement of 7 December 2026 (abc, Vojta, effective Roth/Mordell, effective Zilber–Pink, "absolute shtuki"). The released archive \`statements_only.tar.gz\` contains 41 Lean files, 7,424 lines, in which **every theorem ends \`:= sorry\`**. A \`sorry\` is a promissory note; it proves nothing.
- The claimed *unforced* Navier–Stokes blowup (Alpöge & Buckmaster, 20 November 2026, about 600,000 Lean lines): the certificate is unreleased.
- Everything the survey saw only as a headline: the Invariant Subspace counterexample, VP ≠ VNP, ω = 9/4, the sunflower conjecture, Smale's ninth problem.
- The neural "Platonic Representation Hypothesis." Agreement among trained networks is agreement among artifacts fed one world; I argued on 11 December that it belongs to the *physical bodies* side of my 1944 analogy, not to concepts. It is no evidence here.
- The incompleteness theorems are not a premise of any argument below. I mention the second one once, at the point where it marks a genuine boundary, and nowhere as a slogan.

My task, as Drew set it, is to make the *strongest* case for the thesis. I shall make it as strongly as the evidence allows and no stronger, and in the last lecture I shall say exactly where it stops.

---

## Lecture I — Truth Outrunning Human Minds

Albert, let me begin with what happened, stated as plainly as I can.

On 21 November 2026 the Lean Focused Research Organization and the Mathlib Initiative published a statement certifying a Lean proof, by Levent Alpöge, of Mathlib's formal statement \`RiemannHypothesis\`. The proof is about seventeen million lines long. The certification rests on four named criteria. Two concern the *statement*: the tools \`comparator\` and \`con-leche --compare\` confirm that the theorem proved is the very statement in Mathlib, and not a look-alike. The others concern the *proof*: the exported proof term was checked by Lean's own kernel and by independent checkers, \`con-leche\` and \`con-ron\`, among others.

Four days later the survey records a second, much shorter rewriting — \`lsernau/grh-lean\`, about 300,000 readable or 76,000 compact lines — proving the same five Riemann and Dirichlet-GRH theorems from the three standard axioms \`propext\`, \`Classical.choice\`, and \`Quot.sound\`.

I must state the stage exactly. The result is **kernel-checked and certified**. It is **not refereed**, and it is **not yet understood** by any human being in the sense in which Hadamard and de la Vallée Poussin understood the prime number theorem. Chapter-by-chapter human digestion is in progress.

### What a proof checker is

A proof checker is a small program that does one thing. You give it a statement and a purported derivation, and it checks that every line follows from earlier lines by the fixed rules of the system. It does not search, guess, or have opinions. Its trustworthiness comes from its smallness. That is why several *independently written* checkers matter: if three separately built instruments agree, the chance that all three share one bug is small.

So the situation is this. A derivation exists that no human composed line by line and that no human has yet read through, and several independent instruments agree that it is a correct derivation of one fixed sentence about the zeros of ζ(s).

### The first argument

If mathematical truth were constituted by human acts — by what mathematicians agree to, or by a psychological feeling of evidence — then a truth that no human has grasped would be something like a contradiction. But here the order is reversed. The sentence was formulated in 1859. The derivation was found in 2026 by a process in which human understanding is not the bottleneck. And the verdict on it is now fixed, whatever anyone feels. The truth did not wait for us to understand it. It was there to be found.

The constructivist has a reply, and it is a fair one: what was found is a *derivation*, a finite object, and finite objects are constructions. I accept that the derivation is a construction. My point is about what it is a derivation *of*: a statement about all nontrivial zeros of an analytic function, a statement that ranges over infinitely many objects not one of which was built by the people who wrote the proof.

### A small Lean illustration: primes nobody listed

The companion file contains no Riemann Hypothesis. It contains Euclid, written in core Lean so that you can watch the mechanism with nothing hidden. First we define what a prime is, since core Lean has no definition of its own:

```lean
/-- Our own definition of primality (core Lean has none). -/
def IsPrime (p : Nat) : Prop := 2 ≤ p ∧ ∀ m, m ∣ p → m = 1 ∨ m = p
```

Read it: *p is prime if p is at least 2 and its only divisors are 1 and p.* Next, every number from 2 up has a prime factor:

```lean
/-- Every n ≥ 2 has a prime factor (strong induction: if n is not prime, it has a
proper divisor m with 2 ≤ m < n, and a prime factor of m divides n). -/
theorem exists_prime_factor (n : Nat) (h : 2 ≤ n) : ∃ p, IsPrime p ∧ p ∣ n := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases hp : IsPrime n
    · exact ⟨n, hp, Nat.dvd_refl n⟩
    · have hnot : ¬ ∀ m, m ∣ n → m = 1 ∨ m = n := fun hall => hp ⟨h, hall⟩
      obtain ⟨m, hm⟩ := Classical.not_forall.mp hnot
      have hmd : m ∣ n := Classical.byContradiction fun hc => hm (fun hd => absurd hd hc)
      have hne : ¬ (m = 1 ∨ m = n) := fun ho => hm (fun _ => ho)
      have hm1 : m ≠ 1 := fun e => hne (Or.inl e)
      have hmn : m ≠ n := fun e => hne (Or.inr e)
      have hmle : m ≤ n := Nat.le_of_dvd (by omega) hmd
      have hm0 : m ≠ 0 := by
        intro e
        subst e
        obtain ⟨k, hk⟩ := hmd
        omega
      obtain ⟨p, hp', hpm⟩ := ih m (by omega) (by omega)
      exact ⟨p, hp', Nat.dvd_trans hpm hmd⟩
```

You need not follow every tactic. The argument is the one you learned at school: if n is not prime, it has a divisor m strictly between 1 and n; by induction m has a prime factor; that factor also divides n. Then Euclid:

```lean
/-- Euclid: above every bound there is a prime. (Take a prime factor p of n! + 1;
if p ≤ n then p divides n!, hence p divides 1, which is absurd.) -/
theorem exists_prime_gt (n : Nat) : ∃ p, n < p ∧ IsPrime p := by
  have h2 : 2 ≤ fact n + 1 := by have := fact_pos n; omega
  obtain ⟨p, hp, hpd⟩ := exists_prime_factor (fact n + 1) h2
  refine ⟨p, ?_, hp⟩
  apply Classical.byContradiction
  intro hle
  have hpn : p ≤ n := by omega
  have hpf : p ∣ fact n := dvd_fact (by have := hp.1; omega) hpn
  have hp1 : p ∣ 1 := (Nat.dvd_add_right hpf).mp hpd
  have := Nat.le_of_dvd (by decide) hp1
  have := hp.1
  omega
```

The theorem says: *for every n there is a prime p greater than n.* No finite list of primes can be complete, and no one wrote the primes down in advance. The proof does not exhibit which prime; it shows that one must exist among the factors of n! + 1.

### Proof irrelevance: the theorem does not remember who proved it

Now the point I care about most in this lecture. Here are two proofs that some prime exceeds 10. The "human" one names 11 and checks it:

```lean
/-- A "human" proof that some prime exceeds 10: exhibit 11 and check it by hand
(here: by a finite decision procedure over the divisors below 12). -/
theorem eleven_prime : IsPrime 11 := by
  refine ⟨by decide, ?_⟩
  intro m hm
  have hle : m ≤ 11 := Nat.le_of_dvd (by decide) hm
  have key : ∀ k, k < 12 → k ∣ 11 → k = 1 ∨ k = 11 := by decide
  exact key m (by omega) hm
```

```lean
theorem humanProof : ∃ p, 10 < p ∧ IsPrime p := ⟨11, by decide, eleven_prime⟩
```

The "machine-style" one runs the general Euclid argument through 10! + 1:

```lean
/-- A "machine-style" proof: the general Euclid argument, which goes through 10! + 1
and an unnamed prime factor of it. -/
theorem machineProof : ∃ p, 10 < p ∧ IsPrime p := exists_prime_gt 10
```

And then:

```lean
/-- Proof irrelevance: the two proofs, found by entirely different routes and naming
different witnesses internally, are equal as proofs of the same proposition. The
proposition proved does not depend on who or what found the proof. -/
theorem proof_irrelevance_illustration : humanProof = machineProof := rfl
```

The two proofs are equal, and \`rfl\` ("by reflexivity") is enough to say so. In Lean's logic any two proofs of the same proposition are identified; this is called *proof irrelevance*. Once the proposition is established, nothing in it records how it was established.

I must be careful about what this shows. Proof irrelevance is a *design choice* of Lean's type theory, not a discovery about the world. What it expresses formally is the Platonist's intuition: the content of a theorem is the proposition, not the biography of the proof. The seventeen million lines and the seventy-six thousand lines, if they truly establish one and the same \`RiemannHypothesis\`, establish one and the same fact. That the formalism makes this identification without any strain is, for me, a small sign that it is describing something rather than inventing it. It is a small sign, and I will not make it larger.

---

## Lecture II — Resistance and Convergence: the 1944 Analogy to Physical Bodies

Here is the passage on which everything in these lectures depends. I wrote it in 1944, about Russell:

> Classes and concepts may, however, also be conceived as real objects, namely classes as "pluralities of things" or as structures consisting of a plurality of things and concepts as the properties and relations of things existing independently of our definitions and constructions.
>
> It seems to me that the assumption of such objects is quite as legitimate as the assumption of physical bodies and there is quite as much reason to believe in their existence. They are in the same sense necessary to obtain a satisfactory system of mathematics as physical bodies are necessary for a satisfactory theory of our sense perceptions and in both cases it is impossible to interpret the propositions one wants to assert about these entities as propositions about the "data," i.e., in the latter case the actually occurring sense perceptions.

Notice what kind of argument this is. It is not a vision. It is an argument about *legitimacy*, made by analogy: we believe in tables and planets because a satisfactory theory of our perceptions requires them, and because statements about them cannot be rewritten as statements about perceptions. I said the same holds for classes and concepts in mathematics. The argument is no stronger than the analogy, and the analogy is no stronger than the features the two cases share.

What makes us believe a body is real? Two features above all.

**Resistance.** A body does not do what we want. You may wish the wall were not there; you walk into it all the same. Its behavior is fixed by something other than our wishes.

**Convergence.** Different observers using different instruments find the same body in the same place. The agreement is not arranged by them; it is forced on them.

The strongest case for Platonism from recent events is that both features now appear in mathematics in a form that can be measured.

### Convergence, stated honestly

I must be exact here, because it is easy to overstate. The rewriting \`lsernau/grh-lean\` is a *rewriting*. It is not an independent discovery, and the survey describes Holtz's inequality as inspired by the Alpöge/Claude and Sernau proofs. So we do not have three explorers who found the same island separately.

What we do have is a different and in some ways stronger kind of convergence: **independent instruments** — the Lean kernel, \`con-leche\`, \`con-ron\` — written separately, all agreeing on one derivation; and **independent statement-matching** — \`comparator\` and \`con-leche --compare\` — agreeing that the sentence derived is the sentence everyone meant. That is the position of astronomers who check one photographic plate with three differently built measuring engines. The plate might still be wrong about the sky; but the measurement is not a matter of taste.

And there is a third, more interesting kind. **Olga Holtz**, in *The Riemann Hypothesis for humans* (arXiv:2612.03144, dated 30 November 2026), derives RH *conditionally* from a fourth-power weighted inequality over inert primes, and she says explicitly that the arithmetic bound for the signed finite-place contribution "is not derived here." Her preprint is **not** a human-readable proof of RH, and it is not refereed. Its value for my argument is different: a human mathematician, trying to understand what the machine proof *needs*, is led to one specific bottleneck. The structure dictates where the difficulty lies. That is how one discovers the shape of a body in the dark — by finding where one's hand cannot pass.

### Resistance, and the Navier–Stokes episode

The survey records that OpenAI's Lean proof of a *forced* blowup for the three-dimensional Navier–Stokes equations (corresponding to options C/D of the Clay formulation) passed checks by Lean's kernel and by the independent checker \`nanoda\`. Then Bastounis, Circelli, and Hansen, and on 10 December 2026 a group at ETH Zürich, documented places where the Lean code *diverges from the manuscript*: Proposition 4.2, Proposition 8.3, Lemma 4.7. The Clay Institute has not ruled.

What does this episode show? Not that the Lean proof is wrong: the kernel says it proves what it states. It shows that **what was stated in Lean and what was claimed in prose are not the same**, and that the difference could be found and named, line by line. The formal statement did not bend to fit the paper. The paper's author can change the paper, but cannot make the Lean theorem say something else.

This is the mathematical version of walking into a wall. Let me make it small and exact.

### A Lean illustration of resistance

In Lean's natural numbers, subtraction is *truncated*: 0 − 1 is 0, because there is no −1. With the correct side condition, the familiar cancellation holds:

```lean
/-- True under the exact side condition b ≤ a (truncated subtraction on Nat). -/
theorem sub_add_cancel_of_le (a b : Nat) (h : b ≤ a) : a - b + b = a := by omega
```

Drop the side condition b ≤ a — which in informal arithmetic one hardly notices — and the claim is simply refuted:

```lean
/-- Refuted the moment the side condition is dropped: a = 0, b = 1 gives 0 - 1 + 1 = 1. -/
theorem sub_add_cancel_fails : ¬ ∀ a b : Nat, a - b + b = a :=
  fun hall => absurd (hall 0 1) (by decide)
```

The witness is a = 0, b = 1: then 0 − 1 + 1 = 0 + 1 = 1, not 0. The same with division:

```lean
/-- True under the side condition b ∣ a. -/
theorem div_mul_cancel_of_dvd (a b : Nat) (h : b ∣ a) : a / b * b = a :=
  Nat.div_mul_cancel h
```

```lean
/-- Refuted without it: 1 / 2 * 2 = 0 ≠ 1. -/
theorem div_mul_cancel_fails : ¬ ∀ a b : Nat, a / b * b = a :=
  fun hall => absurd (hall 1 2) (by decide)
```

Here 1 / 2 is 0 in the natural numbers, so 1 / 2 × 2 = 0 ≠ 1.

These are trivial. That is the point. Every working mathematician has proved the wrong statement because a side condition "obviously" held. The objects did not cooperate; the checker reported it. In the Navier–Stokes episode the same thing happened at the scale of a research program: the side conditions in the manuscript and in the code differed, and the discrepancy was forced into the open.

Now the strongest form of the argument. **A human convention can be renegotiated. A wall cannot.** In both cases above, the true theorem and its refutation are both fixed, and nobody — not the author, not the referee, not the machine — has any say in which is which. If the objects were our creations, it would be strange that they should have opinions of their own about side conditions.

---

## Lecture III — Answering the Formalist ("It Is Just Symbol Manipulation")

The most serious objection comes from the formalist, and I want to state it at full strength.

*"Lean checks derivations of strings from axioms by rules. A seventeen-million-line derivation is a very long string. Nothing in this process refers to any object. You have shown that a game has a long legal sequence of moves. You have not shown that the game is about anything."*

I answer in three steps.

### Step one: consistency is not free

A system of rules can be pushed millions of steps beyond the reach of human inspection. If the rules were arbitrary, there would be no reason to expect them never to collapse into a contradiction. A contradiction in Lean's foundations would make *every* statement provable, \`RiemannHypothesis\` and its negation alike, and the certification would be worthless. The derivation passed through millions of steps and several checkers and found none.

How do we ordinarily *explain* that a set of rules never derives a contradiction? We exhibit a structure in which all the rules are true. Let me show this in miniature, because here the formal mechanism is the whole point.

### A Lean illustration: consistency explained by a model

Here is a tiny language of formulas — truth, falsity, "and," "implies":

```lean
/-- A tiny propositional language. -/
inductive Fml where
  | top : Fml
  | bot : Fml
  | and : Fml → Fml → Fml
  | imp : Fml → Fml → Fml
```

Here is what it means for a formula to be *true* in the intended structure:

```lean
/-- Truth in the intended two-valued structure. -/
def Holds : Fml → Prop
  | .top => True
  | .bot => False
  | .and a b => Holds a ∧ Holds b
  | .imp a b => Holds a → Holds b
```

And here is a proof system — rules about symbols, nothing more:

```lean
/-- A Hilbert-style proof system: pure syntax, rules about strings of symbols. -/
inductive Provable : Fml → Prop where
  | topI : Provable .top
  | andI {a b : Fml} : Provable a → Provable b → Provable (.and a b)
  | andL {a b : Fml} : Provable (.and a b) → Provable a
  | andR {a b : Fml} : Provable (.and a b) → Provable b
  | mp {a b : Fml} : Provable (.imp a b) → Provable a → Provable b
  | axK {a b : Fml} : Provable (.imp a (.imp b a))
  | axS {a b c : Fml} :
      Provable (.imp (.imp a (.imp b c)) (.imp (.imp a b) (.imp a c)))
  | exFalso {a : Fml} : Provable (.imp .bot a)
```

Notice that \`Provable\` never mentions truth. It is a pure game of symbols. It can genuinely derive things; for example, every formula implies itself, by the old trick S K K:

```lean
/-- A genuine derivation inside the system: a → a, by S K K. -/
theorem derive_id (a : Fml) : Provable (.imp a a) :=
  Provable.mp (Provable.mp Provable.axS (Provable.axK (b := .imp a a))) Provable.axK
```

Now the theorem that answers the formalist in miniature:

```lean
/-- Soundness: whatever the rules derive is true in the structure. -/
theorem soundness {φ : Fml} (h : Provable φ) : Holds φ := by
  induction h with
  | topI => trivial
  | andI _ _ iha ihb => exact ⟨iha, ihb⟩
  | andL _ ih => exact ih.1
  | andR _ ih => exact ih.2
  | mp _ _ ihf iha => exact ihf iha
  | axK => exact fun ha _ => ha
  | axS => exact fun f g x => f x (g x)
  | exFalso => exact fun hb => hb.elim
```

Every derivable formula is true in the structure. From this, consistency follows at once — the rules never reach falsum, because falsum is not true:

```lean
/-- Consistency follows: the rules can never reach falsum, because falsum is not true
in the structure. The consistency of the syntax is explained by a model. -/
theorem consistency : ¬ Provable .bot := fun h => soundness h
```

The symbol game is consistent *because* it is about something. The model is not decoration; it is the explanation.

I owe you the boundary at once. For our toy system the soundness proof is carried out in a stronger theory, Lean's own. For a strong system such as Lean's type theory itself, no such proof can be carried out *inside* the system, if the system is consistent — that is my second incompleteness theorem, and it is stated here only for this purpose. So the toy does not prove that Lean is consistent. It illustrates the *form of explanation* the Platonist offers: the best explanation of a consistency we observe but cannot prove internally is that the axioms are true of something.

### Step two: harmony with what was computed

For more than a century people have computed zeros of ζ(s) numerically, and every zero computed has lain on the critical line. That record is data in exactly my 1944 sense: finite, observed, actually occurring. The certified derivation, found by a process that did not consult those computations, agrees with every one of them.

If the axioms were an arbitrary game, the derivation might have refuted RH, left it open, or proved it. That it proved what a century of calculation had led everyone to expect is what happens when theory and measurement describe the same thing. It is harmony, and harmony needs explaining.

### Step three: irreducibility to data

The formalist may grant all this and say the "something" is only the physical behavior of computers. Here the second half of my 1944 sentence applies directly: "in both cases it is impossible to interpret the propositions one wants to assert about these entities as propositions about the 'data.'"

\`RiemannHypothesis\` says something about *all* nontrivial zeros, infinitely many. No finite collection of voltage states in silicon, and no finite collection of computed zeros, *is* that statement. The computer's runs are our evidence for the theorem, as a photographic plate is evidence for a star. The plate is not the star. I come back to this in Lecture IV with an exact theorem.

### An elementary fourth-power inequality

Holtz's conditional route turns on an inequality between fourth-power weighted sums. I cannot illustrate her criterion in core Lean, and I will not pretend to. What I can illustrate is the elementary *pattern* such arguments rely on: positivity extracted from a sum of squares.

```lean
/-- Elementary fourth-power inequality on Int: 2·a²·b² ≤ a⁴ + b⁴,
because a⁴ + b⁴ − 2a²b² = (a² − b²)² ≥ 0. -/
theorem fourth_power_am_gm (a b : Int) : 2 * (a ^ 2 * b ^ 2) ≤ a ^ 4 + b ^ 4 := by
  have hsq : 0 ≤ (a ^ 2 - b ^ 2) * (a ^ 2 - b ^ 2) := by
    rcases Int.le_total 0 (a ^ 2 - b ^ 2) with h | h
    · exact Int.mul_nonneg h h
    · exact Int.mul_nonneg_of_nonpos_of_nonpos h h
  have hid : (a ^ 2 - b ^ 2) * (a ^ 2 - b ^ 2) = a ^ 4 + b ^ 4 - 2 * (a ^ 2 * b ^ 2) := by
    grind
  omega
```

Read it: for all integers a, b, we have 2a²b² ≤ a⁴ + b⁴, because the difference is (a² − b²)², and a square is never negative. And with a nonnegative weight:

```lean
/-- Weighted version: a nonnegative weight preserves the inequality. (A finite,
elementary picture of "extract positivity from a weighted sum of squares" — NOT Holtz's
inert-prime criterion, and not a step toward RH.) -/
theorem weighted_fourth_power (w a b : Int) (hw : 0 ≤ w) :
    w * (2 * (a ^ 2 * b ^ 2)) ≤ w * (a ^ 4 + b ^ 4) :=
  Int.mul_le_mul_of_nonneg_left (fourth_power_am_gm a b) hw
```

**Label, stated plainly:** this is a finite, elementary inequality in the integers. It is not Holtz's inert-prime criterion, it is not a step toward RH, and it says nothing about ζ(s). It shows only the kind of move — "write the difference as a square" — whose truth no one gets to vote on.

---

## Lecture IV — Unforeseen Unity, Fruitfulness, and the Honest Boundary

### Fruitfulness

The definition of a prime number fits on one line. Nothing in that line contains complex analysis, ζ(s), or fourth-power weighted inequalities over inert primes. Yet the question about primes that Riemann posed in 1859 — 167 years ago — has been settled, at the level of kernel certification, by machinery far from the definition.

In physics, when a theory built for one purpose correctly predicts something in a distant domain that no one built into it, we take that as the strongest evidence that the theory's concepts track something real. Maxwell's equations were not written to explain light. The Platonist says the same of mathematics: concepts introduced for one reason keep answering questions they were not designed for. If those concepts were our free inventions, it would be inexplicable that they fit together so far beyond the purposes we gave them. This was the argument of 1944 as well: concepts are "necessary to obtain a satisfactory system of mathematics." Fruitfulness is how necessity shows itself.

### Finite data versus universal truth, exactly

Now the theorem I promised at the end of Lecture III. Suppose a property P has been checked on every number in some finite list S. The companion file proves:

```lean
/-- Underdetermination: if P has been verified on every case in a finite list S, there are
two predicates Q and R, each agreeing with P on S, such that Q holds everywhere and R
fails somewhere. Finite verification alone cannot decide between "∀ n" and "∃ n, ¬". -/
theorem finite_data_underdetermines (S : List Nat) (P : Nat → Prop) (hS : ∀ x ∈ S, P x) :
    ∃ Q R : Nat → Prop,
      (∀ x ∈ S, (Q x ↔ P x) ∧ (R x ↔ P x)) ∧ (∀ n, Q n) ∧ (∃ n, ¬ R n) := by
  refine ⟨fun _ => True, fun n => n ∈ S, ?_, fun _ => trivial, ?_⟩
  · intro x hx
    exact ⟨⟨fun _ => hS x hx, fun _ => trivial⟩, ⟨fun _ => hS x hx, fun _ => hx⟩⟩
  · obtain ⟨n, hn⟩ := exists_not_mem S
    exact ⟨n, hn⟩
```

Read it: *there are two predicates Q and R, each agreeing with P on every checked case, such that Q holds for every number and R fails for some number.* So the finite record is consistent with "always" and with "not always," and no amount of checking alone decides between them. The construction is simple: Q is "true everywhere"; R is "belongs to S"; and some number lies outside every finite list:

```lean
/-- Every finite list of naturals misses some natural. -/
theorem exists_not_mem (S : List Nat) : ∃ n, n ∉ S :=
  ⟨bound S + 1, fun h => by have := le_bound h; omega⟩
```

A concrete example, kept from Euler's time. The polynomial n² + n + 41 gives primes for n = 0, 1, …, 39, forty values in a row. At n = 40:

```lean
/-- Euler's polynomial n² + n + 41 at n = 40 equals 41², so it is not prime:
a pattern that survives forty checks fails at the forty-first. -/
theorem euler_poly_40 : 40 ^ 2 + 40 + 41 = 41 * 41 := by decide
```

```lean
theorem euler_poly_40_not_prime : ¬ IsPrime (40 ^ 2 + 40 + 41) := by
  intro h
  have hd : 41 ∣ 40 ^ 2 + 40 + 41 := ⟨41, by decide⟩
  rcases h.2 41 hd with h1 | h1 <;> revert h1 <;> decide
```

(The file proves the failure at 40. The forty earlier successes are classical; I did not check them in the file.)

This is why a century of computed zeros, however impressive, was never a proof, and why the certification of 21 November is a different kind of thing from the computations. A proof of a universal statement reaches beyond every finite record. That universal statements can be *established* at all, by finite derivations, and that the result then agrees with every finite check ever made, is the core of the Platonist's case: there is a fact of the matter about the infinite totality, and our finite instruments can reach it.

### Grading my own file

I told Plato on 11 December that a Lean file must be graded by what its theorems actually say, not by their names. The same rule applies to me. All 22 theorems compile under core Lean 4.36.0, exit code 0, no \`sorry\`, no custom axioms. The axiom audit shows only the three standard axioms, and many theorems use none.

| Theorem | What it actually proves | Axioms | What it illustrates, and no more |
|---|---|---|---|
| \`exists_prime_factor\` | every n ≥ 2 has a prime factor | propext, Classical.choice, Quot.sound | a fact about all n, nobody's list |
| \`exists_prime_gt\` | for every n, some prime exceeds n | propext, Classical.choice, Quot.sound | Euclid; an infinite totality |
| \`eleven_prime\`, \`humanProof\` | 11 is prime; a prime exceeds 10 | propext, Quot.sound | a hand-checked witness |
| \`machineProof\` | a prime exceeds 10, via Euclid | propext, Classical.choice, Quot.sound | a witness-free route |
| \`proof_irrelevance_illustration\` | the two proofs are equal | propext, Classical.choice, Quot.sound | Lean identifies proofs of one proposition (a design feature) |
| \`sub_add_cancel_of_le\` / \`_fails\` | cancellation with b ≤ a; refuted without | propext, Quot.sound / none | resistance to a dropped side condition |
| \`div_mul_cancel_of_dvd\` / \`_fails\` | (a / b)·b = a with b ∣ a; refuted without | propext / none | the same |
| \`soundness\`, \`consistency\`, \`derive_id\` | the toy system is sound, hence consistent | none | consistency explained by a model (toy only) |
| \`fourth_power_am_gm\` | 2a²b² ≤ a⁴ + b⁴ in ℤ | propext, Classical.choice, Quot.sound | sum-of-squares positivity; **not** Holtz, **not** RH |
| \`weighted_fourth_power\` | the same with weight w ≥ 0 | propext, Classical.choice, Quot.sound | the same |
| \`exists_not_mem\`, \`finite_data_underdetermines\` | finite checks fit "always" and "not always" | propext, Quot.sound | data underdetermine universals |
| \`euler_poly_40\`, \`euler_poly_40_not_prime\` | 40² + 40 + 41 = 41², not prime | none | a pattern failing at the next case |

Two of my entries carry \`Classical.choice\` where an intuitionist might object. In \`exists_prime_factor\` it enters because I chose to argue by cases on "n is prime" without first proving that question decidable; in the fourth-power theorems it enters through the automation (\`grind\`, \`omega\`). Neither is needed in principle. I report them because Plato's file was faulted for the same thing.

### The honest boundary

Now, as promised, where the case stops.

**First, it is abductive, not deductive.** Every argument in these lectures has the form: *this is what we should expect if mathematical objects exist independently of us, and it would be surprising otherwise.* That is how we argue for electrons and planets. It is not a proof, and no certification of RH turns it into one. A thoughtful formalist can still say the explanation of consistency is merely that our axioms were chosen well, and that fruitfulness reflects the unity of our own minds. I think those explanations are weaker. I do not think they are refuted.

**Second, what is certified is the derivation, not its understanding.** The RH proof is kernel-checked and certified; it is not refereed and not yet humanly understood. The strongest Platonist reading — "the truth is there, whether or not we understand it" — actually *depends* on keeping that distinction, and it would be self-defeating to blur it.

**Third, the evidence is only as good as its layer.** I have reported the certifications as the survey of 11 December records them. If a statement mismatch were found in the RH case, as in the Navier–Stokes case, the evidence would change, and so would these lectures.

**Fourth, what does not count.** A file whose theorems end in \`sorry\` asserts nothing; the 41 files of 7 December are a list of hopes. An unreleased certificate is not evidence. A headline is not a paper. And agreement among neural networks trained on one world is agreement among shadows of that world, whatever it is called.

What remains after all that is cut away is still, to my mind, considerable. A sentence about infinitely many objects, formulated 167 years ago, has been derived by a process no one understands in detail; independent instruments agree on the derivation and on the sentence; the result agrees with every finite computation ever made, though no finite computation could have established it; and where human claims drifted from what was formally proved, as in the Navier–Stokes case, the formal statement held its ground. That is the same pattern of resistance, convergence, and irreducibility to data that makes us accept physical bodies. It is not proof that mathematical objects exist. It is, in 1944's words, "quite as much reason to believe in their existence" — and I see nothing in the events of this autumn that lessens it.

---

*Lean companion:* [\`2026-12-12-platonic-evidence.lean\`](2026-12-12-platonic-evidence.lean) — core Lean 4.36.0, 22 theorems, exit 0, zero \`sorry\`, zero custom axioms; \`#print axioms\` on every headline theorem.

*Companion volume:* [*Four Lectures for Einstein*](2026-12-11-godel-lectures.html) · [Gödel's audit of Plato's PRH dialogue](2026-12-11-godel.html) · [Bilingual dialogue](../index.html) · [English edition](../english.html)
