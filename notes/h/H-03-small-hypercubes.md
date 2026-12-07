# H-03. Computation over small hypercubes

Builder run of 7 Dec 2026, revised after the first audit
(`ledger/2026-12-07-H-03-auditor-1.md`; changes listed at the end). Status claimed:
**computed** for every number below, each with its script and log. Remarks marked **derived** are arguments made here and are not
audited. Small cases decide nothing asymptotic (STATE.md E3); every asymptotic remark
below is derived, never computed.

Definitions come from `notes/h/H-01-statement-sheet.md` (Sections 1, 3, 6, 7) with the
corrections of `ledger/2026-12-07-H-01-auditor-1.md`. Source: Pago 2023, arXiv
2302.05426 v1. The only passage of the source read for this run is the description of the
halved hypercube, TeX lines 2167 to 2214 (arXiv pp. 47 to 48), read in full.

## 0. Scripts and logs

| Script | Log | What | Run time |
| --- | --- | --- | --- |
| `checks/H-03_orbits.py` | `checks/H-03_orbits.log` | sizes, orbit counts, structured vectors, supporting partitions | 1 s |
| `checks/H-03_submodules.py` | `checks/H-03_submodules.log` | invariant subspaces and their full lattice | 13 s |
| `checks/H-03_circuits.py` | `checks/H-03_circuits.log` | nine circuit families (F1 to F8, with F4a and F4b), gap-table parameters | 1 s |

Each runs with `python3 -I checks/<script> > checks/<log>` from the repository root.
Plain Python, no packages. Below, [O], [S] and [C] name the three logs.

Conventions in all three scripts. A vertex of $Q_n$ is a word in $\{0,1\}^n$. An edge is
a pair $(u,i)$ with $u_i=0$; it joins $u$ and $u+e_i$. A group element is $(\pi,t)$ with
$v\mapsto\pi(v)+t$, where $\pi\in\mathrm{Sym}_n$ permutes positions. $\mathrm{Sym}_n$ is the
subgroup $t=0$; it is the stabiliser of the vertex $0^n$. $T=\mathbb F_2^n$ is the group of
translations.

## 1. The setting

Source [O], part A.

| $n$ | $\lvert V\rvert$ | $\lvert E\rvert$ | $\lvert\mathrm{Aut}(Q_n)\rvert=2^nn!$ | $\dim Z$ (cycles) | $\dim B$ (cuts) | $N=2^n(n+2^{n-1})$ | $\log_2\lvert\mathrm{Aut}\rvert/\log_2N$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | 4 | 4 | 8 | 1 | 3 | 16 | 0.750 |
| 3 | 8 | 12 | 48 | 5 | 7 | 56 | 0.962 |
| 4 | 16 | 32 | 384 | 17 | 15 | 192 | 1.132 |
| 5 | 32 | 80 | 3840 | 49 | 31 | 672 | 1.268 |

The group was built element by element; the order is $2^nn!$ and the action on edges
is faithful for every $n\le5$. The ratio continues the row of E3, which starts at
$n=8$ with 1.54. At $n\le5$ the group is smaller than $N^{1.3}$. So orbit counts at
these sizes say nothing about polynomial against superpolynomial. This agrees with E3.

## 2. Orbits of vectors

### 2.1 Number of orbits

Source [O], part B. Burnside: the number of orbits is the average of $2^{c(g)}$, where
$c(g)$ is the number of cycles of $g$ on edges. By weight: the average of
$\prod_{\text{cycles}}(1+x^{\text{length}})$.

| $n$ | orbits under $\mathrm{Aut}(Q_n)$ | orbits under $\mathrm{Sym}_n$ | $2^{\lvert E\rvert}/\lvert\mathrm{Aut}\rvert$ |
| --- | --- | --- | --- |
| 2 | 6 | 10 | 2 |
| 3 | 144 | 752 | 85.3 |
| 4 | 11 251 322 | 179 228 736 | $1.12\cdot10^7$ |
| 5 | 314 824 456 456 819 827 136 | 10 074 382 205 972 351 614 976 | $3.15\cdot10^{20}$ |

For $n=2,3$ the count was also made by enumerating all vectors; both counts agree, also
weight by weight. The counts by weight for $n=4,5$ are in [O]; they are symmetric under
$w\mapsto\lvert E\rvert-w$. At $n=5$ the count agrees with $2^{80}/3840\approx3.148\cdot10^{20}$
to the four digits that [O] prints.

### 2.2 Structured vectors

Source [O], part C. For each vector: orbit size under $\mathrm{Aut}(Q_n)$, and two readings
of "the $\mathrm{Sym}_n$ part of the stabiliser" (see Section 6, item 2):
$\mathrm{Stab}\cap\mathrm{Sym}_n$ (the stabiliser of the vector and of $0^n$), and the image of
$\mathrm{Stab}$ in $\mathrm{Sym}_n=\mathrm{Aut}(Q_n)/T$. For each, the coarsest supporting partition
$\mathrm{SP}$ and the coarsest alternating supporting partition $\mathrm{SP}_A$ (Def 70) of the
directions $\{1,\dots,n\}$. Every representative is placed at $0^n$ (subcubes through
$0^n$ spanned by the first directions; cycles starting at $0^n$).

$n=5$ (the full tables for $n=2,3,4$ are in [O]):

| Vector | weight | orbit | $\lvert\mathrm{Stab}\rvert$ | $\lvert\mathrm{Stab}\cap\mathrm{Sym}_5\rvert$ | its $\mathrm{SP}$ | image in $\mathrm{Sym}_5$ | its $\mathrm{SP}$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| star at $0^n$ | 5 | 32 | 120 | 120 | $\{12345\}$ | 120 | $\{12345\}$ |
| direction class $E_1$ | 16 | 5 | 768 | 24 | $\{1\},\{2345\}$ | 24 | same |
| $E_1+E_2$ | 32 | 10 | 384 | 12 | $\{12\},\{345\}$ | 12 | same |
| all edges $J$ | 80 | 1 | 3840 | 120 | $\{12345\}$ | 120 | same |
| one edge | 1 | 80 | 48 | 24 | $\{1\},\{2345\}$ | 24 | same |
| edges of a $k$-subcube, $k=2,3,4$ | 4, 12, 32 | 80, 40, 10 | 48, 96, 384 | 12, 12, 24 | $\{1..k\},\{k{+}1..5\}$ | same | same |
| cut of a $k$-subcube, $k=1,2,3,4$ | 8, 12, 16, 16 | 80, 80, 40, 5 | 48, 48, 96, 768 | 24, 12, 12, 24 | $\{1..k\},\{k{+}1..5\}$ | same | same |
| layer edges $j$ to $j{+}1$, $j=0..4$ | 5, 20, 30, 20, 5 | 32, 32, 16, 32, 32 | 120, 120, 240, 120, 120 | 120 | $\{12345\}$ | 120 | same |
| 4-cycle (face) | 4 | 80 | 48 | 12 | $\{12\},\{345\}$ | 12 | same |
| 6-cycle, two adjacent faces | 6 | 480 | 8 | 4 | $\{13\},\{2\},\{45\}$ | 4 | same |
| 6-cycle, antipodal hexagon | 6 | 160 | 24 | 4 | $\{13\},\{2\},\{45\}$ | 12 | $\{123\},\{45\}$ |
| 8-cycle, Gray code of a 3-cube | 8 | 240 | 16 | 2 | $\{1\},\{2\},\{3\},\{45\}$ | 4 | $\{1\},\{23\},\{45\}$ |
| 8-cycle, directions $1234\,1234$ | 8 | 240 | 16 | 2 | all singletons | 8 | $\{13\},\{24\},\{5\}$ |
| 10-cycle, directions $12345\,12345$ | 10 | 192 | 20 | 2 | all singletons | 10 | all singletons |
| Hamiltonian cycle (reflected Gray code) | 32 | 480 | 8 | 1 | all singletons | 2 | $\{1\},\{2\},\{3\},\{45\}$ |
| a matching (edge $(u,i)$, $\lvert u\rvert$ even, $i=(\lvert u\rvert\bmod n)+1$) | 8 | 960 | 4 | 2 | $\{1\},\{24\},\{3\},\{5\}$ | 4 | $\{15\},\{24\},\{3\}$ |

Findings, all computed for $n\le5$:

- $\mathrm{SP}_A=\mathrm{SP}$ for every structured vector and every $n\le5$. For $n\le4$ this
  holds by definition (no part has 5 elements). At $n=5$ no stabiliser contains
  $\mathrm{Alt}_5$ without $\mathrm{Sym}_5$.
- The two readings differ when the stabiliser contains elements $(\pi,t)$ with $t\ne0$
  whose $\pi$ is not in $\mathrm{Stab}\cap\mathrm{Sym}_n$: the antipodal hexagon, the cycles, the
  matching. The first reading depends on where the representative sits. The second
  depends only on the orbit.
- A nontrivial stabiliser can have the discrete partition: the 8-cycle $1234\,1234$ and
  the 10-cycle have $\lvert\mathrm{Stab}\cap\mathrm{Sym}_n\rvert=2$ and $\mathrm{SP}$ = all singletons,
  because the stabiliser contains no transposition. So $\mathrm{SP}$ records less than the
  group.
- Subcubes and their cuts have the partition (stars, fixed coordinates) of their word in
  $\{0,1,*\}^n$, as the sheet's Section 8 says for input gates.

## 3. Invariant subspaces

Source [S]. $F=\mathbb F_2^{E}$. $Z$ is the cycle space, $B$ the cut space, $J$ the span
of the all-ones vector, $D$ the span of the direction classes $E_1,\dots,E_n$, $D_0$
the even sums of the $E_i$, $W=J^\perp$ the even-weight vectors. $\perp$ is taken for the
dot product. The dot product is invariant, so $U^\perp$ is invariant when $U$ is.

### 3.1 Checks and named subspaces

Checked for $n=2,\dots,5$ ([S], part A): $\dim Z=\lvert E\rvert-\lvert V\rvert+1$;
$\dim B=\lvert V\rvert-1$; $Z$ = span of the 4-cycles = the invariant subspace generated
by one 4-cycle; $B$ = the invariant subspace generated by one star; $B=Z^\perp$; the
vectors fixed by $T$ are exactly $D$.

| $n$ | $\dim D$ | $\dim D_0$ | $\dim(Z\cap B)$ | $\dim(Z+B)$ | $\dim(D\cap Z)$ | $D\subseteq B$ | $J\in Z$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | 2 | 1 | 1 | 3 | 1 | yes | yes |
| 3 | 3 | 2 | 3 | 9 | 2 | yes | no |
| 4 | 4 | 3 | 7 | 25 | 3 | yes | yes |
| 5 | 5 | 4 | 15 | 65 | 4 | yes | no |

The closure of $\{0,F,Z,B,J,W,D,D_0\}$ under $+$, $\cap$ and $\perp$ has 5 members at
$n=2$ and 16 members at $n=3,4,5$. The lists with dimensions are in [S]. At $n=2$:
$Z=J=D_0$ and $B=W$.

### 3.2 The whole lattice

Method ([S], part B). Let $P$ be a Sylow 2-subgroup of $\mathrm{Aut}(Q_n)$: $T$ together
with a Sylow 2-subgroup of $\mathrm{Sym}_n$, of order 8, 16, 128, 256 for $n=2,\dots,5$
(computed). If $M\subsetneq N$ are
invariant, then $N/M$ has a nonzero $P$-fixed vector $x+M$. This is the standard fact
that a $p$-group fixes a nonzero vector of every nonzero $\mathbb F_p$-module; it is used
here without a source. Then $M+\langle Gx\rangle\subseteq N$ is strictly larger than $M$.
So the search that adds $M+\langle Gx\rangle$ for every $P$-fixed $x+M$ reaches every
invariant subspace. Each step enumerated the $P$-fixed space of $F/M$ completely. Its
dimension never exceeded 7, and no cap was hit.

Cross-checks: the same search with $T$ in place of $P$ gives the same set for
$n\le4$; for $n=3$, enumerating all 4096 vectors, taking cyclic submodules and closing
under sums gives the same 31 subspaces; the set found is closed under $\perp$ for every
$n$, and its dimension counts are symmetric under $d\mapsto\lvert E\rvert-d$. A first
version of the search had a bug (a non-linear reduction modulo $M$) and gave 368
subspaces at $n=4$; the $T$ and $P$ searches then disagreed. The bug is fixed. The
cross-checks above are on the fixed version.

| $n$ | invariant subspaces | minimal nonzero | socle | maximal proper | composition length | factors by dimension |
| --- | --- | --- | --- | --- | --- | --- |
| 2 | 5 (a chain) | $J$ | $J$ | $W$ | 4 | $1^4$ |
| 3 | 31 | $J$, $D_0$ | $D$ | $W$, $D_0^\perp$ | 8 | $1^4\,2^4$ |
| 4 | 373 | $J$ | $J$ | $W$ | 22 | $1^{12}\,2^{10}$ |
| 5 | 3151 | $J$, $D_0$ | $D$ | $W$, $D_0^\perp$ | 32 | $1^{16}\,4^{16}$ |

The lattice is complete for $n\le5$, by the argument above and the cross-checks. The
script seeks the minimal nonzero subspaces among those of dimension at most 12, and then
checks that every nonzero subspace found contains one of them ([S], "every nonzero
submodule contains one of the minimal ones listed: True" for each $n$). So no minimal
subspace was missed. The
number of subspaces by dimension is in [S]. The list of all subspaces, with names where
the closure of Section 3.1 gives one, is printed only for $n=2,3$. At $n=2$ the log names
$J$ as $D_0$ (they are equal).
The isomorphism types of the composition factors were not identified.

**Derived (not audited).** For every $n$: $T$ is a normal 2-subgroup, so it acts
trivially on every simple module. Hence every minimal invariant subspace lies in
$F^T=D$, and is a simple submodule of $D$. As a $\mathrm{Sym}_n$-module, $D$ is the
permutation module $\mathbb F_2^n$. For $n$ even, $J\subseteq D_0$ and $J$ is the only simple
submodule; then every nonzero invariant subspace of the edge space contains the all-ones
vector, and $W$ is the only maximal one. For $n$ odd, $D=J\oplus D_0$, with $D_0$ simple.
This matches the table for $n\le5$. Also derived: for an invariant subspace $U$,
$U\cap D$ is one of $0$, $J$, $D_0$, $D$, so no invariant subspace singles out a proper
set of directions.

The submodules of $D$, for every $n\ge2$ (derived; the argument is the one the first audit
gives, Evidence 5). Let $U\le D\cong\mathbb F_2^n$ be $\mathrm{Sym}_n$-invariant. If $U$ holds a
non-constant $x$, say $x_i\ne x_j$, then $x+(i\,j)x=e_i+e_j\in U$. $\mathrm{Sym}_n$ is
transitive on pairs, so every $e_k+e_l$ lies in $U$, and $U\supseteq D_0$. Otherwise
$U\subseteq\{0,j\}$, where $j=e_1+\dots+e_n$ spans $J$. Since $D_0$ has codimension 1, the
invariant subspaces of $D$ are exactly $0$, $J$, $D_0$, $D$. Now $j\in D_0$ iff $n$ is even.
For $n$ even they form the chain $0<J\le D_0<D$ ($J=D_0$ at $n=2$), so $J$ is the only
simple submodule. For $n$ odd, $J\cap D_0=0$, $D=J\oplus D_0$, and $D_0$ is simple. This
covers both parities. For any invariant $U$ of the edge space, $U\cap D$ is invariant,
hence one of the four.

## 4. Symmetric XOR-circuits

Source [C]. Each circuit has all edges available as leaves. Unused leaves are dropped.
For each circuit and each group $\Gamma\in\{\mathrm{Sym}_n,\mathrm{Aut}(Q_n)\}$ the script
computes: gates (internal nodes); orbit of the circuit under relabelling by $\Gamma$;
sensitivity $\lvert\mathcal X(r)\rvert$; fan-in dimension (Def 20, maximum over gates);
restricted fan-in dimension; children per orbit ($\max\lvert\mathrm{Orbit}_{(h)}(g)\rvert$);
parents per orbit ($\max\lvert\mathrm{Orbit}_{(g)}(h)\rvert$); $\mathrm{SP}$ and $\mathrm{SP}_A$ of
$\mathrm{Stab}_n(g)$ for every gate. Sensitivity was checked against Lemma 77 (odd number
of root-to-leaf paths) for all 36 circuits (nine families, $n=2,\dots,5$); no
disagreement. The script runs the check once under each group (72 runs), but sensitivity
does not depend on the group.

### 4.1 The families

- **F1 flat.** One gate, all edges as children.
- **F2 directions.** Root, then one gate $D_i$ per direction, then the edges of direction $i$.
- **F3 subcube DAG** (recursion over subcubes). A gate for each subcube of dimension
  $k\ge2$ (a word in $\{0,1,*\}^n$ with $k$ stars). Its children are its $2k$ facets; a
  2-subcube has its 4 edges. Root: $*^n$.
- **F4a, F4b halved hypercube.** The paper (pp. 47 to 48) labels the inputs by vertices of
  weight $n/2$. Leaves here must be edges, so two edge versions, $m=\lfloor n/2\rfloor$.
  F4a: gates are the vertices of weight $\le m-1$; children are the up-neighbours; a
  vertex of weight $m-1$ has its up-edges as leaves. F4b: gates are the vertices of
  weight $\le m$; a vertex of weight $m$ has its down-edges as leaves. Root: $0^n$.
- **F5 layer cut.** Root, then the vertices of weight $k=\lfloor(n-1)/2\rfloor$, then their
  up-edges. At $n=4$ it is the same circuit as F4a.
- **F6 even stars.** Root, then the stars of the vertices of even weight, then edges.
  $\mathcal X(r)=E$.
- **F7 ordered tree** (direction by direction, in a fixed order). $A(p)$ = all edges of
  the subcube $p*\cdots*$; children $A(p0)$, $A(p1)$ and a binary tree for the edges of
  direction $\lvert p\rvert+1$ in that subcube. A tree with fan-in at most 3.
- **F8 padded F4a.** F4a, and the root also gets every 3-subcube gate of F3 as a child
  (with the face gates below them). Each 3-subcube gate computes $\emptyset$.

In every family no two gates have the same set of children (checked). Then every
circuit automorphism is determined by its action on the leaves, so the script's
$\mathrm{Aut}(C)$ is exact (Section 6, item 3).

### 4.2 Parameters

Columns: gates; orbit of $C$ under $\mathrm{Sym}_n$ / under $\mathrm{Aut}(Q_n)$; sensitivity;
fan-in dimension (fd); restricted fan-in dimension (rfd); children per orbit and parents
per orbit under $\mathrm{Sym}_n$ / under $\mathrm{Aut}(Q_n)$.

| $n$ | family | gates | orbit | sens. | fd | rfd | children/orbit | parents/orbit |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 4 | F1 | 1 | 1 / 1 | 32 | 32 | 17 | 12 / 32 | 1 / 1 |
| 4 | F2 | 5 | 1 / 1 | 32 | 8 | 7 | 4 / 8 | 1 / 1 |
| 4 | F3 | 33 | 1 / 1 | 0 | 5 | 5 | 4 / 8 | 3 / 3 |
| 4 | F4a | 5 | 1 / 16 | 12 | 4 | 3 | 4 / 4 | 1 / 1 |
| 4 | F4b | 11 | 1 / 16 | 0 | 3 | 3 | 4 / 4 | 2 / 2 |
| 4 | F6 | 9 | 1 / 2 | 32 | 8 | 3 | 6 / 8 | 1 / 1 |
| 4 | F7 | 24 | 24 / 24 | 32 | 3 | 3 | 1 / 2 | 1 / 1 |
| 4 | F8 | 37 | 1 / 16 | 12 | 5 | 5 | 4 / 4 | 3 / 3 |
| 5 | F1 | 1 | 1 / 1 | 80 | 80 | 49 | 30 / 80 | 1 / 1 |
| 5 | F2 | 6 | 1 / 1 | 80 | 16 | 15 | 6 / 16 | 1 / 1 |
| 5 | F3 | 131 | 1 / 1 | 0 | 5 | 5 | 5 / 10 | 4 / 4 |
| 5 | F4a | 6 | 1 / 32 | 20 | 5 | 4 | 5 / 5 | 1 / 1 |
| 5 | F4b | 16 | 1 / 32 | 0 | 4 | 4 | 5 / 5 | 2 / 2 |
| 5 | F5 | 11 | 1 / 32 | 30 | 10 | 9 | 10 / 10 | 1 / 1 |
| 5 | F6 | 17 | 1 / 2 | 80 | 16 | 4 | 10 / 16 | 1 / 1 |
| 5 | F7 | 64 | 120 / 120 | 80 | 3 | 3 | 1 / 2 | 1 / 1 |
| 5 | F8 | 126 | 1 / 32 | 20 | 5 | 5 | 20 / 20 | 4 / 4 |

Rows for $n=2,3$ are in the summary table at the end of [C]. For scale, [C] prints
$2^n/n^{1.5}=2.00$ at $n=4$ and $2.86$ at $n=5$; at these sizes it is below $n$.

Sensitivity and fan-in dimension without the group, $n=6,7,8$ ([C], last section):

| family | $n=6$ | $n=7$ | $n=8$ |
| --- | --- | --- | --- |
| F3: gates, sensitivity, fd | 473, 0, 5 | 1611, 0, 5 | 5281, 0, 5 |
| F4a | 22, 0, 5 | 29, 0, 6 | 93, 0, 6 |
| F4b | 42, 0, 4 | 64, 0, 5 | 163, 0, 5 |
| F5 | 16, 60, 15 | 36, 140, 35 | 57, 280, 56 |

Balance of the sensitive edges, $\min$(ones, zeros) over the two endpoints ([C]): F4a at
$n=4,5$ is sensitive only to edges of balance 1 (between layers 1 and 2); F5 at $n=5$
only to edges of balance 2; F1, F2, F6, F7 to all edges.

### 4.3 Against the two theorems

What Thm 67 delivers (if a super- and CFI-symmetric program exists): gates
$\mathrm{poly}(2^n)$, orbit $\mathrm{poly}(2^n)$, sensitivity $\Omega(2^n/n^{1.5})$, fan-in
dimension $O(n)$. What Thm 68 excludes: polynomially many gates (in $2^n$),
$\mathrm{Sym}_n$-orbit 1, and children and parents per orbit at most $f(n)\in O(n)$, together
with sensitivity to an $\epsilon$-balanced edge for large $n$. These are asymptotic. At a fixed $n\le5$ no row can satisfy or violate
them. The column "behaviour for all $n$" is **derived** from the construction, not
computed beyond the $n$ stated.

| family | computed, $n\le5$ | behaviour for all $n$ (derived) | Thm 67 properties | Thm 68 hypotheses |
| --- | --- | --- | --- | --- |
| F1 | fd $=\lvert E\rvert$ | fd $=n2^{n-1}$ | fails item 4 | children per orbit superlinear: outside |
| F2 | fd $=2^{n-1}$ | same | fails item 4 | outside |
| F3 | sensitivity 0 for $n\ge3$ (to $n=8$); fd $\le5$; children/orbit $n$ ($\mathrm{Sym}_n$), $2n$ (Aut); parents/orbit $n-1$ | a $k$-subcube reaches each of its edges by $(k-1)!$ paths, so $\mathcal X=\emptyset$ for $k\ge3$; gates $3^n-2^n-n2^{n-1}=\Theta(3^n)$, polynomial in $2^n$ | fails item 3 | inside; consistent with Thm 68 (no sensitivity at all) |
| F4a | sensitive at $n\le5$, 0 for $n=6,7,8$ | $(m-1)!$ paths per leaf: even for $m\ge3$, i.e. $n\ge6$ | fails item 3 for $n\ge6$ | inside; consistent |
| F4b | 0 for $n\ge4$ | $m!$ paths per leaf | fails item 3 | inside; consistent |
| F5 | fd $=\binom nk$ | fd and children/orbit $\binom{n}{\lfloor(n-1)/2\rfloor}$ | fails item 4 | outside |
| F6 | fd $=2^{n-1}$ | same | fails item 4 | outside |
| F7 | orbit $n!$: 2, 6, 24, 120 | orbit $n!=2^{\Theta(n\log n)}$ | fails item 2 only | outside (orbit not 1) |
| F8 | children/orbit 20 at $n=5$, fd 5 | see Section 5 | as F4a | outside for large $n$ |

Two remarks, derived. (i) F7 fails only the orbit condition. The paper says the same of
trees (p. 47: a tree "would satisfy all properties except (maybe) the orbit-size"). (ii)
F4a at $n=4,5$ has $\mathrm{Sym}_n$-orbit 1, degrees at most $n$, and is sensitive. Thm 68
is not contradicted: its conclusion is for large $n$, and the sensitive edges are
unbalanced (balance 1). This is the small-case artefact E3 warns about: $(m-1)!=1$ for
$m=2$.

Supporting partitions of gates ([C], "SP_A shapes over gates"). In F3, F4 and F8 the
gate partitions are the word partitions of subcubes or vertices (shapes such as
$(3,2)$, $(4,1)$, $(2,2,1)$). The root has $\{[n]\}$ in every family except F7. In F7
every gate has the discrete partition. No gate in any family has $\mathrm{SP}_A\ne\mathrm{SP}$ (the script
computes $\mathrm{SP}_A$; for $n\le4$ they coincide by definition; at $n=5$ the root
partitions $\{[5]\}$ come with all of $\mathrm{Sym}_5$).

## 5. The question P2, tested

The question (sheet, Section 7, P2): does a logarithmic fan-in dimension imply a
logarithmic number of children per orbit (or conversely)? Over $Q_n$, logarithmic means
$O(n)$.

Computed ([C], "P2 test", and the table above):

- Gates with a child orbit larger than their fan-in dimension occur only in F3, F4b
  and F8. [C] gives two counts: gates, and pairs (gate, child orbit). Under
  $\mathrm{Sym}_n$, F3 has 1 such gate at $n=4$ (2 pairs) and 11 at $n=5$ (22 pairs). F4b has
  1 gate (1 pair) at $n=4$ and at $n=5$. F8 has 1 gate at $n=5$, the root, with 3 such
  child orbits. Under $\mathrm{Aut}(Q_n)$: F3 has 1, 9, 51 gates at $n=3,4,5$ (as many
  pairs), F4b 1 gate at $n=4,5$, and F8 1 gate (3 pairs) at $n=5$. Every such orbit is of
  one of two kinds ([C], "kinds", counted over pairs): all its sets
  $\mathcal X(g')$ are $\emptyset$, or they are distinct but linearly dependent. No other kind
  occurs. Examples: in F3 at $n=5$ a gate with fan-in dimension 0 has 5 children in one
  $\mathrm{Sym}_5$-orbit, all computing $\emptyset$; in F4b at $n=5$ the root's 5 children have
  distinct sets of rank 4; in F3 under $\mathrm{Aut}(Q_5)$ the 6 faces of a 3-subcube form
  one orbit of rank 5.
- F8 at $n=5$: the root has fan-in dimension 5 and a child orbit of size 20.
- No family has a gate whose child orbits all have distinct, nonzero, independent sets
  and still exceed the fan-in dimension. That is automatic: such an orbit contributes its
  full size to the rank. It is the paper's own sufficient condition (sheet, P2).

**Derived (not audited): the question needs a restriction to be meaningful.** Take any
circuit over $Q_n$ and add to its root, as extra children, all 3-subcube gates of F3
with their face gates. Each 3-subcube gate computes $\emptyset$, since each edge of a
3-cube lies in exactly two of its faces. The added gates are new nodes, one leaf per
edge is shared. Then:
(a) The root's $\mathcal X$ and the root's fan-in dimension do not change, so the
sensitivity does not change. The circuit's fan-in dimension becomes the maximum of the
old one and 5 (a 3-subcube gate has rank 5, a face gate rank 4). This stays $O(n)$.
(b) The circuit stabiliser does not shrink. If $\pi$ extends to the old circuit by
$\sigma$, extend $\sigma$ to the added gates by the action of $\pi$ on subcubes. The added
part is invariant under $\mathrm{Aut}(Q_n)$ and the root is fixed, so this is an
automorphism of the new circuit over $\pi$. Twin-freeness plays no role here. (If the
old circuit already has face gates, as F3 does, the new circuit has twins, and the
script's computation of $\mathrm{Aut}(C)$ is then no longer exact; the inclusion of
stabilisers still holds.)
(c) The gate count grows by $\binom n32^{n-3}+\binom n22^{n-2}$, which is polynomial in
$2^n$.
(d) Suppose every $\pi\in\mathrm{Sym}_n$ extends to the old circuit. By (b) every
$\pi\in\mathrm{Sym}_n$ extends to the new one, and every circuit automorphism fixes the root.
So the root's children contain the $\mathrm{Sym}_n$-orbit of each 3-subcube gate. The
3-subcube with $a$ coordinates fixed to 0 and $b$ to 1 ($a+b=n-3$) has an orbit of
$n!/(3!\,a!\,b!)\ge\binom n3$ elements, which is superlinear in $n$.
So fan-in dimension $O(n)$ does not imply children per orbit $O(n)$ for arbitrary
circuits. A meaningful form of P2 must exclude gates that
compute $\emptyset$ or children whose sets are dependent, or restrict to circuits of the
form $C(\mu)$ of Thm 21. This was checked only at $n=5$ (F8), where the effect is
20 against 5. Whether circuits $C(\mu)$ can contain such gates was not examined.

The converse direction (children per orbit $O(n)$ implies fan-in dimension $O(n)$): the
fan-in dimension is at most the number of children, that is, at most (number of child
orbits) times (children per orbit). F1 under $\mathrm{Sym}_5$ has children per orbit 30
and fan-in dimension 80; F7 has children per orbit 1 and fan-in dimension 3. Our
families give no case with small child orbits, few of them, and large fan-in dimension.

**Small cases decide nothing asymptotic.** Everything in this section is either a count
at $n\le5$ or a derived argument.

## 6. Interpretations

1. **Leaves.** The halved hypercube of the paper labels inputs by vertices. Circuits over
   $G$ must have leaves labelled by edges (sheet, Section 3). F4a and F4b are two edge
   versions; F4b keeps the paper's path count $m!$, F4a has $(m-1)!$.
2. **"The $\mathrm{Sym}_n$ part of the stabiliser"** of a vector. The paper uses $\mathrm{Sym}_n$
   acting on positions and ignores $T$ (sheet, Section 8). Two readings are reported:
   $\mathrm{Stab}\cap\mathrm{Sym}_n$ (depends on the representative; matches the paper's use
   for gates) and the image of $\mathrm{Stab}$ in $\mathrm{Aut}(Q_n)/T\cong\mathrm{Sym}_n$ (depends
   only on the orbit).
3. **$\mathrm{Aut}(C)$.** The sheet's definition allows non-rigid circuits. The script
   computes the automorphisms induced by elements of $\Gamma$, bottom up. This is all of
   $\mathrm{Aut}(C)$ when no two gates have the same set of children; this holds in every
   family (checked). It would not be exact for circuits with twin gates.
4. **Group.** Thm 68 uses $\mathrm{Sym}_n$; Thm 67 and Thm 2 speak of $\mathrm{Aut}(H_n)$.
   Every parameter is given for both.
5. **Fan-in dimension of a leaf** is 1 (Def 20). The tables give the maximum over
   internal gates. That maximum is at least 2 in every row, so counting leaves changes
   nothing.
6. **Restricted fan-in dimension** (Def 20): $\dim\{M(g)v: v\in Z\}$, computed as
   $\dim(\mathrm{span}\{\mathcal X(h)\}+B)-\dim B$, since a row acts on $Z$ through its class
   modulo $Z^\perp=B$.
7. **Supporting partitions.** $\mathrm{SP}$: transpositions inside each part lie in the
   group. $\mathrm{SP}_A$: transpositions inside parts of size below 5, 3-cycles inside parts of
   size at least 5. The script enumerates all set partitions of $[n]$ and checks that a
   unique coarsest one exists (Lemma 71); it always did.
8. **The atom convention** of the audit's O2 was not needed. No hereditarily finite set
   and no CFI-symmetric set was built; the circuits were defined directly.
9. **Orbit-wise counts** are maxima over all wires; the paper bounds every wire by one
   $f(n)$, so the maximum is the right statistic.

## 7. What was not done, and what is unverified

- The circuits $C(\mu)$ of Thm 21 were not built. That needs CFI-symmetric
  hereditarily finite sets over $Q_n$, out of reach in this run.
- The lattice of invariant subspaces was not attempted at $n=6$. The composition
  factors were not identified up to isomorphism.
- The fact that a $p$-group fixes a nonzero vector of a nonzero $\mathbb F_p$-module is used
  without a source. The simplicity of $D_0$ for odd $n$ is now argued in Section 3.2
  (derived).
- All statements about "all $n$" in Sections 3, 4.3 and 5 are derived and unaudited.
- No family satisfies all four properties of Thm 67. That is expected and says nothing
  about the open question.

Novelty: no search was made; nothing here is claimed to be absent from the literature.

## Changes after the first audit

- D1: Section 5 gave pair counts (gate, child orbit) as gate counts. Now both counts are
  given; [C] prints both, per circuit and in the summary table, under both groups.
- M1: pages corrected: the halved hypercube is on pp. 47 to 48, the tree sentence on p. 47.
- M2: `checks/H-03_submodules.py` now performs the check its comment promised (every
  nonzero subspace contains a listed minimal one); it holds for every $n$; Section 3.2
  says so.
- M3: Section 3.2 now argues the submodules of $D$ for both parities.
- M4: the padding argument in Section 5 is restated in steps (a) to (d): fan-in dimension
  of the circuit, the reason the stabiliser does not shrink, and the hypothesis that
  $\mathrm{Sym}_n$ extends.
- M5: Section 4.3 now lists the gate-count hypothesis of Thm 68, and the exact gate count
  of F3.
- M6: the matching in Section 2.2 now gives its direction index unambiguously.
- M7: Section 4 now says 36 circuits, each checked under two groups.
