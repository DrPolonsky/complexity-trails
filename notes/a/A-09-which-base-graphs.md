# A-09. Which base graphs admit the scheme of A-04

Builder note, 7 Dec 2026. Status: **derived** throughout, except the lines marked
**computed** (script `checks/A-09_generic_scheme.py`, log `checks/A-09_generic_scheme.log`).
Nothing here is audited. This note characterizes the scheme of A-04 and A-07. It makes no
claim about the literature beyond what A-08 and H-01 record.

**In one sentence.** The scheme runs on a base graph that carries a split system: a family
of vertex sets, closed under halving and invariant under the automorphisms, together with an
edge labelling. In this system the boundary of every member falls into $O(\log N)$ label
classes, and the labels on the cut of a split never occur on the boundary of the parent.

**Conventions.** $G=(V,E)$ is connected and simple. The input is the CFI graph of `STATE.md`
E1, with no $e^0e^1$ edge and no colours. Its size is $N=2|E|+\sum_v2^{\deg v-1}$. For a
$\Delta$-regular $G$ this gives $\log_2N=\log_2|V|+\Delta-1+o(1)$. For $C\subseteq V$,
$\delta(C)$ is the set of edges with exactly one end in $C$. $E(C^0,C^1)$ is the set of edges
between two disjoint sets.

## 1. The properties of $Q_n$ that A-04 and A-07 use, and where

| # | Property of $Q_n$ | Where it is used |
| --- | --- | --- |
| U1 | $Q_n$ is simple and triangle-free, with degree $n\ge3$ | A-07 Lemma 1 (Four; $2^{n-3}\ge2$ common neighbours), Lemma 2 (a third edge at $u$; no triangle), Lemma 3 (stars are injective) |
| U2 | The subcubes form a family $\mathcal F$ that contains $V$ and the singletons. It is invariant under $\mathrm{Aut}(Q_n)$, and $\lvert\mathcal F\rvert=3^n$ | A-04 §2; A-07 P6, Lemma 5; read-out at $C=V$; leaves $\nu_{\{v\}}=\tau_v$ |
| U3 | Each subcube of dimension $d\ge1$ has $d$ splits into two halves. Each half is a subcube, and the cut between the halves is nonempty | A-04 Entries (union, then TheUnique over splits); A-07 Lemma 6 item 6 |
| U4 | The boundary splits by direction: $\delta(C)=\bigsqcup_{j\notin D}E_j(C)$, with at most $n$ blocks | A-04 §2 (bold sentence); entries are tuples with one point per block; A-07 `comp`, `dr` |
| U5 | The cut of a split along $i$ is one block, $E_i(C^0)=E_i(C^1)$, and it is shared by both halves | A-04 equality test; A-07 Lemma 6 item 2, join $J$ |
| U6 | For $j\notin D$, $E_j(C)=E_j(C^0)\sqcup E_j(C^1)$, and this pair is a split of the block | A-04 $a_j\cdot_ib_j$; A-07 `prod`, Lemma 6 item 7 |
| U7 | Every block with $\ge2$ edges has a split. Single-edge blocks are the leaves | A-04 Lemma A (induction on $d$); A-07 M13a leaf branch, Lemma 6 item 8 |
| U8 | Two splits of a block commute. The four quarters are blocks, and each half is split by the other split | A-04 gluing by quarter sets; A-07 `Q`, `Cls`, M13b |
| U9 | Counts: $3^n$ subcubes, $n3^{n-1}$ blocks, at most $n=O(\log N)$ blocks per boundary | A-04 Sizes; A-07 §5.2; Lemma B gives $\lvert\nu_C\rvert=2^{k-1}$ |
| U10 | Directions, subsets of directions, subcubes and blocks are definable from the bare CFI graph, without choice and without counting | A-07 P4–P7, Lemmas 4–6 |
| U11 | $G$ is connected, and $\mathrm{Aut}(\mathfrak G^t)\to\mathrm{Aut}(Q_n)$ is onto | A-04 §1; read-out at $C=V$ |

**Why $n=2$ fails** (A-07 §2). The degree is 2, so U1 fails. The CFI graph is 2-regular,
and a rotation swaps edge atoms with gadget vertices. The objects of the scheme still work
at $n=2$ when the gadget partition is given (A-04 §7, computed). Only the preprocessing
fails.

**What "direction" does.** A direction has three uses in A-04 and A-07.
- It defines the family (P4–P6).
- It names the component of a tuple (`comp`, `dr`).
- It names a split element (`sd`).

In the abstract scheme, the first use becomes hypothesis (D) below. The second uses the
block itself, through `pb`. The third uses the split itself, which is the 2-set of half
blocks. What is left of "direction" is an edge labelling $\lambda$. Its classes play the
part of parallel classes, and the blocks of $C$ are the label classes of $\delta(C)$.

## 2. The abstract scheme

**Definition (split system).** A split system on $G$ is a triple $(\lambda,\mathcal F,\Sigma)$:
- $\lambda:E\to\Lambda$ is a labelling of the edges;
- $\mathcal F$ is a family of nonempty subsets of $V$ (regions);
- $\Sigma$ gives each $C\in\mathcal F$ a set $\Sigma(C)$ of unordered pairs $\{C^0,C^1\}$
  (splits).

Derived data:
- $\Pi(C)$ is the partition of $\delta(C)$ into label classes. Its members are the blocks
  of $C$. $\mathcal B=\bigcup_C\Pi(C)$.
- For a block $\beta$, $\Sigma(\beta)$ is the set of pairs
  $\{\beta\cap\delta(C^0),\beta\cap\delta(C^1)\}$, over all $C$ with $\beta\in\Pi(C)$ and
  all $\{C^0,C^1\}\in\Sigma(C)$, where both parts are nonempty.
- Two splits $\sigma,\tau$ of a block **commute** if, for each half $h$ of either one and
  the other split $\rho$, either $h$ lies in a half of $\rho$ or
  $\{h\cap r:r\in\rho\}\in\Sigma(h)$.

**Axioms.**
- **(A0) Regions.** $V\in\mathcal F$ and every $\{v\}\in\mathcal F$. Every $C$ with
  $\lvert C\rvert\ge2$ has a split. A split partitions $C$ into two regions with a
  nonempty cut.
- **(A1) Leaves.** $\lambda$ is injective on the edges at each vertex. So $\Pi(\{v\})$ is
  the set of single edges at $v$.
- **(A2) Cuts.** For each split $\{C^0,C^1\}$ of $C$, no label of an edge of the cut
  $E(C^0,C^1)$ occurs on $\delta(C)$.
  - Then the cut is a union of blocks, and these are the same blocks of $C^0$ and of $C^1$
    (generalizes U5).
  - Each block $\beta\in\Pi(C)$ either lies in $\delta(C^a)$ for one $a$ and is a block of
    $C^a$ (carried), or splits into a block of $C^0$ and a block of $C^1$ (generalizes U6).
  - (Proof: $\delta(C^a)$ is the disjoint union of the cut and $\delta(C)\cap\delta(C^a)$,
    and the label classes do not mix the two parts.)
- **(A3) Block splits.** Every block with at least two edges has a split.
- **(A4) Gluing.** For every block, the graph on $\Sigma(\beta)$ whose edges are the
  commuting pairs is connected. (Generalizes U8, where all pairs commute.)
- **(S) Size.** There are a polynomial $p$ and a constant $c$ such that
  $\lvert\mathcal F\rvert$, $\sum_C\lvert\Sigma(C)\rvert$, $\lvert\mathcal B\rvert$ and
  $\sum_\beta\lvert\Sigma(\beta)\rvert$ are at most $p(N)$, and
  $\lvert\Pi(C)\rvert\le c\log_2N$ for every region.
- **(D) Definability.** One program of BGS without counting, run on the base structure
  that P1–P3 store (pairs as edges, stars as vertices), stores $\mathcal F$, $\Sigma$ and
  the label classes $\lambda^{-1}(\ell)$, within polynomial steps and active objects.
  - In particular $(\lambda,\mathcal F,\Sigma)$ is invariant under $\mathrm{Aut}(G)$. This
    follows from BGS's symmetry of activated sets (Prop 3 in H-01 §2) and from the
    surjection $\mathrm{Aut}(\mathfrak G^t)\to\mathrm{Aut}(G)$ for connected $G$.
  - The surjection is argued for $Q_n$ in A-04 §1. The same argument, "$t$ and $\pi t$
    have the same total charge", is unchanged for any connected $G$. Derived.
- **(G0) Preprocessing.** $G$ is simple with minimum degree at least 3, and $G$ is
  triangle-free or has minimum degree at least 4.

**Theorem A-09 (derived).** Let $\mathcal K$ be a class of base graphs that satisfy (G0).
Suppose each $G\in\mathcal K$ carries a split system with (A0)–(A4), (S) with one $p,c$ for
the class, and (D) by one program. Then there is a program of BGS without counting, with
polynomial bounds on steps and active objects. On CFI graphs (convention E1) over
$\mathcal K$, it accepts the even ones and rejects the odd ones.

**Proof, step by step against A-04 and A-07.** "Verbatim" means that the argument holds as
written once the named objects are replaced.

| Step | Status in the abstract setting |
| --- | --- |
| P1, Lemma 1 (edge atoms) | Holds with a named change: $n\ge3$ becomes minimum degree $\ge3$. An edge atom has $2^{\deg u-2}+2^{\deg v-2}\ge4$ neighbours. A gadget vertex at $v$ with $\deg v\ge4$ has $2^{\deg v-3}\ge2$ common neighbours with any two of its neighbours. "Simple" gives $N(y)\cap N(z)=\{x\}$ for edge atoms. Triangles do no harm |
| P2, Lemma 2 (pairs) | Holds with a named change. The third edge at $u$ needs $\deg u\ge3$. The converse step needs that $u$ cannot have $\deg u-1$ neighbours inside a 2-set: it holds if $\deg u\ge4$, or if $\deg u=3$ and $G$ is triangle-free. Hence (G0). $K_4$ fails it: $\mathrm{adj}(12)=\mathrm{adj}(34)$ |
| P3, Lemma 3 (stars, gadgets) | Verbatim (minimum degree $\ge2$) |
| P4–P7, Lemmas 4–6 | Replaced by hypothesis (D). Lemma 6 items 1–2 (one block for both faces): blocks are edge sets. Items 3–5 (`dr`, $K$, `ex`): not needed. Item 6: (A0). Item 7: the definition of $\Sigma(\beta)$. Item 8: (A1) |
| Lemma A | Verbatim, with induction on $\lvert\beta\rvert$ in place of $d$ and a union over $\Sigma(\beta)$ in place of $D(S)$. It uses only that the halves are disjoint nonempty blocks, and (A3) |
| Gluing (A-04 §3.2; A-07 `Q`, `Cls`) | **Named change.** The quarter set becomes the set of transversals of the common refinement, which has 3 or 4 pieces; a half that lies inside a half of the other split is not refined. `Cls` becomes the transitive closure of "equal refinement sets" over commuting pairs, which is connected by (A4). The closure is a fixed point, so it adds steps; squaring gives $O(\log\lvert\Sigma(\beta)\rvert)$ of them. **Not written as program text.** Computed on the instances of §4 |
| Fact S | Verbatim. A split element determines its block (its support) and its split (the supports of the points in its pairs) |
| Entries and join | **Named change.** Tuple components are named by their block (`pb`), not by a direction. The equality test runs on every cut block. Carried blocks are copied. Split blocks use `prod`, as before |
| Lemma B | **Named change in the proof.** A carried block adds its value on one side only. Surjectivity picks the free point on a cut block, which exists by (A0). The case $C=V$ is unchanged |
| Table "Uses of TheUnique" | Each row rests on (A0)–(A3) and Lemmas A, B in place of Lemmas 5, 6 |
| Lemmas 7, 8 (schedule) | **Named change.** Rounds are indexed by $\lvert\beta\rvert$ and $\lvert C\rvert$, which are invariants, in place of dimension. There are at most $\lvert E\rvert$ and $\lvert V\rvert$ rounds. **Not rechecked** |
| §5.2 (active objects) | Replaced by (S). Per block: $1+2s+4s+2+1$ objects with $s=\lvert\Sigma(\beta)\rvert$. Tuples: $\sum_C2^{\lvert\Pi(C)\rvert-1}\le\lvert\mathcal F\rvert N^c$ |
| §5.3 (work) | Not checked. BGS §5.2, Theorem 1(2), as cited in A-07, gives polynomial microsteps for every PTime program |
| Read-out | Verbatim: accept iff $\nu_V\neq\emptyset$ |

**What is not rechecked.**
- The program text with the changed gluing, join and schedule.
- The consistency argument of Lemma 8 (b) for the new branches.
- The step count.

The objects and Lemmas A and B are computed on the instances of §4. Their proofs are
argued above, not audited.

**Product lemma (derived).** Let $G=G_1\,\square\cdots\square\,G_k$. Suppose each factor
carries a split system $(\lambda_i,\mathcal F_i,\Sigma_i)$ with (A0)–(A4). Define the product
system as follows:
- regions: the products $\prod_iA_i$ with $A_i\in\mathcal F_i$;
- splits: split one coordinate by a split of the factor;
- labels: $\lambda(e)=(i,\lambda_i(e_i))$ for an edge in coordinate $i$.

This system satisfies (A0)–(A4).
- (A2): a cut lies in one coordinate. It is the factor cut times the other coordinates.
- (A3), (A4): splits along different coordinates commute, and their quarters are
  products. Splits along one coordinate reduce to the factor.

Sizes: $\lvert\mathcal F\rvert=\prod\lvert\mathcal F_i\rvert$ and
$\lvert\Pi(\prod A_i)\rvert=\sum_i\lvert\Pi_i(A_i)\rvert$. One choice works in every factor:
- regions: the connected vertex sets;
- splits: the 2-partitions into connected parts (a spanning tree gives one);
- labels: the edges themselves.

With this choice, (A0)–(A3) hold for every connected factor. (A4) must be checked per
factor. It holds for complete graphs (every subset), paths (intervals) and cycles (arcs)
on the instances of §4. For cycles it needs the transitive closure: two splits of the full
cycle commute only if they share a cut edge. It is not checked for general factors.

## 3. A necessary condition from symmetry

By (D), a CPT-definable split system is $\mathrm{Aut}(G)$-invariant. Lemma B fixes the
size of an entry: exactly $2^{\lvert\Pi(C)\rvert-1}$ tuples. Together these exclude some
graphs outright.

**Complete graphs $K_m$, $m\ge5$ (derived).** $\mathrm{Sym}_m$ acts primitively on
2-sets (recalled, not read in a source). So the only invariant partitions of $E$ are
$\{E\}$ and the partition into single edges. (A1) excludes $\{E\}$, so every label class is
one edge. Follow the larger half from $V$ down: some region has size $s$ with
$m/3\le s\le2m/3$. Its boundary has $s(m-s)\ge2m^2/9$ blocks. Its entry has $2^{2m^2/9-1}$
tuples, against $\log_2N\approx m$. So no invariant split system meets (S).
- Computed for $K_4$ to $K_7$ with all subsets as regions:
  $\max\lvert\Pi\rvert=4,6,9,12$ against $\log_2N=4,5,6,8$. The objects divided by $N$
  are $4.0,13.0,73.5,622$. The scheme is correct there, but the growth is visible.
- $K_m$ as a Cayley graph of $\mathbb Z_2^r$ ($m=2^r$) satisfies (A0)–(A4) and (S). But
  that structure is not $\mathrm{Sym}_m$-invariant. Its orbit is
  $m!/\lvert\mathrm{AGL}(r,2)\rvert$, which is not polynomial in $N$. So (D) fails.

**$K_{m,m}$ (derived, sketch).** The same argument. $\mathrm{Aut}$ acts transitively on
edges. The invariant edge partitions that are injective at each vertex are the single
edges. A middle region has $\Theta(m^2)$ blocks, against $\log_2N\approx m$.

## 4. Examples

$N$ and the sizes are given asymptotically, with exact values in the log where the instance
was run. "Covered" refers to the theorems that A-08 §10 reads. These are:
- PSS Thm 6.1 / Schalthöfer Thm 5.15: maximal degree $\ge\lvert V\rvert/k$;
- PSS Thm 5.1 / Schalthöfer Thm 5.1: a preorder with small classes, given in the input;
- DRR: an ordered base graph.

| Family | Verdict | Reason, or the property that fails | Regions; $\max\lvert\Pi\rvert$; $\log_2N$ | Covered by a theorem in A-08's reading? | Run (computed) |
| --- | --- | --- | --- | --- | --- |
| $Q_n$ | admits | A-04, A-07 | $3^n$; $n$; $\approx2n$ | no (A-08 §10.5) | $n=3,4$: same counts as A-04 |
| Hamming $H(n,q)=K_q^{\square n}$, $q\ge3$ fixed, $n$ growing | admits, (D) not checked | product of $K_q$ with all subsets; (G0) holds once $n(q-1)\ge4$ | $(2^q-1)^n$; $n\lfloor q^2/4\rfloor$; $\approx n(q-1+\log_2q)$ | not found. Vertex-transitive, so only the trivial invariant preorder; degree $n(q-1)\ll\lvert V\rvert/k$ (same argument as A-08 §10.5; derived) | $H(2,3)$: all 512 charges; $H(3,3)$: 4 charges |
| Cartesian powers $H^{\square k}$, $H$ fixed and connected | admits if (A4) holds for the connected sets of $H$; (D) not checked | product lemma | $\le c_H^k$; $\le k\max_A\lvert\delta_H(A)\rvert$; $\ge k\,\delta_{\min}(H)$ | as Hamming, when vertex-transitive | via $K_3$, $C_4$, $C_5$, $P_3$, $P_4$ |
| Cartesian products in general | admits if every factor does (product lemma); sizes multiply, boundaries add | (A2)–(A4) reduce to the factors | product | not checked | $K_3\square C_4$, $C_4\square P_3$ |
| Torus $C_m^{\square n}$, $m\ge4$ | admits; (G0) for $n\ge2$ | product of cycles with arcs | $(m^2-m+1)^n$; $2n$; $\approx n(2+\log_2m)$ | $n$ fixed, $m$ growing: $\lvert\mathrm{Aut}\rvert$ is polynomial, so parallel individualization then DRR is plausible (derived, not sourced). $n$ growing: not found | $C_5\square C_5$ |
| Grid $P_m^{\square n}$ | admits for $n\ge3$. For $n=2$ the objects work, but the corners have degree 2, so (G0) fails | intervals | $(m(m+1)/2)^n$; $2n$ | $n$ fixed: $\lvert\mathrm{Aut}\rvert=2^nn!$ is constant; same remark as the torus | $P_4\square P_4$ (objects only) |
| Folded cube $FQ_n$, $n\ge5$ | admits; (D) not checked | $\mathrm{Cay}(\mathbb Z_2^{n-1},\{e_1,\dots,e_{n-1},\mathbf1\})$, regions the cosets of subgroups spanned by generators. Splits of large regions have cuts of two blocks, which needs (A2) in the general form. $FQ_3=K_4$ fails (G0); $FQ_4=K_{4,4}$ has extra 4-cycles | $O(3^n)$; $n$; $\approx2n$ | not found | $FQ_5$ |
| Halved cube $\tfrac12Q_n$ | admits by (A0)–(A4) and (S); (D) not checked | $\mathrm{Cay}(\mathbb Z_2^{n-1},\{e_i+e_j\})$. The subgroups spanned by generators correspond to partitions of $[n]$. Triangles, but degree $\binom n2\ge4$, so (G0) holds | $\le B_n2^{n-1}$ ($B_n$ the Bell number); $\binom n2$; $\approx\binom n2+n$ | not found | $\tfrac12Q_5$: 227 regions, $\max\lvert\Pi\rvert=10$, $\log_2N=13$; all checks pass |
| Johnson $J(n,k)$, $k=\Theta(n)$ | admits within (S) by the slice family (derived, **not run**) | regions $\{x:F_1\subseteq x\subseteq F_1\cup D\}$, labels the swap pairs $\{a,b\}$. $\lvert\Pi\rvert\le\lvert D\rvert\lvert F_0\rvert+\lvert F_1\rvert(\lvert D\rvert+\lvert F_0\rvert)\le n^2/3$ | $\le3^n$; $\le n^2/3$; $\approx k(n-k)$ | not found | — |
| Johnson $J(n,k)$, $k\ge2$ fixed (e.g. $T(n)=J(n,2)$) | not decided | the slice family fails (S): some region on every path from $V$ has $\lvert\Pi\rvert\approx n^2/4$, against $\log_2N\approx kn$. Other invariant families not examined | — | not found (degree $k(n-k)$ is not linear in $\binom nk$) | — |
| Kneser $K(n,k)$, $k$ fixed, $n\to\infty$ | not examined for the scheme | — | — | **yes**: degree $\binom{n-k}k\ge\lvert V\rvert/2$ for large $n$ (PSS Thm 6.1) | — |
| Odd graphs $O_{k+1}=K(2k+1,k)$ | not decided | the slice family fails (A0): when $F_1\ne\emptyset$ the region is independent and its halves have no edge between them | — | not found; logarithmic degree $k+1$, as for $Q_n$ | — |
| $K_m$ | **does not admit** | §3: no invariant system meets (S) | — | **yes** (PSS Thm 6.1; Schalthöfer Cor 5.24) | $K_4$–$K_7$ |
| $K_{m,m}$ | **does not admit** | §3 sketch | — | **yes** (PSS Thm 6.1) | — |
| Cayley graphs of abelian groups | elementary abelian 2-groups: admits when (A4) holds and $\lvert S\rvert=O(\log N)$. Cyclic factors: arcs (torus). In general: not decided | for groups of order not a power of 2, coset regions have no chain of index-2 splits; regions must then be non-cosets, like arcs | — | — | three random $\mathrm{Cay}(\mathbb Z_2^4,S)$, $\lvert S\rvert=6$: (A4) and all checks pass. At 16 vertices this says nothing about (A4) for large random $S$ |
| Bounded-degree expanders; random 3-regular graphs | not decided | §5 (a) | — | random 3-regular: see §5 (a) | — |

**Computed** (log `checks/A-09_generic_scheme.log`). The log names the axioms differently.
Its "A2 shared cut blocks" and "A3 carry or split" together are (A2) here. Its "A4" is
(A3), and its "A5" is (A4). On every instance run, all of the following hold:
- the axioms (A0)–(A4) hold;
- the read-out equals the parity for every charge tested (for $H(2,3)$, all 512);
- TheUnique succeeds at every region;
- every block gets exactly two point classes, with one element per split;
- Lemma B holds at every region for the first two charges (one of each parity);
- equivariance holds under random pairs of a flip and an automorphism that preserves the
  data.

For $Q_4$ the counts (81 regions, 108 blocks, 184 non-leaf tuples, $\lvert tc\rvert=1365$)
equal those of `checks/A-04_hypercube_dp.log`. Small cases decide nothing asymptotic
(`STATE.md` E3).

## 5. The two limits

**(a) The budget, and what the scheme says about bounded degree.**
- *What the scheme spends.* By Lemma B an entry has exactly $2^{\lvert\Pi(C)\rvert-1}$
  tuples. Points cost $O(\sum_\beta\lvert\Sigma(\beta)\rvert)$. So the scheme needs
  $\lvert\Pi(C)\rvert=O(\log N)$ and polynomially many regions and blocks. Block sizes
  and boundary sizes are free: a block of $Q_n$ has $2^d$ edges and costs 2 points.
- *The exponential gadget is not what the scheme uses on $Q_n$.* There
  $\lvert\Pi(C)\rvert\le n=\log_2\lvert V\rvert$, and the total is $O(5^n)=O(\lvert V\rvert^{2.33})$ ($\log_25<2.33$)
  objects. Both bounds are polynomial in $\lvert V\rvert$, not only in
  $N\approx\lvert V\rvert^2/2$. The scheme would fit a budget polynomial in $\lvert V\rvert$.
  The large gadget matters elsewhere: it sets the size of the input entries $\tau_v$, and
  it is what PSS Thm 6.1 spends ($2^{\lvert V\rvert}$ subsets, polynomial only at linear
  degree).
- *For bounded degree*, $\log_2N=\log_2\lvert V\rvert+O(1)$. The scheme then asks for a
  symmetric, split-closed family whose boundaries fall into $O(\log\lvert V\rvert)$ label
  classes. This is not excluded by size.
  - The torus with $n$ fixed and $m$ growing has degree $2n$, constant, and admits.
  - The grid $P_m^{\square3}$ has bounded degree and admits.
  - But both have $\lvert\mathrm{Aut}\rvert$ polynomial, so other routes are plausible
    there.
- *What the scheme does not suggest.* It gives no method for base graphs without a
  product-like or coset-like structure.
  - (A2) says that the cut of a split carries labels that the parent's boundary does not.
    So every label class acts like a parallel class between sibling regions. That is the
    shape of $E_j(C)$.
  - For a Cayley graph with coset regions and generator labels, the splits must be
    index-2 subgroups. So the group order must be a power of 2 (derived). Bounded-degree
    expanders from groups such as $\mathrm{SL}_2(\mathbb F_p)$ have no such chain (not
    checked).
  - No region family is known to me for expanders. This is not a proof that none exists.
- *Random 3-regular graphs.* These are the benchmark that PSS (TOCL, p. 7:26) and Pakusa
  (thesis p. 160) name, as A-08 §10.4 records.
  - I recall, without reading a source, that a random 3-regular graph has a trivial
    automorphism group with high probability.
  - If an order of such a graph is CPT-definable from the CFI graph, DRR applies, and the
    scheme is not needed. Whether such an order is definable is **not checked** here.
  - The benchmark is the class of all 3-regular graphs. Its hard members are the symmetric
    ones: vertex-transitive cubic graphs of large treewidth, for example cubic Cayley
    graphs that are expanders. For those, the scheme gives a question to check, not an
    answer: is there an invariant split system with $O(\log\lvert V\rvert)$ classes per
    boundary?
- The literature's lower-bound hopes (Pago 2023, H-01 §4) concern CFI-symmetric
  programs. The scheme is not CFI-symmetric on $Q_n$ (A-04 §4, check 7). The same check
  was not run on the other families.

**(b) Treewidth and symmetry.**
- *Treewidth.*
  - Treewidth governs the counting logics. CFI graphs over $G$ of treewidth $t$ are
    $\mathcal C^t$-equivalent (H-01 §3, Theorem 6). Pago's lower bound measures
    sensitivity in $\mathrm{tw}$ (H-01 §4, Theorems 1, 31, 67).
  - The scheme ignores treewidth. $Q_n$ has treewidth $\Theta(2^n/\sqrt n)$ (H-01 §8,
    cited there to Chandran and Kavitha, not read). The tori and Hamming graphs of §4 also
    have large separators.
  - The scheme stores one bit per boundary block, not one per boundary edge. That is
    possible because the set of boundary labellings that extend inside a connected region
    is an affine hyperplane: it depends only on the total parity. Any coarsening into
    blocks keeps that information.
  - What limits the coarsening is the gluing, not the separator size: each cut must be a
    union of blocks of both halves (A2).
- *Symmetry.* It enters in two ways.
  - It forces the union over all splits, and with it the gluing (A4). With a definable
    order, one canonical split per region would do, and the scheme becomes a dynamic
    programme over one hierarchy, close to DRR read over blocks. That is not checked.
  - Through (D), it forces invariance. That is what excludes $K_m$ and $K_{m,m}$ (§3):
    there, the invariant families are too fine.
  - The scheme sits between the two known regimes. With little symmetry there is an
    order or small classes (DRR, PSS Thm 5.1). With very large symmetry and linear degree,
    all subsets are affordable (PSS Thm 6.1). The scheme covers large symmetry with
    logarithmic degree, where the symmetric group acts on a small set of coordinates or
    labels, and the regions are products over them.

## 6. Most informative next families, and the property to check first

1. **Tori $C_m^{\square n}$, $m\ge5$ fixed, $n$ growing, and Hamming $H(n,q)$, $q\ge3$
   fixed.** These look like the nearest relatives of $Q_n$. Check (D) first: define
   coordinates, arcs or subsets, and product regions from the bare CFI graph, as A-07
   P4–P7 do. The triangles of $K_q$ require a new Opp in P4.
2. **Halved and folded cubes.** Check (D) first. For $\tfrac12Q_n$, recover the cube
   coordinates from the cliques of size $n$, and confirm that
   $\mathrm{Aut}(\tfrac12Q_n)$ preserves the family for every $n\ge5$, including $n=6$.
3. **Johnson $J(n,2)$.** Is there any $\mathrm{Sym}_n$-invariant split system meeting
   (S)? Check (S) against the invariant label partitions first. The labels must be swap
   pairs or finer.
4. **Odd graphs $O_{k+1}$.** These have logarithmic degree and symmetric group $S_{2k+1}$.
   Check (A0) for any invariant family: is there one whose splits have nonempty cuts?
5. **Cubic vertex-transitive graphs of large treewidth**, for example cubic Cayley
   expanders. Check (A2) first, for coset regions and generator labels. Then ask whether a
   non-coset family can satisfy (A2) at all.

## 7. Not verified

- Theorem A-09 is derived and not audited. Not rechecked:
  - the program text with the transitive-closure gluing, the generalized join and the
    size-indexed schedule;
  - Lemma 8 (b) for the new branches;
  - the step count.
- (D) is checked for none of the new families. The script builds every family from
  coordinates. It tests the objects and the axioms, not the preprocessing.
- The product lemma, the $K_m$ argument (§3) and the Johnson and odd-graph statements are
  argued, not audited. Primitivity of $\mathrm{Sym}_m$ on 2-sets is recalled, not read.
- The Cayley-group remark ("order a power of 2") is a sketch.
- Remarks on known coverage are as follows.
  - The theorems listed are those of A-08 §10, as A-08 reads them. I read no source in
    this run.
  - "Parallel individualization then DRR" for graphs with polynomial
    $\lvert\mathrm{Aut}\rvert$ is my inference, not a sourced theorem.
  - "Random 3-regular graphs are asymmetric with high probability" is from memory.
- The CFI-symmetry check (A-04 check 7) was not run on the new families.
- Small instances decide nothing asymptotic.
