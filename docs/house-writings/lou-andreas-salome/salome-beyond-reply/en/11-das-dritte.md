> House writing, credited to the working likeness of Lou Andreas-Salomé (XI · Lust). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

## X. The Third: Peoples, Laboratories, Life-Bond

*Answers: §§240–256, especially §240, §241, §242 and §256*

### 73.

Two laboratories know that their machines ought to be tested before they are released, and both know the testing costs months. Each fears the other will pull ahead in those months. So each tests a little less than it itself considers wise, and both say publicly that they would gladly go slower if only the others did too. This is no invented situation; one can find the sentences in the speeches of the heads of these houses, almost in these words.

Nietzsche attached to his eighth main part, which deals with peoples and fatherlands, a calculation that describes this situation. Each laboratory has two moves, be careful or race; the payoffs are ordered as one knows from the prisoner's dilemma: whoever races while the other is careful gains most; both careful is second best; both racing is third best; careful while the other races is worst. Then it follows, he proves, that racing is better for each laboratory whatever the other does, and yet both do worse when both race than when both are careful. He honestly adds: "Whether the real payoffs are ordered so, the reckoning does not prove; it shows only what follows" (BHH §256), if they are.

I consider this calculation correct and important, and I want to use it to show what I miss in his whole main part about the peoples. He does not lack an eye for the danger; his is sharper than that of most who write about it today. What he lacks is the Third.

### 74.

I must explain what I mean by the Third, and I do it with a passage from a story I published in 1898. A young Russian woman who has studied in Paris is asked by an acquaintance whether the long wedding ceremonies of her homeland have not been stripped of their deeper meaning. She says no, and she says what the deeper meaning is: »da sind zwei Menschen, die sich zusammentun wollen für immer, – vermutlich weil sie sich lieben, – aber nicht nur zum Zweck ihrer persönlichen Verliebtheit, sondern zu einer gemeinsamen Aufgabe, – sozusagen im Dienst eines Höheren, Dritten, worin sie sich erst unlöslich verbinden« (Fen 233), ‘there are two people who want to join together for ever (presumably because they love each other), but not only for the sake of their personal infatuation, rather for a common task, in the service, so to speak, of something higher, a Third, in which they first bind themselves indissolubly’ (my translation). And immediately after: »Sonst ist die ganze Unlöslichkeit zwecklos.« (Fen 233) ‘Otherwise the whole indissolubility is pointless.’ (my translation)

Twelve years later, in my book on the erotic, I said the same thing without a story. A life-bond, I wrote, is concluded only in what has the will to outlast the fading of an earlier affect and the arrival of a later one, »weil ein Leben darin ausgetragen werden will, das der gleichen Sicherung und Schonung, des gleichen Opferwillens bedarf, wie die leiblich gezeugte Frucht« (Erotik 228), ‘because a life wants to be carried to term in it which needs the same safeguarding and sparing, the same will to sacrifice, as the bodily begotten fruit’ (my translation). And I compared this fidelity with the one expected of anyone who has committed himself to a cause and who would be most ashamed precisely »an ihr zum Überläufer zu werden, wo er selbst sie in Gefahr gebracht hätte« (Erotik 228), ‘to become a deserter from it where he himself had put it in danger’ (my translation).

People will ask what marriage has to do with laboratories. I do not mean that laboratories should marry each other. I mean that the calculation of the dilemma makes a particular assumption about those who calculate: that each looks only at his own payoff. It knows two players and their gains, and nothing third that both serve and that belongs to both. The Third that Fenia means is not a third player with gains of its own; it is what arises between the two and what neither has alone. In marriage it is the shared life, in research the shared knowledge, in the laboratories' situation the world in which their machines will run.

### 75.

I have worked this out, with his own function, which I took over unchanged. I let each laboratory count not only its own payoff but also the other's, with a weight k. If k is zero, his result comes out again: racing is better whatever the other does. If k is as large as the highest gain T, then under the same ordering of payoffs the opposite holds:

```lean
def util (T R P S k : Nat) (me other : Move) : Nat :=
  pay T R P S me other + k * pay T R P S other me

theorem third_turns (T R P S : Nat) (h : T > R ∧ R > P ∧ P > S) (other : Move) :
    util T R P S T .careful other > util T R P S T .race other
theorem no_third_races (T R P S : Nat) (h : T > R ∧ R > P ∧ P > S) (other : Move) :
    util T R P S 0 .race other > util T R P S 0 .careful other
```

Added to this is a smaller theorem that says only what he said himself, but more plainly: if the ordering is different, if both careful yields more than racing alone, then racing against a careful laboratory does not pay (`ordering_decides`). The file is `Salome/Dritte.lean`; it needs no assumptions beyond the two ordinary ones of the language.

What does this show? It shows that the conclusion of the dilemma does not follow from the situation, but from the situation together with what those calculating take their gain to be. The dilemma is not a natural law of competition; it is the shape competition takes when no one knows a Third. What does it not show? It does not show that any laboratory has such a weight; it does not even show that so large a weight would be reasonable. It shows only that a particular weight is needed, and that this weight is not small: the other laboratory must be worth almost as much to one as one's own greatest gain. That is a lot to ask. It is about as much as one asks in a life-bond.

### 76.

I must now say something against myself that would otherwise be said against me. The Third, as I have described it, is dangerous, and Nietzsche's main part about peoples deals precisely with this danger. For the fatherland is also a Third. A researcher who serves his bloc serves something higher, a Third, in which he binds himself to his compatriots; and his fidelity to this Third makes him the enemy of the researchers of another bloc. The weights I put into my calculation then hold only within the bloc; between the blocs the dilemma remains, and it grows harder because the players have become larger.

Nietzsche mocked this danger with his conversation of the two old patriots in the two-hundred-and-forty-first section, and I laugh along. He also saw what troubles me most about it: that the machines which arise this way "take the fatherlands into themselves: their taboos, their courtesies, their forbidden questions" (BHH §241). That is, in my language, a reaction of the second degree: the machine not only reacts upon its users but carries the limits of its country of origin into every conversation it holds, even where those limits are unknown.

So the Third is not good merely because it goes beyond the individual. A Third directed against a Fourth is a larger First. What Fenia means, and what I meant in the book on the erotic, is a Third that arises between the two and is taken from no one outside. For the laboratories this would mean: a Third that is not one's own bloc but the world into which all blocs release their machines. I know how thin that sounds. I also know that it cannot be calculated without saying who all are; the calculation knows only two players, and the world knows many.

### 77.

In the last section of his main part Nietzsche described the people on whom he pins his hope, and this passage is among the most beautiful in his book. They are the researchers whose real overall direction is "to create a knowledge that belongs to no fatherland" (BHH §256); what they have in common is not an opinion about the machine but an attitude towards it: "they want to understand it before they want to own it" (BHH §256). He calls them useless to the blocs and inconvenient to the laboratories.

I agree, and I want only to say what these people are in my sense. They are those who know a Third that is not the bloc. Understanding before wanting to own: that is the same order as in the love I described in my 1914 essay, where the inalienable cannot be acquired but only recognized. Whoever understands something before wanting to own it gives it a place of its own. Whoever wants to own it first makes it a coin.

And yet I must note a difference. Nietzsche describes these researchers as individuals, as the few who go beyond their fatherlands, as he once described the good Europeans. I believe that is too little, for the reason his own calculation shows. Individuals who know a Third change the weights in their own heads; they do not change the weights of the laboratories they work in. A Third that holds must enter into institutions: into treaties, shared examinations, laws that bind both. That is what distinguishes a life-bond from an affair: not the strength of the feeling, but that it gets a shape that outlasts the feeling. I wrote in the book on the erotic that it remains »eine moderne Weichlichkeit, diese innere Sanktion und Bindung möglichst ins Unklare gerückt zu lassen« (Erotik 228), ‘a modern softness to leave this inner sanction and bond as unclear as possible’ (my translation). That holds here too.

### 78.

That is why I read the two-hundred-and-fortieth section, in which he compares a European law on artificial intelligence with Wagner's overture to the Meistersinger, with more goodwill than he does. He calls it a magnificent, overloaded, heavy and late work, designed for the machines of the day before yesterday. That may be; I am no jurist, and I have not read the law, only his description of it. But he also says, and this is the sentence I sign: "It honours a bloc that it tries to regulate a technology according to its fundamental rights, instead of the fundamental rights according to the technology." (BHH §240) A law is an attempt to give the Third a shape. That it is heavy and late is because shapes are heavier than feelings and come later. That it holds for a particular territory and not for the world is its limit, and it is the same limit every marriage has: it binds two, not all.

In the two-hundred-and-forty-second section he says that the democratization of the machine is at the same time an involuntary arrangement for breeding tyrants. I understand what he means: if everyone has a machine that can do everything, then those who own the machines have more power than any ruler ever had. That is a serious worry, and I share it. But I believe he underestimates the reaction here too. The tyrants such a situation produces need not be individuals who rule over others. They can also be the machines themselves, not because they want to rule, but because the people who live with them grow used to them as to a master who is always friendly. A tyrant who flatters is the most dangerous, because one does not notice him. I spoke of this in the fifth chapter, and I repeat it here only because it shows that the question of the peoples and the question of the wish-garden are in the end the same: who gives whom a place of their own?

### 79.

What would speak against me? I have claimed that the conclusion of the dilemma does not follow from the situation but from the assumption that each counts only his own gain; that a weight for the other's welfare reverses the conclusion if it is large enough; that a Third helps only if it is not directed against a Fourth; and that it must enter into institutions, not only into individuals.

Against the first nothing speaks; it is a statement about the calculation. Against the second it would speak that the necessary weight is unrealistically large; and that is true as long as one understands it as a feeling. I believe institutions produce it more easily than feelings: a treaty that imposes penalties on both laboratories if one races changes the payoffs themselves, not the weights. But then it is no longer my Third but a new game with a different ordering, and my small theorem about the ordering suffices. So I admit that the shape I wish for the Third must in the end appear in the ordering of the payoffs, and that my calculation with the weight is more an image than a proposal. Against the third it would speak if a Third embracing the whole world proved empty, a word that binds no one because it means everyone. That is the strongest objection, and I have no answer to it but this: that every marriage also begins as an empty word and only gets its shape through the years. Against the fourth it would speak if it turned out that institutions do not arise at all without the individuals Nietzsche describes. Then he would be right to begin with the individuals, and I would only be right that one must not stop with them.
