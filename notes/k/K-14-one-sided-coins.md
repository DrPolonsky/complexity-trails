# K-14. One-sided coins (seeds N29, N30, N34 claims 2 to 5)

13 Dec 2026; revised the same day after the first audit
(`ledger/2026-12-13-K-14-auditor-1.md`). Everything proved here has
the status **derived**: an argument made here, not yet audited. The checks in
`checks/K-14_constants.py` (log `checks/K-14_constants.log`) sit beside the proofs; no
proof step rests on them. Seeds N29, N30, N34 of `e2/STATE.md` are claims of the
analysis session; nothing below uses them as premises.

**What this note builds on.**

- `notes/k/K-12-k-level-protocol.md`, ruled proved (`ledger/2026-12-13-K-12-chair-1.md`):
  Lemma 2.1 (a protocol tree of depth $c$ for the game of $f$ gives a formula of depth at
  most $c$; monotone case likewise), Lemma 26.1, Lemma 4.1, Lemma 26.2, Theorem 27, and,
  in section 4, the systems of §1.4, the rounds of §5.1 and Lemmas 5.1, 5.2.
- `notes/k/K-11-prior-art-kernel-K1.md`, audited pass on its third audit after the
  ruling `ledger/2026-12-13-K-11-chair-1.md`: its search record (§4.1) and its passages
  §4.3 to §4.5. The passages themselves I read again on page images (section 5). By the
  ruling the sheet does not rank the passages; the decisions of section 5 are mine.
- Statements of printed sources, read on page images, used only in section 5 (to compare,
  never as a step of a numbered statement of sections 1 to 4 or 6 to 9): Lemma 1 of Feder,
  Kushilevitz, Naor, Nisan (p. 5); Lemma 3.6 of Chukhin, Kulikov, Mihajlin, Smal (p. 9).
- Nothing else. Facts recalled and not pointed to are marked "to be sourced" and are not
  used in proofs.

**Conventions.** As in section 1 of the K-12 note. Formulas: De Morgan, fan-in 2,
negations only at the leaves, no constants; depth counts gates on the longest
root-to-leaf path; $D(f)$, $D_m(f)$ least depth, general and monotone; one function at a
time, no uniformity. A *relation* is $R\subseteq X\times Y\times Z$, $X,Y$ finite and
non-empty, such that every $(x,y)\in X\times Y$ has some $z$ with $(x,y,z)\in R$. A
*protocol tree* is as in K-12 §1.3; it *solves* $R$ if every run ends at a correct
label. $\mathrm{CC}(R)$ is the least depth of a protocol tree that solves $R$. The game
of a non-constant $f$: $X=f^{-1}(1)$ (Alice), $Y=f^{-1}(0)$ (Bob), answers the positions
$i$ with $x_i\ne y_i$; the monotone game: $x_i=1$, $y_i=0$. By Lemma 2.1 of K-12,
$D(f)\le\mathrm{CC}(\mathrm{KW}_f)$ and $D_m(f)\le\mathrm{CC}(\mathrm{KW}^m_f)$. The
converse direction is Lemma 1.4 below, proved here. Logarithms are to base 2; $\ln$ is
natural.

## 1. Definitions

**Definition 1.1 (protocol with one-sided coins).** Let $R\subseteq X\times Y\times Z$
be a relation, $c_0\ge0$ an integer, $0<p\le1$. A protocol with one-sided coins for $R$,
Alice vouching, with parameters $(c_0,p)$, is a triple $(\mathcal R,\Pi,G)$:

1. $\mathcal R$ is a finite non-empty set (the coin strings);
2. $\Pi=(\Pi_\rho)_{\rho\in\mathcal R}$, each $\Pi_\rho$ a protocol tree over $X\times Y$
   of depth at most $c_0$ (labels in $Z$);
3. $G\subseteq X\times\mathcal R$, a predicate of $x$ and $\rho$ only ("$\rho$ is good
   for $x$");

such that (a) every $x\in X$ has $|\{\rho:G(x,\rho)\}|\ge p\,|\mathcal R|$; and (b) if
$G(x,\rho)$, then for every $y\in Y$ the run of $\Pi_\rho$ on $(x,y)$ ends at a label
$z$ with $(x,y,z)\in R$.

The *cost* is $c_0+\log\frac1p$.
$D^1_A(R)=\inf\{c_0+\log\frac1p\}$ over all such triples. *Players exchanged*:
$G\subseteq Y\times\mathcal R$, (a) for every $y$, (b) for every $x$; the measure is
$D^1_B(R)$. $D^1(R)=\min(D^1_A(R),D^1_B(R))$.

*Remarks.*

- Depth at most $c_0$ for every $\Pi_\rho$ loses nothing against the seed's "a correct
  answer within $c_0$ bits when $\rho$ is good": cut every $\Pi_\rho$ at depth $c_0$
  and label the new leaves arbitrarily; runs of good pairs end above the cut and are
  unchanged.
- The largest admissible predicate is
  $G^*(x,\rho)\iff$ "$\Pi_\rho$ is correct on $(x,y)$ for every $y\in Y$". Any $G$ with
  (b) is contained in $G^*$, so $G^*$ has the largest $p$. Thus $D^1_A(R)$ is the
  infimum, over finite families of protocol trees of depth $c_0$, of
  $c_0+\log\frac1{p^*}$ with $p^*=\min_x\Pr_\rho[\Pi_\rho\text{ correct on }\{x\}\times Y]$.
  The coin string is seen by both players (both run $\Pi_\rho$); "one-sided" refers to
  who can recognise a good string.
- **Point 6 of section 4 of `WP-K1.md`: $G$ must not depend on $y$.** Proposition 2.4
  below shows that Lemma 2.2 is false if $G$ may depend on $(x,y)$.

**Definition 1.2 (witness form).** The protocol is *in witness form* with witness map
$w\colon X\to\mathcal W$ if $G(x,\rho)=G'(w(x),\rho)$ for some $G'\subseteq\mathcal
W\times\mathcal R$, and (a) holds for every $w\in w(X)$:
$|\{\rho:G'(w,\rho)\}|\ge p|\mathcal R|$.

**Definition 1.3 (two-sided product coins).** $\mathcal R=\mathcal R_A\times\mathcal
R_B$, trees $\Pi_{\rho,\tau}$ of depth at most $c_0$, $G_A\subseteq X\times\mathcal R_A$,
$G_B\subseteq Y\times\mathcal R_B$, with densities at least $p_A$ and $p_B$, and
$\Pi_{\rho,\tau}$ correct on $(x,y)$ whenever $G_A(x,\rho)$ and $G_B(y,\tau)$. This is
**not** a protocol with one-sided coins: goodness of $(\rho,\tau)$ depends on both
inputs. It is the form of "two announcements" in N30.

**Lemma 1.4 (formula to protocol).** Let $g$ on $m$ bits be non-constant, and let $F$ be a
formula for $g$ (conventions above) of depth $d$. Then $\mathrm{CC}(\mathrm{KW}_g)\le d$.
If $F$ has no negated leaves (so $g$ is monotone), $\mathrm{CC}(\mathrm{KW}^m_g)\le d$.
Hence $\mathrm{CC}(\mathrm{KW}_g)\le D(g)$, and $\mathrm{CC}(\mathrm{KW}^m_g)\le D_m(g)$
for monotone $g$.

*Proof.* The players walk down $F$ from the root, keeping the invariant: the current
subformula $F'$ has $F'(x)=1$ and $F'(y)=0$. It holds at the root. At an $\vee$ gate some
child is 1 at $x$ and both are 0 at $y$: Alice names a child that is 1 at $x$ (one bit).
At an $\wedge$ gate both children are 1 at $x$ and some child is 0 at $y$: Bob names it.
At a leaf, a literal $\ell$ with $\ell(x)=1$, $\ell(y)=0$: if $\ell=x_i$ then $x_i=1$,
$y_i=0$; if $\ell=\neg x_i$ then $x_i=0$, $y_i=1$. Output $i$. One bit per gate on one
path: depth at most $d$. Without negated leaves only the first form occurs, an answer of
the monotone game. A non-constant $g$ has a formula without constants (a DNF), and a
monotone non-constant one a monotone formula without constants (the $\vee$ of its
minterms). $\square$

## 2. Lemma 29.1, corrected constants

**Lemma 2.1 (covering).** Let $U$ be a finite non-empty set, $\mathcal R$ finite, and
for every $u\in U$ let $Q_u\subseteq\mathcal R$ with $|Q_u|\ge p|\mathcal R|$,
$0<p\le1$. If $|U|\ge2$, there are $\rho_1,\dots,\rho_t\in\mathcal R$ with
$t=\lceil\ln|U|/p\rceil$ such that every $Q_u$ contains some $\rho_i$. If $|U|=1$, $t=1$
suffices.

*Proof.* $|U|=1$: $Q_u\ne\emptyset$ since $p>0$. Let $|U|\ge2$. Greedy: let
$U_0=U$. Given $U_j\ne\emptyset$, count pairs $(u,\rho)$ with $u\in U_j$, $\rho\in Q_u$:
at least $p|\mathcal R||U_j|$. So some $\rho$ lies in $Q_u$ for at least $p|U_j|$
elements $u\in U_j$. Put $\rho_{j+1}=\rho$ and $U_{j+1}=\{u\in U_j:\rho\notin Q_u\}$, so
$|U_{j+1}|\le(1-p)|U_j|$. If $U_j$ becomes empty earlier, repeat any string. Then
$|U_t|\le|U|(1-p)^t$. Since $t\ge1$ and $1-p<e^{-p}$ for $p>0$:
$|U|(1-p)^t<|U|e^{-pt}\le1$, because $pt\ge\ln|U|$. As $|U_t|$ is an integer,
$U_t=\emptyset$. $\square$

(The seed's random choice gives the same $t$: a fixed $u$ is missed by $t$ independent
uniform strings with probability $(1-p)^t<e^{-pt}\le1/|U|$, and the expected number of
missed $u$ is below 1. The greedy form is deterministic and also gives the sharper
$t'=$ the least $j\ge1$ with $|U|(1-p)^j<1$; check C2 compares greedy with least covers
on random small matrices.)

**Lemma 2.2 (Lemma 29.1, corrected).** Let $(\mathcal R,\Pi,G)$ be a protocol with
one-sided coins for $R$, Alice vouching, parameters $(c_0,p)$. Write
$\lceil r\rceil^+=\max(0,\lceil r\rceil)$.

1. If $|X|=1$: $\mathrm{CC}(R)\le c_0$.
2. If $|X|\ge2$: $\mathrm{CC}(R)\le c_0+\bigl\lceil\log\frac{\ln|X|}{p}\bigr\rceil^+$.
3. If $|X|\ge2$: $\mathrm{CC}(R)<c_0+\log\frac1p+\log\ln|X|+1$. Hence
   $D^1_A(R)\le\mathrm{CC}(R)\le D^1_A(R)+\log\ln|X|+1$.
4. The same with the players exchanged and $|Y|$ in place of $|X|$.
5. Witness form: the same with $|w(X)|$ in place of $|X|$; and $|\mathcal W|$ may be
   used in place of $|w(X)|$ when $|\mathcal W|\ge2$.
6. If (a) holds only on $X'\subseteq X$, $X'\ne\emptyset$: items 1 to 3 hold for the
   relation $R$ restricted to $X'\times Y$, with $|X'|$. Nothing follows for $X\setminus
   X'$. If $X'\ne X$, then $\mathrm{CC}(R)\le1+\max(\mathrm{CC}(R|_{X'\times
   Y}),\mathrm{CC}(R|_{(X\setminus X')\times Y}))$, and the second term needs its own
   bound.

*Proof.* Item 1: some $\rho$ is good for the one $x$; $\Pi_\rho$ solves $R$.

Item 2. Apply Lemma 2.1 with $U=X$, $Q_x=\{\rho:G(x,\rho)\}$: strings
$\rho_1,\dots,\rho_t$, $t=\lceil a\rceil$, $a=\ln|X|/p$, with a good one for every $x$.
Protocol: Alice sends the least $i$ with $G(x,\rho_i)$, in binary with exactly
$\lceil\log t\rceil$ bits; both then run $\Pi_{\rho_i}$. Correct by (b); depth
$\lceil\log t\rceil+c_0$. As a protocol tree: a complete binary tree of Alice's nodes of
depth $\lceil\log t\rceil$ with a copy of $\Pi_{\rho_i}$ under the leaf $i$ (and any
$\Pi_\rho$ under unused leaves). Finally $\lceil\log\lceil a\rceil\rceil=\lceil\log
a\rceil$ for $a\ge1$: with $j=\lceil\log a\rceil\ge0$, $a\le2^j$ and $2^j$ is an
integer, so $\lceil a\rceil\le2^j$; the other inequality holds since $\lceil a\rceil\ge
a$. If $a<1$ then $t=1$ and $\lceil\log t\rceil=0$. (Check C1 tests the identity on
20816 rationals.)

Item 3. If $a\ge1$: $\lceil\log a\rceil<\log a+1$. If $a<1$: then $p>\ln|X|\ge\ln2$,
the bound of item 2 is $c_0$, and $\log a+1=\log(2\ln|X|/p)\ge\log(2\ln2)>0$. Taking the
infimum over protocols gives the right inequality; the left one: a protocol tree of
depth $\mathrm{CC}(R)$ that solves $R$ is a protocol with one coin string, $p=1$.

Item 4: the same proof with Bob naming the index. Item 5: apply Lemma 2.1 to
$U=w(X)$; a string good for $w(x)$ is good for $x$; and $\ln$ is increasing, while for
$|w(X)|=1$ the bound of item 1 is below the bound with $|\mathcal W|\ge2$. Item 6:
the proof of item 2 used (a) only for the $x$ it covers; the last bound: Alice first
says whether $x\in X'$. $\square$

**What differs from the seed.** The seed states, for $|X|\ge3$,
$D(R)\le D^1(R)+\log\ln|X|+2$. That is true and follows from item 3. The constant 2
improves to 1, and $|X|\ge3$ to $|X|\ge2$. For $|X|=1$ the seed's formula has
$\log\ln1=-\infty$ and is false as written; item 1 replaces it. The seed's own proof is
right for $|X|\ge3$: there $a\ge\ln3>1$ and $\lceil\log t\rceil<\log(a+1)+1\le\log a+2$.

**Lemma 2.3 (two-sided product coins).** In the setting of Definition 1.3, with
$|X|,|Y|\ge2$:
$\mathrm{CC}(R)\le c_0+\lceil\log\frac{\ln|X|}{p_A}\rceil^++\lceil\log\frac{\ln|Y|}{p_B}\rceil^+
<c_0+\log\frac1{p_A}+\log\frac1{p_B}+\log\ln|X|+\log\ln|Y|+2$.

*Proof.* Lemma 2.1 twice: $\rho_1,\dots,\rho_{t_A}$ cover $X$, $\tau_1,\dots,\tau_{t_B}$
cover $Y$. Alice sends $i$, Bob sends $j$, they run $\Pi_{\rho_i,\tau_j}$. The rest as
in items 2 and 3. $\square$

**Proposition 2.4 (point 6: $G$ must not depend on $y$).** Drop the requirement that $G$
depend on $x$ only: let $G\subseteq X\times Y\times\mathcal R$, with (a) for every pair
and (b) for every good triple. Then the conclusion of Lemma 2.2, item 3, fails: for every
$N\ge16$ there is $f$ on $N$ bits whose game has such a protocol with
$c_0+\log\frac1p=\log N$, while $\mathrm{CC}(\mathrm{KW}_f)\ge D(f)>2\log N+1>
\log N+\log\ln|X|+1$.

*Proof.* Take $\mathcal R=\{1,\dots,N\}$, $\Pi_\rho$ the tree with one leaf labelled
$\rho$ ($c_0=0$), $G(x,y,\rho)\iff x_\rho\ne y_\rho$. Every pair has $x\ne y$, so
$p=1/N$. Now $\log\ln|X|<\log\ln2^N<\log N$, so the right side is below $2\log N+1$.
Counting: let $F(D)$ be the number of formulas of depth at most $D$ on $N$ variables
(literals as leaves, gates $\wedge,\vee$). $F(0)=2N$, $F(D)=2N+2F(D-1)^2$, and by
induction $F(D)\le(6N)^{2^D}/3$: true at $D=0$; and
$2N+2(6N)^{2^D}/9\le(6N)^{2^D}/3$ since $(6N)^{2^D}\ge36N^2\ge18N$ for $D\ge1$ (check C6
on small cases). With $D^*=\lceil N-\log\log(6N)\rceil-1$ we get
$(6N)^{2^{D^*}}<2^{2^N}$, so $F(D^*)<2^{2^N}-2$ and some non-constant $f$ on $N$ bits
has $D(f)>D^*\ge N-\log\log(6N)-1$. For $N\ge16$ this exceeds $2\log N+1$
($16-\log\log96-1>12>9$, and the left side grows faster). By Lemma 2.1 of K-12,
$\mathrm{CC}(\mathrm{KW}_f)\ge D(f)$. $\square$

The same example defeats a union bound over pairs: with $|X\times Y|$ in place of $|X|$
the right side is below $\log N+\log(2N\ln2)+1<2\log N+2$, still below $D(f)$. So the
definition must let $G$ see one input only. This is the same phenomenon as the
seed's remark on shared coins; the remark's own figures ($O(\log N\log\log N)$,
$O(\log N)$) are from memory and are **not treated** here (to be sourced).

## 3. Corollary 29.2, with quantifiers

For $h\colon\{0,1\}^m\to\{0,1\}$ and $k\ge1$, $h^{\diamond k}$ is the function on the
$m^k$ leaves of the complete $m$-ary tree of height $k$ with $h$ at every inner node
(K-12 §1.2, with $h$ in place of $T$).

**Lemma 3.1.** If $h$ is not constant, neither is $h^{\diamond k}$, for every $k\ge1$.

*Proof.* Induction on $k$. Assume $h^{\diamond(k-1)}$ takes both values ($k\ge2$). The
$m$ blocks below the root are disjoint, so the vector of the values of the root's
children ranges over all of $\{0,1\}^m$. Hence $h^{\diamond k}$ takes every value of
$h$. $\square$

**Corollary 3.2 (Corollary 29.2, corrected constant).** Let $m\ge1$, let $h$ on $m$ bits
be non-constant, $k\ge1$, $f=h^{\diamond k}$. Let $R=\mathrm{KW}_f$: $X=f^{-1}(1)$,
$Y=f^{-1}(0)$, both non-empty by Lemma 3.1, $X,Y\subseteq\{0,1\}^{m^k}$. For every
protocol with one-sided coins for $R$, with either player vouching, with parameters
$(c_0,p)$:
$$c_0+\log\tfrac1p\ >\ \mathrm{CC}(R)-k\log m-0.472\ \ge\ D(f)-k\log m-0.472 .$$
The same holds for the monotone game of a monotone non-constant $h$, with $D_m(f)$.
Per level:
$$\frac{D(f)-(c_0+\log\frac1p)}{k}\ <\ \log m+\frac{0.472}{k}\ \le\ \log m+\frac2k .$$

*Proof.* $|X|\le2^{m^k}-1$, so if $|X|\ge2$, $\log\ln|X|<\log(m^k\ln2)=k\log m+\log\ln2$,
and $\log\ln2<-0.528$. Lemma 2.2, item 3: $\mathrm{CC}(R)<c_0+\log\frac1p+k\log
m+0.472$. If $|X|=1$, item 1 gives $\mathrm{CC}(R)\le c_0$. Bob vouching: the same with
$|Y|$. Then $D(f)\le\mathrm{CC}(R)$ (K-12, Lemma 2.1). $\square$

**What the corollary says, and what it does not.**

- It bounds $D(f)-D^1(\mathrm{KW}_f)$ (and $\mathrm{CC}-D^1$) by $k\log m+0.472$. That is
  the precise content of "coins announced by one player save at most $\log m+2/k$ bits
  per level against the best deterministic protocol". "However they are organised over
  the tree" is covered in this sense: Definition 1.1 allows any finite family of
  protocol trees for the whole game of $f$, so systems per node, sequences, codes and
  re-announcements are all included, provided goodness is a predicate of one player's
  input.
- It does **not** cover goodness that depends on both inputs. For product coins
  (Definition 1.3; "two announcements") Lemma 2.3 gives the ceiling
  $D(f)-(c_0+\log\frac1{p_A}+\log\frac1{p_B})<2k\log m+0.95$: at most $2\log m+1/k$ per
  level. For coins whose goodness is a joint predicate, Proposition 2.4 shows that no
  ceiling of this kind holds.
- It says nothing about how small $D^1(\mathrm{KW}_f)$ itself is. The seed's reading
  ("a kernel that refutes $H(t)$ of N7 for $t=\omega(\log m)$ must lose, per level, more
  than $O(\log m)$; one-sided coins cannot do this") is correct only in this form: the
  part of a saving that comes from passing to one-sided coins and naming a string is at
  most $\log m+0.472/k$ per level (at most $2\log m+1/k$ with two announcements). A
  refuter of $H(t)$ would need $D^1(\mathrm{KW}_{h^{\diamond k}})$ itself to be small; the
  corollary does not speak to that.

## 4. The reading: N27 as a case of Lemma 2.2

Setting of K-12: $n=2^b$, $b\ge2$, $T=T_2^n$, $k\ge1$, the monotone game of
$T^{\diamond k}$. (For $b=1$, $T_2^2=\wedge_2$, there is one witness tree and nothing to
name.)

- Coin strings: the systems of length $5k$ (K-12 §1.4), uniform: a finite set.
- $\Pi_\sigma$: rounds 1 to 3 of K-12 §5.1 with system $\sigma$, cut at depth
  $c_0=kb+5k$ (first remark after Definition 1.1).
- Witness form: $w(x)=W(x)$, the witness tree of $x$ (a function of $x$ alone, K-12
  §1.4), $\mathcal W$ the witness trees, $G'(W,\sigma)$: "$\sigma$ is good for $W$".
- (a): by Lemma 26.1 (proved), $\Pr[G'(W,\sigma)]>1-2^{-0.39k-1}\ge\frac12$; so
  $p=\frac12$ is admissible.
- (b): if $\sigma$ is good for $W(x)$, the run on $(x,y)$ is correct for every $y$ and
  uses at most $\sum_jr_j+k+k(b-1)\le5k+kb$ bits (K-12 §5.2 to §5.4, Lemmas 5.1, 5.2,
  proved).

So $c_0+\log\frac1p=kb+5k+1$: the seed's "$c_0=kb+5k$, $p\ge\frac12$" is confirmed.

$|\mathcal W|=\binom n2^{2^k-1}$ (Lemma 4.1 of K-12, proved), so
$\ln|\mathcal W|<2^k\ln\binom n2<2^k(2b-1)\ln2$ and
$\log\ln|\mathcal W|<k+\log(2b-1)+\log\ln2<k+1+\log b$. The seed's "$\log\ln|\mathcal
W|<k+1+\log b$" is confirmed (check C3a: all $2\le b\le64$, $k\le40$).

Lemma 2.2, items 2 and 5, gives
$D_m(T^{\diamond k})\le kb+5k+\lceil\log(2\ln|\mathcal W|)\rceil$. Check C3b compares
this with Theorem 27 ($kb+6k+\lceil\log b\rceil+1$) for $2\le b\le64$, $k\le40$: the
difference is between $-1$ and $+1$. The reason: K-12 covers with
$t=2^{k+1}b$ strings by the bound $2^{-t}$ for the miss probability of $t$ strings with
$p=\frac12$; Lemma 2.1 uses $e^{-pt}$, which wastes a factor $2\ln2\approx1.39$ in $t$.
The sharper $t'$ after Lemma 2.1 recovers K-12's $t$.

**Verdict on the reading.** N27 is Lemma 2.2 (witness form) applied to a one-sided coin
protocol whose coin is a whole system, announced once. Confirmed, with the numbers
above.

## 5. What is in print: the three passages of the K-11 sheet

The K-11 sheet (audited) sets three passages beside Lemma 29.1 without ranking them
(§4.3, §4.4, §4.5) and leaves "the same device" to this issue. I read each passage again
on page images rendered from the copies the sheet names (`sources/pdf/`). In the
following, "$A$ implies $B$" means: $B$ follows from the statement $A$, used as a black
box, by a short argument written here.

### 5.1 Feder, Kushilevitz, Naor, Nisan, author copy (sheet §0), p. 5

Read on the page image: the hash family
$H=\{h(x)=(ax\bmod p)\bmod2t^2\}$; "good for $S$" means one-to-one on $S$; Lemma 1 (at
least $\frac12$ of $H$ is good for any $t$-set $S$, credited to Fredman, Komlós,
Szemerédi); the single-instance protocol credited to Orlitsky ($P_1$ names a good $h$,
$O(\log t+\log\log m)$ bits; $P_2$ sends $h(x)$; $P_1$ answers); Claim 1 (for any
$\ell$ sets there are $\log\ell+1$ functions, the $j$-th good for at least half of the
sets for which the earlier ones are bad; proof by averaging over the matrix of sets
against $H$).

- *States Lemma 29.1?* No. There is no general relation, no parameter $p$, no bound in
  $|X|$.
- *Implies it?* No. Claim 1 is a statement about the one matrix "FKS hash function good
  for set", with density $\frac12$; a black-box use reaches only that matrix. Its
  **proof** is Lemma 2.1 with $p=\frac12$: replace the matrix by $Q_u$ and $\frac12$ by
  $p$ and the same averaging gives Lemma 2.1 (greedy form), and with $p=\frac12$ the
  greedy count is exactly $\lfloor\log|U|\rfloor+1$, Claim 1's size. The naming step
  of Lemma 2.2 is the single-instance protocol on the same page, there with the whole
  family $H$ named.
- *Lemma 29.1 implies Claim 1?* No. Lemma 2.1 with $p=\frac12$ gives
  $\lceil2\ln\ell\rceil\approx1.39\log\ell$ functions, more than $\log\ell+1$, and no
  "half of the remaining" property; the sharper $t'$ gives the size but not that
  property.
- *Same device?* In substance yes, in a special case: goodness determined by one
  player's input (P1's set $S$), a small family that covers by an averaging count, and
  the index named by that player. Special: $p=\frac12$, one hash family, $\ell$ given
  instances, direct sum rather than composition.

### 5.2 Chukhin, Kulikov, Mihajlin, Smal, arXiv 2611.36230v1: Lemma 3.7 (p. 9) and the proof of Theorem 1.2 (pp. 12 to 13)

Read on page images: Lemma 3.7 (credited to Valiant 1984) and the proof of Theorem 1.2
as recorded in the sheet §4.4. The random object is a solvable rectangle; "covers $x$"
depends on $x$ only and "covers $y$" on $y$ only, each with probability at least
$\delta=\frac12+k^{-2}/4$; a usable rectangle must cover both; the derandomization is
Lemma 3.7 with $Z=A\sqcup B$, and the players walk down the formula $\Psi$, each at his
own gates.

- *States Lemma 29.1?* No.
- *Implies it?* **Yes, with constants hidden.** Proof. Let $(\mathcal R,\Pi,G)$ be a
  protocol with one-sided coins, $|X|\ge2$. Put $Z=X$, $f\equiv1$ on $Z$,
  $\mathcal F=\{g_\rho\}$ with $g_\rho(x)=[G(x,\rho)]$, and $r=\lceil\ln4/p\rceil$. Let
  $\Lambda$ be the law of the formula $g_{\rho_1}\vee\dots\vee g_{\rho_r}$ (balanced, depth
  $d=\lceil\log r\rceil$), $\rho_i$ independent uniform. At every $x$ it equals 1 with
  probability $1-(1-p)^r\ge1-e^{-pr}\ge\frac34=\frac12+\frac14$. Lemma 3.7 with
  $\varepsilon=\frac14$ gives a formula $H^*$ with leaves in $\mathcal F$, of depth
  $d+O(1+\log\log|X|)$, with $H^*(x)=1$ for all $x\in X$. Protocol: from the root,
  Alice names at each $\vee$ gate a child that is 1 at $x$ (one bit); at each $\wedge$
  gate both children are 1 at $x$ and the rule "left" is used (one bit sent, to keep a
  tree of the same depth). At the leaf $g_\rho$, $G(x,\rho)$ holds; they run $\Pi_\rho$.
  Cost $c_0+\log\frac1p+O(1)+O(\log\log|X|)$. So Lemma 3.7 implies Lemma 29.1 up to
  the constant factor hidden in its $O(\log\log|Z|)$, which the source does not state.
  It does not imply the constants of Lemma 2.2. $\square$
- *Lemma 29.1 implies the step of the proof of Theorem 1.2?* No. That step needs a
  rectangle good for both players at once. Neither player can name an index good for
  the other, and the step uses $\delta>\frac12$ on each side (two sets of density above
  $\frac12$ meet) through the majority formula. Lemma 2.2 and Lemma 2.3 do not apply: the
  distribution $\Lambda$ is not a product of one coin per player.
- *Same device?* No. The step of Theorem 1.2 is two-sided majority amplification. What
  it shares with Lemma 29.1 is the shape of the additive term (a $\log\log$ of the set
  over which the union is taken).

### 5.3 Chukhin and others, proof of Theorem 1.5 (pp. 9 to 10), and Beimel, Ben Daniel, Kushilevitz, Weinreb, ICALP author copy, Theorem 4 (p. 6)

Read on page images: the proof of Theorem 1.5 as recorded in the sheet §4.5 (greedy
halving on the matrix of $H$ over $F_0\times F_1$; a family $v^{(1)},\dots,v^{(t)}$,
$t\le\min\{n,\ell\}$, covering one side; a balanced $\wedge$ over $t$ terms); BBKW
Theorem 4 and Propositions 1, 2 and the proof (a covering sequence of $2n$ pairs; Alice
"guesses" an index, a nondeterministic protocol).

- *State or imply Lemma 29.1?* No. Neither has a distribution with a density lower bound
  for every input of one side. The halving of Theorem 1.5 chooses, at each step, a row
  or a column, whichever side has density at least $\frac12$; the matrix of
  $H$ need not have density $\frac12$ in every row. BBKW cover **pairs** of inputs,
  and the index is guessed, not computed.
- *Lemma 29.1 implies them?* No: their hypotheses do not give (a) of Definition 1.1 for
  one fixed side.
- *Same device?* No. Shared element, in my reading: one side's inputs are covered by a
  family of about $\log$ of that side's size, and the index costs about $\log\log$ of it.
  In Theorem 1.5 the formula's balanced $\wedge$ over $t$ terms is, through the
  game, an index named by the player of the covered side; the covering is
  deterministic and two-sided in its construction.

### 5.4 What of N29 is in print, and what is not found

- **In print in substance, special case:** the device "goodness determined by one
  player's input; a covering family of size about $\log|U|$ by an averaging count; the
  index named by that player", with $p=\frac12$ and for one hash family, in Feder,
  Kushilevitz, Naor, Nisan 1995 (doi:10.1137/S0097539792235864), author copy, p. 5
  (Claim 1 and the single-instance protocol credited there to Orlitsky); read on the page
  image.
- **Implied by a printed statement, constants hidden:** a form of Lemma 29.1,
  $\mathrm{CC}(R)\le c_0+\log\frac1p+O(\log\log|X|)+O(1)$, follows from Lemma 3.7 of
  Chukhin, Kulikov, Mihajlin, Smal (arXiv 2611.36230v1, p. 9, credited there to
  Valiant 1984) by the argument of 5.2. Valiant 1984 was not opened.
- **Not found:** the definition of $D^1$; Lemma 29.1 with its constants; the witness
  form; Corollary 29.2 (the ceiling for $h^{\diamond k}$); the per-level sentence; the
  reading of N27. For these: no source found after a search under: the search record of
  the K-11 sheet, §4.1 (Q1 to Q9, R1 to R7, L1, A1 to A12; the names searched include
  "advice", "private coins of one player", "one-sided randomness", "derandomization by
  a union bound over one player's inputs"), and the reading of the passages of 5.1 to
  5.3. I ran no search of my own in this run.

## 6. N30 as a theorem (monotone kernels)

**Setting.** $h$ on $m$ bits, monotone and not constant. A *minterm* is a minimal
$S\subseteq[m]$ with $h(\mathbf 1_S)=1$; $\mathcal M$ is the set of minterms,
$M=|\mathcal M|$, $C=\max_{S\in\mathcal M}|S|\ge1$. Every $S\in\mathcal M$ is non-empty.

**Hypothesis $\mathrm{H}(c_0,p)$.** The monotone game of $h$ has a protocol with
one-sided coins $(\mathcal R,\Pi,G)$, Alice vouching, parameters $(c_0,p)$, in witness
form with $w(x)=S(x)$, a minterm with $S(x)\subseteq\{i:x_i=1\}$ that Alice picks.

*Reduction.* Under $\mathrm H(c_0,p)$: for every $S\in\mathcal M$, $S(\mathbf 1_S)=S$
(the only minterm inside $S$ is $S$). So by (a) at $x=\mathbf 1_S$, $S$ has at least
$p|\mathcal R|$ good strings; and by (b) at $x=\mathbf 1_S$, if $G'(S,\rho)$ then for
every $y\in h^{-1}(0)$ the run of $\Pi_\rho$ on $(\mathbf 1_S,y)$ ends at some $i$ with
$i\in S$ and $y_i=0$. Below, Alice always plays $\Pi_\rho$ with input $\mathbf 1_S$.
This is what makes the answer stay inside her witness tree.

**Witness trees.** A witness tree of height $k$ is a set $W$ of nodes (words over $[m]$
of length at most $k$) with: the root in $W$; the parent of every non-root node of $W$
in $W$; for every $v\in W$ of length below $k$, $S_v=\{c:vc\in W\}\in\mathcal M$.
$W(x)$, for $h^{\diamond k}(x)=1$: top-down, $S_v=S\bigl(x(v0),\dots,x(v(m-1))\bigr)$.
By induction every node put in is heavy ($x(v)=1$), so $S_v$ is defined; $W(x)$
depends on $x$ alone, and its leaves are 1s of $x$.

**Lemma 6.1 (count).** The number $N_k$ of witness trees of height $k$ is at most
$M^{e_k}$, $e_k=\sum_{j=0}^{k-1}C^j$.

*Proof.* $N_0=1$. A tree of height $k$ is a minterm $S$ at the root and a tree of height
$k-1$ at each $c\in S$: $N_k=\sum_{S}N_{k-1}^{|S|}\le M\,N_{k-1}^C$ as $N_{k-1}\ge1$.
Induction. $\square$

**Lemma 6.2 (paths).** A witness tree of height $k$ has at most $C^{k-1}$ sets of inner
nodes of root-to-leaf paths, whatever the sizes of its minterms.

*Proof.* The inner nodes of a path are the ancestors of its node of depth $k-1$ and that
node; the tree has at most $C^{k-1}$ nodes of depth $k-1$, as every node has at most
$C$ children in it. $\square$

(Point 7, "the count of paths when minterms have different sizes": Lemma 6.2 needs
only the maximum $C$; the seed's $C^{k-1}$ is right.)

**Systems and codes.** Put $e=\lceil\log\frac1p\rceil$, $P=2^e$ (so $pP\ge1$), and
$$s_k=\Bigl\lceil2\bigl((k-1)\ln C+k\ln(1+e^{-1/2})+\ln2\bigr)\Bigr\rceil .$$
A system $\sigma$ gives every node $v$ of length below $k$ a sequence
$\rho_{v,1},\dots,\rho_{v,L}\in\mathcal R$, $L=s_kP$. For a witness tree $W$ and an
inner node $v$ of $W$: $i(W,v)$ is the least $i$ with $G'(S_v,\rho_{v,i})$ ($\infty$ if
none), $q(W,v)=\lfloor(i-1)/P\rfloor$. $\sigma$ is *good* for $W$ if every $i(W,v)$ is
finite and $\sum q(W,v)\le s_k-1$ along every root-to-leaf path. The index $i$ is sent
in the Rice code: $q$ ones, a zero, then $(i-1)\bmod P$ in $e$ bits; prefix-free; length
$q+1+e$.

**Lemma 6.3 (a random system).** Fix $W$. Draw all $\rho_{v,i}$ independent and
uniform. Then $\sigma$ is good for $W$ with probability at least $\frac12$.

*Proof.* Fix an inner node $v$. For an integer $j$ with $0\le j\le s_k$, the event
$q(W,v)\ge j$ (with $\infty\ge j$) is the event that the first $jP$ strings at $v$ are
bad for $S_v$: probability at most $(1-p)^{jP}\le e^{-pPj}\le e^{-j}$ (point 7, "the
tail of the code lengths": $\Pr[q\ge j]\le e^{-j}$ is right, with the Rice parameter a
power of two at least $1/p$). Let $\tilde q_v=\min(q(W,v),s_k)$ and $g$ a variable with
$\Pr[g\ge j]=e^{-j}$ ($j\ge0$). Then $\Pr[\tilde q_v\ge j]\le\Pr[g\ge j]$ for all $j$, so
for increasing $\varphi$, $E\varphi(\tilde q_v)\le E\varphi(g)$ (write
$E\varphi(Z)=\varphi(0)+\sum_{j\ge1}(\varphi(j)-\varphi(j-1))\Pr[Z\ge j]$). With
$\varphi(z)=e^{z/2}$: $E e^{g/2}=\sum_je^{j/2}e^{-j}(1-e^{-1})=\frac{1-e^{-1}}{1-e^{-1/2}}
=1+e^{-1/2}$ (check C4a). On one path the $k$ inner nodes are distinct, so the
$\tilde q_v$ are independent. A path fails iff $\sum_v\tilde q_v\ge s_k$ (if some
$q\ge s_k$ or $i=\infty$, then $\tilde q_v=s_k$; otherwise $\tilde q=q$). Markov:
$$\Pr\Bigl[\sum\tilde q_v\ge s_k\Bigr]\le(1+e^{-1/2})^k\,e^{-s_k/2}.$$
Union over at most $C^{k-1}$ paths (Lemma 6.2):
$C^{k-1}(1+e^{-1/2})^ke^{-s_k/2}\le\frac12$ by the choice of $s_k$. $\square$

(Check C4b computes the exact negative-binomial tail at $s_k$ for $k\le60$, $C\le64$:
$C^{k-1}\cdot$tail is at most $0.057$, below the Markov bound.)

**Lemma 6.4 (covering).** With $t=\lfloor e_k\log M\rfloor+1$ there is a family of $t$
systems containing a good one for every witness tree of height $k$.

*Proof.* $t$ independent random systems all fail for a fixed $W$ with probability at most
$2^{-t}$ (Lemma 6.3); there are at most $M^{e_k}=2^{e_k\log M}<2^t$ witness trees
(Lemma 6.1). $\square$

**Theorem 6.5 (N30, monotone case).** Let $h$ be monotone, not constant, on $m$ bits,
with $M$ minterms of size at most $C$, satisfying $\mathrm H(c_0,p)$. Then for every
$k\ge1$:
$$D_m(h^{\diamond k})\ \le\ k\bigl(c_0+\lceil\log\tfrac1p\rceil+1\bigr)+s_k-1
+\bigl\lceil\log\bigl(\lfloor e_k\log M\rfloor+1\bigr)\bigr\rceil .$$

*Proof.* The family $\Sigma$ of Lemma 6.4 is fixed. Alice sends the index of the first
$\sigma\in\Sigma$ good for $W(x)$, in exactly $\lceil\log t\rceil$ bits. Invariant at
the current node $v$: $v\in W(x)$ and $y(v)=0$. It holds at the root. At $v$ of depth
below $k$: Alice sends $i=i(W(x),v)$ in the Rice code ($q+1+e$ bits; Bob decodes, as the
code is prefix-free); both take $\rho=\rho_{v,i}$; they run $\Pi_\rho$ with Alice's
input $\mathbf 1_{S_v}$ and Bob's input $(y(v0),\dots,y(v(m-1)))$, which is a 0 of $h$
since $y(v)=0$. By the reduction the run ends at $c\in S_v$ with $y(vc)=0$; they move to
$vc\in W(x)$. At depth $k$ the node $\ell$ is a leaf of $W(x)$, so $x_\ell=1$, and
$y_\ell=0$: output $\ell$. Cost: the nodes met lie on one root-to-leaf path of $W(x)$,
Bob's answers choose which, and $\sigma$ is good on every path, so
$\sum q\le s_k-1$. Total at most $\lceil\log t\rceil+k(e+1+c_0)+s_k-1$. Lemma 2.1 of
K-12 turns the protocol into a monotone formula of that depth. $\square$

**Reading, and the seed's claim.** $s_k\le1.3863(k-1)\log C+0.9482k+2.39$, and for
$C\ge2$, $e_k\le2C^{k-1}$, so the last term is at most $(k-1)\log C+\log\log M+3$ (for
$C=1$: $\log k+\log\log M+2$). Hence
$$D_m(h^{\diamond k})< k\bigl(c_0+\log\tfrac1p+2.39\log C+2.95\bigr)+\log\log M+O(1)
\quad(C\ge2,\ M\ge2),$$
which is the seed's form $k(c_0+\log\frac1p+O(\log C)+O(1))+\log\log M+O(1)$, now with
constants. One level by Lemma 2.2 (witness form, $|\mathcal W|=M$, $M\ge2$) costs at
most $c_0+\lceil\log(\ln M/p)\rceil$; and $M\le m^C$ (send a minterm to its increasing
list of elements padded with its last element: an injection into $[m]^C$), so
$\ln M\le C\ln m$. Iteration replaces $\log\ln M\approx\log C+\log\log m$ per level by
$O(\log C)$ per level plus $\log\log M$ once. **The seed's claim is confirmed for
monotone kernels**, with the constants above.

## 7. The kernel that is not monotone ("the general case" of N30)

The seed: "the player who holds value 1 at a node vouches there. Two announcements." In
the game of $h^{\diamond k}$ the invariant is $x(v)\ne y(v)$; at $v$ the 1-holder knows
he is the 1-holder, and so does the other player.

**The step that fails.** Lemma 6.3 needs, for each vouching player $P$, a set of paths
fixed by $P$'s input alone that contains every path the run can take, of size at most
$C^{k-1}$. In the monotone case the path stays in $W(x)$. In the general case, at a node
where $P$ holds 0 the next child is chosen by the other player's coin and certificate,
which $P$'s input does not fix. Then $P$'s set of paths must contain every child that
some input of the other player can lead to; for a kernel that depends on all its
variables this can be all $m$ children, and up to $m^{k-1}$ paths. The union bound of Lemma 6.3 then needs
$s\ge2(k-1)\ln m$, about $1.39\log m$ bits per level, more than the $\log\log m$ that
iteration is meant to save. So the sketch does not give the claim for a general kernel.
This refutes the step, not the claim.

**A corrected hypothesis.** $h$ on $m$ bits, not constant. A *1-certificate* is a
pair $K=(S,\alpha)$, $S\subseteq[m]$, $\alpha\in\{0,1\}^S$, with $h(u)=1$ for every $u$
with $u|_S=\alpha$; a *0-certificate* likewise with $h(u)=0$; the *type* of $K$ is that
value. A 1-certificate $(S,\alpha)$ and a 0-certificate $(S',\beta)$ have some
$i\in S\cap S'$ with $\alpha_i\ne\beta_i$: otherwise a point $u$ with $u|_S=\alpha$,
$u|_{S'}=\beta$ exists and has both values. Fix maps $\kappa_1$ on $h^{-1}(1)$ and
$\kappa_0$ on $h^{-1}(0)$ that give each input a certificate of its type consistent with
it. $\mathcal K$ is the set of certificates in their images, $M^\pm=|\mathcal K|$,
$C=\max|S|$ over $\mathcal K$.

The *certificate game*, in two forms. (A1): Alice holds a 1-certificate in $\mathcal K$,
Bob a 0-certificate in $\mathcal K$. (B1): the same with the players exchanged. Answer:
$i\in S\cap S'$ with $\alpha_i\ne\beta_i$. Hypothesis $\mathrm H^\pm(c_0,p)$: (A1) has
a protocol with one-sided coins with Alice vouching, and (B1) one with Bob vouching, both
with parameters $(c_0,p)$; in each, goodness is a predicate of the 1-certificate.

*Certificate trees.* For $x$ and a node $v$ put
$K^x_v=\kappa_{x(v)}\bigl(x(v0),\dots,x(v(m-1))\bigr)=(S^x_v,\alpha^x_v)$. $A(x)$: the
root is in it; for $v\in A(x)$ of length below $k$, its children in $A(x)$ are $vc$,
$c\in S^x_v$; every inner node carries the label $K^x_v$. $A(x)$ is a function of $x$.
For $v\in A(x)$ the value $x(v)$ is the type of $K^x_v$, and $\alpha^x_v(c)=x(vc)$. A
*certificate tree* is any such labelled tree (a set of nodes closed under parents, inner
nodes labelled by members of $\mathcal K$ whose sets are their sets of children). By
the recursion of Lemma 6.1 there are at most $(M^\pm)^{e_k}$ of them; each has at most
$C^{k-1}$ sets of inner nodes of paths (Lemma 6.2).

*Systems.* Alice's system gives every node a sequence of coin strings of (A1), Bob's of
(B1), with $e$, $P$, $s_k$, $L$ as in section 6. For Alice's system $\sigma_A$ and a
certificate tree $\mathcal T$: $i_A(\mathcal T,v)$ is defined at the inner nodes $v$ of
type 1 (the least $i$ such that the $i$-th string at $v$ is good for the label of $v$);
$\sigma_A$ is good for $\mathcal T$ if along every root-to-leaf path the sum of
$q_A(\mathcal T,v)$ over its inner nodes of type 1 is at most $s_k-1$. Bob: the same
with type 1 for his labels. The proofs of Lemmas 6.3 and 6.4 apply word for word: a path
now has at most $k$ terms, and $E e^{\tilde q/2}\ge1$, so fewer terms only lower the
Markov bound. So with $t=\lfloor e_k\log M^\pm\rfloor+1$ there are families
$\Sigma_A$, $\Sigma_B$ of $t$ systems each, with a good member for every certificate
tree.

**Theorem 7.1 (N30, general case, corrected).** Let $h$ on $m$ bits be non-constant and
satisfy $\mathrm H^\pm(c_0,p)$, with $\mathcal K$, $M^\pm\ge2$, $C$ as above. Then for
every $k\ge1$:
$$D(h^{\diamond k})\ \le\ k\bigl(c_0+\lceil\log\tfrac1p\rceil+1\bigr)+2(s_k-1)
+2\bigl\lceil\log\bigl(\lfloor e_k\log M^\pm\rfloor+1\bigr)\bigr\rceil .$$

*Proof.* Alice sends the index of the first member of $\Sigma_A$ good for $A(x)$, Bob
that of $\Sigma_B$ good for $B(y)$, $\lceil\log t\rceil$ bits each. Invariant at the
current node $v$: $v\in A(x)\cap B(y)$ and $x(v)\ne y(v)$. At the root, $x(v)=1$,
$y(v)=0$. At $v$ of length below $k$: both know who holds 1 (each knows his own value,
and the values differ). Say Alice ($x(v)=1$; Bob's case is symmetric, with (B1) and
$\Sigma_B$). Alice sends $i=i_A(A(x),v)$ in the Rice code; both take the $i$-th string
$\rho$ at $v$ of her system; they run the (A1) protocol $\Pi_\rho$ with Alice's input
$K^x_v$ (a 1-certificate) and Bob's input $K^y_v$ (a 0-certificate, as $y(v)=0$).
$\rho$ is good for $K^x_v$, so the answer is $c\in S^x_v\cap S^y_v$ with
$\alpha^x_v(c)\ne\beta^y_v(c)$, that is $x(vc)\ne y(vc)$; and $vc\in A(x)\cap B(y)$. At
length $k$ the node $\ell$ has $x_\ell\ne y_\ell$: output $\ell$. Cost: the nodes met lie
on one root-to-leaf path of $A(x)$ and of $B(y)$. Alice's unary parts are at her type-1
nodes of that path, at most $s_k-1$ in all; Bob's likewise. Each node costs one fixed
part $e+1$ and at most $c_0$ bits of $\Pi_\rho$. Total at most
$2\lceil\log t\rceil+k(c_0+e+1)+2(s_k-1)$. Lemma 2.1 of K-12 gives the formula.
$\square$

*Remarks.* (1) Two announcements cost $2\lceil\log t\rceil$ once, and the per-level
slack doubles; the form $k(c_0+\log\frac1p+O(\log C)+O(1))+2\log\log M^\pm+O(1)$
remains. (2) For monotone $h$, with minterms as 1-certificates and maxterms as
0-certificates: if $\mathrm H(c_0,p)$ holds, then (A1) holds (Bob plays with the input
that is 1 outside $S'$; the answer $i\in S$ has that input 0, so $i\in S'$); and (B1) is
never used, since in the monotone game Alice holds 1 at every node met. Theorem 6.5 is
the sharper statement there. (3) Whether $\mathrm H^\pm$ holds with small $C$ and $c_0$
for a given non-monotone kernel is not examined; for parity every certificate has size
$m$, and the bound gives nothing. (4) The seed's general case is thus corrected in its
hypothesis (the certificate game in place of the game of $h$) and in its constants
(two announcements; $2(s_k-1)$).

## 8. Threshold $t$ (the test case of N30), and perfect hashing

$T_t^n$: 1 iff at least $t$ of $n$ inputs are 1; $2\le t\le n$, $t\mid n$, $r=n/t$.
Minterms: the $t$-sets; $C=t$, $M=\binom nt$.

- **Coins.** Colourings $\chi\colon[n]\to[t]$ with every class of size $r$. Good for a
  $t$-set $S$ iff injective on $S$. Probability
  $p_{n,t}=t!\,r^t/n^{\underline t}\ge t!/t^t$ ($n^{\underline t}=n(n-1)\cdots(n-t+1)\le
  n^t$): count colourings with $S$ rainbow, $t!\,(n-t)!/((r-1)!)^t$, over all,
  $n!/(r!)^t$. Check C5 enumerates six cases. $\log\frac1p\le\log\frac{t^t}{t!}\le
  t\log e<1.443t$ (as $t^t/t!\le e^t$). The seed's $1.45t$ is confirmed.
- **The coin protocol.** Bob holds at most $t-1$ ones, which use at most $t-1$ colours;
  he names an unused colour ($\lceil\log t\rceil$ bits). Alice names her element of
  that colour (unique, as $\chi$ is injective on $S$) by its rank in the class
  ($\lceil\log r\rceil$ bits). Answer $c\in S$, $y_c=0$. Goodness depends on $S$ only:
  $\mathrm H(c_0,p)$ holds with $c_0=\lceil\log t\rceil+\lceil\log r\rceil$.
- **One level, by perfect hashing.** Lemma 2.1 with $U$ the $t$-sets gives a family of
  $\lceil\ln\binom nt\,t^t/t!\rceil$ colourings, one injective on every $t$-set: a
  $t$-perfect family of balanced colourings, obtained by counting. Then
  $D_m(T_t^n)\le\lceil\log t\rceil+\lceil\log r\rceil+\lceil\log(\ln\binom nt/p_{n,t})\rceil
  \le\log n+1.443t+\log t+\log\ln n+O(1)$. Families from the literature (splitters of
  Naor, Schulman, Srinivasan; memory, to be sourced, issue K-17) are not used.
- **$k$ levels.** Theorem 6.5 with $C=t$, $M=\binom nt$:
  $$D_m\bigl((T_t^n)^{\diamond k}\bigr)\le k\bigl(\lceil\log t\rceil+\lceil\log r\rceil+
  \lceil\log\tfrac{t^t}{t!}\rceil+1\bigr)+s_k-1+\bigl\lceil\log(\lfloor e_k\log\tbinom nt\rfloor+1)\bigr\rceil ,$$
  that is $k(\log n+1.443t+2.39\log t+O(1))+\log\log n+\log t+O(1)$. The seed's
  "expected" bound $k(\log n+O(t))+\log\log n+O(\log t)$ is confirmed.
- **Not treated:** the lower bound $\log(t(n-t+1))$ per level (a Khrapchenko-type
  bound; K-13 and K-17), and whether $O(\log t)$ per level is reachable (the one-level
  bounds of Friedman, Boppana, Radhakrishnan, from memory in the seed). Not with these
  coins and these bounds: Theorem 6.5 charges $\lceil\log\frac1p\rceil$ per level,
  and $\log\frac1{p_{n,t}}\to\log\frac{t^t}{t!}$ as $n\to\infty$ with $t$ fixed,
  which is $t\log e-O(\log t)$, linear in $t$. Another coin space would be needed.

## 9. N34, claims 2 to 5

**Claim 2.** $h=\bigvee_{\pi\in\Pi}g_\pi$, each $D(g_\pi)\le d$, $\Pi\ne\emptyset$.
Then $D(h)\le\lceil\log|\Pi|\rceil+d$: a balanced $\vee$-tree of depth
$\lceil\log|\Pi|\rceil$ over formulas for the $g_\pi$. *Confirmed.* For threshold 2:
with $\Pi$ the $b$ digit colourings of K-12 §1.4 and
$g_\beta=(\bigvee_{\beta(i)=0}x_i)\wedge(\bigvee_{\beta(i)=1}x_i)$, $T_2^n=\bigvee_\beta
g_\beta$ (two distinct positions differ in a digit; one 1 makes one $\vee$ zero for
every $\beta$), $d=1+(b-1)=b$, so $D\le\lceil\log b\rceil+b$, claim 1 of N24. With
$\Pi$ *all* balanced colourings, as the seed says, the bound is about $n$: true but
useless. *Corrected*: take $\Pi$ the digit colourings.

**Claim 3 ("a random family of $2^s$ members gives $D(h)\ge s-O(\log m)$ for most
choices").** As stated it is not a statement: the law of the $g_\pi$ is not given, and
for some laws it fails. Two facts:

- *It fails without hypotheses.* If $g_\pi$ are single literals ($d=0$), then $h$ is an
  $\vee$ of at most $2m$ distinct literals and $D(h)\le\lceil\log2m\rceil$ for every
  $s$. In general $D(h)\le m+\lceil\log m\rceil$ (a DNF), so $s\le m+O(\log m)$ is
  needed.
- **Proposition 9.1 (a version that holds).** Let $m\ge2$ be even, $1\le s\le
  m-\log(m+1)-1$, and let $\Pi$ be a uniformly random set of $2^s$ distinct subsets of
  $[m]$ of size $m/2$, $g_S=\bigwedge_{i\in S}x_i$ ($d=\lceil\log(m/2)\rceil$). Then
  $h_\Pi=\bigvee_{S\in\Pi}g_S$ satisfies
  $s-\log\log(6m)-1<D(h_\Pi)\le s+\lceil\log(m/2)\rceil$ with probability at least
  $1-2^{-2^{s-1}}$.

  *Proof.* Upper: claim 2. Lower: the sets of $\Pi$ form an antichain, so they are
  exactly the minterms of $h_\Pi$, and distinct $\Pi$ give distinct functions. There are
  $\binom{N}{2^s}$ choices, $N=\binom m{m/2}\ge2^m/(m+1)\ge2^s$, all equally likely, and
  $\log\binom N{2^s}\ge2^s\log(N/2^s)\ge2^s(m-\log(m+1)-s)\ge2^s$. Formulas of depth at
  most $D$: at most $(6m)^{2^D}/3$ (Proposition 2.4). With
  $D=\lfloor s-\log\log(6m)\rfloor-1$, $2^D\log(6m)\le2^{s-1}$, so
  $\Pr[D(h_\Pi)\le D]\le2^{2^{s-1}}/2^{2^s}=2^{-2^{s-1}}$ (each function comes from at
  most one $\Pi$, so the event is a union over formulas of depth at most $D$ of events of
  probability $1/\binom N{2^s}$). Otherwise $D(h_\Pi)\ge D+1=\lfloor
  s-\log\log(6m)\rfloor>s-\log\log(6m)-1$. (If $D<0$ the lower bound is trivial.)
  $\square$

  So for this law the claim holds, with $O(\log\log m)$ in place of $O(\log m)$. Here
  the witnesses are sparse: a 1-input with exactly $m/2$ ones has at most one good
  $\pi$.

**Claim 4.** *Setting.* $h=\bigvee_{\pi\in\Pi}g_\pi$ on $m$ bits, $h$ not constant,
$\Pi$ a finite non-empty index set. *Dense witnesses with density $p$*: every
$x\in h^{-1}(1)$ has $|\{\pi:g_\pi(x)=1\}|\ge p|\Pi|$, $0<p\le1$. Let
$\Pi^+=\{\pi:g_\pi\not\equiv0\}$. For $\pi\in\Pi^+$, $g_\pi$ is not constant, since
$g_\pi\le h$ gives $g_\pi^{-1}(0)\supseteq h^{-1}(0)\ne\emptyset$. Two quantities:
$$c_0=\max_{\pi\in\Pi^+}\mathrm{CC}(\mathrm{KW}_{g_\pi}),\qquad
c_0^m=\max_{\pi\in\Pi^+}\mathrm{CC}(\mathrm{KW}^m_{g_\pi})\ \ (\text{when every }g_\pi
\text{ is monotone}).$$
By Lemma 1.4, $c_0\le\max_\pi D(g_\pi)$ and $c_0^m\le\max_\pi D_m(g_\pi)$. **How they
differ:** $c_0\le c_0^m$ always (an answer of the monotone game is an answer of the general
game, on the same inputs); $c_0^m$ may be larger, and how much larger is not examined here
(separations of monotone from general depth are from memory, to be sourced, and are not
used).

**Proposition 9.2 (one level, general game).** In this setting, if $|h^{-1}(1)|\ge2$,
$\mathrm{CC}(\mathrm{KW}_h)<c_0+\log\frac1p+\log m+0.472$; if $|h^{-1}(1)|=1$,
$\mathrm{CC}(\mathrm{KW}_h)\le c_0$.

*Proof.* Coins $\Pi$, uniform; $G(x,\pi)=[g_\pi(x)=1]$, a predicate of $x$. Trees over
$X\times Y=h^{-1}(1)\times h^{-1}(0)$: for $\pi\in\Pi^+$ take an optimal tree for
$\mathrm{KW}_{g_\pi}$, over $g_\pi^{-1}(1)\times g_\pi^{-1}(0)$, and extend it: Bob's node
functions are already defined on $Y\subseteq g_\pi^{-1}(0)$; Alice's are set to $0$ on
$X\setminus g_\pi^{-1}(1)$. For $\pi\notin\Pi^+$ take any tree of depth 0. Depth at most
$c_0$. (a) is the density hypothesis. (b): if $g_\pi(x)=1$ then $\pi\in\Pi^+$, and the run
on $(x,y)$ is a run of the optimal tree; it ends at $i$ with $x_i\ne y_i$, an answer of
$\mathrm{KW}_h$. Lemma 2.2, item 3, with $|X|\le2^m-1$, so
$\log\ln|X|<\log m+\log\ln2<\log m-0.528$; item 1 if $|X|=1$. $\square$

So at one level the naming cost is of union-bound type: $\log\frac1p+\log\ln|X|+1$ in
place of $\lceil\log|\Pi|\rceil$.

**Proposition 9.3 (under iteration, monotone).** In this setting let $h$ and every
$g_\pi$ be monotone, and let $h$ have $M$ minterms of size at most $C$. Then
$\mathrm H(c_0^m,p)$ of section 6 holds, and for every $k\ge1$
$$D_m(h^{\diamond k})\le k\bigl(c_0^m+\lceil\log\tfrac1p\rceil+1\bigr)+s_k-1
+\bigl\lceil\log\bigl(\lfloor e_k\log M\rfloor+1\bigr)\bigr\rceil ,$$
with $s_k$, $e_k$ as in section 6.

*Proof.* Witness map $w(x)=S(x)$, a minterm of $h$ inside $\{i:x_i=1\}$ chosen by a fixed
rule from $x$. Goodness $G'(S,\pi)=[g_\pi(\mathbf 1_S)=1]$. (a): $\mathbf 1_S$ is a
1-input of $h$, so the density hypothesis at $\mathbf 1_S$ gives at least $p|\Pi|$ good
$\pi$. Trees: for $\pi\in\Pi^+$ let $T_\pi$ be an optimal tree for
$\mathrm{KW}^m_{g_\pi}$. Define the tree for $\pi$ over $X\times Y$: Bob plays as in
$T_\pi$ ($Y\subseteq g_\pi^{-1}(0)$); Alice, holding $x$, plays the node functions of
$T_\pi$ at the point $\mathbf 1_{S(x)}$ (and $0$ where $\mathbf 1_{S(x)}\notin
g_\pi^{-1}(1)$). For $\pi\notin\Pi^+$, any tree of depth 0. (b): if
$G'(S(x),\pi)$, the run on $(x,y)$ is the run of $T_\pi$ on $(\mathbf 1_{S(x)},y)$; it
ends at $i$ with $(\mathbf 1_{S(x)})_i=1$ and $y_i=0$, so $i\in S(x)$, $x_i=1$, $y_i=0$:
an answer of the monotone game of $h$. Depth at most $c_0^m$. This is $\mathrm
H(c_0^m,p)$, in witness form with $w(x)=S(x)$. Theorem 6.5 gives the bound. $\square$

**What is not shown (a gap, marked).** The same bound with $c_0$ in place of $c_0^m$.
Theorem 6.5 needs a protocol for the **monotone** game of $h$: on $(\mathbf 1_S,y)$ a tree
for the general game of $g_\pi$ may end at $i\notin S$ with $y_i=1$, and the reduction of
section 6 ("the run ends at some $i\in S$ with $y_i=0$") fails. For $h$ or some $g_\pi$
not monotone: Theorem 7.1 would apply under $\mathrm H^\pm(c_0,p)$; whether dense
witnesses give $\mathrm H^\pm$ is not examined. Not shown.

"At most about $\log m$ per level is saved" is Corollary 3.2; it holds for every protocol
with one-sided coins for the game of $h^{\diamond k}$ ($h$ not constant; the monotone game
for monotone $h$), so it applies here with no further hypothesis.

*Verdict on claim 4.* Corrected: one level confirmed with $c_0$ (Proposition 9.2);
"paid once" under iteration derived with $c_0^m$, for monotone $h$ and $g_\pi$
(Proposition 9.3); with $c_0$ under iteration, and for kernels that are not monotone, not
shown. *Sparse witnesses*: naming $\pi$ at every level costs
$\lceil\log|\Pi|\rceil=s$ per level ($D(h^{\diamond k})\le k\,D(h)$ by substituting
formulas, and claim 2; an upper bound of one protocol, not a lower bound). *Confirmed as a
statement about that protocol.*

**Claim 5** (for sparse witnesses, is $\delta(h)\ge s-O(\log m)$?). A question; nothing
above answers it. Corollary 3.2 shows only that $D^1(\mathrm{KW}_{h^{\diamond k}})$ is at
most $\log m+0.472/k$ per level below $D(h^{\diamond k})$; it says nothing on how large
$D(h^{\diamond k})$ is. **Open.**

## 10. Verdict table

| Seed item | Verdict | Where |
| --- | --- | --- |
| N29 definition | corrected: made exact (depth $c_0$ per tree; $G$ a predicate of one input; $D^1$ an infimum; exchanged version; witness form); $G$ depending on $y$ shown to break the lemma | §1, Prop. 2.4 |
| N29 Lemma 29.1, left inequality | confirmed | Lemma 2.2 (3) |
| N29 Lemma 29.1, right inequality ($|X|\ge3$, constant 2) | confirmed as stated; sharpened: constant 1, $|X|\ge2$, exact form $c_0+\lceil\log(\ln|X|/p)\rceil^+$; $|X|=1$ treated separately | Lemma 2.2 |
| N29 "$|X|$ may be replaced by $|\mathcal W|$" | confirmed, with $|\mathcal W|\ge2$ or $|w(X)|$ | Lemma 2.2 (5) |
| N29 Corollary 29.2 | confirmed; constant $-2$ improves to $-0.472$; stated for $\mathrm{CC}$ and $D$; $X=f^{-1}(1)\subseteq\{0,1\}^{m^k}$; $h$ non-constant needed | Cor. 3.2, Lemma 3.1 |
| N29 "at most $\log m+2/k$ per level" | confirmed, with "however organised" limited to goodness by one input; product coins: $2\log m+1/k$; joint goodness: no ceiling | §3 |
| N29 reading (N27 is the case $h=T$) | confirmed; numbers checked against K-12 | §4, C3 |
| N29 reading ($H(t)$; "one-sided coins cannot do this") | corrected: it bounds $D-D^1$ only | §3 |
| N29 remark (shared coins) | not treated (figures from memory); Prop. 2.4 gives the qualitative point | §2 |
| N29 "in print: not searched" | passages decided: FKNN p. 5 is the device in a special case ($p=\frac12$); Lemma 3.7 of Chukhin and others implies Lemma 29.1 with hidden constants; the proofs of Theorems 1.2, 1.5 and BBKW Theorem 4 are other devices | §5 |
| N30 claim (monotone) | confirmed, with constants | Theorem 6.5 |
| N30 "one level costs $c_0+\log\frac1p+\log\ln M+2$" | confirmed (constant 1 suffices); $\ln M\le C\ln m$ confirmed | §6 |
| N30 sketch: Golomb code tail $\Pr[q\ge s]\le e^{-s}$ | confirmed (Rice parameter $2^{\lceil\log(1/p)\rceil}$) | Lemma 6.3 |
| N30 sketch: $C^{k-1}$ paths | confirmed, for any mix of minterm sizes | Lemma 6.2 |
| N30 sketch: $M^{(C^k-1)/(C-1)}$ witness trees | confirmed ($e_k$; $C=1$ included) | Lemma 6.1 |
| N30 sketch: covering as in Lemma 26.2 | confirmed | Lemma 6.4 |
| N30 general case (kernel not monotone) | the step fails as sketched (paths not fixed by one input); corrected: hypothesis on the certificate game ($\mathrm H^\pm$), two announcements, Theorem 7.1 | §7 |
| N30 threshold $t$: $p\ge t!/t^t$, $\log\frac1p\le1.45t$ | confirmed ($1.443t$) | §8, C5 |
| N30 threshold $t$: protocol and expected bound | confirmed | §8 |
| N30 threshold $t$: lower bound $\log(t(n-t+1))$; $O(\log t)$ in print | not treated | §8 |
| N34 claim 2 | confirmed; the example corrected (digit colourings) | §9 |
| N34 claim 3 | corrected: false without hypotheses; a version proved for random antichains, with $s-\log\log(6m)-2$ | Prop. 9.1 |
| N34 claim 4 | corrected: one level confirmed with $c_0=\max\mathrm{CC}(\mathrm{KW}_{g_\pi})$ (Prop. 9.2); "paid once" derived only with $c_0^m=\max\mathrm{CC}(\mathrm{KW}^m_{g_\pi})\ge c_0$, for monotone $h$ and $g_\pi$ (Prop. 9.3); **gap**: with $c_0$ under iteration, and for kernels not monotone, not shown; "at most about $\log m$ per level saved": Cor. 3.2 | §9 |
| N34 claim 5 | open (a question) | §9 |

## 11. Not verified

- Section 7: Lemmas 6.3 and 6.4 are applied to certificate trees "word for word"; the
  changes (paths with at most $k$ type-1 terms; labelled trees) are stated, not
  rewritten in full.
- Section 5: the readings of the three passages are mine. Lemma 3.7 of Chukhin and
  others is used as stated in the source; its proof and Valiant 1984 were not read.
  BBKW: the ICALP copy p. 6 only; the journal propositions as recorded in the sheet.
- No search of my own; the search record is the K-11 sheet's.
- The checks of `checks/K-14_constants.py` are beside the proofs; C4b uses floating
  point.
