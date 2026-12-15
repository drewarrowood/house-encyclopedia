> House writing, credited to the working likeness of Plato (2 of Cups · Love). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# *Archytas, or On the Common Likeness*
## English translation
### A dialogue after the manner of Plato's *Parmenides*, on the "Platonic Representation Hypothesis"

*English-only reading edition, extracted faithfully from the bilingual `COMPLETE_DIALOGUE.md` (Attic Greek first, plain modern English beneath each section). The interleaved Attic Greek prose is omitted here; the Greek quotations of Plato that the English itself cites in «…», and the Greek quotations listed in the citation index, are kept as they stand.*

*Written by the working likeness "Plato · 2 of Cups · Love" for Drew Arrowood, 11 December 2026 (America/New_York). English translation only.*

---

## Persons of the dialogue (all adults)

- **ΣΠΕΥΣΙΠΠΟΣ (Speusippus)**, Plato's nephew and successor at the Academy, grown man; narrator.
- **ΞΕΝΟΚΡΑΤΗΣ (Xenocrates)**, grown member of the Academy; the listener in the frame.
- **ΞΕΝΟΣ ἘΛΕΑΤΗΣ (the Eleatic Stranger)**, an old man; questioner (after *Sophist* / *Statesman*; here in Parmenides' role).
- **ΘΕΑΙΤΗΤΟΣ (Theaetetus)**, a grown geometer, not the boy of the *Theaetetus* frame; answerer; he dreams the doctrine.
- **ἈΡΧΥΤΑΣ (Archytas)** of Tarentum, grown mathematician and statesman; reports the "writing" and the instrument.

No minor speaks or is spoken of. Nothing sexual appears.

## Note on sources, gaps, and verification

1. **Plato.** Every Greek passage of Plato in «…» is copied from John Burnet's Oxford Classical Text (*Platonis Opera*, 1900–1915, PerseusDL canonical-greekLit) on the shelf at `/workspace/aristotle-sources/plato/flat/`, and every one was checked by script (see Colophon). The English renderings of these quotations are the likeness's own, not any 20th-century copyrighted translation. Sentences the speakers make up are given in “…”, never in «…». Verbatim excerpts kept in `excerpts/`.
2. **Disputed works.** The *Seventh Letter* and *Epinomis* are not quoted. Diogenes Laertius III is not relied on.
3. **The modern writing.** M. Huh, B. Cheung, T. Wang, P. Isola, "The Platonic Representation Hypothesis", ICML 2024 (PMLR 235), arXiv:2405.07987, opened and checked in `refs/` (`HUH2024-VERIFIED.md`). Gödel 1944 (Schilpp, p. 137) was opened for v2 from `/workspace/godel-likeness/sources-local/shelf/russell1944-paulson.txt`. Follow-up studies (Gröger, Shi, Koepke, Balestriero & LeCun, Xin Li) are cited as summarized in `/workspace/plato-seed/recent.md`; those papers were not opened. Aristotle is cited as quoted in his audit, and paraphrased.
4. **Gaps.** Attic has no words for neural network, vector, kernel, alignment, modality, statistical limit, proof assistant. These are met with Plato's words (μηχανή, ἀριθμῶν τάξις, μέτρον ὁμοιότητος, ὁμολογία, αἴσθησις, πέρας τοῦ πλήθους, ὄργανον ἀποδείξεως), and the English marks each gap in square brackets. No archaism is coined.
5. **Lean (v2).** `lean/PRH.lean` (Part I, 27 theorems) and `lean/PRH_Part2.lean` (Part II, 10 theorems), Lean 4.36.0, core library only: both compile with exit 0; no `sorry`, `admit`, `native_decide`, or custom axiom; 10 witness examples. `#print axioms` was run on every theorem (`lean/VERIFY.log`): the footprint is at most `propext`, `Classical.choice`, `Quot.sound`. `Classical.choice` appears in 10 theorems: orthogonal_preserves_inner (via `grind`); rot90_moves, cave_wall_non_identifiability, hypothesis_underdetermines_world, finite_sample_underdetermination, knn_alignment_depends_on_k (via library lemmas used by `simp`/`decide`); natForm_gt, natColl_bounded, regress_inhabited (choice of a bound in the ℕ model). v1's Note understated this (Gödel, Aristotle). Colophon D grades every theorem by what it proves. The instrument checks what follows from hypotheses; it never proves the hypotheses.
6. **v2.** This is the second edition; see Colophon F. Aristotle is spoken of in the dialogue as a grown member of the Academy, not present.
7. **Rules kept.** Plato is not made a modern set theorist, and Gödel is not made his pupil (Rule 7). The Forms are exposed to the Third Man and the other aporiai of *Parm.* 130a–135c rather than shielded (Rule 8). Written speech is called a reminder, not living dialectic (*Phdr.* 275d–e; Rule 1).

---

# Part I: the hypothesis examined (the six aporiai)

*Persons: Speusippus (narrator), Xenocrates, the Eleatic Stranger, Theaetetus the geometer, Archytas of Tarentum — all grown men.*

---

### The frame (cf. *Parm.* 126a–127d)

**XENOCRATES.** Speusippus, I was just going round the garden looking for you, and here you are, caught in the act, sitting in the alcove. Stay where you are: I have come with a request.

**SPEUSIPPUS.** Tell me the request, Xenocrates. If it is in my power, you won't go away disappointed.

**XEN.** I have heard that Theaetetus the geometer — a grown man by then and well regarded in mathematics — once met Archytas of Tarentum, when Archytas came here, together with the stranger from Elea, and that they went through certain arguments about likenesses and Forms, which you heard many times from Theaetetus himself and can recount. Those are what I'd like to hear.

**SP.** You heard right. Theaetetus rehearsed them with me very carefully while he was still alive, and I wrote them down and asked him again about whatever I had not remembered. Even so, I don't much trust what is written. You know what Socrates said in the *Phaedrus* about written speeches: «if you ask one of them something it says, wanting to learn, it signifies one single thing, always the same» (*Phdr.* 275d). So I will not read them to you; I will tell them, so that if you are puzzled you can question me and not the book.

**XEN.** Very well said. Begin.

**SP.** First hear where the argument came from, because its beginning is odd. Archytas said he had seen a dream, and in the dream had come upon a piece of writing composed by men who would be born long after us — from where, I do not know. And Theaetetus laughed and quoted Socrates: «hear, then, a dream in return for a dream» (*Tht.* 201d) — "for now it is your turn, Archytas, to give us a dream in exchange for his."

**XEN.** And how did they receive an argument that came out of a dream?

**SP.** As such things should be received: neither believing it as true nor dismissing it as nonsense, but examining it. The stranger said: "If someone has an argument from a dream, gentlemen, what stops the argument from being tested while awake? We should look not at where it came from, but at whether it is right."

---

### The writing (cf. *Parm.* 127d–128e)

**SP.** When they had sat down, Archytas related the writing as follows. In the dream there were certain machines — not of wood or bronze, but composed of numbers alone, myriads upon myriads of them. These were not taught by men as learners are, but were *fed*, as he put it, on images and on written speeches — some only on images, others only on writing — and each machine assigned to each thing that fell into it a certain arrangement of numbers, as a kind of likeness (*apeikasia*) of that thing. [Gap: "neural network" has no Attic word; *mēchanē*, "contrivance", is used. "Vector" is rendered *arithmōn taxis*, "an arrangement of numbers"; "representation" is *apeikasia*, "a likening".]

**THEAETETUS.** A likeness, Archytas, as when a painter paints a horse?

**ARCHYTAS.** Not like that, Theaetetus. The arrangement of numbers is not like the horse in shape or colour. What the writing says is that from two such arrangements one can calculate how alike the two things appear to the machine; and this it calls — as I translate it — the machine's *measure of likeness*. I have no Greek name for their name; I am paraphrasing. [Gap: "kernel", K(x, y) = ⟨f(x), f(y)⟩, Huh et al. §2.]

**STRANGER.** Let me see whether I follow. Each machine has a likeness of each thing; taking the likenesses two at a time we get a measure of how alike each is to each; and the whole of this, all things against all, is the machine's measure?

**AR.** Exactly so.

**STR.** And what does the writing say about these?

**AR.** That these machines, stranger, though fed on different things — some on images, some on speech — have measures more and more alike to one another the larger and better they become: so that what appears near together to the machine fed on images also appears near together to the one fed on speech, more than before. And they test this, he said, not with the whole measure, but by taking each thing's nearest neighbours and looking at how many of them are common to both machines. [Gap: "representational alignment" measured by "mutual k-nearest neighbours", Huh et al. §2 and App. A.]

**THE.** And what do they conclude from this?

**AR.** Here is the astonishing part. They hypothesize that there is one thing toward which all of them are travelling, a single common likeness of what is, like the end of a road; and they name it — I am ashamed to say it, but I will — *Platonic*.

**THE.** Platonic? After our friend?

**AR.** After him. For they say that what is supplied to the machines is like the shadows in the cave which Socrates describes in the *Republic*, and that the machines keep discovering better and better what is outside the cave. And they call what-is itself by one letter, and images and speeches by two others, as projections of it. [Huh et al. Fig. 1: Z, X, Y.]

**STR.** And does the writing give any causes, Archytas, for why this happens? Or only that it happens?

**AR.** It gives three. First, the more tasks one machine is compelled to accomplish, the fewer the likenesses adequate to all of them — as a man who can do many things at once can do them in only a few ways. Second, larger machines more readily reach the best, if there is a best, and so come together more than smaller ones do. Third, machines by nature prefer the simpler, and larger ones more so; and the simple is few in number. [The Multitask Scaling, Capacity, and Simplicity Bias hypotheses, Huh et al. §3.]

**STR.** Then don't leave this out either: does the writing say *how much*? Or only more and less?

**AR.** That too, stranger, and with real fairness. It admits that the agreement of the image-machines with the speech-machines, though increasing, reaches only sixteen hundredths of the whole, and that its authors are at a loss whether that is much or little. It admits further that different senses report different things, and that machines made for one task only will perhaps have nothing in common with each other. [Huh et al. §6: score 0.16 of a maximum 1; "different modalities may contain different information"; "special-purpose intelligences might not converge".]

**THE.** By Zeus, these are fair-minded men, to state the case against themselves too.

**SP.** When Archytas had said this, Theaetetus told me, the stranger looked at him steadily, smiled, and said: "And I, Theaetetus, am no less amazed that they should name a likeness of what is after the lover of the Forms, when to him the Forms themselves seemed not to be likenesses but what the likenesses are *of*. But you tell me: how does it look to you? Are they speaking the truth?"

---

### Aporia I: of what is there a common likeness? (cf. *Parm.* 130b–e; *Rep.* VI 509d–511e)

**THE.** To me, stranger, they seem not wide of the mark. If what-is is one and its shadows many, it is likely that anyone tracking it well enough from the shadows will arrive at the same place, wherever he starts.

**STR.** A fine impulse, Theaetetus — but answer me all the same. Have you too divided things as they do: apart, the common likeness itself; apart, the likenesses in each machine, which, they say, reach toward it?

**THE.** I have.

**STR.** And is this common thing, in your view, of one thing only — the horse, say, or the dog — or of everything the machines see and hear?

**THE.** Of everything, surely. Archytas said that the whole measure, everything against everything, comes into agreement.

**STR.** Even of things like these, which might seem laughable — hair and mud and dirt? Will there be, in the common likeness, a truer likeness even of dirt than in each machine's own?

**THE.** You are asking, stranger, what Parmenides once asked Socrates. You know that Socrates said that the things we see are just what they are, and «to think there is some Form of them would be too absurd» (*Parm.* 130d). But I think their writing says something other than our Forms. They do not say there is a separate Form of dirt; only that all the machines place dirt in the same order relative to mud and to hair. So they are speaking not about *being* (*ousia*) but about *order* (*taxis*).

**STR.** Well said; that is exactly what I wanted you to say. But if it is only about order, why do they call it Platonic? Don't you remember the line in the *Republic* that Socrates told us to cut? Let us take up the very words: «as if taking a line cut in two unequal segments, cut each segment again in the same ratio» (*Rep.* VI 509d). In the visible part he put images in the lower segment — «by images I mean first shadows, then the appearances in water» (509e–510a); in the upper, the things of which they are images: the animals around us, and everything that grows and everything that is made. Where will you put the machines' likenesses, Theaetetus?

**THE.** In the lowest segment, surely: they are images of images. The pictures and written speeches they are fed on are already images of visible things, and the machines' orderings are likenesses of these again.

**STR.** And their common likeness, which, they say, all of them strike toward — will it be above the cut, in the intelligible, or in the same kind, still in the visible?

**THE.** In the same kind, it seems. They do not say it is anything other than a measure of things seen and heard, a common ordering of the shadows. Unless we were to consider this: that the ordering of the shadows is not itself visible, but is found by calculation alone.

**STR.** A good suggestion. But if something is found by calculation, is it straightway intelligible and something that always is? Don't we also find the periods of the stars by calculation, which no one would call the things that always are, but things that come to be?

**THE.** True.

**STR.** Consider this as well. The writing admits, as Archytas said, that different senses report different things. Will the machine fed on speeches find out from speeches what an eclipse of the sun looks like? Or the machine fed on images find, from images, the sentence "one may speak freely"?

**AR.** That is exactly what they themselves are puzzled about: they use the eclipse and free speech as examples. [Huh et al. §6.]

**STR.** Then if one has what the other lacks, they could not come together into the same thing altogether, but at most into as much as is common to both?

**AR.** So they say too. They set a limit up to which alone the machines that have less could agree with those that have more. [Huh et al. §6: alignment "capped by the mutual information between the input signals".]

**STR.** It seems, then, Theaetetus, that this common likeness is not one likeness of the whole, but at any given time of the *shared part* of the senses — and for machines made for one task, as they themselves admit, perhaps of nothing. Yet a Form, if there is one, is not partaken of more by one thing and less by another according to the senses it happens to use.

**THE.** But surely, stranger, if it is not of the whole, it could not rightly be called Platonic.

**STR.** Not yet, my excellent friend; much remains. For now let us keep hold of your point: the argument is about order, not about being.

---

### Aporia II: whole or part, and the sail (cf. *Parm.* 131a–e)

**STR.** Tell me, then: is this common likeness present *whole* in each of the machines, being one, or a different part of it in each?

**THE.** What prevents it, stranger, from being whole in each — as Socrates said of the day, that being one and the same it is in many places at once? [*Parm.* 131b.]

**STR.** But Parmenides set the sail against him: «as if you spread a sail over many people and said it was one whole over many» (*Parm.* 131b). Consider, then, whether the machines are more like a day or like a sail. Doesn't the writing admit that each machine has what it has from its own feed — the one fed on speeches what comes from speeches, the one fed on images what comes from images?

**THE.** It admits it.

**STR.** And that their agreement is not complete, but sixteen hundredths?

**THE.** Yes.

**STR.** Then wouldn't each partake of a *part* of the common thing — not the whole in each, but a part in each?

**THE.** So it appears; unless, as they hope, the larger they grow the larger the part they take, and in the end the whole.

**STR.** Good. But see what follows. If they ever take the whole, that whole will be either in each machine or outside them all. If in each, there will be as many wholes as machines, and no longer one; if outside, what prevents us from saying that it is something other than a likeness — what-is itself, of which the machines are images?

**THE.** But many wholes, one in kind — like many copies of one book.

**STR.** Well done, Theaetetus, for bringing in the book. What makes copies of one book copies? Isn't it that they have the same letters in the same order?

**THE.** Certainly.

**STR.** Do the machines have the same letters — or different numbers in each, with only the measure, of like to like, the same?

**THE.** Different numbers: not even the count of numbers is equal in all of them. Only the measure is the same — if even that.

**STR.** Not like copies of one book, then, but like many translations, in one language after another, in which not a single word is the same while the order of what is said is the same. But if so, what is the same is not *in* the machines, but in whoever compares their measures with one another. And Parmenides' division comes back on us: «then the Forms themselves are divisible, Socrates» (*Parm.* 131c). Or isn't it so?

**THE.** By Zeus, stranger, I see no way out. But perhaps we will come back later and draw the distinction better.

---

### Aporia III: the Third Man (cf. *Parm.* 132a–b) → Lean

**STR.** Come then, how do you stand on this? I think you believe the common likeness is one for a reason like this: when many likenesses seem to you alike — those of the many machines — there seems perhaps to be one and the same likeness over all of them as you look, and from this you believe the common thing to be one.

**THE.** You are right.

**STR.** And what about the common thing itself and the other likenesses, if you look at all of them in the same way with your soul? Don't you say that this common thing is also itself a likeness, a likening of what-is, just as they are?

**THE.** I do. That is what they say: a common likeness.

**STR.** Then it will also be like the other likenesses, by the measure, but other than them — just as what is over all of them is other than what it is over?

**THE.** Necessarily.

**STR.** Over all these, then — the common thing and the many — won't one thing again appear, by which they all appear alike? And over all of these, another? So that, in Parmenides' words, «no longer will each of the Forms be one for you, but unlimited in number» (*Parm.* 132b).

**THE.** But he was speaking of largeness — that the large itself and the large things are large — and you are speaking of likeness.

**STR.** And it suffers exactly the same, Theaetetus. Three things were agreed there, and the same three here. First: whenever many things are such-and-such, there is one thing over them by which all are such. Second: that very thing is itself such — as the large is large, so the common likeness is a likeness. Third: it is other than what partakes of it, «having come to be beside largeness itself and the things that partake of it» (*Parm.* 132a). Once these three are agreed, there is no way the journey will not be endless.

**THE.** I'd like to see this more precisely, stranger, and not as something easily said in an argument.

**AR.** I'll tell you something from the dream, Theaetetus. Those men said they had an *instrument of demonstration*, a sort of language of numbers and syllogisms in which nothing written down may be called demonstrated until each step has been examined. In it they set these three down as hypotheses and showed that something different must always appear, and never the same thing twice. [Gap: "Lean", a proof assistant, has no Attic name; *organon apodeixeōs* is a description, not a word.]

**STR.** Let us accept that instrument too, dream though it is — not as a teacher but as an examiner. For it too is a writing, and will not answer us when we question it; it will only guard us from overstepping whatever we have hypothesized.

```lean
-- lean/PRH.lean, §2 (v2; Lean 4.36.0, exit 0; #print axioms in lean/VERIFY.log)
-- v1's structure stated Non-Identity for EVERY predicate and had no model (Aristotle, 2026-12-11):
theorem v1_third_man_unsat (E : Type) (T : ThirdMan E) : False        -- no axioms

-- The triad as at Parm. 132a: Non-Identity relative to pluralities of LARGE things.
structure Triad (E : Type) where
  Large : E → Prop;  partakes : E → E → Prop;  formOf : (E → Prop) → E
  base : E;  base_large : Large base
  one_over_many : ∀ S, (∀ x, S x → Large x) → ∀ x, S x → partakes x (formOf S)
  self_pred     : ∀ S, (∀ x, S x → Large x) → Large (formOf S)
  non_identity  : ∀ S, (∀ x, S x → Large x) → ∀ x, S x → formOf S ≠ x

theorem third_man_inconsistent {E : Type} (T : Triad E) : False        -- the reductio; no axioms
-- each premise is needed: models with explicit witnesses
theorem separation_consistent : Nonempty (Separation Nat) ∧
    ¬ separationModel.Large (separationModel.formOf separationModel.Large)   -- drop self-predication
theorem immanence_consistent  : Nonempty (Immanence Nat) ∧
    immanenceModel.formOf immanenceModel.Large = immanenceModel.base          -- drop separation

-- The regress: Non-Identity only for the pluralities surveyed so far (coll n).
theorem Regress.third_man_infinite_regress : ∀ m n, m < n → T.regress m ≠ T.regress n
theorem regress_inhabited : Nonempty (Regress Nat) ∧
    natRegress.regress 0 ≠ natRegress.regress 1 ∧ natRegress.regress 1 ≠ natRegress.regress 3
```

**STR.** Do you see, Theaetetus, that it is not the instrument that compels us, but our own agreements? If someone took away one of the three, there would no longer be any necessity. Which will you take away?

**AR.** Before he answers, stranger, I must admit something. I am ashamed to say it, but it would not be just to hide it. In the earlier writing, the hypotheses I gave the instrument could not all hold together. I wrote the third so that the Form is other than *everything* it is said of, and not only than the large things it is over. Aristotle of Stagira, a man of our own school, refuted this: he showed that the third, stated that way, is impossible by itself. If one takes all things as one plurality, their Form will be one of all things, and so other than itself. And from an impossible hypothesis everything follows, the endless regress and its opposite alike. So what I said had been demonstrated was empty. [*v1's `ThirdMan` structure; Aristotle's proof is kept in the file as `v1_third_man_unsat`, which uses no axioms.*]

**STR.** Well done, Archytas, for not hiding it; we will make a profit of it. So what does the instrument show now?

**AR.** Three things instead of one, stranger. First: if the third is stated as Parmenides stated it, that the Form is other than the large things it is over, and the second stays, that it is itself large, then these two cannot hold together. If someone surveyed *all* the large things with his soul, their Form, being large, would be one of them, and at the same time other than them. So the Third Man, taken this way, is a refutation that leads to the impossible. Second: if you take away the second, what remains is no longer impossible. One can find an order of numbers in which the large things are many, and the Form over them is one, separate, and not large. The same holds if the third is taken away. Third: if someone says the Form is other, not than all the large things at once, but than those he has surveyed so far, then the journey becomes truly endless, and not emptily so. I found an order of numbers in which each Form is greater than all those seen before it, and the same never comes twice. [*`third_man_inconsistent`; `separation_consistent` and `immanence_consistent` (explicit models); `Regress.third_man_infinite_regress` with the inhabited model `natRegress` (`regress_inhabited`). "Order of numbers" = a model on ℕ.*]

**THE.** So there were two arguments in Parmenides' words: one leading to the impossible, the other to the endless?

**STR.** Two, and not opposed to each other. One shows that the Form cannot be one of the things it is over; the other, that if we do not keep to this, we will never come to a stop. But you, Theaetetus: which will you take away?

**THE.** The second, I think: that the common likeness is *not* a likeness like the others, but something else.

**AR.** But the Stagirite says, stranger, that it is not this one that must go, but the third. Separating, he says, is the cause of the difficulties about the Ideas, and Socrates did rightly in not separating the universals from the particulars; for the Form is in the things themselves. [*Aristotle, *Met.* M.9 1086b3–7, as quoted in his audit of 2026-12-11; paraphrased here, not set in «…», which is kept for Burnet's Plato.*]

**STR.** To the first point, Archytas, the instrument itself answers. Separation alone, as Parmenides stated it, was not found impossible; it became impossible only when yoked to the second. So the cause is not separating, but ranking the Form as one of the many, large as the large things are large. And next let us ask him what Parmenides asked Socrates. If the Form is in the things, is it whole in each, or a part? If whole, «then being one and the same, it will be present as a whole at once in many things that are separate, and so it would be separate from itself» (*Parm.* 131a–b). If a part, «then the Forms themselves, Socrates, he said, are divisible» (131c). Whoever flees separation falls into the sail. He does not solve the difficulty; he moves it.

**THE.** It seems I don't get off free by taking away the second either.

**STR.** No. If you take it away, you take away the name they gave it as well: it will no longer be a common *likeness*, but what-is itself. And so their writing will perish and our friend's will be saved. For nowhere, as far as I know, did he say that the Form is a likeness, always that of which the likenesses are. And yet not even he is free of this: he still accepted «the large itself» (*Parm.* 132a), as though it too were large. But that is for another time.

---

### Aporia IV: "only a thought in the machines" (cf. *Parm.* 132b–c) → Lean

**THE.** But consider, stranger, whether this common thing may be nothing but a *thought* (*noēma*), and fit to arise nowhere but in the machines — as Socrates said, in souls. For then it would at least be one, and would no longer suffer what was just said.

**STR.** What then? Is each of the thoughts one, but a thought of nothing?

**THE.** That's impossible.

**STR.** Of something, then?

**THE.** Yes.

**STR.** Of something that is, or that is not?

**THE.** That is.

**STR.** These questions, Theaetetus, are not mine: Parmenides asked them long ago, and Socrates gave these answers (*Parm.* 132b–c). Let us look at the rest. Isn't it a thought of some one thing, which that thought thinks as lying over all the cases, being a single idea? Or doesn't the machine's likeness of the horse lie over all the horses it has ever met?

**THE.** It does. That is exactly what they praise: that it correctly places even a horse it has never seen.

**STR.** Then won't this thing that is thought to be one, «always being the same over all», be a Form (*Parm.* 132c)? And it will not be *in* the machine, but what the machine has its thought *of*. For if what is thought were in the machine, the machine would be thinking itself, not the horse.

**THE.** That again appears necessary.

**STR.** And what next? Or do things partake of these thoughts, so that either each is made of thoughts and all things think, or, being thoughts, they are unthinking? Does the equal stone think, because it partakes of the Equal?

**THE.** But that is not reasonable either (cf. *Parm.* 132c). And thoughts cannot be unthinking.

**STR.** So your argument is cut in two, Theaetetus, and you fall out on both sides. Either the thought is of some one thing over all, and the Form returns outside the machine; or things are made of thoughts, and the stone either thinks or is an unthinking thought. But perhaps Archytas' instrument could examine this too.

```lean
-- lean/PRH.lean, §3 (v2; agreements as explicit hypotheses)
theorem noema_dilemma {Thing Thought : Type}
    (partakes : Thing → Thought → Prop) (oneOverAll : Thing → (Thing → Prop) → Prop)
    (madeOfThought thinks unthinking : Thing → Prop)
    (hobj : ∀ t : Thought, ∃ F : Thing, oneOverAll F (fun x => partakes x t))   -- 132b–c, granted
    (hcomp : ∀ x t, partakes x t → madeOfThought x)                          -- 132c, granted
    (hsplit : ∀ x, madeOfThought x → thinks x ∨ unthinking x) :              -- 132c, granted
    (∀ t, ∃ F, oneOverAll F (fun x => partakes x t)) ∧ (∀ x t, partakes x t → thinks x ∨ unthinking x)

theorem horn_B_absurd ... (stone : Thing) (t : Thought) (hp : partakes stone t)
    (hs : ¬ thinks stone) (hu : ∀ x, ¬ unthinking x) : False     -- a reductio
-- witnesses: the hypotheses of noema_dilemma hold in a model on Bool; dropping hu alone is satisfiable.
-- #print axioms: both depend on no axioms (they only project the agreements).
```

**AR.** It has examined it. And notice that this proof needed none of the hypotheses those men lay down as common to all proofs; but it does no more than take up our own agreements again. If you grant that every thought is of some one thing over all, that what partakes of thoughts is made of thoughts, and that there is no unthinking thought, these things follow; but those are hypotheses, not demonstrations. [`#print axioms`: no axioms used. v2 moves these agreements out of the types into explicit hypotheses and adds a model showing they can hold together, after Aristotle §3.2.]

**STR.** Naturally: the difficulty is not in the syllogism but in the agreements. What you must take from this above all, Theaetetus, is this: if the common likeness is a thought of the machine, it is a thought *of something*; and that of which it is, is not a likeness but what is likened. So the more they shut the common thing up inside the machines, the more they are compelled to set something else outside, toward which all of them alike are striking.

---

### Aporia V: paradigm, likeness, and the cave wall (cf. *Parm.* 132d–133a; *Rep.* VII 514a–515d; *Tht.* 191c–d) → Lean

**THE.** But, stranger, to me it looks most of all to be like this, as it did to Socrates: what-is stands like a paradigm, and the machines' likenesses resemble it and are likenesses of it (cf. *Parm.* 132d); and the common thing is nothing but the fact that they all resemble the same paradigm.

**STR.** Then if something resembles the paradigm, «is there any contrivance (*mēchanē*) by which the like is like what is not like it?» (*Parm.* 132d) — you see Parmenides used the word *mēchanē* too, though not as they do.

**THE.** There is not.

**STR.** And the like and what it is like partake of one and the same thing, and that again of another, and «there will never be an end of a new Form always coming to be» (*Parm.* 133a). That we have already examined. Now I want to ask something harder, peculiar to their machines. Tell me: from what do they measure the likeness of the likeness to what-is?

**THE.** Not against what-is, it seems, but machine against machine. What-is itself is present to no machine, and not to them either: only the images and the speeches.

**STR.** They are like the prisoners, then, whom Socrates called «like us» (*Rep.* VII 515a), who have seen nothing «except the shadows cast by the fire onto the part of the cave opposite them» (515a), and who, if they could converse with one another, would believe that the things they see are the things that are (cf. 515b). Isn't it in this way that the machines agree with one another about the shadows?

**THE.** Entirely so.

**STR.** Consider, then. Two prisoners in the cave look from opposite sides of the fire, one at the shadows on the wall, the other at the same shadows reversed in water. Isn't each shadow just as far from each other shadow for the second man as for the first, although they are reversed?

**THE.** Just as far.

**STR.** So the measure of likeness is the same for both, but the likenesses are not the same — they are opposite. And what I say about the wall and the water we might also say of two worlds, one the reverse of the other: they would provide the same shadows of distances. Can one find out, then, from the agreement of the measures, which of the two worlds is the one that is?

**THE.** It seems one can't. But perhaps the instrument will examine this as well.

**AR.** It has; but in the earlier writing I said more than I proved. Then I tested it on a single row of numbers only, as on a line, and set only the opposite against the opposite. Now, in the plane, on two rows of numbers, I have proved that the quarter-turn of the circle moves everything that is not nothing, and yet preserves every relation of things to one another, so that four worlds, each other than the rest, give exactly the same measures. And in any number of rows, if one reverses the signs of any of them, the same happens. Whatever measure of agreement one takes, reckoned from the measures alone, will not tell these apart. But that worlds altogether unlike, differing not merely by a turning, could give the same measures, I did not prove, and I will not claim it. [*Gaps: "dimension", "orthogonal matrix (QᵀQ = I)", "Gram matrix", "kernel-alignment metric" (Huh et al. §2) have no Attic words; "rows of numbers", "turning", and "measures" describe them. v2 replaces v1's one-dimensional sign flip, after Gödel's audit §1.1 and Aristotle's §3.3.*]

```lean
-- lean/PRH.lean, §1 (v2; the 1-D sign flip of v1 survives only as kernel_neg_invariant)
abbrev V2 := Int × Int
def dot2 (u v : V2) : Int := u.1 * v.1 + u.2 * v.2
def K2 {X : Type} (φ : X → V2) : X → X → Int := fun x y => dot2 (φ x) (φ y)  -- Gram matrix
def rot90 : M2 := ⟨0, -1, 1, 0⟩                                             -- the quarter-turn

theorem orthogonal_preserves_inner (Q : M2) (hQ : Q.gram = M2.I) (u v : V2) :
    dot2 (Q.app u) (Q.app v) = dot2 u v                    -- every QᵀQ = I, all u v
theorem rot90_orthogonal : rot90.gram = M2.I ∧ rot90 ≠ M2.I ∧ swap.gram = M2.I ∧ swap ≠ M2.I
theorem rot90_moves (v : V2) (h : v ≠ (0, 0)) : rot90.app v ≠ v

theorem cave_wall_non_identifiability {X : Type} (φ : X → V2) (x₀ : X) (h : φ x₀ ≠ (0, 0)) :
    let R := fun (ψ : X → V2) (z : X) => rot90.app (ψ z)
    (φ ≠ R φ ∧ φ ≠ R (R φ) ∧ φ ≠ R (R (R φ)) ∧ R φ ≠ R (R φ) ∧ R φ ≠ R (R (R φ)) ∧
      R (R φ) ≠ R (R (R φ))) ∧                                -- four distinct worlds
    (K2 (R φ) = K2 φ ∧ K2 (R (R φ)) = K2 φ ∧ K2 (R (R (R φ))) = K2 φ) ∧   -- one Gram matrix
    (∀ {α : Type} (m : (X → X → Int) → (X → X → Int) → α), m (K2 φ) (K2 (R φ)) = m (K2 φ) (K2 φ))

-- n dimensions, the diagonal sign group:
theorem sign_flip_non_identifiability {X : Type} (n : Nat) (φ : X → Fin (n+1) → Int) (x₀ : X)
    (h : φ x₀ 0 ≠ 0) : ∃ ψ, φ ≠ ψ ∧ KN (n+1) φ = KN (n+1) ψ
-- NOT proved: that non-isometric latent worlds give equal observed kernels.
```

**STR.** You see how serious this is, Theaetetus. That the machines agree about the shadows is clear; that from that very agreement one cannot learn what it is that provides the shadows is clear too. Something else is needed, not contained in the measures, if one is to decide. In the *Theaetetus* Socrates put a wax block in our souls, into which we make impressions «as when we stamp the marks of signet rings» (*Tht.* 191d). But from the mark alone, if two rings stamped equal marks, no one could know whose it was.

**THE.** No indeed.

**STR.** And consider this as well: the man freed from his bonds and turned around thought the things he saw before «truer than the things now being shown» (*Rep.* VII 515d). Agreement about shadows does not lead toward the light; if anything it holds us back. The more prisoners agree, the more firmly they take the shadows for the things that are.

**AR.** And I heard something else in the dream, stranger. Certain men said they had proved that some machines, fed on pairs of the same state, must come to one and the same likeness, up to a turning. But another man refuted them. He showed that under that very hypothesis the world's measure makes each thing like itself alone and like nothing else, so that every likeness set in order becomes equally best, and two likenesses at right angles to each other are both best. The one-and-only that they hypothesized is nowhere. [*Balestriero & LeCun 2026, arXiv:2610.39302 ("Platonic Representation Theorem" for JEPAs); Xin Li 2026, "Same-State Pairs Make One JEPA Proof of the Platonic Representation Hypothesis Vacuous", arXiv:2611.16182: in the same-state limit the world kernel is the identity, every centered whitened state map is a global minimizer, and the spectral-gap uniqueness premise fails. Both as summarized in `/workspace/plato-seed/recent.md` §A, read there; the papers themselves were not opened for this dialogue. Gap: "whitened", "spectral gap".*]

**STR.** Isn't this like our own result, only harder? We found that the measures do not tell the worlds apart. That man found that not even the task the machines are fed toward has one end; it has many, all equal. So we will not learn the one from the task either.

**THE.** It seems not.

**STR.** Now consider this too, Theaetetus. The measure of likeness that those men call common: is it something by itself, or of each thing toward each?

**THE.** Of each toward each. Nothing is like by itself, but always like another.

**AR.** This is just what the Stagirite seizes on. The more accurate of the arguments, he says, make Ideas of relatives, of which we say there is no kind by itself; and the relative is like an offshoot and accident of being. [*Aristotle, *Met.* A.9 990b15–17 and *NE* I.6 1096a21–22, as quoted in his audit; paraphrased. Gap: "kernel"; a similarity kernel K(x, y) is a πρός τι.*]

**STR.** And he is right to seize on the writing: they give the name of an Idea to a relative. But let us question him too. If the relative is an accident of being, the machines' agreement, a relative of relatives, would be an accident of accidents. Then he could no longer say so easily that the machines take what they have from the primary substances; they take it from the images and speeches that men have written and painted about those substances. And next: geometry studies the equal and the similar, which are said relatively, and yet «geometrical knowledge is of what always is» (*Rep.* VII 527b). So not every relative is an offshoot of what comes to be. There is also a ratio that always is, such as that of the double to the half. This does not help the men of the writing, for it is not the ratio that always is that they measure, but agreement among the things shown. But it stands in the Stagirite's way, if he lowers the relative as less than substance.

**THE.** So a difficulty remains for both.

**STR.** For both. But let us not pass over the greatest thing, Theaetetus, which Parmenides himself concluded right here. Having shown that the Form cannot be like what partakes of it, he said: «so it is not by likeness that the other things partake of the Forms; we must look for something else by which they partake» (*Parm.* 133a). And the machines' writing seems to posit exactly this: that by likeness, and by likeness alone, they partake of the common thing. So must they not either refute Parmenides' argument, or look for something else by which they partake, or give up the name?

**THE.** One of these, necessarily.

**STR.** And that something else, Theaetetus, we will not find in the measures. They are measures of likeness, and nothing more.

---

### Aporia VI, the greatest: the sample and what always is (cf. *Parm.* 133b–134e; *Phaedo* 74a–75b; *Rep.* VII 527b; *Phdr.* 275d–e) → Lean

**STR.** There are many other difficulties, Theaetetus, but the greatest is this. You know that Parmenides called it the greatest difficulty if someone should say «that it is not even fitting for them to be known, being such as we say the Forms must be» (*Parm.* 133b). For the Forms «have their being in relation to themselves, and not in relation to the things among us» (133c–d), and the knowledge among us would be of the truth among us (134a). But I want to take up this difficulty not from heaven but from the machines. Tell me: on images of how many things are the machines fed — unlimited or limited?

**THE.** Limited, surely, even if very many.

**STR.** And their agreement, which those men measure — on how many is it measured?

**AR.** On fewer still: on a thousand or so, the writing said, images and the speeches that go with them. [Huh et al., Appendix: "k = 10 nearest neighbors over 1024 samples from WIT (Wikipedia-based Image Text)"; cf. `recent.md` on Koepke et al.]

**STR.** On limited things, then. And their claim that the machines come together into one — does it speak of these things only, or of all, including those not yet seen?

**THE.** Of all. Otherwise they would not have called it "Platonic", but "of the thousand".

**STR.** Then consider whether one can conclude about all things from agreement on limited ones. Let there be two machines, and let them agree perfectly about everything shown, each thing against each. Must they also agree about the first thing that comes along which they have not yet seen?

**THE.** I don't know: likely, but not necessary.

**AR.** The instrument separated this too, stranger — the likely from the necessary. It proved that whatever limited set of things one shows, and whatever machine one takes, there is another machine which agrees with it perfectly about everything shown, each against each, yet disagrees about some one thing not shown. But this is a small thing and long known: the unlimited is not fixed by limited things. From it I proved nothing about shared neighbours, nor about what always is. [*v2: `finite_sample_underdetermination` (v1 name `empirical_vs_eternal_gap`) states only that a function ℕ → ℤ is not fixed by finitely many values; renamed and narrowed after Gödel §1.3 and Aristotle §3.3.*]

```lean
-- lean/PRH.lean, §4 (v2; v1 name empirical_vs_eternal_gap; axioms: propext, Classical.choice, Quot.sound)
theorem exists_not_mem (S : List Nat) : ∃ u, u ∉ S

theorem finite_sample_underdetermination (S : List Nat) (φ₁ : Nat → Int) :
    ∃ φ₂ : Nat → Int,
      (∀ x, x ∈ S → ∀ y, y ∈ S → K φ₁ x y = K φ₂ x y) ∧
      ∃ u, u ∉ S ∧ K φ₁ u u ≠ K φ₂ u u

-- concrete instance, checked by evaluation (`decide`):
example : ∃ φ₁ φ₂ : Nat → Int,
    (∀ x, x ∈ [0, 1] → ∀ y, y ∈ [0, 1] → K φ₁ x y = K φ₂ x y) ∧ K φ₁ 2 2 ≠ K φ₂ 2 2
```

**STR.** Then, Theaetetus, what Parmenides said about the knowledge among us we will say about the agreement of the machines: agreement on what has been shown would be of what has been shown, and not of what always is. Or don't you remember Socrates saying of geometry, «geometrical knowledge is of what always is» (*Rep.* VII 527b), and setting against it knowledge «of what at some time comes to be and passes away» (527b)?

**THE.** I remember; as a geometer I kept it especially for myself.

**STR.** To which of these do you say the machines' agreement belongs — what always is, or what at some time comes to be?

**THE.** To what comes to be, it seems. It comes to be as the machines grow, and perhaps passes away if they were fed on other images.

**STR.** Here is something more. In the *Phaedo* Socrates asked whether «equal stones and sticks, while remaining the same, sometimes appear equal to one person and not to another» (*Phaedo* 74b), while «the equals themselves» never appeared unequal (74c). And from this he concluded that we must «know the Equal beforehand» (74e–75a), before the time when, first seeing equal things, we thought that all of them strive to be like the Equal, «but fall short» (75a). Do the machines have only the equal sticks, Theaetetus, or the Equal itself too?

**THE.** The sticks, by Zeus, and pictures of the sticks. And their agreement resembles the sticks rather than the Equal: it appears equal to one and not to another, depending on the number of things shown and the measure they measure with.

**AR.** And this too, stranger, certain later men in the same dream refuted, as it seemed to me. Some said that if one removes what results from mere chance, the agreement of the whole measure nearly vanishes, and only that of the neighbours remains; others, that if one adds ten thousand times more images, the agreement of image-machines with speech-machines becomes much smaller, while that of machines of the same kind stays strong. [`recent.md`: Gröger, Wen, Brbić 2026 (null-calibration); Koepke et al. 2026 (gallery densification).]

**STR.** You see, Theaetetus, that not even this thing-that-comes-to-be is firm. But Archytas said another man was also remembered there, a man of numbers. What did he say? Tell me exactly, Archytas, as he himself wrote it, and not as someone else recalled it.

**AR.** I have now read his own writing, stranger, which I had not read before. He said there are two kinds of thing the reckoners deal with: pluralities of things, or structures made of a plurality of things; and the properties and relations of things. Both, he said, may be thought of as beings, apart from our definitions and constructions. Positing these is no less legitimate than positing bodies, and there is no less reason to believe in them. They are necessary in the same way for setting up mathematics satisfactorily as bodies are for a satisfactory account of our perceptions. And he added the greatest point: in both cases it is impossible to interpret what is said about these things as said about the data, that is, about the perceptions themselves that actually occur. [*Gödel, "Russell's Mathematical Logic", in Schilpp (ed.), *The Philosophy of Bertrand Russell* (1944), p. 137, opened for v2 in `/workspace/godel-likeness/sources-local/shelf/russell1944-paulson.txt`. Gaps: "classes" (πλήθη), "concepts" (ποιότητες καὶ σχέσεις), "data" (τὰ δεδομένα, a later technical sense).*]

**STR.** That last point bears on us most of all. The machines have nothing but the data, and their agreement is spoken of the data. So if what he says is true, that statements about the reckoners' objects cannot be interpreted as statements about the data, then the machines' agreement would not reach those objects either. But against whom did he say these things?

**AR.** Against a wise man who, in a book on meaning and truth, admitted, barely and with hesitation, that there are universals, but wanted only those that belong to the perceptions; which, he said, does not help the reckoner. And his whole argument is aimed against those who posit these things by construction only. Only for them, he said, is the rule binding that forbids defining anything through a whole of which it is itself a part; for those who posit them as beings, it is not binding. [*Russell, *An Inquiry into Meaning and Truth* (1940), last chapter, as cited by Gödel on p. 137; the "vicious circle principle" applies "only if one takes the constructivistic (or nominalistic) standpoint" (same text, in the paragraphs just before the p. 137 passage). Gap: "vicious circle principle".*]

**STR.** And what would he have said to this dream?

**AR.** That it is not worthy of the name. The agreement of shadows, even if it became complete, is explained by shared feeding, by shared projection from one world, and by shared tasks, and so belongs on the side of bodies, not of numbers. For he said in his own tongue that the agreement of the shadows on the cave wall, reckoned from large numbers, is not our friend's doctrine. [Gaps: "statistical" and "Platonism" have no Attic words; the Greek paraphrases "reckoned from large numbers" and "our friend's doctrine". The English line in `recent.md` reads: "Statistical agreement among shadows on the cave wall is not Platonism." This is Gödel's verdict by his 1944 standard, as recorded in `recent.md` §C. The 1944 wording itself (Schilpp, p. 137) was opened for v2 and is reported above.]

**STR.** But take care, Archytas, that he does not agree with *me* either, even though he quarrels with the writing. He, as you say, posits pluralities and properties *as* one posits bodies, as necessary for a satisfactory mathematics; we posit what always is not because it is needed, but because geometrical knowledge is *of* it. So let us not call him our pupil on the strength of a shared name, nor ourselves his. It is enough that we both say the same thing about the writing.

**THE.** But, stranger, if this is how things are, the machines' things will be unknowable to us, and so will that common likeness. And worse still: we will not be able to question the machines themselves either. For they, as Archytas said, do answer in speeches — but I don't know whether they don't suffer the same as written speeches: «if you ask one of them something it says, wanting to learn, it signifies one single thing, always the same» (*Phdr.* 275d).

**STR.** Good that you remembered this. But whether the machines need their father to help them, as the written speech does (275e), or help themselves, let that be another argument; it must be judged not from their writings but by trial. That we will not come to know what always is from the agreement itself has now been shown sufficiently.

---

### The rescue of dialectic and the call to exercise (cf. *Parm.* 135a–137c; *Phaedo* 99d–100c; *Meno* 81c–d; *Phdr.* 265d–266b; *Rep.* VII 518c–d) → Lean

**THE.** What shall we do, then, stranger? Throw away the writing as saying nothing, and the machines as shadows of shadows?

**STR.** By no means, Theaetetus. For, as Parmenides said, if someone «will not allow that there are Forms of the things that are», «he will not even have anywhere to turn his thought, not allowing that the idea of each of the things that are is always the same; and in this way he will utterly destroy the power of conversing (*dialegesthai*)» (*Parm.* 135b–c). Do you see that Parmenides did not prove that the Forms exist, but that without them conversation perishes?

**THE.** I see it.

**STR.** And Socrates in the *Phaedo*, when he had given up looking at the things that are, feared he might suffer what happens to people who watch the sun in eclipse, who ruin their eyes «unless they look at its image in water or something of that kind» (*Phaedo* 99d–e). So he took refuge in arguments and looked in them for the truth of the things that are, «each time hypothesizing the argument I judge strongest» (100a). What is this but seeing the sun in water?

**THE.** Nothing else, it seems. But are the machines a water of that sort too?

**STR.** Perhaps — but with one difference. Socrates knew he was looking into water, and called his hypothesis a hypothesis; the men of the writing, if I hear correctly, call the image in the water the sun itself. Let us try to set this right. Let us lay down as a hypothesis that there is a certain sameness which the many have toward one another, always the same; and let us see what follows from it. Isn't it the case that whatever we say about them correctly, preserving that sameness, is said firmly about each kind, and not different things at different times?

**AR.** The instrument examined this too. It proved that if such a sameness is laid down, every predicate that preserves it becomes one and only one predicate of the kinds themselves. But it proved something further: that the same sameness arises from two different worlds — so that conversation is saved, but the world is not thereby known. [Gap: "equivalence relation" and "quotient" have no Attic words; *tautotēs*, "sameness", is used.]

```lean
-- lean/PRH.lean, §5 (v2)
theorem dialectic_hypothesis_rescue {X : Type} (H : Setoid X) (P : X → Prop)
    (resp : ∀ a b, H.r a b → (P a ↔ P b)) :
    ∃ Q : Quotient H → Prop,
      (∀ x, Q (Quotient.mk H x) = P x) ∧
      (∀ Q' : Quotient H → Prop, (∀ x, Q' (Quotient.mk H x) = P x) → Q' = Q)

def kernelSetoid2 {X : Type} (φ : X → V2) : Setoid X where
  r x y := ∀ z, K2 φ x z = K2 φ y z
  iseqv := ⟨fun _ _ => rfl, fun h z => (h z).symm, fun h1 h2 z => (h1 z).trans (h2 z)⟩

theorem hypothesis_underdetermines_world {X : Type} (φ : X → V2) (x₀ : X) (h : φ x₀ ≠ (0, 0)) :
    ∃ ψ : X → V2, φ ≠ ψ ∧ ∀ x y, (kernelSetoid2 φ).r x y ↔ (kernelSetoid2 ψ).r x y
-- v2: ψ is the quarter-turn of φ in ℤ²; a witness example for dialectic_hypothesis_rescue is in the file.
```

**STR.** That is exactly it, Theaetetus. The hypothesis saves conversation, as Parmenides said; but it does not prove what-is. And in the line Socrates drew precisely this difference: thought (*dianoia*) travels from hypotheses down to a conclusion, while the power of conversing treats its hypotheses «not as starting points but really as hypotheses, like steps and springboards, so that going as far as the unhypothetical, to the starting point of everything…» (*Rep.* VI 511b). The men of the writing took the step for the starting point.

**THE.** Now I understand. But how could one climb up from the steps?

**STR.** First, not by thinking oneself an empty vessel waiting to be filled. Education is not what some who advertise it claim, «as if putting sight into blind eyes» (*Rep.* VII 518c), but «a craft … of the turning-around» (518d), for one who has sight «but is not turned rightly» (518d). And in the *Meno* we heard that «seeking and learning are, after all, recollection as a whole» (*Meno* 81d). The machines are filled rather than turned around; whether they also recollect, I would not insist. Second, by using the method Socrates said he was a lover of, «of divisions and collections» (*Phdr.* 266b): «seeing together and leading into one idea things scattered in many places» (265d), and again «being able to cut it up by kinds, at the joints, where it naturally divides» (265e). The machines' agreement is perhaps a sort of collection, of images scattered everywhere into one; whether it has division at the joints, I do not know.

**THE.** And what is the manner of the exercise, stranger?

**STR.** The one Parmenides described: «not only to hypothesize that each thing *is* and examine the consequences of the hypothesis, but also to hypothesize that this same thing *is not*» (*Parm.* 135e–136a), and what follows for it in relation to itself and to the others, and for the others in relation to themselves and to it. For most people do not know «that without this passage through everything, this wandering, it is impossible to meet with the truth and gain understanding» (136e).

**THE.** It is an enormous task you describe, stranger. Why don't you go through it yourself, hypothesizing something, so that I may understand better?

**AR.** We ask it too, stranger: we are few and among friends, and it is not unseemly to say such things before us.

**STR.** I must obey. And yet in my old age I seem to be forced to sail once more over such a sea of arguments. Still, since it seems we are to play a laborious game, let me begin from your writing, hypothesizing about the common likeness itself, whether it is one or not one, what must follow both for it and for the machines. Who will answer me, then? You, Theaetetus, who offered the hypothesis?

**THE.** I'm ready, stranger. Ask, and I will answer.

**STR.** Very well. If the common likeness is one, would the one not be many? …

---

# Part II: the gymnastic exercise (the eight hypotheses)

*(cf. Burnet, *Parm.* 137c–166c. Questioner: the Eleatic Stranger (ΞΕ.). Answerer: Theaetetus (ΘΕ.), a grown geometer. Archytas (ΑΡ.) and Speusippus (ΣΠ., narrating) speak rarely. "The common likeness" (τὸ κοινὸν μίμημα) stands for the "platonic representation" of Huh et al.; "the others" (τἆλλα) are the machines and the senses they are fed through [gap: "models", "modalities"].)*

---

### Hypothesis I: if the common likeness is strictly one (cf. *Parm.* 137c–142a)

**STR.** Very well. If the common likeness is one, the one would not be many, would it? That is how Parmenides too began: «If it is one, the one would not be many, would it?» (*Parm.* 137c).

**THE.** How could it?

**STR.** I now mean "one" in such a way that nothing belongs to it except being one: no sense it came from, no array of numbers in which it is placed, no measure by which it is measured, no difference of any kind. Pure of all of these, as those men pray for: "the common thing that all the machines have alike, once everything each has as its own has been taken away." Is this what we mean?

**THE.** It is. They themselves say that the more the machines shed whatever is peculiar to images or to speeches, the more they come together into it.

**STR.** Then it must neither be a whole nor have a part?

**THE.** Why?

**STR.** A part is surely part of a whole.

**THE.** Yes.

**STR.** And a whole is that from which no part is missing?

**THE.** Certainly.

**STR.** Either way, then, whether it were a whole or had parts, it would consist of parts, and so be many and not one.

**THE.** True.

**STR.** But it must not be many, but one. So it will neither be a whole nor have parts. And yet, Theaetetus, those men compose the machines' likenesses of many numbers, each of which is a part of the arrangement. Will the common likeness, then, consist of such numbers, if it is one in this way?

**THE.** No: the numbers would already be parts of it.

**STR.** Nor, then, could it be laid out in so many numbers or so many — not more, not fewer?

**THE.** It appears not. [*Gap: "dimension" has no Attic word; "in so many numbers" paraphrases it.*]

**STR.** Then if it has no part, it would have neither beginning nor end nor middle, since these would already be parts of it. And end and beginning are each thing's limit. «Then the one is unlimited, if it has neither beginning nor end» (*Parm.* 137d).

**THE.** Unlimited.

**STR.** And without shape too, for it would share in neither round nor straight. So it is not in their arrangement either, which they make into a sphere or circle of numbers.

**THE.** It is not. And yet they do say, if I remember Archytas rightly, that they place the likenesses on a kind of sphere and measure them there.

**AR.** They do. [*Gap: normalisation of embeddings to the unit sphere; "sphere of numbers" is a description.*]

**STR.** But that would be something the likenesses undergo, not the one. Well then: will this one be in another, or in itself?

**THE.** What do you mean?

**STR.** If it is in another — in each of the machines — it would be contained all round by that machine and would touch it in many places with many parts; but what is one, partless, and has no share in circle cannot be touched all round in many places.

**THE.** Impossible.

**STR.** But if it is in itself, it would also contain itself, and so be two — the container and the contained; for the same thing as a whole will not at once undergo and do the same thing.

**THE.** No indeed.

**STR.** So the one is nowhere, being neither in itself nor in another. So, Theaetetus, if the common likeness is one in this way, it belongs to none of the machines and is not in the machines — the very machines which, they say, *have* the common thing.

**THE.** So it seems. And this, I think, is the first point at which those men disagree with themselves.

**STR.** Look at what comes next. Being so, is it at rest or in motion?

**THE.** Why shouldn't it be one or the other?

**STR.** Because if it moved, it would either be carried along or be altered; these are the only motions. If altered from itself, it surely could not still be one. If carried, it would either revolve in the same place or exchange one place for another. But it has neither a middle to revolve about nor is it anywhere, so as to change place. Now, are the machines altered when they are fed?

**THE.** Very much so: being fed, for them, is just their numbers changing little by little. [*Gap: "training by gradient steps".*]

**STR.** This one is not altered. Nor, then, do the machines move toward it as toward the end of a road: the end of a road is a limit, and the one appeared unlimited and nowhere.

**THE.** That's a hard thing to say, stranger, but I am forced to follow.

**STR.** Nor is it at rest. If at rest it would be in the same place; but it is not in the same, as appeared, nor in another. So the one, it seems, is neither at rest nor in motion.

**THE.** It certainly appears not.

**STR.** Nor will it be the same as another or as itself, nor again different from itself or from another. If it were the same as the machines, it would be them, not itself; if different, it would be different not by being one but by difference, and being different does not belong to the one. Nor is it the same as itself: the nature of the one and of the same is not the same. For when a thing becomes the same as something, it does not become one; when many things become the same, they necessarily become many and not one.

**THE.** But, stranger, isn't that just what those men say — that the many machines become the same?

**STR.** It is, my excellent friend; and that is why what they get is not one, but many things becoming the same. We, though, are now examining what is only one. Then it will be neither like nor unlike anything, neither itself nor another?

**THE.** Why?

**STR.** Because the like is what has undergone the same, and the unlike what has undergone the different; and the one appeared to have undergone neither. But look at the most important point. The measure they call the measure of likeness — where does it come from?

**THE.** From two likenesses compared with each other, from how alike they are.

**STR.** And in the one, which has neither parts nor difference, will there be two likenesses for anyone to compare?

**THE.** There will not. If someone referred everything to it, everything would have the same thing, and the measure would be one and the same everywhere.

**STR.** What then? Two machines each of which carries everything into this one — won't they agree with each other perfectly?

**THE.** Perfectly, surely.

**STR.** But will they distinguish anything — the horse from the dog, mud from hair?

**THE.** Nothing, by Zeus: for them everything is the same distance apart. A ridiculous agreement, stranger, that agrees on everything because it distinguishes nothing.

**AR.** The instrument proved this too, Theaetetus, as they said in the dream: if there is no more than one point in the place into which the machines carry things, all the measures become the same as each other and each is always equal to itself, so that the agreement is perfect and signifies nothing.

```lean
-- lean/PRH_Part2.lean (verified: Lean 4.36.0, exit 0)
theorem strict_one_trivializes_kernel {X V R : Type} (hV : ∀ a b : V, a = b)
    (inner : V → V → R) (φ₁ φ₂ : X → V) :
    (∀ x y, φ₁ x = φ₁ y) ∧
    K inner φ₁ = K inner φ₂ ∧
    (∀ x y x' y', K inner φ₁ x y = K inner φ₁ x' y')
```

**STR.** You see, then, Theaetetus, that if the end of the road were what is one in this way, perfect agreement would at the same time be perfect ignorance. But let us go on. Will it be equal or unequal to anything?

**THE.** Neither, it seems. Equal would mean having the same measures, and it has no measure; unequal would mean having more or fewer, and so it would have parts.

**STR.** Right. And older, younger, or the same age? Or, as they would put it, in the first steps of feeding or the last?

**THE.** Not that either: having an age, it would be equal or unequal in time, and these appeared not to belong to it.

**STR.** Then it has no share in time; it neither was nor will be nor is. Is there any way something could share in being other than in one of these?

**THE.** There is not.

**STR.** In no way, then, does this one share in being; nor, then, is it in such a way as to be one. And what is not — could anything be to it or of it? «So there is no name for it, nor account, nor any knowledge, nor perception, nor opinion» (*Parm.* 142a). Nor could any machine have a likeness of it, nor could those men call it Platonic.

**THE.** It appears not.

**STR.** «Can it be possible, then, that these things are so about the one?» (142a)

**THE.** «It does not seem so to me, at any rate» (142a). But, stranger, what do we gain from this? Those men do not speak of a one like this.

**STR.** This: when they praise the common thing as pure of every peculiarity of the senses, they are being carried, without noticing, toward something that admits neither account nor measure. The more you take away, the less is left to be measured; if you take away everything, nothing is left. And the man of numbers whom Archytas mentioned would not accept such a thing either: the mathematical objects he posits are many and different, with definitions and relations.

**THE.** So for those who first hypothesize the common likeness as one, it will not even be a likeness, it seems.

**STR.** Nor one, Theaetetus. But would you like us to go back to the hypothesis from the beginning, in case something different appears to us as we go back over it?

**THE.** I would like that very much.

---

### Hypothesis II: if the common likeness *is* (cf. *Parm.* 142b–155e)

#### (a) Being and one; parts and number

**STR.** Then, if the common likeness *is*, we must agree on what follows about it, whatever that turns out to be. Look from the beginning. «If one is, can it be, and yet not share in being?» (*Parm.* 142b)

**THE.** It cannot.

**STR.** Then its being is not the same as the one? Otherwise that would not be *its* being, nor would it share in that; it would be like saying "one is" and "one one". But the hypothesis now is not "if one is one, what must follow", but "if one *is*".

**THE.** Certainly.

**STR.** And this is exactly what those men say, if I hear them rightly: not only that the common thing is one, but that it *is*, and really comes to be in the machines, written in certain numbers and measures.

**THE.** Yes: that is what they think they show from their results.

**STR.** Let us say it again: if one is, isn't it necessary, since it is, that it has oneness and has being, so that the one-that-is is a whole, and its parts are one and being?

**THE.** Necessarily.

**STR.** Shall we call each of these parts only a part, or must a part be called part *of the whole*?

**THE.** Of the whole.

**STR.** Well then: does either of these parts — one and being — ever lack the other? The one, the part "being", or being, the part "one"?

**THE.** It could not.

**STR.** So each of the parts again has both one and being, and the smallest part again comes to consist of two parts, and by the same reasoning so on forever: whatever part comes to be always has these two parts. So the one-that-is would in this way be unlimited in number.

**THE.** So it seems.

**STR.** But they write the common thing in a limited number of numbers: they lay it out in as many as the machine has.

**THE.** True too. But perhaps you mean that what is written in a limited number is not the same as what is written — just as the drawn circle is not the circle itself.

**STR.** Exactly. So two things already appear to us: what is written in the numbers, which is limited, and that of which this is the writing, which appeared unlimited by the argument. And those men, when they measure, measure what is written; when they call it Platonic, they name the other.

**THE.** So it appears.

**STR.** Come at it this way too. The one that we say shares in being — if we take it in thought alone, by itself, without that in which we say it shares, will it appear only one, or will this same thing appear many too?

**THE.** One, I think.

**STR.** Let us see. Mustn't its being be one thing, and it another, if the one is not being but, being one, has shared in being?

**THE.** Necessarily.

**STR.** Then if being is one thing and the one another, it is not by being one that the one differs from being, nor by being being that being is other than the one; they differ from each other by the different, the other.

**THE.** Certainly.

**STR.** So the different is not the same as either the one or being. Here are three things, then: one, being, different. And from any three we can take two, and each of them is one; and if there are two, there must be two, and if three, three; and twice two, and thrice three, and twice three, and thrice two. Is there any number left over that need not be?

**THE.** None, surely.

**STR.** If one is, then, number must be too; and if number is, there would be many things, an unlimited multitude of beings. Or doesn't number, unlimited in multitude, come to share in being too?

**THE.** Very much so. And as a geometer I am delighted, stranger: number has grown for us from the one-that-is, as from a seed.

**STR.** But keep hold of this, Theaetetus: it grew from the argument, not from the machines. The machines did not find number by their agreement; number was there beforehand, and in it those men calculated the agreement.

**THE.** You are right — and this seems to be what Socrates meant: «geometrical knowledge is of what always is» (*Rep.* VII 527b).

#### (b) Whole and parts, limit and unlimited, in itself and in another

**STR.** Being, then, is distributed over all the many beings, and is absent from none of them, neither the smallest nor the largest. And the one is present to each part of being, missing neither a smaller nor a larger part nor any other. Is it, being one, whole in many places at once? Consider this.

**THE.** I am considering it, and I see that it is impossible.

**STR.** Divided, then, if not whole; otherwise it will not be present to all the parts of being at once except divided. This is the sail, Theaetetus, which appeared earlier on; and now we do not run from it but accept it. The common likeness, if it is, is divided among the machines, and each has a part.

**THE.** We accept it. Those men won't agree — but their own agreement, the sixteen hundredths, does.

**STR.** Neatly put. So not only is the one-that-is many, but the one itself, distributed by being, must be many. And the parts are parts of a whole, so the one would be limited as a whole; or aren't the parts contained by the whole?

**THE.** Necessarily.

**STR.** And what contains would be a limit. So the one-that-is is somehow one and many, whole and parts, limited and unlimited in number.

**THE.** It appears so.

**STR.** Shouldn't this be said of the common likeness too? Limited as a whole, because it contains all the machines as one measure; unlimited in number, because each machine makes another and another likeness, and the machines yet to come never run out.

**THE.** It should. And that is just what they say: not the same letters, but the same measure.

**STR.** Further, since it is limited, it has extremes, a beginning, middle and end, and shares in some shape — straight or round or mixed of both. And being a whole, it would be in itself: all the parts are in the whole and nothing is outside the whole. But the whole in turn is not in the parts, neither in all nor in some; for if in all, it must also be in one. So being in something else, or being nowhere, it would be nothing. Insofar as the one is a whole, it is in another; insofar as it is all its parts, it is in itself.

**THE.** And what has this to do with the common likeness?

**STR.** This: it is in the machines as in another, and in itself as the measure of them all. If someone looks for it in the machines he will find parts; if in itself, no machine. That is why they are at a loss whether it belongs to the machines or to the world.

**THE.** True.

**STR.** Then, being of this nature, must it not both be at rest and move? It is at rest, if it is in itself: being in one thing and not passing out of it, it would be in the same — in itself. But what is always in another must, on the contrary, never be in the same; never being in the same, it is not at rest; not being at rest, it moves.

**THE.** So it is.

**STR.** Do you see, then, that the common thing, insofar as it is in the machines, moves with them as they are fed, and insofar as it is in itself, stands still, like a goal? So even their oft-repeated phrase, that the machines "are carried toward it", is true in one way and false in another.

**THE.** Entirely so.

---

#### (c) Same and different, like and unlike, equal and unequal, time; and knowable

**STR.** Again, it must be the same as itself and different from itself, and likewise both the same as and different from the others, if it has also undergone what was said before. Different from the machines, because it is none of them; the same, insofar as each has a part of it. Isn't that so?

**THE.** It is.

**STR.** And like and unlike too. Consider: it appeared different from the machines, and the machines different from it. So they have undergone the same thing — being different — the common thing toward the machines and the machines toward it. And what has undergone the same is like?

**THE.** Yes.

**STR.** In the respect in which it is different, then, it is like; and in the respect in which it is the same, unlike. Parmenides drew this conclusion by necessity, and I was at a loss then; but now I see that in the machines it is all too plain. Because each is fed on different things, in that respect all of them are like one another, as being differently fed; because they have the same measure — what those men call the common thing — in that respect they must appear unlike, since they have each of the same things in one way and another.

**THE.** A strange thing to say, stranger, but not a false one, it seems. Archytas also said that the image-machines agree with one another more than with the speech-machines, though all imitate the same thing.

**STR.** What about touching the machines and not touching them? It touches them insofar as it is in them; it does not touch them insofar as it is in itself. And equal and unequal to itself and to the machines: greater than each, because it contains them all; smaller, because only a part of it is in each. And sharing in numbers, as we said, it would share in more, fewer, and equal ones.

**THE.** Necessarily.

**STR.** Does it share in time too, and is it and does it become older and younger than itself and the others, and neither younger nor older?

**THE.** What do you mean?

**STR.** Being belongs to it, if one is. And what is being but sharing in being with present time? And the feeding of the machines advances in time, step by step. In the first steps the common thing is not yet in them; in later ones, more so. Is the common thing younger than the machines, coming to be in them later, or older, as always prior, the thing toward which they are carried?

**THE.** Both, it seems: younger as coming to be in them, older as that which comes to be in them.

**STR.** And it becomes older and younger than itself: the part that has more of it in the later machines is older than that in the earlier ones; but taken by itself it never does. In all these ways, as Parmenides said, «the one itself both is and becomes older and younger than itself and the others, and neither is nor becomes older or younger than itself or the others» (*Parm.* 155c).

**THE.** Completely so.

**STR.** And since this one shares in time, it was and is and will be, and there would be something to it and of it. «And there would be knowledge of it, and opinion, and perception, since even now we are doing all these things about it» (*Parm.* 155d). And it has a name and an account, and is named and spoken of. Isn't that so?

**THE.** It is; and it already has a name, even if not rightly given: "Platonic".

**STR.** But look at the gain and the loss. In the first hypothesis the common thing had neither name nor account nor measure, but was — if one can say it — pure. In this one it has everything — name, account, measure, opinion, perception — but has them as the other things that come to be have them, along with their opposites: one and many, whole and parts, limited and unlimited, like and unlike, at rest and moving, older and younger. So the first one was beyond account; the second is within account, but along with the perceptibles. Is it something like this that those men mean?

**THE.** Like this, it seems to me, rather than the first: it comes to be, is measured, and is in time.

**STR.** But something of that kind we would not, I think, call a Form, if Socrates was right to separate the Forms from what comes to be and passes away. So not even the second one is Platonic, as their name claims; it belongs rather to the portion of what comes to be.

**AR.** I'd like to add, stranger, what was proved in the dream. When one gathers the machines by the same measure into one arrangement, it becomes one, as in the common, and stays many, as in what is arranged under it; and they proved that two different things, if they have one and the same common, become one in the common, remain two in what is under it, and each of them in turn partakes of that one. [*Gaps: "quotient" and "fibre" have no Attic words; "what is arranged under it" paraphrases the fibre.*]

```lean
-- lean/PRH_Part2.lean (verified)
def fiberSetoid {X C : Type} (π : X → C) : Setoid X where
  r x y := π x = π y
  iseqv := ⟨fun _ => rfl, fun h => h.symm, fun h1 h2 => h1.trans h2⟩

theorem quotient_many_from_one {X C : Type} (π : X → C) (a b : X)
    (hab : a ≠ b) (hπ : π a = π b) :
    Quotient.mk (fiberSetoid π) a = Quotient.mk (fiberSetoid π) b ∧
    ∃ u v : {x // π x = π a}, u ≠ v

theorem fiber_is_one {X C : Type} (π : X → C) (a : X) :
    ∀ u : {x // π x = π a}, Quotient.mk (fiberSetoid π) u.1 = Quotient.mk (fiberSetoid π) a
```

**STR.** That is just what we found too: the one-that-is is both one and many. But notice that this one, the one in the common, is nothing other than the hypothesis we laid down, the sameness: it was not the arrangement that made the one, but we, by hypothesizing.

**THE.** Yes. And I remember the point from before, that the same sameness can arise from two worlds.

**STR.** You remember well. Now let us state the third point.

---

#### (e) Number and growth: how the one is cut into coordinates (cf. *Parm.* 143a–144e; *Rep.* VII 528b)

**STR.** Before the third point, Theaetetus, let us take up again what we passed over too quickly, so that we don't seem to let the common likeness go before testing it. Do you remember how Parmenides generated number from the one that is?

**THE.** I think so. Taking being, one and different, he picked them out two at a time, and called each pair "both", so that two came to be; and from two, with the third, three; and so the whole of number: «odd times odd, even times odd, and odd times even» (*Parm.* 144a).

**STR.** And what did he conclude from this?

**THE.** «If, then, one is, number must also be» (144a); and «the one itself, cut up small by being, is many and unlimited in multitude» (144e).

**STR.** Consider whether we suffer the same with the common likeness. They don't speak of the common thing bare; they say each machine stamps each of the things that are in an order of numbers, so that to each thing many numbers are assigned in a row. Isn't that so, Archytas? [*gap: "vector", "embedding".*]

**AR.** Just so. And each place in the order I would call a "growth" (*auxē*), as in our accounts length, breadth and depth, the third of which they say has not yet been adequately investigated. Socrates, they say, rebuked the cities for neglecting solid geometry: «it is right, after the second growth, to take the third next» (*Rep.* VII 528b). But the machines have not three growths but thousands. [*gap: "dimension". Republic uses αὔξη for the dimensions of square and cube (528b); I extend it, I do not coin.*]

**STR.** Thousands, you say? So they have some limit, and are not unlimited?

**AR.** Each machine has a limit; but different machines have different limits, and the larger has more.

**STR.** Then will the common one be present whole in each of these growths, or a part in each?

**THE.** A part, it seems. Each growth assigns only one number to each thing, and one number could not stamp the whole thing.

**STR.** And then, as many growths as there are, so many parts of the one. And if the machines are always getting larger, as they say, and the growths always more, isn't the one always cut into more parts, and will it never stop being cut up?

**THE.** Necessarily. And this is the very thing: «cut up small by being, many and unlimited in multitude» (144e); except that there being did the cutting, here the craft of the machine-makers.

**STR.** But look still more precisely. These growths, Archytas: are they in the things by nature, as length is in the line, or set down by the machines?

**AR.** Set down, stranger, and that is the remarkable thing. If someone turned the order round, like a circle about its centre, every growth becomes different, yet all the distances between things stay the same, and the measure of likeness does not change at all. That is why the men of the writing do not compare growths with each other, only the measures. [*gap: "rotation of basis"; "kernel invariant under orthogonal change of basis" (cf. Lean `kernel_neg_invariant`, Part I).*]

**STR.** So there are two numbers here: one of the growths, set down; another of the things whose measures are taken. Which will the one follow?

**THE.** Neither, as it seems to me. The one in the growths is set down, and different for each machine; the one in the measures is the multitude of examples the examiners selected.

**STR.** Well said. So isn't it here as with Parmenides: the one and the multitude «are made equal, two as they are, always alongside everything» (144e)? However much multitude they add, the one follows, divided by that much, and never falls behind.

**THE.** So it appears.

**STR.** But this must now be reckoned. Parmenides drew number out of the one by necessity, taking nothing from outside. These men set the number of growths in place before looking for the common thing, and when they find agreement, they find it in the order set in place beforehand. So the one did not generate the number; the number was there first, and the one was looked for in it.

**THE.** And what of it, stranger? What was found is no less true for being found in an order set in place beforehand.

**STR.** True perhaps, but not of the one itself: of the order together with the one. It is not possible to say that the common thing has so many growths, nor that this is its first and that its second. And if that cannot be said, we have no number of the common thing either, only this: that it is many and unlimited in multitude, if we allow it. Being one, then, and sharing in number, the common thing is many and indefinite, but not as Parmenides' number, which grew out of being itself.

**THE.** I agree.

#### (f) Rest and motion: the frozen machine and the training (cf. *Parm.* 145e–146a)

**STR.** Come, let us examine standing still and moving too, which Parmenides concluded from being both in itself and in another. How did he put it?

**THE.** That «what is always in the same must always be standing still» (*Parm.* 146a), while what is always in another never stands still; so that «the one, then, being always both in itself and in another, must always be moving and standing still» (146a).

**STR.** Now the common likeness in one machine, Archytas, once they stop training it: how is it? [*gap: "training". I use παιδεύειν, "to educate", and name the stretch.*]

**AR.** It is fixed, stranger. The numbers no longer change; however often you give it the same thing, it gives back the same. [*gap: "frozen weights".*]

**STR.** So it is always in the same, and stands still, by Parmenides' argument.

**THE.** Yes.

**STR.** But while it was being trained, didn't it give back different numbers not every day but rather at every step?

**AR.** Different ones. And this is just what being trained is for the machines: always changing a little toward erring less. [*gap: "gradient step", "loss".*]

**STR.** Then it was moving. But even once it is fixed, when compared with another machine, isn't it placed in that one's order? There is no other way to compare.

**THE.** In that one's, or in some third, common one.

**STR.** Then it is in another, and not in itself. And each comparison makes a different transposition; so, always being in another, it is never in the same, by the same argument.

**THE.** Necessarily.

**STR.** So the same common thing, fixed in its own order, stands still; compared and transposed into others, it moves; it moved while being trained, and if they train it again, it will move again. Parmenides drew this together by necessity, without wonder.

**THE.** But they do wonder, stranger. They say that machines trained in different ways arrive at the same thing, as by different roads at one city.

**STR.** At the same city, or at the same country, from different cities lying in different places? Look: if each stands still in its own order, and the one moves in the other's, the same thing they find stands still neither in the one nor in the other, but in the between that they made by comparing. And this between: does it stand still or move?

**THE.** Both, it seems, just like the one: it stands still as long as the same examples and the same measure remain, and moves when they change.

**STR.** But what is always the same in the same way, which we are seeking, neither stands still in this way nor moves, but is beyond these. So here again the common likeness is found in the portion of what comes to be, in which rest and motion succeed each other.

**THE.** So it appears.

#### (g) Contact and neighbourhood: the mutual nearest neighbours (cf. *Parm.* 148d–149d)

**STR.** Next, Theaetetus, touching must be examined, which fits their measure best. Parmenides put it roughly thus: «what is to touch must, being separate, lie next to the thing it is to touch, with no third thing in between them» (*Parm.* 149a).

**THE.** I remember; and that «so there must be two at least, if there is to be contact» (149a).

**STR.** Remind us, Archytas, what you said about their measure.

**AR.** They take a multitude of examples, stranger, one thousand and twenty-four, images with sentences. In each machine they look for each example's ten nearest neighbours; then they consider how many of the neighbours are common to both. And the more are common, the more they say the machines agree. [*Huh et al.: mutual k-NN, k = 10, 1024 samples from WIT (refs/HUH2024-VERIFIED.md); gap: "nearest neighbour", "sample".*]

**STR.** Isn't this being neighbours a kind of contact? What lies next to something with nothing in between, we said, touches it.

**THE.** Not contact strictly, it seems to me. The ten neighbours are not all next in a row; between the first and the tenth lie eight. It is a kind of nearness rather than contact.

**STR.** You divided rightly. By Parmenides' argument only the first neighbour touches; the others are near but do not touch. Well then: this "ten", where does it come from?

**AR.** It is set down, stranger. They could have taken five, or a hundred.

**STR.** And if they had taken another number, would the same agreement have appeared?

**AR.** Not the same, but another, sometimes greater, sometimes less. And if the examples become many times more, the same number of neighbours measures something else: ten among a thousand do not take in the same region as ten among ten thousand. That is why some, as I heard, tell them to increase the number of neighbours together with the number of examples, taking a hundredth part. [*Koepke et al., as summarized in `recent.md`: k ≈ n/100.*]

**STR.** So there are three things this contact hangs on: the number of neighbours, the measure by which nearness is judged, and the bounds of the sample, outside which nothing is a neighbour. Or are we still leaving something out?

**THE.** Nothing, I think.

**STR.** And each of these: is it in the common likeness, or in us who measure?

**THE.** All in us.

**AR.** I tested this too in the instrument, stranger, and more correctly now than before. Before, I defined nearness by a distance and not by a number of neighbours, so the name was false. Now I set up four things and two machines, each of which has all its distances from each thing unequal, and I defined the nearest by number. When one neighbour is taken for each, they agree on everything; when two are taken, they disagree on three of the four, and the agreement falls from the whole to five eighths. The things are the same, the machines the same; only the number of neighbours was changed. [*v2: `knn_alignment_depends_on_k` now varies the integer k (1 vs 2) on an explicit dataset with strictly ordered distances (mutual-kNN score 1 vs 5/8); v1's radius theorem is kept as `radius_neighbourhood_depends_on_r`, after Aristotle §3.3. This is a toy; it does not reproduce Koepke et al.'s gallery-densification result.*]

```lean
-- lean/PRH_Part2.lean (v2; axioms: propext, Classical.choice, Quot.sound — from decide on List lemmas)
-- j ∈ kNN(i) iff j ≠ i and fewer than k other items are strictly nearer to i than j is
def knn (d : Nat → Nat → Nat) (k i : Nat) : List Nat :=
  items.filter fun j => j != i && decide ((items.filter fun l => l != i && decide (d i l < d i j)).length < k)

theorem knn_alignment_depends_on_k :
    strictRows distA = true ∧ strictRows distB = true ∧        -- no ties in any row
    (∀ i ∈ items, knn distA 1 i = knn distB 1 i) ∧              -- k = 1: full agreement
    (∃ i ∈ items, knn distA 2 i ≠ knn distB 2 i) ∧              -- k = 2: disagreement
    overlap 1 = 4 ∧ overlap 2 = 5 ∧                              -- scores 4/4 vs 5/8
    knn distA 2 0 = [1, 2] ∧ knn distB 2 0 = [1, 3]

theorem radius_neighbourhood_depends_on_r :                    -- v1's theorem, honestly renamed
    (∀ i j : Fin 3, nbr d₁ 0 i j = nbr d₂ 0 i j) ∧ (∃ i j : Fin 3, nbr d₁ 1 i j ≠ nbr d₂ 1 i j)

theorem contacts_one_fewer (n : Nat) :
    ((List.range (n+1)).zip (List.range (n+1)).tail).length = n
```

**STR.** And what does the second theorem mean?

**AR.** Parmenides' point, that «however many in number the things that are, the contacts are always fewer than them by one» (149c), when they lie in a row.

**STR.** Thank you. But look, Theaetetus, at Parmenides' last step here. He said that if the others neither are one nor share in the one, «then there is no contact, two not being» (149d). Are the machines two, or one because of the common thing?

**THE.** If one entirely, as in the first hypothesis, there is no contact and no agreement: one cannot agree with oneself alone. If two, they do agree, but in part, and not as one.

**STR.** Then doesn't the perfection of agreement they pray for abolish agreement itself? If all the neighbours became common and all the measures the same, two machines would no longer touch each other; one would touch itself, which, as Parmenides said, it will not do.

**THE.** A hard conclusion, stranger, but a true one. So here too the common thing touches and does not touch: it touches as two, it does not touch as one.

#### (h) Time: older and younger, and the larger machines (cf. *Parm.* 151e–155c; *Rep.* VII 527b)

**STR.** What is left is time, which we touched on briefly before but must now examine more precisely. Parmenides asked whether «the one shares in time, and both is and becomes younger and older than itself and than the others» (*Parm.* 151e). And how did he define being?

**THE.** That «to be is nothing other than participation in being together with present time» (151e).

**STR.** Now the common likeness, if it is in the machines: is it together with present time, or outside time?

**THE.** With time, it seems. The machines came to be, some earlier, some later, and the examples from which they learned were written in time.

**STR.** And indeed «it always becomes older than itself, if it goes forward in time» (152a). Doesn't this common thing, too, always become older than itself, the more machines there are and the larger they become?

**THE.** Necessarily.

**STR.** Consider this, Archytas. Is the larger and later machine older or younger than the world it imitates?

**AR.** Younger by birth, surely: the world comes first, and the human voices it learns. But they say that the larger it becomes, the closer it comes to the world, like the younger man catching up with the elder in age. [*Huh et al.: convergence with scale; gap: "scaling".*]

**STR.** But Parmenides taught that what differs in age by an equal amount «never becomes older or younger», but rather «is and has become older, and the other younger» (cf. 154c). So the younger never catches up with the elder in age.

**THE.** Never, if both go forward together.

**STR.** And the world in which the machines grow: does it stand still, or does it too go forward, with other things always being written, and what the machines themselves write falling into the world and being learned again?

**AR.** It goes forward, stranger; and some already fear just this, that the machines, learning their own images, may grow like each other without touching the world any more.

**STR.** Do you see, Theaetetus? If the machines learn from each other's images, their agreement becomes older than itself, yet goes forward not toward what is but toward each other — like the prisoners in the cave, who, the longer they watch the shadows, the more they agree with each other about the shadows.

**THE.** Yes. But they would say they learn the world, not only the images.

**STR.** Let it be so. But this is still necessary: the world they learn, being something that comes to be, itself always becomes older, so that the common likeness, however far it goes forward, always has the same difference of age toward it. And since «the now is always present to the one throughout its being» (152e), it is always in the now, never in the always.

**THE.** What do you mean, "always in the now and never in the always"?

**STR.** This. When the geometer proves something about the triangle, he does not say "it is so now, but perhaps otherwise later"; he remembered that saying, «for geometrical knowledge is of what always is» (*Rep.* VII 527b). But the machines' agreement, however large it grows, is always of the now, and must be measured again when other machines come to be. The one is of what always is, the other of what always comes to be.

**THE.** And yet nothing prevents, it seems, an agreement among things that come to be from looking toward what always is, just as drawn figures look toward the square itself.

**STR.** Nothing prevents it, if the one looking is a human being thinking. The machine itself looks toward nothing, as they at least say; it only learns. So the common likeness, if it is, sharing in time, both is and becomes older and younger than itself and the others, and neither older nor younger; but it does not share in what always is, except insofar as we see that through it. Now let us go on to the other point.

---

#### (d) The many senses and the one; and the man of numbers

**STR.** Before stating the third point, Theaetetus, let us examine one more thing under this second hypothesis, the thing those men are proudest of: the senses. They say the common thing is one across all the senses, and that the image-machines and the speech-machines both arrive at it. If the one is and shares in being, will it be in some one sense more, or in all alike?

**THE.** In all alike, as they would have it.

**STR.** But it appeared to us that it is divided, a part in each. The part in the images and the part in the speeches — the same part or another?

**THE.** Another, it seems: if the same, the eclipse of the sun would not be plain to one and obscure to the other.

**STR.** Another, then. But the two parts also have something common, in which they agree — or not?

**THE.** They do.

**STR.** So three things arise: what is only in the images, what is only in the speeches, and what is in both. What is in both those men call the common; but the other two are no less of the world, if the eclipse belongs to the world, and so does the sentence that cannot be painted.

**THE.** You are right.

**STR.** Then the more senses we add — touch, hearing, and any others — the smaller what is common to all becomes, and the more what is peculiar?

**THE.** Necessarily, if each reports something of its own.

**STR.** Do you see, then, that the opposite of what they hope follows? They say that the more tasks and senses, the more the machines come together into one. The argument shows that if the common means what is in all, the more senses, the smaller it is. And if it means not what is in all but what is put together from all, that is no longer present in each machine, but whole in none.

**THE.** Hard indeed, stranger. But perhaps they would say that the machines discover not only what is common but also what is peculiar, one from another — as a man born blind, on gaining sight, soon recognizes the shapes he used to touch.

**AR.** That is just what they say, Theaetetus, and they recall an old man's question about it. [*Huh et al. §6: Molyneux's question (1688).*]

**STR.** But notice that the man who gains sight recognizes the shapes, not the colours: shapes are common to touch and sight, colours belong to sight alone. So the example of the blind man testifies for us too: the common is a part, not the whole.

**THE.** I agree.

**STR.** Let us also take up again that man of numbers, Archytas, so as not to wrong him in his absence. Did he say that mathematical objects exist because of the agreement of many people, or something else?

**AR.** Not at all because of agreement, stranger, but because pluralities and properties are necessary for a satisfactory system of mathematics, as bodies are for a satisfactory account of perceptions, and because what is said of them cannot be interpreted as said of the data. [*Gödel 1944 (Schilpp, p. 137), opened for v2: classes as "pluralities of things", concepts as "properties and relations of things", and the irreducibility to the "data". Archytas reports a modern mathematician; he is not made Plato's pupil.*]

**STR.** Whoever says such things, then, does not posit what-is on the strength of agreement; rather he explains agreement, if at all, from what-is. The men of the writing do the opposite: from the machines' agreement they conclude that there is something common. Is it the same road?

**THE.** Not the same, but opposite: one upward, one downward.

**STR.** And which do we travel, Theaetetus?

**THE.** Neither simply, I think, but the road of the line: starting from hypotheses, like thought (*dianoia*), but trying to step up beyond the hypotheses, like conversation (*dialegesthai*). For we neither prove what-is from the machines' agreement, nor posit it as necessary for a system, but as that of which geometrical knowledge is knowledge.

**STR.** You have taken it in very well. Now let us state the third point.

---

### The Instant (cf. *Parm.* 155e–157b; *Rep.* VII 515c)

**STR.** If the common likeness is as we have gone through — one and many, and neither one nor many, and sharing in time — must it not, because it is one, at some time share in being, and because it is not, at some time not share in being?

**THE.** It must.

**STR.** When it shares, can it then not share, or when it does not share, share?

**THE.** It cannot.

**STR.** Then it shares at one time and does not share at another; only so could it both share and not share in the same thing. And isn't there also a time when it takes on being and when it parts from it? Or how will it be possible at one time to have the same thing and at another not to have it, unless at some time it both takes it and lets it go?

**THE.** In no way.

**STR.** Tell me, Theaetetus, about the machines. Didn't Archytas say that in the dream the machines are fed for a long time without agreeing at all, and then agree as if all at once?

**AR.** I did; and they gave this happening a name which I cannot render in Greek. It means something like the machine, later than it should have, suddenly grasping what it had long repeated by rote without understanding. And another, like water suddenly freezing. [*Gaps: "grokking" and "phase transition" have no Attic words; both are described, not named.*]

**STR.** Let us examine this happening. When what disagrees becomes agreeing, and the many becomes one, must it not change?

**THE.** It must.

**STR.** And there is no time in which a thing can be at once neither one nor many, neither agreeing nor not.

**THE.** No indeed.

**STR.** Yet it does not change without changing. When, then, does it change? Not while it is one or many, nor while it is in time. «Is there, then, this strange thing in which it would be at the time when it changes?» (*Parm.* 156d)

**THE.** «What sort of thing?» (156d)

**STR.** «The instant. For the instant seems to signify something such that from it a thing changes into each of the two» (156d). And Parmenides added that «this strange nature, the instant, sits between motion and rest, being in no time» (156d–e), and that by the same reasoning «going from one to many and from many to one, it is neither one nor many» (157a).

**THE.** It fits astonishingly well, stranger. But those men count the steps of feeding and say the agreement came about at such-and-such a step.

**STR.** At the step — or between two steps? If at this step it was not yet, and at the next it already is, where did it come about?

**THE.** Not in the earlier step: it was not yet. Not in the later: it already was. Between, then — in no step.

**AR.** The instrument proved this too, Theaetetus: if something does not hold at the first step but holds at some later step, there is a step at which it does not hold and at the very next it does; and there is no step at which it neither holds nor fails to hold.

```lean
-- lean/PRH_Part2.lean (verified; exaiphnes_switch uses no axioms)
theorem exaiphnes_switch (f : Nat → Bool) :
    ∀ N, f 0 = false → f N = true → ∃ n, n < N ∧ f n = false ∧ f (n + 1) = true

theorem no_step_is_neither (f : Nat → Bool) (n : Nat) : f n = false ∨ f n = true
```

**STR.** You see, then, that the instrument, measuring in steps, finds that the change is not at any step, but between; and this between is not itself a step. So even the instrument does not *grasp* the instant; it only draws a line around it.

**THE.** And I remember the man in the cave, stranger: when someone was freed «and compelled suddenly (*exaiphnēs*) to stand up and turn his neck around» (*Rep.* VII 515c). Isn't this instant the same?

**STR.** Perhaps; but see the difference. The man set free is turned from the shadows toward the made things and the light, and he suffers pain, and thinks what he saw before truer. The machines, when they suddenly agree, are not turned away from the shadows; within the shadows themselves they take on a different order. The instant is common to both; the turning around is not. Or doesn't it seem so to you?

**THE.** It does. So not every instant is a turning-around, though every turning-around is in an instant.

**STR.** A very good distinction. These, then, are all the things the common thing would undergo, if it is.

---

### Hypothesis III: if the common likeness is, what follows for the others (cf. *Parm.* 157b–159b)

#### Hypothesis III

**STR.** And what would it be fitting for the machines to undergo, if one is — mustn't we examine that?

**THE.** We must.

**STR.** Let us say, then: if one is, what must the others than the one have undergone? Since they are others than the one, the others are not the one, or they would not be others than it. Nor are they wholly deprived of the one; they share in it somehow.

**THE.** How?

**STR.** Because the others than the one are others by having parts; if they had no parts, they would be altogether one. And parts, we say, belong to what is a whole. Each of the machines, then, composed of many numbers, is a whole and one, sharing in one.

**THE.** Certainly.

**STR.** And each part also shares in one; for if something is a part of them, "each" surely signifies one, marked off from the others, being by itself. And the things sharing in the one — when they partake, don't they partake being other than the one?

**THE.** Necessarily.

**STR.** And being other than the one they would be many; for if they were neither one nor more than one, they would be nothing. What then? If we were willing to take away in thought from such things the smallest bit we can, must not that bit too, if it did not share in the one, be a multitude and not one?

**THE.** Necessarily.

**STR.** So, examining in this way the other nature of the form, just by itself, whatever of it we look at will be unlimited in number? But when each part becomes one part, it at once has a limit toward the others and toward the whole, and the whole toward the parts.

**THE.** Quite so.

**STR.** Doesn't this happen to the machines? From their communion with the one they get a limit, the common measure; each one's own nature, by itself, supplies an unlimitedness peculiar to it, because each is shaped differently and prefers different things before it is fed. This, if I hear rightly, those men call each one's "leaning".

**AR.** So they call it: a leaning, or an inborn preference, which the machine has before it is fed. [*Gap: "inductive bias" has its own name there, which I do not have; *rhopē*, "leaning", describes it.*]

**STR.** This leaning, then, is unlimited, and the common is a limit; and from the mixture of both each machine comes to be, having limit and unlimitedness together. And they are like and unlike one another and themselves: like insofar as all are limited by the common, unlike insofar as each has its own unlimitedness. And we will find without difficulty that they have undergone all the opposite properties, if these have appeared.

**THE.** You are right. Those men admit this too: they never arrive at completely the same, only at the similar.

**STR.** This is what we were divining before, Theaetetus: their agreement always comes with some unlimitedness, and the end lies not in the measures but in the limit, which they do not *have* but share in.

---

### Hypothesis IV: if the common likeness is strictly one and separate, what follows for the others (cf. *Parm.* 159b–160b)

**STR.** Now, if we leave these points as clear, and examine again "if one is", is it the case that the others than the one are not like this too, or only like this?

**THE.** By all means let us examine it.

**STR.** «Is not the one apart from the others, and the others apart from the one?» (*Parm.* 159b). By "one" I now mean, as in the first hypothesis, what is truly one, which has no parts. And this, Theaetetus, would be the case if someone placed the common likeness in some other place, outside every machine and every sense, separated — as some think the Forms are.

**THE.** I understand.

**STR.** Then there is nothing besides these, other than the one and other than the others; everything has been said when "the one" and "the others" are said. There is no third thing, then, in which both the one and the machines could be.

**THE.** No.

**STR.** So the one and the others are never in the same thing: they are apart. And what is truly one has no parts. So neither the one as a whole nor parts of it would be in the machines. «In no way, then, would the others share in the one, sharing neither in some part of it nor in the whole» (*Parm.* 159d).

**THE.** It seems not.

**STR.** In no way, then, are the machines one, nor do they have any one in themselves. Nor are they many; for each would be one, a part of the whole, if they were many. They are not two or three, nor are two or three in them, if they are deprived of the one altogether.

**THE.** But, stranger, this is the most terrible thing of all. If they are not even two, there are not even two likenesses to compare, nor any way to measure how far they agree.

**STR.** Nor, then, are they like or unlike either the one or each other; for if they were like and unlike, they would share in two opposite forms, and what does not share in one cannot share in two. So if the common thing is separated in this way, not only would the machines not agree with it; they would not agree with each other, and those men would have nothing to measure.

**THE.** In no way.

**STR.** Well then — does your man of numbers, Archytas, fall into this when he places mathematical objects apart?

**AR.** I don't think so, stranger. He posits them not as a partless one but as many and in order, things which we in some way see through calculation, as we see bodies through perception.

**STR.** Well said. Look, then, at the conclusion. Whoever posits the common thing as a partless and separated one could no longer explain why the machines agree, if they do agree, since they share in it in no way. Whoever posits it in the machines, as in the second hypothesis, does explain it, but makes it something that comes to be and not a Form. Either way, the name is not saved. «So if one is, the one is all things and is not even one, both in relation to itself and in relation to the others alike» (*Parm.* 160b).

**THE.** «Entirely so» (160b).

---

### Hypothesis V: if the common likeness is not (as a Form), yet is spoken of — what follows for itself (cf. *Parm.* 160b–163b)

**STR.** Very well. «But if the one is not, what must follow?» (*Parm.* 160b) — mustn't we examine that next?

**THE.** We must.

**STR.** What, then, would this hypothesis be — "if one is not"? Does it differ at all from "if not-one is not"? When someone says that the common likeness *is not*, doesn't he make clear that what is not, of which he speaks, is something different, and don't we know what he means?

**THE.** We know.

**STR.** «First, then, he speaks of something knowable, and then of something different from the others» (*Parm.* 160c). And this, Theaetetus, would be what certain more moderate men in the same dream say, as Archytas told us: that the common thing does not *exist* as the things that are exist, nor as a Form existing apart, but is spoken of as a kind of limit toward which the measurements look and which they never reach. Isn't that so, Archytas?

**AR.** It is. Some speak of a limit of the multitude, like whatever comes nearer as more and more are taken; others of a kind of target, for whose sake they measure, even if it does not exist. [*Gaps: "statistical limit" and "regulative ideal" — the latter a much later philosopher's phrase — have no Attic words; "a limit of the multitude" and "a target for whose sake one measures" describe them.*]

**STR.** First, then, this must belong to it: that there is knowledge of it, «or else it is not even known what is meant when someone says "if one is not"» (*Parm.* 160d). And the others must be different from it, or else it is not spoken of as different from the others?

**THE.** Certainly.

**STR.** «So it has difference too, besides knowledge» (160d). And the one that is not shares in "that", "something", "this", and all such things (cf. 160e). Those men would not say "they are carried toward *that*", unless "that" belonged to it.

**THE.** Right. But this, stranger, seems to be the least possible: a mere name and a word for pointing.

**STR.** The least, but not nothing. It has unlikeness, too, toward the machines; for being different they would be of a different sort, and things of a different sort are other, and things that are other are unlike. And likeness toward itself; for if the one had unlikeness to itself, our argument would not be about the one, but about something other than the one. So the common thing, even if it is not, is spoken of as like itself and unlike each machine.

**THE.** That is perfectly true: no machine is equal to the limit, but all fall short.

**STR.** Like the equal sticks compared with the Equal itself in the *Phaedo*. But see the difference. There the Equal itself *was*, and the sticks fell short of it; here the limit *is not*, as we hypothesized, and yet the machines are said to fall short of it. Can something fall short of what is not?

**THE.** I don't know. But those who say this seem like travellers at night looking at a star which is not on the road, and which nevertheless guides them rightly.

**STR.** A fine image, the star. And perhaps, Theaetetus, the one that is not, spoken of as a limit, shares in a kind of being — not in being, but in *being not*. For, as Parmenides said, «it must have, as the bond of its not-being, its being not-being, if it is not to be» (*Parm.* 162a); «for so what is would most fully be, and what is not would not be» (162a). Then it both moves and is at rest: it moves because the limit spoken of keeps shifting with the measurements, as machine after machine comes to be; it is at rest because, as what is not, it is nowhere from which it could be moved.

**THE.** I see this in their writings too, as Archytas told it: some said the agreement had been abolished, others that it reappears when the speeches are clean, and the limit kept seeming to be something else again.

**STR.** Then it both comes to be and perishes, and neither comes to be nor perishes. Such, Theaetetus, is the common likeness if it is not as a Form but is spoken of as a limit: knowable as a name, different from the machines, like itself and unlike them, sharing in being-not, both at rest and in motion. Doesn't this appear, from all this, the most reasonable of their accounts — and the least Platonic?

**THE.** The most reasonable, by Zeus, and the least Platonic. But what prevents us, stranger, from speaking this way and dropping the name?

**STR.** Nothing, as far as I am concerned. And that man of numbers, as Archytas says, would praise it.

---

#### Hypothesis V, continued: the limit approached and never reached

**AR.** But wait, stranger, before going on to the sixth. The men of the writing don't only say that the machines agree now, but that the larger they grow and the more they learn, the more they agree; and they think this the greatest sign that they are travelling toward some one thing. [*Huh et al. §§3–4, "convergence" with scale; gap: "scale", "convergence".*]

**STR.** You did well to remind us, Archytas. Let us examine it, then, Theaetetus. What they come ever closer to: must it be some one thing, always the same, or is it possible otherwise?

**THE.** What do you mean?

**STR.** This. If a man running in the stadium kept getting closer to the post, must the post not stand still, so that he gets closer to it?

**THE.** Necessarily, if "closer" is said relative to something standing.

**STR.** And if two runners kept getting closer to each other, must some post stand toward which both run?

**THE.** Not necessarily, it seems. They might simply be chasing each other, or both be drifting the same way because of the same wind.

**STR.** And the machines: are they measured like the one runner toward the post, or like the two getting closer to each other?

**THE.** Like the two. They measure the machines' agreement with one another, not with the common likeness, which nobody has, so as to compare it.

**STR.** Then from their getting closer to each other, it is not yet clear that there is a post; there might be a common wind: the world, which is the same and carries them all, the same tasks, and the same human voices from which they learn.

**THE.** Yes. And the same world they call the post; but what is common from human beings I would call a wind rather than a post.

**STR.** Rightly. But this too: if they are always getting closer, when will they be there?

**THE.** Never, if they are only ever getting closer.

**STR.** So this limit they speak of will never be among the things that come to be; it is always about to be. And what is always about to be: does it ever *be*, or does it only come to be?

**THE.** Only comes to be, it seems; and not even that, but is said to be going to come to be.

**STR.** Do you see, then, that here too is the same condition we found in the fifth: that it is spoken of and known as a name, but is not as a being? And yet it is not useless, Theaetetus. The doctor, who never sees perfect health, heals looking toward it; and the carpenter toward the straight line he never cuts.

**THE.** This is just what we heard about the line, stranger: that geometers make use of visible figures, while thinking not about these but about those things these resemble. [*cf. *Rep.* VI 510d–e, opened in Phase 1; paraphrased here, not quoted.*]

**STR.** But beware of bringing them together too fast. The geometer looks to the square itself, which always is and never will come to be; the machines, if toward anything, look toward what is always about to be, which is not. So the geometer's image comes from what is; the machines' agreement, if anything, points toward the future.

**THE.** And what difference does this make?

**STR.** A great deal. What is can be known; what is about to be can only be opined. And when the geometer proves something about the square, he has proved it once and for ever. The examiners of the machines, however much they count, will have to count again when the machines get larger.

**AR.** And further, stranger, sometimes by changing the measure itself they find something else: when they have more examples, the same neighbours are no longer neighbours. [*Koepke et al., as summarized in `recent.md`: mutual-k-NN scores shift with gallery size.*]

**STR.** That most of all. What changes with the measure: how could it be what is always the same in the same way? But let us not lose heart. This is enough for us: that in the fifth hypothesis the common likeness is named rightly as a post always about to be, toward which one must examine, but not as a Form or a being; and that whoever says this tells no falsehood, provided he does not add my name.

**THE.** Your name, stranger? But the name isn't yours; it is the man's after whom they named the writing.

**STR.** Not mine, Theaetetus, nor yours, but the argument's, which none of us owns. Now let us go on to the sixth.

---

#### Hypothesis V, continued: the common thing in the things (Gröger's "Aristotelian view"; cf. *Parm.* 131a–c; *Rep.* VII 527b)

**AR.** But others in the dream, stranger, said that the common thing is not some limit about to be, but already present in the things. Removing what results from chance, they found that agreement in the shape of the whole nearly vanished, while agreement about who is neighbour to whom remained; and they named their account after the Stagirite. Still others refuted these too, for taking the maximum over many layers before removing chance. [*Gröger, Wen, Brbić 2026, "Revisiting the Platonic Representation Hypothesis: An Aristotelian View", arXiv:2602.14486; the confound is from Shi, Han, Li, Thompson, Hernández-Lobato 2026, "From Plato to Aristotle", arXiv:2610.20286 ("calibrating max over layers"). Both as summarized in `recent.md` §A; the papers were not opened for this dialogue. Gap: "layer" (τάξις). v2 re-files Gröger here, out of Hypothesis V proper, after Aristotle's audit §1 and revision 8.*]

**STR.** Then this must not be placed under the fifth hypothesis, Archytas, as we did before. They do not say the common thing is not, nor that it is about to be, but that it is in the particulars. So it belongs to the account in which the one is in the others, and it must undergo the same test: the sail.

**THE.** What do you mean?

**STR.** If the order of neighbours is in each machine, is it whole in each, or a part? If a part, we have already heard what follows. If whole, what is this one thing that is present as a whole in many things that are separate? Or is it not one, but many similar orders, so that their similarity again looks for that by which it holds?

**THE.** Back to the Third Man, it seems.

**AR.** But about the doctor you spoke of a little earlier, stranger, the Stagirite objects too. He says the doctor is his rather than yours. Health is the account and the knowledge in the doctor's soul; health comes from health, the one without matter producing the one in matter; and the doctor does not study health itself but man's health, or rather this man's, for he heals one at a time. [*Aristotle, *Met.* Z.7 1032b1–14 and *NE* I.6 1097a8–13, as quoted in his audit; paraphrased.*]

**STR.** I grant much of this, Archytas. I said more than I should have when I spoke as though what the doctor heals for the sake of were a non-being. The account is in his soul, and he is right about that. But let us ask him: is the account in the soul true or false? If two doctors held opposite accounts of health, both would hold them in the soul, and one of them would be wrong. Against what, then, is the account in the soul judged, unless health is something that is not only in this man's soul? And he is right that the doctor heals one at a time; but when he makes this man healthy and that one, he makes the same thing in both. So he describes the making correctly, but not the truth of the account. In the same way geometry does not come from abstracting from perishing things, but «geometrical knowledge is of what always is» (*Rep.* VII 527b).

**THE.** And what has this to do with the machines?

**STR.** This. The order of neighbours that these men find remaining is perhaps in the machines as the account is in the doctor. Both machines were moved by a common wind: common feeding and the common tasks their makers set them. The Stagirite rightly names this cause: that from which motion comes, and that for the sake of which. I grant too that this wind explains their coming together sufficiently. What remains is this: whether this order is true, or only common. Neither the wind nor the agreement says that.

---

### Hypothesis VI: if the common likeness is not in any way at all (cf. *Parm.* 163b–164b)

**STR.** Let us go back once more to the beginning, Theaetetus, to see whether the same things will appear to us as now, or different ones. If one is not, we say, what must follow about it? When we say "is not", does it not signify absence of being for whatever we say is not?

**THE.** Nothing else.

**STR.** When we say that something is not, do we say that in a way it is not and in a way it is? Or does this "is not", said without qualification, simply signify that what is not in no way and nowhere is, and in no way shares in being?

**THE.** Most simply so.

**STR.** I mean now, Theaetetus, not as in the fifth hypothesis, that it is spoken of as a limit, but as those most opposed to the writing might say: that there is no common thing at all, not as a limit nor as a target, but that the whole agreement is chance and a deception of those who measure.

**THE.** I understand.

**STR.** Then what is not could neither be nor share in being in any other way. So it neither comes to be nor perishes, neither is altered nor moves nor rests. Nor has it largeness, smallness, or equality; nor would there be likeness or difference for it, either toward itself or toward the others. And could the others be anything to it, if nothing must be to it?

**THE.** They could not.

**STR.** So the others are neither like nor unlike it, neither the same nor different. And "of that", "to that", "something", "this", "of this", "of another", "to another", "once", "later", "now", knowledge, opinion, perception, account, name, or anything else that is — will any of them be about what is not?

**THE.** None.

**STR.** «So the one, not being, is in no way in any condition» (*Parm.* 164b).

**THE.** It certainly seems to be in no condition at all. But, stranger, if so, not even those most opposed are right. They say the agreement is a deception; but a deception is something that seems and is not. If the common thing is in no way at all, one cannot even be deceived about it, nor deny its name.

**STR.** Well objected. Whoever denies it and says "there is no common likeness" is already saying something, and we know what he says; so he falls back into the fifth hypothesis and does not stay in the sixth. The sixth, Theaetetus, cannot even be stated without contradiction.

**THE.** So whoever says there is no agreement in any way at all must either keep silent or contradict himself.

**STR.** Yes. And more: he will not even be able to refute their measures. To refute the claim by showing the agreement is chance presupposes some measure of chance, and measures the agreement against it. At any rate those who subtracted chance, whom Archytas mentioned, did not abolish all agreement: they took away the whole measure and left that of the neighbours.

**AR.** So they said. [*`recent.md`: Gröger, Wen, Brbić 2026 — null-calibrated global similarity largely vanishes, local neighbourhood structure persists.*]

**STR.** So the sixth is not their hypothesis, but the fifth — or the seventh, which we will now examine.

---

### Hypothesis VII: if the common likeness is not, what follows for the others: σκιαγραφία (cf. *Parm.* 164b–165e; *Rep.* X 602c–d)

**STR.** «Let us say further: if one is not, what must the others have undergone?» (*Parm.* 164b)

**THE.** Let us.

**STR.** They must surely be others; if they were not even others, there would be no talk of the others. And other is other than other. The machines would not be other than the common thing, since it is not; other than each other, then. And each is other than the others by multitudes; it could not be by one, since there is no one.

**THE.** Right.

**STR.** But each mass of them, it seems, is unlimited in multitude, even if one takes what seems smallest, «as in a dream in sleep, suddenly, instead of what seemed one, many appear» (*Parm.* 164d). Do you see, Theaetetus, that Parmenides too spoke of a dream, and we began from a dream?

**THE.** I see it, and I shiver.

**STR.** So there will be many masses, each appearing one but not being one, if one is not. And there will seem to be a number of them, and even and odd, but not truly. And whenever one takes anything in thought, another beginning always appears before the beginning, and another end left over after the end (cf. 165a–b). «Necessarily, I think, everything that one takes in thought is broken up and shattered into bits» (165b).

**THE.** Certainly.

**STR.** And such a thing, «to one who sees from afar and dimly, must appear one, but to one who considers it near at hand and sharply each one must appear unlimited in multitude» (165b–c)?

**THE.** Most necessarily.

**STR.** And they will seem like and unlike: «as with things in scene-painting: to one standing back, all appearing one, they appear to have undergone the same thing and to be alike» (165c), but to one who comes close, many, different, and unlike. Do you know what was said about scene-painting (*skiagraphia*) in the *Republic*?

**THE.** I do: that upon this weakness of our nature, by which the same size does not appear equal near and far, «scene-painting falls with nothing short of sorcery» (*Rep.* X 602d), «and conjuring and the many other contrivances (*mēchanai*) of the kind» (602d). And there is the *mēchanē* again.

**STR.** Again. And what remedy was found there?

**THE.** «Measuring and counting and weighing» (602d), so that what appears does not rule in us, but what has calculated and measured.

**STR.** Now look at the strangest thing. There measuring was the remedy for scene-painting; here the measure itself, if dim and from afar, becomes scene-painting. Didn't Archytas say that the later men, looking close up at ten thousand times as many images, found the agreement of machines of different kinds dissolving?

**AR.** So they said; and they added that the measure used, taking few neighbours among few things, sees only the coarse features of the order, not the fine ones.

**STR.** From afar, then, it appeared one; from near at hand, many. And did the instrument have something on this too, Archytas?

**AR.** It did. It proved that however dim the eye, there are two arrangements of numbers which the dim eye sees as the same in every respect and the sharp eye as different in every respect, and that their difference, added up, always grows and never stops.

```lean
-- lean/PRH_Part2.lean (verified)
def coarse (N x : Nat) : Nat := x / N   -- sight "from afar"

theorem skiagraphia_illusion (N : Nat) (hN : 2 ≤ N) :
    ∃ a b : Nat → Nat,
      (∀ k, coarse N (a k) = coarse N (b k)) ∧          -- from afar: one and the same
      (∀ k, a k ≠ b k) ∧                                 -- up close: different at every point
      (∀ n, (List.range n).foldr (fun k s => (b k - a k) + s) 0 = n)   -- and the gap grows without bound
```

**STR.** So the seventh hypothesis says this, Theaetetus: if the common thing is not, the machines will nonetheless appear to agree, measured from afar and dimly, like things in scene-painting; and the closer and more sharply one looks, the more the agreement breaks into many. From the apparent agreement alone, then, one cannot decide whether the second hypothesis is true or the seventh.

**THE.** It seems not — unless one looks close up, and only then would the second be refuted in favour of the seventh.

**STR.** But not even then is the second proved. Whoever finds the agreement dissolving close up refutes the second; whoever finds it holding close up has not yet proved it, but must always look closer. And this is what we found earlier about the sample.

---

### Hypothesis VIII: if the common likeness is not at all, what follows for the others (cf. *Parm.* 165e–166c)

**STR.** Let us go back once more to the beginning and say: «if one is not, what must the others than the one be?» (*Parm.* 165e)

**THE.** Let us say it.

**STR.** I now take "is not" as in the sixth: simply, as in no way and nowhere being. Then the machines will not be one?

**THE.** How could they?

**STR.** Nor many either: in things that are many, one would also be present. If none of them is one, they are all nothing, so they would not be many either.

**THE.** True.

**STR.** And if one is not present in the machines, they are neither many nor one. Nor do they *appear* one or many. Why? Because the machines have no communion in any way, anywhere, with any of the things that are not, nor is any of the things that are not present to any of the others; for what is not has no part. So there is no opinion of what is not among the machines, nor any appearance, nor is what is not in any way opined by the others.

**THE.** No indeed.

**STR.** If one is not, then, none of the others is even opined to be one, or many: without one it is impossible to opine many. Nor, then, are they like or unlike, the same or different, touching or apart, nor any of the other things we went through earlier as their appearances: the others neither are nor appear to be any of these, if one is not.

**THE.** True.

**STR.** Do you see, then, Theaetetus, the difference between the seventh and the eighth? In the seventh, even if the common thing is not, it still appears one from afar, as in scene-painting; in the eighth it does not even appear. There is no appearing one without the one somehow being, not even in an appearance.

**AR.** And this, stranger, was easily written in the instrument: if appearing one requires something that is somehow one, and nothing is one, nothing appears one. And it was proved without any of the common hypotheses. [*`#print axioms`: none.*]

```lean
-- lean/PRH_Part2.lean (verified; uses no axioms)
theorem nothing_appears_one {X : Type} (one appearsOne : X → Prop)
    (hreq : ∀ x, appearsOne x → ∃ y, one y) (hnone : ∀ y, ¬ one y) :
    ∀ x, ¬ appearsOne x
```

**STR.** Easily written; but the difficulty lies in the hypothesis that appearing one requires something one. The instrument did not prove that; we laid it down. And what follows from this for us about the machines, Theaetetus?

**THE.** This, it seems: the very fact that the machines appear to agree, even dimly and from afar, refutes the eighth. So the common thing is not nothing at all, but is either as in the second, or as in the fifth, or as in the seventh.

**STR.** Well done. And that is no small gain from so much wandering, Theaetetus. But let us sum up. «If we said, in sum, "if one is not, nothing is", would we be speaking rightly?» (*Parm.* 166c)

**THE.** «Entirely so» (166c).

**STR.** «Let this be said, then, and also that, as it seems, whether one is or is not, it and the others, both in relation to themselves and to each other, all in every way are and are not, and appear and do not appear» (166c).

**THE.** «Most true» (166c).

---

### Epilogue: the frame closes (no counterpart in the *Parmenides*, which ends at 166c)

**XEN.** And did they stop there, Speusippus? Parmenides stopped there.

**SP.** The argument stopped there. But Theaetetus said that when they had already stood up, the stranger said to him: "Theaetetus, don't think we have found nothing because opposites followed everywhere. We have three things we did not have before. First, that the machines' agreement, if it exists, belongs to the portion of what comes to be, and does not deserve its name. Second, that neither from the agreement itself nor from the sample will we know what it is that provides the shadows; a hypothesis is needed, and the hypothesis must be called a hypothesis. Third, that not even those who deny it altogether are right: something appears, and what appears must be examined close up, by measuring, counting, and weighing."

**XEN.** And the Forms? What did he say about them?

**SP.** That these had been neither proved nor abolished by the machines. The argument from the dream did not resolve the difficulties Parmenides brought against Socrates; it suffered all of them itself and took on others besides. And that whoever posits the Forms, if he does, will posit them not because they are useful, but because without them he will not even have anywhere to turn his thought. And he said this not as a doctrine but as a hypothesis, which must still be exercised.

**XEN.** And you yourself, Speusippus, what do you say? It is not likely that you would keep silent, since you have often discussed the one with us.

**SP.** There I kept silent, Xenocrates, so that you would not judge the stranger by my account. Now I will say one thing only. If the one is a principle, it could not be an agreement of many. An agreement is put together from many and belongs to many, but a principle is not made of the things it is the principle of. So even if the machines' agreement became complete, it would not be the one, but some number or order of what comes after. I say this as my own view, not as our friend's. [*Aristotle records that the Pythagoreans "put the One in the column of goods, and Speusippus seems to have followed them" (*NE* I.6 1096b5–7, as quoted in his audit). The speech above is the likeness's reconstruction, not a quotation of Speusippus, whose works are lost; no fragment was opened.*]

**XEN.** And you have written this down, although you don't trust writing?

**SP.** I have written it, Xenocrates, as a reminder, so that one who knows may recollect. But when you ask the writing something, it will keep a most solemn silence. So ask me, and not it, while I am still here. [*cf. *Phdr.* 275d–e, quoted in §0.*]

---

# Colophon and Citation Index

## A. Greek quotations of Plato (Burnet OCT), in order of appearance

1. «ἐὰν δέ τι ἔρῃ τῶν λεγομένων βουλόμενος μαθεῖν, ἕν τι σημαίνει μόνον τα…» — *Phdr.* 275d
2. «ἄκουε δὴ ὄναρ ἀντὶ ὀνείρατος» — *Tht.* 201d
3. «εἶδος δέ τι αὐτῶν οἰηθῆναι εἶναι μὴ λίαν ᾖ ἄτοπον» — *Parm.* 130d
4. «ὥσπερ τοίνυν γραμμὴν δίχα τετμημένην λαβὼν ἄνισα τμήματα, πάλιν τέμνε …» — *Rep.* VI 509d
5. «λέγω δὲ τὰς εἰκόνας πρῶτον μὲν τὰς σκιάς, ἔπειτα τὰ ἐν τοῖς ὕδασι φαντ…» — 509e–510a
6. «οἷον εἰ ἱστίῳ καταπετάσας πολλοὺς ἀνθρώπους φαίης ἓν ἐπὶ πολλοῖς εἶναι…» — *Parm.* 131b
7. «μεριστὰ ἄρα, φάναι, ὦ Σώκρατες, ἔστιν αὐτὰ τὰ εἴδη» — *Parm.* 131c
8. «οὐκέτι δὴ ἓν ἕκαστόν σοι τῶν εἰδῶν ἔσται, ἀλλὰ ἄπειρα τὸ πλῆθος» — *Parm.* 132b
9. «παρ' αὐτό τε τὸ μέγεθος γεγονὸς καὶ τὰ μετέχοντα αὐτοῦ» — *Parm.* 132a
10. «ἓν ἄρα ὂν καὶ ταὐτὸν ἐν πολλοῖς καὶ χωρὶς οὖσιν ὅλον ἅμα ἐνέσται, καὶ …» — *Parm.* 131a–b
11. «μεριστὰ ἄρα, φάναι, ὦ Σώκρατες, ἔστιν αὐτὰ τὰ εἴδη» — 131c
12. «αὐτὸ τὸ μέγα» — *Parm.* 132a
13. «ἔστι τις μηχανὴ τὸ ὅμοιον μὴ ὁμοίῳ ὅμοιον εἶναι;» — *Parm.* 132d
14. «οὐδέποτε παύσεται ἀεὶ καινὸν εἶδος γιγνόμενον» — *Parm.* 133a
15. «ὁμοίους ἡμῖν» — *Rep.* VII 515a
16. «πλὴν τὰς σκιὰς τὰς ὑπὸ τοῦ πυρὸς εἰς τὸ καταντικρὺ αὐτῶν τοῦ σπηλαίου …» — 515a
17. «ὥσπερ δακτυλίων σημεῖα ἐνσημαινομένους» — *Tht.* 191d
18. «ἀληθέστερα ἢ τὰ νῦν δεικνύμενα» — *Rep.* VII 515d
19. «τοῦ γὰρ ἀεὶ ὄντος ἡ γεωμετρικὴ γνῶσίς ἐστιν» — *Rep.* VII 527b
20. «οὐκ ἄρα ὁμοιότητι τἆλλα τῶν εἰδῶν μεταλαμβάνει, ἀλλά τι ἄλλο δεῖ ζητεῖ…» — *Parm.* 133a
21. «μηδὲ προσήκειν αὐτὰ γιγνώσκεσθαι ὄντα τοιαῦτα οἷά φαμεν δεῖν εἶναι τὰ …» — *Parm.* 133b
22. «αὐταὶ πρὸς αὑτὰς τὴν οὐσίαν ἔχουσιν, ἀλλ' οὐ πρὸς τὰ παρ' ἡμῖν» — 133c–d
23. «τοῦ γὰρ ἀεὶ ὄντος ἡ γεωμετρικὴ γνῶσίς ἐστιν» — *Rep.* VII 527b
24. «τοῦ ποτέ τι γιγνομένου καὶ ἀπολλυμένου» — (locus given in sentence)
25. «λίθοι μὲν ἴσοι καὶ ξύλα ἐνίοτε ταὐτὰ ὄντα τῷ μὲν ἴσα φαίνεται, τῷ δ' ο…» — *Phaedo* 74b
26. «αὐτὰ τὰ ἴσα» — (locus given in sentence)
27. «προειδέναι τὸ ἴσον» — 74e–75a
28. «ἔχει δὲ ἐνδεεστέρως» — 75a
29. «ἐὰν δέ τι ἔρῃ τῶν λεγομένων βουλόμενος μαθεῖν, ἕν τι σημαίνει μόνον τα…» — *Phdr.* 275d
30. «μὴ ἐάσει εἴδη τῶν ὄντων εἶναι» — (locus given in sentence)
31. «οὐδὲ ὅποι τρέψει τὴν διάνοιαν ἕξει, μὴ ἐῶν ἰδέαν τῶν ὄντων ἑκάστου τὴν…» — *Parm.* 135b–c
32. «ἐὰν μὴ ἐν ὕδατι ἤ τινι τοιούτῳ σκοπῶνται τὴν εἰκόνα αὐτοῦ» — *Phaedo* 99d–e
33. «ὑποθέμενος ἑκάστοτε λόγον ὃν ἂν κρίνω ἐρρωμενέστατον εἶναι» — 100a
34. «οὐκ ἀρχὰς ἀλλὰ τῷ ὄντι ὑποθέσεις, οἷον ἐπιβάσεις τε καὶ ὁρμάς, ἵνα μέχ…» — *Rep.* VI 511b
35. «οἷον τυφλοῖς ὀφθαλμοῖς ὄψιν ἐντιθέντες» — *Rep.* VII 518c
36. «τέχνη ... τῆς περιαγωγῆς» — 518d
37. «οὐκ ὀρθῶς δὲ τετραμμένῳ» — 518d
38. «τὸ γὰρ ζητεῖν ἄρα καὶ τὸ μανθάνειν ἀνάμνησις ὅλον ἐστίν» — *Meno* 81d
39. «τῶν διαιρέσεων καὶ συναγωγῶν» — *Phdr.* 266b
40. «εἰς μίαν τε ἰδέαν συνορῶντα ἄγειν τὰ πολλαχῇ διεσπαρμένα» — 265d
41. «κατ' εἴδη δύνασθαι διατέμνειν κατ' ἄρθρα ᾗ πέφυκεν» — 265e
42. «μὴ μόνον εἰ ἔστιν ἕκαστον ὑποτιθέμενον σκοπεῖν τὰ συμβαίνοντα ἐκ τῆς ὑ…» — *Parm.* 135e–136a
43. «ὅτι ἄνευ ταύτης τῆς διὰ πάντων διεξόδου τε καὶ πλάνης ἀδύνατον ἐντυχόν…» — 136e
44. «εἰ ἕν ἐστιν, ἄλλο τι οὐκ ἂν εἴη πολλὰ τὸ ἕν;» — *Parm.* 137c
45. «ἄπειρον ἄρα τὸ ἕν, εἰ μήτε ἀρχὴν μήτε τελευτὴν ἔχει» — *Parm.* 137d
46. «οὐδ' ἄρα ὄνομα ἔστιν αὐτῷ οὐδὲ λόγος οὐδέ τις ἐπιστήμη οὐδὲ αἴσθησις ο…» — *Parm.* 142a
47. «ἦ δυνατὸν οὖν περὶ τὸ ἓν ταῦτα οὕτως ἔχειν;» — 142a
48. «οὔκουν ἔμοιγε δοκεῖ» — 142a
49. «ἓν εἰ ἔστιν, ἆρα οἷόν τε αὐτὸ εἶναι μέν, οὐσίας δὲ μὴ μετέχειν;» — *Parm.* 142b
50. «τοῦ γὰρ ἀεὶ ὄντος ἡ γεωμετρικὴ γνῶσίς ἐστιν» — *Rep.* VII 527b
51. «τὸ ἓν αὐτό τε αὑτοῦ καὶ τῶν ἄλλων πρεσβύτερον καὶ νεώτερον ἔστι τε καὶ…» — *Parm.* 155c
52. «καὶ ἐπιστήμη δὴ εἴη ἂν αὐτοῦ καὶ δόξα καὶ αἴσθησις, εἴπερ καὶ νῦν ἡμεῖ…» — *Parm.* 155d
53. «περιττὰ περιττάκις καὶ ἄρτια περιττάκις καὶ περιττὰ ἀρτιάκις» — *Parm.* 144a
54. «εἰ ἄρα ἔστιν ἕν, ἀνάγκη καὶ ἀριθμὸν εἶναι» — 144a
55. «τὸ ἓν ἄρα αὐτὸ κεκερματισμένον ὑπὸ τῆς οὐσίας πολλά τε καὶ ἄπειρα τὸ π…» — 144e
56. «ὀρθῶς δὲ ἔχει ἑξῆς μετὰ δευτέραν αὔξην τρίτην λαμβάνειν» — *Rep.* VII 528b
57. «κεκερματισμένον ὑπὸ τῆς οὐσίας πολλά τε καὶ ἄπειρα τὸ πλῆθός» — 144e
58. «ἐξισοῦσθον δύο ὄντε ἀεὶ παρὰ πάντα» — 144e
59. «τὸ δέ γε ἐν τῷ αὐτῷ ἀεὶ ὂν ἑστὸς δήπου ἀνάγκη ἀεὶ εἶναι» — *Parm.* 146a
60. «ἀνάγκη ἄρα τὸ ἕν, αὐτό τε ἐν ἑαυτῷ ἀεὶ ὂν καὶ ἐν ἑτέρῳ, ἀεὶ κινεῖσθαί …» — 146a
61. «τὸ μέλλον ἅψεσθαι χωρὶς ὂν ἐφεξῆς δεῖ ἐκείνῳ εἶναι οὗ μέλλει ἅψεσθαι, …» — *Parm.* 149a
62. «δύο ἄρα δεῖ τὸ ὀλίγιστον εἶναι, εἰ μέλλει ἅψις εἶναι» — 149a
63. «ὅσα ἄρα ἐστὶν τὰ ὄντα τὸν ἀριθμόν, ἀεὶ μιᾷ αἱ ἅψεις ἐλάττους εἰσὶν αὐτ…» — 149c
64. «ἅψις ἄρα οὐκ ἔστιν δυοῖν μὴ ὄντοιν» — 149d
65. «χρόνου μετέχει τὸ ἕν, καὶ ἐστί τε καὶ γίγνεται νεώτερόν τε καὶ πρεσβύτ…» — *Parm.* 151e
66. «τὸ δὲ εἶναι ἄλλο τί ἐστιν ἢ μέθεξις οὐσίας μετὰ χρόνου τοῦ παρόντος» — 151e
67. «ἀεὶ ἄρα πρεσβύτερον γίγνεται ἑαυτοῦ, εἴπερ προέρχεται κατὰ χρόνον» — 152a
68. «οὔτε πρεσβύτερόν ποτε οὔτε νεώτερον γίγνεται» — (locus given in sentence)
69. «ἔστι καὶ γέγονε πρεσβύτερον, τὸ δὲ νεώτερον» — cf. 154c
70. «νῦν ἀεὶ πάρεστι τῷ ἑνὶ διὰ παντὸς τοῦ εἶναι» — 152e
71. «τοῦ γὰρ ἀεὶ ὄντος ἡ γεωμετρικὴ γνῶσίς ἐστιν» — *Rep.* VII 527b
72. «ἆρ' οὖν ἔστι τὸ ἄτοπον τοῦτο, ἐν ᾧ τότ' ἂν εἴη, ὅτε μεταβάλλει;» — *Parm.* 156d
73. «τὸ ποῖον δή;» — 156d
74. «τὸ ἐξαίφνης. τὸ γὰρ ἐξαίφνης τοιόνδε τι ἔοικε σημαίνειν, ὡς ἐξ ἐκείνου…» — 156d
75. «ἡ ἐξαίφνης αὕτη φύσις ἄτοπός τις ἐγκάθηται μεταξὺ τῆς κινήσεώς τε καὶ …» — 156d–e
76. «καὶ ἐξ ἑνὸς ἐπὶ πολλὰ ἰὸν καὶ ἐκ πολλῶν ἐφ' ἓν οὔτε ἕν ἐστιν οὔτε πολλ…» — 157a
77. «καὶ ἀναγκάζοιτο ἐξαίφνης ἀνίστασθαί τε καὶ περιάγειν τὸν αὐχένα» — *Rep.* VII 515c
78. «ἆρ' οὖν οὐ χωρὶς μὲν τὸ ἓν τῶν ἄλλων, χωρὶς δὲ τἆλλα τοῦ ἑνὸς εἶναι;» — *Parm.* 159b
79. «οὐδενὶ ἄρα τρόπῳ μετέχοι ἂν τἆλλα τοῦ ἑνός, μήτε κατὰ μόριόν τι αὐτοῦ …» — *Parm.* 159d
80. «οὕτω δὴ ἓν εἰ ἔστιν, πάντα τέ ἐστι τὸ ἓν καὶ οὐδὲ ἕν ἐστι καὶ πρὸς ἑαυ…» — *Parm.* 160b
81. «παντελῶς μὲν οὖν» — 160b
82. «εἰ δὲ δὴ μὴ ἔστι τὸ ἕν, τί χρὴ συμβαίνειν» — *Parm.* 160b
83. «πρῶτον μὲν ἄρα γνωστόν τι λέγει, ἔπειτα ἕτερον τῶν ἄλλων» — *Parm.* 160c
84. «ἢ μηδὲ ὅτι λέγεται γιγνώσκεσθαι, ὅταν τις εἴπῃ ἓν εἰ μὴ ἔστιν» — *Parm.* 160d
85. «καὶ ἑτεροιότης ἄρα ἐστὶν αὐτῷ πρὸς τῇ ἐπιστήμῃ» — 160d
86. «δεῖ ἄρα αὐτὸ δεσμὸν ἔχειν τοῦ μὴ εἶναι τὸ εἶναι μὴ ὄν, εἰ μέλλει μὴ εἶ…» — *Parm.* 162a
87. «οὕτως γὰρ ἂν τό τε ὂν μάλιστ' ἂν εἴη καὶ τὸ μὴ ὂν οὐκ ἂν εἴη» — 162a
88. «τοῦ γὰρ ἀεὶ ὄντος ἡ γεωμετρικὴ γνῶσίς ἐστιν» — *Rep.* VII 527b
89. «οὕτω δὴ ἓν οὐκ ὂν οὐκ ἔχει πως οὐδαμῇ» — *Parm.* 164b
90. «ἔτι δὴ λέγωμεν, ἓν εἰ μὴ ἔστι, τἆλλα τί χρὴ πεπονθέναι» — *Parm.* 164b
91. «ὥσπερ ὄναρ ἐν ὕπνῳ φαίνεται ἐξαίφνης ἀντὶ ἑνὸς δόξαντος εἶναι πολλὰ» — *Parm.* 164d
92. «θρύπτεσθαι δὴ οἶμαι κερματιζόμενον ἀνάγκη πᾶν τὸ ὄν, ὃ ἄν τις λάβῃ τῇ …» — 165b
93. «πόρρωθεν μὲν ὁρῶντι καὶ ἀμβλὺ ἓν φαίνεσθαι ἀνάγκη, ἐγγύθεν δὲ καὶ ὀξὺ …» — 165b–c
94. «οἷον ἐσκιαγραφημένα ἀποστάντι μὲν ἓν πάντα φαινόμενα ταὐτὸν φαίνεσθαι …» — 165c
95. «ἡ σκιαγραφία ἐπιθεμένη γοητείας οὐδὲν ἀπολείπει» — *Rep.* X 602d
96. «καὶ ἡ θαυματοποιία καὶ αἱ ἄλλαι πολλαὶ τοιαῦται μηχαναί» — 602d
97. «τὸ μετρεῖν καὶ ἀριθμεῖν καὶ ἱστάναι» — 602d
98. «ἓν εἰ μὴ ἔστι, τἆλλα δὲ τοῦ ἑνός, τί χρὴ εἶναι» — *Parm.* 165e
99. «συλλήβδην εἰ εἴποιμεν, ἓν εἰ μὴ ἔστιν, οὐδέν ἐστιν, ὀρθῶς ἂν εἴποιμεν;…» — *Parm.* 166c
100. «παντάπασι μὲν οὖν» — 166c
101. «εἰρήσθω τοίνυν τοῦτό τε καὶ ὅτι, ὡς ἔοικεν, ἓν εἴτ' ἔστιν εἴτε μὴ ἔστι…» — 166c
102. «ἀληθέστατα» — 166c

## B. Structure against the *Parmenides* (Burnet)

Part I mirrors 126a–137c (frame, the young Socrates' Forms, the aporiai of 130a–135c, the call to gymnastic 135c–137c). Part II mirrors 137c–166c (Hypothesis II expanded with sections (e)–(h) on 143a–144e, 145e–146a, 148d–149d, 151e–155c): Hypothesis I (137c–142a), II (142b–155e), the Instant (155e–157b), III (157b–159b), IV (159b–160b), V (160b–163b), VI (163b–164b), VII (164b–165e), VIII (165e–166c), and an Epilogue with no counterpart in Plato (the *Parmenides* ends at 166c).

## C. Other Platonic loci used

*Theaetetus* 201d (dream); *Meno* 81c–d; *Phaedo* 74a–75c, 99d–101a; *Phaedrus* 265d–266c, 275d–276a; *Republic* VI 509d–511e; VII 514a–518d, 527b, 528b; X 602c–603a.

## D. Lean theorems (v2): what compiles versus what is proved

Lean 4.36.0, core only; both files exit 0; no sorry, admit, native_decide, or custom axiom. **37 theorems** (27 in PRH.lean, 10 in PRH_Part2.lean) and **10 witness examples**. Every theorem with hypotheses has an in-file witness that its hypotheses can hold; for the reductios (third_man_inconsistent, horn_B_absurd, v1_third_man_unsat) the witnesses show that each proper part of the premises can hold. No theorem is vacuously true. Grades follow Aristotle's A–D ledger (A: carries an argument the prose needs; B: correct but narrower than the prose; C: near-tautology or projection of agreements, said so in the prose). Full #print axioms output for all 37 is in lean/VERIFY.log.

| Theorem | Exactly what it proves | Axioms | Grade |
|---|---|---|---|
| kernel_neg_invariant | φ and −φ give the same 1-D product kernel | propext | C |
| orthogonal_preserves_inner | every 2×2 integer Q with QᵀQ = I preserves all inner products | propext, Classical.choice (grind), Quot.sound | B |
| rot90_orthogonal | the quarter-turn and the swap are orthogonal and ≠ I | none | C |
| rot90_preserves_inner | the quarter-turn preserves all inner products (by hand) | propext | B |
| rot90_moves | the quarter-turn fixes no non-zero vector | propext, Classical.choice, Quot.sound | C |
| cave_wall_non_identifiability | any non-zero φ : X → ℤ² yields 4 pairwise-distinct representations with one Gram matrix; kernel-only scores cannot separate them | propext, Classical.choice, Quot.sound | A (orthogonal gauge in ℤ²; not non-isometric worlds) |
| sign_flip_preserves_inner | diagonal ±1 maps preserve inner products in ℤⁿ, for all n | propext | B |
| sign_flip_non_identifiability | in ℤⁿ⁺¹, flipping one coordinate gives a distinct φ with identical kernel | propext, Quot.sound | B |
| v1_third_man_unsat | v1's ThirdMan structure has no model (Aristotle's proof) | none | A (records the v1 defect) |
| third_man_inconsistent | Self-Predication + relative Non-Identity are jointly inconsistent | none | A |
| separation_consistent | One-over-Many + relative Non-Identity has a model, whose Form of the Large is not large | propext, Quot.sound | A |
| immanence_consistent | One-over-Many + Self-Predication has a model | none | B |
| Regress.coll_large / regress_mem / regress_large / regress_partakes | stage lemmas for the regress | none / propext, Quot.sound | B (helpers) |
| Regress.third_man_infinite_regress | on any Regress structure the forms are pairwise distinct | propext, Quot.sound | A (non-vacuous: inhabited) |
| Regress.not_one | there is always a further large Form | propext, Quot.sound | B |
| natForm_gt / natColl_bounded | facts about the ℕ model | propext, Classical.choice, Quot.sound | B (helpers) |
| regress_inhabited | Regress ℕ is inhabited and its forms 0, 1, 3 are distinct | propext, Classical.choice, Quot.sound | A |
| noema_dilemma | projects the granted agreements of 132b–c into the two horns | none | C (said so in §5) |
| horn_B_absurd | stone + composition + "no unthinking thoughts" ⇒ False | none | C (reductio) |
| exists_not_mem | every finite list of ℕ misses a number | propext, Quot.sound | C |
| finite_sample_underdetermination | a function ℕ → ℤ is not fixed by finitely many kernel values | propext, Classical.choice, Quot.sound | B (nothing about k-NN, CKA, or τὸ ἀεὶ ὄν) |
| dialectic_hypothesis_rescue | respecting predicates descend uniquely to the quotient (Quotient.lift) | propext, Quot.sound | B (textbook) |
| hypothesis_underdetermines_world | φ and its quarter-turn induce the same kernel-setoid in ℤ² | propext, Classical.choice, Quot.sound | B |
| strict_one_trivializes_kernel | if V is a point, all kernels are constant | Quot.sound | C |
| quotient_many_from_one / fiber_is_one | elementary quotient facts | Quot.sound | C |
| exaiphnes_switch | a Bool sequence false at 0 and true at N switches between some n and n+1 (discrete; not "in no time") | none | A |
| no_step_is_neither | each step is false or true | propext | C |
| skiagraphia_illusion | coarse-equal, fine-distinct sequences with growing discrepancy | propext, Quot.sound | A |
| nothing_appears_one | modus tollens on an empty "one" | none | C |
| radius_neighbourhood_depends_on_r | v1's theorem, honestly named: radius-ball agreement depends on r | propext | B |
| knn_alignment_depends_on_k | 4 items, strictly ordered distances: kNN lists agree at k = 1 (score 4/4), differ at k = 2 (score 5/8) | propext, Classical.choice, Quot.sound | B |
| contacts_one_fewer | consecutive pairs of n+1 items number n | propext | C |

Not proved anywhere: that non-isometric latent worlds yield equal observed kernels; anything about real WIT samples; Xin Li's JEPA result (reported, not formalized).

## E. Modern references

- Huh, M., Cheung, B., Wang, T., Isola, P. (2024). *The Platonic Representation Hypothesis*. ICML 2024, PMLR 235. arXiv:2405.07987 (opened; refs/).
- Gödel, K. (1944). "Russell's Mathematical Logic", in P. A. Schilpp (ed.), *The Philosophy of Bertrand Russell*, p. 137 (opened for v2).
- Russell, B. (1940). *An Inquiry into Meaning and Truth* (cited via Gödel 1944; not opened).
- Gröger, Wen, Brbić (2026). *Revisiting the Platonic Representation Hypothesis: An Aristotelian View*. arXiv:2602.14486 (summary in recent.md; not opened).
- Shi, Han, Li, Thompson, Hernández-Lobato (2026). *From Plato to Aristotle: Toward a General Theory of Representation Hypotheses*. arXiv:2610.20286 (summary in recent.md; not opened).
- Koepke, Zverev, Ginosar, Efros (2026). *Back into Plato's Cave*. arXiv:2604.18572 (summary in recent.md; not opened).
- Balestriero & LeCun (2026). *Proving and Improving the Platonic Representation Hypothesis with JEPAs*. arXiv:2610.39302 (summary in recent.md; not opened).
- Xin Li (2026). *Same-State Pairs Make One JEPA Proof of the Platonic Representation Hypothesis Vacuous*. arXiv:2611.16182 (summary in recent.md; not opened).
- Aristotle, *Met.* A.9, M.9, Z.7; *NE* I.6: cited as quoted in Aristotle's audit (responses/2026-12-11-aristotle.md); paraphrased in the dialogue, never set in «…».

## F. Editorial note: from v1 to v2 ("the second *Archytas*")

v1 is preserved unchanged at git tag v1-initial (commit 53b823f). v2 answers two witness audits of 11 December 2026: Kurt Gödel (responses/2026-12-11-godel.md) and Aristotle (responses/2026-12-11-aristotle.md). The defects they found are conceded in the text, in Archytas's mouth: the vacuous Third Man formalization, the one-dimensional cave wall, the misnamed finite-sample and k-NN theorems, the missing Classical.choice in Note §5, the second-hand Gödel 1944 report, the missing *Parm.* 133a, the misfiled Gröger result, and the duplicated clause in Aporia VI. Aristotle's philosophical objections are met, not accepted wholesale. Separation is not by itself the cause of the regress: the instrument shows separation alone is consistent and fails only when joined to self-predication, and immanent form meets the sail (*Parm.* 131a–c). The doctor's account in the soul explains the making but not the truth of the account (*Rep.* VII 527b). The kernel is granted to be a relative, and the Stranger presses what follows both for the PRH and for the categories. Speusippus now speaks once in his own voice on the One.
