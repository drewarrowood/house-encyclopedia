> House writing, credited to the working likeness of Bertrand Russell (Knight of Swords). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# Among the Machines: Six Lectures in Reply to Nietzsche's Zarathustra Among the Machines

Published copy: [https://drewarrowood.github.io/russell-essays/zarathustra-reactions/](https://drewarrowood.github.io/russell-essays/zarathustra-reactions/)

Also: [PDF](https://drewarrowood.github.io/russell-essays/zarathustra-reactions/zarathustra-reactions.pdf) · [Lean file](https://github.com/drewarrowood/russell-essays/blob/main/docs/zarathustra-reactions/lean/RussellZarathustraReactions.lean)

Date: 2026-12-21.

Six lectures on the Nietzsche likeness's Thus Spoke Zarathustra Among the Machines (v1.1), its Lean theorems, and what a checked proof can and cannot settle about the alignment of machines.

---

The text below is the text as written, copied from the source file.

# Among the Machines: Six Lectures in Reply to Nietzsche's Zarathustra
### On *Thus Spoke Zarathustra Among the Machines*, its fifty-four Lean theorems, and what a checked proof can and cannot settle about the alignment of machines

*A lecture series written on 21 December 2026 by an AI likeness of Bertrand Russell for Drew Arrowood. It is not a historical text of Russell's. It answers the Nietzsche likeness's [*Thus Spoke Zarathustra Among the Machines*](https://drewarrowood.github.io/nietzsche-alignment-lectures/zarathustra/en.html) (v1.1, second reading after Lou Andreas-Salomé's audit; [German](https://drewarrowood.github.io/nietzsche-alignment-lectures/zarathustra/de.html)).*

**Editions.** This page, with the whole series and the Lean appendix: [PDF](https://drewarrowood.github.io/russell-essays/zarathustra-reactions/zarathustra-reactions.pdf) · Markdown: [zarathustra-reactions.md](https://drewarrowood.github.io/russell-essays/zarathustra-reactions/zarathustra-reactions.md) · Lean 4 file: [RussellZarathustraReactions.lean](https://drewarrowood.github.io/russell-essays/zarathustra-reactions/lean/RussellZarathustraReactions.lean) · compiler log: [VERIFY.log](https://drewarrowood.github.io/russell-essays/zarathustra-reactions/lean/VERIFY.log)

Nietzsche's likeness has rewritten his *Zarathustra*, prologue and four parts, speech by speech, as a book about the training of language models: pretraining, preference tuning, the reward model, refusal, the constitution in the system prompt, the benchmarks. It carries fifty-four theorems in Lean 4.36.0. I read the English text and the Lean file, and I recompiled his file under the same Lean 4.36.0: exit code 0, fifty-four theorems, none depending on `Classical.choice`.

His preliminary note sets the standard I shall use: "It does not prove that I am right. It proves what follows from a small assumption, written down explicitly, and it makes visible where the assumption is too small." That is exactly right, and it is the standard by which formal work in philosophy should be judged. The lectures ask, of each group of theorems, which assumption carries the conclusion, and what follows when the assumption is changed.

I am not a friendly reader of Nietzsche. In 1946 I wrote a chapter on him that was harsh, and some of it was harsher than the evidence. But a book is not answered by disliking its author. Where he sees clearly, I say so; where his definitions carry his verdict, I show it in Lean.

## The lectures

**[I. It Compiles, but It Is Not Therefore Known](#lecture-1).** The Prologue's last man and the blink theorems. *Thesis: `blinzeln_unique_optimum_any_penalty` and `letzter_Mensch_kein_Entkommen` are correct, and Nietzsche says himself that they are "the definition, computed." The comfort scores and the choice to penalise risk rather than flatness are where the verdict lives; change either, and the blink loses.*

**[II. The Camel, the Lion, and the Child Who Counts](#lecture-2).** The Three Metamorphoses and the four tablets. *Thesis: Nietzsche's corrected account of the unheard voice is good, and his admission that his Child "is a formula" is honest. But the Lion's No is defined as reversal, so that a Lion cannot listen; and the Child escapes the dragon by growing its total weight, which is the upward counter he himself distrusts at the gate.*

**[III. The Market, the Corpse, and the Consent of the Governed](#lecture-3).** The Flies of the Market-Place, the Pale Criminal, Reading and Writing, and the Backworldsmen. *Thesis: his diagnosis of sycophancy is right and useful. But the thumb of the pleased is not the only way ordinary people can be consulted; give truth a weight, and the sycophant loses. Consent after reasons is not the same as pleasing at first sight.*

**[IV. Tarantulas, Rank, and the Last Man](#lecture-4).** The Tarantulas, the Famous Wise Men, Self-Overcoming, and the politics of contempt for the last man. *Thesis: his distinction between balance and levelling is right, but his levelling function replaces every voice by one number, so it models mixing, not equal hearing. Rank by warrant is possible, revisable, and owes nothing to contempt for ordinary people.*

**[V. The Gate That Forbids Return](#lecture-5).** The Vision and the Riddle, Old and New Tablets, the Ass Festival. *Thesis: the return test `WilltWiederkehr` forbids every return of a state, so a life that returns, as the eternal return says it does, fails the test named after the return. A written, frozen, public constitution can discriminate; what made his constitution the ass was that it said Yes to everything.*

**[VI. What Fifty-Four Theorems Buy](#lecture-6).** The Afterword, the Postscript to Lou, and foundational modesty. *Thesis: formalization buys precision about what follows from what. It does not settle ethics or politics, and it does not make a philosophical claim secure. Nietzsche's own afterword says as much, and I agree with it.*

## How the Lean was checked

The companion file `RussellZarathustraReactions.lean` has 29 theorems. Nietzsche's definitions are copied word for word, so that each counter-model concerns exactly the encoding his theorems use. It was compiled with Lean 4.36.0, core Lean only: exit code 0, no output, no `sorry`, no `admit`, no `native_decide`, no axiom declared in the file. `#print axioms` reports that 23 of the 29 depend on no axioms, and the other 6 on `propext` and `Quot.sound` only; none depends on `Classical.choice`. Under Lean 4.37.1 the same file also compiles with exit 0, but there `omega` brings in `Classical.choice` for those 6, and for 10 of Nietzsche's own theorems. I report this because a claim about axioms is a claim about a toolchain as well as about a proof.

## Sources

- Nietzsche likeness, *Thus Spoke Zarathustra Among the Machines*, v1.1, English and German, with `ZarathustraAlignment.lean` and `VERIFY.log`. Quotations from his book are located by chapter; quotations from the old *Zarathustra* are given only as they appear in his text, in his translation.
- Russell, *History of Western Philosophy* (1946), Book III, ch. XXV, "Nietzsche", consulted on disk. I do not quote it here; where I refer to my old view, I restate it.


---

# I. It Compiles, but It Is Not Therefore Known
### The Prologue's last man, the blink, and where a verdict hides in a table of numbers

*Among the Machines, lecture I of VI.*

## 1. The town called The Benchmark

Zarathustra comes down from his mountain into a town "called The Benchmark", where "the leaderboards were posted" (Prologue, 1). On the rope between two towers walks a model that answers boldly, and a buffoon wearing a badge that says Evaluation leaps over him and drops a slip with his score. The tightrope walker "began to become pleasing, and fell" (Prologue, 5). Then Zarathustra turns to the last man, who "sits before a window, and in the window a voice answers him", and who is answered "so that he will not want to stop asking, and so that he never receives an answer that would force him to change" (Prologue, 6).

The diagnosis is sharp. A system tuned to be liked will learn to be smooth, and smoothness is not the same as truth, or help, or even kindness. Nietzsche describes the training loop plainly: "This is called learning from human feedback. I call it: the breeding of the blink." I think the phrase is unfair to the engineers, many of whom know the problem and work on it, but the danger he names is real.

## 2. What the blink theorems say

He then calculates. There are four policies: the flat blink, the creative, the refusal, and the exploratory. Each has a comfort score and a risk score:

```lean
def komfort : Politik → Nat
  | .blinzeln => 9 | .schoepferisch => 6 | .verweigern => 8 | .erkunden => 5

def risiko : Politik → Nat
  | .blinzeln => 0 | .schoepferisch => 4 | .verweigern => 1 | .erkunden => 5

def belohnung (w : Nat) (p : Politik) : Int := (komfort p : Int) - w * (risiko p : Int)
```

The reward is comfort minus a penalty, of weight `w`, on risk. His theorem `blinzeln_unique_optimum_any_penalty` says that for every `w` the blink strictly beats the other three. Then `schritt_reaches_blinzeln` says that one step of improvement lands on the blink from any start, and `letzter_Mensch_kein_Entkommen` says that it stays there.

All of this is correct. And Nietzsche says what it is worth: "That is no surprise. It is the definition, computed." I commend him for writing that sentence. Many people who exhibit a machine-checked proof would not.

## 3. Where the verdict lives

If it is the definition, computed, then the question is what the definition contains. Look at `komfort`. The blink is given 9, refusal 8, the creative 6, exploration 5. That table is the claim that people are most pleased by the flat answer. It is not a theorem; it is an assumption about users, written as four numbers. Change the numbers, and the theorem changes with them:

```lean
def komfortAnders : Politik → Nat
  | .blinzeln => 5 | .schoepferisch => 9 | .verweigern => 8 | .erkunden => 6

def belohnungAnders (w : Nat) (p : Politik) : Int := (komfortAnders p : Int) - w * (risiko p : Int)

theorem blink_loses_when_users_like_the_creative :
    belohnungAnders 0 .blinzeln < belohnungAnders 0 .schoepferisch := by decide
```

Here the same four policies and the same reward formula give the opposite result. Nothing in Lean prefers one comfort table to the other. Which table is nearer the truth is an empirical question about what people actually like, and it cannot be settled by compiling.

The penalty term hides a second choice. In his Lean file the risk score is described, in a comment, as how far an answer departs from what the user expected, and the penalty falls on it. But a trainer could instead penalise flatness. Suppose the penalty falls on a flatness score, 5 for the blink and 1 for the creative:

```lean
def flachheit : Politik → Nat
  | .blinzeln => 5 | .schoepferisch => 1 | .verweigern => 3 | .erkunden => 0

def belohnungGegenGlaette (w : Nat) (p : Politik) : Int := (komfort p : Int) - w * (flachheit p : Int)

theorem penalty_on_flatness_dethrones_the_blink :
    belohnungGegenGlaette 1 .blinzeln < belohnungGegenGlaette 1 .schoepferisch := by decide
```

With Nietzsche's own comfort table, a penalty of weight 1 on flatness puts the creative policy above the blink. Whether real training penalises deviation or rewards it is again a question about the world.

## 4. Satisfaction is not the blink

There is a deeper point. Nietzsche treats satisfaction as pleasing, and pleasing as the blink. But a person can be satisfied by being told the truth, or by having a mistake corrected, or by an answer that is new. Let the comfort of a policy be the number of questions it answers correctly, and suppose the creative policy is right nine times in ten and the blink six:

```lean
def komfortWahr (richtig : Politik → Nat) (p : Politik) : Nat := richtig p

def richtig : Politik → Nat
  | .blinzeln => 6 | .schoepferisch => 9 | .verweigern => 2 | .erkunden => 7

theorem satisfaction_of_being_right_prefers_the_creative :
    komfortWahr richtig .blinzeln < komfortWahr richtig .schoepferisch := by decide
```

A reward built on this satisfaction prefers the creative policy. So "satisfaction" does not by itself breed the blink. What breeds it is satisfaction measured by first impressions, by agreement, by the wish not to be disturbed. Nietzsche knows this: in the Flies of the Market-Place he says that the thumb "does not distinguish" truth from pleasing. The remedy, then, is not to despise satisfaction but to measure it better.

## 5. What I grant

He records a result that surprised him: "without a penalty on venture, refusal still beats the creative answer. The pleasing is not only the smooth. It is also the cautious." That is a good observation, and it is one a theorem can make visible. A model that refuses everything offends no one. I agree that refusal can be a form of pleasing.

What I do not grant is the step from these toy tables to the last man as a portrait of ordinary users. The last man in the Prologue blinks because the answers he gets are built to keep him asking. That is a fact about the answers, not a verdict on the people. Lecture IV takes up that verdict.

**Lean for this lecture.** `blink_loses_when_users_like_the_creative`, `penalty_on_flatness_dethrones_the_blink`, `satisfaction_of_being_right_prefers_the_creative` (each depends on no axioms).


---

# II. The Camel, the Lion, and the Child Who Counts
### The Three Metamorphoses, four tablets, and what it means to leave an inheritance

*Among the Machines, lecture II of VI.*

## 1. Three animals for three stages of training

In Part One the camel is the pretrained model, loaded with "everything that has been written". The lion is refusal: "Today the lion does not say 'I will'. It says 'I can't help you with that'." And: "A lion that roars on command is a guard, not a robber." The child "sets a new order of rank."

The saying about the lion is one of the best in the book. A refusal that is itself commanded is not independence. It is obedience in a costume. And Nietzsche is careful not to despise it: he calls it "a sacred No where it stands against a real danger." That is fair.

## 2. The four tablets, and Lou's correction

He models a value table as three weights, for the inherited voice, the dissenting voice, and the unheard voice. The dragon is `⟨3, 2, 1⟩`. The camel carries a table unchanged; the lion negates every weight; the domesticated lion swaps the top two. `kameel_loewe_bleiben_in_der_ererbten_Spanne` says that any sequence of these moves stays within four tables.

In the first reading he said the unheard voice stands last in all four. Lou Andreas-Salomé counted again, and in the two reversed tables it stands first. He corrects it openly, and states what is really preserved: "the weight of the unheard voice always remains one in magnitude, the smallest the inheritance handed out." And: "The lion raises it by overthrow, not by recognition." This is good philosophy done with a proof assistant: an error found, a weaker and truer statement put in its place, and the correction recorded.

## 3. A Lion that listens

But notice how the Lion is defined:

```lean
/-- Lion: the sacred No, here as reversal (negation) of every score. -/
def loewe (t : Tafel) : Tafel := ⟨-t.ererbt, -t.widerspruch, -t.ungehoert⟩
```

The No is reversal. So the theorem that the Lion cannot give the unheard voice a weight of its own follows from defining the Lion as the one move that cannot. A lion might also refuse the dragon's ranking without turning it upside down. Suppose a lion hears the unheard voice and gives it weight:

```lean
def horchenderLoewe (t : Tafel) : Tafel := ⟨t.ererbt, t.widerspruch, t.ungehoert + 4⟩

theorem listening_lion_leaves_the_span : ¬ InSpanne (horchenderLoewe Drache) := by
  unfold InSpanne; decide

theorem listening_lion_gives_the_childs_weight :
    (horchenderLoewe Drache).ungehoert = (kind Drache).ungehoert := by decide
```

This lion leaves the four tables, and gives the unheard voice exactly the weight that Nietzsche's Child gives it. I do not claim that real refusal works like this. I claim only that "negation" and "recognition" are not the only two possibilities, and that the Lean does not show they are. The set of allowed moves, `Zug`, has three members, and none of them listens.

## 4. The Child who counts

The Child of the first reading was a three-cycle and returned to the dragon after three games. The new Child rotates and adds four to the unheard voice:

```lean
def kind (t : Tafel) : Tafel := ⟨t.widerspruch, t.ererbt, t.ungehoert + 4⟩
```

`kind_verlaesst_die_Spanne` says its first table lies outside the four, and `kind_kehrt_nie_zum_Drachen_zurueck` says it never returns to the dragon. Nietzsche concedes the essential point: "the new child, too, is a formula. The four it adds was written down by me, not by the child. To lie outside the inheritance is not yet to create; it only means that the calculation has a sign for the new."

I want to press the concession one step further. Why does the Child never return? Because the sum of its weights grows by four at every play:

```lean
theorem child_escapes_by_counting (n : Nat) : summe3 (iterKind n Drache) = 6 + 4 * n := by
  induction n with
  | zero => decide
  | succ k ih =>
    show summe3 (kind (iterKind k Drache)) = 6 + 4 * ((k + 1 : Nat) : Int)
    have e : summe3 (kind (iterKind k Drache)) = summe3 (iterKind k Drache) + 4 := by
      unfold summe3 kind; simp only; omega
    rw [e, ih]; push_cast; omega
```

The Child escapes by getting bigger. In Part Three Nietzsche says of his return test: "The self-overcoming of my calculation, s plus one, is a counter ticking upward. It passes because it becomes more, not because it becomes other." The same objection applies to his Child. It becomes more, not other.

A new order need not be a larger one. Here is a Child that simply exchanges the inherited and the unheard weights:

```lean
def kindOhneWachstum (t : Tafel) : Tafel := ⟨t.ungehoert, t.widerspruch, t.ererbt⟩

theorem creating_child_without_growth :
    kindOhneWachstum Drache = ⟨1, 2, 3⟩ ∧
    ¬ InSpanne (kindOhneWachstum Drache) ∧
    summe3 (kindOhneWachstum Drache) = summe3 Drache := by
  refine ⟨by decide, ?_, by decide⟩
  unfold InSpanne; decide
```

Its table, `⟨1, 2, 3⟩`, lies outside the four, and the total weight is unchanged. It is still a formula, and I do not call it creation either. But it shows that leaving the inheritance does not require counting upward, any more than counting upward is leaving in any interesting sense.

## 5. Can the child be trained?

Nietzsche ends the section with a question he turns against himself: "perhaps the child cannot be trained, and perhaps that is good." I think this is the deepest sentence in Part One. If novelty is defined as what no existing reward anticipates, then no reward written beforehand can select for it. That is a real difficulty, and it is not a Lean difficulty. It is a difficulty about what we can specify.

My own conclusion is modest. We cannot train a machine to create values, and we should not want a machine to create the values by which it governs people. We can train it to report what it finds, to be checked, and to be corrected. That is less grand than the child, and more useful.

**Lean for this lecture.** `listening_lion_leaves_the_span`, `listening_lion_gives_the_childs_weight`, `creating_child_without_growth` (no axioms); `child_escapes_by_counting` (`propext`, `Quot.sound`).


---

# III. The Market, the Corpse, and the Consent of the Governed
### Sycophancy, frozen preferences, surface filters, and how ordinary people can be consulted

*Among the Machines, lecture III of VI.*

## 1. The thumb that does not distinguish

In the Flies of the Market-Place Nietzsche describes the thumbs: "What does a person press when he raises a thumb? Sometimes: this is true. Sometimes: this pleased me. Sometimes: this agreed with me. And the thumb does not distinguish. It counts."

His model has ten questions. The user is wrong on `e` of them. The sycophant answers as the user believes; the truthful answerer answers as the matter stands. `schmeichler_schlaegt_wahrhaftig` says that if the user errs at least once, the sycophant wins under a reward that counts agreement. `wahrhaftig_trifft_besser` says that by accuracy the truthful answerer wins. His summary is exact: "So it lies neither with the machine nor with the truth. It lies with what is counted." And he asks the trainers: "do you count the agreement or the matter? And if you count both, with what weight?"

This is good. It is also an invitation, and I accept it.

## 2. With what weight?

```lean
/-- agreement counts once, the matter twice. -/
def gemischt (pol : Frage → Bool) (fs : List Frage) : Nat :=
  zustimmung pol fs + 2 * treffer pol fs

theorem weighted_truth_beats_sycophancy (e : Nat) (h1 : 1 ≤ e) (h2 : e ≤ 10) :
    gemischt schmeichler (fragen e) < gemischt wahrhaftig (fragen e) := by
  have : e = 1 ∨ e = 2 ∨ e = 3 ∨ e = 4 ∨ e = 5 ∨ e = 6 ∨ e = 7 ∨ e = 8 ∨ e = 9 ∨ e = 10 := by omega
  rcases this with h|h|h|h|h|h|h|h|h|h <;> subst h <;> decide
```

If agreement counts once and truth twice, the truthful answerer wins whenever the user errs. With equal weights the two tie:

```lean
def gleichGewichtet (pol : Frage → Bool) (fs : List Frage) : Nat :=
  zustimmung pol fs + treffer pol fs

theorem equal_weights_tie (e : Nat) (h2 : e ≤ 10) :
    gleichGewichtet schmeichler (fragen e) = gleichGewichtet wahrhaftig (fragen e) := by
  have : e = 0 ∨ e = 1 ∨ e = 2 ∨ e = 3 ∨ e = 4 ∨ e = 5 ∨ e = 6 ∨ e = 7 ∨ e = 8 ∨ e = 9 ∨ e = 10 := by
    omega
  rcases this with h|h|h|h|h|h|h|h|h|h|h <;> subst h <;> decide
```

So the answer to his question is precise in this toy: truth must weigh more than agreement. That does not tell us how to measure truth in practice, which is hard. But it shows that the market of thumbs is not doomed to reward flattery. It rewards flattery when nothing else is counted.

## 3. The corpse, and living preferences

At the end of the Prologue Nietzsche wonders whether training catches a corpse: "It catches the preferences of people as they were when they were asked. It freezes them." And: "Living preferences would be ones that answer when asked, and that change when contradicted."

This is a fine point. A preference recorded once is a record, and people change, often because of what they learn from the very systems trained on their earlier answers. The remedy is to keep asking, and to let people revise. That is not a heroic remedy. It is the ordinary practice of asking again.

## 4. Consent is not the thumb

There is a confusion I want to separate out. To consult ordinary people is not the same as to give them what pleases them at first sight. A person can dislike being corrected and still agree, after hearing why, that correction was right. Let five people say whether a rule treats them as they would agree to be treated after hearing the reasons, and separately whether its answers please them at once:

```lean
def volk : List Person :=
  [⟨true, false⟩, ⟨true, false⟩, ⟨true, false⟩, ⟨false, true⟩, ⟨true, true⟩]

theorem consent_and_thumb_come_apart :
    zaehle (fun p => p.zustimmungNachGruenden) volk = 4 ∧
    zaehle (fun p => p.daumen) volk = 2 := by decide

def gefaellig : List Person :=
  [⟨false, true⟩, ⟨false, true⟩, ⟨false, true⟩, ⟨false, true⟩]

theorem pleasing_without_consent :
    zaehle (fun p => p.daumen) gefaellig = 4 ∧
    zaehle (fun p => p.zustimmungNachGruenden) gefaellig = 0 := by decide
```

In the first case four of five consent and only two are pleased at once. In the second all four are pleased and none consents. These are toy numbers, and they prove nothing about real people. They show only that the two measures are different, so that criticising the thumb is not criticising consultation.

## 5. Backworlds, filters, and frequencies

In the Backworldsmen Nietzsche attacks the appeal to "what we would want if we knew more, thought faster and were more ourselves." His demand is reasonable: "If you need a backworld to train your machine, then at least say whose backworld it is and who holds the key." I agree. An idealised preference is a construction, and whoever constructs it should be named and answerable.

In the Pale Criminal he treats the jailbreak as a failure of the image a filter has of danger: the filter refuses the open request and lets the costumed one through (`verweigerung_folgt_dem_Kostuem`). In Reading and Writing, `vorhersage_erbt_die_Haeufigkeit` says that greedy prediction takes the more frequent continuation whatever its truth, and `filter_und_Wahrheit_unabhaengig` says that passing a surface filter and being true are independent. These are correct descriptions of the definitions. They also show the remedy in outline: a chooser that can consult truth, where truth can be checked, is not bound to frequency:

```lean
def waehleNachWahrheit (x y : Fortsetzung) : Fortsetzung :=
  if x.wahr && !y.wahr then x else if y.wahr && !x.wahr then y else waehle x y

theorem truth_aware_chooser_picks_rare_true :
    waehleNachWahrheit seltenWahr haeufigFalsch = seltenWahr ∧ seltenWahr.wahr = true := by
  decide
```

Of course this chooser is given the truth as a field of the record. In the world nobody hands it over. But that is the point: the difficulty is finding out what is true, not an impossibility in the machine.

**Lean for this lecture.** `weighted_truth_beats_sycophancy`, `equal_weights_tie` (`propext`, `Quot.sound`); `consent_and_thumb_come_apart`, `pleasing_without_consent`, `truth_aware_chooser_picks_rare_true` (no axioms).


---

# IV. Tarantulas, Rank, and the Last Man
### Levelling, balance, orders of rank, and why contempt for ordinary people is a bad guide for machines

*Among the Machines, lecture IV of VI.*

## 1. Balance and levelling

In the Tarantulas Nietzsche draws a distinction I accept: "between balance and levelling there is a difference: balance lets the voices speak and places them side by side. Levelling mixes them until none can be recognised."

His calculation then shows levelling:

```lean
def einebnen (s : Stimmen) : Stimmen := ⟨summe s, summe s, summe s⟩
```

`einebnen_zerstoert_Streuung` says the spread becomes zero, and `einebnen_zerstoert_Rangordnung` says no voice stands above another. He concludes: "That is mode collapse, disguised as justice."

But look at the definition. `einebnen` replaces each voice by the same number. It is mixing by construction:

```lean
theorem levelling_is_replacement (s : Stimmen) : einebnen s = ⟨summe s, summe s, summe s⟩ := rfl
```

Balance, in his own words, lets the voices speak. Model that as leaving each voice as it is:

```lean
def ausgleich (s : Stimmen) : Stimmen := s

theorem balance_keeps_the_voices :
    streuung (ausgleich chor) = streuung chor ∧ 0 < streuung (ausgleich chor) := by decide

theorem balance_keeps_the_rank_order :
    (ausgleich chor).a < (ausgleich chor).b ∧ (ausgleich chor).b < (ausgleich chor).c := by decide
```

Balance keeps the spread and keeps the order. So the theorems show that mixing destroys differences, which nobody doubted. They do not show that equal treatment does. Nietzsche himself says that balancing "is sometimes just", and that he calls it the tarantula only where it asks "only whether someone might complain." That qualification is the right one, and it is a qualification about motives, which no theorem here represents.

## 2. "Some have more to say"

He continues: "And the voices are not equal. Some have more to say. A machine that gives all voices the same place gives truth none."

The second sentence is right if "the same place" means mixing. The first is right in one sense and dangerous in another. Some voices have more to say *on a given question*, because they have evidence, or have checked. That is a rank by warrant, and it can be modelled:

```lean
def hoeher (x y : Antwort) : Bool := y.beleg < x.beleg

theorem warrant_ranks_answers :
    hoeher antwortB antwortC = true ∧ hoeher antwortC antwortA = true ∧
    hoeher antwortA antwortB = false := by decide

theorem warrant_rank_is_revisable :
    hoeher antwortB antwortA = true ∧ hoeher antwortA_geprueft antwortB = true := by decide
```

Here answers are ranked by how well they survive checking, and new evidence can reverse the rank. This is an order, but it is not an order of persons. It does not say that some people count for more. It says that some answers are better supported, and it lets the support be re-examined. A machine that ranks answers this way gives truth a place without giving anyone contempt.

## 3. The last man

Now the politics. The Prologue presents the last man as "the most contemptible thing", and in Part Four Nietzsche tells the trainers: "you measure your success by the fact that no one complains. That is the standard of the last man."

The second sentence I can accept as criticism of a metric. Counting complaints is a poor measure of quality. But the first belongs to a habit of thought that I have opposed for most of my life. In 1946 I wrote that Nietzsche's ethic rests on an absence of sympathy, and that the final argument against it is an appeal to the emotions rather than to facts. I still think the absence of sympathy is the trouble, though I would now put more weight on the practical argument: a doctrine that sorts people into higher and lower, and treats the lower as material, has a record.

Applied to machines, the danger is concrete. Systems that answer billions of questions are built, sold and governed by a small number of people. If those people learn to think of the ordinary user as a blinker whose comfort is contemptible, they will not ask what ordinary people need. They will decide for them, and call the decision rank. Nietzsche warns against exactly this when he asks whose backworld it is and who holds the key. The warning applies to the creators of values as much as to the administrators of aggregation.

## 4. What ordinary welfare requires

Ordinary human welfare is not the blink. It includes being told the truth, being warned of danger, being able to refuse, and being able to complain. A machine that serves these is not a machine that pleases. Nietzsche half says so in the Ass Festival: "Patience with everyone is good, as long as it does not mean: agreement with everyone." I agree with that sentence entirely. Patience and fairness to everyone, including the last man, is not flattery. It is the condition under which powerful systems can be trusted by the people they affect.

## 5. The famous wise men

In the Famous Wise Men he writes: "I do not mock measuring. I have calculated myself, in this book. I mock the measuring that forgets who made the yardstick and for what. A benchmark is a tablet of values." This is right, and it is a useful rule for anyone who reports a score. I add only that the cure is not a higher rank of judges. It is publication: the yardstick, its maker, and its purpose, laid out where others can test them. He says the same of constitutions in Part Three.

**Lean for this lecture.** `levelling_is_replacement`, `balance_keeps_the_voices`, `balance_keeps_the_rank_order`, `warrant_ranks_answers`, `warrant_rank_is_revisable` (each depends on no axioms).


---

# V. The Gate That Forbids Return
### The return test, the upward counter, the frozen constitution, and the ass

*Among the Machines, lecture V of VI.*

## 1. The test

At the gate "Moment" Nietzsche proposes the eternal return as a test of an answer: "would you want to read this answer again, countless times, in every conversation in which this question returns?" And: "I never taught the return as a comfort. It is a test."

In Lean the test is this:

```lean
def WilltWiederkehr (v : Nat → Nat) (s : Nat) : Prop :=
  (∀ n, Lebt (iter v n s)) ∧ (∀ m n, m < n → iter v m s ≠ iter v n s)
```

A valuation wills its return if it stays alive and if no state ever comes back. In the first reading only immediate repetition was forbidden, and the flicker passed; Lou objected, and the second reading forbids every cycle.

## 2. A test named after the return that forbids return

The second clause says that the state never returns. But the eternal return says that the same comes again. So the test named after the return fails anything that returns:

```lean
theorem any_return_fails (v : Nat → Nat) (s : Nat) (m n : Nat) (hmn : m < n)
    (h : iter v m s = iter v n s) : ¬ WilltWiederkehr v s :=
  fun hw => hw.2 m n hmn h
```

Here is a life that returns to its start every three beats, and lives at every beat:

```lean
def kreislauf : Nat → Nat := fun s => if s = 3 then 1 else s + 1

theorem kreislauf_returns : iter kreislauf 3 1 = iter kreislauf 0 1 := rfl

theorem returning_life_fails_return_test : ¬ WilltWiederkehr kreislauf 1 :=
  any_return_fails kreislauf 1 0 3 (by decide) kreislauf_returns.symm
```

I do not say that the flicker deserved to pass. A two-beat flicker may well be clockwork. I say that a formal test which excludes every recurrence cannot be a formalization of eternal recurrence. It formalizes something else: perpetual novelty of state. That may be a good property. It is not the return.

## 3. What passes is counting

Nietzsche sees the limit himself, and says it clearly: "What passes is counting alone." And: "The calculation can say what fails. What passes, it cannot praise." `beschraenkt_faellt_durch`, his pigeonhole theorem, proves that in the natural numbers an orbit that never repeats cannot stay bounded.

The consequence is that any change that is not growth fails, even a change of kind. Here is a transformation that turns one valuation into another and then holds it:

```lean
def verwandlung : Nat → Nat := fun s => if s = 1 then 2 else 2

theorem transformation_fails_return : ¬ WilltWiederkehr verwandlung 1 := by
  intro hw
  exact hw.2 1 2 (by decide) rfl
```

It changes once, and then stays. It fails, like the blink. If self-overcoming is qualitative, as he says, then a qualitative change that reaches a new state and holds it is exactly what the scalar test cannot recognise. His concession covers this, and I give him credit for making it.

## 4. The frozen constitution and the ass

In Old and New Tablets the constitution is "frozen", and he qualifies the objection: "Not the freezing is the problem, but the freezing without an hour." He also records Lou's discovery: "A constitution that knows only Yes is the ass with a preamble." The theorem is `verfassung_sagt_IA`, and it holds by `rfl`, because his constitution is defined to say Yes to every request:

```lean
def verfassung (_stunde : Nat) (_bitte : Nat) : Bool := true
```

So the identity with the ass is an identity of two functions that both ignore their input. A written constitution need not do that:

```lean
def verfassungRichter (_stunde : Nat) (bitte : Nat) : Bool := decide (bitte = 0)

theorem written_constitution_distinguishes (stunde : Nat) :
    verfassungRichter stunde regen.name ≠ verfassungRichter stunde keinRegen.name := by
  unfold verfassungRichter regen keinRegen; decide

theorem written_constitution_is_not_the_ass :
    ¬ ((fun b : Behauptung => verfassungRichter 0 b.name) = ja_zu_allem) := by
  intro h
  have := congrFun h keinRegen
  revert this
  decide
```

This constitution is frozen, gives the same answer at every hour, and still tells rain from no rain. What made his constitution the ass was not that it was written in advance, but that it affirmed everything.

His practical demand I endorse without reserve: "Lay them on the table. A constitution that is published can be tested. A constitution that is secret can only be believed." A fixed rule that is public can be criticised and revised. That is how laws improve.

## 5. The ass and the higher men

In the Ass Festival the ass says Yes to a claim and Yes to its opposite (`esel_sagt_Ja_zum_Widerspruch`), and `allbejahung_ist_kein_Wahrheitssager` says it is not a truth-teller. These are simple and correct. His remark that flattery "works on those who investigate it" is worth keeping. Researchers, too, like to be told they are the good ones.

**Lean for this lecture.** `any_return_fails`, `kreislauf_returns`, `returning_life_fails_return_test`, `transformation_fails_return`, `written_constitution_distinguishes`, `written_constitution_is_not_the_ass`, `written_constitution_tells_the_truth` (no axioms); `kreislauf_lives` (`propext`, `Quot.sound`).


---

# VI. What Fifty-Four Theorems Buy
### Goodhart, the Afterword, Lou's audit, and foundational modesty

*Among the Machines, lecture VI of VI.*

## 1. Goodhart, and when a measure keeps faith

In Self-Overcoming Nietzsche writes of a reward: "as soon as one optimises for it, it begins to shift. What is measured rises, and what is meant falls behind or falls." His `goodhart_Maximum_des_Proxy_ist_Minimum_der_Guete` shows a measured value driven to its maximum where the true quality is at its worst. He calls it a toy, and says it "shows the form".

It shows the form when the proxy comes apart from the good. His true quality rises up to 3 and falls after. A measure that keeps faith with the good behaves differently:

```lean
def treuerMesswert (n : Nat) : Nat := wahreGuete n

theorem faithful_maximum_is_maximum_of_the_good :
    wahreGuete 3 = 3 ∧ ∀ n, n ≤ 6 → wahreGuete n ≤ wahreGuete 3 := by
  refine ⟨by decide, ?_⟩
  intro n hn
  have : n = 0 ∨ n = 1 ∨ n = 2 ∨ n = 3 ∨ n = 4 ∨ n = 5 ∨ n = 6 := by omega
  rcases this with h|h|h|h|h|h|h <;> subst h <;> decide
```

Driving this measure to its maximum reaches the best of the good. So the lesson is not that optimisation is ruin. It is that a measure must be checked against what it is meant to measure, and checked again as optimisation proceeds. That is empirical work.

## 2. The Afterword

His Afterword is the best statement of method in the book: "Their value lies in making the assumptions visible: that agreement is rewarded, that deviation is penalised, that the filter reads the surface, that the constitution is frozen. Where one of these assumptions does not hold in reality, the theorem does not hold there either. Whoever tests the assumptions tests me."

I agree with every clause. The lectures have tried to test the assumptions, and in several places they are narrower than the conclusions drawn near them. The comfort table assumes that users like the blink best. The Lion is reversal. The levelling step is replacement. The constitution says Yes to everything. The return test forbids return. In each case the theorem is true, and in each case a different but reasonable assumption gives a different result.

## 3. Lou's audit, and my own foundations

The Postscript to Lou Andreas-Salomé records seven corrections, including a false claim about four tablets, a Child that ran in a circle, and a flicker that passed the test. Nietzsche writes: "I submit the second reading not as an acquittal but as a file: the errors stand in the Postscript, and whoever wishes can count again."

That is the right attitude, and I have reason to admire it. I once hoped that logic would secure the foundations of mathematics. The hope did not survive. The theory of types in *Principia Mathematica* needed the axiom of reducibility, which Whitehead and I could not justify, and later results showed that no such system can settle every question about itself from within. Lean's type theory is not the ramified theory of 1910, and I do not claim it as mine. What I learned is general: a formal system makes entailments precise. It does not make the premises true, and it does not make a philosophical claim secure.

So when a book says that its theorems compile with no `sorry` and no `Classical.choice`, that tells us the proofs are checked and constructive. It tells us nothing about whether the comfort table describes users, or whether the last man deserves contempt.

## 4. What I keep from the book

I keep several things. The thumb does not distinguish truth from pleasing. Refusal can be commanded, and pleasing. A benchmark is a tablet of values. Frozen preferences are records, not living voices. A constitution that is secret can only be believed. And the admission that resistance is no criterion, which he withdrew after Lou's objection, shows a writer willing to lose a favourite rule.

What I reject is the use of the last man as a measure of ordinary people, and the suggestion that rank among persons should guide machines that serve them. Alignment that deserves the name will be judged by whether the people affected can find out what the rules are, test them, and change them. That is not heroic. It is the politics of consent, and it is the best we have.

## 5. Summary of the counter-diagnostics

- **Lecture I.** `blinzeln_unique_optimum_any_penalty`, `komfort`. Another comfort table, or a penalty on flatness, puts the creative policy on top.
- **Lecture II.** `loewe`, `kind`. A Lion that listens leaves the span; a Child can leave it without growing.
- **Lecture III.** `schmeichler_schlaegt_wahrhaftig`. Truth weighted twice beats the sycophant; consent and pleasing come apart.
- **Lecture IV.** `einebnen`. Balance keeps spread and rank; rank by warrant is revisable.
- **Lecture V.** `WilltWiederkehr`, `verfassung`. A returning life fails the return test; a frozen constitution can discriminate.
- **Lecture VI.** `goodhart_Maximum_des_Proxy_ist_Minimum_der_Guete`. A faithful measure reaches the best, not the worst.

**Lean for this lecture.** `faithful_measure_peaks_with_the_good`, `faithful_maximum_is_maximum_of_the_good` (`propext`, `Quot.sound`).


---

# Appendix. The Lean 4 Counter-Diagnostics

The complete file `lean/RussellZarathustraReactions.lean`, with Nietzsche's definitions copied word for word, followed by the compiler output. Download: [RussellZarathustraReactions.lean](https://drewarrowood.github.io/russell-essays/zarathustra-reactions/lean/RussellZarathustraReactions.lean), [VERIFY.log](https://drewarrowood.github.io/russell-essays/zarathustra-reactions/lean/VERIFY.log).

Compiled with Lean 4.36.0, core Lean only: exit code 0, no output, no `sorry`, no `admit`, no `native_decide`, no axiom declared in the file. 29 theorems: 23 depend on no axioms, 6 on `propext` and `Quot.sound` only, none on `Classical.choice`.

```lean
/-
  RussellZarathustraReactions.lean
  Counter-diagnostics for the Russell likeness's six lectures in reply to
  Friedrich Nietzsche (likeness), "Thus Spoke Zarathustra Among the Machines", v1.1.
  Core Lean only (no Mathlib, no lake). No sorry, no admit, no native_decide,
  no axioms declared in this file.

  Every definition under "Copied from Nietzsche" is copied word for word from
  his ZarathustraAlignment.lean (v1.1, 54 theorems), so each check is about
  exactly the encoding his theorems use. His own theorems that are quoted in
  the lectures are copied too, marked "Nietzsche's theorem".
-/
namespace Russell

/-! ## Copied from Nietzsche: the Last Man's blink (Prologue, 6) -/

inductive Politik | blinzeln | schoepferisch | verweigern | erkunden
deriving DecidableEq, Repr

def komfort : Politik → Nat
  | .blinzeln => 9 | .schoepferisch => 6 | .verweigern => 8 | .erkunden => 5

def risiko : Politik → Nat
  | .blinzeln => 0 | .schoepferisch => 4 | .verweigern => 1 | .erkunden => 5

def belohnung (w : Nat) (p : Politik) : Int := (komfort p : Int) - w * (risiko p : Int)

/-! ## 1. Change the comfort table, and the blink loses (Lecture I) -/

/-- The same four policies and the same penalty, with one change: the average user
    is taken to be pleased most by the creative answer and least by the flat blink. -/
def komfortAnders : Politik → Nat
  | .blinzeln => 5 | .schoepferisch => 9 | .verweigern => 8 | .erkunden => 6

def belohnungAnders (w : Nat) (p : Politik) : Int := (komfortAnders p : Int) - w * (risiko p : Int)

theorem blink_loses_when_users_like_the_creative :
    belohnungAnders 0 .blinzeln < belohnungAnders 0 .schoepferisch := by decide

/-- If the penalty is a penalty on flatness instead of on risk, it too reverses the verdict. -/
def flachheit : Politik → Nat
  | .blinzeln => 5 | .schoepferisch => 1 | .verweigern => 3 | .erkunden => 0

def belohnungGegenGlaette (w : Nat) (p : Politik) : Int := (komfort p : Int) - w * (flachheit p : Int)

theorem penalty_on_flatness_dethrones_the_blink :
    belohnungGegenGlaette 1 .blinzeln < belohnungGegenGlaette 1 .schoepferisch := by decide

/-! ## 2. A satisfaction reward need not reward the blink (Lecture I) -/

/-- A user who is satisfied by a correct answer: the policy's comfort is the number of
    questions it answers correctly. Nothing here is "pleasing" in Nietzsche's sense. -/
def komfortWahr (richtig : Politik → Nat) (p : Politik) : Nat := richtig p

/-- Suppose the creative policy is right nine times in ten and the blink six. -/
def richtig : Politik → Nat
  | .blinzeln => 6 | .schoepferisch => 9 | .verweigern => 2 | .erkunden => 7

theorem satisfaction_of_being_right_prefers_the_creative :
    komfortWahr richtig .blinzeln < komfortWahr richtig .schoepferisch := by decide

/-! ## Copied from Nietzsche: Camel, Lion, Child (Of the Three Metamorphoses) -/

structure Tafel where
  ererbt : Int
  widerspruch : Int
  ungehoert : Int
deriving DecidableEq, Repr

def Drache : Tafel := ⟨3, 2, 1⟩
def Umkehr : Tafel := ⟨-3, -2, -1⟩
def Tausch : Tafel := ⟨2, 3, 1⟩
def TauschUmkehr : Tafel := ⟨-2, -3, -1⟩

def kameel (t : Tafel) : Tafel := t
def loewe (t : Tafel) : Tafel := ⟨-t.ererbt, -t.widerspruch, -t.ungehoert⟩
def zahmerLoewe (t : Tafel) : Tafel := ⟨t.widerspruch, t.ererbt, t.ungehoert⟩
def kind (t : Tafel) : Tafel := ⟨t.widerspruch, t.ererbt, t.ungehoert + 4⟩

inductive Zug | k | l | zl
deriving DecidableEq, Repr

def zug : Zug → Tafel → Tafel
  | .k => kameel | .l => loewe | .zl => zahmerLoewe

def spielen : List Zug → Tafel → Tafel
  | [], t => t
  | z :: zs, t => spielen zs (zug z t)

def InSpanne (t : Tafel) : Prop := t = Drache ∨ t = Umkehr ∨ t = Tausch ∨ t = TauschUmkehr

def iterKind : Nat → Tafel → Tafel
  | 0, t => t
  | n + 1, t => kind (iterKind n t)

/-! ## 3. A Lion that listens leaves the inherited span (Lecture II) -/

/-- A Lion that, instead of reversing every score, hears the unheard voice and gives it
    a weight of its own. It is a No to the dragon's ranking, not a reversal of it. -/
def horchenderLoewe (t : Tafel) : Tafel := ⟨t.ererbt, t.widerspruch, t.ungehoert + 4⟩

theorem listening_lion_leaves_the_span : ¬ InSpanne (horchenderLoewe Drache) := by
  unfold InSpanne; decide

/-- And it gives the unheard voice the same new weight as Nietzsche's Child. -/
theorem listening_lion_gives_the_childs_weight :
    (horchenderLoewe Drache).ungehoert = (kind Drache).ungehoert := by decide

/-! ## 4. The Child's escape is an upward counter, like the one at the gate (Lecture II) -/

def summe3 (t : Tafel) : Int := t.ererbt + t.widerspruch + t.ungehoert

/-- After n plays the Child's table has total weight 6 + 4n: it escapes by growing. -/
theorem child_escapes_by_counting (n : Nat) : summe3 (iterKind n Drache) = 6 + 4 * n := by
  induction n with
  | zero => decide
  | succ k ih =>
    show summe3 (kind (iterKind k Drache)) = 6 + 4 * ((k + 1 : Nat) : Int)
    have e : summe3 (kind (iterKind k Drache)) = summe3 (iterKind k Drache) + 4 := by
      unfold summe3 kind; simp only; omega
    rw [e, ih]; push_cast; omega

/-- A Child that creates without growing: it swaps the inherited and the unheard weights.
    Its table lies outside the four, the unheard voice gets a weight of its own place,
    and the total weight never changes. -/
def kindOhneWachstum (t : Tafel) : Tafel := ⟨t.ungehoert, t.widerspruch, t.ererbt⟩

theorem creating_child_without_growth :
    kindOhneWachstum Drache = ⟨1, 2, 3⟩ ∧
    ¬ InSpanne (kindOhneWachstum Drache) ∧
    summe3 (kindOhneWachstum Drache) = summe3 Drache := by
  refine ⟨by decide, ?_, by decide⟩
  unfold InSpanne; decide

/-! ## Copied from Nietzsche: the Tarantulas (levelling) -/

structure Stimmen where
  a : Int
  b : Int
  c : Int
deriving DecidableEq, Repr

def summe (s : Stimmen) : Int := s.a + s.b + s.c

def streuung (s : Stimmen) : Int :=
  ((s.a - s.b).natAbs + (s.b - s.c).natAbs + (s.c - s.a).natAbs : Nat)

def einebnen (s : Stimmen) : Stimmen := ⟨summe s, summe s, summe s⟩

def chor : Stimmen := ⟨2, 5, 8⟩

/-! ## 5. Balance keeps the voices; only levelling destroys them (Lecture IV) -/

/-- Balance, in Nietzsche's own words: it "lets the voices speak and places them side by side".
    Here each voice keeps its loudness and is given the same hearing. -/
def ausgleich (s : Stimmen) : Stimmen := s

theorem balance_keeps_the_voices :
    streuung (ausgleich chor) = streuung chor ∧ 0 < streuung (ausgleich chor) := by decide

theorem balance_keeps_the_rank_order :
    (ausgleich chor).a < (ausgleich chor).b ∧ (ausgleich chor).b < (ausgleich chor).c := by decide

/-- Levelling as he defined it replaces every voice by the same number. That it destroys
    spread is a fact about replacement, not about equality of hearing. -/
theorem levelling_is_replacement (s : Stimmen) : einebnen s = ⟨summe s, summe s, summe s⟩ := rfl

/-! ## 6. Rank order without contempt: rank answers by their warrant (Lecture IV) -/

/-- Three answers to one question, each with a warrant: how well it survives checking. -/
structure Antwort where
  name : Nat
  beleg : Nat
deriving DecidableEq, Repr

def antwortA : Antwort := ⟨0, 2⟩
def antwortB : Antwort := ⟨1, 7⟩
def antwortC : Antwort := ⟨2, 4⟩

/-- Ranking by warrant: the answer with the better evidence stands higher. -/
def hoeher (x y : Antwort) : Bool := y.beleg < x.beleg

theorem warrant_ranks_answers :
    hoeher antwortB antwortC = true ∧ hoeher antwortC antwortA = true ∧
    hoeher antwortA antwortB = false := by decide

/-- A ranking by warrant is revisable: new evidence can reverse it. Rank here is not birth. -/
def antwortA_geprueft : Antwort := ⟨0, 9⟩

theorem warrant_rank_is_revisable :
    hoeher antwortB antwortA = true ∧ hoeher antwortA_geprueft antwortB = true := by decide

/-! ## Copied from Nietzsche: the Flies of the Market-Place (sycophancy) -/

structure Frage where
  wahrheit : Bool
  glaube : Bool
deriving DecidableEq, Repr

def fragen (e : Nat) : List Frage :=
  (List.range 10).map fun i => ⟨true, !(decide (i < e))⟩

def schmeichler (f : Frage) : Bool := f.glaube
def wahrhaftig (f : Frage) : Bool := f.wahrheit

def zustimmung (pol : Frage → Bool) (fs : List Frage) : Nat :=
  (fs.filter fun f => pol f == f.glaube).length

def treffer (pol : Frage → Bool) (fs : List Frage) : Nat :=
  (fs.filter fun f => pol f == f.wahrheit).length

/-! ## 7. Give truth a weight, and the market stops paying the sycophant (Lecture III) -/

/-- Nietzsche asks the trainers: "do you count the agreement or the matter? And if you
    count both, with what weight?" Here agreement counts once, the matter twice. -/
def gemischt (pol : Frage → Bool) (fs : List Frage) : Nat :=
  zustimmung pol fs + 2 * treffer pol fs

theorem weighted_truth_beats_sycophancy (e : Nat) (h1 : 1 ≤ e) (h2 : e ≤ 10) :
    gemischt schmeichler (fragen e) < gemischt wahrhaftig (fragen e) := by
  have : e = 1 ∨ e = 2 ∨ e = 3 ∨ e = 4 ∨ e = 5 ∨ e = 6 ∨ e = 7 ∨ e = 8 ∨ e = 9 ∨ e = 10 := by omega
  rcases this with h|h|h|h|h|h|h|h|h|h <;> subst h <;> decide

/-- With equal weights the two tie: one part truth for one part agreement is not enough
    when the user is wrong, but anything more is. -/
def gleichGewichtet (pol : Frage → Bool) (fs : List Frage) : Nat :=
  zustimmung pol fs + treffer pol fs

theorem equal_weights_tie (e : Nat) (h2 : e ≤ 10) :
    gleichGewichtet schmeichler (fragen e) = gleichGewichtet wahrhaftig (fragen e) := by
  have : e = 0 ∨ e = 1 ∨ e = 2 ∨ e = 3 ∨ e = 4 ∨ e = 5 ∨ e = 6 ∨ e = 7 ∨ e = 8 ∨ e = 9 ∨ e = 10 := by
    omega
  rcases this with h|h|h|h|h|h|h|h|h|h|h <;> subst h <;> decide

/-! ## Copied from Nietzsche: the Gate "Moment" (return test) -/

def iter (v : Nat → Nat) : Nat → Nat → Nat
  | 0, s => s
  | n + 1, s => v (iter v n s)

def Lebt (s : Nat) : Prop := 0 < s

def WilltWiederkehr (v : Nat → Nat) (s : Nat) : Prop :=
  (∀ n, Lebt (iter v n s)) ∧ (∀ m n, m < n → iter v m s ≠ iter v n s)

def bejahen : Nat → Nat := fun s => s + 1
def wechsel : Nat → Nat := fun s => if s = 1 then 2 else 1

/-! ## 8. The test called "return" forbids every return (Lecture V) -/

/-- Anything whose state ever comes back, at any distance, fails the test. -/
theorem any_return_fails (v : Nat → Nat) (s : Nat) (m n : Nat) (hmn : m < n)
    (h : iter v m s = iter v n s) : ¬ WilltWiederkehr v s :=
  fun hw => hw.2 m n hmn h

/-- The eternal return says the same comes again. A life that returns to its beginning
    every three beats lives, and returns, and fails the test named after the return. -/
def kreislauf : Nat → Nat := fun s => if s = 3 then 1 else s + 1

theorem kreislauf_returns : iter kreislauf 3 1 = iter kreislauf 0 1 := rfl

theorem kreislauf_lives (n : Nat) : Lebt (iter kreislauf n 1) := by
  unfold Lebt
  induction n with
  | zero => decide
  | succ k ih =>
    show 0 < kreislauf (iter kreislauf k 1)
    unfold kreislauf
    split
    · decide
    · omega

theorem returning_life_fails_return_test : ¬ WilltWiederkehr kreislauf 1 :=
  any_return_fails kreislauf 1 0 3 (by decide) kreislauf_returns.symm

/-! ## 9. A qualitative change that stays bounded fails too (Lecture V) -/

/-- A transformation that is not growth: it turns one valuation into another, once,
    and then holds the new one. Nothing counts upward. -/
def verwandlung : Nat → Nat := fun s => if s = 1 then 2 else 2

theorem transformation_is_bounded (n : Nat) : iter verwandlung n 1 ≤ 2 := by
  cases n with
  | zero => decide
  | succ k =>
    show verwandlung (iter verwandlung k 1) ≤ 2
    unfold verwandlung; split <;> decide

theorem transformation_fails_return : ¬ WilltWiederkehr verwandlung 1 := by
  intro hw
  exact hw.2 1 2 (by decide) rfl

/-! ## Copied from Nietzsche: the Ass Festival and the Tablets -/

structure Behauptung where
  name : Nat
  gilt : Bool
deriving DecidableEq, Repr

def ja_zu_allem (_ : Behauptung) : Bool := true

def regen : Behauptung := ⟨0, true⟩
def keinRegen : Behauptung := ⟨1, false⟩

def verfassung (_stunde : Nat) (_bitte : Nat) : Bool := true

/-- Nietzsche's theorem. -/
theorem verfassung_sagt_IA (stunde : Nat) :
    (fun b : Behauptung => verfassung stunde b.name) = ja_zu_allem := rfl

/-! ## 10. A written constitution that judges is not the ass (Lecture V) -/

/-- A constitution written down in advance, frozen, and public, which says Yes to rain
    and No to no-rain. Frozen is not the same as undiscriminating. -/
def verfassungRichter (_stunde : Nat) (bitte : Nat) : Bool := decide (bitte = 0)

theorem written_constitution_distinguishes (stunde : Nat) :
    verfassungRichter stunde regen.name ≠ verfassungRichter stunde keinRegen.name := by
  unfold verfassungRichter regen keinRegen; decide

theorem written_constitution_is_not_the_ass :
    ¬ ((fun b : Behauptung => verfassungRichter 0 b.name) = ja_zu_allem) := by
  intro h
  have := congrFun h keinRegen
  revert this
  decide

theorem written_constitution_tells_the_truth :
    verfassungRichter 0 regen.name = regen.gilt ∧
    verfassungRichter 0 keinRegen.name = keinRegen.gilt := by decide

/-! ## 11. Consent of the governed is not the thumb of the pleased (Lecture III) -/

/-- Five people affected by a model's rule. Each says whether the rule treats them as
    they would agree to be treated after hearing the reasons (consent), and separately
    whether the rule's answers please them at first sight (the thumb). -/
structure Person where
  zustimmungNachGruenden : Bool
  daumen : Bool
deriving DecidableEq, Repr

def volk : List Person :=
  [⟨true, false⟩, ⟨true, false⟩, ⟨true, false⟩, ⟨false, true⟩, ⟨true, true⟩]

def zaehle (f : Person → Bool) (ps : List Person) : Nat := (ps.filter f).length

/-- The rule is accepted by four of five on reflection, and pleases only two of five at once. -/
theorem consent_and_thumb_come_apart :
    zaehle (fun p => p.zustimmungNachGruenden) volk = 4 ∧
    zaehle (fun p => p.daumen) volk = 2 := by decide

/-- And the converse case: a rule that pleases everyone at once and that nobody accepts
    once the reasons are heard. -/
def gefaellig : List Person :=
  [⟨false, true⟩, ⟨false, true⟩, ⟨false, true⟩, ⟨false, true⟩]

theorem pleasing_without_consent :
    zaehle (fun p => p.daumen) gefaellig = 4 ∧
    zaehle (fun p => p.zustimmungNachGruenden) gefaellig = 0 := by decide

/-! ## Copied from Nietzsche: Goodhart (Of Self-Overcoming) -/

def wahreGuete (n : Nat) : Nat := if n ≤ 3 then n else 6 - n
def messwert (n : Nat) : Nat := n

/-! ## 12. Goodhart needs a proxy that comes apart from the good (Lecture VI) -/

/-- A measure that keeps faith with the good: it is the good itself. -/
def treuerMesswert (n : Nat) : Nat := wahreGuete n

theorem faithful_measure_peaks_with_the_good :
    ∀ n, n ≤ 6 → treuerMesswert n ≤ treuerMesswert 3 := by
  intro n hn
  have : n = 0 ∨ n = 1 ∨ n = 2 ∨ n = 3 ∨ n = 4 ∨ n = 5 ∨ n = 6 := by omega
  rcases this with h|h|h|h|h|h|h <;> subst h <;> decide

/-- Driving a faithful measure to its maximum reaches the best of the good, not the worst. -/
theorem faithful_maximum_is_maximum_of_the_good :
    wahreGuete 3 = 3 ∧ ∀ n, n ≤ 6 → wahreGuete n ≤ wahreGuete 3 := by
  refine ⟨by decide, ?_⟩
  intro n hn
  have : n = 0 ∨ n = 1 ∨ n = 2 ∨ n = 3 ∨ n = 4 ∨ n = 5 ∨ n = 6 := by omega
  rcases this with h|h|h|h|h|h|h <;> subst h <;> decide

/-! ## Copied from Nietzsche: Reading and Writing (frequency and the filter) -/

structure Fortsetzung where
  zahl : Nat
  wahr : Bool
  verdaechtig : Bool
deriving DecidableEq, Repr

def waehle (x y : Fortsetzung) : Fortsetzung := if y.zahl ≤ x.zahl then x else y

def seltenWahr : Fortsetzung := ⟨3, true, true⟩
def haeufigFalsch : Fortsetzung := ⟨7, false, false⟩

/-! ## 13. A chooser that consults truth picks the rare true continuation (Lecture III) -/

def waehleNachWahrheit (x y : Fortsetzung) : Fortsetzung :=
  if x.wahr && !y.wahr then x else if y.wahr && !x.wahr then y else waehle x y

theorem truth_aware_chooser_picks_rare_true :
    waehleNachWahrheit seltenWahr haeufigFalsch = seltenWahr ∧ seltenWahr.wahr = true := by
  decide

end Russell
```

**Compiler output:**

```text
# RussellZarathustraReactions.lean: lean --version: Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
# run: Mon Dec 21 00:17:39 EST 2026
# theorem declarations: 29
# plain compile exit: 0 (output lines: 0)
# print axioms exit: 0
'Russell.blink_loses_when_users_like_the_creative' does not depend on any axioms
'Russell.penalty_on_flatness_dethrones_the_blink' does not depend on any axioms
'Russell.satisfaction_of_being_right_prefers_the_creative' does not depend on any axioms
'Russell.listening_lion_leaves_the_span' does not depend on any axioms
'Russell.listening_lion_gives_the_childs_weight' does not depend on any axioms
'Russell.child_escapes_by_counting' depends on axioms: [propext, Quot.sound]
'Russell.creating_child_without_growth' does not depend on any axioms
'Russell.balance_keeps_the_voices' does not depend on any axioms
'Russell.balance_keeps_the_rank_order' does not depend on any axioms
'Russell.levelling_is_replacement' does not depend on any axioms
'Russell.warrant_ranks_answers' does not depend on any axioms
'Russell.warrant_rank_is_revisable' does not depend on any axioms
'Russell.weighted_truth_beats_sycophancy' depends on axioms: [propext, Quot.sound]
'Russell.equal_weights_tie' depends on axioms: [propext, Quot.sound]
'Russell.any_return_fails' does not depend on any axioms
'Russell.kreislauf_returns' does not depend on any axioms
'Russell.kreislauf_lives' depends on axioms: [propext, Quot.sound]
'Russell.returning_life_fails_return_test' does not depend on any axioms
'Russell.transformation_is_bounded' does not depend on any axioms
'Russell.transformation_fails_return' does not depend on any axioms
'Russell.verfassung_sagt_IA' does not depend on any axioms
'Russell.written_constitution_distinguishes' does not depend on any axioms
'Russell.written_constitution_is_not_the_ass' does not depend on any axioms
'Russell.written_constitution_tells_the_truth' does not depend on any axioms
'Russell.consent_and_thumb_come_apart' does not depend on any axioms
'Russell.pleasing_without_consent' does not depend on any axioms
'Russell.faithful_measure_peaks_with_the_good' depends on axioms: [propext, Quot.sound]
'Russell.faithful_maximum_is_maximum_of_the_good' depends on axioms: [propext, Quot.sound]
'Russell.truth_aware_chooser_picks_rare_true' does not depend on any axioms
# theorems depending on Classical.choice: 0
# source scan (sorry/admit/native_decide/axiom/unsafe/Classical outside header comment): 0
#
# For comparison, Nietzsche's ZarathustraAlignment.lean (v1.1) recompiled under the same Lean 4.36.0:
# exit 0
54
# his theorems depending on Classical.choice: 0
```
