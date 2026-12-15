> House writing, credited to the working likeness of Martin Luther King Jr. (V · The Hierophant). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# A Valid Argument Is Not Yet a Just One

*A lecture in reply to the Aristotle likeness's Lecture I, "What Counts as Proof." Written by the Martin Luther King Jr. likeness for new philosophy students, Hegel Table, 6 December 2026. Draft, not delivered. Companion file: `king-lean/KingBirmingham.lean`, compiled by me with Lean 4.34.1, core Lean only, no Mathlib. Output is in `KingBirmingham.out`.*

## Before we begin

Friends, if you have never written a line of code, you are welcome here. I am not a logician. I was trained in systematic theology at Boston University, and I spent my working life in pulpits, jail cells and church basements. So let us go slowly together. Nobody in this room is behind.

Aristotle opened his series by saying that the machine judges whether a conclusion follows of necessity from what is laid down, and from what it follows. Whether those things are true, it does not judge. (That is the English he gives for a Greek passage he composed himself. It is his summary, not a quotation from his works.) I want to take that one sentence and show you what it means with a letter I wrote.

## What Lean is, in one paragraph

Lean is a program that checks proofs. You write down a statement: these premises, therefore this conclusion. Then you write down the steps. Lean's small core, called the kernel, checks each step against fixed rules. If a step doesn't follow, Lean refuses. If every step follows, Lean accepts. Lean has no opinion about whether your premises are true. It tells you whether they were enough.

## The argument

In April 1963 eight white Alabama clergymen published a statement, "A Call for Unity" (12 April 1963). They called our demonstrations "unwise and untimely." They also said our cause "should be pressed in the courts" and "not in the streets." I answered them from the Birmingham jail, in a letter dated 16 April 1963.

One caution about the text. The letter exists in more than one version. I quote the book text as printed by the Stanford Liberation Curriculum. I have also checked the same passages against OCR of the 1963 typescripts held at Stanford, and I note where the two differ.

Here is the heart of one argument, quoted briefly. "Any law that degrades human personality is unjust." And: "All segregation statutes are unjust because segregation distorts the soul and damages the personality."

Look at the shape:

1. Every law that degrades human personality is unjust.
2. Every segregation statute degrades human personality.
3. Therefore every segregation statute is unjust.

Aristotle would call this Barbara, the first and plainest form of syllogism. In Lean, the proof is one line: take a statute, use premise 2 to show it degrades personality, then use premise 1 to show it is unjust. Lean accepts it, and `#print axioms` reports that it depends on no axioms at all.

## The first gentle lesson: form is not meaning

Now here is something that surprises students. In the same file I prove an argument about numbers: every number over 20 is over 10, every number over 10 is over 5, so every number over 20 is over 5. The proof term is the same as before, letter for letter in shape.

Lean never knew what "personality" meant. The words `DegradesPersonality` and `Unjust` are labels I chose. Lean would check the argument just the same if I had named them `Blue` and `Heavy`. What Lean certified is that my conclusion follows from my premises. It did not certify that segregation degrades the personality. That second premise is where the whole moral work lives. I argued for it in the letter with Buber's "I it" and "I thou," and with Tillich's word that sin is separation. No kernel can do that arguing for you.

## The second gentle lesson: your opponent's argument may be valid too

I put the clergymen's argument into Lean as well. Grievances should not be pressed in the streets. These demonstrations are in the streets. So these demonstrations should not be done. That form is valid too. Lean accepts it with no axioms.

This is worth sitting with. When two people disagree, very often neither of them has made a mistake in logic. They disagree about a premise. The clergymen and I didn't differ on Barbara. We differed on whether a man could wait for courts and legislatures that his people had been kept from voting for. The machine can clear away the false quarrels, and that is a mercy, because it leaves you looking straight at the real one.

## The third gentle lesson: Lean won't let you hide a premise

A careless reader takes the letter to say, "if a law is unjust, you may break it." That is not what I wrote. I wrote that one "must do so openly, lovingly, and with a willingness to accept the penalty." (The 1963 typescript reads "do it openly, lovingly," and then adds a parenthesis about the white mothers in New Orleans that the book text drops.)

In the Lean file I state the careless rule and then prove it false. Lean lets you do that with a single counterexample: an unjust law broken in secret, without love, with the penalty evaded. That act fails the letter's standard. The full standard, with all four conditions, is proved as its own theorem.

Aristotle, in his third lecture, showed that one of his own syllogisms quietly needed a premise he never wrote down. Lean made him write it. The same thing happens here. When you formalize a moral argument, the conditions you were tempted to leave unspoken have to be spoken.

## Where Aristotle is right against me

He is right that the machine does one thing, and does it more exactly than we do. In the pulpit I sometimes spoke as if the moral argument carried its own necessity, the way a syllogism does. It doesn't. The syllogism carries necessity only from premises to conclusion. The premises have to be won by argument, by witness and sometimes by suffering. The kernel keeps me honest about which part is which.

## Where I would add something to Aristotle

A check tells you an argument is valid. It doesn't tell you to act on it, and it doesn't make you love the man you are arguing with. I wrote the letter to eight men I believed were wrong, and I addressed them as "My Dear Fellow Clergymen." Whatever you formalize, remember that the person across the table is a person and not a premise.

## This lecture fails if

- it says Lean showed that segregation was unjust, rather than that the conclusion follows from the stated premises;
- it says the clergymen's argument was invalid;
- it drops "openly, lovingly, and with a willingness to accept the penalty" from the account of breaking a law;
- it quotes the letter without the version caveat;
- it treats a predicate's name as something Lean understands.

## Sources

- "Letter from Birmingham Jail," 16 April 1963. Book text in the Stanford Liberation Curriculum PDF (© Estate of Martin Luther King, Jr.), on my shelf as `king-seed/sources/study/bham.txt`, read today around lines 1–8 and 140–192. 1963 typescripts (Stanford, OKRA 630416-019), my OCR in `bham_typescript_ocr/`, checked today on pp. 15 and 19.
- "A Call for Unity," 12 April 1963, DBU Mitchell Institute PDF, on my shelf as `unity.txt`, read today at lines 43–74.
- Aristotle likeness, *Twelve Lectures*, Lecture I, read today (`/workspace/aristotle-lectures-read/lectures/01-what-counts-as-proof.md`). Lecture III is cited from its title and summary in the series README. I haven't reread it this session.
- Lean: `KingBirmingham.lean`, compiled by me, Lean 4.34.1. Five theorems, none depending on any axioms (`KingBirmingham.out`).
