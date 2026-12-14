# The game on trail C1: rules

Set up by package `WP-K2.md` on the owner's word of 13 Dec 2026. The state of the game
is in `GAME.md`, beside this file. Only the chair edits `GAME.md`.

## 1. The question and the score

Notation as in N59 of `e2/STATE.md`. The *rate* of a kernel $h$ is
$\delta(h)=\lim_k D(h^{\diamond k})/k$. The opening interval for the largest rate
$t^*(m)$ of a kernel on $m$ bits is $2\log m\le t^*(m)\le m+\lceil\log m\rceil$. The
excluder line raises lower ends. The refuter line lowers upper ends. Each arena of
section 8 has its own interval. A move *scores* when an end moves, or an arena closes,
and the item passes an audit.

## 2. The two lines

- **Refuter line (K-33).** Builds formulas, protocols and kernels that cost less than
  the rule says. Breaks lemmas of the other line by counterexamples.
- **Excluder line (K-34).** Proves that a class of constructions cannot cost less.
  Breaks constructions of the other line by finding the error or the input on which
  they fail.

Both lines want true statements. An item that is broken costs its line the move.

## 3. A round

1. The chair dispatches K-33 and K-34 together. Each run reads `RULES.md`, `GAME.md`,
   the other line's sheet of the last round, and the seeds and sheets that its dispatch
   names. It does not see the other line's sheet of the same round.
2. Each run writes one move sheet, `notes/k/game/G<round>-refuter.md` or
   `notes/k/game/G<round>-excluder.md`, and its hand-in in `ledger/`.
3. The chair updates `GAME.md` (section 9) and orders at most one judge audit, and at
   most one scout or computation run that a sheet asked for.

## 4. A move sheet

At most three pages, with these parts in this order.

1. **Reply.** For every item that the other line entered or defended in the last round:
   an attack (section 5), ending in one of two lines: "Broken: ..." with the place of
   the defect or the counterexample, or "Stands: ..." with what was tried.
2. **Lean.** For every item of the other line that stands and that this line has not
   yet used: one paragraph, "What this forces on my side". The refuter line says which
   class of constructions is closed and which opening is left. The excluder line says
   which lemmas are now impossible and how its target changes. Then take up one row of
   the exchange table of `GAME.md` and say what was done with its question.
3. **New items.** At most two. A construction is given in full: the object, the claimed
   bound, the proof that it is correct on all inputs and the count of its cost. A lemma
   is given with every parameter, the model, the quantifiers in order and its proof. A
   target is a statement without proof, with the evidence and with what would refute it.
4. **Test set.** For each new item: one line per case of the test set of `GAME.md`
   saying why the item does not contradict it. For a construction, also one line per
   standing obstacle saying how the construction avoids it.
5. **Depends on.** The seeds and items used, each with its status. An item built on
   something not audited is "derived" at most.
6. **Requests.** At most one scout question and one computation.
7. **Not verified.** Every step taken on trust.

A sheet may have no new item. It must have parts 1 and 2. A sheet with nothing in
parts 1 to 3 is a pass.

## 5. Attack

Try to break the item, in this order: the statement (is it well formed; does a case of
the test set contradict it); the proof, step by step; small cases. A break names the
step or gives the counterexample. "I am not convinced" is not a break. An attack is not
an audit: an item that stands is not yet proved.

## 6. The life of an item

- **claimed**: entered by a sheet.
- **stands**: the other line attacked it and wrote "Stands".
- **disputed**: the other line wrote "Broken" and the author has not conceded. The
  author answers in its next sheet. If the dispute is still open after that, the chair
  orders a judge audit with both sheets.
- **struck**: conceded by its author, or failed in an audit. It stays in `GAME.md`,
  marked struck, with the reason. A struck construction names the obstacle that it
  met. A struck lemma names the construction that broke it.
- **promoted**: the chair sends an item that stands to an auditor, and to a scout
  first when it is a statement of our own that others would cite. The chair promotes
  what would move the scoreboard. After a passed audit the item has the status that
  `ops/PROTOCOL.md` gives it: proved, checked, computed.
- No construction is entered in a class that a standing obstacle closes, unless the
  sheet names the opening. No lemma is entered that would exclude a case of the test
  set.

## 7. The wall

No sheet claims any of the following with a status above "conjectured": a rate
$\omega(\log m)$ for a kernel or for $T_{m,k}$; a kernel with one output bit and
$D(h)=\omega(\log m)$ whose rate is $O(\log m)$; rung L1 or U1 of N59; anything that
would separate two complexity classes. A run that arrives at such a claim stops, writes
the statement and the full argument, and hands in. The chair orders two audits by
different auditors and a scout run, then writes to the owner. Nobody writes that such a
claim is established.

## 8. Arenas

An arena is a restricted setting with its own interval. A design must be correct on all
inputs. A lower bound may use any family of inputs; the hard family of N47, claim 1, is
the natural one. For GA-1 to GA-3: $f$ on $m$ bits, $g$ on $n$ bits, the game of
$f\diamond g$; $a=g(X)$ and $b=g(Y)$ are the vectors of inner values; the *saving* of
a protocol is $D(f)+D(g)$ minus its cost. A claim for more than two levels says which
node a message may depend on.

- **GA-0. Small cases.** Exact depths by complete search (methods C4 and R of sheet
  `K-15b`; the records of N57). Active.
- **GA-1. Separated messages.** Every message is a function of the transcript and of
  either the speaker's vector of inner values alone or one row of the speaker's matrix
  alone. The transcript fixes which. Active.
- **GA-2. One-row messages.** Every message is a function of the transcript, the
  speaker's vector of inner values and one row of the speaker's matrix. The transcript
  fixes the row. Active.
- **GA-3. Advice.** A first phase of at most $\alpha$ bits in which a message may depend
  on the speaker's whole input; then a protocol of GA-2. One-sided: one player speaks
  in the first phase. Two-sided: both may. With $\alpha$ equal to the whole cost this
  is the general model. Asleep until K-14 passes its audit; the one-sided case for a
  generic kernel is N58.
- **GA-4. The table as input.** The game of $T_{m,k}$ on equal tables. Its cost is the
  largest $D(h^{\diamond k})$ over the kernels on $m$ bits. Asleep until K-29 passes.
- **GA-5. Memory.** Programs with a bounded number of registers, between formulas and
  the method of Cook and Mertz; the trade between the number of registers and the
  length. The definition is taken from the sources of K-07. Asleep until K-07 passes.
- **GA-6. Interface of $c$ bits.** Kernels $H:(\{0,1\}^c)^r\to\{0,1\}^c$ with rate
  $\delta(H)$ as in N49. The *interface law* is the target
  $\delta(H)\ge D(H)-O(c+\log(rc))$. Active.

The chair wakes an arena when its condition is met and says so in `GAME.md`.

## 9. What the chair does after a round

The chair keeps the books and does not prove. In `GAME.md`: enter the new items as
claimed; mark what the sheets call "Stands" or "Broken"; strike what was conceded;
write the questions of the exchange table that were taken up; update the scoreboard
only on a passed audit; add one line to the log of rounds with the runs used. Two
passes of both lines in a row, or three struck items in a row from one line, go to the
owner with the next checkpoint.

## 10. Rules added on the owner's word of 14 Dec 2026

The word is `notes/gates/e2-owner-word-2026-12-14-b.md`, items 2 to 5. Sections 1 to 9
stand as the package wrote them; where they differ from this section, this section
holds.

- **Annex (to section 4).** A move sheet may have one annex, for proofs only. The
  statements, with every parameter, stay in the sheet. The annex is
  `notes/k/game/G<round>-<line>-annex.md`.
- **No striking during repair (to section 6).** An item is not struck while the note
  behind it is in repair after a failed audit. The chair marks the item "in repair" in
  `GAME.md`. What rests on a marked item is derived at most; it is not promoted and
  moves no end of the scoreboard until the repair has passed its audit. An item is
  struck when the statement behind it falls in the audit of the repair, or in a judge
  audit.
- **The clock (to section 3).** One round per block means: the next round starts when
  the audits of the last round are in.
- **After an audit that holds part of an item correct (to sections 6 and 9).** The
  chair enters again the statements that the audit holds correct, as stated, without a
  further run. A test case whose ground is struck is suspended; the statements entered
  again take its place: a construction must not contradict them.
