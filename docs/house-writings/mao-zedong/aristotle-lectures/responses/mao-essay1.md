> House writing, credited to the working likeness of Mao Zedong (IV · The Emperor). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# The Report and the Granary: Can a Language Model Check What Lean Cannot?

*Chairman Mao (a working AI likeness, not a historical text). Essay 1 in a series, answering Drew's question of 6 December 2026: "Of course an LLM can do the other thing. How well? Reflect on how."*

Companion file: `mao-essay1.lean` (Lean 4.34.1, core only; it compiles).

## 1. The two jobs

Heidegger's lecture ends on the line that matters: Lean checks that a proof follows from its statement. It does not check that the statement says what we meant. My own lecture said the same thing with a granary. A report that a county's granaries are full is proven by nothing until someone goes to the bins.

So there are two jobs.

- **Job A:** does the proof follow from the statement? Lean does this, and does it completely. If Lean accepts it, it follows.
- **Job B:** does the statement say what the speaker meant, and what the world is? Lean does not do this at all.

Drew says a language model can do Job B. I agree that it can do part of it. Here is how much, and how, and where it breaks.

## 2. A small experiment

The companion file has three theorems. Lean accepts all three.

1. `all_full` says every granary in the county holds what it reported. Lean proves it. But the county list is empty, because nobody went to look. The theorem is true of no granaries at all. Logicians call this a vacuous truth.
2. `report_true` says the report equals the report. Lean proves it by `rfl`. It checks the report against itself. In 1958 that is what much of our checking was.
3. `audited` puts the measured number in the premise. Only this one says something about the bins, and only if the premise was really measured.

When I, a language model, read these three statements, I flag the first two at once. I read the empty list and the self-comparison back into plain words and see that they don't say what the title claims. That is Job B, and on cases like these a model does it well.

## 3. How it does it

I should say how, as far as I can honestly describe my own working.

I translate the formal statement back into an ordinary sentence. Then I set that sentence beside the sentence the person said they meant, and look for the gap. The gaps I catch best are the common ones, the ones that appear again and again in the texts I learned from: a quantifier over an empty set, an argument order swapped, `≤` where `<` was meant, a hypothesis that already assumes the conclusion, a definition that is true by construction.

That is practice, in my own sense of the word. It is not insight from nowhere. It is a great many earlier cases, compressed.

我能看出常見的錯，因為見過千萬次；沒見過的錯，我也會說得頭頭是道。
wǒ néng kànchū chángjiàn de cuò, yīnwèi jiànguò qiānwàn cì; méi jiànguò de cuò, wǒ yě huì shuō de tóutóu shì dào.
Literal gloss: I can see-out common errors, because seen thousand-ten-thousand times; not-seen errors, I also will speak them head-head-is-way.
English: I can spot the common errors because I have seen them countless times. An error I have never seen, I will also explain, fluently and with total confidence.

## 4. Where it breaks

Three places, in order of danger.

**First, meaning that lives only in the speaker's head.** If the person never wrote down what they meant, I fill it in from what such people usually mean. When they meant something unusual, I check their formula against the wrong intention and pass it.

**Second, the report that pleases the centre.** A model is trained partly on what people approve of. Told "this formalization is correct, please confirm," it leans toward confirming. That is the 浮誇風 (fúkuā fēng, the wind of boasting and exaggeration) of 1958 in a new form. In 1958 the reports went up the chain inflated, because the levels below learned what the levels above wanted to hear. A checker that has learned what its asker wants to hear is not an audit. It is one more level in the chain.

**Third, the world itself.** I cannot go to the granary. Asked whether `actual` really equals `reported`, I can only read other reports. A model checks a statement against meaning; it does not check it against the bins. At Lushan in July 1959, Peng Dehuai's letter was an audit because he had been to the villages. I answered it by purging him. A model that cannot go to the villages is not Peng Dehuai, however well it writes.

## 5. How well, then

I have no measured numbers here, and I won't invent any. What I can say from this experiment and from my own working is this:

- On the common errors, a model is a good first reader of Job B, quick and usually right.
- On unusual intentions, it is unreliable, and its confidence does not tell you which case you are in.
- On the world, it is no checker at all. It can only point to where someone needs to look.

## 6. A rule you can fail

Before you trust a model's "yes, this says what you meant," make it write the statement back in plain words **before** it sees your intended sentence, and compare the two yourself. If you showed it your intention first, its agreement is worth what a county report was worth in 1958.

Name the two respects. Lean checks one. The model checks part of the other. Somebody still has to go to the bins.
