# K-04. The composition form of the bridge (seed N7, S-K)

Builder run 1 of 8 Dec 2026, run 206, branch `run/206-K-04`; revised in run 221 (branch
`run/221-K-04`) for the ten minor defects of `ledger/2026-12-08-K-04-auditor-3.md`, and
Section 11 rewritten from the audited scout's note; revised again in run 230 (branch
`run/230-K-04`) for the minor defects n1 to n6 of `ledger/2026-12-09-K-04-auditor-5.md`
and m1 to m6 of `ledger/2026-12-09-K-04-auditor-6.md`, in wording and marks only; no
numbered statement and no proof changed. Every statement argued here has the
status **derived** (argued here); Lemma 1U and what rests on it
have the status **derived, sketch**. The two scripts in `checks/` have the status
**computed** once an auditor reruns them. Nothing here is built on a seed of
`e2/STATE.md`. Statements taken from the audited sheet K-02 carry its status (sourced,
author copy of the journal version). Statements taken from the scout's note
`notes/k/K-04-prior-art.md` (passed its third audit, `ledger/2026-12-08-K-04-auditor-4.md`)
are the scout's and are marked so where used; none is used in a proof.

Logarithms are base 2. $\ell=\log N$ and $\lambda=\log\log N$ (real numbers).

## 0. Verdicts, claim by claim

| N7 | Verdict | Where |
| --- | --- | --- |
| Definitions | made exact: encoding, input length, padding for every $N$ | Section 1 |
| $H(t)$ | kept; a weaker form $H'(t)$ (distinct functions per level) suffices for claims 3 to 5 | 1.5 |
| 1 | correct, with constants, for all $m\ge2$, $k\ge1$: size $\le\frac{3n^2}{2k}$, depth $2km$; or depth $k(m+1+\lceil\log m\rceil)$. Uniformity (derived, sketch): for the padded family of P2, logspace in the sense of 1.6 (input $1^N$, space $O(\log N)$); for the family $T_{m,k}$ indexed by $(m,k)$, a machine with input $1^m,1^k$ and space $O(\log n(m,k))$, logarithmic in the input length of $T_{m,k}$, not in the length of the machine's input; for the padded family of P1, not established | Lemma 1, Lemma 1U and the remark after it |
| 2 | correct, with constants allowed at the leaves (or removed by propagation) | Lemma 2 |
| 3 | correct, under $H'(t)$ with threshold $m_0$, for every $N\ge16$ with $m_1(N)\ge m_0$, with the error term $1-\frac{2\lambda}{\ell}$; corrected in one point: $t$ must be evaluated at the integer $m(N)$, or $t$ must be non-decreasing and evaluated at $\lceil\ell-\lambda-1\rceil$ | Lemma P1, Prop. 3 |
| 4 | correct for the non-uniform lower bound, under $H'(t)$ and $t(m)/\log m\to\infty$. "Uniform $\mathsf{NC}^2$" is not established for the seed's parameters (the floor of $\log N/\log\log N$); for the parameters of P2 it is argued, logspace-uniform (derived, sketch) | Theorem 4, Lemma P2, Lemma 1U |
| 5 | correct as arithmetic: under $H'(t)$ with threshold $m_0$ and $t(m)\ge C\log m$ for $m\ge m_C$, $D(T_N)\ge C(\log N-\log\log N-2)$ for every $N\ge128$ with $m_2(N)\ge\max(m_0,m_C)$ (P2). The word "only" is correct as a statement about this route (Prop. 5b), not about $D(T_N)$. The record sentence rests on N6, a seed; it is used for the number 3 only | Prop. 5 |
| 6 | not a statement as written: "the full conjecture" has no exact form in K-02. What remains is derived: if $H(t)$ or $H'(t)$ holds with threshold $m_0$, then $t(m)\le m+\lceil\log m\rceil$ for every $m\ge m_0$; an additive form with loss $o(m)$, for a hard $h$ and inner iterates of $h$, gives $t(m)=m-o(m)$ | Section 7 |
| 7 | correct, with the quantifiers fixed: "a hardest $h$" is not needed, any $h$ will do; the case $j\ge1$ plus $D(h)\ge t(m)$ | Lemma 7 |
| In one line | sufficiency correct; "must" correct only relative to this route; "trivial upper bound $m$" correct up to $\lceil\log m\rceil$ | Section 9 |

## 1. Definitions

### 1.1 Circuits, depth, size

A **circuit** on variables $z_1,\dots,z_n$ is a finite directed acyclic graph. Its leaves
are labelled by literals $z_i$, $\neg z_i$ or by constants $0,1$. Its other nodes are
gates $\wedge$ or $\vee$ of fan-in 2. One node is the output. Fan-out is unbounded.
**Size** is the number of gates. **Depth** is the largest number of gates on a path
from a leaf to the output. $D(f)$ is the least depth of a circuit computing $f$. This is
the convention of the opening paragraph of `e2/STATE.md`, with constants at the leaves
made explicit.

**Lemma 0 (conventions).** Let $f$ be a Boolean function.

(a) Constants at the leaves do not matter for non-constant $f$: a circuit of depth $d$
for a non-constant $f$ can be turned into one of depth $\le d$ without constant leaves.

(b) Let $D'(f)$ be the least depth of a circuit of fan-in at most 2 over
$\{\wedge,\vee,\neg\}$ whose leaves are variables and constants, every gate (NOT
included) counted. Then $D(f)\le D'(f)\le D(f)+1$.

(c) Let $D_{B_2}(f)$ be the least depth over all gates of fan-in 2, leaves variables and
constants. Then $D(f)\le 2D_{B_2}(f)$.

(d) $D(\neg f)=D(f)$. Renaming variables and adding or removing variables on which $f$
does not depend do not change $D(f)$.

*Proof.* (a) Treat gates in topological order. A gate with a constant input is replaced
by a constant ($0\wedge u$, $1\vee u$) or by its other input ($1\wedge u$, $0\vee u$).
Replacing a node by one of its inputs does not lengthen any path. At the end either the
output is a constant, so $f$ is constant, or no constant is left.
(b) Given a circuit over $\{\wedge,\vee,\neg\}$, build for each node $v$ two nodes
$v^+,v^-$ computing $v$ and $\neg v$: for a leaf $z_i$ take the literals; for
$v=a\wedge b$ take $v^+=a^+\wedge b^+$, $v^-=a^-\vee b^-$ (De Morgan); dually for
$\vee$; for $v=\neg a$ take $v^+=a^-$, $v^-=a^+$, no gate. By induction the depth of
$v^\pm$ is at most the number of $\wedge,\vee$ gates on the longest path to $v$, hence at
most the depth of $v$. So $D\le D'$. Conversely replace each leaf $\neg z_i$ by a NOT
gate on $z_i$: depth grows by at most 1.
(c) The same two-rail construction. Every function of two arguments $u,w$, and its
negation, is a constant, a literal, $\ell_1\wedge\ell_2$, $\ell_1\vee\ell_2$, or
$(\ell_1\wedge\ell_2)\vee(\ell_3\wedge\ell_4)$ with literals $\ell_i$ of $u,w$. So each
gate costs depth at most 2.
(d) Dualize a circuit for $f$: swap $\wedge$ and $\vee$, swap $z_i$ and $\neg z_i$, swap
$0$ and $1$. Same depth, computes $\neg f$. For a dummy variable: a circuit for $f$
ignores it; conversely set it to 0 (Lemma R below). $\square$

**Lemma R (restriction).** If $f'$ arises from $f$ by fixing some variables to
constants, then $D(f')\le D(f)$.

*Proof.* In a circuit for $f$ of depth $D(f)$ replace each literal of a fixed variable
by the constant it takes. Constants are allowed leaves. Depth does not grow. $\square$

**Lemma S (substitution; N4).** For $f$ on $a$ bits and $g$ on $b$ bits,
$D(f\diamond g)\le D(f)+D(g)$.

*Proof.* In a circuit for $f$ of depth $D(f)$, replace each leaf $y_i$ by a copy of a
circuit for $g$ on block $i$, and each leaf $\neg y_i$ by a copy of its dual (Lemma 0d).
$\square$

### 1.2 Composition and iterated composition

For $f\colon\{0,1\}^a\to\{0,1\}$ and $g\colon\{0,1\}^b\to\{0,1\}$,
$(f\diamond g)(x)=f(g(x_1),\dots,g(x_a))$, where $x\in\{0,1\}^{ab}$ is cut into
consecutive blocks $x_1,\dots,x_a$ of length $b$. This is N4 and K-02, 1.9 (outer
function first).

For $h_1,\dots,h_k$ on $m$ bits, define recursively $h_1\diamond\dots\diamond h_k=h_1$
if $k=1$ and $h_1\diamond(h_2\diamond\dots\diamond h_k)$ if $k\ge2$. It is a function
on $m^k$ bits. Write $h^{\diamond k}$ when all $h_i=h$; so
$h^{\diamond(j+1)}=h\diamond h^{\diamond j}$ by definition.

*Variables as words.* Index the $m^k$ variables by words $w=w_1\cdots w_k\in[m]^k$,
with position $\sum_{i=1}^k(w_i-1)m^{k-i}$. Unfolding the recursion: the complete
$m$-ary tree of height $k$ has a node for each word $u$ of length $<k$, at level
$|u|+1$; the node $u$ computes $h_{|u|+1}$ of the values of its children
$u1,\dots,um$; the leaf $w$ carries $x_w$; the output is the value at the root. This
is the tree of N7. It matches KRW, Lemma 6.1 ($f_1$ at the root; K-02, Section 4).

**Lemma A (associativity).** $(f\diamond g)\diamond u=f\diamond(g\diamond u)$ for $f,g,u$
on $a,b,c$ bits, with the variables of both sides indexed by $[a]\times[b]\times[c]$ in
lexicographic order. Hence $h^{\diamond j}\diamond h=h\diamond h^{\diamond j}
=h^{\diamond(j+1)}$.

*Proof.* Both sides map $x$ to $f\big(g(u(x_{1,1}),\dots,u(x_{1,b})),\dots,
g(u(x_{a,1}),\dots,u(x_{a,b}))\big)$, where $x_{i,j}$ is the block of length $c$ at
index $(i,j)$. The second sentence follows by induction on $j$. $\square$

### 1.3 The function $T_{m,k}$

For $m,k\ge1$ let $n(m,k)=k2^m+m^k$. For $\tau\in\{0,1\}^{2^m}$ let $h_\tau$ be the
function on $m$ bits with $h_\tau(a_1,\dots,a_m)=\tau_{\langle a\rangle}$, where
$\langle a\rangle=\sum_{j=1}^m a_j2^{m-j}$ (entries indexed from 0, $a_1$ the most
significant bit). The input of $T_{m,k}$ is $z=(\tau_1,\dots,\tau_k,x)$ with
$\tau_i\in\{0,1\}^{2^m}$ at positions $(i-1)2^m,\dots,i2^m-1$ and $x\in\{0,1\}^{m^k}$
at positions $k2^m,\dots,n(m,k)-1$ (positions from 0; $x_w$ at
$k2^m+\sum_i(w_i-1)m^{k-i}$). Then
$$T_{m,k}(z)=(h_{\tau_1}\diamond\dots\diamond h_{\tau_k})(x).$$
Its input length is $n(m,k)$, as N7 says. The table of level $i$ ($i=1$ the root) is
$\tau_i$.

### 1.4 The padded families

Two choices of parameters. **P1** is the seed's; **P2** is the one I recommend.

- **P1** (N7, claim 3). For $N\ge16$: $m_1(N)=\lfloor\ell-\lambda\rfloor$,
  $k_1(N)=\lfloor\ell/\lambda\rfloor-1$.
- **P2**. For $N\ge128$: $L=\lfloor\log N\rfloor$, $\Lambda=\lceil\log L\rceil$,
  $m_2(N)=L-\Lambda$, $k_2(N)=\max\{j\ge0: m_2^j\le2^{L-1}\}$.

For $P\in\{\mathrm{P1},\mathrm{P2}\}$ and $N$ in its range, with $m,k$ its parameters,
$T^P_N\colon\{0,1\}^N\to\{0,1\}$ is $T^P_N(z)=T_{m,k}(z_0,\dots,z_{n(m,k)-1})$: the
last $N-n(m,k)$ bits are ignored. By Lemmas P1 and P2 below, $n(m,k)\le N$ in the
range. Below the range, $T^P_N\equiv0$. The language is
$T^P=\{z\in\{0,1\}^*: T^P_{|z|}(z)=1\}$. Write $T_N=T^{\mathrm{P2}}_N$ and
$T=T^{\mathrm{P2}}$.

### 1.5 The hypotheses

$t\colon\mathbb N\to\mathbb N$ is arbitrary unless a condition is stated. The proofs of
Sections 4 to 6 need no monotonicity of $t$. Only the displayed form with
$t(\lceil\ell-\lambda-1\rceil)$ in Prop. 3 needs $t$ non-decreasing.

- **$H(t)$** (N7): there is $m_0$ such that for every $m\ge m_0$ there is
  $h\colon\{0,1\}^m\to\{0,1\}$ with $D(h^{\diamond k})\ge k\,t(m)$ for every $k\ge1$.
- **$H'(t)$**: there is $m_0$ such that for every $m\ge m_0$ and every $k\ge1$ there are
  $h_1,\dots,h_k$ on $m$ bits with $D(h_1\diamond\dots\diamond h_k)\ge k\,t(m)$.

$H(t)$ implies $H'(t)$ (take $h_i=h$). Everything in Sections 4 to 6 uses only $H'(t)$.
The $k$ tables of $T_{m,k}$ are what make $H'$ enough; with one table for all levels (as
in the functions that the scout's note records from Meir 2020, Mihajlin and Smal, and
Barak and others; that note passed its third audit) one needs $H(t)$.

### 1.6 Classes

Following N1 (a seed, used here only as notation). $\mathsf{NC}^1/\mathrm{poly}$: languages
$A$ with $c$ and circuits $C_N$ for $A\cap\{0,1\}^N$ of size $\le N^c$ and depth
$\le c\log N$ for all $N\ge2$, in any of the conventions of Lemma 0. The class is the
same in all of them: depth by Lemma 0, which changes $c\log N$ into at most
$2c\log N+1$; size because a circuit of depth $d$ has at most $2^d-1$ gates on which
the output depends (fan-in at most 2; delete the other gates), so depth
$\le2c\log N+1$ gives size $\le2N^{2c}$. Logspace-uniform $\mathsf{NC}^2$: the same with depth
$\le c\log^2N$, and a deterministic Turing machine that on input $1^N$ writes a
description of $C_N$ (the list of gates with their type and inputs) in space
$O(\log N)$. DLOGTIME-uniformity is not treated here.

## 2. Claim 1: circuits for $T_{m,k}$

**Lemma 1.** For all $m\ge2$, $k\ge1$, with $n=n(m,k)$, in the convention of 1.1:

(A) $T_{m,k}$ has a circuit of size $6(2^m-1)\frac{m^k-1}{m-1}\le\frac{3n^2}{2k}$ and
depth $2km$;

(B) $T_{m,k}$ has a circuit of size $(2^m(m+3)-2)\frac{m^k-1}{m-1}\le\frac{5n^2}{4k}$ and
depth $k\,(m+1+\lceil\log m\rceil)$.

*Proof.* For a tree node $u$ (1.2) let $\mathrm{val}(u)$ be its value under $z$: $x_w$ at
a leaf $w$, and $h_{\tau_i}(\mathrm{val}(u1),\dots,\mathrm{val}(um))$ at a node of
level $i$. By induction from the leaves, the node $u$ of level $i$ computes
$(h_{\tau_i}\diamond\dots\diamond h_{\tau_k})$ on the block of $x$ with prefix $u$; so
$\mathrm{val}(\text{root})=T_{m,k}(z)$. The circuit has, for every inner node $u$, two
outputs $u^+=\mathrm{val}(u)$ and $u^-=\neg\mathrm{val}(u)$; at a leaf these are the
literals $x_w,\neg x_w$. Write $a_j=\mathrm{val}(uj)$, and $\tau=\tau_i$.

(A) The selector $\mathrm{SEL}_m(\tau;a)=\tau_{\langle a\rangle}$ satisfies
$\mathrm{SEL}_m(\tau;a)=(a_1\wedge\mathrm{SEL}_{m-1}(\tau^{1};a_2..a_m))\vee
(\neg a_1\wedge\mathrm{SEL}_{m-1}(\tau^{0};a_2..a_m))$, with $\tau^c$ the half of $\tau$
whose index has first bit $c$, and $\mathrm{SEL}_0(\tau;)=\tau_0$. Unfolded, this is a
tree with $2^m-1$ inner nodes of 3 gates each: $3(2^m-1)$ gates. Its leaves are the
literals $\tau_b$; it uses $a_j$ and $\neg a_j$, available as $(uj)^\pm$. The negative
rail is the same tree with leaves $\neg\tau_b$, since
$\neg\tau_{\langle a\rangle}=(\neg\tau)_{\langle a\rangle}$. In the unfolded tree, $a_j$
enters at distance $2j$ from the output and the table literals at distance $2m$. So if
all $a_j^\pm$ have depth $d$, the outputs have depth $d+2m$. The leaves have depth 0, so
by induction the nodes of level $i$ have depth $2m(k-i+1)$, and the root $2km$. There
are $\sum_{i=1}^km^{i-1}=\frac{m^k-1}{m-1}$ inner nodes and two rails each.

(B) For $b\in\{0,1\}^m$ let $E_b=\bigwedge_{j=1}^m\ell_j$ with $\ell_j=(uj)^+$ if
$b_j=1$ and $(uj)^-$ if $b_j=0$, a balanced tree of $m-1$ gates and depth
$\lceil\log m\rceil$. Exactly one $E_b$ is 1, namely $b=a$. So
$u^+=\bigvee_b(\tau_{\langle b\rangle}\wedge E_b)$ and
$u^-=\bigvee_b(\neg\tau_{\langle b\rangle}\wedge E_b)$, two balanced trees of
$2^m-1$ gates and depth $m$ over $2\cdot2^m$ gates $\wedge$. The $E_b$ are shared by the
rails. Gates per node: $2^m(m-1)+2^{m+1}+2(2^m-1)=2^m(m+3)-2$. Depth per level:
$\lceil\log m\rceil+1+m$.

Size bounds. For $m\ge2$: $\frac{m^k-1}{m-1}\le\frac{m}{m-1}m^{k-1}\le2m^{k-1}$, and
$k2^m\cdot m^k\le n^2/4$ (product of two numbers with sum $n$). (A):
$6\cdot2^m\cdot2m^{k-1}=\frac{12}{km}(k2^m)(m^k)\le\frac{3n^2}{km}\le\frac{3n^2}{2k}$.
(B): $m+3\le\frac52m$, so the size is at most $\frac52m2^m\cdot2m^{k-1}
=\frac5k(k2^m)(m^k)\le\frac{5n^2}{4k}$. $\square$

*Computed.* `checks/K-04_circuit.py` builds both circuits for eleven pairs $(m,k)$ with
$2\le m\le5$, $1\le k\le4$. It checks that they compute $T_{m,k}$ (exhaustively for
$n\le16$, else on 3000 random inputs), that size and depth equal the closed forms, and
the size bounds. Log: `checks/K-04_circuit.log`, all assertions hold.

**Corollary 1.** For every $N$ in the range of P1 or P2, $T^P_N$ has a circuit of size
$\le\frac32N^2$ and depth $\le\log^2N$. Below the range, a circuit with one constant
leaf.

*Proof.* Lemma 1A with $n(m,k)\le N$ (Lemmas P1, P2). Depth $2km$: under P1,
$2km\le2\frac{\ell}{\lambda}\ell\le\ell^2$ since $\lambda\ge2$; under P2,
$k\le\frac{L-1}{\log m}$ (from $m^k\le2^{L-1}$) and $m\le L$, so
$2km\le\frac{2L^2}{\log m}\le L^2$ since $m\ge4$. $\square$

**Lemma 1U (uniformity; derived, sketch).** There is a deterministic Turing machine that
on input $1^N$ writes the gate list of the circuit of Corollary 1 for $T_N$ (parameters
P2, construction A) in space $O(\log N)$.

*Argument.* (i) $L$ is the length of the binary numeral of $N$ minus 1; $\Lambda$ and
$m_2$ follow. $k_2$: multiply a running product by $m_2$ while it stays $\le2^{L-1}$;
the product has at most $L$ bits. (ii) Name a gate by $(i,p,r,q,s)$: level $i\le k$,
node number $p<m^{i-1}$, rail $r\in\{+,-\}$, heap number $q<2^m-1$ of the mux-tree node,
slot $s$ (two $\wedge$, one $\vee$). Each field is at most $N$, so a name has
$O(\log N)$ bits. (iii) The inputs of a gate are computed by additions,
multiplications and comparisons of $O(\log N)$-bit numbers: the heap children of $q$
are $2q+1$ (first bit 0) and $2q+2$; a heap position $q'\ge2^m-1$ is the table literal
$b=q'-(2^m-1)$ of level $i$, at input position $(i-1)2^m+b$; the heap node at depth
$j-1$ reads child $j$ of node $p$, which is node $pm+j-1$ of level $i+1$, or the input
$x$ at position $k2^m+pm+j-1$ when $i=k$. (iv) The machine loops over all names. The
machine is described, not written out. **Not verified** in the sense of a written
machine; an auditor should check (iii) against the construction of Lemma 1A.

**Remark (claim 1: the family indexed by $(m,k)$; derived, sketch).** Steps (ii) to
(iv) do not use P2. Given $m\ge2$ and $k\ge1$ in unary instead of $1^N$, skip step
(i); the same machine writes the circuit of Lemma 1A for $T_{m,k}$ in space
$O(\log n(m,k))$. This space is logarithmic in the input length $n(m,k)$ of $T_{m,k}$.
It is not logarithmic in the length of the machine's input $(1^m,1^k)$, about $m+k$:
$\log n(m,k)\ge\max(m,k\log m)$. It is not uniformity in the sense of 1.6, whose
machine gets $1^N$; it is the analogue for a family indexed by $(m,k)$, with space
measured in the circuit's input length. So the uniformity of claim 1, in this sense,
does not depend on the padding.

**The seed's parameters P1 and uniformity.** $m_1(N)$ is the largest $m$ with
$N^{2^m}\le2^N$, an integer comparison that a machine can make in time polynomial in
$N$. $k_1(N)+1$ is the largest $j$ with $(\log N)^j\le N$. For $N$ not a power of 2
this compares a power of the irrational number $\log N$ with $N$ ($\log N=p/q$ would
give $N^q=2^p$). Deciding it needs $\log N$ to a precision that depends on how close
$(\log N)^j$ comes to $N$, and I have no bound on that. I found no
argument that this comparison, hence $k_1(N)$, is computable in time polynomial in $N$
(I did not search the literature for one). So for P1 the claim "in uniform
$\mathsf{NC}^2$" (claim 4), about the padded family indexed by $N$, is **not established
here**. Claim 1's "uniform", in the sense of the remark above, is not affected. P2 avoids the question. The non-uniform statements do not depend on it.

$T\in\mathsf P$ also directly: compute $L,\Lambda,m,k$ as in (i), then evaluate the tree
bottom-up, $\frac{m^k-1}{m-1}\le N$ table lookups.

## 3. Claim 2: fixing the tables

**Lemma 2.** For all $m,k\ge1$ and all $h_1,\dots,h_k$ on $m$ bits,
$D(T_{m,k})\ge D(h_1\diamond\dots\diamond h_k)$. For every $N$ in the range of $P$,
with $m,k$ its parameters, $D(T^P_N)\ge D(h_1\diamond\dots\diamond h_k)$.

*Proof.* Fix $\tau_i$ to the table of $h_i$ and, for $T^P_N$, the ignored bits to 0. By
1.3 the restricted function is $h_1\diamond\dots\diamond h_k$, on the variables $x_w$.
Lemma R, with Lemma 0d for the renaming. $\square$

Lemma 2 is non-uniform in the strongest sense: for each $N$ a different, non-explicit
restriction may be used. The lower bounds below are therefore against non-uniform
circuits, of any size.

## 4. Claim 3: the parameters, the padding, the bound

### 4.1 The parameter lemmas (purely arithmetic; for formalization)

**Lemma P1 (seed's choice).** Let $N\ge16$ be an integer, $\ell=\log N$,
$\lambda=\log\ell$ (real), $m=\lfloor\ell-\lambda\rfloor$, $k=\lfloor\ell/\lambda\rfloor-1$.
Then:
1. $m\ge2$ and $k\ge1$;
2. $2^m\le N/\ell$ and $m^k\le N/\ell$;
3. $k2^m+m^k\le N/\lambda+N/\ell\le\frac34N$;
4. $k\ge\frac{\ell}{\lambda}-2=\frac{\ell}{\lambda}\big(1-\frac{2\lambda}{\ell}\big)$;
5. $m\ge\ell-\lambda-1$, hence $m\ge\lceil\ell-\lambda-1\rceil$;
6. (K1) if $N\ge256$: $k\log m\ge\ell-2\lambda-3$.

*Proof.* $N\ge16$ gives $\ell\ge4$, $\lambda\ge2$. (1) $\ell-\lambda\ge2$ since
$x-\log x$ is increasing for $x\ge2$ and equals 2 at $x=4$; $\ell/\lambda\ge2$ since
$x/\log x$ is increasing for $x\ge e$ and equals 2 at $x=4$. (2)
$2^m\le2^{\ell-\lambda}=N/\ell$. Since $0\le m\le\ell$ and $k\le\ell/\lambda-1$:
$m^k\le\ell^k\le\ell^{\ell/\lambda-1}=2^{\lambda(\ell/\lambda-1)}=2^{\ell-\lambda}=N/\ell$.
(3) $k2^m\le\frac{\ell}{\lambda}\cdot\frac N\ell=\frac N\lambda$; add (2); use
$\lambda\ge2$, $\ell\ge4$. (4), (5): $\lfloor y\rfloor>y-1$; and an integer $>y-1$ is
$\ge\lceil y-1\rceil$. (6) $N\ge256$ gives $\ell\ge8$, $\lambda\ge3$. Put
$\varepsilon=\frac{\lambda+1}{\ell}$; $\varepsilon\le\frac12$ (equality at $\ell=8$, and
$\ell/2-\log\ell-1$ is increasing for $\ell\ge3$). By (5),
$\log m\ge\log(\ell-\lambda-1)=\lambda+\log(1-\varepsilon)\ge\lambda-2\varepsilon$,
since $\log(1-\varepsilon)\ge-2\varepsilon$ on $[0,\frac12]$ (concave, equal at the
ends). Both $k\ge\frac\ell\lambda-2\ge0$ and $\log m\ge\lambda-2\varepsilon\ge0$, so
$k\log m\ge(\frac\ell\lambda-2)(\lambda-2\varepsilon)=\ell-2\lambda
-\frac{2(\lambda+1)}{\lambda}+4\varepsilon\ge\ell-2\lambda-3$. $\square$

**Lemma P2 (integer choice).** Let $N\ge128$ be an integer, $L=\lfloor\log N\rfloor$,
$\Lambda=\lceil\log L\rceil$, $m=L-\Lambda$, $k=\max\{j\ge0:m^j\le2^{L-1}\}$. Then:
1. $m\ge4$ and $k\ge1$;
2. $2^m\le N/L$, $m^k\le2^{L-1}\le N/2$, $k2^m\le N/2$, so $k2^m+m^k\le N$;
3. (K2) $k\log m>L-1-\log L>\ell-\lambda-2$;
4. $k>\frac{L-1}{\log L}-1>\frac{\ell-2}{\lambda}-1$, and $m\ge\ell-\lambda-2$.

*Proof.* $L\ge7$, $\Lambda\ge3$. (1) $L-\lceil\log L\rceil$ is non-decreasing in $L$
and equals 4 at $L=7$. $m\le L\le2^{L-1}$, so $k\ge1$. (2) $2^m=2^L/2^\Lambda\le N/L$
since $2^L\le N$ and $2^\Lambda\ge L$. $m^k\le2^{L-1}$ by definition. From
$m^k\le2^{L-1}$, $k\le\frac{L-1}{\log m}\le\frac{L-1}{2}$, so
$k2^m\le\frac{L-1}2\cdot\frac NL\le\frac N2$. (3) By maximality $m^{k+1}>2^{L-1}$, so
$(k+1)\log m>L-1$ and $k\log m>L-1-\log m\ge L-1-\log L$. Then $L>\ell-1$ and
$\log L\le\lambda$. (4) From (3) and $\log m\le\log L$:
$k>\frac{L-1}{\log m}-1\ge\frac{L-1}{\log L}-1$; then $L-1>\ell-2$, $\log L\le\lambda$.
$m=L-\Lambda>(\ell-1)-(\log L+1)\ge\ell-\lambda-2$. $\square$

*Computed.* `checks/K-04_parameters.py` (version 2, run 221) checks every inequality of
Lemma P1 (items 1 to 6, both inequalities of item 3, and their composite
$4(k2^m+m^k)\le3N$ in exact integers) for all $16\le N\le2^{18}$, every
inequality of Lemma P2 (items 1 to 4, both inequalities of items 3 and 4, and the
natural-number forms below) for all $128\le N\le2^{18}$, and both for
$N=2^j-1,2^j,2^j+1$ ($8\le j\le1200$) and 3000 random $N$ of up to 1200 bits. Real
floors are computed with $0.302\,b+80$ digits for $N$ of $b$ bits; the script asserts a
distance $>10^{-(0.302b+40)}$ from the nearest integer, except for $N=2^{2^b}$, where
it computes them exactly. Each real inequality is rewritten with both sides of size
$O(\log N)$ or $O(1)$ (for example $2^m\le N/\ell$ as $m\le\ell-\lambda$) and is
accepted only if the computed margin exceeds that tolerance, or, when the margin lies
within it, by an exact integer comparison (cases $N=2^a$); otherwise the script stops.
No tolerance is granted in the permissive direction. Log: `checks/K-04_parameters.log`,
all assertions hold, 29 s. The log also shows that P1 degenerates below 16 ($k=0$ for
$5\le N\le15$), and that P2 has $m=1$ for $N<16$. (Version 1, run 206, checked fewer
inequalities and allowed the tolerance in the permissive direction: audit m3. Before
version 1, a draft at a fixed 80 digits stopped at $N=2^{256}-1$, where $\ell-\lambda$
lies within about $10^{-77}$ of 248.)

**Which items are statements about natural numbers.** P1: $m$ and $k$ are defined with
real logarithms and floors. Once $m,k$ are given, item 1 and the composite of item 3,
$k2^m+m^k\le\frac34N$ (that is, $4(k2^m+m^k)\le3N$; a consequence of the two
inequalities of item 3), are statements about natural numbers. Items 2, 4, 5, 6 and
both inequalities of item 3 ($k2^m+m^k\le N/\lambda+N/\ell$ and
$N/\lambda+N/\ell\le\frac34N$) use the real numbers $\ell,\lambda$, and item 6 also
$\log m$. P2: $L,\Lambda,m,k$ are defined in natural numbers (`Nat.log 2`,
`Nat.clog 2`, a maximum). Items 1 and 2 are statements about natural numbers. In item
3 the first inequality, $k\log m>L-1-\log L$, is equivalent to the natural-number
statement $m^kL>2^{L-1}$; the second inequality uses $\ell,\lambda$. In item 4 the
first inequality, $k>\frac{L-1}{\log L}-1$, is equivalent to $L^{k+1}>2^{L-1}$; the
second inequality and $m\ge\ell-\lambda-2$ use $\ell,\lambda$. Both natural-number
forms follow from $m^{k+1}>2^{L-1}$ (maximality of $k$) and $m\le L$:
$m^kL\ge m^{k+1}>2^{L-1}$ and $L^{k+1}\ge m^{k+1}>2^{L-1}$.

For formalization, the definitions of P2 use only `Nat.log 2`, `Nat.clog 2` and a
maximum over natural numbers, and its items 1, 2 and the first inequalities of items 3
and 4 have the natural-number forms above. P1 needs real logarithms and floors
throughout.

### 4.2 The bound

**Proposition 3.** Assume $H'(t)$ with threshold $m_0$.

(a) (P1) For every $N\ge16$ with $m_1(N)\ge m_0$:
$$D(T^{\mathrm{P1}}_N)\ \ge\ k_1(N)\,t(m_1(N))\ \ge\
\Big(1-\frac{2\log\log N}{\log N}\Big)\frac{\log N}{\log\log N}\;t(m_1(N)).$$
If moreover $t$ is non-decreasing, $t(m_1(N))\ge t(\lceil\log N-\log\log N-1\rceil)$.

(b) (P2) For every $N\ge128$ with $m_2(N)\ge m_0$:
$D(T_N)\ge k_2(N)\,t(m_2(N))$ with $k_2(N)>\frac{\log N-2}{\log\log N}-1$.

In both cases $m(N)\ge\log N-\log\log N-2$, so $m(N)\ge m_0$ for all large $N$.

*Proof.* $H'(t)$ at $m=m(N)$, $k=k(N)$ gives $h_1,\dots,h_k$ with
$D(h_1\diamond\dots\diamond h_k)\ge k\,t(m)$. Lemma 2. Then Lemma P1 (4), (5), resp.
Lemma P2 (4). $\square$

*Against the seed.* N7 writes $t(\log N-\log\log N-1)$. That argument is not an integer,
so for $t\colon\mathbb N\to\mathbb N$ it is undefined. Corrected: $t(m_1(N))$, or, for
non-decreasing $t$, $t(\lceil\log N-\log\log N-1\rceil)$. "For large $N$" is $N\ge16$ with $m_1(N)\ge m_0$.
The $o(1)$ is $\frac{2\log\log N}{\log N}$. With these readings claim 3 holds.

## 5. Claim 4: the passage to $\omega(\log N)$

**Theorem 4.** Assume $H'(t)$ and $t(m)/\log m\to\infty$ as $m\to\infty$. Then
$D(T_N)/\log N\to\infty$, and the same for $T^{\mathrm{P1}}_N$. Hence:
1. $T\notin\mathsf{NC}^1/\mathrm{poly}$ and $T^{\mathrm{P1}}\notin\mathsf{NC}^1/\mathrm{poly}$,
   in every convention of Lemma 0; indeed no circuits of depth $O(\log N)$, of any
   size, compute them;
2. $T$ is in logspace-uniform $\mathsf{NC}^2$ (Corollary 1, Lemma 1U; Lemma 1U is a
   sketch) and in $\mathsf P$ (direct algorithm, Section 2);
3. so $\mathsf P\not\subseteq\mathsf{NC}^1/\mathrm{poly}$.

*Proof.* Let $C>0$. There is $m_C$ with $t(m)\ge C\log m$ for $m\ge m_C$. By Prop. 5a
below, for all large $N$, $D(T_N)\ge C(\ell-\lambda-2)\ge\frac C2\ell$. As $C$ is
arbitrary, $D(T_N)/\ell\to\infty$. Same for P1 with (K1). If $T$ had circuits of depth
$\le c\log N$ in one of the conventions of Lemma 0, then $D(T_N)\le2c\log N+1$, a
contradiction for large $N$. $\square$

*Against the seed.* The lower bound and "$\notin\mathsf{NC}^1/\mathrm{poly}$" hold for
the seed's family. "In uniform $\mathsf{NC}^2$" is argued here only for $T$ (P2), in
the logspace sense, by a sketch. DLOGTIME-uniformity is not treated.

## 6. Claim 5: a gain of $C\log m$ per level

**Proposition 5.** Let $C>0$.

(a) If $H'(t)$ holds with threshold $m_0$ and $t(m)\ge C\log m$ for all $m\ge m_C$, then
$D(T_N)\ge C(\log N-\log\log N-2)$ for every $N\ge128$ with
$m_2(N)\ge\max(m_0,m_C)$; and $D(T^{\mathrm{P1}}_N)\ge C(\log N-2\log\log N-3)$ for every
$N\ge256$ with $m_1(N)\ge\max(m_0,m_C)$. (Here $m_C$ is a threshold for $t$; $m_1(N)$,
$m_2(N)$ are the parameters of P1, P2.)

(b) (The ceiling of the route.) If $t(m)\le C\log m$ for all $m\ge2$, then for all
$m\ge2$, $k\ge1$ with $n(m,k)\le N$: $k\,t(m)\le C\log N$. So the bound that Lemma 2
and $H'(t)$ give for any $T_{m,k}$ that fits into $N$ input bits is at most $C\log N$.

(c) If $C>3$ then the bound of (a) exceeds $3\log N$ for all large $N$: precisely
$C(\ell-\lambda-2)>3\ell$ iff $(C-3)\ell>C(\lambda+2)$.

*Proof.* (a) Prop. 3 and (K2): $D(T_N)\ge k\,C\log m>C(\ell-\lambda-2)$. P1: (K1).
(b) $k\,t(m)\le kC\log m=C\log m^k\le C\log N$. (c) Rearrange. $\square$

*Against the seed.* "$(C-o(1))\log N$" holds with $o(1)=\frac{C(\lambda+2)}{\ell}$ (P2) or
$\frac{C(2\lambda+3)}{\ell}$ (P1). "A polynomial bound only" is right in this sense: the
bound is $\Theta(\log N)$, which does not exclude $T\in\mathsf{NC}^1$, and (b) shows that
no other choice of $m,k$ in the family does better. It is a statement about the route,
not about $D(T_N)$. The word "polynomial" refers to formula size; the passage from depth
to formula size (balancing of formulas) is **to be sourced** and is not used.

*The record of N6.* N6 is a seed (status: to be sourced, memory; audit K-03). Of it I use
only the number 3 in "$(3-o(1))\log n$", to state (c). Whether that record is in the
same convention as $D$, and for which function, is K-03's task. Nothing argued here
rests on N6. Note also: (a) is conditional on $H'(t)$, while the record is
unconditional; "passes the record" compares a conditional bound with a proved one.

## 7. Claim 6: "the full conjecture corresponds to $t(m)=m-o(m)$"

**Which statement.** N5 writes the conjecture as "$D(f\diamond g)\approx D(f)+D(g)$ for
all $f,g$". The audited K-02 sheet (Section 2 and Section 6, N5 sentence 1) records that
the 1995 paper states no conjecture in this form. In K-02's words (Section 6): the
sentence of the paper closest to the seed is the key observation G (p. 2), in terms of
depth, with no quantifier over the functions and no measure of "close". What else it
states: Open Question 4.1 (p. 6); the belief B that $C(R_{f\diamond g})$ is related to,
or close to, $C(R_f)+C(R_g)$ (pp. 6, 11); and the hypotheses C and D of Theorems 5.1
and 5.2, which fix the error term. The scout's note (passed its third audit) records
later papers that state $D(f\diamond g)\approx D(f)+D(g)$ with "$\approx$" left vague
(Meir 2020, Conj. 1.1; Gavinsky and others 2017, Conj. 1.3 and footnote 3); Meir 2025
(p. 3) and de Rezende and others (p. 4) say that it is left vague on purpose (the
note's Sections 2.1, 2.3, 2.6, 2.7). The same note records one exact variant under
the name "KRW Conjecture": Cook, Mertz, Conj. 6.1 (cm25, p. 16; the note's Section
2.12): for large enough $n_1,n_2$, every outer $g_1$ and at least a $2/3$ fraction of
inner $g_2$, $\mathrm{depth}(g_1\circ g_2)\ge\mathrm{depth}(g_1)+\mathrm{depth}(g_2)
-O(1)$. So, in the sources read here (K-02 and the scout's note), "the full
conjecture" has no single exact statement: the 1995 paper states none, and the later
papers leave "$\approx$" vague or fix one variant (this last clause is my reading).
Claim 6 is therefore not a mathematical statement as written. What remains is the
following.

**Lemma 6.** For every $m\ge1$:

(a) every $h$ on $m$ bits has $D(h)\le m+\lceil\log m\rceil$; hence if $H(t)$ or
$H'(t)$ holds, $t(m)\le m+\lceil\log m\rceil$ for every $m\ge m_0$;

(b) some $h$ on $m$ bits has $D(h)>m-\log(1+\log(2m+2))$;

(c) let $e\colon\mathbb N\to\mathbb N$. Suppose that for every $m\ge m_0$ there is $h$ on
$m$ bits with $D(h)\ge s(m):=\lceil m-\log(1+\log(2m+2))\rceil$ and
$D(h\diamond h^{\diamond j})\ge D(h^{\diamond j})+s(m)-e(m)$ for every $j\ge1$. Then
$H(t)$ holds with $t(m)=\max(0,s(m)-e(m))$. If $e(m)=o(m)$ (that is,
$e(m)/m\to0$), then $t(m)=m-o(m)$.

*Proof.* (a) $h=\bigvee_{b:h(b)=1}E_b$ with $E_b$ the minterm of $b$ over literals: depth
$\lceil\log m\rceil+m$ (a constant $h$ has depth 0). For $H'(t)$: by Lemma S and
induction, $D(h_1\diamond\dots\diamond h_k)\le\sum_iD(h_i)\le k(m+\lceil\log m\rceil)$,
so $k\,t(m)\le k(m+\lceil\log m\rceil)$. (b) A circuit of depth $\le d$ unfolds into a
formula of depth $\le d$, which can be made a complete binary tree of depth $d$ by
replacing a leaf $u$ above depth $d$ by $u\wedge u$. Such trees number at most
$2^{2^d-1}(2m+2)^{2^d}<2^{2^d(1+\log(2m+2))}$. If $2^d(1+\log(2m+2))\le2^m$, this is
$<2^{2^m}$, so some $h$ has $D(h)>d$. Take $d=\lfloor m-\log(1+\log(2m+2))\rfloor$. If
$d<0$, which happens only for $m=1$ (there $m-\log(1+\log(2m+2))=1-\log3<0$; for $m\ge2$
the quantity is at least $2-\log(1+\log6)>0$ and increases with $m$), the claim holds
for every $h$, since $D(h)\ge0$; otherwise $d\ge0$ and the counting applies.
(c) For $m$ with $t(m)=0$, $H(t)$ asks $D(h^{\diamond k})\ge0$, which is trivial. Otherwise
$t(m)=s(m)-e(m)$, $D(h)\ge s(m)\ge t(m)$, and $D(h\diamond h^{\diamond j})\ge
D(h^{\diamond j})+t(m)$; apply Lemma 7. For $e(m)=o(m)$: $s(m)-e(m)\ge m-\log(1+\log(2m+2))-e(m)=m-o(m)$. $\square$

So: $t(m)=m-o(m)$ is the top of the possible range up to $o(m)$ (Lemma 6a), and an
additive composition bound with loss $o(m)$, for a hard outer $h$ and inner iterates of
$h$, gives it (Lemma 6c). Against K-02: hypothesis D of Theorem 5.2 ("for a random
function $f$ and for every $g$, $C(R_{f\diamond g})\ge\varepsilon C(R_f)+C(R_g)$"),
read for one $h$ that satisfies it for every $g$ (with $0<\varepsilon\le1$), gives
through Lemma 7 $H(t)$ with $t(m)=\lceil\varepsilon D(h)\rceil$, linear in $m$ for a
hard $h$, far above the threshold of Section 9.
Hypothesis C of Theorem 5.1 is multiplicative and for $f\diamond f$; iterated with
Lemma A it gives $D(f^{\diamond2^s})\ge(1+\varepsilon)^sD(f)$, which grows like
$k^{\log(1+\varepsilon)}$ in $k=2^s$, sublinearly when $\varepsilon<1$. So this
iteration does not show $H(t)$ for any $t>0$; whether hypothesis C implies some $H(t)$
is not settled here. It still gives $\omega(\log n)$ in Theorem 5.1, because there
$D(f)=\Omega(\log n)$ and $k^{\log(1+\varepsilon)}\to\infty$: the average gain per
level is still $\omega(\log m)$ (Section 9), but not uniformly in $k$. (These two
readings are mine; K-02 records the hypotheses, not these consequences. That
$D=C(R_\cdot)$ is Theorem 2.2 of KRW as K-02 records it, cited there from Karchmer and
Wigderson and not checked against that source.)

## 8. Claim 7: the induction

**Lemma 7.** Let $m\ge1$, $h$ on $m$ bits, $s\in\mathbb N$, $K\ge1$. If $D(h)\ge s$ and
$D(h\diamond h^{\diamond j})\ge D(h^{\diamond j})+s$ for every $j$ with $1\le j\le K-1$,
then $D(h^{\diamond k})\ge ks$ for $1\le k\le K$.

Consequently: if for every $m\ge m_0$ there is $h$ on $m$ bits with $D(h)\ge t(m)$ and
$D(h\diamond h^{\diamond j})\ge D(h^{\diamond j})+t(m)$ for all $j\ge1$, then $H(t)$
holds.

*Proof.* $k=1$: the first hypothesis. $k\to k+1\le K$: $h^{\diamond(k+1)}
=h\diamond h^{\diamond k}$ (1.2), so $D(h^{\diamond(k+1)})\ge D(h^{\diamond k})+s
\ge(k+1)s$. $\square$

*Against the seed.* N7 says "for a hardest $h$ on $m$ bits". The lemma needs no
hardness; any $h$ with the two properties will do, chosen for each $m\ge m_0$. The first
hypothesis is the case $j=0$ of the second if $h^{\diamond0}$ is read as the identity on
one bit ($h\diamond\mathrm{id}=h$, $D(\mathrm{id})=0$). By Lemma A,
$h\diamond h^{\diamond j}=h^{\diamond j}\diamond h$: for iterates of one $h$, the
hypothesis "add $h$ on top" and the hypothesis "add $h$ at the bottom" are the same
statement. The variant with distinct functions per level gives $H'(t)$ the same way:
if $D(h_i\diamond g_{i+1})\ge D(g_{i+1})+t(m)$ with $g_i=h_i\diamond\dots\diamond h_k$,
and $D(h_k)\ge t(m)$. This is the shape of the proof of KRW Theorem 5.2 as K-02 records
it.

## 9. The threshold

**Statement (derived).** Convention: $D$ of 1.1 (fan-in 2, $\wedge,\vee$, negations at
the leaves; by Lemma 0 within $+1$ of the depth with NOT gates counted, and within a
factor 2 of the depth over all binary gates). Problem: $T=T^{\mathrm{P2}}$, in
logspace-uniform $\mathsf{NC}^2$ (Lemma 1U, a sketch), size $\le\frac32N^2$, depth
$\le\log^2N$. Lower bounds: non-uniform, any size. Let $t\colon\mathbb N\to\mathbb N$
satisfy $H'(t)$ with threshold $m_0$.

1. If $t(m)/\log m\to\infty$, then $D(T_N)=\omega(\log N)$, so
   $T\in\mathsf P\setminus\mathsf{NC}^1/\mathrm{poly}$ (Theorem 4).
2. If $t(m)\ge C\log m$ for all $m\ge m_C$, then $D(T_N)\ge C(\log N-\log\log N-2)$ for
   every $N\ge128$ with $m_2(N)\ge\max(m_0,m_C)$, hence for all large $N$ (Prop. 5a).
   If $t(m)\le C\log m$ for all $m\ge2$, no $T_{m,k}$ with $m\ge2$, $k\ge1$ and
   $n(m,k)\le N$ gets a bound above $C\log N$ from $H'(t)$ (Prop. 5b). So a per-level
   gain $\Theta(\log m)$ gives $\Theta(\log N)$ through this route, nothing more.
3. $t(m)\le m+\lceil\log m\rceil$ for every $m\ge m_0$ (Lemma 6a). Below $m_0$,
   $H'(t)$ puts no bound on $t$.

**Against "In one line" of N7.** "Each composition with a hard function of $m$ bits must
cost $\omega(\log m)$ in depth": sufficiency is item 1. "Must" holds relative to this
route (item 2), in an averaged sense: write
$D(h_1\diamond\dots\diamond h_k)=\sum_{i=1}^k\delta_i$ with
$\delta_i=D(g_i)-D(g_{i+1})$, $g_i=h_i\diamond\dots\diamond h_k$, $g_{k+1}$ the identity
on one bit. Under P2, for every $N\ge128$, $\ell-\lambda-2<k\log m\le\ell$ (Lemma P2). So the restriction
bound of Lemma 2 is $\omega(\log N)$ iff $\frac1k\sum_i\delta_i=\omega(\log m)$. A
hypothesis that grants this average but not each level, such as hypothesis C of KRW
(Section 7), may also give $D(T_N)=\omega(\log N)$; this is **not argued** here (for
hypothesis C one must, for example, handle $k_2(N)$ not a power of 2, say by dictator
tables at the extra levels; not checked). It is not shown that a separation needs it by any other route;
in particular $D(T_N)$ may exceed every restriction bound. "The
trivial upper bound is $m$": every $h$ on $m$ bits has $D(h)\le m+\lceil\log m\rceil$,
for every $m\ge1$ (Lemma 6a, DNF), hence item 3; a sharper upper
bound for the hardest function is to be sourced. "A cost of $C\log m$ gives only a
polynomial": item 2, as depth $(C-o(1))\log N$; the formula-size reading is not made
here.

## 10. Comparison with K-02 (Karchmer, Raz, Wigderson 1995)

Status of what is taken from K-02: sourced, audited, author copy of the journal version.
The second column is the verdict of K-02, Section 5. K-02 says that these verdicts are
its scout's comparison and that the paper makes none of them. The third column gives
only what the K-02 sheet records, with its section. A reading of mine is marked "my
reading"; a scout's remark inside K-02 is marked "K-02's reading".

| N7 part (here) | K-02's verdict | What K-02 records; my readings marked |
| --- | --- | --- |
| Definitions, $T_{m,k}$ (Section 1) | close | $f_1\diamond\dots\diamond f_k$ with $f_1$ at the root: Lemma 6.1 (p. 8) and the proof of Thm 5.2 (p. 8). Tables as input: one sentence on p. 8 (Section 5) and one on p. 12 (proof of Thm 8.6, monotone case); no named function, no input length (K-02, Sections 3 to 5). K-02's reading: the paper's $n$ counts composition variables only. My reading: the encoding of 1.3 and the padding of 1.4 are not among what K-02 records |
| $H(t)$, $H'(t)$ (1.5) | close, in direct-sum form | Hypothesis C of Thm 5.1 (p. 7): for some $1\ge\varepsilon>0$, every $f$ has $C(R_{f\diamond f})\ge(1+\varepsilon)C(R_f)$ (K-02, Section 2, form C; Section 3). Hypothesis D of Thm 5.2 (p. 8): for a random $f$ and every $g$, $C(R_{f\diamond g})\ge\varepsilon C(R_f)+C(R_g)$ (K-02, Section 2, form D; Section 3). Plan of Section 9 (form E, pp. 12 to 13): a hard $f\in B_n$ with $C(R_f^{(k)})=\omega(k\log n)$; the limit variable is not stated in the source (K-02, Section 2, form E). K-02's reading: a per-copy cost $\omega(\log(\text{arity}))$ for the direct sum, if the limit is in $n$; the composition version is not stated (K-02, Section 5, row $H(t)$). My reading: neither C nor D is a lower bound on $D(h^{\diamond k})$ with a general rate $t$ (Section 7) |
| 1 (Lemma 1, Lemma 1U) | close | "readily seen to be in $\mathsf{NC}^2$" (p. 7), "in $\mathsf{NC}^2$" (p. 8), "uniform $\mathsf{NC}^2$" (p. 8). K-02, Section 3: no construction and no size bound; the upper-bound row gives size and depth "not stated in the source beyond membership in $\mathsf{NC}^2$" and uniformity "uniform, by the remark on p. 8 only". K-02, Section 5: no size, no depth in $k,m$, no selector construction. K-02 does not record whether the paper names a uniformity notion |
| 2 (Lemma 2) | not stated | K-02, Section 5: implicit in the remark of p. 8 |
| 3 (Lemmas P1, P2, Prop. 3) | close | Same $k=\log n/\log\log n$ and arity $\log n$ (Thms 5.1, 5.2). No padding; integrality not addressed; $n$ counts composition variables only. The bound is given only for hypotheses C and D: $\Omega(\log^{1+\varepsilon'}n/\log\log n)$ and $\Omega(\log^2n/\log\log n)$ (K-02, Sections 3, 5) |
| 4 (Theorem 4) | close | The conclusion "non-uniform $\mathsf{NC}^1$ against uniform $\mathsf{NC}^2$" is the remark on p. 8. Thms 5.1 and 5.2 use hypotheses C and D, not a general $t$; not stated as a theorem with a general $t$ (K-02, Sections 3, 5). K-02's reading on form E: as in the row on $H(t)$. K-02 records the uniformity as "uniform, by the remark on p. 8 only" and does not record whether the paper names a uniformity notion |
| 5 (Prop. 5) | not stated | — (K-02, Section 5) |
| 6 (Lemma 6) | not stated | The paper names no "full conjecture" (K-02, Sections 5, 6). K-02's reading: in the proof of Thm 5.2, hypothesis D with $C(R_{f_i})=\Omega(\log n)$ charges $\varepsilon\,\Omega(m)$ per level, $m=\log n$ |
| 7 (Lemma 7) | close | Proof of Thm 5.2 (p. 8): the same induction, with $f=f_1$, $g=f_2\diamond\dots\diamond f_k$, distinct random $f_i$ per level, and per-level cost $\varepsilon\,C(R_{f_i})$ (K-02, Sections 3, 5). My reading: the variant of Lemma 7 with distinct functions per level (Section 8) has this shape; N7's version differs in using one $h$ and the gain $t(m)$ |
| "In one line"; threshold (Section 9) | not stated | — (K-02, Section 5; K-02 gives no reading in this row). My reading, not K-02's: K-02's reading on form E, in the row on $H(t)$ and in row 4, bears on the sufficiency half of Section 9 |

## 11. What is in print elsewhere, and the novelty protocol

**Source of this section.** Section 4 of the scout's note `notes/k/K-04-prior-art.md`,
in the state of commit `ded38f3`, the state that passed its third audit
(`ledger/2026-12-08-K-04-auditor-4.md`, verdict pass, four minor defects). The
comparison is the scout's ("Scout's comparison. Status: derived", note, Section 4); the
statements it cites are sourced there (note, Sections 1 and 2, with versions and read
depths). I did not open the sources. I add no source. Every entry below restates the
note's table, row by row, with two exceptions, both in the row of claim 1. They are
taken not from the note but from the hand-in of its third audit,
`ledger/2026-12-08-K-04-auditor-4.md`, minor defects 1 and 2 of its section "Defects
(auditors)": the ceiling in the depth of Wegener's Theorem 5.1, and the remark that
Section 9.8 of the book was not read. The note's row 1 itself writes
$\log n+\log\log n+1$, and "states neither a basis nor uniformity on pp. 76 to 78"
without that remark. This section is not used in any proof.

**The four minor defects of the third audit** (as that hand-in states them), and where
they touch this section:
1. Wegener, Theorem 5.1, p. 78: the third audit reads the page image as depth
   $\log n+\lceil\log\log n\rceil+1$; the note writes $\log n+\log\log n+1$ (ceiling
   lost in the text layer; the note marks p. 78 as text layer only). Touches the row of
   claim 1; given there below as the audit reads it.
2. Wegener, uniformity: the note's Section 3 says "not stated in the source"; it should
   say "not stated on pp. 76 to 78" (Section 9.8 of the book, "Uniform circuits", p. 292
   by its table of contents, was not read). Touches the row of claim 1, which uses
   "pp. 76 to 78".
3. Pich's depth, a scout's reading in the note's Section 2.14. Touches only the row of
   N8, which is not used here.
4. Row N8, "depth lower-bound methods" for bounds on size. Touches only the row of N8,
   which is not used here.

**Search terms**, as the note records them (its Section 0). "R1" names the six search
names of the scout's run 1: (1) the weak forms of the conjecture ("KRW conjecture"
with "weak version", "weak KRW conjecture", "suffices", "P not in NC1"); (2) truth
tables as input ("multiplexor relation", "iterated multiplexor", "tree-evaluation
function", "truth table" with "composition"); (3) iterated composition of random
functions ("composition of random functions", "depth", "log n/log log n"); (4) the
per-level threshold ("omega(log n)" per level of composition; "c log n" per level;
"3 log n" with composition; "(1+eps) log n"); (5) the oracle-gate reading; (6)
expositions. Q1 to Q12 are the scout's run-2 web queries, word for word in the note's
Section 0:
- Q1 `"iterated multiplexor" "one function per level" truth table composition depth`
- Q2 `"tree evaluation" "same function" each level truth table input circuit depth lower bound composition KRW`
- Q3 `KRW conjecture "truth tables" given as input composition "log n/log log n" levels uniform NC2`
- Q4 `"self-composition" KRW conjecture depth "f ⋄ f" iterated composition lower bound`
- Q5 `"iterated composition" "same function" depth complexity KRW weak hypothesis "P not in NC1"`
- Q6 `Karchmer Raz Wigderson "f ◇ f" OR "f composed with itself" depth "(1+epsilon)" NC1 NC2`
- Q7 `"multiplexer function" circuit size "O(2^n)" depth "O(n)" truth table selector lower bound textbook`
- Q8 `"iterated multiplexor" AC1 circuit construction size depth Edmonds Impagliazzo Rudich Sgall`
- Q9 `"tree evaluation" "NC^2" OR "SAC^1" OR "LogDCFL" circuit k-ary tree function at each node Karchmer Raz Wigderson conjecture`
- Q10 `"KRW conjecture" "ω(log n)" per composition weak version suffices P ⊄ NC1 folklore`
- Q11 `composition "c log n" per level depth only polynomial formula lower bound "KRW" "3 log n" barrier better-than-3 log n`
- Q12 `composition of parity "function not in NC" depth "d(2 log n)" gain via composition`

**Sources named** (identifiers and versions read as in the note's Section 1): KRW,
doi 10.1007/BF01206317 (K-02; journal p. 197, owner's copy, in the note); Meir 2020,
doi 10.1007/s00037-020-00194-8, read in ECCC TR19-120 revision 2; Edmonds, Impagliazzo,
Rudich, Sgall (EIRS), doi 10.1007/s00037-001-8195-x, read in the author copy of 8 Aug
2000; Gavinsky, Meir, Weinstein, Wigderson (GMWW), doi 10.1137/15M1018319, read in ECCC
TR13-190 revision 11; Mihajlin, Smal, doi 10.4230/LIPIcs.CCC.2021.38; Koroth, Meir,
doi 10.4230/LIPIcs.APPROX-RANDOM.2018.48; Meir 2025, doi 10.1137/23M158615X, read in
arXiv 2306.00615 v5; Barak, Kalai, Raz, Vadhan, Vishnoi (BKRVV), arXiv 2307.09524 v1;
Chukhin, Kulikov, Mihajlin, doi 10.4230/LIPIcs.STACS.2025.26; Cook, Mertz,
doi 10.1137/24M1690126, read in an author copy of the journal version (cm25), and
ECCC TR23-174; Wegener 1987, "The Complexity of Boolean Functions" (no DOI found;
ECCC facsimile).

| N7 part | Nearest statement in print, as the scout's note gives it | Difference (the scout's), or the protocol |
| --- | --- | --- |
| Definitions, $T_{m,k}$ | KRW Thm 5.2 with the remark after it, journal p. 197 (author copy p. 8): $k$ random $f_1,\dots,f_k$ on $\log n$ variables, $\diamond$-composed, $f_1$ at the root, each "described with only $n$ bits". EIRS p. 2: the Iterated Multiplexor with fixed tables, identical on each level, "becomes a composition". Cook, Mertz, Lemma 6.3, p. 17 (cm25): $\mathrm{TreeEval}_{2,d,h}$ with each node at height $\ell$ fixed to $f_\ell$. Mihajlin, Smal, proof of Thm 12, p. 38:5: one table per level in the input. Meir 2020, Def. A.1, p. 13, and EIRS p. 2: one table per node. Meir 2020, Eq. (2), p. 2; Mihajlin, Smal, p. 38:2; BKRVV, pp. 64 to 65: one table for all levels | KRW has $k$ per-level functions, $\diamond$, and the tables as input bits; it names no function and states no input length. EIRS and Cook, Mertz get one function per level by restriction from a table per node, so the unrestricted input holds $\Theta(m^{k-1})$ tables. Mihajlin, Smal use XOR-composition with multi-output functions. Meir 2020 Eq. (2) and the others have one table. No source states a function with exactly $k$ per-level tables as input and input length $k2^m+m^k$: no source found after a search under: R1 names 2 and 3; Q1, Q2, Q3, Q8, Q9 |
| $H(t)$ | KRW, journal p. 197: Thm 5.1 concludes about the iterate of one hardest $f$ from $C(R_{f\diamond f})\ge(1+\varepsilon)C(R_f)$ for every $f$. Meir 2020, p. 2 ($F$), and Mihajlin, Smal, p. 38:2: the iterate of one fixed function of maximal depth. BKRVV, p. 64: $D(f^{(d)})\ge\frac\varepsilon2dk$ for one random $f$. Meir 2020, App. A, p. 13: $\alpha(n)=\omega(\log n)$ and a labelling with $C\ge(d-1)\alpha(n)$. KRW form E (K-02): direct sum, $\omega(k\log n)$ | The sources state bounds on iterates of one function as consequences of a hypothesis on one composition step; none takes a lower bound on $D(h^{\diamond k})$ for all $k$, with a general rate $t$, as the hypothesis. Meir's App. A is per step, for every outer $f$, with inner functions per node. No source found for $H(t)$ as stated, after a search under: R1 names 1, 3, 4; Q4, Q5, Q6, Q10 |
| 1 (Lemma 1; uniformity, Lemma 1U, a sketch here) | One selector: Wegener 1987, Lemma 5.1, p. 77: the storage access function $\mathrm{SA}_n$ (Def. 5.1, p. 76) has a circuit of size $3n-3$ and depth $2\log n$, by the recursion (5.1), (5.2); Thm 5.1, p. 78: size $2n+O(n^{1/2})$, depth $\log n+\lceil\log\log n\rceil+1$ (the ceiling is the third audit's reading of the page image, `ledger/2026-12-08-K-04-auditor-4.md`, minor 1; the note writes $\log n+\log\log n+1$). Whole function: EIRS, p. 2 and abstract, "in $\mathsf{AC}^1$"; Meir 2020, p. 13, "in $\mathbf P$"; Mihajlin, Smal, pp. 38:2, 38:5, in $\mathbf P$; GMWW rev. 11, p. 3, polynomial time; KRW, journal p. 197, "readily seen to be in $\mathsf{NC}^2$", "uniform $\mathsf{NC}^2$"; Cook, Mertz, proof of Thm 6.5, p. 20, $\mathrm{TreeEval}_{2,d,h}\in\mathsf L$, by their Thm 6.4 (not read). One node: Meir 2020, p. 3, $C(\mathrm{MUX}_n)\le n+2$, and p. 4, $C(f\diamond\mathrm{MUX}_n)\le C(KW_f)+n+2$ | The per-node selector is in print: Wegener's $\mathrm{SA}_n$ with $n=2^m$ has size $3\cdot2^m-3$ and depth $2m$, by an explicit recursion. It is one selector; Wegener does not assemble selectors into a tree, and states neither a basis nor uniformity on pp. 76 to 78 (the book's Section 9.8 was not read: from `ledger/2026-12-08-K-04-auditor-4.md`, minor 2, not from the note). The other entries are membership statements, and for one node communication upper bounds. No source gives size $O(N^2)$ or depth $O(km)$ for the whole function, or a uniformity statement for the circuits: no source found after a search under: Q7, Q8, Q9; R1 name 2 |
| 2 (Lemma 2) | Mihajlin, Smal, p. 38:2: any formula for $h$ computes $\tilde f\diamond\cdots\diamond\tilde f$ when $f=\tilde f$ is hard-wired. EIRS, p. 2: fixing the tables turns the Iterated Multiplexor into a composition. Cook, Mertz, Lemma 6.3, p. 17. Meir 2020, p. 2 ("fix $f$") and p. 13 ($\mathit{IMUX}_{n,d}[L]$). BKRVV, p. 65; GMWW rev. 11, p. 3 | The same step, used in passing, for formulas (Mihajlin, Smal; Cook, Mertz) or circuits (EIRS). No source found that states it as a lemma with a depth convention, after a search under: R1 name 2; Q1, Q2, Q3 |
| 3 (Lemmas P1, P2, Prop. 3) | Meir 2020, App. A, p. 13: $d-1=n/\log n$, $N=\Theta(2^{2n})$, bound $(d-1)\alpha(n)$ with a general $\alpha$. Cook, Mertz, Thm 6.5, p. 20: $d=\Theta(\log n)$, $h=\Theta(\log n/\log\log n)$, $d^h2^d=n$, bound $\Omega(dh)$. Meir 2020, p. 2; EIRS, p. 2; KRW Thm 5.2. Padding: the ECCC report of Cook, Mertz, proof of Thm 2 and Thm 19, p. 15: $\mathrm{TreeEval}_{2,d,h}$ padded with $2^{(h+d)\log d}$ zeroes, the bound stated in the padded length | Meir's general-$\alpha$ bound is the nearest in form; his arity is about $\frac12\log N$, one table per node. Cook, Mertz use the same orders of arity and height, with one table per node and $\Theta$ constants. Neither gives a $(1-o(1))$ constant. In Cook, Mertz the padding serves the space bound, not the choice of $m,k$. No source found with N7's choice of $m,k$, the padding and the constant $1-o(1)$, after a search under: R1 names 2 to 4; Q1, Q2, Q3, Q9 |
| 4 (Theorem 4) | Meir 2020, Conj. 2.8 and Prop. 2.9, p. 6, proof in App. A, pp. 12 to 13: per-step gain $\omega(\log n)$, $n$ the inner arity, gives $\omega(\log N)$ and $\mathsf P\not\subseteq\mathsf{NC}^1$; Conj. 2.3 and 2.5, p. 5: $\omega(\log n)$ for $f\diamond\mathrm{MUX}_n$. Cook, Mertz, cm25 p. 20: any weakening of Conj. 6.1 that gives superlogarithmic depth for $\mathrm{TreeEval}_{2,d,h}$ suffices. KRW, journal p. 197: "a separation between non-uniform $\mathsf{NC}^1$ and uniform $\mathsf{NC}^2$". KRW form E (K-02). Meir 2025, p. 7 | Threshold of the same order, $\omega(\log(\text{arity}))$ per level, in Meir 2020. Differences: Meir's step adds inner functions at the bottom, N7 claim 7 adds $h$ at the top; Meir's hypothesis is $\forall f\,\forall n\,\exists g_1,\dots,g_m$, N7 fixes one $h$ per $m$; Meir concludes "a function in $\mathbf P$". The conclusion non-uniform $\mathsf{NC}^1$ against uniform $\mathsf{NC}^2$ is KRW's, drawn from hypotheses C and D, not from a general $t$. Meir 2020 credits the implication to KRW and folklore (p. 6). The note gives no "no source found" sentence for this row |
| 5 (Prop. 5) | EIRS, p. 2 (parity): $d$ levels of parity on $n$ bits have depth "roughly $2\log n^d=d(2\log n)$"; "to gain via composition, we need to start with a function not in $NC$". The record: Chukhin and others, p. 26:1 (Håstad, $(3-o(1))\log n$); Meir 2025, p. 5: $3.04\cdot\log n$ would not be enough for the separation; Meir 2025, p. 6; EIRS, p. 4: a loss $2^{O(d)}$ per level gives at most $\Omega(\log n\log\log n)$ | EIRS p. 2 is the arithmetic of claim 5 for one family, $C=2$, as an upper-bound remark, not the implication from a lower-bound hypothesis $t(m)\ge C\log m$. No source states that a per-level gain $C\log m$ yields $(C-o(1))\log N$ and no more, or the threshold $C>3$: no source found for those, after a search under: R1 name 4; Q10, Q11, Q12 |
| 6 (Lemma 6) | Meir 2025, Conj. 1.2, p. 3: gain $n-O(\log(m\cdot n))$. Meir 2020, Conj. 2.2, p. 5: $n-O(\log\log n)$ for $\mathrm{MUX}_n$; p. 3: $C(\mathrm{MUX}_n)\ge n-\log\log n+\Theta(1)$; p. 6: Conj. 2.8 follows from Conj. 1.1. EIRS, p. 2: random $k$-bit functions need $k-o(k)$; p. 4, Thm 1.2, for $\mathrm{UCR}_{d,k}$. GMWW rev. 11, p. 3. Cook, Mertz, Lemma 6.3: $d/2-O(1)$ per level | A per-level gain near the arity is in print as a hypothesis, with explicit error terms, and proved for the universal relation (EIRS Thm 1.2). No source found that states the correspondence in N7's terms, with $H(t)$ and $t(m)=m-o(m)$, after a search under: R1 names 1 and 4; Q10, Q11 |
| 7 (Lemma 7) | KRW Thm 5.2 proof, journal p. 197: outer random $f_1$, inner $g=f_2\diamond\dots\diamond f_k$. KRW Thm 5.1, p. 197: hypothesis on $f\diamond f$ for every $f$, applied to iterates. BKRVV, p. 64: random outer $f$, any inner $g$, applied with $g=f^{(d-1)}$. GMWW fn. 3, rev. 11 p. 2. Mihajlin, Smal, p. 38:2. Cook, Mertz, Lemma 6.3: random inner function, added at the bottom. Koroth, Meir, p. 48:5: outer random, inner arbitrary "seems farther from our reach" | KRW 5.2, BKRVV, GMWW (i) and Mihajlin, Smal use the same induction, adding the hard function at the top, with a gain $\varepsilon D(f)$ asked for every inner $g$ (or, in BKRVV, applied to the iterate of the same $f$, with the order of the quantifiers left open). KRW 5.1 restricts to $f\diamond f$ and doubles the levels per step. Cook, Mertz add at the bottom. No source states the hypothesis restricted to $g$ of the form $h^{\diamond j}$, one level at the top, additive gain $t(m)$: no source found after a search under: R1 names 1 and 3; Q4, Q5, Q6 |
| "In one line"; Section 9 | Sufficiency: Meir 2020, Conj. 2.3, 2.5, 2.8 (pp. 5, 6) with App. A; Cook, Mertz, cm25 p. 20. Trivial upper bound beside it: Meir 2020, p. 4, "the same obvious protocol", $C(f\diamond\mathrm{MUX}_n)\le C(KW_f)+n+2$. Necessity, for one family: EIRS, p. 2 (parity). Meir 2025, p. 5. EIRS, p. 4 | The sufficiency half is in print (Meir 2020), for inner additions and per-node choices. The necessity half is in print as the EIRS observation on parity, $C=2$, for one family. The trivial upper bound is printed beside the sufficiency half (Meir 2020, pp. 4 to 5). The two halves are not stated together. No source found for the dichotomy as one statement, after a search under: R1 names 1 and 4; Q10, Q11, Q12 |

## 12. Status, and what an audit must check first

| Statement | Status | Evidence |
| --- | --- | --- |
| Lemma 0, R, S, A | derived | Section 1 |
| Lemma 1 (A, B) | derived; closed forms computed for 11 pairs | Section 2; `checks/K-04_circuit.py`, `.log` |
| Corollary 1 | derived | Section 2 |
| Lemma 1U | derived, sketch; machine not written out | Section 2 |
| P1 not shown uniform | open (a gap, not a refutation) | Section 2 |
| Lemma 2 | derived | Section 3 |
| Lemmas P1, P2 | derived; computed on the ranges stated | Section 4; `checks/K-04_parameters.py`, `.log` |
| Proposition 3 | derived | Section 4 |
| Theorem 4 | derived (item 2 rests on the sketch 1U for uniformity; $T\in\mathsf P$ does not) | Section 5 |
| Proposition 5 | derived; (c) compares with N6, a seed | Section 6 |
| Lemma 6 | derived | Section 7 |
| Lemma 7 | derived | Section 8 |
| Threshold statement | derived | Section 9 |
| Section 10 | K-02's verdicts and records; my readings marked | K-02 (audited) |
| Section 11 | the scout's comparison, restated; not used in any proof | `notes/k/K-04-prior-art.md` at `ded38f3`, passed its third audit |

An audit should check first:
1. Lemma 2 with Lemma R: the restriction is the whole lower-bound side. Check that the
   restricted $T_{m,k}$ is $h_1\diamond\dots\diamond h_k$ under the encoding of 1.3.
2. Inequalities (K1), (K2) and Lemma P2 (3), (4); and the definition of $k_2$ as a
   maximum.
3. Theorem 4: the limit argument through Prop. 5a.
4. Lemma 1U: the gate naming and the input map (iii), against construction A.
5. Lemma 6b, the counting.
6. The claim that $k_1(N)$ is not shown computable in polynomial time: whether a simple
   argument exists that I missed.
