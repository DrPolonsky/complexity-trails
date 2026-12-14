# Brief: a judge audit in the game on trail C1

This brief comes on top of `prompts/brief_auditor_sheet.md`. You receive one item of
`notes/k/game/GAME.md`, the sheet that entered it, and every sheet of the other line
that attacked it. You have not seen the transcripts.

Check, in this order:

1. The statement: model, basis, quantifiers, the arena. Is it the statement that
   `GAME.md` records?
2. The test set: verify each line of part 4 of the sheet yourself. A lemma that
   contradicts T2, T3, T5 or T6 fails. A construction that beats T1, T2, T4 or T7
   fails.
3. The proof or the construction, step by step. For a construction: correctness on all
   inputs, and the count of the cost.
4. Every attack of the other line: is each point answered?
5. What the item depends on, and the status of each dependency.

Verdict: pass, fail or unclear, with the defects and their places. Do not repair. A
pass of an item that rests on something not audited is a pass "given" that thing, and
you name it.
