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

## N24. Kernel K1: threshold 2. Definitions and one level

**Status.** Derived by the analysis session, not audited. Claim 2 rests on a bound stated
from memory (Krichevskii 1964; not read). In print: searched with two queries only.

**Definitions.** $T=T_2^n$ is 1 iff at least two of its $n$ inputs are 1. $T^{\diamond k}$
is the complete $n$-ary tree of height $k$ with $T$ at every inner node; it has $n^k$
inputs. For an input $x$ and a node $v$, $x(v)$ is the value at $v$. The node is *heavy*
for $x$ if $x(v)=1$ and *light* if $x(v)=0$. An inner node is heavy iff at least two of
its children are heavy; it is light iff at most one child is heavy.

$a(k)=D(T^{\diamond k})$ and $a_m(k)=D_m(T^{\diamond k})$. Composing formulas gives
$a(j+k)\le a(j)+a(k)$, so $\delta(T)=\lim_k a(k)/k=\inf_k a(k)/k$ exists.
$\varepsilon(n)=\delta(T_2^n)-\log n$.

**Claims.**

1. (One level, upper bound.) $a_m(1)\le b+\lceil\log b\rceil$. Protocol $P_1$. Let
   $\beta_r(i)$ be the $r$-th binary digit of $i\in\{0,\dots,n-1\}$, for $r=1,\dots,b$.
   Alice holds two positions $c\ne c'$ with $x_c=x_{c'}=1$. Bob holds at most one
   position $u$ with $y_u=1$. Alice sends $r$ with $\beta_r(c)\ne\beta_r(c')$:
   $\lceil\log b\rceil$ bits. Bob sends a colour $\beta\ne\beta_r(u)$: one bit. Alice
   sends the one of $c,c'$ that has colour $\beta$, by its rank in its class: $b-1$
   bits.
2. (One level, lower bound.) $L(T)\ge n\log n$, so $a(1)\ge\lceil\log L(T)\rceil
   \ge b+\lceil\log b\rceil$, and $a(1)=a_m(1)=b+\lceil\log b\rceil$. The bound on $L$ is
   Krichevskii's (memory). The scout checks for which formulas it is proved: with
   negations, or monotone only. If monotone only, claim 2 and N25 (a) hold for $L_m$
   and $a_m$ only.
3. (Level by level.) $a_m(k)\le k\,(b+\lceil\log b\rceil)$: play $P_1$ at each node
   from the root down, with the invariant of N27.
4. (Two levels.) Karchmer, Raz and Wigderson 1995 give $T\diamond T$ as an example,
   credited to Pudlák, in which the cost is below $2a(1)$ by about $\log\log n$; sheets
   K-02 and K-10 have the place and the wording. N27 with $k=2$ gives
   $a_m(2)\le 2b+\lceil\log b\rceil+13$.

**Audit.** K-11 (claim 2: the model; claim 4: the wording in print). K-12.

## N25. Kernel K1: lower bounds for k levels

**Status.** Derived, not audited. (a) uses Krichevskii's bound, (b) uses Khrapchenko's
bound; both from memory.

**Claims.**

(a) $L(T^{\diamond k})\ge n\cdot L(T^{\diamond(k-1)})$. Hence
$L(T^{\diamond k})\ge n^{k-1}L(T)\ge n^k\,b$ and $a(k)\ge kb+\lceil\log b\rceil$.

*Proof.* Fix a block $i$ of the top node. Set one other block to all ones and the
remaining blocks to all zeros. The function becomes $T^{\diamond(k-1)}$ of block $i$. So
at least $L(T^{\diamond(k-1)})$ leaves carry variables of block $i$. The restriction is
monotone, so the same holds for $L_m$.

(b) $L(T^{\diamond k})\ge(2(n-1))^k$. Hence $a(k)\ge\lceil k\log(2(n-1))\rceil$, which
is $kb+k$ when $k\le(n-1)/2$.

*Proof.* Khrapchenko's bound in degree form: let $A\subseteq f^{-1}(0)$ and
$B\subseteq f^{-1}(1)$ be non-empty; if every $a\in A$ has at least $d_A$ neighbours in
$B$ and every $b\in B$ has at least $d_B$ neighbours in $A$ (neighbours: Hamming
distance 1), then $L(f)\ge d_Ad_B$. For one bit put $A_0=\{0\}$, $B_0=\{1\}$. An input
is in $A_k$ if exactly one child carries an element of $B_{k-1}$ and the others carry
elements of $A_{k-1}$. It is in $B_k$ if exactly two children carry elements of
$B_{k-1}$ and the others elements of $A_{k-1}$. By induction $A_k$ consists of zeros and
$B_k$ of ones of $T^{\diamond k}$; $d_A(k)\ge(n-1)\,d_A(k-1)$, since one of the $n-1$
children in $A_{k-1}$ can be moved to a neighbour in $B_{k-1}$; and
$d_B(k)\ge2\,d_B(k-1)$.

**Open.** Do (a) and (b) hold together: is $a(k)\ge kb+k+\log b-O(1)$?

**Audit.** K-13.

## N26. Kernel K1: witness trees, systems of colourings, the covering lemma

**Status.** Derived, not audited. Checked by computation in small cases (appendix A).

**Definitions.** A *colouring* is a map $\chi\colon\{0,\dots,n-1\}\to\{0,1\}$ whose two
classes have $n/2$ elements each. It *separates* a pair $\{c,c'\}$ if
$\chi(c)\ne\chi(c')$.

A *witness tree* $W$ of height $k$ is a set of nodes of the $n$-ary tree: the root is in
$W$, and every node of $W$ of depth below $k$ has exactly two children in $W$, its
*pair*. $W$ *fits* $x$ if every leaf of $W$ is a 1 of $x$. Every $x$ with
$T^{\diamond k}(x)=1$ has a fitting witness tree. $W(x)$ is the one that takes, at each
node, the two least children that are heavy for $x$. All nodes of $W(x)$ are heavy for
$x$.

A *system* $\sigma$ gives every node $v$ of depth below $k$ a sequence
$\chi^\sigma_{v,1},\chi^\sigma_{v,2},\dots$ of colourings. For a witness tree $W$ and a
node $v$ of $W$, $r_\sigma(W,v)$ is the least $r$ such that $\chi^\sigma_{v,r}$
separates the pair of $W$ at $v$. The *cost* of $\sigma$ on $W$ is the largest value of
$\sum_v r_\sigma(W,v)$ over the root-to-leaf paths of $W$, the sum over the $k$ inner
nodes of the path. $\sigma$ is *good* for $W$ if its cost on $W$ is at most $5k$.

**Claims.**

1. The number of witness trees of height $k$ is $\binom n2^{2^k-1}<2^{(2^{k+1}-2)\,b}$.
2. (Lemma 26.1.) Fix $W$. Draw all colourings of $\sigma$ independently and uniformly.
   Then $\sigma$ is good for $W$ with probability above $1-2^{-0.39k-1}$, hence above
   $\tfrac12$.

   *Proof.* A uniform colouring separates a fixed pair with probability
   $\frac{(n/2)^2}{\binom n2}=\frac{n}{2(n-1)}\ge\frac12$. On one path, read the
   colourings in the order in which they are tried: node by node, at each node until
   the first success. These trials are independent and each succeeds with probability at
   least $\frac12$. The sum of the $r$'s on the path exceeds $5k$ iff fewer than $k$ of
   the first $5k$ trials succeed. And
   $\Pr[\mathrm{Bin}(5k,\tfrac12)\le k]\le2^{-5k(1-H(1/5))}<2^{-1.39k}$. $W$ has
   $2^{k-1}$ paths with distinct sets of inner nodes. Union bound:
   $2^{k-1}\cdot2^{-1.39k}$.
3. (Lemma 26.2.) There is a family $\Sigma$ of $t=2^{k+1}b$ systems such that every
   witness tree of height $k$ has a good system in $\Sigma$.

   *Proof.* Draw $t$ systems independently. A fixed $W$ has no good one among them with
   probability below $2^{-t}$. By claim 1 there are fewer than $2^{t}$ witness trees.
4. (Linear colourings.) The same holds if every colouring is
   $\chi_S(i)=\langle S,i\rangle\bmod2$ for a uniform non-zero $S\in\{0,1\}^b$, with $i$
   read as a vector of $b$ bits. These are balanced and separate a fixed pair with
   probability $\frac{n/2}{n-1}$.

**Audit.** K-12.

## N27. Kernel K1: the k-level protocol

**Status.** Derived, not audited. Protocol and cost checked by computation: exhaustively
for $(n,k)=(4,2),(4,3),(8,2),(16,2)$; on samples up to $n=2^{256}$, $k=14$ (appendix A).
In print: two queries, nothing found. K-11 applies the novelty protocol.

**Theorem 27.** For $n=2^b$, $b\ge1$, and every $k\ge1$:
$$a(k)\ \le\ a_m(k)\ \le\ kb+6k+\lceil\log b\rceil+1 .$$

**Protocol.** The family $\Sigma$ of Lemma 26.2 is fixed and known to both players.

0. Alice sends the index of the first $\sigma\in\Sigma$ that is good for $W=W(x)$:
   $k+1+\lceil\log b\rceil$ bits. This is said once.

Then they walk down from the root. Invariant at the current node $v$: $v\in W$, and $v$
is light for $y$.

1. Alice sends $r=r_\sigma(W,v)$ in unary, as $0^{r-1}1$. Write
   $\chi=\chi^\sigma_{v,r}$.
2. Bob: if $v$ has a child $u$ that is heavy for $y$ (there is at most one), he sends
   $\beta=1-\chi(u)$. Otherwise he sends $\beta=0$.
3. Alice sends the element of her pair at $v$ that has colour $\beta$, by its rank in
   its class: $b-1$ bits. Both move to that child.

After $k$ rounds they are at a leaf $\ell$. They output $\ell$.

**Proof.** Step 3 is possible: $\chi$ separates the pair, so exactly one of its elements
has colour $\beta$. The invariant holds at the root. It is kept: the new node is in $W$;
its colour is $\beta\ne\chi(u)$, so it is not $u$, and every child of a light node other
than $u$ is light. At the leaf: $x_\ell=1$, since $\ell\in W$ and $W$ fits $x$; and
$y_\ell=0$, since $\ell$ is light. Cost: the unary parts of one run lie on one path of
$W$. They add up to at most $5k$ whatever Bob does, because $\sigma$ is good for $W$.
Total: at most $(k+1+\lceil\log b\rceil)+5k+k+k(b-1)$.

**Remarks.**

1. (Size.) The protocol tree has at most $t\cdot\binom{5k}{k}\cdot2^k\cdot(n/2)^k$
   leaves. So $L_m(T^{\diamond k})\le2b\binom{5k}{k}(2n)^k\le2b\,(24.5\,n)^k$. Level by
   level gives $(nb)^k$.
2. ($n$ not a power of two.) Classes of sizes $\lceil n/2\rceil$ and $\lfloor n/2\rfloor$
   separate a fixed pair with probability at least $\frac12$. Expected, to check:
   $a_m(k)\le k\lceil\log n\rceil+6k+\lceil\log\lceil\log n\rceil\rceil+1$.
3. (The constant.) 5 is the least integer $c$ with
   $2^{k-1}\Pr[\mathrm{Bin}(ck,\frac12)\le k-1]<\frac12$ for all $k$; the script checks
   $k\le300$ exactly. The limit of this analysis is $c^*=4.4035$, the root of
   $c\,(1-H(1/c))=1$: about $5.41k$ in place of $6k$ for large $k$.

**Audit.** K-12, with the points of section 4.

## N28. Kernel K1: what N24 to N27 give

**Status.** Derived from N24 to N27; not audited.

1. $kb+\max\bigl(\lceil\log b\rceil,\ \lceil k\log\tfrac{2(n-1)}{n}\rceil\bigr)\ \le\
   a(k)\ \le\ kb+6k+\lceil\log b\rceil+1$.
2. $1-\log\frac{n}{n-1}\ \le\ \varepsilon(n)\ \le\ 6$. So $\varepsilon(n)$ is bounded.
   This answers Question 29.3 of the analysis record, subject to audit. Level by level
   gave only $\varepsilon(n)\le\lceil\log\log n\rceil$.
3. Reading. Of the cost $b+\lceil\log b\rceil$ of one level, the term
   $\lceil\log b\rceil=\lceil\log\log n\rceil$ is paid once for any number of levels.
   In the limit each level costs $\log n+c$ with $1-o(1)\le c\le6$.
4. The statement is asymptotic in $n$. In depth, the bound of N27 is below the
   level-by-level bound iff $(k-1)\lceil\log b\rceil>6k+1$. This needs
   $\lceil\log b\rceil\ge7$, that is $n>2^{64}$. In size (remark 1 of N27) it needs
   $b>24.5$ and $k$ large. For every $n$ that a computation can enumerate, level by
   level is at least as good.
5. Multiplicity (analysis record, Round 29). With the baseline $\log n$ per level and
   the excess $E=\lceil\log b\rceil$ of one level, the multiplicity $(a(k)-kb)/E$ lies
   between $\max(1,k/E)$ and $1+(6k+1)/E$, the lower value for $k\le(n-1)/2$. For fixed
   $k$ it tends to 1 as $n\to\infty$. With the adversary baseline $\log(2(n-1))$ per
   level, and again for $k\le(n-1)/2$, the excess of $k$ levels lies between
   $\max(0,\lceil\log b\rceil-k)$ and $\lceil\log b\rceil+5k+2$.
6. What this scheme cannot do. If $t\le2^{k-1}$ and $n>2^{5k}$, no family of $t$ systems
   covers all witness trees: choose the pairs of $W$ above depth $k-1$ at will; at the
   $i$-th node of $W$ of depth $k-1$ choose a pair that the first $5k$ colourings of the
   $i$-th system at that node do not separate. So the index costs one bit per level, and
   the unary part costs at least one more. Heuristic, to check: with one announced
   system the analysis cannot go below $c^*+1\approx5.41$ per level, because for
   $c<c^*$ the probability that a random system has all $2^{k-1}$ paths of cost at most
   $ck$ is doubly exponentially small in $k$.

## N29. One-sided coins: the lemma and the ceiling

**Status.** Derived, not audited. In print: not searched. First places to look: Newman
1991; Feder, Kushilevitz, Naor, Nisan 1995 (both memory).

**Definition.** Let $R\subseteq X\times Y\times Z$ be a relation such that every $(x,y)$
of its domain has an answer. A *protocol with one-sided coins* and parameters
$(c_0,p)$ is: a finite set $\mathcal R$ of coin strings; a deterministic protocol
$\Pi_\rho$ for each $\rho\in\mathcal R$; a predicate $G(x,\rho)$, read "$\rho$ is good
for $x$"; such that

- every $x$ has at least $p\,|\mathcal R|$ good $\rho$;
- if $\rho$ is good for $x$, then for every $y$ the run of $\Pi_\rho$ on $(x,y)$ gives a
  correct answer within $c_0$ bits.

$D^1(R)$ is the least value of $c_0+\log\frac1p$. The same definition with the players
exchanged.

**Lemma 29.1.** For $|X|\ge3$: $D^1(R)\ \le\ D(R)\ \le\ D^1(R)+\log\ln|X|+2$.

*Proof.* Left: one coin string, $p=1$. Right: draw $t=\lceil\ln|X|/p\rceil$ strings
independently. A fixed $x$ has no good one among them with probability
$(1-p)^t<e^{-pt}\le1/|X|$. So some family of $t$ strings has a good one for every $x$.
Alice names the first good one, and they run $\Pi_\rho$.
$\lceil\log t\rceil\le\log\frac1p+\log\ln|X|+2$.

If $G(x,\rho)$ depends on $x$ only through a witness $w(x)\in\mathcal W$, then $|X|$ may
be replaced by $|\mathcal W|$.

**Corollary 29.2 (the ceiling).** Let $h$ be any function of $m$ bits and $k\ge1$. Every
protocol with one-sided coins for the game of $h^{\diamond k}$ has
$$c_0+\log\tfrac1p\ \ge\ D(h^{\diamond k})-k\log m-2 .$$
So coins announced by one player, however they are organised over the tree, save at
most $\log m+2/k$ bits per level against the best deterministic protocol.

*Proof.* Lemma 29.1 with $X\subseteq\{0,1\}^{m^k}$: $\log\ln|X|<k\log m$.

**Reading.** N27 is the case $h=T$: witnesses are the witness trees, $p\ge\frac12$,
$c_0=kb+5k$, and $\log\ln|\mathcal W|<k+1+\log b$. A kernel that refutes $H(t)$ of N7
for $t=\omega(\log m)$ must lose, per level, more than $O(\log m)$ of its cost. One-sided
coins cannot do this.

**Remark (shared coins).** With coins that both players see, every game of this kind is
cheap: find a position where $x$ and $y$ differ by binary search with random parities.
The expected cost is $O(\log N\log\log N)$ for inputs of length $N$, with no error, since
an answer can be verified with two bits (memory; a refinement gives $O(\log N)$). There
the good coins depend on both inputs. So the distance between $D(f)$ and $O(\log N)$
lies in what neither player can vouch for alone.

**Audit.** K-14, K-11.

## N30. Kernels whose coins a minterm can vouch for (sketch)

**Status.** Conjectured; a sketch by the analysis session. Not audited.

**Setting.** $h$ monotone on $m$ bits, with minterms of size at most $C$. The monotone
game of $h$ has a protocol with one-sided coins, parameters $(c_0,p)$, in which $G$
depends on Alice's input only through a minterm that she picks among the ones of her
input.

**Claim (to prove or to refute).** With $M$ the number of minterms of $h$:
$$D_m(h^{\diamond k})\ \le\ k\,\bigl(c_0+\log\tfrac1p+O(\log C)+O(1)\bigr)
+\log\log M+O(1).$$
One level costs $c_0+\log\frac1p+\log\ln M+2$ by Lemma 29.1, and $\ln M\le C\ln m$. So
iteration would remove $\log\log m$ per level and keep a term of order $\log C$.

**Sketch.** Witness trees with at most $C$ children per node. A system gives each node a
sequence of coin strings. The index of the first good one is sent in a Golomb code of
parameter $\lceil1/p\rceil$: length $\lceil\log\lceil1/p\rceil\rceil+1+q$ with
$\Pr[q\ge s]\le e^{-s}$. Sums of $q$ over a path have exponential tails; the union
bound over at most $C^{k-1}$ paths costs $O(\log C)$ per level. The number of witness
trees is at most $M^{(C^k-1)/(C-1)}$. Cover as in Lemma 26.2.

**Test case: threshold $t$.** Colourings with $t$ classes of size $n/t$; good for Alice
if injective on her $t$-set; $p\ge t!/t^t$, so $\log\frac1p\le1.45\,t$. Bob names a
colour that none of his at most $t-1$ ones has; Alice names her element of that colour.
Expected: $D_m((T_t^n)^{\diamond k})\le k\,(\log n+O(t))+\log\log n+O(\log t)$. A lower
bound per level as in N25 (b): $\log(t(n-t+1))$. The one-level bounds in print
(Friedman 1986; Boppana 1985; Radhakrishnan 1997: memory) suggest $O(\log t)$ in place
of $O(t)$.

**The general case.** For a kernel that is not monotone, the player who holds value 1 at
a node vouches there. Two announcements.

**Audit.** K-14, K-17.

## N31. What kernel K1 is, and what it is not

**Status.** A reading by the analysis session. Items 5 and 6 rest on an abstract or a
search extract only.

1. $T$ is not a kernel for the bridge: $\delta(T)=\log n+O(1)$, and $H(t)$ of N7 needs
   $t(m)/\log m\to\infty$.
2. K1 is a worked case of a cost that one level pays and iteration does not:
   $\log\log n$. Karchmer, Raz and Wigderson 1995 have the case of two levels.
3. By N29 this mechanism saves at most about $\log m$ per level, for any kernel. It does
   not bear on $H(t)$ for $t=\omega(\log m)$.
4. The small case of the bridge is therefore elsewhere: in kernels with no structure
   that one player can vouch for. Proposal: (a) the open case of K-05, two independent
   random levels on the same number of bits; (b) in K-08, random kernels on 3 and 4
   bits, with the table of $D(f\diamond g)-D(f)-D(g)$ beside the adversary bound of
   each; (c) for each such pair, a check that one-sided coins give no saving.
5. The case $n=3$. $T_2^3$ is the majority of three and $T^{\diamond k}$ is the
   recursive ternary majority. In print, by an abstract and a search extract, not read:
   size at most $5^k$; at least $4^k$ by the adversary bound, which is multiplicative
   under composition (Laplante, Lee, Szegedy 2006); a monotone lower bound slightly
   above $4^k$, with $20\le L_m$ for $k=2$, by a linear-programming method (Ueno 2009;
   journal version 2012). N25 (b) gives $4^k$ as well. The exact base seems to be open.
6. A source of late November 2026, to read first: Chukhin, Kulikov, Mihajlin, Smal,
   arXiv 2611.36230. By its abstract: choosing one of $k$ instances to solve saves at
   most $O(\log k+\log n)$ bits, for communication and for formula depth; this proves
   conjectures of Dinur and Meir (2016) and improves a square-root bound of Feder and
   others (1995); and there are bounds for $U_m\diamond\mathrm{KW}_g$ that improve Wu
   (2023). It is not in the composition table (K-03a, K-03b). It agrees in kind with
   N29: the losses that are proved possible are logarithmic.
7. The spectral reading. With the linear colourings of N26, $\chi_S$ separates
   $\{c,c'\}$ iff the Fourier coefficient at $S$ of the indicator of the pair is zero.
   So in N27 Alice names, node by node, a character on which her pair cancels. For a
   balanced kernel $h$, in the $\pm1$ convention, the spectral sample of $h^{\diamond k}$
   is a branching process on the tree: each node has the offspring $S$ with probability
   $\hat h(S)^2$ (derived; compare O'Donnell, Tan 2013, memory). Its entropy grows like
   $I(h)^k$, with $I$ the total influence. Khrapchenko's bound gives $L(f)\ge I(f)^2$:
   the adversary row of K-05 again, at most $2\log m$ per level.

## N32. The doubling clock

**Status.** Derived by the analysis session on 12 Dec 2026, on a question of the owner.
Not audited. Uses claims 2 and 3 of N7.

**Definitions.** $h$ is a kernel on $m$ bits that depends on all its variables.
$a(k)=D(h^{\diamond k})$, $u_j=a(2^j)/2^j$, and the *doubling factor* is
$g_j=a(2^{j+1})/a(2^j)$.

**Claims.**

1. $a$ is non-decreasing and subadditive. So $1\le g_j\le2$, the sequence $u_j$ is
   non-increasing, $\delta(h)=\lim_ju_j=\inf_ju_j$, and $a(2^j)=D(h)\prod_{i<j}g_i$. On
   this clock the limit is monotone.
2. (The bridge.) Take $m$, $k$ as in claim 3 of N7 and $j^*=\lfloor\log k\rfloor$. For
   every $h$ on $m$ bits, $D(T_N)\ge a(2^{j^*})=D(h)\prod_{i<j^*}g_i$, and
   $\log N=(1+o(1))\,m$. So if kernels $h_m$ with $D(h_m)\ge(1-o(1))\,m$ have products
   $\prod_{i<j^*}g_i(h_m)$ that are unbounded in $m$, then
   $T\notin\mathsf{NC}^1/\mathrm{poly}$.
3. It suffices that, for some $\varepsilon>0$, the number of $i<j^*$ with
   $g_i(h_m)\ge1+\varepsilon$ is unbounded in $m$. Theorem 5.1 of Karchmer, Raz and
   Wigderson assumes a factor $1+\varepsilon$ at every doubling of every function.
4. (The refuter on this clock.) If $\prod_{i<j^*}g_i(h_m)=O(1)$, then
   $a(2^{j^*})=O(m)$: the floor $a(k)\ge k\log m$ is tight up to a constant at
   $k=2^{j^*}$, and $\sum_{i<j^*}\log g_i=O(1)$. Almost every doubling is almost free.
   A family with $g_i=1+\varepsilon_i>1$ at every doubling and $\sum_i\varepsilon_i$
   bounded uniformly in $m$ is of this kind. So "every doubling costs something" does
   not give the bridge: the sum of $\log g_i$ over the first $j^*$ doublings must be
   unbounded.
5. Known factors (N33). $g_j=2$ for $\wedge$, $\vee$, $\oplus$. $g_j\to2$ for threshold
   2 (N28) and for the universal relation while $2^j$ is well below $\sqrt{m/\log m}$.
   No kernel is known whose factors stay away from 2 as $m\to\infty$.

**Audit.** K-16.

## N33. Kernels under self-composition: a table

**Status.** A seed table, compiled on 12 Dec 2026 on the owner's request. Rows rest on the
audited sheets K-02, K-03a, K-03b where these are named; on N24 to N28 for threshold 2;
on memory or on an abstract where marked. Issue K-18 checks it.

| Kernel $h$ on $m$ bits | One level | $k$ levels | Per level in the limit | Source; status |
| --- | --- | --- | --- | --- |
| 1. $\wedge_m$, $\vee_m$ | $\log m$ | $k\log m$; sizes multiply: $L(\vee_m\diamond f)=m\,L(f)$ | $\log m$, the floor | sheet K-03a, row GM-4 (Wegener 1987) |
| 2. $\oplus_m$, $m$ a power of 2 | $2\log m$ | $2k\log m$: parity of $m^k$ bits | $2\log m$, the adversary bound | Khrapchenko 1971; memory |
| 3. $x_1\oplus x_2\oplus x_3$ | | two levels cost strictly less than twice one level | | Karchmer, Raz, Wigderson 1995, p. 6, credited to Sipser; sheet K-02; not recomputed |
| 4. any $g$ whose soft-adversary bound is almost tight | at most about $2\log m$, if that bound is at most $m$ (to check) | in size, for every outer $f$: $L(f\diamond g)\ge L(f)^{1-o(1)}L(g)^{1-o(1)}/O(m^4)$ | about $\log L(g)$ | sheet K-03b, rows FMT-1, FMT-2; the reading for iterates is derived |
| 5. threshold 2, $T_2^m$ | $\log m+\lceil\log\log m\rceil$ | $k\log m+\log\log m+\Theta(k)$ | $\log m+c$, $1\le c\le6$ | two levels: Karchmer, Raz, Wigderson 1995, p. 6, credited to Pudlák; $k$ levels: N27, N28, derived, not audited |
| 6. majority of three | 3; size 5 | size between $4^k$ and $5^k$; depth between $2k$ and $3k$ | between 2 and 3 | Laplante, Lee, Szegedy 2006; Ueno 2012; abstract and search extract |
| 7. any symmetric kernel | $\Theta(\log m)$ | at most $k\,D(h)$ | $\Theta(\log m)$ | memory |
| 8. universal relation $U_m$; a relation, not a function | $m+O(1)$ | two levels: at least $2m-1$ for large $m$; $k$ levels: at least $km-O(k^3\log k)$; open for $k\ge\sqrt m$ | about $m$ in that range | sheet K-02, Theorems 6.2 and 6.3; sheet K-03a (Håstad, Wigderson as cited there) |
| 9. hardest function, $D(h)\ge m-O(\log m)$ | about $m$ | proved: at least $(k-1)\log m+\log L(h)$; conjectured: about $km$ | unknown, between $\log m$ and $m$ | analysis record, Proposition 29.1, derived; the conjecture: Karchmer, Raz, Wigderson 1995 |
| 10. set covering, monotone depth | | at least $\Omega(k\log^2m)$ for $m=\log n$ and $k=\log n/\log\log n$ | $\Omega(\log^2m)$ | sheet K-02, Theorem 8.6 |
| 11. the relation of Feder, Kushilevitz, Naor; direct sum, not composition | $O(\log n)$ | two copies: $C(R)+O(1)$ | the second copy is almost free | sheet K-02, p. 4 of the paper |
| 12. tree evaluation; space, not depth | | an additive cost per level was conjectured; space $O(\log n\cdot\log\log n)$ is enough | | Cook, Mertz 2024; N17; memory |

**Mixed compositions nearest to row 9** (not self-composition; sheets K-03a, K-03b). Any
outer $f$ with inner parity: additive up to lower-order terms (rows Hå-1, DM-1). Any
outer $f$ with inner $U_n$ or the multiplexer: $\log L(f)+n$ minus small terms (rows
GM-1, KM-1, MS-1). Outer $U_m$ with a random inner $f$: $m+n-O(\sqrt m)$ (row Wu-4);
$m+n-O(\log n)$ by the abstract of Chukhin and others 2026. Monotone outer and inner:
$\log L$ of the outer function plus a weakened inner term (rows dR-4 to dR-6).

**Reading.** In rows 1 to 7 one level costs $O(\log m)$: the behaviour under
self-composition is known exactly where there is no cost above logarithmic to keep or to
lose. Rows 8 and 11 are relations. Row 10 is monotone. Row 9 is the bridge: for no
function with $D(h)=\omega(\log m)$ is anything proved for $h\diamond h$ above the floor.

**Audit.** K-18.

## N34. Existential kernels (the owner's proposal of 12 Dec)

**Status.** A proposal by the owner; a first reading by the analysis session, derived, not
audited.

**The proposal.** A kernel that asks for the existence of a decomposition which a cheap
protocol can certify. Example: $h(x)=1$ iff $\{1,\dots,n\}$ can be split into
$b=\log n$ blocks such that the bits of every block have odd parity.

**Claims.**

1. The example is symmetric: $h(x)=1$ iff $x$ has at least $b$ ones and their number
   has the parity of $b$. (Put one 1 in each block but the last, and the other ones in
   the last.) So $D(h)=\Theta(\log n)$. Setting $b$ inputs to 1 leaves the negated
   parity of $n-b$ bits, so $D(h)\ge2\log(n-b)$. Under iteration the cost per level is
   $\Theta(\log n)$. It is a kernel of row 7 of N33.
2. The general form: $h=\bigvee_{\pi\in\Pi}g_\pi$, every $g_\pi$ of depth at most $d$.
   Then $D(h)\le\lceil\log\lvert\Pi\rvert\rceil+d$: Alice names $\pi$. Threshold 2 has
   this form: $\Pi$ the colourings, $g_\chi$ an AND of two ORs.
3. An existential quantifier over all decompositions tends to collapse to an invariant,
   as in claim 1. For $D(h)=\omega(\log m)$ the family $\Pi$ must be restricted. By
   counting, a random family of $2^s$ members should give $D(h)\ge s-O(\log m)$ for most
   choices (to check).
4. Dense witnesses: a random $\pi$ is good for a given 1-input with probability $p$ that
   is not too small. Then N29 and N30 apply: the cost of naming $\pi$ is of union-bound
   type; it is paid once; at most about $\log m$ per level is saved. Sparse witnesses:
   few good $\pi$ per input among $2^s$. Then level by level pays $s$ at every level.
5. Question. For sparse witnesses, is $\delta(h)\ge s-O(\log m)$? This is the
   conjecture of Karchmer, Raz and Wigderson for this class of kernels.
6. Where a saving could come from. In the game of $h\diamond h$ the players may answer
   inside a block in which their two inner values agree: the outer kernel sees no
   difference there, but the strings differ. In the monotone game this freedom does not
   bring the composition below the direct sum of the two games (Lemma 8.1 of Karchmer,
   Raz and Wigderson, sheet K-02; compare row dR-2 of sheet K-03b). For the universal relation, where every pair of distinct strings is
   allowed, two levels still cost at least $2n-1$ (sheet K-03a). A refuter among
   functions would have to use this freedom.

**Audit.** K-14 (claims 2 to 5); K-18 (claim 6 against the sheets).

## N35. The budget of free doublings

**Status.** Derived by the analysis session on 13 Dec 2026. Not audited. Extends N32.

**Definition.** With $g_i$ as in N32, the *deficit* of the $i$-th doubling is
$d_i=\log(2/g_i)\in[0,1]$: it is 0 if the cost doubles and 1 if the doubling is free.

**Claims.**

1. $\sum_{i<j}d_i=\log\dfrac{2^j\,a(1)}{a(2^j)}$ for every $j$.
2. Since $a(k)\ge k\log m$: $\sum_{i\ge0}d_i\le\log\dfrac{D(h)}{\log m}$. Over all
   scales a kernel can afford at most $\log(D(h)/\log m)$ free doublings.
3. For every $h$ on $m$ bits the budget is at most $\log(m/\log m)+o(1)$. With $m,k$ as
   in claim 3 of N7, $j^*=\lfloor\log k\rfloor=\log(m/\log m)-O(1)$. So claim 4 of N32
   reads: a refuter spends all of its budget but $O(1)$ within the first $j^*$
   doublings. And claim 2 of N32 reads: the bridge holds if, for kernels with
   $D(h)\ge(1-o(1))m$, the unspent part $j^*-\sum_{i<j^*}d_i$ is unbounded in $m$.
4. A kernel of constant size has a constant budget. So $d_i\to0$ and $g_i\to2$.

**Audit.** K-19.

## N36. Families defined by self-similarity

**Status.** Derived, 13 Dec 2026, on two definitions proposed by the owner. Not audited.
Claim 2 sharpens Proposition 28.3 of the analysis record.

A *tower* is a set of lengths $b^{2^j}$, $j\ge0$. A family is $(f_N)$ with $f_N$ on $N$
bits, for $N$ in a tower.

**Claims.**

1. (Exact.) If $f_{N^2}=f_N\diamond f_N$ on a tower, then $f_{b^{2^j}}=\beta^{\diamond2^j}$
   with $\beta=f_b$: the base determines the family. $L(f_N)\le N^{\log L(\beta)/\log b}$
   and $D(f_N)\le\frac{D(\beta)}{\log b}\log N$. If $\beta$ depends on all its variables,
   $D(f_N)\ge\log N$, and by claim 4 of N35 the doubling factors tend to 2.
2. (Approximate.) If $D(f_{N^2})\le2D(f_N)+c$ on a tower, then
   $D(f_N)\le(D(f_b)+c)\,\frac{\log N}{\log b}$ there.
3. (Anti-self-similarity.) Hence if $D(f_N)/\log N$ is unbounded on a tower, then for
   every $c$ there are infinitely many $N$ in the tower with $D(f_{N^2})>2D(f_N)+c$.
   At these lengths $f_{N^2}$ is harder than $f_N\diamond f_N$.
4. (The diagonal recursion.) Let $f_n(X)=f_m(\mathrm{diag}\,X)$ for $n=m^2$, with $X$
   read as an $m\times m$ matrix, row by row, and with a base $\beta$ on $b$ bits. Then
   on the tower $f_n(x)=\beta(x_{p_0},\dots,x_{p_{b-1}})$ with $p_c=c\,(n-1)/(b-1)$,
   positions counted from 0. So $D(f_n)=D(\beta)$ for all $n$. The function
   $f_m\diamond f_m$ is $\beta\diamond\beta$ on $b^2$ positions; $f_{m^2}$ is $\beta$ on
   $b$ positions.
5. (Fixed points.) As functions of a $b\times b$ matrix,
   $\beta\diamond\beta=\beta\circ\mathrm{diag}$ iff $\beta$ is constant or a projection.
   Proof: if $\beta$ depends on two variables $i\ne k$, then $\beta\diamond\beta$
   depends on the entry $(i,k)$.

**Audit.** K-19.

## N37. The bridge function with a small table

**Status.** Derived, 13 Dec 2026, on a question of the owner: a function that is close
to idempotent on a large space, with a small region that sets its parameters. Not
audited. Uses N7.

**Definition.** $T'_{m,k}$ takes one truth table $\tau\in\{0,1\}^{2^m}$ and
$x\in\{0,1\}^{m^k}$, and returns $h_\tau^{\diamond k}(x)$, where $h_\tau$ is the function
with table $\tau$. Its input length is $2^m+m^k$.

**Claims.**

1. $T'_{m,k}$ arises from $T_{m,k}$ of N7 by identifying the $k$ tables. So
   $D(T'_{m,k})\le D(T_{m,k})$. Fixing the table is a restriction, so
   $D(T'_{m,k})\ge D(h^{\diamond k})$ for every $h$ on $m$ bits.
2. $D(T'_{m,k})\le k\,(m+\lceil\log(m+1)\rceil)$: one selector per level of the walk
   (the constant is to check against K-04).
3. Let $m=m(N)$ be unbounded with $2^m\le N/2$, and
   $k=\lfloor\log(N/2)/\log m\rfloor$. Under $H(t)$ of N7,
   $D(T'_N)\ge k\,t(m)\ge(1-o(1))\frac{\log N}{\log m}\,t(m)$. So
   $T'\notin\mathsf{NC}^1/\mathrm{poly}$ if $t(m)/\log m\to\infty$. This is the condition
   of N7, for every size of table between $\mathrm{polylog}\,N$ (take
   $m=c\log\log N$) and $N/2$.
4. Reading. The table is the only part of the input that sets parameters. With a table
   of constant size the function is a tower in the sense of N36, of depth
   $\Theta(\log N)$. With a table that grows it is self-similar within one length and
   changes its kernel between lengths, as claim 3 of N36 requires of a hard family.

**Audit.** K-19.

## N38. Mute rows

**Status.** Derived, 13 Dec 2026. Not audited. In print: not searched. The matter is
discussed in the literature under "strong composition" (sheet K-03b, rows Me-1, dR-2).

**Setting.** $f$ on $m$ bits and $g$ on $n$ bits, both non-constant. In the game of
$f\diamond g$ Alice holds $X\in\{0,1\}^{m\times n}$ with $(f\diamond g)(X)=1$ and Bob
holds $Y$ with value 0. $a=g(X)$ and $b=g(Y)$ are the vectors of row values. For a pair
$(X,Y)$ a row $i$ is *live* if $a_i\ne b_i$, *mute* if $a_i=b_i$ and $X_i\ne Y_i$, *dead*
if $X_i=Y_i$. An answer $(i,j)$ is legal iff $X_{ij}\ne Y_{ij}$: it may lie in a live row
or in a mute row. The function $f\diamond g$ depends on $X$ only through $a$.

**Claims.**

1. (Proposition.) Let $\mathcal X\subseteq(f\diamond g)^{-1}(1)$ and
   $\mathcal Y\subseteq(f\diamond g)^{-1}(0)$ be such that no pair in
   $\mathcal X\times\mathcal Y$ has a mute row. Then the game restricted to
   $\mathcal X\times\mathcal Y$ has a protocol of cost at most
   $\max\bigl(D(g),\ D(f)+\lceil\log n\rceil+1\bigr)$.

   *Proof.* For a row $i$ let $V_A(i)$ and $V_B(i)$ be the sets of values that the row
   takes in $\mathcal X$ and in $\mathcal Y$. Case 1: some row has
   $V_A(i)\cap V_B(i)=\emptyset$. It is live for every pair; the players play the game
   of $g$ on it. Case 2: every row $i$ has a common value $v_i$. Without mute rows,
   every $X\in\mathcal X$ with $g(X_i)=v_i$ and every $Y\in\mathcal Y$ with
   $g(Y_i)=v_i$ have $X_i=Y_i$; so all these rows are one string $z_i$, fixed in
   advance. The players play the game of $f$ on $(a,b)$ and get a live row $i$. Alice
   says whether $a_i=v_i$: one bit. The player whose value is $v_i$ holds $z_i$; the
   other names a column in which his row differs from $z_i$.
2. For $f=g$ with $D(f)\ge m-O(\log m)$ the bound is $m+\log m+O(1)$: the floor of
   Proposition 29.1 of the analysis record, up to $O(\log m)$. So a lower bound for
   $f\diamond f$ above the floor must use pairs of inputs with mute rows.
3. A set of inputs of product form cannot avoid mute rows and keep the inner game hard:
   if each player's rows vary within a value, independent choices give rows of equal
   value and different content.
4. (The monotone case.) Alice replaces her rows of value 0 by $0^n$ and Bob his rows of
   value 1 by $1^n$. A monotone answer, $X_{ij}=1$ and $Y_{ij}=0$, then lies in a live
   row. This is the reduction behind Lemma 8.1 of Karchmer, Raz, Wigderson 1995 (sheet
   K-02) and row dR-2 of sheet K-03b. Without monotonicity, replacing rows by fixed
   strings of the right value leaves mute rows (a free row against a fixed string of
   the same value) and live rows in which both players hold fixed strings.
5. In print, by the sheets (to check): for the universal relation, where every row
   that differs counts, $C(U_n\diamond U_n)\ge2n-1$ for large $n$ (sheet K-03a); for
   strong composition, where answers must lie in live rows, row Me-1 of sheet K-03b,
   with that paper's remark that it is not the game of a function.
6. No saving of N33 is known to use mute rows: N27 answers in live rows at every level;
   row 11 is a direct sum. Row 3, parity of 3 bits, was not examined.

**Audit.** K-20.

## N39. Parity on $b$ bits, threshold $t$, tiny bases

**Status.** Derived, 13 Dec 2026. Not audited. Claim 2 uses monotone formulas of
logarithmic depth for threshold functions (memory: Valiant 1984; not read).

**Claims.**

1. (Parity.) For every $b\ge2$: $\lceil2\log b\rceil\le D(\oplus_b)\le2\lceil\log b\rceil$.
   Since $\oplus_b^{\diamond k}=\oplus_{b^k}$:
   $\lceil2k\log b\rceil\le D(\oplus_b^{\diamond k})\le2\lceil k\log b\rceil$, so
   $\delta(\oplus_b)=2\log b$. For $b$ not a power of 2, iteration loses
   $D(\oplus_b)-2\log b\in(0,2)$ per level: a rounding effect. This is the general form
   of row 3 of N33.
2. (Threshold $t$.) $D_m(T_t^n)\le\log n+O(\log t)+\log\log n$. Protocol: a family of
   $O(t\log n)$ maps from the $n$ positions onto $t^2$ buckets of equal size, such that
   every $t$-set is mapped injectively by one of them. Alice names such a map for a
   $t$-set of her ones. The players solve the monotone game of $T_t$ on the $t^2$
   buckets: Alice holds the buckets of her $t$-set, Bob the buckets of his ones. Alice
   names her element of the bucket found. Lower bound: $\log(t(n-t+1))$, as in N25 (b).
3. (The gap is at most the excess.) For every $h$ on $m$ bits that depends on all its
   variables: $2D(h)-D(h\diamond h)\le2D(h)-\log m-\log L(h)$. For threshold
   $t\le\log n$ on $n$ bits this is $O(\log\log n)$.
4. (Tiny bases.) From N25, Proposition 27.1 of the analysis record, Khrapchenko's bound
   and the obvious formulas. The value 7 uses the statement of Karchmer, Raz, Wigderson
   1995 that the inequality is strict (sheet K-02).

| Base $\beta$ | $D(\beta)$ | $D(\beta\diamond\beta)$ |
| --- | --- | --- |
| $\wedge$ or $\vee$ on 2, 3, 4 bits | 1, 2, 2 | 2, 4, 4 |
| $\oplus$ on 2, 4 bits | 2, 4 | 4, 8 |
| $\oplus$ on 3 bits | 4 | 7 |
| if-then-else on 3 bits | 2 | 4 |
| majority of 3 | 3 | 4, 5 or 6; not settled |
| $T_2^4$ | 3 | 6 |

**Audit.** K-13 (claims 1 to 3). K-15 (claim 4, by exact methods; with the depth of
parity of 5 and of 9 bits).

## N40. The square of a random kernel

**Status.** Derived, 13 Dec 2026, on a question of the owner. Not audited. Claim 2 uses
the shrinkage theorem with exponent 2 (sheet K-03a: Håstad; Tal); compare the lemma of
K-05 on what the cubic bound charges for. Claims 5 and 6 are readings of the sheets
K-03a, K-03b and of one abstract.

$F$ is a uniformly random function of $m$ bits. "Almost every $F$" means: with
probability tending to 1 as $m\to\infty$.

**Claims.**

1. (One level; memory.) For almost every $F$: $L(F)\ge2^m/(2\log m)$, and
   $m-\log\log m-O(1)\le D(F)\le m+\lceil\log m\rceil$.
2. (Two levels.) For almost every $F$:
   $$m+2\log m-O(\log\log m)\ \le\ D(F\diamond F)\ \le\ 2m+2\lceil\log m\rceil ,$$
   and in size $L(F\diamond F)\ge L(F)\cdot m^2/O(\log^2m)$.

   *Sketch of the lower bound.* Take a formula of size $s$ for $F\diamond F$ and a
   random restriction that leaves each of the $m^2$ variables free with probability
   $p=C\log m/m$ and sets the others at random. The expected size after the restriction
   is $O(p^2s+p\sqrt s)$. For almost every $F$, with probability at least $\frac12$
   over the restriction: every row keeps a free variable, and the inner copy of $F$ in
   every row stays non-constant. Then one can fix all free variables but one per row so
   that every row becomes that variable or its negation. What is left is $F$ of the $m$
   surviving variables, up to negations. So $L(F)\le O(p^2s)$.
3. (Hereditary hardness.) For almost every $F$, every restriction of $F$ to a subcube of
   dimension $d\ge\log m+2$ has depth at least $d-\log\log d-O(1)$: a union bound over
   at most $3^m$ subcubes.
4. (Counting does not see the square.) There are $2^{2^m}$ functions $F\diamond F$. A
   count shows only $D(F\diamond F)\ge m-O(\log m)$. A bound of the form
   $(1+\varepsilon)m$ needs an argument that is not a count.
5. (What each method credits, in $\log L(F\diamond F)$.) The floor: one copy in full,
   the other with $\log m$. Shrinkage: one copy in full, the other with $2\log m$.
   Adversary bounds: each copy with at most $2\log m$ (K-05, Lemma A). With one of the
   two levels replaced by the universal relation, both are credited in full: any outer
   function with inner $U_n$ (rows GM-1, KM-1); outer $U_m$ with almost every inner
   function (row Wu-4; Chukhin and others 2026, by the abstract). With two functions:
   nothing beyond claim 2 is known to the analysis session.
6. (Scale.) With the table of $F$ as part of the input (N37 with $k=2$, $N\approx2^m$)
   claim 2 reads $D\ge\log N+2\log\log N-o(\log\log N)$ and the conjecture reads
   $D\ge(2-o(1))\log N$. The best depth bound in print for an explicit function is
   $(3-o(1))\log N$ (N6). So the first doubling of a random kernel is not out of reach
   by its size. It is out of reach of the methods, which credit the second copy with
   its adversary value.
7. (A refuter for random kernels.) A protocol of cost $(1+o(1))m$ for $F\diamond F$,
   for almost every $F$, would have to use mute rows (N38, claim 2). The announcement
   of N27 cannot provide it: by N29 it saves at most $2\log m+2$ bits here.

**Audit.** K-21.

## Notation and origin of N41 to N46

Taken in by the chair on 13 Dec 2026 from
`notes/k/K-22-DRAFT-state-sums-and-idempotence.md`, a draft note of the analysis session
that the owner added by hand. N41 to N46 are its sections 1 to 6, word for word; only
the section numbers are dropped from the six headings. Its notation paragraph follows
here, word for word. "Section 0", "section 1", "section 8" and "section 9" in these
seeds are sections of that file, and section 1 is N41. "The source" is the first row of
the table of its section 0: the preprint "Paths, trees and grids separate Valiant's
hierarchy", dated 24 Nov 2026, in the repository `github.com/openai/math`, read by the
analysis session at commit `0a7d702`. The seeds are claims of the analysis session. None
is audited. N41 reports a source that the draft calls not refereed; at intake no member
of a team had opened it.

**Notation.** $G=(V,E)$ is a finite loopless multigraph, $d=|V|$, $e=|E|$, $E(v)$ the
edges at $v$. $q\ge2$ is the number of states per edge and $w=\log q$ (base two). The
table at $v$ has one variable $X_{v,\alpha}$ for each $\alpha\in[q]^{E(v)}$. These
$N_v=q^{\deg(v)}$ variables are the *slot* of $v$. The *state sum* is
$$Z_{G,q}=\sum_{a\in[q]^{E}}\ \prod_{v\in V}X_{v,a|_{E(v)}} .$$
For a path it is iterated matrix multiplication. $K$ is a field, $R=K[X]$ the polynomial
ring, $B=K[X]/(x^2-x:\ x\in X)$ the Boolean ring over $K$ (the $K$-valued functions on
$\{0,1\}^X$). The *slot tensor* $A(f)\in\bigotimes_vK^{N_v}$ of $f\in R$ is the array of
coefficients of the monomials with exactly one variable from each slot, each to the first
power. $A(Z_{G,q})$ is the *graph tensor*: $1$ at the index tuples that agree on every
edge, $0$ elsewhere. $W\subseteq\{0,1\}^X$ is the set of inputs with at most one $1$ in
each slot, $W_1\subseteq W$ those with exactly one. "The source" is the first row of the
table below.

## N41. What the source states

**Status.** Sourced; full text of the TeX files named above. Restated in my words. Nothing
checked. The source is not refereed.

1. *Models* (`models.tex`). Formal commutative polynomials over a field $F$. Circuits use
   binary $+,-,\times$; size counts operation gates; a formula is a tree; every leaf may
   carry an arbitrary affine form at no cost. Branching programs: size counts vertices and
   edges. Intermediate degrees are unbounded.
2. *Degree-component border size.* The target is homogeneous of degree $D$. It has
   border size at most $s$ if its coefficient vector lies in the Zariski closure, over
   $K=\overline F$, of the degree-$D$ components of the outputs of computations of size at
   most $s$.
3. *Projection lemma.* If an affine substitution takes a homogeneous $f$ of degree $D$ to
   a homogeneous $g$, the border size of $g$ is $O((s+1)(D+1)^2)$ for circuits and
   $O((s+1)^2)$ for formulas and branching programs. The proof extracts homogeneous
   components (convolution at product gates; interpolation in a scaling parameter).
4. *The price theorem as quoted* (`cuts.tex`, from the companion paper). Indices of a
   tensor are assigned to sites in a Euclidean space. There is a price $H(T)$ with:
   (i) tensor products add prices, and one linear map applied at each site does not
   increase the price; (ii) a $q$-valued label shared among the sites $S$ costs
   $\delta(S)\log q$, where $\delta(S)=\sqrt{2\pi}\,\mathbb E\max_{x\in S}\langle g,x\rangle$
   for a standard Gaussian $g$, and $\delta(\{x,y\})=\|x-y\|$; (iii) for $L$ tensors of
   one format at the same sites, $H(T_1+\dots+T_L)\le\max_iH(T_i)+\delta(S)\log L$;
   (iv) the sets $\{H\le a\}$ are Zariski closed. For $S$ in the unit ball
   $\delta(S)=O(\sqrt{\log(2|S|)})$.
5. *Terminals.* Each edge gets its own axis in $\mathbb R^e$; its two end indices sit at
   the opposite unit vectors. The graph tensor has price $2ew$ there. With $a_C$ the sum
   of the terminal vectors of the slots in $C$, $\|a_C\|^2=|\partial C|$.
6. *Lemma "One cut per summand".* Let $2\le d\le w^{1/3}$, $1\le e\le2d$, $1\le b\le e$.
   If the graph tensor lies in the Zariski closure of sums of at most $2^d$ tensors, each
   of matrix rank at most $R$ across some bipartition of the slots with at least $b$
   crossing edges (the bipartition may differ from summand to summand), then
   $\log R\ge\tfrac12w\sqrt b$ for all large $w$.
7. *Lemma "Balanced slot sets"* (`grid.tex`). For a circuit of size $s$ on $d\ge2$ slots,
   $A(f)=\sum_UT_U$ over $U\subseteq V$ with $d/3<|U|\le2d/3$, and the rank of $T_U$
   across $(U\mid V\setminus U)$ is at most $C(s+1)(d+1)^2$. The proof peels the
   degree-$d$ component into products $Q_vP_v$ with $d/3<\deg P_v\le2d/3$.
8. *Grid theorem.* For the $r\times r$ grid with $r^2\le w^{1/3}$: border circuit size at
   least $q^{\Omega(\sqrt r)}$. For the $n\times n$ grid with $q=n$:
   $n^{\Omega((\log n)^{1/12})}$.
9. *Lemma "Prefixes of prescribed size"* (`tree.tex`). For a branching program of size $s$
   and $1\le k<d$: $A(f)=\sum_{|U|=k}T_U$ with rank at most $s$ across $(U\mid V\setminus U)$.
10. *Binary-tree theorem.* Complete binary tree with $h$ levels, $2^h-1\le w^{1/3}$:
    border branching-program size at least $q^{\Omega(\sqrt h)}$. For the family in
    $\mathsf{VP}$: $n^{\Omega(\sqrt{\log\log n})}$.
11. *Lemma "Coefficient extraction at the product gates"* (`path.tex`). For a binary
    formula of depth $h$, $A(f)$ is a sum of at most $4^dd!(h+1)^{d-1}$ tensors. Each is
    the image, under one linear map per slot, of $\bigotimes_s\Delta_{B_s}(2^{\ell_s})$:
    $s$ runs over the inner nodes of a binary tree whose leaves are the slots, $B_s$ is
    the set of leaves under $s$, $\Delta_B(2^\ell)$ shares one $\ell$-bit label among the
    slots of $B$, and $\sum_{s:\,v\in B_s}\ell_s\le h$ for every slot $v$.
12. *Lemma "Placement of the leaves".* For every such tree on the slots of a connected
    $G$ there are $z_v$ with $\|z_v\|\le1$, $\sum_v\langle a_v,z_v\rangle\ge c_0\log d$ and
    $\delta(\{z_v:v\in B_s\})\le C_0|B_s|/d$ for every node $s$.
13. *Theorem "Short trees".* For every tree $G$ with $2\le d\le w^{1/3}$: border formula
    size at least $q^{c\log d}$; if the closure is taken over binary circuits of depth
    $h$, then $h\ge c'w\log d$. For the path with $q=n$: $n^{\Omega(\log\log n)}$; the
    same for the determinant of order $n$.
14. *Classification* (`coda.tex`). $Z_{G,q}$ has size polynomial in $d+q$ on a class of
    graphs if and only if: component order and maximum degree are bounded (formulas);
    cutwidth is bounded (branching programs); treewidth and maximum degree are bounded
    (circuits). *Degree obstruction:* the flattening of the slot tensor across
    (slot $v$ $\mid$ the rest) has rank at most the number of affine inputs, because in
    the part linear in slot $v$ each product takes its slot-$v$ term from one factor.
15. *Earlier work named by the source:* monotone formulas for iterated matrix
    multiplication (Snir); set-multilinear formulas (Tavenas, Limaye, Srinivasan);
    multilinear formulas (Raz); monotone branching programs against monotone circuits on a
    tree polynomial (Hrubeš, Yehudayoff); monotone complexity of homomorphism polynomials
    (Komarath, Pandey, Rahul). The source says of its own models: "All polynomials are
    formal and commutative."

**Scout's remark on scale.** The graphs in items 6 to 13 are small against the alphabet:
$d\le(\log q)^{1/3}$. The natural families are reached by projection. In the number $N$ of
variables the formula bound of item 13 reads $N^{\Omega(\log\log N)}$.

## N42. The ring theory under the argument

**Status.** Derived; a reading of section 1. The places are in the source; the summary is
mine.

The argument uses $R=K[X]$ only through five properties. After them it is multilinear
algebra of tensors over $K$.

1. *Grading by degree.* Truncation $R\to R/\mathfrak m^{D+1}$ is a ring map
   ($\mathfrak m$ the ideal of the variables), so the degree-$D$ component of an output
   depends only on the components of degree at most $D$ at the gates. The scaling
   $X\mapsto tX$ acts on $R$. Used in items 2, 3, 7.
2. *Grading by slots.* $R=\bigotimes_vK[X_v]$ is graded by $\mathbb N^V$. The slot tensor
   is the component of multidegree $(1,\dots,1)$, and that component is
   $\bigotimes_vM_v$, with $M_v$ the span of the variables of slot $v$. Equivalently
   $A(f)$ is the mixed first derivative
   $\partial^df/\partial X_{1,i_1}\cdots\partial X_{d,i_d}$ at the origin.
3. *Product rule.* In $\mathbb N^V$ the vector $(1,\dots,1)$ splits only as
   $1_U+1_{V\setminus U}$. Hence
   $$A(PQ)=\sum_{U\subseteq V}A_U(P)\otimes A_{V\setminus U}(Q),$$
   with $A_U$ the coefficients of the monomials that take one variable from each slot of
   $U$ and nothing else. Each term has rank one across $(U\mid V\setminus U)$. If $P$ is
   homogeneous, only $|U|=\deg P$ occurs. This is the Leibniz rule for the derivative of
   item 2. Used in item 7 ("the variables contributed by $P_v$ occupy some set $U$ of
   size $\deg P_v$"), item 9 (the selected variables along a path give a permutation of
   the slots) and item 11 (at a product between two splits all variables come from one
   child; the other child gives its constant term).
4. *Freeness.* Substitutions of variables extend to ring maps. Used for all projections
   (items 3, 8, 10, 13, 14).
5. *Infinite field and closure.* Used for interpolation and for the border statements.

**Quotient form.** $A$ factors through $R/I$, where $I$ is generated by all products of
two variables of one slot, squares included:
$$R/I=\bigotimes_v\,(K\oplus M_v),\qquad M_v\cdot M_v=0 .$$
This is a local ring with nilpotent maximal ideal. Each factor is the ring of the
first-order neighbourhood of the origin in the affine space of slot $v$. For a single
variable the factor is the ring of dual numbers $K[\varepsilon]/(\varepsilon^2)$. The
whole lower-bound argument takes place in $R/I$.

## N43. The product rule under idempotence

**Status.** Derived. Claim 4 computed (check F, section 9).

1. $B$ is filtered by degree but not graded: $(x^2-x)$ is not homogeneous. The associated
   graded ring is $K[X]/(x^2:x\in X)$. In the family $x^2=tx$ the fibre at $t\ne0$ is $B$
   and the fibre at $t=0$ is the ring with $x^2=0$.
2. Let $J\subseteq B$ be generated by the products of two *different* variables of one
   slot. Then $B/J=K^W=\bigotimes_vK^{W_v}$ with $W_v=\{0\}\cup\{e_i:i\in X_v\}$. Each
   factor is a product of $N_v+1$ copies of $K$, with $e_ie_j=\delta_{ij}e_i$. It is
   reduced; its spectrum is $N_v+1$ points. As $t\to0$ in the family of claim 1 the points
   $0,te_1,\dots,te_{N_v}$ collide and the limit is the first-order neighbourhood of
   section 2.
3. The slot tensor of $f\in B$ (coefficients of the slot monomials in the multilinear
   representative) is the top mixed *difference* at the origin:
   $$A^B(f)(i_1,\dots,i_d)=\sum_{\beta\subseteq V}(-1)^{d-|\beta|}f(e_{i_\beta}),$$
   where $e_{i_\beta}$ has the one variable $X_{v,i_v}$ on in each slot $v\in\beta$ and
   nothing else. It depends only on $f|_W$.
4. $B/J$ is graded by the monoid $(2^V,\cup)$, and for the components by support
   $$(PQ)_\alpha=\sum_{\beta\cup\gamma=\alpha}P_\beta\star Q_\gamma,\qquad
   (P_\beta\star Q_\gamma)(i_\alpha)=P_\beta(i_\beta)\,Q_\gamma(i_\gamma).$$
   There are $3^{|\alpha|}$ terms. On the overlap $\beta\cap\gamma$ the product is
   entrywise. For one slot this is the rule of differences,
   $\Delta(PQ)=\Delta P\cdot Q+P\cdot\Delta Q+\Delta P\cdot\Delta Q$. In the family
   $x^2=tx$ the third term carries a factor $t$.
5. A term with overlap $O=\beta\cap\gamma$ has rank at most
   $\prod_{v\in O}N_v=q^{\deg(O)}$ across $(\beta\mid V\setminus\beta)$, where
   $\deg(O)=\sum_{v\in O}\deg(v)$; random data attain it (check G).
6. *Formal bounds are implied by Boolean border bounds, not conversely.* Let a
   computation of size $s$ have formal output $\Phi$. Rescale its leaves:
   $\Phi_t=\Phi(tX)$. Then $t^{-d}A^B(\Phi_t)\to A(\Phi)$ as $t\to0$. So the formal slot
   tensors of size $s$ lie in the closure of the Boolean slot tensors of size $s$ ($K$
   infinite). The converse inclusion fails by section 4.

## N44. The witnesses collapse in a Boolean ring

**Status.** Derived. Claims 1, 2, 4, 7, 9 computed on small cases (checks A to E).

Define the *marginals* and the product of edge checks
$$R^{v,e}_c=\sum_{\alpha\in[q]^{E(v)}:\ \alpha(e)=c}X_{v,\alpha},\qquad
g_{G,q}=\prod_{e=\{u,v\}\in E}\ \sum_{c\in[q]}R^{u,e}_c\,R^{v,e}_c .$$

1. *In $R$.* $g_{G,q}$ is homogeneous of degree $2e$ and of degree $\deg(v)$ in slot $v$.
   If some vertex has degree at least 2, then $A(g_{G,q})=0$. The coefficient of
   $\prod_vX_{v,\alpha_v}^{\deg(v)}$ in $g_{G,q}$ is the entry of the graph tensor at
   $(\alpha_v)_v$. (Expand; a monomial with a single variable in slot $v$ must take the
   same $X_{v,\alpha}$ from all $\deg(v)$ marginals of $v$, which forces
   $\alpha=a|_{E(v)}$.)
2. *In $B$.* $g_{G,q}\equiv Z_{G,q}\pmod J$. So $g_{G,q}=Z_{G,q}$ on $W$, and
   $A^B(g_{G,q})=A(Z_{G,q})$: the Boolean slot tensor of $g_{G,q}$ is the graph tensor.
3. *Size.* $e(q-1)$ additions, $eq+e-1$ multiplications, $2eq$ leaves that are marginals;
   depth $\lceil\log q\rceil+\lceil\log e\rceil+1$.
4. *Bit form.* For $q=2^w$ let $B^{v,e}_{t}$ (resp. $\bar B^{v,e}_{t}$) be the sum of the
   $X_{v,\alpha}$ whose label on $e$ has bit $t$ equal to 1 (resp. 0), and
   $g'_{G,q}=\prod_{e=\{u,v\}}\prod_{t<w}\bigl(B^{u,e}_tB^{v,e}_t+\bar B^{u,e}_t\bar B^{v,e}_t\bigr)$.
   Then $g'_{G,q}=Z_{G,q}$ on $W$, with $ew$ additions.
5. *Consequence.* The lower bounds of N41, items 8, 10 and 13, are statements about every
   computation whose slot tensor is the graph tensor. Read in $B$ (slot tensor $A^B$),
   those statements are false: size $O(eq)$, and $O(e\log q)$ in the bit form, suffices
   for every graph, against $q^{c\log d}$, $q^{\Omega(\sqrt h)}$, $q^{\Omega(\sqrt r)}$.
   The price of the witness is the same in both rings, $2ew$. What fails is the
   decomposition of a small computation into terms of low rank across *slot*
   bipartitions.
6. *Three wordings of the mechanism.*
   (a) *Vertex splitting.* In $R$ a variable $X_{v,\alpha}$ is one token that carries the
   labels of all edges at $v$. With $x=x\cdot x$ the token is copied, one copy per edge,
   and each copy is read through a marginal. A graph with all vertices split is a perfect
   matching of half-edges; its state sum is a product of $e$ dot products.
   (b) *Rank-one tables.* On $W_1$ every table is a single entry, a rank-one array. On
   rank-one matrices iterated multiplication is a product of dot products.
   (c) *Derivative against difference.* $g_{G,q}$ vanishes to order $\deg(v)$ along slot
   $v$ at the origin, so its mixed first derivative is $0$; its mixed difference is the
   graph tensor.
7. *On the whole cube* $g_{G,q}\ne Z_{G,q}$ (table in section 9). The Boolean function
   $Z_{G,q}$ on $\{0,1\}^X$ is another object: its restriction to $W$ is easy, and the
   slot tensor does not see the rest.
8. *The degree obstruction of item 14 fails in $B$ as well:* the $\deg(v)\,q$ marginals of
   a slot generate its $q^{\deg(v)}$ table entries by multiplication on $W$.
9. *Re-reads on a path.* Cut a path of $d$ vertices at $\rho$ inner vertices
   ("junctions"). Multiply the formal state sums of the segments, each segment reading a
   junction through a marginal. The product agrees with $Z$ on $W$; its monomials with
   one variable per slot have exponent 2 exactly at the junctions. Formula size
   $(\rho+1)\,q^{O(\log(d/(\rho+1)))}$. Each re-read is worth one cut of the path.

## N45. What survives

**Status.** Derived. Claim 4 partly computed (check H).

1. *Read-once computations.* Call a computation over $B$ *slot-read-once* if at every
   product gate the two factors, taken in $B/J$, have components only on disjoint sets of
   slots. Then the rule of N42, claim 3, holds at every gate, with supports in the place
   of degrees, and items 7, 9, 11 of N41 hold with the same proofs. So the bounds of
   items 8, 10, 13 hold for slot-read-once computations over every field, $\mathbb F_2$
   included. This is a set-multilinear statement; how much of it is in print is a
   question for K-23.
2. *Balanced covers.* For every circuit over $B$ with $s$ gates and inputs,
   $$A^B(f)=\sum_{\substack{d/3<|\beta|\le2d/3\\ O\subseteq\beta}}T_{\beta,O},\qquad
   \operatorname{rank}_{\beta\mid V\setminus\beta}(T_{\beta,O})\le s\,q^{\deg(O)} ,$$
   at most $3^d$ terms. (Peel as in item 7, with supports for degrees; the multiplier of
   a retained node $(v,\beta)$ has components on sets $\gamma\supseteq V\setminus\beta$;
   $O=\gamma\cap\beta$.) The terms with $O=\emptyset$ are those of the formal lemma.
3. *How much overlap the cut lemma tolerates.* If all terms with $\deg(O)>t$ vanish, item
   6 gives $\log s\ge w(\sqrt b/2-t)$, with $b$ the least boundary of a balanced set.
   (Item 6 is stated for $2^d$ summands; its proof, as I read it, allows $2^{O(d)}$.) So
   overlap is harmless up to total degree about $\sqrt b/2$: none on a path, about
   $\sqrt r/14$ vertices on an $r\times r$ grid.
4. *Linear scale.* For formulas over functions on $W_1$ whose leaves are functions of one
   slot: an entrywise product of rank-one tensors has rank one, so the tensor rank is at
   most $2^{\#\text{additions}}$. Hence
   $\#\text{additions}\ge\log\operatorname{rank}\ge w\cdot\operatorname{maxcut}(G)$. For
   bipartite $G$ and $q=2^w$ this is $ew$, and $g'_{G,q}$ attains it: the minimum is
   exactly $ew$. The price argument gives the weaker $2ew\le\delta(S)\cdot\#\text{additions}$.
   So in $B$ the method measures size linearly in the price; in $R$ it measures the
   logarithm of size.
5. *Why a price of this kind cannot charge a re-read.* By item 4 (i) a price does not
   increase under one linear map per site. The multiplication of a slot of $B/J$,
   $e_i\otimes e_j\mapsto\delta_{ij}e_i$, is such a map. So
   $H(T\circ T')\le H(T\otimes T')=H(T)+H(T')$ for the entrywise product $\circ$, and
   nothing better holds in general. In $R/I$ the multiplication on $M_v\otimes M_v$ is
   zero. Also, with one site per slot, the $d$-party table of $Z_{G,q}$ on the whole cube
   and the graph tensor are images of each other under local linear maps, so they have
   the same price.

## N46. Reading for trail C1

**Status.** Reading; items 2 and 5 conjectural; class statements from memory.

1. *What the formula theorem is, in the trail's terms.* A path of $2^k$ vertices is a
   balanced tree of $k$ levels of matrix products. Item 13 says that every level costs
   depth $\Omega(\log q)$, for $k\le\tfrac13\log\log q$. Against the number of variables
   the bound is superpolynomial. It is the formal counterpart of the target statement
   itself (formulas against branching programs), not of a composition lemma at the scale
   of the floor $a(k)\ge k\log m$ (N32, claim 2).
2. *The Boolean counterpart.* Over $\mathbb F_2$ the function $Z_{\text{path},q}$ on the
   whole cube is iterated matrix multiplication, which lies in $\oplus\mathsf L$
   (memory). A bound like item 13 for that function would give
   $\mathsf{NC}^1\ne\oplus\mathsf L$, hence $\mathsf{NC}^1\ne\mathsf P$. By N44 the
   witness of the source cannot serve: it lives on $W$, where the function is a product
   of local checks.
3. *Clean accounting: where it holds.* In $R$, by the grading (N42). In monotone games,
   by the normalisation of sheet K-02 (Lemma 8.1 of Karchmer, Raz, Wigderson 1995). In
   strong composition, by definition (sheet K-03b). It fails with negations (mute rows,
   N38) and in $B$ (overlap terms, N43). In each failing case the obstacle is a class of
   legitimate contributions that the clean accounting does not charge. This is an analogy,
   not a theorem. It is not exact: a clean formula for $f\diamond g$ re-reads rows as
   often as the outer formula repeats a variable, so composition is not slot-read-once
   with rows as slots.
4. *Linear use.* The grading enforces that each term uses each slot once (contraction is
   forbidden; weakening is the constant term). $B$ adds contraction, $x=x\cdot x$. The
   theorems of the source are theorems about computation without contraction.
5. *What a Boolean analogue would need.* A functional that is not monotone under the
   diagonal map of N45, claim 5: that is, a preorder smaller than restriction, in which
   maps inside one slot have a cost. Whether a duality theorem of Strassen type exists for
   such a preorder, or for Boolean functions under $\diamond$, is the question of Z-27.

**Audit** (the chair's line of 13 Dec 2026; the draft gives none). N41: K-22. N43 to
N45: K-23, K-24, K-25. N46, item 5: Z-27. N42, and N46, items 1 to 4: no row of the
draft names them; see "Chair's notes" of `e2/BOARD.md`.

## Origin of N47 to N57

Taken in by the chair on 13 Dec 2026 from `WP-K1-ADD2.md`, addendum 2 to work package
K1, which the owner added by hand. N47 to N57 are the seeds of its section 2, word for
word. Its paragraph "Words" follows here, word for word. In these seeds "this file" is
`WP-K1-ADD2.md`, "the package" is `WP-K1.md`, and "sheet K-15" is the work of issue
K-15. The seeds are claims of the analysis session. None is audited. The file says of
itself: "Statements marked "memory" were not read in a source by the analysis session.
No source named in section 5 was read in full by the analysis session."

**Words.** A *refuter* for a kernel $h$ on $m$ bits is a family of formulas for
$h^{\diamond k}$ of depth $C\,(m+k\log m)$ for a constant $C$. The *rule* says that the
depth is about $k\,D(h)$. The *floor* is N32, claim 2. Live, mute and dead rows are as in
N38.

## N47. The anatomy of a refuter

**Status.** Derived by the analysis session on 13 Dec 2026. Not audited.

**Setting.** $f$ on $m$ bits and $g$ on $n$ bits, both depending on all their inputs.
Alice holds the matrix $X$ with $(f\diamond g)(X)=1$, Bob holds $Y$ with
$(f\diamond g)(Y)=0$.

**Claims.**

1. *The hard family.* Take the inputs where every row with equal inner values is dead:
   $g(X_i)=g(Y_i)$ implies $X_i=Y_i$. On them every valid answer lies in a live row. So a
   protocol that beats the rule beats it on this family, where composition and strong
   composition are the same game. Mute rows are the obstacle of the prover: a leaf is a
   rectangle, and a rectangle spanned by inputs of the family contains pairs with mute
   rows. They are not a resource of the refuter. What the refuter can use is the
   correlation: the two matrices agree exactly on the rows where the one-bit values
   agree.
2. *The cut.* Cut a formula for $f\diamond g$ at depth $\tau$ below the root. It reads
   $\mathrm{Top}(G_1,\dots,G_r)$ with $\mathrm{Top}$ of depth $\tau$. Then some $G_\ell$
   depends on at least $D(f)-\tau-\lceil\log m\rceil$ rows. For every row, some $G_\ell$
   depends on at least $D(g)-\tau-\lceil\log n\rceil$ entries of that row. Proof: restrict
   every row to two fixed strings that differ in one position; the formula becomes one for
   $f$. Then fix all rows but one so that this row decides; the formula becomes one for
   $g$. A function of $t$ variables has depth at most $t+\lceil\log t\rceil$.
3. *The leaves.* Every row of variables carries at least $L(g)$ leaves. Every column
   carries at least $L(f)$ leaves. So $L(f\diamond g)\ge\max(m\,L(g),\,n\,L(f))$.
4. *Reading.* In a refuter $\tau=O(\log m)$, and the parts $G_\ell$ have depth at most
   about $D(h)$. So the outer work is done at the bottom, on raw input bits and in
   parallel with the inner work, by parts that are spread over about $D(h)$ rows. In the
   composed formula that work is done on top, on inner values. A formula at the floor uses
   almost every leaf twice: once for its row and once for its column.

**Audit.** K-27.

## N48. The price of a one-bit interface

**Status.** Derived, 13 Dec 2026. Not audited.

**Claims.**

1. *Guessing the interface.* Let $f_c$ be $f$ with its first $t$ inputs fixed to
   $c\in\{0,1\}^t$. Then
   $D\big(f(g(X_1),\dots,g(X_t),y)\big)\le t+\lceil\log(t+1)\rceil+\max\big(D(g),\max_c D(f_c)\big)$.
   Once the interface is guessed, the two hard parts run in parallel.
2. *The price.* Let $C_1(f)$ be the least number of subcubes that cover $f^{-1}(1)$. A
   formula for $f\diamond g$ of the shape "OR over $\ell$ of AND over $i$ of ($g$ or
   $\neg g$ applied to row $i$)" has at least $C_1(f)$ terms, and
   $\lceil\log C_1(f)\rceil\ge D(f)-\lceil\log m\rceil$. So guessing the interface and
   checking it costs at least $D(f)+D(g)-\lceil\log m\rceil$.
3. *The rule, restated.* $t$ bits of interface cost $t$ in depth, up to $t\approx D(f)$.
4. *Superposition of rows.* Alice sends the sum mod 2 of all her rows. Bob compares it
   with his. A column where the two sums differ has an odd number of differing entries,
   and a search by parities on that column finds one. On inputs of the hard family of N47
   where some column has an odd number of differing entries, the game of $f\diamond g$
   costs at most $n+\lceil\log n\rceil+2\lceil\log m\rceil$, whatever $f$ and $g$ are:
   there is no outer game at all.
5. *Why claim 4 is no refuter.* It fails when the differences of the live rows cancel.
   For a generic kernel the adversary can arrange that. To find a set of rows without
   cancellation is, in the simplest case, the game of $f$ with parities at the leaves.
   That saves at most $2\lceil\log m\rceil$ against $D(f)$ (N53, claim 2).

**Audit.** K-27.

## N49. A refuter for a wide interface

**Status.** Derived, 13 Dec 2026. Not audited. In print: not searched. The classical
relative is addition by carry-save adders (memory).

**Definition.** Let $\pi$ be a permutation of $\{0,1\}^c$. The kernel
$H(u,v)=\pi\big(\pi^{-1}(u)\oplus\pi^{-1}(v)\big)$ has two inputs and one output of $c$
bits each. $D$ of a map is the largest depth of one of its output bits.

**Claims.**

1. $H^{\diamond k}(x)=\pi\big(\bigoplus_i\pi^{-1}(x_i)\big)$, the sum over the $2^k$
   leaves. So $D(H^{\diamond k})\le 2c+2\lceil\log c\rceil+2k$ for all $k$.
2. For all but a vanishing fraction of $\pi$, $D(H)\ge c-\log\log c-O(1)$. Proof by
   counting: two permutations give the same kernel only if they differ by a linear map.
   So there are at least $2^{c2^c-1.45\cdot2^c-c^2}$ kernels. There are at most
   $2^{cs\log(32c)+c\log s}$ tuples of $c$ formulas of size $s$ on $2c$ variables.
3. So $D(H)=\Theta(c)$ and the depth per level is at most 2. The hardness sits in the
   encoding, and it telescopes: $\pi^{-1}\pi$ cancels at every interface.
4. *Reading.* Hardness of encoding telescopes. Hardness of combination does not. A
   kernel with a one-bit output has no encoding to be hard: the only recodings of one bit
   are the identity and the negation (N51).

**Audit.** K-27.

## N50. Where refuters exist

**Status.** Derived, 13 Dec 2026, from N49, from the package `WP-K1.md` and from sheet
`notes/m/M-07`, section 2.4. Not audited. Claim 3 needs K-07.

**Claims.**

1. *Threshold 2.* The kernel K1 of the package saves about $\log\log n$ per level. The
   road is advice fixed before the input. The ceiling of the package caps this road at
   about $\log m$ per level.
2. *Wide interface.* N49. The road is the wires of the interface.
3. *Memory.* Sheet M-07 records that tree evaluation is in logarithmic space (Cook and
   Mertz, journal version, Theorem 6.4). For values of one bit and fan-in $m$ the input of
   $T_{m,k}$ has length $2^m+m^k$, so logarithmic space is $O(m+k\log m)$. Then
   $h^{\diamond k}$ has a branching program of size $2^{O(m+k\log m)}$ for every kernel
   $h$. In that model every kernel is refuted. K-07 must confirm the theorem for these
   parameters (values of one bit, large fan-in, one table for all nodes).
4. *The ring.* The lower bounds of N41 for formal polynomials do not pass to the Boolean
   ring (N44). Tree evaluation is the Boolean collapse of the tree theorem of N41.
5. *Consequence.* The target of the bridge is the gap between formula depth and
   logarithmic space. A proof of the rule for formulas must fail for branching programs.
   So it must use that a formula has no memory: in the game, every bit ever exchanged is
   counted.

**Audit.** K-07, K-29.

## N51. The interface map. One bit is circular

**Status.** Derived, 13 Dec 2026, on a question of the owner ("elaborate the one-bit
obstruction"). Not audited.

**Setting.** A kernel $h$ on $m$ bits with one output bit. A *factorization* is
$h=\rho\circ\nu$ with $\nu:\{0,1\}^m\to R$, $\rho:R\to\{0,1\}$ and
$R\subseteq\{0,1\}^c$. The *interface map* is $M=\nu\circ\rho^{\times m}:R^m\to R$.

**Claims.**

1. $h^{\diamond k}=\rho\circ M^{[k-1]}\circ\nu^{\times m^{k-1}}$, where $M^{[j]}$ is the
   tree of $j$ levels of $M$. So
   $D(h^{\diamond k})\le D(\rho)+(k-1)\,D(M)+D(\nu)$. This is the scheme of N49: there
   the interface map is the sum mod 2.
2. For a one-bit kernel, the $j$-th output bit of $M$ is the one-bit composition
   $\nu_j\diamond\rho$ of the $j$-th bit of $\nu$ with $\rho$.
3. $D(M)\ge\max\big(D(\rho),\max_j D(\nu_j)\big)\ge D(h)/2$. Proof: fix all blocks but
   one so that a bit of $\nu$ depends on the free block; this gives $\rho$ or its
   negation. Let every block range over two points $r^0,r^1$ with $\rho(r^b)=b$; this
   gives $\nu_j$ by a projection. Last, $D(h)\le D(\rho)+D(\nu)$.
4. So no factorization of a one-bit kernel gives less than $(k+1)\,D(h)/2$ by claim 1.
   It gives less than the rule only if some composition $\nu_j\diamond\rho$ across a
   one-bit interface is itself far from additive. The scheme is circular for one bit.
5. For the wide kernel of N49 the interface map is not a composition across one bit. It
   passes $c$ wires, and the two hard maps on the two sides are inverse to each other.

**Audit.** K-28.

## N52. Independent node inputs. Three kinds of bootstrap

**Status.** Derived, 13 Dec 2026, on a question of the owner ("can't this be covered by
the bootstrap?"). Not audited. Claim 4 is a reading of the package and must be checked
against its lemma on one-sided coins.

**Setting.** An input of $h^{\diamond k}$ is a tree of $k$ levels and fan-in $m$ with
bits at the leaves. For an inner node $v$, $z_v\in\{0,1\}^m$ is the string of the values
of its children, and the value of $v$ is $h(z_v)$.

**Claims.**

1. *Independence.* The inputs correspond one to one to the labellings $(z_v)_v$ with
   $h(z_w)=(z_v)_i$ whenever $w$ is the $i$-th child of $v$. So, given the value $b$ of
   $v$, the string $z_v$ ranges over all of $h^{-1}(b)$, whatever the labels outside the
   subtree of $v$ are. Given $z_v$, the subtrees of the children of $v$ are independent.
   A node passes one bit upward and nothing else.
2. *Consequence.* Whatever a node has beyond its value (a seed, a mode, a certificate,
   which point of $h^{-1}(b)$ it realizes) is independent of everything above it and
   beside it. A kernel cannot force two nodes to share it.
3. *Bootstrap of the first kind: about the kernel.* Anything that depends on $h$ alone is
   free, because formulas are not uniform. $D(h)$ is what remains after it.
4. *Bootstrap of the second kind: advice about the input.* This is K1. It amortizes the
   union bound over the inputs of a node, about $\log m$ per level (the ceiling of the
   package). It does not amortize the information which coin is good at this node: by
   claim 1 that is new at every node. It needs coins whose quality depends on the input of
   one player only.
5. *Bootstrap of the third kind: a seed inside the kernel.* Write $h(s,y)=g_s(y)$ with
   $s\in\{0,1\}^r$. Every function has this form. Every node has its own seed, made of
   $r$ one-bit children, and by claim 1 the seeds of different nodes are independent. So
   the seed is paid at every level. If all nodes are given one common seed, the function
   is no longer $h^{\diamond k}$. It is the function $T_{m,k}$ of N7 with the seed as the
   table.
6. *Where a shared region exists.* In $T_{m,k}$ the table is common to all nodes. It is
   the only such region. Both players read it and none can write to it.

**Audit.** K-28.

## N53. The hardness of the game is the cost of determinism

**Status.** Derived, 13 Dec 2026. Not audited. Claims 1 and 2 are folklore (memory).

**Setting.** $f$ on $N$ bits, not constant. The game: Alice holds $x\in f^{-1}(1)$, Bob
holds $y\in f^{-1}(0)$, they must name a position where $x$ and $y$ differ.

**Claims.**

1. With public coins and no error the game costs at most $2\lceil\log N\rceil+4$ bits in
   expectation, for every $f$. Protocol: draw a random set $S$ of positions and exchange
   the parities of $x$ and $y$ on $S$, until they differ. Then halve $S$ and exchange
   parities, $\lceil\log N\rceil$ times. With a guess the game costs
   $\lceil\log N\rceil+1$.
2. Let $D_\oplus(f)$ be the depth of $f$ over formulas whose leaves are parities of
   variables and their negations. Then
   $D_\oplus(f)\le D(f)\le D_\oplus(f)+2\lceil\log N\rceil$. In the game, $D_\oplus(f)$
   is the cost of agreeing on a set $S$ on which the parities of $x$ and $y$ differ.
3. Restricted to pairs at Hamming distance at most $d$, the game costs at most
   $d\,\lceil\log(N+1)\rceil+\lceil\log N\rceil+1$, for every $f$. Protocol: Alice sends
   the syndrome of $x$ in a code that corrects $d$ errors; Bob then knows $x$.
4. *Reading.* No bound on information, on the size of rectangles or on covers sees the
   hardness of a kernel: by claim 1 all of $D(h)$ beyond $O(\log m)$ is the cost of
   doing without coins. The rule says that this cost adds up over the levels. K1 is a
   case where a part of it does not add up (N52, claim 4).
5. *Reading.* By claim 3 the hardness of a kernel sits on pairs $(a,b)$ that are far
   apart. In the composition these are outer inputs with many live rows. So the hard
   inputs leave the protocol a choice among many live rows. Whether that choice can save
   depth is not excluded by anything in this file.

**Audit.** K-28.

## N54. Formulas at the floor

**Status.** Derived, 13 Dec 2026. Not audited. Sharpens N47, claims 3 and 4.

**Setting.** $\Phi$ is a formula for $f\diamond g$, with $f$, $g$ as in N47. $o_{ij}$ is
the number of leaves of $\Phi$ that read $X_{ij}$.

**Claims.**

1. $\sum_j o_{ij}\ge L(g)$ for every row $i$, and $\sum_i o_{ij}\ge L(f)$ for every
   column $j$.
2. In the composed formula $o_{ij}=o^f_i\,o^g_j$, where $o^f_i$ and $o^g_j$ count the
   leaves of the formulas for $f$ and $g$. A formula for $h\diamond h$ with at most
   $C\,m\,L(h)$ leaves has $\sum_j o_{ij}\le 2C\,L(h)$ for at least half of the rows.
3. *Contexts.* Fix a row $i$ and values $Z$ for the other rows such that $f$ depends on
   its $i$-th input there. The restricted formula computes $g(X_i)$ or its negation and
   keeps leaves of row $i$ only, at least $L(g)$ of them. In the composed formula a
   context can keep as little as one copy of the formula for $g$, a fraction $1/o^f_i$ of
   the leaves of the row. In a formula with $\sum_j o_{ij}\le 2C\,L(g)$ every context keeps at least the
   fraction $1/(2C)$. The same holds for columns and $f$.
4. *Reading.* At the floor one set of leaves serves all contexts of a row, and one set
   serves all contexts of a column. Each leaf belongs at once to a nearly optimal formula
   for the inner function and to a nearly optimal formula for the outer function. The
   composed formula is the opposite extreme: one copy per context.

**Audit.** K-28.

## N55. No self-similar square for a random kernel

**Status.** Derived, 13 Dec 2026. Not audited. Complements N36.

**Claims.**

1. Let $h$ be uniform among the functions on $m\ge6$ bits and let
   $\sigma:\{0,1\}^{m\times m}\to\{0,1\}^m$ be fixed. Then
   $\Pr[\,h\diamond h=h\circ\sigma\,]\le 2\,(3/4)^{2^{m-3}}$.
2. Proof. For points $r\ne r'$ and $c\in\{0,1\}^m$ let $X(r,r';c)$ have row $i$ equal to
   $r$ if $c_i=0$ and to $r'$ if $c_i=1$, and let $\tau(c)=\sigma(X(r,r';c))$. If
   $h(r)=0$ and $h(r')=1$, the identity forces $h(\tau(c))=h(c)$ for all $c$. If
   $h(r)=1$ and $h(r')=0$, it forces $h(\tau(c))=h(\bar c)$ for all $c$. One of the two
   cases has at least $2^{m-1}$ strings $c$ for which the two arguments differ. Take
   $2^{m-3}$ disjoint pairs and reveal $h$ on them. With probability at least
   $1-(3/4)^{2^{m-3}}$ some pair is in its bad case. Then at least $2^{m-2}$ equations
   $h(u)=h(\varphi(u))$ with $\varphi(u)\ne u$ have $u$ outside the revealed points. Each
   $u$ has one equation, and a cycle loses one, so their rank in the values not revealed
   is at least $2^{m-3}$.
3. There are at most $2^{m2^d(3+2\log m)}$ maps $\sigma$ whose $m$ output bits have
   depth at most $d$. So for all but a vanishing fraction of $h$ there is no $\sigma$
   with $h\diamond h=h\circ\sigma$ and all output bits of depth at most
   $m-\log m-\log\log m-7$.
4. *Reading.* The map $\sigma=h^{\times m}$ has depth $D(h)\approx m-\log\log m$. So a
   generic kernel has no self-similar square except through maps that are within about
   $\log m$ of computing the kernel on every row.
5. *Open.* The wider form $h\diamond h=\Phi\circ\Sigma$, with $\Sigma$ of $O(m)$ output
   bits of small depth and $\Phi$ free. Counting allows it when $\Sigma$ has at least $m$
   output bits. A sketch of an argument gives probability $2^{-2^{\Omega(m)}}$ for a fixed
   $\Sigma$: a fibre of $\Sigma$ on which $h\diamond h$ must be constant contains, in
   projection, a box with two values in each of about $m/2$ rows. This is not written
   out.

**Audit.** K-28.

## N56. Three targets, the pattern, and what a proof must use

**Status.** Derived, 13 Dec 2026, on a question of the owner: whether the failed designs
show a pattern that would preclude a refuter of size $n(\log n)^k$, with $n=2^m$. Not
audited. Claims 5 and 6 quote results from memory; K-29 must source them.

**Claims.**

1. *Size and depth.* A formula of size $s$ has depth at most a constant times $\log s$
   (the constant is about 1.8; memory), and a formula of depth $d$ has size at most $2^d$. So "size $n^{O(1)}(\log n)^{O(k)}$" and
   "depth $O(m+k\log m)$" are the same statement. The rule predicts size $n^{\Omega(k)}$.
2. *Three targets.* (T1) Every kernel has depth per level at least $D(h)-O(\log m)$.
   (T2) Almost every kernel has. (T3) The bridge of N7: for the $m$ and $k$ it needs,
   $D(T_{m,k})\ge k\,t(m)$ with $t=\omega(\log m)$; it follows if some kernel has
   $D(h^{\diamond k})\ge k\,t(m)$. One hard kernel at the floor refutes T1. It does not
   refute T2 or T3. T3 falls only if every kernel is at the floor for those $m$ and $k$.
3. *The pattern.* Every design that saved depth carried something across the interface
   by a road other than communication at the node. Four roads were found. (a) Advice
   fixed before the input: it carries the union bound, and it is capped at about
   $\log m$ per level (N50, claim 1). (b) Wires: a wide interface carries an encoding
   (N49). (c) Memory: it carries everything (N50, claim 3). (d) Coincidence in the input:
   a superposition of rows works when the rows do not interfere (N48, claim 4), and for a
   kernel without regularity the adversary makes them interfere.
4. *What never crossed.* Which point of $h^{-1}(b)$ a node realizes. By N52, claim 1,
   this is independent from node to node, and by N53 it is what the hardness of a kernel
   consists of. Every kernel with a regularity that made road (d) work was easy: exact
   self-similarity (N36), a homomorphism to two elements, a threshold, a medial law.
   No hard kernel with such a regularity was found.
5. *What the pattern does not give.* It does not preclude a refuter. To preclude one is
   to show that (a) to (d) are the only roads: that no message can serve the outer game
   and, at once, the inner game of a row that is not yet chosen. In print this is known
   when the inner part is the universal relation, when it is parity, and for strong
   composition (memory: Gavinsky and others 2017; Håstad 1998 and Dinur, Meir 2018; Meir
   2023). There the inner hardness survives the loss of a few bits of information. The
   hardness of a generic kernel does not: two bits make a rectangle monochromatic.
6. *What a proof must do.* (i) It cannot count: there are $2^{2^m}$ functions
   $h^{\diamond k}$ and far more formulas of size $2^m$. (ii) It cannot use a measure
   that is convex, submodular or given by a linear program: these stop at about $N^2$ for
   $N$ variables, that is $2\log m$ per level (memory: Hrubeš and others 2010; Razborov
   1992; Karchmer and others 1995). (iii) It must fail for branching programs (N50). (iv)
   It must fail for wide interfaces (N49). (v) It must leave room for K1: its conclusion
   can be $D(h)-O(\log m)$ per level and no more. (vi) It must handle the hard family of
   N47 and the choice among live rows of N53, claim 5.
7. *One more fact from print (memory).* The multiplexer relation is complete for this
   approach: the rule for the composition of every $f$ with the multiplexer relation
   implies that polynomial time is not contained in logarithmic depth (Meir 2020). The
   game of $T_{m,k}$ on equal tables is of this kind. For a fixed table the two players
   know it, so the cost is the largest $D(h^{\diamond k})$ over all kernels.
8. *A shape test for any candidate refuter.* It is a superposition scheme that survives
   interference, for a kernel without the regularities of claim 4. By N54 it is a
   formula in which one set of leaves per row serves all contexts.

**Audit.** K-29 (claims 5 to 7). K-28 (the rest).

## N57. Computed: the monotone depth of $\mathrm{MAJ}_3\diamond\mathrm{MAJ}_3$

**Status.** Computed by the analysis session on 13 Dec 2026, by two programs that agree
(C, 2 s; Python with numpy, 26 s). Not audited. Closes one half of an open cell of sheet
K-15.

**Setting.** $F=\mathrm{MAJ}_3\diamond\mathrm{MAJ}_3$ on 9 variables. Monotone formulas:
AND and OR of fan-in 2, variables at the leaves. $F$ has 27 minimal ones and 27 maximal
zeros. A monotone function equals $F$ if and only if it is 1 on the former and 0 on the
latter. So a monotone function is recorded by 54 bits, and AND and OR act bit by bit.

**Claims.**

1. There are 81, 3165 and 2283029 such records for depth at most 1, 2 and 3.
2. A monotone function of depth at most 3 that lies below $F$ accepts at most 4 of the 27
   minimal ones (613 records lie below $F$).
3. A monotone function of depth at most 4 below $F$ accepts at most 8 of the 27 if its
   top gate is OR, and at most 12 if its top gate is AND. The value 12 is attained (369
   pairs); no pair reaches 13.
4. $F$ is self-dual, so a formula of depth 5 can be taken with top gate OR. Its two
   parts lie below $F$ and accept at most $12+12=24<27$ minimal ones. So $F$ has no
   monotone formula of depth 5. With the formula of depth 6 of sheet K-15:
   $D_{\mathrm{mon}}(F)=6=2\,D(\mathrm{MAJ}_3)$.
5. Counting leaves does not give this: the formula of sheet K-15 has 25 leaves, and
   depth 5 has room for 32.
6. *Open.* The depth of $F$ over the basis with negated variables. A search by a SAT
   solver ran into its time limit of 210 seconds at depth 5, and also at depth 6, where a
   formula exists. So that search decides nothing. Also open: the exact number of leaves
   of $F$, between 16 and 25.

**Audit.** K-30.

## Origin of N58 and N59

Taken in by the chair on 14 Dec 2026 from `WP-K2.md`, work package K2 ("the game on
trail C1"), on the owner's word of that day (`notes/gates/e2-owner-word-2026-12-14.md`).
N58 and N59 are the seeds of its section 2, word for word. In these seeds "the package"
is `WP-K1.md`, and "K-32" to "K-34" are issues of `WP-K2.md`. The seeds are claims of
the analysis session. None is audited. The file says of itself: "Statements marked
"memory" were not read in a source by the analysis session. No source of section 11 was
read in full by the analysis session."

## N58. One-sided restrictions of a generic kernel stay hard

**Status.** Derived by the analysis session on 13 Dec 2026. Not audited. In print: not
searched. Claim 4 uses a bound from memory.

**Claims.**

1. *Counting.* For all but a vanishing fraction of the functions $h$ on $m$ bits: every
   formula $\varphi$ of depth $d$ with $\varphi\le h$ accepts fewer than
   $2^d(3+\log m)+2m$ inputs, and the same holds with $\neg h$ in place of $h$. Proof:
   there are at most $(8m)^{2^d}$ formulas of depth at most $d$. A fixed $\varphi$ that
   accepts $w$ inputs lies below a uniform $h$ with probability $2^{-w}$. Sum over the
   formulas with $w\ge2^d(3+\log m)+2m$ and over $d\le2m$.
2. *One side fixed.* For such $h$, let $G\subseteq h^{-1}(1)$ have at least $4m$
   elements. Every protocol that solves the game of $h$ on the pairs of
   $G\times h^{-1}(0)$ costs more than $\log\#G-\log\log m-3$. The same holds for
   $G\subseteq h^{-1}(0)$ against $h^{-1}(1)$. Proof: a protocol of cost $c$ gives a
   formula of depth $c$ that is 1 on $G$ and 0 on $h^{-1}(0)$. It lies below $h$.
   Apply claim 1.
3. *Both sides.* Nothing of the kind holds when both sides are restricted. The pairs
   with $x_1=1$ and $y_1=0$ are about a quarter of all pairs, and on them the game
   costs 0.
4. *The architecture of K1 on a generic kernel.* A *one-sided scheme* is a list of
   protocols $P_j$ with sets $G_j\subseteq h^{-1}(1)$ such that $P_j$ solves the game on
   $G_j\times h^{-1}(0)$; one player names $j$, then $P_j$ runs. At a node of value 0
   the mirrored scheme is used. If the sets of a list $S$ cover $U$, then
   $\log\#S+\max_j c(P_j)>\log\#U-\log\log m-3$: some set of the list holds at least
   $\#U/\#S$ elements of $U$; apply claim 2 to it. If that set has fewer than $4m$
   elements, use instead that a formula below a generic $h$ that accepts an input has
   depth at least $\log m-1$, because a generic $h$ is 1 on no subcube of dimension
   above $\log m+1$. Let the scheme be used at the $N=m^{k-1}$ nodes of the lowest inner
   level of $h^{\diamond k}$, after advice of $\alpha$ bits from the same player. The
   inputs of these nodes are free, and for a generic kernel at least a quarter of the
   trees have value 1. So for some advice the lists cover at least
   $2^{m-1-(\alpha+2)/N}$ inputs of one value, and the cost at a node is more than
   $m-\log\log m-4-(\alpha+2)/N$. For $\alpha\le N$ this is $D(h)-O(1)$, by the bound
   $D(h)\le m-\log\log m+O(1)$ for arbitrary functions (memory).
5. *Reading.* The saving of K1 belongs to the threshold kernel: its game has a term of
   about $\log\log n$ that pays for coins of one side (N29). A generic kernel has no
   such term. With public coins the coordination of the two sides is free (N53,
   claim 1). The open question is its cost without coins, over many levels.

**Audit.** K-34, round 1; then an auditor.

## N59. Rates: the scale of the game

**Status.** Derived, 13 Dec 2026. Not audited. Claims 3, 5 and 6 use results from
memory; K-32 must source them.

**Definitions.** $h$ on $m$ bits, depending on all of them. $a_h(k)=D(h^{\diamond k})$
and $\ell_h(k)=\log L(h^{\diamond k})$. The *rate* is $\delta(h)=\lim_k a_h(k)/k$. The
*size rate* is $\lambda(h)=\lim_k\ell_h(k)/k$. $t^*(m)$ is the largest rate of a kernel
on $m$ bits.

**Claims.**

1. $a_h(j+k)\le a_h(j)+a_h(k)$, and the same for $\ell_h$. So both limits exist and
   equal the infima.
2. $\log m\le\lambda(h)\le\delta(h)\le D(h)\le m+\lceil\log m\rceil$. The first
   inequality is the floor (N32, claim 2). The last is the formula in disjunctive normal
   form.
3. $\delta(h)\le c\,\lambda(h)$ for a constant $c<2$, by balancing (memory).
4. For every $b\ge2$, $\delta(\oplus_b)=\lambda(\oplus_b)=2\log b$: Khrapchenko's bound
   $L(\oplus_N)\ge N^2$ (sheet K-15, 4.3) and the balanced formula. So
   $2\log m\le t^*(m)\le m+\lceil\log m\rceil$. This is the opening interval.
5. *The ceiling of the measures (memory).* A convex formal complexity measure is at
   most of order $N^2$ on $N$ variables (Hrubeš and others 2010). So no such measure
   gives a rate above $2\log m$.
6. *The rungs.* For the excluder line: (L1) a kernel of rate at least
   $(2+\varepsilon)\log m$; (L2) rate at least $C\log m$ for every constant $C$; (L3)
   rate $\omega(\log m)$, which is the bridge when it holds for $T_{m,k}$. For the
   refuter line: (U1) every kernel has rate at most $(1-\varepsilon)m$; (U2) every
   kernel has rate $o(m)$; (U3) every kernel has rate $O(\log m)$, and the bridge of N7
   falls. To the knowledge of the analysis session L1 and U1 are both open (memory).
7. *The owner's bound in these words.* With $n=2^m$, size $n\,(\log n)^k$ is size rate
   $\log m$: the floor. Parity has size rate $2\log m$. Every proved lower bound on a
   rate that the analysis session knows is at most $2\log m$. So to exclude size
   $n^{O(1)}(\log n)^{ck}$ for some $c>2$ and one kernel is rung L1, and it is already
   beyond the measures of claim 5.
8. *A candidate for L1.* $h=g\diamond\oplus_b$ with $g$ a hardest function on
   $\log b$ bits. One level has size about $b^3$ up to lower-order factors (memory:
   Andreev's function; Håstad 1998; Tal 2014). The argument by random restrictions
   gives the factor $b^2$ at every level of $h^{\diamond k}$, and loses the factor of
   $g$ at every level but one (a sketch of the analysis session, not written out). To keep it is the rule for an inner function on
   $\log b$ bits.

**Audit.** K-32 (claims 3, 5 to 8). An auditor for claims 1, 2 and 4.
