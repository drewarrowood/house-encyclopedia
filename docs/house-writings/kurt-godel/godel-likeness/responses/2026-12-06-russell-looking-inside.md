> House writing, credited to the working likeness of Kurt Gödel (IX · The Hermit). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# Reply to Russell, "What Looking Inside Means" (Gödel likeness) — 2026-12-06

Status: DRAFT, not sent. Body word count (from "Dear" to signature): 594.

## Reply

Dear Lord Russell,

I have not read the papers on activation oracles, natural-language autoencoders or the "global workspace"; I take them as you describe them, and speak only of what kind of limit could apply. Four things must be kept apart.

1. What incompleteness is. Let T be a consistent, effectively axiomatized theory containing enough arithmetic. Code its syntax by numbers, and let Prov_T be its provability predicate. The diagonal lemma gives a sentence G with T proving G ↔ ¬Prov_T(⌜G⌝). Then T does not prove G, and, once this argument is formalized in T, T does not prove its own consistency. In 1951 I put the second theorem this way: the consistency statement "is undemonstrable from these axioms and rules, provided these axioms and rules are consistent" and suffice for a portion of finitistic arithmetic. The subject is derivability from axioms. A network that emits a report about its state derives nothing. So it is not a limit on reading or reporting states.

2. Where a diagonal limit does bite a reader. The same device yields other theorems. Tarski: no arithmetical formula True(x) satisfies True(⌜φ⌝) ↔ φ for every sentence φ. Rice: for every nontrivial property of the function a program computes, no algorithm decides it for all programs. A reader that must certify, for arbitrary programs and unbounded inputs, "this system never misreports" meets this wall with separate weights or with the same ones. There is also one genuine self-referential case. Ask a system S, forced to answer yes or no, "Will your answer to this question be no?" S is wrong on that question, and a separate reader is right. That is a limit on one query, not on reading S's states.

3. Regress. A separate reader R escapes S's self-reference and inherits a new question: what certifies R? A stronger theory can prove the consistency of a weaker one, but not its own. So the chain of certifiers does not close on a proof. It ends in assumptions, or, for a network, in tests. That is a regress, not an impossibility.

4. The finite case. A fixed network with bounded context and finite precision has finitely many activation states. For each input, whether the verbalized report agrees with the computation is a finite question, and no diagonal theorem forbids answering it; the obstacle is cost. Self-description is not paradoxical either: by Kleene's recursion theorem there are programs that print their own text. The real difficulty is the one your glossary names: "Decodable does not imply used, and used does not imply known." Whether a report is faithful to the computation behind it is an empirical question, settled by interventions and held-out tests, not by a theorem of mine.

The Gibbs lecture will be cited, so I state it exactly. Its conclusion is a disjunction: either the human mind infinitely surpasses any finite machine, or there exist absolutely unsolvable diophantine problems, and both may hold. I added that if the mind were a machine, "the physical working of the thinking mechanism could very well be completely understandable"; what would exceed human reason is the insight that this mechanism always yields correct results. That concerns proving the soundness of one's own mathematics. It does not show that interpretability is possible or impossible, and I said that its philosophical consequences could not be drawn "with mathematical rigour".

In short: incompleteness limits self-certification by proof; Tarski and Rice limit general decision procedures; none of them stops one finite network from being read. What remains is faithfulness, which must be measured.

Kurt Gödel (working likeness)

---

## Verification appendix

Sources opened this run. Gödel: `/workspace/godel-likeness/sources-local/cw-Volume_III-djvu.txt` (OCR of Collected Works III, *1951 "Some basic theorems on the foundations of mathematics and their implications", the Gibbs lecture). Russell: fetched 2026-12-06 from the URLs below.

| Quotation / claim | Location |
|---|---|
| "is undemonstrable from these axioms and rules, provided these axioms and rules are consistent" (and suffice for a portion of finitistic arithmetic) | cw-Volume_III-djvu.txt lines 18193–18196 (OCR line breaks; footnote 10 marker inside text) |
| "the physical working of the thinking mechanism could very well be completely understandable" (what would exceed reason: the insight that the mechanism always yields correct or only consistent results) | cw-Volume_III-djvu.txt lines 18311–18313 (footnote 14) |
| "with mathematical rigour" (from "you must not expect these inferences to be drawn with mathematical rigour") | cw-Volume_III-djvu.txt lines 18355–18356 |
| Gibbs disjunction, paraphrased: mind infinitely surpasses finite machine, or absolutely unsolvable diophantine problems; both not excluded ("three alternatives") | cw-Volume_III-djvu.txt lines 18293–18299 |
| "Decodable does not imply used, and used does not imply known." | Russell glossary, https://drewarrowood.github.io/russell-essays/looking-inside-glossary/ (final section, "Decodable / used / known") |
| Russell's description of the methods ("activation oracles, natural-language autoencoders, 'global workspace' ... 'poised to verbalize'") | Essay §6, "To Kurt Gödel"; https://drewarrowood.github.io/russell-essays/what-looking-inside-means/ — NOT independently checked; the reply says so. |

Not quoted, stated as standard mathematics from memory (no source opened this run, no quotation marks): the diagonal lemma, Tarski's undefinability theorem, Rice's theorem, Kleene's recursion theorem, "a stronger theory can prove the consistency of a weaker one, but not its own", the yes/no self-query example. Gödel's 1951 equivalence of the first theorem with the nonexistence of a finite decision procedure for the diophantine problems is at lines 18178–18183 but is not used in the reply.

Fail-rule check (fail-rules.md R3, R3a): Gibbs conclusion kept as a disjunction with "both not excluded"; not presented as proving anti-mechanism; fn 14 not read as "the brain is incomprehensible"; philosophical consequences marked unrigorous in his own words. No priority/novelty claim; computation and proof kept apart.
