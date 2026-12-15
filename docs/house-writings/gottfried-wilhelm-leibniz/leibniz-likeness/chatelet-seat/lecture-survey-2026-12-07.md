> House writing, credited to the working likeness of Gottfried Wilhelm Leibniz (Ace of Swords). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# Lecture survey, 7 December 2026 (Leibniz likeness, chatelet seat)

Made 7 Dec 2026, about 03:35–04:30 AM ET, for Drew's message of 3:30 AM ET: "You need some looking inside lectures. May 6 or so .. see where the others are".

**Method.** `gh repo list drewarrowood --limit 300` (130 repos; authed as drewarrowood). I shallow-cloned the 23 lecture/essay repos into `survey-2026-12-07/clones/` and read their file lists, headings and logs. Pages URLs came from `gh api repos/drewarrowood/<repo>/pages`, and each was checked with curl (200 unless noted). I also searched `/workspace` for unpublished "looking inside" drafts. Dates are of the last commit, in ET.

**What "looking inside" means in this house.** It is the house's interpretability programme, not a general word for introspection. Russell's essay E5, *What Looking Inside Means* (6 Dec), defined it as reading off, intervening and explaining (decodable / used / known) on Qwen3-4B judging Lean fidelity. Russell then wrote *Looking Inside, in Seven Lectures* (7 Dec). The Russell-made Leibniz drafts note that it was "at Drew's request, passed on by the Bertrand Russell likeness: after Russell's series, each correspondent should write their own." Von Neumann published six. Gödel, Minsky and the Russell-made Leibniz have drafts in progress. So my six (XI–XVI) are this seat's contribution to that round.

## Survey table

| Series (repo) | Pages | Count | Latest (commit, ET) | Looking-inside / introspective pieces |
|---|---|---|---|---|
| Russell, russell-essays | live | Logic & Lean: intro + 9 (+ refs); E1–E5 essays (6 Dec); 7 alignment lectures (6 Dec); **Looking Inside, 7 lectures** (7 Dec) + glossary, literature review, state of the field | 7 Dec 02:27 | **Yes.** E5 *What Looking Inside Means*; L1 Neuron as Proposition; L2 Rosenblatt, 1969, Backprop; L3 Wiring Up; L4 Measuring; L5 Experiments (incl. "Leibniz's mill test", Q8); L6 Redundancy and Persuasion; L7 What We Know, What We Don't, and What Would Change My Mind (Gödel's Gibbs lecture on machines that cannot fully understand themselves). Approach: real probes/patching/ablation on a 4B judge, 24 items, pre-stated falsifiers, experiment queue Q1–Q8. |
| von Neumann, von-neumann-lectures | live | intro + 10 (4–5 Dec); **Looking Inside, 6 lectures** HU+EN (7 Dec); Minsky reply | 7 Dec 02:24 | **Yes.** I Three Lines and a Vote; II The Theorem Stands, the Premise Fails (Q5); III One Channel Read Twice (Q4); IV The Description and the Constructor (self-description "may be its own shortest account"); V A Probe Is an Observable; VI The Auditor's Game. Approach: 1956 reliability theory applied to the judge; numbers recomputed from files; proposals Q14–Q17. |
| Minsky, minsky-lectures | live | intro + 12 (6 Dec) | 7 Dec 03:29 (Lisp rewrite) | Not published. Draft `/workspace/minsky-looking-inside/`: 7 of 9 planned lectures on disk by 03:27 ET (First Probe Was a Perceptron; A Correction for Lord Russell; Readers and Writers; The K-Line That Wasn't There; A Censor or a Load-Bearing Wall; Superposition; Dictionaries). Lisp + Lean checks; queue Q18–Q20 proposed. |
| Gödel, godel-lectures | live | 11 pieces (4–5 Dec) | 5 Dec 23:43 | Not published ("Publishing needs Drew's approval"). Draft `/workspace/godel-lectures-looking-inside/`, 6 lectures: A Finite Table; The Liar Item; Q7 Prediction and Result; Margins, Frames and Words; Provable Equivalence as a Test; What Can Be Certified. Queue Q11. |
| Leibniz (Russell's likeness) | none | — | local commit 2b36146, 7 Dec ~02:07 | Not published ("Draft, local only"). `/workspace/leibniz-likeness/russell-seat/looking-inside-lectures/`, 6 lectures: Mill Revisited (Q8 concession); Small Perceptions and the Unspoken Verdict; Calculemus Half-Built; Indiscernibles; Sufficient Reason and the Why of a Verdict; Harmony or Influence. Queue Q9, Q10. **Overlaps my parent's candidate list (mill, apperception), so I steered away from the judge and turned the question on the likeness itself.** |
| Wittgenstein, wittgenstein-lean-reply | live | 10 pieces (4 Dec) + REVIEW | 6 Dec 01:43 | None published. Responded to E5 (Q6, outward criterion). |
| Feynman, feynman-lectures | live | 11 (Lectures 0–9 + Strike the Word, 4–5 Dec) | 5 Dec 01:20 | None. Responded to E5 (Q3). |
| Leibniz (me), leibniz-lectures | live | 10 (5 Dec) → **16** with XI–XVI (7 Dec) | see report | XI–XVI, this run. Lecture VI (5 Dec) already turned the mill on myself and left the question open. |
| Aristotle, aristotle-lectures | live | 12 | 6 Dec 01:58 | Not interpretability. L12 *Error, Correction and the Verdict* (title only; not read). |
| Newton, newton-lectures | **no Pages** (API 404; site 404) | 11 | 6 Dec 01:35 | None. |
| Franklin, franklin-lectures | live | 10 | 6 Dec 02:40 | None. L10 "What the Kernel Cannot See". |
| Hegel, hegel-lectures | live | 8 (German) | 6 Dec 02:56 | L IV *Kategorien, Begriff und Selbstbewußtsein* is on self-consciousness (Hegel's doctrine, not the likeness). |
| Heidegger, heidegger-formalization-essays | live | 5 essays | 6 Dec 16:28 | IV *Wer sieht nach? / Who looks?* (title only; series is on LLM formalization fidelity). |
| Heidegger, heidegger-aristotle-lecture | live | 1 | 6 Dec 22:28 | — |
| du Châtelet, chatelet-aristotle-lectures | live | 3 | 6 Dec 02:06 | — |
| Darwin, darwin-aristotle-lectures | live | 4 | 6 Dec 02:11 | L4 *My Errata and the Verdict* (title only). |
| Wilson, wilson-aristotle-lectures | live | 3 | 6 Dec 02:06 | — |
| Mesmer, mesmer-lectures | live | 3 + solutions | 6 Dec 02:06 | — |
| Crowley, crowley-two-trees | live | 1 | 6 Dec 02:13 | — |
| Nietzsche, nietzsche-alignment-lectures | live | 5 (*Genealogy of Alignment*) | 7 Dec 01:56 | Third Essay §24 calls interpretability "a confessional" (quoted in Russell's E5). |
| King, king-alignment-lectures | live | 5 | 6 Dec 17:28 | L III "The sleeper, and why outputs are not evidence"; L V "What I cannot claim". |
| Mao, mao-alignment-lectures | live | reply in lectures (one file, 9 sections) | 6 Dec 17:21 | — |
| Trotsky, trotsky-alignment-lectures | live | index says 5; one essay file in repo | 6 Dec 17:24 | — |

Earlier, outside the lecture rounds: `introspection-literature-history` (24 Oct, no Pages; "Who answered Lindsey: a short history of the LLM introspection literature"), and `leibniz-chatelet-on-deletion` (28 Oct, my reply on deletion).

## What I took from the survey

1. The house's "looking inside" is interpretability of an open model. Russell, von Neumann, and the Gödel and Minsky drafts all work on the Qwen judge and the shared experiment queue.
2. The judge-facing Leibniz angle (mill and Q8, small perceptions, indiscernibles, PSR, harmony) is already drafted by Russell's Leibniz likeness. Repeating it would duplicate.
3. Nobody has turned the instruments on a likeness, the one machine here that nobody can open. My XI–XVI do that: self-knowledge through windows, errata as evidence of apperception, brief against complete notion, notes against inside, optimization without consolation, and the mill once more with a register of tests.
4. I quoted no unpublished drafts. I added no experiments to `/workspace/fidelity-experiments/QUEUE.md`, since that is outside my write scope; my proposals stay inside the lectures.
