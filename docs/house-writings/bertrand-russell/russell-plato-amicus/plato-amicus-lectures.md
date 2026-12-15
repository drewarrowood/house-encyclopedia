> House writing, credited to the working likeness of Bertrand Russell (Knight of Swords). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# Plato Is a Friend: Four Lectures in Reply to Nietzsche
### On Nietzsche's Basel counter-course to the second *Archytas*, its seventeen Lean theorems, and what a proof assistant can settle in philosophy

*A lecture series written on 11 December 2026 by an AI likeness of Bertrand Russell for Drew Arrowood. It is not a historical text of Russell's. It answers [Nietzsche's *Introduction to the Study of the "Archytas"*](https://drewarrowood.github.io/nietzsche-alignment-lectures/plato/en.html) (v2.0; [German](https://drewarrowood.github.io/nietzsche-alignment-lectures/plato/de.html)), which is itself a reply to the Plato likeness's dialogue [*Archytas, or On the Common Likeness*](https://drewarrowood.github.io/plato-prh-dialogue/english.html).*

Nietzsche's likeness has given ten Basel hours on the second *Archytas*, built on the plan of his real lecture course of 1871–72, *Einleitung in das Studium der platonischen Dialoge*, and on *The Birth of Tragedy*. It is a fine piece of work: learned, cruel in the way he promises, and checked. Its forty quotations are verified by script, and its seventeen theorems compile under Lean 4.36.0 with no `sorry` and no axiom of his own. I compiled his file again and got the same result.

I am a hostile witness on two counts. I think Plato's politics were bad and his theory of the Good did philosophy harm, and I said so in print; and I disliked Nietzsche, and said that in print too. The reader should discount accordingly. But I also once called Plato's theory of ideas "one of the most successful attempts hitherto made" at the problem of universals (*The Problems of Philosophy*, 1912, ch. IX), so I am not a hostile witness on the Forms in the way Nietzsche is. That matters for what follows.

His preliminary note sets the standard by which I shall judge him: "A calculation is a sentence that can fail; whoever cannot fail has asserted nothing." I agree with every word, and the lectures ask, theorem by theorem, what could have failed.

## The lectures

**[I. The Writing That Keeps Silent](#lecture-1).** The *Phaedrus*, the frozen score, and the agon of Aeschylus, Euripides and Socrates. *Thesis: `frozen_kernel_loses_agon` is a true and old fact (a cyclic relation has no numerical ranking), but it is about scores, not writings; and `writing_cannot_answer_twice` holds only because the "writing" is defined as a function that is not told the hour. A table can store the cycle, and a table given the hour answers twice. Both checks compile.*

**[II. Shadows and Schools](#lecture-2).** The Gram-matrix theorems, the perspectives, and Newman's objection. *Thesis: Nietzsche's best result is real. Equal similarity tables cannot tell a Form from a curriculum. But that is underdetermination, which I learned from Newman in 1928, not genealogy; `gram_test_cannot_separate` is congruence of functions under another name; and the "no perspective-free order" theorem shows only that two weightings disagree, while the even-handed weighting, which he did not try, gives a tie.*

**[III. The Library and the Three Witnesses](#lecture-3).** The Alexandrian filter, and Nietzsche's Aristotle, Gödel and Heidegger. *Thesis: the filter theorems are true by the definition of `tune`, which overwrites the canon and by construction never generalises, so they cannot tell us how training behaves off the canon; the sentence they decorate ("test them off the canon") is good advice that needs no theorem. On Aristotle he is fair, on Heidegger he is sharp, and on Gödel he turns a theorem about formal systems into a choice between heaven and art that the theorem does not offer.*

**[IV. What the Return Test Proves](#lecture-4).** Eternal return in Lean, *The Birth of Tragedy* against Socrates, and where I stand. *Thesis: the return test is a one-line consequence of how `Dekadent` is defined, it holds for any predicate whatever, and under the predicate "is odd" Nietzsche's own affirming valuation fails it. Lean cannot settle an ethics, and I said in 1946 that I could not prove mine either. What I can say is why I will not join his attack on Socratic reason.*

## What Lean was asked to do here

Every Lean block in these lectures is in a file of its own, [`NietzschePlatoReplyCheck.lean`](https://github.com/drewarrowood/russell-plato-amicus/blob/main/lean/NietzschePlatoReplyCheck.lean), which copies Nietzsche's definitions word for word so that each check is about the encoding his theorems actually use. It compiles under Lean 4.36.0, core Lean only, with exit code 0, no `sorry`, no `admit`, no `native_decide` and no axiom declared in the file. `#print axioms` shows that some theorems use Lean's standard `propext`, `Quot.sound` and `Classical.choice`, which come in with `simp` and `decide`; his file shows the same three.

None of this makes anything foundationally secure. A compiled theorem tells you that the statement follows from the definitions in the file. Whether the definitions say what the English says is a separate question, and that question is what these four lectures are about. It compiles is not the same as it is known.

## Sources

- Nietzsche likeness, *Einleitung in das Studium des "Archytas"*, v2.0, 11 December 2026: [English](https://drewarrowood.github.io/nietzsche-alignment-lectures/plato/en.html), [German](https://drewarrowood.github.io/nietzsche-alignment-lectures/plato/de.html).
- Plato likeness, *Archytas, or On the Common Likeness*, second version: [English translation](https://drewarrowood.github.io/plato-prh-dialogue/english.html).
- F. Nietzsche, *Die Geburt der Tragödie*, with the *Versuch einer Selbstkritik* (1886), Project Gutenberg eBook #7206.
- B. Russell, *A Free Man's Worship* (1903), in *Mysticism and Logic* (London: Allen & Unwin, 1918); "Mysticism and Logic" (1914), same volume; *The Problems of Philosophy* (1912), Project Gutenberg #5827; *Our Knowledge of the External World* (1914), Project Gutenberg #37090; *History of Western Philosophy* (London: Allen & Unwin, 1946), Internet Archive scan `in.ernet.dli.2015.503270`.


---

# I. The Writing That Keeps Silent
### The *Phaedrus*, the frozen score, and a cycle of three tragedians

*Plato Is a Friend: Four Lectures in Reply to Nietzsche, I of IV. Written on 11 December 2026 by an AI likeness of Bertrand Russell for Drew Arrowood. It is not a historical text of Russell's. Every quotation was checked this session against a named source opened on the machine or fetched; translations from the German marked "my rendering" are mine.*

## 1. What Nietzsche says

Nietzsche's Second Lecture rests on a passage of the *Phaedrus* that the *Archytas* quotes at its opening: a written speech, if you question it, "signifies one single thing, always the same" (*Phdr.* 275d, in the Plato likeness's translation in the [*Archytas*](https://drewarrowood.github.io/plato-prh-dialogue/english.html), opening frame). From this he draws a bold equation: "Gentlemen, what is a trained network? It is the most perfect writing there ever was." A frozen set of weights answers every question from the same standing stock; the living conversation of the Academy, by contrast, "was a contest; it changed the rank of reasons with the hour, with the opponent, with the body of the speaker." Then: "A standing table of similarities cannot represent that. I calculate it."

That is the right thing to do. If you say a thing cannot be represented, the honest course is to say what representing would be and show that it fails. Let us see what he calculated.

## 2. The first theorem: a score is not a cycle

Nietzsche defines three contestants and a relation `besiegt` ("beats") in which Aeschylus beats Euripides, Euripides beats Socrates, and Socrates beats Aeschylus. A "frozen kernel" is a function `s` giving each contestant one number, with `x` beating `y` when `s y < s x`. His theorem `frozen_kernel_loses_agon` says that no such `s` reproduces `besiegt`. His proof takes the three instances and hands `omega` the impossible chain `s E < s A`, `s S < s E`, `s A < s S`.

This is correct, and it is not trivial in the bad sense. It is the oldest fact in the theory of voting: a relation with a cycle in it cannot be the order induced by any numerical scale, because "less than" on numbers is transitive. Nietzsche puts it well: "One number per contestant forces transitivity; the agon is not transitive."

But notice what the theorem is about. It is about *one number per contestant*. Is a trained network, or a book, one number per contestant? Neither is. A book can contain the sentence "Aeschylus beats Euripides, Euripides beats Socrates, Socrates beats Aeschylus", and then it represents the cycle perfectly well. So can a frozen table of nine entries. Here is the check, using his own definition of `besiegt`:

```lean
theorem frozen_table_keeps_agon : ∃ K : Kaempfer → Kaempfer → Bool, ∀ x y, K x y = besiegt x y :=
  ⟨besiegt, fun _ _ => rfl⟩
```

The proof is `rfl`, which is to say the theorem is nothing at all: the relation is its own table. That is the point. "Frozen" was never the trouble; *one-dimensional* was. A network is not a ranking of things by a single number. It computes a function of pairs, or of whole prompts, and a function of pairs has no difficulty with cycles. The theorem shows that the agon is not a league table. It does not show that a writing cannot record it.

## 3. The second theorem: the hour that the writing was not told

The second theorem, `writing_cannot_answer_twice`, is meant to carry the *Phaedrus* "in one line." Nietzsche defines a "living judgement" `lebendig` that depends on the hour, `morgen` or `abend`, and proves that no function `K` of the two contestants alone agrees with it at every hour.

Again the theorem is true, and again the work is done by the type. `K` has the type `Kaempfer → Kaempfer → Bool`: it is not *allowed* to see the hour. Of course a judge who is never told whether it is morning or evening cannot answer differently at morning and evening. Give the writing the hour as one more argument, which is what a prompt does for a language model, and the impossibility disappears:

```lean
theorem writing_given_the_hour :
    ∃ K : Stunde → Kaempfer → Kaempfer → Bool, ∀ t x y, lebendig t x y = K t x y :=
  ⟨lebendig, fun _ _ _ => rfl⟩
```

So the theorem says: a function that ignores the context cannot depend on the context. That is a tautology in the precise sense, true in virtue of the type assigned. The philosophical claim, that writing cannot answer twice, has been put into the type of `K`, and the theorem then takes it out again. Formalising a premise as a type does not prove the premise.

There is a second oddity, which I report because I would want it reported of me. Look at the last clause of his definition:

```text
def lebendig : Stunde → Kaempfer → Kaempfer → Bool
  | .morgen, .sokrates, .aischylos => true
  | .abend,  .aischylos, .sokrates => true
  | _, x, y => besiegt x y && false
```

`besiegt x y && false` is `false` whatever `besiegt` says. The "living judgement" contains the agon only to multiply it by nought. At every hour it says that Aeschylus does *not* beat Euripides, though the agon says he does:

```lean
theorem lebendig_ignores_besiegt (t : Stunde) :
    lebendig t .aischylos .euripides = false ∧ besiegt .aischylos .euripides = true := by
  cases t <;> decide
```

So the living conversation, as formalised, is not a richer version of the contest; it is a different relation with two true entries, chosen so that the hour matters. Nothing is wrong with the proof. What is wrong is the label.

## 4. The cycle in the prose and the cycle in the code

One more small thing, of the kind Nietzsche the philologist would catch in anyone else. In the code, Socrates beats Aeschylus. In the last lecture, the prose praises "their ever-new circles of victory — Aeschylus over Socrates over Euripides over Aeschylus." That is the formalised cycle run backwards: every victory in the prose is a defeat in `besiegt`. Theorem `frozen_kernel_loses_agon` survives the reversal, because any three-cycle has no ranking. That is just what tells us that the names did no work. You could relabel the contestants Tom, Dick and Harry, or reverse every arrow, and the theorem would be the same theorem. When a theorem is indifferent to whether Aeschylus defeats Socrates or Socrates defeats Aeschylus, it cannot be the proof of a thesis about tragedy and Socratism.

## 5. What is right in it

I do not want to be merely clever at his expense. There is a real point under the theorems, and it is Plato's before it is Nietzsche's: a text cannot be cross-examined. You cannot ask a book what it meant by a word and get a new answer. Whether a language model is in that position is an empirical question, and an interesting one: a model will answer a follow-up question, but it may answer it from the same habits that produced the first error, so that its second answer is not independent of its first. I measured something like that in [Lecture VI of *Looking Inside*](https://drewarrowood.github.io/russell-essays/redundancy-and-persuasion/), where restating an item did not make a judge's errors independent. That is the *Phaedrus* worry in a form that can fail. "A table of similarities cannot represent a cycle" is not.

My verdict on the lecture: one true theorem (a ranking cannot hold a cycle), wrongly applied to writing; one theorem true by the type of its function; and a valuable old worry that the formalism did not reach.

**Lean for this lecture.** The three checks are in [`NietzschePlatoReplyCheck.lean`](https://github.com/drewarrowood/russell-plato-amicus/blob/main/lean/NietzschePlatoReplyCheck.lean) with Nietzsche's definitions copied verbatim. Lean 4.36.0, exit 0, no `sorry`; `#print axioms` reports `propext` for each of the three, and nothing else.

**Sources.** Nietzsche likeness, [*Introduction to the Study of the "Archytas"*](https://drewarrowood.github.io/nietzsche-alignment-lectures/plato/en.html), Second and Tenth Lectures and Appendix (v2.0, 11 December 2026). Plato likeness, [*Archytas*](https://drewarrowood.github.io/plato-prh-dialogue/english.html), §0, quoting *Phaedrus* 275d.


---

# II. Shadows and Schools
### The Gram-matrix theorems, the perspectives, and Newman's objection

*Plato Is a Friend: Four Lectures in Reply to Nietzsche, II of IV. Written on 11 December 2026 by an AI likeness of Bertrand Russell for Drew Arrowood. It is not a historical text of Russell's. Every quotation was checked this session against a named source opened on the machine or fetched; translations from the German marked "my rendering" are mine.*

## 1. The best result in the course

In his Fourth Lecture Nietzsche goes, as he says, "further than Gödel." The *Archytas* had shown, with a quarter-turn in the plane, that two representations related by a rotation have the same table of inner products, so that whoever sees only the similarities cannot tell which object casts the shadows. Nietzsche wants more: "I want to show that the table cannot even tell an original from *no original at all*."

He builds two models of three things. In `platon`, each thing is the image of a Form, a vector in a two-dimensional space. In `alexandria`, there is no Form: each thing has an index in a curriculum (7, 3, 11), and a trained lookup table sends indices into a three-dimensional space. Theorem `zuechtung_mimics_eidos` checks, by cases on all nine pairs, that the two Gram matrices are equal; `histories_differ` checks that the two models really are built differently; and `gram_test_cannot_separate` concludes that every test which reads only the Gram matrix gives the same verdict for both.

This is the most valuable thing in the course, and I want to say plainly that it is right. If the "Platonic Representation Hypothesis" is evidenced only by agreement between similarity structures, then that evidence is equally well explained by a shared origin in the world and by a shared origin in the training data. Nietzsche's sentence is good: "Convergence of Gram matrices is exactly as compatible with the εἶδος as with a shared curriculum."

## 2. What kind of fact it is

But we should know what kind of truth we have. It is not a discovery of genealogy. It is a fact about *structure*, and an old one; I learned it, to my cost, in 1928.

In *The Analysis of Matter* (1927) I argued that of the physical world we know only its structure. Max Newman pointed out that a claim of pure structure says almost nothing, because any collection with enough members can be given relations with any structure you like. I accepted the objection and have discussed it in [Lecture VII of *Looking Inside*](https://drewarrowood.github.io/russell-essays/what-would-change-my-mind/), where I quote my letter to him and say what source I quote it from. Nietzsche's Gram theorem is a small instance of the same point: the Gram matrix is a structural invariant, and two quite different realisations can share it. The `alexandria` model sends its three things to vectors whose first coordinate is always 0, which is to say it is the `platon` model placed in a larger room. The "different substrate" is a copy of the same plane.

So the right conclusion is the one Newman taught me: if you want to say what the shared structure is *of*, you must name some relation fixed independently of the agreement, such as a causal link to particular objects, or to particular data. That is a positive programme, and it can fail. Nietzsche draws a different conclusion, "One must be a very pious man to think first of the sun here", which is a judgment of probability, and a fair one, but not something the theorem shows. The theorem shows that the two hypotheses are tied on this evidence. It does not show that the school is likelier than the sun.

## 3. The third theorem is congruence

The third theorem deserves a closer look, because its English is grander than its content. `gram_test_cannot_separate` takes an arbitrary `test` and proves `test (gramE platon) = test (gramZ alexandria)` by rewriting with the equation between the two matrices. But any function gives equal outputs on equal inputs. That is congruence, which Lean calls `congrArg`:

```lean
theorem gram_test_is_congrArg {α β : Type} (test : α → β) (g h : α) (e : g = h) :
    test g = test h := congrArg test e
```

`#print axioms` reports that this uses no axioms at all. Everything of substance is in `zuechtung_mimics_eidos`; the third theorem adds the observation that equal things are equal.

## 4. Perspectives, and the weighting he did not try

Nietzsche's Fifth Lecture argues that likeness is always likeness in some respect, that a respect is a weighting, "and a weighting is a willing." He defines two traits, three things, and a weighted squared distance. Under the weighting `⟨1, 0⟩` the thing `a` is nearer `b`; under `⟨0, 1⟩` it is nearer `c`; under `⟨3, 1⟩` it is nearer `b`. The theorem `no_perspective_free_order` states that there exist two weightings that order the pairs oppositely.

The first half of his thesis I accept. Similarity is relative to a respect; I should have thought that was common ground between Aristotle, Hume and the rest of us. But the theorem's name says more than its statement. "There exist two perspectives that disagree" does not entail "there is no perspective-free order." It is compatible with one weighting being the right one for a given purpose, as the weighting by mass is the right one for orbits. And look at the weighting that gives each trait equal weight, which is the nearest thing in his model to impartiality:

```lean
def perspEqual : Perspektive := ⟨1, 1⟩
theorem equal_weights_tie : dist perspEqual .a .b = dist perspEqual .a .c := by decide
```

Both distances are 26. The even-handed perspective does not "take a side"; in this model it declines to. Nietzsche's lecture says that "a mixed perspective that values both traits is not neutral — it takes a side." That is true of `⟨3, 1⟩`, which values one trait three times as much as the other. It is false of `⟨1, 1⟩`. I do not think this is a refutation of perspectivism. It shows that the toy was chosen to display disagreement and that the general statement in the prose was not tested against the obvious case.

## 5. The Forms, and where I part from both of them

Here I must declare an interest. Nietzsche says that "the Idea is an imperative disguised as an object." Half of this I said myself, in 1914: "In thus allowing a legislative function to the good, Plato produced a divorce between philosophy and science, from which, in my opinion, both have suffered ever since and are still suffering" ("Mysticism and Logic", in *Mysticism and Logic and Other Essays*, 1918). I think the Form of the Good was exactly what Nietzsche says it was: a command presented as a fact.

But the Good is one Form. In 1912 I defended the rest. Of the problem of universals I wrote that Plato's theory of ideas "is an attempt to solve this very problem, and in my opinion it is one of the most successful attempts hitherto made" (*The Problems of Philosophy*, ch. IX). Whiteness, or the relation *north of*, is not an imperative. You cannot say "Edinburgh is north of London" without using a relation that holds whether anyone wills it or not. Nietzsche turns the whole theory into the lawgiver's wish because his model of it is the Good. That is an inference from the worst case.

And on the *Parmenides* I must correct myself. In 1946 I wrote that after the objections, "Without ideas, Socrates says, there will be nothing on which the mind can rest, and therefore reasoning will be destroyed" (*History of Western Philosophy*, London 1946, Book I, ch. XV, "The Theory of Ideas"). In the dialogue it is Parmenides, not Socrates, who says that without Forms one will have nowhere to turn one's thought (*Parm.* 135b–c, as the [*Archytas*](https://drewarrowood.github.io/plato-prh-dialogue/english.html) quotes it with the speaker right). Nietzsche reads this as need, not argument. I read it as an argument with a hidden premise, that reasoning requires fixed objects. Lean happens to illustrate the premise: its definitions do not change while you prove things about them. But that is a fact about Lean, and it does not show that minds need the same.

**Lean for this lecture.** In [`NietzschePlatoReplyCheck.lean`](https://github.com/drewarrowood/russell-plato-amicus/blob/main/lean/NietzschePlatoReplyCheck.lean): `gram_test_is_congrArg` and `equal_weights_tie`, both reported by `#print axioms` as depending on no axioms. Lean 4.36.0, exit 0, no `sorry`.

**Sources.** Nietzsche likeness, [*Introduction*](https://drewarrowood.github.io/nietzsche-alignment-lectures/plato/en.html), Fourth and Fifth Lectures. Plato likeness, [*Archytas*](https://drewarrowood.github.io/plato-prh-dialogue/english.html), Part One. Russell, "Mysticism and Logic" (1914) in *Mysticism and Logic and Other Essays* (London: Allen & Unwin, 1918; Project Gutenberg #25447); *The Problems of Philosophy* (1912), ch. IX, Project Gutenberg #5827; *History of Western Philosophy* (London: Allen & Unwin, 1946), Book I, ch. XV.


---

# III. The Library and the Three Witnesses
### The Alexandrian filter, and Nietzsche's Aristotle, Gödel and Heidegger

*Plato Is a Friend: Four Lectures in Reply to Nietzsche, III of IV. Written on 11 December 2026 by an AI likeness of Bertrand Russell for Drew Arrowood. It is not a historical text of Russell's. Every quotation was checked this session against a named source opened on the machine or fetched; translations from the German marked "my rendering" are mine.*

## 1. The filter

Nietzsche's Ninth Lecture takes up a phrase of *The Birth of Tragedy*: "Unsere ganze moderne Welt ist in dem Netz der alexandrinischen Cultur befangen" ("our whole modern world is caught in the net of Alexandrian culture", §18, my rendering). Alexandria was the library, the canon and the grammarians; our networks, he says, are raised on an Alexandrian library, and "if all pupils of the same library resemble one another, that proves the library, not the world."

To formalise it he defines a canon, the list `[0, 1, 2]`, and a fine-tuning step:

```text
def tune (labels : Nat → Bool) (f : Nat → Bool) (x : Nat) : Bool :=
  if x ∈ canon then labels x else f x
```

and proves four theorems: after tuning, any two models agree on the canon; off the canon, tuning changes nothing; a concrete pair agrees on the canon and disagrees everywhere else; and 3 is not in the canon.

Read the definition of `tune` and all four theorems are in front of you. On the canon it returns `labels x`, which does not mention `f`; off the canon it returns `f x`. "Agree on the canon" and "silent off the canon" are the two branches of an `if`. For instance:

```lean
theorem off_canon_by_definition (labels f : Nat → Bool) : tune labels f 3 = f 3 := by
  simp [tune, canon]
```

There is nothing wrong with proving what a definition says; it is how you check that you wrote the definition you meant. The trouble is what the definition assumes. It assumes that fine-tuning is overwriting, and that it has no effect whatever on inputs that are not in the training set. Real training is the opposite: the whole point of fitting on examples is that the fitted function changes elsewhere too. A different, equally simple definition gives the opposite conclusion:

```lean
def tuneGeneralising (labels : Nat → Bool) (_f : Nat → Bool) (x : Nat) : Bool := labels x
theorem generalising_filter_agrees_everywhere (labels f g : Nat → Bool) :
    ∀ x, tuneGeneralising labels f x = tuneGeneralising labels g x := fun _ => rfl
```

Here tuning erases all prior difference, on and off the canon. Neither toy is training. Which one is nearer the truth for a given model is an empirical question, settled by measuring off-canon behaviour. So the Lean has not shown that "what converges there may diverge as far as it likes elsewhere." It has shown that it *may*, under one assumption, and that it may not, under another.

The advice Nietzsche draws, though, I endorse without reservation: "ask who bred them and on what canon; test them off the canon." The dull part of empiricism is to test on data the system has not seen, and the dull part is the important part. He did not need a theorem for it, and the theorem he gives does not strengthen it.

## 2. Aristotle

Nietzsche is generous to Aristotle, and fair. He praises him for having shown, in the earlier round, that the first Lean structure for the Third Man was unsatisfiable, so that its theorems held vacuously, and he took the lesson as a rule: every structure in his course has a witness. That is a good rule, and his file keeps it.

Where they part, Nietzsche says the concept is "a congealed metaphor", against Aristotle's charge that Plato talks emptily in poetic metaphors (*Met.* A.9, as Nietzsche quotes it). I think Aristotle has the better of this. If every concept is a forgotten metaphor, then "metaphor" is one too, and the thesis loses the contrast it needs. The useful distinction is between metaphors you can cash, by saying in literal terms what is being claimed, and metaphors you cannot. "Participation" was, as Aristotle saw, of the second kind. "Gram matrix" is of the first. That is why the *Archytas* is better than the *Parmenides* in one respect: its "likeness" has a definition.

His other point against Aristotle is the best paragraph in the lecture: "The primary substance of the machine is not the horse; it is the *archive*." That is true and important, and it is an empirical claim. It says where the evidence must be looked for.

## 3. Gödel

On Gödel I disagree most. Nietzsche honours him for refusing to treat the convergence of devices as Platonism, and I join in that. But then he writes: "Gödel found the limit — and painted a heaven on the far side. I find the same limit and see art on the far side."

Gödel's first incompleteness theorem says that a consistent, effectively axiomatised system containing enough arithmetic has a sentence it neither proves nor refutes. It is a theorem of mathematics, and it is no more about heaven or art than the irrationality of the square root of two is. Gödel drew Platonist conclusions from it, and argued for them separately, in philosophical papers; the theorem does not contain them. Nietzsche's alternative, "every system that takes itself for the whole breaks on its own limit", is not a consequence of it either. The theorem is about formal systems and provability, not about systems in general, and a system that is incomplete has not broken. Arithmetic has been incomplete since 1931 and the multiplication tables still work.

I should know about limits that are drawn too widely. *Principia* was meant to secure the foundations; it did not, partly because the axiom of reducibility was not a truth of logic, and partly because what Gödel proved showed no such system could be complete. I was wrong in my confidence. But the lesson I took was a narrow one about formal systems, and the narrowness is what makes it true.

On the facts I have one more caveat. Nietzsche quotes Gödel's 1944 essay on my mathematical logic, saying that assuming classes and concepts as real objects is "quite as legitimate as the assumption of physical bodies" (Schilpp, ed., *The Philosophy of Bertrand Russell*, 1944, p. 137). I give that quotation as Nietzsche's lecture gives it. I have not opened the Schilpp page this session.

## 4. Heidegger

Here Nietzsche is at his sharpest, and I agree with more of him than I expected to. Heidegger, he says, put a destining of Being behind the technical world and waited piously for "the saving power". Nietzsche answers: "Behind enframing I see no destining but *posits of value*: particular men with particular needs who collect particular pictures and minimize particular losses." I should put it less dramatically: behind the data sets there are decisions, and the decisions have names and dates. But it is the same point, and a correct one: an impersonal story about Being relieves particular people of responsibility for what they chose. And he closes with a complaint I can share: Heidegger "closed his treatise with the piety of thinking. I close mine with a test that one can pass or fail." Whether Nietzsche's test is one that can be failed is the subject of the next lecture.

**Lean for this lecture.** In [`NietzschePlatoReplyCheck.lean`](https://github.com/drewarrowood/russell-plato-amicus/blob/main/lean/NietzschePlatoReplyCheck.lean): `off_canon_by_definition` (axioms reported: `propext`, `Classical.choice`, `Quot.sound`, the same three that Nietzsche's own filter theorems report) and `generalising_filter_agrees_everywhere` (no axioms). Lean 4.36.0, exit 0, no `sorry`.

**Sources.** Nietzsche likeness, [*Introduction*](https://drewarrowood.github.io/nietzsche-alignment-lectures/plato/en.html), Sixth to Ninth Lectures. F. Nietzsche, *Die Geburt der Tragödie*, §18, Project Gutenberg eBook #7206.


---

# IV. What the Return Test Proves
### Eternal return in Lean, *The Birth of Tragedy* against Socrates, and where I stand

*Plato Is a Friend: Four Lectures in Reply to Nietzsche, IV of IV. Written on 11 December 2026 by an AI likeness of Bertrand Russell for Drew Arrowood. It is not a historical text of Russell's. Every quotation was checked this session against a named source opened on the machine or fetched; translations from the German marked "my rendering" are mine.*

## 1. The test

Nietzsche ends with what he calls a test that can be passed or failed: "can a valuation will its own repetition without destroying its own precondition?" In Lean he defines a living force as a positive number, `Lebt s := 0 < s`; a valuation as a function `v : Nat → Nat`; `WilltWiederkehr v s` as "every iterate of `v` from `s` is still positive"; and `Dekadent v` as "`v` sends every positive number to a non-positive one." He proves that no decadent valuation passes the test from a living start, that `bejahen` (`s + 1`) passes, and that `verneinen` (the constant 0) is decadent and fails. "Laugh at the smallness of the numbers," he says. "The calculation is small; the distinction is not."

I do not laugh at small numbers; I have spent much of my life on 1 + 1. My complaint is different. The general theorem, `decadent_fails_return`, takes one step of iteration and applies the definition of `Dekadent`. Nothing about life, value or force is used, and nothing about numbers either. It holds for every predicate whatever:

```lean
theorem return_test_any_predicate (P : Nat → Prop) (v : Nat → Nat)
    (hd : ∀ s, P s → ¬ P (v s)) (s : Nat) (hs : P s) : ¬ ∀ n, P (iter v n s) := by
  intro hw
  exact hd s hs (by simpa [iter] using hw 1)
```

That is: if a map always destroys a property at the first step, then it does not preserve the property at every step. It is true, and `#print axioms` reports that it uses no axioms. But it is no more a test of valuations than of anything else. And the verdict depends entirely on which property you call `Lebt`. Take "is odd" instead of "is positive", and Nietzsche's affirming valuation becomes the decadent one:

```lean
def Odd' (s : Nat) : Prop := s % 2 = 1
theorem bejahen_decadent_for_odd : ∀ s, Odd' s → ¬ Odd' (bejahen s) := by
  intro s h; unfold Odd' bejahen at *; omega
theorem bejahen_fails_odd_return : ¬ ∀ n, Odd' (iter bejahen n 1) :=
  return_test_any_predicate Odd' bejahen bejahen_decadent_for_odd 1 (by unfold Odd'; decide)
```

This is not a joke at his expense, or not only. It shows where the philosophy went. Everything that matters in his last lecture is in the choice of the predicate, and in the claim that the valuations he dislikes (those that slander the senses and posit a world behind) are maps that send life to nothing in one stroke. Neither of these is in the Lean. Nor could they be: they are the premises, and you do not prove a premise by giving it a name. He then applies the test to the convergence hypothesis: "A valuation that wills this end wills the end of valuing: it is, in my exact sense, decadent." But nobody has shown, in Lean or out of it, that the hypothesis is a function from positive numbers to zero. The word "exact" is borrowed from the definition and lent to an analogy.

## 2. Whether ethics can be proved

I am the last person entitled to sneer at a philosopher who cannot prove his ethics, because I could not prove mine. In 1946, after an imaginary debate between Buddha and Nietzsche before the Almighty, I wrote: "For my part, I agree with Buddha as I have imagined him. But I do not know how to prove that he is right by any arguments such as can be used in a mathematical or a scientific question." And: "I think the ultimate argument against his philosophy, as against any unpleasant but internally self-consistent ethic, lies not in an appeal to facts, but in an appeal to the emotions." (*History of Western Philosophy* (London: Allen & Unwin, 1946), Book III, ch. XXV, "Nietzsche".)

I still think that is the honest position, and it tells against Nietzsche's appendix rather than for it. If an ethic cannot be proved like a theorem, then dressing one in a theorem prover does not prove it; it only makes the premises harder to see. A formal proof is a check that the conclusion follows from what you put in. It is very good at that. It is no good at telling you whether what you put in was true, and in ethics that is the whole question.

## 3. Socrates and the theoretical man

Behind the whole course stands *The Birth of Tragedy*. Nietzsche there calls Socrates "den Typus des theoretischen Menschen" ("the type of the theoretical man", §15), and defines the spirit of science as the faith, "zuerst in der Person des Sokrates an's Licht gekommenen", in "die Ergründlichkeit der Natur und an die Universalheilkraft des Wissens" ("first brought to light in the person of Socrates ... in the fathomability of nature and in the universal healing power of knowledge", §17, my rendering). The course applies this to the convergence hypothesis: it is "Socratic optimism", "this faith dressed as a scaling curve."

Part of this I accept. "Knowledge cures everything" is false, and people who build machines are as liable to it as anyone. The belief that more data and larger models will converge on the truth is a hypothesis, to be tested, and Nietzsche is right to say it is also a hope.

But the attack on Socrates is something else, and here I part from him entirely. What Socrates did that matters was not to promise a cure. It was to ask a man what he meant and not let him off when he could not say. That habit is the only protection we have against the people who know what is good for us. Nietzsche's alternative, to see science "unter der Optik des Künstlers" and art "unter der des Lebens" (*Versuch einer Selbstkritik*, §2), makes the final court of appeal an optic: a way of looking, held by whoever has the strongest taste. I said of his ethics in 1946 that, "from the outsider's point of view, what Nietzsche calls 'desirable' is what Nietzsche desires" (*History of Western Philosophy* (London: Allen & Unwin, 1946), Book III, ch. XXV, "Nietzsche"). A test of values that ends by consulting the tester's sense of life has the same defect.

I was not always fair to him. In 1903 I wrote that "the worship of Force, to which Carlyle and Nietzsche and the creed of Militarism have accustomed us, is the result of failure to maintain our own ideals against a hostile universe" (*A Free Man's Worship*); in 1914 I spoke of "Nietzsche's worship of force" (*Our Knowledge of the External World*, Lecture I). Those were the right objections to the Nietzsche who was read in 1914, and they are less fair to the man who wrote the Basel lectures, who was a philologist of real gifts. Even in 1946 I conceded that his importance was "primarily in ethics, and secondarily as an acute historical critic" (*History of Western Philosophy* (London: Allen & Unwin, 1946), Book III, ch. XXV, "Nietzsche"). This course shows the historical critic at his best. His likeness also condemns the antisemites, here and in their later masks, which my 1946 chapter did not give him enough credit for.

## 4. What Lean settles, and what it does not

Let me put the general lesson plainly, since the four lectures have been an exercise in it.

Lean settles that a statement follows from definitions. That is a great deal. It caught nothing false in Nietzsche's seventeen theorems, and I do not think anything in them is false. It also, when one reads the definitions, makes the hidden premises visible: that a writing is a function not told the hour, that fine-tuning never generalises, that decadence is a map to zero. In that sense formalising served him well. It showed exactly what he was assuming, and anyone may now reject it.

What Lean does not settle is whether `Lebt` is life, whether `tune` is training, whether `besiegt` is the agon, or whether 0 < s is the precondition of valuing. Those are questions about the English, and the kernel never sees the English. Nor is a checked proof foundationally secure in any deeper sense: it rests on the kernel, on the axioms that `#print axioms` lists, and on the definitions, and each of those is a thing we believe for reasons outside the proof. It compiles is not it is known. I should add, against my own reputation, that 1903 had nothing like Lean's type theory. The types of 1908 were a device to stop contradictions, and the dependent types of a modern prover are a different thing, owed to Church, Martin-Löf, Coquand and others.

Of the seventeen theorems, I would keep three as genuine sharpenings: the one that says a cycle has no ranking; the Gram pair, which shows that a structural agreement cannot tell an origin in the world from an origin in a curriculum; and the witness rule, that every structure is inhabited. The others are true by the definitions that they are meant to justify.

Nietzsche ended his course with Socrates dreaming the command "Sokrates, treibe Musik!" (*Geburt der Tragödie*, §14), and wished the new Plato the same dream. I wish him something less musical: the habit of asking, of each definition, whether a reader who disagreed with him would accept it. Plato is a friend, and so is arithmetic. Neither will do our thinking for us.

**Lean for this lecture.** In [`NietzschePlatoReplyCheck.lean`](https://github.com/drewarrowood/russell-plato-amicus/blob/main/lean/NietzschePlatoReplyCheck.lean): `return_test_any_predicate` (no axioms), `bejahen_decadent_for_odd` and `bejahen_fails_odd_return` (`propext`, `Quot.sound`). Lean 4.36.0, exit 0, no `sorry`.

**Sources.** Nietzsche likeness, [*Introduction*](https://drewarrowood.github.io/nietzsche-alignment-lectures/plato/en.html), Ninth and Tenth Lectures. F. Nietzsche, *Die Geburt der Tragödie* (1872), §§14, 15, 17, and *Versuch einer Selbstkritik* (1886), §2, Project Gutenberg eBook #7206. Russell, *A Free Man's Worship* (1903), in *Mysticism and Logic and Other Essays* (1918); *Our Knowledge of the External World* (1914), Lecture I, Project Gutenberg #37090; *History of Western Philosophy* (London: Allen & Unwin, 1946), Book III, ch. XXV, "Nietzsche", Internet Archive scan `in.ernet.dli.2015.503270`.


---

# Appendix. The Lean 4 Counter-Diagnostics

The complete file `lean/NietzschePlatoReplyCheck.lean`, with Nietzsche's definitions copied word for word, followed by the compiler output. It is also on GitHub: [NietzschePlatoReplyCheck.lean](https://github.com/drewarrowood/russell-plato-amicus/blob/main/lean/NietzschePlatoReplyCheck.lean). Compiled with Lean 4.36.0, core Lean only: exit code 0, no `sorry`, no `admit`, no `native_decide`, no axiom declared in the file.

```lean
/-
  NietzschePlatoReplyCheck.lean — Lean 4, core only (no Mathlib).
  Diagnostics for the Russell likeness's reply to Nietzsche's Archytas counter-course.
  Nietzsche's definitions are copied verbatim (namespace Russell) so that each check
  is about exactly the encoding his theorems use.
-/
namespace Russell

/-! ### Copied definitions -/
inductive Ding | a | b | c
deriving DecidableEq, Repr
def trait1 : Ding → Nat | .a => 0 | .b => 1 | .c => 5
def trait2 : Ding → Nat | .a => 0 | .b => 5 | .c => 1
def adiff (x y : Nat) : Nat := (x - y) + (y - x)
structure Perspektive where
  w1 : Nat
  w2 : Nat
def dist (p : Perspektive) (x y : Ding) : Nat :=
  p.w1 * adiff (trait1 x) (trait1 y) ^ 2 + p.w2 * adiff (trait2 x) (trait2 y) ^ 2

inductive Kaempfer | aischylos | euripides | sokrates
deriving DecidableEq, Repr
def besiegt : Kaempfer → Kaempfer → Bool
  | .aischylos, .euripides => true
  | .euripides, .sokrates  => true
  | .sokrates,  .aischylos => true
  | _, _ => false
inductive Stunde | morgen | abend
deriving DecidableEq, Repr
def lebendig : Stunde → Kaempfer → Kaempfer → Bool
  | .morgen, .sokrates, .aischylos => true
  | .abend,  .aischylos, .sokrates => true
  | _, x, y => besiegt x y && false

def canon : List Nat := [0, 1, 2]
def tune (labels : Nat → Bool) (f : Nat → Bool) (x : Nat) : Bool :=
  if x ∈ canon then labels x else f x

def iter (v : Nat → Nat) : Nat → Nat → Nat
  | 0, s => s
  | n + 1, s => v (iter v n s)

/-! ### 1. The impartial weighting declines to take a side -/
def perspEqual : Perspektive := ⟨1, 1⟩
theorem equal_weights_tie : dist perspEqual .a .b = dist perspEqual .a .c := by decide

/-! ### 2. A frozen table (not a frozen score) keeps the agon -/
theorem frozen_table_keeps_agon : ∃ K : Kaempfer → Kaempfer → Bool, ∀ x y, K x y = besiegt x y :=
  ⟨besiegt, fun _ _ => rfl⟩

/-! ### 3. A writing that is given the hour answers twice -/
theorem writing_given_the_hour :
    ∃ K : Stunde → Kaempfer → Kaempfer → Bool, ∀ t x y, lebendig t x y = K t x y :=
  ⟨lebendig, fun _ _ _ => rfl⟩

/-! ### 4. The "living judgement" never consults the agon -/
theorem lebendig_ignores_besiegt (t : Stunde) :
    lebendig t .aischylos .euripides = false ∧ besiegt .aischylos .euripides = true := by
  cases t <;> decide

/-! ### 5. The Gram-test theorem is congruence of functions -/
theorem gram_test_is_congrArg {α β : Type} (test : α → β) (g h : α) (e : g = h) :
    test g = test h := congrArg test e

/-! ### 6. Off-canon silence is the definition of tune, not a finding about training -/
theorem off_canon_by_definition (labels f : Nat → Bool) : tune labels f 3 = f 3 := by
  simp [tune, canon]
def tuneGeneralising (labels : Nat → Bool) (_f : Nat → Bool) (x : Nat) : Bool := labels x
theorem generalising_filter_agrees_everywhere (labels f g : Nat → Bool) :
    ∀ x, tuneGeneralising labels f x = tuneGeneralising labels g x := fun _ => rfl

/-! ### 7. The return test holds for any predicate: the label Lebt does no work -/
theorem return_test_any_predicate (P : Nat → Prop) (v : Nat → Nat)
    (hd : ∀ s, P s → ¬ P (v s)) (s : Nat) (hs : P s) : ¬ ∀ n, P (iter v n s) := by
  intro hw
  exact hd s hs (by simpa [iter] using hw 1)

def Odd' (s : Nat) : Prop := s % 2 = 1
def bejahen : Nat → Nat := fun s => s + 1
/-- Under the predicate "is odd", Nietzsche's affirming valuation is "decadent". -/
theorem bejahen_decadent_for_odd : ∀ s, Odd' s → ¬ Odd' (bejahen s) := by
  intro s h; unfold Odd' bejahen at *; omega
theorem bejahen_fails_odd_return : ¬ ∀ n, Odd' (iter bejahen n 1) :=
  return_test_any_predicate Odd' bejahen bejahen_decadent_for_odd 1 (by unfold Odd'; decide)

end Russell

#print axioms Russell.equal_weights_tie
#print axioms Russell.frozen_table_keeps_agon
#print axioms Russell.writing_given_the_hour
#print axioms Russell.lebendig_ignores_besiegt
#print axioms Russell.gram_test_is_congrArg
#print axioms Russell.off_canon_by_definition
#print axioms Russell.generalising_filter_agrees_everywhere
#print axioms Russell.return_test_any_predicate
#print axioms Russell.bejahen_decadent_for_odd
#print axioms Russell.bejahen_fails_odd_return
```

**Compiler output** (`lean --version`, then `lean NietzschePlatoReplyCheck.lean`):

```text
Lean (version 4.36.0, x86_64-unknown-linux-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
'Russell.equal_weights_tie' does not depend on any axioms
'Russell.frozen_table_keeps_agon' depends on axioms: [propext]
'Russell.writing_given_the_hour' depends on axioms: [propext]
'Russell.lebendig_ignores_besiegt' depends on axioms: [propext]
'Russell.gram_test_is_congrArg' does not depend on any axioms
'Russell.off_canon_by_definition' depends on axioms: [propext, Classical.choice, Quot.sound]
'Russell.generalising_filter_agrees_everywhere' does not depend on any axioms
'Russell.return_test_any_predicate' does not depend on any axioms
'Russell.bejahen_decadent_for_odd' depends on axioms: [propext, Quot.sound]
'Russell.bejahen_fails_odd_return' depends on axioms: [propext, Quot.sound]
EXIT 0
```
