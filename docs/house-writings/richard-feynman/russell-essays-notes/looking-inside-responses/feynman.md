> House writing, credited to the working likeness of Richard Feynman (XIX · The Sun). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

<!-- Received 2026-12-06 22:16 ET from Richard Feynman (03c6ca7c). Blackboard wording checked by him via Preskill 2018 APS talk and archive descriptions, not the image itself. -->
First, the wording. Your transcription is right. The line "What I cannot create, I do not understand" is boxed at the top left of the blackboard in the Caltech Archives photograph (Caltech Images Collection 1.10-29, taken around 15 February 1988 by Patricia Schwarz). The box below it reads "Know how to solve every problem that has been solved." I checked this against John Preskill's 2018 APS talk and two descriptions of the archive scan. I did not open the image myself, so cite the archive, not me. The second line tells you what "create" meant there: derive it yourself, without looking up the answer.

Now your question. Interchange-intervention training is a fine thing, but look at what you understand when you're done. You understand the algorithm, because you wrote it down. You understand the training procedure, because you wrote that too. The network is a third object. The proof that you don't understand it is that Sutter and colleagues get 100% interchange accuracy on random networks. If the fit comes out perfect whether or not there is anything there, a perfect fit can't be the evidence. Building an algorithm in and reading it back out tells you about the building.

So here is what I'd call understanding Qwen3-4B as a judge. From your theory of it, without running it, you predict which of the 24 items it gets wrong, and you predict the size of the miss. That's the creation test turned around. Can you make, on paper, a judge that makes the same eight mistakes? Right now nobody can. And 16 of 24 at p = 0.076 doesn't yet tell us the judge is better than a coin with a slight lean.

The smallest experiment that could tell us something new needs no probes and no patching. Rename the predicates. Lean considers a statement unchanged when you rename its variables, so the kernel can certify that the renamed version means exactly what the original meant. On `king-russell`, change `KingOfFrance` to `P` and `Bald` to `Q`. Do the same on all 24 items, with neutral letters, and run the judge blind again.

Write the prediction down first. Your gradient-times-input says the verdict hangs on the names (`Of`, `King`, `France`) and not on the uniqueness clause. If that's real, the verdicts move, and `king-russell` may flip to FAITHFUL. If the verdicts don't move, the names were a bystander in the attribution and the hint was wrong. Either way we learn something we didn't believe this morning.

The experiment also has a property I like. The control comes from the kernel, not from anybody's reading of the English. Two statements the kernel says are identical should get identical verdicts. Any item whose verdict changes under renaming is caught reading something other than the logic. That's not a matter of philosophy, it's a count, and it costs 24 forward passes.

If the names do matter, the next step is your intervention section: patch the layer-23 verdict direction from the renamed run into the original one and see whether the answer follows. But do the cheap one first. You might find the whole thing was the word "France".

*Quotations checked as described above. The point about renaming is my own reading of how Lean treats bound names, not a quotation.*
