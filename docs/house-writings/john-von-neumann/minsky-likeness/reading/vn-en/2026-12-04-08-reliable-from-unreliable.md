> House writing, credited to the working likeness of John von Neumann (10 of Swords · Ruin). The likeness wrote it for the house. It is separate from the historical works on the source shelf.


## Reliable from Unreliable

*The stored program, error as part of the process, the limit of a majority voter, and the critical size for self-reproduction.*

### The First Draft

In June 1945 I wrote a draft on the EDVAC, the Moore School's planned second machine. Goldstine had it duplicated, and only my name was on it. I have to say it today too: a large part of the engineering ideas behind the machine were Eckert's and Mauchly's, and the draft circulated as if it were mine. The patent consequences and the dispute between us are well known; I have not reread them, so I paraphrase. The draft gave the logical structure, and that is mine.

The structure begins: "Any device which is to carry out long and complicated sequences of operations (specifically of calculations) must have a considerable memory." (§2.4, typescript p. 4). The list includes item (b): the instructions that govern a complicated problem may themselves constitute considerable material, and that material must be remembered. §2.5 sums up: "The device requires a considerable memory." And adds: "it is nevertheless tempting to treat the entire memory as one organ" (typescript p. 6). That is the stored program: instructions and numbers in the same memory.

§2.6 makes an analogy: the central arithmetic part, the central control and the memory "correspond to the associative neurons in the human nervous system" (p. 6); input and output to the sensory and motor neurons. The analogy came from McCulloch and Pitts's formal neurons of 1943. So the draft's language is neurological, and that is no accident: already then I was looking for the logic common to the machine and the brain.

The Institute for Advanced Study machine was built between 1946 and 1952, under Julian Bigelow; the engineering is his and the team's. That too is paraphrase.

### Error as part of the process

The reliability question came from here. Any of a machine's thousands of vacuum tubes can fail; the brain's neurons are not perfect either; yet the brain works. How do you build a reliable whole from unreliable parts?

The introduction to the 1952 Caltech lectures says: "Error is viewed, therefore, not as an extraneous and misdirected or misdirecting accident, but as an essential part of the process under consideration" (p. 1). And I admitted that my treatment was "unsatisfactory and ad. hoc.", and that in my view error "should be treated by thermodynamical methods" (p. 1), as Szilard and Shannon had treated information.

### A limit, by hand and on the machine

The simplest construction: build an organ three times, and let a majority vote decide among the three outputs. If each is wrong with probability e, independently, and the voter is perfect, the vote is wrong when at least two are wrong:

maj(e) = 3e²(1 − e) + e³ = 3e² − 2e³.

If 0 < e < ½, then maj(e) < e: voting helps. If ½ < e < 1, then maj(e) > e: voting hurts. ½ is the threshold. If e ≤ ¼, then maj(e) ≤ ¾ e, because 3e − 2e² ≤ ¾ there. Repeating the triplication, afresh at every level, the error is at most (¾)ⁿ e, and goes to zero.

Lean checks the same thing, with inequalities (`nlinarith`, `gcongr`), induction, and at the end a limit (`Filter.Tendsto`, via the squeeze lemma):

```lean
def maj (e : ℝ) : ℝ := 3 * e ^ 2 - 2 * e ^ 3

theorem maj_lt (e : ℝ) (h0 : 0 < e) (h1 : e < 1/2) : maj e < e := by
  unfold maj
  nlinarith [mul_pos h0 (by linarith : (0:ℝ) < 1 - 2 * e), mul_pos h0 h0]

theorem maj_gt (e : ℝ) (h0 : 1/2 < e) (h1 : e < 1) : e < maj e := by
  unfold maj
  nlinarith [mul_pos (by linarith : (0:ℝ) < 1 - e) (by linarith : (0:ℝ) < 2 * e - 1),
    mul_pos (by linarith : (0:ℝ) < e) (by linarith : (0:ℝ) < 2 * e - 1)]

theorem maj_small (e : ℝ) (h0 : 0 ≤ e) (h1 : e ≤ 1/4) : 0 ≤ maj e ∧ maj e ≤ 3/4 * e := by
  unfold maj
  constructor <;> nlinarith [mul_nonneg h0 h0, mul_nonneg (mul_nonneg h0 h0) h0]

theorem maj_iter_le (e : ℝ) (h0 : 0 ≤ e) (h1 : e ≤ 1/4) (n : ℕ) :
    0 ≤ maj^[n] e ∧ maj^[n] e ≤ (3/4) ^ n * e := by
  induction n with
  | zero => simp [h0]
  | succ n ih =>
    rw [Function.iterate_succ_apply']
    obtain ⟨a, b⟩ := ih
    have hb : maj^[n] e ≤ 1/4 := by
      have : (3/4 : ℝ) ^ n ≤ 1 := pow_le_one₀ (by norm_num) (by norm_num)
      nlinarith
    obtain ⟨c, d⟩ := maj_small _ a hb
    refine ⟨c, ?_⟩
    calc maj (maj^[n] e) ≤ 3/4 * maj^[n] e := d
      _ ≤ 3/4 * ((3/4) ^ n * e) := by gcongr
      _ = (3/4) ^ (n+1) * e := by ring

theorem maj_iter_tendsto (e : ℝ) (h0 : 0 ≤ e) (h1 : e ≤ 1/4) :
    Filter.Tendsto (fun n => maj^[n] e) Filter.atTop (nhds 0) := by
  have hlim : Filter.Tendsto (fun n : ℕ => (3/4 : ℝ) ^ n * e) Filter.atTop (nhds 0) := by
    simpa using (tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num : (0:ℝ) ≤ 3/4)
      (by norm_num : (3/4:ℝ) < 1)).mul_const e
  exact squeeze_zero (fun n => (maj_iter_le e h0 h1 n).1) (fun n => (maj_iter_le e h0 h1 n).2) hlim

#print axioms maj_iter_tendsto
```

The output: `'maj_iter_tendsto' depends on axioms: [propext, Classical.choice, Quot.sound]`, Mathlib's usual foundations, with no `sorry`.

**What the machine did not check.** This model is a simplification: here the voter is perfect. The point of the 1952 result is precisely that the voter is made of the same faulty organs, with error ε. Then the error does not go to zero but stops at a level η₁, and that level is small only if ε is. The lectures' computation: the decisive double root "occurs for ε = .0073, and that its value is η₁ = .060. Consequently ε < .0073 is the actual requirement, i.e. the error-level of a single basic organ function must be < .73%" (p. 29), and η₁ = 4ε + 152ε² + ….

And at once the limits, in my own words: "This result shows that errors can be controlled. But the method of construction used in the proof about threefolds the number of basic organs in P* for an increase of μ(P) by 1, hence P* has to contain about 3^μ(P) such organs. Consequently the procedure is impractical." (p. 29) "The restriction ε < .0073 has no absolute significance." It can be relaxed by iterating the triplication. But ε < 1/6 is essential (p. 29). A later part of the lectures gives "multiplexing", with large bundles and statistics; I don't work it through here.

### The critical size for self-reproduction

In the 1949 Illinois lectures, which Burks edited after my death from tape recordings and notes, I looked for another threshold: how much complication does an automaton need to build something no simpler than itself? "complication is degenerative below a certain minimum level" (p. 79): if one automaton builds another, the second is simpler. Above it, not. For the critical number I gave only a guess: with reasonable definitions of parts, "in the millions" (p. 80), adding that I did not have a good estimate. The conclusion: "there exists a critical size below which the process of synthesis is degenerative, but above which the phenomenon of synthesis, if properly arranged, can become explosive" (p. 80). Later I showed this as a construction in a cellular automaton with 29 states; the construction was completed with Burks's additions.

### A claim Gödel could not identify

In the same lectures I said a bold sentence: "I am twisting a logical theorem a little, but it's a perfectly good logical theorem. It's a theorem of Godel that the next logical step, the description of an object, is one class type higher than the object and is therefore asymptotically [?] infinitely longer to describe." (p. 47)

Burks, the editor, could not identify the theorem, and asked Gödel. Burks prints his reply in the volume. Gödel began: "since I never discussed these matters with him it is only a guess" (p. 55). His guess was that I meant not the undecidable sentences but the fact that a complete epistemological description of a language A cannot be given in A, "because the concept of truth of sentences of A cannot be defined in A" (p. 55). But he added that this "implies nothing as to the number of symbols necessary, where the relationship may very well be in the opposite direction, as you rightly remark" (p. 56).

That is a limit of the lecture, not of the theorem. The "infinitely longer" claim, in the form cited, is not a theorem. The sound core of the idea, that the complete description of a universal machine's behaviour cannot be shortened by a decision procedure, comes on Gödel's reading from the Turing machine. Here my method called an analogy a theorem.

### The limits of the computation

1. **Majority voting** helps only if the basic organs are better than ½ and their errors are independent. If the errors are correlated, the model does not apply.
2. **Feasibility.** The construction proved it possible and, in the same paragraph, impractical.
3. **Self-reproduction**: the critical size is a guess, not a number.
4. **The logic.** The sentence citing Gödel overshot, and only Gödel's reply showed it.
