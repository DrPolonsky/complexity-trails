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
| Fact 2.3: $L(T_2^n)\ge n\log n$ for De Morgan formulas, every $n\ge2$ (printed with "$\log$" and no base; read here with base 2: caution C2) | Newman, Ragde, Wigderson 1990, doi:10.1109/SCT.1990.113958, Corollary 3.1, p. 96 | sourced: K-11 §1.2 (audited); I read the statement again on the page image of p. 96 of the copy in `sources/pdf/`. With cautions C1, C2, C3 (below). Used in Corollary 2.4 and in the statements listed in section 10, first bullet; each of them carries C1, C2 and C3 |
| exact values of $L$, $L_m$, $D$, $D_m$ for small cases | `notes/k/K-15-kernel-K1-computations.md`, tables 3.2 and 4.4 | computed (scripts and logs in `checks/`); audited, verdict pass: `ledger/2026-12-13-K-15-auditor-1.md` (the board's row K-15 records "audited-pass"; no chair's ruling on K-15 found in `ledger/`). Used beside the proofs (section 6), never as a step |
| Theorems 27 and 6.1 (upper bounds); section 5.5 | `notes/k/K-12-k-level-protocol.md` | Theorems 27 and 6.1: proved, by the chair's ruling `ledger/2026-12-13-K-12-chair-1.md`, after the audit `ledger/2026-12-13-K-12-auditor-1.md` and the referee `ledger/2026-12-13-K-12-referee-1.md`; Theorem 27 rests on Lemma 2.1 of K-12, which the ruling lists as proved, with "the source of the theorem of Karchmer and Wigderson is still owed by K-01". Section 5.5: derived, audited once (same ruling, "What keeps a weaker status", item 2). Used only in remarks |

The heads of `notes/k/K-12-k-level-protocol.md` and `notes/k/K-15-kernel-K1-computations.md`
still carry their earlier status words ("derived (argued here; audited once; no ruling
yet)"; "not audited"). The statuses in this table are those of the ledger files named.

**Cautions on Fact 2.3.** Every statement of this note that rests on Fact 2.3 carries all
three.
- **C1 (the lemma not proved in print).** The proof in print rests on Lemma 3.1 of that
  paper (not Lemma 3.1 of this note), stated there and attributed to Krichevskii, not proved there; and on properties
  E1 to E4 of graph entropy, cited there, not proved there (K-11 §1.2, §10).
- **C2 (the base, a reading).** The printed statement has "$\log$" with no base. Base 2 is
  my reading (section 2, Fact 2.3). I read p. 96 only, and did not look on the other pages
  for a convention on the base.
- **C3 (the model, a reading).** The model (leaves labelled by literals, gates AND and OR,
  size in leaves) is K-11's reading of p. 94 (K-11 §1.2, audited). I did not read p. 94.

**Statements of sections 1 to 5: proved here outright, or proved here under Fact 2.3.**
"Proved here" means argued in this note; the status is derived until the chair rules.
"Under Fact 2.3" means: the proof uses Fact 2.3, with its cautions C1, C2, C3; every
such statement names them in its own text. A display of the form $a\ge\max(X,Y)$ has two
parts, $a\ge X$ and $a\ge Y$; the maximum as a whole is under Fact 2.3 as soon as one part
is.

| Statement | Part | Proved here |
| --- | --- | --- |
| Lemma 1.1 | every clause | outright |
| Lemma 1.2 | both bounds | outright |
| Lemma 1.3 | (i); (ii), for $a$ and for $a_m$, with the identity $T^{\diamond(j+k)}(x)=T^{\diamond j}(y(x))$ | outright |
| Lemma 1.4 | | outright |
| Proposition 2.1 | for $L$; for $L_m$ | outright |
| Corollary 2.2 | for $L$; for $L_m$ | outright |
| Fact 2.3 | | not proved here: taken from print (sourced), with C1, C2, C3 |
| Corollary 2.4 | every part: the chain for $L_m$, $L$; the chain for $a_m$, $a$; the forms for $n=2^b$ | under Fact 2.3 |
| Proposition 2.5 | $a_m(1)\le b+\lceil\log b\rceil$ | outright |
| Proposition 2.5 | $a(1)=a_m(1)=b+\lceil\log b\rceil$ | under Fact 2.3 |
| Lemma 3.1 | | outright |
| Corollary 3.2 | | outright |
| Proposition 3.3 | (1); (2) | outright |
| Theorem 3.4 | every part: the bounds on $L_m$, $L$, $a_m$, $a$; the form for $n=2^b$; the criterion for $kb+k$; the range $k\le(n-1)/2$ | outright |
| Proposition 4.1, display for $n=2^b$ | $a(k)\ge kb+\lceil k\log\frac{2(n-1)}n\rceil$ (second argument), and $a_m(k)\ge a(k)$ | outright |
| Proposition 4.1, display for $n=2^b$ | $a(k)\ge kb+\lceil\log b\rceil$ (first argument), hence the maximum | under Fact 2.3 |
| Proposition 4.1, display for general $n$ | $a(k)\ge\lceil k\log(2(n-1))\rceil$ (second argument) | outright |
| Proposition 4.1, display for general $n$ | $a(k)\ge\lceil\log(n^{k-1}\lceil n\log n\rceil)\rceil$ (first argument), hence the maximum | under Fact 2.3 |
| Proposition 4.2 | $\delta(T_2^n)\ge\log(2(n-1))$; $\varepsilon(n)\ge1-\log\frac n{n-1}\ge0$; the same for $\delta_m$; $\varepsilon(2)=0$ | outright |
| Proposition 5.1, first display | $a_m(k)\ge a(k)\ge\lceil k\log(2(n-1))\rceil$ (first argument) | outright |
| Proposition 5.1, first display | $a(k)\ge\lceil(k-1)\log n+\log\lceil n\log n\rceil\rceil$ (second argument), hence the maximum | under Fact 2.3 |
| Proposition 5.1, display for $n=2^b$ | $a(k)\ge kb+\lceil k\log\frac{2(n-1)}n\rceil$ (second argument) | outright |
| Proposition 5.1, display for $n=2^b$ | $a(k)\ge kb+\lceil\log b\rceil$ (first argument), hence the maximum | under Fact 2.3 |
| Proposition 5.1, last sentence | without Fact 2.3 the bound is $\lceil k\log(2(n-1))\rceil$ | outright |
| Proposition 5.2 | (i); (ii); the maximum of $\phi$ and its attainment by $A_k,B_k$ | outright |

Unnumbered: "Tightness at $n=2$" (end of section 3) is proved outright.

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
with $b$ are for $n=2^b$ only. Sections 2 and 3 state each result for general $n$ first.

**Lemma 1.1 (restriction).** Let $F$ be a formula, possibly with constant leaves, and
let $\rho$ fix some of the variables to constants. Then there is a formula $F'$ that is
either a single constant leaf or a formula without constants, such that: $F'$ computes
the restriction $F|_\rho$; if $F'$ is not a constant leaf, the leaves of $F'$ are some of
the leaves of $F$ on variables not fixed by $\rho$, each with its literal; the depth of
$F'$ is at most that of $F$; and $F'$ is monotone if $F$ is.

*Proof.* Replace each leaf on a fixed variable by the constant that its literal takes.
Then simplify from the leaves up. At a gate with children already simplified to $G'$,
$H'$: if neither is a constant, keep the gate. If one is a constant $c$ and the other is
$G'$: $G'\wedge0=0$, $G'\wedge1=G'$, $G'\vee0=G'$, $G'\vee1=1$; replace the gate by the
right-hand side. If both are constants, replace the gate by its value. Each step keeps
the function, removes leaves only, never adds a gate on a path, and adds no negation.
$\square$

So if $f$ is not constant and $F$ computes $f$ with constants allowed, Lemma 1.1 with
$\rho$ empty gives a formula $F'$ for $f$; $F'$ is not a constant leaf, since $f$ is not
constant; so $F'$ has no constants, and it is no larger and no deeper than $F$.

**Lemma 1.2 (depth and leaves).** A formula of depth $d$ has at most $2^d$ leaves. Hence
$D(f)\ge\lceil\log L(f)\rceil$ and $D_m(f)\ge\lceil\log L_m(f)\rceil$.

*Proof.* Induction on $d$: a leaf has $1=2^0$ leaves; a gate whose children have depth at
most $d-1$ has at most $2\cdot2^{d-1}$ leaves. A formula of depth $D(f)$ computes $f$,
so $L(f)\le2^{D(f)}$; take $\log$ and use that $D(f)$ is an integer. $\square$

**Lemma 1.3 (negation; subadditivity).** (i) For every formula $F$ there is a formula
$\bar F$ computing $\neg F$, with the same number of leaves and the same depth. (ii) For
$j,k\ge0$: $a(j+k)\le a(j)+a(k)$ and $a_m(j+k)\le a_m(j)+a_m(k)$.

*Proof.* (i) Exchange $\wedge$ and $\vee$ and replace each literal by its negation (De
Morgan's laws, by induction on $F$). (ii) First the identity. For an input $x$ of
$n^{j+k}$ bits let $x^{[1]},\dots,x^{[n^j]}$ be its consecutive blocks of $n^k$ bits, and
put $y(x)=\bigl(T^{\diamond k}(x^{[1]}),\dots,T^{\diamond k}(x^{[n^j]})\bigr)$. Claim: for
all $j,k\ge0$, $T^{\diamond(j+k)}(x)=T^{\diamond j}(y(x))$. Induction on $j$. For $j=0$
there is one block, $x^{[1]}=x$, and $T^{\diamond0}(y)=y_1=T^{\diamond k}(x)$. Step
$j\to j+1$: by definition $T^{\diamond(j+1+k)}(x)=T\bigl(T^{\diamond(j+k)}(x^{(1)}),\dots,
T^{\diamond(j+k)}(x^{(n)})\bigr)$, where $x^{(i)}$ is the $i$-th consecutive block of
$n^{j+k}$ bits. The $w$-th block of $n^k$ bits of $x^{(i)}$ is the block
$x^{[(i-1)n^j+w]}$ of $x$. So by the induction hypothesis $T^{\diamond(j+k)}(x^{(i)})=
T^{\diamond j}(y^{(i)})$, where $y^{(i)}$ is the $i$-th consecutive block of $n^j$ entries
of $y(x)$ (now $y(x)$ has $n^{j+1}$ entries). Hence $T^{\diamond(j+1+k)}(x)=
T\bigl(T^{\diamond j}(y^{(1)}),\dots,T^{\diamond j}(y^{(n)})\bigr)=T^{\diamond(j+1)}(y(x))$,
by the definition of $T^{\diamond(j+1)}$. Now take a formula $F$ for $T^{\diamond j}$ of depth
$a(j)$, on the variables $y_1,\dots,y_{n^j}$, and a formula $G$ for $T^{\diamond k}$ of
depth $a(k)$. Replace each leaf $y_v$ of $F$ by a copy of $G$ on the block $x^{[v]}$, and
each leaf $\neg y_v$ by a copy of $\bar G$ on that block. The result computes $T^{\diamond j}(y(x))=T^{\diamond(j+k)}(x)$ and has
depth at most $a(j)+a(k)$. In the monotone case there are no leaves $\neg y_v$. $\square$

**Lemma 1.4 (Fekete).** If $s(0)=0$, $s(k)\ge0$ and $s(j+k)\le s(j)+s(k)$ for all
$j,k\ge0$, then $\lim_k s(k)/k$ exists and equals $\inf_{k\ge1}s(k)/k$.

*Proof.* Let $\sigma=\inf_{k\ge1}s(k)/k\ge0$. Fix $m\ge1$. For $k=qm+r$ with
$0\le r<m$: $s(k)\le q\,s(m)+s(r)\le\frac km s(m)+\max_{r<m}s(r)$. So
$\limsup_k s(k)/k\le s(m)/m$ for every $m$, hence $\le\sigma$. And
$\liminf_k s(k)/k\ge\sigma$ by the definition of $\sigma$. $\square$

With Lemma 1.3 (ii), $\delta(T)$ exists and $\delta(T)=\inf_{k\ge1}a(k)/k$. In the same
way, with the monotone part of Lemma 1.3 (ii), $a_m(0)=0$ and $a_m\ge0$, the limit
$\delta_m(T)=\lim_ka_m(k)/k$ exists and equals $\inf_{k\ge1}a_m(k)/k$. So **every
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
constant. Lemma 1.1 gives a formula $F'$ for it. $F'$ is not a constant leaf, since the
function is not constant; so the leaves of $F'$ are some of the leaves of $F$ on block
$i$ (the only variables not fixed by $\rho$). So $F$ has at least $L(F')\ge L(T^{\diamond(k-1)})$ leaves on block $i$. The blocks have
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
run the statement on the page image of p. 96. Its three cautions, defined under the
header table: *C1, from K-11 §1.2 and §10:* the proof in print rests on Lemma 3.1 of that
paper, stated and attributed to Krichevskii, not proved there; and on properties E1 to E4
of graph entropy, cited, not proved there. *C3:* the model named above (literals at the
leaves, gates $\wedge,\vee$, size in leaves) is K-11's reading of p. 94; I did not read
p. 94. *C2, not verified by me:* that $\log$ in Corollary 3.1 is to base 2. My reading: the proof
says $\mu(Th_2^n)=\log n$ by property E3, the entropy of the complete graph, which is
$\log_2n$ in bits. The exact values of K-15 ($L(T_2^3)=5\ge3\log_23$, and so on) agree
with base 2 but do not test it. Since $L$ is an integer, Fact 2.3 gives
$L(T_2^n)\ge\lceil n\log n\rceil$. The monotone case follows ($L_m\ge L$); it is also
printed with its proof (Wegener 1987, Theorem 1.2, p. 237; K-11 §1.1).

**Corollary 2.4 (N25 (a), consequences).** Assume Fact 2.3 (with its cautions C1, C2,
C3). For every $n\ge2$ and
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
$a(1)=a_m(1)=b+\lceil\log b\rceil$ (the lower bound under Fact 2.3, with its cautions C1,
C2, C3; the upper bound with no source).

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

The same bound is the case $k=1$ of section 5.5 of `notes/k/K-12-k-level-protocol.md`,
whose status is "derived, audited once" by the chair's ruling
`ledger/2026-12-13-K-12-chair-1.md` ("What keeps a weaker status", item 2). Not used in
the proof above.

**For which $n$ and $k$.** Proposition 2.1 and Corollary 2.2: every $n\ge2$, $k\ge1$;
no source. Corollary 2.4: every $n\ge2$, $k\ge1$; rests on Fact 2.3 (C1, C2, C3). The
form with $b$:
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

## 4. Seed N28: the lower ends of items 1 and 2

**Item 1, lower end.** The seed: for $n=2^b$,
$kb+\max\bigl(\lceil\log b\rceil,\lceil k\log\tfrac{2(n-1)}{n}\rceil\bigr)\le a(k)$.

**Proposition 4.1.** For $n=2^b$, $b\ge1$, and every $k\ge1$:
$$a_m(k)\ \ge\ a(k)\ \ge\ kb+\max\Bigl(\lceil\log b\rceil,\ \Bigl\lceil k\log\tfrac{2(n-1)}{n}\Bigr\rceil\Bigr).$$
In this display the first argument of the maximum, $\lceil\log b\rceil$, rests on Fact 2.3
(with its cautions C1, C2, C3): that is, $a(k)\ge kb+\lceil\log b\rceil$ is proved under
Fact 2.3. The second argument rests on no source: $a(k)\ge kb+\lceil k\log\frac{2(n-1)}n
\rceil$ is proved outright. For general $n\ge2$ and $k\ge1$:
$$a(k)\ \ge\ \max\Bigl(\bigl\lceil\log\bigl(n^{k-1}\lceil n\log n\rceil\bigr)\bigr\rceil,\
\lceil k\log(2(n-1))\rceil\Bigr).$$
Here too the first argument rests on Fact 2.3 (C1, C2, C3) and the second on no source.

*Proof.* Corollary 2.4 and Theorem 3.4; $\lceil kb+y\rceil=kb+\lceil y\rceil$ since $kb$ is
an integer. $\square$

Verdict, in the words of section 9: **confirmed, rests on Fact 2.3** (C1, C2, C3) for the
term $\lceil\log b\rceil$, and **confirmed** for the term $\lceil k\log\frac{2(n-1)}n\rceil$;
both for $n=2^b$, $b\ge1$, $k\ge1$. The seed names no range for $k$. At
the degenerate end $k=0$ its lower end reads $\max(\lceil\log b\rceil,0)\le a(0)=0$,
which is false for every $b\ge2$ (true for $b=1$); so the range $k\ge1$ is needed. With
the upper bound of K-12 (Theorem 27; proved by the chair's ruling
`ledger/2026-12-13-K-12-chair-1.md`) the two-sided statement of item 1 holds as written
for $k\ge1$, under Fact 2.3 (C1, C2, C3).

**Item 2, lower end.** The seed: $1-\log\frac n{n-1}\le\varepsilon(n)$.

**Proposition 4.2.** For every $n\ge2$ (not only powers of two):
$$\delta(T_2^n)\ \ge\ \log(2(n-1)),\qquad \varepsilon(n)\ \ge\ 1-\log\tfrac{n}{n-1}\ \ge\ 0 .$$
The same holds for the monotone constant $\delta_m=\lim_ka_m(k)/k$. No source is used.
At $n=2$ both sides are 0 and the bound is attained: $\varepsilon(2)=0$.

*Proof.* Theorem 3.4 gives $a(k)/k\ge\log(2(n-1))$ for every $k\ge1$. By Lemma 1.4
(with Lemma 1.3 (ii)), $\delta(T)=\inf_{k\ge1}a(k)/k\ge\log(2(n-1))$. Subtract $\log n$:
$\log\frac{2(n-1)}n=1-\log\frac n{n-1}$, which is $\ge0$ iff $n\ge2$. The monotone case:
$\delta_m$ exists and equals $\inf_{k\ge1}a_m(k)/k$ by Lemma 1.4 with the monotone part
of Lemma 1.3 (ii) and $a_m(0)=0$ (section 1); and $a_m(k)/k\ge a(k)/k\ge\log(2(n-1))$. At $n=2$, $a(k)=k$ (end of section 3), so $\delta=1=\log2$ and
$\varepsilon(2)=0$. $\square$

Verdict: **confirmed**, for every $n\ge2$; it rests on Theorem 3.4 only. Remarks:

- Route (a) alone gives only $\varepsilon(n)\ge0$: $a(k)/k\ge\log n+\frac{\log\log n}k\to\log n$
  (Corollary 2.4, under Fact 2.3 with C1, C2, C3).
  The term $\lceil\log b\rceil$ of item 1 is paid once and vanishes from $\delta$.
- As $n\to\infty$, $1-\log\frac n{n-1}=1-\frac{1}{(n-1)\ln 2}+O(n^{-2})$, so the lower end
  tends to 1. This is the "$1-o(1)$" of N28 item 3.
- The upper end of item 2 is not my half. For the record only: K-12 Theorem 27 gives
  $\varepsilon(2^b)\le6$, and K-12 Theorem 6.1 gives
  $\delta(T_2^n)\le\lceil\log n\rceil+6$, so $\varepsilon(n)<7$ for every $n\ge2$ (my
  arithmetic, derived). So "$\varepsilon(n)$ is bounded" holds for every $n\ge2$, with
  $0\le1-\log\frac n{n-1}\le\varepsilon(n)<7$; the seed's "$\le6$" is for $n=2^b$. Both
  theorems are proved by the chair's ruling `ledger/2026-12-13-K-12-chair-1.md`.

## 5. Whether (a) and (b) hold together

**Proposition 5.1 (the best lower bound of this note).** For every $n\ge2$ and $k\ge1$:
$$a_m(k)\ \ge\ a(k)\ \ge\ \Bigl\lceil\max\Bigl(k\log(2(n-1)),\ (k-1)\log n+\log\lceil n\log n\rceil\Bigr)\Bigr\rceil ,$$
and for $n=2^b$, $b\ge1$: $a(k)\ge kb+\max\bigl(\lceil\log b\rceil,\lceil k\log\frac{2(n-1)}n\rceil\bigr)$.
In the first display, the first argument of the maximum, $k\log(2(n-1))$, rests on no
source, and the second, $(k-1)\log n+\log\lceil n\log n\rceil$, rests on Fact 2.3 (with its
cautions C1, C2, C3). In the display for $n=2^b$ it is the other way round: the first
argument, $\lceil\log b\rceil$, rests on Fact 2.3 (C1, C2, C3), and the second,
$\lceil k\log\frac{2(n-1)}n\rceil$, on no source. Without Fact 2.3 the bound is
$\lceil k\log(2(n-1))\rceil$, from this note alone.

*Proof.* Proposition 4.1. $\square$

Which term wins (table in `checks/K-13_bounds.log`, part 3; the term of (a) rests on
Fact 2.3 with C1, C2, C3): for $n=2^b$, (a) is larger
exactly when $\lceil\log b\rceil>\lceil k\log\frac{2(n-1)}n\rceil$. For
$k<1/\log\frac n{n-1}$ the right side is $k$ (Theorem 3.4), so in that range (a) is
larger exactly when $k<\lceil\log b\rceil$. Examples: $b=8$: (a) wins at $k=1,2$, ties at $k=3$,
(b) wins from $k=4$; $b=16$: (a) wins for $k\le3$, ties at $k=4$, (b) wins from $k=5$.

**The question of N25 ("Open"): is $a(k)\ge kb+k+\log b-O(1)$?** Not settled here. The
note proves only the maximum of the two bounds, not their sum. Why the two proofs do not
combine as they stand:

1. Proposition 2.1 keeps one top block alive and fixes the others. As written, its
   argument gives a factor $n$ per level. A reading, not proved (a heuristic): the factor
   $\log n$ of Fact 2.3 comes from how one formula serves all pairs of inputs at once, and
   a restriction to one block does not see it.
2. **Proposition 5.2** below shows: for every non-empty $A\subseteq(T^{\diamond k})^{-1}(0)$
   and $B\subseteq(T^{\diamond k})^{-1}(1)$, $\phi(A,B)\le(2(n-1))^k$. So Lemma 3.1, applied
   once to a formula for $T^{\diamond k}$ with sets inside its zeros and ones, gives at most
   Theorem 3.4, at every $k$; at $k=1$ this is $2(n-1)<n\log n$ for $n\ge3$. Other ways of
   applying Lemma 3.1 (to restrictions or to sub-formulas, with the bounds summed as
   Proposition 2.1 sums over blocks; or a restriction followed by a recursion) are not
   covered by Proposition 5.2.

One possible route to a combined bound is a composition statement of one of the forms
$L(T\diamond g)\ge L(T)\cdot\phi(g)$ or $L(f\diamond T)\ge\phi(f)\cdot L(T)$, with
$\phi$ Khrapchenko's measure. The note does not show that a combined bound needs such a
statement: Proposition 5.2 shows only that Lemma 3.1, applied to $T^{\diamond k}$ itself,
gives no more than $(2(n-1))^k$. The row of K-13 in `e2/BOARD.md` names other routes
(Krichevskii's argument for iterates; graph entropy; the linear-programming bound). None
of these routes is proved or sourced here. They belong to the second half of K-13 (the
constant per level), which this run does not start.

**Proposition 5.2 (the ceiling of Lemma 3.1 for $T^{\diamond k}$).** For a non-constant
function $f$, let $s_0(f)$ be the largest number of neighbours in $f^{-1}(1)$ of a point of
$f^{-1}(0)$, and $s_1(f)$ the same with 0 and 1 exchanged. Then
(i) $\phi(A,B)\le s_0(f)s_1(f)$ for all $A\subseteq f^{-1}(0)$, $B\subseteq f^{-1}(1)$;
(ii) for $T^{\diamond k}$, $n\ge2$, $k\ge0$: $s_0=(n-1)^k$ and $s_1=2^k$. Hence
$\max_{A,B}\phi(A,B)=(2(n-1))^k$ for $T^{\diamond k}$, attained by $A_k,B_k$.

*Proof.* (i) If $A$ or $B$ is empty, $\phi=0$. Otherwise each $a\in A$ has at most
$s_0$ neighbours in $B$, so $|E|\le s_0|A|$; likewise $|E|\le s_1|B|$; multiply.
(ii) Induction on $k$; $k=0$: $s_0=s_1=1$. Let $x$ be a 0 of $T^{\diamond k}$; its
top gate has at most one heavy block (a block $l$ with $T^{\diamond(k-1)}(x^{(l)})=1$).
A flip changes one block only. If $x$ has no heavy block, after one flip at most one is
heavy: no flip changes the value. If $x$ has one heavy block $c$, a flip in $c$ leaves at
most one heavy block, and a flip in a light block $l$ changes the value iff it makes $l$
heavy: at most $s_0(T^{\diamond(k-1)})$ such flips per light block, $n-1$ light blocks. So
$s_0(T^{\diamond k})\le(n-1)s_0(T^{\diamond(k-1)})$. Let $x$ be a 1; it has at least two
heavy blocks. With three or more, one flip leaves two: no flip changes the value. With
exactly two, $c_1,c_2$, a flip in a light block leaves both heavy, and a flip in $c_i$
changes the value iff it makes $c_i$ light: at most $2s_1(T^{\diamond(k-1)})$. So
$s_1(T^{\diamond k})\le2s_1(T^{\diamond(k-1)})$. By induction $s_0\le(n-1)^k$,
$s_1\le2^k$; with (i), $\phi\le(2(n-1))^k$ ($T^{\diamond k}$ is not constant, section 1).
The exact degrees of Proposition 3.3 (2) show that $A_k,B_k$ reach it ($|E|=(n-1)^k|A_k|=2^k|B_k|$, so $\phi(A_k,B_k)=(2(n-1))^k$), and then
equality holds in both sensitivity bounds. $\square$

## 6. Small cases

Script `checks/K-13_bounds.py`, log `checks/K-13_bounds.log` (run through the memory
watch: peak 0.29 GB, 13 s). Pure Python; exact integer arithmetic for every ceiling of a
logarithm ($\lceil\log m\rceil$ is the bit length of $m-1$). Status: computed. It checks
the statements above on small cases; it is not a step of any proof.

**Part 1: the sets of Proposition 3.3**, built and checked by evaluating $T^{\diamond k}$
on every point of $A_k$ and of $B_k$ (not on the whole cube), for $(n,k)=(2,1..4),(3,1..3),(4,1..2),(5,1..2),(6,1)$; $(6,2)$ was skipped
by the size cap of $2\cdot10^6$. In every case $A_k$ lies in the zeros, $B_k$ in the ones,
and the least number of neighbours on the other side is $(n-1)^k$ for the points of $A_k$
and $2^k$ for the points of $B_k$ (log, part 1; part 1 prints $\phi$ only as a float to four
decimals). Part 1b of the log checks, in integers, $|E|=(n-1)^k|A_k|=2^k|B_k|$ and
$|E|^2=(2(n-1))^k|A_k||B_k|$. With the least degrees this shows, in these cases, that every
point of $A_k$ (of $B_k$) has exactly $(n-1)^k$ (exactly $2^k$) neighbours on the other side,
and that $\phi(A_k,B_k)=(2(n-1))^k$ exactly. For all $n,k$ this is Proposition 3.3 (2). The
largest case is $(3,3)$: $|A_3|=|B_3|=1594323$, $|E|=12754584$, $\phi=64$. The cases
$(3,2)$, $(4,2)$ repeat K-15 §4.2 and agree with it.

**Part 2: against the exact values of K-15** (tables 3.2, 4.4; computed; audited, verdict
pass: `ledger/2026-12-13-K-15-auditor-1.md`).

| $n$ | $k$ | (a): $L\ge$ | (b): $L\ge$ | K-15: $L$ | (a): $D\ge$ | (b): $D\ge$ | K-15: $D$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | 1 | 2 | 2 | 2 (exact) | 1 | 1 | 1 |
| 3 | 1 | 5 | 4 | 5 (exact) | 3 | 2 | 3 |
| 4 | 1 | 8 | 6 | 8 (exact) | 3 | 3 | 3 |
| 5 | 1 | 12 | 8 | 12 (exact) | 4 | 3 | 4 |
| 6 | 1 | 16 | 10 | $\le16$; $L_m=16$ | 4 | 4 | 4 |
| 7 | 1 | 20 | 12 | $\le20$ | 5 | 4 | 5 |
| 8 | 1 | 24 | 14 | $\le24$ | 5 | 4 | 5 |
| 3 | 2 | 15 | 16 | $\le25$ | 4 | 4 | $4\le D\le6$; $D_m\ge5$ |
| 4 | 2 | 32 | 36 | $\le64$ | 5 | 6 | 6 |

The (a) column at $k=1$ is $\lceil n\log n\rceil$ (Fact 2.3, with C1, C2, C3); at $k=2$ it is
$n\,L(T)$ with the exact $L(T)$ of K-15. No exact value contradicts a bound. At $k=1$ the
depth bound of (a) equals the exact $D$ for every $n\le8$. Remark (sourced plus computed,
not a proof step here): for $n=6,7,8$, $\lceil n\log n\rceil$ equals the K-15 upper bound,
so Fact 2.3 (with C1, C2, C3) with the formulas of K-15 would give $L(T_2^6)=16$, $L(T_2^7)=20$,
$L(T_2^8)=24$, and the same for $L_m$; K-15 has these cells as "upper only" for $L$.

**Part 3: identities**, for $n=2^b$, $1\le b\le20$, $k<3n+3$ ($b\le6$) or $k<200$
($b\ge7$): $\lceil k\log(2(n-1))\rceil=kb+\lceil k\log\frac{2(n-1)}n\rceil$; it equals
$kb+k$ iff $2(n-1)^k>n^k$, checked at every point of this grid, $b=1$ included; the seed's
range $k\le(n-1)/2$ lies inside; the lower bound of Proposition 5.1 is at most the upper
bound of K-12 Theorem 27. All hold. For $b\ge9$ the grid $k<200$ lies below the
threshold, so there part 3 tests only the side "equality below the threshold". **Part 3b**
tests the "iff" on both sides: for $1\le b\le14$ and every $k\le\min(3n+5,12000)$, in
integers; every such grid passes the threshold (for $b=1$ the side of equality is empty);
the thresholds are 3, 6, 11, 22, 45, 89, 178, 355, 710, 1420, 2839, 5678, 11357 for
$b=2,\dots,14$. All hold. For $15\le b\le20$ the "iff" is tested on one side only. The table of
Proposition 5.1 for $b\in\{1,\dots,6,8,16\}$, $k\in\{1,\dots,5,8\}$ is in the log.

## 7. What is in print

Taken only from the audited sheet `notes/k/K-11-prior-art-kernel-K1.md`. "SR" is the sheet's
search record (K-11 §7, first paragraph): "the search record of §4.1: Q1 to Q9, R1 to R7, L1
and A1 to A12, all queries of both scout runs and of both audits, with the reading of the
sources of §0 at the depth given there". The rows "no source found" are a search record,
open at the end. I made no search of my own.

**K-11 §7, the rows that bear on a statement of this note.** Columns 2 to 5 are quoted
from the sheet; "my" inside a quotation is the scout's word. A dash: the sheet's cell is
empty.

| Statement of this note | K-11 §7 row (sub-claim, as in the sheet) | Verdict, in the sheet's words | Source, place, passages set beside it, as in the sheet | Read depth, as in the sheet |
| --- | --- | --- | --- | --- |
| Lemma 1.1 | the sheet has no row (searched: K-11 §7, every row; §1, §2) | | | |
| Lemma 1.2 | N24.2 $a(1)\ge\lceil\log L(T)\rceil$ | found | LLS journal p. 168: "It is clear that $L(f)\le2^{d(f)}$"; DM, general form | text layer |
| Lemma 1.3 (i) | the sheet has no row (searched: K-11 §7) | | | |
| Lemma 1.3 (ii) | N24 def.: $a(j+k)\le a(j)+a(k)$ | found | KRW p. 196: "Clearly, $C(R_{f\circ g})\le C(R_f)+C(R_g)$"; DM, general form | page image |
| Lemma 1.4 | N24 def.: $\delta(T)=\lim a(k)/k=\inf a(k)/k$ exists | not searched (a standard consequence of subadditivity) | — | — |
| Proposition 2.1 | N25 (a) $L(T^{\diamond k})\ge n\,L(T^{\diamond(k-1)})$ | no source found after a search under: SR | set beside it: Gál, Tal, Trejo Nuñez §4.1 (pdf p. 9), from their Theorem 3.1 ("Let $b,m\in\mathbb N$ and $h\in B_b$ be non-constant"): $L(h\circ\mathrm{Th}_{m,k})\ge L(h)\cdot m\cdot k/\mathrm{polylog}(k,b)$ for non-constant $h$ on $b$ bits; DM; the definition of $\mathrm{Th}_{m,k}$ not read | text layer |
| Proposition 2.1 (monotone part) | N25 (a) "the same holds for $L_m$" | no source found after a search under: SR | — | — |
| Corollary 2.2 | N25 (a) $L(T^{\diamond k})\ge n^{k-1}L(T)\ge n^kb$ | no source found after a search under: SR | — | — |
| Fact 2.3 | N24.2 $L(T)\ge n\log n$ | found | DM: NRW Corollary 3.1, p. 96, all $n$ (via Lemma 3.1 and E1 to E4, not proved there). M: Wegener Theorem 1.2, p. 237, all $n$ | page images |
| Fact 2.3 (attribution) | N24.2 "The bound on $L$ is Krichevskii's" | found, as cited (with conflicting attributions, §1.7) | NRW pp. 92, 96; Wegener p. 236; Jukna pp. 52, 53; Radhakrishnan p. 2 | page images |
| Corollary 2.4 | N25 (a) $L(T^{\diamond k})\ge n^{k-1}L(T)\ge n^kb$ | no source found after a search under: SR | — | — |
| Corollary 2.4 | N25 (a) $a(k)\ge kb+\lceil\log b\rceil$ | no source found after a search under: SR | — | — |
| Corollary 2.4, $k=1$ | N24.2 $a(1)\ge b+\lceil\log b\rceil$ | no source found after a search under: SR | — | — |
| Proposition 2.5 | N24.1 $a_m(1)\le b+\lceil\log b\rceil$, with the protocol $P_1$ | no source found after a search under: SR | set beside it: the covering of $K_n$ by $\lceil\log_2n\rceil$ bipartite cliques by binary digits (Churchill, Nagle p. 1, credited to Rényi); Jukna Exercise 1.11 (p. 50, M, leaves, $n=2^m$) | text layer; page image |
| Proposition 2.5 (the equality) | N24.2 $a(1)=a_m(1)=b+\lceil\log b\rceil$ | no source found after a search under: SR | — | — |
| Lemma 3.1, Corollary 3.2 | N25 (b) Khrapchenko in the degree form | no source found after a search under: SR | set beside it (§2): $|C|^2/(|A||B|)$ (Wegener Thm 8.1, p. 260, basis $U$; LLS journal Thm 5.1, p. 180, DM, partial $f$); average degrees over the full classes (Jukna p. 6, $\{\wedge,\vee,\neg\}$). The degree form follows in one line (my remark) | page images |
| Proposition 3.3 | the sheet has no separate row for the sets $A_k$, $B_k$ (searched: K-11 §7, §2) | | | |
| Theorem 3.4, $n=3$ | N25 (b) $L(T^{\diamond k})\ge(2(n-1))^k$ for $n=3$ | found | LLS journal Thm 7.2, p. 189: $L^\varepsilon(\mathrm{R\text{-}MAJ}_3^h)\ge(1-2\varepsilon)4^h$; $\varepsilon=0$ and $2(3-1)=4$; DM | page image |
| Theorem 3.4 | N25 (b) $L(T^{\diamond k})\ge(2(n-1))^k$ for general $n$ | no source found after a search under: SR | set beside it: LLS journal Thm 5.1 (p. 180), Lemma 3.5 (p. 174), Thm 4.5 (p. 178); their combination gives the claim (my combination, not printed) | page images |
| Theorem 3.4 (depth) | N25 (b) $a(k)\ge\lceil k\log(2(n-1))\rceil$, $=kb+k$ for $k\le(n-1)/2$ | no source found after a search under: SR | — | — |
| Proposition 4.1 | N28.1 the two-sided bound on $a(k)$ | no source found after a search under: SR | — | — |
| Proposition 4.2 | N28.2 $\varepsilon(n)$ bounded | no source found after a search under: SR | — | — |
| Section 4, first remark after Proposition 4.2 (the term $\lceil\log b\rceil$ paid once) | N28.3 $\lceil\log\log n\rceil$ paid once under iteration | no source found after a search under: SR | set beside it: FKNN §3, Claim 2 and Thm 1 (p. 6), a direct sum, not a composition | page image; text layer |
| Proposition 5.1 | N25 open question | no source found after a search under: SR | — | — |
| Proposition 5.2 | the sheet has no row (searched: K-11 §7, every row; §2) | | | |

The sheet's rows N28.1 and N28.2 are about the two-sided bound and about boundedness; the
lower ends of section 4 are parts of them. The sheet has no row for a lower end alone.

**K-11 §8 (seed check), the rows on sentences of N24 claim 2 and N25.** Quoted from the
sheet.

| Seed sentence, as in the sheet | Verdict, in the sheet's words | Where, as in the sheet |
| --- | --- | --- |
| N24 status: claim 2 "rests on a bound stated from memory (Krichevskii 1964; not read)" | corrected: the bound is in print for De Morgan formulas, NRW Corollary 3.1 (p. 96), attributed to Krichevskii, proof via Krichevskii's Lemma 3.1 stated without proof; monotone: Wegener Theorem 1.2 (p. 237). Jukna's Table 1.3 credits only $\frac14n\log_2n$ to Krichevskii (1964) (§1.7). The original is still not read | §1 |
| N24.2 "The bound on $L$ is Krichevskii's" | confirmed as an attribution in NRW (p. 92, p. 96) and Wegener (p. 236); the sources conflict: Jukna credits only $\frac14n\log_2n$ to Krichevskii (Table 1.3) and $n\lfloor\log_2n\rfloor$ to Lozhkin 2005; Radhakrishnan (p. 2) credits the bound with negations to "Hansel and Krichevskii". Recorded, not resolved | §1.7 |
| N24.2 "$L(T)\ge n\log n$" | confirmed, for $L$ (DM) and for $L_m$ | NRW Cor. 3.1, p. 96; Wegener Thm 1.2, p. 237 |
| N24.2 "If monotone only, claim 2 and N25 (a) hold for $L_m$ and $a_m$ only" | the condition fails in print: the bound is printed for DM formulas (NRW). The restriction is not needed for want of a source | §1.8 |
| N25 status: "(a) uses Krichevskii's bound, (b) uses Khrapchenko's bound; both from memory" | corrected: both bounds are in print in sources read here (NRW, Wegener, Jukna for (a); Wegener Thm 8.1, LLS journal Thm 5.1 [arXiv 27] and Jukna p. 6 for (b)); the originals are not read | §1, §2 |
| N25 (b) "Khrapchenko's bound in degree form: ... then $L(f)\ge d_Ad_B$" | not found in that form; the printed form is $|C|^2/(|A||B|)$ | Wegener p. 260; LLS journal p. 180 |

## 8. The points of section 4 of `WP-K1.md` that concern N24 claim 2 or N25

- **Point 4 (the model in Krichevskii's theorem).** The bound $L(T_2^n)\ge n\log n$ is
  printed for De Morgan formulas (Newman, Ragde, Wigderson, Corollary 3.1, p. 96; I read the
  statement on the page image), with a proof in print that rests on a lemma stated there
  without proof (Fact 2.3, with its cautions C1, C2, C3). The recursion of N25 (a)
  (Proposition 2.1) needs no source and
  holds in both models. So claim 2 of N24 and N25 (a) hold for $L$ and $a$, not only for
  $L_m$ and $a_m$, with Fact 2.3 (C1, C2, C3) as the one sourced step. The original of Krichevskii was
  not read by anyone in this project (K-11 §0).
- **Point 5 (the degree form; the values of $A_k$, $B_k$).** The degree form is Corollary
  3.2, proved from Lemma 3.1, proved here; De Morgan formulas, partial functions allowed.
  The values are Proposition 3.3 part 1. The degree recursion holds with equality
  (Proposition 3.3 part 2). Checked on small cases (section 6, part 1).
- **Point 8 (conventions).** Fan-in 2, negations at the leaves, depth in gates (section 1).
  The step used here is the direction $D\ge\lceil\log L\rceil$ (Lemma 1.2). The direction
  "protocol to formula" (K-12 Lemma 2.1) is for upper bounds and is not used.

## 9. Verdict table

Each verdict word is used in one sense only.

- **confirmed**: the seed's sub-claim is true in the range that the row names, and this
  note proves it (status derived), with no step taken from print. Where the seed names no
  range, the row names one, and names any degenerate end at which the seed's formula fails.
- **confirmed, rests on Fact 2.3**: as "confirmed", except that the proof uses Fact 2.3,
  the one step taken from print. Such a row carries the cautions C1 (the lemma not proved
  in print), C2 (the base, a reading) and C3 (the model, a reading), defined under the
  header table.
- **sourced, not proved here**: the sub-claim is Fact 2.3 itself, taken from print; with
  C1, C2, C3.
- **accurate (status line)**: a status line of a seed that truly records how the seed was
  made; the row says what this note changes in the dependence.
- **moot (a conditional)**: a sentence of a seed of the form "if ..., then ..." whose
  condition does not hold; the row says why, and what the note proves instead.
- **not settled**: an open question of a seed that this note does not answer.
- **not treated**: outside what this note proves; the row says why.

No row is "corrected" or "refuted": no sub-claim treated here fails in the range that its
row names.

| Seed, sub-claim | Verdict | Where |
| --- | --- | --- |
| N24 definitions: $a(j+k)\le a(j)+a(k)$; $\delta(T)=\lim_ka(k)/k=\inf_ka(k)/k$ exists | confirmed, all $n\ge2$, $j,k\ge0$; no source (used in N28.2) | Lemmas 1.3, 1.4 |
| N24.2 $L(T)\ge n\log n$ | sourced, not proved here: for $L$, all $n\ge2$, and so for $L_m$ ($L_m\ge L$); cautions C1 (the lemma not proved in print), C2 (base 2 a reading), C3 (the model a reading) | Fact 2.3 |
| N24.2 $a(1)\ge\lceil\log L(T)\rceil$ | confirmed, every $n\ge2$ | Lemma 1.2 |
| N24.2 $a(1)\ge b+\lceil\log b\rceil$ | confirmed, rests on Fact 2.3 (C1, C2, C3); $n=2^b$, $b\ge1$ | Corollary 2.4, $k=1$ |
| N24.2 $a(1)=a_m(1)=b+\lceil\log b\rceil$ | confirmed, rests on Fact 2.3 (C1, C2, C3) through the lower bound; the upper bound uses no source; $n=2^b$, $b\ge1$ | Corollary 2.4 and Proposition 2.5 |
| N24.2 "the bound on $L$ is Krichevskii's" | not treated (an attribution; K-11 §1.7 records a conflict) | |
| N24.2 "if monotone only, ... for $L_m$ and $a_m$ only" | moot (a conditional): its condition does not hold, since the bound is printed for De Morgan formulas (Fact 2.3; C3: the model is K-11's reading). Instead the note proves claim 2 of N24 and N25 (a) for $L$ and $a$, under Fact 2.3 (C1, C2, C3) | section 8, point 4 |
| N25 status "(a) uses Krichevskii's bound" | accurate (status line): the numerical claims of (a) do use the one-level bound. In this note the recursion of (a) uses no bound; only its numerical consequences use it, as Fact 2.3 (C1, C2, C3). K-11 §8 gives "corrected" on the same line (section 7, second table): it reads "from memory" as "not in print". This note reads the line as a record of how the seed was made, which is true. Each verdict stands in its own sense | section 2 |
| N25 status "(b) uses Khrapchenko's bound ... from memory" | accurate (status line): (b) did use Khrapchenko's bound from memory. This note proves the bound (Lemma 3.1), so (b) here rests on no source and on no memory. K-11 §8 gives "corrected" on the same line, in the sense stated in the row above | section 3.1 |
| N25 (a) $L(T^{\diamond k})\ge nL(T^{\diamond(k-1)})$ | confirmed, all $n\ge2$, $k\ge1$; no source | Proposition 2.1 |
| N25 (a) $L(T^{\diamond k})\ge n^{k-1}L(T)$ | confirmed, all $n\ge2$, $k\ge1$; no source. Degenerate end $k=0$: the formula reads $L(T)/n\le L(T^{\diamond0})=1$, false for every $n\ge3$, since $L(T)\ge2(n-1)>n$ (Theorem 3.4, $k=1$); true for $n=2$. In the seed, $k\ge1$ is implicit (its recursion has $k-1$) | Corollary 2.2 |
| N25 (a) $\ge n^kb$ | confirmed, rests on Fact 2.3 (C1, C2, C3); $n=2^b$, $b\ge1$, $k\ge1$. Degenerate end $k=0$: the formula reads $b\le L(T^{\diamond0})=1$, false for every $b\ge2$; $k\ge1$ is implicit in the seed, as above. For general $n$ the note proves $n^{k-1}\lceil n\log n\rceil$, resting on Fact 2.3 in the same way | Corollary 2.4 |
| N25 (a) $a(k)\ge kb+\lceil\log b\rceil$ | confirmed, rests on Fact 2.3 (C1, C2, C3); $n=2^b$, $b\ge1$, $k\ge1$. Degenerate end $k=0$: the formula reads $\lceil\log b\rceil\le a(0)=0$, false for every $b\ge2$ (in the seed, $k\ge1$ is implicit, since its recursion has $k-1$). For general $n$ the note proves $\lceil\log(n^{k-1}\lceil n\log n\rceil)\rceil$, resting on Fact 2.3 in the same way | Corollary 2.4 |
| N25 (a) "the same holds for $L_m$" | confirmed for the recursion, all $n\ge2$, $k\ge1$, no source (Proposition 2.1); confirmed, rests on Fact 2.3 (C1, C2, C3), for the bounds $n^kb$ and $kb+\lceil\log b\rceil$ on $L_m$ and $a_m$, which come from Corollary 2.4 through $L_m\ge L$; $n=2^b$, $k\ge1$ | Proposition 2.1, Corollary 2.4 |
| N25 (a) the proof sketch | confirmed, all $n\ge2$, $k\ge1$; the step "so at least $L(T^{\diamond(k-1)})$ leaves carry variables of block $i$" needs Lemma 1.1, supplied | Lemma 1.1 |
| N25 (b) Khrapchenko in the degree form | confirmed, De Morgan formulas, partial functions allowed; no source | Lemma 3.1, Corollary 3.2 |
| N25 (b) $A_k$ zeros, $B_k$ ones | confirmed, all $n\ge2$, $k\ge0$ | Proposition 3.3 (1) |
| N25 (b) $d_A(k)\ge(n-1)d_A(k-1)$, $d_B(k)\ge2d_B(k-1)$ | confirmed, with equality, all $n\ge2$, $k\ge1$ | Proposition 3.3 (2) |
| N25 (b) $L(T^{\diamond k})\ge(2(n-1))^k$ | confirmed, all $n\ge2$, $k\ge0$; also for $L_m$ | Theorem 3.4 |
| N25 (b) $a(k)\ge\lceil k\log(2(n-1))\rceil$ | confirmed, all $n\ge2$, $k\ge0$ | Theorem 3.4 |
| N25 (b) "which is $kb+k$ when $k\le(n-1)/2$" | confirmed for $n=2^b$ (the seed's $b$ presupposes it), $1\le k\le(n-1)/2$; for $b=1$ the range is empty. The exact range is $k<1/\log\frac n{n-1}$ | Theorem 3.4 |
| N25 open: $a(k)\ge kb+k+\log b-O(1)$? | not settled; best proved bound is the maximum (Proposition 5.1); Lemma 3.1, applied once to a formula for $T^{\diamond k}$, cannot give more than (b) (Proposition 5.2); other ways of applying it are not covered | section 5 |
| N28.1 lower end | confirmed, rests on Fact 2.3 (C1, C2, C3) through the term $\lceil\log b\rceil$; the other term uses no source; $n=2^b$, $b\ge1$, $k\ge1$. Degenerate end $k=0$ (the seed names no range): the lower end reads $\max(\lceil\log b\rceil,0)\le a(0)=0$, false for every $b\ge2$ | Proposition 4.1 |
| N28.2 lower end $1-\log\frac n{n-1}\le\varepsilon(n)$ | confirmed for every $n\ge2$; no source; attained at $n=2$ | Proposition 4.2 |

## 10. Not verified

- **Fact 2.3** is taken from print, with the cautions C1 (its proof in print rests on a
  lemma of that paper stated without proof, and on graph-entropy properties cited without
  proof; K-11 §1.2, §10), C2 (base 2 is my reading) and C3 (the model is K-11's reading of
  p. 94), as defined under the header table. Every statement that rests on Fact 2.3
  carries all three: Corollary 2.4; the equality $a(1)=a_m(1)$ in Proposition 2.5;
  Proposition 4.1, its term $\lceil\log b\rceil$ and the first argument of its maximum
  for general $n$; Proposition 5.1, the second argument of its first display and the first
  argument of its display for $n=2^b$; section 4, the
  first remark after Proposition 4.2; section 5, the paragraph "Which term wins";
  section 6, part 2, the (a) column at $k=1$ and the remark after the table; section 8,
  point 4, the conclusion for $L$ and $a$; and every row of section 9 that says "rests on
  Fact 2.3". Not affected: Lemmas 1.1 to 1.4, Proposition 2.1, Corollary 2.2, the upper
  bound of Proposition 2.5, Lemma 3.1, Corollary 3.2, Proposition 3.3, Theorem 3.4,
  Propositions 4.2 and 5.2.
- The base of the logarithm in Fact 2.3 is my reading (base 2), not checked against the
  definitions of the paper (p. 95 not reread by me).
- The model of Fact 2.3 (leaves labelled by literals, size in leaves) is K-11's reading of
  p. 94; I read p. 96 only.
- The K-15 values in section 6 are copied by hand into the script.
