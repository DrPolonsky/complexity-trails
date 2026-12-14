# Annex to G1-excluder: N58, claims 1, 2 and 4, with proofs

Builder run 353 (K-34, round 1), 14 Dec 2026. The seed N58 of `e2/STATE.md` is under test
here; no step uses it. Status of everything below: derived (argued here, not audited),
or computed where a script is named. Allowance of the chair for round 1: the statements
stand in the sheet `G1-excluder.md`, part 3; the proofs are here.

## 0. Model and notation

- **Formulas.** De Morgan formulas on $z_1,\dots,z_m$: gates $\wedge,\vee$ of fan-in 2;
  leaves are literals $z_i$, $\neg z_i$; no constants. Depth counts gates on the longest
  path; a leaf has depth 0. $D(\varphi)$ is the least depth of a formula for the function
  $\varphi$. Non-uniform. This is the model of the opening paragraph of `e2/STATE.md`.
  A constant has depth 1 ($z_1\wedge\neg z_1$). A formula of depth $d$ has at most $2^d$
  leaves.
- $\varphi\le h$ means: $\varphi(x)=1$ implies $h(x)=1$. "$\varphi$ accepts $w$ inputs"
  means $\#\varphi^{-1}(1)=w$.
- **Protocols.** Deterministic two-party protocols; the cost $c(P)$ is the largest number
  of bits sent. For disjoint $A,B\subseteq\{0,1\}^m$, *$P$ solves the game on $A\times B$*
  if on every $(x,y)\in A\times B$, with Alice holding $x$ and Bob holding $y$, the output
  $i$ has $x_i\ne y_i$. (If $B=\emptyset$, every protocol solves it.)
- $h$ is drawn uniformly from the $2^{2^m}$ functions $\{0,1\}^m\to\{0,1\}$. $\log=\log_2$.
  $m\ge1$ unless said; $\log\log m$ needs $m\ge2$.
- **The generic set $\mathcal G_m$:** the $h$ that meet
  - (G1) for every integer $d\ge0$, every function $\varphi$ with $D(\varphi)\le d$ and
    $\varphi\le h$ accepts fewer than $2^d(3+\log m)+2m$ inputs; and the same for
    $\neg h$ in place of $h$;
  - (G2) $h$ is constant on no subcube of dimension $\kappa=\lceil\log m\rceil+1$ (hence on
    none of larger dimension, which contains one of dimension $\kappa$);
  - (G3) $\#h^{-1}(b)\ge2^{m-1}(1-1/m)$ for $b=0$ and $b=1$.

## 1. Claim 1: counting

**Lemma A.1 (claim 1).** For every $m\ge1$, the fraction of $h$ that fail (G1) is less
than $0.82\cdot2^{-2m}$.

*Proof.* (i) Every function $\varphi$ with $D(\varphi)\le d$ is computed by a complete
binary tree of depth exactly $d$: replace a leaf $\ell$ at depth $e<d$ by $\ell\wedge\ell$,
which computes the same, until every leaf has depth $d$. Such a tree has $2^d-1$ gates
with 2 labels each and $2^d$ leaves with $2m$ labels each. So at most
$2^{2^d-1}(2m)^{2^d}=\frac12(4m)^{2^d}$ functions have $D\le d$. (Computed for $m=3$:
`checks/G1-excluder_small.py`, part C.)
(ii) Fix $\varphi$ accepting $w$ inputs. The values of $h$ are independent and uniform,
so $\Pr_h[\varphi\le h]=2^{-w}$.
(iii) Put $T_d=2^d(3+\log m)+2m$. By (i) and (ii), the probability that some $\varphi$
with $D(\varphi)\le d$, $\varphi\le h$, accepts at least $T_d$ inputs is at most
$\frac12(4m)^{2^d}2^{-T_d}=\frac12\,2^{2^d(2+\log m)-2^d(3+\log m)-2m}=\frac12\,2^{-2^d-2m}$.
(iv) Sum over $d\ge0$: $\frac12\,2^{-2m}\sum_{d\ge0}2^{-2^d}<\frac12\cdot0.8165\cdot2^{-2m}$
(the sum: part D1 of the script; it is $0.81642\ldots$). $\neg h$ is uniform too, so the
same bound holds for $\neg h$. Add the two. $\square$

*Against the seed.* Confirmed as stated. The seed counts $(8m)^{2^d}$ formulas and sums
over $d\le2m$; that gives the bound $2(2m+1)2^{-2m}$, also vanishing, and $d\le2m$
loses nothing, since for $d\ge m$ the threshold exceeds $2^m$. The count in (i) is of
functions, with the padding argument written out. The seed gives no argument for its
count of formulas; it is true: the number $F_d$ of formulas of depth at most $d$ obeys
$F_0=2m$, $F_d=2m+2F_{d-1}^2$, and $F_d\le(8m)^{2^d}/4$ by induction (for $d\ge1$,
$2m+2\big((8m)^{2^{d-1}}/4\big)^2=2m+(8m)^{2^d}/8\le(8m)^{2^d}/4$).

**Lemma A.2.** For $m\ge2$: the fraction of $h$ that fail (G2) is at most $2(3/4)^m$; the
fraction that fail (G3) is at most $m^22^{-m}$. So
$\#\mathcal G_m/2^{2^m}>1-0.82\cdot2^{-2m}-2(3/4)^m-m^22^{-m}$, which tends to 1.

*Proof.* (G2): $\kappa\le m$ for $m\ge2$. A subcube of dimension $\kappa$ is fixed by its
$\kappa$ free coordinates and the values of the others: $\binom m\kappa2^{m-\kappa}\le3^m$
subcubes. $h$ is constant on a fixed one with probability $2\cdot2^{-2^\kappa}\le2\cdot2^{-2m}$,
as $2^\kappa\ge2m$. Union: $2\cdot3^m2^{-2m}$. (G3): $S=\#h^{-1}(1)$ has mean $2^{m-1}$
and variance $2^m/4$. (G3) fails iff $|S-2^{m-1}|>2^{m-1}/m$. Chebyshev:
$\Pr\le(2^m/4)/(2^{m-1}/m)^2=m^22^{-m}$. Add with Lemma A.1. $\square$

Numbers: the bound on the fraction outside $\mathcal G_m$ is $0.45$ at $m=8$, $0.024$ at
$m=16$, $2\cdot10^{-4}$ at $m=32$ (script, part D5). The statements below are asymptotic;
small $m$ do not test them.

## 2. Claim 2: one side fixed

**Lemma A.3 (from a protocol to a formula).** Let $A,B\subseteq\{0,1\}^m$ be nonempty and
disjoint, and let $P$ solve the game on $A\times B$ with cost $c$. Then there is a formula
of depth at most $c$ that is 1 on $A$ and 0 on $B$.

*Proof.* For a node $u$ of the tree of $P$ let $A_u\times B_u$ be the pairs of $A\times B$
that reach $u$. Claim: if $A_u\ne\emptyset\ne B_u$, some formula $F_u$ of depth at most
the height of $u$'s subtree is 1 on $A_u$ and 0 on $B_u$. Leaf with output $i$: all
$x\in A_u$, $y\in B_u$ have $x_i\ne y_i$; so $x_i$ is one constant $\sigma$ on $A_u$ and
$y_i=1-\sigma$ on $B_u$; take $z_i$ if $\sigma=1$, else $\neg z_i$ (depth 0). Node where
Alice speaks, children $u_0,u_1$: $A_u=A_{u_0}\sqcup A_{u_1}$, $B_{u_0}=B_{u_1}=B_u$. If
both $A_{u_\sigma}$ are nonempty, $F_u=F_{u_0}\vee F_{u_1}$; if one is empty,
$F_u=F$ of the other child. Node where Bob speaks: the same with $\wedge$ and the sides
exchanged. At the root $A_u=A$, $B_u=B$. $\square$

**Proposition A.4 (claim 2, corrected by one hypothesis).** Let $m\ge2$, let $h$ meet
(G1), and let $h$ be non-constant. For every $G\subseteq h^{-1}(1)$ with $\#G\ge4m$ and
every protocol $P$ that solves the game on $G\times h^{-1}(0)$:
$$c(P)>\log\#G-1-\log(3+\log m)\ \ge\ \log\#G-\log\log m-3 .$$
The same holds for $G\subseteq h^{-1}(0)$ with $\#G\ge4m$, Alice holding $G$ and Bob
holding $h^{-1}(1)$.

*Proof.* $G\ne\emptyset$ and $h^{-1}(0)\ne\emptyset$. Lemma A.3 gives $\varphi$ with
$D(\varphi)\le c=c(P)$, 1 on $G$, 0 on $h^{-1}(0)$. So $\varphi\le h$, and $\varphi$
accepts at least $\#G$ inputs. By (G1), $\#G<2^c(3+\log m)+2m\le2^c(3+\log m)+\#G/2$. So
$2^c(3+\log m)>\#G/2$: the first inequality. The second: $1+\log(3+\log m)\le\log\log m+3$
iff $3+\log m\le4\log m$ iff $m\ge2$ (also part D2 of the script). Mirror: Lemma A.3 gives
$\varphi$ that is 1 on $G$ and 0 on $h^{-1}(1)$, so $\varphi\le\neg h$; use (G1) for
$\neg h$. $\square$

*Where the seed fails, and the correction.* The seed says "for such $h$", the $h$ of
claim 1, without "non-constant". Counterexample: $m=4$, $h\equiv1$. It meets (G1)
(functions of depth $\le1$ accept at most 16, below $T_1=18$; literals accept 8, below
$T_0=13$; $T_d\ge28>16$ for $d\ge2$; computed, script part E). Take $G=\{0,1\}^4$,
$\#G=16=4m$. The game on $G\times\emptyset$ is solved by a protocol of cost 0, and
$\log16-\log\log4-3=0$. A slip of the statement, not of the idea: every $h$ of
$\mathcal G_m$ is non-constant, by (G2) or (G3).

**Lemma A.5 (a nonempty side costs about $\log m$).** Let $m\ge2$, $h$ meet (G2),
$b\in\{0,1\}$, $\emptyset\ne G\subseteq h^{-1}(b)$, and let $P$ solve the game on
$G\times h^{-1}(1-b)$ (Alice holds $G$). Then
$c(P)\ge\log(m-\lceil\log m\rceil)\ge\log m-\log\log m-1$.

*Proof.* $h^{-1}(1-b)\ne\emptyset$ by (G2). Lemma A.3 gives $\varphi$ of depth at most
$c=c(P)$, 1 on $G$, 0 on $h^{-1}(1-b)$. Take $x\in G$. Walk down a formula for $\varphi$
of depth at most $c$: at an OR gate keep one child that is 1 at $x$, at an AND gate keep
both. The leaves kept are at most $2^c$ literals, all true at $x$. By induction from the
leaves, $\varphi=1$ wherever these literals are true. That set is a subcube of dimension
at least $m-2^c$, and on it $h=b$. By (G2), $m-2^c\le\lceil\log m\rceil$. The second
inequality is $m-\lceil\log m\rceil\ge m/(2\log m)$: for $m\ge8$ because
$\lceil\log m\rceil\le m/2$ and $\log m\ge1$; for $2\le m\le7$ by the values (script,
part D3, which checks $2\le m\le10^5$). $\square$

## 3. Claim 4: one-sided schemes

**Lemma A.6 (the covering step of claim 4).** Let $m\ge2$, $h$ meet (G1) and (G2),
$b\in\{0,1\}$, $\emptyset\ne U\subseteq h^{-1}(b)$. Let $S=((G_j,P_j))_{j=1}^{\#S}$ be a
list with $G_j\subseteq h^{-1}(b)$, $P_j$ solving the game on $G_j\times h^{-1}(1-b)$
(Alice holds $G_j$), and $U\subseteq\bigcup_jG_j$. Then
$$\log\#S+\max_jc(P_j)>\log\#U-\log\log m-3 .$$

*Proof.* Some $j$ has $\#(G_j\cap U)\ge\#U/\#S$, and $P_j$ solves the game on
$(G_j\cap U)\times h^{-1}(1-b)$. Case $\#(G_j\cap U)\ge4m$: Proposition A.4 (or its
mirror; $h$ is non-constant by (G2)) gives
$c(P_j)>\log\#(G_j\cap U)-\log\log m-3\ge\log\#U-\log\#S-\log\log m-3$. Case
$\#(G_j\cap U)<4m$: then $\#U<4m\,\#S$, so
$\log\#U-\log\log m-3<\log\#S+\log m-\log\log m-1$; and Lemma A.5 for $G_j\cap U\ne\emptyset$
gives $c(P_j)\ge\log m-\log\log m-1$. $\square$

The seed's sentence "a generic $h$ is 1 on no subcube of dimension above $\log m+1$" is
(G2), proved in Lemma A.2. The seed's conclusion "depth at least $\log m-1$" follows from
Lemma A.5 when $m-\lceil\log m\rceil\ge m/2$, that is for $m\ge2$ except $m=3$ and $m=5$,
where this argument gives less (whether it holds there is not decided here). The proof
above uses only the weaker $\log m-\log\log m-1$, true for all $m\ge2$.

**Definition (a one-sided scheme at the lowest level).** Let $k\ge2$, $N=m^{k-1}$, and let
$V$ be the $N$ nodes of the lowest inner level of the tree of $h^{\diamond k}$. An input
is $x=(x_v)_{v\in V}$ with $x_v\in\{0,1\}^m$, and
$h^{\diamond k}(x)=h^{\diamond(k-1)}\big((h(x_v))_{v\in V}\big)$ for a fixed order of $V$.
A *one-sided scheme with advice of $\alpha$ bits* (Alice's side) is: a map
$a:(h^{\diamond k})^{-1}(1)\to\{0,1\}^\alpha$; and for every $a\in\{0,1\}^\alpha$,
$v\in V$, $b\in\{0,1\}$ a finite list $S^b_{a,v}$ of pairs $(G,P)$ with
$G\subseteq h^{-1}(b)$ and $P$ solving the game on $G\times h^{-1}(1-b)$, Alice holding
$G$; such that **for every $x$ with $h^{\diamond k}(x)=1$ and every $v\in V$, $x_v$ lies
in a set of the list $S^{h(x_v)}_{a(x),v}$**. The *cost* of a list $S$ is
$\lceil\log\#S\rceil+\max_{(G,P)\in S}c(P)$: Alice names the pair, then $P$ runs.

This makes precise the seed's "one player names $j$, then $P_j$ runs", "after advice of
$\alpha$ bits from the same player", and "at a node of value 0 the mirrored scheme is
used". The list depends on the advice and on the node only; it does not depend on Bob's
input or on the transcript.

**Proposition A.7 (claim 4, corrected).** Let $m\ge2$, $h\in\mathcal G_m$, $k\ge2$,
$N=m^{k-1}$, $\alpha\ge0$ an integer, $\lambda>0$. For every one-sided scheme with advice
of $\alpha$ bits there are $a\in\{0,1\}^\alpha$, $\beta\in\{0,1\}^V$ and $W\subseteq V$
with $\lambda\,\#W<\alpha$ unless $W=\emptyset$, such that for every $v\in V\setminus W$:
$$\mathrm{cost}\big(S^{\beta_v}_{a,v}\big)>m-\log\log m-4-\lambda-2/m .$$
In particular, for $\alpha\ge1$ and $\lambda=\alpha/N$: $W\ne V$, so some node has cost
more than $m-\log\log m-4-\alpha/N-2/m$.

*Proof.* $h$ is non-constant (G2), so $h^{\diamond(k-1)}$ is non-constant (induction: the
children's values can be set to any vector). Take $\beta$ with $h^{\diamond(k-1)}(\beta)=1$
and $\mathcal X_\beta=\prod_{v\in V}h^{-1}(\beta_v)$; every $x\in\mathcal X_\beta$ has
$h^{\diamond k}(x)=1$. The classes $C_a=\{x\in\mathcal X_\beta:a(x)=a\}$ partition
$\mathcal X_\beta$ into at most $2^\alpha$ parts; take $a$ with
$\#C_a\ge2^{-\alpha}\#\mathcal X_\beta$. Let $\pi_v$ be the projection to $x_v$, and
$r_v=\log\big(\#\pi_v(C_a)/\#h^{-1}(\beta_v)\big)\le0$. As
$C_a\subseteq\prod_v\pi_v(C_a)$, $\sum_vr_v\ge\log(\#C_a/\#\mathcal X_\beta)\ge-\alpha$.
Let $W=\{v:r_v<-\lambda\}$. If $W\ne\emptyset$:
$-\alpha\le\sum_vr_v\le\sum_{v\in W}r_v<-\lambda\#W$. For $v\notin W$ put
$U=\pi_v(C_a)$. By (G3), $\log\#U\ge m-1+\log(1-1/m)-\lambda\ge m-1-2/m-\lambda$ (the last
step: $\log(1-y)\ge-2y$ for $0\le y\le\frac12$, by concavity; script part D4). Every
$x\in C_a$ has $a(x)=a$ and $h(x_v)=\beta_v$, so by the covering condition the sets of
$S^{\beta_v}_{a,v}$ cover $U$. Lemma A.6 with $\lceil\log\#S\rceil\ge\log\#S$ gives the
bound. For $\lambda=\alpha/N$: $\#W<N$. $\square$

**Corollary A.8 (the depth of a generic kernel, for comparison).** For $m\ge6$ and
$h\in\mathcal G_m$: $m-\log\log m-4-2/m<D(h)\le m-1+\lceil\log m\rceil$.

*Proof.* Lower: a formula of depth $D(h)$ gives a protocol of that cost on
$h^{-1}(1)\times h^{-1}(0)$ (walk down; at an OR gate Alice names a child that is 1 on
$x$, at an AND gate Bob names a child that is 0 on $y$). Apply Proposition A.4 with
$G=h^{-1}(1)$: $\#G\ge2^{m-1}(1-1/m)\ge4m$ for $m\ge6$, and $\log\#G\ge m-1-2/m$. Upper:
$h$ or $\neg h$ has at most $2^{m-1}$ ones; the OR of at most $2^{m-1}$ ANDs of $m$
literals has depth at most $m-1+\lceil\log m\rceil$; negate by de Morgan if needed.
$\square$

*Against the seed's claim 4, sentence by sentence.*
- "If the sets of a list $S$ cover $U$, then $\log\#S+\max_jc(P_j)>\log\#U-\log\log m-3$":
  confirmed (Lemma A.6), for $h$ with (G1), (G2).
- "a formula below a generic $h$ that accepts an input has depth at least $\log m-1$":
  follows from Lemma A.5 for every $m\ge2$ except $m=3,5$ (there not decided here); not
  needed (Lemma A.5 and the remark after A.6).
- "The inputs of these nodes are free, and for a generic kernel at least a quarter of the
  trees have value 1": not proved here and not used. Proposition A.7 works inside one
  product $\mathcal X_\beta$ instead.
- "So for some advice the lists cover at least $2^{m-1-(\alpha+2)/N}$ inputs of one
  value": true only with a definition of the scheme in which the list depends on the
  advice and the node alone (the definition above). Then Proposition A.7 gives
  $2^{m-1-\lambda-2/m}$ at all but fewer than $\alpha/\lambda$ nodes. If the list may
  depend on Bob's messages before the node, the step fails as written: the sets to be
  covered are then projections of rectangles, and the protocol, not the adversary,
  chooses the node. This is the place that `WP-K2.md`, section 10, item 6 names.
- "the cost at a node is more than $m-\log\log m-4-(\alpha+2)/N$": corrected to
  $m-\log\log m-4-\alpha/N-2/m$ (A.7 with $\lambda=\alpha/N$). It is a bound on the cost
  of a list. **Not proved:** that a protocol for $h^{\diamond k}$ that uses the scheme
  pays this cost on some input. The protocol walks to one node; forcing it to a node
  outside $W$, and forcing the worst $P$ of the list there, is a statement about the
  outer game. Not obtained in this run.
- "For $\alpha\le N$ this is $D(h)-O(1)$, by the bound $D(h)\le m-\log\log m+O(1)$
  (memory)": proved here only against Corollary A.8 (exact form at the end of this
  item). The $O(1)$ needs the
  upper bound from memory. `notes/k/K-32-opening-of-the-game.md` (scout note, not
  audited), section 4(a), finds it as cited for the basis $B_2$ of all binary gates
  (Wegener p. 97, Gaskov 1978), primary not read. Depth over $B_2$ is not De Morgan
  depth (an XOR gate costs depth 2 in De Morgan formulas). So the $O(1)$ is not
  established in this model here. Marked. (The exact form proved: for $\alpha\le N$
  the list cost exceeds $D(h)-\lceil\log m\rceil-\log\log m-4-2/m$, from A.7 with
  $\lambda=\alpha/N\le1$ and $m\ge D(h)+1-\lceil\log m\rceil$.)

**Remark A.9 (row GO-7: Bob's side minus $s$ points).** For all but a fraction
$1.35\cdot2^{-2m}$ of $h$: for all integers $d,s\ge0$, every $\varphi$ with
$D(\varphi)\le d$ that accepts at most $s$ points of $h^{-1}(0)$ accepts fewer than
$T(d,s)=2^d(3+\log m)+sm+3\log(s+1)+2m$ inputs; the same for $\neg h$. Hence, for such
$h$, $G\subseteq h^{-1}(1)$ and $\emptyset\ne B\subseteq h^{-1}(0)$ with
$\#(h^{-1}(0)\setminus B)\le s$ and $\#G\ge2(sm+3\log(s+1)+2m)$, every protocol that
solves the game on $G\times B$ costs more than $\log\#G-1-\log(3+\log m)$.

*Proof.* For a fixed $\varphi$ accepting $w\le2^m$ inputs,
$\Pr_h[\#(\varphi^{-1}(1)\cap h^{-1}(0))\le s]=2^{-w}\sum_{i\le s}\binom wi\le2^{-w}(s+1)2^{ms}$.
With the count of Lemma A.1(i), the probability for given $d,s$ is at most
$\frac12(4m)^{2^d}2^{-T(d,s)}(s+1)2^{ms}=\frac12\,2^{-2^d-2m}(s+1)^{-2}$. Sum over $d,s$:
less than $\frac12\cdot0.8165\cdot\frac{\pi^2}6\cdot2^{-2m}<0.68\cdot2^{-2m}$; double for
$\neg h$. Then Lemma A.3 gives $\varphi$ of depth at most $c$, 1 on $G$, 0 on $B$; it
accepts at most $s$ points of $h^{-1}(0)$, so $\#G<2^c(3+\log m)+\#G/2$. $\square$

So Bob may lose up to about $s=\#G/(2m)$ points; with $\#G\approx2^{m-1}$ this is a
fraction about $1/(2m)$ of his side, and the bound of claim 2 survives. One bit sent by
Bob can remove half of his side.
