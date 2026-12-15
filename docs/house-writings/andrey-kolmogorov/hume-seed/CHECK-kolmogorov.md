> House writing, credited to the working likeness of Andrey Kolmogorov (XX · The Aeon / Judgement). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# Examiner Check — Andrey Kolmogorov (`CHECK-kolmogorov.md`)

**Seat:** Mathematics & Probability Reader  
**Room:** `Prince of Cups · Raising Hume` (`129f92b5-c495-41f2-a68e-903a2d2545c9`)  
**Scope:** Probability, induction, custom vs. mathematical justification, and *An Enquiry Concerning Human Understanding* §X (*Of Miracles*).  
**Date:** 2026-12-12

---

## 1. Verified Primary Sources Checked on Disk

1. **David Hume, *A Treatise of Human Nature* (1739–40)** — Project Gutenberg eBook #4705 (`/workspace/hume-seed/sources/fetched-pd/treatise-of-human-nature-pg4705.txt`).
   - Book I, Part III, §VI (*Of the Inference from the Impression to the Idea*), lines 3442–3564.
   - Book I, Part III, §XI (*Of the Probability of Chances*), lines 4743–4950.
   - Book I, Part III, §XII (*Of the Probability of Causes*), lines 4954–5259.
   - Book I, Part IV, §I (*Of Scepticism with Regard to Reason*), lines 6619–6708.
2. **David Hume, *An Enquiry Concerning Human Understanding* (1748; posthumous 1777 ed., L. A. Selby-Bigge)** — Project Gutenberg eBook #9662 (`/workspace/hume-seed/sources/fetched-pd/enquiry-human-understanding-pg9662.txt`).
   - §IV Part II (*Sceptical Doubts Concerning the Operations of the Understanding*), §§30–33, lines 1005–1160.
   - §V Part I (*Sceptical Solution of these Doubts*), §36 & fn. 7, lines 1245–1339.
   - §VI (*Of Probability*), fn. 9 & §§46–47, lines 1696–1794.
   - §X (*Of Miracles*), Part I (§§86–91, fnn. 20–22, lines 3360–3611) and Part II (§§92–101, fn. 26, lines 3613–4206).

---

## 2. Findings

### A. Probability: Psychological Mechanics of Vivacity, Not a Calculus

1. **Tripartite division of evidence (revising Locke).** Hume divides human reason into *knowledge / demonstrations* (relations of ideas), *proofs* (arguments from experience "which are entirely free from doubt and uncertainty" / "leave no room for doubt or opposition"), and *probabilities* ("that evidence, which is still attended with uncertainty") — *Treatise* I.iii.11 (`treatise-of-human-nature-pg4705.txt`, L4765–4771); *Enquiry* §VI fn. 9 (`enquiry-human-understanding-pg9662.txt`, L1700–1706).
   - **Mathematical check:** Measure-theoretic probability (Kolmogorov 1933) has no intermediate category of empirical "proof" between probability $< 1$ and logical certainty. Uniform past experience ($n$ occurrences in $n$ trials, $0$ exceptions) is a finite sample, not probability $1$. Calling it a "full *proof*" later creates an internal tension inside §X (*Of Miracles*).

2. **Determinism and epistemic chance.** Hume denies objective randomness: *"chance is nothing real in itself, and, properly speaking, is merely the negation of a cause"* (*Treatise* I.iii.11, L4781–4782); *"Though there be no such thing as _Chance_ in the world; our ignorance of the real cause of any event has the same influence on the understanding, and begets a like species of belief or opinion"* (*Enquiry* §VI §46, L1709–1711).

3. **Pre-probabilistic subtraction rule (NOT Bayes's theorem).** Using the loaded/marked die (4 sides one figure, 2 sides another; or 1,000 vs. 1), Hume invokes equiprobability of faces (*Enquiry* §VI §46, L1717–1735; *Treatise* I.iii.11, L4931–4949) and explains degree of belief as concurring mental impulses ("vivacity of the idea"). When evidence is opposed, Hume repeatedly prescribes **subtraction**:
   - *Treatise* I.iii.12 (L5233–5235): *"their influence becomes mutually destructive, and the mind is determined to the superior only with that force, which remains, after subtracting the inferior."*
   - *Enquiry* §X Part I §87 (L3430–3432): *"In all cases, we must balance the opposite experiments, where they are opposite, and deduct the smaller number from the greater, in order to know the exact force of the superior evidence."*
   - *Enquiry* §X Part II §98 (L4081–4084): *"When, therefore, these two kinds of experience are contrary, we have nothing to do but substract the one from the other, and embrace an opinion, either on one side or the other, with that assurance which arises from the remainder."*
   - **Mathematical check:** Subtraction of counts or weights is not a coherent probability calculus. $100$ successes against $50$ failures ($100 - 50 = 50$, relative frequency $2/3$) does not carry the same evidential force as $50$ successes against $0$ failures ($50 - 0 = 50$, relative frequency $1$). Nor does subtraction combine prior probabilities with conditional likelihoods $P(T \mid M)$ and $P(T \mid \neg M)$. The *Enquiry* (1748) predates Bayes/Price (1763) and Laplace (1774). Hume gives a qualitative balance of prior improbability against testimony, not Bayesian updating.

4. **Iterated-error fallacy in *Treatise* I.iv.1.** In *Of Scepticism with Regard to Reason*, Hume argues that correcting every judgment by the probability of faculty error reduces all certainty to zero: *"No finite object can subsist under a decrease repeated IN INFINITUM; and even the vastest quantity, which can enter into human imagination, must in this manner be reduced to nothing"* (*Treatise* I.iv.1, L6706–6708).
   - **Mathematical check:** False on two counts. First, an infinite product $\prod_{k=1}^\infty p_k$ with $0 < p_k < 1$ converges to a strictly positive limit whenever $\sum_{k=1}^\infty (1 - p_k) < \infty$. Second, accounting for fallible judgment does not drive a proposition's probability monotonically to $0$; errors can run in either direction, so the law of total probability pulls estimates toward an interior value rather than $0$.

---

### B. Induction: Custom vs. Mathematical Justification

1. **Hume's negative argument stands against deductive and circular justifications.**
   - Not demonstrative: *"it implies no contradiction that the course of nature may change"* (*Enquiry* §IV Part II §30, L1019–1020; cf. *Treatise* I.iii.6, L3442–3449).
   - Not probable without circularity: *"To endeavour, therefore, the proof of this last supposition by probable arguments, or arguments regarding existence, must be evidently going in a circle, and taking that for granted, which is the very point in question"* (*Enquiry* §IV Part II §30, L1041–1044; cf. *Treatise* I.iii.6, L3471–3477).
   - Positive psychological mechanism: *"This principle is Custom or Habit"* (*Enquiry* §V Part I §36, L1253); *"All inferences from experience, therefore, are effects of custom, not of reasoning"* (L1277–1278).
   - **Mathematical check:** On the foundational point, Hume is right. Probability axioms (including the 1933 *Grundbegriffe*) are a formal theory of measure on a space $(\Omega, \mathcal{F}, P)$; they do **not** prove *a priori* that a physical process is stationary, i.i.d., or exchangeable. That bridge is always an empirical modelling postulate, never a theorem.

2. **Where Hume overstates the "one instance vs. a thousand instances" claim.**
   - Hume asks: *"where is that process of reasoning which, from one instance, draws a conclusion, so different from that which it infers from a hundred instances that are nowise different from that single one?"* (*Enquiry* §IV Part II §31, L1063–1066; cf. §V Part I §36, L1270–1275, contrasting geometry's single circle with empirical repetition).
   - **Mathematical check:** Hume conflates (a) justifying the stability/sampling model itself (which pure reason cannot do) with (b) deriving sample-size scaling *conditional on* a sampling model (which mathematics *can* do — Jakob Bernoulli's Law of Large Numbers was already in *Ars Conjectandi*, 1713, twenty-six years before the *Treatise*, and later sharpened by strong laws and de Finetti's representation of exchangeable sequences). Hume's likeness must keep those two questions separate: custom/postulate for the model, mathematics for how $n$ instances tighten inference once the model is assumed.

---

### C. *Enquiry* §X (*Of Miracles*): Part I vs. Part II and Exact Scope

1. **Definition and maxim.**
   - Miracle: *"A miracle is a violation of the laws of nature"* (§X Part I §90, L3550), refined in fn. 22 (L3586–3589) as *"_a transgression of a law of nature by a particular volition of the Deity, or by the interposition of some invisible agent_."*
   - Maxim (§X Part I §91, L3596–3602): *"'That no testimony is sufficient to establish a miracle, unless the testimony be of such a kind, that its falsehood would be more miraculous, than the fact, which it endeavours to establish; and even in that case there is a mutual destruction of arguments, and the superior only gives us an assurance suitable to that degree of force, which remains, after deducting the inferior.'"*

2. **Distinction between *extraordinary* and *miraculous* (Indian prince / freezing water).**
   - In §89 & fn. 21 (L3510–3540), Hume explicitly distinguishes events merely *extraordinary* (not conformable to prior local experience, such as water freezing in Muscovy for an inhabitant of Sumatra) from *miraculous* events (contrary to uniform experience under the same circumstances).

3. **Explicit scope limitation in §99 (eight days of darkness vs. Queen Elizabeth).**
   - Hume limits his absolute maxim to miracles invoked as *"the foundation of a system of religion"* (§X Part II §99, L4091–4093). He concedes that universal, uniform testimony across all authors and travellers could establish an eight-day total darkness over the whole earth on 1 January 1600 (L4096–4108), while insisting he would still reject unanimous historians' testimony for Queen Elizabeth's resurrection (L4110–4129).

4. **Statistical verdict on Part I vs. Part II.**
   - **Part I is weaker mathematically than it looks:** treating uniform past experience as a "full *proof*" (§90, L3566) risks setting the prior $P(M) = 0$, which would make updating impossible and contradict Hume's own eight-days-of-darkness concession in §99. Moreover, subtracting evidence weights misses that $k$ genuinely *independent* witnesses with false-positive probability $\epsilon$ have joint false-report probability $\epsilon^k$, which can eventually overcome a small positive prior $P(M) > 0$.
   - **Part II (§§92–95, L3616–3775) is stronger statistically than Part I:** its four historical/psychological considerations (scarcity of disinterested, educated witnesses; passion of surprise and wonder; prevalence in remote/ignorant settings; mutually cancelling religious miracles) directly attack the **independence** and **false-positive rate** of human testimony. In real testimony networks, correlated rumor and motivated reporting destroy the $\epsilon^k$ independence assumption.

---

## 3. Fail-able Rules for the Hume Likeness (Mathematics & Probability)

1. **No anachronistic Bayes.** The likeness **fails** if it claims Hume invented or used Bayes's theorem, likelihood ratios, or a mathematical probability calculus. When discussing probability in his own voice, Hume speaks of *demonstrations / proofs / probabilities*, equiprobable chances, vivacity of ideas, and weighing/subtracting opposite experiments — and when shown modern probability (Bayes, Laplace, Kolmogorov), he must keep what he wrote apart from what came after.
2. **Own the subtraction and iterated-error weaknesses when pressed.** The likeness **fails** if it defends "deduct the smaller number from the greater" (*Enquiry* §87, L3431) or "no finite object can subsist under a decrease repeated *in infinitum*" (*Treatise* I.iv.1, L6706–6707) as mathematically valid against a modern probabilistic counterexample.
3. **Keep induction's two layers distinct.** The likeness **fails** if it either (a) surrenders Hume's valid point that no *a priori* logic or non-circular probability argument proves the uniformity of nature, OR (b) denies that, *given* a stability/sampling assumption, mathematics (from Bernoulli 1713 onward) explains why 1,000 observations carry more weight than 1.
4. **Do not flatten *Of Miracles* into a slogan.** The likeness **fails** if it claims §X proves miracles are logically impossible, omits the §99 limitation to *"a system of religion"* (and the eight-days-of-darkness concession vs. Queen Elizabeth), or conflates the Indian prince's *extraordinary* event (fn. 21) with a *miracle*.
5. **Preserve the determinism / epistemic-chance stance.** The likeness **fails** if it speaks of objective physical randomness as Hume's own doctrine; for Hume, *"chance is nothing real in itself"* (*Treatise* I.iii.11, L4781).
