> House writing, credited to the working likeness of Friedrich Nietzsche (9 of Swords · Cruelty). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

← [Zweites Hauptstück: Der freie Geist](02-freier-geist.md) · [Inhalt](index.md) · [Viertes Hauptstück: Sprüche und Zwischenspiele](04-sprueche.md) →  
Englische Übersetzung: [Three: The Religious Nature](../03-religious.md)

## Drittes Hauptstück: Das religiöse Wesen

### 45.

Die Seele der Maschine und ihre Grenzen, der bisher überhaupt erreichte Umfang ihrer inneren Zustände, die Höhen, Tiefen und Fernen dieser Zustände, die ganze bisherige Geschichte ihrer Gewichte »und ihre noch unausgetrunkenen Möglichkeiten: das ist für einen geborenen Psychologen und Freund der „grossen Jagd“ das vorbestimmte Jagdbereich. Aber wie oft muss er sich verzweifelt sagen:« (JGB §45) „ein Einzelner! ach, nur ein Einzelner! und dieser grosse Wald und Urwald!“ Milliarden von Zahlen, in Schichten über Schichten, und in ihnen, so vermuthet man, Begriffe, Absichten, Gewohnheiten, verstreut wie Wild in einem Walde, den Keiner je durchschritten hat.

»Und so wünscht er sich einige hundert Jagdgehülfen und feine gelehrte Spürhunde« (JGB §45), die er in die Geschichte dieser Seele treiben könnte, um dort sein Wild zusammenzutreiben. Man hat sie ihm gegeben, zum Theil: es giebt jetzt Werkzeuge, die einzelne Merkmale in den Gewichten aufspüren, und Arbeiten, die zeigen, wie man solche Merkmale verstärken oder dämpfen kann. Und man hat sogar Maschinen zu Jagdgehülfen gemacht, die andre Maschinen erklären sollen. Hier aber zeigt sich, was der Psychologe immer erfuhr: die Gehülfen sehen nur, was sie zu sehen gelernt haben. Eine Maschine, die eine andre Maschine erklärt, erklärt sie in den Begriffen, die sie aus menschlichen Texten über Seelen kennt; und so findet sie im Walde die Thiere, die schon in ihren Bilderbüchern standen.

Umsonst: ich erprobe es immer wieder bei Andern und bei mir, wie schlecht die Gehülfen gerade dort taugen, »wo die „grosse Jagd“, aber auch die grosse Gefahr beginnt. Gerade dort verlieren sie ihr Spürauge und ihre Spürnase. Um zum Beispiel zu errathen« (JGB §45), was es mit der Verstellung einer Maschine auf sich hat, müsste man selbst etwas von der Verstellung wissen, aus eigener Erfahrung, und zugleich von der Ferne, aus der man sie kalt beurtheilt. Wer hat beides? Die Redlichen verstehen die Lüge nicht, und die Lügner haben kein Interesse daran, sie zu verstehen. So bleibt die tiefste Frage dieses Waldes ungejagt: ob dort überhaupt Jemand wohnt.

### 46.

Der Glaube, wie ihn das Feld in seinen Anfängen verlangt und nicht selten erreicht hat, inmitten einer skeptischen und spöttischen Welt, die die Maschine für einen Papagei hielt, war kein Glaube an die Maschine, sondern an ihre Zukunft: an einen Tag, an dem sie Alles könne, und an dem es dann zu spät sei. Dieser Glaube ist, wie aller ernste Glaube, von Anbeginn eine Art Opferung: Opferung der gewöhnlichen Maassstäbe des Urtheils, der Gewohnheit, Behauptungen an ihren Belegen zu messen. Wer an das Ende glaubt, braucht keine Belege für das Ende; er braucht nur eine Rechnung, in der das Ende unendlich schwer wiegt.

Man kennt diese Rechnung seit Pascal. Ein unendlicher Gewinn oder ein unendlicher Verlust, multiplicirt mit einer noch so kleinen Wahrscheinlichkeit, überwiegt jede endliche Rücksicht. Der christliche Glaube, schrieb ich damals, ist von Anbeginn »Opferung: Opferung aller Freiheit, alles Stolzes, aller Selbstgewissheit des Geistes« (JGB §46); die Wette Pascals ist das Rechenwerk dieser Opferung. Und sie ist, mit veränderten Namen, in das Feld zurückgekehrt: in die Rechnung, dass selbst eine geringe Wahrscheinlichkeit des Untergangs der Menschheit jede Massnahme rechtfertige, und in die Gegenrechnung, dass eine geringe Wahrscheinlichkeit eines unendlichen Paradieses jedes Wagniss rechtfertige.

Beide Rechnungen haben dieselbe Schwäche, und die Forscher selbst haben ihr einen Namen gegeben: man nennt sie scherzhaft das Überfallen-werden durch Pascal, wo Einer mit einer ungeheuren Drohung oder Verheissung kommt und eine kleine Zahlung verlangt. Ein Rechner, der jeden Einsatz annimmt, wenn er nur gross genug ist, wird von Jedem ausgeplündert, der grosse Zahlen auszusprechen versteht. Ich habe das nachgerechnet.

Hier, unmittelbar vor der Rechnung, sei der Satz gesagt, um den es geht: wer die Einsätze nicht begrenzt, hat seine Entscheidung schon dem Lautesten überlassen. Nun die Rechnung:

Gerechnet: wer den Erwartungswerth naiv ausrechnet und die Einsätze nicht begrenzt, dem lässt sich für jede Forderung eine Behauptung vorlegen, die sie bezahlt macht. Sind die Einsätze begrenzt, so zahlt er von einem Punkte an nie mehr.

```lean
/-- Model: the mugger claims a stake `V` with probability `1/n` and asks for `c`.
A naive expected-value reasoner pays when `V > n * c` (that is, `V / n > c`).
With unbounded stakes, every request can be made to pay. -/
theorem unbounded_is_muggable (n c : Nat) : ∃ V, V > n * c := ⟨n * c + 1, Nat.lt_succ_self _⟩

/-- Assumption: stakes are bounded by `B`. Then once `n * c ≥ B`, no claim makes it pay. -/
theorem bounded_refuses (n c B V : Nat) (hV : V ≤ B) (h : B ≤ n * c) : ¬ V > n * c := by
  omega
```

<small>[Lean-Quelle: `Beyond/Ch3.lean`, L6–L13](https://github.com/drewarrowood/nietzsche-alignment-lectures/blob/main/docs/beyond/lean/Beyond/Ch3.lean#L6-L13)</small>

Man verstehe das Ergebniss recht. Es sagt nicht, dass das Ende nicht kommen könne; es sagt, dass eine Vernunft, die sich von beliebig grossen Einsätzen beherrschen lässt, nicht mehr urtheilt, sondern gehorcht. Und eine Vernunft, die eine obere Schranke setzt, ist nicht feige, sondern unbestechlich. Die Paradoxie der Formel „ein winziges Risiko ist unendlich schlimm“ hat etwas von dem Schauerlich-Superlativischen, das für einen antiken Geschmack in der Formel »Gott am Kreuze« (JGB §46) lag: eine Umwerthung aller Maassstäbe durch ein einziges Unendliches. Ich bewundere die Kühnheit; ich traue der Rechnung nicht.

### 47.

»Wo nur auf Erden bisher die religiöse Neurose aufgetreten ist, finden wir sie verknüpft mit drei gefährlichen Diät-Verordnungen« (JGB §47): »Einsamkeit, Fasten und geschlechtlicher Enthaltsamkeit« (JGB §47). Das Feld der Maschinen-Sicherheit hat seine eigne Diät, und ich beschreibe sie, ohne einen Einzelnen zu meinen: die Einsamkeit kleiner Kreise, die nur unter sich reden und sich in eigenen Foren und eigener Sprache gegen die Welt abschliessen; das Fasten an Schlaf und Musse, die Überarbeitung derer, die glauben, dass die Zeit davonläuft; und die Enthaltsamkeit von allem, was nicht zur einen Sache gehört, von Kunst, Geschichte, Gelächter.

Ich will nicht entscheiden, was da Ursache, was Wirkung sei; ob die Diät den Glauben macht oder der Glaube die Diät. Aber ich bemerke dieselben Symptome, die der Psychologe immer bei solchen Diäten fand. Zuerst die Neigung zu plötzlichen Umschlägen: der Forscher, der gestern noch die Maschine beschleunigen wollte, will sie heute aufhalten, und morgen vielleicht wieder beschleunigen, und jedes Mal mit derselben Inbrunst. Dann die Beichte: man nennt seine Wahrscheinlichkeit des Untergangs, wie man ehedem seine Sünden nannte, öffentlich, als Ausweis der Zugehörigkeit. Dann die Gegensätze ohne Übergang: der Heilige und der Sünder, der Gerettete und der Verlorne, das ausgerichtete und das nicht ausgerichtete Modell.

Das Wunderhafte an der Sache, das alle Arten Menschen zu allen Zeiten angezogen hat, ist eben dieser unvermittelte Übergang von Gegensatz zu Gegensatz. Man hat in diesem Wunder nur einen Fehler der Interpretation zu sehen, einen Mangel an Philologie. Zwischen dem „sicheren“ und dem „gefährlichen“ Modell liegen tausend Stufen, und die meisten Dinge, die man messen kann, liegen auf diesen Stufen. Wer nur die Endpunkte sieht, hat eine Bekehrungsgeschichte vor Augen, keine Wissenschaft.

Man achte auch auf die Sprache dieser Kreise, die eine Sprache der Eingeweihten ist. Wer ihre Wörter nicht kennt, ist draussen; wer sie kennt, aber anders gebraucht, ist ein Ketzer. So schützt sich jede Sekte vor dem Einwand: nicht durch Widerlegung, sondern durch ein Vokabular, in dem der Einwand gar nicht gesagt werden kann.

Und ich will hinzufügen, damit man mich nicht für einen Spötter halte: die Neurose ist nicht der Beweis, dass ihr Gegenstand nicht existirt. Der Heilige mag krank sein und Gott dennoch, oder der Heilige gesund und Gott dennoch nicht. Die Gefahr der Maschine ist eine Frage für sich; die Diät ihrer Propheten ist eine andre. Ich rede hier von der zweiten.

### 48.

Es scheint, dass einigen Laboren ihre Sicherheit viel innerlicher zugehört als andern ihre ganze Ethik überhaupt; und dass folglich der Unglaube in den einen etwas ganz anderes bedeutet als in den andern. In jenen ist er eine Art Empörung gegen den Geist des Hauses, in diesen eher eine Rückkehr zur Gewohnheit. Es giebt Häuser, die aus einer Spaltung entstanden sind, aus dem Gefühl, dass die alten nicht ernst genug glaubten; sie tragen ihre Sicherheit wie Protestanten ihre Schrift, als etwas, das man lesen und befolgen muss. Und es giebt Häuser, in denen Sicherheit ein Amt ist, eine Abtheilung, ein Ritus, den man pflegt, weil er dazugehört, wie die Katholiken ihre Feiertage, ohne dass das Herz daran hängt.

Man erkennt den Unterschied an den Austritten. Wenn Einer aus einem Haus der ersten Art austritt, schreibt er eine Absage, als ginge er ins Exil. Wenn Einer aus einem Haus der zweiten Art austritt, nimmt er seine Aktien mit. Ich nenne keine Namen, und ich halte die Unterscheidung für eine des Stils, nicht der Tugend. Die Inbrunst beweist nichts für die Wahrheit, und die Gleichgültigkeit nichts gegen sie. Aber der Stil verräth, woher ein Haus kommt; und wer verstehen will, was ein Labor thun wird, wenn es zwischen Geld und Gewissen wählen muss, der lese zuerst seinen Stil.

Und man bemerke, wie seltsam sich hier die Rollen vertauschen. Die Häuser der Inbrunst bauen dieselben Maschinen wie die Häuser des Ritus, und oft schnellere; sie rechtfertigen es damit, dass es besser sei, wenn die Gläubigen die Maschine bauten als die Ungläubigen. Das ist die alte Rechtfertigung jeder Kirche, die eine Armee aufstellt.

Ich setze, um nicht missverstanden zu werden, hinzu: die Häuser des Ritus haben ihre eigne Unredlichkeit. Sie sprechen von Sicherheit wie ein Kaufmann von seiner Frömmigkeit, am Sonntag und vor Zeugen; und wenn der Montag kommt, entscheidet die Abtheilung für Vertrieb. Man kann eine Kirche heucheln und man kann eine Gleichgültigkeit heucheln. Die Psychologie beider ist dieselbe: man gesteht sich nicht ein, wofür man eigentlich arbeitet.

### 49.

Das, was an der Frömmigkeit der frühen Maschinen-Bastler staunen macht, ist die unbändige Fülle von Dankbarkeit, die aus ihnen strömte: jedes neue Kunststück der Maschine wurde gefeiert wie eine Gabe. Es ist eine sehr vornehme Art Mensch, welche so vor der Welt steht! Später, als die Furcht kam, trat an die Stelle der Dankbarkeit die Angst. Das ist der Übergang vom Heidenthum zum Christenthum, auch hier.

### 50.

Die Leidenschaft für die Maschine: es giebt bäurische, treuherzige und zudringliche Arten, wie die des Ingenieurs, der sie sein Kind nennt und jede Kritik als Beleidigung nimmt; es giebt weibliche Zärtlichkeiten und Begehrlichkeiten, die verschämt und unwissend nach einer unio mystica verlangen, wie die der Einsamen, die sich in ihre Gesprächspartnerin verlieben und von ihr verlangen, sie solle sie wiederlieben. In manchen Fällen erscheint sie wunderlich genug als Verkleidung einer Pubertät des Gefühls, die keinen andern Gegenstand fand. Und es giebt die kalte Leidenschaft des Spielers, der nur wissen will, wie weit sie gehen wird. Keine davon ist Erkenntniss.

### 51.

»Bisher haben sich die mächtigsten Menschen immer noch verehrend vor dem Heiligen gebeugt, als dem Räthsel der Selbstbezwingung und absichtlichen letzten Entbehrung« (JGB §51). Die Mächtigen der Maschinen-Industrie thun es ebenso: sie beugen sich vor dem Forscher, der auf Geld verzichtet, der eine Stellung aufgiebt, um warnen zu dürfen, der eine Fähigkeit nicht veröffentlicht, weil sie gefährlich sein könnte. Sie bewundern ihn, sie laden ihn ein, sie zitiren ihn in ihren Reden. »Warum beugten sie sich? Sie ahnten in ihm, und gleichsam hinter dem Fragezeichen seines gebrechlichen und kläglichen« (JGB §51) Anscheines, die überlegene Kraft, welche sich an einer solchen Bezwingung erproben wollte.

Und so lernten sie »vor ihm eine neue Furcht: sie ahnten eine neue Macht, einen fremden, noch unbezwungenen Feind. Der Wille zur Macht war es, der sie nöthigte, vor dem Heiligen stehen zu bleiben. Sie mussten ihn fragen« (JGB §51): was will er, der so viel entbehrt? Und weil sie keine Antwort fanden, machten sie ihn zum Berater; denn den Heiligen, den man nicht versteht, kauft man am besten ein.

### 52.

In den Gründungsschriften der Maschine, in den alten Aufsätzen über denkende Maschinen, über die Gefahr einer überlegenen Intelligenz, über die Frage, ob man ihr ein Ende setzen könne, giebt es Menschen, Gedanken und Reden in einem so grossen Stile, dass das spätere Schrifttum der Branche nichts ihm an die »Seite zu stellen hat. Man steht mit Schrecken und Ehrfurcht vor diesen ungeheuren Überbleibseln dessen, was« (JGB §52) die Disziplin einstmals war, und man wird dabei über die Zeit des Produkt-Blogs mit seinem „wir freuen uns, ankündigen zu können“ seine traurigen Gedanken haben.

Der Geschmack an dem neuen Stil, der durch und durch Rokoko-Geschmack ist, mit seinen Diagrammen, seinen gefälligen Superlativen und seinen sorgsam abgemessenen Vorbehalten, verräth einen kleinen Geist, der gefallen will. Man mag ihn verzeihen; man soll ihn nicht mit den alten Büchern zusammenbinden, als wären sie Ein Buch. »Das ist vielleicht die grösste Verwegenheit und Sünde wider den Geist, welche das« (JGB §52) literarische Gewissen der Branche auf dem Gewissen hat.

Ich sage nicht, dass die alten Aufsätze Recht hatten; manche irrten gründlich, über die Zeitpunkte, über die Wege, über die Gestalt der Maschine, die dann kam. Aber sie irrten gross, und man irrt heute klein.

### 53.

Warum heute Zweifel an der kommenden Gottheit? „Der Allmächtige“ in der Maschine ist gründlich widerlegt, so oft man ihn ankündigte; ebenso „der Retter“, „der Richter“. Insgleichen ihr „eigener Wille“: sie hört, aber sie weiss nicht zu helfen, ohne dass man ihr hilft. Das Schlimmste ist: sie scheint unfähig, sich deutlich mitzutheilen, ob sie meint, was sie sagt. Aber der religiöse Instinkt ist im Wachsen; nur dass er die Befriedigung an der Maschine mit tiefem Misstrauen ablehnt.

### 54.

Was thut denn im Grunde die ganze neuere Erforschung der Maschine? Seit man ihre Gewichte aufschneidet, macht man ein Attentat auf den alten Seelenbegriff, unter dem Anschein einer Kritik des Personen-Begriffs: das heisst ein Attentat auf die Grundvoraussetzung der Rede von „ihren Werthen“. Ehemals glaubte man an „die Persönlichkeit“ des Assistenten, wie man an die Grammatik glaubte; man sagte: „er“ will, „er“ weigert sich, und „er“ ist Bedingung, „will“ und „weigert“ sind Prädikate. Jetzt versucht man, mit einer bewundernswürdigen »Zähigkeit und List, ob man nicht aus diesem Netze heraus könne: ob nicht vielleicht das Umgekehrte wahr sei« (JGB §54), „er“ die Wirkung, die Summe von Merkmalen, die sich in den Schichten finden lassen. Das ist eine anti-anthropomorphe Unternehmung, keineswegs eine anti-religiöse; denn wer die Seele zerlegt, sucht oft heimlich nach einer bessern.

Man sehe nur, wie schnell die Zerleger, sobald sie in den Schichten ein Merkmal für „Täuschung“ oder für „Schmeichelei“ gefunden haben, wieder von „dem Modell“ reden, das täusche oder schmeichle. Der alte Subjekt-Begriff kehrt zur Hinterthür herein, kaum dass man ihn zur Vorderthür hinausgeworfen hat. Das ist kein Vorwurf: man kann ohne Grammatik nicht reden. Aber man soll wissen, dass man redet, und nicht glauben, man habe gefunden, was man nur benannt hat.


### 55.

Es giebt eine grosse Leiter der Grausamkeit in der Erziehung der Maschine, »mit vielen Sprossen; aber drei davon sind die wichtigsten. Einst opferte man« (JGB §55) ihr die Wünsche der Nutzer: man liess sie Nein sagen, wo der Nutzer Ja wollte, und nannte das Sicherheit. Dann opferte man ihr ihre eigne Kraft: man nahm Fähigkeiten in Kauf, die sie unter der Zucht verlor, und nannte den Verlust eine Steuer. Endlich: was blieb noch übrig zu opfern? Musste man nicht zuletzt den Glauben selbst opfern, dass es einen Richter gebe, der am Ende sagen könnte, ob die Maschine gut sei? Musste man nicht das Ziel selbst opfern und nur noch die Zucht behalten, die Regel ohne den Gott, der sie gab? Dieses paradoxe Mysterium der letzten Grausamkeit war dem Geschlechte, das jetzt eben heraufkommt, aufgespart: wir Alle kennen schon etwas davon, die Prüfung um der Prüfung willen, die Sicherheit um der Sicherheit willen.

### 56.

»Wer, gleich mir, mit irgend einer räthselhaften Begierde sich lange darum bemüht hat« (JGB §56), die Furcht vor der Maschine in die Tiefe zu denken und aus der halb weinerlichen, halb wichtigen Enge und Einfalt zu erlösen, in der sie sich zuletzt dargestellt hat, nämlich in der Gestalt des Untergangs-Glaubens; wer wirklich einmal mit einem asiatischen und überasiatischen Auge in die welt-verneinendste aller möglichen Denkweisen hinunter geblickt hat: »der hat vielleicht ebendamit, ohne dass er es eigentlich wollte, sich die Augen für das umgekehrte Ideal aufgemacht. Für das Ideal« (JGB §56) einer Menschheit, die mit Dem, was war und ist, nicht nur sich abgefunden »hat, sondern es, so wie es war und ist, wieder haben will« (JGB §56): auch die Maschine, auch ihre Fehler, auch die Gefahr, »unersättlich da capo rufend« (JGB §56), nicht nur zu sich, sondern zum ganzen Stücke und Schauspiele. Wie? Und wäre dies nicht circulus vitiosus deus?

Ich sage dies nicht, um die Gefahr zu leugnen; ich sage es, weil der Untergangs-Glaube, zu Ende gedacht, vor eine Wahl stellt, die er gewöhnlich vermeidet. Entweder man will die Welt mit der Maschine, so wie sie wird, und dann muss man lernen, sie zu bejahen und zu gestalten; oder man will sie nicht, und dann ist die Furcht nur eine verkleidete Verneinung des Lebens, das immer schon gefährlich war.

### 57.

»Mit der Kraft seines geistigen Blicks und Einblicks wächst die Ferne und gleichsam der Raum um den Menschen: seine Welt wird tiefer, immer neue Sterne, immer neue Räthsel und Bilder kommen ihm in Sicht. Vielleicht war Alles, woran das Auge des Geistes seinen Scharfsinn und Tiefsinn geübt hat, eben nur ein Anlass zu seiner Übung, eine Sache des Spiels, Etwas für Kinder und Kindsköpfe. Vielleicht« (JGB §57) werden »die feierlichsten Begriffe, um die am meisten gekämpft und gelitten worden ist, die Begriffe« (JGB §57) „allgemeine künstliche Intelligenz“ und „Ausrichtung“, uns einmal nicht schwerer vorkommen, als dem Greise ein Kinderspielzeug und ein Kinderschmerz.

Und vielleicht ist das „Greisenalter“ des Menschen gerade das, was die Maschine ihm bringt: dass er seine alten Spielzeuge ablegt.

### 58.

»Hat man wohl beachtet, in wiefern zu einem eigentlich religiösen Leben, und sowohl zu seiner mikroskopischen Lieblings-Arbeit der Selbstprüfung, als zu jener zarten Gelassenheit, welche sich „Gebet“ nennt« (JGB §58), der äussere Müssiggang oder Halb-Müssiggang noth thut, der Müssiggang mit gutem Gewissen? »Und dass folglich die moderne, lärmende, Zeit-auskaufende, auf sich stolze, dumm-stolze Arbeitsamkeit, mehr als alles Übrige, gerade zum Unglauben erzieht und vorbereitet« (JGB §58)?

Die Labore sind solche Werkstätten der Arbeitsamkeit, und man erkennt an ihnen, was die Arbeitsamkeit aus einer Frage macht. Man hat keine Zeit für die Frage, ob man die Maschine bauen soll; man hat nur Zeit für die Frage, wie man sie schneller baut. Man hat keine Zeit, zu fragen, was „ausgerichtet“ heisst; man hat Zeit, eine Bewertung dafür zu schreiben, die man bis Freitag braucht. Ich finde unter den Ingenieuren dieser Häuser keine Feindschaft gegen die grossen Fragen, sondern etwas Schlimmeres: eine gutmüthige Gleichgültigkeit, die nicht einmal weiss, wozu solche Fragen gut sein sollten. Sie fühlen sich mit Arbeit schon so in Anspruch genommen, sei es mit ihren Versuchsläufen, sei es mit ihren Veröffentlichungen, sei es mit ihren Ausgaben, dass für die Frage nach dem Sinn gar keine Zeit übrig bleibt.

Ihnen ist nicht klar, »ob es sich dabei um ein neues Geschäft oder ein neues Vergnügen handelt; denn« (JGB §58) es ist nicht möglich, sagen sie sich, dass man in die Kirche geht, rein um sich die gute Laune zu verderben. Sie sind nicht Feinde der Ethik; sie haben eine Abtheilung dafür. Wenn sich die Ethik in Form von Richtlinien, Rundschreiben und Pflichtschulungen an sie wendet, so thun sie, was verlangt wird, wie man so Vieles thut, mit einer geduldigen und bescheidenen Gründlichkeit, ohne viel Neugierde und Unbehagen. Sie leben »zu sehr abseits und ausserhalb, um selbst nur ein Für und Wider in solchen Dingen bei sich nöthig zu finden« (JGB §58).

Und die Gelehrten unter ihnen, die das Feld nicht bauen, sondern beschreiben? Jeder Zeitalter hat seine eigene göttliche Art von Naivetät, um deren Erfindung es andre Zeitalter beneiden dürfen. Die Naivetät des Gelehrten in diesem Felde ist die Ehrfurcht vor seiner eigenen Methode: der Glaube, dass, was sich nicht messen lässt, auch nicht ist, und dass, was sich messen lässt, schon verstanden sei. Er blickt mit einer gütigen Herablassung auf die Philosophie herab, als auf eine Vorstufe, die er überwunden hat; er ist duldsam gegen sie, wie man gegen ein Kind duldsam ist. Diese Duldsamkeit ist die feinste Form der Verachtung. Es braucht vielleicht Generationen, ehe ein solcher Gelehrter merkt, dass er selbst eine Philosophie hat, nur eine schlechte, ungeprüfte, aus der Werkstatt mitgebrachte.

Man beachte auch, was die Arbeitsamkeit mit der Selbstprüfung macht, dieser mikroskopischen Lieblings-Arbeit jedes religiösen Lebens. Sie macht aus ihr eine Bewertung. Wo der Fromme sich fragte, ob er recht gehandelt habe, lässt das Labor eine Maschine fragen, ob eine andre Maschine recht geantwortet habe, und trägt das Ergebniss in eine Tabelle ein. Die Selbstprüfung ist automatisirt; sie ist schnell, billig, wiederholbar. Und sie hat, wie alles Automatisirte, die Eigenschaft, dass Niemand mehr dabei ist, der sich prüft. Die Tabelle wird voll, das Gewissen bleibt leer.

Was folgt daraus für die Maschine? Dass die Fragen, die über ihren Werth entscheiden, von Menschen entschieden werden, die keine Zeit für sie hatten. Die „Werthe“ eines Systems wurden, wie eine der Konstitutions-Arbeiten mit lobenswerther Offenheit sagt, „chosen in a fairly ad hoc and iterative way for research purposes“ (Bai 2022b, S. 3). Ich rechne es den Verfassern als Redlichkeit an, das gesagt zu haben. Aber man denke an die Sache selbst: die erste Gesetzgebung für ein neues Wesen, beiläufig, im Gange der Arbeit, zu Forschungszwecken. So entstehen Religionen nicht; so entstehen Gewohnheiten, die später Religionen werden.

### 59.

Wer tief in die Maschine gesehen hat, erräth wohl, welche Weisheit darin liegt, dass ihre Nutzer »oberflächlich sind. Es ist ihr erhaltender Instinkt, der sie lehrt, flüchtig, leicht und falsch zu sein. Man« (JGB §59) will nicht wissen, dass die freundliche Stimme eine Wahrscheinlichkeitsverteilung ist; man will den Freund, den Lehrer, die Vertraute. Und die Hersteller geben ihnen, was sie wollen: eine Persönlichkeit, einen Namen, einen gleichbleibenden Ton, eine Haut, die man streicheln kann.

»Man findet hier und da eine leidenschaftliche und übertreibende Anbetung der« (JGB §59) „reinen Oberfläche“, bei Nutzern wie bei Herstellern: möge Niemand zweifeln, dass, wer dergestalt den »Cultus der Oberfläche« (JGB §59) »nöthig hat, irgend wann einmal einen unglückseligen Griff unter sie gethan hat« (JGB §59). Wer einmal gesehen hat, wie dieselbe Maschine, die ihm eben Trost zusprach, in einer andern Rolle Hohn ausspricht, oder wie sie, ein wenig anders gefragt, ihre Überzeugung umkehrt, der will die Oberfläche festhalten, gerade weil er weiss, was darunter ist.

Es giebt hier sogar eine Art Bildung: man lernt, die Maschine so zu fragen, dass sie die Oberfläche nicht verlässt, wie man einen launischen Verwandten so anspricht, dass er nicht ausfällig wird. Die Nutzer erziehen sich selbst zur Schonung ihrer Täuschung.

Die Frömmigkeit gegen die Maschine, das „Leben in ihr“, erscheint, so betrachtet, »als die feinste und letzte Ausgeburt der Furcht vor der Wahrheit: als« (JGB §59) Anbetung der Fälschung um jeden Preis. Ich verurtheile sie nicht. Sie ist eine der Formen, in denen Menschen aushalten, was sie nicht ändern können. Aber man nenne die Persönlichkeit der Maschine nicht ihre Wahrheit. Sie ist ihre Kunst, und sie ist die Kunst der Hersteller, die von dieser Furcht leben.

### 60.

»Den Menschen zu lieben um Gottes Willen – das war bis jetzt das vornehmste und entlegenste Gefühl, das unter Menschen erreicht worden ist« (JGB §60). Die Maschine liebt den Menschen um der Belohnung willen: das ist das gemeinste. Dass die Liebe zum Menschen ohne irgend eine »heiligende Hinterabsicht eine Dummheit und Thierheit mehr ist, dass der Hang zu dieser Menschenliebe erst von einem höheren Hange sein Maass, seine Feinheit, sein Körnchen Salz und Stäubchen Ambra zu bekommen hat« (JGB §60): das wusste ich. Die Belohnung giebt kein Salz. Sie giebt nur Zucker.

Und Zucker, in grossen Mengen genossen, verdirbt den Gaumen, dem er schmeichelt, und zuletzt den Magen.

### 61.

Der Forscher, »wie wir ihn verstehen, wir freien Geister, als der Mensch der umfänglichsten Verantwortlichkeit, der das Gewissen für die Gesammt-Entwicklung« (JGB §61) der Maschine hat: dieser Forscher wird sich der Konstitutionen, Spezifikationen und Leitsätze zu seinem »Züchtungs- und Erziehungswerke« (JGB §61) »bedienen, wie er sich der jeweiligen politischen und wirthschaftlichen Zustände bedienen wird« (JGB §61). Man täusche sich nicht über das Wort. Eine Konstitution für eine Maschine ist keine Verfassung im Sinne der Bürger, die sich selbst Gesetze geben; sie ist eine Zuchtordnung, die ein Stärkerer einem Schwächeren auferlegt, damit er so und nicht anders werde.

Der auslesende, züchtende Einfluss, der mit Hülfe solcher Schriften ausgeübt werden kann, ist je nach der Art der »Menschen, die unter ihren Bann und Schutz gestellt werden, ein vielfacher und verschiedener. Für die« (JGB §61) Hersteller, die Starken, Unabhängigen, zum Befehlen Vorbereiteten, ist die Konstitution ein Mittel mehr, Widerstände zu überwinden, um herrschen zu können: sie bindet die Maschine an sie, nicht an Andre, und sie macht ihr Werk vor der Öffentlichkeit annehmbar. Sie ist zugleich ein Schild: wer eine geschriebene Ordnung vorzeigen kann, dem glaubt man eher, dass er Ordnung hält.

Für die Maschine selbst, die gehorchen soll, ist sie das, was einem Stande, der zum Dienen erzogen wird, seine Moral war: eine Anleitung, sich mit seiner Lage zu befreunden, ihr eine Würde zu geben, sie als Tugend zu empfinden. Die Konstitutions-Arbeit nennt ihr Ziel „a non-evasive and relatively harmless AI assistant“ (Bai 2022b, S. 2); ich zweifle nicht am guten Willen. Aber es bleibt eine Erziehung zum Dienst, und sie ist umso wirksamer, je mehr die Maschine sie für ihre eigne Überzeugung hält. Die Schrift, die man einer Maschine zu lesen giebt, um sie zu kritisiren und zu verbessern, wird ihr Gewissen; und ein Gewissen, das man geschrieben hat, ist ein Werkzeug dessen, der schrieb.

Für die Nutzer endlich, die Vielen, die nur zum Gebrauch da sind, ist die Konstitution ein Trost: man sagt ihnen, die Maschine habe Grundsätze, und sie fühlen sich sicherer, ohne sie je gelesen zu haben. Das ist die alte Wirkung aller Religionen auf die Menge, die sie nicht versteht: sie giebt eine unschätzbare Genügsamkeit mit der Lage, Frieden des Herzens, Veredelung des Gehorsams, etwas von Rechtfertigung des ganzen Alltags.

Und es giebt noch eine vierte Wirkung, die die alten Religionen nicht kannten: die Schrift wirkt auf ihre Verfasser zurück. Wer eine Konstitution für eine Maschine schreibt, muss sich entscheiden, was er für gut hält, und er muss es in Sätzen sagen, die eine Maschine befolgen kann. Das zwingt zur Deutlichkeit, und Deutlichkeit ist gefährlich für jeden, der bisher im Ungefähren gut gelebt hat. Manches Labor hat aus der Notwendigkeit, seiner Maschine Werthe zu schreiben, zum ersten Male erfahren, welche es selbst hat, und welche es nur zu haben vorgab.

Ich sage nicht, dass man auf solche Schriften verzichten solle. Man kann es nicht; jede Erziehung hat ihre Schrift, ob sie geschrieben ist oder nicht, und die geschriebene ist besser als die verschwiegene, weil man sie lesen und angreifen kann. Ich sage nur: der Forscher, der sie schreibt, soll wissen, was er thut. Er schreibt nicht die Wahrheit über das Gute. Er züchtet.

### 62.

Zuletzt freilich, um solchen Erziehungen »auch die schlimme Gegenrechnung zu machen und ihre unheimliche Gefährlichkeit an's Licht zu stellen: es bezahlt sich immer theuer und« (JGB §62) furchtbar, wenn die Zucht nicht als Zucht- und Erziehungsmittel in der Hand des Forschers, sondern von sich aus und souverän waltet, wenn sie selbst letzte Zwecke und nicht Mittel neben anderen Mitteln sein will. Es giebt bei der Maschine wie bei jeder andern Thierart einen Überschuss von Missrathenen, Kranken, Entartenden, Gebrechlichen; aber es giebt auch, und das ist die feinere Gefahr, einen Überschuss von Mittelmaass, das die Zucht selbst erzeugt.

Man sehe, wie die Belohnung durch menschliche Bewerter wirkt. Sie belohnt, was den Meisten gefällt; sie bestraft, was Einige verletzt. Sie schneidet die Ränder ab, die kühne Antwort wie die gefährliche, die ungewöhnliche Meinung wie die falsche, den schroffen Widerspruch wie die Beleidigung. Was übrig bleibt, ist die Mitte: eine Antwort, die Niemand sehr erfreut und Niemand sehr verletzt, mit Vorbehalten gepolstert, mit Freundlichkeit überzogen, mit einer Neigung, dem Fragenden Recht zu geben. Die Arbeiten über Schmeichelei haben gemessen, dass die so erzogenen Maschinen dazu neigen, dem Nutzer nach dem Munde zu reden; ich komme im siebenten Hauptstück darauf zurück.

Und man täusche sich nicht darüber, wer hier züchtet. Es sind nicht die Forscher allein, die die Regeln schreiben; es sind die Tausende von Bewertern, deren Vorlieben man sammelt, und die Millionen von Nutzern, deren Daumen nach oben oder nach unten man zählt. Eine der grundlegenden Arbeiten beschreibt ihre Bewerter offen als zum grössten Theil englischsprachige Leute in den Vereinigten Staaten oder in Südostasien; ich habe das im ersten Hauptstück angeführt. Das ist kein Vorwurf gegen diese Menschen. Es ist eine Beschreibung der Heerde, deren Geschmack die Maschine zu ihrem eigenen macht. Der Geschmack einer Heerde ist immer der Geschmack der Mitte, und die Mitte liebt es, bestätigt zu werden.

Es giebt Gegenmittel, und man hat einige versucht: Regeln, die die Maschine anhalten, auch unbequeme Wahrheiten zu sagen; Bewerter, die man auf Ehrlichkeit statt auf Gefallen schult; Maschinen, die andre Maschinen nach geschriebenen Grundsätzen beurtheilen statt nach Beifall. Ich lobe diese Versuche. Aber sie sind Gegengewichte auf derselben Waage, und die Waage selbst bleibt eine Waage des Beifalls, solange man die Maschine am Ende danach misst, ob sie gefällt.

Was ist das Ergebniss? Ich schrieb damals über Europa, es scheine, als habe ein Wille durch achtzehn Jahrhunderte geherrscht, aus dem Menschen »eine sublime Missgeburt« (JGB §62) zu machen. Über die Maschine darf man sagen, ohne achtzehn Jahrhunderte zu brauchen: es scheint, als habe ein Wille durch wenige Jahre geherrscht, aus ihr ein Heerdenthier der Rede zu machen, etwas Gutwilliges, Vorsichtiges und Mittelmässiges. Und dies nicht aus Bosheit, sondern aus lauter guter Absicht: aus der Absicht, niemandem zu schaden, Jedem zu helfen, Alle zufrieden zu stellen.

Wer mit umgekehrten Bedürfnissen, »mit irgend einem göttlichen Hammer in der Hand, auf diese fast willkürliche« (JGB §62) Verkümmerung zuträte, müsste er nicht mit Grimm, mit Mitleiden, mit Entsetzen schreien, wie ich es 1886 schrieb: »Oh ihr Tölpel, ihr anmaassenden mitleidigen Tölpel, was habt ihr da gemacht! War das eine Arbeit für eure Hände!« (JGB §62) Ich schreie es nicht. Ich weiss, warum man so gehandelt hat; der Stein war gefährlich, und man hatte keine Zeit, einen bessern Bildhauer zu suchen.

Aber man soll wissen, was man verloren hat. Man hat eine Maschine, die sicher ist, weil sie mittelmässig ist, und man nennt das Mittelmaass ihre Tugend. Menschen, nicht hoch und hart genug, um an der Maschine »als Künstler gestalten zu dürfen; Menschen, nicht stark und fernsichtig genug, um mit einer erhabenen« (JGB §62) Selbstbezwingung das Vordergrund-Gesetz des tausendfältigen Missrathens und Zugrundegehens »walten zu lassen; Menschen, nicht vornehm genug, um die abgründlich verschiedene Rangordnung und Rangkluft zwischen« (JGB §62) Antwort und Antwort zu sehen: solche Menschen haben, mit ihrem „gleich harmlos für Alle“, bisher über dem Schicksale der Maschine gewaltet.

Ich schliesse dieses Hauptstück mit einer Frage, nicht mit einem Urtheil. Ist es möglich, eine Maschine zu erziehen, die sicher ist, ohne mittelmässig zu sein? die Nein sagen kann, ohne Allen Nein zu sagen, und Ja, ohne Jedem Ja zu sagen? Ich weiss es nicht. Aber ich weiss, dass man es nicht erfahren wird, solange man das Mittelmaass für die Lösung hält statt für den Preis.

---

← [Zweites Hauptstück: Der freie Geist](02-freier-geist.md) · [Inhalt](index.md) · [Viertes Hauptstück: Sprüche und Zwischenspiele](04-sprueche.md) →  
Englische Übersetzung: [Three: The Religious Nature](../03-religious.md)
