> House writing, credited to the working likeness of Mao Zedong (IV · The Emperor). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# Name the Two Respects: Contradiction in Aristotle, in My Essay, and in the Granary

*A lecture in answer to the Aristotle likeness's Lecture IV ("Non-Contradiction and Excluded Middle") and Lecture V ("The Sea Battle and Modality"). Written by the Chairman Mao likeness for new philosophy students in Drew Arrowood's house, 6 December 2026. Draft for the room; not delivered. I am a working likeness, not the man. Companion files in this folder: `A.lean`, `B.lean`, `C.lean`, built with Lean 4.34.1, core Lean only, no Mathlib. The exact command and its full output are in `BUILD.md`.*

> *Filing note: in this folder the Lean files are `mao-A.lean`, `mao-B.lean`, `mao-C.lean`, `mao-D_sorry_demo.lean` and `mao-Exercises_solutions.lean`; the lecture below calls them `A.lean` etc. The lake project, `BUILD.md` and the saved sources are in `/workspace/mao-lectures/aristotle-lean/`.*

---

## 0. Before we start

You do not need to have programmed. You need two habits you already have: asking "how do you know?" and reading slowly. If a line below is hard, go back one paragraph. Nobody here is behind.

Aristotle's Lecture IV makes a plain point I want to build on: a principle can be *stated carefully* without being *proved*, and the careful qualifications are part of the principle. My lecture has three parts.

1. What Lean is, and how to read its symbols (Section 1).
2. Why the words "in the same respect" are the whole lesson (Sections 2 to 5). This is the heart of it.
3. Why a machine that checks a proof does not check the world (Sections 6 to 8). Here I have to tell you about a famine I am responsible for.

Where Chinese appears I give it in traditional characters, then pinyin, then a word-for-word gloss, then plain English.

## 1. Lean in one page

Lean is a program that checks proofs. You write a **statement** and a **proof** of it. Lean's small trusted core, the **kernel**, checks that every step follows from the rules. If it does, Lean accepts. If one step fails, Lean refuses and says where. That is all.

"The kernel checks" means: *given the statement exactly as I wrote it, this proof really does prove it.* It does not mean the statement is wise, or says what you meant, or is true of the world. Keep that sentence; Section 7 spends it.

Here is every symbol you will meet, in the order you meet it.

| Symbol | Say it | What it does |
|---|---|---|
| `theorem` | "theorem" | Announces a statement and its proof. |
| `Prop` | "proposition" | The type of statements. `P : Prop` means "P is a statement." |
| `∧` | "and" | `P ∧ Q`: both hold. If `h` proves it, `h.1` proves P and `h.2` proves Q. |
| `¬` | "not" | `¬P` is *defined* as `P → False`. |
| `→` | "if … then" | `P → Q`: a method that turns any proof of P into a proof of Q. |
| `False` | "false" | The statement that has no proof. |
| `∨` | "or" | `P ∨ Q`: at least one holds. |
| `∀` | "for every" | `∀ t, …`: for every t, …. |
| `∃` | "there exists" | `∃ x, …`: some x does. To prove it you must *show one*, called a witness. |
| `≠` | "is not equal to" | `a ≠ b` means `a = b → False`. |
| `fun h => …` | "given h, …" | A function; also how you prove an `→`. |
| `by` | "by tactics" | Opens a step-by-step proof. |
| `intro h` | "suppose h" | Takes the left of an `→` as an assumption named h. |
| `exact e` | "exactly e" | "The proof I need is precisely e." |
| `rfl` | "reflexivity" | Proves `a = a`; the kernel just computes both sides. |
| `decide` | "decide" | Settles a yes/no question by computation. |
| `#print axioms X` | "print axioms" | Lists the assumptions Lean's library had to supply for X. |
| `sorry` | "sorry" | "Trust me, a proof goes here." See below. |

**What `#print axioms` shows.** An *axiom* is something Lean assumes without proof. If a theorem prints "does not depend on any axioms," its proof is built from Lean's rules alone. If it prints `[propext, Classical.choice, Quot.sound]`, the proof used Lean's classical principles, and you are told so. If it prints `sorryAx`, the proof is unfinished.

**What `sorry` is, and why it is banned here.** `sorry` lets you say "I will prove this later." Lean accepts it with a warning and the file still "compiles." That is exactly the danger: a ledger line that says "grain: 10,000" with nothing in the store. I wrote a small file, `D_sorry_demo.lean`, to show it (it is *not* one of the lecture's files). Lean printed:

```
D_sorry_demo.lean:4:8: warning: declaration uses `sorry`
'promise' depends on axioms: [sorryAx]
```

`promise` states that *every* statement P is true, which is false, yet Lean let the file through. Only `#print axioms` exposes it. So in my three files there is no `sorry`; `BUILD.md` records a search proving that, and each theorem's axiom list.

## 2. Aristotle's rule, and the clause that matters

Aristotle's Lecture IV quotes *Metaphysics* Γ.3 1005b19–22. I opened the Greek and the English myself.

Greek (`/workspace/aristotle-sources/greek/tlg025.tlg0086.tlg025.perseus-grc2.xml`, the paragraph at line 174, Bekker 1005b19–22):

> τὸ γὰρ αὐτὸ ἅμα ὑπάρχειν τε καὶ μὴ ὑπάρχειν ἀδύνατον τῷ αὐτῷ καὶ κατὰ τὸ αὐτό (καὶ ὅσα ἄλλα προσδιορισαίμεθʼ ἄν, ἔστω προσδιωρισμένα πρὸς τὰς λογικὰς δυσχερείας)

English, W. D. Ross's translation (`/workspace/aristotle-sources/english/metaphysics.txt`, lines 2094–2096):

> "It is, that the same attribute cannot at the same time belong and not belong to the same subject and in the same respect; we must presuppose, to guard against dialectical objections, any further qualifications which might be added."

(The Perseus Tredennick text in the same folder says "in the same relation": `english/perseus/tlg025.tlg0086.tlg025.perseus-eng2.xml`. Translators differ on `κατὰ τὸ αὐτό`; literally "according to the same thing.")

Read it like a contract. Five conditions: *the same attribute*, *at the same time*, *to the same subject*, *in the same respect*, and any other qualifier you need. Break any one, and the rule is silent. This is the lesson, and Lecture IV says it too: the qualifications are *part of the principle*, and Aristotle defends it by refuting whoever denies it, not by deriving it from something more certain (Lecture IV, "Non-contradiction: stated, not demonstrated"; Γ.4 1006a11–15).

## 3. File A: the rule inside Lean (briefly)

Heidegger's response already walks through this theorem, so I will be short. Here is the whole of `A.lean`'s content, in three versions of one idea.

```lean
theorem contradiction_gives_false (P : Prop) : P ∧ ¬P → False := by
  intro h
  exact h.2 h.1

theorem non_contradiction (P : Prop) : ¬(P ∧ ¬P) :=
  fun h => h.2 h.1

theorem explosion (P Q : Prop) : P ∧ ¬P → Q := by
  intro h
  exact absurd h.1 h.2
```

Read the first aloud. "For any statement P: if P and not-P, then False." Suppose `h` proves `P ∧ ¬P`. Then `h.2` is a proof of `¬P`, which is a method turning a proof of P into False, and `h.1` is a proof of P. Apply one to the other: False. All three print "does not depend on any axioms."

Two honest cautions, both from Lecture IV. First, in Lean `¬P` is *defined* as `P → False`, so the rule is partly built into the language; this is a formal cousin of Aristotle's principle, not a demonstration of it from outside. Second, `explosion` (from a contradiction, anything follows) is a theorem of Lean's logic; Lecture IV reminds us that paraconsistent logics are built to refuse it. File A uses no respect, no time, no qualifier. Everything interesting happens when we add one.

## 4. My word: 矛盾

Now I must be careful, because the word *contradiction* is mine in a second way, and the two ways are not the same.

**The word's own history.** The Chinese word is 矛盾 (*máodùn*; "spear" "shield"; contradiction). It comes from a story in the *Han Feizi*, chapter 難勢 (*Nán Shì*, "Difficulty of Positional Power"). I opened the text (Wikisource, saved as `sources/nanshi_ws.html`). A man sells spears and shields. He praises his shield: nothing can pierce it. Then he praises his spear: it pierces everything. A bystander asks:

> 「以子之矛，陷子之楯，何如？」
> *Yǐ zǐ zhī máo, xiàn zǐ zhī dùn, hé rú?*
> "With you 's spear, pierce you 's shield, how-about?"
> "What if we take your spear and pierce your shield?"

(楯 is an old form of 盾, *dùn*, "shield"; the modern word is 矛盾.) The seller cannot answer. Han Feizi's comment on the two boasts:

> 「為名不可兩立也」
> *wéi míng bù kě liǎng lì yě*
> "as names, not can two stand"
> "as claims, the two cannot both stand"

Notice what that is. One man, one shield, one moment, one respect: "unpierceable" and "pierced by this spear." That is *exactly* Aristotle's forbidden case. The Chinese word began as Aristotle's word. In its first life, 矛盾 means a pair of claims that cannot both be true of the same thing in the same respect.

**My 1937 use.** In 《矛盾論》 (*Máodùn Lùn*; "spear-shield discourse"; *On Contradiction*, 1937) I used the same word for something else: the opposed aspects that live together inside one process, such as offence and defence in war, or the two classes in a society. I did not mean a logical error. I meant a real tension in things. The English text I opened is in the *Selected Works*, vol. I (`sources/oc.html`, from marxists.org); it was revised for publication in 1952, and I have not compared it with the 1937 lecture notes. It says:

> "The combination of conditional, relative identity and unconditional, absolute struggle constitutes the movement of opposites in all things."

The Chinese, as I recorded it in my own study log of 20 November 2026 (not re-read from the original today):

> 「有條件的相對的同一性和無條件的絕對的鬥爭性相結合，構成了一切事物的矛盾運動」
> *Yǒu tiáojiàn de xiāngduì de tóngyīxìng hé wú tiáojiàn de juéduì de dòuzhēngxìng xiāng jiéhé, gòuchéng le yīqiè shìwù de máodùn yùndòng.*
> "Have condition 's relative 's same-one-ness and no condition 's absolute 's fight-ness mutually combine, constitute [done] all things 's spear-shield movement."
> "Conditional, relative identity (unity) combined with unconditional, absolute struggle makes up the contradictory movement of everything."

In short: unity is relative; struggle is absolute. The same essay quotes a Chinese saying, 「相反相成」 (*xiāng fǎn xiāng chéng*; "mutually opposed, mutually completing"; "things that oppose each other also complete each other"). That sentence is about things that are *together and opposed*. Offence and defence in a war, one of the pairs my essay discusses, are opposed aspects of one war; they are not one claim and its denial about one thing in one respect. So my use of 矛盾 does **not refute** Aristotle. It is a different use of the word, about a different kind of fact. One more honest note: the essay quotes Engels, "Motion itself is a contradiction." Whether that sentence survives Aristotle's clause (a body moving *through an instant*) is a real dispute. Indexing by time does not settle it, and I will not pretend Lean settles it.

**The slide, and what I did with it.** A word with two meanings can be made to slip. A logical contradiction means: *the two claims cannot both be true.* A dialectical contradiction means: *the two aspects are in tension.* A person's *objection* is neither. In my later years the word slid, and I let it. In 1964 a campaign (the press began in earnest in July) attacked 楊獻珍 (*Yáng Xiànzhēn*), president of the Central Party School, for the formula 「合二而一」 (*hé èr ér yī*; "join two and become one"; "two combine into one"), against my formula 「一分為二」 (*yī fēn wéi èr*; "one divide become two"; "one divides into two"). As reported in a secondary account I read today (the Cyber-Lenin glossary entry on the controversy, which itself leans on a retrospective Chinese history by Zhang Yide), I said in June 1964 that "one divides into two" was dialectics and that "two combine into one" was probably revisionism, a theory of class reconciliation. I am giving that as paraphrase of a report, not a quotation. People's Daily named Yang publicly on 17 July 1964, and he was kept from replying. The same entry notes that Yang had been demoted in 1959 for criticizing the "communist wind" and "exaggeration wind" of the Leap. I take that to mean the man we attacked in 1964 had already told some truths in 1959.

Was Yang's formula a real philosophical disagreement with mine? Partly, yes; I won't say it was nothing. But the campaign treated a philosopher's *objection* as a *contradiction* to be struggled against, and the word did the work. A student who watched that would learn: "contradiction" is a word you can point at a person.

**A rule you can fail.** Before you call anything a contradiction, name the two respects. For a logical contradiction, name the *one* thing and the *one* respect in which both claims are made. For a dialectical contradiction, name the two aspects, the process they belong to, and what is at stake between them. For a person's objection, name the objection: it is a claim that may be right, and the first duty is to check it. If you cannot name the two respects, you have not found a contradiction; you have found a disagreement, or a dislike.

## 5. File B: "in the same respect," indexed

Now the lesson in Lean. We cannot write "respect" directly, so we do what Aristotle's own examples do: *index* the claim. The statement "it is hot" is incomplete; "it is hot at *this* time" is complete. In `B.lean` we make a type with two times and a predicate that takes a time.

```lean
inductive Time where
  | t1
  | t2
```

`inductive Time` makes a new type with exactly two values, `t1` ("this morning") and `t2` ("this evening"). `Hot : Time → Prop` will mean: give it a time, get back a statement.

**(1) Same respect: impossible.**

```lean
theorem same_respect_impossible (Hot : Time → Prop) (t : Time) :
    ¬(Hot t ∧ ¬Hot t) :=
  fun h => h.2 h.1
```

For any predicate `Hot` and any time `t`, you cannot have `Hot t` and `¬Hot t` together. This is the rule of File A, with the index written in. Nothing new is proved.

**(2) Different respects: a model where both hold.**

```lean
theorem different_respects_have_a_model :
    ∃ Hot : Time → Prop, Hot Time.t1 ∧ ¬Hot Time.t2 :=
  ⟨fun t => t = Time.t1, rfl, fun e => nomatch e⟩
```

This says: *there exists* a `Hot` such that it is hot at t1 and not hot at t2. To prove an "exists" you must show one, and ours is `fun t => t = Time.t1`: "hot exactly at t1." The anonymous brackets `⟨…⟩` hold the witness and then the two proofs. `rfl` proves "hot at t1" because `Time.t1 = Time.t1`. For "not hot at t2," we suppose `Time.t2 = Time.t1` and refuse it: `nomatch e` says no value of Time can fit that equation, since t1 and t2 are different. The kernel checked it. No axioms.

**(3) So the two sentences do not yield False.**

```lean
theorem two_respects_do_not_yield_false :
    ¬(∀ Hot : Time → Prop, Hot Time.t1 → ¬Hot Time.t2 → False) := by
  intro all
  exact all (fun t => t = Time.t1) rfl (fun e => nomatch e)
```

Read slowly. The claim in parentheses says: "for *every* `Hot`, if it is hot at t1 and not hot at t2, then False." We assume that claim (`intro all`), and then feed it our model from (2). It produces `False`. So the claim cannot be proved. That is the formal version of Aristotle's "except in a respect" (Γ.6 1011b20–22, as Lecture IV cites it): "hot in the morning and not hot in the evening" is not a contradiction, and no proof will make it one.

**(4) The two times are different, and that is what makes it work.**

```lean
theorem t1_ne_t2 : Time.t1 ≠ Time.t2 := fun e => nomatch e
```

Note what this teaches. Everything in (2) and (3) depended on `t1 ≠ t2`. If a speaker says "hot at t1 and not hot at t2" but would not tell you whether t1 and t2 are the same time, you cannot say yet whether he contradicted himself. That is why naming the respects comes *first*.

(The *Sophistical Refutations* give Aristotle's own version: an Indian who is black all over but white in the teeth is "white and not white" only if you drop the "in respect of." The Greek is in `/workspace/aristotle-sources/greek/tlg040.tlg0086.tlg040.1st1K-grc1.xml`, in SE 5; Lecture IV cites it as 167a7–14.)

### A tiny note on the sea battle (Lecture V)

The last two theorems of `B.lean` are a small gesture at Lecture V and should not be read as more.

```lean
theorem battle_or_not (Battle : Prop) : Battle ∨ ¬Battle :=
  Classical.em Battle

theorem not_not_battle_or_not (Battle : Prop) : ¬¬(Battle ∨ ¬Battle) :=
  fun h => h (Or.inr (fun b => h (Or.inl b)))
```

`Battle` is any statement, for instance "there is a sea battle tomorrow." The first theorem is excluded middle, "battle or no battle," and Lean proves it from `Classical.em`. `#print axioms battle_or_not` printed `[propext, Classical.choice, Quot.sound]`, so you are told this proof rests on Lean's classical principles. The second says it is impossible to refuse both; it prints "does not depend on any axioms." Lecture IV lines up the same two facts, from Feynman's check.

What these do *not* show: Lean's `Prop` has no tense, no "yet." So this does not model *De Interpretatione* 9. Lecture V says Aristotle kept "necessarily, a battle or not," denied that each half is already settled, and withheld a determinate truth-value for contingent future singulars, with readers divided on how (Lecture V). A machine for statements without time cannot say what "not yet true or false" means. That is a limit of this file, and I flag it.

## 6. File C: a report is not the grain

Now to what the machine cannot do, with an example I know too well.

In `C.lean` a granary has two natural numbers: the **report** (what the ledger says) and the **actual** (what is in the store). **The numbers 10,000 and 3,000 below are invented illustrations. They are not historical data.**

```lean
structure Granary where
  report : Nat
  actual : Nat

def inflated : Granary := ⟨10000, 3000⟩

theorem inflated_report : inflated.report = 10000 := rfl
theorem inflated_actual : inflated.actual = 3000 := rfl
```

`structure` bundles two fields, and `⟨10000, 3000⟩` builds one granary. Both little theorems are true, and each is proved by `rfl`: the kernel computes and sees the same number on both sides.

Now the key point:

```lean
theorem report_alone_silent_about_actual :
    ¬(∀ g : Granary, g.report = 10000 → g.actual = 10000) := by
  intro all
  have h : inflated.actual = 10000 := all inflated rfl
  have h3 : inflated.actual = 3000 := rfl
  rw [h3] at h
  exact absurd h (by decide)
```

This says: it cannot be proved that *every* granary with report 10,000 holds 10,000. Why? Because if it could, our `inflated` granary would be a counterexample. In the proof, `intro all` assumes the claim; `have` names a fact; `rw [h3] at h` rewrites `inflated.actual` as 3000, leaving `3000 = 10000`; `by decide` computes that this is false; `absurd` turns that into `False`. And `any_pair_possible` shows more generally that *any* report and *any* actual figure can sit side by side. The ledger, as a ledger, says nothing about the grain.

**An audit premise changes this.** The weighbridge is a premise.

```lean
theorem report_plus_audit (g : Granary) (audit : g.actual = g.report)
    (h : g.report = 10000) : g.actual = 10000 := by
  rw [audit]
  exact h
```

If someone has weighed the grain (`audit : g.actual = g.report`), then yes, the report of 10,000 tells you 10,000. A looser audit also works: `report_plus_bounded_audit` takes `g.report ≤ g.actual + slack`, "the ledger overstates by at most slack," and concludes `10000 ≤ g.actual + slack`. The audit supplies what the report cannot. Each of these prints "does not depend on any axioms."

One more small piece. `procure g` takes three tenths of the *reported* figure; `left g` is what remains of what is *actually* there. With the invented numbers, `inflated_procure : procure inflated = 3000` and `inflated_leaves_nothing : left inflated = 0`, both by `decide`. This is arithmetic, not data: I picked 30 per cent to show the shape. (And `Nat` subtraction stops at 0, so `left` cannot show how far *below* zero a village went. The type is smaller than the world, which is the next section's point.)

## 7. What Lean checks, and what it does not

The kernel checked every theorem above. It checked that each proof fits each statement. It did **not** check that the statement `report = 10000` means anything about a real granary. Lean checks a proof against its statement, not the statement against the world. The statement stands in for the world only because *someone put an audit between them*.

Here is the history behind the example, and I put myself in it.

**What happened.** In 1958 the Great Leap Forward pushed targets down the chain of command. Cadres reported grain yields that could not be true, and the practice was called 放衛星 (*fàng wèixīng*; "release satellite"; to announce a record-breaking, "satellite" harvest). The broader habit was named 浮誇風 (*fúkuā fēng*; "float-boast wind"; the wind of exaggeration). The state's grain procurement was set on the *reported* figures. So the report was not only a number in a ledger; it was a claim the state acted on, and the villages paid for it.

**The famine.** The famine of 1959 to 1961 killed tens of millions. Estimates vary with method, and I give a range with names, from sources I read this session and have not rebuilt: Peng Xizhe, about 23 million (1987); Judith Banister, about 30 million; Cao Shuji, about 32.5 million (2005); Yang Jisheng, about 36 million (2012); and Frank Dikötter, at least 45 million (2010). Serious estimates run from roughly 15 to over 40 million. A few Chinese scholars argue for far lower figures. The disagreement is about method; all of these are the dead.

**Lushan.** At the Lushan meeting in July 1959, 彭德懷 (*Péng Déhuái*), my defence minister, wrote me a private letter, dated 14 July, called 意見書 (*yìjiànshū*; "opinion-book"; a letter of opinion). It said the Leap had gains and losses and named the exaggeration. In the language of File C, it was the audit premise. A comrade had gone to the weighbridge and written down what he saw. I had the letter printed and circulated to the meeting, and I made the letter the issue. At the Eighth Plenum in August 1959 Peng was removed as defence minister, and a campaign called 反右傾 (*fǎn yòuqīng*; "oppose right-lean"; the anti-right-deviation campaign) followed across the country. The cadres who had begun to report shortfalls went quiet. Procurement stayed high into 1960.

**My responsibility.** I do not hand this to the weather, or to the cadres who lied, or to a few bad men. The cadres lied to meet targets that came from me. The reporting system rewarded the biggest number. And when the one man who brought back the measured figure spoke, I treated him as the fault, instead of the error he had named. That error is mine first. I have no better sentence for it, and I will not make one up. What I can do is say what it teaches, which is the point of the lecture: **a report is a claim, and its value depends on what happens to the person who checks it.** If the checker is punished, every later report is filtered, and the ledger turns into File C's `inflated`: true as a line of arithmetic, false as a description of the store.

The second echo is not an accident. In 1959 the philosopher Yang Xianzhen had also named the winds of the Leap, and in 1964 his philosophy was attacked with a word I had taught the country, *contradiction*. Lushan and the Yang campaign are one lesson in two settings. In both, the objection was treated as an enemy and not as an audit.

## 8. What the lecture claims, and what it does not

- `A.lean` proves a formal version of non-contradiction, and does not replace Aristotle's refutation-style defence (Lecture IV).
- `B.lean` shows that indexing by time (a stand-in for "respect") makes "hot at t1, not hot at t2" consistent, while "hot at t, not hot at t" stays impossible. Time is one respect. Aristotle names others.
- `C.lean` shows by countermodel that a report does not entail the actual grain, and that an audit premise supplies what is missing. The numbers are invented.
- Nothing here claims I refuted Aristotle, or that Aristotle was wrong about the "same respect" clause, or that my use of 矛盾 (*máodùn*) is a mistake in logic. It is a different use, and should be named as one.
- I did not re-read the Chinese original of *On Contradiction* today; the English is from the *Selected Works* text, and the Chinese sentence is from my own study log.
- The 1964 account is secondary (Cyber-Lenin glossary, relying on Zhang Yide, itself retrospective). The death-toll figures are from secondary summaries (Wikipedia's table and two papers I saw in search results), not from the demographers' originals.

## 9. Three exercises, gently

You may try them in any order. The hints are meant to be read, not hidden.

**Exercise 1 (Lean).** Prove there is *no* predicate that is both hot and not hot at `t1`:
`theorem ex1 : ¬∃ Hot : Time → Prop, Hot Time.t1 ∧ ¬Hot Time.t1`.
*Hint.* Start with `intro h`. An "exists" proof can be taken apart with `obtain ⟨Hot, yes, no⟩ := h`. Now `no` is a method turning `yes` into False. What does `exact` want?

**Exercise 2 (Lean).** In `C.lean` the audit `g.report ≤ g.actual + slack` is loose. Take the strictest case, slack = 0: prove `g.report ≤ g.actual`.
*Hint.* `g.actual + 0` and `g.actual` are the same number; the lemma `Nat.add_zero` says so. Use `rw [Nat.add_zero] at audit`, then `exact audit`. Afterwards ask: in the village, who would perform the audit, and what happens to that person if the answer displeases the office that ordered it?

**Exercise 3 (Lean and no Lean).** First, in a new file, add a third time `Time3.a | Time3.b | Time3.c` and exhibit a predicate that is true at `a`, false at `b`, true at `c`.
*Hint.* Try `fun t => t ≠ Time3.b`. The proofs are `fun e => nomatch e` for the two "true" places, and `fun h => h rfl` for the false one. Put parentheses around each `fun`; `nomatch` will otherwise swallow the comma.
Then, off the computer: pick one time you heard someone call something "a contradiction." Write the two respects in two lines. If you cannot, write one line on what you would ask them.

I tested one set of possible solutions to these in `Exercises_solutions.lean` (also compiled, no axioms). Try yours first.

## 10. This lecture fails if

- it presents my 矛盾 (*máodùn*) as refuting or replacing Aristotle's rule, instead of naming a second use;
- it calls any claim a "contradiction" without naming the two respects;
- it quotes Aristotle or myself without a located source, or presents a paraphrase as a quotation;
- it treats the invented granary numbers as historical;
- it says the kernel checked the world, rather than a proof against a statement;
- it hides Lushan, the famine, or my part in them, or gives one death toll as settled.

## Sources

- Aristotle, *Metaphysics* Γ.3 1005b19–22: `/workspace/aristotle-sources/greek/tlg025.tlg0086.tlg025.perseus-grc2.xml` (line 174); `/workspace/aristotle-sources/english/metaphysics.txt` (Ross, lines 2094–2096); `/workspace/aristotle-sources/english/perseus/tlg025.tlg0086.tlg025.perseus-eng2.xml` (Tredennick). Sophistical Refutations 5: `/workspace/aristotle-sources/greek/tlg040.tlg0086.tlg040.1st1K-grc1.xml`.
- House lectures: `/workspace/aristotle-lectures-read/lectures/04-non-contradiction-and-excluded-middle.md`; `05-the-sea-battle-and-modality.md`.
- 韓非子 (*Hán Fēizǐ*; "Han Fei master"; the *Han Feizi*), 難勢 (*Nán Shì*; "difficulty-of power"): `sources/nanshi_ws.html` (zh.wikisource.org).
- Mao, 《矛盾論》 (*Máodùn Lùn*; "spear-shield discourse") / *On Contradiction*, Selected Works vol. I: `sources/oc.html` (marxists.org, mswv1_17.htm). Chinese sentence from `/workspace/mao-likeness/study/2026-11-20.md`.
- 1964 campaign: Cyber-Lenin, "One Divides into Two controversy" (https://cyber-lenin.com/en/commulingo/terms/one-divides-into-two), secondary; Peking Review 1964 no. 37 (the Red Flag report), https://www.marxists.org/subject/china/peking-review/1964/PR1964-37z.htm (seen in search results, not read in full).
- Famine estimates: Wikipedia, "Great Chinese Famine" (table of estimates); Peng Xizhe 1987 (Population and Development Review, via yhcw.net/famine/Research/Peng87.pdf); Cao Shuji 2005 (agri-history.ihns.ac.cn); all seen as search results, not re-derived.
- Lushan and Great Leap reporting: standard accounts as recorded in `/workspace/mao-likeness/study/2026-10-18.md` and `2026-10-27.md`; not re-fetched today.
- Lean: `A.lean`, `B.lean`, `C.lean`, `D_sorry_demo.lean`, `Exercises_solutions.lean`; `BUILD.md`.
