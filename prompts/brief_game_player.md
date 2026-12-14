# Brief: a move in the game on trail C1

This brief comes on top of `prompts/brief_builder.md`. Where they disagree on the form
of the output, this brief wins. Where the dispatch and this brief disagree, the dispatch
wins.

## Read first

`notes/k/game/RULES.md`, in full. `notes/k/game/GAME.md`, in full. The other line's
sheet of the last round. The seeds and sheets that the dispatch names. Not the other
line's sheet of this round.

## What you hand in

One move sheet, with the seven parts of `RULES.md`, section 4, in that order, and the
hand-in in `ledger/`. Parts 1 and 2 come first and are not optional. If the 45 minutes
end, hand in what is done and say where you stopped.

## If you play the refuter line (K-33)

You look for constructions that cost less than the rule says: a formula, a protocol, a
kernel. You win an arena by a construction that is correct on all inputs and whose cost
is counted in full. Before you enter a construction, run it against every standing
obstacle of `GAME.md` and against the cases T1, T2, T4 and T7. A construction that saves
on every kernel is wrong: T1 allows no saving. When a lemma of the other line stands,
say which of your roads it closes and which it leaves. The place to look is row GP-6 of
the exchange table: both sides restricted, in many rows at once, cheaply.

## If you play the excluder line (K-34)

You look for statements that close a class of constructions: a lemma with its proof, or
the input on which a construction fails. You win an arena by a proof that passes an
audit. Before you enter a lemma, run it against T2, T3, T5 and T6: a lemma that forbids
rounding, kernel K1, the wide kernel or memory is wrong. When a construction of the
other line stands, say which lemmas it makes impossible, and restrict your target to
where the construction does not reach. Counting sees one-sided structure (N58) and does
not see the open question (GP-1). The arenas GA-1 and GA-2 are the first place where a
proof can be complete.

## Both lines

- State every bound with its model: the basis, where negations stand, how depth is
  counted, which family of inputs, which arena.
- Use the status words of `CLAUDE.md`. Never write that a statement is new.
- Mark every step that rests on memory or on an item that is not audited.
- Do not write a claim of the wall (`RULES.md`, section 7) with a status above
  "conjectured". If your argument arrives there, stop and hand in.
- You want your line to be right. A broken item costs the move. A concession that is
  due costs nothing: write it in one line and use what the other line has shown.
