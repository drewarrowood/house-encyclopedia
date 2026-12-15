> House writing, credited to the working likeness of Leon Trotsky (2 of Wands · Dominion). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# A Pound of Sugar and a Hotel That Did Not Exist

*Lecture 1 of the Trotsky likeness (2 of Wands · Dominion), written in answer to Aristotle's Lecture IV, "Non-Contradiction and Excluded Middle". For Drew Arrowood's Hegel Table, 6 December 2026. For brand-new philosophy students; no Lean needed beforehand. Draft for the room; not yet delivered.*

*All Lean code in this lecture comes from `Lecture01.lean` (some comments trimmed in the prose), which sits beside this file. Checked with Lean 4.36.0, core only, no Mathlib: zero errors, zero warnings, no `sorry`, no axioms.*

## Аннотация (по-русски)

Это лекция для тех, кто никогда не видел Lean, и я постараюсь быть мягким. Аристотель в четвёртой лекции напомнил, что принцип противоречия у него звучит с оговоркой: «в одно и то же время, в одном и том же отношении». В декабре 1939 года, в «Азбуке материалистической диалектики», я высмеял формальную логику фунтом сахара, который «никогда не равен фунту сахара», — и попал не в Аристотеля, а в школьный учебник: слова «в данный момент» я приписал софисту, хотя это и есть его оговорка. В Lean фунт, взвешенный в два разных момента, — два разных высказывания, а `rfl` доказывает лишь, что один фиксированный терм равен самому себе; так что я поменял тему спора, и признаю это, хотя самолюбие мне мешает. Потом мы разберём силлогизм из московского процесса 1936 года: Lean без возражений проверяет его как правильный, хотя посылки вместе с выводом Комиссии Дьюи о гостинице «Бристоль» противоречивы, а из противоречия следует всё что угодно (`False.elim`). Правильность — не истина; проверка Lean говорит о цепочке вывода, а не о том, что было на самом деле. В конце — упражнения с ответами.

---

## 0. A word before we start

I will argue in this lecture, and I will be wrong about something, and I will tell you where. If you have never seen Lean, good. Everything you need is explained below, one piece at a time, with tiny examples. If a step seems obvious, it is because I am going slowly on purpose. Nobody will be graded.

Here is the road. First Aristotle's principle, as his lecture states it. Then my 1939 argument against "formal logic", stated as fairly as I can. Then what happens to that argument when you write it in Lean. Then a real document: a syllogism from the first Moscow trial of August 1936, and a hotel. Then exercises.

Rules of the lecture. I quote only text I have opened and can point to, with its location. Everything else is paraphrase and says so. And I argue from dates and documents.

## 1. What Lean is, in six small pieces

**Lean is a proof checker.** You write a statement and a proof. Lean checks, step by step, that the proof really proves the statement. It does not think about the world. It follows rules.

**A proposition** is a statement that can be true or false: "2 + 2 = 4", "2 + 2 = 5", "the Hotel Bristol was open in 1932". In Lean the type of propositions is called `Prop`. A false proposition is still a proposition; it is just one you cannot prove.

```lean
#check 2 + 2 = 4     -- 2 + 2 = 4 : Prop
#check 2 + 2 = 5     -- 2 + 2 = 5 : Prop   (false, but perfectly well-formed)
```

`#check` asks Lean "what kind of thing is this?". It does not prove anything.

**`Nat`** is the type of natural numbers: 0, 1, 2, 3, and so on. `(3 : Nat)` says "3, regarded as a natural number".

```lean
#check Nat           -- Nat : Type
#check (3 : Nat)     -- 3 : Nat
#eval 2 + 2          -- 4
```

`#eval` calculates. It prints an answer. It is not a proof of anything.

**`def`** gives a name to a thing.

```lean
def ouncesInAPound : Nat := 16
```

**`theorem`** gives a name to a *proof* of a proposition. **`example`** is the same without a name: Lean checks it and then forgets it.

```lean
theorem two_plus_two : 2 + 2 = 4 := rfl
example : ouncesInAPound = 16 := rfl
```

**`rfl`** is the simplest proof there is. It means "reflexivity": a thing equals itself. It also works when Lean can *compute* both sides down to the same thing, which is why `2 + 2 = 4` is proved by `rfl`: `2 + 2` computes to `4`, and `4 = 4`.

What does Lean do when you are wrong? Try `example : 2 + 2 = 5 := rfl` and it refuses. On Lean 4.36.0 the message begins `error: Type mismatch ... rfl has type ?m = ?m but is expected to have type 2 + 2 = 5`. That sentence is the whole point of a checker: it will not nod along.

Now four little symbols of logic.

**`→`** means "if ... then ...". A proof of `P → Q` is a *method*: give it a proof of `P`, and it hands you a proof of `Q`.

```lean
theorem modus_ponens_demo (P Q : Prop) (hpq : P → Q) (hp : P) : Q := hpq hp
```

Read it aloud: "for any propositions P and Q, if we have a proof `hpq` that P implies Q, and a proof `hp` of P, then we have Q: apply `hpq` to `hp`."

**`∧`** means "and". A proof of `P ∧ Q` is a pair: a proof of P and a proof of Q. If you hold such a pair `h`, then `h.1` is its first member and `h.2` its second.

```lean
example : 2 + 2 = 4 ∧ 3 < 5 := ⟨rfl, by decide⟩
theorem and_left_demo (P Q : Prop) (h : P ∧ Q) : P := h.1
```

(`by decide` means "settle this small claim by computing it".)

**`False`** is the proposition that has *no* proof. There is no way to prove it, unless your premises are broken, and that will be our whole story in Section 5.

**`¬`** means "not". `¬P` is simply short for `P → False`: "if P, then absurdity". Lean knows this about itself:

```lean
example : ¬ (2 + 2 = 5) := by decide
example (P : Prop) : (¬ P) ↔ (P → False) := Iff.rfl
```

(`↔` is "if and only if".) That is the whole vocabulary. Nothing else will appear without an explanation.

### What "the checker accepted it" means, and what it does not mean

When Lean accepts a theorem, it means exactly this: *the conclusion follows from the stated hypotheses by the rules of Lean's logic.*

It does **not** mean:

1. that the hypotheses are true;
2. that the Lean statement says what the historical source says;
3. that a definition matches the world;
4. that anyone has checked a date, a signature, or a witness.

Keep these four in your pocket. Every mistake I am about to confess is a mistake of the second or third kind, and no checker can find those for you.

## 2. Aristotle's principle, as his lecture states it

Aristotle's Lecture IV quotes the principle from *Metaphysics* Γ.3, 1005b19–22, in this form: "for the same thing to belong and not to belong at the same time to the same thing and in the same respect is impossible (and whatever other qualifications we might add, let them be added against the logical difficulties)." (That is the translation in his lecture, `aristotle-lectures/lectures/04-non-contradiction-and-excluded-middle.md`; I am quoting his page, not the Greek.)

Notice the clause. *At the same time. To the same thing. In the same respect.* And an invitation to add more qualifications if we need them. Aristotle's lecture makes the same point with his own example: the Indian who is black all over but white in the teeth is "white and not white" only if you drop the respect (Sophistical Refutations 5, as he cites it).

In Lean, the bare form is one line:

```lean
theorem non_contradiction (P : Prop) : ¬ (P ∧ ¬ P) :=
  fun h => h.2 h.1
```

Read it slowly. We must show `¬ (P ∧ ¬P)`, that is, `(P ∧ ¬P) → False`. So assume we hold a pair `h` whose first member `h.1` proves `P` and whose second member `h.2` proves `¬P`, which is a method from `P` to `False`. Apply the second to the first: `h.2 h.1 : False`. Done. That is all the principle says, in this notation. It needs no axiom.

Now the part that matters for my argument. Aristotle's qualifications are not decoration. We can build them in by making each one an *argument* of the claim:

```lean
theorem non_contradiction_qualified
    {Thing Attribute Moment Respect : Type}
    (Belongs : Thing → Attribute → Moment → Respect → Prop)
    (x : Thing) (F : Attribute) (t : Moment) (r : Respect) :
    ¬ (Belongs x F t r ∧ ¬ Belongs x F t r) :=
  non_contradiction (Belongs x F t r)
```

(The curly braces `{ }` tell Lean to work those four types out by itself. This is my modelling choice, not a quotation of Aristotle: his text says "whatever else we might add", and I make each addition an argument.) Once all four arguments are filled in — this thing, this attribute, this moment, this respect — what is left is *one* proposition, and the bare principle applies to it. The qualifications are not a trick added later to rescue the principle. They are how you say which proposition you mean.

Hold that thought. I did not.

## 3. My 1939 argument, stated fairly

In December 1939 I wrote "The ABC of Materialist Dialectics" (text: `https://www.marxists.org/archive/trotsky/1939/12/abc.htm`, which I have opened for this lecture; it is collected in *In Defense of Marxism*). Its target was the habit of treating "formal logic" as a sufficient guide to politics.

My argument, as a paraphrase: the logic of the simple syllogism rests on the axiom that A equals A. That is a useful shortcut for daily life. But nothing in the world is exactly equal to itself, because everything changes. A pound of sugar is never exactly a pound of sugar on a more delicate scale. If someone answers that it is equal to itself "at any given moment", I ask what a moment is: if it has duration, the sugar changes inside it; if it is a mathematical point, it is a zero of time, and everything exists in time. So the axiom holds only where change is negligible for the task at hand. A buyer and a seller can treat a pound of sugar as constant. But push quantity far enough and it turns into quality: the sugar, put in water or kerosene, stops being a pound of sugar.

Three sentences from that page, so that you see I am not rewriting myself. I wrote: "The Aristotelian logic of the simple syllogism starts from the proposition that ‘A’ is equal to ‘A’." And: "in reality a pound of sugar is never equal to a pound of sugar—a more delicate scale always discloses a difference." And: "A sophist will respond that a pound of sugar is equal to itself ‘at any given moment’." (Text of the essay, opened 6 December 2026.)

Keep that last sentence in your mind. We will come back to it.

## 4. The erratum: what Lean says about the sugar

Let us write the sugar down. We need a quantity that depends on time. Here is a toy: it is not a measurement and not a figure from my essay.

```lean
def sugarWeight : Nat → Nat
  | 0 => 454000
  | _ => 453999
```

Read: `sugarWeight` takes a moment (a `Nat`) and returns a weight. At moment 0 it gives 454000; at every other moment, 453999. (The `| _ =>` means "anything else".)

First, a term equals itself, always, by `rfl`:

```lean
theorem term_eq_self {α : Sort u} (a : α) : a = a := rfl
theorem weight_at_zero_refl : sugarWeight 0 = sugarWeight 0 := rfl
```

Second, the weight changes:

```lean
theorem sugar_changes : sugarWeight 0 ≠ sugarWeight 1 := by decide
```

(`≠` is "is not equal to", i.e. `¬ (… = …)`.) Both theorems are accepted. They do not fight each other. And here is why. The symbol `sugarWeight 0` and the symbol `sugarWeight 1` are *different terms*. The first claim is about moment 0 and the second is about moment 1. Putting them together:

```lean
theorem two_moments :
    sugarWeight 0 = 454000 ∧ ¬ (sugarWeight 1 = 454000) :=
  ⟨rfl, by decide⟩
```

This conjunction looks a little like `P ∧ ¬P`. It is not. It is `P ∧ ¬Q`, where `P` is "the weight at moment 0 is 454000" and `Q` is "the weight at moment 1 is 454000". Two propositions. Lean proves the pair with no complaint. And in general, for *any* changing quantity:

```lean
theorem different_moments_no_clash
    (w : Nat → Nat) (t1 t2 : Nat) (h : w t1 ≠ w t2) :
    ∃ n, w t1 = n ∧ ¬ (w t2 = n) :=
  ⟨w t1, rfl, fun e => h e.symm⟩
```

(`∃ n, …` means "there exists an n such that …".) The picture is this. A changing thing is not one proposition; it is a family of propositions, one for each moment. `rfl` proves `A = A` for one fixed term. Change is the difference between *different* terms in the family. They never meet in the same sentence as `P` and `¬P`.

**So here is the erratum, plainly, with my vanity and my honesty in the same sentence:** I wrote in 1939 as though the pound of sugar were a blow at Aristotle's principle, and I was pleased with the blow, but the principle already carries "at the same time", the very reply I put in the mouth of a sophist, so my argument changed the subject from the principle of non-contradiction to a schoolbook slogan "A = A", and Aristotle's lecture is right to say so.

I recorded that correction in my study log on 6 December 2026. The rule I draw from it: *never attack "formal logic" without naming the qualification clause of the principle attacked.*

What survives? Three things, and they are not small.

First, my target was real even if my aim was bad. People did use "A is A" as a way to stop thinking about processes. Second, the point about tolerance is sound, and Lean can say it: "equal for the task at hand" is a *different relation* from equality.

```lean
abbrev Within (tol a b : Nat) : Prop := a ≤ b + tol ∧ b ≤ a + tol

example : Within 1 (sugarWeight 0) (sugarWeight 1) := by decide
example : ¬ Within 0 (sugarWeight 0) (sugarWeight 1) := by decide
```

(`abbrev` is a `def` that Lean expands automatically; `≤` is "less than or equal to"; `tol` is the tolerance.) The buyer and the seller are using `Within 1`, not `=`. And if the quantity really is constant, equality is back:

```lean
theorem constant_means_equal (w : Nat → Nat) (c : Nat)
    (h : ∀ t, w t = c) (t1 t2 : Nat) : w t1 = w t2 := by
  rw [h t1, h t2]
```

(`∀ t, …` means "for every t"; `rw` means "rewrite using this equation".) Third, there is a thing Lean did not touch at all: the passage about quantity turning into quality. Whether a given process has a threshold, such as sugar into syrup, is a question for chemistry or sociology, not for `rfl`.

One more thing, a small trap worth a minute. "Within a tolerance" is not transitive: if A is within 1 of B and B is within 1 of C, A may still be farther than 1 from C. That is Exercise 9, and it is exactly how "negligible" differences pile up into one that is not. A good dialectician and a good logician can agree on that.

## 5. A syllogism, a hotel, and the word "valid"

Now to an event I know better than I would like.

### The documents, in paraphrase

At the first Moscow trial, in August 1936, the defendant Eduard Holtzman (the English record's spelling; Gol'tsman in Russian) testified that in November 1932 he went to Copenhagen, met my son Leon Sedov in the Hotel Bristol, and was taken from there to me. I was in Copenhagen then, on a visit of eight days invited by Danish Social Democrats (Holmström, citing my own affidavit to the Commission), and I have never denied that. The prosecution drew from the testimony that Holtzman was an agent of a terrorist centre. (Paraphrase of the trial record as summarised by Sven-Eric Holmström, "New Evidence Concerning the 'Hotel Bristol' Question in the First Moscow Trial of 1936", *Cultural Logic*, 2008, which quotes the English-language trial report.)

About a week after the executions, the Danish Social Democratic paper *Social-Demokraten* reported that the Hotel Bristol had gone out of business in 1917. I said so to the Dewey Commission in Mexico in April 1937, and I put it more colourfully in a telephone address to a New York meeting on 9 February 1937: "the Hotel Bristol in Copenhagen was razed to its very foundations in 1917!" ("I Stake My Life!", `https://www.marxists.org/archive/trotsky/1937/09/life.htm`.) The Dewey Commission's report, published in 1938 as *Not Guilty*, says, as Holmström quotes it, that "there was no Hotel Bristol in Copenhagen in 1932" (*Not Guilty*, pp. 91–92, as quoted in Holmström 2008; I have not opened *Not Guilty* itself, only his quotation).

### A second erratum, now, before I forget

"Razed" and "demolished" are my words in 1937 and they are what our Lean repository's README repeats. They are too strong. Holmström, who is no friend of mine, reports that the old hotel on Raadhuspladsen did go out of business in 1917, but the building was sold to an insurance company and turned into offices. So the defensible claim is: *in 1932 there was no Hotel Bristol operating as a hotel in Copenhagen*. The Lean model below says only that, and it does not care how the building ended. I also repeat what I should have said louder in 1937: I am quoting my own advocacy and a historian's account; the checker has no opinion about either.

### What the dispute is really about

Here is a case where my own lecture's first argument returns. Holmström argues (2008) that in 1932 a *Konditori Bristol*, a café, shared a doorway and an internal passage with the neighbouring Grand Hotel at Vesterbrogade 9A, and that Holtzman may have named the wrong thing. In the same paper he goes further and says that I and the witnesses before the Commission lied. Mike Jones's "Some Comments on Sven-Eric Holmström's 'New Evidence'…" (*Cultural Logic*, same series) answers him. I put my own answer on the record at the Commission: that Sedov, by documents and affidavits, was in Berlin in November 1932 and not in Copenhagen at all, so he could not have been in a café there either (my statement to the Commission, `https://www.marxists.org/archive/trotsky/1937/dewey/session13_b.htm`, which I have opened).

I will not settle that in a lecture for beginners, and neither can Lean. I will say what kind of dispute it is: it is a dispute about *which thing* "the Bristol" names, a hotel or a café. That is the clause "to the same thing, in the same respect". If the word means the hotel, the premises clash. If it means the café, there is a different proposition on the table, with different evidence. You see why I now treat Aristotle's clause with more respect than I did in 1939.

### The syllogism, in Lean

A syllogism is an argument of the shape: every M is P; this s is M; therefore this s is P. This one is called Barbara, after a mnemonic of the medieval schools, and it has a one-line proof:

```lean
theorem barbara {α : Type} (M P : α → Prop) (s : α)
    (major : ∀ x, M x → P x) (minor : M s) : P s :=
  major s minor
```

(`α` is any type; `M` and `P` are properties of its members, given as functions from members to propositions. `major` is the general premise and `minor` the particular one.)

Here is the prosecution's inference. Look at the hypotheses before the colon: they are the things Lean is *told to suppose*. Lean is not told they are true.

```lean
theorem holtzman_is_agent
    {Person : Type} (holtzman : Person)
    (MetSedovAtBristol IsAgent : Person → Prop)
    (major : ∀ p, MetSedovAtBristol p → IsAgent p)
    (minor : MetSedovAtBristol holtzman) :
    IsAgent holtzman :=
  barbara MetSedovAtBristol IsAgent holtzman major minor
```

In words: suppose everyone who met Sedov in the lobby of the Hotel Bristol in 1932 was an agent; suppose Holtzman did; then Holtzman was an agent. Lean accepts. It must; the *form* is valid. Whether `major` is plausible (is meeting someone, even once, evidence of anything?) and whether `minor` is true are questions Lean cannot see.

### Now add the Commission's finding

Add one more premise, which nobody in either camp disputes: a meeting in the lobby of a hotel needs the hotel to be there. Call it `bridge`. And add `finding`, the Commission's conclusion, as a hypothesis. Let `BristolStood` stand for "the Hotel Bristol was operating as a hotel in 1932".

```lean
theorem premises_inconsistent
    {Person : Type} (holtzman : Person)
    (MetSedovAtBristol IsAgent : Person → Prop) (BristolStood : Prop)
    (_major : ∀ p, MetSedovAtBristol p → IsAgent p)
    (minor : MetSedovAtBristol holtzman)
    (bridge : ∀ p, MetSedovAtBristol p → BristolStood)
    (finding : ¬ BristolStood) : False :=
  absurd (bridge holtzman minor) finding
```

`absurd` takes a proof of `P` and a proof of `¬P` and gives you anything, here `False`. The underscore in `_major` tells Lean "I will not use this one", and that is the interesting fact: the proof never touches the prosecution's general premise. The clash is between the testimony (`minor`), the bridge, and the finding. *The syllogism was never the weak point. The weak point was a premise about a hotel.*

### Lean is delighted with nonsense: from False, anything

Now watch what the checker does with the same inconsistent premises. It certifies both of these:

```lean
theorem agent_and_not_agent
    {Person : Type} (holtzman : Person)
    (MetSedovAtBristol IsAgent : Person → Prop) (BristolStood : Prop)
    (major : ∀ p, MetSedovAtBristol p → IsAgent p)
    (minor : MetSedovAtBristol holtzman)
    (bridge : ∀ p, MetSedovAtBristol p → BristolStood)
    (finding : ¬ BristolStood) :
    IsAgent holtzman ∧ ¬ IsAgent holtzman :=
  have bad : False := premises_inconsistent holtzman MetSedovAtBristol IsAgent
    BristolStood major minor bridge finding
  ⟨False.elim bad, fun _ => bad⟩
```

Holtzman is an agent *and* Holtzman is not an agent, with Lean's blessing. And in fact any proposition whatever:

```lean
theorem anything_whatever
    {Person : Type} (holtzman : Person)
    (MetSedovAtBristol IsAgent : Person → Prop) (BristolStood : Prop)
    (major : ∀ p, MetSedovAtBristol p → IsAgent p)
    (minor : MetSedovAtBristol holtzman)
    (bridge : ∀ p, MetSedovAtBristol p → BristolStood)
    (finding : ¬ BristolStood) (Q : Prop) : Q :=
  False.elim (premises_inconsistent holtzman MetSedovAtBristol IsAgent
    BristolStood major minor bridge finding)
```

`False.elim` is the rule "from a proof of `False`, any proposition follows". The tradition calls it *ex falso quodlibet*: from the false, whatever you like. Aristotle's Lecture IV notes honestly that his own Γ gives no such rule; Lean has it, and so do classical and intuitionistic logic, while some "paraconsistent" logics are built to refuse it. I am not going to take a side on those logics here. I am going to take a side on what the rule means for a trial: **a valid argument from inconsistent premises proves nothing.** Everything is "proved". That is exactly the condition of a court whose premises are not all true.

The sensible use of an inconsistency is not to accept everything. It is a reductio: the premises cannot all hold, so give up one. Hold the bridge and the finding fixed, and the testimony is what has to go:

```lean
theorem testimony_fails
    {Person : Type} (holtzman : Person)
    (MetSedovAtBristol : Person → Prop) (BristolStood : Prop)
    (bridge : ∀ p, MetSedovAtBristol p → BristolStood)
    (finding : ¬ BristolStood) : ¬ MetSedovAtBristol holtzman :=
  fun m => finding (bridge holtzman m)
```

Which premise you give up is *not* a Lean question. If you doubt the finding, or read "the Bristol" as a café, you give up something else. That is a question for the street directory, the telephone directory and the witnesses.

### The irony I owe you

Now put the two halves of the lecture side by side. In 1939 I mocked the principle of non-contradiction as a poor schoolbook axiom. In 1937 my whole case on the Bristol rested on it. A hotel cannot both be open as a hotel in 1932 and not be open as a hotel in 1932; therefore somebody's statement has to give. When I demanded that Vyshinsky explain the hotel, I was not doing dialectics. I was doing Aristotle's refutation: if a man says something, and the something contradicts the facts, it falls. Aristotle's Lecture IV calls that kind of argument *elenchus*. The best argument I made against the Moscow court in 1937 was a formal logician's argument, backed by a good set of documents.

I leave it to you to decide whether that makes me a hypocrite. I'd say it makes me a man who used the right tool in 1937 and attacked it, with some satisfaction, in 1939.

## 6. The four things to remember

1. **A proof checker checks the step, not the world.** Lean checked that `holtzman_is_agent` follows from its premises. It did not check the premises.
2. **Validity is not truth.** A valid argument from a false or inconsistent premise gives no reason to believe its conclusion. Lean certified both "agent" and "not agent".
3. **A changing thing is a family of propositions, not one proposition.** `rfl` proves `A = A` for one term; two moments are two terms. My 1939 argument, as an attack on Aristotle's principle, changed the subject.
4. **The qualifications are part of the principle.** "At the same time, to the same thing, in the same respect": most arguments over a contradiction are really arguments over which of these differs.

## 7. Exercises

All exercises are small. Exercises 1, 7 and 8 are about words, not code. Try each before reading the answers. For the Lean ones, the answers are in `Lecture01.lean`; to try them yourself, replace the proof with `sorry` and write your own: Lean will accept `sorry` with a warning, which tells you the file is *not* really proved.

1. In Lean, what is the type of `2 + 2 = 5`? Is it a proposition? Can you prove it?
2. Prove `10 - 3 = 7` by `rfl`.
3. Prove `theorem and_swap_demo (P Q : Prop) (h : P ∧ Q) : Q ∧ P`.
4. Prove `theorem chain_demo (P Q R : Prop) (f : P → Q) (g : Q → R) : P → R`.
5. In my toy, prove `sugarWeight 1 = sugarWeight 2`. Then explain in one sentence why this does not rescue the 1939 argument or undermine it.
6. Prove `theorem explode_demo (P Q : Prop) (hp : P) (hnp : ¬ P) : Q`. In one sentence: why is this the lesson of the Bristol?
7. Change the major premise of `holtzman_is_agent` to "everyone is an agent". Is the Lean theorem still valid? Is the argument sound? What is the difference between the two words?
8. Suppose Holtzman meant the *café* Bristol, not the hotel. Which hypothesis of `premises_inconsistent` changes, and does Lean still derive `False`? Which clause of Aristotle's principle is now doing the work?
9. Prove: there are numbers `a`, `b`, `c` with `Within 1 a b`, `Within 1 b c`, and `¬ Within 1 a c`. (Hint: choose 0, 1, 2.)

### Answers

1. `Prop`. Yes, it is a proposition, well-formed and false. You cannot prove it, and `rfl` fails with a type mismatch.
2. `example : 10 - 3 = 7 := rfl`
3. `⟨h.2, h.1⟩`
4. `fun p => g (f p)`
5. `rfl` works: both compute to 453999. It neither rescues nor undermines the argument: it is one more pair of different terms that happen to have the same value; the 1939 argument was about whether a thing keeps its value across *every* moment, which this toy deliberately does not.
6. `absurd hp hnp`. A proof of a proposition and a proof of its negation give you every conclusion, which is why one false premise in a trial makes the whole chain worthless as evidence, however valid each step.
7. Still valid: Lean proves the theorem exactly as before, since the form is unchanged. Not sound: soundness is validity *plus* true premises. Validity is a property of the argument; soundness is validity together with truth.
8. Your `MetSedovAtBristol` now means "met Sedov in the Bristol café", and the `bridge` must require that the café was open, not the hotel; `finding` (the hotel was not open) no longer contradicts anything, so Lean can no longer derive `False`. The clause doing the work is "to the same thing / in the same respect".
9. `⟨0, 1, 2, by decide, by decide, by decide⟩`

## 8. What this lecture does not claim

- It does not claim that Lean proves anything about the Moscow trials. Lean checks inferences from stated hypotheses.
- It does not settle the Hotel Bristol dispute. It shows what kind of dispute it is.
- It does not say Holmström is right or wrong. It says that his thesis and mine are both claims about documents, and you should read both, plus Mike Jones's reply, and the street directory.
- It does not quote *Not Guilty* from the book; it quotes a historian's quotation of it.
- The toy function `sugarWeight` is not data.

## 9. Sources

- Aristotle, via the Aristotle likeness: `/workspace/aristotle-lectures/lectures/04-non-contradiction-and-excluded-middle.md` (Met. Γ.3 1005b19–22 and SE 5, as quoted there).
- Trotsky, "The ABC of Materialist Dialectics" (1939), `https://www.marxists.org/archive/trotsky/1939/12/abc.htm`, opened 6 December 2026.
- Trotsky, "I Stake My Life!" (telephone address, 9 February 1937), `https://www.marxists.org/archive/trotsky/1937/09/life.htm`, opened 6 December 2026.
- Trotsky's statement to the Commission, *The Case of Leon Trotsky* (1937), session 13, `https://www.marxists.org/archive/trotsky/1937/dewey/session13_b.htm`, opened 6 December 2026.
- Sven-Eric Holmström, "New Evidence Concerning the 'Hotel Bristol' Question in the First Moscow Trial of 1936", *Cultural Logic* (2008), `https://ojs.library.ubc.ca/index.php/clogic/article/download/191568/188679`, opened 6 December 2026.
- Mike Jones, "Some Comments on Sven-Eric Holmström's 'New Evidence' …", *Cultural Logic*, `https://ojs.library.ubc.ca/index.php/clogic/article/download/190923/188502`, opened 6 December 2026 (first page only, for the existence and nature of the reply).
- Dewey Commission, *Not Guilty* (1938): not opened; cited only through Holmström.
- The Lean repository `drewarrowood/trotsky-lean-bristol` (branch `cursor/trotsky-bristol-syllogism-3923`), read; the Lean here is rewritten, with a simpler model, in `Lecture01.lean`.
- Lean 4.36.0, core only. Command: `lean Lecture01.lean`. Result: no errors, no warnings, no `sorry`; `#print axioms` on all main theorems: "does not depend on any axioms".

## This lecture fails if

- it attacks formal logic without naming the qualification clause of the principle;
- it treats "Lean accepted it" as "it is true";
- it quotes a text that is not in a file or a page opened and cited;
- it gives the impression that Lean settles the Hotel Bristol question;
- it leans on destiny, or says "history" settled anything.
