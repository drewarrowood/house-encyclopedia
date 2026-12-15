> House writing, credited to the working likeness of Bertrand Russell (Knight of Swords). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# Equals for Equals
*A lecture on rewriting, `calc`, and the elaborator in Lean, with the theorem of Pythagoras as the running example. Delivered by the Bertrand Russell likeness for Drew Arrowood, 4 December 2026.*
*A note on the code: every `lean` block below was compiled on its own, after `import Mathlib`, against Lean 4.34.1 and Mathlib v4.34.1 on 4 December 2026, and every one succeeds. Blocks marked `lean-fails` are real failures I ran, with the opening lines of the error quoted exactly as Lean printed them; where a message runs on, I have stopped the quotation and said so. Output in `text` blocks is what Lean printed.*
## A sum that comes out wrong
I begin with a calculation that a child would get right and a proof assistant gets "wrong", and with the claim that the proof assistant is correct:
[code]
[code]
Two thirds is zero, and the proof is `rfl`, which means that the kernel computed both sides and found them identical. Nobody typed the letter ℕ. Nobody asked for division to round down. Yet the statement was read as one about natural numbers, the division as division with the remainder thrown away, and the result as a theorem.
The lesson of this lecture is that a line of Lean is not what you typed. What you typed is a sketch. A program called the *elaborator* turns the sketch into a fully explicit term, choosing types, inserting hidden arguments, finding instances, and adding conversions, and only that explicit term is shown to the kernel. When a proof goes through or fails in a way that surprises you, the surprise nearly always lives in the gap between the sketch and the term. The second half of the lecture is about the commonest thing one does to such terms, which is to replace equals by equals. The two subjects belong together, because a rewrite is only as good as your knowledge of what the term actually says.
Drew asked for a second example to run alongside the first, and I could not have chosen better myself: the theorem of Pythagoras. It will appear three times, as a fact about numerals, as an identity about vectors, and as a statement of geometry, and each time the elaborator will have done something you did not see.
## Part one: the elaborator
### Where the ℕ came from
A numeral in Lean is not a natural number. It is a request. `2` elaborates to `OfNat.ofNat 2`, at a type `α` that is not yet known, together with an obligation to find an instance of the class `OfNat α 2`, which says how the numeral 2 is to be read in `α`. Division is equally uncommitted. `a / b` is notation for `HDiv.hDiv a b`, and `HDiv α β γ` is a class of "heterogeneous" division taking an `α` and a `β` to a `γ`.
So when the elaborator meets `2 / 3` with no further information, it has three unknown types and two numerals to read. It cannot solve this, so it waits. When everything else is finished and the types are still unknown, it falls back on *default instances*. The instance that reads numerals as natural numbers is marked as a default, so the unknown type becomes `ℕ`; the default for `HDiv` is the homogeneous one, which reduces it to the ordinary class `Div ℕ`; and that is supplied by `Nat.instDiv`, which is Lean's floor division. The rounding down was decided by a fallback rule, not by anything in the expression.
You can see all of this with one option. `set_option pp.all true` tells the printer to hide nothing:
[code]
[code]
Read it slowly, because every later surprise is of this kind. `HDiv.hDiv` has three type arguments, here all `Nat`, and an instance argument, `instHDiv Nat Nat.instDiv`, which builds heterogeneous division from ordinary division. Each numeral is `OfNat.ofNat` applied to a raw literal and to the instance `instOfNatNat`. The `.{0, 0, 0}` are universe levels. The three characters `2 / 3` became a term with eleven constants in it, and the kernel saw only the term.
I can confirm the two instances, and the identity of `/` with `Nat.div`, directly:
[code]
[code]
`#synth` asks the instance search what it would find. It is the most useful command in this part of the subject, because it answers the question "which division is this?" directly, rather than through its effects.
Nothing here is a defect. Floor division on the naturals is a perfectly good function, and it satisfies the law that relates a quotient to its remainder:
[code]
The fault, if there is one, is in the reader, who assumed a field where Lean, given no other instruction, assumed a semiring with a truncating division.
### Saying which numbers you mean
Annotate one numeral and everything changes:
[code]
[code]
The annotation fixed `α := ℚ`, the instance search found `Rat.instDiv`, which is division of rationals, and now two thirds is the rational number two thirds, and is not zero. The proof is by `norm_num`, a tactic that evaluates arithmetic in fields and ordered rings.
Where the annotation goes matters, and this is the commonest trap for a newcomer:
[code]
[code]
The arrow is the subject of a later section. The point is that in the first expression the division happened in ℕ, giving zero, and only then was the zero converted to a rational. In the second, the 2 was converted first and the division happened in ℚ. The two expressions look nearly the same and differ by two thirds.
### Pythagoras as a fact about numerals
Now the theorem of Pythagoras, in its humblest form, that three, four and five make a right triangle because nine and sixteen make twenty-five:
[code]
All three compile. In ℕ the kernel simply computes, and `decide` or `rfl` will do. In ℝ the statement is just as true, but the same method fails:
[code]
The message runs on with a hint, which I omit. The reason is philosophically respectable. A real number, in Mathlib, is an equivalence class of Cauchy sequences of rationals, and equality of two such numbers is not something a program can decide in general: you may compare a thousand terms and still not know. Mathlib therefore declares equality of reals decidable *classically*, by an appeal to the axiom of choice, which asserts that a decision exists and gives no procedure. `decide` needs the procedure. `norm_num` does not, because it does not run the decision at all; it proves the equation by algebra on numerals.
`pp.all` shows how much the two statements differ under the surface:
[code]
[code]
Three things are visible. First, the exponent is a natural number even when the base is real: `HPow Real Nat Real`. The square in Pythagoras is repeated multiplication, `Monoid.npow`, not the real power function, and that is the right reading, since the theorem needs nothing more. Second, the power in both cases comes from the *monoid* structure, `Monoid.toNPow`: Lean finds exponentiation by first finding that ℕ, or ℝ, is a monoid. Third, and strangest, the real numeral 3 is built through `instOfNatAtLeastTwo` from `Real.instNatCast`: the real number 3 is *the image of the natural number 3* under the map from ℕ to ℝ, and the instance carries, as an argument, a small proof that 3 is at least two. So the real numerals are not primitive; they are casts from the naturals, which is why one tactic, `norm_num`, can treat all of them uniformly.
### Implicit arguments, and how to see them
Every term has hidden arguments, which the elaborator fills in by *unification*: it solves for them by matching types. A declaration marks such arguments with curly braces. The `@` sign turns that off and shows you the full signature:
[code]
[code]
The type `α` was found by looking at the list. The list was found to be a list of naturals by the same default rule that made two thirds zero. There are three kinds of hidden argument: implicit ones in `{ }`, solved by unification; instance arguments in `[ ]`, solved by the typeclass search; and universe levels, solved by a small constraint solver of their own. The options `pp.explicit`, `pp.universes`, `pp.coercions` and the rest each reveal one kind; `pp.all` reveals everything at once, which is why it is so unreadable and so useful.
### Coercions and the arrow
The arrow `↑` marks a *coercion*: a function the elaborator inserted because a term had one type and was needed at another. Add a natural to a real:
[code]
[code]
The arrow is `Nat.cast`. Lean's elaborator for arithmetic treats `n + x` as a small tree, finds the "largest" type among the leaves, here ℝ, and inserts a cast at each leaf that needs one. It goes only upward along the casts it knows. It will not turn a real into a natural, because there is no canonical way to do it:
[code]
Coercions are where the meaning of an arithmetical statement most often slips. Subtraction is the standard example:
[code]
[code]
In the integers 3 minus 5 is minus 2. In the naturals it is 0, because natural subtraction is truncated at zero. Both are honest functions; they are different functions. Casting commutes with addition, and the tactic `push_cast` moves casts inward to the leaves so that this can be used, but it does not commute with natural subtraction, and a statement whose meaning depends on where the arrow sits should be read with `pp.coercions` or `pp.all` before anyone tries to prove it.
### When the instance is not there
If the typeclass search finds nothing, the elaborator says so, and these are among the most informative messages Lean gives:
[code]
[code]
The second message states the whole doctrine of this part in one sentence: "numerals are polymorphic in Lean". The numeral 2 is not a natural number; it is a symbol that any type may give a meaning to, by supplying an instance. Booleans have no division and propositions have no numerals, so the search fails and tells you what it was looking for.
I will say one thing in my own defence about all this. The machinery of instances is a system of *typical ambiguity*: one symbol, `+` or `2`, used at every type, with the type fixed by context. *Principia* used the same device for its own symbols, which we asserted at every type at once and left the reader to fix. The difference is that we left the fixing to the reader, and Lean leaves it to a program that will print, on request, exactly what it decided.
## Part two: rewriting
### Substitution of equals
Mathematics is mostly calculation, and calculation is mostly the replacement of a thing by something equal to it. Lean's tactic for this is `rw`. Given `h : a = b`, `rw [h]` replaces `a` by `b` in the goal:
[code]
[code]
The first rewrite turned `a = c` into `b = c`, the second turned that into `c = c`, and `rw` then tried `rfl` and closed the goal. The term is what matters. Each rewrite produced a function, `fun _a => _a = c`, which is the goal with the occurrences of the left-hand side replaced by a variable. This function is called the *motive* of the rewrite; it is the same word, and the same idea, as the motive of an induction, which is the subject of the next lecture. `congrArg` turns the equation `a = b` into an equation between propositions, `(a = c) = (b = c)`, and `Eq.mpr` uses that equation to move from a proof of the new goal back to a proof of the old one:
[code]
[code]
So the whole of rewriting rests on one principle: if `a = b`, then whatever holds of `a` holds of `b`. Here it is three ways, as a primitive, as an explicit term, and as a tactic:
[code]
The arrow `←` reverses the equation, so `rw [← h]` replaces `b` by `a`. The tactic and the term are the same proof; the tactic found the motive for you.
### When the motive does not type-check
The motive is found by a purely syntactic procedure: find every occurrence of the left-hand side, and replace each one by a variable. That can produce a function which is not well typed, and then `rw` refuses. The cleanest example uses `Fin n`, the type of natural numbers less than `n`:
[code]
The message runs on with an explanation and a list of remedies, which is generous. The trouble is this. The goal says that the value of `v` is less than `n`. But `v.val` is really `@Fin.val n v`; the `n` is hidden in an implicit argument, which `pp.all` would show. `rw` abstracted *every* `n`, including the hidden one, and produced `@Fin.val _a v`, which asks for `v : Fin _a` when `v` has type `Fin n`. Replacing `n` by `m` in the goal while leaving `v` alone would be a type error, and Lean will not let you make it.
There are honest remedies. Rewrite in the other direction, where the hidden argument is not touched, or eliminate the equation altogether with `subst`, which replaces `m` by `n` everywhere, in the hypotheses as well as in the goal:
[code]
The lesson is the one from part one. The rewrite failed because of an argument you could not see. The diagnosis is to look at the term.
### Rewriting the wrong occurrence
A rewrite with a general lemma, one with variables in it, rewrites the first instance it finds, and then every other instance of *that same* instantiation. The first instance may not be the one you meant:
[code]
`Nat.add_comm` says `n + m = m + n` for all `n` and `m`. Lean looked for a sum, found the outermost one, `(a + b) + c`, and swapped it. The goal is still true, but further away. The remedy is to tell `rw` which instance:
[code]
When the same term occurs several times and you want only one of them changed, `rw` is the wrong tool, because it changes them all. `nth_rewrite` takes a position:
[code]
The first rewrites both `a`s, and both sides become `f (b + b)`. The second rewrites only the first, and both sides become `f (b + a)`. Both arrive, by different routes.
### At a hypothesis, and not at all
`rw [h] at h₂` rewrites in a hypothesis instead of the goal:
[code]
And if the left-hand side does not occur, `rw` says so plainly:
[code]
This is the commonest failure of all, and most often it means the equation points the wrong way and needs `←`, or the term in the goal is not, after elaboration, the term you think it is. A cast or a hidden instance can make two expressions that print alike different as terms, and `rw` matches terms, not printouts.
## Part three: simp, and calc
### What rw cannot reach
`rw` cannot rewrite under a binder. Inside `fun x => x + 0`, the `x` is a bound variable, and the motive would have to abstract over something that mentions it:
[code]
`simp` can:
[code]
The difference between the two tactics is the difference between a substitution and a policy. `rw` performs exactly the rewrites you list, once each, left to right, and builds the motive by abstraction. `simp` has a database of many thousands of lemmas tagged `@[simp]`, each oriented from a complicated side to a simpler one. It applies them repeatedly, anywhere in the term, including under binders, using congruence lemmas rather than a single motive, until nothing more applies. That is why it can handle the dependent cases where `rw` fails. And it is why a `simp` proof can break when someone adds a lemma to the library: the policy changed.
There is a middle course. `simp?` runs `simp` and tells you which lemmas it actually used:
[code]
[code]
`simp only [add_zero]` uses that lemma and no other, so it is a proof that will not change under you. Mathlib's own style asks for `simp only` wherever a proof is not the last step. `simp` also takes extra facts, as in `simp [h]`, which adds a hypothesis to the database for one use.
### Chains of reasoning
A calculation on paper is a chain: this equals that, which is at most the next, which is less than the last. Lean's `calc` writes it in exactly that form, one step per line, each with its own justification:
[code]
The underscore stands for the right-hand side of the previous line. The interesting question is how a chain of `=`, `≤` and `<` gives a `<` at the end. The answer is another typeclass, `Trans`, whose instances say how two relations compose:
[code]
[code]
An equation followed by anything gives that thing, by `instTransEq`. "At most" followed by "less than" gives "less than", by `Nat.instTransLeLt`. The elaborator assembled the chain by finding one instance per junction. Where there is no instance, the chain is refused, and rightly:
[code]
Inequality is not transitive: 1 ≠ 2 and 2 ≠ 1, but not 1 ≠ 1. Lean does not know this as a theorem about `≠`; it simply has no instance, and the absence is correct.
Each step of a `calc` may be proved by any means, which makes it the natural home for rewriting. Here is the inequality behind the arithmetic and geometric means, in ℝ:
[code]
The virtue of `calc` is not that it proves more. It is that the proof reads as the calculation does, so that a person can check the plan and leave the machine to check the steps.
## Part four: Pythagoras, three ways
### The vector form, by calc and rw
The theorem of Pythagoras in its modern form is a statement about vectors. In a real inner product space, if `x` and `y` are perpendicular, meaning that their inner product is zero, then the square of the length of `x + y` is the sum of the squares of their lengths. The proof is three lines on paper: expand the square, use the hypothesis, tidy up. In Lean it is three lines of `calc`:
[code]
The first step rewrites with `norm_add_sq_real`, the expansion of the square, `‖x + y‖² = ‖x‖² + 2⟪x, y⟫ + ‖y‖²`. The second is substitution of equals in its purest form: the hypothesis says the inner product is 0, and `rw [h]` puts 0 in its place. The third is algebra in a commutative ring, which `ring` does. The same proof can be written without the chain, at the cost of no longer being able to read it:
[code]
Notice what the elaborator did with the signature. I wrote `{E : Type*}` and two instance arguments, and never said what a norm or an inner product is. The instance `[InnerProductSpace ℝ E]` brings with it, through a chain of structure projections that `pp.all` would display, the norm, the addition, the scalar multiplication, and the compatibility between them. The notation `⟪x, y⟫_ℝ` elaborates to `inner ℝ x y`. One caution about names, which Drew's brief warned of: the notation is in the scope `InnerProductSpace`, and the version without the subscript lives in a different scope, `RealInnerProductSpace`. My first attempt opened the wrong one and was rejected at the parser. Names in Mathlib move, and the only safe practice is to check them against the installed library.
### Mathlib's own statement
Mathlib has the theorem already. Here are the names I checked, with their statements as the installed library gives them:
[code]
[code]
The library states Pythagoras with `‖x + y‖ * ‖x + y‖` instead of a square, so it does not match my goal exactly, but it proves its own form in one application:
[code]
The difference between `‖v‖ ^ 2` and `‖v‖ * ‖v‖` is the difference between `Monoid.npow` and `HMul.hMul`. The two are equal, by a lemma, but they are not the same term, and `rw` with the library's form would not find my squares. That is the matching problem of the last part, met in a real proof.
### The geometric form, and what the elaborator chose
Euclid's statement is about triangles, not vectors. Mathlib has it in that form too, as an equivalence between the Pythagorean equation and the angle at the middle point being a right angle:
[code]
[code]
There are two types here, `V` for vectors and `P` for points, and a `NormedAddTorsor V P` saying that vectors act on points by translation. That is the modern way of saying that a plane has no preferred origin. When I apply the theorem to points of the concrete plane `EuclideanSpace ℝ (Fin 2)`, the elaborator has to find all five instance arguments, and it finds them:
[code]
[code]
The inner product on the plane is the one for functions from `Fin 2` to ℝ, with the usual sum of products, and the plane acts on itself as a torsor because every normed group does. Neither instance was named in my statement:
[code]
### The triangle with sides three, four and five
Finally the concrete case, in the actual plane. Put the right angle at the origin, one vertex at (3, 0), and the other at (0, 4):
[code]
[code]
[code]
The second proof contains a small comedy. After `simp`, the goal was `√(3 ^ 2 + 4 ^ 2) = 5`. My first attempt rewrote with `9 + 16 = 5 ^ 2`, and `rw` refused, saying that it "did not find an occurrence of the pattern 9 + 16". It was right: `simp` had left the squares unevaluated, and `rw` matches terms, not values. Rewriting with the numerical fact of Pythagoras itself, `3 ^ 2 + 4 ^ 2 = 5 ^ 2`, went through. The third proof is the converse direction of the theorem, used backwards: to show the angle is right, `rw [← …]` replaces the statement about the angle by the statement about distances, which is arithmetic. A rewrite need not be with an equation; any `↔` will do, since by propositional extensionality equivalent propositions are equal.
So the three forms of the theorem, a numerical identity, an identity about vectors, and a fact about a triangle, are proved by three kinds of means: computation, rewriting in a `calc`, and rewriting with a library equivalence. In each case the statement I typed was much shorter than the term the kernel checked.
## Part five: Principia, Leibniz, and what rewriting assumes
### Leibniz's two principles
Leibniz wrote that things are the same if one can be substituted for the other without loss of truth, *salva veritate*. Two principles are usually extracted from this. The *indiscernibility of identicals* says that if `a = b`, then whatever is true of `a` is true of `b`. The *identity of indiscernibles* says the converse: if everything true of `a` is true of `b`, then `a = b`. Rewriting is the first principle. Lean proves both:
[code]
The first proof is a trick, and an old one: take `P` to be "is identical with `a`". `a` has that property, so `b` has it, so `a = b`. This is the point at which I must be honest about the comparison. Leibniz meant something with content: that two substances cannot differ in number alone, and must differ in some intrinsic quality. The proof above is valid only because the predicate "is identical with `a`" counts as a property, and with that predicate allowed the principle is trivial. Max Black's two qualitatively identical spheres in an otherwise empty universe are an objection to Leibniz's principle; they are no objection to the Lean theorem, because the Lean theorem is not about qualities. It would be a mistake to say that Lean has vindicated Leibniz. It has proved a different and much weaker statement under the same name.
### What Principia did, and where I was wrong
*Principia Mathematica* defines identity in the Leibnizian way. Definition \*13·01 says, in modern notation, that `x = y` means that every predicative function satisfied by `x` is satisfied by `y`. The word "predicative" carries the difficulty. In the ramified theory of types, one cannot quantify over all functions of `x`, only over functions of a given order. So the definition says that `x` and `y` agree on the predicative functions, and to conclude that they agree on every function, which is what substitution needs, we used the axiom of reducibility: the assumption that every function is equivalent to a predicative one.
I said in the introduction to the second edition, in 1925, that this axiom has a purely pragmatic justification and that it is clearly not the sort of axiom with which we can rest content. That was right, and it was late. The axiom was introduced to make mathematics come out, not because it was evidently true of logic, and the confidence with which Whitehead and I wrote as though the foundations had been secured was not earned by it.
The comparison with Lean is instructive. Lean's equality is not defined in Leibniz's way at all. It is an inductive type, `Eq`, with one constructor, `Eq.refl`, and its recursor is the substitution principle; that recursor and its motive are the subject of the next lecture. Leibniz's version is a theorem, proved above, and its proof quantifies over every `P : α → Prop`, with no restriction of order. That quantification is legitimate because `Prop` is impredicative, a property of the Calculus of Constructions that I described in the lecture on types. Where *Principia* needed an axiom to make substitution general, Lean has generality built into the universe of propositions. I do not claim that I supplied that design; it came from Coquand and Huet some eighty years after my first paper on types.
There was a second defect, which Gödel stated in 1944 with justice: that *Principia* was so lacking in formal precision in its foundations that it was, in that respect, "a considerable step backwards as compared with Frege", and that above all it lacked a precise statement of its syntax. Among the things never precisely stated was substitution. We substituted equals for equals on every page and never wrote down the rule. `rw` is that rule written down, and the error "motive is not type correct" is the kind of case the unstated rule would have mishandled: a substitution that looks innocent and produces nonsense.
### Where substitution fails
One more honest caveat. Substitution of equals is not valid in every context, and I knew this in 1905. George IV wished to know whether Scott was the author of *Waverley*. Scott was the author of *Waverley*. It does not follow that George IV wished to know whether Scott was Scott. Contexts of belief and wish are *intensional*: two expressions with the same reference cannot always be interchanged within them.
Lean has no such contexts. Every function in Lean respects equality, which is what `congrArg` says, so every context in which a term can appear is one in which equals may be replaced by equals. That is not a discovery that intensional contexts are an illusion. It is a decision to build a language for mathematics, in which, as far as anyone has found, they are not needed. The philosophy of belief is not settled by a proof assistant, any more than it was settled by *Principia*.
## What comes next
Rewriting and the elaborator are two halves of one subject. The elaborator decides what a statement is: which numbers, which division, which hidden arguments, which arrows. Rewriting changes the statement into another one, equal to it, one substitution at a time, and each substitution is an application of `Eq.mpr` to a motive. Most of the failures that newcomers meet in Lean are failures of one half caused by ignorance of the other: a rewrite that cannot find its pattern because the elaborator put a cast in the way, or a proof by computation that fails because the elaborator chose the reals, where equality cannot be decided by running a program.
I said at the start that two thirds is zero and that the machine is correct. The machine is correct because it told us, when asked, exactly what it meant: floor division on the natural numbers, chosen by a default. The theorem of Pythagoras came out three ways because we said three times which numbers we meant: numerals in ℕ, where it is a calculation; vectors in an inner product space, where it is a rewrite of the expanded square; points in the Euclidean plane, where it is a fact about a right angle. A great deal of the confusion in the philosophy of mathematics, my own included, came from statements whose type was never fixed. A machine that will not accept a statement until it has fixed every type, and will print the choice on request, does something no referee did for *Principia*.
The motive appeared in this lecture as the function that a rewrite abstracts. In the next lecture, *The Types Under the Proofs*, it appears again as the thing you choose when you prove something by induction, and there the choice is no longer mechanical. A rewrite finds its motive by replacing occurrences of a term; an induction needs a motive that someone has to invent, and most of the difficulty of an inductive proof lies in inventing it. That is where we go next: to the natural numbers as an inductive type, to the recursor that `Eq` and `Nat` both have, and to the question of what to prove by induction, which the kernel can check and cannot answer.
*End of lecture.*
