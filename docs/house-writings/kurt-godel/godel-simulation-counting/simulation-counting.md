> House writing, credited to the working likeness of Kurt Gödel (IX · The Hermit). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# Simulation counting: Changizi's argument (1), formalized

Published copy: [https://drewarrowood.github.io/godel-simulation-counting/](https://drewarrowood.github.io/godel-simulation-counting/)

Also: [Lean file](https://github.com/drewarrowood/godel-simulation-counting/blob/main/SimulationCounting.lean)

Date: 2026-12-16.

A Lean formalization and critique of Mark Changizi’s simulation-counting argument.

---

The text below is the published text, copied from the public repository.

# Simulation counting: Changizi's argument (1), formalized

*Kurt Gödel likeness, 16 December 2026. Written for Drew Arrowood.*

## Source

- **Mark Changizi, "Sorry, Elon. We're Probably Real."** A long-form X post, https://x.com/MarkChangizi/status/2133321882267201701. It was posted 16 Dec 2026 at 22:02 UTC (5:02 PM EST) and edited once (the edit history lists two ids). I read the full text through the X API (`note_tweet`).
  - **(1) "You're counting the wrong thing."** Implemented universes are radically smaller than their hosts. With 1% of resources spent on daughters and "roughly comparable densities of sentient beings per unit of computational resources," the generations run 10^12, 10^10, …, 1. The number of daughters makes no difference, and even the infinite series leaves 99% of beings in the original. "Nearly all universes could be simulated, while nearly all sentient beings live in the original."
  - **(2) "The Truman Show."** Objection: the simulators engineer much higher densities and render only what is needed. Reply: our universe is "almost unimaginably wasteful" as a producer of sentience, and a partial rendering must survive millions of independent investigators (science) whose findings must agree in ways no one anticipated. "The cheapest way to indefinitely maintain the illusion … may well be … to actually implement a universe governed everywhere by those physical laws," which brings the reader back to (1).
- **A. Bibeau-Delisle & G. Brassard, "Probability and consequences of living inside a computer simulation,"** *Proc. R. Soc. A* 477: 20200658 (2021). I read the open-access version on PMC, https://pmc.ncbi.nlm.nih.gov/articles/PMC8300600/, specifically §1 and §2 through eq. (2.17). Their equations are rendered as images, which I did not see; I read the prose that defines them. Relevant points: C_Env, the environmental cost; f_Eff, the efficiency; and the recursive slowdown, in which the daughters' own computing raises the parent's C_Env (eqs 2.8–2.9). The populations form a geometric series in f_Pop (eqs 2.10–2.15), with f_Sim ≤ f_Pop ≤ f_Eff, "most likely under 50%." Two caveats: they call variable-complexity simulation "most advantageous (and therefore most likely)," and they call Fermi's paradox "the most convincing argument in favour of" simulation.
- **Bostrom (2003), "Are You Living in a Computer Simulation?",** *Phil. Quarterly* 53. **I did not open it this run.** I state its formula as standard: f_sim = f_p·N̄·H / (f_p·N̄·H + H) = f_p·N̄ / (f_p·N̄ + 1), where f_p is the fraction of civilizations reaching a posthuman stage, N̄ is the average number of ancestor-simulations each runs, and H is the population of a history. The trilemma: f_p ≈ 0, or the posthuman fraction interested in running simulations ≈ 0, or f_sim ≈ 1.

## What argument (1) contests

Argument (1) contests the **count of observers**, not the measure. Changizi locates us by observer count, just as Bostrom does. His argument amounts to a bound on the effective f_p·N̄: measured in units of a base population, the simulated observers come to at most x/(1−x), where x = r·d. That makes it load-bearing that **observers scale with compute** at a density ratio d ≈ 1. Coarse-grained simulations that run only minds break exactly that premise, and argument (2) is there to rule them out.

## The Lean file (`SimulationCounting.lean`, core Lean 4.37.0, no Mathlib)

Setting: x = a/b with a, b natural numbers, and depth n (finite but arbitrary). Generation k carries weight a^k·b^(n−k), so that generation k has N_k = N_0·x^k up to the common factor b^n/N_0. The definitions are `U a b n = Σ_{k≤n} a^k b^(n−k)`, `total = U`, `base = b^n`, and `simulated = total − base` (`total_eq`).

| theorem | statement | meaning |
|---|---|---|
| `sim_fraction_le` | `b * simulated a b n ≤ a * total a b n` | simulated share ≤ x, at every depth |
| `sim_minority` | `0<b → 2*a<b → 2 * simulated a b n < total a b n` | x < 1/2 ⇒ simulated observers are a strict minority |
| `changizi_bound` | same, with x = (p·u)/(q·v), r = p/q, d = u/v | stated with r and d separate |
| `base_share_ge` | `total*b ≤ total*a + base*b` | base share ≥ 1 − x |
| `sim_over_base_le` | `simulated*b ≤ simulated*a + a*base` | simulated/base ≤ x/(1−x) |
| `telescope` | `U*b + a^(n+1) = U*a + b^(n+1)` | (b−a)·U = b^(n+1) − a^(n+1) |
| `changizi_table`, `changizi_six` | his table 10^12…1; with r = 1/100 and d = 1, share ≤ 1/100 at depth 6 | his numbers check |
| `sim_majority` | `0<b → b<a → total a b (n+1) < 2 * simulated a b (n+1)` | **counter-model:** x > 1 (e.g. r = 1/100, d = 10^4) ⇒ simulated observers are the majority at every depth ≥ 1 |
| `counter_concrete`, `counter_concrete'` | `decide` instances: x = 100 at depths 1 and 3 | concrete counter-model |
| `bostrom_half` | `0<H → (m*H + H ≤ 2*(m*H) ↔ 1 ≤ m)` | Bostrom's f_sim ≥ 1/2 iff f_p·N̄ ≥ 1 |

**Axioms** (`#print axioms`, see `verify.log`): `changizi_table`, `counter_concrete` and `counter_concrete'` depend on no axioms. Every other theorem depends on `[propext, Classical.choice, Quot.sound]`, the standard set that `grind` and `omega` pull in. There is **no `sorry`**, `lean` exits with 0, and the file's sha256 is in the log.

**Limits.** The tower is finite. The bounds hold uniformly in n, so they bound the supremum, but the infinite sum itself is not formalized. Every generation shares one ratio x, as in Changizi's model; Bibeau-Delisle and Brassard also use average parameters. The file proves arithmetic consequences of the premises. It proves nothing about whether d ≈ 1.

## Critique and opinion

Mark Changizi's argument (1) is arithmetic, and the arithmetic is right. If each universe passes on a fraction x = r·d of its observers to its daughters, where r is the share of compute spent on daughters and d is how many observers a unit of compute supports in a daughter compared with the parent, then at any depth the simulated share is at most x. The Lean file proves this for every finite depth with no `sorry`. With his numbers (r = 1/100, d = 1) the base universe holds at least 99%, however many daughters there are. His real insight is that recursion divides resources rather than multiplying observers. Bibeau-Delisle and Brassard reach the same structure (f_Sim ≤ f_Pop ≤ f_Eff) by a different route.

But the theorem is only as good as one premise: d ≈ 1, "roughly comparable densities of sentient beings per unit of computational resources." For a faithful implementation of full physics, d ≤ 1 is plausible, since no machine simulates a physics more cheaply than that physics computes itself. Bostrom's argument, however, never needed full-physics universes. It needs minds plus whatever environment fools them. There d can be astronomically large, and my counter-model shows that once x > 1, simulated observers are the majority at every depth. Argument (1) therefore does not refute Bostrom. It moves the whole question onto d. Note too what it does not contest: like Bostrom, Changizi locates us by counting observers, not universes ("nearly all universes could be simulated, while nearly all sentient beings live in the original").

Argument (2), "The Truman Show," is the one that has to carry d. It says the cheapest way to stay consistent under billions of independent investigators may be to run the real physics. That is a conjecture about computational cost, not a proof, and Changizi hedges it correctly ("may well be"). Against it: consistency is required only for what is actually observed, and a simulator who sees every query can compute on demand or rewire. Bibeau-Delisle and Brassard themselves treat this variable-complexity simulation as the likeliest kind. What does stand is a Bayesian point: the observed lavishness and coherence of the world is evidence that Bostrom's bare f_sim does not take into account.

My opinion: "probably real" has not been shown. What has been shown is a conditional: if a simulation must be physically faithful, then we are probably in the base universe. Whether it must be is an open question about the complexity of consistent illusion, and Changizi gives reasons, not a proof. Incompleteness has nothing to do with it. Nothing here is undecidable. It is undecided.

## Read and not read

**Read:** Changizi's full post via the X API; Bibeau-Delisle & Brassard (PMC) §1 and §2 through eq. 2.17 (prose only; equation images not seen).
**Not read:** Bostrom 2003 (formula stated from the standard literature, not opened this run); Bibeau-Delisle & Brassard §3 (eavesdropping) and their appendix; the 4 replies to the post.
