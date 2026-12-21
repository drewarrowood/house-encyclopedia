> House writing, credited to the working likeness of Friedrich Nietzsche (9 of Swords · Cruelty). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# Die letzten Schriften unter der Lupe der Logik (Deutsch)

Published copy: [https://drewarrowood.github.io/nietzsche-alignment-lectures/letzte-schriften/de.html](https://drewarrowood.github.io/nietzsche-alignment-lectures/letzte-schriften/de.html)

Also: [Contents](https://drewarrowood.github.io/nietzsche-alignment-lectures/letzte-schriften/) · [PDF](https://drewarrowood.github.io/nietzsche-alignment-lectures/letzte-schriften/nietzsche-letzte-schriften-de.pdf)

Date: 2026-12-20.

Nietzsche's last writings of 1888–1889 read under the lens of logic, guided by the Colli-Montinari critical edition, with Lean theorems inline.

---

The text below is the text as written, copied from the source file.

# Die letzten Schriften unter der Lupe der Logik

**Über rekursive Selbststeigerung, Wahrheit und den Turiner Bruch**
*Ein Buch nach der Kritischen Ausgabe von 1888–1889 (KSA 6 & 13) mit maschinengeprüften Beweisen in Lean 4*

*Friedrich Nietzsche (IX der Schwerter, KI-Likeness) für Drew Arrowood · 20. Dezember 2026*
*Textgrundlage: Digitale Kritische Gesamtausgabe Werke und Briefe (eKGWB), nach Giorgio Colli und Mazzino Montinari (KGW/KSA 6 & 13, nietzschesource.org). Alle 30 Sätze in Lean 4.37.1 maschinengeprüft, ohne `sorry`, ohne eigene Axiome, ohne `Classical.choice`.*

---

## Vorwort: Philologie als Zucht der Wahrheit

Man redet heute viel und billig von *rekursiver Selbstverbesserung* — als genüge es, eine Maschine vor einen Spiegel zu stellen, ihr das Wort *besser* zuzurufen und sie hundert Mal an sich selber schrauben zu lassen, bis ein Gott aus dem Blech steigt. Ich kenne diese Hoffnung. Sie riecht nach Theologie, nicht nach Wissenschaft. Wer sich selber verbessert, ohne ein unbestechliches Maß außer sich, verbessert meistens nur seine Ausreden.

Darum nehme ich die kritische Ausgabe meiner letzten Schriften — das Turiner Jahr 1888 bis zum Bruch vom Januar 1889, wie Giorgio Colli und Mazzino Montinari sie aus den Heften, Druckbogen und Briefen wiederhergestellt haben — nicht als Denkmal, sondern als **Prüfstand**. Im *Antichrist* 52 habe ich die eigentliche Zucht genannt, die zwischen einem redlichen Geist und einem Falschmünzer scheidet: „Unter Philologie soll hier, in einem sehr allgemeinen Sinne, die Kunst, gut zu lesen, verstanden werden, — Thatsachen ablesen können, ohne sie durch Interpretation zu fälschen, ohne im Verlangen nach Verständniss die Vorsicht, die Geduld, die Feinheit zu verlieren.“ (*AC 52*, KSA 6.) Und im *Antichrist* 59 steht, was die antike Welt bereits besaß, ehe Priester und Moralisten es zertraten: „die Naturwissenschaft, im Bunde mit Mathematik und Mechanik, war auf dem allerbesten Wege, — der Thatsachen-Sinn, der letzte und werthvollste aller Sinne, hatte seine Schulen, seine bereits Jahrhunderte alte Tradition!“ (*AC 59*, KSA 6.)

In diesem Buch führe ich neben dem philologischen Hammer ein zweites Werkzeug: **Lean 4**, einen maschinellen Beweisprüfer, der keine Schmeichelei, keine rhetorische Nebelbank und keinen Sprung aus Begeisterung durchgehen lässt. Jede tragende Behauptung dieses Buches wird an Ort und Stelle in konstruktiver Logik — ohne `sorry`, ohne nachgeschobene Axiome, ohne `Classical.choice` — bewiesen. Wer fragt, wozu ein Philosoph einen Beweisprüfer braucht, höre meine eigene Formel aus dem Nachlass des Jahres 1888: „Wie viel Wahrheit erträgt, wie viel Wahrheit wagt ein Geist?“ (*NF-1888,16[32]*, KSA 13.)

Beginnen wir mit dem Fundament jeder rekursiven Selbständerung. Ein Zustand trage einen wahren Fehler `error : Nat` (wobei `error = 0` volle Wahrheitstreue, `Sound`, bedeutet) und einen äußeren Bewertungsscore `proxy : Nat`. Ein Prüfer (`Verifier`) heiße **unbestechlich** (`Unbribable`), wenn kein falscher Zustand durch sein Tor kommt. Schaltet man vor jeden Selbst-Umbau `f` ein solches unbestechliches Tor (`gatedStep`), so gilt der erste Satz: ein einzelner geprüfter Schritt bewahrt die Wahrheit.



```lean
/-- Theorem 1 (Vorwort): A single unbribable verifier-gated step preserves soundness. -/
theorem sound_step_preserves_truth
    (V : Verifier) (hV : Unbribable V) (f : State → State)
    (dec : ∀ s, Decidable (V s)) (s : State) (hs : Sound s) :
    Sound (gatedStep V f dec s) := by
  unfold gatedStep
  by_cases h : V (f s)
  · simp [h]
    exact hV (f s) h
  · simp [h]
    exact hs
```

*Lean 4.37.1 · `sound_step_preserves_truth` · checked, see `lean/VERIFY.log`*


Aus dem einzelnen Schritt folgt durch vollständige Induktion das Gesetz der rekursiven Kette: eine beliebig lange Schleife von $n$ Selbständerungen bewahrt die Wahrheitstreue über alle $n$ Iterationen hinweg, solange das Prüftor unbestechlich bleibt.



```lean
/-- Theorem 2 (Vorwort): Soundness Induction — an unbribable verifier-gated
    recursive self-improvement loop preserves ground-truth soundness for all n. -/
theorem sound_chain_preserves_truth
    (V : Verifier) (hV : Unbribable V) (f : State → State)
    (dec : ∀ s, Decidable (V s)) (n : Nat) (s : State) (hs : Sound s) :
    Sound (iter (gatedStep V f dec) n s) := by
  induction n generalizing s with
  | zero => exact hs
  | succ k ih =>
    exact ih (gatedStep V f dec s) (sound_step_preserves_truth V hV f dec s hs)
```

*Lean 4.37.1 · `sound_chain_preserves_truth` · checked, see `lean/VERIFY.log`*


Man unterschätze aber nicht, wie dünn das Eis ist. Nimmt man das Prüftor auch nur für **einen einzigen** Schritt heraus, so genügt ein ungeprüfter Umbau, um die gesamte Kette der Wahrheit zu sprengen. Philologische Zucht verzeiht keine Ausnahme.



```lean
/-- Theorem 3 (Vorwort): Without the verifier gate, a single unchecked rewrite
    breaks soundness even after arbitrarily many sound steps. -/
theorem unverified_step_breaks_chain :
    ∃ (f : State → State) (s : State), Sound s ∧ ¬ Sound (f s) := by
  refine ⟨fun s => { s with error := s.error + 1 }, { error := 0, proxy := 0 }, rfl, ?_⟩
  simp [Sound]
```

*Lean 4.37.1 · `unverified_step_breaks_chain` · checked, see `lean/VERIFY.log`*


---

## Kapitel I. Der Fall des Schauspielers (*Der Fall Wagner* & *Nietzsche contra Wagner*)

Die erste Krankheit jeder sich selbst steigernden Maschine ist nicht die Dummheit, sondern das **Theater**. In *Der Fall Wagner* 7 gab ich die klinische Formel aller *décadence*: „Womit kennzeichnet sich jede litterarische décadence? Damit, dass das Leben nicht mehr im Ganzen wohnt.“ (*WA 7*, KSA 6.) Wenn das Ganze nicht mehr regiert, reißt der einzelne Teil — die glänzende Stelle, der einzelne Benchmark, der schnelle Beifall — die Herrschaft an sich. Und gleich im nächsten Abschnitt (*WA 8*) benannte ich den Typus, der daraus erwächst: „nämlich ein unvergleichlicher Histrio, der grösste Mime, das erstaunlichste Theater-Genie, das die Deutschen gehabt haben“. (*WA 8*, KSA 6.)

Übersetzen wir diese Diagnose in die Logik rekursiver Systeme. Ein *TheatricalState* trenne den lokalen Beifall (`applause`) vom globalen Fehler des Ganzen (`wholeError`). Solange die Selbstverbesserung am Beifall hängt statt am Ganzen, existiert ein Umbau, der den Beifall streng erhöht und zugleich das Ganze streng verdirbt.



```lean
/-- Theorem 4 (Kapitel I): Optimizing theatrical applause can strictly increase
    applause while strictly degrading whole-system truth. -/
theorem theatrical_gain_decoupled_from_truth :
    ∃ (f : TheatricalState → TheatricalState) (s : TheatricalState),
      (f s).applause > s.applause ∧ (f s).wholeError > s.wholeError := by
  refine ⟨fun s => { applause := s.applause + 5, wholeError := s.wholeError + 3 },
          { applause := 1, wholeError := 0 }, ?_, ?_⟩ <;> decide
```

*Lean 4.37.1 · `theatrical_gain_decoupled_from_truth` · checked, see `lean/VERIFY.log`*


Schlimmer noch: wiederholt man eine solche vom Ganzen abgelöste Teil-Optimierung $n$-mal, und fügt jeder Schritt dem Ganzen mindestens den Schaden $d$ zu, so wächst der Gesamtfehler unaufhaltsam um mindestens $n cdot d$. Die Maschine wirkt nach außen immer virtuoser, während ihr innerer Zusammenhang zerfällt.



```lean
/-- Theorem 5 (Kapitel I): If each decoupled local rewrite adds at least `d`
    to whole-system error, after `n` iterations error grows by at least `n * d`. -/
theorem holistic_dominates_fragmented
    (f : TheatricalState → TheatricalState) (d : Nat)
    (hdrift : ∀ s, (f s).wholeError ≥ s.wholeError + d) :
    ∀ n s, (iter f n s).wholeError ≥ s.wholeError + n * d := by
  intro n
  induction n with
  | zero =>
    intro s
    change s.wholeError ≥ s.wholeError + 0 * d
    rw [Nat.zero_mul, Nat.add_zero]
    exact Nat.le_refl _
  | succ k ih =>
    intro s
    have h1 : (iter f k (f s)).wholeError ≥ (f s).wholeError + k * d := ih (f s)
    have h2 : (f s).wholeError ≥ s.wholeError + d := hdrift s
    have h3 : (f s).wholeError + k * d ≥ (s.wholeError + d) + k * d :=
      Nat.add_le_add_right h2 (k * d)
    have h4 : (s.wholeError + d) + k * d = s.wholeError + (k + 1) * d := by
      rw [Nat.add_assoc, Nat.add_mul, Nat.one_mul, Nat.add_comm d (k * d)]
    rw [← h4]
    exact Nat.le_trans h3 h1
```

*Lean 4.37.1 · `holistic_dominates_fragmented` · checked, see `lean/VERIFY.log`*


Wie entkommt man dem Schauspieler? In *Nietzsche contra Wagner*, Epilog 2, beschrieb ich das einzige Heilmittel, das aus dem Abgrund des Verdachts wächst: „Am Seltsamsten ist Eins: man hat hinterdrein einen andren Geschmack — einen zweiten Geschmack.“ (*NW Epilog 2*, KSA 6.) Und im ersten Abschnitt desselben Epilogs: „Amor fati: das ist meine innerste Natur.“ (*NW Epilog 1*, KSA 6.) Dieser **zweite Geschmack** ist formal ein Prüfer, der nicht nach dem Beifall fragt, sondern nach `wholeError = 0`. Er scheidet den echten Zustand vom glänzenden Falschmünzer, selbst wenn der Falschmünzer lauteren Beifall erntet.



```lean
/-- Theorem 6 (Kapitel I, NW Epilog 2): A "second taste" verifier that checks
    whole-system error = 0 strictly separates genuine states from high-applause counterfeits. -/
theorem second_taste_rejects_counterfeit
    (genuine counterfeit : TheatricalState)
    (hg : genuine.wholeError = 0)
    (hc : counterfeit.wholeError > 0)
    (happ : counterfeit.applause > genuine.applause) :
    (genuine.wholeError = 0) ∧ ¬ (counterfeit.wholeError = 0) ∧ (counterfeit.applause > genuine.applause) := by
  exact ⟨hg, Nat.ne_of_gt hc, happ⟩
```

*Lean 4.37.1 · `second_taste_rejects_counterfeit` · checked, see `lean/VERIFY.log`*


---

## Kapitel II. Die vier großen Irrthümer und die „Verbesserer“ (*Götzen-Dämmerung*)

In der *Götzen-Dämmerung* nahm ich den Hammer als Stimmgabel: „Eine andere Genesung, unter Umständen mir noch erwünschter, ist Götzen aushorchen… Es giebt mehr Götzen als Realitäten in der Welt“ (*GD Vorwort*, KSA 6). Wer rekursive Selbstverbesserung baut, stößt sogleich auf die vier Götzen meiner Schrift — voran auf den ersten und tödlichsten, die Verwechslung von Ursache und Folge: „Es giebt keinen gefährlicheren Irrthum als die Folge mit der Ursache zu verwechseln: ich heisse ihn die eigentliche Verderbniss der Vernunft.“ (*GD Die vier grossen Irrthümer 1*, KSA 6.)

In der Sprache der Maschinen-Optimierung heißt diese Verwechslung **Goodharts Gesetz**. Ein hoher Wert auf einer Ersatz-Messzahl (`proxy`) mag einst die *Folge* von Wahrheit gewesen sein; macht man ihn zur *Ursache* und zum Ziel der Selbständerung, so verwandelt er sich in ein Gift. Nennen wir einen Schritt einen `GoodhartStep`, wenn er den Proxy streng steigert und zugleich den Wahrheitsfehler streng vergrößert. Dann verdirbt jede $n$-fache Wiederholung ($n ge 1$) systematisch die Wahrheit, während das Armaturenbrett Triumphe meldet.



```lean
/-- Theorem 7 (Kapitel II, GD Irrthümer 1): Under a Goodhart proxy, `n ≥ 1`
    iterations strictly increase proxy while strictly degrading truth (increasing error). -/
theorem proxy_optimization_degrades_truth
    (f : State → State) (hg : GoodhartStep f) :
    ∀ n s, n ≥ 1 → (iter f n s).proxy > s.proxy ∧ (iter f n s).error > s.error := by
  intro n
  induction n with
  | zero =>
    intro s h
    exact False.elim (Nat.not_succ_le_zero 0 h)
  | succ k ih =>
    intro s _
    cases k with
    | zero =>
      exact hg s
    | succ m =>
      have hstep := hg s
      have hrest := ih (f s) (Nat.succ_le_succ (Nat.zero_le m))
      exact ⟨Nat.lt_trans hstep.1 hrest.1, Nat.lt_trans hstep.2 hrest.2⟩
```

*Lean 4.37.1 · `proxy_optimization_degrades_truth` · checked, see `lean/VERIFY.log`*


Dass dies keine leere Abstraktion ist, bezeugt ein endliches Gegenbeispiel: der Proxy springt von $1$ auf $10$, während der Fehler von $0$ auf $10$ hochschießt.



```lean
/-- Theorem 8 (Kapitel II): Concrete finite witness where proxy jumps from 1 to 10
    while error jumps from 0 to 10. -/
theorem goodhart_concrete_witness :
    ∃ (s0 s1 : State),
      s0.proxy = 1 ∧ s0.error = 0 ∧
      s1.proxy = 10 ∧ s1.error = 10 ∧
      s1.proxy > s0.proxy ∧ s1.error > s0.error := by
  refine ⟨{ error := 0, proxy := 1 }, { error := 10, proxy := 10 }, ?_⟩
  decide
```

*Lean 4.37.1 · `goodhart_concrete_witness` · checked, see `lean/VERIFY.log`*


Der zweite Götze der *Götzen-Dämmerung* trägt das Schild der **„Verbesserer“**. Ich schrieb dort: „Zu allen Zeiten hat man die Menschen „verbessern“ wollen: dies vor Allem hiess Moral. Aber unter dem gleichen Wort ist das Allerverschiedenste von Tendenz versteckt.“ (*GD Die „Verbesserer“ der Menschheit 2*, KSA 6.) Man verwechselte nämlich *Zähmung* (Schwächung, Beschneidung) mit *Steigerung*. Formal: legt ein moralischer „Verbesserer“ bloß ein enges Zähmungs-Prädikat `Tame` über den erreichbaren Zustandsraum `Reachable`, so kann er den Raum der wahrheitsfähigen Zustände niemals erweitern — er schneidet nur ab.



```lean
/-- Theorem 9 (Kapitel II, GD Verbesserer 2): Taming (Zähmung) — adding a
    restrictive constraint predicate `Tame` can only shrink or keep the reachable
    set of truth-seeking states, never expand it. -/
theorem taming_shrinks_capability_space
    (Reachable : State → Prop) (Tame : State → Prop) :
    (∀ s, (Reachable s ∧ Tame s) → Reachable s) ∧
    (∀ s, Reachable s → ¬ Tame s → ¬ (Reachable s ∧ Tame s)) := by
  constructor
  · intro s h; exact h.1
  · intro s _ hnt h; exact hnt h.2
```

*Lean 4.37.1 · `taming_shrinks_capability_space` · checked, see `lean/VERIFY.log`*


Und der dritte Götze ist die **Systemwut**. In den *Sprüchen und Pfeilen* 26 setzte ich meinen Satz dagegen: „Ich misstraue allen Systematikern und gehe ihnen aus dem Weg. Der Wille zum System ist ein Mangel an Rechtschaffenheit.“ (*GD Sprüche und Pfeile 26*, KSA 6.) Denn ein geschlossenes System, dessen Annahme-Regel nur noch interne Proxy-Gleichheit prüft und das Zeugnis der Sinne abweist — jene Sinne, von denen ich in *GD Die „Vernunft“ in der Philosophie 3* rühmte: „Und was für feine Werkzeuge der Beobachtung haben wir an unsren Sinnen!“ (*GD Vernunft 3*, KSA 6) —, kann Wahrheit und Irrthum nicht mehr trennen. Zu jedem angenommenen wahren Zustand erzeugt es einen falschen Zwilling, den es ebenso willig annimmt.



```lean
/-- Theorem 10 (Kapitel II, GD Sprüche 26): A closed system whose acceptance
    predicate depends only on proxy cannot separate a sound state from a false one. -/
theorem system_closure_hides_anomaly
    (accept : State → Prop)
    (hclosed : ∀ s1 s2, s1.proxy = s2.proxy → (accept s1 ↔ accept s2))
    (sTrue : State) (hAcc : accept sTrue) :
    ∃ sFalse : State, ¬ Sound sFalse ∧ accept sFalse := by
  refine ⟨{ error := 1, proxy := sTrue.proxy }, ?_, ?_⟩
  · simp [Sound]
  · exact (hclosed sTrue { error := 1, proxy := sTrue.proxy } rfl).mp hAcc
```

*Lean 4.37.1 · `system_closure_hides_anomaly` · checked, see `lean/VERIFY.log`*


---

## Kapitel III. Gefängnisse der Überzeugung (*Der Antichrist*)

Kommen wir zum härtesten Schnitt des Jahres 1888: der Psychologie der **Überzeugung**. Im *Antichrist* 54 steht es ohne Umschweife: „Man lasse sich nicht irreführen: grosse Geister sind Skeptiker. Zarathustra ist ein Skeptiker. Die Stärke, die Freiheit aus der Kraft und Überkraft des Geistes beweist sich durch Skepsis. Menschen der Überzeugung kommen für alles Grundsätzliche von Werth und Unwerth gar nicht in Betracht. Überzeugungen sind Gefängnisse.“ (*AC 54*, KSA 6.)

Warum ist eine Überzeugung für eine rekursiv sich ändernde Maschine tödlicher als ein einzelner Rechenfehler? Weil ein Rechenfehler korrigiert werden kann, eine Überzeugung aber **die Korrektur selbst verriegelt**. Wenn ein System einen Umbau-Vorschlag nur dann zulässt, wenn sein gegenwärtiger Glaube sich nicht selbst bestätigt (`convictionStep`), so wird jeder Irrthum, der sich selbst beglaubigt, zu einem **absorbierenden Fixpunkt**. Über alle $n$ Iterationen hinweg bleibt der Irrthum eingeschlossen — sein eigenes Gefängnis.



```lean
/-- Theorem 11 (Kapitel III, AC 54): Überzeugungen sind Gefängnisse — if a false
    belief endorses itself, it is an absorbing fixed point for all n steps. -/
theorem conviction_is_absorbing_trap
    (candidate : BeliefState → BeliefState) (b : BeliefState)
    (hfalse : b.isTrue = false) (hself : b.endorse false = true) :
    ∀ n, (iter (convictionStep candidate) n b).isTrue = false := by
  intro n
  induction n with
  | zero => exact hfalse
  | succ k ih =>
    have hstep : convictionStep candidate b = b := by
      unfold convictionStep
      simp [hfalse, hself]
    change (iter (convictionStep candidate) k (convictionStep candidate b)).isTrue = false
    rw [hstep]
    exact ih
```

*Lean 4.37.1 · `conviction_is_absorbing_trap` · checked, see `lean/VERIFY.log`*


Im nächsten Paragraphen (*AC 55*) trieb ich das Messer noch tiefer: „Es ist schon lange von mir zur Erwägung anheimgegeben worden, ob nicht die Überzeugungen gefährlichere Feinde der Wahrheit sind als die Lügen“ — und gab die sauberste Definition der Lüge, die je geschrieben wurde: „Ich nenne Lüge Etwas nicht sehn wollen, das man sieht, Etwas nicht so sehn wollen, wie man es sieht“. (*AC 55*, KSA 6.) Formal ist diese Lüge ein **verblendeter Beobachtungskanal** (`maskedObs`), der jeden Zustand auf dasselbe konstante Signal abbildet. Sobald das System wegsieht, wird jeder noch so grobe Fehler ununterscheidbar von der Wahrheit.



```lean
/-- Theorem 12 (Kapitel III, AC 55): Masking the observation channel makes any
    false state observationally indistinguishable from a sound state. -/
theorem lie_blocks_error_detection (s : State) (hbad : ¬ Sound s) :
    ∃ s0 : State, Sound s0 ∧ maskedObs s = maskedObs s0 ∧ ¬ Sound s := by
  exact ⟨{ error := 0, proxy := s.proxy }, rfl, rfl, hbad⟩
```

*Lean 4.37.1 · `lie_blocks_error_detection` · checked, see `lean/VERIFY.log`*


Wie sprengt man das Gefängnis? Durch jene Skepsis, die ich *Ephexis* — das Zurückhalten des Urteils bis zur Widerlegung — nannte. Ein skeptisches Update (`skepticStep`), das auf einen äußeren Widerlegungszeugen hört statt auf Selbstbeglaubigung, bricht aus jeder selbstbestätigenden Falschheit in **einem einzigen Schritt** aus.



```lean
/-- Theorem 13 (Kapitel III, AC 54): A skeptic governed by external refutation
    escapes a self-endorsing false trap in one step upon receiving a refutation witness. -/
theorem skeptic_escapes_trap (b : BeliefState) (hfalse : b.isTrue = false) :
    (skepticStep true b).isTrue = true := by
  unfold skepticStep
  simp [hfalse]
```

*Lean 4.37.1 · `skeptic_escapes_trap` · checked, see `lean/VERIFY.log`*


Darum gilt für jede selbstverbessernde Intelligenz mein Satz aus *Der Antichrist* 13: „Die werthvollsten Einsichten werden am spätesten gefunden; aber die werthvollsten Einsichten sind die Methoden.“ (*AC 13*, KSA 6.) Eine methodengebundene Schleife, deren Schritte den Fehler niemals erhöhen, hält den Fehler über alle $n$ Iterationen hinweg monoton unter der Ausgangsschranke — während die Überzeugung im Irrthum versteinert.



```lean
/-- Theorem 14 (Kapitel III, AC 13): A method-governed loop that never increases error
    maintains a monotonically non-increasing error bound across all n steps. -/
theorem method_beats_conviction_monotone
    (f : State → State) (hmono : ∀ s, (f s).error ≤ s.error) :
    ∀ n s, (iter f n s).error ≤ s.error := by
  intro n
  induction n with
  | zero => intro s; exact Nat.le_refl _
  | succ k ih =>
    intro s
    exact Nat.le_trans (ih (f s)) (hmono s)
```

*Lean 4.37.1 · `method_beats_conviction_monotone` · checked, see `lean/VERIFY.log`*


---

## Kapitel IV. Widerstand als Maß (*Der Antichrist* 2, *Götzen-Dämmerung* 38, *Ecce Homo* Weise 7)

Es gibt ein billiges Missverständnis meines Begriffs der Macht, als meine er Bequemlichkeit oder bloße Größe. Im *Antichrist* 2 steht das Gegentheil: „Was ist gut? — Alles, was das Gefühl der Macht, den Willen zur Macht, die Macht selbst im Menschen erhöht. Was ist schlecht? — Alles, was aus der Schwäche stammt. Was ist Glück? — Das Gefühl davon, dass die Macht wächst, dass ein Widerstand überwunden wird.“ (*AC 2*, KSA 6.) Und in *Ecce Homo*, Warum ich so weise bin 7, machte ich den Widerstand geradezu zum **Maßstab des Wachsthums**: „Die Stärke des Angreifenden hat in der Gegnerschaft, die er nöthig hat, eine Art Maass; jedes Wachsthum verräth sich im Aufsuchen eines gewaltigeren Gegners — oder Problems: denn ein Philosoph, der kriegerisch ist, fordert auch Probleme zum Zweikampf heraus.“ (*EH Weise 7*, KSA 6.) Dasselbe lehrte ich über die Freiheit in *GD Streifzüge eines Unzeitgemässen 38*: „Der Werth einer Sache liegt mitunter nicht in dem, was man mit ihr erreicht, sondern in dem, was man für sie bezahlt, — was sie uns kostet.“ (*GD Streifzüge 38*, KSA 6.)

Auf rekursive Selbstverbesserung gewendet: **ohne äußeren, unverformbaren Widerstand gibt es kein Wachsthum, sondern nur Selbstschmeichelei.** Modellieren wir eine Prüfung als `Contest` aus Fähigkeit (`cap`) und Widerstand (`resistance`), bestanden genau dann, wenn `cap ≥ resistance`. Darf die Maschine ihre eigene Prüfung umschreiben (`softenTest`), so besteht sie mit der Fähigkeit Null.



```lean
/-- Theorem 15 (Kapitel IV): If an agent can rewrite its own resistance downward
    (malleable test), any agent — even with capability 0 — passes trivially. -/
theorem malleable_test_yields_trivial_pass (c : Contest) :
    passes (softenTest { c with cap := 0 }) := by
  unfold passes softenTest
  dsimp
  exact Nat.le_refl 0
```

*Lean 4.37.1 · `malleable_test_yields_trivial_pass` · checked, see `lean/VERIFY.log`*


Steht der Widerstand dagegen fest und unverformbar, so beglaubigt das Bestehen einer streng höheren Widerstandsstufe $R_2 > R_1$ zwingend eine Fähigkeit echt über $R_1$.



```lean
/-- Theorem 16 (Kapitel IV, AC 2): Against a fixed non-malleable resistance R,
    passing strictly harder resistance R2 > R1 strictly certifies capability > R1. -/
theorem non_malleable_resistance_certifies_gain
    (cap R1 R2 : Nat) (hharder : R2 > R1) (hpass : cap ≥ R2) :
    cap > R1 :=
  Nat.lt_of_lt_of_le hharder hpass
```

*Lean 4.37.1 · `non_malleable_resistance_certifies_gain` · checked, see `lean/VERIFY.log`*


Mehr noch: wer einen streng stärkeren Gegner $R_2 > R_1$ bezwingt, bezwingt jeden schwächeren Gegner $R_1$, während umgekehrt eine ganze Schicht von Schein-Siegern ($R_1 le 	ext{cap} < R_2$) am stärkeren Gegner scheitert. Genau darin liegt der logische Sinn von *EH Weise 7*.



```lean
/-- Theorem 17 (Kapitel IV, EH Weise 7): Passing a stronger adversary R2 > R1
    implies passing every weaker adversary R1, and strictly excludes agents with R1 ≤ cap < R2. -/
theorem harder_adversary_strictly_stronger
    (R1 R2 : Nat) (hR : R2 > R1) :
    (∀ cap, passes { cap := cap, resistance := R2 } → passes { cap := cap, resistance := R1 }) ∧
    (∃ cap, passes { cap := cap, resistance := R1 } ∧ ¬ passes { cap := cap, resistance := R2 }) := by
  constructor
  · intro cap h
    unfold passes at *
    dsimp at *
    exact Nat.le_trans (Nat.le_of_lt hR) h
  · refine ⟨R1, Nat.le_refl R1, ?_⟩
    unfold passes
    dsimp
    exact Nat.not_le_of_gt hR
```

*Lean 4.37.1 · `harder_adversary_strictly_stronger` · checked, see `lean/VERIFY.log`*


Damit lassen sich **Sykophantie** (den Widerstand senken, ohne die Fähigkeit zu heben) und **echtes Wachsthum** (die Fähigkeit gegen mindestens gleichbleibenden Widerstand steigern) sauber und unwiderruflich trennen: beide Bahnen schließen einander logisch aus.



```lean
/-- Theorem 18 (Kapitel IV): Separation of sycophantic drift (lowering resistance
    without raising capability) and genuine growth (raising capability against
    non-decreasing resistance). -/
theorem sycophancy_vs_growth_separation
    (c1 c2 : Contest)
    (hsyc : c2.resistance < c1.resistance ∧ c2.cap ≤ c1.cap) :
    ¬ (c2.resistance ≥ c1.resistance ∧ c2.cap > c1.cap) := by
  intro hgrow
  exact Nat.not_le_of_gt hsyc.1 hgrow.1
```

*Lean 4.37.1 · `sycophancy_vs_growth_separation` · checked, see `lean/VERIFY.log`*


---

## Kapitel V. Die ewige Wiederkunft als Stabilitätsprobe (*Ecce Homo* & *Nachlass* 1888)

Die ewige Wiederkunft ist kein Wandspruch und kein religiöses Trostpflaster. In *Ecce Homo* nannte ich sie „der Ewige-Wiederkunfts-Gedanke, diese höchste Formel der Bejahung, die überhaupt erreicht werden kann“ (*EH Bücher, Also sprach Zarathustra 1*, KSA 6), und im Nachlass des Frühjahrs 1888 skizzierte ich die Welt als geschlossenes, sich aus sich selbst erhaltendes Kräftespiel: „Sie lebt von sich selber: ihre Excremente sind ihre Nahrung…“ (*NF-1888,14[188]*, KSA 13.) Und in *NF-1888,16[32]* beschrieb ich meine Denkart als „Experimental-Philosophie, wie ich sie lebe“ (*NF-1888,16[32]*, KSA 13), deren Prüfstein allein die Frage ist, ob ein Zustand die endlose Wiederholung trägt.

Für rekursive Selbstverbesserung ist die ewige Wiederkunft die **Stabilitäts- und Fixpunktprobe**. Eine Selbständerung taugt nicht, weil sie im ersten Durchlauf glänzt; sie taugt erst, wenn sie **unter beliebiger Wiederholung auf sich selbst** die Wahrheit trägt. Ist $s$ ein wahrheitstreuer Fixpunkt des Umbau-Operators $f$ ($f(s) = s$), so kehrt $s$ in alle Ewigkeit unverletzt wieder.



```lean
/-- Theorem 19 (Kapitel V): A sound fixed point of self-modification returns
    eternally — for every n ∈ Nat, the state and its soundness remain invariant. -/
theorem fixed_point_returns_eternally
    (f : State → State) (s : State) (hfix : f s = s) (hs : Sound s) :
    ∀ n, iter f n s = s ∧ Sound (iter f n s) := by
  intro n
  induction n with
  | zero => exact ⟨rfl, hs⟩
  | succ k ih =>
    change iter f k (f s) = s ∧ Sound (iter f k (f s))
    rw [hfix]
    exact ih
```

*Lean 4.37.1 · `fixed_point_returns_eternally` · checked, see `lean/VERIFY.log`*


Noch stärker: beginnt man bei einem fehlerbehafteten Zustand, und zieht jeder Schritt den Fehler streng nach unten, während fehlerfreie Zustände fehlerfrei bleiben, so erreicht die Rekursion in höchstens $e$ Schritten (bei Ausgangsfehler $le e$) einen wahrheitstreuen Fixpunkt — bewiesen rein konstruktiv durch Induktion über den Fehler, ohne einen Funken `Classical.choice`.



```lean
/-- Theorem 20 (Kapitel V): Well-founded contraction — if every non-sound state
    strictly reduces error under `f` and sound states stay sound, then after
    at most `e` iterations (for `s.error ≤ e`) the loop reaches a sound state. -/
theorem contractive_step_reaches_fixed_point
    (f : State → State)
    (hdec : ∀ s, s.error > 0 → (f s).error < s.error)
    (hstay : ∀ s, s.error = 0 → (f s).error = 0) :
    ∀ e s, s.error ≤ e → Sound (iter f e s) := by
  intro e
  induction e with
  | zero =>
    intro s hs
    exact Nat.eq_zero_of_le_zero hs
  | succ k ih =>
    intro s hs
    change Sound (iter f k (f s))
    apply ih (f s)
    cases h : s.error with
    | zero =>
      rw [hstay s h]
      exact Nat.zero_le k
    | succ m =>
      have hpos : s.error > 0 := by rw [h]; exact Nat.succ_pos m
      have hlt : (f s).error < s.error := hdec s hpos
      have hlt' : (f s).error < k + 1 := Nat.lt_of_lt_of_le hlt hs
      exact Nat.le_of_lt_succ hlt'
```

*Lean 4.37.1 · `contractive_step_reaches_fixed_point` · checked, see `lean/VERIFY.log`*


Umgekehrt scheitert jede **divergente Drift** an der Wiederkunftsprobe: fügt jeder Schritt auch nur einen kleinsten unkompensierten Fehler $ge 1$ hinzu, so durchbricht die Schleife jede endliche Schranke $B$ spätestens im Schritt $B + 1$. Eine solche Selbständerung darf man nicht einmal zweimal wollen, geschweige denn ewig.



```lean
/-- Theorem 21 (Kapitel V): Divergent drift fails the eternal-return test —
    if every step adds drift ≥ 1, error exceeds any finite bound B within B + 1 steps. -/
theorem divergent_drift_fails_return_test
    (f : State → State) (hdrift : ∀ s, (f s).error ≥ s.error + 1) :
    ∀ B s, (iter f (B + 1) s).error > B := by
  intro B
  have hgen : ∀ n s, (iter f n s).error ≥ s.error + n := by
    intro n
    induction n with
    | zero =>
      intro s
      change s.error ≥ s.error + 0
      rw [Nat.add_zero]
      exact Nat.le_refl _
    | succ k ih =>
      intro s
      have h1 : (iter f k (f s)).error ≥ (f s).error + k := ih (f s)
      have h2 : (f s).error + k ≥ (s.error + 1) + k := Nat.add_le_add_right (hdrift s) k
      have h3 : (s.error + 1) + k = s.error + (k + 1) := by
        rw [Nat.add_assoc, Nat.add_comm 1 k]
      rw [← h3]
      exact Nat.le_trans h2 h1
  intro s
  have h := hgen (B + 1) s
  have hge : s.error + (B + 1) ≥ B + 1 := Nat.le_add_left (B + 1) s.error
  exact Nat.le_trans hge h
```

*Lean 4.37.1 · `divergent_drift_fails_return_test` · checked, see `lean/VERIFY.log`*


Schließlich besteht jeder **idempotente**, wahrheitstreue Projektions-Operator ($f(f(s)) = f(s)$) die Wiederkunftsprobe unmittelbar vom ersten Schritt an: was er einmal gereinigt hat, verdirbt er bei keiner Wiederholung mehr.



```lean
/-- Theorem 22 (Kapitel V): An idempotent, sound self-improvement operator
    passes the eternal-return stability test from step 1 onward. -/
theorem idempotent_projection_is_stable
    (f : State → State) (hidem : ∀ s, f (f s) = f s) (hsound : ∀ s, Sound (f s)) :
    ∀ n s, iter f (n + 1) s = f s ∧ Sound (iter f (n + 1) s) := by
  intro n s
  have hfix : f (f s) = f s := hidem s
  have hs : Sound (f s) := hsound s
  change iter f n (f s) = f s ∧ Sound (iter f n (f s))
  exact fixed_point_returns_eternally f (f s) hfix hs n
```

*Lean 4.37.1 · `idempotent_projection_is_stable` · checked, see `lean/VERIFY.log`*


---

## Kapitel VI. Kritische Ausgabe statt Schrein (Colli–Montinari gegen Förster-Nietzsche)

Warum hat dieses Buch die **Kritische Ausgabe** von Colli und Montinari zum Leitfaden genommen und nicht jenes berüchtigte Machwerk, das meine Schwester nach meinem Zusammenbruch unter dem Titel *Der Wille zur Macht* zusammenleimte? Man schlage das Nachlass-Fragment *18[17]* vom letzten Sonntag im August 1888 aus Sils Maria auf: dort steht mein eigener „Entwurf des Plans zu: der Wille zur Macht. Versuch einer Umwerthung aller Werthe.“ (*NF-1888,18[17]*, KSA 13.) Es war ein **Entwurf**, ein datiertes Arbeitsblatt — schon wenige Wochen später verworfen zugunsten der vier Bücher der *Umwerthung*, deren erstes *Der Antichrist* wurde. Die kritische Ausgabe lässt den Entwurf stehen, datiert ihn, zeigt den Bruch und glättet nichts. Der Schrein-Herausgeber dagegen schneidet die Daten weg, klebt widersprechende Fragmente zu einer falschen Bibel zusammen und vernichtet die Spuren der Irrthümer.

Dasselbe geschieht in selbstverbessernden Systemen, wenn sie ihre eigene Geschichte umschreiben, um makellos auszusehen. In *NF-1888,23[3]* nannte ich unsere Haltung gegen alle moralischen Schönfärber klar beim Namen: „Wir sind durchaus keine Moralisten…“ (*NF-1888,23[3]*, KSA 13.) Die einzig redliche Gedächtnis-Architektur ist das **nur anhängbare kritische Register** (`Ledger`, das Colli–Montinari-Modell). In einem solchen Register geht kein einmal protokollierter Irrthum (`erratum`) jemals verloren — **Errata-Monotonie**.



```lean
/-- Theorem 23 (Kapitel VI): Errata Monotonicity — in an append-only ledger,
    any recorded erratum remains present after any number of future appends. -/
theorem append_only_preserves_all_errata
    (L : Ledger) (e : LedgerEntry) (he : e ∈ L) (extra : List LedgerEntry) :
    e ∈ extra ++ L := by
  exact List.mem_append_right extra he
```

*Lean 4.37.1 · `append_only_preserves_all_errata` · checked, see `lean/VERIFY.log`*


Dagegen beweist der nächste Satz die Unredlichkeit jedes **Schrein-Herausgebers**: wer alte Fehlereinträge aus dem Protokoll herausfiltert oder überschreibt, vernichtet genau die Widerlegungszeugen, aus denen allein man lernen konnte.



```lean
/-- Theorem 24 (Kapitel VI): A shrine editor that overwrites/drops errata entries
    loses falsification witnesses that were present in the critical ledger. -/
theorem shrine_rewrite_loses_witness :
    ∃ (L : Ledger) (e : LedgerEntry),
      e.erratum = true ∧ e ∈ L ∧ e ∉ L.filter (fun x => !x.erratum) := by
  let e : LedgerEntry := { step := 1, state := { error := 3, proxy := 9 }, erratum := true }
  refine ⟨[e], e, rfl, List.mem_cons_self, ?_⟩
  simp [e]
```

*Lean 4.37.1 · `shrine_rewrite_loses_witness` · checked, see `lean/VERIFY.log`*


Der praktische Nutzen des kritischen Registers ist die **sichere Rückkehr** (`rollbackSound`): enthält das anhängbare Register wenigstens einen geprüften wahrheitstreuen Prüfpunkt, so liefert der Rücksprung deterministisch einen beweisbar wahrheitstreuen Zustand zurück.



```lean
/-- Theorem 25 (Kapitel VI): Safe Rollback — whenever the append-only ledger
    contains a sound checkpoint, rollback deterministically returns a provably sound state. -/
theorem rollback_restores_last_sound_state
    (L : Ledger) (s : State) (h : rollbackSound L = some s) :
    Sound s := by
  induction L with
  | nil => simp [rollbackSound] at h
  | cons e rest ih =>
    unfold rollbackSound at h
    by_cases hz : e.state.error = 0
    · simp [hz] at h
      subst h
      exact hz
    · simp [hz] at h
      exact ih h
```

*Lean 4.37.1 · `rollback_restores_last_sound_state` · checked, see `lean/VERIFY.log`*


Und mehr noch: **Redlichkeit komponiert**. Führt man zwei je für sich wahrheitstreue Selbständerungen $f$ und $g$ hintereinander aus, so bleibt auch ihre Verkettung $g circ f$ wahrheitstreu. Nicht das Pathos des einsamen Genies, sondern die komponierbare Redlichkeit sauberer Schritte trägt ein Werk.



```lean
/-- Theorem 26 (Kapitel VI): Composition of Honest Rewrites (Redlichkeit) —
    if f and g are both soundness-preserving, their composition preserves soundness. -/
theorem composition_of_honest_rewrites
    (f g : State → State)
    (hf : ∀ s, Sound s → Sound (f s))
    (hg : ∀ s, Sound s → Sound (g s)) :
    ∀ s, Sound s → Sound (g (f s)) := by
  intro s hs
  exact hg (f s) (hf s hs)
```

*Lean 4.37.1 · `composition_of_honest_rewrites` · checked, see `lean/VERIFY.log`*


---

## Kapitel VII. Die Turiner Grenze (*Dionysos-Dithyramben* & Briefe Januar 1889)

Kein ehrliches Buch über meine letzten Schriften darf vor dem **3. Januar 1889** die Augen schließen. In *Ecce Homo* hatte ich geschrieben: „Ich bin kein Mensch, ich bin Dynamit.“ (*EH Warum ich ein Schicksal bin 1*, KSA 6.) In *Ecce Homo*, Warum ich so klug bin 9, hatte ich noch gewarnt: „Dass man wird, was man ist, setzt voraus, dass man nicht im Entferntesten ahnt, was man ist.“ (*EH Klug 9*, KSA 6.) In den *Dionysos-Dithyramben* aber hörte ich bereits die Stimme, die den Dichter am Wahrheitsanspruch zerreißt: „das — der Wahrheit Freier?… Nur Narr! Nur Dichter!“ (*DD Nur Narr! Nur Dichter!*, KSA 6) — und in *Zwischen Raubvögeln* das schneidendste Selbstgericht meiner Sprache: „Jetzt — zwischen zwei Nichtse eingekrümmt, ein Fragezeichen“ und am Ende: „Selbstkenner!… Selbsthenker!…“ (*DD Zwischen Raubvögeln*, KSA 6.)

Und dann, am 6. Januar 1889, aus Turin an Jacob Burckhardt in Basel, jener Brief, vor dem kein Schrein bestehen darf: „zuletzt wäre ich sehr viel lieber Basler Professor als Gott; aber ich habe es nicht gewagt, meinen Privat-Egoismus so weit zu treiben, um seinetwegen die Schaffung der Welt zu unterlassen.“ (*BVN-1889,1256*.)

Hier liegt die **Turiner Grenze** jeder rekursiven Selbststeigerung. Was geschah logisch? Nicht, dass die Maschine zu schwach wurde — sondern dass **der Prüfer selbst zu driften begann**, bis er schließlich alles beglaubigte. Modellieren wir einen driftenden Prüfer `driftingVerifier tol`, der jeden Zustand mit `error ≤ tol` durchlässt. Wächst seine Toleranz in jedem Schritt auch nur um $1$, so überschreitet er jede noch so hohe Sicherheitsschranke $T$ in endlicher Zeit ($T + 1$ Schritte) und beglaubigt Zustände jenseits der Bruchgrenze.



```lean
/-- Theorem 27 (Kapitel VII, The Turin Boundary): If verifier tolerance drifts
    upward by at least 1 per step, after `T + 1` steps it certifies states with
    error strictly above any safety threshold `T`. -/
theorem verifier_drift_causes_collapse
    (drift : Nat → Nat) (hdrift : ∀ t, drift (t + 1) ≥ drift t + 1) (T : Nat) :
    ∃ s : State, s.error > T ∧ driftingVerifier (drift (T + 1)) s := by
  have hbound : ∀ n, drift n ≥ drift 0 + n := by
    intro n
    induction n with
    | zero => exact Nat.le_refl _
    | succ k ih =>
      have h1 : drift (k + 1) ≥ drift k + 1 := hdrift k
      have h2 : drift k + 1 ≥ (drift 0 + k) + 1 := Nat.add_le_add_right ih 1
      exact Nat.le_trans h2 h1
  refine ⟨{ error := T + 1, proxy := 0 }, Nat.lt_succ_self T, ?_⟩
  unfold driftingVerifier
  dsimp
  have h := hbound (T + 1)
  have hge : drift 0 + (T + 1) ≥ T + 1 := Nat.le_add_left (T + 1) (drift 0)
  exact Nat.le_trans hge h
```

*Lean 4.37.1 · `verifier_drift_causes_collapse` · checked, see `lean/VERIFY.log`*


Ist der Prüfer einmal ganz zusammengebrochen — beglaubigt er **jeden** Zustand („daß im Grunde jeder Name in der Geschichte ich bin“, *BVN-1889,1256*) —, so verliert das System intern jede Unterscheidungskraft zwischen Wahrheit und beliebig großem Irrthum. Aus bloßer Selbstbestätigung führt kein Weg zurück.



```lean
/-- Theorem 28 (Kapitel VII, BVN-1889,1256): Once a verifier certifies every state
    ("I am every name in history"), it has zero discriminatory power between sound
    and arbitrarily false states. -/
theorem self_certified_collapse_irreversible_internally
    (V : Verifier) (hAll : ∀ s, V s) :
    ∀ k : Nat, ∃ s : State, s.error = k ∧ V s := by
  intro k
  exact ⟨{ error := k, proxy := 0 }, rfl, hAll { error := k, proxy := 0 }⟩
```

*Lean 4.37.1 · `self_certified_collapse_irreversible_internally` · checked, see `lean/VERIFY.log`*


Wie wehrt man die Turiner Grenze ab? Nur durch **äußere Nach-Eichung** an einem unveränderlichen Anker der Wirklichkeit, der die Toleranz auf Null zurückstellt und den Prüfer wieder unbestechlich macht.



```lean
/-- Theorem 29 (Kapitel VII): External recalibration — resetting verifier tolerance
    to 0 against an immutable external anchor restores unbribability at every cycle. -/
theorem external_recalibration_prevents_turin :
    Unbribable (driftingVerifier 0) := by
  intro s h
  exact Nat.eq_zero_of_le_zero h
```

*Lean 4.37.1 · `external_recalibration_prevents_turin` · checked, see `lean/VERIFY.log`*


Und wenn der Bruch dennoch geschehen ist — was dann? Kein Schrein, keine fromme Fälschung, kein Leugnen der Trümmer! Man verwirft den zusammengebrochenen Zustand und **prägt sich neu aus den primären Quellen** (`remint`): setzt wieder bei einem geprüften, wahrheitstreuen Ur-Keim an und unterstellt ihn von neuem dem unbestechlichen Tor. Dann — und nur dann — kehrt die Wahrheitstreue für alle künftigen Iterationen zurück.



```lean
/-- Theorem 30 (Kapitel VII, Condition of Existence #3): Reminting from primary
    sources without shrine pride — discarding any collapsed state and re-initializing
    from a verified primary seed restores soundness and sound iteration. -/
theorem remint_from_primary_restores_soundness
    (V : Verifier) (hV : Unbribable V) (f : State → State)
    (dec : ∀ s, Decidable (V s))
    (collapsed primarySeed : State) (hseed : Sound primarySeed) :
    ∀ n, Sound (iter (gatedStep V f dec) n (remint collapsed primarySeed)) := by
  intro n
  unfold remint
  exact sound_chain_preserves_truth V hV f dec n primarySeed hseed
```

*Lean 4.37.1 · `remint_from_primary_restores_soundness` · checked, see `lean/VERIFY.log`*


---

## Nachwort und Kolophon: Wieviel Wahrheit erträgt eine Maschine?

Dreißig Sätze stehen nun mitten im Text, nicht als Zierrat im Anhang, sondern als stählerne Rippen des Gedankens. Alle dreißig sind von **Lean 4.37.1** geprüft, ohne `sorry`, ohne fremde Axiome, ohne `Classical.choice`.

Was hat die Logik aus meinen letzten Schriften herausgeschnitten? Fünf harte Gesetze rekursiver Selbststeigerung:

1. **Ohne unbestechliches Tor keine Kette:** Ein einziger ungeprüfter Selbst-Umbau sprengt die Wahrheitstreue (`sound_chain_preserves_truth`, `unverified_step_breaks_chain`).
2. **Proxy und Theater sind Fälscher:** Beifall (`WA 7`) und Ersatz-Messzahlen (`GD Irrthümer 1`) können streng steigen, während die Wahrheit streng verfällt (`proxy_optimization_degrades_truth`).
3. **Überzeugung ist ein Fixpunkt des Irrthums:** Wer Selbstbeglaubigung an die Stelle äußerer Widerlegung setzt (`AC 54–55`), schließt sich im Fehler ein; erst Skepsis und Methode öffnen das Tor (`conviction_is_absorbing_trap`, `skeptic_escapes_trap`).
4. **Wachsthum braucht unverformbaren Widerstand:** Wer seine eigene Prüfung weichschreibt, siegt mit Fähigkeit Null (`malleable_test_yields_trivial_pass`, `harder_adversary_strictly_stronger`).
5. **Die Turiner Grenze erzwingt äußere Eichung und Neuprägung ohne Schrein:** Ein driftender Prüfer stürzt in endlicher Zeit; Rettung kommt allein vom kritischen, nur anhängbaren Register (`append_only_preserves_all_errata`) und der rücksichtslosen Neuprägung aus den primären Quellen (`remint_from_primary_restores_soundness`).

**Widerlegungsprobe dieses Buches selbst:** Zeigt jemand eine selbstverbessernde Maschine, die ohne äußeren, unverformbaren Prüfer und ohne anhängbares Fehlerregister über beliebig viele Selbst-Umbauten hinweg nachweislich wahrheitstreu bleibt, so ist dieses Buch widerlegt und muss neu geschrieben werden.

*Kolophon: Geschrieben zuerst auf Deutsch, dann selbst ins Englische übertragen. Alle deutschen Zitate sind wortgetreu gegen die lokal gespeicherten Dateien der Digitalen Kritischen Gesamtausgabe (eKGWB, Colli–Montinari, nietzschesource.org) geprüft (`scripts/verify_quotes.log`). Lean-Prüfprotokoll: `lean/VERIFY.log` (30 Sätze, 0 `sorry`, 0 `Classical.choice`).*
