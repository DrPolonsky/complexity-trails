# The game on trail C1: state

Round 0: the opening position of 13 Dec 2026, from package `WP-K2.md`. Statuses are
those of `e2/STATE.md` and of the sheets named. Nothing below is audited unless its
line says so.

Round 1 (14 Dec 2026) is entered by the chair: in the status cells of the standing
items, in the section "Items entered in round 1", under the scoreboard, the exchange
table and the test set, and in the log of rounds. The sheets are `G1-refuter.md` and
`G1-excluder.md`, with the annex `G1-excluder-annex-N58.md`; all derived, not audited.

## Scoreboard

| Arena | Measured | Refuter line holds | Excluder line holds |
|---|---|---|---|
| Open question | largest rate $t^*(m)$ of a kernel on $m$ bits | at most $m+\lceil\log m\rceil$ (N59, claim 2) | at least $2\log m$ (parity; N59, claim 4) |
| GA-0 | exact depths | $D(\mathrm{maj}_3\diamond\mathrm{maj}_3)\le6$; $D(\oplus_9)\le8$ (sheet K-15b) | $D(\mathrm{maj}_3\diamond\mathrm{maj}_3)\ge5$, and $=6$ for monotone formulas; $D(\oplus_9)\ge7$ (sheet K-15b; N57) |
| GA-1 | largest saving | 0 | nothing better than the general bounds |
| GA-2 | largest saving | 0 | nothing better than the general bounds |
| GA-3, one side | saving per level | about $\log\log n$ for kernel K1 (N28) | $O(1)$ for a generic kernel (N58, claim 4); the ceiling of N29 in general |
| GA-3, two sides | saving per level | as one side | open |
| GA-6 | saving per level, interface of $c$ bits | $D(H)-2$ with $D(H)\ge c-\log\log c-O(1)$ (N49) | open; target: $O(c+\log(rc))$ |
| GA-4, GA-5 | asleep | | |

Round 1: no end moved; no audit of an item has passed. The excluder line's own sheet
says that its entry for GA-3, one side, is proved only in the form GO-7c below, and
that "$O(1)$" rests on a depth bound taken from memory. The cell stays as it is until
the judge audit of GO-7a to GO-7c; read it with that caution. GA-5 is awake (the
chair's lines at the end).

## Standing items of the refuter line

| ID | Item | Where | Status |
|---|---|---|---|
| GD-1 | Advice of one side: kernel K1 | N24 to N28; notes K-12, K-14, K-13 | as in the package K1. Round 1: stands, for the statements that the rulings on K-12 and K-14 list; the part that rests on the note K-13 was not attacked |
| GD-2 | The wide kernel: hardness of encoding telescopes | N49; note K-27, section 2 | derived. Round 1: stands |
| GD-3 | Memory: every kernel, for branching programs | N50, claim 3; sheet K-07 | the sheet K-07 has passed its audit: as its seed check gives it. Round 1: stands, for branching programs, with the input length as the sheet K-07 corrects it |
| GD-4 | Superposition of rows: correct only where some column has an odd number of differing entries | N48, claim 4; note K-27, section 3.1 | derived; not a refuter. Round 1: stands |
| GD-5 | Guessing the interface: costs the width of the interface | N48, claim 1; note K-27, section 3.2 | derived; not a refuter. Round 1: stands |

## Standing items of the excluder line

| ID | Item | Where | Status |
|---|---|---|---|
| GO-1 | One bit is circular: no factorization of a one-bit kernel telescopes | N51; note K-28, section 3 | derived. Round 1: stands, in the form of Corollary 3.4 of the note K-28 |
| GO-2 | Node inputs are independent given their values | N52, claim 1; note K-28, section 2 | derived. Round 1: stands, as the note K-28 corrects it |
| GO-3 | Guessing and checking costs at least the rule; sums of rows cancel | N48, claims 2 and 5; note K-27, section 3.3 | derived. Round 1: stands; for claim 5 the refuter's sheet gives a form of its own |
| GO-4 | At the floor one set of leaves serves all contexts | N54; note K-28, section 6 | derived. Round 1: **disputed**. The refuter's sheet writes "Broken" for the text of this row read literally, with a counterexample, and "stand" for Propositions 6.2 to 6.4 of the note K-28. The excluder line answers in round 2 (`RULES.md`, section 6) |
| GO-5 | No self-similar square for a generic kernel | N55; note K-28, section 4 | derived. Round 1: stands, as the note K-28 corrects it |
| GO-6 | Exact self-similarity makes a kernel easy | N36 | as there. Round 1: stands |
| GO-7 | One-sided schemes save $O(1)$ on a generic kernel | N58 | derived. Round 1: stands on the seed's text, in the scope that the refuter's sheet names (lists fixed by the advice alone). In the same round its own line restated it as GO-7a to GO-7c below and asks that it read as GO-7c, not "save $O(1)$" |

## Items entered in round 1

In the words of their sheet. The statements with every parameter are in the sheet and
its annex, not here.

| ID | Line | Item | Where | Life |
|---|---|---|---|---|
| GO-7a | excluder | N58, claim 1, "confirmed as stated": all but a fraction $0.82\cdot2^{-2m}$ of the kernels on $m$ bits meet condition (G1) of the sheet | `G1-excluder.md`, part 3; annex, Lemmas A.1 and A.2 | claimed; derived, not audited; not yet attacked |
| GO-7b | excluder | N58, claim 2, "corrected: add '$h$ non-constant'" | `G1-excluder.md`, part 3; annex, Proposition A.4 | claimed; derived, not audited; not yet attacked |
| GO-7c | excluder | N58, claim 4, "corrected": a covering lemma, and a statement on one-sided schemes whose lists depend on the advice and the node alone; the sheet lists three things that the claim does not give | `G1-excluder.md`, part 3; annex, Lemma A.6, Proposition A.7, Corollary A.8 | claimed; derived, not audited; not yet attacked |

The refuter line entered no new item in round 1. Its reply holds a counterexample to
the text of GO-4 and a form of its own for N48, claim 5 (`G1-refuter.md`, part 1).

## What stops a proof (items that the excluder line must respect)

| ID | Item | Where |
|---|---|---|
| GP-1 | Counting does not see the difference between the floor and the rule | N56, claim 6 (i) |
| GP-2 | Convex measures stop at rate $2\log m$ | N59, claim 5 (memory) |
| GP-3 | A proof must fail with memory | N50, claims 3 and 5 |
| GP-4 | A proof must fail for wide interfaces | N49 |
| GP-5 | A proof must leave room for K1 | N28 |
| GP-6 | Two bits make a rectangle monochromatic: hardness does not survive a restriction of both sides | N58, claim 3 |
| GP-7 | Leaves are rectangles and contain pairs with mute rows | N47, claim 1 |

## Targets

| ID | Line | Arena | Statement |
|---|---|---|---|
| GT-1 | excluder | GA-1 | With separated messages the saving is $O(1)$ for all $f$ and $g$ |
| GT-2 | excluder | GA-2 | With one-row messages the saving is $O(1)$; weak form: $O(\log m+\log n)$ |
| GT-3 | refuter | GA-2 | The saving of K1, or any saving that grows, with one-row messages only |
| GT-4 | both | GA-3 | The saving as a function of the length of advice from both sides |
| GT-5 | excluder | GA-6 | The interface law |
| GT-6 | refuter | GA-6 | A kernel with an interface of $c$ bits that saves more than any constant times $c+\log(rc)$ per level |
| GT-7 | refuter | GA-0 | A formula of depth 5 for $\mathrm{maj}_3\diamond\mathrm{maj}_3$ with negations; a formula of depth 7 for $\oplus_9$ |
| GT-8 | excluder | open question | Rung L1 of N59, for the candidate of N59, claim 8, or another kernel |
| GT-9 | refuter | open question | Rung U1 of N59 |

## Exchange table

| What stops one line | The question it puts to the other line |
|---|---|
| GO-1 | Excluder: which quantity charges hardness of combination only, and is zero on the encoding of GD-2? |
| GO-2 | Excluder: let the adversary redraw the input of a node, given its value, at any time. Which protocols are not hurt? |
| GO-3 | Excluder: make cancellation the strategy of the adversary. Does the outer game stay hard on the inputs where every sum of live rows cancels? |
| GO-4 | Both: how many contexts can one leaf serve? The refuter line looks for a small case in which a leaf serves two (GA-0). The excluder line bounds the number |
| GO-5 | Refuter: the wider form of N55, claim 5. Excluder: close it |
| GO-7 | Refuter: a scheme whose quality depends on both inputs and is still cheap to agree on. Excluder: which restrictions of both sides that a protocol can reach cheaply keep the game hard? |
| GP-2 | Refuter: is there a kernel of rate exactly $2\log m$ that is not built from parity? Excluder: the first step beyond the measures is GT-8 |
| GP-3 | Refuter: how little memory is enough? (GA-5, when awake) |
| GP-4 | Refuter: how narrow can an interface be and still give GT-6? |
| GP-5 | Both: which kernels have a term that pays for coins of one side, as K1 has? By GO-7 a generic kernel has none |
| GP-6 | Refuter: this is where a refuter must live: restrict both sides in many rows at once, cheaply. Excluder: show that this costs what it saves |
| GP-7 | Refuter: does any protocol that is correct on the hard family gain from rectangles with mute rows? |

Taken up in round 1:

- Row GO-7, by the excluder line (`G1-excluder.md`, part 2). The sheet's answer: the
  counting of N58, claim 1, carries over when Bob's side loses a few points (annex,
  Remark A.9, derived); "Counting does not reach the restrictions that a protocol
  reaches; the question stays open".
- Row GO-4, by the refuter line (`G1-refuter.md`, part 2). The sheet's answer: a leaf
  serves two classes of contexts already in a composed formula, so the count of
  contexts per leaf "does not separate a refuter from the composed formula". The sheet
  proposes another form of the question and asks a computation for it.

## Test set

Every new item is run against each case by its author (`RULES.md`, section 4, part 4).

| ID | Case | Value | Where |
|---|---|---|---|
| T1 | Parity of $b$ bits, $b$ a power of two | $D(\oplus_b^{\diamond k})=2k\log b$: no saving at any level | sheet K-15, 4.3 |
| T2 | And, or | $D(\wedge_b^{\diamond k})=\lceil k\log b\rceil$: savings by rounding only, for example $D(\wedge_{27})=5<3\,D(\wedge_3)$ | bound LB1 of sheet K-15b and the balanced formula |
| T3 | Kernel K1, threshold 2 | rate $\log n+O(1)$ against $D(T_2^n)=\log n+\log\log n\pm O(1)$ | N24 to N28 |
| T4 | Majority of three | $D_m(\mathrm{maj}_3\diamond\mathrm{maj}_3)=6=2\,D(\mathrm{maj}_3)$ | N57; sheet K-15b |
| T5 | The wide kernel | rate at most 2 with $D(H)\ge c-\log\log c-O(1)$ | N49 |
| T6 | Memory | every kernel at the floor for branching programs | N50, claim 3; waits for K-07 |
| T7 | A generic kernel | one-sided schemes save $O(1)$ | N58 |

A construction must not beat T1, T2, T4 or T7. A lemma must allow T2, T3, T5 and T6.

Round 1: the line that holds T7 asks that it be read as GO-7c (`G1-excluder.md`, parts
3 and 4). Until the judge audit of GO-7a to GO-7c an author who runs a construction
against T7 says against which reading. T6: the sheet K-07 has passed its audit.

## Log of rounds

| Round | Date | Runs | Entered | Stands | Struck | Promoted | Scoreboard |
|---|---|---|---|---|---|---|---|
| 0 | 13 Dec 2026 | 0 | the opening position | | | | as above |
| 1 | 14 Dec 2026 | 2 (runs 352, 353) | GO-7a, GO-7b, GO-7c (excluder); none (refuter) | GD-1 (in part), GD-2, GD-3, GD-4, GD-5; GO-1, GO-2, GO-3, GO-5, GO-6, GO-7 (the seed's text) | none; GO-4 is disputed | none | no end moved |

Chair's lines (the chair keeps this file; `RULES.md`, sections 8 and 9):

- 14 Dec 2026: arena GA-3 is awake. Its condition is met: K-14 passed its audit (run 316) and is ruled (`ledger/2026-12-14-K-14-chair-3.md`: the ceiling of N29 is proved). GA-4 stays asleep until K-29 passes, GA-5 until K-07 passes; the sheet of K-07 is handed in and not audited.
- 14 Dec 2026: arena GA-5 is awake. Its condition is met: the sheet of K-07 passed its audit (run 347; `notes/k/K-07-tree-evaluation.md`, sourced at the depths and in the versions it states). The definition of GA-5 is taken from the sources of that sheet. One observation of an audit on a printed proof is held (issue K-36) and is no item of the game. GA-4 stays asleep until K-29 passes.
- 14 Dec 2026, after round 1 (`RULES.md`, sections 3 and 9). Both sheets have all seven parts; one has no new item. The proofs of N58 are in an annex, by an allowance of the chair for this round: three pages did not hold them beside parts 1 and 2. What follows the round: (1) the audits of the notes K-27 and K-28, each with the attack sheets, as `WP-K2.md`, section 0, item 4, says; (2) one judge audit: GO-7a to GO-7c, with the refuter's reply on GO-7; (3) one scout run, on the question that both sheets ask: a source, read in the full text, for the largest depth of a function on $m$ bits in the De Morgan basis; it goes as a second run of K-32, after the audit of K-32. The computation that the refuter's sheet asks is not ordered in this round (one scout or computation run a round); it is kept for K-35, which waits for K-30. Round 2 follows in the next block, when these audits are handed in.
- 14 Dec 2026: the audits of the two notes behind the opening items (`WP-K2.md`, section 0, item 4), each made with the attack sheets of round 1.
  - Note K-27 (GD-2, GD-4, GD-5; GO-3, claim 2): **pass** on its first audit (run 361; `ledger/2026-12-14-K-27-auditor-1.md`), thirteen minor defects. These items now rest on a note that is derived and audited once. The audit confirms the points of both attack sheets on the note, except one that repeats a strict sign of a lemma where equality holds. The refuter's form of N48, claim 5, lies beside the note and is not audited.
  - Note K-28 (GO-1, GO-2, GO-4, GO-5): **fail** on its first audit (run 360; `ledger/2026-12-14-K-28-auditor-1.md`): three major defects, each local, fourteen minor. For the items, in the audit's words or close to them. GO-1: the last sentence of Corollary 3.4 (2) is false at $k=1$, inside its stated range; the audit holds the displayed inequalities for $k\ge1$ and the verdict on N51, claim 4; the refuter's sheet had read the corollary "for $k\ge2$" and did not report the difference. GO-5: one constant in the proof of Proposition 4.6 is false, and the stated rate holds by the audit's recomputation; the case $s=m-1$ follows from the proof of Proposition 4.7, so N55, claim 5, is open only for $s\ge m$. GO-2: Lemma 2.1 confirmed. GO-4: Propositions 6.2 to 6.4 confirmed, with one hypothesis not stated; the refuter's counterexample is confirmed by a rerun, and it refutes the text of row GO-4, which is taken from N54, claim 4, and is no statement of the note. The third major defect is in section 2.2 of the note (a lemma of the ruled note K-14 quoted without one hypothesis) and touches no item of the game.
  - The chair's reading of `RULES.md`, section 6, for these two notes: their audits run under `ops/PROTOCOL.md`: a fail returns the note for a repair and a diff read. No item is struck on the fail of a note while the repair is in work. An item is struck when the statement behind it falls in the diff read or in a judge audit. The owner may read it otherwise.
  - The note K-28 is in repair (run 364).
