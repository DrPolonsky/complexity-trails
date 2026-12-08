# State of knowledge at kickoff of expedition 2 (8 Dec 2026)

Text of `EXPEDITION-2.md`, section 5, copied at setup on 8 Dec 2026. The root
`STATE.md` is the state file of expedition 1 and is frozen.

The kit says of this text, under "How far to trust this file":

> **How far to trust this file.** Section 5 holds seed statements. Each has a status in
> the vocabulary of `CLAUDE.md` and a read depth. None is audited. Most sources were read
> to the depth "abstract" or are cited from memory. A seed is a claim to check. Nothing
> is built on a seed before its audit.

Statuses as in `CLAUDE.md`. Read depths: full text, sections, summary of the full
text, abstract, memory. "To be sourced" means: claimed in print, statement not yet
read in the full text by anyone in this project. $D(f)$ is the least depth of a
circuit of fan-in 2 over $\{\wedge,\vee\}$ with negations at the inputs. $L(f)$ is
the least number of leaves of such a formula.

## N1. Classes

**Status.** To be sourced; memory.

$\mathsf{NC}^k$: languages with circuit families of fan-in 2, polynomial size and
depth $O(\log^k n)$. $\mathsf{NC}=\bigcup_k\mathsf{NC}^k$. Non-uniform unless said.
$\mathsf{NC}^1$ equals polynomial-size formulas, and polynomial-length branching
programs of width 5 (Barrington 1989).

$$\mathsf{AC}^0\subsetneq\mathsf{TC}^0\subseteq\mathsf{NC}^1\subseteq\mathsf{L}
\subseteq\mathsf{NL}\subseteq\mathsf{NC}^2\subseteq\mathsf{NC}\subseteq\mathsf{P}.$$

Formula evaluation is complete for $\mathsf{NC}^1$. Circuit evaluation is complete for
$\mathsf{P}$.

**Audit.** Definitions and uniformity from a textbook, with page.

## N2. The target

**Status.** Derived (routine).

$\mathsf{P}\not\subseteq\mathsf{NC}^1/\mathrm{poly}$ iff circuit evaluation has no
polynomial-size formulas iff some language in $\mathsf{P}$ needs depth
$\omega(\log n)$.

**Audit.** The reductions under which circuit evaluation is complete, and closure of
non-uniform $\mathsf{NC}^1$ under them.

## N3. Depth is communication

**Status.** To be sourced; memory. Source: Karchmer, Wigderson 1990.

For $f\colon\{0,1\}^n\to\{0,1\}$ let $KW_f$ be the task: one player holds $x$ with
$f(x)=1$, the other holds $y$ with $f(y)=0$, and they must name $i$ with
$x_i\ne y_i$. Then $D(f)$ equals the deterministic communication complexity of
$KW_f$. A formula is a protocol with the same tree. For monotone $f$ and monotone
circuits the same holds with $x_i=1$, $y_i=0$.

**Meaning for the project.** For formulas the step from code to an object defined by
the extension is exact. It excludes no target by itself. The missing part is an
obstruction: a lower bound for a communication task.

**Audit.** K-01. Catalogue entry: Z-21.

## N4. Composition

**Status.** Derived (routine).

For $f$ on $m$ bits and $g$ on $n$ bits,
$(f\diamond g)(x_1,\dots,x_m)=f(g(x_1),\dots,g(x_m))$ with $x_i\in\{0,1\}^n$. Then
$D(f\diamond g)\le D(f)+D(g)$ and $L(f\diamond g)\le L(f)\,L(g)$.

## N5. The conjecture of Karchmer, Raz and Wigderson

**Status.** To be sourced; the abstracts of de Rezende and others 2024 and of Meir
2025 restate it.

Conjecture: $D(f\diamond g)\approx D(f)+D(g)$ for all $f,g$. In print: the conjecture
implies $\mathsf{P}\not\subseteq\mathsf{NC}^1$ (Karchmer, Raz, Wigderson 1995).

**Audit.** K-02: the exact form that the implication uses, its parameters, the
function it gives.

## N6. The state of the art for depth

**Status.** To be sourced; the introduction of Meir 2025 as a search displayed it,
and memory for the list.

- Best depth bound for an explicit function: $(3-o(1))\log n$ (Håstad 1998; lower
  order terms Tal 2014).
- Composition is proved for every outer function and few inner functions (abstract of
  de Rezende and others 2024). By memory, the inner functions are: parity (Håstad
  1998; Dinur, Meir 2018), the universal relation (Edmonds and others 2001; Gavinsky
  and others 2017), monotone functions whose bound comes from lifting, in a monotone
  or half-monotone sense (de Rezende and others 2024). Meir 2025 proves a variant for
  a "strong composition" that is forced to behave like a direct sum.

**Audit.** K-03.

## N7. The composition form of the bridge (seed S-K)

**Status.** Derived, not audited. Whether it is in print in this form was not
searched.

**Definitions.** For $h_1,\dots,h_k$ on $m$ bits, $h_1\diamond\dots\diamond h_k$ is
the function on $m^k$ bits computed by the complete $m$-ary tree of height $k$ whose
nodes at level $i$ compute $h_i$. Write $h^{\diamond k}$ when all are $h$. The
function $T_{m,k}$ takes the truth tables of $h_1,\dots,h_k$ ($k2^m$ bits) and
$x\in\{0,1\}^{m^k}$, and returns $(h_1\diamond\dots\diamond h_k)(x)$. Its input
length is $N=k2^m+m^k$.

**Hypothesis $H(t)$**, for $t\colon\mathbb{N}\to\mathbb{N}$: for every large $m$
there is $h$ on $m$ bits with $D(h^{\diamond k})\ge k\,t(m)$ for all $k\ge1$.

**Claims.**

1. $T_{m,k}$ has uniform circuits of size $O(N^2)$ and depth $O(km)$: one selector of
   size $O(2^m)$ and depth $O(m)$ per node of the tree.
2. Fixing the tables is a restriction, so $D(T_{m,k})\ge D(h^{\diamond k})$ for every
   $h$.
3. Take $m=\lfloor\log N-\log\log N\rfloor$ and
   $k=\lfloor\log N/\log\log N\rfloor-1$. Then $k2^m+m^k\le N$ for large $N$; pad.
   Under $H(t)$:
   $$D(T_N)\ \ge\ (1-o(1))\,\frac{\log N}{\log\log N}\;t(\log N-\log\log N-1).$$
4. If $t(m)/\log m\to\infty$, then $D(T_N)=\omega(\log N)$. So
   $T\notin\mathsf{NC}^1/\mathrm{poly}$, while $T$ is in uniform $\mathsf{NC}^2$,
   hence in $\mathsf{P}$.
5. If $t(m)\ge C\log m$, then $D(T_N)\ge(C-o(1))\log N$: a polynomial bound only. It
   passes the record of N6 when $C>3$.
6. The full conjecture corresponds to $t(m)=m-o(m)$.
7. $H(t)$ follows from: for a hardest $h$ on $m$ bits, $D(h)\ge t(m)$, and for every
   $g$ of the form $h^{\diamond j}$, $D(h\diamond g)\ge D(g)+t(m)$.

**In one line.** The bridge needed for $\mathsf{NC}^1$ against $\mathsf{P}$: each
composition with a hard function of $m$ bits must cost $\omega(\log m)$ in depth,
where the trivial upper bound is $m$ and a cost of $C\log m$ gives only a polynomial.

**Audit.** K-04: the depth convention and negations; the padding; uniform against
non-uniform; the comparison with what Karchmer, Raz and Wigderson state; the novelty
protocol.

## N8. The oracle-gate reading (seed S-K')

**Status.** Derived, not audited.

Allow, besides gates of fan-in 2, gates that compute $h$, of fan-in $m$, each counted
as depth $w$. Then $h^{\diamond k}$ has depth $kw$. With $w=\lceil\log m\rceil$, the
depth of an AND of $m$ bits, this is $\log(m^k)\le\log N$.

So $H(t)$ with $t(m)/\log m\to\infty$ says: inside an iterated composition, a hardest
function of $m$ bits cannot be had at the price of an AND of $m$ bits, not even up to
a constant factor.

Consequence: a lower-bound method for depth that stays valid when arbitrary gates of
fan-in $\log N$ are added at cost $O(\log\log N)$ cannot prove $H(t)$ for such $t$.

**Audit.** K-05, against the formal definition of the locality barrier (M-06).

## N9. What the proved bounds charge for

**Status.** Memory; to be sourced.

The cubic bound for Andreev's function, which is $h\diamond\oplus$, charges for one
random level. Random restrictions turn each parity block into a literal or a
constant. Shrinkage bounds what is left of the formula. What is left must still
compute a random function of about $\log N$ bits, and that costs by counting.

The analysis session knows no proved bound $D(h\diamond g)\ge D(g)+\omega(\log m)$ in
which $g$ is a random function or a composition. If that is right, the first open
case, the atom, is two random levels.

**Audit.** K-03 and K-05: confirm or refute from full texts. Say what adversary
bounds for formula size give for $h\diamond g$.

## N10. Amplification by self-reducibility

**Status.** To be sourced; abstract. Source: Allender, Koucký 2010.

For a problem with a certain self-reducibility property, polynomial-size
$\mathsf{TC}^0$ circuits exist iff $\mathsf{TC}^0$ circuits of size $n^{1+\varepsilon}$
exist for every $\varepsilon>0$, size counted in wires. Formula evaluation has the
property. The proved bound for it at depth $d$ is $n^{1+\varepsilon_d}$. A bound
$n^{1+\varepsilon}$ with one $\varepsilon$ for all depths would give
$\mathsf{TC}^0\ne\mathsf{NC}^1$. The abstract says that bounds of this form are not
ruled out by the natural-proofs framework.

**Audit.** M-01.

## N11. The sharpened threshold for threshold circuits

**Status.** To be sourced; abstract. Source: Chen, Tell 2019.

If for every $c>1$ and all large $d$, threshold circuits of depth $d$ need
$n^{1+c^{-d}}$ wires for certain $\mathsf{NC}^1$-complete functions, then
$\mathsf{TC}^0\ne\mathsf{NC}^1$; a fixed small $c>1$ already gives bounds for
polynomial size. Bounds of this form are proved for a fixed $c\approx2.41$. The gap is
the constant $c$.

**Audit.** M-02, with the statement of Impagliazzo, Paturi, Saks 1997.

## N12. Amplification for circuit evaluation

**Status.** To be sourced; abstract and an excerpt. Source: Lipton, Williams 2013
(journal), 2012 (conference).

If circuit evaluation has circuits of size $n^k$ and depth $n^{1-\delta}$ for some
$k,\delta$, then for every $\varepsilon>0$ there is $\delta'>0$ such that it has
circuits of size $n^{1+\varepsilon}$ and depth $n^{1-\delta'}$.

Contrapositive (seed S-L): if for some $\varepsilon>0$ and every $\delta'>0$ circuit
evaluation has no circuits of size $n^{1+\varepsilon}$ and depth $n^{1-\delta'}$,
then it has no polynomial-size circuits of depth $n^{1-\delta}$ for any $\delta$. So
$\mathsf{P}\not\subseteq\mathsf{NC}$, which is more than the target.

**Audit.** M-03.

## N13. Magnification thresholds

**Status.** To be sourced; abstract. Source: Oliveira, Pich, Santhanam 2021.

With $N=2^n$ the input length, and for a gap version of the problems named: a bound
$N^{1+\varepsilon}$ for circuits (Gap-MCSP) gives
$\mathsf{NP}\not\subseteq\mathsf{P}/\mathrm{poly}$. For Gap-MKtP: $N^{1+\varepsilon}$
for $\mathsf{TC}^0$, $N^{2+\varepsilon}$ for formulas over the full binary basis,
$N^{3+\varepsilon}$ for De Morgan formulas, $N^{2+\varepsilon}$ for branching
programs each give that $\mathsf{EXP}$ is outside the polynomial-size class of that
model. These concern $\mathsf{NP}$ and $\mathsf{EXP}$, not $\mathsf{P}$.

**Audit.** M-04, M-05.

## N14. The locality barrier

**Status.** To be sourced; abstract. Source: Chen and others 2022.

The problems that magnify have, without any assumption, small circuits once oracle
gates of small fan-in are allowed. The usual lower-bound techniques for weak models
extend to circuits with such gates. Not every technique does.

For the self-reducible problems of N10 the reason is visible: the self-reduction to
instances of size $n^{\varepsilon}$ is itself a nearly linear circuit with oracle
gates of fan-in $n^{\varepsilon}$ (derived).

**Audit.** M-06.

## N15. Two further forms

**Status.** S-D: memory, to be sourced. S-pad: derived.

- **S-D, the constant-depth form.** A circuit of fan-in 2 and depth $c\log n$ has, for
  every $r$, an unbounded fan-in circuit of depth $r+1$ and size
  $2^{O(n^{c/r})}$ times a polynomial. So if some $f\in\mathsf{P}$ needs
  depth-$d$ circuits of size $\exp(n^{\varepsilon_d})$ with $d\,\varepsilon_d\to\infty$,
  then $f\notin\mathsf{NC}^1/\mathrm{poly}$. The best proved exponent is
  $\varepsilon_d=1/(d-1)$ (Håstad 1986), so $d\,\varepsilon_d\to1$.
- **S-pad.** For $A\in\mathsf{P}$ and its version padded to length $N=n^C$:
  $L(A_{\mathrm{pad}},N)\le N+L(A,N^{1/C})$. So a bound $N^{1+\varepsilon}$ for every
  $C$ is a superpolynomial bound in disguise. This is a restatement, not an
  amplification. It shows what a real amplification theorem adds: a compression that
  the weak model can compute.

**Audit.** M-08.

## N16. No superlinear-size form for the target is known to the analysis session

**Status.** Memory; a negative, so weak.

No amplification theorem with a threshold $n^{1+\varepsilon}$ in size is known to the
analysis session for $\mathsf{NC}^1$ against $\mathsf{P}$. The reason offered
(derived): the self-reduction of circuit evaluation cuts a circuit into blocks that
are evaluated one after another, so the amplified circuit has depth
$n^{1-\delta'}$, not $O(\log n)$; and for formulas, substitution multiplies sizes. At
this level amplification is composition (N7), and its currency is depth per level,
not size.

**Audit.** M-07.

## N17. Tree evaluation

**Status.** To be sourced; abstracts, and two secondary accounts as a search displayed
them.

A complete binary tree of height $h$; each inner node carries a function
$[k]^2\to[k]$ as a table; leaves carry values. Output the value at the root.
Evaluating level by level keeps one value per level: space $O(h\log k)$, that is
$O(\log^2 n)$. Bounds of that order are proved in restricted models (Cook and others
2012). Cook and Mertz 2024 solve it in space $O(h\log\log k+\log k)$, that is
$O(\log n\log\log n)$. Williams 2025 uses it to simulate time $t$ in space
$O(\sqrt{t\log t})$.

**Meaning for the project.** A bridge that holds for restricted code and fails for
unrestricted code. And a warning for N7: for space, the cost per level of composition
drops from $\log k$ to $O(\log\log k)$.

**Audit.** K-07. Catalogue entry: Z-21.

## N18. The monotone world

**Status.** To be sourced; memory.

For monotone circuits the separation is proved. Connectivity needs monotone depth
$\Omega(\log^2 n)$ (Karchmer, Wigderson 1990). The monotone $\mathsf{NC}$ hierarchy
is strict and monotone $\mathsf{P}$ lies outside monotone $\mathsf{NC}$ (Raz, McKenzie
1999). The bridge is complete in the restricted world. Negations are what is not
handled.

**Audit.** K-09.

## N19. Natural proofs for formulas

**Status.** Memory; identifiers to locate.

Under standard assumptions there are pseudo-random functions in $\mathsf{NC}^1$, even
in $\mathsf{TC}^0$ (Naor, Reingold). Then no constructive and large property is useful
against polynomial-size formulas (Razborov, Rudich). By memory, the shrinkage bound is
natural.

**Audit.** R-02.

## N20. Reach of the proved lemmas

**Status.** Memory; each row to be sourced.

| Code class | Best proved bound for an explicit function | Lemma |
| --- | --- | --- |
| Circuits, full binary basis | $3.1n-o(n)$ (Li, Yang 2022) | gate elimination (catalogue B-030) |
| De Morgan formulas | $n^{3-o(1)}$ | shrinkage under random restrictions |
| Formulas, full binary basis | about $n^2/\log n$ | Nechiporuk |
| Branching programs | about $n^2/\log^2 n$ | Nechiporuk |
| Threshold circuits, depth $d$ | $n^{1+c^{-d}}$ wires | Impagliazzo, Paturi, Saks 1997 |
| Unbounded fan-in, depth $d$ | $\exp(\Omega(n^{1/(d-1)}))$ | switching lemma (Håstad 1986) |

**Audit.** R-01.

## N21. Analysis algorithms for formulas

**Status.** Memory; one item from a search display; identifiers partly to locate.

Satisfiability faster than exhaustive search for formulas of linear size (Santhanam
2010). Counting for De Morgan formulas up to size about $n^{2.5}$ (Chen and others
2015). Pseudo-random generators for De Morgan formulas of sub-cubic size (abstract of
Hatami, Hoza, Tal, Tell, to locate). A non-trivial satisfiability algorithm for a
class gives a lower bound against it for nondeterministic exponential time (Williams
2013). For formulas, reading the code helps about as far as bounds are proved: the
pattern of X4.

**Audit.** P-03.

## N22. Where proved lower bounds sit among theories

**Status.** To be sourced; abstracts.

- Razborov 1995 proved many known bounds in $\mathsf{PV}_1$, for $n$ of doubly
  logarithmic order (as Müller and Pich report).
- Müller, Pich 2020: in $\mathsf{APC}_1$, which adds approximate counting to
  $\mathsf{PV}_1$, bounds for parity against $\mathsf{AC}^0$, for
  $\mathsf{AC}^0[p]$ and for monotone circuits, for $n$ of logarithmic order or
  slightly below.
- Chen, Li, Oliveira 2024: over $\mathsf{PV}_1$, several lower-bound statements are
  equivalent to weak pigeonhole principles. Under a cryptographic assumption,
  $\mathsf{APC}_1$ does not prove the quadratic single-tape bound for palindromes.
  For some bounds, a weak one is provable iff a strong one is.

Belongs to trail C7. M-09 reads the last item.

## N23. Seeds for trail C6

**Status.** Royer 1997: full text, journal version, read by the analysis session.
Chapman, Williams 2021: summary of the full text by an automatic account only. The
propositions: derived.

- **Royer 1997.** Proposition 9: Rice's theorem with cost. Proposition 12: an operator
  $\Gamma_0$ that is not basic feasible and that is a clocked polynomial-time operation
  if $\mathsf{P}=\mathsf{NP}$. Proposition 17: three presentations of the polynomial-time
  operations coincide. Remark 14 of the journal version says that both oracle
  arguments of the conference version were wrong.
- **The conjecture in print.** As the scaled-down Rice conjecture (Barak and others)
  and as the black-box hypothesis (Impagliazzo and others 2017; Chapman, Williams
  2021).
- **Proposition B1 (derived).** If the satisfiability of a circuit can only be decided,
  in polynomial time, by procedures that query the circuit as a black box, then
  $\mathsf{SAT}\notin\mathsf{P}$: a black-box procedure with polynomially many queries
  cannot tell the zero circuit from a circuit that accepts one unqueried point.
- **Proposition D1 (derived).** $\mathsf{P}=\mathsf{NP}$ iff there is $c$ such that
  every satisfiable $\varphi$ of length $m$ has a witness computed from $\varphi$ by a
  program of length at most $c\log m$ within $m^c$ steps.
- **Hypothesis B2.** For a code class $C$ and a class $A$ of analysts: reading the code
  helps for some extensional property iff satisfiability for $C$ is in $A$. By the
  automatic account, Chapman and Williams prove this for nondeterministic circuit
  classes (their Theorem 10).
- **Evidence against the general conjecture.** Code classes with easy satisfiability
  (2-CNF, Horn, affine, DNF, ordered decision diagrams). Faster-than-exhaustive
  algorithms for restricted classes. The promise form fails if one-way functions
  exist. Ilango (ePrint 2025/1296) announces a refutation of the scaled-down Rice
  conjecture in a follow-up; not found as of 8 Dec 2026.

**Audit.** P-01, P-02, P-04, P-05.
