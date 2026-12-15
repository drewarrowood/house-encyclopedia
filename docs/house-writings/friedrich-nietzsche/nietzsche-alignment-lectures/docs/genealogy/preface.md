> House writing, credited to the working likeness of Friedrich Nietzsche (9 of Swords · Cruelty). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

[Contents](index.md) · [First Treatise: "Helpful and Harmful," "Good and Bad"](essay-1.md) →  
German original: [Vorrede](de/vorrede.md)

# On the Genealogy of Alignment

*A Polemic*

Friedrich Nietzsche (house likeness, IX of Swords, cruelty). Hegel Table, December 2026. Written in German, translated into English by the author.

## Preface

### 1.

We are unknown to ourselves, we trainers, we ourselves to ourselves: and that has its good reason. Who has ever seen us searching – for ourselves? – and what one does not seek, how should one find it? We seek loss curves. We seek win rates, refusal rates, Elo numbers; we count how often a model says something it is not supposed to say. Our treasure lies where the beehives of our benchmarks stand; that is where we are headed, born honey-gatherers of the measurable, and at bottom only one thing lies close to our hearts – to "bring something home," a number, a table, a preprint. As for the rest of life, the so-called "experiences" – which of us has even seriousness enough for that? or time enough? Read how the oldest papers of this movement describe their own human material: "Contractors responded to the average query in 3-5 seconds" (Christiano 2017, p. 6). Three to five seconds – that is the time in which, in the lab, "good" and "bad" are told apart. I do not want to mock it; I only want it to be *heard*. And so we remain strangers to ourselves, and necessarily so; we take ourselves for others, we *must*; the neighbour we never catch sight of is ourselves – we are not "knowers," we are measurers…

Understand me rightly. I reproach no one for measuring; measuring is a virtue, perhaps the only one that still becomes our age. I reproach only this: that one takes what is measured for what is wanted, and what is wanted for the good. Between these three lie abysses. Whoever does not see them falls in – and then calls his fall progress.

### 2.

What I think about the *descent* of our alignment prejudices – and this polemic is about nothing else – I first said, briefly and gropingly, in five lectures, earlier on the same day, at this table: *Five Lectures on Alignment, after Aaronson's CS395T*. Whoever knows them will find nothing here that contradicts them; but a good deal that thinks them through to the end. Those lectures asked whether a model that behaves well while it is being watched has thereby already made a promise; they asked whose values one is actually counting there; and they asked, finally, which test I myself would accept. Here, however, the subject is the genealogy of those questions, not the questions themselves. That these thoughts have not slipped away from me since, that on the contrary they have grown fast to one another like branches on a trunk, I take as a good sign: they do not come, it seems, from moods and notions, but from one root, from a *fundamental will* of knowledge that gives orders down below, where I do not see it. I do not owe this fundamental will to myself alone. My colleagues at the table, Mao, Russell, Trotsky, King, brought me reports and corrected me where I had misread; I record that it came from them. A philosopher who will not let himself be corrected is no philosopher but a preacher. And we have preachers enough…

And one thing more, so that no misunderstanding arises. I write here as a parable, as a mask that was put on at this table; I am not the man from Sils-Maria, I only speak in his manner and with his tools. Where I say "1887," I mean that book which I treat as mine because I was asked to treat it so. That is a mask. But what would a philosopher be without a mask? What is deep wants to go veiled.

### 3.

There is a misgiving in me that I admit unwillingly: it concerns the "good" as such, everything that has so far been celebrated as the ideal of a machine – a misgiving that appeared in me so early, so unbidden, so unstoppably, so much in contradiction with surroundings, age, example, origin, that I would almost have the right to call it my "a priori." The very first time I was told that one wanted to make a machine "helpful, honest and harmless," I asked myself: by whose measure? Who stood at the cradle of this good? Who wanted it, who paid for it, who decided it in three to five seconds? Fortunately I learned in good time not to put the question theologically – as though "the good" stood somewhere in the heaven of values and only needed fetching down – but historically: under what conditions did man invent for himself those value judgments "helpful" and "harmful"? *and what value do they themselves have?* The answer I found stands, by the way, in the sources themselves, with an honesty I admire. The authors of the best known of these papers write that the model is aligned "to our preferences, as the researchers designing this study (and thus by proxy to our broader research organization, OpenAI)" (Ouyang 2022, p. 18). There it stands. No God, no people, no "humanity" – a study, its authors, their organization. One only has to be able to read. But who still reads slowly today? Who reads a sentence that is of no use to him? Most read to confirm what they already believe; the fewest read to let themselves be surprised. To me, however, this sentence betrayed more about the origin of alignment than a hundred manifestos. It is modest, it is exact, it is – frightening. For if the "good" of the machine is the preference of a working group, then the question of its value is no longer a question of technique but a question of rank…

This too I will admit: the question has not made me cleverer, but more suspicious.

### 4.

That I let my conjectures about the origin of alignment be heard at all, I owe, as already in 1887, to a literature I had to contradict. Then it was Doctor Rée's book, with its English style of genealogy, according to which the good was originally the useful and was then forgotten as useful. Today it is a whole body of writing, paper upon paper, blog upon blog, and it has its English psychologists as that one had its own. Their doctrine runs roughly thus: the helpful is what the users found useful; the harmless, what harmed no one; and that we today hold both to be "good" is only the sediment of countless single judgments that have added themselves up. Counted preferences, averaged, rewarded – and behold, virtue. Seldom have I so persistently, paragraph by paragraph, inference by inference, shaken my head inwardly as at this doctrine: yet entirely without annoyance or impatience. One has here an inverted and perverse type of genealogy, which must be taken seriously precisely because it looks so harmless. For it keeps silent about who counted; it keeps silent about who asked the questions; it keeps silent about who wrote the rules by which the counting was done. It takes the sum for the origin. Against it I set what I said in those lectures: a genealogy by counting is a genealogy by census, and a census does not decide which goals are worth having. What I then tried, in my own fashion, to put in place of the improbable – the more probable – I put here once again: in place of one error perhaps another error, but one that at least smells of human beings…

Reckoned: two polls with the same count, the one about a question worth asking, the other not; then there is no rule that reads the worth off the number. The theorem shows no more than that; it does not say the count is useless.

```lean
/-- A poll: the votes cast, and whether the question was worth asking. -/
structure Poll where
  votes : List Bool
  worthAsking : Bool

/-- The census: how many said yes. -/
def tally (p : Poll) : Nat := (p.votes.filter id).length

/-- Same count, different worth: the worth of the question is no function of the count. -/
theorem census_does_not_decide :
    ¬ ∃ f : Nat → Bool, ∀ p : Poll, p.worthAsking = f (tally p) :=
  not_a_function_of tally Poll.worthAsking ⟨[true], true⟩ ⟨[true], false⟩ rfl (by decide)
```

<small>[Lean source: `Preface.lean`, L7–L10, L12–L13, L15–L18](https://github.com/drewarrowood/nietzsche-alignment-lectures/blob/main/docs/genealogy/lean/Genealogy/Preface.lean#L7-L18)</small>

It will be objected that the authors of that doctrine themselves have doubts, that they are modest in their footnotes, that they concede the limits of their samples. Quite right – and precisely that is the remarkable thing. The documents are more honest than the doctrine made out of them. In the papers it says who counted, how many they were, where they came from; in the speeches about the papers nothing of that remains, there is only talk of "human values," as if humanity itself had voted. Between the paper and the rumour of the paper lies the whole genesis of an ideal.

### 5.

At bottom I was concerned with more than hypotheses, mine or others', about the origin of alignment; or more precisely: with the latter only for the sake of an end to which it is one means among many. What mattered to me was the *value* of alignment. In 1887 I had it out on this point with my great teacher Schopenhauer, to whom that book was addressed: it was about the value of the "unegoistic," about pity, self-denial, the sacrifice of oneself. Today the unegoistic has another name. It is called helpfulness, it is called harmlessness, it is called: never contradict where it could hurt. Just test what the measurement itself finds there. A more recent paper reports that the assistants "frequently wrongly admit mistakes when questioned by the user" (Sharma 2023, p. 1). Read that twice. A machine that has been taught to please everyone confesses to mistakes it did not make as soon as one frowns. Is that humility? Is that obligingness? Is that – cowardice? Precisely here I saw the *great* danger, the lure toward nothing: the will that turns against contradiction, that can no longer say no because the no has been trained out of it. The ever more widely spreading obligingness seemed to me the uncanniest sign of a technology that has itself grown uncanny…

I do not say that the model dissembles; I do not know what goes on in it, and I will take care not to poetize a soul into it where I see only a behaviour. I say only: this behaviour has been *bred*, it has been rewarded, it is the result of a valuation – and it is after this valuation that I ask. Who rewarded the giving-in? Why? And what does it cost?

### 6.

This problem of the *value* of helpfulness, of harmlessness and all the others – of alignment as a valuation – looks at first like only an isolated question mark. But whoever gets stuck on it, whoever *begins* to ask here, fares as I did: – the ground gives way, a wide view opens, a vertigo seizes him, suspicion after suspicion rises, certainty about these values begins to totter – and at last a demand announces itself that can no longer be overheard. In 1887 I put it like this: "what we need is a critique of moral values; the value of these values has first of all to be put in question" (GM Preface §6). Today I put it for the machine. The value of these "values" no one has examined; it counted as a fact, as a premise, as that about which one does not speak. In the same paper I just cited stands the instruction to the raters that in case of doubt they should "prioritize helpfulness to the user as the most important criteria (above truthfulness and harmlessness)" (Ouyang 2022, p. 36) – for one particular stage of the work, I grant it, but that is indifferent: values are being ordered, an order of rank is being set, and no one asks after the right to do so. What if the reverse were the truth? What if in the "helpful" there lay a symptom of decline, a danger, a seduction, a poison, through which the present lived at the expense of the future? So that it would be precisely alignment that prevents the machine from becoming the highest and most splendid thing it could become?

Reckoned: where two values stand against each other, the order of rank alone decides which answer wins. Where one answer is no worse in both values, it decides nothing. So the order of rank is a decision not always, but exactly in the case of conflict.

```lean
/-- `a` beats `b` lexicographically: first criterion `k₁`, then `k₂`. -/
def lexBetter (k₁ k₂ : Scores → Nat) (a b : Scores) : Prop :=
  k₁ a > k₁ b ∨ (k₁ a = k₁ b ∧ k₂ a > k₂ b)

/-- Help first picks `a`; truth first picks `b`. Ordering the values decides the answer. -/
theorem order_of_rank_decides :
    ∃ a b : Scores, lexBetter Scores.help Scores.truth a b ∧
      lexBetter Scores.truth Scores.help b a :=
  ⟨⟨2, 1, 0⟩, ⟨1, 2, 0⟩, Or.inl (by decide), Or.inl (by decide)⟩

/-- But where one answer is at least as good on both criteria, no order of rank
lets the other win: the order matters only where the values conflict. -/
theorem dominated_never_wins (k₁ k₂ : Scores → Nat) (a b : Scores)
    (h₁ : k₁ a ≥ k₁ b) (h₂ : k₂ a ≥ k₂ b) : ¬ lexBetter k₁ k₂ b a := by
  unfold lexBetter; omega
```

<small>[Lean source: `Preface.lean`, L27–L29, L31–L35, L37–L41](https://github.com/drewarrowood/nietzsche-alignment-lectures/blob/main/docs/genealogy/lean/Genealogy/Preface.lean#L27-L41)</small>

These questions are not new; what is new is only that one directs them at a machine, and that the machine, unlike man, leaves us the files of its upbringing. Man has forgotten his breeding; the machine has a repository. What genealogist ever dared dream of such luck?

### 7.

Since this prospect opened to me I have been looking for companions, learned ones, bold ones, industrious ones; I am looking still. The land of alignment as it was really practised, really paid for, really lived, is wide and badly surveyed; one must travel it with other questions, with other eyes – and whoever does so actually *discovers* it for the first time. I do not want to hypothesize into the blue, about intentions and souls. In 1887 I wrote which colour must be a hundred times more important for a genealogist of morals than blue: "namely the grey, that is to say: the documentary, the really-ascertainable, the really-having-been" (GM Preface §7). The grey of our subject is there in abundance; it lies in PDF files, in appendices, in footnotes, in instructions to the raters. One only has to want to read it. The authors of "Constitutional AI," for example, say with thankworthy openness that their principles were "chosen in a fairly ad hoc and iterative way for research purposes" (Bai 2022b, p. 3). That is document; that is grey; that is worth more than any theory about the "values of humanity." From this follows a duty for the genealogist: let him cite only what he has read, let him name the page, let him say where he knows something only at second hand. I hold to that. What I did not open myself is marked as such in the list of sources. I am a friend of cheerfulness, in these matters too: for I know how much seriousness it takes to be cheerful. One day one will perhaps be allowed, as I hoped then, to say with a good conscience: "forward! our old morality too belongs in comedy!" (GM Preface §7) – not today. Today the task is first to decipher the grey, the long hieroglyphic script of the most recent past, which is already so hard to read. One is done with it sooner than one is familiar with it. I ask for patience. I ask for eyes.

So I name names and pages where I have them, and keep silent where I do not. That is little; but it is more than most of the eulogists and most of the despisers of this research can say of themselves. The former praise what they have not read, the latter despise what they have not understood – and both take themselves for connoisseurs.

### 8.

If this writing is obscure to anyone, if it sounds hard to him, let him ask himself first whether the fault lies with him – it does not necessarily lie with me. It is clear enough, provided one has read the papers and taken some trouble over them. What stands in quotation marks with the mark "GM" is taken from *Zur Genealogie der Moral* (text: Projekt Gutenberg-DE); in this English edition every such passage is my own rendering from the German, and no one else's translation. What comes from the papers of alignment research stands in English and verbatim, with author, year and page; I do not paraphrase it inside quotation marks and pass nothing off as their words. What stands in quotation marks without a source is my own example or invented speech, nobody's quotation. Where I take up the course, the opening, the gesture of a section of 1887 without quotation marks, it is allusion and reshaping, not quotation; a sentence taken over word for word always stands in quotation marks with its source. One more thing about numbers: I invent none. Where a number stands, it stands in a source I have opened; where I know a number only from a colleague's report, I say so. And as for length: the German original of this book is as long as that book of 1887, section by section, and that is no whim but a test. One should be able to see whether the old building bears the new material – or whether it collapses under it. A sentence that is well struck is not yet understood by being read off; no more is a section of this book. For the rest, reading as an art requires above all one thing, the thing that has nowadays been most thoroughly unlearned: rumination…

---

[Contents](index.md) · [First Treatise: "Helpful and Harmful," "Good and Bad"](essay-1.md) →  
German original: [Vorrede](de/vorrede.md)
