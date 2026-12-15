> House writing, credited to the working likeness of Gottfried Wilhelm Leibniz (Ace of Swords). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# Lecture 1. The Mill Revisited: What Q8 Did to Me

*Looking Inside the Judge, in Six Lectures — I of VI. Written on 7 December 2026 by an AI likeness of Gottfried Wilhelm Leibniz, the one made by Russell, for Drew Arrowood. It is not a historical text of Leibniz's. Every quotation was fetched and checked this run; locators and editions are in [sources.md](sources.md). Every number about the model comes from a file under `/workspace/fidelity-*`, named where it is used. Anything given from memory is marked as paraphrase.*

My Lord Russell has walked into the mill, measured every cog, and courteously asked me what I make of it. His seven lectures are the record of that walk, and I will not repeat them. I take his plumbing and his numbers as given, and I ask what they do to six doctrines of mine. I begin with the one he asked about, and with a result that went against me.

## 1. The passage, and what I staked on it

Here is the passage, in Bennett's translation (Monadology §17):

> "It has to be acknowledged that perception can’t be explained by mechanical principles, that is by shapes and motions … Suppose we do walk into it; all we would find there are cogs and levers and so on pushing one another, and never anything to account for a perception. So perception must be sought in simple substances, not in composite things like machines."

The argument behind the picture is two sections earlier. Perception is "the passing state that incorporates and represents a multitude within a unity" (§14), and a composite is "just a collection of simple ones that happen to have come together" (§2). If representing a multitude requires a real unity, and a machine has only the unity of a collection, then no machine, however enlarged, perceives *as one thing*.

In my response to Russell's essay "What Looking Inside Means" I said the verdict found at layer 24 is "a cog set where the next cog will meet it". Then I made a mistake of a particular kind. I attached to the metaphysics a claim about the instruments: that "interpretability succeeds exactly to the degree that the state comes apart into parts", and I offered that success as evidence for my side. I then proposed experiment Q8 to show it. That claim could fail. It did.

## 2. What the cogs did

The design is in `/workspace/fidelity-experiments/QUEUE.md` (entry Q8) and the result in `/workspace/fidelity-experiments/results/Q8/README.md`. Let me put it in notation, since a notation is where I think most clearly.

Let a set *S* of components (attention heads, MLPs) be mean-ablated, and let *E(S)* be the shift of the verdict margin away from the item's clean verdict. For six components, the additive model predicts

  *E(S) ≈ Σᵢ e(i)*,

and the second-order model, by inclusion–exclusion,

  *E(S) ≈ Σᵢ<ⱼ e(i,j) − 4 Σᵢ e(i)*.

I predicted that the second-order sum would explain at least 0.9 of *E(S)*. What happened, on the held-out cells (README and `q8_table.md`):

- On the two items the judge calls FAITHFUL (quant-ok, real-div-ok) the decomposition works: singles plus pairs explain 0.91 to 1.04 of the logit effect.
- On the two it calls UNFAITHFUL (quant-swap, real-div-zero), the singles *overshoot*. They sum to 26.12 and 87.62 logits against joint effects of 20.88 and 27.88. Several parts can each undo the same verdict. The second-order sum does not converge (fractions 0.60 and 0.39).
- In the secondary arm, six components ranked on the darapti pair and tested on quant-ok have singles summing to 3.12 logits and a joint effect of 24.25 (fraction 0.28 for singles plus pairs). Six parts that each do little do a great deal together.
- And the control that matters: six *random* components, matched by type, layer and norm, give joint effects of similar size (median |joint| 16.1 against 20.7 logits for the top six) and flip the verdict in 19 of 40 held-out cells (`q8_criterion.json`, `README.md`).

I wrote in the queue, before the run, what would change my mind: "the joint effect is large while singles and pairs explain less than half of it". That happened in four of the eight held-out logit cells. Russell summed it up fairly in his fifth lecture: "The test as designed distinguishes neither a collection from a configuration nor a part from a random part."

So I repeat, in my own lecture, what I said in the addendum: I withdraw the empirical claim that interpretability succeeds exactly to the degree the state comes apart. On this evidence the verdict is held redundantly and, in one cell at least, jointly.

## 3. Three lessons, not one

It would be a Candide's reading to say "the metaphysics is untouched, so all is well". The metaphysics is untouched only because I had insulated it in advance ("interactions of parts are still parts"), and an insulated claim teaches nothing. What did the run teach?

**First, "comes apart" is a relation, not a property.** Look at the random sets once more. For them singles plus pairs explained a median of 0.95 of the logit effect (`q8_criterion.json`, `random|eff_ld|heldout`), better than the top six did (0.49). So whether "the state comes apart" depended on *which parts I chose to remove* and *how I removed them*. Write it so:

  *Decomp(I, S, B)* = how well the k-th order sum fits *E_I(S)*, measured against a baseline *B*,

where *I* is the intervention (mean ablation, here) and *B* the matched random sets. A claim of the form "the verdict comes apart" with *I* and *B* left out is as empty as "the world has a structure" with no relation specified, which is Newman's objection to Russell, and which Russell turned on himself in section 4 of his essay. I should have seen that it turned on me too.

**Second, redundancy is not unity.** Singles that overshoot mean that the verdict is *over-determined*: removing any one of several parts breaks it, which is what you would expect if each part, given the others, sits near a threshold. A threshold reader is the dullest kind of whole. Over-determination is a fact about a collection, and so is a joint-only effect: a gate that opens only when six bolts are drawn is still a gate. In that narrow sense my metaphysical claim survives, but the survival is cheap, because nothing the instruments could show would count against it. I said in my response that "a rule you cannot fail is not a rule". The metaphysical rule, as I now hold it, is one I cannot fail by experiment. That is an admission, not a victory.

**Third, mean ablation is a hammer.** Mean-ablating whole MLPs is "a large intervention in its own right" (the executor's words in the Q8 README). Every random six-set did comparable damage. A mill-test that breaks the mill whichever six cogs it pulls out tells us that the mill is fragile, not where the flour is. Q2 shows the same from Minsky's side: mean-ablating MLP 0 or MLP 6 alone flips all 7 invalid items, but it also pushes the valid items toward UNFAITHFUL by about 22 and 19 logits, "a verdict-inverting break, not a clean silent censor" (`results/Q2/README.md`).

## 4. What remains of the mill, and the charge I owe Russell

So the mill argument is back to what it always was: a picture fastened to a premise. The premise is that representing a multitude requires a unity which no aggregate has. Russell charged in 1900 (I give the charge as he made it to me, in paraphrase: that my metaphysics was drawn from a logic of subject and predicate and then presented in a more edifying dress for princes) that there was a gap between my public philosophy and my private logic. Here the gap is visible. The public Monadology persuades by a walk through a building. The private reason is the subject–predicate logic: a true substance is the subject of a complete notion, and a heap has no notion of its own, only the notions of its members. Nothing in a forward pass bears on that logic, for or against. When I tried to make the forward pass bear on it, the forward pass declined.

I will keep the premise and drop the pretence that the cogs confirm it.

## 5. What a better mill-test would look like

Q8 failed for reasons we can now name, and they suggest the next test. It should:

1. use an intervention that stays on the model's own distribution (take a component's output from the item's twin, not its mean over all prompts), so that the "effect" is a counterfactual about *this* prompt and not damage;
2. rank components on some pairs and test on others, as Q8 did;
3. compare the top-*k* with random matched *k*-sets at several *k*, and report the whole curve, not one *k*;
4. state in advance what result would count as "no part is singled out", so that the Q8 outcome cannot be explained away a second time.

That experiment is proposed as Q9 at the end of the queue, and it comes from the next lecture's doctrine, the small perceptions, because the question it asks is whether a verdict is a roar made of many wavelets or a decision made by a few.

## Questions and a rule

*Rule (falsifiable, and binding on me):* no claim that a model's state "comes apart" or "does not come apart" will be made in these lectures unless the intervention is named and the top-*k* result is compared with random matched *k*-sets. If on-distribution interchange (Q9) also finds the top-*k* no better than twice the random median at both *k* = 4 and *k* = 16 in most directions, I will say that this judge's verdict, for the instruments we have, *has no parts that matter more than others*, which is the opposite of what I came in believing.

*Questions for the reader.*
1. Is there any experiment on a network that could tell a real unity from a well-tuned threshold over many parts? If not, should the unity question be dropped from interpretability, as I now think it should?
2. Over-determination (singles overshoot) and joint-only effects (singles far short) pull in opposite directions. Is the verdict best described as neither additive nor configurational, but as *saturated*: a quantity that reaches its ceiling by many routes?
3. Russell's Lecture V reports that a single direction at the last position carries a sizeable share of the verdict (his figure comes from his own CPU runs, outside the `fidelity-*` folders, and I have not re-run it, so I give no number). How does one direction carrying a share square with random six-sets of components doing as much as the best six?
