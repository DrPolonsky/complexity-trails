# A-09. Which base graphs admit the scheme of A-04

Builder note, 7 Dec 2026. **Third version.** It was reworked after
`ledger/2026-12-07-A-09-auditor-1.md` (fail, D1 to D14; changes in §8) and after
`ledger/2026-12-07-A-09-auditor-2.md` (pass with defects F1 to F7; changes in §9).
The wording defects G1 to G3 of `ledger/2026-12-07-A-09-auditor-3.md` (pass) were
corrected on 8 Dec 2026, and the status lines follow the chair's ruling on A-09; changes
in §10.

**Status.**
- Everything is **derived**, except the lines marked **computed** (script
  `checks/A-09_generic_scheme.py`, log `checks/A-09_generic_scheme.log`).
- Theorem A-09 is derived and **conditional** on definability (D).
- **The hypercube case**, as the chair's third ruling states it
  (`ledger/2026-12-07-A-07-chair-3.md`): **the hypercube theorem is proved.** That is the
  Theorem of `notes/a/A-04-hypercube-dp.md` §3.2, the Theorem of
  `notes/a/A-07-choiceless-program.md` §4, and Theorem A of
  `notes/a/A-10-literature-convention.md`.
  - The statement holds for every $n\ge3$, on the bare CFI graph in the convention of E1
    and in Pago's.
  - It is a promise result: nothing is claimed for structures outside the class.
  - For $Q_n$, (D) is part of that ruling (A-07 §3, Lemmas 1–6).
- For every other family, (D) is not checked.
- The generalized lemmas that the theorem needs (A\*, G\*, C\*, B\*) are written out in
  §2.2. They are proved: the chair's ruling on A-09 (`BOARD.md`, chair's notes, 7 Dec),
  on the third audit.

This note characterizes the scheme of A-04 and A-07. It makes no claim about the
literature beyond what A-08 and H-01 record. A-04 and A-07 are cited by section and by
their revised lemma names; another builder is editing them editorially at the moment.

**"Passes the base-level conditions"** means, in this note: (G0), (A0)–(A4), (S) and (I)
of §2 hold. It says nothing about (D). No family other than $Q_n$ is said here to admit
the scheme, because (D) is open for all of them.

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
- **Names** (F7). In this note, (A0)–(A4) always mean the axioms of §2. The clauses of
  A-04's Lemma A, which A-04 calls (A1) to (A4), are written here A-04 Lemma A(1) to A(4).
  The generalized lemma of §2.2 has clauses (a1) to (a4).

## 1. The properties of $Q_n$ that A-04 and A-07 use, and where

| # | Property of $Q_n$ | Where it is used |
| --- | --- | --- |
| U1 | Simple and triangle-free, degree $n\ge3$ | A-07 §3, Lemma 1 (Four; $2^{n-3}\ge2$ common neighbours), Lemma 2 (a third edge at $u$; no triangle), Lemma 3 (stars are injective); Lemma 4 uses "triangle-free" in Opp, which falls under (D) below |
| U2 | The subcubes form a family $\mathcal F$ with $V$ and the singletons. It is invariant under $\mathrm{Aut}(Q_n)$, and $\lvert\mathcal F\rvert=3^n$ | A-04 §2; A-07 §3 P6, Lemma 5; read-out at $C=V$; leaves $\nu_{\{v\}}=\tau_v$ |
| U3 | Each subcube of dimension $d\ge1$ has $d$ splits into two subcubes, with a nonempty cut | A-04 §3.2 Entries (union, then TheUnique over splits); A-07 §3 Lemma 6 item 6 |
| U4 | The boundary splits by direction: $\delta(C)=\bigsqcup_{j\notin D}E_j(C)$, at most $n$ blocks | A-04 §2; entries are tuples with one point per block; A-07 §4 `comp`, `dr` |
| U5 | The cut of a split along $i$ is one block, $E_i(C^0)=E_i(C^1)$, shared by both halves, with the same two points | A-04 §3.2 Lemma F (independence of the face), "Entries" (equality test), proof of Lemma B; A-07 §3 Lemma 6 item 2; A-07 §4 join $J$ |
| U6 | For $j\notin D$, $E_j(C)=E_j(C^0)\sqcup E_j(C^1)$, and this is a split of the block | A-04 §3.2 $a_j\cdot_ib_j$; A-07 §4 `prod`; Lemma 6 item 7 |
| U7 | Every block with $\ge2$ edges has a split; single-edge blocks are the leaves; half blocks are disjoint | A-04 §3.2 "Blocks and labellings", "Definition of the points, and Lemma A: one recursion on $d$" (proof items 1–7); A-07 §4 M13a leaf branch; Lemma 6 item 8 |
| U8 | Any two splits of a block commute: the four quarters are blocks, reached in both orders, and each half is split by the other split | A-04 §3.2 "Quarter sets" (facts (Q), (Q'), (sp)), Lemma G (G1)–(G3), Proposition C; A-07 §4 `Q`, `Cls`, M13a, M13b |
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

**This is a promise result** (F5), as the hypercube theorem is (A-04 §3.2, after Lemma B;
chair's third ruling). The program is claimed to behave so only on structures isomorphic
to CFI graphs over members of $\mathcal K$. Nothing is claimed for other structures; on
$Q_n$ a corrupted input may be accepted (`checks/audit_A-12_corrupt.log`, cited in A-04).

Hypothesis 3 follows from 4. It is listed because it is necessary and testable.

**What the proof rests on.**
- §2.2: the generalized Lemmas A\*, G\*, C\* and B\*. Proved: the chair's ruling on A-09
  (`BOARD.md`, chair's notes, 7 Dec), on the third audit.
- A-07 §3 (Lemmas 1–3, with the named changes below).
- The program description of A-07 §4 with named changes. Its generalized text is **not
  written**; see "What is not rechecked".

**Proof, step by step against A-04 and A-07.** "Verbatim" means that the argument holds as
written once the named objects are replaced.

| Step | Status in the abstract setting |
| --- | --- |
| P1, A-07 Lemma 1 (edge atoms) | Holds with a named change: $n\ge3$ becomes minimum degree $\ge3$. An edge atom has $2^{\deg u-2}+2^{\deg v-2}\ge4$ neighbours. A gadget vertex at $v$ with $\deg v\ge4$ has $2^{\deg v-3}\ge2$ common neighbours with two of its neighbours. A gadget vertex of degree 3 fails Four. Triangles do no harm (confirmed by the audit, E4) |
| P2, Lemma 2 (pairs) | Holds with a named change. The third edge needs $\deg u\ge3$. The converse step needs $\deg u\ge4$, or $\deg u=3$ and no triangle; hence (G0). $K_4$ fails it: $\mathrm{adj}(12)=\mathrm{adj}(34)$ |
| P3, Lemma 3 | Verbatim (minimum degree $\ge2$) |
| P4–P7, Lemmas 4–6 | Replaced by hypothesis (D). Lemma 6 items 1–2: blocks are edge sets. Items 3–5: not needed. Item 6: (A0). Item 7: the definition of $\Sigma(\beta)$. Item 8: (A1) |
| A-04 §3.2 Lemma A (one recursion with the definition of points) | §2.2 Lemma A\*: a written proof there, step by step, with the replacements listed. Proved by the chair's ruling on A-09 (`BOARD.md`, chair's notes, 7 Dec) |
| A-04 §3.2 Lemma F (independence of the face) | Not needed: in §2.2 the points are defined from the edge set of a block and $\Sigma(\beta)$, which depends on the edge set alone |
| A-04 §3.2 quarter facts (Q), (Q'), (sp), Lemma G, Proposition C (the gluing) | §2.2 facts (R1)–(R3), (sp\*), Lemma G\* (3- and 4-piece refinements, transitive closure) and Proposition C\*: a written proof there. Proved by the chair's ruling on A-09 (`BOARD.md`, chair's notes, 7 Dec). The closure is computed by squaring a stored relation, in $O(\log\lvert\Sigma(\beta)\rvert)$ steps. **Not written as program text** |
| A-07 §4 Fact S | §2.2 Lemma A\* items 4\* and 6: a split element determines its block (support) and its split (the supports of its pair elements) |
| Entries and join | **Named change.** Components are named by their block (`pb`). The equality test runs on every cut block. Carried blocks are copied. Split blocks use `prod` |
| A-04 §3.2 Lemma B | §2.2 Lemma B\*: several cut blocks, carried blocks; a written proof there. Proved by the chair's ruling on A-09 (`BOARD.md`, chair's notes, 7 Dec) |
| Uses of TheUnique (A-07 §4) | Each row rests on (A0)–(A3) and Lemmas A\*, B\*, in place of A-07 Lemmas 5, 6. The row "sp in Q" becomes $\mathrm{sp}(h,\rho)$ of (sp\*), used only for commuting pairs |
| Lemmas 7, 8 (schedule) | **Named change** (corrected, D6). Rounds are readiness rounds. A block is processed once all its half blocks have points; a region once all halves of all its splits have entries. These are the guards of A-07 §4 M13a and M14, with no size and no counting. The number of rounds is at most the height of the dependency order, so at most $\lvert\mathcal B\rvert$ and $\lvert\mathcal F\rvert$. **Not rechecked** |
| A-07 §5.2 (active objects) | Replaced by (S). Per block with $s=\lvert\Sigma(\beta)\rvert$: $1+2s+4s+2+1$ objects. Gluing (added, D12): the stored relation on the $2s$ split elements, at most $(2s)^2$ pairs per value over $O(\log s)$ squaring steps, plus the refinement sets ($\le 2s^2$ sets of $\le 8$ points). Tuples: $\sum_C2^{\lvert\Pi(C)\rvert-1}\le\lvert\mathcal F\rvert N^c$. All polynomial by (S) |
| A-07 §5.3 (work) | Not checked. BGS §5.2, Theorem 1(2), as cited in A-07, gives polynomial microsteps for every PTime program |
| Read-out | Verbatim: accept iff $\nu_V\neq\emptyset$ |

**What is not rechecked.**
- The program text with the changed gluing (commuting test, transitive closure), join
  (carried blocks, several cut blocks) and readiness schedule. A-07's text has none of
  these. So the existence of the BGS program rests on a described program, not a written
  one.
- The consistency argument of A-07 Lemma 8 (b) for the new branches.
- The step count.

The mathematical content of the objects (Lemmas A\*, G\*, C\*, B\*) is written out in §2.2,
and computed on the instances of §4. (D) is the open hypothesis for every family except
$Q_n$.

### 2.1 The product lemma (restated after D1)

**Condition (R).** For every region $A$ of a system, the graph on $\Sigma(A)$ whose edges
are the region-level commuting pairs is connected.

**Product lemma (proved: the chair's ruling on A-09, `BOARD.md`, chair's notes, 7 Dec).**
Let $G=G_1\,\square\cdots\square\,G_k$. Let each factor carry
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

**Factors for which the hypotheses have a written proof here** (derived; each has labels
equal to the edges, so its blocks are single edges and its (A4) is vacuous):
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

**What the lemma gives** (derived; corrected wording, F3). Every Cartesian product of
complete graphs, paths and cycles, with the systems above, satisfies (A0)–(A4) and (R).
Hamming graphs, grids and tori are such products. This concerns the base-level axioms
only. It says nothing about (D), and so nothing about whether the scheme runs on these
graphs.

**Invariance of a product system.**
- Each factor system above is invariant under the automorphisms of its factor.
- The product system is then invariant under the automorphisms that permute coordinates
  of isomorphic factors and act by factor automorphisms.
- If every automorphism of $G$ is of that kind, (I) holds. I recall, without reading a
  source, that this is so when the factors are the prime factors of $G$.
  - $K_q$, $P_m$ ($m\ge3$) and $C_m$ ($m\ne4$) are prime, with a written proof by the
    reason given: a Cartesian product of two connected graphs with at least two vertices each
    has an induced 4-cycle, and these graphs have none (audit 2, E4). What remains
    recalled is only the structure of $\mathrm{Aut}$ of a product of primes.
  - $C_4=K_2\square K_2$ is not prime.
- **Computed:**
  - $C_4\square C_4=Q_4$ with arcs is not invariant: 256 of 384 automorphisms move it.
  - $K_3\square C_4$ is invariant (48 of 48), because there
    $\mathrm{Aut}=\mathrm{Aut}(K_3)\times\mathrm{Aut}(C_4)$.
  - So primality is sufficient (recalled), not necessary.

### 2.2 The generalized lemmas, written out (after the second audit, F2)

**Status.** Proved: the chair's ruling on A-09 (`BOARD.md`, chair's notes, 7 Dec), on
the third audit (`ledger/2026-12-07-A-09-auditor-3.md`, pass). This section states and
proves the analogues of A-04 §3.2 Lemma A, the quarter facts, Lemma G, Proposition C and
Lemma B. It follows the
written proofs of A-04 §3.2 (revised version, audited and ruled in
`ledger/2026-12-07-A-07-chair-3.md`) step by step. The table at the end says, for each
step, which hypothesis here replaces which property of the hypercube. **As far as I can
tell, the carry-over does not stop at any step.** What stays unwritten is the program
text (§2, "What is not rechecked"), not the mathematics.

**Setting.** A split system on a connected $G$ with (A0), (A1), (A2) and (A4), hence (A3).
Four facts are used throughout.
- **(H1) Splits partition.** For $\beta\in\Pi(C)$ and $\{C^0,C^1\}\in\Sigma(C)$, the
  parts $\beta\cap\delta(C^0)$ and $\beta\cap\delta(C^1)$ are disjoint, and their union
  is $\beta$.
  - Each edge of $\beta$ has exactly one end in $C$, and that end lies in $C^0$ or in
    $C^1$.
  - An edge with ends in both $C^0$ and $C^1$ has both ends in $C$, so it is not in
    $\delta(C)$.
  - So every split of a block is a partition of it into two disjoint nonempty edge sets.
- **(H2) Halves are blocks.** By (A2), $\beta\cap\delta(C^a)\in\Pi(C^a)$. So a half of a
  block split is a block, with its own set of splits.
- **(H3) Blocks are edge sets.** $\Sigma(\beta)$ is defined from the edge set $\beta$
  alone: a union over all regions $C$ with $\beta\in\Pi(C)$. So everything defined below
  from $\beta$ and $\Sigma$ is a function of the edge set.
- **(H4) Well-foundedness.** Every block with at least two edges has a split (A3), and
  each half has fewer edges.

**What Lemma G\* uses.** Besides the points of Lemma A\* and the facts (H1) and (H3),
Lemma G\* itself uses only (H2), (H4), the commuting of the pair compared, and (A4). This
is the third audit's reading (`ledger/2026-12-07-A-09-auditor-3.md`, E1 and E2). Its
examples that break one hypothesis test it.

**Labellings and values.** These are as in A-04 §3.2, "Blocks and labellings".
- A labelling $\ell$ of $\beta$ picks $\ell(e)\in\{e^0,e^1\}$ for each edge.
- For the proofs only, $\mathrm{par}(\ell)$ is the number of edges with $\ell(e)=e^1$,
  mod 2.
- $\mathrm{supp}(y)$ is the set of edges with an atom in $\mathrm{TC}(y)$, or equal to
  $y$.

**Definition of the points, with Lemma A\*: one recursion on $|\beta|$.**
- $|\beta|=1$, $\beta=\{e\}$: $\mathrm{pt}_\beta(\ell)=\ell(e)$.
- $|\beta|\ge2$. For $\sigma=\{\beta^0,\beta^1\}\in\Sigma(\beta)$ let
  $a=\mathrm{pt}_{\beta^0}(\ell|_{\beta^0})$ and $b=\mathrm{pt}_{\beta^1}(\ell|_{\beta^1})$.
  By (a1) for the halves, each half has exactly two points. Let $\bar a,\bar b$ be the
  other points. Set
  $$x_\sigma(\ell)=\bigl\{\{a,b\},\{\bar a,\bar b\}\bigr\},\qquad
  \mathrm{pt}_\beta(\ell)=\{x_\sigma(\ell):\sigma\in\Sigma(\beta)\}.$$
  $x_\sigma$ is symmetric in the two halves, so the unordered split suffices.
- Write $\mathrm{Pt}(\beta)$ for the set of points, $\mathrm{Sp}(\beta,\sigma)$ for the
  set of the $x_\sigma(\ell)$, and $\mathrm{Sp}(\beta)=\bigcup_\sigma\mathrm{Sp}(\beta,\sigma)$.

**Lemma A\*.** Let $\beta$ be a block.
- (a1) $\mathrm{pt}_\beta(\ell)=\mathrm{pt}_\beta(\ell')$ iff
  $\mathrm{par}(\ell)=\mathrm{par}(\ell')$. So $\beta$ has exactly two points. For
  $|\beta|\ge2$ they have no common element.
- (a2) Every point of $\beta$ has support $\beta$.
- (a3) Let $|\beta|\ge2$ and $\sigma\in\Sigma(\beta)$.
  - $x_\sigma(\ell)=x_\sigma(\ell')$ iff $\mathrm{par}(\ell)=\mathrm{par}(\ell')$.
  - Each pair in $x_\sigma(\ell)$ has one point of each half of $\sigma$.
  - For $\sigma\ne\sigma'$ in $\Sigma(\beta)$, $x_\sigma(\ell)\ne x_{\sigma'}(\ell')$ for
    all $\ell,\ell'$.
- (a4) $\rho_F\,\mathrm{pt}_\beta(\ell)=\mathrm{pt}_\beta(\ell+F)$ and
  $\rho_F\,x_\sigma(\ell)=x_\sigma(\ell+F)$. Under (I), the lift of
  $\pi\in\mathrm{Aut}(G)$ maps $\mathrm{pt}_\beta(\ell)$ to
  $\mathrm{pt}_{\pi\beta}(\pi\ell)$.

Values: $\mathrm{val}(\mathrm{pt}_\beta(\ell))=\mathrm{val}(x_\sigma(\ell))=\mathrm{par}(\ell)$,
well defined by (a1) and (a3); $\mathrm{val}(e^b)=b$.

*Proof.* Induction on $|\beta|$, by (H4). The items follow A-04's proof items 1–7.
- **Base, $|\beta|=1$.** Verbatim (A-04: base $d=0$).
- **Step.** Fix $\sigma=\{\beta^0,\beta^1\}$, and write $\ell_c=\ell|_{\beta^c}$. Then
  $\mathrm{par}(\ell)=\mathrm{par}(\ell_0)+\mathrm{par}(\ell_1)$, by (H1). By induction,
  $\mathrm{Pt}(\beta^0)=\{a_0,a_1\}$ and $\mathrm{Pt}(\beta^1)=\{b_0,b_1\}$, with
  $\mathrm{val}(a_r)=\mathrm{val}(b_r)=r$.
  1. *The four points are pairwise distinct.* $a_0\ne a_1$ and $b_0\ne b_1$ by (a1).
     $a_r\ne b_s$ because their supports $\beta^0$ and $\beta^1$ (a2) are disjoint and
     nonempty (H1). [A-04 uses that the half blocks along $i$ are disjoint; (H1)
     replaces this.]
  2. *$x_\sigma(\ell)$ depends only on $\mathrm{par}(\ell)$*:
     $x_\sigma(\ell)=M^\sigma_{\mathrm{par}(\ell)}$, with
     $M^\sigma_v=\{\{a_r,b_{r+v}\}:r\in\mathbb Z_2\}$. Verbatim.
  3. *$M^\sigma_0\ne M^\sigma_1$*, and each pair has one point in each half. Verbatim,
     from item 1.
  4\*. *Different splits.* Suppose $x_\sigma(\ell)=x_{\sigma'}(\ell')$ with
     $\sigma\ne\sigma'$.
     - By item 3 for $\sigma$, the two points of a pair have the halves of $\sigma$ as
       their supports (a2).
     - By item 3 for $\sigma'$, the same two points have the halves of $\sigma'$ as their
       supports.
     - So $\sigma=\sigma'$ as 2-sets of edge sets, a contradiction.

     [A-04 item 4 uses the injectivity of $T\mapsto E_j(T)$ and the fact that
     $i'\in D(S^0_i)$. Here a split *is* the 2-set of its halves, so the argument is
     shorter.]
  5. *(a1).* Verbatim. The points are nonempty because $\Sigma(\beta)\ne\emptyset$ (A3).
  6. *(a2).* Verbatim: $\mathrm{supp}(x_\sigma(\ell))=\beta^0\cup\beta^1=\beta$.
  7. *(a4).* Flips: verbatim. Automorphisms: (I) gives $\pi\Pi(C)=\Pi(\pi C)$ and
     $\pi\Sigma(C)=\Sigma(\pi C)$, hence $\pi\Sigma(\beta)=\Sigma(\pi\beta)$. Then A-04's
     induction applies. [A-04 uses the cube structure of lifted automorphisms; (I)
     replaces it.] $\square$

**No analogue of Lemma F is needed.** In A-04 a block $E_j(S)$ is reached from two faces,
$S$ and $S+e_j$, and Lemma F shows that both give the same points. Here the points are
defined from the edge set and $\Sigma(\beta)$, which is already the union of the splits
induced from every region whose partition contains $\beta$ (H3).

**Common refinements.** Let $\sigma=\{\beta^0,\beta^1\}$ and $\tau=\{\gamma^0,\gamma^1\}$
be distinct commuting splits of a block $\beta$ (block-level commuting, §2).
- **(R1)** A half of $\sigma$ lies inside a half of $\tau$ iff a half of $\tau$ lies
  inside a half of $\sigma$. Not both halves of $\sigma$ lie inside halves of $\tau$.
  - Suppose $\beta^0\subseteq\gamma^0$. Then $\beta^0\cap\gamma^1=\emptyset$, so
    $\gamma^1\subseteq\beta^1$.
  - If also $\beta^1$ lay inside a half of $\tau$: it cannot be $\gamma^0$, since then
    $\beta\subseteq\gamma^0$ and $\gamma^1=\emptyset$. If it is $\gamma^1$, then
    $\beta^0=\gamma^0$ and $\beta^1=\gamma^1$ by (H1), so $\sigma=\tau$.
- **(R2) Pieces.** Let $\mathcal P(\sigma,\tau)$ be the set of the nonempty
  $\beta^a\cap\gamma^b$. By (R1) there are two cases.
  - *Four pieces*: every half of each split is cut by the other split.
  - *Three pieces*: after renaming, $\beta^0=A\subseteq\gamma^0$ and
    $\gamma^1=D\subseteq\beta^1$. With $B=\beta^1\cap\gamma^0$:
    $\sigma=\{A,B\sqcup D\}$, $\tau=\{A\sqcup B,D\}$, pieces $A,B,D$. In this case
    commuting asks that $\{B,D\}\in\Sigma(\beta^1)$ and $\{A,B\}\in\Sigma(\gamma^0)$.
  - In both cases $\mathcal P(\sigma,\tau)=\mathcal P(\tau,\sigma)$ as sets of edge sets.
- **(R3)** Every piece is a block. It is a half of a restricted split
  $\{h\cap r:r\in\rho\}\in\Sigma(h)$, by commuting and (H2), or it is itself a half.
  - The pieces are pairwise disjoint and nonempty.
  - By (a2), their points are pairwise distinct, and each point determines its piece as
    its support.
  - A piece reached as "a half of $\sigma$, cut by $\tau$" and as "a half of $\tau$, cut
    by $\sigma$" is the same edge set, so it has the same points (H3).
  - [This replaces A-04's (Q) and (Q'). There the two orders reach the same quarter
    subcube $S^{cc'}$; here they reach the same edge set.]
- **(sp\*)** Let $h$ be a point of a half $\beta^a$ that $\tau$ cuts, and let
  $\rho_a=\{\beta^a\cap\gamma^0,\beta^a\cap\gamma^1\}\in\Sigma(\beta^a)$. By (a3) at
  $\beta^a$, exactly one element of $h$ lies in $\mathrm{Sp}(\beta^a,\rho_a)$. Call it
  $\mathrm{sp}(h,\rho_a)$. [A-04's (sp) needs $m'\in D(S^c_m)$; here commuting gives
  $\rho_a\in\Sigma(\beta^a)$.]

**Refinement sets and transversals.** Let $X\in\mathrm{Sp}(\beta,\sigma)$, and let $\tau$
commute with $\sigma$, $\tau\ne\sigma$. For a point $h$ of a half $\beta^a$ of $\sigma$:
$$\mathrm{ref}(h,\tau)=\begin{cases}\{\{h\}\}&\text{if }\beta^a\text{ lies inside a half of }\tau,\\ \mathrm{sp}(h,\rho_a)\ \text{(a set of two pairs)}&\text{if }\tau\text{ cuts }\beta^a.\end{cases}$$
$$\mathrm R(X,\tau)=\{U\cup W:\ \{h,h'\}\in X,\ U\in\mathrm{ref}(h,\tau),\ W\in\mathrm{ref}(h',\tau)\}.$$
$\mathrm R$ is symmetric in $h,h'$. $T_v(\sigma,\tau)$ is the set of sets with exactly one
point of each piece of $\mathcal P(\sigma,\tau)$, whose values add to $v$.

**Lemma G\* (gluing by common refinements).** Let $\beta$ be a block.
- (g1) Let $\sigma\ne\tau$ in $\Sigma(\beta)$ commute, and $X\in\mathrm{Sp}(\beta,\sigma)$.
  Then $\mathrm R(X,\tau)=T_{\mathrm{val}(X)}(\sigma,\tau)$. Each element is a $k$-set with
  $k=|\mathcal P(\sigma,\tau)|\in\{3,4\}$. $|T_0|=|T_1|=2^{k-1}$, and
  $T_0\cap T_1=\emptyset$.
- (g2) Let $\sigma\ne\tau$ commute, $X\in\mathrm{Sp}(\beta,\sigma)$ and
  $Y\in\mathrm{Sp}(\beta,\tau)$. Then $\mathrm R(X,\tau)=\mathrm R(Y,\sigma)$ iff
  $\mathrm{val}(X)=\mathrm{val}(Y)$.
- (g3) For $X\in\mathrm{Sp}(\beta)$, let $\mathrm{sd}(X)$ be the split with
  $X\in\mathrm{Sp}(\beta,\mathrm{sd}(X))$; it is unique by (a3).
  - Let $X\approx Y$ iff $X=Y$, or: $\mathrm{sd}(X)\ne\mathrm{sd}(Y)$, the two commute,
    and $\mathrm R(X,\mathrm{sd}(Y))=\mathrm R(Y,\mathrm{sd}(X))$.
  - Let $\approx^*$ be the transitive closure of $\approx$.
  - Then, under (A4), $X\approx^*Y$ iff $\mathrm{val}(X)=\mathrm{val}(Y)$.
  - So the classes of $\approx^*$ are exactly the two points of $\beta$.

*Proof.*
- **Two descriptions** (as A-04).
  - (i) Let $h$ be a point of a half $\beta^a$ of $\sigma$. If $\tau$ cuts $\beta^a$, then
    $\mathrm{sp}(h,\rho_a)=M^{\rho_a}_{\mathrm{val}(h)}$. That is the set of the two pairs
    $\{q_0,q_1\}$ with $q_b\in\mathrm{Pt}(\beta^a\cap\gamma^b)$ and values adding to
    $\mathrm{val}(h)$ (items 2, 3 of Lemma A\* at $\beta^a$).
  - If $\beta^a$ lies inside a half of $\tau$, then $\beta^a$ is a single piece, and
    $\{h\}$ is the one transversal of it with value $\mathrm{val}(h)$.
  - So in both cases $\mathrm{ref}(h,\tau)$ is the set of transversals, of value
    $\mathrm{val}(h)$, of the pieces inside $\beta^a$.
  - (ii) $X=M^\sigma_{\mathrm{val}(X)}$: the two pairs $\{h,h'\}$ with
    $h\in\mathrm{Pt}(\beta^0)$, $h'\in\mathrm{Pt}(\beta^1)$ and
    $\mathrm{val}(h)+\mathrm{val}(h')=\mathrm{val}(X)$.
- **(g1), $\subseteq$.**
  - Take $\{h,h'\}\in X$ with $h$ in $\beta^0$ (a3), $U\in\mathrm{ref}(h,\tau)$ and
    $W\in\mathrm{ref}(h',\tau)$.
  - By (i), $U$ is a transversal of the pieces inside $\beta^0$, of value
    $\mathrm{val}(h)$. $W$ is the same for $\beta^1$, of value $\mathrm{val}(h')$.
  - The pieces inside $\beta^0$ and those inside $\beta^1$ partition $\mathcal P$.
  - So $U\cup W$ has one point of each piece, of total value $\mathrm{val}(X)$ (ii).
  - By (R3) its $k$ points are distinct.
- **(g1), $\supseteq$.**
  - Let $t\in T_v$. Split it into $U$, its points in pieces inside $\beta^0$, and $W$, the
    rest. Let $r=\mathrm{val}(U)$.
  - Let $h$ be the point of $\beta^0$ of value $r$, and $h'$ the point of $\beta^1$ of
    value $v+r$. Then $\{h,h'\}\in X$ by (ii).
  - By (i), $U\in\mathrm{ref}(h,\tau)$ and $W\in\mathrm{ref}(h',\tau)$. In the contained
    case $U=\{q\}$ with $q$ the point of $\beta^0$ of value $r$, so $q=h$.
  - So $t\in\mathrm R(X,\tau)$.
- **(g1), count.** By (R3) a transversal determines its point in each piece. $k-1$ points
  are free, and the last is fixed by the value. So $|T_v|=2^{k-1}$, and $T_0\cap
  T_1=\emptyset$ because the value is a function of the set. [A-04's count is the case
  $k=4$, $|T|=8$.]
- **(g2).**
  - By (g1), $\mathrm R(X,\tau)=T_{\mathrm{val}(X)}(\sigma,\tau)$. With the roles
    exchanged, $\mathrm R(Y,\sigma)=T_{\mathrm{val}(Y)}(\tau,\sigma)$.
  - By (R2) and (R3) these are transversals of the same pieces, with the same points. So
    the families $T_v$ are the same.
  - They are nonempty and disjoint, so the sets are equal iff the values are.
  - [A-04's (G2) uses (Q); here (R2), (R3).]
- **(g3).**
  - *$\approx$ preserves the value.* If $X=Y$, clearly. Two distinct elements of one
    $\mathrm{Sp}(\beta,\sigma)$ are never related, and indeed have different values
    (a3). For distinct commuting splits, use (g2). So $\approx^*$, its transitive closure,
    also preserves the value.
  - *Conversely*, let $\mathrm{val}(X)=\mathrm{val}(Y)=v$, with
    $\mathrm{sd}(X)=\sigma$ and $\mathrm{sd}(Y)=\tau$.
    - If $\sigma=\tau$, then $X=Y$, since $\mathrm{Sp}(\beta,\sigma)$ has one element of
      each value (a3).
    - Otherwise (A4) gives a path $\sigma=\sigma_0,\sigma_1,\dots,\sigma_r=\tau$ of
      distinct consecutive commuting splits. Let $X_s$ be the element of
      $\mathrm{Sp}(\beta,\sigma_s)$ of value $v$. By (g2), $X_s\approx X_{s+1}$, so
      $X\approx^*Y$.
  - So the class of $X$ is the set of all split elements of value $\mathrm{val}(X)$, one
    per split. That is $\mathrm{pt}_\beta(\ell)$ with $\mathrm{par}(\ell)=\mathrm{val}(X)$.
  - [A-04's (G3) needs no closure, because every two directions of a cube block commute,
    so $\approx$ is already "same value". Here (A4) gives only a connected commuting
    graph, and the closure is needed. For the full cycle, nested splits do not commute
    (§2.1).] $\square$

**Proposition C\* (the choiceless construction).** Define $\mathrm P(\beta)$ from the
atoms alone, block by block in readiness order. A block is ready when $\mathrm P$ of all
halves of all its splits is defined.
- $|\beta|=1$: $\mathrm P(\{e\})=\{e^0,e^1\}$.
- Otherwise:
  - $\mathrm{SE}(\beta,\sigma)$ is the set of the two perfect matchings between
    $\mathrm P(\beta^0)$ and $\mathrm P(\beta^1)$, and
    $\mathrm{SE}(\beta)=\bigcup_\sigma\mathrm{SE}(\beta,\sigma)$;
  - $X\in\mathrm{SE}(\beta,\sigma)$ gets the label $\mathrm{sd}(X)=\sigma$;
  - $\mathrm{sp}(h,\rho)$ is the unique element of $h$ with label $\rho$;
  - $\mathrm{ref}$, $\mathrm R$, $\approx$ are as above, with the commuting test made on
    the stored halves and their stored splits;
  - $\approx^*$ is the transitive closure;
  - $\mathrm P(\beta)$ is the set of the classes of $\approx^*$.

Then $\mathrm{SE}(\beta,\sigma)=\mathrm{Sp}(\beta,\sigma)$ and $\mathrm P(\beta)=\mathrm{Pt}(\beta)$
for every block. No labelling, no order of the halves, no order of the splits and no
anchor split is used.

*Proof.* Induction on $|\beta|$, as A-04's Proposition C.
- $|\beta|=1$: clear.
- Otherwise, by induction $\mathrm P(\beta^c)=\mathrm{Pt}(\beta^c)$ for every half. So
  $\mathrm{SE}(\beta,\sigma)=\{M^\sigma_0,M^\sigma_1\}=\mathrm{Sp}(\beta,\sigma)$.
- The labels are well defined. An object lies in $\mathrm{Sp}(\beta,\sigma)$ for one pair
  $(\beta,\sigma)$ only: its support is $\beta$ (item 6), and the supports of the elements
  of its pairs are the halves of $\sigma$ (item 4\*).
- For a point $h$ of a half, its elements carry the labels given at the half. So
  $\mathrm{sp}(h,\rho)$ is that of (sp\*), and $\mathrm R$ and $\approx$ are those of
  Lemma G\*.
- By (g3), $\mathrm P(\beta)=\mathrm{Pt}(\beta)$.

The readiness order terminates, because halves are strictly smaller (H4). The induction
on $|\beta|$ is a device of the proof only; the construction does not count. $\square$

**Entries.** These are as in §2: tuples with one point per block of $\Pi(C)$, each named
by its block.
- Leaves: $\nu_{\{v\}}=\tau^t_v$.
- For a split $s=\{C^0,C^1\}$ of $C$, let $K$ be the set of cut blocks. By (A2) it is the
  same set for both halves.
- Then $\nu^{(s)}_C$ is the set of tuples $(q_\beta)_{\beta\in\Pi(C)}$ for which some
  $A\in\nu_{C^0}$ and $B\in\nu_{C^1}$ agree on every $L\in K$ and give:
  - $q_\beta=A_\beta$ for $\beta$ carried on side 0;
  - $q_\beta=B_\beta$ for $\beta$ carried on side 1;
  - $q_\beta=\mathrm{prod}(\beta,A_{\beta^0},B_{\beta^1})$ for split $\beta$. Here
    $\mathrm{prod}(\beta,a,b)$ is the point of $\beta$ whose split element along
    $\{\beta^0,\beta^1\}$ contains $\{a,b\}$; it is unique by (a3), item 2.
- $\nu_C=\mathrm{TheUnique}\{\nu^{(s)}_C:s\in\Sigma(C)\}$.

**Lemma B\*.** With $\mathrm{val}$ taken relative to the reference labelling
$e\mapsto e^0$, for the proof only: for every region $C$ and every $s\in\Sigma(C)$,
$$\nu^{(s)}_C=\nu_C=\Bigl\{(q_\beta)_{\beta\in\Pi(C)}:\ q_\beta\in\mathrm{Pt}(\beta),\ \textstyle\sum_\beta\mathrm{val}(q_\beta)=\sum_{v\in C}t(v)\Bigr\}.$$
So $|\nu_C|=2^{|\Pi(C)|-1}$ if $C\ne V$. Also $\nu_V=\{\emptyset\}$ iff $\sum_Vt=0$, and
$\nu_V=\emptyset$ otherwise.

*Proof.* Induction on $|C|$ (a device of the proof; the program uses readiness).
- **Leaves.** $\Pi(\{v\})$ is the set of single edges at $v$ (A1). The gadget
  neighbourhoods are exactly the sets $\{\ell(e):e\in E(v)\}$ with
  $\sum_e[\ell(e)=e^1]\equiv t(v)$ (`STATE.md` E1). Their points are atoms.
- **Bookkeeping.** By (A2), $\Pi(C^a)$ is the disjoint union of:
  - $K$;
  - the blocks of $\Pi(C)$ carried on side $a$;
  - the halves $\beta^a$ of the split blocks of $\Pi(C)$.

  The label classes of $\delta(C^a)$ do not mix the cut with $\delta(C)\cap\delta(C^a)$.
- **Soundness.**
  - By induction, $\sum_K\mathrm{val}(A_L)+\sum_{\text{car}_0}\mathrm{val}+\sum_{\text{split}}\mathrm{val}(A_{\beta^0})=\sum_{C^0}t$,
    and likewise for $B$ and $C^1$.
  - $A$ and $B$ agree on $K$, so the cut terms cancel in the sum.
  - $\mathrm{val}(\mathrm{prod}(\beta,a,b))=\mathrm{val}(a)+\mathrm{val}(b)$ (item 2).
  - Adding the two equations gives $\sum_\beta\mathrm{val}(q_\beta)=\sum_Ct$.
- **Surjectivity, $C\ne V$.** Let $(q_\beta)$ have the right value.
  - For a split block, choose any $a_\beta\in\mathrm{Pt}(\beta^0)$. Let $b_\beta$ be the
    unique point of $\beta^1$ with $\mathrm{prod}(\beta,a_\beta,b_\beta)=q_\beta$:
    $M^\sigma_v$ has exactly one pair through $a_\beta$.
  - For a block $\beta$ carried on side $a$, the tuple of side $a$ takes $q_\beta$ at $\beta$.
  - $K\ne\emptyset$, since the cut is nonempty (A0). Choose the cut points $p_L$ so that
    the $C^0$-tuple has value $\sum_{C^0}t$: fix all but one, then the last.
  - Then the two tuple values add to $\sum_\beta\mathrm{val}(q_\beta)=\sum_Ct$. So the
    $C^1$-tuple has value $\sum_{C^1}t$.
  - By induction both tuples lie in the entries of the halves.
- **$C=V$.** $\Pi(V)=\emptyset$, since $\delta(V)=\emptyset$ for every $G$.
  Connectedness is not used here. It matters elsewhere: the CFI query is the total
  parity. $\nu_{C^a}$ is the set of tuples over $K$ of value $\sum_{C^a}t$. A common
  tuple exists iff $\sum_{C^0}t=\sum_{C^1}t$, that is, iff $\sum_Vt=0$.
- **TheUnique.** The right-hand side does not depend on $s$, so TheUnique succeeds.
  $\square$

**Step against step: what replaces what.**

| A-04 §3.2 step | Hypercube property used there | Replaced here by |
| --- | --- | --- |
| Definition of points, recursion on $d$ | dimension of a subcube | recursion on $|\beta|$ (H4) |
| Lemma A, item 1 | the half blocks along $i$ are disjoint | (H1) |
| Lemma A, items 2, 3, 5, 6 | none beyond $D(S)\ne\emptyset$ | verbatim; (A3) for nonempty points |
| Lemma A, item 4 | $T\mapsto E_j(T)$ injective; $i'\in D(S^0_i)$ | a split is the 2-set of its halves (item 4\*) |
| Lemma A, item 7 | lifted cube automorphisms | (I) |
| Lemma F | the faces $S$, $S+e_j$ give the same halves | not needed (H3) |
| (Q) | $(S^c_m)^{c'}_{m'}=S^{cc'}$ | pieces are intersections of edge sets; (R2), (R3), (H3) |
| (Q') | four quarter subcubes, disjoint and nonempty | 3 or 4 disjoint nonempty pieces (R1), (R2); points distinct by (a2) |
| (sp) | $m'\in D(S^c_m)$ | commuting: the restricted split lies in $\Sigma(\beta^a)$; (a3) |
| (G1) | four quarters, $|T_v|=8$ | 3 or 4 pieces, $|T_v|=2^{k-1}$; a contained half contributes $\{h\}$ |
| (G2) | the same quarters in both orders (Q) | $\mathcal P(\sigma,\tau)=\mathcal P(\tau,\sigma)$ (R2), (H3) |
| (G3) | every two directions commute | (A4) and the transitive closure |
| Proposition C | labels by direction, unique by item 4 | labels by split, unique by item 4\* |
| Entries, Lemma B | one cut block; every outside block is split | several cut blocks; carried blocks; nonempty cut (A0); (A2) |

**Where the carry-over could stop, and does not, as far as I can tell.**
- A-04's (G1)–(G3) use every pair of directions. Here only commuting pairs are compared.
  The commuting test is a relation on stored data (halves and their splits), so the
  program can make it.
- Non-commuting pairs are never compared. BGS has no short-circuit (A-07 §4, the remark
  on TheUnique of $\emptyset$ in Cls). So under full evaluation, $\mathrm R(X,\tau)$ may
  still be evaluated for a non-commuting $\tau$, where $\mathrm{sp}$ can be TheUnique of
  $\emptyset$, which is $\emptyset$. That value is discarded by the false commuting
  conjunct, as in A-07.

What is not written is the program text that makes these comparisons (§2, "What is not
rechecked").

**Evidence besides the proof** (computed; not part of it):
- Every instance of §4 where the axioms hold gives two point classes per block, with one
  element per split, through the transitive-closure gluing.
- The second audit's random search ran 13109 products with 0 gluing failures, and
  exercised 151033 commuting pairs with 3-piece refinements
  (`checks/audit2_A-09_product_search.log`).
- The third audit's script `checks/audit3_A-09_gluing_clauses.py` checks (g1) clause by
  clause and (g2), for every ordered pair of distinct splits of every block, on thirteen
  examples that satisfy the hypotheses. (g1) and (g2) hold on all 15272 commuting pairs
  and fail on all 1590 non-commuting ones (`ledger/2026-12-07-A-09-auditor-3.md`, E2).
  It covers small instances only.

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
- "(D)": proved (only for $Q_n$, by the chair's third ruling), or not checked.

"Covered" refers to the theorems that A-08 §10 reads:
- PSS Thm 6.1 / Schalthöfer Thm 5.15: maximal degree $\ge|V|/k$;
- PSS Thm 5.1 / Schalthöfer Thm 5.1: a preorder with small classes, given in the input;
- DRR: an ordered base graph.

**The hypercube: the scheme runs, proved.**

| Family, system | Axioms | (S): regions; $\max\lvert\Pi\rvert$; $\log_2N$ | (I) | (D) | Covered? | Instances (computed) |
| --- | --- | --- | --- | --- | --- | --- |
| $Q_n$, $n\ge3$, subcubes | A-04 §3.2, A-07 | $3^n$; $n$; $\approx2n$ | yes (and in Lean, per the ruling) | **proved**: the hypercube theorem is proved (chair's third ruling, `ledger/2026-12-07-A-07-chair-3.md`); a promise result | no (A-08 §10.5) | $Q_3$, $Q_4$ |

**Pass the base-level conditions; definability not checked** (corrected heading, F3). For
these families, (G0), (A0)–(A4), (S) and (I) are supported as stated. Whether the scheme
runs on them depends on (D), which is open.

| Family, system | Axioms | (S): regions; $\max\lvert\Pi\rvert$; $\log_2N$ | (I) | (D) | Covered? | Instances (computed) |
| --- | --- | --- | --- | --- | --- | --- |
| Hamming $H(n,q)$, $q\ge3$ fixed: $K_q^{\square n}$, all subsets | product lemma | $(2^q-1)^n$; $n\lfloor q^2/4\rfloor$; $\approx n(q-1+\log_2q)$ | yes on $H(2,3)$, $H(3,3)$, $H(2,4)$; in general by primality of $K_q$ (the Aut structure recalled) | **not checked**; P4 needs an Opp that tolerates triangles | not found (vertex-transitive; degree $n(q-1)\ll|V|/k$; derived as in A-08 §10.5) | $H(2,3)$ all 512 charges; $H(3,3)$, $H(2,4)$ |
| Torus $C_m^{\square n}$, $m\ge3$, $m\ne4$, arcs | product lemma | $(m^2-m+1)^n$; $2n$; $\approx n(2+\log_2m)$ | yes on $C_5\square C_5$, $C_5\square C_6$. **No** at $m=4$ (D3); there $C_4^{\square n}=Q_{2n}$ falls under the row $Q_n$ instead | **not checked** | $n$ growing: not found. $n$ fixed: see the remark after the table | $C_5\square C_5$, $C_5\square C_6$; $C_4\square C_4$ (not invariant) |
| Grid $P_m^{\square n}$, $n\ge3$, intervals | product lemma | $(m(m+1)/2)^n$; $2n$ | yes on $P_3^{\square3}$ | **not checked** | not found; see the remark | $P_3^{\square3}$; $P_4^{\square2}$ (objects only; (G0) fails at the corners) |
| Products of complete graphs, paths and cycles ($m\ne4$) | product lemma | product | by primality (the Aut structure recalled) | **not checked** | not checked | $K_3\square C_4$, $C_4\square P_3$ |
| Folded cube $FQ_n$, $n\ge5$: $\mathrm{Cay}(\mathbb Z_2^{n-1},\{e_1,\dots,e_{n-1},\mathbf1\})$, cosets | Cayley paragraph; (A4) computed only | $\le2^{2n-1}$; $n$; $\approx2n$ | yes on $FQ_5$; the audit also found it on $FQ_6$. **No** on $FQ_4=K_{4,4}$ | **not checked** | not found | $FQ_5$; $FQ_4$ (not invariant) |
| Halved cube $\tfrac12Q_n$, cosets | Cayley paragraph; (A4) computed only | $\le2^{\binom n2+n-1}$; $\binom n2$; $\approx\binom n2+n$ | yes on $\tfrac12Q_5$ | **not checked** | not found | $\tfrac12Q_5$ |

**Computed only: Johnson $J(n,k)$ with the slice family** (moved and reworded, F6).
- The system: regions $R(F_1,D,F_0)=\{x:F_1\subseteq x\subseteq F_1\cup D,\ |x|=k\}$;
  splits along $m\in D$ by $x_m$; labels the swap pairs $\{a,b\}=x\triangle x'$.
- *Argued for every $n,k$* (derived).
  - (A0): a region with two vertices or more has some $m\in D$ with both halves nonempty.
    Its cut is nonempty: swap $m$ with another element of $D$.
  - (A1): distinct neighbours of $x$ differ in the swap pair.
  - (A2): a split along $m$ has cut labels $\{m,a\}$ with $a\in D$. The boundary labels
    of $R$ have one element in $F_1$ or one in $F_0$. So the two sets are disjoint.
  - (S) when $k=\Theta(n)$:
    - $|\Pi|\le|F_1|(|D|+|F_0|)+|D||F_0|\le n^2/3$, against $\log_2N\ge k(n-k)$;
    - at most $3^n$ regions.
- *Not argued for general $n$: (A4) and (I).* These are computed by the audit on $J(5,2)$
  and $J(6,3)$ only (`checks/audit_A-09_independent.log`), not rerun here.
- So the $k=\Theta(n)$ family has only $J(6,3)$ as a computed instance. $J(5,2)$ has
  $k=2$ and belongs with the fixed-$k$ row below: there the small instance passes, and
  the family fails (S) as $n$ grows.
- (D): not checked.

**Remark on fixed dimension** (corrected, D11). For tori and grids of fixed dimension,
$|\mathrm{Aut}(G)|$ is polynomial in $|V|$. One may hope that another route exists there,
for example individualizing a few vertices in parallel and then running an ordered
algorithm. **No argument is given here.** This is a remark, not a derived claim.

**Cayley graphs $\mathrm{Cay}(\mathbb Z_2^r,S)$ with the coset system** (rewritten, D2;
corrected, F4).
- The system: regions are the cosets of the subgroups spanned by subsets of $S$; splits
  are by index-2 subgroups of that kind; labels are the generators.
- **(A0)–(A3) hold for every such graph** (derived).
  - A spanning set of $H$ taken from $S$, minus one element, spans an index-2 subgroup of
    that kind.
  - The cut contains an edge labelled by the dropped generator.
  - The cut labels lie in $H\setminus H'$, and the boundary labels lie outside $H$.
- **(S) holds with constants that do not depend on the graph** (derived; completed, F4).
  Use $N\ge2^{r+|S|-1}$.
  - Regions: at most $2^{|S|+r}\le2N$.
  - Region splits: at most $2N\cdot2^{|S|}\le(2N)^2$.
  - Blocks: at most $2N|S|$.
  - Block splits: at most $(2N)^2|S|$.
  - $|\Pi(C)|\le|S|\le\log_2N+1$.
  - So $p(N)=8N^3$ and $c=2$ serve every class of such graphs (for $N\ge2$).
- **Criterion, per class** (F4). A class $\mathcal K$ of such Cayley graphs with their
  coset systems passes the base-level conditions iff every member satisfies (G0), (A4)
  and (I).
  - Theorem A-09 then applies to $\mathcal K$ iff, in addition, (D) holds with one program
    for the whole class.
  - (G0) is needed. $K_4=\mathrm{Cay}(\mathbb Z_2^2,\{1,2,3\})$ has
    $\mathrm{Aut}=S_4=\mathrm{AGL}(2,2)$, so its coset system is invariant. Its
    (A0)–(A4) hold: (A4) trivially, since each block (two edges) has one split. This
    is derived, after the audit's F4; it was not run. But it has degree 3 and triangles, so (G0) fails. Indeed A-07
    Lemma 2 fails on it: $\mathrm{adj}(12)=\mathrm{adj}(34)$.
- **Computed.**
  - (A4) holds on every instance run.
  - (I) holds on $FQ_5$, $\tfrac12Q_5$ and two of the three sets $S$ of size 6.
  - (I) fails on $K_8$, $K_{8,8}$, $FQ_4$ and the third set $S=\{4,5,7,8,9,12\}$.
  - (D) is checked for none.
- This agrees with §3: the coset systems of $K_{m,m}$ and $K_8$ fail (I).
- Abelian groups that are not elementary 2-groups: cyclic factors need arcs, not cosets
  (torus row). In general this is not decided.

**Fail the base-level conditions.**

| Family | Reason | Covered? |
| --- | --- | --- |
| $K_m$, $m\ge5$ | §3: no invariant system meets (S) | yes (PSS Thm 6.1; Schalthöfer Cor 5.24) |
| $K_{m,m}$ | §3 sketch | yes (PSS Thm 6.1) |

**Not decided.**

| Family | What is known here | Covered? |
| --- | --- | --- |
| Johnson $J(n,2)=T(n)$ (and $k\ge2$ fixed) | The slice family fails (S) as $n$ grows. Any subfamily closed under halves and containing $V$ contains the regions $\{x\subseteq D\}$ with $|D|=n,n-1,\dots,2$: a slice region $\{x\subseteq D\}$ splits only into $\{x\subseteq D\setminus\{d\}\}$ and $\{x\ni d\}$. At $|D|=\lceil n/2\rceil$ the boundary has $\lfloor n^2/4\rfloor$ label classes (swap pairs $\{a,z\}$, $a\in D$, $z\notin D$), against $\log_2N\approx2n+2\log_2n$ (degree $2(n-2)$). The small instance $J(5,2)$ passes (audit). Other invariant families are not examined | not found |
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

- Theorem A-09 is derived and **conditional on (D)**. It is a promise result.
- **The generalized lemmas of §2.2** have a written proof in this version: Lemma A\*,
  the refinement facts (R1)–(R3) and (sp\*), Lemma G\*, Proposition C\* and Lemma B\*.
  The board has them proved: the chair's ruling on A-09 (`BOARD.md`, chair's notes,
  7 Dec), on the third audit (`ledger/2026-12-07-A-09-auditor-3.md`, pass).
  - They follow A-04 §3.2 step by step, as ruled in `ledger/2026-12-07-A-07-chair-3.md`.
  - The third audit's script `checks/audit3_A-09_gluing_clauses.py` checks (g1) clause
    by clause and (g2) on thirteen examples. They hold on all 15272 commuting pairs and
    fail on all 1590 non-commuting ones (`ledger/2026-12-07-A-09-auditor-3.md`, E2). It
    covers small instances only.
- Not rechecked:
  - the program text with the commuting test, the transitive-closure gluing, carried
    blocks, several cut blocks and the readiness schedule. A-07's text has none of these,
    so the program is described, not written;
  - A-07 Lemma 8 (b) for the new branches;
  - the step count.
- (D) is checked for no family other than $Q_n$. The script builds every family from
  coordinates. (I) is computed on small instances only, as a necessary condition.
- "(D) implies (I)" is argued from the semantics, not read as a lemma in BGS.
- These are argued and not audited in this version:
  - the Cayley paragraph's per-class criterion, its (S) bounds, and the $K_4$ example
    (not run);
  - the Johnson (A0)–(A2) argument. (A4) for slices is not argued for general $n$.
- Audited once (second audit, pass with F1–F7) and unchanged in substance: the product
  lemma with (R); (R) for $K_q$, $P_m$, $C_m$; the $K_m$ argument; the $K_{m,m}$ sketch;
  the $J(n,2)$ statement. Of these, the product lemma is proved: the chair's ruling on
  A-09 (`BOARD.md`, chair's notes, 7 Dec). The others have no ruling.
- Recalled, not read in a source:
  - primitivity of $\mathrm{Sym}_m$ on 2-sets;
  - that the automorphisms of a product of prime factors are generated by factor
    automorphisms and permutations of isomorphic factors.
- The primality of $K_q$, $P_m$, $C_m$ ($m\ne4$) stands with a written proof, by the
  induced-4-cycle reason. No ruling names it.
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

## 9. Changes after the second audit

Audit: `ledger/2026-12-07-A-09-auditor-2.md` (pass, moderate F1 and F2, minor F3 to F7).
The chair's third ruling: `ledger/2026-12-07-A-07-chair-3.md`. A-04, A-07 and A-11 were not
edited. The script and its log were not changed or rerun in this run.

| Defect | Change |
| --- | --- |
| F1 ($Q_n$ status) | Head of the note, §4 $Q_n$ row and the "(D)" column description. The status is now worded as the third ruling words it: the hypercube theorem is proved (Theorem of A-04 §3.2, of A-07 §4, Theorem A of A-10), a promise result, (D) for $Q_n$ part of that ruling. The second hand-in's "proved for $Q_n$ only" was written while the ruling was suspended; that hand-in is a record and is not edited |
| F2 (generalized gluing lemma not written) | New §2.2. Stated and proved: Lemma A\* (one recursion on $|\beta|$), the refinement facts (R1)–(R3) and (sp\*), Lemma G\* (g1)–(g3) for 3- and 4-piece refinements and the transitive closure, Proposition C\*, Lemma B\* (several cut blocks, carried blocks). Each step follows A-04 §3.2 as revised, with a table of what replaces which hypercube property. Lemma F is not needed (H3). The carry-over does not stop at any step, as far as I can tell. The §2 proof table now points to §2.2, and "What the proof rests on" and "What is not rechecked" name the lemmas and the unwritten program text |
| F3 ("admits" wording) | §4: the hypercube table stands alone; the other families are under "Pass the base-level conditions; definability not checked". §2.1: "established … covers" replaced by "What the lemma gives", limited to the axioms. "Does not admit" replaced by "Fail the base-level conditions". The head of the note defines "passes the base-level conditions". The §8 rows that say "admits" or "established" are a record of the second version; this row supersedes their wording |
| F4 (Cayley criterion) | §4 Cayley paragraph: (G0) added; the criterion stated per class (one $p$, $c$, one program); the full (S) bounds given ($p(N)=8N^3$, $c=2$); the $K_4$ example recorded |
| F5 (promise clause) | Theorem A-09: a paragraph saying it is a promise result, as A-04 and the ruling say |
| F6 (Johnson row) | Moved from the "base-level" table to "Computed only". (A0)–(A2) argued for every $n,k$; (S) argued for $k=\Theta(n)$; (A4) and (I) computed on $J(5,2)$ and $J(6,3)$ only (audit). $J(5,2)$ now sits with the fixed-$k$ row |
| F7 (citations) | §1 U5 cites A-04 Lemma F; U7 cites the one-recursion definition with Lemma A; U8 cites the quarter facts, Lemma G and Proposition C. The §2 proof table cites the revised names. Conventions: A-04's Lemma A clauses are written A-04 Lemma A(1)–(4), so that they do not clash with the axioms (A0)–(A4) |
| Also | §2.1: primality of $K_q$, $P_m$, $C_m$ is now called proved (by the induced-4-cycle reason), as the second audit observed. §7 rewritten |

## 10. Wording after the third audit

Audit: `ledger/2026-12-07-A-09-auditor-3.md` (pass; minor G1 to G3). Ruling: the chair's
ruling on A-09 (`BOARD.md`, chair's notes, 7 Dec). No mathematics was changed. The status
lines now follow that ruling, in the scope the chair set on 8 Dec. A-04, A-07, A-11, the
scripts and the logs were not edited.

| Defect | Change |
| --- | --- |
| G1 (carried blocks in surjectivity) | §2.2 Lemma B\*, "Surjectivity, $C\ne V$": one sentence. The tuple of side $a$ takes $q_\beta$ at each block carried on side $a$ |
| G2 ($\Pi(V)=\emptyset$) | §2.2 Lemma B\*, "$C=V$": $\delta(V)=\emptyset$ for every $G$. Connectedness is not used there; it matters for the CFI query |
| G3 ("proved") | §2 proof table, rows Lemma A, quarter facts and Lemma B, and §7: the written proof is named, and the status is the board's (proved, by the ruling on A-09). §2.1, the factors: "have a written proof", since no ruling names them |
| Also | §2.2 Setting: a paragraph on what Lemma G\* uses, as the audit suggested |
| Status sync (chair's scope, 8 Dec) | Head, §2 "What the proof rests on", §2.2 "Status": the lemmas of §2.2 are proved by the ruling on A-09. §2.1: the product lemma is proved by that ruling. §2.2 "Evidence" and §7: the third audit's `checks/audit3_A-09_gluing_clauses.py` named where it checks (g1), (g2). §7: the product lemma's ruling added to the "audited once" line. §2.1 and §7: primality "with a written proof", since no ruling names it. §7, Cayley and Johnson: unchanged |
