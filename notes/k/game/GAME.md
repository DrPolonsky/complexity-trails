# The game on trail C1: state

Round 0: the opening position of 13 Dec 2026, from package `WP-K2.md`. Statuses are
those of `e2/STATE.md` and of the sheets named. Nothing below is audited unless its
line says so.

Round 1 (14 Dec 2026) is entered by the chair: in the status cells of the standing
items, in the section "Items entered in round 1", under the scoreboard, the exchange
table and the test set, and in the log of rounds. The sheets are `G1-refuter.md` and
`G1-excluder.md`, with the annex `G1-excluder-annex-N58.md`; all derived, not audited.

Round 2 (14 Dec 2026) is entered likewise, with the section "Items entered in round
2". The sheets are `G2-refuter.md` and `G2-excluder.md`, each with one annex of proofs
(`G2-refuter-annex.md`, `G2-excluder-annex.md`); all derived, not audited.

Round 3 (14 Dec 2026) is entered likewise, with the section "Items entered in round
3". The sheets are `G3-refuter.md` and `G3-excluder.md`, each with one annex of proofs;
all derived, not audited. After round 3 the game rests at gate E2-K2.

## Scoreboard

| Arena | Measured | Refuter line holds | Excluder line holds |
|---|---|---|---|
| Open question | largest rate $t^*(m)$ of a kernel on $m$ bits | at most $m+\lceil\log m\rceil$ (N59, claim 2) | at least $2\log m$ (parity; N59, claim 4) |
| GA-0 | exact depths | $D(\mathrm{maj}_3\diamond\mathrm{maj}_3)\le6$; $D(\oplus_9)\le8$ (sheet K-15b) | $D(\mathrm{maj}_3\diamond\mathrm{maj}_3)\ge5$, and $=6$ for monotone formulas; $D(\oplus_9)\ge7$ (sheet K-15b; N57) |
| GA-1 | largest saving | 0 | nothing better than the general bounds for all $f,g$. On small cases, computed and audited (note K-35b, run 386): the saving is 0 for every pair with $(m,n)=(2,2)$ and $(3,2)$ and for 44 of 59 classes with $(2,3)$; seven classes with $f=\oplus_2$ and $D(g)\ge3$ are not decided (a saving of 1 is open there); $(3,3)$ not run. Passed the judge audit of run 387 (derived, audited once): for an outer AND or OR and every non-constant $g$ the largest saving is 0 (GA1-A); for all non-constant $f,g$ the cost is at least $\log_2\frac{L(f)+2}3+D(g)$ (GA1-B). All of this for protocols of the arena that are legal on the hard family |
| GA-2 | largest saving | 0 | nothing better than the general bounds |
| GA-3, one side | saving per level | about $\log\log n$ for kernel K1 (N28) | the ceiling of N29 in general (proved: note K-14). For a generic kernel no bound on the saving is held since the judge audit of 14 Dec (run 362): the entry "$O(1)$ (N58, claim 4)" is struck; GO-7a, GO-7b and GO-7d are held |
| GA-3, two sides | saving per level | as one side | open |
| GA-6 | saving per level, interface of $c$ bits | $D(H)-2$ with $D(H)\ge c-\log\log c-O(1)$ (N49) | open; target: $O(c+\log(rc))$ |
| GA-5 | rate of the length of a register program with a fixed set of instructions (the refuter's reading of the arena, `G2-refuter.md`) | with $m+3$ registers over $\mathbb F_{2^{\lceil\log(m+2)\rceil}}$: rate at most $\log(4m^2+2m)$ for every kernel (R2-1a; held correct by the judge audit of run 388) | open |
| GA-4 | asleep | | |

Round 1: no end moved. One entry is struck: in GA-3, one side, the excluder line's
"$O(1)$ for a generic kernel". Its own sheet gave it up in round 1, and the form it
put in its place (GO-7c) failed the judge audit (run 362). GA-5 is awake (the chair's
lines at the end).

Round 2: no end moved; no item of round 2 is audited, and none has been attacked yet.
Claimed: in GA-1, the lemmas GA1-A and GA1-B (excluder line); in GA-5, the
constructions R2-1 and R2-2 (refuter line), in an arena that the refuter's sheet
states from the sources of the sheet K-07 with a set of instructions of its own
reading. They stand in the table "Items entered in round 2".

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
| GO-4 | At the floor one set of leaves serves all contexts | N54; note K-28, section 6 | derived. Round 1: **disputed**. The refuter's sheet writes "Broken" for the text of this row read literally, with a counterexample, and "stand" for Propositions 6.2 to 6.4 of the note K-28. The excluder line answers in round 2 (`RULES.md`, section 6). Round 2: **struck** in this wording: conceded by its own line (`G2-excluder.md`, part 1). Entered again as GO-4a, in the words of the propositions that stand |
| GO-5 | No self-similar square for a generic kernel | N55; note K-28, section 4 | derived. Round 1: stands, as the note K-28 corrects it |
| GO-6 | Exact self-similarity makes a kernel easy | N36 | as there. Round 1: stands |
| GO-7 | One-sided schemes save $O(1)$ on a generic kernel | N58 | derived. Round 1: stands on the seed's text, in the scope that the refuter's sheet names (lists fixed by the advice alone). In the same round its own line restated it as GO-7a to GO-7c below and asks that it read as GO-7c, not "save $O(1)$". After the judge audit (run 362): **struck** in the form "save $O(1)$" (given up by its own line; not proved, by the audit). What is held of N58: GO-7a and GO-7b |

## Items entered in round 1

In the words of their sheet. The statements with every parameter are in the sheet and
its annex, not here.

| ID | Line | Item | Where | Life |
|---|---|---|---|---|
| GO-7a | excluder | N58, claim 1, "confirmed as stated": all but a fraction $0.82\cdot2^{-2m}$ of the kernels on $m$ bits meet condition (G1) of the sheet | `G1-excluder.md`, part 3; annex, Lemmas A.1 and A.2 | **passed** the judge audit (run 362), "given nothing": derived, audited once. No ruling yet |
| GO-7b | excluder | N58, claim 2, "corrected: add '$h$ non-constant'" | `G1-excluder.md`, part 3; annex, Proposition A.4 | **passed** the judge audit (run 362), "given nothing": derived, audited once; the counterexample to the seed's wording confirmed. No ruling yet |
| GO-7c | excluder | N58, claim 4, "corrected": a covering lemma, and a statement on one-sided schemes whose lists depend on the advice and the node alone; the sheet lists three things that the claim does not give | `G1-excluder.md`, part 3; annex, Lemma A.6, Proposition A.7, Corollary A.8 | **struck**: failed in the judge audit (run 362). The reasons, from the audit: (1) the reading that the sheet proposes for GO-7 and T7 ("the lists of a one-sided scheme cost $m-\log\log m-O(1)$ at all but few nodes") claims more than Proposition A.7 proves, which bounds the lists of one advice value only, outside a set of nodes; the audit's counterexample: one advice value given to a single input, whose lists cost $\lceil\log m\rceil$ at every node; (2) point (3) of the refuter's reply on GO-7 is right and is not met: names of unequal length are not covered. The audit holds Lemma A.6, Proposition A.7 and Corollary A.8 correct as stated; they may be entered again as stated |
| GO-7d | excluder; entered again by the chair on the owner's word of 14 Dec (`RULES.md`, section 10) | Lemma A.6, Proposition A.7 and Corollary A.8 of the annex, as stated there, and nothing beyond them: no reading "at all but few nodes", no "save $O(1)$", nothing on protocols | `G1-excluder-annex-N58.md` | held correct as stated by the judge audit of run 362: derived, audited once. On record from that audit: A.7 does not say that the advice value and the pattern it names are taken by some input (the proof gives it); the scheme must cover every node; names of unequal length are not covered (the refuter's point (3)) |

The refuter line entered no new item in round 1. Its reply holds a counterexample to
the text of GO-4 and a form of its own for N48, claim 5 (`G1-refuter.md`, part 1).

## Items entered in round 2

In the words of their sheet. The statements with every parameter are in the sheets and
their annexes, not here.

| ID | Line | Arena | Item | Where | Life |
|---|---|---|---|---|---|
| GO-4a | excluder | | The row GO-4 as its line now words it: "Every row carries at least $L(g)$ leaves, every column at least $L(f)$. A formula for $h\diamond h$ with at most $C\,m\,L(h)$ leaves has more than $m/2$ rows with at most $2C\,L(h)$ leaves; on such a row every live row context keeps at least the fraction $1/(2C)$ of the row's leaves; the same for columns, for contexts in which every row is live." | `G2-excluder.md`, part 1; note K-28, Propositions 6.2 to 6.4 | the propositions are derived and audited (note K-28, run 374); as a row of the game: claimed in this wording. Round 3: stands, with one point of wording from the refuter's sheet: its first sentence needs the hypotheses of Proposition 6.2 of the note K-28; without them the sheet gives a counterexample ($f=y_1$, $g=x_1$ on 2 bits) |
| GA1-A | excluder | GA-1 | Lemma: for $f\in\{\wedge_m,\vee_m\}$ and every non-constant $g$, every protocol of the arena that is legal on the hard family costs at least $\lceil\log m\rceil+D(g)=D(f)+D(g)$: the largest saving in the arena is 0 for these $f$ | `G2-excluder.md`, parts 0 and 3; annex, section 1 | Round 3: **stands** (the refuter's sheet: the proof read step by step, no defect; the arena of the sheet is the arena of the rules). **Passed** the judge audit (run 387), given nothing unaudited: derived, audited once. No ruling yet |
| GA1-B | excluder | GA-1 | Lemma: for all non-constant $f$ and $g$, every protocol of the arena that is legal on the hard family costs at least $\log_2\frac{L(f)+2}3+D(g)$. The sheet: target GT-1 then holds for every $f$ whose depth is within $O(1)$ of $\log L(f)$; "for the other $f$ the gap $D(f)-\log L(f)\ge0$ is what is left" | `G2-excluder.md`, part 3; annex, section 2 | Round 3: **stands** (the refuter's sheet: both modes read step by step, no defect). **Passed** the judge audit (run 387), given nothing unaudited: derived, audited once. No ruling yet. Its own line says in round 3 that GA1-C implies it. By the audit it leaves open a saving of up to $D(f)-\log_2\frac{L(f)+2}3$: target GT-1 is not proved for every $f$ |
| R2-1 | refuter | GA-5 | Construction: for every kernel $h$ on $m\ge2$ bits and every $k\ge1$, a register program over $\mathbb F_{2^r}$, $r=\lceil\log(m+2)\rceil$, with $m+3$ registers computes $h^{\diamond k}$ cleanly in length at most $(4m^2+2m)^{k-1}2^{m+7}m^3$; so the rate of the length is at most $\log(4m^2+2m)$. The sheet: "the recursion of Cook and Mertz", with one pool of registers for all levels | `G2-refuter.md`, the arena and part 3; annex, sections 2 and 3 | Round 3: **stands** (the excluder's sheet: correctness and every constant of the count checked; a simulator of its own, 10752 runs). The excluder's sheet adds: the arena is GA-5 of the rules with a set of instructions of the refuter's own reading; this item holds in the model of the source too. Judge audit (run 388): **struck** as entered: its last sentence in the sheet, a bound on the memory, has no proof and leaves out the space $c$ of the source's count (cm25, Definition 2.2 and Proposition 2.5); the reading $c=O(r)$ is not marked there. The audit holds the rest correct: entered again as R2-1a |
| R2-1a | refuter; entered again by the chair (`RULES.md`, section 10) | GA-5 | R2-1 without its sentence on memory: for every kernel $h$ on $m\ge2$ bits and every $k\ge1$, a program with $m+3$ registers over $\mathbb F_{2^r}$, $r=\lceil\log(m+2)\rceil$, built from the fixed set of six instructions of the sheet (its set V), computes $h^{\diamond k}$ cleanly in length at most $(4m^2+2m)^{k-1}2^{m+7}m^3$; so the rate of the length is at most $\log(4m^2+2m)$. Nothing on memory as a whole, on formula depth or on $\delta$ | `G2-refuter.md`, the arena and part 3; annex, sections 1 to 3 | held correct by the judge audit of run 388, "given nothing": derived, audited once. The audit's simulator: 535552 runs, all clean and within the bound. Sourced at the page: registers and clean computation (cm25, Definitions 2.1 and 2.3). The sheet's reading: the six instructions, the length as the cost, the rate; "in the source's unrestricted model one instruction suffices" |
| R2-2 | refuter | GA-5 | Construction, "the formula end": (a) a De Morgan formula of depth $D$ gives a program with 3 registers over $\mathbb F_2$ of length below $8\cdot4^D$; (b) a program with $s$ registers over $\mathbb F_{2^r}$ of length $t$ gives $D(f)\le\lceil\log t\rceil(sr+\lceil\log(sr+1)\rceil)$. So $\delta(h)/5\le\rho_{3,1}(h)\le2\delta(h)$ | `G2-refuter.md`, part 3; annex, section 4 | Round 3: **disputed**. The excluder's sheet writes "Broken" at one edge: (b) fails for a constant function (the one-instruction program for $f\equiv0$ gives $D(f)\le0$, and $D(0)=1$ without constants); with "for non-constant $f$" it lets (b) stand. It adds: (b) and "constant memory is the formula question" hold only for the refuter's set of instructions, and the two-sided inequality holds "only up to a constant factor". The refuter line answers in its next sheet. (a) "to be sourced" by its own sheet |

In its reply the refuter line conceded four points of its sheet of round 1 that the
audits did not confirm, and withdrew its paragraph of round 1 on GO-7. Its point on
names of unequal length stays open against any wider reading of GO-7d. The excluder
line let stand, each with one step that it supplied, the refuter's form of N48, claim
5, and its argument at $D(h)=2$; neither is an item.

## Items entered in round 3

In the words of their sheet. The statements with every parameter are in the sheets and
their annexes, not here.

| ID | Line | Arena | Item | Where | Life |
|---|---|---|---|---|---|
| GA1-C | excluder | GA-1 | Lemma: every protocol of the arena that is legal on the hard family costs at least $D_{\mathrm{sel}}(f)+D(g)\ge D(f)+D(g)-\lceil\log_2(D(f)+1)\rceil$, where $D_{\mathrm{sel}}$ is the depth of formulas with selector gates, as the sheet defines them. The sheet: "the weak form $O(\log m)$ of GT-1"; "GA1-C implies GA1-B" | `G3-excluder.md`, part 3; annex, section 2 | claimed; derived, not audited; not yet attacked |
| GA2-A | excluder | GA-2 | Lemma: every protocol of GA-2 that is legal on the hard family costs at least $\lceil D_{\mathrm{sel}}(f)/2\rceil+D(g)$. The sheet: "It is weak: it leaves half of the outer part" | `G3-excluder.md`, part 3; annex, section 3 | claimed; derived, not audited; not yet attacked |
| R3-1 | refuter | GA-2, and messages on one path | Construction: (a) a protocol of GA-2 for $\wedge_m\diamond\wedge_n$ (and for $\vee_m\diamond\vee_n$), legal on every pair, of cost $\lceil\log_2(mn)\rceil$: a saving of 0 or 1, 1 at $(3,5)$; (b) for $\wedge_b^{\diamond k}$ a protocol of cost $\lceil k\log_2b\rceil$ whose messages each read the node inputs on one path from the root. The sheet: "It is the rounding of T2 and no more. It does not beat T2; it attains it" | `G3-refuter.md`, part 3; annex, section 2 | claimed; derived, not audited; small cases computed by its author; not yet attacked |

In its reply of round 3 the refuter line also decided by hand four of the seven
classes that the note K-35b left open (no saving in them, by a count of Khrapchenko's
kind; derived, not audited; `G3-refuter.md`, part 1, and its annex, Lemma 1.1). Three
classes stay open.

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

Taken up in round 2:

- Row GO-2, by the excluder line (`G2-excluder.md`, part 2), in arena GA-1: the
  adversary of GA1-B redraws a row when a row message first touches it, "at a price of
  at most 1 in $\log(L+2)$ of the outer game". Open by the sheet: arena GA-2, for which
  it has "a sketch, not written out", entered as no item.
- Row GP-3, by the refuter line (`G2-refuter.md`, part 2): its items R2-1 and R2-2
  "give its two ends". Between about $m/\log m$ and $m\log m$ register bits the sheet
  says: open. It names, with the status open and as no target, that fewer register
  bits being enough for every kernel would be rung U1 of N59, a claim of the wall.

Taken up in round 3:

- Row GP-6, by the excluder line (`G3-excluder.md`, part 2): in GA-1 and GA-2,
  "restricting both sides of one row to the same value costs at most 1 in depth with
  selector gates and at most 2 in $D$".
- Row GP-7, by the refuter line (`G3-refuter.md`, part 2): "no gain found": bounds from
  pairs at distance 1 cannot be lowered by mute rows, and in every class that the note
  K-35b decides the least cost is the same on all pairs and on the hard family.

Row GP-5 ends with "By GO-7 a generic kernel has none". Since the judge audit of 14
Dec (run 362) that sentence has no ground: read the row without it.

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

T7 is suspended since the judge audit of 14 Dec (run 362): "save $O(1)$" is given up
by its own line and not proved, and the form put in its place (GO-7c) is struck.
`WP-K2.md`, section 10, item 6, foresaw the case: "If it fails, GO-7, T7 and one line
of the player brief go." Until the excluder line enters a statement on one-sided
schemes that passes an audit, a construction is run against T1, T2 and T4, and it must
not contradict GO-7a and GO-7b, which passed. The dispatch of a round says so in place
of the brief. T6: the sheet K-07 has passed its audit.

The owner confirmed the suspension on 14 Dec and had the statements that the judge
audit holds correct entered again: GO-7a, GO-7b and GO-7d. A construction must not
contradict them. For monotone formulas a construction must also not contradict the
25 values of the note K-35 (computed, audited): in each of those pairs the monotone
depth of the composition is the sum of the two depths.

## Log of rounds

| Round | Date | Runs | Entered | Stands | Struck | Promoted | Scoreboard |
|---|---|---|---|---|---|---|---|
| 0 | 13 Dec 2026 | 0 | the opening position | | | | as above |
| 1 | 14 Dec 2026 | 2 (runs 352, 353); then the audits of the notes K-27 and K-28 (runs 361, 360), one judge audit (run 362), one scout run (run 363) | GO-7a, GO-7b, GO-7c (excluder); none (refuter) | GD-1 (in part), GD-2, GD-3, GD-4, GD-5; GO-1, GO-2, GO-3, GO-5, GO-6, GO-7 (the seed's text) | GO-7c, and GO-7 in the form "save $O(1)$" (judge audit); GO-4 is disputed | GO-7a to GO-7c sent to a judge audit: GO-7a and GO-7b passed | no end moved; one entry of the excluder line struck (GA-3, one side) |
| 2 | 14 Dec 2026 | 2 (runs 375, 376); then one computation with its audit | GO-4a, GA1-A, GA1-B (excluder); R2-1, R2-2 (refuter) | GO-7a, GO-7b, GO-7d (no defect seen by the refuter line) | GO-4 in its opening wording (conceded by its line) | none: no item of this round has been attacked yet | no end moved |
| 3 | 14 Dec 2026 | 2 (runs 384, 385); then two judge audits (runs 387, 388) | GA1-C, GA2-A (excluder); R3-1 (refuter) | GA1-A, GA1-B, GO-4a (with one point of wording); R2-1 | none; R2-2 is disputed at one edge | GA1-A and GA1-B, and R2-1, sent to judge audits | GA-1 on small cases, by the audited note K-35b |

Chair's lines (the chair keeps this file; `RULES.md`, sections 8 and 9):

- 14 Dec 2026: arena GA-3 is awake. Its condition is met: K-14 passed its audit (run 316) and is ruled (`ledger/2026-12-14-K-14-chair-3.md`: the ceiling of N29 is proved). GA-4 stays asleep until K-29 passes, GA-5 until K-07 passes; the sheet of K-07 is handed in and not audited.
- 14 Dec 2026: arena GA-5 is awake. Its condition is met: the sheet of K-07 passed its audit (run 347; `notes/k/K-07-tree-evaluation.md`, sourced at the depths and in the versions it states). The definition of GA-5 is taken from the sources of that sheet. One observation of an audit on a printed proof is held (issue K-36) and is no item of the game. GA-4 stays asleep until K-29 passes.
- 14 Dec 2026, after round 1 (`RULES.md`, sections 3 and 9). Both sheets have all seven parts; one has no new item. The proofs of N58 are in an annex, by an allowance of the chair for this round: three pages did not hold them beside parts 1 and 2. What follows the round: (1) the audits of the notes K-27 and K-28, each with the attack sheets, as `WP-K2.md`, section 0, item 4, says; (2) one judge audit: GO-7a to GO-7c, with the refuter's reply on GO-7; (3) one scout run, on the question that both sheets ask: a source, read in the full text, for the largest depth of a function on $m$ bits in the De Morgan basis; it goes as a second run of K-32, after the audit of K-32. The computation that the refuter's sheet asks is not ordered in this round (one scout or computation run a round); it is kept for K-35, which waits for K-30. Round 2 follows in the next block, when these audits are handed in.
- 14 Dec 2026: the audits of the two notes behind the opening items (`WP-K2.md`, section 0, item 4), each made with the attack sheets of round 1.
  - Note K-27 (GD-2, GD-4, GD-5; GO-3, claim 2): **pass** on its first audit (run 361; `ledger/2026-12-14-K-27-auditor-1.md`), thirteen minor defects. These items now rest on a note that is derived and audited once. The audit confirms the points of both attack sheets on the note, except one that repeats a strict sign of a lemma where equality holds. The refuter's form of N48, claim 5, lies beside the note and is not audited.
  - Note K-28 (GO-1, GO-2, GO-4, GO-5): **fail** on its first audit (run 360; `ledger/2026-12-14-K-28-auditor-1.md`): three major defects, each local, fourteen minor. For the items, in the audit's words or close to them. GO-1: the last sentence of Corollary 3.4 (2) is false at $k=1$, inside its stated range; the audit holds the displayed inequalities for $k\ge1$ and the verdict on N51, claim 4; the refuter's sheet had read the corollary "for $k\ge2$" and did not report the difference. GO-5: one constant in the proof of Proposition 4.6 is false, and the stated rate holds by the audit's recomputation; the case $s=m-1$ follows from the proof of Proposition 4.7, so N55, claim 5, is open only for $s\ge m$. GO-2: Lemma 2.1 confirmed. GO-4: Propositions 6.2 to 6.4 confirmed, with one hypothesis not stated; the refuter's counterexample is confirmed by a rerun, and it refutes the text of row GO-4, which is taken from N54, claim 4, and is no statement of the note. The third major defect is in section 2.2 of the note (a lemma of the ruled note K-14 quoted without one hypothesis) and touches no item of the game.
  - The chair's reading of `RULES.md`, section 6, for these two notes: their audits run under `ops/PROTOCOL.md`: a fail returns the note for a repair and a diff read. No item is struck on the fail of a note while the repair is in work. An item is struck when the statement behind it falls in the diff read or in a judge audit. The owner may read it otherwise.
  - The note K-28 is in repair (run 364).
- 14 Dec 2026: the judge audit of GO-7a to GO-7c (run 362; `ledger/2026-12-14-K-34-auditor-1.md`, with its script and log). GO-7a: pass, given nothing. GO-7b: pass, given nothing. GO-7c: fail, on two major defects that are entered in its row; the audit holds Lemma A.6, Proposition A.7 and Corollary A.8 correct as stated, and finds the bound from memory used as a step nowhere. Six minor defects are listed there, among them two lines on the test set (T1, T2) that are false for small $m$. Of the five points of the refuter's reply on GO-7: (1), (2), (4), (5) are met by the annex; (3) is open. The refuter's own paragraph on GO-7 in its part 2 ("Closed: ...") is wrong as stated, by the audit: the level of protocols is not proved, and "$O(1)$" rests on memory. Entered above: GO-7c and the form "save $O(1)$" of GO-7 struck; the scoreboard cell of GA-3, one side; T7 suspended; row GP-5. Two items of the excluder line are struck in this round; one restates the other. GO-7a and GO-7b are derived and audited once; a ruling "proved" would follow a second, blind reading.
- 14 Dec 2026: the note K-28 failed its diff read (run 368; `ledger/2026-12-14-K-28-auditor-2.md`) on two new major defects, neither in a numbered statement or a proof: one sentence on the status of statements quoted from the note K-14 (section 2.2, which is behind no item of the game), and one number in a sentence of section 4 that differs from the log it cites (the sentence's conclusion holds). The seventeen defects of the first audit are closed: Corollary 3.4 (GO-1) is restated with its last sentence for $k\ge2$ and a statement for $k=1$; the constants of Proposition 4.6 (GO-5) are checked in exact arithmetic; a proposition for the case $s=m-1$ is added and holds, by the audit. No statement behind an item fell: no item is struck. The note is in a third run under the chair's ruling `ledger/2026-12-14-K-28-chair-1.md`.
- 14 Dec 2026: the scout run of round 1 is handed in and audited (runs 363 and 367; `notes/k/K-32-opening-of-the-game.md`, section 10; pass). The question of both sheets: the depth of an arbitrary function on $n$ bits in the De Morgan basis. In print, sourced, read on page images: for the basis in which each $\wedge$, $\vee$ and $\neg$ costs one unit of depth, the largest depth is $\lceil n-\log_2\log_2n+o(1)\rceil$ (Lozhkin 1983, Theorem 1, p. 118; no DOI; the copy and the read depth are in the sheet). Some steps of its proof were not checked, and one rests on a paper of 1978 of which no open copy was found. The step to the team's measure of depth (within 1 of that one) is the scout's own, confirmed by the audit. So the bound that N58, claim 4, took from memory is in print. Whether "saves $O(1)$" follows is settled by no source read in full, the sheet says; GO-7c stays struck on the grounds of the judge audit, which do not depend on this bound.
- 14 Dec 2026: the note K-28 **passed** its third audit (run 374; `ledger/2026-12-14-K-28-auditor-3.md`), three minor defects. The statements behind GO-1, GO-2, GO-4 and GO-5 are now derived and audited: GO-1 in the form of Corollary 3.4 as restated (its last sentence for $k\ge2$; a statement for $k=1$); GO-2 as Lemma 2.1; GO-5 with the constants checked in exact arithmetic, and N55, claim 5, open only for $s\ge m$; behind GO-4, Propositions 6.2 to 6.4. No item is struck. GO-4 stays disputed as to the wording of its row, which is taken from N54, claim 4: the excluder line answers in round 2.
- 14 Dec 2026: the first run of K-35 passed its audit (runs 366 and 371; `notes/k/K-35-small-cases-for-the-game.md`, computed). Arena GA-0, for monotone formulas only: for the 25 pairs of monotone functions $f,g$ on 3 bits that depend on all three (5 classes under permutations of the variables), $D_m(f\diamond g)=D_m(f)+D_m(g)$ in every pair: 16 pairs at depth 4, 8 at depth 5, and the majority with itself at 6. No pair saves. The auditor recomputed all 25 values by a method of its own. Nothing is computed there for formulas with negations or for three levels.
- 14 Dec 2026, 18:18: the owner's word of 16:57 (`notes/gates/e2-owner-word-2026-12-14-b.md`) applied to the game. Rules: `RULES.md`, section 10 (one annex per sheet, for proofs only; no striking while a note is in repair; the clock; what is entered again after an audit). T7 stays suspended; GO-7d is entered above. **Round 2, by the owner:** the excluder line aims at separated messages (arena GA-1, target GT-1); the refuter line aims at memory (arena GA-5, row GP-3 of the exchange table); no run is spent on N58, claim 4. The audits of round 1 are in, so round 2 starts.
- 14 Dec 2026, 18:36, after round 2 (`RULES.md`, sections 3, 9 and 10). Both sheets have all seven parts, each with one annex of proofs; the refuter's sheet has 189 lines against about 180. Each line followed the owner's aim: the excluder line entered two lemmas in arena GA-1, the refuter line two constructions in arena GA-5. No judge audit follows this round: by the rules an item is attacked by the other line before it goes to an auditor, and no item of round 2 has been attacked. Of the four requests of the two sheets one is ordered (one scout or computation run a round): the computation that the excluder's sheet asks, the least cost in arena GA-1 for the pairs of functions on 2 and 3 bits, as the second run of K-35; it tests GA1-A and GA1-B on small cases, and both lines can use it in round 3. Not ordered, kept on record: the refuter's scout question (the paper of Ben-Or and Cleve of 1992 in the full text, for R2-2 (a)), its computation (the least program lengths with 2, 3 and 4 registers for the squares of the kernels on 2 bits), and the excluder's scout question (whether the bound of GA1-A is in print for unrestricted protocols). For the gate: no "lean" paragraph of round 1 led to an item of the same line in round 2; the aims of round 2 were set by the owner. Round 3 starts when that computation and its audit are in.
- 14 Dec 2026, 19:27: the computation of round 2 is handed in and audited (runs 379 and 382; `notes/k/K-35b-separated-messages-small-cases.md`, partial). The audit **failed** the note on one major defect: it claims a written and checked protocol tree for every exact value, and seven exact values have none. The values are not in doubt: the auditor's own search agrees with the table on 430 of 430 values, its own evaluator on all 292 filed trees, and it confirms that the search covers the arena GA-1 and only it. What the table shows, for the sizes $(m,n)=(2,2)$ and $(3,2)$ in full and 44 of 59 classes of $(2,3)$: no pair below the bound of GA1-A or of GA1-B; in every decided class the least cost in the arena, on all pairs and on the hard family, is $D(f)+D(g)$: no saving. Not decided: seven classes with $f=\oplus_2$ and $D(g)\ge3$, where a saving of 1 is open; the size $(3,3)$ was not run. The largest gap between the least cost and the bound of GA1-B is 2.263, at $(3,2)$ with $D(f)=4$, $L(f)=8$. The note is in repair (run 383): by `RULES.md`, section 10, it is marked so; what rests on it is derived at most and moves no end of the scoreboard until the repair has passed. The audits of round 2 are in: round 3 starts (runs 384, 385).
- 14 Dec 2026, 19:37: the note K-35b **passed** its second audit (run 386; `ledger/2026-12-14-K-35-auditor-3.md`), as a partial note; it is no longer in repair. Entered in the scoreboard, arena GA-1: on the small cases that the table decides the saving is 0. In the audit's words: in GA-1 the least cost equals $D(f)+D(g)$, legal on all pairs and on the hard family alike, in all 13 classes of $(2,2)$, all 89 of $(3,2)$ and 44 of 59 of $(2,3)$, plus 7 more classes of $(2,3)$ on the hard family; each of the 299 exact values has a tree checked by an evaluator. GA1-A is tested on every class with an outer AND or OR, GA1-B on 13, 89 and 57 classes; neither is contradicted; "neither lemma is proved by this computation".
- 14 Dec 2026, 19:38, after round 3 (`RULES.md`, sections 3, 9 and 10). Both sheets have all seven parts, each with one annex of proofs, within three pages. Two judge audits are ordered, one for the allowance of round 2, which was not used, and one for round 3: the items that stand after the attacks of round 3: GA1-A with GA1-B (excluder line, arena GA-1), and R2-1 (refuter line, arena GA-5). R2-2 goes to no judge before its author has answered. The items of round 3 have not been attacked. Requests of round 3, not ordered before the gate: both sheets ask the least costs in arena GA-2 on small cases (a computation; it would test GA2-A and R3-1 (a)); the excluder's scout question (formulas with selector gates in print); the refuter's scout question (Khrapchenko's bound in the form of protocols, in the full text). For the gate, by the sheets' own words: one "lean" paragraph of an earlier round led to an item of the same line in a later round (the excluder's paragraph of round 2 on row GO-2, to GA2-A); GA1-C comes from a remark of the excluder's annex of round 2 and from the gap that the note K-35b measured; R3-1 comes from a lean paragraph of the same round. After the two judge audits the chair writes `notes/gates/e2-gate-K2.md`, and the game rests until the owner decides.
- 14 Dec 2026, 19:51: the judge audit of R2-1 (run 388; `ledger/2026-12-14-K-33-auditor-1.md`, with its simulator and log). R2-1 fails on one major defect, its sentence on memory; without that sentence it passes, "given nothing": it uses neither the printed proof of the main theorem of the source nor the paper that the sheet leaves "to be sourced". Entered above: R2-1 struck as entered; R2-1a entered again (`RULES.md`, section 10); a row for arena GA-5 in the scoreboard. Nine minor defects are listed in the audit, among them: one page number; the length in the line on T4 (34272, not 58352); "register sharing" is in the source (p. 12) and not the sheet's own; "the floor up to a factor 2" is above 2 at every $m$; this file's row had dropped the set of instructions, which the row R2-1a now names. Of the excluder's attack: right on correctness and on the count; it missed the sentence on memory.
- 14 Dec 2026, 19:52: the judge audit of GA1-A and GA1-B (run 387; `ledger/2026-12-14-K-34-auditor-2.md`, with its script and log). Both pass, "given nothing unaudited": they rest on the step from a protocol to a formula (Lemma A.3 of round 1, confirmed in run 362) and on the definition of the hard family (note K-27, section 4.1, audited). Entered above: the two rows, and the scoreboard of arena GA-1. Seven minor defects are listed in the audit, among them: the upper bound behind "the largest saving is 0" uses the step from a formula to a protocol, which the sheet neither proves nor cites (it is Lemma 0c of the note K-27); part 5 of the sheet says that no seed is used, but the hard family comes from N47; this file's row for GA1-A said "the saving is 0" and now says "the largest saving". The audit warns against one sentence of the refuter's lean paragraph on GA1-B ("the two lemmas say where a saving in a composition can come from"): it claims more than the lemmas do. In the audit's words: "Neither lemma says anything outside GA-1".
- 14 Dec 2026, 19:52: round 3 and its judge audits are in. The chair writes `notes/gates/e2-gate-K2.md`. **The game rests** until the owner decides at gate E2-K2: no round 4 is dispatched, and no run that a sheet of round 3 asked.
- 14 Dec 2026, 20:07: the two scout notes behind "what is in print" of the notes K-27 and K-28. The one of K-27 passed its second audit (run 392). The one of K-28 **failed** its first audit (run 391; `ledger/2026-12-14-K-28-auditor-4.md`): among four major defects, a preprint that the note missed states N53, claim 3, for the game (Kardeş and Rossman, arXiv 2609.01759v1, Theorem 4.2, by the audit's reading of a page image). N53 is behind no item of the game. For N54, claim 1 (behind GO-4a), the audit says that the step is printed, in a place other than the one the note names. Until the scout note is repaired, section 8 of the note K-28 is not to be quoted for what is in print. No item changes its life.
- 14 Dec 2026, 20:39: the scout note of K-28 passed its second audit (runs 395 and 396). What it now records as in print, by the audit: for N53, claim 3, at Hamming distance exactly $d$: Kardeş and Rossman, arXiv 2609.01759v1, Theorem 4.2, p. 11 (two rounds, $(k+1)\lceil\log n\rceil$ bits), read on a page image; the part for distance at most $d$: no source found. For N54, claim 1, the row half for an outer OR: a preprint of 2017 at the page the note names. For N51, N52 and N55: nothing; passages are set beside them. Section 8 of the builder note K-28 still quotes the scout note as it was: it is brought in line in a later run.
