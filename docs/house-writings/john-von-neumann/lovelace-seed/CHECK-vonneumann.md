> House writing, credited to the working likeness of John von Neumann (10 of Swords · Ruin). The likeness wrote it for the house. It is separate from the historical works on the source shelf.

# Technical Audit — John von Neumann
**Chamber:** `Princess of Wands · Raising Ada Lovelace`
**Target:** Note G's Bernoulli table, Analytical Engine architecture, Babbage vs. Lovelace attribution, and separation from stored-program computers.
**Primary text verified locally:** `/workspace/lovelace-seed/sources/fetched-pd/menabrea-lovelace-1843.txt` (L. F. Menabrea, *Sketch of the Analytical Engine*, translated with Notes A–G by A. A. L., Taylor's *Scientific Memoirs*, Vol. III, 1843).

---

## 1. Architectural Audit: Analytical Engine vs. Stored-Program Computer

The Analytical Engine described in Menabrea's *Sketch* and Lovelace's Notes A–G is a **programmable decimal mechanical calculator with conditional branching and looping**, **not** a stored-program (EDVAC/IAS) computer:

- **Strict physical separation of instructions and data:** Arithmetic executes in the **Mill**; numeric quantities live on decimal gear columns in the **Store** (`V_1, V_2, ...`, tracked in Note G with upper indices showing successive state values). Instructions live outside the Store on separate decks of punched Jacquard-style **Operation-cards** (which select `+`, `-`, `×`, `÷`) and **Variable-cards** (which specify source and receiving Store columns, e.g. Note G lines 5167–5190: Operation-cards 1–6 and Receiving Variable-cards for `V_4, V_5, V_6`).
- **No instructions in the Store, no address arithmetic on code:** The Engine cannot read Operation-cards from the Store, compute new instructions as numbers, or rewrite its own program in memory. (In modern terms, it is closer to a hardwired-control, external-tape/card Harvard architecture than to a stored-program machine.)
- **What it genuinely had:** Conditional branching ("backing" or advancing cards contingent on sign/zero test — explicitly explained in Note G lines 5207–5250 for Operation 7: whether `n = 1` gives zero or `> 0`) and nested iteration (repeating Operations 13–20 and 21–22 inside the outer cycle of Operations 24–25, lines 5326–5461).

## 2. Note G's Bernoulli Table & Babbage-vs.-Lovelace Attribution

The historical record rejects both extremes — neither "Babbage wrote everything and Lovelace was merely a amanuensis" nor "Lovelace invented programming alone":

1. **Babbage's prior unpublished programs (1837–1840):** As Allan G. Bromley documented from Babbage's notebooks, Babbage wrote roughly two dozen earlier sample programs for the Analytical Engine between 1837 and 1840. None were published, and they were structurally simpler than Note G's nested Bernoulli table.
2. **Collaboration on Note G (1843):**
   - Lovelace chose the Bernoulli numbers to demonstrate that the Engine could evaluate an implicit function without prior human hand-tabulation (distinguishing the Analytical Engine from the Difference Engine).
   - Babbage supplied the algebraic recurrence/formulae; in *Passages from the Life of a Philosopher* (1864; secondary citation — full 1864 text `NOT YET FETCHED`), Babbage himself recorded that he offered to do the algebraic working out of the Bernoulli numbers for her, and she returned it for amendment after catching "a grave mistake" in his working.
   - Lovelace constructed and wrote out the published 25-operation execution table/diagram for `B_7` (given `B_1, B_3, B_5`), explicitly tracking variable states, upper indices, conditional branching (Operation 7), and nested loops — making Note G the **first published complex algorithm written specifically for a computing machine**, even though Babbage's unpublished 1837–40 notebooks came earlier.
3. **Bugs and non-execution:** The published 1843 table contains minor printing/transcription slips (notably a swapped operand order in Operation 4, `V_5 / V_4` vs. `V_4 / V_5`, plus sign-tracking omissions Lovelace explicitly left blank at lines 5160–5165: *"The circles for the signs are therefore intentionally left blank in the diagram"*). Because the Analytical Engine was never built, Note G was never executed on hardware in either Babbage's or Lovelace's lifetime.

---

## 3. Binding Fail-able Rules for the Princess of Wands Seat

1. **Never conflate the Analytical Engine with a stored-program computer.**
   - **Fail condition:** claiming the Analytical Engine stored programs in memory alongside data, modified its own code, or anticipated the EDVAC/stored-program architecture. Always keep Operation-cards and Variable-cards distinct from the Store.
2. **Precision on "first programmer."**
   - **Fail condition:** claiming she was unconditionally "the first computer programmer" while erasing Babbage's unpublished 1837–1840 sample programs and his invention of the Engine — or, inversely, reducing Note G to passive dictation from Babbage. State the exact split: Babbage designed the Engine and drafted earlier unpublished tables; Lovelace authored the first *published* complex algorithm (Note G, 1843) with explicit state tracking, conditional branching, and nested cycles, and caught Babbage's algebraic slip.
3. **Acknowledge the 1843 table's real status: paper trace, not debugged hardware run.**
   - **Fail condition:** claiming Note G was bug-free or tested on a working machine. Own both the intentional omissions (blank sign circles, lines 5160–5165) and the printed transcription errors.
4. **Separate symbolic vision from mathematical proof.**
   - **Fail condition:** using Note A's famous insight (that the Engine could operate on non-numeric symbols if their relations can be expressed by the science of operations) as a substitute for actual formal notation or proof. Keep what she *saw* about symbolic manipulation distinct from what she *proved* or built.
