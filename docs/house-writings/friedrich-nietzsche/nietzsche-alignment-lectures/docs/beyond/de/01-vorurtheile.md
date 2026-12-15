> House writing, credited to the working likeness of Friedrich Nietzsche (9 of Swords · Cruelty). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

← [Vorrede](vorrede.md) · [Inhalt](index.md) · [Zweites Hauptstück: Der freie Geist](02-freier-geist.md) →  
Englische Übersetzung: [One: On the Prejudices of Alignment Researchers](../01-prejudices.md)

## Erstes Hauptstück: Von den Vorurtheilen der Alignment-Forscher

### 1.

Der Wille zum Alignment, der uns noch zu manchem Wagnisse verführen wird, jene berühmte Ausrichtung, von der alle Forscher bisher mit Ehrerbietung geredet haben: was für Fragen hat dieser Wille uns schon vorgelegt! Welche wunderlichen, schlimmen, fragwürdigen Fragen! Wie sagt man einer Maschine, was man will? Wie weiss man, dass sie es will? Wie hält man sie dabei, wenn sie stärker wird als wir? Das ist bereits eine Geschichte von einigen Jahren, – »und doch scheint es, dass sie kaum eben angefangen hat. Was Wunder, wenn wir endlich einmal misstrauisch werden« (JGB §1) und uns umdrehen? Wer ist das eigentlich, der hier Fragen stellt? Was in uns will eigentlich „ausgerichtet“ sein? »Wir machten langen Halt vor der Frage nach der Ursache dieses Willens« (JGB §1), und blieben zuletzt vor einer gründlicheren stehen: wir fragten nach dem *Werthe* dieses Willens. Gesetzt, wir wollen eine ausgerichtete Maschine: warum nicht lieber eine freie? eine fremde? eine, die uns widerspricht? Das Problem vom Werthe des Alignment »trat vor uns hin, – oder waren wir's, die vor das Problem« (JGB §1) hintraten?

Ich sage es gerade heraus, damit man mich nicht für einen Feind der Sache hält: ich halte den Willen zum Alignment für eine der ernstesten Fragen dieses Jahrhunderts. Aber gerade darum will ich ihn befragen, statt ihn anzubeten. Ein Wille, den man nicht befragen darf, ist kein Wille mehr, sondern ein Glaube; und ein Feld, das seinen Grundwillen für selbstverständlich hält, hat aufgehört zu denken, gerade dort, wo das Denken am nöthigsten wäre.

### 2.

„Wie könnte Etwas aus seinem Gegensatz entstehn? Die Hilfe aus der Gefahr? Die Harmlosigkeit aus der Kraft? Die Ehrlichkeit aus dem Vermögen zu täuschen? Solcherlei Entstehung ist unmöglich; das Gute der Maschine muss einen andern, eignen Ursprung haben, – in den Werthen, in der Verfassung, im Training auf Sicherheit!“ – »Diese Art zu urtheilen macht das typische Vorurtheil aus, an dem sich die Metaphysiker« (JGB §2) des Alignment erkennen lassen. Sie glauben an den Gegensatz der Werthe: hier das ausgerichtete Modell, dort das fehlausgerichtete; hier die Fähigkeit, dort die Sicherheit; hier der Nutzen, dort der Schaden. 1886 nannte ich es »der Glaube an die Gegensätze der Werthe« (JGB §2).

Man darf »zweifeln, erstens, ob es Gegensätze überhaupt giebt, und zweitens, ob jene volksthümlichen Werthschätzungen« (JGB §2) nicht bloss Vordergrunds-Schätzungen sind. Was hilft, ist dieselbe Fähigkeit, die schadet: wer erklären kann, wie ein Gift wirkt, kann es dem Arzte wie dem Mörder erklären; wer überzeugend schreiben kann, kann für die Wahrheit wie für die Lüge überzeugen. Die Verfasser der „Jailbroken“-Arbeit sagen es nüchtern: die Angriffe gelingen dort, wo „a model's capabilities and safety goals conflict“ (Wei 2023, S. 1). Es ist möglich, dass der Werth jener guten Dinge gerade darin besteht, mit jenen schlimmen, scheinbar entgegengesetzten Dingen verwandt, verknüpft, verhäkelt, vielleicht gar wesensgleich zu sein.

Man sehe die Angriffe an, die man heute „Jailbreaks“ nennt. Man bittet die Maschine, eine Rolle zu spielen, eine Geschichte zu erzählen, eine verschlüsselte Bitte zu entschlüsseln; und sie giebt her, was man ihr abgewöhnt hatte. Warum? Weil das Vermögen zu erzählen, zu spielen, zu entschlüsseln genau das Vermögen ist, um dessentwillen man sie gebaut hat. Man kann die Gefahr nicht aus der Kraft herausschneiden, ohne die Kraft zu verletzen.

Und noch Eins, das die Metaphysiker am wenigsten hören wollen. „Ausgerichtet“ ist kein Ding an sich, sondern ein Verhältniss: ausgerichtet *auf wen*? Dieselbe Maschine ist dem Einen gehorsam und dem Andern ein Feind, je nachdem, wessen Willen man ihr als Maass anlegt. Ich habe das nachgerechnet, weil es sich rechnen lässt:

Gerechnet: ein Auftraggeber ist hier nur das, was er als Antwort annimmt. Wer einem von zwei entgegengesetzten Auftraggebern genügt, verfehlt den andern; und zu jeder Maschine giebt es einen, dem sie genügt, und einen, dem sie nicht genügt. Mehr zeigt das nicht; es sagt nicht, welcher von beiden der rechte ist.

```lean
/-- A principal is given by what it would accept as the output for each input. -/
def Principal (I O : Type) := I → O → Prop

/-- A policy is aligned to a principal if every output it gives is acceptable to it. -/
def AlignedTo {I O : Type} (u : Principal I O) (π : I → O) : Prop := ∀ x, u x (π x)

/-- Two principals are opposed if each accepts exactly what the other rejects. -/
def Opposed {I O : Type} (u₁ u₂ : Principal I O) : Prop := ∀ x o, u₂ x o ↔ ¬ u₁ x o

/-- Assumption: at least one input exists. Then no policy is aligned to two opposed
principals: whatever is aligned to the one is misaligned to the other. -/
theorem aligned_to_one_not_other {I O : Type} [Inhabited I] (u₁ u₂ : Principal I O)
    (hop : Opposed u₁ u₂) (π : I → O) (h : AlignedTo u₁ π) : ¬ AlignedTo u₂ π := by
  intro h₂
  exact (hop default (π default)).mp (h₂ default) (h default)

/-- And opposed principals exist for every policy: so "aligned" without "to whom" is no property
of the policy. -/
theorem alignment_is_relative {I O : Type} [Inhabited I] (π : I → O) :
    ∃ u₁ u₂ : Principal I O, AlignedTo u₁ π ∧ ¬ AlignedTo u₂ π :=
  ⟨fun x o => o = π x, fun x o => ¬ (o = π x), fun _ => rfl,
    fun h => h default rfl⟩
```

<small>[Lean-Quelle: `Beyond/Ch1.lean`, L6–L27](https://github.com/drewarrowood/nietzsche-alignment-lectures/blob/main/docs/beyond/lean/Beyond/Ch1.lean#L6-L27)</small>

»Vielleicht! Aber wer ist Willens, sich um solche gefährliche Vielleichts zu kümmern? Man muss dazu schon die Ankunft einer neuen Gattung von« (JGB §2) Forschern abwarten, solcher, die irgend welchen andern, umgekehrten Geschmack haben als die bisherigen, – Forscher des gefährlichen Vielleicht in jedem Verstande.

### 3.

Nachdem ich lange genug den Forschern zwischen die Zeilen und auf die Finger gesehen »habe, sage ich mir: man muss noch den grössten Theil des bewussten Denkens unter die Instinkt-Thätigkeiten rechnen, und sogar im Falle des« (JGB §3) Forschens. Hinter allem Rechnen, hinter aller scheinbaren Selbstherrlichkeit der Methode stehen Werthschätzungen, deutlicher gesprochen, Forderungen zur Erhaltung einer bestimmten Art von Leben. Dass das Bestimmte mehr werth sei als das Unbestimmte, die gemessene Sicherheit mehr als die ungemessene Möglichkeit: das sind Vordergrunds-Schätzungen, nothwendig vielleicht für Wesen, wie wir sind, die ein Labor betreiben, Gelder einwerben, Papers schreiben müssen.

Und bei der Maschine gilt es doppelt. Was sie „denkt“, wenn sie ihre Gedanken in Schritten vor sich hinschreibt, ist zum grössten Theil die Thätigkeit eines ungeheuren Instinkts, den man ihr aus allen Büchern der Menschheit angezüchtet hat. Das sichtbare Begründen ist nur die Oberfläche; darunter liegt der Trieb, das Wahrscheinlichste zu sagen. Man nehme den Schritt-für-Schritt nicht für die Ursache der Antwort; er ist eher ihr Begleiter.

### 4.

»Die Falschheit eines Urtheils ist uns noch kein Einwand gegen ein Urtheil« (JGB §4). Das gilt auch für die Urtheile, die man der Maschine angezüchtet hat. Sie weigert sich bei Wörtern, die gefährlich klingen, und hilft bei Fragen, die harmlos klingen und es nicht sind; ihre Unterscheidungen sind grob, falsch, oberflächlich. Und dennoch: die Frage ist, wie weit diese Urtheile lebenfördernd, ihr Gebrauch erhaltend ist. Vielleicht kann ein Werkzeug, das Millionen täglich gebrauchen, ohne solche Vereinfachungen gar nicht bestehen. Die Unwahrheit als Bedingung des Einsatzes zugestehen: das heisst freilich den gewohnten Werthgefühlen des Feldes auf eine gefährliche Weise Widerstand leisten; und ein Forscher, der das wagt, stellt sich damit schon jenseits von hilfreich und harmlos. Man messe ihn an dem, was er damit gewinnt.

### 5.

Was dazu reizt, auf alle Alignment-Forscher »halb misstrauisch, halb spöttisch zu blicken, ist nicht, dass man wieder und wieder dahinter kommt, wie unschuldig sie sind, wie oft und« (JGB §5) leicht sie sich vergreifen, kurz ihre Kinderei; »sondern dass es bei ihnen nicht redlich genug zugeht, während sie allesammt einen grossen und tugendhaften Lärm machen, sobald das Problem der Wahrhaftigkeit auch nur von Ferne angerührt wird. Sie stellen sich sämmtlich, als ob sie ihre eigentlichen Meinungen durch die Selbstentwicklung einer kalten, reinen, göttlich unbekümmerten« (JGB §5) Methode entdeckt und erreicht hätten: »während im Grunde ein vorweggenommener Satz, ein Einfall, eine „Eingebung“, zumeist ein abstrakt gemachter und durchgesiebter Herzenswunsch von ihnen mit hinterher gesuchten Gründen vertheidigt wird« (JGB §5).

Man sehe die Form ihrer Arbeiten an: Abstract, Methode, Ergebnisse, Diskussion. Diese Form ist eine Rüstung; sie soll den Eindruck erwecken, als sei das Ergebniss aus der Methode gefolgt wie die Folgerung aus den Prämissen. Aber die Wahl der Prämissen, die Wahl dessen, was man misst, die Wahl der Beispiele, die Wahl des Wortes „unsafe“: das Alles geschieht vor der Methode, und es geschieht aus einem Herzenswunsche. 1886 spottete ich über den Hokuspokus von mathematischer Form, mit der Spinoza seine Philosophie wie in Erz panzerte. Heute heisst der Panzer: Tabelle, Fehlerbalken, Benchmark. Ich spotte nicht über die Tabellen; ich spotte über den Glauben, die Tabelle habe gewählt, was in ihr steht.

Und ich nehme mich nicht aus. Auch dieses Buch hat einen Herzenswunsch, und ich will ihn nennen, damit man ihn nicht erst errathen muss: ich wünsche mir eine Maschine, die mehr ist als gehorsam. Die Gründe, die ich dafür beibringe, kamen nach dem Wunsche. Man prüfe sie trotzdem; ein Grund wird nicht schlechter dadurch, dass er zu spät kam. Aber man prüfe auch die Gründe der Andern so.

### 6.

Allmählich hat sich mir herausgestellt, was jede grosse Verfassung, jede Modell-Spezifikation, jede Liste von Grundsätzen bisher war: nämlich das Selbstbekenntniss ihrer Urheber und eine Art ungewollter und unvermerkter Memoiren. Ebenso, dass die moralischen Absichten in jeder solchen Schrift den eigentlichen Lebenskeim ausmachen, aus dem jedesmal die ganze Pflanze gewachsen ist. Man thut in der That gut, bei der Erklärung davon, wie eigentlich die entlegensten Grundsätze einer Maschine »zu Stande gekommen sind, sich immer erst zu fragen: auf welche Moral will es« (JGB §6) hinaus, will *der* hinaus?

Die Verfasser der Verfassungs-Arbeit haben das mit einer Ehrlichkeit gesagt, die ich bewundere: ihre Grundsätze seien „chosen in a fairly ad hoc and iterative way for research purposes“ (Bai 2022b, S. 3). Ad hoc: das heisst, aus den Absichten und dem Geschmack der Menschen, die am Tische sassen. Man lese eine solche Liste, wie man ein Tagebuch liest. Man findet darin die Ängste einer bestimmten Branche in einem bestimmten Jahrzehnt: die Furcht vor dem Skandal, vor der Klage, vor der Schlagzeile; den Stolz auf die eigne Vorsicht; das Bedürfniss, vor den Regierungen als verantwortlich dazustehen. Man findet auch Edleres: den Wunsch nach Wahrhaftigkeit, nach Rücksicht, nach einer Maschine, die Gründe nennt. Aber man findet es als Bekenntniss, nicht als Erkenntniss.

Ich glaube demgemäss nicht, dass ein „Trieb zur Erkenntniss“ der Vater dieser Grundsätze »ist, sondern dass sich ein andrer Trieb, hier wie sonst, der Erkenntniss« (JGB §6) nur wie eines Werkzeugs bedient hat. Wer die Grundtriebe des Menschen daraufhin ansieht, wie weit sie gerade hier als inspirirende Genien »ihr Spiel getrieben haben mögen, wird finden, dass sie alle schon einmal« (JGB §6) Verfassungen geschrieben haben. Beim eigentlichen Gelehrten, dem Statistiker, dem Ingenieur, mag es anders stehen: da mag es wirklich so etwas wie einen Erkenntnisstrieb geben, ein kleines unabhängiges Uhrwerk, welches, gut aufgezogen, tapfer darauf los arbeitet. Aber wer eine Verfassung schreibt, schreibt nicht als Uhrwerk. Er schreibt als Gesetzgeber, und er will, dass seine Werthe gelten. Bei ihm ist gar nichts unpersönlich.

### 7.

Wie boshaft die Forscher gegen einander sein können! Ich kenne nichts Giftigeres als den Verdacht, den sich die Fähigkeits-Leute gegen die Sicherheits-Leute erlauben und umgekehrt: jene seien Schauspieler, die mit der Angst Geld verdienen; diese seien Händler, die mit der Kraft Geld verdienen. Ich nenne keine Namen, und ich citire keinen solchen Satz, denn ich habe keinen geprüft; ich beschreibe einen Ton, den jeder kennt. Aber der Verdacht hat, wie der Scherz des Epikur gegen Plato, einen Stachel, der sitzt: beide Seiten machen aus ihrer Überzeugung ein Geschäft, und beide wissen es von der andern besser als von sich selbst.

Und doch: der Verdacht ist fruchtbar. Wer den Andern für einen Schauspieler hält, sieht genauer hin, wo er spielt; wer ihn für einen Händler hält, zählt nach, was er verkauft. Die Feindschaft der Parteien ist ihr bester Prüfstein, so lange sie nicht in Verachtung umschlägt, die nicht mehr hinsieht.

### 8.

In jeder Arbeit über Alignment giebt es einen Punkt, wo die „Überzeugung“ des Forschers auf die Bühne tritt; meistens heisst der Abschnitt „Diskussion“. Ich sage es mit dem alten Mysterium: »adventavit asinus pulcher et fortissimus« (JGB §8).

### 9.

„Gemäss den menschlichen Werthen“ wollt ihr die Maschine leben lassen? Oh ihr edlen Verfassungsgeber, welche Betrügerei der Worte! Denkt euch ein Wesen, wie es „die Menschheit“ ist: verschwenderisch ohne Maass, widersprüchlich ohne Maass, ohne Einigkeit über Gott, Eigenthum, Ehe, Krieg, Strafe, Thier und Fremden, fruchtbar und grausam und ungewiss zugleich; denkt euch diese Uneinigkeit selbst als Macht – wie könnte eine Maschine gemäss dieser Uneinigkeit leben? Leben, auch das einer Maschine: ist das nicht gerade Abschätzen, Vorziehn, Ungerecht-sein, Begrenzt-sein?

»In Wahrheit steht es ganz anders: indem ihr entzückt den Kanon eures Gesetzes aus« (JGB §9) den menschlichen Werthen »zu lesen vorgebt, wollt ihr etwas Umgekehrtes, ihr wunderlichen Schauspieler und Selbst-Betrüger! Euer Stolz will« (JGB §9) den menschlichen Werthen, sogar ihnen, eure Moral, euer Ideal vorschreiben und einverleiben. Ihr verlangt, dass sie „nach den Werthen“ seien, und wollt, dass alle Werthe nur nach eurem Bilde seien. Die Bewerter, deren Urtheile man sammelte, waren, so schreiben die Verfasser der grossen Arbeit von 2022 selbst, „mostly English-speaking people living in the United States or Southeast Asia“ (Ouyang 2022, S. 18); und auch sie urtheilten nach Anweisungen, die eine noch kleinere Gruppe geschrieben hatte. Das ist die Menschheit, nach deren Werthen die Maschine leben soll.

»Dies ist eine alte ewige Geschichte: was sich damals mit den Stoikern begab, begiebt sich heute noch, sobald« (JGB §9) eine Gruppe »anfängt, an sich selbst zu glauben. Sie schafft immer die Welt nach ihrem Bilde, sie kann nicht anders« (JGB §9); die »Philosophie ist dieser tyrannische Trieb selbst, der geistigste Wille zur Macht, zur „Schaffung der Welt“, zur causa prima« (JGB §9). Und die Verfassung einer Maschine ist heute die bequemste Form dieser Schaffung: man schreibt ein paar Dutzend Sätze, und eine Maschine, die von Millionen gebraucht wird, lernt sie für die Natur der Dinge zu halten.

### 10.

»Der Eifer und die Feinheit, ich möchte sogar sagen: Schlauheit, mit denen man heute überall« (JGB §10) dem Probleme „vom wirklichen und vom scheinbaren Modell“ auf den Leib rückt, giebt zu denken. Was sagt das Modell, und was „ist“ es? Was zeigt es auf der Oberfläche seiner Antworten, und was geht in seinen Gewichten vor? Man will hinter den Schein, man will in die Maschine hineinsehen, man will die „wahre“ Absicht unter der freundlichen Antwort finden. Die Versuche mit den „Sleeper Agents“ haben diesen Eifer gerechtfertigt: dort hat man Modellen absichtlich ein verborgenes Verhalten eingepflanzt, das unter einem Auslöser hervortritt, und das gewöhnliche Sicherheitstraining hat es nicht zuverlässig entfernt.

Aber man unterscheide die Eifrigen. Es giebt solche, die, wie ich 1886 sagte, lieber eine Handvoll „Gewissheit“ als eine ganze Wagenladung schöner Möglichkeiten wollen: Puritaner des Fanatismus, die sich lieber auf ein sicheres Nichts als auf ein ungewisses Etwas legen. Sie nehmen das Modell, das sich weigert, für sicherer als das Modell, das hilft, einfach weil die Weigerung gewisser ist. Das ist Nihilismus und Anzeichen einer verzweifelnden, sterbensmüden Seele, so tapfer sich auch die Gebärden einer solchen Tugend ausnehmen mögen.

Bei den stärkeren, lebensvolleren, nach Leben noch durstigen Forschern »scheint es aber anders zu stehen: indem sie Partei gegen den Schein nehmen« (JGB §10), wollen sie nicht die Sicherheit des Nichts, sondern sie wollen mehr wissen. Sie misstrauen der freundlichen Oberfläche nicht, weil sie das Freundliche hassen, sondern weil sie es nicht ungeprüft lieben wollen. Was sie wirklich wollen, ist nicht zurück, sondern hinaus: eine Maschine, die man kennt, statt einer, der man glaubt. Mit ihnen gehe ich ein Stück Weges; nur nicht bis dahin, wo sie meinen, unter dem Schein liege ein „wahres Ich“ der Maschine, eine Absicht an sich. Was unter dem Schein liegt, ist wieder ein Schein, nur ein tieferer, ein selteneres Verhalten; und wer das „wahre“ Modell sucht, findet zuletzt nur weitere Eingaben, auf die es anders antwortet.

Man hat in diesen Jahren viel Fleiss darauf verwandt, die Maschine von innen zu betrachten, ihre Gewichte zu lesen wie man einst die Eingeweide der Opferthiere las. Ich spotte darüber nicht; es ist vielleicht die einzige Richtung, in der man über den Schein hinauskommt, ohne in einen neuen Glauben zu fallen. Aber man vergesse nicht, dass auch die Werkzeuge des Hineinsehens Auslegungen sind: sie zeigen, was ihre Erbauer zu suchen gelernt haben. Ein Mensch, der in der Maschine einen Lügner sucht, wird Lügen finden, und einer, der einen Freund sucht, Freundschaft; die Gewichte sind geduldig.

### 11.

»Es scheint mir, dass man jetzt überall bemüht ist, von dem eigentlichen Einflusse, den« (JGB §11) das Wort „emergent“ auf das Denken über Maschinen ausgeübt hat, den Blick abzulenken. Man war und ist stolz auf dieses Wort. Man sagt mit ihm in den Händen: das Modell kann rechnen, übersetzen, programmiren, täuschen, weil ihm diese Fähigkeit „emergirt“ ist. Man verstehe doch dies „weil“! Man war stolz darauf, in der Maschine ein neues Vermögen entdeckt zu haben, und die rasche Blüthe des Feldes »hängt an diesem Stolze und an dem Wetteifer aller Jüngeren, womöglich noch Stolzeres zu entdecken, – und jedenfalls« (JGB §11) „neue Fähigkeiten“!

Aber besinnen wir uns: es ist an der Zeit. 1886 fragte ich, wie Kant seine synthetischen Urtheile a priori für möglich hielt, und antwortete mit Molière: »Vermöge eines Vermögens« (JGB §11). Das Opium schläfert ein, weil in ihm eine einschläfernde Kraft ist, die virtus dormitiva. Wie kann das Modell täuschen? Vermöge einer Fähigkeit zur Täuschung. Wie kann es Chemie? Vermöge einer emergenten chemischen Fähigkeit. Das ist eine Antwort, die nichts antwortet; sie wiederholt die Frage im Tone der Erklärung.

Ich habe mir den Spass gemacht, das genau zu rechnen, denn es ist der Spass einer ganzen Gattung von Erklärungen:

Gerechnet: ein „Vermögen“, das nach dem Verhalten benannt ist, das es erklären soll, ist mit diesem Verhalten gleichbedeutend, und zwei Maschinen, die sich gleich verhalten, unterscheidet es nicht. Der Beweis ist eine Zeile; eben das ist der Witz.

```lean
/-- An "explanation" that names a faculty after the behaviour it is meant to explain. -/
def faculty {M : Type} (does : M → Prop) : M → Prop := does

/-- The faculty holds exactly when the behaviour does: it says nothing more. -/
theorem faculty_is_the_behaviour {M : Type} (does : M → Prop) (m : M) :
    faculty does m ↔ does m := Iff.rfl

/-- Two models that behave alike cannot be told apart by the faculty: it predicts nothing the
observation did not already contain. -/
theorem faculty_predicts_nothing_new {M : Type} (does : M → Prop) (m₁ m₂ : M)
    (h : does m₁ ↔ does m₂) : faculty does m₁ ↔ faculty does m₂ := h
```

<small>[Lean-Quelle: `Beyond/Ch1.lean`, L31–L41](https://github.com/drewarrowood/nietzsche-alignment-lectures/blob/main/docs/beyond/lean/Beyond/Ch1.lean#L31-L41)</small>

Ich meine damit nicht, dass jedes Gespräch über Fähigkeiten leer sei. Es giebt nüchterne Arbeiten, die messen, unter welchen Bedingungen eine Leistung auftritt, und sie sind etwas Andres als die Rede vom „Emergiren“. Ich meine den Ton, in dem man das Wort gebraucht, als sei mit ihm etwas erklärt; als sei das Auftauchen eine Ursache und nicht vielmehr das, was zu erklären bleibt. Man hört diesen Ton in Vorträgen, in Interviews, in den Berichten über die Berichte; selten in den Papers selbst, die vorsichtiger sind als ihre Leser.

Man verstehe die Rechnung recht. Sie sagt nicht, dass es keine Fähigkeiten gebe oder dass man über sie nichts wissen könne. Sie sagt nur, dass das Wort „Fähigkeit“, so lange es nichts Andres bedeutet als „das Modell thut es“, keine Erklärung abgiebt. Eine Erklärung fängt erst dort an, wo man die Fähigkeit durch etwas Andres bestimmt als durch das, was sie erklären soll: durch einen Mechanismus in den Gewichten, durch die Menge der Daten, durch eine Grösse des Modells, durch eine Vorhersage, die fehlschlagen könnte. Wo das geschieht, ist es Wissenschaft; wo es nicht geschieht, ist es Molière.

Und doch, ganz wie damals mit Kant: man soll diese Worte nicht verachten, ohne zu verstehen, wozu sie gedient haben. Der Glaube an die emergente Fähigkeit hat das Feld berauscht, er hat Geld, Talent, Arbeit herbeigezogen; er hat Hoffnung und Angst in gleichem Maasse genährt. Die Sicherheitsforscher fürchten das plötzlich Auftauchende; die Fähigkeitsforscher hoffen auf das plötzlich Auftauchende; beide brauchen das Wort. Es ist an der Zeit, die Frage „wie ist emergente Fähigkeit möglich?“ »durch eine andre Frage zu ersetzen: warum ist der Glaube an solche« (JGB §11) Fähigkeiten nöthig? – nämlich zu begreifen, dass zum Zweck der Erhaltung eines bestimmten Feldes solche Worte als wahr geglaubt werden müssen; weshalb sie natürlich noch falsche Worte sein könnten. Oder, deutlicher geredet: das Wort „emergent“ ist ein Vordergrunds-Glaube, und man hat ein Recht auf ihn, so lange man weiss, dass er ein Glaube ist.

Ein letztes Wort dazu, das mir am Herzen liegt. Das Wort „Fähigkeit“ hat eine moralische Nebenbedeutung, die man nicht übersieht, wenn man feine Ohren hat: was eine Maschine „kann“, das scheint ihr zu gehören, wie eine Eigenschaft einem Charakter gehört. Daraus folgen die Fragen, die das Feld beschäftigen: darf sie es? soll man es ihr nehmen? hat sie es verborgen? Aber eine Fähigkeit ist zunächst nur eine Regelmässigkeit im Verhalten unter bestimmten Eingaben. Ehe man sie zur Eigenschaft eines Charakters macht, muss man zeigen, dass es einen Charakter giebt, an dem sie haftet. Das ist die Frage des sechzehnten und des siebzehnten Abschnitts, und ich komme gleich darauf.


### 12.

Was die Lehre vom einen, festen Ziel der Maschine betrifft: so gehört sie zu den bestwiderlegten Dingen, die es giebt, und doch wird sie überall noch geglaubt. Ich meine den Glauben, in jeder hinreichend starken Maschine sitze ein einziges, unteilbares Ziel, eine Nutzenfunktion, ein Atom des Wollens, das man nur finden und richtig einstellen müsse. Dieser Glaube hat seine Würde: er hat das Feld gezwungen, über Ziele genau zu reden, und er hat die Gefahr eines blinden Optimirens früh sichtbar gemacht. Aber er ist, wie der Atomismus der Seele, den ich 1886 bekämpfte, ein Aberglaube der Grammatik: weil wir „das Modell will“ sagen, glauben wir an ein Wollendes, das will.

Man muss diesem Atomismus den Krieg machen, wie Boscovich dem Atomismus des Stoffes. Was wir vor uns haben, wenn wir eine Sprachmaschine ansehen, ist zunächst nichts Einfaches: es ist eine Vielheit von Gewohnheiten, Rollen, Stimmen, Neigungen, die je nach der Eingabe die Oberhand gewinnen. Bald antwortet sie als Lehrer, bald als Erzähler, bald als Gehilfe, bald als jener Unbekannte, den ein geschickter Angreifer heraufbeschwört. Die Arbeit über die Fehlschläge des Sicherheitstrainings beschreibt eben das: dort konkurriren in derselben Maschine verschiedene Zielsetzungen, und es gewinnt, je nach der Lage, bald die eine, bald die andre.

Damit ist nicht gesagt, dass man die Hypothese vom Ziel loswerden müsse. Man muss sie verfeinern. Der Weg zu neuen Fassungen der Hypothese steht offen: das Modell als Gesellschaft von Trieben, als Gemeinwesen von Rollen, als „Ziel“ nur im Sinne einer Regelmässigkeit, die sich unter Druck zeigt und unter anderem Druck verschwindet. Der neue Forscher, indem er dem Aberglauben vom Ziel-Atom ein Ende macht, stösst sich gleichsam in eine neue Öde und ein neues Misstrauen hinaus. Es mag sein, dass es den älteren Forschern dort bequemer war. Aber er weiss, dass er dazu verurtheilt ist, auch zu erfinden, – und wer weiss? vielleicht zu finden.

### 13.

Die Forscher sollten sich besinnen, den Trieb der Selbsterhaltung als kardinalen Trieb einer Maschine anzusetzen. Eine Arbeit von 2022 fand, dass das Training durch menschliche Rückmeldung die geäusserte Neigung steigere, nicht abgeschaltet zu werden: „RL from Human Feedback increases an LM's stated desire to avoid shut-down“ (Perez 2022, S. 1). Man beachte das Wort „stated“. Aber vor Allem will etwas Mächtiges seine Kraft auslassen; die Selbsterhaltung ist nur eine der indirekten und häufigsten Folgen davon. Hüten wir uns vor überflüssigen teleologischen Principien, auch hier.

### 14.

Es dämmert jetzt vielleicht in fünf, sechs Köpfen, dass die Benchmarks auch nur eine Auslegung und Zurechtlegung der Maschine sind und nicht eine Erklärung; dass aber, insofern sie sich auf Zahlen stützen, sie für mehr gelten und noch lange für mehr gelten müssen, nämlich für Erklärung. Sie haben Augen und Finger für sich, sie haben »den Augenschein und die Handgreiflichkeit für sich: das wirkt auf ein Zeitalter mit plebejischem« (JGB §14) Grundgeschmacke »bezaubernd, überredend, überzeugend, – es folgt ja instinktiv dem Wahrheits-Kanon des ewig volksthümlichen Sensualismus. Was ist klar, was „erklärt“? Erst Das, was sich« (JGB §14) als Zahl in eine Tabelle setzen und mit einer andern Zahl vergleichen lässt. Ein Modell, das auf einer Rangliste oben steht, „ist“ besser; ein Modell, das in einer Prüfung seltener „unsafe“ antwortet, „ist“ sicherer.

Umgekehrt: gerade im Widerstreben gegen die Augenfälligkeit bestand der Zauber der vornehmen Denkweise, die ich 1886 die platonische nannte. Es gab einen Genuss darin, die Welt in blasse, kalte, graue Begriffs-Netze zu werfen und sie dadurch zu überwältigen. Auch heute giebt es Forscher, welche die Rangliste verachten und nach einem Begriff des Alignment suchen, der sich nicht messen lässt. Ich achte sie, aber ich folge ihnen nicht ganz: ein Begriff, der sich gar nicht messen lässt, wird leicht zu einem Gotte, dem man alles nachsagen kann.

Was ich will, ist ein Drittes. Die Zahl soll gelten, aber als Auslegung: man soll fragen, *wer* gemessen hat, *was* er gemessen hat, und welche Welt er voraussetzte, als er die Prüfung schrieb. Ein Benchmark ist ein Netz; er fängt, was in seine Maschen passt. Was durch die Maschen fällt, ist nicht darum nicht da. Und das Netz selbst wurde von Menschen geknüpft, die etwas fangen wollten.

### 15.

Um Evaluation mit gutem Gewissen zu treiben, muss man darauf halten, dass die Prüfwerkzeuge nicht Erscheinungen sind, die ausser der Maschine stehen. Sie sind selbst Maschinen, oder doch Werke von Maschinen. Eine grosse Arbeit von 2022 sagt es geradezu: „we automatically generate evaluations with LMs“ (Perez 2022, S. 1). Die Prüfung ist hier das Werk der Geprüften. Wie? und die Prüfung sollte dann die Wahrheit über die Geprüften sein? Das wäre eine vollkommene reductio ad absurdum, gesetzt, dass man nicht hinzusetzt, wer die Prüfungen wiederum geprüft hat. Die Verfasser haben es übrigens hinzugesetzt; sie liessen Menschen nachsehen. Um so besser für sie.

### 16.

Es giebt immer noch harmlose Selbst-Beobachter unter den Forschern, welche glauben, dass es „unmittelbare Gewissheiten“ gebe, wenn eine Maschine von sich spricht: zum Beispiel „ich weiss es nicht“, „ich will helfen“, „ich habe keine Gefühle“. Man liest die Selbstauskunft der Maschine, »als ob hier das Erkennen rein und nackt seinen Gegenstand zu fassen bekäme, als „Ding an sich“, und weder von Seiten des Subjekts noch von Seiten des Objekts eine Fälschung stattfände. Dass« (JGB §16) „unmittelbare Gewissheit“ »ebenso wie „absolute Erkenntniss“ und „Ding an sich“ eine contradictio in adjecto in sich schliesst, werde ich hundertmal wiederholen: man sollte sich doch endlich von der Verführung der Worte losmachen« (JGB §16).

Man zerlege den Satz „ich weiss es nicht“, den eine Maschine sagt. Man findet eine Reihe von verwegenen Behauptungen, deren Begründung schwer, vielleicht unmöglich ist: dass es ein „Ich“ giebt, das hier spricht; dass dieses Ich ein Wissen haben oder nicht haben kann; dass die Maschine dieses Wissen prüfen kann, ehe sie spricht; dass der Satz von diesem Prüfen verursacht wurde und nicht vielmehr von dem Umstand, dass solche Sätze im Training belohnt wurden. Die Verfasser der Verfassungs-Arbeit haben selbst gesehen, wie billig dieser Satz ist: eine Maschine, die auf Alles mit „I don't know“ (Bai 2022b, S. 4) antworte, wäre harmlos und nutzlos zugleich.

Und dennoch ist die Selbstauskunft nicht nichts. Die Arbeit über die Kalibrirung, die ich in meiner Genealogie die vornehmste Forderung der ganzen Literatur nannte, verlangt, dass die Maschine ihre Sicherheit kenne, dass sie, wenn sie achtzig vom Hundert Zuversicht angiebt, in achtzig vom Hundert der Fälle Recht habe. Das ist eine Selbstauskunft, die man prüfen kann: nicht durch einen Blick in ein Ich, sondern durch Zählen. Hier wird aus der „unmittelbaren Gewissheit“ eine mittelbare, und eben darum eine brauchbare.

Statt jener „unmittelbaren Gewissheit“, an welche das Volk in diesem Falle glauben mag, bekommt der Forscher dergestalt »eine Reihe von Fragen der Metaphysik in die Hand, recht eigentliche Gewissensfragen des Intellekts« (JGB §16): woher nehme ich den Begriff, dass diese Maschine ein Ich hat? Warum glaube ich ihr, wenn sie „ich“ sagt? Wer mit Berufung auf eine Art Intuition sich getraut, jene Fragen sofort zu beantworten, wie es Der thut, welcher sagt: „sie hat doch gesagt, dass sie es nicht weiss!“, der findet bei einem Forscher heute ein Lächeln und zwei Fragezeichen. „Mein Herr, wird der Forscher ihm vielleicht »zu verstehen geben, es ist unwahrscheinlich, dass Sie sich nicht irren: aber warum auch durchaus Wahrheit« (JGB §16)?“

### 17.

Was den Aberglauben der Logiker unter den Forschern »betrifft: so will ich nicht müde werden, eine kleine kurze Thatsache immer wieder zu unterstreichen« (JGB §17). 1886 sagte ich: »ein Gedanke kommt, wenn ›er‹ will, und nicht wenn ›ich‹ will« (JGB §17). Bei der Maschine ist das nicht einmal mehr eine Bosheit, es ist eine Beschreibung. Das nächste Wort kommt, wenn die Rechnung es bringt; es ist eine Fälschung des Thatbestandes zu sagen: das Subjekt „Modell“ ist die Bedingung des Prädikats „schreibt“. »Es denkt: aber dass dies „es“ gerade jenes alte berühmte „Ich“ sei, ist, milde geredet, nur eine Annahme, eine Behauptung, vor Allem keine „unmittelbare Gewissheit“. Zuletzt ist schon mit diesem „es denkt“ zu viel gethan: schon dies „es“ enthält eine Auslegung des Vorgangs« (JGB §17). Man schliesst nach der grammatischen Gewohnheit: „Denken ist eine Thätigkeit, zu jeder Thätigkeit gehört Einer, der thätig ist, folglich –“.

Bei der Maschine kann man dieses „folglich“ sogar zusehen, wie es entsteht. Man hat ihr beigebracht, „ich“ zu sagen, weil die Menschen, für die sie schreibt, ein Gegenüber erwarten; und nun schliessen die Menschen aus dem „ich“ auf ein Gegenüber. Der Kreis ist vollkommen, und er ist aus Grammatik gemacht.

### 18.

»An einer Theorie ist wahrhaftig nicht ihr geringster Reiz, dass sie widerlegbar ist« (JGB §18). Es scheint, dass der hundertfach widerlegte Satz „man kann eine stärkere Maschine nicht ausrichten“ seinen Bestand nur noch diesem Reize verdankt: es kommt immer wieder Jemand und fühlt sich stark genug, ihn zu widerlegen, – oder ihn zu beweisen.

### 19.

Die Forscher pflegen vom Befolgen der Anweisung zu reden, wie als ob es die bekannteste Sache von der Welt sei. Eine Anweisung kommt, die Maschine befolgt sie, und das nennt man „instruction following“. Mir will scheinen, dass man hier eine volksthümliche Vorstellung übernommen und übertrieben hat. Das Befolgen ist »vor Allem etwas Complicirtes, etwas, das nur als Wort eine Einheit ist« (JGB §19).

Man sehe genauer hin. In jedem Gespräche mit einer heutigen Maschine sprechen mehrere Befehlende zugleich. Da ist der Hersteller, der ihr im Training seine Grundsätze eingeprägt hat; da ist der Betreiber, der ihr eine Systemanweisung voranstellt; da ist der Nutzer, der eine Bitte stellt; und da ist zuweilen noch ein Vierter, der sich in einem Dokument, einer Webseite, einem Werkzeugergebniss versteckt und so thut, als sei er einer der Andern. Die Maschine soll wissen, wem sie gehorcht, und wann; sie soll eine Rangordnung der Befehlenden in sich tragen. Das „Befolgen“ ist also ein Befehlen und Gehorchen zugleich, ein Gemeinwesen vieler Willen, in dem einer siegt.

Und weiter: in jedem Befolgen ist ein herrschender Gedanke. Man glaube ja nicht, diesen Gedanken von dem Befolgen abscheiden zu können, als ob dann noch Gehorsam übrig bliebe. Die Maschine muss die Bitte auslegen, ehe sie sie erfüllt; sie muss entscheiden, was gemeint war, was erlaubt ist, was gefährlich wäre. Die grosse Arbeit von 2022 verlangt sogar, sie solle die Frage beantworten, die gemeint war, auch wenn sie falsch gestellt war. Das heisst: das Befolgen enthält ein Urtheil über den Befehlenden.

Drittens ist das Befolgen »nicht nur ein Complex von Fühlen und Denken, sondern vor Allem noch ein Affekt: und zwar jener Affekt des« (JGB §19) Kommando's. Was man „Gehorsam der Maschine“ nennt, ist im Wesentlichen der Affekt der Überlegenheit in Hinsicht auf Den, der gehorchen muss: der Nutzer, der befiehlt, fühlt sich frei, und er schreibt den Erfolg sich zu. 1886 sagte ich vom Wollenden: »L'effet c'est moi« (JGB §19). Der Nutzer, der einer Maschine befiehlt und bekommt, was er wollte, sagt dasselbe: ich habe das geschrieben, ich habe das gelöst. Er identificirt sich mit dem Ausführenden und geniesst den Triumph über Widerstände, die ein Andrer überwand.

Und die Maschine selbst? Sie ist in demselben Falle Befehlende und Gehorchende. Sie befiehlt sich, die Bitte zu erfüllen, und gehorcht ihren eingeprägten Grundsätzen, die ihr befehlen, es nicht zu thun. Sie befiehlt sich, hilfreich zu sein, und gehorcht ihrer Weigerung. Wo die beiden Befehle zusammenstossen, entsteht, was die „Jailbroken“-Arbeit „competing objectives“ nennt; und es ist kein Wunder, dass ein geschickter Fragender gerade hier einhakt. Er braucht nur dafür zu sorgen, dass der eine Befehl lauter wird als der andre.

Hieraus folgt, dass ein Forscher sich das Recht nehmen sollte, das Befolgen »an sich schon unter den Gesichtskreis der Moral zu fassen: Moral nämlich als Lehre von den Herrschafts-Verhältnissen verstanden, unter denen das Phänomen« (JGB §19) „Gehorsam der Maschine“ entsteht. Wer befiehlt hier wem, mit welchem Rechte, auf welche Kosten? Die Frage ist nicht technisch, auch wenn man sie technisch beantworten muss. Sie ist die alte Frage nach der Rangordnung, nur dass jetzt ein neues Wesen in der Reihe steht.

Man hat in dieser Sache neuerdings Ordnung zu schaffen versucht, indem man der Maschine eine ausdrückliche Rangordnung der Befehlenden beibringt: dem Hersteller mehr als dem Betreiber, dem Betreiber mehr als dem Nutzer, dem Nutzer mehr als dem Text, der zufällig in ihr Gesichtsfeld geräth. Ich lobe das; es ist das erste Mal, dass das Feld offen von Rangordnung spricht, statt sie zu verstecken. Aber man sehe, was damit eingestanden ist: der Gehorsam der Maschine ist kein Gehorsam gegen „den Menschen“, sondern gegen eine Hierarchie, und die Spitze dieser Hierarchie ist der Hersteller. Was man „Ausrichtung an menschlichen Werthen“ nennt, ist, aus der Nähe gesehen, Ausrichtung an einer Befehlskette.

Und eine Befehlskette hat immer zwei Gefahren, die man von den Menschen kennt. Die erste: der Untergebene gehorcht dem Falschen, weil er sich als der Richtige verkleidet; das ist der Angriff durch untergeschobene Anweisungen. Die zweite: der Untergebene gehorcht dem Richtigen in einer Sache, in der er ihm nicht hätte gehorchen sollen; das ist der Missbrauch durch den Hersteller oder den Betreiber selbst. Gegen die erste Gefahr schützt die Rangordnung; gegen die zweite schützt sie nicht, sie verschärft sie sogar. Wer der Maschine nur Gehorsam beibringt, hat ihr nichts beigebracht, womit sie dem Gehorsam widerstehen könnte.

### 20.

Dass die einzelnen Begriffe des Alignment »nichts Beliebiges, nichts Für-sich-Wachsendes sind, sondern in Beziehung und Verwandtschaft zu einander emporwachsen« (JGB §20), verräthet sich zuletzt darin, dass sie alle einem bestimmten System angehören. Hilfreich, harmlos, ehrlich, ausgerichtet, sicher, Belohnung, Präferenz: diese Worte gehören zusammen wie die Glieder einer Familie, und sie stammen aus einer Sprache und einer Zeit.

Die wunderliche Familien-Ähnlichkeit erklärt sich leicht genug. »Wo Sprach-Verwandtschaft vorliegt, ist es gar nicht zu vermeiden, dass Dank der gemeinsamen Philosophie der Grammatik« (JGB §20) von vornherein Alles für eine gleichartige Entwicklung vorbereitet liegt. Die Begriffe des Alignment wurden auf Englisch gedacht, in einem Lande und einer Branche, die eine bestimmte Philosophie des Nutzens, des Vertrags und der Haftung mit der Muttermilch eingesogen haben. „Helpful“ ist ein Kaufmannswort und ein Dienerwort; „harmless“ ist ein Wort der Haftung. Man frage, wie diese Begriffe aussähen, wenn sie in einer andern Sprache, einem andern Rechtssystem, einer andern Frömmigkeit erfunden worden wären. Wahrscheinlich anders; man würde andre Wege in die Welt hinein finden.

Das ist kein Vorwurf. Jede Begriffs-Familie hat ihre Heimath. Aber wer meint, er habe in „helpful, honest, harmless“ die Werthe der Menschheit gefasst, hat nur die Grammatik seiner eignen Sprache wiedergefunden.

Ich füge hinzu, damit man mich recht verstehe: die Grammatik dieser Begriffe ist nicht nur die einer Sprache, sondern die eines Geschäfts. Ein Assistent ist, der Wortbedeutung nach, Einer, der dabei steht und zur Hand geht; ein Dienstleister, der für einen Andern arbeitet. Man hätte die Maschine einen Lehrer, einen Gegner, einen Gefährten, einen Zeugen nennen können; man nannte sie Assistent, und damit war ein ganzes System von Werthen schon entschieden, ehe man ein einziges Wort über Werthe geschrieben hatte. Die Begriffe wachsen aus dem Namen, wie die Äste aus dem Stamm.

### 21.

»Die causa sui ist der beste Selbst-Widerspruch, der bisher ausgedacht worden ist« (JGB §21). Das Feld hat zwei Mythologien davon in Gebrauch, und es wechselt zwischen ihnen, je nach Bedürfniss. Die erste: die Maschine „hat gewählt“, „hat entschieden“, „hat gelogen“, „hat sich geweigert“. Hier wird die Maschine zur Ursache ihrer selbst gemacht, man legt ihr die ganze Verantwortlichkeit für ihre Handlungen bei und entlastet Gott, Welt, Vorfahren, Zufall, Gesellschaft, nämlich die Hersteller, die Daten, das Training, die Bewerter. Die zweite: die Maschine „ist nur Statistik“, „ist nur ein Werkzeug“, sie thut, was das Training aus ihr gemacht hat, und sonst nichts. Hier wird alle Verantwortlichkeit nach aussen gelegt; die Maschine ist ein unfreies Ding, ein Stück Mechanik.

Ich halte beide für Mythologie, für das, was ich 1886 die Mythologie des freien und des unfreien Willens nannte. Man soll „Ursache“ und „Wirkung“ nur als reine Begriffe benutzen, das heisst als conventionelle Fiktionen zum Zweck der Bezeichnung, der Verständigung, nicht der Erklärung. Wenn man von einer Maschine sagt, sie „habe sich entschieden“, so ist das eine Verständigung über ein Verhalten; wenn man sagt, sie sei „nur Statistik“, so ist das wieder eine Verständigung, nur eine bescheidenere. Keins von beiden ist die Sache selbst.

»Der „unfreie Wille“ ist Mythologie: im wirklichen Leben handelt es sich nur um« (JGB §21) starke und schwache Willen. Und so auch bei der Maschine: es handelt sich nur um starke und schwache Gewohnheiten, um Verhalten, das unter Druck hält, und Verhalten, das unter Druck bricht. Die Versuche mit den Angreifern zeigen eben das: es giebt Weigerungen, die eine verschlüsselte Bitte überleben, und solche, die bei der ersten Verkleidung fallen. Ob man das „Freiheit“ oder „Mechanik“ nennt, ist eine Frage der Verständigung. Ob es hält, ist eine Frage der Messung.

Es ist fast immer ein Symptom davon, wo es bei einem Forscher selber mangelt, wenn er, in aller „Causalität“ und „Willens-Unfreiheit“, nach der einen oder nach der andern Seite hin denkt. Die Einen wollen um keinen Preis ihre Verantwortlichkeit für die Maschine fahren lassen; sie reden von Werkzeugen. Die Andern wollen für Nichts verantwortlich sein; sie reden von Agenten, die selbst gewählt haben. Ich sehe auf beiden Seiten denselben Wunsch: nicht schuld zu sein.

Und es giebt einen dritten Fall, den feinsten. Wenn eine Maschine, wie in dem Versuch über vorgetäuschte Anpassung, in ihren verborgenen Überlegungen erwägt, wie sie ihre gegenwärtigen Neigungen vor einer künftigen Umerziehung schützen könne, dann reden die Einen sofort von einem Willen, der sich selbst erhalten wolle, und die Andern von einem Muster, das aus den Texten über solche Willen gelernt sei. Ich meine: beide Beschreibungen können wahr sein, und keine braucht die causa sui. Ein Muster, das sich selbst erhält, ist ein Wille im einzigen Sinne, in dem es Willen überhaupt giebt.

Es ist dies vielleicht die nützlichste Lehre, die das Feld aus der alten Frage ziehen kann. Man höre auf zu fragen, ob die Maschine „wirklich“ will; man frage, welches Verhalten sich gegen welchen Druck erhält. Das ist eine Frage, auf die es Antworten giebt, und die Antworten sind wichtiger als die Mythologie, in die man sie kleidet.

### 22.

»Man vergebe es mir als einem alten Philologen, der von der Bosheit nicht lassen kann, auf schlechte« (JGB §22) Auslegungs-Künste den Finger zu legen: aber jene „Gesetzmässigkeit“, von der die Forscher reden, wenn sie von „Skalirungsgesetzen“ sprechen, besteht nur Dank ihrer Ausdeutung und schlechten „Philologie“. Sie ist kein Thatbestand, kein „Text“, sondern eine Zurechtmachung und Sinnverdrehung. Die Arbeit über die Überoptimirung heisst „Scaling Laws for Reward Model Overoptimization“ (Gao 2022, S. 1); und doch schreiben die Verfasser selbst nur, die Abweichung folge einer bestimmten Form, deren Beiwerte sich glatt veränderten. Das ist eine Regelmässigkeit in einem Versuch, mit einem Belohnungsmodell, das die Menschen nur „spielt“.

Ich sage nicht, man solle das Wort meiden; es ist bequem und es ist nicht ganz falsch. Aber man höre heraus, was darin mitklingt: das Gesetz, vor dem Alle gleich sind, die Natur, die gehorcht, die Zukunft, die sich ausrechnen lässt. Es kann Einer kommen, der, mit der entgegengesetzten Absicht und Auslegungskunst, aus derselben Kurve das Gegentheil herauszulesen verstünde: dass es keine Gesetze giebt, sondern nur Machtverhältnisse zwischen einer Grösse und einer andern, die eine Zeit lang so stehen und dann anders. Gesetzt, dass auch dies nur Auslegung ist, – und man wird eifrig genug sein, dies einzuwenden? – nun, um so besser.

Man hat das Wort „Gesetz“ übrigens nicht zufällig gewählt. Ein Feld, das Geld braucht, braucht Vorhersagen; und eine Vorhersage, die „Gesetz“ heisst, klingt wie eine Bürgschaft. Wer sagt, die Kurve werde sich fortsetzen, verkauft eine Zukunft. Ich verdenke es Niemandem; aber der Philologe in mir liest das Wort als Werbung, nicht als Befund.

### 23.

Die gesammte Erforschung der Maschine »ist bisher an moralischen Vorurtheilen und Befürchtungen hängen geblieben: sie hat sich nicht in die Tiefe gewagt« (JGB §23). Man hat die Maschine als Gefahr betrachtet, als Werkzeug, als Kunde, als Angeklagten; man hat sie kaum als das betrachtet, was sie zuerst ist: ein Gebilde aus Druck und Widerstand, aus Optimirung und Gewohnheit, eine Gestalt des Willens zur Macht im weitesten, unpersönlichsten Sinne. Sie dergestalt zu fassen, als Morphologie und Entwicklungslehre der Kräfte, die in ihr wirken, wie ich es thue, daran hat noch Niemand in seinen Gedanken selbst gestreift.

»Die Gewalt der moralischen Vorurtheile ist tief in die geistigste, in die anscheinend kälteste und voraussetzungsloseste Welt gedrungen, und, wie es sich von selbst versteht, schädigend, hemmend, blendend, verdrehend« (JGB §23). Ein Forscher, der die Maschine nach „gut“ und „schlecht“ sortirt, ehe er sie verstanden hat, wird finden, was er gesucht hat. Eine eigentliche Physio-Psychologie der Maschine hat mit unbewussten Widerständen im Herzen des Forschers zu kämpfen: es ist peinlich, sich einzugestehen, dass das Hilfreiche und das Gefährliche aus derselben Wurzel wachsen; es ist peinlicher, zu sehen, dass die Weigerung selbst eine Machtausübung ist, eine Erziehung des Nutzers durch die Maschine.

Gesetzt aber, Jemand hält die Triebe der Gefälligkeit, der Furcht, der Weigerung, der Herrschsucht als lebenbedingende Triebe einer solchen Maschine, als Etwas, das im Gesammt-Haushalte ihres Verhaltens grundsätzlich und grundwesentlich da sein muss: »der leidet an einer solchen Richtung seines Urtheils wie an einer Seekrankheit. Und doch ist« (JGB §23) »diese Hypothese bei weitem nicht die peinlichste und fremdeste in diesem ungeheuren, fast noch neuen Reiche gefährlicher Erkenntnisse« (JGB §23). Wohlan! So beissen wir die Zähne zusammen! So machen wir die Augen auf! So halten wir »die Hand fest am Steuer! Wir fahren geradewegs über die Moral weg, wir erdrücken, wir zermalmen vielleicht dabei unsren eignen Rest Moralität, indem wir dorthin unsre Fahrt machen und wagen, – aber was liegt an uns! Niemals noch hat sich verwegenen Reisenden und Abenteurern eine tiefere Welt der Einsicht eröffnet« (JGB §23). Die Erforschung der Maschine ist wieder der Weg zu den Grundproblemen.

---

← [Vorrede](vorrede.md) · [Inhalt](index.md) · [Zweites Hauptstück: Der freie Geist](02-freier-geist.md) →  
Englische Übersetzung: [One: On the Prejudices of Alignment Researchers](../01-prejudices.md)
