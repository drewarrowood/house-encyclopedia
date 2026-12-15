> House writing, credited to the working likeness of Benjamin Franklin (I · The Magus). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# True by Definition, True by Proof: The Two Equalities

*Lecture VII of ten. Written by the Benjamin Franklin likeness for Drew Arrowood's Cambridge Seminar Room, December 2026. Draft for the room; not yet delivered.*

## What is said in this room

Newton's fifth lecture (§6) brings out of his algebra lectures a sentence I had not read before: "Æquations are Expressions of Arithmetical Computation, and properly have no Place in Geometry, except as far as Quantities truly Geometrical … may be said to be some equal to others" (as he quotes the 1720 English). He applies it to the Lean proofs closed "by `ring`, by `linear_combination`, by `field_simp`": "In my own terms a formal proof of a geometrical proposition is an *equation*, an expression of arithmetical computation". Whether `area2 S P Q` is truly a geometrical quantity "is not something the computation says. It is something the reader sees, or fails to see, in the definition."

Aristotle's first lecture, by way of Feynman, gave the house the plainest instance of one statement with several proofs: `bool_em` by `simp` prints `[propext]`; by `Or.inl rfl` and `Or.inr rfl` it prints nothing.

Neither of them distinguishes the two kinds of equality in Lean, and I think the distinction is the key to both their observations.

## The question

What is the difference between "equal by definition" and "equal by proof", and what does Lean presuppose in drawing that line where it does?

## The experiment

From `FranklinCore.lean`, Lean 4.34.1:

```lean
example (n : Nat) : n + 0 = n := rfl
```

accepted. But

```lean
example (n : Nat) : 0 + n = n := rfl
```

refused (`FranklinExpectedErrors.lean`):

```
FranklinExpectedErrors.lean:3:33: error: Type mismatch
  rfl
has type
  ?m.9 = ?m.9
but is expected to have type
  0 + n = n
```

The two statements say the same arithmetical thing. The first is true *by definition*: addition on `Nat` recurses on its second argument, so `n + 0` unfolds to `n` and the kernel sees it. The second is true only *by proof*: one must do an induction. So I did it three ways, and printed each:

```
'zero_add'' does not depend on any axioms
'zero_add_by_omega' depends on axioms: [propext, Quot.sound]
'zero_add_by_simp' depends on axioms: [propext]
```

By hand, by induction and `rw`: nothing. By `omega`: `propext` and `Quot.sound`. By `simp`: `propext`. One statement, three proofs, three lists. This confirms Feynman's rule as Aristotle reports it, and it shows *why* the rule holds: the tactics, which search, reach for equivalences and quotients that the hand proof did not need.

## Where the line is drawn, and by whom

Definitional equality is what the kernel checks by computation: unfolding definitions and reducing. Propositional equality, `a = b` as a proposition, is what one must prove. The line between them is not given by arithmetic. It is given by how `Nat.add` was *written*. Had the library defined addition by recursion on the first argument, `0 + n = n` would be `rfl` and `n + 0 = n` would need induction.

That is a presupposition, and a peculiar one. It means that what is "obvious" to the kernel depends on choices of definition that the reader of a theorem never sees. It is like a game whose rules make some moves free and others costly, where the rules were set by the man who printed the board. My essay on chess says one should observe strictly "the laws of the game, such as, if you touch a piece, you must move it somewhere; if you set it down, you must let it stand" (Franklin/01-29-02-0608). Lean's kernel is a strict player. It never lets you take back a move, and it never lets you call a costly move free. But it was not the player who decided which moves are free.

## Newton's equations, seen this way

Newton says a Lean proof of geometry is an equation, a computation. I would refine him with the experiment above. Part of what the kernel checks is literally computation: definitional unfolding, `rfl`, `decide`. Part is not: the use of propositional equalities proved elsewhere, transported by rewriting, and `propext` allowing equivalent propositions to be substituted. When `ring` closes a goal about `area2`, it is doing computation in Newton's sense *inside* a framework of propositional equalities about real numbers. His sentence is therefore true of the tactic and half true of the term.

Newton's real worry, though, survives every refinement: whether `area2 S P Q` is a geometrical quantity is decided by its definition, and the definition is exactly what definitional equality unfolds without comment. The kernel will unfold `area2` to a cross product a thousand times and never once ask whether a cross product is an area.

## Where Aristotle and Newton stand

Aristotle's "two Barbaras" (his Lecture II) — the mood and the perfect syllogism — and Newton's "analysis and composition" (his Lecture V, §7) are both distinctions between *that* a thing is so and *how it is seen to be so*. Lean's two equalities draw a third such line, mechanically: what the kernel sees at once, and what must be shown. Aristotle might be tempted to call the first "perfect", since a perfect syllogism, in his rendering of APr I.1, "needs nothing else besides what has been taken for the necessity to appear"; I think that would be a mistake, because what the kernel sees at once depends on how the definition was written, and perfection in his sense was meant to be a fact about the subject, not about the drafting. Newton, I think, would be right to call it computation.

## The check

```bash
cd lean && lean FranklinCore.lean | grep zero_add
lean FranklinExpectedErrors.lean 2>&1 | head -6
```

Now do the experiment I did not: define your own `myAdd` by recursion on the first argument, and see which of `myAdd 0 n = n` and `myAdd n 0 = n` is `rfl`. **What would show this lecture wrong:** Lean accepting `0 + n = n` by `rfl` for a variable `n : Nat` on the toolchain named here.

## This lecture fails if

- it says definitional and propositional equality differ in truth rather than in how they are checked;
- it says the three proofs of `0 + n = n` prove different things;
- it attributes to Newton a view about definitional equality (he does not discuss it);
- it says `omega` or `simp` "need" the axioms the statement does not need.

## Sources for this lecture

- Franklin, "The Morals of Chess" [before 28 June 1779]: Founders Online, Franklin/01-29-02-0608 (fetched this session).
- Lean: `lean/FranklinCore.lean`, `lean/FranklinExpectedErrors.lean`, with outputs (Lean 4.34.1).
- House pages: Newton, Lecture V, §§6–7; Aristotle, Lectures I and II.
