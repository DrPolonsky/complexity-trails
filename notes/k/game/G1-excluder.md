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

## 3. New item: N58, claims 1, 2 and 4 (GO-7), corrected

The statements, with every parameter. The proofs are in the annex
`notes/k/game/G1-excluder-annex-N58.md` (allowance of the chair; part 7). Model: section
0 of the annex (De Morgan formulas, depth in gates, no constants, non-uniform;
deterministic protocols; $h$ uniform on $m$ bits). *$P$ solves the game on $A\times B$*:
on every $(x,y)\in A\times B$, Alice holding $x$, the output $i$ has $x_i\ne y_i$.
$\mathcal G_m$: the $h$ with (G1) every $\varphi$ with $D(\varphi)\le d$ and
$\varphi\le h$ accepts fewer than $2^d(3+\log m)+2m$ inputs, for every $d\ge0$, and the
same for $\neg h$; (G2) $h$ is constant on no subcube of dimension $\lceil\log m\rceil+1$;
(G3) $\#h^{-1}(b)\ge2^{m-1}(1-1/m)$ for both $b$.

- **Claim 1 (Lemma A.1, A.2). Confirmed as stated.** For every $m\ge1$, all but a
  fraction $0.82\cdot2^{-2m}$ of $h$ meet (G1); for $m\ge2$, all but a fraction
  $0.82\cdot2^{-2m}+2(3/4)^m+m^22^{-m}$ lie in $\mathcal G_m$. The count is of functions:
  at most $\frac12(4m)^{2^d}$ have $D\le d$ (padding to a complete tree).
- **Claim 2 (Proposition A.4). Corrected: add "$h$ non-constant".** For all $m\ge2$, all
  $h$ with (G1) that are not constant, all $G\subseteq h^{-1}(1)$ with $\#G\ge4m$ and all
  $P$ solving the game on $G\times h^{-1}(0)$:
  $c(P)>\log\#G-1-\log(3+\log m)\ge\log\#G-\log\log m-3$; the same for
  $G\subseteq h^{-1}(0)$ against $h^{-1}(1)$. Without "non-constant" the seed fails:
  $m=4$, $h\equiv1$ meets (G1), $G=\{0,1\}^4$, the game on $G\times\emptyset$ costs 0,
  and $\log16-\log\log4-3=0$ (script, part E). Every $h\in\mathcal G_m$ is non-constant.
- **Claim 4 (Lemma A.6, Proposition A.7). Corrected.** *Covering:* for $m\ge2$, $h$ with
  (G1) and (G2), $b\in\{0,1\}$, $\emptyset\ne U\subseteq h^{-1}(b)$, and a list
  $((G_j,P_j))_j$ with $G_j\subseteq h^{-1}(b)$, $P_j$ solving the game on
  $G_j\times h^{-1}(1-b)$, $U\subseteq\bigcup G_j$:
  $\log\#S+\max_jc(P_j)>\log\#U-\log\log m-3$. *Scheme:* for $k\ge2$, $N=m^{k-1}$, a
  one-sided scheme with advice of $\alpha$ bits is a map $a$ from
  $(h^{\diamond k})^{-1}(1)$ to $\{0,1\}^\alpha$ and lists $S^b_{a,v}$, one for each
  advice $a$, node $v$ of the lowest inner level and value $b$, such that $x_v$ lies in a
  set of $S^{h(x_v)}_{a(x),v}$ for every $x$ and $v$; the cost of a list is
  $\lceil\log\#S\rceil+\max c(P)$. Then for $m\ge2$, $h\in\mathcal G_m$, every
  $k\ge2$, $\alpha\ge0$, $\lambda>0$ and every such scheme there are $a$, $\beta$ and a
  set $W$ of nodes with $\lambda\#W<\alpha$ (or $W=\emptyset$) such that at every node
  $v\notin W$ the list $S^{\beta_v}_{a,v}$ costs more than
  $m-\log\log m-4-\lambda-2/m$. With $\lambda=\alpha/N$, $1\le\alpha\le N$: some node
  costs more than $m-\log\log m-4-\alpha/N-2/m$. The seed had $-(\alpha+2)/N$ in place
  of $-\alpha/N-2/m$ (it used "a quarter of the trees have value 1", not proved here).
  **What claim 4 does not give.** (i) That a protocol for $h^{\diamond k}$ using the
  scheme pays this cost on some input: the protocol chooses its node. (ii) "Saves
  $O(1)$": proved only against $D(h)\le m-1+\lceil\log m\rceil$ (Corollary A.8), so the
  saving against $D(h)$ is less than $\lceil\log m\rceil+\log\log m+4+2/m$ for
  $\alpha\le N$; $O(1)$ needs $D(h)\le m-\log\log m+O(1)$ in De Morgan depth, from
  memory (cited for the basis $B_2$ only; annex, end of section 3). (iii) A list that
  may depend on Bob's messages: not covered. So GO-7 and T7 should read "the lists of a
  one-sided scheme cost $m-\log\log m-O(1)$ at all but few nodes", not "save $O(1)$".

## 4. Test set (for the item of part 3)

- T1, parity: $\oplus_m\notin\mathcal G_m$ for large $m$: $\varphi=\oplus_m$ has depth at
  most $2\lceil\log m\rceil$ and accepts $2^{m-1}>4m^2(3+\log m)+2m$, so (G1) fails. The
  item says nothing about parity.
- T2, and, or: $\wedge_m$ has one 1 and fails (G3) and (G2). Rounding is untouched.
- T3, kernel K1: $T_2^n$ is 1 on the subcube $x_1=x_2=1$ of dimension $n-2$, which
  exceeds $\lceil\log n\rceil$ for $n\ge5$; it fails (G2). The saving of K1 is allowed.
- T4, $\mathrm{maj}_3$: it lies in $\mathcal G_3$ ((G1) is empty at $m=3$), but the item
  is empty there: claim 2 needs $\#G\ge12>8$, and the bound of claim 4 is negative. No
  contradiction with $D_m(\mathrm{maj}_3\diamond\mathrm{maj}_3)=6$.
- T5, the wide kernel: the item is for one output bit; $H$ has $c$. Not touched.
- T6, memory: the item bounds formulas and protocols at one level; branching programs
  are not touched.
- T7, a generic kernel: this item is behind T7; T7 should be read as corrected in part 3.
- The wall: no rate is claimed; each statement is about one level. Not reached.

## 5. Depends on

- Rulings `ledger/2026-12-13-K-12-chair-1.md`, `ledger/2026-12-14-K-14-chair-3.md`
  (proved statements; GD-1 only). `notes/k/K-07-tree-evaluation.md` (sourced, audited;
  GD-3 only). `notes/k/K-15b-tiny-bases.md` (computed, audited; values of T1 cited by
  K-27).
- `notes/k/K-27-anatomy-of-a-refuter.md` (handed in, not audited): the object of the
  attacks on GD-2, GD-4, GD-5, and the words of the model. No lemma of it is used in
  the annex: Lemma A.3, the walk of Corollary A.8 and the formula in disjunctive normal
  form are proved there again.
- `notes/k/K-32-opening-of-the-game.md` (scout note, not audited), section 4(a): only
  for the mark on the bound from memory. Section 6: no source found that states claim 2,
  after the searches listed there (terms: "one-sided" approximation, "random function",
  "subrectangle", "implicant", "fortified", "fortification", "Karchmer-Wigderson"); the
  record is open.
- Seeds N48, N49, N50, N58: under test, not used.
- `checks/G1-excluder_small.py`, log `checks/G1-excluder_small.log` (computed, not
  audited; 1 s, peak 0.01 GB).
- Status of the item: derived.

## 6. Requests

- Scout: a primary source, read in the full text with its page, for an upper bound
  $D(h)\le m-\log\log m+O(1)$ for every $h$ on $m$ bits in De Morgan depth (gates
  $\wedge,\vee$, negations at the inputs), or the bound that holds in that basis. It
  decides whether claim 4 gives $O(1)$ or $O(\log m)$.
- Computation: none.

## 7. Not verified

- Every proof of the annex: derived, not audited. The proofs are in the annex because
  three pages do not hold them beside parts 1 and 2 (allowance of the chair).
- That a protocol which uses a one-sided scheme pays the cost of Proposition A.7 on some
  input: not proved (part 3, (i)).
- The bound $D(h)\le m-\log\log m+O(1)$: memory; not a step of any proof here.
- GD-2, GD-4, GD-5: read step by step; the scripts of K-27 were not rerun. Part B of my
  script covers at most 3 variables.
- GD-3: the step from space to branching programs (CMW12, p. A:7) and the space bound for
  values of one bit are taken from K-07 as it reports them; I did not read the sources.
- GD-1: the rulings were read in their heads only; K-13 not attacked.
