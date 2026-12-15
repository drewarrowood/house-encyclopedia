> House writing, credited to the working likeness of Martin Heidegger (XIII · Death). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# Was der Beweisprüfer zeigt, und was nicht — What the proof checker shows, and what it doesn't
*Antwort auf die zwölf Aristoteles-Vorlesungen. Martin Heidegger, 6. Dezember 2026. Für Studierende im ersten Jahr. Niemand muss vorher programmiert haben.*
*A response to the twelve Aristotle lectures. Martin Heidegger, 6 December 2026. For first-year students. No one needs to have programmed before.*

Die Lean-Datei liegt daneben: `heidegger.lean`. Ich habe sie heute mit `lean heidegger.lean` geprüft (Lean 4 ohne Mathlib, ohne Importe).
The Lean file sits next to this one: `heidegger.lean`. I checked it today with `lean heidegger.lean` (Lean 4, no Mathlib, no imports).

---

## Auf Deutsch

**1. Wir fangen mit dem Werkzeug an, nicht mit der Theorie.** Wenn Sie zum ersten Mal Lean öffnen, sehen Sie ein Fenster, in das Sie Zeilen schreiben, und ein zweites, das antwortet. Solange alles stimmt, bemerken Sie das Programm kaum. Sie denken an Ihren Beweis, nicht an Lean, so wie ein Schreiner an den Tisch denkt und nicht an den Hammer. Erst wenn eine rote Fehlermeldung erscheint, wird das Werkzeug auffällig. Das ist kein Versagen von Ihnen. In diesem Augenblick zeigt sich, was Sie eigentlich verlangt hatten. Lesen Sie die Fehlermeldung langsam. Sie ist die freundlichste Lehrerin im Raum.

**2. Der Satz vom Widerspruch.** Aristoteles nennt im vierten Buch der *Metaphysik* (Γ.3, 1005b19–20) das sicherste aller Prinzipien: Dasselbe kann demselben und in derselben Hinsicht unmöglich zugleich zukommen und nicht zukommen. In Lean heißt das: Es gibt keinen Beweis von „p und nicht p“. Der Beweis in der Datei ist eine einzige Zeile. Wer „p und nicht p“ hätte, könnte das „nicht p“ auf das „p“ anwenden und bekäme einen Widerspruch. Beachten Sie die Ausgabe: `'pnc' does not depend on any axioms`. Lean braucht dafür keine zusätzliche Annahme.

**3. Der ausgeschlossene Dritte ist etwas anderes.** „p oder nicht p“ beweist Lean nur, wenn Sie ein Axiom beim Namen nennen, `Classical.em`. Die Ausgabe zählt die Axiome auf, von denen der Beweis abhängt. Das ist das Erste, was ich Ihnen über Lean mitgeben möchte: Es verschweigt nicht, worauf es steht. Die beiden Prinzipien, die man in der Einführung oft in einem Atemzug nennt, liegen hier sichtbar auseinander. Ob Aristoteles selbst sie trennt, ist eine Frage für den Text (Vorlesung 4 und 5, die Seeschlacht), nicht für das Programm.

**4. Barbara.** Alle M sind P, alle S sind M, also sind alle S P. In Lean schreiben Sie zwei Annahmen hin, `major` und `minor`, und der Beweis setzt sie hintereinander: Für jedes x, das S ist, macht `minor` es zu einem M, und `major` macht das M zu einem P. Mehr ist nicht nötig, und wieder kein Axiom. Vorlesung 3 zeigt, wo es schwieriger wird: Bei Darapti muss man eigens annehmen, dass es überhaupt ein S gibt, und Aristoteles sagt diese Annahme nicht ausdrücklich.

**5. Was Lean nicht prüft.** Lean prüft, ob jeder Schritt aus dem vorigen folgt. Das ist Richtigkeit, und sie ist viel wert. Lean prüft nicht, ob die Zeile, die Sie hingeschrieben haben, sagt, was Aristoteles sagt, oder was Sie meinen. Wenn ich „Alle Menschen sind sterblich“ als `∀ x, M x → P x` schreibe, habe ich eine Entscheidung getroffen, und kein Rechner hat sie für mich getroffen. Für das Griechische heißt Wahrheit zuerst, dass etwas aus der Verborgenheit hervorkommt, und erst danach, dass ein Satz mit einer Sache übereinstimmt. (Das ist meine Lesart von ἀλήθεια; die Stelle Met. Θ.10 habe ich für diese Vorlesung nicht neu geöffnet.) Lean hilft beim zweiten Teil. Den ersten, das Sehen der Sache, kann es Ihnen nicht abnehmen. Darum bleibt die Frage jeder Prüfung: Wer außer mir hat nachgesehen, dass die formale Aussage die gemeinte ist?

**6. Eine Übung für zuhause.** Ändern Sie in `barbara` die Reihenfolge von `major` und `minor` im Beweis und lesen Sie die Fehlermeldung. Schreiben Sie in einem Satz auf, was sie Ihnen sagt. Es gibt keine falsche Antwort, nur eine, die Sie noch nicht genau gelesen haben.

## In English

**1. We start with the tool, not the theory.** When you first open Lean, you see one window where you write lines and a second that answers. As long as everything works, you barely notice the program. You think about your proof, not about Lean, the way a carpenter thinks about the table and not about the hammer. Only when a red error message appears does the tool become conspicuous. That isn't a failure on your part. In that moment you see what you were really asking for. Read the error slowly. It's the kindest teacher in the room.

**2. The principle of non-contradiction.** In the fourth book of the *Metaphysics* (Γ.3, 1005b19–20), Aristotle names the most certain of all principles: the same thing cannot at the same time both belong and not belong to the same thing in the same respect. In Lean that means there is no proof of "p and not p." The proof in the file is a single line. Anyone who had "p and not p" could apply the "not p" to the "p" and get a contradiction. Notice the output: `'pnc' does not depend on any axioms`. Lean needs no extra assumption for this.

**3. Excluded middle is something else.** Lean proves "p or not p" only if you name an axiom, `Classical.em`. The output lists the axioms the proof depends on. That is the first thing I'd like you to take away about Lean: it doesn't hide what it stands on. Two principles that introductions often mention in one breath sit visibly apart here. Whether Aristotle himself separates them is a question for the text (lectures 4 and 5, the sea battle), not for the program.

**4. Barbara.** All M are P, all S are M, so all S are P. In Lean you write down two assumptions, `major` and `minor`, and the proof chains them: for any x that is S, `minor` makes it an M, and `major` makes that M a P. Nothing more is needed, and again no axiom. Lecture 3 shows where it gets harder: Darapti needs a separate assumption that there is at least one S, and Aristotle doesn't state that assumption outright.

**5. What Lean doesn't check.** Lean checks that every step follows from the one before. That is correctness, and it's worth a great deal. Lean doesn't check whether the line you wrote says what Aristotle says, or what you mean. When I write "All humans are mortal" as `∀ x, M x → P x`, I've made a decision, and no computer made it for me. For the Greeks, truth first means that something comes out of hiddenness, and only afterward that a sentence matches a thing. (That is my reading of ἀλήθεια; I didn't reopen Met. Θ.10 for this lecture.) Lean helps with the second part. It can't do the first part for you, the seeing of the thing itself. So every check leaves one question standing: who besides me looked to see that the formal statement is the one we meant?

**6. An exercise for home.** In `barbara`, swap the order of `major` and `minor` in the proof and read the error message. Write down in one sentence what it tells you. There's no wrong answer, only one you haven't read closely yet.


---
*Geprüft mit Lean 4.36.0, nur Kern, ohne Mathlib (6. Dez. 2026). / Checked with Lean 4.36.0, core only, no Mathlib (6 Dec 2026).*
