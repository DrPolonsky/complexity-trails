# Gate E2-1: the working target for $\mathsf{NC}^1$ against $\mathsf P$

Written by the chair on 14 Dec 2026, as the row E2-1 of `ops/PROTOCOL.md` asks. The
three pieces of evidence are audited since run 330. The chair prepares the evidence;
the owner decides.

**The owner decides:**

1. which form of the bridge statement is the working target;
2. whether the first-principles memo (issue R-05) starts;
3. which defined trail, if any, wakes (C3, C4, C5, C7; issues Z-22 to Z-25);
4. three questions on the wording of the charter that the reach table raised
   (section 5 below).

## The evidence

| Issue | File | Status |
| --- | --- | --- |
| M-10 | `notes/m/M-10-threshold-ledger.md` | audited-pass on its second audit (run 282); derived; eight minor defects open; its column 11 waits for P-03 |
| K-06 | `notes/k/K-06-bridge-needed.md` | audited-pass on its fourth audit (run 325), after the rulings `ledger/2026-12-13-K-06-chair-1.md` and `ledger/2026-12-14-K-06-chair-2.md`; derived; four pages; its part 6 is the builder's proposal; three minor defects open |
| R-01a | `notes/r/R-01-reach-table.md` | audited-pass on its third audit (run 330), after R-01 was split by the ruling `ledger/2026-12-13-R-01-chair-3.md`; derived; a record of what the audited files give for each lemma; three minor defects open |

**Not in the evidence.** The reach table names no wall as the stop of a lemma and gives
no verdict on hypothesis X2: after four failed audits of those columns the chair moved
them to issue R-04, as a draft that is not audited
(`notes/r/R-04-reading-columns-draft.md`). The analysis column of the ledger (P-03) is
not started. The source for "depth equals communication" is owed by K-01, which has
not run; the note says so in its part 2.

The note K-06 is the document to read. What follows only points into it.

## 1. The forms of the missing lemma (K-06, parts 3 and 4)

Statuses are those of the note.

| Form | What would give the target | Best proved in the same model | Gap, and what limits a proof |
| --- | --- | --- | --- |
| **Composition**, $H(t)$ and $H'(t)$ (ledger row LT1) | some functions $h_1,\dots,h_k$ on $m$ bits with $D(h_1\diamond\dots\diamond h_k)\ge k\,t(m)$ for all $k$, with $t(m)/\log m\to\infty$ ($H'$; $H$: one $h$ at all levels). The implication with all parameters is **proved** (K-04, Theorem 4 and Proposition 5), and so is a per-level sufficient condition (K-04, Lemma 7) | $2\log m$ per level (derived, audited) | $2\log m$ against $\omega(\log m)$ per level. For $H$ a limit on methods is **proved** (K-05, Corollary M): a method that survives oracle gates of fan-in $\log n$ certifies only $t(m)\le c(1+\log m)$. For $H'$ that limit is not recorded |
| **Circuit evaluation** (row LO8; Lipton, Williams 2013) | no circuits of size $n^{1.1}$ and depth $n^{1-\delta}$; the printed conclusion is $\mathsf{NC}\ne\mathsf P$; the step to the target is not audited | the source reports no lower bound | basis and size measure not stated in the source; a local witness is printed (Chen and others) |
| **Constant depth** (row LT3) | size $\exp(n^{\varepsilon_d})$ at each depth $d$ with $\sup_dd\,\varepsilon_d=\infty$ (derived, audited once) | $\varepsilon_d$ at most $1/(d-1)$: parity below it; two unrefereed preprints of 2026 at it | $\sup(d-1)\varepsilon_d=\infty$ against at most 1 |
| **Size at logarithmic depth** (rows LT5 to LT7; Allender, Koucký 2010) | size bounds at depth $O(\log n)$ for iterated matrix products: $n^{1+\varepsilon}$ (LT5), fixed polynomials (LT6, LT7); the step to the target is derived, audited | not stated in the source | for LT7 the source reports a conjecture under which the threshold is false |
| **Padding** (row LT4) | an equivalence with "no polynomial-size formulas", not an amplification (derived, audited once) | | |
| **The atom** (K-05, section 7) | Atom$(t)$: for two independent uniform functions $h,g$ on $m$ bits, $D(h\diamond g)\ge D(g)+t(m)$ with probability at least $\frac12$. Whether it implies or follows from $H$ or $H'$ is not argued | Atom(0) holds (derived, audited) | Atom$(t)$ is open for every $t\ge1$ |

## 2. The builder's proposal and the reasons against it (K-06, part 6)

**Proposed:** $H'(t)$ for some $t$ with $t(m)/\log m\to\infty$, with Atom(1) as its
test case. The reasons against, as the note states them at full strength:

1. It is the program of 1995 restated; every hypothesis of that kind in print is open.
2. Constant factors are worthless: the proved bounds are of the order of the floor.
3. Composition is not additive: for threshold 2, one term of the cost is paid once
   for all levels (K-12, Theorem 27, proved).
4. Locality: for $H$ the limit on methods is proved; a proof needs a method that fails
   with small oracle gates, and no depth bound of the sheets is stated to do so.
5. $H'$ is the less analysed form: its oracle form is not proved and its locality
   limit is not recorded. A critic would take $H(t)$, or first extend the limit.
6. The test case may not count: the relation of the atom to $H$ and $H'$ is not argued.

## 3. What has been ruled since the note was written (the chair's remarks)

These are the chair's. They are not evidence of this gate.

- Gate E2-K1 (`notes/gates/e2-gate-K1.md`) is open beside this one. K-14 is ruled: a
  device with coins of one player saves less than $\log m+\frac{0.472}{k}$ bits per
  level for any kernel. This bears on reason 3: the one proved case of a cost that is
  paid once cannot grow into a refuter of $H(t)$ with $t=\omega(\log m)$.
- The chair sees no audited ground for a form other than composition. It is the one
  form with a proved implication in all parameters and a gap measured in the same
  model. Between the two hypotheses the chair would take $H'(t)$ as the statement to
  aim at and $H(t)$ as the form in which the tools are proved, and would order the
  builder's first follow-up at once: extend Corollary M to $H'$.

## 4. The first-principles memo (R-05), and the trails

- **R-05** asks seven questions (section 6.3 of `e2/BOARD.md`). Audited inputs exist
  for question 1 (the atom) and question 5 (the lens), and in part for question 3.
  Question 2 (what any proof must do, wall by wall) needs R-04, which is a draft.
  Question 4 leans on K-07 (tree evaluation: handed in, not audited) and on the small
  cases (K-08; the second run of K-15, not audited). Question 6 needs P-03, question 7
  needs M-09: neither has started. The chair proposes: start R-05 now for questions 1,
  3 and 5 only, with a scout run first, and add the other questions as their inputs
  pass their audits.
- **The trails.** C3 (naturality of quantifier elimination), C4 (NP-complete problems
  by internal structure), C5 (shapes with partial symmetry; it continues expedition
  1) and C7 (the axiomatic lens) are defined and asleep. Each has a trail sheet issue
  (Z-22 to Z-25) that waits for this gate. Nothing in the evidence of this gate bears
  on them. The chair proposes to wake none while the two gates and the work
  packages hold the runs.

## 5. Three questions on the charter

They came out of the reach table and decide how R-04 classes its rows.

1. In hypothesis X2, "above linear size for circuits": general circuits only, or
   restricted classes too (threshold circuits of fixed depth, $\mathsf{AC}^0$)?
2. In test 5, may each oracle gate compute a function of its own, or is it one
   function per fan-in for the whole circuit?
3. Does a bound that survives oracle gates with a loss count as surviving?

## What stops and what goes on

R-05 and Z-22 to Z-25 stay stopped until the owner decides. The other lines go on: the
audits that are owed, K-27 to K-30, and R-04 once the three questions are answered.

## Decided by the owner

**14 Dec 2026, 05:38** (`notes/gates/e2-owner-word-2026-12-14.md`): the three questions
of section 5 are answered; the wording is in `e2/CHARTER.md`.

**14 Dec 2026, 16:57** (`notes/gates/e2-owner-word-2026-12-14-b.md`, items 7 to 9, with
the owner's confirmation of the chair's reading of item 7):

1. **The working target.** Aim at $H'(t)$. Prove the tools for $H(t)$. Extend Corollary
   M of the note K-05 to $H'$: issue K-37.
2. **The test case.** The target is a rate in the sense of seed N59. Its first rung,
   L1 (a kernel of rate at least $(2+\varepsilon)\log m$), takes the place of Atom(1)
   as the test case. Atom$(t)$ stays what the note K-05 says of it: open for every
   $t\ge1$, its relation to $H$ and $H'$ not argued.
3. **The first-principles memo (R-05)** starts after the weekly reset of Sunday 20 Dec,
   09:00, not before.
4. **The trails.** None wakes. C3, C4, C5 and C7 stay asleep; issues Z-22 to Z-25 stay
   stopped.

With this the gate is decided. Section "What stops and what goes on" above is
superseded for R-05: it waits for the weekly reset, not for the owner.

**Done since, on item 1** (14 Dec, runs 377 to 381): issue K-37,
`notes/k/K-37-corollary-M-for-H-prime.md`: derived, audited twice, not ruled. Corollary
M holds for $H'$. In the words of its second audit: take a depth bound that stays valid
with gates for any one function of fan-in at most $\lfloor\log n\rfloor$, each charged
$c\log\log n$, in any number; if it certifies $H'(t)$ from $m_0$, then
$t(m)<c\log(2m+\log m)$ for every $m\ge\max(m_0,2,\frac12\log n_1)$; so it certifies
$H'(t)$ for no $t$ with $t(m)/\log m\to\infty$. Against $H$ (K-05, proved:
$t(m)\le c(1+\log m)$): the same leading constant, and an added term of at most about
$0.338c$ that tends to 0. It says nothing about methods that fail with such gates. So
the sentence of section 1 above, "For $H'$ that limit is not recorded", is superseded:
it is recorded, with the status derived.

**A referee's reading, not yet confirmed** (14 Dec, run 389;
`ledger/2026-12-14-K-37-referee-1.md`): a referee who knew nothing of the history holds
every numbered statement of the note K-37 true and proved, and reports that the note
states its own result too weakly. The added term above, $c\log(1+\frac{\log m}{2m})$,
comes from one choice of the number of levels. With a smaller choice the note's own
Corollary M' (a) gives $t(m)\le c(1+\log m)$ for every $m\ge\max(m_0,4,\log n_1)$:
the bound that K-05 states for $H$. If the revision and its diff read confirm this, the
limit for $H'$ is the limit for $H$, with no excess. The revision, the diff read and a
ruling are owed first after the weekly reset.

**Confirmed and ruled** (14 Dec, runs 393 and 394; `ledger/2026-12-14-K-37-chair-1.md`):
the referee's reading holds. The builder added part (d) to Corollary M', and the
auditor read it as new text. The numbered statements of the note K-37 are **proved**.
For $H'$ the limit is the one that K-05 proves for $H$: $t(m)\le c(1+\log m)$ for every
$m\ge\max(m_0,\log n_1)$ with $m=2$ or $m\ge4$. The one value $m=3$ is a true
exception of this proof: there its bound is higher by less than $0.34c$. The earlier
bound, $t(m)<c\log(2m+\log m)$, holds from $\frac12\log n_1$ on and is the weaker
where both hold. So the paragraph "Done since, on item 1" above gives the weaker of the
two bounds; this paragraph supersedes it.
