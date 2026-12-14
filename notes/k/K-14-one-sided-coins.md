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
  §4.3 to §4.5 (§4.5 is quoted in 5.3). The passages themselves I read again on page
  images (section 5). By the ruling the sheet does not rank the passages; the readings of
  section 5 are mine.
- Printed words, read on page images, in section 5 only, never a step of a numbered
  statement of sections 1 to 4 or 6 to 9. Used as a premise: Lemma 3.6 of Chukhin,
  Kulikov, Mihajlin, Smal (p. 9), as printed, proof not read, in Proposition 5.2. Quoted
  for comparison and used as no premise:
  - Feder, Kushilevitz, Naor, Nisan: p. 4, the definition of the function and of
    $C(f^{(\ell)})$; p. 5, the family $H$ with "good" and "bad", Lemma 1, the three
    bullets of the protocol on one instance, the sentence that opens the case of $\ell$
    instances, Claim 1 with its sentence "In particular" and its proof; p. 6, the first
    two bullets of the protocol on $\ell$ instances, Claim 2 and two passages of its
    proof, Theorem 1.
  - Chukhin, Kulikov, Mihajlin, Smal: p. 8, the definition of De Morgan formulas, depth,
    $\mathrm D$ and $\mathrm L$; p. 9, Lemma 3.7, Theorem 1.5 and the first sentences of
    its proof; p. 10, the claim in that proof, the proof of the claim, the formula $G$
    and the sentence on its depth and leaves; p. 13, the end of the display that defines
    $\delta$, the distribution $\Lambda$, the sentence on the majority argument, the
    sentences on $\mathcal F$ and $\Psi$, and the walk down $\Psi$.
  - Beimel, Ben Daniel, Kushilevitz, Weinreb: p. 6, Theorem 4, Proposition 2 and two
    passages of the proof of Theorem 4.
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
count of Lemma 2.1′; check C2 compares greedy with least covers on random small
matrices. A printed bound for greedy set cover, to set beside Lemma 2.1, is to be
sourced (5.4); none is used.)

**Lemma 2.1′ (weighted, sharper count).** Let $U$ be a finite non-empty set, $\mathcal R$
finite, $\mu$ a probability distribution on $\mathcal R$, $0<p\le1$, and for every
$u\in U$ let $Q_u\subseteq\mathcal R$ with $\mu(Q_u)\ge p$. Let $t'$ be the least integer
$j\ge1$ with $|U|(1-p)^j<1$. Then there are $\rho_1,\dots,\rho_{t'}$ with
$\mu(\rho_i)>0$ such that every $Q_u$ contains some $\rho_i$. Moreover
$t'\le\lceil\ln|U|/p\rceil$ if $|U|\ge2$, $t'=1$ if $|U|=1$, and
$t'=\lfloor\log|U|\rfloor+1$ if $p=\frac12$.

*Proof.* Greedy with weights. Let $U_0=U$. Given $U_j\ne\emptyset$:
$\sum_\rho\mu(\rho)\,|\{u\in U_j:\rho\in Q_u\}|=\sum_{u\in U_j}\mu(Q_u)\ge p|U_j|$ and
$\sum_\rho\mu(\rho)=1$, so some $\rho$ with $\mu(\rho)>0$ lies in $Q_u$ for at least
$p|U_j|$ elements $u\in U_j$. Put $\rho_{j+1}=\rho$, $U_{j+1}=\{u\in U_j:\rho\notin
Q_u\}$; $|U_{j+1}|\le(1-p)|U_j|$. If some $U_j$ is empty, repeat a string. Then
$|U_{t'}|\le|U|(1-p)^{t'}<1$, so $U_{t'}=\emptyset$. The bounds on $t'$: for $|U|\ge2$,
$j=\lceil\ln|U|/p\rceil\ge1$ has $|U|(1-p)^j<|U|e^{-pj}\le1$; for $|U|=1$, $j=1$ has
$1-p<1$; for $p=\frac12$, $|U|2^{-j}<1$ iff $j\ge\lfloor\log|U|\rfloor+1$. $\square$

With $\mu$ uniform this is Lemma 2.1 with the count $t'$. At $p=\frac12$ the greedy picks
halve the uncovered set at each step, so they stop after **at most**
$\lfloor\log|U|\rfloor+1$ picks; they may stop earlier.

**Lemma 2.2 (Lemma 29.1, corrected).** Let $(\mathcal R,\Pi,G)$ be a protocol with
one-sided coins for $R$, Alice vouching, parameters $(c_0,p)$. Write
$\lceil r\rceil^+=\max(0,\lceil r\rceil)$.

1. If $|X|=1$: $\mathrm{CC}(R)\le c_0$.
2. If $|X|\ge2$: $\mathrm{CC}(R)\le c_0+\bigl\lceil\log\frac{\ln|X|}{p}\bigr\rceil^+$.
3. If $|X|\ge2$: $\mathrm{CC}(R)<c_0+\log\frac1p+\log\ln|X|+1$. Hence
   $D^1_A(R)\le\mathrm{CC}(R)\le D^1_A(R)+\log\ln|X|+1$.
4. The same with the players exchanged and $|Y|$ in place of $|X|$.
5. Witness form: the bounds of items 1 to 3 for the given protocol (not the second
   sentence of item 3, on $D^1_A$) hold with $|w(X)|$ in place of $|X|$; and
   $|\mathcal W|$ may be used in place of $|w(X)|$ when $|\mathcal W|\ge2$.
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

**What differs from the seed.** The seed defines its $D^1(R)$ with Alice vouching (a
predicate $G(x,\rho)$ of her input; "the same definition with the players exchanged"
gives a second measure), and the proof of its Lemma 29.1 has Alice name the index over
$X$. So the seed's $D^1$ there is $D^1_A$ of Definition 1.1, and its inequality reads, for
$|X|\ge3$, $D(R)\le D^1_A(R)+\log\ln|X|+2$. That is true and follows from item 3. The
constant 2 improves to 1, and $|X|\ge3$ to $|X|\ge2$. For $|X|=1$ the seed's formula has
$\log\ln1=-\infty$ and is false as written; item 1 replaces it. The seed's own proof is
right for $|X|\ge3$: there $a\ge\ln3>1$ and $\lceil\log t\rceil<\log(a+1)+1\le\log a+2$.

**With the minimum over both players the inequality is false.** Read with
$D^1=\min(D^1_A,D^1_B)$ of Definition 1.1, the inequality
$D(R)\le D^1(R)+\log\ln|X|+2$ fails. Example (given by the referee of this note): $q=9$,
$X=\{0,1,2\}$, $Y=Z=\mathbb F_2^q\setminus\{0\}$, and $(x,y,a)\in R$ iff
$\langle a,y\rangle=1$ (inner product over $\mathbb F_2$); Alice's input plays no part.
Bob vouching: coins $a\in Z$, uniform; $\Pi_a$ the tree with one leaf labelled $a$
($c_0=0$); $G(y,a)$ iff $\langle a,y\rangle=1$. For $y\ne0$ the map
$a\mapsto\langle a,y\rangle$ is a non-zero linear form, so exactly $2^{q-1}$ vectors give
1, none of them $0$; hence $p=2^{q-1}/(2^q-1)=\frac{256}{511}$ (check C10) and
$D^1(R)\le D^1_B(R)\le\log\frac{511}{256}<0.998$. On the other side, take a protocol tree
that solves $R$ and fix $x$. The labels of the leaves that the inputs $y$ reach span
$\mathbb F_2^q$: a non-zero $y$ orthogonal to all of them would reach a wrong label. So at
least $q=9$ leaves are reached, and $\mathrm{CC}(R)\ge\lceil\log9\rceil=4$. But
$D^1(R)+\log\ln3+2<0.998+0.136+2<3.14$. **What holds for the minimum:** if
$\max(|X|,|Y|)\ge2$, then $\mathrm{CC}(R)\le D^1(R)+\log\ln\max(|X|,|Y|)+1$. Proof: by
items 3 and 4, $\mathrm{CC}(R)\le D^1_A(R)+\log\ln|X|+1$ if $|X|\ge2$ and
$\mathrm{CC}(R)\le D^1_B(R)+\log\ln|Y|+1$ if $|Y|\ge2$; by item 1 and its exchanged form,
$\mathrm{CC}(R)\le D^1_A(R)$ if $|X|=1$ and $\mathrm{CC}(R)\le D^1_B(R)$ if $|Y|=1$, which is
below the bound as $\log\ln2+1>0$; and $\ln$ is increasing.

**Lemma 2.3 (two-sided product coins).** In the setting of Definition 1.3, with
$|X|,|Y|\ge2$:
$\mathrm{CC}(R)\le c_0+\lceil\log\frac{\ln|X|}{p_A}\rceil^++\lceil\log\frac{\ln|Y|}{p_B}\rceil^+
<c_0+\log\frac1{p_A}+\log\frac1{p_B}+\log\ln|X|+\log\ln|Y|+2$.
If $|X|=1$ the term for $X$ is $0$ (and likewise for $Y$).

*Proof.* Lemma 2.1 twice: $\rho_1,\dots,\rho_{t_A}$ cover $X$, $\tau_1,\dots,\tau_{t_B}$
cover $Y$. Alice sends $i$, Bob sends $j$, they run $\Pi_{\rho_i,\tau_j}$. The rest as
in items 2 and 3. If $|X|=1$, one $\rho$ is good for the one $x$ and Alice sends
nothing. $\square$

**Proposition 2.4 (point 6: $G$ must not depend on $y$).** Drop the requirement that $G$
depend on $x$ only: let $G\subseteq X\times Y\times\mathcal R$, with (a) for every pair
and (b) for every good triple. Then the conclusion of Lemma 2.2, item 3, fails: for every
$N\ge16$ there is $f$ on $N$ bits whose game has such a protocol with
$c_0+\log\frac1p=\log N$, while $\mathrm{CC}(\mathrm{KW}_f)\ge D(f)>2\log N+2>
\log N+\log\ln|X|+1$, and $|X|\ge2$.

*Proof.* Take $\mathcal R=\{1,\dots,N\}$, $\Pi_\rho$ the tree with one leaf labelled
$\rho$ ($c_0=0$), $G(x,y,\rho)\iff x_\rho\ne y_\rho$. Every pair has $x\ne y$, so
$p=1/N$. Now $\log\ln|X|<\log\ln2^N<\log N$, so the right side is below $2\log N+1$.
Counting: let $F(D)$ be the number of formulas of depth at most $D$ on $N$ variables
(literals as leaves, gates $\wedge,\vee$). $F(0)=2N$, $F(D)=2N+2F(D-1)^2$, and by
induction $F(D)\le(6N)^{2^D}/3$: true at $D=0$; and
$2N+2(6N)^{2^D}/9\le(6N)^{2^D}/3$ since $(6N)^{2^D}\ge36N^2\ge18N$ for $D\ge1$ (check C6
on small cases). With $D^*=\lceil N-\log\log(6N)\rceil-1$ we get
$(6N)^{2^{D^*}}<2^{2^N}$, so $F(D^*)<2^{2^N}-2$ and some non-constant $f$ on $N$ bits
has $D(f)>D^*\ge N-\log\log(6N)-1$. For $N\ge16$ this exceeds $2\log N+2$: put
$\varphi(N)=N-\log\log(6N)-2\log N-3$ for real $N\ge16$; $\varphi(16)>16-2.72-11>2$, and
$\varphi'(N)=1-\frac1{N\ln2\,\ln(6N)}-\frac2{N\ln2}\ge1-0.02-0.19>0$ (check C7 on
$16\le N\le10^4$). By Lemma 2.1 of K-12, $\mathrm{CC}(\mathrm{KW}_f)\ge D(f)$. Finally
$|X|\ge2$, so item 3 of Lemma 2.2 is the statement compared: if $|X|=1$, $f$ is an
$\wedge$ of $N$ literals and $D(f)=\lceil\log N\rceil$, below the bound just proved.
$\square$

The same example defeats a union bound over pairs: with $|X\times Y|$ in place of $|X|$
the right side is below $\log N+\log(2N\ln2)+1<2\log N+2$, still below $D(f)$ by the
proof above. So the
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
  (Definition 1.3; "two announcements") Lemma 2.3 (with its last sentence when
  $|X|=1$ or $|Y|=1$, where that side's term is $0$, below $\log\frac1{p_A}+k\log m+0.472$,
resp. the same with $p_B$) gives the ceiling
  $D(f)-(c_0+\log\frac1{p_A}+\log\frac1{p_B})<2k\log m+0.95$: at most $2\log m+1/k$ per
  level. For coins whose goodness is a joint predicate, Proposition 2.4 and its proof
  show at $k=1$ ($h=f$ on $N$ bits, so $m=N$): $D(f)-(c_0+\log\frac1p)>N-\log\log(6N)-1-\log N$,
  which exceeds $a\log N+b$ for any fixed $a,b$ once $N$ is large. So no ceiling of the
  form $a\,k\log m+b$ holds at $k=1$. For $k\ge2$ nothing is proved here.
- It says nothing about how small $D^1(\mathrm{KW}_f)$ itself is. The seed's reading
  ("a kernel that refutes $H(t)$ of N7 for $t=\omega(\log m)$ must lose, per level, more
  than $O(\log m)$; one-sided coins cannot do this") is confirmed in this form: the
  part of a saving that comes from passing to one-sided coins and naming a string is at
  most $\log m+0.472/k$ per level (at most $2\log m+1/k$ with two announcements). A
  refuter of $H(t)$ would need $D^1(\mathrm{KW}_{h^{\diamond k}})$ itself to be small; the
  corollary does not speak to that.

## 4. The reading: N27 as a case of Lemma 2.2

Setting of K-12: $n=2^b$, $b\ge2$, $T=T_2^n$, $k\ge1$, the monotone game of
$T^{\diamond k}$. (For $b=1$, $T_2^2=\wedge_2$, there is one witness tree and nothing to
name.)

- Coin strings: the systems of length $5k$ (K-12 §1.4), uniform: a finite set.
- $\Pi_\sigma$: steps 1 to 3 of rounds $0,\dots,k-1$ of K-12 §5.1, without phase 0, with
  the system $\sigma$ in place of $\sigma_s$. The rules of K-12 define the moves only when
  $\sigma$ is good for $W(x)$ (step 1 needs $r_j$ finite, step 3 needs $\chi$ to separate
  Alice's pair). At every node where they define no owner or no move, Alice owns the node
  and sends 0. The tree so defined is then cut at depth $c_0=kb+5k$, with the leaves made by the cut
  labelled arbitrarily (first remark after Definition 1.1). Runs on which $\sigma$ is good
  for $W(x)$ are those of K-12 and end above the cut, by (b) below.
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
difference is between $-1$ and $+1$ (C3b tests both sides, in floats). The reason: K-12 covers with
$t=2^{k+1}b$ strings by the bound $2^{-t}$ for the miss probability of $t$ strings with
$p=\frac12$; Lemma 2.1 uses $e^{-pt}$, which wastes a factor $2\ln2\approx1.39$ in $t$.
The sharper $t'$ after Lemma 2.1 recovers K-12's $t$.

**Verdict on the reading.** N27 is Lemma 2.2 (witness form) applied to a one-sided coin
protocol whose coin is a whole system, announced once. Confirmed, with the numbers
above.

## 5. What is in print: the three passages of the K-11 sheet

The K-11 sheet (audited, pass on its third audit after the ruling
`ledger/2026-12-13-K-11-chair-1.md`) sets three passages beside Lemma 29.1 without ranking
them (§4.3, §4.4, §4.5). This section follows the rule of the chair's ruling
`ledger/2026-12-13-K-14-chair-1.md`, item 2. For each passage it gives the printed words
on which a reading depends, the answer to "does it state Lemma 29.1", and a table of the
elements of Lemma 29.1 and of its proof that the passage shares and does not share.
**Every entry of these tables, and every answer, is the builder's reading**, here and
wherever it is repeated (5.4, section 10, the hand-in). The section draws no statement of
the form "the passage gives Lemma 29.1" or the converse. The one numbered statement of
the section, Proposition 5.2, is named by what its proof uses. Proposition 5.1 of the
previous version is withdrawn: it rested on Lemma 1 of FKNN as printed (see 5.1); its
number is not reused.

**Read.** On page images, rendered at 110 dpi with ghostscript from the copies the sheet
names (`sources/pdf/`): Feder, Kushilevitz, Naor, Nisan 1995
(doi:10.1137/S0097539792235864), author copy, pp. 4, 5 and 6 in full; Chukhin,
Kulikov, Mihajlin, Smal, arXiv 2611.36230v1, printed pp. 8, 9, 10 and 13 in full (PDF
page = printed page + 1); Beimel, Ben Daniel, Kushilevitz, Weinreb, ICALP author copy,
p. 6 in full. Not read by me: CKMS printed pp. 11, 12 (for them, the K-11 sheet §4.4).

**The elements compared** (from Definition 1.1, Lemma 2.1 and the proof of Lemma 2.2):
(E1) a coin whose goodness is a predicate of one player's input, with density at least
$p$ for every input of that player; (E2) a covering family, holding a good member for
every input covered; (E3) whether the family is fixed in advance and covers every input
of one player, or is computed from the input and sent; (E4) how the family is found (in
Lemma 2.1, an averaging count over that player's inputs); (E5) who names the index, and
at what cost; (E6) the terms of the bound $c_0+\lceil\log(\ln|X|/p)\rceil$: $c_0$,
$\log\frac1p$, $\log\ln|X|$.

### 5.1 Feder, Kushilevitz, Naor, Nisan 1995, author copy, pp. 4 to 6

*Printed words.* P. 4: "Let $M=\{0,1,2,\dots,m-1\}$. Let $t\ge2$, be a parameter. The
input of $P_1$ is $S$, a subset of $M$ of size $t$ (the length of this input is
$n=t\cdot\log m$ bits). The input of $P_2$ is $x\in S$ (the length of this input is
$\log m<n$ bits). The parties wish to compute the rank of $x$ in the subset $S$ (a number
in the range $0,\dots,t-1$). If $x\notin S$ then any output (in the range
$0,\dots,t-1$) is allowed." P. 4, top: "The (deterministic) communication complexity of
the relation $f^{(\ell)}$, denoted $C(f^{(\ell)})$, is the minimum of $C(\mathcal F)$, over
all deterministic protocols $\mathcal F$ computing $f^{(\ell)}$." P. 5: "Let $p\simeq t^2\log m$ be a prime. Define
$H=\{h\colon M\to\{0,1,\dots,2t^2-1\}\mid h(x)=(ax\bmod p)\bmod2t^2,\ 1\le a\le p-1\}$.
We say that $h\in H$ is good for a set $S\subseteq M$ if $h$ is $1-1$ with respect to
the elements of $S$. Otherwise, we say that $h$ is bad for $S$." **Lemma 1**: "Let $H$ be as above and let $S$ be any subset of $M$
of size $t$. Then, at least $\frac12$ of the functions in $H$ are good for $S$." The
protocol from [16], its three bullets: "$P_1$ finds a function $h\in H$ which is good
with respect to $S$. It sends its name ($O(\log t+\log\log m)$ bits) to $P_2$."
"$P_2$ computes $h(x)$ and sends this value ($O(\log t)$ bits) to $P_1$." "Since $h$ is
good with respect to $S$, then if $x\in S$ the value $h(x)$ determines $x$. (If
$x\notin S$ then either $h(x)=h(s)$ for some $s\in S$ or not. For the correctness of the
protocol it does not matter which is the case.) Now $P_1$ computes the value $f(S,x)$
and sends it to $P_2$ ($O(\log t)$ bits)." Then: "We now show how to generalize the
protocol in order to efficiently compute the values $f(S_1,x_1),f(S_2,x_2),\dots,
f(S_\ell,x_\ell)$ simultaneously." **Claim 1**: "Let $H$ be as
above and let $S_1,\dots,S_\ell$ be any $\ell$ subsets of $M$ of size $t$. Then, there
exists a set $L$ of $\log\ell+1$ hash-functions $h_1,h_2,\dots,h_{\log\ell+1}\in H$
such that: For every $j$ ($1\le j\le\log\ell+1$), $h_j$ is good with respect to at least
$\frac12$ of the $S_i$'s for which $h_1,\dots,h_{j-1}$ are all bad." "In particular, it
follows that for every $S_i$ ($1\le i\le\ell$) there exists at least one hash-function
in $L$, denoted $h_{j(i)}$, such that $h_{j(i)}$ is good for $S_i$." Its proof: "We show
how to construct $L$ iteratively. In the $j^{th}$ iteration we consider a matrix with all
the subsets $S_i$ for which $h_1,\dots,h_{j-1}$ are bad as rows, and the hash functions
in $H$ as columns. The $(S,h)$ entry in this matrix is 1 if $h$ is good with respect to
$S$, and 0 otherwise. By Lemma 1, at least half of the entries in every row are 1's.
Therefore, there exists a column in which at least half of the entries are 1's. We take
the corresponding hash-function to be $h_j$." P. 6, the first two bullets of the
protocol on $\ell$ instances: "$P_1$ finds a set $L$ of $\log\ell+1$ hash functions as
above, and sends the names of functions in $L$ to $P_2$. In addition, for every
$1\le i\le\ell$, it sends the index $j(i)$." "$P_2$ computes $h_{j(i)}(x_i)$, for every
$i$, and sends it to $P_1$." **Claim 2**: "The above protocol can be implemented so that
the number of bits exchanged is $O(\ell\cdot\log t+\log\ell\cdot(\log t+\log\log m))$."
From its proof: "To specify the names of functions in $L$, $P_1$ uses
$O(\log\ell\cdot(\log t+\log\log m))$ bits. In addition, for specifying *all* the
indices $j(i)$, $P_1$ needs only $O(\ell)$ bits (which is better than the obvious
$O(\ell\log\ell)$ bits)." "Therefore, by using, say Huffman coding, we get that
$O(\ell)$ bits are enough. In the second step $P_2$ sends the results of applying
$h_{j(i)}$ on $x_i$, for every $i$, which requires $O(\ell\cdot\log t)$ bits."
**Theorem 1**: "There exists a (partial) function $f$ with communication complexity
$C(f)=\Theta(\log n)$, and amortized communication complexity
$\overline C(f)=\limsup_{\ell\to\infty}\frac1\ell C(f^{(\ell)})=O(1)$."

*A check of Lemma 1, as printed.* Lemma 1 states that for every $t$-subset $S$ of
$M=\{0,\dots,m-1\}$ at least half of $H$ is one-to-one on $S$; a check by the auditor of
the second audit (`ledger/2026-12-13-K-14-auditor-2.md`, N2) and by me finds that when
the prime $p$ of p. 5 is at most $m-1$ (as for $t=2$ and $m\ge32$ with $p\simeq t^2\log
m$), the set $S=\{0,p\}$ has $h(0)=h(p)=0$ for every $h\in H$; this check is not audited
further. This note uses Lemma 1 for nothing.

- *Does it state Lemma 29.1?* No: pp. 4 to 6 have no general relation, no density
  parameter and no bound in $|X|$.

*Elements, shared and not shared* (builder's reading).

| Element | Lemma 29.1 and its proof | FKNN pp. 5, 6 | Shared? |
| --- | --- | --- | --- |
| E1 coin, goodness, density | $\rho$; $G(x,\rho)$ a predicate of Alice's $x$; density $\ge p$ for every $x$ | $h\in H$; "good for $S$", a predicate of $P_1$'s $S$; density $\frac12$ stated in Lemma 1 (see the check above) | the form, yes; the density is the printed Lemma 1 |
| E2 covering family | $\rho_1,\dots,\rho_t$, a good one for every $x\in X$ | p. 5: none, one good $h$ is named; p. 6: $L$, $\log\ell+1$ functions, a good one for each of the $\ell$ given sets | p. 6 only |
| E3 fixed in advance, or computed and sent | fixed before the inputs; covers every input of Alice | p. 6: computed by $P_1$ from its $\ell$ sets; the names of its members are sent; covers the $\ell$ given sets only | no |
| E4 how found | averaging count, greedy (Lemma 2.1) | averaging over the matrix of the remaining sets against $H$, half of each row (proof of Claim 1) | yes, at density $\frac12$ |
| E5 who names the index | Alice, the player whose input decides goodness, $\lceil\log t\rceil$ bits | p. 5: $P_1$ names $h$ itself, $O(\log t+\log\log m)$ bits; p. 6: $P_1$ names the indices $j(i)$, $O(\ell)$ bits in all | the naming player, yes; an index into a fixed family, no |
| E6 terms | $c_0$; $\log\frac1p$; $\log\ln|X|$ | $c_0$: p. 5, $P_2$'s value $h(x)$ and $P_1$'s value $f(S,x)$, $O(\log t)$ bits each (bullets 2 and 3); p. 6, $P_2$'s values $h_{j(i)}(x_i)$, $O(\ell\cdot\log t)$ bits (bullet 2 and the proof of Claim 2); $\log\frac1p$: no separate term in the bound of Claim 2; $\log\ln|X|$: no counterpart (p. 5 pays the name of $h$, $O(\log t+\log\log m)$ bits; p. 6 pays the names of $L$, $O(\log\ell\cdot(\log t+\log\log m))$ bits) | $c_0$ only |

### 5.2 Chukhin, Kulikov, Mihajlin, Smal, arXiv 2611.36230v1: Lemma 3.7 (p. 9) and the proof of Theorem 1.2 (pp. 12, 13)

*Printed words.* P. 8, §3.1: "A De Morgan formula is a binary tree whose inner nodes are
AND and OR gates and whose leaves are literals $x_j$ and $\neg x_j$ or constants. Its
depth is the maximum number of gates on a path from the root to a leaf. A formula
computes a partial function $f\colon\{0,1\}^n\to\{0,1,\ast\}$ if it is correct on the
promise $f^{-1}(0)\cup f^{-1}(1)$, and we write $\mathrm D(f)$ and $\mathrm L(f)$ for
the minimum depth and the minimum number of leaves of such a formula." P. 9, **Lemma
3.7** (credited to [Val84]): "Let $Z$ be a finite set, let $f\colon Z\to\{0,1\}$, let
$\mathcal F$ be a set of functions $Z\to\{0,1\}$, and let $0<\varepsilon\le1/2$. If a
distribution $\Lambda$ over formulas of depth at most $d$ with AND and OR gates and
leaves from $\mathcal F$ satisfies $\Pr_{H\sim\Lambda}[H(z)=f(z)]\ge1/2+\varepsilon$ for
every $z\in Z$, then some formula $H^\ast$ of depth
$d+O(\log(1/\varepsilon)+\log\log|Z|)$ with leaves from $\mathcal F$ satisfies
$H^\ast(z)=f(z)$ for every $z\in Z$." P. 13: "Hence there is a distribution $\Lambda$ such
that for a random rectangle $A'\times B'$ from $\Lambda$, $\Pr[x\in A']\ge\delta$ for
every $x\in A$, $\Pr[y\in B']\ge\delta$ for every $y\in B$." The display before it ends
with "$\ge\frac{1+k^{-2}}2-\frac{k^{-2}}4=\delta$", so $\delta=\frac12+\frac{k^{-2}}4$.
"We now amplify the probability by a majority argument. Regard every solvable rectangle $A'\times B'$ as the function on $A\sqcup B$ that equals
$\mathbf 1[x\notin A']$ at each $x\in A$ and $\mathbf 1[y\in B']$ at each $y\in B$, and
let $\mathcal F$ be the set of these functions." "Since $|A\sqcup B|\le2^{n+1}$, Lemma 3.7
with $Z=A\sqcup B$ and $\varepsilon=k^{-2}/4$ gives a formula $\Psi$ of depth
$O(\log k+\log n)$ with leaves from $\mathcal F$ that is zero at every $x\in A$ and one at
every $y\in B$. On inputs $x\in A$ and $y\in B$, the players walk down $\Psi$ from the
root while the current subformula is zero at $x$ and one at $y$ [...]: at an AND gate,
both children are one at $y$, and Alice names a child that is zero at $x$; at an OR gate,
both children are zero at $x$, and Bob names a child that is one at $y$. At the leaf
$A'\times B'$ they reach, $x\in A'$ and $y\in B'$, so they finish by running a protocol
of depth at most $\max\{\mathrm{CC}(\mathrm{choose}^k_{\mathcal R}),\lceil\log_2|O|\rceil\}$
that solves $\mathcal R$ on $A'\times B'$." P. 12 (not read by me): Lemma 3.6 is applied
to the rectangles, as recorded in the K-11 sheet §4.4.

Whether $H^\ast$ in Lemma 3.7 may have constant leaves (which p. 8 admits for De Morgan
formulas) is not decided here; the words "with leaves from $\mathcal F$", and the walk on
p. 13 that ends at a leaf $A'\times B'$ from $\mathcal F$, read as excluding them. This
note draws no statement from Lemma 3.7.

- *Does it state Lemma 29.1?* No.

*Elements, shared and not shared* (builder's reading).

| Element | Lemma 29.1 and its proof | CKMS, Lemma 3.7 and the proof of Theorem 1.2 | Shared? |
| --- | --- | --- | --- |
| E1 coin, goodness, density | $G(x,\rho)$ a predicate of Alice's $x$, density $\ge p$ | a solvable rectangle; "$x\in A'$" a predicate of $x$, "$y\in B'$" of $y$, each with probability $\ge\delta>\frac12$; the rectangle is usable only if both hold | one-sided predicates, yes; usability by one player's input, no |
| E2 covering family | $\rho_1,\dots,\rho_t$ | none: one formula $\Psi$ with leaves from $\mathcal F$ | no |
| E3 fixed in advance, or computed and sent | fixed; covers every input of one player | $\Psi$ fixed, correct on $Z=A\sqcup B$, the inputs of both players | fixed, yes; one player's inputs, no |
| E4 how found | averaging count over one player's inputs | majority amplification, Lemma 3.7 (as printed; proof not read) | no |
| E5 who names the index | the vouching player | no index: Alice names children at AND gates, Bob at OR gates | no |
| E6 terms | $c_0$; $\log\frac1p$; $\log\ln|X|$ | $c_0$: $\max\{\mathrm{CC}(\mathrm{choose}^k_{\mathcal R}),\lceil\log_2|O|\rceil\}$; $\log\frac1p$: the term $\log(1/\varepsilon)$; $\log\ln|X|$: the term $\log\log|Z|$, $Z=A\sqcup B$; constants not stated | the shape of the terms, yes; the constants, no |

### 5.3 Chukhin and others, proof of Theorem 1.5 (pp. 9, 10); Beimel, Ben Daniel, Kushilevitz, Weinreb, ICALP author copy, Theorem 4 (p. 6)

**The proof of Theorem 1.5.** *Printed words.* P. 9, **Theorem 1.5**: "For every partial
$f\colon\{0,1\}^n\to\{0,1,\ast\}$ with $|f^{-1}(0)|,|f^{-1}(1)|\ge2$,
$\mathrm D(f)\le\mathrm D(\mathrm{agree}^2_f)+\lceil\log_2n\rceil+1$,
$\mathrm L(f)\le2n\cdot\mathrm L(\mathrm{agree}^2_f)$." $\mathrm D$, $\mathrm L$ are those
of p. 8 (quoted in 5.2), where constant leaves are allowed. From the proof (pp. 9, 10):
"Let $H$ be any formula for $\mathrm{agree}^2_f$ with depth $d$ and $\ell$ leaves." "Write
the input to $H$ as two binary strings $(u,v)$, where $u,v\in\{0,1\}^n$." "Let $n_u$ and
$n_v$ be the numbers of distinct variables of $u$ and of $v$, respectively, that appear in
the leaves, so $n_u+n_v\le\ell$." "So, from now on, we assume that $n_u,n_v\ge1$."
"Consider the Boolean matrix on $F_0\times F_1$, where $F_0=f^{-1}(0)$ and $F_1=f^{-1}(1)$,
with entries $H(u,v)$. Since $H$ reads at most $n_u$ variables from $u$ and at most $n_v$
variables from $v$, and since $|F_0|,|F_1|<2^n$, keeping one representative for each
distinct row and column gives an $r\times s$ matrix $M$ with $r\le\min\{2^{n_u},2^n-1\}$ and $s\le\min\{2^{n_v},2^n-1\}$. We
claim that for some $t\le\min\{n,\ell\}$, $\exists v^{(1)},\dots,v^{(t)}\in F_1\colon\forall
x\in F_0\ \exists j,\ H(x,v^{(j)})=0$, or $\exists u^{(1)},\dots,u^{(t)}\in F_0\colon\forall
x\in F_1\ \exists j,\ H(u^{(j)},x)=1$." The proof of the claim: "To prove this, we keep a
set $R$ of uncovered rows and a set $C$ of uncovered columns of $M$, initially all $r$ rows
and all $s$ columns. If at least half of the entries of $M$ in $R\times C$ are zeros, then some column in $C$ has zeros in at least half
of the rows in $R$, and we pick it and remove these rows from $R$. Otherwise,
symmetrically, some row in $R$ has ones in more than half of the columns in $C$, and we pick
it and remove these columns from $C$. Each picked column halves $R$ and each picked row
halves $C$, so before $R$ or $C$ becomes empty, we pick at most $\lceil\log_2(r+1)\rceil$
columns and at most $\lceil\log_2(s+1)\rceil$ rows. If $R$ becomes empty, the picked
columns give the first alternative, and if $C$ becomes empty, the picked rows give the
second." (Here $R$ and $C$ are the paper's sets of uncovered rows and columns, not the
coin strings $\mathcal R$ of Definition 1.1.) "In the first case, set
$G(x)=\bigwedge_{j=1}^t\bigl(H(x,v^{(j)})\vee\mathrm{EQ}_{v^{(j)}}(x)\bigr)$." "Each term has
depth at most $\max\{d,\lceil\log_2n\rceil\}+1$ and at most $\ell+n$ leaves, and a balanced
tree over the $t$ terms adds depth $\lceil\log_2t\rceil\le\min\{d,\lceil\log_2n\rceil\}$,
since $t\le\min\{n,\ell\}$ and $\ell\le2^d$." The depth and leaf counts are the paper's,
under its convention (constants allowed: $G$ substitutes the fixed strings $v^{(j)}$ into
$H$). This note counts nothing under that convention and uses none of these counts.

**Proposition 5.2 (Lemma 3.6 of Chukhin and others, as printed, with Lemma 2.1′).** Let
$F_0$, $F_1$ be finite non-empty sets and $H\colon F_0\times F_1\to\{0,1\}$. Let $r$ be the
number of distinct rows $H(x,\cdot)$, $x\in F_0$, and $s$ the number of distinct columns
$H(\cdot,v)$, $v\in F_1$. Then either there are $v^{(1)},\dots,v^{(t)}\in F_1$ with
$t=\lfloor\log r\rfloor+1$ such that every $x\in F_0$ has some $j$ with
$H(x,v^{(j)})=0$; or there are $u^{(1)},\dots,u^{(t)}\in F_0$ with
$t=\lfloor\log s\rfloor+1$ such that every $v\in F_1$ has some $j$ with
$H(u^{(j)},v)=1$. If moreover $n$, $\ell$, $n_u$, $n_v$ are integers with $n_u,n_v\ge1$,
$n_u+n_v\le\ell$, $r\le\min\{2^{n_u},2^n-1\}$ and $s\le\min\{2^{n_v},2^n-1\}$, then
$t\le\min\{n,\ell\}$ in either case. (Logarithms to base 2, as in the conventions.)

*Proof.* Lemma 3.6 of Chukhin and others (p. 9; **as printed; proof not read**; it is
credited there to von Neumann) reads: "Let $\mathcal H$ and $Z$ be finite nonempty sets,
let $C\subseteq\mathcal H\times Z$, and let $\delta\in\mathbb R$. If for every distribution
$\pi$ on $Z$ some $H\in\mathcal H$ satisfies $\Pr_{z\sim\pi}[(H,z)\in C]\ge\delta$, then
some distribution $\Lambda$ on $\mathcal H$ satisfies $\Pr_{H\sim\Lambda}[(H,z)\in
C]\ge\delta$ for every $z\in Z$." Apply it with $\mathcal H=F_1$, $Z=F_0$,
$C=\{(v,x):H(x,v)=0\}$, $\delta=\frac12$. If its hypothesis holds, some distribution
$\Lambda$ on $F_1$ has $\Lambda(\{v:H(x,v)=0\})\ge\frac12$ for every $x\in F_0$. Lemma
2.1′ (section 2) with $U$ the set of distinct rows (the set $\{v:H(x,v)=0\}$ depends on
the row of $x$ only), $\mu=\Lambda$, $p=\frac12$, gives the first alternative with
$t=\lfloor\log r\rfloor+1$. If the hypothesis fails, some distribution $\pi$ on $F_0$ has
$\pi(\{x:H(x,v)=0\})<\frac12$, that is $\pi(\{u:H(u,v)=1\})>\frac12$, for every $v\in F_1$;
Lemma 2.1′ with $U$ the set of distinct columns, $\mu=\pi$, $p=\frac12$, gives the second
alternative with $t=\lfloor\log s\rfloor+1$. Last sentence: $r<2^n$ gives
$\lfloor\log r\rfloor\le n-1$, and $r\le2^{n_u}$ gives $\lfloor\log r\rfloor\le n_u$; so
$t\le\min\{n,n_u+1\}\le\min\{n,\ell\}$, as $n_v\ge1$. The same for $s$. $\square$

Under the hypotheses of its last sentence, which are those of the printed proof,
Proposition 5.2 has the conclusion of the printed claim, by Lemma 3.6 and a covering
count in place of the two-sided halving ($\lfloor\log r\rfloor+1=\lceil\log(r+1)\rceil$
for $r\ge1$; check C8).

- *Does it state Lemma 29.1?* No.

*Elements, shared and not shared* (builder's reading).

| Element | Lemma 29.1 and its proof | CKMS, proof of Theorem 1.5 | Shared? |
| --- | --- | --- | --- |
| E1 coin, goodness, density | $G(x,\rho)$ a predicate of Alice's $x$, density $\ge p$ | in print: no distribution. In the first case "$H(x,v)=0$" is a predicate of $x\in F_0$ for each column $v$; a density $\frac12$ for one side exists by Proposition 5.2's use of Lemma 3.6 (as printed; proof not read) | the predicate of one side's input, yes; the density, not in print |
| E2 covering family | $\rho_1,\dots,\rho_t$ | $v^{(1)},\dots,v^{(t)}\in F_1$ (or $u^{(j)}\in F_0$), $t\le\min\{n,\ell\}$ | yes |
| E3 fixed in advance, or computed and sent | fixed; covers every input of one player | fixed once $H$ is fixed, before the input $x$; covers every $x\in F_0$ (or every $x\in F_1$); which side, decided by the halving | yes |
| E4 how found | Lemma 2.1, used in the proof of Lemma 2.2, item 2: a greedy step that picks a coin good for at least a $p$-fraction of the uncovered inputs; at $p=\frac12$ each pick halves the uncovered set. Count of Lemma 2.1: $\lceil\ln|U|/p\rceil$ for $|U|\ge2$, at $p=\frac12$ and $|U|=r\ge2$: $\lceil2\ln r\rceil$ (for $r=1$: one). The same greedy stops within $t'=\lfloor\log r\rfloor+1$ picks at $p=\frac12$ (Lemma 2.1′) | a two-sided halving with no distribution: "Each picked column halves $R$ and each picked row halves $C$"; count "at most $\lceil\log_2(r+1)\rceil$ columns" | the step that halves the uncovered set, yes; the counts: $\lceil\log_2(r+1)\rceil=\lfloor\log r\rfloor+1$ for $r\ge1$ (check C8), the count of Lemma 2.1′, not that of Lemma 2.1; the per-input density of Lemma 2.1, no (the printed step uses the density of the whole submatrix $R\times C$) |
| E5 who names the index | the vouching player, $\lceil\log t\rceil$ bits | in print nobody: a balanced $\wedge$ over $t$ terms, adding depth $\lceil\log_2t\rceil$ | not in print |
| E6 terms | $c_0$; $\log\frac1p$; $\log\ln|X|$ | $c_0$: the depth $\max\{d,\lceil\log_2n\rceil\}+1$ of one term; $\log\frac1p+\log\ln|X|$: the added depth $\lceil\log_2t\rceil$ with $t\le\lceil\log_2(r+1)\rceil$, $r$ the number of distinct rows | yes, in the paper's convention |

**BBKW, Theorem 4.** *Printed words* (p. 6). **Theorem 4**: "For every two functions
$f_1,f_2\colon\{0,1\}^n\times\{0,1\}^n\to\{0,1\}$,
$\mathcal D(\mathrm{agree}_{f_1,f_2})\ge\max\{\min\{\mathcal N^1(f_1),\mathcal N^0(f_2)\},
\min\{\mathcal N^0(f_1),\mathcal N^1(f_2)\}\}-\log(2n)$." **Proposition 2** (no proof in
this copy): "Either there is a sequence of $2n$ pairs
$(x^1,y^1),\dots,(x^{2n},y^{2n})\in f_2^{-1}(1)$ s.t., for every $(x,y)\in f_1^{-1}(0)$, it
holds that $\mathcal P(x,x^i,y,y^i)=0$ for at least one $i$, or there is a sequence of $2n$
pairs $(x^1,y^1),\dots,(x^{2n},y^{2n})\in f_1^{-1}(0)$ s.t., for every $(x,y)\in
f_2^{-1}(1)$, it holds that $\mathcal P(x^i,x,y^i,y)=1$ for at least one $i$." From the
proof of Theorem 4: "Let $\mathcal P$ be a (deterministic) protocol for
$\mathrm{agree}_{f_1,f_2}$ whose complexity is $\mathcal D(\mathrm{agree}_{f_1,f_2})$. We
construct a non-deterministic protocol with communication complexity
$\mathcal D(\mathrm{agree}_{f_1,f_2})+\log(2n)$ either for proving $f_1(x,y)=0$ or for
proving $f_2(x,y)=1$." "Alice can guess an index $i$ such that $\mathcal P(x,x^i,y,y^i)=0$,
send it to Bob, and Alice and Bob execute $\mathcal P(x,x^i,y,y^i)$, and output 0 iff
$\mathcal P$ outputs 0." The K-11 sheet, §4.5, on the journal author copy (text layer;
not read by me): "Proposition 4.5 with proof (a halving on the matrix of $P$ with rows in
$S_1\subseteq f_1^{-1}(0)$ and columns in $S_2\subseteq f_2^{-1}(1)$, pairs of inputs as
labels); Proposition 4.6 with proof ("apply Proposition 4.5 recursively ... the process
terminates after at most $4n$ steps (since $|S_1|,|S_2|\le2^{2n}$)", giving at most $2n$
pairs)."

- *Does it state Lemma 29.1?* No.

*Elements, shared and not shared* (builder's reading).

| Element | Lemma 29.1 and its proof | BBKW, Theorem 4 and Proposition 2 | Shared? |
| --- | --- | --- | --- |
| E1 coin, goodness, density | $G(x,\rho)$ a predicate of Alice's $x$, density $\ge p$ | whether index $i$ is good for $(x,y)$ depends on both inputs; no distribution | no |
| E2 covering family | $\rho_1,\dots,\rho_t$ | $2n$ pairs $(x^i,y^i)$ | yes |
| E3 fixed in advance, or computed and sent | fixed; covers every input of one player | fixed once $\mathcal P$ is fixed; covers every pair of $f_1^{-1}(0)$, inputs of both players | fixed, yes; one player's inputs, no |
| E4 how found | averaging count | not in this copy (Proposition 2 without proof); the journal copy's Propositions 4.5, 4.6, "a halving" applied "recursively", as the K-11 sheet §4.5 records them (text layer; not read by me) | not decided |
| E5 who names the index | the vouching player, a computed index | Alice guesses $i$ and sends it: a nondeterministic protocol | no |
| E6 terms | $c_0$; $\log\frac1p$; $\log\ln|X|$ | $\log(2n)$ for the index, $2n=\log_2$ of the bound $2^{2n}$ on the number of pairs; no $\log\frac1p$; the theorem is a lower bound | the index term, in shape |

### 5.4 What of N29 is in print, and what is not found

All entries below are the builder's reading (5.1 to 5.3).

- **The passages set beside N29**, with the elements each shares: the proof of Theorem
  1.5 of Chukhin, Kulikov, Mihajlin, Smal (arXiv 2611.36230v1, pp. 9, 10) shares E2, E3,
  the halving step of E4 (its count is that of Lemma 2.1′) and, in the paper's convention,
  E6; not in print: a density (E1) and a
  named index (E5) (5.3). FKNN pp. 5, 6 (doi:10.1137/S0097539792235864) share the form
  of E1, the averaging count of E4 and the naming player of E5; not E3: their family is
  computed from the input and sent, and $\log\ln|X|$ has no counterpart (5.1). Lemma 3.7
  and the proof of Theorem 1.2 of Chukhin and others share one-sided predicates (E1, in
  part) and the shape of the terms of E6 (5.2). BBKW Theorem 4 shares a fixed covering
  family (E2, E3 in part) and an index term in shape (5.3).
- **Recorded by the K-11 sheet, not read** (§4.1, by search extract only, as the first
  audit of K-11 reports it): Davis, Hatami, Pires, Tao, Usmani, ECCC TR21-123, "a
  zero-error form of Newman's lemma with an additive $\log\log|X\times Y|$". Not read by
  me; listed beside N29 as recorded, with no comparison.
- **The covering step itself.** A printed bound for greedy set cover, to set beside
  Lemmas 2.1 and 2.1′, is **to be sourced**: the first audit recalls Lovász 1975
  (Discrete Math. 13, 383 to 390, doi:10.1016/0012-365X(75)90058-8) and Stein 1974, from
  memory. Not read; not used here.
- **Not found**, in the K-11 sheet's words (§4.3): no source found after a search under
  the search record of the K-11 sheet, §4.1 (Q1 to Q9, R1 to R7, L1, A1 to A12), and the
  reading of FKNN §3 and p. 14 and of the statements of its §§4 to 7, of Newman, Ragde,
  Wigderson pp. 91 to 96, and of Chukhin and others in full; searched also under the
  names "advice", "private coins of one player", "one-sided randomness",
  "derandomization by a union bound over one player's inputs" (in Q6, Q7 and in the
  reading, as §4.3 records); for the three items that §4.3 names: the definition of a
  protocol with one-sided coins as in N29; the bound $D(R)\le D^1(R)+\log\ln|X|+2$ (the
  seed's $D^1$, that is $D^1_A$ of Definition 1.1) with
  its constants; the ceiling of Corollary 29.2 for $h^{\diamond k}$. This is a search
  record, open at the end (the K-11 ruling, item 5). The witness form, the per-level
  sentence and the reading of N27 were not searched as separate items; for N27 the
  sheet's §4.2 record applies. I ran no search of my own.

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

(Check C4b computes the negative-binomial tail at $s_k$ in double-precision floats, for
$k\le60$ and $C\in\{2,3,4,8,16,64\}$ only: $C^{k-1}\cdot$tail is at most $0.057$, below
the Markov bound.)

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
$C\ge2$, $e_k\le2C^{k-1}$, so for $M\ge2$ the last term is at most
$(k-1)\log C+\log\log M+3$ (for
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
variables this can be all $m$ children, and up to $m^{k-1}$ paths. Example: $h$ the
parity of $m$ bits. At a node where $P$ holds $x'$ with $h(x')=0$, every
$y'=x'\oplus e_i$ ($e_i$ the $i$-th unit vector) is an input of the other player, and $i$
is the only answer on $(x',y')$; so every child can be the next node. The union bound of Lemma 6.3 then needs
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
that is 1 outside $S'$; the answer $i\in S$ has that input 0, so $i\in S'$). In the
monotone game only (A1) is needed, since Alice holds 1 at every node met, and Theorem 6.5
is the sharper statement there. For $D(h^{\diamond k})$, the general game, Theorem 7.1
needs (B1) as well, and $\mathrm H(c_0,p)$ does not give it. (3) Whether $\mathrm H^\pm$ holds with small $C$ and $c_0$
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
- **One level, by perfect hashing**, for $2\le t<n$ (so $\binom nt\ge2$). Lemma 2.1 with
  $U$ the $t$-sets gives a family of
  $\lceil\ln\binom nt\,t^t/t!\rceil$ colourings, one injective on every $t$-set: a
  $t$-perfect family of balanced colourings, obtained by counting. (For $t=n$,
  $T_n^n=\wedge_n$, $|X|=1$, $r=1$, $p_{n,n}=1$, and item 1 of Lemma 2.2 gives
  $D_m(T_n^n)\le\lceil\log n\rceil$; the $k$-level bound below holds as written, with
  $M=1$.) Then, for $t<n$,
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
  which is at least $t\log e-\log(et)$, linear in $t$: for $i\ge1$,
  $\ln i\le\int_i^{i+1}\ln x\,dx$, so $\ln t!\le\int_1^t\ln x\,dx+\ln t=t\ln t-t+1+\ln t$,
  and $\log\frac{t^t}{t!}\ge t\log e-\log e-\log t$ (check C9). Another coin space would
  be needed.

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
choices", marked "to check" in the seed).** The seed does not give the law of the family,
so the claim needs one to be a statement. Three facts:

- *A range is needed.* $D(h)\le m+\lceil\log m\rceil$ for every $h$ on $m$ bits (a DNF),
  so the bound can hold only for $s\le m+O(\log m)$.
- *Some laws fail, also with distinct members.* Fix $d\ge1$. Draw $2^{s-1}$ non-constant
  functions $c$ of $x_2,\dots,x_m$ of depth at most $d-1$, no two equal or complementary
  (when there are that many), by any law, and
  let the family be all $x_1\wedge c$ and $x_1\wedge\neg c$ (depth at most $d$, as $\neg c$
  has a formula of the same depth by De Morgan; $2^s$ distinct members). Then
  $h=x_1\wedge\bigvee_c(c\vee\neg c)=x_1$ and $D(h)=0$ for every choice. (With literals
  as members, repeated, $D(h)\le\lceil\log2m\rceil$ for every $s$; that example needs
  repeats.)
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

*Verdict on claim 4.* Confirmed, each part in its setting: one level in N29's setting,
the general game with the general-game cost $c_0$ (Proposition 9.2); "paid once" under
iteration in N30's setting, the monotone game with the monotone cost $c_0^m$, for monotone
$h$ and $g_\pi$ (Proposition 9.3). Open: "paid once" with the general-game cost $c_0$, and
kernels that are not monotone. *Sparse witnesses*: naming $\pi$ at every level costs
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
| N29 Lemma 29.1, right inequality ($|X|\ge3$, constant 2) | confirmed with the seed's $D^1$, which is $D^1_A$ (Alice vouching, the size of her side); false with the minimum $D^1=\min(D^1_A,D^1_B)$ of Definition 1.1 (example in §2); for the minimum, $\mathrm{CC}(R)\le D^1(R)+\log\ln\max(|X|,|Y|)+1$; sharpened: constant 1, $|X|\ge2$, exact form $c_0+\lceil\log(\ln|X|/p)\rceil^+$; $|X|=1$ treated separately | Lemma 2.2 |
| N29 "$|X|$ may be replaced by $|\mathcal W|$" | confirmed, with $|\mathcal W|\ge2$ or $|w(X)|$ | Lemma 2.2 (5) |
| N29 Corollary 29.2 | confirmed; constant $-2$ improves to $-0.472$; stated for $\mathrm{CC}$ and $D$; $X=f^{-1}(1)\subseteq\{0,1\}^{m^k}$; $h$ non-constant needed | Cor. 3.2, Lemma 3.1 |
| N29 "at most $\log m+2/k$ per level" | confirmed, with "however organised" limited to goodness by one input; product coins: $2\log m+1/k$; joint goodness: no ceiling of the form $a\,k\log m+b$ at $k=1$ (Prop. 2.4 and its proof), $k\ge2$ not treated | §3 |
| N29 reading (N27 is the case $h=T$) | confirmed; numbers checked against K-12 | §4, C3 |
| N29 reading ($H(t)$; "one-sided coins cannot do this") | confirmed, read as a bound on the saving $D-D^1$ (Cor. 3.2); clarified: it says nothing on how small $D^1$ itself is | §3 |
| N29 remark (shared coins) | not treated (figures from memory); Prop. 2.4 gives the qualitative point | §2 |
| N29 "in print: not searched" | three passages compared, element by element; **each entry the builder's reading**. None states Lemma 29.1. Proof of Thm 1.5 of Chukhin and others: shares the covering family, fixed and covering one side, and the halving step (its count is that of Lemma 2.1′); no density and no named index in print. FKNN pp. 5, 6: share one-sided goodness, the averaging count and the naming player; their family is computed from the input and sent; no counterpart of $\log\ln|X|$. Lemma 3.7 and proof of Thm 1.2 of Chukhin and others: one-sided predicates, but usability needs both inputs; the shape of the terms. BBKW Thm 4: a fixed family over pairs; the index guessed. Prop. 5.2 (Lemma 3.6 as printed, with Lemma 2.1′) gives the conclusion of the claim in the proof of Thm 1.5. For the definition, the constants and the ceiling: no source found after a search under the K-11 record (open at the end) | §5 |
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
| N34 claim 3 | made precise: the seed gives no law; a range $s\le m+O(\log m)$ is needed; some laws fail, also with distinct members; for random antichains of $m/2$-sets a version is derived: $s-\log\log(6m)-1<D(h_\Pi)\le s+\lceil\log(m/2)\rceil$ with probability at least $1-2^{-2^{s-1}}$ | §9, Prop. 9.1 |
| N34 claim 4 | confirmed, each part in its setting: one level in N29's setting, the general game with $c_0=\max\mathrm{CC}(\mathrm{KW}_{g_\pi})$ (Prop. 9.2); "paid once" in N30's setting, the monotone game with $c_0^m=\max\mathrm{CC}(\mathrm{KW}^m_{g_\pi})\ge c_0$, for monotone $h$ and $g_\pi$ (Prop. 9.3); **open (a gap)**: "paid once" with the general-game cost $c_0$, and kernels not monotone; "at most about $\log m$ per level saved": Cor. 3.2 | §9 |
| N34 claim 5 | open (a question) | §9 |

## 11. Not verified

- Section 7: Lemmas 6.3 and 6.4 are applied to certificate trees "word for word"; the
  changes (paths with at most $k$ type-1 terms; labelled trees) are stated, not
  rewritten in full.
- Section 5: every answer and every entry of its tables is the builder's reading. The
  one printed statement used as a premise is Lemma 3.6 of Chukhin and others, in
  Proposition 5.2, as printed; its proof and von Neumann's theorem, on which it rests,
  were not read. No statement is drawn from Lemma 3.7 of that paper or from Lemma 1 of
  FKNN; Proposition 5.1 of the previous version is withdrawn. The check of Lemma 1 of
  FKNN as printed (5.1) is a check by one auditor and by me, not audited further. Not read
  by me: CKMS printed pp. 11, 12 (taken from the K-11 sheet §4.4). BBKW: the ICALP copy
  p. 6 only; the journal propositions as recorded in the sheet.
- From memory, to be sourced, not used in any proof: the classical greedy set-cover
  bound beside Lemma 2.1 (Lovász 1975, Stein 1974, as the audit recalls them);
  separations of monotone from general depth (beside the gap of claim 4); splitters of
  Naor, Schulman, Srinivasan (section 8); the figures of the seed's remark on shared
  coins (section 2).
- Section 9, claim 4: "paid once" with the general-game cost $c_0$ is a gap, not shown
  (Proposition 9.3 has $c_0^m$).
- No search of my own; the search record is the K-11 sheet's.
- The checks of `checks/K-14_constants.py` are beside the proofs; C4b uses floating
  point.
