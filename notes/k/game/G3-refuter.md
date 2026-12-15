# Round 3, refuter line (K-33, run 384)

Builder's move sheet, 14 Dec 2026. Everything argued here is **derived** (not audited).
Proofs: `notes/k/game/G3-refuter-annex.md`. Script and log:
`checks/G3-refuter_checks.py`, `.log` (computed; peak 0.01 GB, 6 s). Model as in
`G2-excluder.md`, part 0: De Morgan formulas, fan-in 2, depth in gates; arena GA-1 and
the hard family $\mathcal H$ as there. Orbits are those of
`notes/k/K-35b-separated-messages-small-cases.md` (in repair; its values are confirmed
by its audit, `ledger/2026-12-14-K-35-auditor-2.md`).

## 1. Reply

**The arena of GA1-A and GA1-B (part 0 of `G2-excluder.md`) against `RULES.md`, section
8.** The two are the same arena; neither is narrower.
- A message of several bits on $a$ (or on $X_k$) is a chain of one-bit nodes of one type.
- "The transcript fixes which" is "$\tau$ is a function of the node".
- The answer is fixed by the leaf, as in every deterministic protocol. It depends on
  nothing else.
- "Legal on $\mathcal H$" asks less than the rules' "correct on all inputs". So a lower
  bound for protocols legal on $\mathcal H$ covers more protocols, as section 8 allows
  ("a lower bound may use any family").
K-35b, section 1 reaches the same reading (derived, in repair).

**GA1-A** (annex of `G2-excluder.md`, section 1). *Statement:* well formed; no case of
the test set contradicts it. T2's rounding is not in GA-1, as its sheet says.
*Proof, step by step:*
- The pairs $(X^{(i,x)},Y^{(i,y)})$ lie in $\mathcal H$, and Alice's $V$-bits are
  constant on them.
- Rules 1 to 5 each lower $M=\log\#J+d$ by at most 1. In rule 4 this uses
  $\#J-1\ge\#J/2$. When $J$ becomes a singleton, $d$ is still $D(g)$, because the
  rectangles change only in rule 5.
- At a leaf, two indices in $J$ make the answer illegal. Then (R2) gives $d=0$.
No defect found.
*Small cases:* in K-35b every orbit with $f\in\{\wedge_m,\vee_m\}$ has
$c_{\mathcal H}=D(f)+D(g)$, and the other line's script gives 5 at $(3,5)$.
**Stands.** It does not extend to GA-2: item R3-1 costs 4 at $(3,5)$.

**GA1-B** (that annex, section 2). *Proof, step by step:*
- Lemma B.1, cases (i) to (iii), formulas checked. In (ii) the case where both
  $S^{c_1},T^{c_1}$ are empty is covered by $L'=L$.
- Outer mode: a $V$-bit by (R1); a fresh row killed on both sides by Lemma B.1, after
  which the bit is constant.
- A leaf in outer mode is impossible while $L\ge2$. The witness pair has the dead rows
  equal and the live rows free, so it lies in $\mathcal H$, and it has $X_k=Y_k$.
- The switch happens at $L=1$, after at least $\log\frac{L(f)+2}3$ nodes. Fresh rows have
  never been touched, so each live row starts at $D(P_i,Q_i)=D(g)$, also for $a_i=0$
  (as $D(\neg g)=D(g)$).
- Inner mode: each node lowers one row's $D$ by at most 1, so at least $D(g)$ nodes are
  needed on the answer row.
No defect found.
*Small cases:* no pair of K-35b lies below the bound. The seven open orbits are below.
**Stands.**

**The seven orbits that K-35b left open** ($(m,n)=(2,3)$, $f=\oplus_2$, $D(g)\ge3$).
The open question was whether they save 1. I decide four by hand: **48, 54, 56, 58 save
nothing**, $c_{\mathcal H}=c_{\rm all}=D(f)+D(g)$.
- Tool: annex, Lemma 1.1. A pair across $F$ at Hamming distance 1 always lies in
  $\mathcal H$. So Khrapchenko's count, $\#\text{leaves}\ge|E|^2/(|A'||B'|)$, binds
  every protocol legal on $\mathcal H$, in any arena.
- With product sets (annex, table) the count is $16.2$, $16.03$, $21.78$ and $36$.
  Each is above $2^{D(f)+D(g)-1}$.
- Orbit 58 is $\oplus_6$.
- Orbits 51, 52 and 53 stay open: the best counts found are $26.46$, $16$ and $9.6$
  (computed, log part A).
No saving was found in any of these orbits.

**GO-4a** (the row as its line now words it; note K-28, Propositions 6.2 to 6.4, derived
and audited). Sentences 2 and 3 are Propositions 6.3 (2) and 6.4 (3) for $h\diamond h$.
I checked them: the averaging over rows, and the fraction $L(h)/(2C\,L(h))$. If
$C<\frac12$ they hold vacuously. The first sentence, "every row carries at least $L(g)$
leaves, every column at least $L(f)$", lacks the hypotheses of Proposition 6.2: $f$
depends on input $i$ and $g$ is not constant (rows); $g$ depends on input $j$ and $f$ is
not constant (columns). Without them it is false: $f=y_1$ and $g=x_1$ on 2 bits each,
the formula $X_{11}$, row 2 carries no leaf, while $L(g)=1$. **Stands**, with "$f,g$ as
in N47" (both depend on all inputs) to be written into the row. This is a wording
point, not a defect of a proposition.

## 2. Lean

*GA1-A.* Closed: every saving in GA-1 for an outer AND or OR, in particular the
rounding of T2. Open: the same rounding with messages that see the vector and a row
together. R3-1 realizes it in GA-2, so the closure is a property of separation, not of
one-row messages.

*GA1-B.* Closed: in GA-1 every saving above $D(f)-\log_2\frac{L(f)+2}3$. In GA-1 a
saving can come only from the gap between the depth and the size of the outer function.
None is found in the small cases (K-35b, and the four orbits above). Together the two
lemmas say where a saving in a composition can come from: messages that join outer and
inner information. These are a bit on the vector and a row together (GA-2, R3-1), bits
on several rows (superposition, GD-4), or bits on the whole input (advice, GA-3,
GD-1/K1). My constructions must live there.

*GO-4a.* Closed: a formula at the size floor ($\le C\,m\,L(h)$ leaves) that keeps a
separate copy per context on most rows. Open: formulas of depth $C(m+k\log m)$ whose
size is not at the floor (round 1, scope), and models other than formulas (GA-5, R2-1).

**Row taken up: GP-7** ("does any protocol that is correct on the hard family gain from
rectangles with mute rows?"). Done, three answers:
- Every pair at distance 1 across $F$ lies in $\mathcal H$ (Lemma 1.1 (i)). So no lower
  bound that counts only such pairs can be lowered by mute rows.
- In every decided orbit of K-35b, $c_{\mathcal H}=c_{\rm all}$.
- In the four orbits decided here, $c_{\mathcal H}=c_{\rm all}$ again.
No gain was found. The question stays open beyond distance 1 and beyond these sizes.

## 3. New items

**R3-1 (construction; arena GA-2, and its form on paths).** Comes from the lean on
GA1-A above.
(a) For all $m,n\ge1$ there is a protocol of GA-2 for $\wedge_m\diamond\wedge_n$ (and for
$\vee_m\diamond\vee_n$), legal on every pair, of cost $\lceil\log_2(mn)\rceil=D(\wedge_{mn})$.
The saving $\lceil\log m\rceil+\lceil\log n\rceil-\lceil\log mn\rceil$ is 0 or 1. It is 1 at
$(3,5)$ and $(5,3)$, where GA1-A gives 5 for GA-1. If GA1-A stands, GA-2 is strictly
stronger than GA-1 there.
(b) For $h=\wedge_b$ and every $k\ge1$ there is a protocol for $h^{\diamond k}$, legal on
every pair, of cost $\lceil k\log_2b\rceil=D(\wedge_b^{\diamond k})$ (T2). Each message is
a function of the transcript and of the node inputs $z_v$ of the nodes on one
root-to-leaf path, fixed by the transcript. For $k=2$ this is GA-2.
- The saving $k\lceil\log b\rceil-\lceil k\log b\rceil$ grows linearly in $k$ when $b$ is
  not a power of 2 (for $b=3$ it is at least $0.41k-1$).
- It is the rounding of T2 and no more. It does not beat T2; it attains it.
- For GT-3 it gives a saving that grows with the number of levels, with messages on
  one path. It does not give one that grows with $m$ at two levels.
*Proof:* a binary search over the cells in row order (annex, section 2). Bob's target is
the first zero along first-zero children. The query "$\le p$" reads only $b$ and the row
of $p$ (in (b), the $z_v$ on $p$'s path).
*Computed:* all inputs at 8 sizes of (a); random inputs for (b) with $b=3$, $k\le8$, and
$b=5$, $k=3$ (log, part B).
*Status:* derived. In print: no search was made; the record is open.

## 4. Test set (T7 suspended)

- **T1** (parity): R3-1 is for AND and OR only; nothing is said about parity.
- **T2**: R3-1 attains $\lceil k\log b\rceil$ exactly and does not go below it.
- **T4** ($\mathrm{maj}_3$): not covered.
- **GO-7a, GO-7b, GO-7d** speak of generic kernels. AND fails (G2) of
  `G1-excluder-annex-N58.md`, being constant on large subcubes. No contradiction.
- **K-35** (monotone): the protocol of R3-1 is a monotone game. At $(3,3)$ it costs
  $4=D_m(\wedge_3)+D_m(\wedge_3)$, as K-35 has it.
- **K-35b** (GA-1): R3-1 is in GA-2. At $(2,2)$, $(3,2)$ and $(2,3)$ it saves 0, which
  agrees with the GA-1 values there.
- **Standing obstacles.** GO-1: no factorization. GO-2: only node inputs are read.
  GO-3: not of the guess-and-check shape (the formula is a balanced AND). GO-4a: the
  formula of R3-1 for $\wedge_{15}$ is read-once, so each row carries $L(g)$ leaves.
  GO-5: no identity. GO-6: AND is exactly self-similar and easy, as GO-6 says.
  GO-7a, GO-7b, GO-7d: above.

## 5. Depends on

- GA1-A (derived, not audited), only for "strictly stronger than GA-1" in R3-1 (a).
- K-35b (in repair; its values confirmed by audit), for the orbits and the comparison.
- T2 (sheet K-15b, audited), for $D(\wedge_b^{\diamond k})$.
- K-28 (derived, audited), for GO-4a.
- Lemma 1.1 is proved in the annex. Khrapchenko's bound is quoted only as the name of
  the counting.
- No printed source was read in this run.

## 6. Requests

- *Scout:* Khrapchenko's bound in its rectangle or protocol form, read in the full text
  with its page, to place Lemma 1.1 (ii) in print.
- *Computation:* the least cost in GA-2 for all pairs of non-constant $f,g$ at
  $(2,2)$, $(3,2)$, $(2,3)$, and at $(3,5)$ for $\wedge\diamond\wedge$, using the search
  of K-35b with GA-2 messages. Does GA-2 save anywhere beyond the rounding of AND and OR?

## 7. Not verified

- GA1-A and GA1-B are not audited. My "Stands" are attacks, not audits.
- The product sets and the local search only bound from below. "Not decided" for 51, 52
  and 53 says nothing about a saving there.
- The composed upper bound $D(f)+D(g)$ for the decided orbits is derived (`G2-excluder`,
  part 0).
- The rule "one path per message" for $k$ levels is my reading of `RULES.md`, section 8
  ("a claim for more than two levels says which node a message may depend on").
