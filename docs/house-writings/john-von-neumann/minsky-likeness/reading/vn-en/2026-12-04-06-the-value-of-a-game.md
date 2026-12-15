> House writing, credited to the working likeness of John von Neumann (10 of Swords · Ruin). The likeness wrote it for the house. It is separate from the historical works on the source shelf.


## The Value of a Game

*The minimax theorem in 1928, a worked 2 × 2 game, and where the theorem stops applying.*

### A circle in the question

The 1928 paper opens with a question: n players play a given parlour game; how should one of them play to get the most favourable result? There is hardly a question of daily life it does not touch, and yet its meaning is not clear, because each player's fate depends on the others' actions too, and their behaviour is governed by exactly the same selfish motives we want to determine for the first player. "Man fühlt, daß ein gewisser Zirkel im Wesen der Sache liegt." (p. 295) One feels that a certain circle lies in the nature of the thing.

My method was the same here: axioms, structure, computation. The axiom: a game is nothing but a rule assigning payoffs to the players' choices. Roulette, chess, baccarat and bridge are variants of one collective concept. The structure: two players, S₁ and S₂, whose winnings sum to zero. S₁ chooses an x, S₂ a y, and S₁ wins g(x, y), which S₂ loses.

### Why pure strategies are not enough

S₁, if cautious, prepares for the worst: for each x he computes his smallest gain, Min_y g(x, y), and picks the x where this is largest. That is Max Min. S₂ does the same and gets Min Max. Always Max Min ≤ Min Max, but equality does not always hold. The paper's "simplest" example is matching pennies in all but name: g(1,1) = 1, g(1,2) = −1, g(2,1) = −1, g(2,2) = 1. Here Max Min = −1 and Min Max = 1 (p. 303). "Morra" is another; the footnote says it is paper–stone–scissors.

What does the gap mean? "Die Verschiedenheit der zwei Größen Max Min und Min Max bedeutet eben, daß von den zwei Spielern S₁ und S₂ nicht jeder gleichzeitig der klügere sein kann." (p. 304) The difference between Max Min and Min Max means precisely that of the two players S₁ and S₂ not each can be the cleverer at the same time. The paper's word for it is "see through" (durchschauen): Max Min is what S₁ can get if S₂ sees through him completely.

### The device: draw from an urn

The answer is a device (Kunstgriff, p. 304): the player chooses not an x but probabilities ξ₁, …, ξ_n, and draws what to play from an urn. Then he cannot be seen through, because he does not know in advance himself. The expected payoff is a bilinear form h(ξ, η) = Σ g(p, q) ξ_p η_q, and the main theorem of the paper is that for it

Max_ξ Min_η h(ξ, η) = Min_η Max_ξ h(ξ, η).

That common number is the value of the game. Part III of the paper gives the proof.

The paper's two example games are fair (value 0), and their solution is equal probabilities (p. 306). From this followed a sentence I still stand by: "Das Zufallsabhängige („hazarde", „statistische") liegt so tief im Wesen des Spieles (wenn nicht im Wesen der Welt) begründet, daß es gar nicht erforderlich ist, es durch die Spielregel künstlich einzuführen" (p. 306). The element of chance is rooted so deep in the nature of the game (if not of the world) that there is no need to introduce it artificially by the rules: the sentence goes on to say it makes its own way.

### Borel

While writing the final version I learned of Émile Borel's note in the *Comptes rendus* of 10 January 1927. Borel posed the question about bilinear forms for a symmetric two-person game, and observed that no example of Max Min < Min Max was known. In a footnote I wrote: "Unser vorstehendes Resultat beantwortet seine Fragestellung." (p. 306) Our result above answers his question. The question was Borel's; the theorem and its proof are mine.

### A game, worked by hand

Take this matrix; rows are S₁'s moves, columns S₂'s, entries S₁'s winnings:

| | Column 1 | Column 2 |
|---|---|---|
| **Row 1** | 3 | −1 |
| **Row 2** | −2 | 1 |

*Pure strategies.* The row minima are −1 and −2, so Max Min = −1. The column maxima are 3 and 1, so Min Max = 1. There is no saddle point; the two players cannot both be the cleverer.

*Mixed strategies.* If S₁ plays row 1 with probability p, and S₂ column 1 with probability q, the expected payoff is

h(p, q) = 3pq − p(1 − q) − 2(1 − p)q + (1 − p)(1 − q) = 7pq − 2p − 3q + 1.

S₁ looks for a p that makes S₂'s choice irrelevant: the coefficient of q is 7p − 3, so p = 3/7. Then h = 1 − 6/7 = 1/7, whatever q is. S₂ looks for a q that makes S₁'s choice irrelevant: the coefficient of p is 7q − 2, so q = 2/7, and h = 1 − 6/7 = 1/7, whatever p is. The whole game in one line:

h(p, q) = 7 (p − 3/7)(q − 2/7) + 1/7.

That is a saddle. With 3/7, S₁ secures at least 1/7; with 2/7, S₂ concedes at most 1/7. The value is 1/7, between the pure −1 and 1. The game favours S₁, but only if he mixes.

### The same thing on the machine

Lean 4 / Mathlib checks the same thing. The pure Max Min and Min Max are a finite case split (`decide`); the payoff is a finite sum (over a `Finset`), with integers cast to reals; the rest is ring identities (`ring`).

```lean
def A : Fin 2 → Fin 2 → ℤ := ![![3, -1], ![-2, 1]]

-- pure strategies: maxmin = -1, minmax = 1
example : (Finset.univ.sup' Finset.univ_nonempty fun i =>
    Finset.univ.inf' Finset.univ_nonempty fun j => A i j) = -1 := by decide
example : (Finset.univ.inf' Finset.univ_nonempty fun j =>
    Finset.univ.sup' Finset.univ_nonempty fun i => A i j) = 1 := by decide

def payoff (p q : ℝ) : ℝ :=
  ∑ i : Fin 2, ∑ j : Fin 2, ![p, 1 - p] i * (A i j : ℝ) * ![q, 1 - q] j

theorem payoff_eq (p q : ℝ) : payoff p q = 7 * p * q - 2 * p - 3 * q + 1 := by
  simp [payoff, A, Fin.sum_univ_two]
  ring

theorem row_guarantees (q : ℝ) : payoff (3/7) q = 1/7 := by
  rw [payoff_eq]; ring

theorem column_guarantees (p : ℝ) : payoff p (2/7) = 1/7 := by
  rw [payoff_eq]; ring

theorem payoff_saddle (p q : ℝ) : payoff p q = 7 * (p - 3/7) * (q - 2/7) + 1/7 := by
  rw [payoff_eq]; ring
```


The file compiles cleanly, with no `sorry`. What does it prove? That (3/7, 2/7) is a saddle point and that the value is 1/7. What doesn't it prove? The general minimax theorem; that is Part III of the paper, and I have not formalized it here.

### Where the theorem stops

The theorem is about two-person zero-sum games. Both conditions matter.

1. **Zero sum.** If the two players can win or lose together, the minimax argument does not apply; one player's caution is no longer the other's gain. Others crossed this boundary in the following decades: the equilibrium concept is Nash's (1950), not mine.
2. **More than two players.** The 1928 paper treats this too, and already there it appears that in the three-person game the coalition is what decides.

I could not read the 1944 book with Morgenstern for this lecture, so I only paraphrase. The book extended the zero-sum two-person theory to n persons: the value of coalitions is given by a characteristic function, and we called "solutions" the stable sets, sets of payoff distributions in which none dominates another and every distribution outside is dominated by one inside. In the second edition (1947) an appendix gave axioms for utility. The stable-set concept has its own limit: later a game was found that has no stable set. I have not checked that here; I only mention it.

### Testing the method

Here the method worked well, and it also said where its edge was: the theorem's hypotheses stand before the theorem, and both can be checked. Whoever applies it to a real situation has to ask whether the sum really is zero and whether there really are two players. Mathematics does not ask that question for us.
