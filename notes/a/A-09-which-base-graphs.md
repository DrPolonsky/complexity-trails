# A-09. Which base graphs admit the scheme of A-04

Builder note, 7 Dec 2026. **Second version**, reworked after
`ledger/2026-12-07-A-09-auditor-1.md` (fail, defects D1 to D14). The changes are listed in
§8.

**Status.** Everything is **derived**, except the lines marked **computed** (script
`checks/A-09_generic_scheme.py`, log `checks/A-09_generic_scheme.log`). The main theorem
is **conditional**: one of its hypotheses, (D), is proved for $Q_n$ only (A-07) and is
checked for no other family. Nothing in this version is audited.

This note characterizes the scheme of A-04 and A-07. It makes no claim about the
literature beyond what A-08 and H-01 record. A-04 and A-07 are cited by section only;
another builder is revising them at the moment.

**In one sentence.** The scheme runs on a base graph that carries a split system:
- a family of vertex sets, closed under halving and invariant under the automorphisms;
- an edge labelling, such that the labels on the cut of a split never occur on the
  boundary of the parent, and the boundary of every member falls into $O(\log N)$ label
  classes;
- block splits that glue;
- and the whole system must be definable from the bare CFI graph without choice.

**Conventions.** $G=(V,E)$ is connected and simple. The input is the CFI graph of
`STATE.md` E1, with no $e^0e^1$ edge and no colours. Its size is
$N=2|E|+\sum_v2^{\deg v-1}$.
- For a $\Delta$-regular $G$ this gives
  $N=|V|2^{\Delta-1}(1+\Delta/2^{\Delta-1})$, so
  $\log_2N=\log_2|V|+\Delta-1+\log_2(1+\Delta 2^{1-\Delta})$.
- The last term lies between 0 and 1. It is $0.81$ at $\Delta=3$, and it tends to 0 only
  as $\Delta\to\infty$ (corrected, D8).
- For $C\subseteq V$, $\delta(C)$ is the set of edges with exactly one end in $C$.
  $E(C^0,C^1)$ is the set of edges between two disjoint sets.

## 1. The properties of $Q_n$ that A-04 and A-07 use, and where

| # | Property of $Q_n$ | Where it is used |
| --- | --- | --- |
| U1 | Simple and triangle-free, degree $n\ge3$ | A-07 §3, Lemma 1 (Four; $2^{n-3}\ge2$ common neighbours), Lemma 2 (a third edge at $u$; no triangle), Lemma 3 (stars are injective); Lemma 4 uses "triangle-free" in Opp, which falls under (D) below |
| U2 | The subcubes form a family $\mathcal F$ with $V$ and the singletons. It is invariant under $\mathrm{Aut}(Q_n)$, and $\lvert\mathcal F\rvert=3^n$ | A-04 §2; A-07 §3 P6, Lemma 5; read-out at $C=V$; leaves $\nu_{\{v\}}=\tau_v$ |
| U3 | Each subcube of dimension $d\ge1$ has $d$ splits into two subcubes, with a nonempty cut | A-04 §3.2 Entries (union, then TheUnique over splits); A-07 §3 Lemma 6 item 6 |
| U4 | The boundary splits by direction: $\delta(C)=\bigsqcup_{j\notin D}E_j(C)$, at most $n$ blocks | A-04 §2; entries are tuples with one point per block; A-07 §4 `comp`, `dr` |
| U5 | The cut of a split along $i$ is one block, $E_i(C^0)=E_i(C^1)$, shared by both halves | A-04 §3.2 equality test; A-07 §3 Lemma 6 item 2; A-07 §4 join $J$ |
| U6 | For $j\notin D$, $E_j(C)=E_j(C^0)\sqcup E_j(C^1)$, and this is a split of the block | A-04 §3.2 $a_j\cdot_ib_j$; A-07 §4 `prod`; Lemma 6 item 7 |
| U7 | Every block with $\ge2$ edges has a split; single-edge blocks are the leaves | A-04 §3.2 Lemma A (induction on $d$); A-07 §4 M13a leaf branch; Lemma 6 item 8 |
| U8 | Any two splits of a block commute: the four quarters are blocks, and each half is split by the other split | A-04 §3.2 gluing by quarter sets; A-07 §4 `Q`, `Cls`, M13b |
| U9 | Counts: $3^n$ subcubes, $n3^{n-1}$ blocks, at most $n=O(\log N)$ blocks per boundary | A-04 §3.2 Sizes; A-07 §5.2; Lemma B gives $\lvert\nu_C\rvert=2^{k-1}$ |
| U10 | Directions, subsets of directions, subcubes and blocks are definable from the bare CFI graph, without choice and without counting | A-07 §3 P4–P7, Lemmas 4–6 |
| U11 | $G$ is connected, and $\mathrm{Aut}(\mathfrak G^t)\to\mathrm{Aut}(Q_n)$ is onto | A-04 §1; read-out at $C=V$ |
| U12 | A-07 schedules by dimension. Its code tests readiness (all halves done), so its rounds are dependency heights | A-07 §4, M13a and M14 guards; schedule table (added after the audit, D6) |

**Why $n=2$ fails** (A-07 §2). The degree is 2, so U1 fails. The CFI graph is 2-regular,
and a rotation swaps edge atoms with gadget vertices. The objects themselves work at
$n=2$ once the gadget partition is given (A-04 §7, computed). Only the preprocessing fails.

**What "direction" does.** It has three uses in A-04 and A-07.
- It defines the family (P4–P6). In the abstract scheme this becomes hypothesis (D).
- It names the component of a tuple (`comp`, `dr`). Here the block itself names it,
  through `pb`.
- It names a split element (`sd`). Here the split itself names it: the 2-set of half
  blocks.

What is left of "direction" is an edge labelling $\lambda$. Its classes play the part of
parallel classes, and the blocks of $C$ are the label classes of $\delta(C)$.

## 2. The abstract scheme

**Definition (split system).** A split system on $G$ is a triple $(\lambda,\mathcal F,\Sigma)$:
- $\lambda:E\to\Lambda$, a labelling of the edges;
- $\mathcal F$, a family of nonempty subsets of $V$, the regions;
- for each $C\in\mathcal F$, a set $\Sigma(C)$ of unordered pairs $\{C^0,C^1\}$, the
  splits.

Derived data:
- $\Pi(C)$ is the partition of $\delta(C)$ into label classes. Its members are the blocks
  of $C$, and $\mathcal B=\bigcup_C\Pi(C)$.
- For a block $\beta$, $\Sigma(\beta)$ is the set of pairs
  $\{\beta\cap\delta(C^0),\beta\cap\delta(C^1)\}$, over all $C$ with $\beta\in\Pi(C)$ and
  all $\{C^0,C^1\}\in\Sigma(C)$, where both parts are nonempty.

**Commuting.** Let $X$ be a set with a set $\Sigma(X)$ of splits (unordered pairs of
nonempty disjoint sets covering $X$), for each $X$ in some family. Two splits $\sigma,\tau$
of $X$ commute if the following holds for each half $h$ of either one, with $\rho$ the
other split:
- either $h$ lies inside a half of $\rho$;
- or both parts $h\cap r$, $r\in\rho$, are nonempty and $\{h\cap r:r\in\rho\}\in\Sigma(h)$.

This notion is used at two levels:
- **block level**, for blocks and $\Sigma(\beta)$;
- **region level**, for regions and $\Sigma(C)$. The first version used the region level
  in the proof of the product lemma without defining it (D1).

**Axioms.**
- **(A0) Regions.** $V\in\mathcal F$, and every $\{v\}\in\mathcal F$. Every $C$ with
  $\lvert C\rvert\ge2$ has a split. A split partitions $C$ into two regions with a
  nonempty cut.
- **(A1) Leaves.** $\lambda$ is injective on the edges at each vertex. So $\Pi(\{v\})$ is
  the set of single edges at $v$.
- **(A2) Cuts.** For each split $\{C^0,C^1\}$ of $C$, no label of an edge of the cut
  $E(C^0,C^1)$ occurs on $\delta(C)$. Consequences:
  - the cut is a union of blocks, and these are the same blocks of $C^0$ and of $C^1$;
  - each $\beta\in\Pi(C)$ either lies in one $\delta(C^a)$ and is a block of $C^a$
    (carried), or splits into a block of $C^0$ and a block of $C^1$.
- **(A3) Block splits.** Every block with at least two edges has a split.
  - This follows from (A0)–(A2), as the audit observes. Follow a block down to singleton
    regions: by (A1) it must be split on the way.
- **(A4) Gluing.** For every block, the graph on $\Sigma(\beta)$ whose edges are the
  block-level commuting pairs is connected.
- **(S) Size.** There are a polynomial $p$ and a constant $c$ such that:
  - $\lvert\mathcal F\rvert$, $\sum_C\lvert\Sigma(C)\rvert$, $\lvert\mathcal B\rvert$ and
    $\sum_\beta\lvert\Sigma(\beta)\rvert$ are at most $p(N)$;
  - $\lvert\Pi(C)\rvert\le c\log_2N$ for every region.
- **(I) Invariance.** $\mathcal F$, $\Sigma$ and the partition of $E$ into label classes
  are invariant under $\mathrm{Aut}(G)$.
- **(D) Definability.** One BGS program without counting stores $\mathcal F$, $\Sigma$
  and the label classes $\lambda^{-1}(\ell)$, within polynomial steps and active objects.
  It runs on the base structure that P1–P3 store: pairs as edges, stars as vertices.
- **(G0) Preprocessing.** $G$ is simple with minimum degree $\ge3$, and $G$ is
  triangle-free or has minimum degree $\ge4$.

**(D) implies (I)** (derived; corrected, D7). Let $\pi$ be an automorphism of the input
structure.
- The rule of a program has no free variables. Its terms are built from the logic names,
  the set-theoretic names and the input relation, and each of these commutes with $\pi$.
- So, by induction on the step number with the semantics of BGS §4.6 (as A-07 §1
  summarizes it), $\pi$ maps the state $S_i$ to itself. In particular, $\pi$ fixes the
  value of every nullary dynamic function.
- I argue this here from the semantics. I did not read it in BGS as a stated lemma.
  Prop 3 of H-01 §2, cited in the first version, gives only closure of the activated
  sets.

So a stored $\mathcal F$ is fixed by every automorphism of the CFI graph.
- These automorphisms preserve edge atoms, pairs and stars, because P1–P3 define them.
- They map onto $\mathrm{Aut}(G)$, for every connected $G$, by A-04 §1's argument:
  - the lift of $\pi\in\mathrm{Aut}(G)$ maps $\mathfrak G^t$ to $\mathfrak G^{\pi t}$;
  - $t$ and $\pi t$ have the same total charge;
  - so a flip $\rho_F$ with $\partial F=t+\pi t$ exists.
- So (I) holds.

(I) is listed separately because it is the part of (D) that a script can test.

**Theorem A-09 (derived; conditional on (D)).** Let $\mathcal K$ be a class of base graphs.
Assume that every $G\in\mathcal K$ satisfies (G0) and carries a split system
$(\lambda_G,\mathcal F_G,\Sigma_G)$ such that:
1. (A0), (A1), (A2) and (A4) hold, and hence (A3);
2. (S) holds, with one $p$ and one $c$ for the whole class;
3. (I) holds;
4. (D) holds, with one program for the whole class.

Then there is a BGS program without counting, with polynomial bounds on steps and active
objects. On CFI graphs (convention E1) over $\mathcal K$, it accepts the even ones and
rejects the odd ones.

Hypothesis 3 follows from 4. It is listed because it is necessary and testable.

**Proof, step by step against A-04 and A-07.** "Verbatim" means that the argument holds as
written once the named objects are replaced.

| Step | Status in the abstract setting |
| --- | --- |
| P1, A-07 Lemma 1 (edge atoms) | Holds with a named change: $n\ge3$ becomes minimum degree $\ge3$. An edge atom has $2^{\deg u-2}+2^{\deg v-2}\ge4$ neighbours. A gadget vertex at $v$ with $\deg v\ge4$ has $2^{\deg v-3}\ge2$ common neighbours with two of its neighbours. A gadget vertex of degree 3 fails Four. Triangles do no harm (confirmed by the audit, E4) |
| P2, Lemma 2 (pairs) | Holds with a named change. The third edge needs $\deg u\ge3$. The converse step needs $\deg u\ge4$, or $\deg u=3$ and no triangle; hence (G0). $K_4$ fails it: $\mathrm{adj}(12)=\mathrm{adj}(34)$ |
| P3, Lemma 3 | Verbatim (minimum degree $\ge2$) |
| P4–P7, Lemmas 4–6 | Replaced by hypothesis (D). Lemma 6 items 1–2: blocks are edge sets. Items 3–5: not needed. Item 6: (A0). Item 7: the definition of $\Sigma(\beta)$. Item 8: (A1) |
| Lemma A (A-04 §3.2) | Verbatim, with induction on $\lvert\beta\rvert$ and a union over $\Sigma(\beta)$. The halves are blocks by (A2). Split elements of distinct splits are distinct by Fact S(c) |
| Gluing (A-04 §3.2; A-07 §4 `Q`, `Cls`) | **Named change.** The quarter set becomes the set of transversals of the common refinement, which has 3 or 4 pieces; a half inside a half of the other split is not refined. `Cls` becomes the transitive closure of "equal refinement sets" over commuting pairs, which is connected by (A4). The closure is computed by squaring a stored relation, in $O(\log\lvert\Sigma(\beta)\rvert)$ steps. **Not written as program text.** Computed on the instances of §4 |
| Fact S (A-07 §4) | Verbatim: a split element determines its block and its split |
| Entries and join | **Named change.** Components are named by their block (`pb`). The equality test runs on every cut block. Carried blocks are copied. Split blocks use `prod` |
| Lemma B (A-04 §3.2) | **Named change in the proof.** Soundness: cut blocks cancel, carried blocks add on one side, split blocks add by Lemma A. Surjectivity: fix a cut-block point last; it exists by (A0). Checked by the audit (E4) |
| Uses of TheUnique (A-07 §4) | Each row rests on (A0)–(A3) and Lemmas A, B, in place of Lemmas 5, 6 |
| Lemmas 7, 8 (schedule) | **Named change** (corrected, D6). Rounds are readiness rounds. A block is processed once all its half blocks have points; a region once all halves of all its splits have entries. These are the guards of A-07 §4 M13a and M14, with no size and no counting. The number of rounds is at most the height of the dependency order, so at most $\lvert\mathcal B\rvert$ and $\lvert\mathcal F\rvert$. **Not rechecked** |
| A-07 §5.2 (active objects) | Replaced by (S). Per block with $s=\lvert\Sigma(\beta)\rvert$: $1+2s+4s+2+1$ objects. Gluing (added, D12): the stored relation on the $2s$ split elements, at most $(2s)^2$ pairs per value over $O(\log s)$ squaring steps, plus the refinement sets ($\le 2s^2$ sets of $\le 8$ points). Tuples: $\sum_C2^{\lvert\Pi(C)\rvert-1}\le\lvert\mathcal F\rvert N^c$. All polynomial by (S) |
| A-07 §5.3 (work) | Not checked. BGS §5.2, Theorem 1(2), as cited in A-07, gives polynomial microsteps for every PTime program |
| Read-out | Verbatim: accept iff $\nu_V\neq\emptyset$ |

**What is not rechecked.**
- The program text with the changed gluing, join and schedule.
- The consistency argument of A-07 Lemma 8 (b) for the new branches.
- The step count.

The objects and Lemmas A and B are computed on the instances of §4. (D) is the open
hypothesis for every family except $Q_n$.

### 2.1 The product lemma (restated after D1)

**Condition (R).** For every region $A$ of a system, the graph on $\Sigma(A)$ whose edges
are the region-level commuting pairs is connected.

**Product lemma (derived).** Let $G=G_1\,\square\cdots\square\,G_k$. Let each factor carry
a split system $(\lambda_i,\mathcal F_i,\Sigma_i)$ with (A0), (A1), (A2), (A4) and (R).
Define the product system as follows:
- regions: the products $\prod_iA_i$, $A_i\in\mathcal F_i$;
- splits: split one coordinate $i$ by a split in $\Sigma_i(A_i)$;
- labels: $\lambda(e)=(i,\lambda_i(e_i))$ for an edge in coordinate $i$, where $e_i$ is
  its factor edge.

Then the product system satisfies (A0)–(A4) and (R). Sizes:
- $\lvert\mathcal F\rvert=\prod_i\lvert\mathcal F_i\rvert$;
- $\lvert\Sigma(\prod A_i)\rvert=\sum_i\lvert\Sigma_i(A_i)\rvert$;
- $\lvert\Pi(\prod A_i)\rvert=\sum_i\lvert\Pi_i(A_i)\rvert$;
- $\lvert\mathcal B\rvert\le\sum_k\lvert\mathcal B_k\rvert\prod_{j\ne k}\lvert\mathcal F_j\rvert$.

*Proof.* Write $C=\prod A_i$ and $C_{-k}=\prod_{j\ne k}A_j$.
- **(A0).** $V$ and the singletons are products. If $\lvert C\rvert\ge2$, some
  $\lvert A_i\rvert\ge2$, and a factor split of $A_i$ gives a split of $C$. Its cut is
  the factor cut $E_i(A_i^0,A_i^1)$ times $C_{-i}$, which is nonempty.
- **(A1).** At a vertex $z$, edges in different coordinates have different first label
  components. Within coordinate $i$, factor (A1) applies at $z_i$.
- **(A2).** A split along $i$ has cut labels $(i,\ell)$ with $\ell$ a label of the factor
  cut. The boundary labels of $C$ are $(k,\ell')$ with $\ell'$ a label of
  $\delta_k(A_k)$. For $k\ne i$ the first components differ. For $k=i$, factor (A2) makes
  them disjoint.
- **Blocks.** The block of $C$ with label $(k,\ell)$ is $b\boxtimes C_{-k}$: the edges in
  coordinate $k$ whose factor edge lies in $b$ and whose other coordinates lie in
  $C_{-k}$. Here $b$ is the factor block of $A_k$ with label $\ell$.
  - Its splits are of two types. Type $j\ne k$: $C_{-k}$ split along $j$ by some
    $\sigma\in\Sigma_j(A_j)$. Type $k$: $\{b^0\boxtimes C_{-k},b^1\boxtimes C_{-k}\}$ with
    $\{b^0,b^1\}\in\Sigma_k(b)$.
  - Every half of a split is again of the form block $\boxtimes$ product, and it is a
    block of a product region, by (A2) and its consequences.
  - So each half carries the restricted splits of every type that is still nontrivial on
    it.
- **(A4).** Commuting, case by case.
  - Type $j$ and type $j'$ with $j\ne j'$ commute. The halves are products, and the other
    split restricts to the same factor split.
  - Type $j$ and type $k$ commute, for the same reason, with the factor block split in
    place of a factor region split.
  - Two type-$j$ splits from $\sigma,\tau\in\Sigma_j(A_j)$ commute exactly when $\sigma$
    and $\tau$ commute at the region level in factor $j$.
  - Two type-$k$ splits commute exactly when the factor block splits commute.
  - So: if two or more types occur, any two splits of different types are adjacent, and
    the graph is connected. If only type $j$ occurs, (R) of factor $j$ gives
    connectedness. If only type $k$ occurs, then $C_{-k}$ is a single vertex, and factor
    (A4) gives connectedness.
- **(R) for the product.** Region splits along different coordinates commute: their
  quarters are products. Region splits along one coordinate reduce to factor (R).
$\square$

**Why (R) is needed.** The audit's T1 (computed, also in this note's log): $P_4$ with the
sparse system
- regions $\{0\},\dots,\{3\},\{0,1\},\{2,3\},\{0,1,2\},\{1,2,3\},V$;
- splits $V=\{0,1,2\}\sqcup\{3\}=\{0\}\sqcup\{1,2,3\}$, $\{0,1,2\}=\{0,1\}\sqcup\{2\}$,
  $\{1,2,3\}=\{1\}\sqcup\{2,3\}$ and the obvious ones;
- labels the edges.

This satisfies (A0)–(A4) but not (R): the two splits of $V$ do not commute. In
$P_4\square K_2$, the block of the four $K_2$-edges then fails (A4).

**Factors for which the hypotheses are proved here** (derived; each has labels equal to
the edges, so its blocks are single edges and its (A4) is vacuous):
- **$K_q$ with all nonempty subsets and all 2-partitions.** (A0)–(A2) hold. (R): any two
  2-partitions commute, because $h\cap r$ is empty (containment) or a part of a
  2-partition of $h$.
- **$P_m$ with all intervals and splits at one cut point.** (R): any two splits of an
  interval commute. The half on the side of the other cut point is cut by it into two
  intervals; the other half is contained.
- **$C_m$, $m\ge3$, with all arcs, the full cycle, and splits into two arcs.**
  - Proper arcs behave like intervals.
  - For the full cycle, a split is a pair of cut edges. Two such pairs commute iff they
    share a cut edge or interleave; nested pairs do not commute (corrected, D5; computed
    by the audit, T2).
  - The graph "share a cut edge" on the 2-sets of the $m$ edges is connected. So (R)
    holds.
- For general connected factors with all connected sets as regions: (R) is open. The
  audit found no counterexample on 5 vertices (T6).

**So the lemma is established** (derived, with the (A0)–(A4) checks computed on
instances) for every Cartesian product of complete graphs, paths and cycles with the
systems above. This covers Hamming graphs, grids, tori and their mixtures.

**Invariance of a product system.**
- Each factor system above is invariant under the automorphisms of its factor.
- The product system is then invariant under the automorphisms that permute coordinates
  of isomorphic factors and act by factor automorphisms.
- If every automorphism of $G$ is of that kind, (I) holds. I recall, without reading a
  source, that this is so when the factors are the prime factors of $G$.
  - $K_q$, $P_m$ ($m\ge3$) and $C_m$ ($m\ne4$) are prime. They have no induced 4-cycle,
    or are complete.
  - $C_4=K_2\square K_2$ is not prime.
- **Computed:**
  - $C_4\square C_4=Q_4$ with arcs is not invariant: 256 of 384 automorphisms move it.
  - $K_3\square C_4$ is invariant (48 of 48), because there
    $\mathrm{Aut}=\mathrm{Aut}(K_3)\times\mathrm{Aut}(C_4)$.
  - So primality is sufficient (recalled), not necessary.

## 3. A necessary condition from symmetry

By (I), a usable split system is $\mathrm{Aut}(G)$-invariant. By Lemma B, the entry of $C$
has exactly $2^{\lvert\Pi(C)\rvert-1}$ tuples.

**Complete graphs $K_m$, $m\ge5$ (derived).**
- $\mathrm{Sym}_m$ acts primitively on 2-sets. Its stabilizer
  $\mathrm{Sym}_2\times\mathrm{Sym}_{m-2}$ is maximal for $m\ne4$. This is recalled, not
  read in a source.
- So the only invariant partitions of $E$ are $\{E\}$ and the partition into single
  edges, and (A1) excludes $\{E\}$.
- Follow the larger half from $V$: some region has size $s$ with $m/3\le s\le2m/3$. It has
  $s(m-s)\ge2m^2/9$ blocks, against $\log_2N\approx m$.
- So no invariant system meets (S).
- **Computed** for $K_4$ to $K_7$ with all subsets as regions:
  - $\max\lvert\Pi\rvert=4,6,9,12$, against $\log_2N=4.81,5.91,6.98,8.06$ (exact values,
    corrected, D13);
  - the objects divided by $N$ are $4.0,13.0,73.5,622$;
  - this system is invariant (computed, all of $\mathrm{Sym}_m$). It is (S) that fails as
    $m$ grows, not (I).
- **$K_8=\mathrm{Cay}(\mathbb Z_2^3,\mathbb Z_2^3\setminus0)$ with cosets.** It satisfies
  (A0)–(A4) and (S), but not (I). Computed: the automorphisms enumerated move it (see
  log).

**$K_{m,m}$ (derived, sketch).** The same argument applies. $\mathrm{Aut}$ acts
transitively on edges. The invariant edge partitions that are injective at each vertex are
the single edges. A middle region has $\Theta(m^2)$ blocks, against $\log_2N\approx m$.
- $K_{m,m}$ for $m=2^{r-1}$ is $\mathrm{Cay}(\mathbb Z_2^r,\text{odd vectors})$. Its
  coset system satisfies (A0)–(A4) and (S), but not (I). Computed for $K_{4,4}=FQ_4$ and
  $K_{8,8}$ (see log).
- This is consistent with the Cayley row of §4. That row now requires (I) and (D)
  (corrected, D2).

## 4. Examples

Columns:
- "Axioms": (A0)–(A4), by the proof cited, and computed on the instances named;
- "(I)": computed on the instances, with $\mathrm{Aut}(G)$ enumerated from the graph alone;
- "(D)": proved, computed, or not checked.

"Covered" refers to the theorems that A-08 §10 reads:
- PSS Thm 6.1 / Schalthöfer Thm 5.15: maximal degree $\ge|V|/k$;
- PSS Thm 5.1 / Schalthöfer Thm 5.1: a preorder with small classes, given in the input;
- DRR: an ordered base graph.

**Admits, with what is checked.**

| Family, system | Axioms | (S): regions; $\max\lvert\Pi\rvert$; $\log_2N$ | (I) | (D) | Covered? | Instances (computed) |
| --- | --- | --- | --- | --- | --- | --- |
| $Q_n$, subcubes | A-04, A-07 | $3^n$; $n$; $\approx2n$ | yes | **proved** (A-07 §3–4, ruled proved) | no (A-08 §10.5) | $Q_3$, $Q_4$ |
| Hamming $H(n,q)$, $q\ge3$ fixed: $K_q^{\square n}$, all subsets | product lemma | $(2^q-1)^n$; $n\lfloor q^2/4\rfloor$; $\approx n(q-1+\log_2q)$ | yes on $H(2,3)$, $H(3,3)$, $H(2,4)$; in general, by primality of $K_q$ (recalled) | **not checked**; P4 needs an Opp that tolerates triangles | not found (vertex-transitive; degree $n(q-1)\ll|V|/k$; derived as in A-08 §10.5) | $H(2,3)$ all 512 charges; $H(3,3)$, $H(2,4)$ |
| Torus $C_m^{\square n}$, $m\ge3$, $m\ne4$, arcs | product lemma | $(m^2-m+1)^n$; $2n$; $\approx n(2+\log_2m)$ | yes on $C_5\square C_5$, $C_5\square C_6$; **no** at $m=4$ (D3), where $C_4^{\square n}=Q_{2n}$ is covered by the row $Q_n$ instead | **not checked** | $n$ growing: not found. $n$ fixed: see the remark after the table | $C_5\square C_5$, $C_5\square C_6$, $C_4\square C_4$ (not invariant) |
| Grid $P_m^{\square n}$, $n\ge3$, intervals | product lemma | $(m(m+1)/2)^n$; $2n$ | yes on $P_3^{\square3}$ | **not checked** | not found; see the remark | $P_3^{\square3}$; $P_4^{\square2}$ (objects only; (G0) fails at the corners) |
| Products of complete graphs, paths and cycles ($m\ne4$) | product lemma | product | by primality (recalled) | **not checked** | not checked | $K_3\square C_4$, $C_4\square P_3$ |
| Folded cube $FQ_n$, $n\ge5$: $\mathrm{Cay}(\mathbb Z_2^{n-1},\{e_1,\dots,e_{n-1},\mathbf1\})$, cosets | Cayley paragraph; (A4) computed | $\le2^{2n-1}$; $n$; $\approx2n$ | yes on $FQ_5$; the audit also found it on $FQ_6$. **No** on $FQ_4=K_{4,4}$ | **not checked** | not found | $FQ_5$; $FQ_4$ (not invariant) |
| Halved cube $\tfrac12Q_n$, cosets | Cayley paragraph; (A4) computed | $\le2^{\binom n2+n-1}$; $\binom n2$; $\approx\binom n2+n$ | yes on $\tfrac12Q_5$ | **not checked** | not found | $\tfrac12Q_5$ |
| Johnson $J(n,k)$, $k=\Theta(n)$, slices | argued in the first version; (A0)–(A4) computed by the audit on $J(5,2)$, $J(6,3)$ | $\le3^n$; $\le n^2/3$; $\approx k(n-k)$ | yes on $J(5,2)$, $J(6,3)$ (audit; not rerun here) | **not checked** | not found | audit only |

**Remark on fixed dimension** (corrected, D11). For tori and grids of fixed dimension,
$|\mathrm{Aut}(G)|$ is polynomial in $|V|$. One may hope that another route exists there,
for example individualizing a few vertices in parallel and then running an ordered
algorithm. **No argument is given here.** This is a remark, not a derived claim.

**Cayley graphs $\mathrm{Cay}(\mathbb Z_2^r,S)$ with the coset system** (rewritten, D2).
- The system: regions are the cosets of the subgroups spanned by subsets of $S$; splits
  are by index-2 subgroups of that kind; labels are the generators.
- (A0)–(A3) and (S) always hold (derived).
  - A spanning set of $H$ taken from $S$ gives an index-2 subgroup of that kind.
  - The cut labels lie in $H\setminus H'$, and the boundary labels outside $H$.
  - Regions $\le2^{\lvert S\rvert+r}\le2N$.
  - $\lvert\Pi\rvert\le\lvert S\rvert\le\log_2N+1$.
- What decides is (A4), (I) and (D).
  - (A4) is computed on every instance run.
  - (I) holds on $FQ_5$, $\tfrac12Q_5$ and two of the three sets $S$ of size 6. It fails
    on $K_8$, $K_{8,8}$, $FQ_4$ and the third set $S=\{4,5,7,8,9,12\}$ (computed; the
    first version missed this last one, D4).
  - (D) is not checked for any of them.
- So the criterion is: the coset system admits the scheme iff (A4), (I) and (D) hold. It
  does not by itself admit $K_{m,m}$, in agreement with §3.
- Abelian groups that are not elementary 2-groups: cyclic factors need arcs, not cosets
  (torus row). In general this is not decided.

**Does not admit.**

| Family | Reason | Covered? |
| --- | --- | --- |
| $K_m$, $m\ge5$ | §3: no invariant system meets (S) | yes (PSS Thm 6.1; Schalthöfer Cor 5.24) |
| $K_{m,m}$ | §3 sketch | yes (PSS Thm 6.1) |

**Not decided.**

| Family | What is known here | Covered? |
| --- | --- | --- |
| Johnson $J(n,2)=T(n)$ (and $k\ge2$ fixed) | The slice family fails (S); corrected wording, D14. Any subfamily closed under halves and containing $V$ contains the regions $\{x\subseteq D\}$ with $|D|=n,n-1,\dots,2$: a slice region $\{x\subseteq D\}$ splits only into $\{x\subseteq D\setminus\{d\}\}$ and $\{x\ni d\}$. At $|D|=\lceil n/2\rceil$ the boundary has $\lfloor n^2/4\rfloor$ label classes (swap pairs $\{a,z\}$, $a\in D$, $z\notin D$), against $\log_2N\approx2n+2\log_2n$ (degree $2(n-2)$). Other invariant families are not examined | not found |
| Odd graphs $O_{k+1}=K(2k+1,k)$ | The slice family fails (A0): a slice with $F_1\neq\emptyset$ is independent. Confirmed by the audit on $O_3$ | not found |
| Kneser $K(n,k)$, $k$ fixed, $n\to\infty$ | Not examined for the scheme | **yes**: degree $\binom{n-k}k\ge|V|/2$ for large $n$ (PSS Thm 6.1) |
| Abelian Cayley graphs in general | see the Cayley paragraph | — |
| Bounded-degree expanders; random 3-regular graphs | §5 (a) | — |

**Computed** (log `checks/A-09_generic_scheme.log`, second version). The axiom names in the
log map to this note as follows:
- "A2 shared cut blocks" and "A3 carry or split" together are (A2);
- "A4" is (A3), and "A5" is (A4);
- "(R) per factor" is (R).

On every instance where the axioms hold, all of these hold:
- the read-out equals the parity for every charge tested;
- TheUnique succeeds;
- each block gets two point classes, one element per split;
- Lemma B holds on the first two charges.

For (I), $\mathrm{Aut}(G)$ is enumerated by backtracking on the graph alone. For $K_8$ and
$K_{8,8}$ the enumeration stops at a cap, which suffices for a negative answer.
Equivariance is run only on invariant systems, with automorphisms drawn from
$\mathrm{Aut}(G)$.

The $Q_4$ counts (81, 108, 184, 1365) equal those of `checks/A-04_hypercube_dp.log`. At
$Q_3$ the logs differ (30 against 31 tuples) because the last charges have different
parities (audit T5; corrected, D13). Small cases decide nothing asymptotic (`STATE.md` E3).

## 5. The two limits

**(a) The budget, and what the scheme says about bounded degree.**
- *What the scheme spends.* By Lemma B an entry has exactly $2^{|\Pi(C)|-1}$ tuples.
  Points and gluing cost polynomially in $\sum_\beta|\Sigma(\beta)|$. So the scheme needs
  $|\Pi(C)|=O(\log N)$ and polynomially many regions and blocks. Block sizes and boundary
  sizes are free: a block of $Q_n$ has $2^d$ edges and costs 2 points.
- *Where the size of the gadgets matters* (rewritten, D9).
  - On $Q_n$, $N=\Theta(|V|^2)$ (audit T8). So "polynomial in $|V|$" and "polynomial in
    $N$" are the same there. The first version's distinction is withdrawn.
  - On $\tfrac12Q_n$ the scheme does use the gadget budget.
    $\max|\Pi|=\binom n2$ while $\log_2|V|=n-1$. Its entries are superpolynomial in
    $|V|$, but at most $N$. $J(n,n/2)$ is similar.
- *For bounded degree*, $\log_2N=\log_2|V|+O(1)$. The scheme then needs a split system
  with $O(\log|V|)$ label classes per boundary. Size does not exclude this: tori and grids
  of fixed dimension have bounded degree and satisfy (A0)–(A4), (S) and (I) (computed on
  small instances). Their (D) is not checked.
- *What the scheme does not suggest.* It gives no method for base graphs without a
  product-like or coset-like structure.
  - (A2) makes every label class act like a parallel class between sibling regions.
  - For a Cayley graph with coset regions and generator labels, the splits must be
    index-2 subgroups. So the group order is a power of 2 (derived, sketch). Groups such
    as $\mathrm{SL}_2(\mathbb F_p)$, whose Cayley graphs give bounded-degree expanders,
    have no such chain (not checked).
  - No region family is known to me for expanders. This is not a proof that none exists.
- *Three-regular graphs* (corrected, D10).
  - A-08 §10.4 records that PSS name three-regular graphs (TOCL p. 7:26) and Pakusa
    names unordered cubic graphs (thesis p. 160) as next cases. Random ones are the
    phrase of this issue, not of those sources.
  - For an asymmetric graph the scheme is not needed if an order is CPT-definable from
    the CFI graph. Whether it is, is not checked here.
  - For a symmetric cubic graph, the scheme reduces the question to this: is there an
    invariant split system with $O(\log|V|)$ classes per boundary that is definable
    from the bare graph?
- Pago 2023's lower bounds (H-01 §4) concern CFI-symmetric programs. The scheme is not
  CFI-symmetric on $Q_n$ (A-04 §4, check 7). That check was not run on the other
  families.

**(b) Treewidth and symmetry.**
- *Treewidth.*
  - Treewidth governs the counting logics. CFI graphs over $G$ of treewidth $t$ are
    $\mathcal C^t$-equivalent (H-01 §3, Theorem 6). Pago's lower bound measures
    sensitivity in $\mathrm{tw}$ (H-01 §4).
  - The scheme ignores treewidth. $Q_n$ has treewidth $\Theta(2^n/\sqrt n)$ (H-01 §8,
    cited there, not read). The tori and Hamming graphs also have large separators.
  - The scheme stores one bit per boundary block. That is possible because the boundary
    labellings that extend inside a connected region form an affine hyperplane: they
    depend only on the total parity.
  - What limits the coarsening into blocks is (A2), the gluing, not the separator size.
- *Symmetry.* It enters in two ways.
  - It forces the union over all splits, and with it the gluing (A4). With a definable
    order, one split per region would do. That case is not checked.
  - Through (I), it excludes $K_m$ and $K_{m,m}$ (§3), and the non-invariant coset and
    arc systems of §4.
  - The scheme sits between the two known regimes: little symmetry (an order or small
    classes; DRR, PSS Thm 5.1), and linear degree (all subsets; PSS Thm 6.1).
  - Its examples range from bounded degree (tori, grids of fixed dimension), through
    logarithmic degree ($Q_n$, $H(n,q)$, $FQ_n$), to degree about $(\log|V|)^2$
    ($\tfrac12Q_n$, $J(n,n/2)$). The first version said "logarithmic degree" only, which
    understated this (D9).

## 6. Most informative next families, and the property to check first

1. **Tori $C_m^{\square n}$, $m\ge5$ fixed, $n$ growing, and Hamming $H(n,q)$, $q\ge3$
   fixed.** Check (D) first: coordinates, arcs or subsets, and product regions from the
   bare CFI graph, as A-07 §3 P4–P7 do for $Q_n$. $K_q$ needs an Opp that tolerates
   triangles.
2. **Halved and folded cubes.** Check (D) first. Then check (I) for all $n$ through
   $\mathrm{Aut}(\tfrac12Q_n)$ and $\mathrm{Aut}(FQ_n)$, including $n=6$.
3. **Johnson $J(n,2)$.** Is there any $\mathrm{Sym}_n$-invariant split system meeting (S)?
   Check (S) first against the invariant label partitions. The labels are swap pairs or
   finer.
4. **Odd graphs $O_{k+1}$.** Is there any invariant family with (A0)?
5. **Cubic vertex-transitive graphs of large treewidth.** Check (A2) first, for coset
   regions and generator labels; then ask whether a non-coset family can satisfy (A2).
6. **Factors with all connected sets.** Does (R) hold for every connected graph? The
   audit found no counterexample on 5 vertices.

## 7. Not verified

- Theorem A-09 is derived and **conditional on (D)**. Not rechecked:
  - the program text with the transitive-closure gluing, the generalized join and the
    readiness schedule;
  - A-07 Lemma 8 (b) for the new branches;
  - the step count.
- (D) is checked for no family other than $Q_n$. The script builds every family from
  coordinates. (I) is computed on small instances only, as a necessary condition.
- "(D) implies (I)" is argued from the semantics, not read as a lemma in BGS.
- These are argued and not audited in this version: the product lemma (restated), (R) for
  $K_q$, $P_m$ and $C_m$, the $K_m$ argument, the $K_{m,m}$ sketch, the Cayley paragraph,
  and the $J(n,2)$ statement.
- Recalled, not read in a source:
  - primitivity of $\mathrm{Sym}_m$ on 2-sets;
  - that the automorphisms of a product of prime factors are generated by factor
    automorphisms and permutations of isomorphic factors;
  - the primality of $K_q$, $P_m$ and $C_m$ ($m\ne4$).
- The remark on fixed dimension (§4) is not an argument.
- Coverage remarks rest on A-08's reading of PSS, Schalthöfer and Pakusa. No source was
  read in this run.
- The CFI-symmetry check (A-04 check 7) was not run on the new families.
- Small instances decide nothing asymptotic.

## 8. Changes after the audit

Audit: `ledger/2026-12-07-A-09-auditor-1.md` (fail). A-04 and A-07 were not edited.

| Defect | Change |
| --- | --- |
| D1 (product lemma false) | §2: region-level commuting defined, and condition (R) stated. §2.1: lemma restated with (A0), (A1), (A2), (A4) and (R) for each factor; proof written by split types; (R) proved for $K_q$, $P_m$, $C_m$; the T1 counterexample recorded; the products for which the lemma is established are named. §4 product rows now cite the restated lemma |
| D2 (Cayley criterion) | §4 Cayley paragraph rewritten. (A0)–(A3) and (S) hold for every coset system; admits iff (A4), (I) and (D). Consistent with §3 $K_{m,m}$, which is now shown as a non-invariant coset system |
| D3 (torus, grid, (D) status) | Torus restricted to $m\ne4$, with the $m=4$ failure computed. Every admits row has a column (D): proved for $Q_n$ only, not checked elsewhere. §5(a) says (D) is not checked |
| D4 (no invariance test) | Script: `graph_automorphisms` enumerates $\mathrm{Aut}(G)$ from the graph alone. `invariance` tests $\mathcal F$, the label partition and $\Sigma$. Equivariance runs with automorphisms drawn from $\mathrm{Aut}(G)$. Every example rerun, plus $H(2,4)$, $C_5\square C_6$, $C_4\square C_4$, $P_3^{\square3}$, T1, $K_8$, $K_{8,8}$, $FQ_4$. The log is replaced |
| D5 | Full-cycle commuting corrected: sharing a cut edge or interleaving commute; nesting does not |
| D6 | Schedule row: readiness rounds, no sizes |
| D7 | (D) implies (I) argued from the symmetry of states, not from Prop 3 |
| D8 | Conventions: the exact error term of $\log_2N$ |
| D9 | §5(a) gadget paragraph rewritten; §5(b) degree range corrected |
| D10 | §5(a): attribution of the benchmark corrected; "hard members are symmetric" removed |
| D11 | Torus remark on fixed dimension: now a remark with no argument |
| D12 | Gluing objects counted in the §5.2 row |
| D13 | $Q_3$ counts explained; $\log_2N$ given exactly in §3. The hand-in timing slip is corrected in the second hand-in; the first hand-in is a record and is not edited |
| D14 | $J(n,2)$: the statement now says which regions are forced and why |
| Also | (A3) noted as a consequence of (A0)–(A2). (I) added as an explicit hypothesis of the theorem, which is marked conditional |
