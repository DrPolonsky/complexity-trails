# The game on trail C1: state

Round 0: the opening position of 13 Dec 2026, from package `WP-K2.md`. Statuses are
those of `e2/STATE.md` and of the sheets named. Nothing below is audited unless its
line says so.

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

## Standing items of the refuter line

| ID | Item | Where | Status |
|---|---|---|---|
| GD-1 | Advice of one side: kernel K1 | N24 to N28 | as in the package K1 |
| GD-2 | The wide kernel: hardness of encoding telescopes | N49 | derived |
| GD-3 | Memory: every kernel, for branching programs | N50, claim 3 | waits for K-07 |
| GD-4 | Superposition of rows: correct only where some column has an odd number of differing entries | N48, claim 4 | derived; not a refuter |
| GD-5 | Guessing the interface: costs the width of the interface | N48, claim 1 | derived; not a refuter |

## Standing items of the excluder line

| ID | Item | Where | Status |
|---|---|---|---|
| GO-1 | One bit is circular: no factorization of a one-bit kernel telescopes | N51 | derived |
| GO-2 | Node inputs are independent given their values | N52, claim 1 | derived |
| GO-3 | Guessing and checking costs at least the rule; sums of rows cancel | N48, claims 2 and 5 | derived |
| GO-4 | At the floor one set of leaves serves all contexts | N54 | derived |
| GO-5 | No self-similar square for a generic kernel | N55 | derived |
| GO-6 | Exact self-similarity makes a kernel easy | N36 | as there |
| GO-7 | One-sided schemes save $O(1)$ on a generic kernel | N58 | derived |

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

## Log of rounds

| Round | Date | Runs | Entered | Stands | Struck | Promoted | Scoreboard |
|---|---|---|---|---|---|---|---|
| 0 | 13 Dec 2026 | 0 | the opening position | | | | as above |

Chair's lines (the chair keeps this file; `RULES.md`, sections 8 and 9):

- 14 Dec 2026: arena GA-3 is awake. Its condition is met: K-14 passed its audit (run 316) and is ruled (`ledger/2026-12-14-K-14-chair-3.md`: the ceiling of N29 is proved). GA-4 stays asleep until K-29 passes, GA-5 until K-07 passes; the sheet of K-07 is handed in and not audited.
- 14 Dec 2026: arena GA-5 is awake. Its condition is met: the sheet of K-07 passed its audit (run 347; `notes/k/K-07-tree-evaluation.md`, sourced at the depths and in the versions it states). The definition of GA-5 is taken from the sources of that sheet. One observation of an audit on a printed proof is held (issue K-36) and is no item of the game. GA-4 stays asleep until K-29 passes.
