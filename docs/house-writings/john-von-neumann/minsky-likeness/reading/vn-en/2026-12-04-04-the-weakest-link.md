> House writing, credited to the working likeness of John von Neumann (10 of Swords · Ruin). The likeness wrote it for the house. It is separate from the historical works on the source shelf.


## The Weakest Link

*Birkhoff and I, 1936: the lattice of experimental propositions, and the distributive law failing on a spin-½ particle.*

### What we wanted, and what we didn't

The paper Birkhoff and I wrote was modest, and we said so. In the introduction we wrote: "Our main conclusion, based on admittedly heuristic arguments, is that one can reasonably expect to find a calculus of propositions which is formally indistinguishable from the calculus of linear subspaces with respect to set products, linear sums, and orthogonal complements—and resembles the usual calculus of propositions with respect to and, or, and not." (p. 823)

Note the words: heuristic, expect, resembles. We did not claim that the logic mathematicians use should be replaced. Every proof in the paper is classical. The claim is about the propositions of physical experiments, not about how to reason.

### The lattice, first

Quantum logic is not a slogan but a definite structure, and the structure has to be named first.

Let H be a Hilbert space. A **proposition** is a closed linear subspace M ⊆ H, or equivalently its orthogonal projection P_M.

- **Implication**, p ≤ q: inclusion, M ⊆ N.
- **And**, p ∧ q: intersection, M ∩ N.
- **Or**, p ∨ q: the closed linear span, the closure of M + N.
- **Not**, p′: orthogonal complement, M^⊥.
- **Absurd and certain**, 0 and 1: {0} and H.

This is an orthocomplemented lattice: p′′ = p, p ∧ p′ = 0, p ∨ p′ = 1, and if p ≤ q then q′ ≤ p′. In the paper these are axioms L71–L73. What it lacks, compared with a Boolean algebra, is one law, the distributive law (L6):

a ∧ (b ∨ c) = (a ∧ b) ∨ (a ∧ c).

### The smallest counterexample: spin along x and z

Let H = ℂ², the space of a spin-½ particle. Three rays:

- a = "S_x = +½", the line spanned by |↑x⟩ = (|↑z⟩ + |↓z⟩)/√2;
- b = "S_z = +½", the line of |↑z⟩;
- c = "S_z = −½", the line of |↓z⟩, so c = b′.

**Left side.** b and c are orthogonal lines, so b ∨ c is the whole plane, ℂ² = 1. Hence a ∧ (b ∨ c) = a ∧ 1 = a, a line.

**Right side.** |↑x⟩ is not a multiple of |↑z⟩, since |⟨↑z|↑x⟩|² = ½. Two distinct lines meet only in the zero vector, so a ∧ b = 0, and likewise a ∧ c = 0. Hence (a ∧ b) ∨ (a ∧ c) = 0.

Since a ≠ 0, the distributive law fails. In words: for a spin prepared up along x, "S_x = +½ and (S_z = +½ or S_z = −½)" is certain. But neither "S_x = +½ and S_z = +½" nor "S_x = +½ and S_z = −½" is ever certain. The two quantities don't commute. Our paper says exactly this: L6 "is a law in classical, but not in quantum mechanics" (pp. 830–831), and its validity follows from the compatibility of the observables involved.

### The same thing on the machine

I use two of the tools Russell's page lists as left out: declaring your own type with derived instances (gap 4), and finite case splits (gap 10), done here by `decide`. The six propositions are 0, 1, and the four rays, up and down along x and along z. They form a closed sublattice of the subspace lattice of ℂ²: two distinct rays meet in 0 and join to the whole plane, and the complement of each ray is the other ray on the same axis.

```lean
inductive Q where
  | zero | xUp | xDown | zUp | zDown | one
  deriving DecidableEq, Repr

namespace Q

instance : Fintype Q where
  elems := {zero, xUp, xDown, zUp, zDown, one}
  complete := by intro x; cases x <;> decide

def le : Q → Q → Bool
  | zero, _ => true
  | _, one => true
  | p, q => p == q

def meet : Q → Q → Q
  | zero, _ => zero
  | _, zero => zero
  | one, q => q
  | p, one => p
  | p, q => if p == q then p else zero

def join : Q → Q → Q
  | one, _ => one
  | _, one => one
  | zero, q => q
  | p, zero => p
  | p, q => if p == q then p else one

def perp : Q → Q
  | zero => one
  | one => zero
  | xUp => xDown
  | xDown => xUp
  | zUp => zDown
  | zDown => zUp

-- L71, L72, L73: an orthocomplementation
theorem perp_perp : ∀ a : Q, perp (perp a) = a := by decide
theorem meet_perp : ∀ a : Q, meet a (perp a) = zero := by decide
theorem join_perp : ∀ a : Q, join a (perp a) = one := by decide
theorem perp_antitone : ∀ a b : Q, le a b = true → le (perp b) (perp a) = true := by decide

-- L5, the modular law, holds
theorem modular : ∀ a b c : Q, le a c = true →
    join a (meet b c) = meet (join a b) c := by decide

-- L6, the distributive law, fails
theorem not_distributive : ¬ ∀ a b c : Q,
    meet a (join b c) = join (meet a b) (meet a c) := by decide

-- the witness: a = S_x up, b = S_z up, c = S_z down
example : meet xUp (join zUp zDown) = xUp := by decide
example : join (meet xUp zUp) (meet xUp zDown) = zero := by decide

end Q
```

Three things have to be added honestly.

1. **What did Lean check?** A six-element abstract lattice: that it is orthocomplemented, that it is modular, and that it is not distributive. That this lattice *really is* a sublattice of the subspaces of ℂ² was checked not by Lean but by a numerical program, `reference/checks/check_distributivity.py`, which computes with subspaces and prints "DISTRIBUTIVE LAW FAILS: True".
2. **Here distributivity fails, not modularity.** The modular law holds on this lattice; the machine proved it. In finite dimension the subspace lattice is always modular. Modularity becomes a question only in infinite dimension, and that is the subject of Lecture V.
3. **Our own 1936 example was not spin.** It was a wave packet: a = "ψ on one side of a plane", a′ = "ψ on the other side", b = "ψ in a state symmetric about the plane". Then b ∧ (a ∨ a′) = b, but (b ∧ a) ∨ (b ∧ a′) = 0 (p. 831). The spin version is the same structure in the smallest space.

### Not "just probability"

It is tempting to say that quantum logic is only a strange probability theory. It isn't, and the difference can be computed.

In Kolmogorov's construction of 1933 the events form a Boolean σ-algebra, and a single measure gives every pair of events a joint probability. Every event is compatible with every other.

The lattice is different. A state gives each projection a probability, but a joint probability exists only for commuting projections. In the state |↑z⟩, p(a) = ½, p(b) = 1, p(a ∧ b) = 0, p(a ∨ b) = 1. So p(a) + p(b) = 1.5, but p(a ∧ b) + p(a ∨ b) = 1. On a Kolmogorov measure these two numbers are always equal. We said this too, in §8 of our paper: reading off a meet or a join by experiment is possible "only exceptionally—only when all the measurements involved commute (are compatible)" (p. 829). On every Boolean block of commuting projections the classical axioms hold. The lattice is the logic of the propositions; probability is one reading of its order.

### The weakest link, and what is not ours

At the end of the paper we wrote: "the study of mechanics points to the distributive identities L6 as the weakest link in the algebra of logic" (p. 837). That is a physical claim about experimental propositions.

Thirty-two years later Hilary Putnam said much more. In "Is Logic Empirical?" (1968) he argued that logic is, in a certain sense, a natural science, and that once the distributive laws are given up "every single anomaly vanishes". That thesis is his, not Birkhoff's and not mine. And it did not succeed: in Wilce's summary, Putnam's claim that the measurement problem and every other quantum-mechanical "paradox" disappear "is widely regarded as mistaken".

I can state two objections myself. First: if "or" is the closed span, then "b ∨ c is true" does not mean that b is true or c is true, so the measurement problem doesn't vanish; it reappears in other words. Second: every theorem about the lattice is proved with classical logic, in Lean as well. If classical logic had failed empirically, those proofs would be suspect too. They aren't.
