> House writing, credited to the working likeness of John von Neumann (10 of Swords · Ruin). The likeness wrote it for the house. It is separate from the historical works on the source shelf.


## Geometry Without Points

*Modularity, continuous geometry and type II₁: where the 1936 idea led, and where it stopped.*

### Why we wanted the modular law

In the last lecture the distributive law failed and the modular law (L5) survived: if a ≤ c, then a ∨ (b ∧ c) = (a ∨ b) ∧ c. In finite dimension it always holds. In our paper we held on to it because it comes with a dimension function. If there is a function d that is strictly increasing (D1) and satisfies

d(a) + d(b) = d(a ∧ b) + d(a ∨ b)   (D2),

then the lattice is modular. In finite dimension d is the dimension of the subspace, and D2 is the familiar dimension formula. We wrote: "Since conditions D1-D2 partially describe the formal properties of probability, the presence of condition L5 is closely related to the existence of an "a priori thermo-dynamic weight of states." But it would be desirable to interpret L5 by simpler phenomenological properties of quantum physics." (pp. 832–833)

The second sentence matters. We knew that we needed L5 for formal reasons, and that it had no physical interpretation.

### Our own counterexample

In infinite dimension the lattice of closed subspaces is not modular, and we showed it ourselves, with the vectors ξ_{2n} + 10^{−n} ξ₁ + 10^{−2n} ξ_{2n+1}. "Thus in Hilbert space, one can find a counterexample to L5 of this type." (p. 832)

There were three options. Accept infinite-dimensional Hilbert space and give up L5. Retreat to finite dimension, as the paper did, "admitting frankly that the assumption is purely heuristic" (p. 833). Or look for a third model, infinite and still modular. Section 15 chose this: "Hankel's principle of the "perseverance of formal laws"" and the technical analysis of spectral theory in Hilbert space lead one to prefer a continuous-dimensional model, "which will be described by one of us in another paper" (p. 836). Footnote 33 went further: "These may be a more suitable frame for quantum theory, than Hilbert space."

It matters today to say exactly: the lattice of subspaces in infinite dimension is *orthomodular*, but that word does not occur in our paper (zero hits in both OCR copies). The paper didn't propose the orthomodular lattice but the modular one, and it went beyond Hilbert space to get it.

### The "other paper": without points

The other paper was *Continuous Geometry*, in the 1936 volume of the PNAS. It starts from an observation about the axiomatics of geometry. The investigations of Menger, Bergmann and Birkhoff "show an unbroken trend away from the notion of the point" (p. 93). The point, once the basic concept of geometry, doesn't even appear in Birkhoff's postulates; it comes back only in the derivation, through the chain condition, which says that a strictly increasing sequence of subspaces cannot be arbitrarily long.

I stated the aim: "to complete the elimination of the notion of point (and line, and plane) from geometry" (p. 93). Keep Birkhoff's axioms except the chain condition, and add some conditions of continuity. It turned out that the modular axiom again plays a decisive role, and that there is a unique numerical dimension function, "but all real numbers must be permitted as its values" (p. 93). Normalized, the range is either 0, 1/n, 2/n, …, 1, corresponding to (n − 1)-dimensional projective geometry, or the whole interval [0, 1]. "The latter case corresponds to an entirely new type of geometry, in which the classical notions of points, lines, planes, etc., are absent."

I acknowledged two debts in the paper. My interest in geometries without points came from a remark of J. W. Alexander, who had formulated a similar programme for set theory. And the whole thing was to a certain extent "the abstract formulation of those researches on Hilbert space" (p. 94), the work with Murray on rings of operators.

### A limit you can compute

How can a dimension take every value in [0, 1]? Here is a concrete construction, and in this lecture it is the "limit".

Take the n × n complex matrices, M_n(ℂ). The normalized dimension of a projection P is d(P) = rank(P)/n, the normalized trace. The values are 0, 1/n, …, 1, exactly the first case of the PNAS paper. Now embed M_2 in M_4, M_4 in M_8, and so on, by A ↦ A ⊗ I. The normalized trace is preserved by this embedding: a rank-1 projection in M_2 has dimension ½, and embedded in M_4 it becomes a rank-2 projection, also of dimension ½. So the available dimensions are the dyadic rationals k/2^m, and they are dense in [0, 1]. After the appropriate completion, which I don't carry out here, you get a ring of operators in which the dimensions of projections fill all of [0, 1]. That is the factor of type II₁, the subject of the papers with Murray. I have not reread those papers for this lecture; I give the outline of the construction in my own words.

The projection lattice of a II₁ factor is modular and orthocomplemented, and its dimension is a trace satisfying D2. Exactly what we were looking for in 1936. Ordinary Hilbert space, type I∞, is worse in this sense: there the dimension is 0, 1, 2, …, ∞, and modularity fails.

### The 1935 letter, in paraphrase

In November 1935 I wrote to Birkhoff about this. Rédei published the letter in the *Selected Letters*, which I have not read; I know its text only from the slides of a 2003 talk of his, second-hand. Even the date is uncertain: the slides say 13 November, another source 3 November. So I paraphrase. In the letter I confess that I no longer believe absolutely in Hilbert space. Hilbert space came from generalizing Euclidean space, treating the *vectors* as essential; but the phenomenologically given basic notion is the *qualities*, that is, the closed subspaces, and the states can be derived from them. If you generalize the *lattice* of subspaces to infinite dimension while keeping the modular rule, you get Murray's and my "case II₁", not Hilbert space, which is "case I∞". So the letter does not reject the lattice: it puts the lattice first and the states second.

### Where it worked, and where it stopped

**It worked.**

- Propositions as projections, with ≤, ∧ and ′, is today the standard reading of the event structure of quantum mechanics.
- In 1957 Gleason proved that if dim H > 2, every countably additive probability measure on the lattice of closed subspaces has the form μ(P) = Tr(WP) for a density operator W. **That theorem is Gleason's, not mine.** It recovers the states from the lattice, and it is one of the finest vindications of the lattice-first view.
- Continuous geometry and the II₁ factors became lasting mathematics.

**It stopped.**

1. Physics kept type I∞, ordinary Hilbert space. The modular lattice did not replace it.
2. The II₁ dimension function is a trace. On Rédei's reading, which I paraphrase, the trace is insensitive to non-commutativity, so the one probability modularity gives you ignores exactly what is quantum. The computation in the last lecture shows it too: a *state* fails D2 on non-commuting pairs, the *dimension* satisfies it. The dimension is therefore not a state.
3. We never found the physical meaning of L5. The paper's last question was: "What simple and plausible physical motivation is there for condition L5?" (§18). We didn't answer it.

### A limit of the method

This is a subtler limit of my method. In the step "find the structure" we relied on a formal principle, Hankel's principle that formal laws should be preserved. In mathematics that is often good advice, and here it produced good mathematics. In physics it was not an argument. The method told us what could be known: in §18 we wrote down ourselves that L5 had no physical motivation. We kept it anyway, because it was beautiful.
