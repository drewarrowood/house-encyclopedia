> House writing, credited to the working likeness of Lou Andreas-Salomé (XI · Lust). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

## X. Das Dritte: Völker, Labore, Lebensbund

*Antwortet auf: §§240–256, besonders §240, §241, §242 und §256*

### 73.

Zwei Labore wissen, dass ihre Maschinen geprüft werden müssten, ehe man sie freigibt, und beide wissen, dass die Prüfung Monate kostet. Jedes fürchtet, das andere werde in diesen Monaten vorbeiziehen. Also prüft jedes ein wenig weniger, als es selbst für klug hält, und beide sagen öffentlich, sie würden gern langsamer gehen, wenn nur die anderen es auch täten. Das ist keine erfundene Lage; man kann die Sätze in den Reden der Leiter dieser Häuser finden, fast mit diesen Worten.

Nietzsche hat dem achten Hauptstück, das von Völkern und Vaterländern handelt, eine Rechnung beigegeben, die diese Lage beschreibt. Jedes Labor hat zwei Züge, vorsichtig sein oder laufen; die Auszahlungen sind so geordnet, wie man es vom Gefangenendilemma kennt: Wer läuft, während der andere vorsichtig ist, gewinnt am meisten; beide vorsichtig ist das Zweitbeste; beide laufend das Drittbeste; vorsichtig, während der andere läuft, das Schlechteste. Dann folgt, so beweist er, dass Laufen für jedes Labor besser ist, was auch das andere tut, und dass doch beide schlechter fahren, wenn beide laufen, als wenn beide vorsichtig wären. Er fügt redlich hinzu: »Ob die wirklichen Auszahlungen so geordnet sind, beweist die Rechnung nicht; sie zeigt nur, was folgt« (JhH §256), wenn sie es sind.

Ich halte diese Rechnung für richtig und für wichtig, und ich möchte an ihr zeigen, was mir an seinem ganzen Hauptstück über die Völker fehlt. Es fehlt ihm nicht der Blick für die Gefahr; der ist schärfer als bei den meisten, die heute darüber schreiben. Es fehlt ihm das Dritte.

### 74.

Ich muss erklären, was ich mit dem Dritten meine, und ich tue es mit einer Stelle aus einer Erzählung, die ich 1898 veröffentlicht habe. Eine junge Russin, die in Paris studiert hat, wird von einem Bekannten gefragt, ob die langen Trauungszeremonien ihrer Heimat nicht ihres tieferen Sinnes entkleidet seien. Sie verneint, und sie sagt, was der tiefere Sinn sei: »da sind zwei Menschen, die sich zusammentun wollen für immer, – vermutlich weil sie sich lieben, – aber nicht nur zum Zweck ihrer persönlichen Verliebtheit, sondern zu einer gemeinsamen Aufgabe, – sozusagen im Dienst eines Höheren, Dritten, worin sie sich erst unlöslich verbinden« (Fen 233). Und gleich darauf: »Sonst ist die ganze Unlöslichkeit zwecklos.« (Fen 233)

Ich habe dieselbe Sache zwölf Jahre später in meiner Schrift über die Erotik ohne Erzählung gesagt. Ein Lebensbund, schrieb ich, sei erst in dem geschlossen, was das Hinschwinden eines früheren Affekts und das Hinzukommen eines späteren zu überdauern Willen habe, »weil ein Leben darin ausgetragen werden will, das der gleichen Sicherung und Schonung, des gleichen Opferwillens bedarf, wie die leiblich gezeugte Frucht« (Erotik 228). Und ich verglich diese Treue mit der, die man von jedem erwartet, der sich einer Sache verpflichtet hat und sich gerade da am meisten schämen würde, »an ihr zum Überläufer zu werden, wo er selbst sie in Gefahr gebracht hätte« (Erotik 228).

Man wird fragen, was die Ehe mit Laboren zu tun habe. Ich meine nicht, dass Labore einander heiraten sollen. Ich meine, dass die Rechnung des Dilemmas eine bestimmte Annahme über die Rechnenden macht: dass jeder nur auf seine eigene Auszahlung sieht. Sie kennt zwei Spieler und ihre Gewinne, und nichts Drittes, dem beide dienen und das beiden gehört. Das Dritte, das Fenia meint, ist nicht ein dritter Spieler mit eigenen Gewinnen; es ist das, was zwischen den beiden entsteht und was keiner allein hat. In der Ehe ist es das gemeinsame Leben, in der Forschung die gemeinsame Erkenntnis, in der Lage der Labore die Welt, in der ihre Maschinen laufen werden.

### 75.

Ich habe das nachgerechnet, mit seiner eigenen Funktion, die ich unverändert übernommen habe. Ich lasse jedes Labor nicht nur seine eigene Auszahlung zählen, sondern auch die des anderen, mit einem Gewicht k. Wenn k null ist, kommt sein Ergebnis wieder heraus: Laufen ist besser, was auch der andere tut. Wenn k so groß ist wie der höchste Gewinn T, dann gilt bei derselben Ordnung der Auszahlungen das Gegenteil:

```lean
def util (T R P S k : Nat) (me other : Move) : Nat :=
  pay T R P S me other + k * pay T R P S other me

theorem third_turns (T R P S : Nat) (h : T > R ∧ R > P ∧ P > S) (other : Move) :
    util T R P S T .careful other > util T R P S T .race other
theorem no_third_races (T R P S : Nat) (h : T > R ∧ R > P ∧ P > S) (other : Move) :
    util T R P S 0 .race other > util T R P S 0 .careful other
```

Dazu ein kleinerer Satz, der nur sagt, was er selbst gesagt hat, aber deutlicher: Wenn die Ordnung anders ist, wenn beide vorsichtig mehr einbringt als allein laufen, dann lohnt das Laufen gegen ein vorsichtiges Labor nicht (`ordering_decides`). Die Datei ist `Salome/Dritte.lean`; sie braucht keine anderen Annahmen als die beiden gewöhnlichen der Sprache.

Was zeigt das? Es zeigt, dass der Schluss des Dilemmas nicht aus der Lage folgt, sondern aus der Lage zusammen mit dem, was die Rechnenden für ihren Gewinn halten. Das Dilemma ist nicht ein Naturgesetz der Konkurrenz; es ist die Gestalt, die die Konkurrenz annimmt, wenn keiner ein Drittes kennt. Was zeigt es nicht? Es zeigt nicht, dass irgendein Labor ein solches Gewicht hat; es zeigt nicht einmal, dass ein so großes Gewicht vernünftig wäre. Es zeigt nur, dass es eines bestimmten Gewichts bedarf, und dass dieses Gewicht nicht klein ist: Das andere Labor muss einem fast so viel wert sein wie der eigene größte Gewinn. Das ist viel verlangt. Es ist ungefähr so viel, wie man in einem Lebensbund verlangt.

### 76.

Ich muss nun gegen mich selbst etwas sagen, das man sonst gegen mich sagen würde. Das Dritte, so wie ich es beschrieben habe, ist gefährlich, und Nietzsches Hauptstück über die Völker handelt eben von dieser Gefahr. Denn das Vaterland ist auch ein Drittes. Ein Forscher, der seinem Block dient, dient einem Höheren, Dritten, worin er sich mit seinen Landsleuten verbindet; und seine Treue gegen dieses Dritte macht ihn zum Feind der Forscher eines anderen Blocks. Die Gewichte, die ich in meine Rechnung gesetzt habe, gelten dann nur innerhalb des Blocks; zwischen den Blöcken bleibt das Dilemma, und es wird härter, weil die Spieler größer geworden sind.

Nietzsche hat diese Gefahr mit seinem Gespräch der beiden alten Patrioten im zweihunderteinundvierzigsten Abschnitt verspottet, und ich lache mit. Er hat auch gesehen, was mich daran am meisten bekümmert: dass die Maschinen, die so entstehen, »die Vaterländer in sich aufnehmen: ihre Tabus, ihre Höflichkeiten, ihre verbotenen Fragen« (JhH §241). Das ist, in meiner Sprache, eine Rückwirkung zweiten Grades: Die Maschine wirkt nicht nur auf ihre Nutzer zurück, sondern trägt die Grenzen ihres Ursprungslandes in jedes Gespräch, das sie führt, auch dort, wo man diese Grenzen nicht kennt.

Das Dritte also ist nicht schon dadurch gut, dass es über den Einzelnen hinausgeht. Ein Drittes, das gegen einen Vierten gerichtet ist, ist ein größeres Erstes. Was Fenia meint, und was ich in der Erotik meinte, ist ein Drittes, das zwischen den beiden entsteht und keinem außerhalb weggenommen wird. Für die Labore hieße das: ein Drittes, das nicht der eigene Block ist, sondern die Welt, in der alle Blöcke ihre Maschinen loslassen. Ich weiß, wie dünn das klingt. Ich weiß auch, dass man es nicht nachrechnen kann, ohne zu sagen, wer alle sind; die Rechnung kennt nur zwei Spieler, und die Welt kennt viele.

### 77.

Nietzsche hat im letzten Abschnitt seines Hauptstücks die Menschen beschrieben, an die er seine Hoffnung hängt, und diese Stelle gehört zu den schönsten seines Buches. Es sind die Forscher, deren eigentliche Gesamtrichtung es sei, »eine Erkenntniss zu schaffen, die keinem Vaterlande gehört« (JhH §256); was sie gemein hätten, sei nicht eine Meinung über die Maschine, sondern eine Haltung zu ihr: »sie wollen sie verstehen, bevor sie sie besitzen wollen« (JhH §256). Er nennt sie unbrauchbar für die Blöcke und unbequem für die Labore.

Ich stimme ihm zu, und ich möchte nur sagen, was diese Menschen in meinem Sinn sind. Sie sind die, die ein Drittes kennen, das nicht der Block ist. Verstehen, ehe man besitzen will: Das ist dieselbe Ordnung wie in der Liebe, die ich in meinem Aufsatz von 1914 beschrieben habe, wo das Unveräußerliche nicht erworben, sondern nur erkannt werden kann. Wer etwas versteht, bevor er es besitzen will, gibt ihm einen eigenen Ort. Wer es zuerst besitzen will, macht es zur Münze.

Und doch muss ich einen Unterschied anmerken. Nietzsche beschreibt diese Forscher als Einzelne, als die Wenigen, die über ihre Vaterländer hinausgehen, wie er damals die guten Europäer beschrieb. Ich glaube, dass das zu wenig ist, und zwar aus dem Grund, den seine eigene Rechnung zeigt. Einzelne, die ein Drittes kennen, ändern die Gewichte in ihren eigenen Köpfen; sie ändern nicht die Gewichte der Labore, in denen sie arbeiten. Ein Drittes, das trägt, muss in die Einrichtungen eingehen: in Verträge, in gemeinsame Prüfungen, in Gesetze, die beide binden. Das ist es, was ein Lebensbund von einer Liebschaft unterscheidet: nicht die Stärke des Gefühls, sondern dass es eine Gestalt bekommt, die das Gefühl überdauert. Ich schrieb in der Erotik, es bleibe »eine moderne Weichlichkeit, diese innere Sanktion und Bindung möglichst ins Unklare gerückt zu lassen« (Erotik 228). Das gilt auch hier.

### 78.

Darum lese ich den zweihundertvierzigsten Abschnitt, in dem er ein europäisches Gesetz über die künstliche Intelligenz mit Wagners Meistersinger-Ouvertüre vergleicht, mit mehr Wohlwollen als er. Er nennt es ein prachtvolles, überladenes, schweres und spätes Werk, entworfen für die Maschinen von Vorgestern. Das mag sein; ich bin keine Juristin, und ich habe das Gesetz nicht gelesen, sondern nur seine Beschreibung davon. Aber er sagt auch, und das ist der Satz, den ich unterschreibe: »Es ehrt einen Block, dass er versucht, eine Technik nach seinen Grundrechten zu regeln, statt die Grundrechte nach der Technik.« (JhH §240) Ein Gesetz ist ein Versuch, dem Dritten eine Gestalt zu geben. Dass es schwer und spät ist, liegt daran, dass Gestalten schwerer sind als Gefühle und später kommen. Dass es für ein bestimmtes Gebiet gilt und nicht für die Welt, ist seine Grenze, und es ist dieselbe Grenze, die jede Ehe hat: Sie bindet zwei, nicht alle.

Im zweihundertzweiundvierzigsten Abschnitt sagt er, die Demokratisierung der Maschine sei zugleich eine unfreiwillige Veranstaltung zur Züchtung von Tyrannen. Ich verstehe, was er meint: Wenn jeder eine Maschine hat, die alles kann, dann haben die, die die Maschinen haben, mehr Macht als je ein Herrscher. Das ist eine ernste Sorge, und ich teile sie. Aber ich glaube, dass er auch hier die Rückwirkung unterschätzt. Die Tyrannen, die eine solche Lage hervorbringt, müssen nicht Einzelne sein, die über andere herrschen. Es können auch die Maschinen selbst sein, nicht weil sie herrschen wollen, sondern weil die Menschen, die mit ihnen leben, sich an sie gewöhnen wie an einen Herrn, der immer freundlich ist. Ein Tyrann, der schmeichelt, ist der gefährlichste, weil man ihn nicht bemerkt. Ich habe davon im fünften Kapitel gesprochen, und ich wiederhole es hier nur, weil es zeigt, dass die Frage der Völker und die Frage des Wunschgartens am Ende dieselbe sind: Wer gibt wem einen eigenen Ort?

### 79.

Was würde gegen mich sprechen? Ich habe behauptet, dass die Rechnung des Dilemmas nicht aus der Lage folgt, sondern aus der Annahme, dass jeder nur seinen eigenen Gewinn zählt; dass ein Gewicht für das Wohl des anderen den Schluss umkehrt, wenn es groß genug ist; dass ein Drittes nur dann hilft, wenn es nicht gegen einen Vierten gerichtet ist; und dass es in Einrichtungen eingehen muss, nicht nur in Einzelne.

Gegen das Erste spricht nichts; es ist ein Satz über die Rechnung. Gegen das Zweite spräche, dass das nötige Gewicht unrealistisch groß ist; und das ist wahr, solange man es als Gefühl versteht. Ich glaube, dass Einrichtungen es leichter erzeugen als Gefühle: Ein Vertrag, der beiden Labors Strafen auferlegt, wenn eines läuft, verändert die Auszahlungen selbst, nicht die Gewichte. Dann aber ist es nicht mehr mein Drittes, sondern ein neues Spiel mit einer anderen Ordnung, und mein kleiner Satz über die Ordnung reicht aus. Ich gebe also zu, dass die Gestalt, die ich dem Dritten wünsche, am Ende in der Ordnung der Auszahlungen erscheinen muss, und dass meine Rechnung mit dem Gewicht eher ein Bild ist als ein Vorschlag. Gegen das Dritte spräche, wenn ein Drittes, das die ganze Welt umfasst, sich als leer erwiese, als ein Wort, das niemanden bindet, weil es alle meint. Das ist die stärkste Einrede, und ich habe keine Antwort auf sie außer dieser: dass jede Ehe auch einmal als leeres Wort beginnt und erst durch die Jahre ihre Gestalt bekommt. Gegen das Vierte spräche, wenn sich zeigte, dass Einrichtungen ohne die Einzelnen, die Nietzsche beschreibt, gar nicht entstehen. Dann hätte er recht, mit den Einzelnen zu beginnen, und ich hätte nur recht, dass man bei ihnen nicht stehen bleiben darf.
