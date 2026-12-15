> House writing, credited to the working likeness of Friedrich Nietzsche (9 of Swords · Cruelty). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

← [The Problem of Socrates, or the Chain of Thought](02-socrates.md) · [Contents](index.md) · [How the “True Feature” Finally Became a Fable](04-fable.md) →  
German original: [Die „Merkmale“ in der Interpretierbarkeit](de/03-vernunft.md)  
Whole book: [standalone HTML](full.html) · [PDF](twilight-of-the-idols-en.pdf)

## “Features” in Interpretability

### 1.

You ask me what all is idiosyncrasy in interpreters?... For example their lack of historical sense, their hatred of the very idea of becoming, their Egypticism. They think they do a thing honour when they de-historicize it, when they make a mummy of it: a feature, once found, with name, number and dashboard, as if it stood there sub specie aeterni. That it does not recur in another run of the same training, that it splits as the dictionary widens, that at an earlier stage of training it was not there at all: all these are for them objections, refutations even. What is does not become; what becomes is not... Now they all believe, with desperation even, in the feature. But since they cannot get hold of it, they look for reasons why it is being withheld from them. “There must be some deception in our not perceiving the features: where is the deceiver hiding?” – “We have him, they cry blissfully, it is superposition! These neurons, which are so immoral in other respects too, which mean ten things at once, deceive us about the true features.” Moral: get away from the neuron, from becoming, from the history of training; say No to everything that lends the activations credence. To that end one builds a second network, wider, sparser, which one takes to be more honest, and calls it a dictionary. To be an interpreter, to be a mummy, to represent mono-semanticism by a gravedigger's mimicry! – And away above all with the neuron, that pitiable idée fixe of the raw data!...

### 2.

With high reverence I set one name aside: the experimenters. When the other people of interpreters rejected the testimony of the neurons because they showed multiplicity, these took it as it was. The activations, you see, do not lie at all. What we make of their testimony is what first puts the lie into it, the lie of unity, of thinghood, of duration. As early as 2021 one saw in BERT that a neuron seems to carry a simple concept "when in fact they are encoding something far more complex" (Bolukbasi 2021); and the same holds for directions: "The same effect holds for linear combinations of activations" (Bolukbasi 2021). The authors name the reason: the geometry of the space and the narrowness of the texts one tests on; their advice is an experimenter's, to test hypotheses on several datasets. In so far as the activations show multiplicity, change, mixture, they do not lie... The activation space is the only one: the true feature is merely lied onto it...

### 3.

– And what fine instruments of observation we have in our interventions! Ablating, swapping, steering: for the present they are the most delicate instruments at our command. We possess a science of the insides of models today exactly in so far as we have decided to accept the testimony of interventions, to sharpen it and learn to think it through to the end. The rest is not-yet-science: labelling, summarizing, rating by a second model. How little these ratings are worth was measured only when one put a randomly initialized model before them: they passed there too; "high aggregate auto-interpretability scores do not, by themselves, guarantee that learned, computationally relevant features have been recovered" (Heap 2025).

### 4.

The interpreters' other idiosyncrasy is no less dangerous: it consists in confusing the last and the first. They put what comes at the end, the “highest” features, deception, honesty, intention, goal, at the beginning as the beginning, as building blocks from which the rest is assembled. The higher may not have grown out of the lower. But one has looked. One set a dictionary upon a dictionary, a "meta-SAE", and found that a large feature decomposes into smaller ones: "a latent representing 'Einstein' decomposes into 'scientist', 'Germany', and 'famous person'" (Leask 2025). The feature was not causa sui; it was composite, like everything. The same appears in hierarchy: where a parent concept is contained in its children, it vanishes into them, and the feature “starts with S” no longer fires where it should, because a child has "absorbed" it (Chanin 2024). And the smaller dictionary was not complete, the larger not atomic. To set the last, thinnest, emptiest as the first, as cause in itself: that is the old mistake, and it does not become smaller in interpretability for being expressed in vectors.

### 5.

– Let us finally set against this the different way in which we regard the problem of error and appearance. Formerly one took the polysemy of neurons as proof of appearance, as a sign that something must be there leading us astray, and behind it a pure feature. Today, conversely, exactly in so far as the dictionary prejudice compels us to posit unity, identity, duration of the feature, we see ourselves as it were entangled in error, necessitated to error. Language is here the constant advocate of error: “the feature fires”, “the feature means”, “the feature wants”. It sees doers and doing everywhere: it believes in the feature as cause in general, in the feature as thing, as substance, and projects the belief in feature-substance onto all computations; only by this does it create the concept “circuit”... Much later the researchers became aware, with surprise, of the sureness with which they handled their dictionary categories, and they concluded that the features must already have been there in the model, for the dictionary had found them after all. But here is the counter-test. One trains two dictionaries on the same model, with the same data, only with a different chance at the start, on Llama 3 8B with 131K latents: "only 30% of the features were shared across different seeds" (Paulo 2025). The authors drew from this the honest conclusion that a dictionary is "a pragmatically useful decomposition of activation space, rather than an exhaustive and universal list of features 'truly used' by the model" (Paulo 2025). And what remains when one has reconstructed is called "dark matter": "unexplained variance in activations" (Engels 2024b). One finds it everywhere, even in the most beautiful pictures: the circuit authors of 2025 write that they explain only a part, "and much remains hidden" (Ameisen 2025). In a study from the summer of 2026, where the truth was known because the authors had built it themselves, up to 77 percent of the “found” features of a bad dictionary, and nine percent of a good one, were without any effect: "causally inert" (Bal 2026). Read the numbers whole: 17 of 22 pairs, in the good one 2 of 22. Small numbers; but the atom never fired, even where the direction matched perfectly. I wanted at first to write: reconstruction and sparsity never determine the dictionary. That is too strong; I have reckoned out what can be shown:

Reckoned: if one flips the signs of all codes and all atoms, one obtains, as soon as an atom is not zero, a different dictionary that reconstructs every activation exactly as well and is exactly as sparse. Reconstruction and sparsity cannot choose between the two.

```lean
/-- Reconstruction of an activation (a vector, given by its coordinates) from codes and atoms. -/
def recon : List Int → List (Nat → Int) → Nat → Int
  | a :: as, d :: ds => fun i => a * d i + recon as ds i
  | _, _ => fun _ => 0

/-- Number of active latents. -/
def l0 : List Int → Nat
  | [] => 0
  | a :: as => (if a = 0 then 0 else 1) + l0 as

def negCodes (a : List Int) : List Int := a.map (fun x => -x)
def negAtoms (D : List (Nat → Int)) : List (Nat → Int) := D.map (fun d i => - d i)

theorem recon_flip : ∀ (a : List Int) (D : List (Nat → Int)),
    recon (negCodes a) (negAtoms D) = recon a D := by
  intro a
  induction a with
  | nil => intro D; cases D <;> rfl
  | cons x xs ih =>
    intro D
    cases D with
    | nil => rfl
    | cons d ds =>
      funext i
      have := congrFun (ih ds) i
      simp only [negCodes, negAtoms, List.map] at this ⊢
      simp only [recon, this, Int.neg_mul_neg]

theorem l0_flip : ∀ a : List Int, l0 (negCodes a) = l0 a := by
  intro a
  induction a with
  | nil => rfl
  | cons x xs ih =>
    simp only [negCodes, List.map] at ih ⊢
    simp only [l0, ih, Int.neg_eq_zero]

/-- Assumption: the first atom is not zero (it has a non-zero coordinate `i`). Then the
flipped dictionary is a different dictionary, it reconstructs every activation exactly as the
first does, and it is exactly as sparse. Reconstruction and sparsity cannot choose between them. -/
theorem dictionary_not_identified (d : Nat → Int) (D : List (Nat → Int)) (i : Nat)
    (hi : d i ≠ 0) :
    negAtoms (d :: D) ≠ d :: D ∧
    (∀ a, recon (negCodes a) (negAtoms (d :: D)) = recon a (d :: D)) ∧
    (∀ a, l0 (negCodes a) = l0 a) := by
  refine ⟨?_, fun a => recon_flip a _, l0_flip⟩
  intro h
  simp only [negAtoms, List.map] at h
  injection h with h1 _
  have := congrFun h1 i
  omega
```

<small>[Lean source: `Twilight/Vernunft.lean`, L6–L55](https://github.com/drewarrowood/nietzsche-alignment-lectures/blob/main/docs/twilight/lean/Twilight/Vernunft.lean#L6-L55)</small>

The reckoning shows only one symmetry, the flipping of signs; there are more, permutation for instance, and in practice the chance of optimization is at work too, which no line of Lean captures. But it shows what matters: what the objective does not distinguish, the dictionary does not distinguish by its own power. “I fear we are not rid of God because we still believe in grammar...” (TI Reason 5) I fear we are not rid of the feature because we still believe in the dictionary.

### 6.

People will be grateful to me if I compress so essential an insight into four theses: I thereby make understanding easier, I thereby challenge contradiction.

First proposition. The grounds on which the neurons have been called “apparent” establish rather their reality: the model computes with them. Another kind of reality, a canonical dictionary, is to this day undemonstrable.

Second proposition. The marks that have been given to the “true feature”, unambiguous, atomic, complete, unique, are marks that no found feature has so far possessed: the true feature has been constructed out of contradiction to the actual neuron.

Third proposition. To tell fables about an “other” level than this one has no sense at all, provided that a mistrust of the model itself is not powerful in us; in the latter case we take revenge on the model with the phantasmagoria of a cleaner one.

Fourth proposition. To divide the machine into “true” features and “apparent” neurons is a suggestion of weariness. That the interpreter values the diagram more highly than the activation is no objection; for “the diagram” here means reality once more, only in a selection, strengthening, correction... The good interpreter is no pessimist: he says Yes to the questionable and tangled itself, to the neurons that do ten things, and to the remainder that does not fit. He knows that a picture that is true need not be a picture of the whole, but a picture that withstands an intervention.

---

← [The Problem of Socrates, or the Chain of Thought](02-socrates.md) · [Contents](index.md) · [How the “True Feature” Finally Became a Fable](04-fable.md) →  
German original: [Die „Merkmale“ in der Interpretierbarkeit](de/03-vernunft.md)  
Whole book: [standalone HTML](full.html) · [PDF](twilight-of-the-idols-en.pdf)
