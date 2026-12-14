# G1, excluder line (K-34, round 1)

Builder run 353, 14 Dec 2026. Opening position: GD-1 to GD-5 of `GAME.md`. Model unless
said otherwise: De Morgan formulas as in the opening paragraph of `e2/STATE.md` and
`notes/k/K-27-anatomy-of-a-refuter.md`, section 1 (gates $\wedge,\vee$ of fan-in 2,
literals at the leaves, no constants, depth in gates, non-uniform); deterministic
two-party protocols, cost the largest number of bits sent. $\log=\log_2$. Everything
here is derived or computed, and not audited.

## 1. Reply

**GD-1 (kernel K1; N24 to N28).** The parts in `notes/k/K-12-k-level-protocol.md` and
`notes/k/K-14-one-sided-coins.md` are proved for the statements that the rulings
`ledger/2026-12-13-K-12-chair-1.md` and `ledger/2026-12-14-K-14-chair-3.md` list. I saw
no defect and did not re-read them. Stands: for those statements. The part that rests on
`notes/k/K-13-lower-bounds.md` (derived, audited once): not attacked in this round.

**GD-2 (N49; K-27, section 2).** Statement: well formed for maps with $c$ output bits,
$D$ of the worst output bit; T1 is its case $c=1$, $\pi=\mathrm{id}$, where the bound
$2k$ equals $D(\oplus_{2^k})$ and claims no saving. Proof, step by step: Proposition 2.1
(identity by induction; depth $(c-1+\lceil\log c\rceil)+2k+(c-1+\lceil\log c\rceil)$,
Lemma 0b also at $t=1$); Lemma 2.2 (an additive bijection of $\mathbb F_2^c$ is linear;
the fibres are cosets $\rho\circ\mathrm{GL}$); Lemma 2.3
($C_{s-1}2^{s-1}(4c)^s<(32c)^s/8$ on $2c$ variables); Proposition 2.4 (the exponent
algebra, $\log(2^c!)\ge(c-\log e)2^c$, $|\mathrm{GL}|<2^{c^2}$). One remark for its
auditor, no defect: $d_\varepsilon(c)$ is not an integer; the first bound is monotone
in $d$, so it is read at $\lfloor d_\varepsilon\rfloor$, and $D>\lfloor d_\varepsilon\rfloor$
gives $D>d_\varepsilon$. The scripts of K-27 were not rerun. Stands.

**GD-3 (N50, claim 3).** Read against the audited sheet `notes/k/K-07-tree-evaluation.md`
(sections 2.1 and 7). (i) The printed problem has a table at every node; $h^{\diamond k}$
is the instance whose tables all equal the table of $h$, a special case. So "one table
for all nodes" is no break for $h^{\diamond k}$; it matters only for $T'_{m,k}$. (ii)
The seed's length $2^m+m^k$ is wrong for this road (K-07: it is that of $T'_{m,k}$ of
N37); with a table at each node the source's length is $m^k2^m$, and its logarithm is
still $m+k\log m$. (iii) Space $O(h\log d+d)$ for values of one bit is a scout's
substitution, marked in K-07, section 2.1; the version caveat there concerns the STOC
proof, not the journal version cited. (iv) The step from space to branching programs of
$2^{O(s)}$ states is listed by K-07 (CMW12, p. A:7); not read by me. Fixing the tables
as constants does not enlarge a branching program. The seed's conclusion is for
branching programs only. Stands, with the length corrected as in K-07.

**GD-4 (N48, claim 4; K-27, section 3.1).** Statement: a promise problem; its set of
pairs is not a rectangle, and it says nothing on pairs whose differences cancel in every
column. Proof checked: the invariant, $\lceil\log m\rceil$ rounds of 2 bits, (c) from
"no row is mute". Edges: $n=1$ (Bob sends 0 bits), $m=1$ (no rounds). One remark for the
auditor, no defect: the protocol as described sends $\bot$, so Bob's message has $n+1$
values; the bound $n+\lceil\log n\rceil+2\lceil\log m\rceil$ is that of the variant that
sends some $j$ always, which the note's definition of "a protocol on a set of pairs"
allows; for $n$ a power of 2 the two differ by one bit. T1 is not contradicted: the
protocol is not one for the whole game. Stands.

**GD-5 (N48, claim 1; K-27, section 3.2).** Proof checked; edge $t=m$ ($y$ empty, every
$f_c$ constant, an AND of $t$ conjuncts). Computed: every case with at most 3 variables,
$f,g$ depending on all inputs: 1908 cases, no violation, the bound attained in 256
(`checks/G1-excluder_small.py`, part B, log beside it). Where note and seed differ: the
note reads $D(f_c)=0$ for a constant $f_c$; the seed leaves it open. With
$D(\mathrm{const})=1$ ($z\wedge\neg z$) the bound only grows, so both readings are true.
Stands.

## 2. Lean

**GD-1.** No lemma of mine may exclude a saving of about $\log\log n$ per level for
$T_2^n$ under advice of one side (T3). My target for one-sided schemes is therefore
restricted to kernels without a monochromatic subcube of dimension $\lceil\log m\rceil+1$;
$T_2^n$ has one of dimension $n-2$. Condition (G2) of the annex does this.

**GD-2.** A lemma that charges the depth of the kernel per level is impossible for maps
with $c$ output bits: there $D(H)\approx c$ and the rate is at most 2. Every lemma of
mine is stated for one output bit, and the interface law (GT-5) must leave $O(c)$ per
level unpaid.

**GD-3.** A lemma whose proof also bounds branching programs is wrong. My items bound
formulas and protocols only, one level at a time; none of them speaks of memory.

**GD-4.** On the hard family a lower bound above $n+\lceil\log n\rceil+2\lceil\log m\rceil$
is impossible on pairs with an odd column. So a lower bound for the composition must be
proved on pairs where every column cancels (row GO-3), or must hold for $n$ large
against the bound. Not done in this round.

**GD-5.** A lemma of the form "$D(F)\ge D(f)+D(g)-O(1)$ for a partial composition with
$t$ composed rows" is impossible when $D(g)\ge\max_cD(f_c)$ and
$D(f)-t-\lceil\log(t+1)\rceil$ grows. A one-bit interface of $t$ rows costs at most
$t+\lceil\log(t+1)\rceil$; my lemmas charge the interface, not $D(f)$.

**Exchange table, row GO-7** (excluder: which restrictions of both sides that a
protocol can reach cheaply keep the game hard?). Done: the counting of N58, claim 1,
extends to Bob's side minus $s$ points, at the price $sm+3\log(s+1)$ in the threshold
(annex, Remark A.9; derived). So counting keeps the game hard when Bob loses at most
about $2^c/m$ points of $h^{-1}(0)$, a fraction about $2^{c-m}/m$. A prefix of $c_0$
bits leaves Bob a fraction about $2^{-c_0}$ on average. Counting does not reach the
restrictions that a protocol reaches; the question stays open (as GP-1 and GP-6 say).
