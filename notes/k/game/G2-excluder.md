# G2, excluder line (K-34, round 2)

Builder run 376, 14 Dec 2026. Aim of the round (owner): arena GA-1, target GT-1. Model:
De Morgan formulas ($\wedge,\vee$ of fan-in 2, literals at the leaves, no constants,
depth in gates, non-uniform), as in `e2/STATE.md`. $\log=\log_2$. Everything here is
derived (not audited) or computed (script and log named). Proofs: annex
`notes/k/game/G2-excluder-annex.md`.

## 0. The arena GA-1, stated

- **Functions.** $f$ on $m$ bits and $g$ on $n$ bits, both non-constant. Alice holds
  $X\in\{0,1\}^{m\times n}$ with $(f\diamond g)(X)=1$, Bob holds $Y$ with
  $(f\diamond g)(Y)=0$; $a=g(X)$, $b=g(Y)$ are their vectors of inner values. Answer:
  $(i,j)$ with $X_{ij}\ne Y_{ij}$.
- **Messages.** A deterministic protocol is a binary tree. Each inner node $u$ (that is,
  each transcript so far) carries a speaker and a *type* $\tau(u)\in\{V,R_1,\dots,R_m\}$.
  The bit sent at $u$ is $\beta_u(a)$ if $\tau(u)=V$, and $\beta_u(X_k)$ if
  $\tau(u)=R_k$ (Bob: $b$, $Y_k$). "The transcript fixes which" means: $\tau$ is a
  function of the node. A message of several bits is a chain of such nodes.
- **Correctness.** Upper bounds: legal on every pair. Lower bounds here: for protocols
  that are legal on the hard family $\mathcal H$ of N47 (no mute row:
  $a_i=b_i\Rightarrow X_i=Y_i$), which includes the protocols legal on every pair.
- **Measure.** The cost is the depth of the tree. The *saving* is $D(f)+D(g)$ minus the
  least cost. The composed protocol (play $KW_f$ on $a,b$ by $V$-bits, then $KW_g$ on the
  row found by $R_i$-bits) lies in the arena: the saving is at least 0.
- **In print.** `notes/k/K-32-opening-of-the-game.md`, section 5 (sourced, audited): no
  source found that defines or bounds protocols with this restriction, after the search
  recorded there; the neighbours in print restrict the answer (strong composition) or
  the model of rounds (partially half-duplex), not what a message depends on. So the
  arena is not closed by any source read; the record is open.

## 1. Reply

**GO-4 (the text of the row).** Conceded: the counterexample of `G1-refuter.md`
($h_m=y_1\oplus(y_2\wedge\dots\wedge y_m)$, a composed formula at $C=4$ whose two context
classes keep disjoint sets) refutes "one set of leaves serves all contexts" and "the
composed formula is the opposite extreme"; the audit of K-28 reran it. The row should
read, in the words of Propositions 6.2 to 6.4 of `notes/k/K-28-one-bit-obstruction.md`
(derived, audited): *"Every row carries at least $L(g)$ leaves, every column at least
$L(f)$. A formula for $h\diamond h$ with at most $C\,m\,L(h)$ leaves has more than $m/2$
rows with at most $2C\,L(h)$ leaves; on such a row every live row context keeps at
least the fraction $1/(2C)$ of the row's leaves; the same for columns, for contexts in
which every row is live."* The refuter's averaging form may follow it: for every
distribution on those contexts some leaf of the row is kept with probability at least
$1/(2C)$ (expected kept at least $L(g)$ of at most $2C\,L(g)$; checked).

**The refuter's form of N48, claim 5 (under GO-3).** Statement checked: with $r^0,r^1$
differing only at $j_0$, $g(r^c)=c$, the pairs $X_i=r^{a_i}$, $Y_i=r^{b_i}$ lie in
$\mathcal H$, and $L(X)\oplus L(Y)=\bigoplus_i L_{i,j_0}(a_i\oplus b_i)$ for every linear
form $L$, since $r^{a_i}_j\oplus r^{b_i}_j=(a_i\oplus b_i)[j=j_0]$. The step the sheet left
unchecked: a protocol for the parity game of cost $c$ gives a formula of depth $c$ with
parity leaves. It holds by the induction of Lemma A.3 of round 1: at a leaf with output
$S$, $\bigoplus_S$ is constant on Alice's side and the other constant on Bob's; $S\ne\emptyset$
because both sides are nonempty. Then $D(f)\le D_\oplus(f)+2\lceil\log m\rceil$ (a parity of
at most $m$ literals has depth at most $2\lceil\log m\rceil$, its negation too). Stands.

**The argument at $D(h)=2$ (under GO-1).** One step is missing and holds: "some $\nu_j$
is a gate on literals of two variables". A $\nu_j$ of depth 1 may be a constant
($y\wedge\neg y$). If every $\nu_j$ were a literal or a constant, a formula for $\rho$
with these substituted (constants simplified, depth not increased) would give
$D(h)\le D(\rho)\le1$. So some $\nu_j$ is a non-constant gate on two distinct
variables. The rest checked: $M_j$ depends on both blocks on $R^m$ (as $\rho$ is not
constant on $\nu(\{0,1\}^m)\subseteq R$), a formula of depth at most 1 for it is
$\ell_a\star'\ell_b$; with $r_b$ neutral it equals $\ell_a$ or a constant on $R$, and
$\lambda\rho$ is not constant there, so $D(\rho)=0$ in the sense of K-28 (partial
functions). Stands, with that step.

## 2. Lean

**GO-4, conceded.** My lemmas may not use "one set of leaves serves all contexts". What
holds is a fraction per context (Proposition 6.4 (3)), no more. Nothing of mine rested on
the row text.

**Claim 5, the refuter's form.** Protocols that output a linear form are closed in the
hard family up to $2\lceil\log m\rceil$. For my arena it forces nothing new: a message
of GA-1 never depends on two rows, so superposition of rows (GD-4) is outside GA-1 by
definition. It tells me where GA-1 ends: GT-1 says nothing on linear messages.

**$D(h)=2$.** Closes the smallest case of GO-1 on the other line's side. My target is
not changed by it.

**Exchange table, row GO-2** (let the adversary redraw the input of a node, given its
value, at any time: which protocols are not hurt?). Done, in GA-1: the adversary of
GA1-B redraws a row when a row message first touches it: it fixes the row on both sides
to one string of one value (it "kills" the row), at a price of at most 1 in
$\log(L+2)$ of the outer game (annex, Lemma B.1). Messages on the vector of inner values
are not hurt by a redraw. Protocols not hurt at all: those whose row messages come after
the outer game is settled; the composed protocol is one. Open: GA-2, where one bit sees
the vector and a row at once. There a killed row leaves a bit on the vector, so one node
can cost 2 in $\log(L+2)$ (a kill and a split), once per row. A sketch, not written
out: this gives about half the outer part, or the outer part minus $m$. Not an item.

## 3. New items

**GA1-A (lemma; outer AND or OR).** Arena GA-1 as in part 0. For every $m\ge1$, every
$n\ge1$, every non-constant $g$ on $n$ bits, and $f\in\{\wedge_m,\vee_m\}$: every
protocol of the arena that is legal on $\mathcal H$ has cost at least
$\lceil\log m\rceil+D(g)=D(f)+D(g)$. So the largest saving in GA-1 for these $f$ is 0,
for every $g$. Proof: annex, section 1 (an adversary with the measure $\log\#J+d$).
Computed (`checks/G2-excluder_and.py`, log; 10 s, peak 0.04 GB): for $g=\wedge_n$ the
least depth on the pairs with one zero, by exhaustive search, equals
$\lceil\log m\rceil+\lceil\log n\rceil$ at seven $(m,n)$, among them $(3,5)$, where it is
5 and $D(\wedge_{15})=4$.

**GA1-B (lemma; every outer function).** Arena GA-1 as in part 0. For every $m,n\ge1$
and all non-constant $f$ on $m$ bits and $g$ on $n$ bits: every protocol of the arena
that is legal on $\mathcal H$ has cost at least
$$\log_2\frac{L(f)+2}{3}+D(g).$$
So the saving in GA-1 is at most $D(f)-\log_2\frac{L(f)+2}3$, for all $f$ and $g$. Proof:
annex, section 2 (outer mode with the measure $\log(L+2)$ and killed rows; inner mode on
the live rows of one fixed pair $a,b$). Consequence for GT-1: the saving is less than
$\log3+(D(f)-\log L(f))$; so GT-1 holds for every $f$ whose depth is within $O(1)$ of
the logarithm of its size. For the other $f$ the gap $D(f)-\log L(f)\ge0$ is what is
left. The bound never exceeds $D(f)+D(g)$, since $L(f)\le2^{D(f)}$.

Both are lemmas with proofs. Neither is a claim of the wall: both bound one composition
of two functions in a restricted arena.

## 4. Test set

- T2 (and, or). The protocol of the rounding is not one of GA-1: for
  $\wedge_{15}=\wedge_3\diamond\wedge_5$ Bob names one of 15 cells in 4 bits, and his
  bits depend on all rows. GA1-A says that no protocol of GA-1 rounds: it gives 5 there
  (the script finds 5). Outside GA-1 the lemmas say nothing, so the rounding of T2
  stands. Small: $m=1$ gives $D(g)$; $m=2$ gives $1+D(g)$; $n=1$ ($g$ a literal) gives
  $\lceil\log m\rceil=D(\wedge_m)$; all attained by the composed protocol. GA1-B at
  $f=\wedge_m$: $\log\frac{m+2}3+D(g)$, below the true value.
- T3 (kernel K1). Its protocol (notes K-12, K-14) begins with advice: a message on the
  whole input. That is no message of GA-1 (arena GA-3). The lemmas speak of GA-1 only,
  and of two levels. No contradiction.
- T5 (the wide kernel). Its interface has $c$ bits; GA-1 is defined for inner values of
  one bit. Not touched.
- T6 (memory). Branching programs are no protocols of GA-1. Not touched.
- T1, T4 (not asked; checked). Parity: with $L(\oplus_m)\ge m^2$ for $m$ a power of 2
  (Khrapchenko's bound as argued in `notes/k/K-15-kernel-K1-computations.md`, 4.3,
  audited sheet), GA1-B gives saving at most $2\log m-\log\frac{m^2+2}3<\log3$, so at
  most 1; no contradiction with T1 (saving 0). $\mathrm{maj}_3$: with
  $L(\mathrm{maj}_3)=5$ (`notes/k/K-18-self-composition-table.md`, audited) GA1-B gives
  cost at least $\log\frac73+3$, so at least 5; the composed protocol gives 6; no
  contradiction with $D(\mathrm{maj}_3\diamond\mathrm{maj}_3)\ge5$ (T4).
- GO-7a, GO-7b, GO-7d: one function, one level, one-sided sets; the lemmas speak of
  compositions in GA-1. No contradiction. K-35: the lemmas say nothing on monotone
  formulas.

## 5. Depends on

- Lemma A.3 of round 1 (protocol to formula; audited once, passed): (R1) and (R2) of the
  annex are its two steps.
- `notes/k/K-28-one-bit-obstruction.md` (derived, audited): Propositions 6.2 to 6.4
  (GO-4), section 3 (GO-1). `notes/k/K-32-opening-of-the-game.md`, section 5 (sourced,
  audited): print. `notes/k/K-15-kernel-K1-computations.md`, 4.3 (audited): a test line
  only.
- `G1-refuter.md` (not audited): the object of part 1.
- No seed is used. No printed source was read in this run.
- Status of GA1-A and GA1-B: derived.

## 6. Requests

- Scout: is $D(\vee_m\diamond g)\ge\lceil\log m\rceil+D(g)-O(1)$ for every $g$, with
  unrestricted protocols, in print (full text, page)? If yes, GA1-A is a case of it; if
  only for formula size, say so.
- Computation (arena GA-0 for GA-1): the least cost in GA-1 for all pairs of
  non-constant $f,g$ on 2 and 3 bits, by exhaustive search over protocols of the arena,
  against $D(f)+D(g)$ and against the bound of GA1-B.

## 7. Not verified

- Both proofs are derived and not audited. GA1-B gives $\log L(f)$, not $D(f)$, for
  the outer part; that GT-1 holds for every $f$ is not proved.
- The script checks GA1-A for $g=\wedge_n$ at seven small $(m,n)$ only, on a restricted
  family of pairs (a lower bound for the arena).
- The test line T1 uses Khrapchenko's bound as argued in an audited sheet; it is no
  step of a proof here.
- Part 1: the steps of `G1-refuter.md` were read as written; its script was not rerun.
