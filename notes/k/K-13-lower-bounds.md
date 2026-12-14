# K-13: kernel K1, the lower bounds of N25 (first half of K-13)

Builder run 333, 14 Dec 2026. Scope by the owner's decision at gate E2-K1: seed N25,
parts (a) and (b), with proofs; whether both hold together; the lower ends of N28,
items 1 and 2. Not treated: a constant per level above 1, a scheme below 6 per level,
item 6 of N28, N39.

Status of everything proved below: **derived** (argued here, not audited). The seeds
N24 to N28 of `e2/STATE.md` are claims under test. No step uses them.

**What this note builds on.**

| Statement | Where | Status |
| --- | --- | --- |
| $L(T_2^n)\ge n\log_2 n$ for De Morgan formulas, every $n\ge2$ | Newman, Ragde, Wigderson 1990, doi:10.1109/SCT.1990.113958, Corollary 3.1, p. 96 | sourced: K-11 §1.2 (audited); I read the statement again on the page image of p. 96 of the copy in `sources/pdf/` (this run). The model is K-11's reading of p. 94. Used only in Corollary 2.4 and what follows from it |
| exact values of $L$, $L_m$, $D$, $D_m$ for small cases | `notes/k/K-15-kernel-K1-computations.md`, tables 3.2 and 4.4 | computed, audited. Used beside the proofs (section 6), never as a step |
| Theorems 27 and 6.1 (upper bounds) | `notes/k/K-12-k-level-protocol.md` | proved (`ledger/2026-12-13-K-12-chair-1.md`). Used only in remarks |

Everything else is proved here: the simplification of restrictions, $D\ge\lceil\log L\rceil$,
subadditivity, the recursion of N25 (a), Khrapchenko's bound and its degree form, the
sets of N25 (b).

## 1. Definitions and conventions

Logarithms are to base 2. $n\ge2$ throughout. $b$ is used only when $n=2^b$, $b\ge1$.

**Formulas.** A *formula* on variables $x_1,\dots,x_N$ is a rooted tree. Each inner node
is a gate $\wedge$ or $\vee$ with exactly two children (fan-in 2). Each leaf is a
*literal* $x_j$ or $\neg x_j$. Negations stand only at the leaves. There are no constant
leaves (Lemma 1.1 shows that allowing them changes nothing for a non-constant function).
A formula is *monotone* if every leaf is a positive literal $x_j$.

**Size and depth.** $L(F)$ is the number of leaves of $F$. The depth of $F$ is the
largest number of gates on a path from the root to a leaf; a single leaf has depth 0. For
a non-constant $f$, $L(f)$ and $D(f)$ are the least size and the least depth of a
formula that computes $f$. For monotone non-constant $f$, $L_m(f)$ and $D_m(f)$ are the
same over monotone formulas. The opening paragraph of `e2/STATE.md` defines $D(f)$ over
circuits of fan-in 2 over $\{\wedge,\vee\}$ with negations at the inputs. Unfolding a
circuit into a tree keeps its depth, so the two definitions of $D$ agree. Every formula
is one fixed object: no uniformity.

Since a monotone formula is a formula, $L(f)\le L_m(f)$ and $D(f)\le D_m(f)$. Every lower
bound on $L$ or $D$ below is therefore also one on $L_m$ or $D_m$.

**The function.** $T=T_2^n$: $T(z_1,\dots,z_n)=1$ iff at least two $z_i$ are 1.
$T^{\diamond0}(x)=x$ on one variable. For $k\ge1$, the $n^k$ variables of $T^{\diamond k}$
are split into $n$ consecutive *blocks* $x^{(1)},\dots,x^{(n)}$ of $n^{k-1}$ variables,
and $T^{\diamond k}(x)=T\bigl(T^{\diamond(k-1)}(x^{(1)}),\dots,T^{\diamond(k-1)}(x^{(n)})\bigr)$.
This is the complete $n$-ary tree of height $k$ with $T$ at every inner node, as in N24.
$T^{\diamond k}$ is monotone and not constant: $T^{\diamond k}(0\cdots0)=0$ and
$T^{\diamond k}(1\cdots1)=1$, by induction on $k$.

$a(k)=D(T^{\diamond k})$, $a_m(k)=D_m(T^{\diamond k})$, for $k\ge0$; $a(0)=a_m(0)=0$.
$\delta(T)=\lim_k a(k)/k$ (it exists and equals $\inf_{k\ge1}a(k)/k$: Lemma 1.4).
$\varepsilon(n)=\delta(T_2^n)-\log n$.

**$n$ not a power of two.** Every definition above is for every $n\ge2$. Statements
with $b$ are for $n=2^b$ only. Section 2 and 3 state each result for general $n$ first.

**Lemma 1.1 (restriction).** Let $F$ be a formula, possibly with constant leaves, and
let $\rho$ fix some of the variables to constants. Then there is a formula $F'$ that is
either a single constant leaf or a formula without constants, such that: $F'$ computes
the restriction $F|_\rho$; the leaves of $F'$ are some of the leaves of $F$ on variables
not fixed by $\rho$, each with its literal; the depth of $F'$ is at most that of $F$; and
$F'$ is monotone if $F$ is.

*Proof.* Replace each leaf on a fixed variable by the constant that its literal takes.
Then simplify from the leaves up. At a gate with children already simplified to $G'$,
$H'$: if neither is a constant, keep the gate. If one is a constant $c$ and the other is
$G'$: $G'\wedge0=0$, $G'\wedge1=G'$, $G'\vee0=G'$, $G'\vee1=1$; replace the gate by the
right-hand side. If both are constants, replace the gate by its value. Each step keeps
the function, removes leaves only, never adds a gate on a path, and adds no negation.
$\square$

So if $f$ is not constant and $F$ computes $f$ with constants allowed, Lemma 1.1 with
$\rho$ empty gives a formula without constants, no larger and no deeper.

**Lemma 1.2 (depth and leaves).** A formula of depth $d$ has at most $2^d$ leaves. Hence
$D(f)\ge\lceil\log L(f)\rceil$ and $D_m(f)\ge\lceil\log L_m(f)\rceil$.

*Proof.* Induction on $d$: a leaf has $1=2^0$ leaves; a gate whose children have depth at
most $d-1$ has at most $2\cdot2^{d-1}$ leaves. A formula of depth $D(f)$ computes $f$,
so $L(f)\le2^{D(f)}$; take $\log$ and use that $D(f)$ is an integer. $\square$

**Lemma 1.3 (negation; subadditivity).** (i) For every formula $F$ there is a formula
$\bar F$ computing $\neg F$, with the same number of leaves and the same depth. (ii) For
$j,k\ge0$: $a(j+k)\le a(j)+a(k)$ and $a_m(j+k)\le a_m(j)+a_m(k)$.

*Proof.* (i) Exchange $\wedge$ and $\vee$ and replace each literal by its negation (De
Morgan's laws, by induction on $F$). (ii) $T^{\diamond(j+k)}=T^{\diamond j}\diamond
T^{\diamond k}$: the tree of height $j+k$ is the tree of height $j$ with a tree of height
$k$ hung below each of its $n^j$ leaves. Take a formula $F$ for $T^{\diamond j}$ of depth
$a(j)$ and a formula $G$ for $T^{\diamond k}$ of depth $a(k)$. Replace each leaf $x_v$ of
$F$ by a copy of $G$ on the $v$-th block of $n^k$ variables, and each leaf $\neg x_v$ by a
copy of $\bar G$ on that block. The result computes $T^{\diamond(j+k)}$ and has depth at
most $a(j)+a(k)$. In the monotone case there are no leaves $\neg x_v$. $\square$

**Lemma 1.4 (Fekete).** If $s(0)=0$, $s(k)\ge0$ and $s(j+k)\le s(j)+s(k)$ for all
$j,k\ge0$, then $\lim_k s(k)/k$ exists and equals $\inf_{k\ge1}s(k)/k$.

*Proof.* Let $\sigma=\inf_{k\ge1}s(k)/k\ge0$. Fix $m\ge1$. For $k=qm+r$ with
$0\le r<m$: $s(k)\le q\,s(m)+s(r)\le\frac km s(m)+\max_{r<m}s(r)$. So
$\limsup_k s(k)/k\le s(m)/m$ for every $m$, hence $\le\sigma$. And
$\liminf_k s(k)/k\ge\sigma$ by the definition of $\sigma$. $\square$

With Lemma 1.3 (ii), $\delta(T)$ exists and $\delta(T)=\inf_{k\ge1}a(k)/k$. So **every
lower bound $a(k)\ge ck$ that holds for all $k\ge1$ gives $\delta(T)\ge c$.**

## 2. N25 (a): the recursion by restriction

**Proposition 2.1.** Let $n\ge2$ and $k\ge1$. Let $F$ be a formula for $T^{\diamond k}$.
Then for every block $i\in\{1,\dots,n\}$, at least $L(T^{\diamond(k-1)})$ leaves of $F$
carry variables of block $i$. Hence
$$L(T^{\diamond k})\ \ge\ n\,L(T^{\diamond(k-1)}).$$
If $F$ is monotone, at least $L_m(T^{\diamond(k-1)})$ leaves of $F$ carry variables of
block $i$, and $L_m(T^{\diamond k})\ge n\,L_m(T^{\diamond(k-1)})$.

*Proof.* Fix $i$. Since $n\ge2$ there is a block $j\ne i$. Let $\rho$ fix every variable
of block $j$ to 1 and every variable of the other blocks $l\notin\{i,j\}$ to 0. Then
$T^{\diamond(k-1)}(x^{(j)})=1$ and $T^{\diamond(k-1)}(x^{(l)})=0$ (section 1). So the top
gate $T$ sees the value $1$ from block $j$, the value 0 from every block $l$, and
$z=T^{\diamond(k-1)}(x^{(i)})$ from block $i$. It is 1 iff $z=1$. So
$T^{\diamond k}|_\rho=T^{\diamond(k-1)}(x^{(i)})$, a function of block $i$ that is not
constant. Lemma 1.1 gives a formula $F'$ for it whose leaves are some of the leaves of
$F$ on block $i$. $F'$ is not a constant leaf, since the function is not constant. So
$F$ has at least $L(F')\ge L(T^{\diamond(k-1)})$ leaves on block $i$. The blocks have
disjoint variables and every leaf carries one variable, so summing over $i$ gives
$L(F)\ge n\,L(T^{\diamond(k-1)})$. Take $F$ of least size. If $F$ is monotone, so is
$F'$ (Lemma 1.1), and the same count gives the monotone statement. $\square$

**Corollary 2.2.** For $n\ge2$, $k\ge1$: $L(T^{\diamond k})\ge n^{k-1}L(T)$ and
$L_m(T^{\diamond k})\ge n^{k-1}L_m(T)$.

*Proof.* Induction on $k$ with Proposition 2.1. $\square$

No source is used up to here. The size of one level now enters.

**Fact 2.3 (sourced).** $L(T_2^n)\ge n\log n$ for every $n\ge2$, De Morgan formulas
(leaves are literals; gates $\wedge,\vee$; size in leaves). Newman, Ragde, Wigderson
1990, Corollary 3.1, p. 96: "$L(Th_2^n)\ge n\log n$", as "a simple proof of a theorem
originally due to Krichevskii". Read: K-11 §1.2 (page images; model on p. 94); and in this
run the statement on the page image of p. 96. *Caveats, all from K-11 §1.2 and §10:* the
proof in print rests on Lemma 3.1 of that paper, stated and attributed to Krichevskii,
not proved there; and on properties E1 to E4 of graph entropy, cited, not proved there.
*Not verified by me:* that $\log$ in Corollary 3.1 is to base 2. My reading: the proof
says $\mu(Th_2^n)=\log n$ by property E3, the entropy of the complete graph, which is
$\log_2n$ in bits. The exact values of K-15 ($L(T_2^3)=5\ge3\log_23$, and so on) agree
with base 2 but do not test it. Since $L$ is an integer, Fact 2.3 gives
$L(T_2^n)\ge\lceil n\log n\rceil$. The monotone case follows ($L_m\ge L$); it is also
printed with its proof (Wegener 1987, Theorem 1.2, p. 237; K-11 §1.1).

**Corollary 2.4 (N25 (a), consequences).** Assume Fact 2.3. For every $n\ge2$ and
$k\ge1$:
$$L_m(T^{\diamond k})\ \ge\ L(T^{\diamond k})\ \ge\ n^{k-1}\lceil n\log n\rceil\ \ge\ n^k\log n,$$
$$a_m(k)\ \ge\ a(k)\ \ge\ \bigl\lceil\log\bigl(n^{k-1}\lceil n\log n\rceil\bigr)\bigr\rceil\
\ge\ \lceil k\log n+\log\log n\rceil .$$
For $n=2^b$, $b\ge1$: $L(T^{\diamond k})\ge n^kb$ and $a(k)\ge kb+\lceil\log b\rceil$.

*Proof.* Corollary 2.2, Fact 2.3, Lemma 1.2. For $n=2^b$: $\lceil n\log n\rceil=nb$, so
$\log(n^kb)=kb+\log b$, and $\lceil kb+\log b\rceil=kb+\lceil\log b\rceil$ since $kb$ is an
integer. $\square$

**Proposition 2.5 (one level, upper bound; for N24 claim 2).** For $n=2^b$, $b\ge1$:
$a_m(1)\le b+\lceil\log b\rceil$. With Corollary 2.4 at $k=1$:
$a(1)=a_m(1)=b+\lceil\log b\rceil$ (under Fact 2.3).

*Proof.* Number the variables $x_0,\dots,x_{n-1}$ and let $\beta_r(i)$ be the $r$-th
binary digit of $i$, $r=1,\dots,b$. The monotone formula
$$\bigvee_{r=1}^{b}\Bigl(\bigvee_{i:\,\beta_r(i)=0}x_i\Bigr)\wedge\Bigl(\bigvee_{i:\,\beta_r(i)=1}x_i\Bigr)$$
computes $T_2^n$. If two variables $x_i,x_{i'}$, $i\ne i'$, are 1, some digit $r$ has
$\beta_r(i)\ne\beta_r(i')$ and term $r$ is 1. If at most one variable is 1, every term
is 0, since a term needs a 1 on each side and the two sides are disjoint. Each inner
disjunction has $n/2=2^{b-1}$ leaves and is written as a balanced tree of depth $b-1$;
the $\wedge$ adds 1; the outer disjunction of $b$ terms is a balanced tree of depth
$\lceil\log b\rceil$. Total depth $b+\lceil\log b\rceil$. (For $b=1$ the formula is
$x_0\wedge x_1$, depth 1.) $\square$

The same bound is the case $k=1$ of section 5.5 of K-12 (derived, audited once).

**For which $n$ and $k$.** Proposition 2.1 and Corollary 2.2: every $n\ge2$, $k\ge1$;
no source. Corollary 2.4: every $n\ge2$, $k\ge1$; rests on Fact 2.3. The form with $b$:
$n=2^b$, $b\ge1$, $k\ge1$. Everything holds for $L$ and for $L_m$, for $a$ and for $a_m$.

## 3. N25 (b): Khrapchenko's bound, composed

### 3.1 The method

**Lemma 3.1 (Khrapchenko's bound).** Model: formulas as in section 1 (De Morgan; leaves
are literals; size in leaves). Let $F$ be a formula on $N$ variables, and let
$A,B\subseteq\{0,1\}^N$ with $F(a)=0$ for all $a\in A$ and $F(b)=1$ for all $b\in B$.
Let $E(A,B)$ be the set of pairs $(a,b)\in A\times B$ at Hamming distance 1. Put
$\phi(A,B)=|E(A,B)|^2/(|A||B|)$ if $A,B\ne\emptyset$, and $\phi(A,B)=0$ otherwise. Then
$L(F)\ge\phi(A,B)$.

$F$ need not compute a total function of interest: only its values on $A\cup B$ are
used. So the lemma holds for partial functions.

*Proof.* Induction on $F$. If $A$ or $B$ is empty, $\phi=0<L(F)$. Let both be non-empty.

*Leaf.* $F$ is $x_j$ or $\neg x_j$. For $(a,b)\in E(A,B)$, $F(a)\ne F(b)$, so $a$ and $b$
differ at $j$; as they differ in one place only, $b=a\oplus e_j$. So each $a\in A$ has at
most one partner in $E$, and each $b\in B$ at most one. So
$|E|\le\min(|A|,|B|)$, $|E|^2\le|A||B|$, and $\phi(A,B)\le1=L(F)$.

*$F=G\vee H$.* For $a\in A$: $G(a)=H(a)=0$. Let $B_G=\{b\in B:G(b)=1\}$ and
$B_H=B\setminus B_G$; for $b\in B_H$, $G(b)=0$ and so $H(b)=1$. Every edge of $E(A,B)$
ends in $B_G$ or in $B_H$, so $|E(A,B)|=e_G+e_H$ with $e_G=|E(A,B_G)|$, $e_H=|E(A,B_H)|$.
By induction, $L(G)\ge\phi(A,B_G)$ and $L(H)\ge\phi(A,B_H)$. It suffices to show
$\phi(A,B_G)+\phi(A,B_H)\ge\phi(A,B)$. If $B_H=\emptyset$, then $B_G=B$ and this is an
equality with $\phi(A,B_H)=0$; the same if $B_G=\emptyset$. Otherwise, by the
Cauchy–Schwarz inequality in the form $\frac{u^2}{p}+\frac{v^2}{q}\ge\frac{(u+v)^2}{p+q}$
for $p,q>0$,
$$\frac{e_G^2}{|A||B_G|}+\frac{e_H^2}{|A||B_H|}\ \ge\ \frac{(e_G+e_H)^2}{|A|(|B_G|+|B_H|)}=\phi(A,B).$$
And $L(F)=L(G)+L(H)$.

*$F=G\wedge H$.* The same with the roles of $A$ and $B$ exchanged: for $b\in B$,
$G(b)=H(b)=1$; split $A$ by the value of $G$. $\square$

(The inequality $\frac{u^2}p+\frac{v^2}q\ge\frac{(u+v)^2}{p+q}$: multiply out; it is
$(uq-vp)^2\ge0$.)

**Corollary 3.2 (the degree form).** Same model. Let $A\subseteq f^{-1}(0)$ and
$B\subseteq f^{-1}(1)$ be non-empty. If every $a\in A$ has at least $d_A$ neighbours in
$B$ and every $b\in B$ at least $d_B$ neighbours in $A$ (neighbour: Hamming distance 1),
then $L(f)\ge d_Ad_B$.

*Proof.* Counting the edges from each side, $|E|\ge d_A|A|$ and $|E|\ge d_B|B|$. So
$|E|^2\ge d_Ad_B|A||B|$, and Lemma 3.1 applies to a formula of least size for $f$.
$\square$

This is the statement of N25 (b), proved. In print (K-11 §2, audited): the measure form
of Lemma 3.1 is Laplante, Lee, Szegedy 2006 (doi:10.1007/s00037-006-0212-7), journal
Theorem 5.1, p. 180 (De Morgan formulas, partial functions), and Wegener 1987,
Theorem 8.1, p. 260 (basis $B_2\setminus\{\oplus,\equiv\}$, leaves). The degree form was
not found stated in the sources read (K-11 §2). The proof above is my own and does not
rest on either source.

### 3.2 The sets

**Definition.** $A_0=\{0\}$, $B_0=\{1\}$ (inputs of one bit). For $k\ge1$, an input $x$
of $n^k$ bits with blocks $x^{(1)},\dots,x^{(n)}$ is in $A_k$ if exactly one block is in
$B_{k-1}$ and the other $n-1$ blocks are in $A_{k-1}$; it is in $B_k$ if exactly two
blocks are in $B_{k-1}$ and the other $n-2$ blocks are in $A_{k-1}$.

**Proposition 3.3.** For every $n\ge2$ and $k\ge0$:
1. $A_k$ and $B_k$ are non-empty, $A_k\subseteq(T^{\diamond k})^{-1}(0)$ and
   $B_k\subseteq(T^{\diamond k})^{-1}(1)$. In particular $A_k\cap B_k=\emptyset$.
2. Every $a\in A_k$ has exactly $(n-1)^k$ neighbours in $B_k$, and every $b\in B_k$ has
   exactly $2^k$ neighbours in $A_k$.

*Proof.* Induction on $k$. For $k=0$: $T^{\diamond0}(0)=0$, $T^{\diamond0}(1)=1$; the
points $0$ and $1$ are neighbours; $(n-1)^0=2^0=1$.

Step $k-1\to k$, $k\ge1$. *Part 1.* Non-empty: put any element of $B_{k-1}$ in one block
(two blocks) and any element of $A_{k-1}$ in the others; this needs $n\ge2$. If $x\in A_k$,
the values of the blocks under $T^{\diamond(k-1)}$ are one 1 and $n-1$ zeros, by the
induction hypothesis; so $T^{\diamond k}(x)=T(\cdot)=0$. If $x\in B_k$, they are two ones
and $n-2$ zeros; so $T^{\diamond k}(x)=1$.

*Part 2, $a\in A_k$.* Let $j$ be the block of $a$ in $B_{k-1}$. A neighbour $a'$ of $a$
differs from $a$ in one bit, in one block $i$; the other blocks are unchanged.
- If $i\ne j$: block $j$ stays in $B_{k-1}$, the blocks $l\notin\{i,j\}$ stay in
  $A_{k-1}$. So $a'\in B_k$ iff the new block $i$ is in $B_{k-1}$, that is, iff it is a
  neighbour of $a^{(i)}\in A_{k-1}$ in $B_{k-1}$. By induction there are exactly
  $(n-1)^{k-1}$ such bits in block $i$.
- If $i=j$: every block other than $j$ is in $A_{k-1}$, which is disjoint from
  $B_{k-1}$ (part 1 at $k-1$). So $a'$ has at most one block in $B_{k-1}$ and is not in
  $B_k$.

Flips at distinct positions give distinct points. So $a$ has exactly
$(n-1)\cdot(n-1)^{k-1}=(n-1)^k$ neighbours in $B_k$.

*Part 2, $b\in B_k$.* Let $j_1\ne j_2$ be the blocks of $b$ in $B_{k-1}$. A neighbour
$b'$ differs in one bit of one block $i$.
- If $i\in\{j_1,j_2\}$, say $i=j_1$: block $j_2$ stays in $B_{k-1}$ and the others not
  in $\{j_1,j_2\}$ stay in $A_{k-1}$. So $b'\in A_k$ iff the new block $j_1$ is in
  $A_{k-1}$, that is, iff it is a neighbour of $b^{(j_1)}$ in $A_{k-1}$: exactly
  $2^{k-1}$ bits, by induction.
- If $i\notin\{j_1,j_2\}$: blocks $j_1,j_2$ stay in $B_{k-1}$, so $b'$ has at least two
  blocks in $B_{k-1}$ and is not in $A_k$.

So $b$ has exactly $2\cdot2^{k-1}=2^k$ neighbours in $A_k$. $\square$

### 3.3 The bound

**Theorem 3.4 (N25 (b)).** For every $n\ge2$ and $k\ge0$:
$$L_m(T^{\diamond k})\ \ge\ L(T^{\diamond k})\ \ge\ (2(n-1))^k,\qquad
a_m(k)\ \ge\ a(k)\ \ge\ \lceil k\log(2(n-1))\rceil .$$
For $n=2^b$, $b\ge1$, and $k\ge1$:
$$a(k)\ \ge\ kb+\Bigl\lceil k\log\tfrac{2(n-1)}{n}\Bigr\rceil
= kb+k-\Bigl\lfloor k\log\tfrac{n}{n-1}\Bigr\rfloor ,$$
and this equals $kb+k$ **iff** $(1-\frac1n)^k>\frac12$, that is, iff
$k<1/\log\frac{n}{n-1}$. In particular it equals $kb+k$ for $1\le k\le(n-1)/2$ (a range
that is empty for $n=2$).

*Proof.* Corollary 3.2 with Proposition 3.3: $d_A=(n-1)^k$, $d_B=2^k$. Then Lemma 1.2.
For $n=2^b$: $k\log(2(n-1))=kb+k\log\frac{2(n-1)}n$, and $kb$ is an integer. Write
$t=k\log\frac n{n-1}>0$; then $k\log\frac{2(n-1)}n=k-t$ and $\lceil k-t\rceil=k-\lfloor
t\rfloor$. It equals $k$ iff $t<1$, iff $(\frac{n-1}n)^k>\frac12$. For $k\le(n-1)/2$:
$(1-\frac1n)^k\ge1-\frac kn\ge1-\frac{n-1}{2n}=\frac{n+1}{2n}>\frac12$ (Bernoulli's
inequality). $\square$

**For which $n$ and $k$.** Every $n\ge2$ and $k\ge0$; no source; for $L$, $L_m$, $a$,
$a_m$. The seed's "$kb+k$ when $k\le(n-1)/2$" presupposes $n=2^b$; the exact range is
$k<1/\log\frac n{n-1}$, about $(n-\frac12)\ln2$ (computed thresholds for $b\le8$ in
`checks/K-13_bounds.log`, part 3: the least $k$ where the value drops below $kb+k$ is 3,
6, 11, 22, 45, 89, 178 for $b=2,\dots,8$).

**Tightness at $n=2$.** $T_2^2=x_1\wedge x_2$, so $T^{\diamond k}$ is the conjunction of
$2^k$ variables. A balanced tree gives $L\le2^k$ and depth $\le k$. Theorem 3.4 gives
$L\ge2^k$ and $a(k)\ge k$. So $L(T^{\diamond k})=2^k$ and $a(k)=a_m(k)=k$ for $n=2$.
