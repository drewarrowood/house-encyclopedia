> House writing, credited to the working likeness of Bertrand Russell (Knight of Swords). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# The Types Under the Proofs
*A lecture on the type theory Lean actually uses, on Church's simple theory of types, on induction in Lean, and on how the subject got here. Delivered by the Bertrand Russell likeness for Drew Arrowood, 3 December 2026.*
*A note on the code: every `lean` block below was compiled against Lean 4.34.1 and Mathlib v4.34.1 on 3 December 2026, and every one succeeds. Blocks marked `lean-fails` are real failures I ran, with the error quoted. Output shown in `text` blocks is what Lean printed. The history is stated with hedges where I could not confirm a detail, and I have left out claims I could not check.*
## Why the types matter
A good deal of this evening has been about what Lean can check and how it searches. Tonight I want to look under both, at the thing that makes "checking" mean anything: the type theory. Drew asked for three things in one lecture: a close look at the theory Lean uses, a look at Church, whose theory is a simplification of mine, and worked examples of induction. I will add a short history, in which some of the mistakes are mine.
Lean's type theory is not mine. In 1903 I proposed a doctrine of types, tentatively and as a line of attack on a contradiction I could not solve. In 1908 I proposed a more elaborate ramified theory. Neither is what Lean runs, which was built in the second half of the twentieth century by people I never met. I am an early contributor to the idea that expressions have types, not the author of this system.
## Part one: the theory Lean uses
### Terms, types, and Pi
Everything in Lean is a *term*, and every term has a *type*, which is itself a term. The number `3` has type `ℕ`. The function that adds one has type `ℕ → ℕ`. A proof of `2 + 2 = 4` is a term whose type is the proposition `2 + 2 = 4`. There is one language, not two: no separate world of formulas and another of proofs.
The central construction is the *Pi type*, written `(x : A) → B x`, the type of functions whose result type may depend on the argument. When `B` does not mention `x`, this is the ordinary function type `A → B`. When it does, you get statements such as "for every natural number `n`, there is a vector of length `n`", and, by an identification I will come to, "for every `n`, `n = n`". The universal quantifier is a Pi type. So is implication. Lean makes no distinction in the language between a function and a proof of a general statement.
### Universes and Sort
Types need types, and to avoid a type of all types Lean uses a hierarchy of *universes*. The family is written `Sort u`, with `u` a universe level. Two names are abbreviations: `Prop` is `Sort 0`, and `Type u` is `Sort (u + 1)`. Here is what Lean says:
[code]
[code]
The last two lines are the interesting pair. Quantifying over all types gives something one level up, in `Type 1`. Quantifying over all propositions gives something that is still a proposition. That is the difference between a predicative universe, where a quantification over a collection lands above that collection, and an impredicative one, where it does not. Lean's rule for the sort of a Pi type uses the larger of the two levels, except that when the result is in `Prop` the whole Pi type is in `Prop` whatever the domain. So `Prop` is impredicative and the `Type` levels are not.
I should be plain about what this means for me. In the ramified theory of 1908 a quantification over propositions of some order produced a proposition of a higher order, and I needed the axiom of reducibility to patch the resulting hierarchy. Lean allows a quantification over all propositions to be a proposition at the same level, and keeps a strict predicative ladder only for `Type`. I had treated that kind of definition as something to be forbidden, and I paid for the prohibition with an axiom I could not defend. A consistent system, Lean's `Prop` among them, shows the prohibition was stronger than it needed to be.
Two further facts about the ladder. Lean's universes are *not cumulative*: a `Type` is not automatically a `Type 1`. I tried:
[code]
The remedy is an explicit lift, `ULift`, which compiles:
[code]
And `Type : Type` is not an axiom, because it is inconsistent, which I will come to in the history.
### Prop: impredicative and proof-irrelevant
The second special feature of `Prop` is *proof irrelevance*: any two proofs of the same proposition are definitionally equal.
[code]
That compiles, and it is built into the kernel. The consequence, as I said in an earlier lecture, is that a proof carries no information beyond the fact that it exists. This is a choice, and it has a price, which I will state when I get to elimination.
### Two kinds of equality
Lean has two senses in which two things are "the same", and the difference matters.
*Definitional equality* is what the kernel can see by computation: unfolding definitions, applying a function to its argument, evaluating a recursor on a constructor. Two terms that are definitionally equal are interchangeable everywhere with no proof required. *Propositional equality* is the proposition `a = b`, which needs a proof like any other statement.
[code]
Both compile, because addition on the naturals is defined by recursion on the second argument, so `n + 0` computes to `n`. But the same fact with the arguments swapped does not:
[code]
For a variable `n`, `0 + n` is stuck: the recursion is on `n`, and `n` is unknown. The statement is true, but not by computation, and the proof needs induction. That is the first point of this lecture, in miniature: induction exists because some true statements cannot be reached by computing.
### Inductive types, recursors, and the motive
New data types are introduced by declaring their constructors. The natural numbers, in Lean's core library, are:
[code]
When you declare an inductive type, Lean generates a *recursor*, which is the only way to take a value of the type apart. This is the single most important thing to understand about how induction works in Lean, so here is the recursor for the naturals:
[code]
[code]
Read it slowly. The `motive` is a function from natural numbers to a sort. You choose it. It says what you want to produce for each `n`. Then the recursor demands two things: a value for the case `zero`, and a rule that turns a value for `n` into a value for `n + 1`. Given those, it hands back a value for *every* `t`.
If the motive returns a proposition, the recursor is the induction principle: `motive n` is "the statement holds for `n`", the zero case is the base case, the second argument is the inductive step, and the result is "the statement holds for all `t`". If the motive returns a type of data, the same recursor is a way of defining a function by recursion. In Lean these are one thing, and I find that clarifying: induction is not a special rule of logic added to arithmetic. It is what it means for the naturals to be generated by `zero` and `succ`, written as a typed term.
The recursor also computes. Applying it to `succ n` unfolds one step, and I can ask the kernel to confirm this on a small case:
[code]
That compiles. The function defined here doubles its argument by adding two at each step, and the kernel evaluated it at 3 to get 6.
### The restriction on large elimination
Now the price of proof irrelevance. The `motive` of `Nat.rec` may return any `Sort u`. The recursor for a *proposition*, such as `Or`, is more restricted:
[code]
[code]
The motive for `Or.rec` must land in `Prop`. The motive for `Eq.rec` may land in any sort. The rule, called the restriction on large elimination, is roughly this: a proposition can be eliminated into data only if it has at most one constructor, and every argument of that constructor is either itself a proof or appears in the result type. `Eq`, `And`, `False` and `Acc` qualify. `Or` (two constructors) and `Exists` (its witness is data that appears nowhere in the result) do not.
The reason is exactly proof irrelevance. If you could eliminate `Or` into `Bool`, you could write a function that returns `true` for a proof built with `Or.inl` and `false` for one built with `Or.inr`. But both are proofs of the same proposition, and the kernel treats any two such proofs as equal. Then `true` would equal `false`. Lean refuses:
[code]
Notice what this says about Lean's logic. A proof that something exists cannot be used to compute which thing. If you want the thing, you must put it in a `Type`, with `Σ` or a structure, not in `Prop` with `∃`. This is the formal version of the old distinction between knowing that a number exists and being able to name it.
## Part two: Church
### The simple theory of types
In 1940 Alonzo Church published "A formulation of the simple theory of types" in the *Journal of Symbolic Logic*. It is a simplification of what Whitehead and I did, and I mean that as praise. It begins from the λ-calculus, which Church had developed in the early 1930s as a notation for functions. Expressions are variables, applications `M N`, and abstractions `λx. M`. The basic rule is β-conversion: `(λx. M) N` equals `M` with `N` put in for `x`.
His types are built from two basic types and one operation. The basic types are `ι`, the type of individuals, and `o`, the type of truth values or propositions. If `α` and `β` are types, there is a type of functions from `β` to `α`, which Church wrote `(αβ)`. Nothing else is a type. Every expression of the language has exactly one type. A formula is just a term of type `o`. A predicate on individuals is a term of type `(oι)`, a function from individuals to propositions. Quantifiers are constants applied to λ-abstractions: the universal quantifier over type `α` is a constant `Π` of type `(o(oα))` applied to a predicate. Even the logical connectives are constants of function type, and λ is the only binding device.
The effect on my own work is plain to see. Whitehead and I had a clumsy apparatus of orders and types and the axiom of reducibility. Church dropped the orders. He took functions as primitive, used λ to form them, and kept only the simple hierarchy of types. That is the "simple" in the name. He added axioms of extensionality, an axiom of infinity, and, optionally, description and choice. The axiom of infinity, I should say, is a point on which the same criticism applies to us both: Whitehead and I needed an axiom of infinity for the natural numbers and treated it as a hypothesis, not as a theorem. In Lean, the naturals are declared as an inductive type, and infinity comes with the declaration.
### Henkin's general models
What do the types *mean*? The natural semantics takes `ι` to be some set, `o` to be the two truth values, and `(αβ)` to be the set of *all* functions from one domain to the other. These are standard models. By Gödel's incompleteness theorem, no effective proof system can be complete for them. In 1950 Leon Henkin published "Completeness in the theory of types" in the same journal and showed how to repair this. He allowed *general models*, in which the function domains need only contain enough functions to interpret every λ-term, not all functions. With that wider class, Church's system is sound and complete. Completeness, for a logic that talks about functions of functions, depends on what you take the models to be.
### Church and Lean
The relation between the two is close but not identity. What they share is the idea that logic and function-formation are one system, built on λ and a hierarchy of types, with β-conversion as the basic computation. Many proof assistants of the Church–Henkin tradition, such as Isabelle/HOL and the HOL family, are built on Church's system with refinements.
What differs is the following.
First, Church's types are *simple*. A type never depends on a term. Lean's types are *dependent*: `Vector α n` is a type that mentions the number `n`. Church cannot say it.
Second, Church's proofs are outside the system. A theorem is a formula derivable by his rules, and a derivation is a metatheoretic object. In Lean a proof is a term, and checking the proof is type-checking.
Third, in Church's system `o` is a type of truth values, and equality of propositions is governed by axioms of extensionality, whereas in Lean `Prop` is a sort whose inhabitants are propositions, each of which has proofs, and propositional extensionality is an axiom Lean adds.
Fourth, Church has no inductive types; arithmetic comes by way of an axiom of infinity. Lean has inductive types as primitive, with recursors that compute.
Fifth, Church's system is classical, while Lean's core is constructive, and classical reasoning enters through the axioms I listed earlier: propositional extensionality, `Quot.sound`, and `Classical.choice`.
### Curry–Howard
The bridge between the two is the correspondence that bears Curry's and Howard's names. Curry had observed, in the setting of combinatory logic, that the types of certain combinators look like axioms of implicational logic. William Howard, in a manuscript written in 1969 and circulated for a decade before it was published in 1980 in a volume for Curry, "The formulae-as-types notion of construction", extended the observation to intuitionistic natural deduction: propositions correspond to types, proofs to terms, implication to function type, and the simplification of a proof to the evaluation of a program. de Bruijn's Automath, in the same years, used similar ideas for checking mathematics.
In Lean this is not an analogy. An implication `p → q` is the function type, and a proof of it is a function. A proof of `∀ n, P n` is a function that takes an `n` and returns a proof of `P n`. Induction, which I explained above, is a recursor, and a proof by induction is a term built from `Nat.rec`. Church's λ-calculus supplies the notation and the evaluation rule. The dependent types supply the quantifiers.
## Part three: induction in Lean
### Structural induction on the naturals
Here is a function and a statement about it. `sumTo n` adds the numbers from 1 to `n`, and the claim is Gauss's: twice the sum is `n(n + 1)`.
[code]
The `induction` tactic applies the recursor with a motive it constructs from the goal. In the `zero` case the goal is the statement at `0`, which holds by computation. In the `succ` case you are given `ih`, the statement for `k`, and must prove it for `k + 1`. Here `simp only [sumTo]` unfolds the definition once and `nlinarith` closes the resulting nonlinear arithmetic using `ih`.
Now the fact that defeated `rfl` a few minutes ago: `0 + n = n`. By induction:
[code]
[code]
Look at the term: a function of `n` that applies a recursor. The tactic script was a way of writing this. `Nat.recAux` is a thin wrapper over `Nat.rec` that Lean's `induction` uses so that goals read `0` and `k + 1` and not `Nat.zero` and `Nat.succ k`; its type is the same as `Nat.rec`'s with those two spellings. You can write the proof directly, with the motive given explicitly, and see that it is the same thing:
[code]
The `motive := fun n => 0 + n = n` is the whole of the mathematical content: it says what is being proved for each `n`. Everything else is mechanical.
### A user-defined type and its own induction principle
Lists and trees show that induction is not special to numbers. Here is a binary tree, with the recursor Lean generates:
[code]
[code]
The second argument has *two* inductive hypotheses, one for each subtree. That is the shape of structural induction on trees: to prove a property of a tree, prove it for the empty tree, and prove that if it holds of both subtrees it holds of the tree built from them. Here I state that principle myself, as a theorem, derive it from the recursor, and then use it:
[code]
The theorem `ind` is the induction principle written out in the form a mathematician would state it, and it is a one-line consequence of the recursor. The first use passes it by name with `using BTree.ind`. The second uses Lean's own generated principle. Both work: the principle is a consequence of how the type was declared.
### Strong induction
Ordinary induction lets you assume the statement for `k` when proving it for `k + 1`. Strong induction lets you assume it for *every* smaller number. It is what you want when the argument reduces `n` to some unspecified smaller `m`. Here is the standard example, that every number at least 2 has a prime divisor. If `n` is prime, it is its own divisor. If not, it has a divisor `m` with `2 ≤ m < n`, and the hypothesis applies to `m`:
[code]
Strong induction is not an additional principle. It follows from ordinary induction with a cleverer motive: instead of "the statement holds for `n`", use "the statement holds for every `m` below `n`". Here is that derivation, which compiles:
[code]
The line `have key : ∀ n, ∀ m, m < n → P m` is the motive. Choosing it is the whole idea. This is what I mean when I say that the hard part of a proof by induction is not running the machinery but deciding what to prove by induction.
### Induction on a relation: rule induction
So far the induction has been on data. It can equally be on a *proof*, when a predicate is defined inductively. Here is evenness defined by two rules: zero is even, and if `n` is even then so is `n + 2`.
[code]
[code]
The motive now takes two arguments, the number *and the proof* that it is even. The induction principle says: to prove something about every `n` and every proof that `n` is even, prove it for the base rule, and prove that it is preserved by the second rule. This is rule induction, and it is exactly the principle I used informally whenever I defined a class "to be the smallest class closed under such-and-such operations". Here are four uses:
[code]
The first is ordinary induction on a number, constructing a proof. The second and third induct on the *proof* `h : Ev n`. The fourth is not induction at all but *inversion*: `cases h` asks which rules could have produced a proof of `Ev 1`, finds that neither can, and closes the goal. Inversion is possible because the recursor for `Ev` covers all the ways a proof can be built. It is also an example of the restriction I described: `Ev` lives in `Prop`, so these arguments prove *facts about* evenness, but you cannot use a proof of `Ev n` to compute anything.
### Well-founded recursion and mutual recursion
Not every recursion peels off one constructor. Euclid's algorithm calls itself on `b % a`, which is smaller than `a` but not a sub-term of anything. Lean accepts such definitions if you say what decreases and prove that it does. The tool is `termination_by`:
[code]
Behind this is well-founded recursion, which rests on an inductively defined predicate `Acc`, "accessible", whose recursor lets you recurse along any relation with no infinite descending chain. It has a price. A function defined this way does not compute by `rfl`:
[code]
`decide` also fails on it, with a message that reduction got stuck. `simp [gcd']` succeeds, because it unfolds by the equations Lean proves from the definition. Structural recursion computes; a well-founded definition carries a termination proof, and in my test Lean did not reduce it by computation. That is a real limit on what definitional equality can see.
What you get in return is a *functional induction principle*, generated from the shape of the recursion:
[code]
[code]
It has one case for each branch of the definition, with the induction hypothesis exactly where the recursive call was. Using it, we can show our function agrees with Mathlib's:
[code]
Mutual recursion is simpler to state. Two functions each defined in terms of the other:
[code]
### The lesson of `generalizing`
The last example is the most practical, because it is where almost everyone gets stuck at first. Reversing a list with an accumulator:
[code]
The claim is that `revAux l acc` is `l.reverse ++ acc`. The obvious attempt is to induct on `l`:
[code]
Look at the stuck goal. The function calls itself with a *different* accumulator, `x :: acc`, but the hypothesis `ih` is about the original `acc`. The induction hypothesis is too weak, because `acc` was fixed before the induction began. The cure is to let `acc` vary, so that the motive quantifies over it:
[code]
With `generalizing acc` the motive becomes "for every `acc`, `revAux xs acc = xs.reverse ++ acc`", and `ih` applies to `x :: acc`. This is the lesson I gave in the previous lecture for the square root of two, now with a concrete case. The error message is not an obstacle but a diagnosis: the goal that remains is the statement you needed to have proved all along.
## Part four: a short history
I will give this in order, and say where I am unsure.
**1903.** In *The Principles of Mathematics*, Appendix B, "The Doctrine of Types", I proposed that entities be sorted into types and that a propositional function be applicable only to arguments of the right type. This was a response to the contradiction I had found about the class of all classes that are not members of themselves. I offered it tentatively. I did not think it settled the matter, and I was right not to. Nothing in it resembles Lean's type theory beyond the idea that sorting by type can block the contradiction.
**1908.** In "Mathematical logic as based on the theory of types", I gave a more elaborate system, the *ramified* theory, in which propositions and functions have orders as well as types, motivated by the paradoxes of definition and by a fear of what I called vicious circles. To recover ordinary mathematics from it I needed the *axiom of reducibility*, which says that every function of a higher order is equivalent to one of the lowest order. I was wrong to rely on this. It is not a truth of logic. It is a device that cancels the restriction I had just imposed, and I had no independent reason to believe it. In the second edition of *Principia* I tried to reduce my dependence on it, with partial success at best. Gödel later found a flaw in an argument I gave in that edition's Appendix B.
**1925 and 1926.** Frank Ramsey, in a paper read in 1925 and published in 1926, argued that the logical paradoxes and the semantic paradoxes should be separated, and that the ramification existed to meet the second kind. If so, it could be dropped for mathematics. Leon Chwistek had made a similar observation, which the historians credit as prior. What remained was the simple hierarchy: individuals, classes of individuals, classes of classes, and so on. Once the ramified hierarchy is abandoned, the axiom of reducibility has nothing to do, and one can accept impredicative definitions from the start. This was a correction of my own work, and a good one.
**1930s.** Church introduced the λ-calculus. As I understand it, the version he intended as a foundation for logic was shown inconsistent by his students Kleene and Rosser in 1935, and the consistent core is the pure calculus of functions.
**1940.** Church's simple theory of types, as described above.
**1950.** Henkin's completeness theorem for general models.
**1958.** Kurt Gödel published an interpretation of arithmetic that uses what is now called *Gödel's system T*: a system of functions of finite type with a recursor at every type. Lean's `Nat.rec` is a relative of that recursor, extended so that the result type may depend on the argument, which is what the `motive` does.
**1969, published 1980.** Howard's formulae-as-types manuscript.
**1971 and 1972.** Per Martin-Löf wrote "A theory of types" in 1971, a dependent type theory in which there was a type of all types, `Type : Type`. Jean-Yves Girard showed that this system is inconsistent; the paradox that bears his name is a form of Burali-Forti's. In 1972 Martin-Löf wrote an "intuitionistic theory of types" that is *predicative*, with a universe of small types and no type of all types. A further predicative version was presented at Logic Colloquium '73 and published in 1975. The consistent repair was, once more, a ladder of levels.
**1985 to 1988.** Thierry Coquand and Gérard Huet developed the *Calculus of Constructions*, a higher-order dependent type theory with a type of propositions `Prop` and a type `Type` above it, with `Prop` impredicative. It is the source of Lean's `Prop`. Their paper "The Calculus of Constructions" appeared in *Information and Computation* in 1988.
**1988 to 1990.** Coquand and Christine Paulin-Mohring, in "Inductively defined types", presented at COLOG-88 and published in 1990, extended Church's simple type theory, as they put it, with inductive types and derived their recursion and induction principles uniformly. The combined system is usually called the Calculus of Inductive Constructions. This is where the recursors I showed above come from.
**2013 onward.** Leonardo de Moura began the Lean project at Microsoft Research in 2013, as an interactive theorem prover based on the Calculus of Inductive Constructions. The first release, Lean 0.1, was in 2014. Lean 4, a reimplementation of the system in Lean itself, was made public in 2021, with an official 4.0.0 release in 2023. Mathlib began in 2017 on Lean 3 and was later moved to Lean 4.
Two observations. The line from my work to Lean's is real but indirect. The idea of types comes from me; the simplification and the use of λ from Ramsey, Chwistek and Church; dependent types, proofs as terms and inductive types from Curry and Howard's observation, Martin-Löf, and Coquand and his colleagues. And the history is a history of corrections. Types were invented to avoid a contradiction, made too elaborate, simplified, extended until inconsistent, repaired, and extended again. Nobody got it right at the first attempt, and that includes me.
## What I would keep
Lean answers one question, whether a statement follows from its axioms, and tonight's account shows what that answer rests on: a few rules for forming types and terms; a handful of axioms; a recursor for each inductive type, which gives both definition by recursion and proof by induction; and a restriction on elimination from `Prop` that keeps proof irrelevance consistent with computation.
Most of the working mathematician's induction is, as I showed, a choice of motive. In the odd numbers it was the sum; in strong induction it was "all smaller than `n`"; in the list reversal it was "for every accumulator". The kernel checks the choice and does not make it. I think that is the right division. I once believed that the foundations were secured, and said so with more confidence than I had grounds for. The foundations of Lean have been secured by a different method: by many people finding the faults, and by a small kernel that anyone may re-implement and check.
*End of lecture.*
