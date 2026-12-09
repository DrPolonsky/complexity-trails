# M-08. Seeds S-D and S-pad (`e2/STATE.md`, N15): constant depth and padding

Builder run 1 (run 258), 9 Dec 2026. Nothing here is audited. Every statement proved
here has the status **derived**. The two scripts of Section 8 have the status
**computed** for the cases they run. Statements about what is in print are taken from
the audited scout note `notes/m/M-08-prior-art.md` (third audit, pass,
`ledger/2026-12-09-M-08-auditor-3.md`), with its marks; I did not reread those sources.
"Scout's note, §x" names the place.

## 0. Verdicts, claim by claim

| Seed claim | Verdict | Where |
| --- | --- | --- |
| S-D (a): fan-in 2, depth $c\log n$ $\Rightarrow$ for every $r$, depth $r+1$, size $2^{O(n^{c/r})}\cdot\mathrm{poly}$ | Right as stated, for $\log=\log_2$. Exact form: depth $\le r+1$, at most $((r-1)s+1)\,2^{2^{\lceil D/r\rceil}}+1\le(rn^c+1)\,2^{2n^{c/r}}$ gates. The constant in $O$ is $2$, absolute; it is $1$ when $r\lceil D/r\rceil\le c\log_2 n$. Any basis of fan-in $\le2$ | Theorem A, Corollary A1 (Section 2) |
| S-D (b): $f\in\mathsf P$, depth-$d$ bounds $\exp(n^{\varepsilon_d})$, $d\varepsilon_d\to\infty$ $\Rightarrow f\notin\mathsf{NC}^1/\mathrm{poly}$ | Right, and more than needed. $\sup_d d\,\varepsilon_d=\infty$ suffices, with bounds for infinitely many $n$ at each $d$. "$f\in\mathsf P$" is not used in the implication | Proposition B, Corollary B2 (Section 3) |
| S-D (b), what a bounded $d\varepsilon_d$ gives | With $\sup_d(d-1)\varepsilon_d=M<\infty$ the route gives only $D(f_n)\ge(M'-o(1))\log_2 n$ for every $M'<M$. With all $(d-1)\varepsilon_d<1$ it gives nothing: parity is in $\mathsf{NC}^1/\mathrm{poly}$ and meets every such hypothesis. For $1<M<\infty$: not determined | Proposition B3, Remark B4 |
| S-D (c): best proved $\varepsilon_d=1/(d-1)$ (Håstad 1986), so $d\varepsilon_d\to1$ | Corrected. In the seed's form $\exp(n^{\varepsilon_d})$, Håstad's bound for parity gives every $\varepsilon_d<1/(d-1)$, not $\varepsilon_d=1/(d-1)$; for parity, $\varepsilon_d=1/(d-1)$ is false. Preprints of 2026 (unrefereed) give exactly $1/(d-1)$ for functions in $\mathsf P$. The limit $d\varepsilon_d\to1$ stands | Section 4 |
| S-pad: $L(A_{\mathrm{pad}},N)\le N+L(A,N^{1/C})$ | Right, for $N=n^C$. Sharper: $\max(L(A,n),N-n)\le L(A_{\mathrm{pad}},N)\le L(A,n)+N-n$ when $A_n\not\equiv0$ | Lemma P (Section 5) |
| S-pad: "a bound $N^{1+\varepsilon}$ for every $C$ is a superpolynomial bound in disguise" | Right, in this exact form: for each fixed $\varepsilon>0$, "for every $C$, $L(A_{\mathrm{pad},C},N)\ge N^{1+\varepsilon}$ i.o." is equivalent to "$A$ has no De Morgan formulas of polynomial size". The rest of the seed's sentence is a reading, not a theorem | Proposition P2 (Section 5) |

## 1. Conventions

Notation as in the opening paragraph of `e2/STATE.md`. $\log$ is $\log_2$. All circuits
and formulas are non-uniform: one object per input length $n$.

**Model F (fan-in 2; the convention of `e2/STATE.md` and of
`notes/k/K-04-composition-form.md`, Section 1.1).** A directed acyclic graph. Leaves:
the literals $x_i,\neg x_i$ and the constants $0,1$. Gates: $\wedge,\vee$ of fan-in 2.
Fan-out unbounded. Size: number of gates. Depth: the largest number of gates on a path
from a leaf to the output. $D(f)$ is the least depth.

**Model F' (any gates of fan-in at most 2).** As model F, but a gate is any Boolean
function of one or two inputs: all of $B_2$, and $\neg$ as a gate of fan-in 1. Every
gate counts in depth and in size, $\neg$ included. $D'(f)$ is the least depth. A model-F
circuit is a model-F' circuit with the same depth and size. A circuit over $B_2$ with
variables at the leaves is a model-F' circuit with the same depth and size. So
$D'(f)\le D(f)$. Conversely $D(f)\le2D'(f)+2$: replace each leaf $\neg x_i$ by a $\neg$
gate on $x_i$ (depth grows by at most 1; a $\neg$ gate is a gate of $B_2$ with a
repeated input), then apply K-04 Lemma 0 (c) (proved; ruling
`ledger/2026-12-09-K-04-chair-2.md`): $D\le2D_{B_2}$, where $D_{B_2}$ is the least depth
over $B_2$ with variables and constants at the leaves. I state Theorem A for model F',
so it covers each of these conventions directly, and the comparison is not used in its
proof.

For a node $v$ of a model-F' circuit, $\mathrm{dp}(v)$ is the largest number of gates on
a path from a leaf to $v$ (leaves: $0$). For a gate, $\mathrm{dp}(v)\ge1$, and
$\mathrm{dp}(v)\ge\mathrm{dp}(u)+1$ for every input $u$ of $v$.

**Model U (unbounded fan-in, constant depth).** A directed acyclic graph. Leaves: the
literals $x_i,\neg x_i$ and the constants $0,1$. Gates: $\wedge,\vee$ of any fan-in
$\ge0$; an empty $\wedge$ computes $1$, an empty $\vee$ computes $0$. No $\neg$ gates:
negations stand only at the leaves. Depth: the largest number of gates on a path from a
leaf to the output; the output gate counts, the leaves do not. Size: the number of
gates. Wires: the number of edges. $s_d(g)$ is the least size of a model-U circuit of
depth at most $d$ that computes $g$. This is the model of Håstad's theorem as the
scout's note records it (§4.1: unbounded fan-in AND, OR; negations at the inputs;
depth the longest path; size the number of AND and OR gates).

**Lemma U0.** (a) A model-U circuit that computes a non-constant function can be
changed into one with no constant leaves and no empty gates, with no more gates and no
larger depth. (b) If $\neg$ gates of fan-in 1 are allowed anywhere and counted in
depth and size, removing them does not increase depth and at most doubles the number
of gates.

*Proof.* (a) Treat gates in topological order. An empty gate is a constant. A gate
with a constant input: for $\wedge$, an input $1$ is dropped and an input $0$ makes the
gate the constant $0$; dually for $\vee$. Dropping an input does not lengthen a path;
a gate replaced by a constant is removed. When no step applies, either the output is a
constant, and the function is constant, or no constant is left below the output.
(b) The two-rail construction of K-04 Lemma 0(b): each gate $v$ gets $v^+$ and $v^-$;
$(a\wedge b)^-=a^-\vee b^-$, dually for $\vee$; $(\neg a)^\pm=a^\mp$ with no gate;
$x_i^-=\neg x_i$. The depth of $v^\pm$ is at most the number of $\wedge,\vee$ gates on
the longest path to $v$. $\square$

**Formula measure.** A De Morgan formula is a model-F circuit whose gates have fan-out
1 (a tree). $L(g)$ is the least number of leaves of a De Morgan formula for $g$; leaves
are literals or constants, so $L(\text{constant})=1$. (Without constant leaves,
$L(0)=L(1)=2$; nothing below changes except at constant functions.) For a language
$A\subseteq\{0,1\}^*$, $A_n:\{0,1\}^n\to\{0,1\}$ is its slice, and $L(A,n)=L(A_n)$.

**Classes.** A family $f=(f_n)_{n\ge1}$, $f_n:\{0,1\}^n\to\{0,1\}$, is in
$\mathsf{NC}^1/\mathrm{poly}$ when there are $c>0$ and $n_0$ with $D(f_n)\le c\log n$
for all $n\ge n_0$ (item N1 of `e2/STATE.md`: fan-in 2, polynomial size, depth
$O(\log n)$, non-uniform; N1 is a seed, used here only as the definition). Polynomial
size follows from the depth bound (Corollary A1 (i)). The class does not change if
model F' is used: $D'\le D\le2D'+2$ (above).

## 2. S-D (a): the depth reduction

### 2.1 Unfolding

Let $C$ be a model-F' circuit on $x_1,\dots,x_n$ with output $o$. For a node $v$ and an
integer $t\ge0$ define the multiset $\partial_t(v)$: it is $\{v\}$ if $v$ is a leaf or
$t=0$; otherwise it is the multiset union of $\partial_{t-1}(u)$ over the inputs $u$ of
$v$. Let $X_t(v)$ be the set of *arguments* of $v$ at distance $t$: the variables $x_i$
such that a leaf $x_i$ or $\neg x_i$ lies in $\partial_t(v)$, and the gates that lie in
$\partial_t(v)$. Constant leaves are not arguments.

**Lemma U1.** For every node $v$ and $t\ge0$:
(i) $|X_t(v)|\le|\partial_t(v)|\le2^t$;
(ii) every gate $u\in\partial_t(v)$ satisfies $\mathrm{dp}(u)\le\mathrm{dp}(v)-t$;
(iii) there is a function $h_{v,t}:\{0,1\}^{X_t(v)}\to\{0,1\}$ such that for every input
$x$, the value of $v$ at $x$ is $h_{v,t}$ applied to the values at $x$ of the arguments.

*Proof.* (i) Induction on $t$: each gate has at most 2 inputs. (ii) A gate
$u\in\partial_t(v)$ is reached from $v$ by $t$ steps from a gate to one of its inputs.
Each step lowers $\mathrm{dp}$ by at least 1. (iii) Unroll $v$ for $t$ levels into a
tree: it computes $v$, and its leaves are the elements of $\partial_t(v)$. A leaf of the
tree that is a gate $u$ contributes the value of $u$; a literal contributes a function
of one variable; a constant contributes a constant. $\square$

### 2.2 The construction

**Theorem A.** Let $C$ be a model-F' circuit on $n$ variables with output $o$, depth
$D=\mathrm{dp}(o)\ge1$, and $s\ge1$ gates from which $o$ can be reached. Let $r\ge1$ be
an integer, $t=\lceil D/r\rceil$, $K=2^{2^t}$, and $\tau\in\{\wedge,\vee\}$. Then there
is a model-U circuit $C^*$ that computes the same function as $C$ and has:
- output gate of type $\tau$;
- depth at most $r+1$;
- at most $(r-1)\,s\,K+K+1$ gates;
- every gate of fan-in at most $2^t K$, so at most $((r-1)sK+K+1)\,2^tK$ wires.

*Proof.* Put $T_r=\tau$ and let $T_j$ for $j<r$ alternate: $T_j\ne T_{j+1}$. For an
integer $j\in\{1,\dots,r\}$, a gate $v$ of $C$ with $\mathrm{dp}(v)\le jt$ and
$b\in\{0,1\}$, I build a set $G_j^b(v)$ of model-U gates, each of depth at most $j$,
such that

$$(\ast)\qquad [v=b]\;=\;T_j\big(G_j^b(v)\big),$$

that is, the $\wedge$ (if $T_j=\wedge$) or the $\vee$ (if $T_j=\vee$) of the functions
that the gates of $G_j^b(v)$ compute. The gates are shared: $G_j^b(v)$ is built once per
triple $(j,v,b)$. Write $X=X_t(v)$ and $h=h_{v,t}$. The build is by induction on $j$.

*Arguments.* By Lemma U1 (ii), every gate $u\in X$ has $\mathrm{dp}(u)\le jt-t=(j-1)t$.
For $j=1$ this is $\mathrm{dp}(u)\le0$, impossible for a gate, so for $j=1$ all
arguments are variables. For $j\ge2$ every gate argument $u$ has $G_{j-1}^0(u)$ and
$G_{j-1}^1(u)$ already built.

*Case $T_j=\vee$.* For each $\alpha\in\{0,1\}^X$ with $h(\alpha)=b$, make one
$\wedge$-gate $g_\alpha$. Its inputs: for a variable argument $x_i$, the literal $x_i$
if $\alpha_{x_i}=1$ and $\neg x_i$ if $\alpha_{x_i}=0$; for a gate argument $u$, all the
gates of $G_{j-1}^{\alpha_u}(u)$. Put $G_j^b(v)=\{g_\alpha:h(\alpha)=b\}$.
- Correctness. For $j\ge2$, $T_{j-1}=\wedge$, so by $(\ast)$ for $j-1$ the $\wedge$ of
  $G_{j-1}^{\alpha_u}(u)$ is $[u=\alpha_u]$. Hence $g_\alpha=\bigwedge_{e\in X}[e=\alpha_e]$:
  it is $1$ exactly when the arguments take the values $\alpha$. For $j=1$ the same holds
  with literals only. At every input exactly one $\alpha$ is the vector of actual values,
  and $v$ has the value $h(\alpha)$ by Lemma U1 (iii). So $\bigvee_{h(\alpha)=b}g_\alpha=[v=b]$.
- Depth. The inputs of $g_\alpha$ are literals (depth 0) and gates of depth at most
  $j-1$. So $g_\alpha$ has depth at most $j$.

*Case $T_j=\wedge$.* For each $\alpha$ with $h(\alpha)\ne b$, make one $\vee$-gate
$g'_\alpha$. Its inputs: for a variable argument $x_i$, the literal that is $1$ when
$x_i\ne\alpha_{x_i}$; for a gate argument $u$, all the gates of
$G_{j-1}^{1-\alpha_u}(u)$. Put $G_j^b(v)=\{g'_\alpha:h(\alpha)\ne b\}$.
- Correctness. For $j\ge2$, $T_{j-1}=\vee$, so the $\vee$ of $G_{j-1}^{1-\alpha_u}(u)$
  is $[u=1-\alpha_u]=[u\ne\alpha_u]$. Hence $g'_\alpha=[\text{the arguments do not take
  the values }\alpha]$. If $v=b$ at the input, the actual vector $\alpha^*$ has
  $h(\alpha^*)=b$, so every $\alpha$ with $h(\alpha)\ne b$ differs from it and every
  $g'_\alpha$ is $1$. If $v\ne b$, then $h(\alpha^*)\ne b$ and $g'_{\alpha^*}=0$. So
  $\bigwedge_{h(\alpha)\ne b}g'_\alpha=[v=b]$.
- Depth: as in the first case.

*Output.* $\mathrm{dp}(o)=D\le rt$. Make one gate of type $T_r=\tau$ with inputs
$G_r^1(o)$. By $(\ast)$ it computes $[o=1]$, the function of $C$. Its depth is at most
$r+1$.

*Gates.* Build only the triples that are used, starting from $(r,o)$. In each case,
each $\alpha\in\{0,1\}^X$ yields exactly one gate, and it lies in exactly one of
$G_j^0(v)$, $G_j^1(v)$: in the first case in $G^{h(\alpha)}$, in the second in
$G^{1-h(\alpha)}$. So the pair $(j,v)$ costs $2^{|X|}\le K$ gates (Lemma U1 (i)). At level
$r$ only $v=o$ is used. At a level $j<r$ the gates $v$ used are gates of $C$ from which
$o$ can be reached: at most $s$ of them. With the output gate: at most
$K+(r-1)sK+1$ gates.

*Fan-in.* A gate made at level 1 has at most $|X|\le2^t$ inputs. A gate made at level
$j\ge2$ has at most $|X|\cdot\max_{u,a}|G_{j-1}^a(u)|\le2^tK$ inputs. The output gate
has at most $K$ inputs. $\square$

Remarks.
- The output has depth *at most* $r+1$. Exactly $r+1$, if wanted, costs a chain of at
  most $r$ gates of fan-in 1 above the output.
- Constants: $C^*$ may have empty gates (for instance when $v$ computes a constant).
  Lemma U0 (a) removes them without more gates or depth, if the function is not constant.
- The construction does not use the basis of $C$: only fan-in at most 2 and the depth
  (Lemma U1). This is why model F' costs nothing extra.

### 2.3 The seed's parameters

**Corollary A1.** Let $n\ge2$, $c>0$ real, $r\ge1$ integer. Let $C$ be a model-F'
circuit on $n$ variables of depth $1\le D\le c\log n$.
(i) At most $2^D-1\le n^c-1$ gates of $C$ reach the output.
(ii) The function of $C$ has a model-U circuit of depth at most $r+1$, with output of either type, and
at most
$$\big((r-1)(n^c-1)+1\big)\,2^{2^{\lceil D/r\rceil}}+1\;\le\;(rn^c+1)\,2^{2n^{c/r}}$$
gates. If $r\lceil D/r\rceil\le c\log n$ (for instance $D=c\log n$ and $r\mid D$), the
exponent $2n^{c/r}$ improves to $n^{c/r}$.
(iii) It has at most $(rn^c+1)\,2n^{c/r}\,2^{4n^{c/r}}$ wires.

*Proof.* (i) A gate $w$ that reaches $o$ by a path of $\ell$ steps has
$\mathrm{dp}(o)\ge\mathrm{dp}(w)+\ell\ge1+\ell$, so $\ell\le D-1$. At most $2^\ell$ nodes
are reached from $o$ by exactly $\ell$ steps downward. Sum over $\ell=0,\dots,D-1$.
(ii) Theorem A with $s\le n^c-1$. Since $t=\lceil D/r\rceil<D/r+1$,
$2^t<2\cdot2^{D/r}\le2n^{c/r}$. Then $((r-1)(n^c-1)+1)K+1\le((r-1)n^c+2)K\le(rn^c+1)K$,
using $n^c\ge1$ and $K\ge1$. If $rt\le c\log n$ then $2^t\le n^{c/r}$.
(iii) Theorem A: wires at most (gates)$\cdot2^tK$, with $2^t\le2n^{c/r}$ and
$K\le2^{2n^{c/r}}$. $\square$

**Verdict on S-D (a).** The seed's form is right as stated, for every real $c>0$, every
integer $r\ge1$ and every $n\ge2$, with $\log=\log_2$: depth $r+1$, size
$2^{O(n^{c/r})}$ times a polynomial. The constant in $O$ is $2$ and does not depend on
$c$, $r$, $n$ or the basis; the polynomial is $rn^c+1$ in gates. In wires the constant
is $4$ and the polynomial $2(rn^c+1)n^{c/r}$. (If $\log$ is the natural logarithm, $c$
becomes $c\ln2$ and the bound improves.)

### 2.4 Comparison with the printed forms (as the scout's note records them)

The marks are the scout's note's. "Sourced" means: read by the scout in the full text,
audited; I did not reread it.

| Source, place (scout's note) | Printed form | Relation to Theorem A and Corollary A1 |
| --- | --- | --- |
| IMP11 arXiv v1 p. 15, unnumbered, "folklore" (§2.3; sourced) | $\mathsf{NC}^1$ circuit to depth $d$, size $2^{n^{O(1/(d-1))}}$; $d-1$ groups of $D/(d-1)$ layers, each replaced by depth-two circuits of size $\mathrm{poly}(n)2^{2^{D/(d-1)}}$, alternating, merged | The same construction, $d=r+1$. Corollary A1 gives the constants: $c$ in the exponent of $n$, factor 2 from the ceiling, polynomial $rn^c+1$. It implies the printed form: $(rn^c+1)2^{2n^{c/r}}\le2^{n^{c'/r}}$ for every $c'>c$ and all large $n$. The printed block size is written as if $(d-1)\mid D$; the ceiling costs the factor 2 |
| OS18 Lemma 14, ECCC p. 13, "Folklore" (§2.1; sourced) | fan-in 2, depth $O(\log n)$, $d\ge2$: depth $d$, size $2^{n^{O(1/(d-1))}}$, gates | As for IMP11; $d\ge2$ is $r\ge1$. Corollary A1 says how the constant in $O(1/(d-1))$ depends on the constant of $O(\log n)$: any $c'>c$, for large $n$ |
| LSTU26 p. 3 (§2.5; unrefereed; no proof printed) | depth $c\log n$ to depth $d$, size $2^{n^{c/(d-1)}}$ | Corollary A1 gives $(rn^c+1)2^{n^{c/r}}$ when $r\lceil D/r\rceil\le c\log n$, and $(rn^c+1)2^{2n^{c/r}}$ in general. The printed form, without the polynomial factor and without the factor 2, does not follow from Theorem A. Whether it holds as printed: not determined here. With any $c'>c$ in place of $c$ it holds for large $n$ |
| Te20 Theorem 4 p. 4 (§2.4; exposition, unrefereed) | via Barrington: depth $d\ge3$, size $2^{O(2^{2d_0/(d-1)})}$ for depth $d_0$ | With $d_0=c\log n$: $2^{O(n^{2c/(d-1)})}$ (scout's arithmetic; I agree). Theorem A gives the exponent $2^{\lceil d_0/(d-1)\rceil}\le2n^{c/(d-1)}$, for every $d\ge2$. For Te20 Theorem 2 ($d\ge6$, lower bounds $2^{\Omega(n^{4/(d-1)})}$ against depth $2\log n$): by Corollary A1 with $c=2$, any $d\ge2$ and $s_d(f_n)>((d-1)n^2+1)2^{2n^{2/(d-1)}}$ already rule out depth $2\log n$ at that $n$ |
| FPS p. A:5 (§2.4c; sourced; no proof printed) | polynomial-size formulas to depth $d$, size $\exp(n^{O(1/d)})$ | Theorem A covers formulas of depth $O(\log n)$. That polynomial-size formulas have depth $O(\log n)$ is not in the files I may use: to be sourced, not used |
| AHM08 Lemma 8.1, GW13 Theorem A.1 (unrefereed), Vi09 p. 6 (§§2.2, 2.4a, 2.4b) | $\mathsf{NL}$ to depth $d$, size $2^{n^\varepsilon}$ or $\exp(n^{c/d})$ | Other hypothesis ($\mathsf{NL}$, not depth $c\log n$). Not comparable to Theorem A without an inclusion that I do not use |
| Vio19 slide 23 (§2.5a; slides, not a paper) | "Folklore: $NC^1$ has circuits of size $2^{n^{O(\frac1d)}}$" | Consistent with Corollary A1 |
| GKW Theorem 2.1, Valiant (§2.6) | linear size, depth $c\log n$ to depth 3 | Another statement (linear size, depth 3, top fan-in as the scout's note records it); not compared |

The seed's form, "for every $r$, depth $r+1$, $2^{O(n^{c/r})}$ times a polynomial", in
those words: the scout's note records no source that prints it (§5): no source found
after a search under: `circuit of fan-in two depth c log n computed by unbounded fan-in
circuit depth r+1 size 2^{O(n^{c/r})} divide layers into blocks DNF CNF`; `"NC1" "can be
simulated by" "depth-d" AC0 circuits "subexponential size" "2^{n^{O(1/d)}}" folklore
proof lecture notes`; `log-depth formula to constant depth circuit "exp(n^{O(1/d)})"
simulation tight parity Håstad depth reduction`; and the scout's run-1 query 1. IMP11
prints the construction (§2.3) without the constants.

## 3. S-D (b): the consequence

**Proposition B.** Let $f=(f_n)$ be in $\mathsf{NC}^1/\mathrm{poly}$, with $c>0$ and
$n_0$ such that $D(f_n)\le c\log n$ for all $n\ge n_0$. Then for every integer $d\ge2$
and every $n\ge\max(n_0,2)$:
$$s_d(f_n)\le\big((d-1)n^c+1\big)\,2^{2n^{c/(d-1)}}.$$

*Proof.* If $D(f_n)=0$, $f_n$ is a literal or a constant and $s_d(f_n)\le1$. Otherwise
Corollary A1 (ii) with $r=d-1$. $\square$

**Corollary B1.** Let $f$ be any family. If for every $c>0$ there are an integer $d\ge2$
and infinitely many $n$ with $s_d(f_n)>((d-1)n^c+1)\,2^{2n^{c/(d-1)}}$, then
$f\notin\mathsf{NC}^1/\mathrm{poly}$.

*Proof.* The contrapositive of Proposition B. $\square$

**Corollary B2 (the seed's form, corrected).** Let $f$ be any family and
$(\varepsilon_d)_{d\ge2}$ positive reals. Assume: for every $d\ge2$,
$s_d(f_n)\ge\exp(n^{\varepsilon_d})$ for infinitely many $n$. If
$\sup_{d\ge2}d\,\varepsilon_d=\infty$, then $f\notin\mathsf{NC}^1/\mathrm{poly}$.

*Proof.* (1) $\varepsilon_d\le1$ for every $d$: every $f_n$ has a DNF, so
$s_d(f_n)\le2^n+1$, and $\exp(n^{\varepsilon})\le2^n+1$ for infinitely many $n$ forces
$\varepsilon\le1$. (2) Hence $(d-1)\varepsilon_d\ge d\varepsilon_d-1$, and
$\sup_d(d-1)\varepsilon_d=\infty$. (3) Given $c>0$, pick $d$ with $(d-1)\varepsilon_d>c$.
Then $\varepsilon_d>c/(d-1)$, so
$\ln\big(((d-1)n^c+1)2^{2n^{c/(d-1)}}\big)=O(\log n)+2\ln2\cdot n^{c/(d-1)}<n^{\varepsilon_d}$
for all large $n$. At the infinitely many $n$ of the assumption, large enough,
$s_d(f_n)\ge\exp(n^{\varepsilon_d})$ exceeds the bound of Proposition B. Corollary B1
applies. $\square$

What the seed asks, answered:
- **The condition.** $d\varepsilon_d\to\infty$ is sufficient. It is more than needed:
  $\sup_d d\varepsilon_d=\infty$ suffices, bounds for infinitely many $n$ suffice at each
  $d$, and bounds only at the depths of a set of $d$ on which $\sup d\varepsilon_d=\infty$
  suffice (step (3) uses one $d$ per $c$). The exact threshold that Theorem A gives is Corollary B1: for every $c$,
  some $d$ with $s_d(f_n)>((d-1)n^c+1)2^{2n^{c/(d-1)}}$ i.o. In the exponent form this is
  $\sup_d(d-1)\varepsilon_d=\infty$.
- **Where "$f\in\mathsf P$" enters.** Not in Proposition B or Corollaries B1, B2: they
  hold for every family. It enters only when the conclusion is used for the target of
  N2: $f\in\mathsf P$ and $f\notin\mathsf{NC}^1/\mathrm{poly}$ give
  $\mathsf P\not\subseteq\mathsf{NC}^1/\mathrm{poly}$. Without it the hypothesis is
  cheap: Remark B5.
- **Uniformity.** Everything is non-uniform: the lower bounds are against all circuits,
  and the conclusion is about $\mathsf{NC}^1/\mathrm{poly}$.

**Proposition B3 (what a bounded $d\varepsilon_d$ gives).** Let $d\ge2$, $\varepsilon>0$,
and $s_d(f_n)\ge\exp(n^\varepsilon)$ for all $n\ge n_1$. Then for every $\delta>0$ and all
large $n$: $D'(f_n)\ge((d-1)\varepsilon-\delta)\log n$.

*Proof.* Let $r=d-1$, $D=D'(f_n)$, and suppose $D<(r\varepsilon-\delta)\log n$. If
$D=0$, $s_d(f_n)\le1$, a contradiction for $n\ge1$. Else, by Theorem A and Corollary A1
(i) (with $s\le2^D$), $\exp(n^\varepsilon)\le(r2^D+1)\,2^{2^t}$ with $t=\lceil D/r\rceil$.
Here $2^D<n^{r\varepsilon}$ and $2^t<2\cdot2^{D/r}<2n^{\varepsilon-\delta/r}$. So
$n^\varepsilon<\ln(rn^{r\varepsilon}+1)+2\ln2\cdot n^{\varepsilon-\delta/r}$. The right
side is $o(n^\varepsilon)$: false for large $n$. $\square$

So if the bounds hold for all large $n$ at each $d$ and
$M=\sup_d(d-1)\varepsilon_d<\infty$, the route through Theorem A gives
$D'(f_n)\ge(M'-o(1))\log n$ for every $M'<M$, and no more: a lower bound on the
constant in front of $\log n$, not $f\notin\mathsf{NC}^1/\mathrm{poly}$. Since
$D\ge D'$ (Section 1), the same holds for $D(f_n)$.

**Remark B4 (parity: the threshold $M\le1$ gives nothing).** Derived from Theorem A and
from Håstad's theorem as the scout's note records it.
- Hå86 Theorem 1 (scout's note §4.1: KTH author copy, p. 10, image; read depth
  "sections"; sourced, audited; the copy is the 1989 text by its own words; the STOC 1986
  text was not opened): there is an absolute $n_0$ such that for $n>n_0^k$ there are no
  depth-$k$ parity circuits of size $2^{(1/10)^{k/(k-1)}n^{1/(k-1)}}$, in model U.
- Step, not verified on the source: I read "depth-$k$" as "depth at most $k$", and "of
  size $S$" as "of size at most $S$". If "depth-$k$" means "depth exactly $k$", the same
  follows for every depth $j\in[2,k]$ when $n\ge10$ and $n>n_0^k\ge n_0^j$ (assuming
  $n_0\ge1$). Indeed, write the bound as $2^{a_k}$ with
  $a_k=(1/10)^{k/(k-1)}n^{1/(k-1)}$; then $a_j/a_k=(n/10)^{1/(j-1)-1/(k-1)}\ge1$, so the
  bound at depth $j$ is at least the bound at depth $k$. Depth 1 cannot compute parity of
  $n\ge2$ bits.
- So for every $d\ge2$ and every $\varepsilon<1/(d-1)$:
  $s_d(\mathrm{PAR}_n)\ge\exp(n^\varepsilon)$ for all large $n$, because
  $(1/10)^{d/(d-1)}\ln2\cdot n^{1/(d-1)}>n^\varepsilon$ for large $n$.
- Parity is in $\mathsf{NC}^1/\mathrm{poly}$: a tree of $n-1$ XOR gates has depth
  $\lceil\log n\rceil$ over $B_2$, hence $D(\mathrm{PAR}_n)\le2\lceil\log n\rceil$ by K-04
  Lemma 0 (c).
- Hence any sequence with $(d-1)\varepsilon_d<1$ for all $d$ satisfies the hypothesis of
  Corollary B2 for parity, and the conclusion fails. No condition that admits
  $\sup_d(d-1)\varepsilon_d\le1$ with all $(d-1)\varepsilon_d<1$ can replace the
  condition of Corollary B2. Proposition B3 gives parity only $D'\ge(1-o(1))\log n$,
  which holds anyway: a model-F' circuit of depth $D$ reads at most $2^D$ leaves in its
  unfolding (Lemma U1 (i)), and parity depends on all $n$ variables.
- For $1<M<\infty$: whether $\inf_d(d-1)\varepsilon_d\ge M$ suffices for
  $f\notin\mathsf{NC}^1/\mathrm{poly}$ is not determined here. A proof needs more than
  Theorem A. A refutation needs a function in $\mathsf{NC}^1/\mathrm{poly}$ with depth-$d$
  bounds $\exp(n^{\varepsilon_d})$, $(d-1)\varepsilon_d\ge M>1$; the scout's note records
  none.

**Remark B5 (the hypothesis without $f\in\mathsf P$).** Let $u=2^{n/3}$ and
$S=\lfloor u\rfloor$. Model-U circuits with at most $S$ gates on $n$ variables number at
most $S^2\cdot2^{S(S+2n+3)}$: the number of gates ($\le S$ choices), the output ($\le S$
choices), and for each gate a type and a set of inputs among at most $S+2n+2$ nodes.
So $\log_2$ of the number is at most $2n/3+u^2+(2n+3)u$. For $n\ge9$: $u\ge8$ and
$n=3\log_2u\le1.2u$, so this is at most $3.4u^2+4.2u<u^3=2^n$, since
$3.4u+4.2<u^2$ for $u\ge8$. So for $n\ge9$ some $f_n$ has $s_d(f_n)>S>2^{n/3}-1$ at
every depth, and a family of such $f_n$ meets Corollary B2 with $\varepsilon_d=1/2$ for
all $d$. The content of S-D (b) lies in $f\in\mathsf P$. (Derived, by hand.)

**Comparison with what is in print (scout's note §§3.0 to 3.6 and §5, with its marks).**

| Source | Printed | Relation to Corollaries B1, B2 |
| --- | --- | --- |
| GW13 `R3` (Nov 2015), Corollary A.2 and the paragraph after it (§3.0b; authors' revision, unrefereed; earlier versions print the converse inclusion; the 2019 revision omits the appendix) | if a function of $\mathcal C$ has no constant-depth circuits of subexponential size, then $\mathcal C\not\subseteq\mathsf{NL}$; it suffices that "for every $c$ there exists a $d$" with $L_d(n)>\exp(n^{c/d})$ for large $n$; applied to $\mathcal C=\mathsf P$ | The same shape of condition as Corollary B2 ($\sup$, not limit; $d$ in place of $d-1$, equivalent by step (2)), for $\mathsf{NL}$ (uniform) in place of $\mathsf{NC}^1/\mathrm{poly}$, from an $\mathsf{NL}$ simulation, informal |
| Vio17 §4 map 2; Vio13 §2 (§3.0a; Vio13 unrefereed; Vio17 refereeing not determined) | one $\epsilon>0$ with $2^{n^\epsilon}$ at every depth, for an $\mathsf{NP}$ function, gives no poly-size branching programs, hence no $\mathsf{NC}^1$; size in edges; arrow without proof | A stronger hypothesis than Corollary B2 (one $\epsilon$ gives $(d-1)\epsilon\to\infty$); class $\mathsf{NP}$; route through branching programs |
| OS18 ECCC p. 22, proof of Corollary 29 (§2.1; sourced) | if $\mathsf{NP}\subseteq\mathsf{NC}^1$, then for every $L\in\mathsf{NP}$ and $\varepsilon>0$ some $d$ gives size $O(2^{n^\varepsilon})$ | Proposition B in its "$\forall\varepsilon\,\exists d$" form; Proposition B gives $d=\lfloor c/\varepsilon\rfloor+2$ explicitly, for large $n$ |
| FPS p. A:2 (§3.0c; sourced) | Frege proofs: a $2^{n^{\omega(1/d)}}$ depth-$d$ proof-size bound gives a superpolynomial Frege bound | The analogue for proofs; "$\omega(1/d)$" has the shape of the seed's $d\varepsilon_d\to\infty$ (scout's reading) |
| Vi09 p. 6 (§3.1a; sourced) | "$\epsilon\gg1/d$" would separate $\mathsf{NP}$ from $\mathsf{NL}$ | Informal; class $\mathsf{NL}$ |
| Vio19 slide 23 (§3.0; slides) | $2^{n^{\Omega(1/d)}}$ known; NC$^1$ in $2^{n^{O(1/d)}}$; "80's bounds are best without proving major (false?) results"; the 2021 slides say $\mathsf L$ and $P\ne L$ | Slides; consistent with Remark B4 |
| Te20 Theorems 2, 4 (§3.1; exposition, unrefereed) | one $d$, one depth $d_0$, any $f$; exponent $4/(d-1)$ against depth $2\log n$ | Corollary A1 halves the exponent: $2/(d-1)$ (Section 2.4) |

The seed's statement with $f\in\mathsf P$, every $d$, $d\varepsilon_d\to\infty$ and the
conclusion $f\notin\mathsf{NC}^1/\mathrm{poly}$, in those words: no source found after a
search under (the scout's terms, §5): `"NC^1" "AC^0" lower bound "2^{n^{\omega(1/d)}}"
explicit function implies NC1 lower bound`; `depth-d AC0 lower bound exp(n^{epsilon_d})
with d epsilon_d tending to infinity implies function not in NC1`; `"just beyond" known
AC0 lower bounds "2^{n^{O(1/d)}}" NC1 simulation consequences "better than Håstad"`; and
the scout's run-1 query 4. I made no search of my own.

## 4. S-D (c): the exponent at depth $d$

From the scout's note only (§4.1 and §5), with its marks. Nothing added from memory.

- **Hå86 Theorem 1** (KTH author copy p. 10, image; sourced; read depth "sections"; the
  copy is the 1989 text by its own pp. 1 and 3; the STOC 1986 text was not opened): no
  depth-$k$ parity circuits of size $2^{(1/10)^{k/(k-1)}n^{1/(k-1)}}$ for $n>n_0^k$, in
  model U, gates counted. HåT Theorem 5.1 (p. 35, image): the same. We87 THEOREM 3.1
  (Ch. 11, p. 325, image): the same for $\Sigma_k$-, $\Pi_k$-circuits, credited
  "Håstad (86)". Upper bound: Hå86 Remark 6, $n2^{n^{1/(k-1)}}$; We87 THEOREM 2.3,
  $O(n2^{n^{1/(k-1)}})$ (image).
- **CLMZ26 Revision 1 Theorems 1.1, 1.2; LZ26 v1 Theorem 1.1** (unrefereed preprints of
  Oct to Dec 2026; CLMZ26 Revision 1 merges LZ26, so they are not two independent
  results; CLMZ26 Theorem 1.1 read on an image, the rest in text only): for every fixed
  $d\ge3$, explicit functions computable in polynomial time need depth-$d$ circuits of
  size $2^{\Omega((n\log n)^{1/(d-1)})}$, the constant possibly depending on $d$.
- Abstract only, not sourced, not used: Korten 2026, Kardeş-Rossman 2026, Wesonga 2026.

What follows for $\varepsilon_d$ in the seed's form $\exp(n^{\varepsilon_d})$
(derived; arithmetic):
1. Hå86 gives, for parity, every $\varepsilon_d<1/(d-1)$ (Remark B4). It does not give
   $\varepsilon_d=1/(d-1)$: its constant $(1/10)^{d/(d-1)}\ln2$ is below 1.
2. For parity, $\varepsilon_d=1/(d-1)$ is false. Theorem A applied to the XOR tree
   ($s=n-1$, $D=\lceil\log n\rceil$, $r=d-1$) at $n=2^{(d-1)m}$ gives $t=m$,
   $2^t=n^{1/(d-1)}$, and $s_d(\mathrm{PAR}_n)\le((d-2)(n-1)+1)2^{n^{1/(d-1)}}+1$. This is
   below $\exp(n^{1/(d-1)})$ for large $m$, since $1-\ln2>0$. So
   $s_d(\mathrm{PAR}_n)<\exp(n^{1/(d-1)})$ for infinitely many $n$. (This agrees with the
   printed upper bounds above.)
3. The 2026 bounds (unrefereed) give exactly $\varepsilon_d=1/(d-1)$ for $d\ge3$: a bound
   $2^{a_d(n\log n)^{1/(d-1)}}=\exp\big(a_d\ln2\,(n\log n)^{1/(d-1)}\big)$, $a_d>0$, is at
   least $\exp(n^{1/(d-1)})$ once $(\log n)^{1/(d-1)}\ge1/(a_d\ln2)$. They give no
   $\varepsilon_d>1/(d-1)$, since $n^{\varepsilon}$ outgrows $(n\log n)^{1/(d-1)}$ for
   $\varepsilon>1/(d-1)$.
4. So $(d-1)\varepsilon_d<1$ (refereed: Hå86), or $=1$ (unrefereed, $d\ge3$), and
   $d\varepsilon_d\to1$ along the best values. The seed's "$d\varepsilon_d\to1$" stands.
   Its "$\varepsilon_d=1/(d-1)$ (Håstad 1986)" needs the correction of item 1: Håstad's
   bound is $\exp(\Omega_d(n^{1/(d-1)}))$, which is every $\varepsilon_d<1/(d-1)$.
5. Against the threshold of Corollary B2 ($\sup_d(d-1)\varepsilon_d=\infty$): the best
   values in the scout's note have $(d-1)\varepsilon_d\le1$. By Remark B4, at this level
   Proposition B3 gives only $D'\ge(1-o(1))\log n$.

Credit. The scout's note records the credits as varying by source: STOC 1986 (LSTU26),
"Håstad (86)" (We87), the book 1987 (Vi09, Te20, Vio13/17, FPS), 1988 (AK10), and Adv.
Comput. Res. 1989 (CLMZ26, LZ26, Ly22, GW13). The text read is the 1989 version; the
seed's "1986" for the exact constant is not verified on the 1986 text.

## 5. S-pad

**Definition.** For a language $A\subseteq\{0,1\}^*$ and an integer $C\ge1$:
$$\mathrm{pad}_C(A)=\{x\,0^{|x|^C-|x|}:x\in A\}.$$
At length $N$: if $N=n^C$ for an integer $n\ge1$ (then $n$ is determined by $N$), the slice
is $(\mathrm{pad}_CA)_N(y)=A_n(y_1,\dots,y_n)\wedge\bigwedge_{i=n+1}^{N}\neg y_i$;
otherwise the slice is constant $0$. The marker form of CJW19 (scout's note §4.2),
$x\,1\,0^{|x|^C-|x|-1}$, defined when $n^C\ge n+1$, behaves the same: replace
$\neg y_{n+1}$ by $y_{n+1}$.

**Lemma P.** For every language $A$, every integer $C\ge1$, every $n\ge1$ and $N=n^C$:
(a) $L(\mathrm{pad}_CA,N)\le L(A,n)+N-n\le N+L(A,N^{1/C})$;
(b) $L(\mathrm{pad}_CA,N)\ge L(A,n)$;
(c) if $A_n\not\equiv0$: $L(\mathrm{pad}_CA,N)\ge N-n$.
(d) If $A\in\mathsf P$, then $\mathrm{pad}_CA\in\mathsf P$ for each fixed $C$.
The same holds for the marker form.

*Proof.* (a) Take a formula $F$ for $A_n$ with $L(A,n)$ leaves. If $N=n$ it is the
answer. Else $F\wedge\neg y_{n+1}\wedge\dots\wedge\neg y_N$, joined by $N-n$ gates
$\wedge$, has $L(A,n)+N-n$ leaves and computes the slice. Then $N-n\le N$ and
$n=N^{1/C}$.
(b) Set $y_{n+1}=\dots=y_N=0$ in a formula for the slice: each leaf on these variables
becomes a constant leaf. The leaf count does not change, and the formula computes $A_n$.
(c) Pick $x$ with $A_n(x)=1$. At $y=x0^{N-n}$ the slice is $1$; flipping $y_i$, $i>n$,
makes it $0$. So the slice depends on each of the $N-n$ variables $y_i$, and each needs
a leaf.
(d) On input $y$ of length $N$: find the integer $n$ with $n^C\le N<(n+1)^C$ by binary
search, in time polynomial in $\log N$; reject unless $n^C=N$ and $y_{n+1}=\dots=y_N=0$;
then run a polynomial-time decider for $A$ on $y_1\dots y_n$. Time polynomial in $N$.
$\square$

So the seed's inequality holds, for $N=n^C$; at other $N$ the slice is constant and
$L=1$. Script `checks/M-08_padding.py` computes $L$ exactly for all functions of 4
variables with $L\le7$ and checks (a) to (c) at $n=2$, $C=2$, $N=4$, for all 16 functions
$A_2$, in both forms. In that case the upper bound $L(A,n)+N-n$ is attained for all 14
non-constant $A_2$ (log `checks/M-08_padding.log`; computed for this case only).

**Proposition P2 (the reading, made exact).** For every language $A$ and every
$\varepsilon>0$ the following are equivalent:
(i) for every integer $C\ge1$: $L(\mathrm{pad}_CA,N)\ge N^{1+\varepsilon}$ for infinitely
many $N$;
(ii) for every integer $k\ge1$: $L(A,n)>n^k$ for infinitely many $n$; that is, $A$ has
no De Morgan formulas of polynomial size.
The same holds with "for all large $N$ of the form $n^C$" in (i) and "for all large $n$"
in (ii).

*Proof.* (i)$\Rightarrow$(ii). Fix $k$ and take $C=k$. For $N\ge2$ not of the form
$n^C$, $L=1<N^{1+\varepsilon}$; so the infinitely many $N$ of (i) are $N=n^C$ with
$n\to\infty$. By Lemma P (a), $L(A,n)\ge N^{1+\varepsilon}-N+n>n^{C(1+\varepsilon)}-n^C$,
and this exceeds $n^C=n^k$ once $n^{C\varepsilon}>2$.
(ii)$\Rightarrow$(i). Fix $C$ and put $k=\lceil C(1+\varepsilon)\rceil$. For the
infinitely many $n$ with $L(A,n)>n^k\ge n^{C(1+\varepsilon)}=N^{1+\varepsilon}$, Lemma P
(b) gives $L(\mathrm{pad}_CA,N)\ge L(A,n)>N^{1+\varepsilon}$.
The "all large" versions: the same two computations, at every large $n$. $\square$

Consequences.
- (ii) does not mention $\varepsilon$. So (i) for one $\varepsilon>0$ is equivalent to (i)
  for every $\varepsilon$, and to (i) with $N^{1000}$ in place of $N^{1+\varepsilon}$. This
  is the precise sense of "a superpolynomial bound in disguise".
- For one fixed $C$: "$L(\mathrm{pad}_CA,N)\ge N^{1+\varepsilon}$ i.o." follows from
  "$L(A,n)\ge n^{C(1+\varepsilon)}$ i.o." and implies
  "$L(A,n)\ge n^{C(1+\varepsilon)}-n^C+n$ i.o." (Lemma P). It is a polynomial bound of
  degree about $C(1+\varepsilon)$ in disguise.
- "$A\in\mathsf P$" does not enter the equivalence. It enters through Lemma P (d): then
  (i) is a statement about languages of $\mathsf P$, and (ii) says that a language of
  $\mathsf P$ has no polynomial-size formulas.
- The seed's further words, "a restatement, not an amplification" and "what a real
  amplification theorem adds: a compression that the weak model can compute", are a
  reading. Proposition P2 is their formal part: the hypothesis (i) quantifies over all
  $C$, and that quantifier carries every polynomial exponent of (ii); the proof uses
  only Lemma P, which needs no computation by the weak model beyond a conjunction with
  literals. The rest is not a theorem and has no status beyond "reading".

## 6. What is in print (the scout's note, §5, row by row, with its marks)

| Part | Nearest in print (scout's note) | Marks |
| --- | --- | --- |
| S-D (a) | IMP11 p. 15 (construction, "folklore", no constants); OS18 Lemma 14 ("Folklore", no proof); LSTU26 p. 3 (no proof); Te20 Theorem 4 (via Barrington); FPS p. A:5 (formulas, no proof); the $\mathsf{NL}$ forms; Vio19 slide 23 | IMP11, OS18, FPS, AHM08, Vi09: sourced. LSTU26: unrefereed. Te20: exposition, unrefereed. GW13: authors' revision, unrefereed. Vio19: slides. The seed's form in its words: no source found after a search under the terms quoted in Section 2.4 |
| S-D (b) | GW13 `R3` Corollary A.2 and the paragraph after it; Vio17 map 2; Vio19 slide 23; FPS p. A:2; Te20 Theorems 2, 4; Vi09 p. 6; OS18 p. 22 | GW13: unrefereed, versions disagree. Vio13: unrefereed; Vio17: refereeing not determined. Vio19: slides. The seed's statement in its words: no source found after a search under the terms quoted in Section 3 |
| S-D (c) | Hå86 Theorem 1; HåT Theorem 5.1; We87 THEOREM 3.1; CLMZ26 Rev. 1 Theorems 1.1, 1.2; LZ26 v1 Theorem 1.1 | Hå86, HåT, We87: sourced (the 1989 text of Hå86; STOC 1986 not opened). CLMZ26, LZ26: unrefereed, merged |
| S-pad, inequality | CJW19 p. 1248, the converse of Theorem I.1 by padding (a lower-bound transfer, circuits, $\mathsf{NP}$, $C=1/\beta$); OS18 §1.3 footnote 5 (names a padding argument, "for instance" with ETH, under "plausible hardness assumptions") | sourced. The seed's inequality: no source found after a search under: `padding argument formula size L(f) padded function N + L(f, N^{1/C}) lower bound n^{1+epsilon} for padded problem equivalent superpolynomial`; the scout's run-1 queries 6, 8, 9 |
| S-pad, reading | OS18 §1.3 with footnote 5: "Unfortunately, this does not offer a better approach to lower bounds"; CJW19 Theorem I.1 with its converse; AM25 §1.4 "the core of magnification is compression" | OS18, CJW19: sourced. AM25: unrefereed. The words "in disguise" and the observation for padded languages of $\mathsf P$ with $L$: no source found after a search under: `hardness magnification padding "restatement" superlinear lower bound padded language superpolynomial "in disguise"`; `"padding" "(1+\varepsilon)n" circuit lower bound implies superpolynomial lower bound ETH artificial problem magnification "does not offer a better approach"`; the scout's run-1 queries 6 and 9 |

I made no search of my own; the rows are the scout's, audited.

## 7. Status, and what an audit must check first

| Statement | Status |
| --- | --- |
| Lemma U0, Lemma U1 | derived |
| Theorem A | derived; the construction tested by `checks/M-08_depth_reduction.py` (computed, for the cases of its log) |
| Corollary A1 (i) to (iii) | derived |
| Proposition B, Corollaries B1, B2 | derived |
| Proposition B3 | derived |
| Remark B4 | derived from Theorem A and Hå86 Theorem 1 (sourced in the scout's note, audited); one reading step marked there |
| Remark B5 | derived; the numeric step at $n\ge9$ by hand |
| Section 4, items 1 to 5 | derived (arithmetic on the scout's records); item 3 rests on unrefereed preprints |
| Lemma P (a) to (d) | derived; (a) to (c) tested at $n=2$, $C=2$ by `checks/M-08_padding.py` (computed for that case) |
| Proposition P2 | derived |
| Section 2.4, Section 3 table, Section 6 | the scout's records with their marks; my comparisons are derived |

What an audit must check first:
1. Theorem A, the merge step: that $T_{j-1}$ is the type of the gate the term or clause
   absorbs, in both cases, and that the second case uses $G_{j-1}^{1-\alpha_u}(u)$.
2. Theorem A, the count: one gate per $\alpha$ per pair $(j,v)$, both values of $b$
   together, at most $s$ pairs per level below $r$.
3. Corollary A1 (i): at most $2^D-1$ gates reach the output; and the factor 2 from the
   ceiling.
4. Corollary B2 step (1) ($\varepsilon_d\le1$), and the claim that $\sup$ replaces the
   limit.
5. Proposition B3: the chain of inequalities.
6. Remark B4: the reading of Hå86's "depth-$k$" (marked there), and the claim that no
   condition admitting all $(d-1)\varepsilon_d<1$ suffices.
7. Section 4 item 2: the parity upper bound at $n=2^{(d-1)m}$.
8. Proposition P2 (i)$\Rightarrow$(ii): that the $N$ of (i) are $C$-th powers.
9. The LSTU26 row of Section 2.4: "does not follow from Theorem A; not determined".

## 8. Scripts

- `checks/M-08_depth_reduction.py`, log `checks/M-08_depth_reduction.log`. Implements
  the construction of Theorem A. Test set: 60 random model-F' circuits with
  $n\in[2,6]$ and up to 14 gates, 60 deeper random ones with $n\in[3,7]$ and up to 16
  gates (depths 1 to 12 in all; at most 12 gates reach the output), and XOR trees for
  parity of 2, 3, 4, 5, 8 bits. For every $r=1,\dots,D$ and both output types it
  checks: the same function on all $2^n$ inputs; depth at most $r+1$; gates at most
  $(r-1)sK+K+1$ and at most the count $1+\sum_{(j,v)}2^{|X_t(v)|}$; wires at most
  gates$\cdot2^tK$. Result: 125 circuits, 1228 pairs $(r,\tau)$, all checks pass, none
  skipped. Deterministic (fixed seed). Run: `python3 checks/M-08_depth_reduction.py`.
- `checks/M-08_padding.py`, log `checks/M-08_padding.log`. Exact leaf counts for 4
  variables by dynamic programming; checks Lemma P (a) to (c) at $n=2$, $C=2$. Run:
  `python3 checks/M-08_padding.py`.

The scripts test small cases. They do not test the asymptotic statements.
