# L-06. Statement review sheet: the scheme of A-04 in Lean

Formalizer, 7 Dec 2026. Stage: statements reviewed (`ledger/2026-12-07-L-06-auditor-1.md`,
pass, minor defects M1 to M9, corrected here); proof stage in progress. Part 8 gives the proof
status of each statement.

**Source.** `notes/a/A-04-hypercube-dp.md` of Team A (read in full), with the audits
`ledger/2026-12-07-A-04-auditor-1.md` and `ledger/2026-12-07-A-04-auditor-2.md` of Team A
(read in full), and `checks/audit_A-04_impl_procedure.py` of Team A (outline and the points
section read). Line numbers below refer to the note as of 7 Dec 2026.

**Files.** All under `lean/ComplexityTrails/CFI/Hypercube/`, namespace
`ComplexityTrails.CFI.Hypercube`: `Cube.lean`, `Objects.lean`, `Points.lean`,
`Entries.lean`, `Sizes.lean`.

**Scope.** What the audits confirmed: Lemma A, Lemma B, the Theorem as statements about the
objects, the size counts, the invariance. Not formalized: the preprocessing (note part 5,
A-07), the CPT program and its bounds, Proposition 3.1 (part 3.1), part 4 (Pago's
definitions). The clause of Proposition 3.1 that audit 1 found false (D1) is not stated.

## 1. Representation of sets

Objects are hereditarily finite sets over the atoms. In Lean they live in **graded `Finset`
types**: `PointTy A 0 = A`, `PointTy A (d+1) = Finset (Finset (Finset (PointTy A d)))`. A
tuple of a subcube of dimension $d$ is a `Finset (PointTy A d)`, an entry a
`Finset (Finset (PointTy A d))`, a leaf entry a `Finset (Finset A)`.

- **Why.** `Finset` is extensional with decidable equality and the full mathlib API. Equality
  of objects is equality of sets, as in the note. The depth of every object is fixed by its
  dimension, so one type per dimension suffices.
- **No order, no choice, as a statement.** An atom map acts by `PointTy.map` (`Finset.image`
  at each level). The statements `map_flipAtom_ptAux`, `map_cubeAut_ptAux`,
  `map_flipAtom_entryAux`, `map_cubeAut_entryAux`, `entry_family_invariant` and
  `entry_family_invariant_of_input` say that the objects move with the atoms. No definition
  uses `Classical.choose`, an order on atoms, or an order on directions. TheUnique is the
  union of a singleton (`theUnique`), so it picks nothing.
- **Alternatives.**
  - mathlib's `Finsets α` in `Mathlib.SetTheory.Lists` (ZFA without infinity): a uniform
    type, but a quotient with almost no API (no image, union or map). Each step of the scheme
    would need new lemmas. It is the natural target of an injective equivariant map
    `PointTy A d → Finsets A`; a model of choiceless computation would attach there.
  - `ZFSet`/`PSet`: no atoms. Atoms would be coded, and an atom bijection would not act as a
    map of the type.
  - A nested inductive through `Finset` is rejected by Lean (nesting through a quotient).
    Through `List` it needs its own extensional quotient.
- **Cost of the choice.** Objects of different dimensions have different types. The note never
  mixes them. Transitive closures, rank and counts of activated objects are not stated (part 4).
  They could be stated in this representation over a tagged union of the levels; a uniform type
  is the cleaner route (corrected after review M9; an earlier version said they "cannot be
  stated").

## 2. Definitions

| Lean name | File | Note | Differences and reasons |
| --- | --- | --- | --- |
| `Vertex n` | Cube | part 1, l. 36 | `Fin n → ZMod 2` for $\{0,1\}^n$, so that $x + e_j$ is addition. |
| `unit j` | Cube | part 1 | $e_j$ as `Pi.single j 1`. |
| `cubeGraph n` | Cube | part 1 | Adjacency at Hamming distance 1 (mathlib `hammingDist`). mathlib has no hypercube graph. Not used by the scheme; it anchors the edge type (`Edge.range_toSym2`). |
| `Edge n`, `Edge.mk j x`, `Edge.dir`, `Edge.low`, `Edge.high`, `Edge.toSym2` | Cube | part 1, edges $\{x, x+e_j\}$ | An edge is stored as (direction, endpoint with coordinate 0 there). This is a normal form determined by the edge, not a choice. `Edge.mk j x` accepts either endpoint. |
| `star v` | Cube | $E(v)$, part 1 | As in the note. |
| `Subcube n`, `verts`, `dim`, `outer` | Cube | part 2, l. 70-74 | Free set $D$, fixed values `base`; `base` is 0 on $D$ (field `base_free`), so each subcube has one representation. `outer` is $O(C)$. |
| `Subcube.half S i b` | Cube | part 2, $C^b_i$ | Defined for every `i`; used only for `i ∈ S.free`. The note's split is the unordered pair of halves; Lean names both halves by $b \in \{0,1\}$, and every definition is symmetric in the two halves. |
| `Subcube.block S j` | Cube | part 2, $E_j(C)$ | Defined for every `j`; used for `j ∉ S.free`. |
| `Subcube.boundary`, `top`, `vertex` | Cube | part 2, $\delta(C)$, $V$, $\{v\}$ | As in the note. |
| `Charge n`, `chargeSum t C` | Cube | part 1, $t$, $\sum_{v\in C}t(v)$ | As in the note. |
| `bdry F` | Cube | part 1, $\partial F$ | `F` is an indicator `Edge n → ZMod 2`, not a set. |
| `CubeAut n`, `.vertex`, `.edge`, `.subcube` | Cube | part 1, $\mathrm{Aut}(Q_n) = \mathbb F_2^n \rtimes \mathrm{Sym}_n$ | A pair (shift, permutation), not a group. The group law is not defined; no statement needs it. |
| `Atom n` | Objects | part 1, $e^0, e^1$ | The pair `(e, b)`. |
| `Labelling n` | Objects | part 3.2, labelling $\ell$ of $E_j(S)$ | A labelling of **all** edges; the point of a block depends only on its block (a consequence of `pt_eq_pt_iff`). Reason: one type for all blocks, no subtypes. |
| `flipAtom F` | Objects | part 1, $\rho_F$ | A function, not an `Equiv`. |
| `CubeAut.atom π` | Objects | part 1, $\hat\pi$ | As in the note. |
| `nbhd v g`, `gadget t v`, `input t` | Objects | part 1, $\tau^t_v$; `STATE.md` E1 | A gadget vertex $X$ is given by the indicator `g` of $X$ on the directions; the condition $\lvert X\rvert \equiv t(v)$ is $\sum_j g(j) = t(v)$. The input is the set of all neighbourhoods (Pago's replacement of gadget vertices, note part 1). The graph $G^t$ itself is not built; see part 5. |
| `PointTy A d`, `PointTy.map` | Objects | part 3.2 | See part 1 of this sheet. |
| `theUnique` | Objects | part 3.2, TheUnique | Union of the set if it has one element, $\emptyset$ otherwise (BGS's convention). |
| `ptAux d S j ℓ`, `pt S j ℓ` | Points | part 3.2, l. 142-147, $\mathrm{pt}_{S,j}(\ell)$ | Recursion on a number `d` that stands for $\dim S$ (`pt` takes `d = S.dim`). This avoids casts between `PointTy A d` and `PointTy A (S.half i b).dim`. **"The bar is the other point of the same block"** is the set of all points of the half block with $a$ removed, `(ptsAux d (S.half i 0) j).erase a`; the split element is $\{\{a,b\}\} \cup \{\{a',b'\} : a' \ne a, b' \ne b\}$. By Lemma A this is $\{\{a,b\},\{\bar a,\bar b\}\}$. Reason: total and choice-free before Lemma A is known. |
| `ptsAux d S j`, `points S j` | Points | part 3.2, "the 2-set of points" | The image of `ptAux` over all labellings. The note's program builds this 2-set without labellings (perfect matchings and the quarter test, l. 162-170). That construction is **not** formalized; see part 5. |
| `splitElem d S j i ℓ` | Points | part 3.2, $x_i(\ell)$ | Same formula as inside `ptAux`; `ptAux_succ` (one line) links them. |
| `joinTuple d C i τ₀ τ₁` | Entries | part 3.2, l. 180-181, $\{a_j \cdot_i b_j\}_j$ | For each $j \in O(C)$: the points `q` of $E_j(C)$ such that some element of `q` contains $\{a,b\}$, with $a \in \tau_0$ a point of $E_j(C^0_i)$ and $b \in \tau_1$ a point of $E_j(C^1_i)$. The note says "whose **split-$i$** element contains". An element of `q` containing such a pair can only be its split-$i$ element, and `q` is unique, by Lemma A and atom supports; these are consequences, not part of the definition. |
| `join d C i ν₀ ν₁` | Entries | part 3.2, $\nu^{(i)}_C$ | "$\exists p$ with $\{p\}\cup\{a_j\} \in \nu_{C^0}$, $\{p\}\cup\{b_j\} \in \nu_{C^1}$" is: tuples $\tau_0 \in \nu_0$, $\tau_1 \in \nu_1$ with a common element $p$ that is a point of the shared block $E_i(C^0_i)$. |
| `entryAux t d C`, `entry t C`, `splitEntry t d C i` | Entries | part 3.2, $\nu_C$, $\nu^{(i)}_C$ | As in the note; recursion on `d` standing for $\dim C$. |
| `accepts t` | Entries | part 3.2, read-out | A decidable `Prop`: $\nu_V \ne \emptyset$. |
| `tuplesOfValue t d C` | Entries | Lemma B, right-hand side | The note writes $\{\{q_j\}: \sum_j \mathrm{val}(q_j) = \sum_C t\}$ with $\mathrm{val}$ from a reference labelling. Lean takes the image of the labellings $\ell$ with $\sum_{e\in\delta(C)}\ell(e) = \sum_C t$ under $\ell \mapsto \{\mathrm{pt}_{C,j}(\ell)\}_j$. The two agree by Lemma A and the disjointness of the blocks. Reason: no reference labelling and no `val` function to define. |

## 3. Statements

"one line" marks the four statements already proved, each by one term or tactic.

| Lean name | File | Note | Differences and reasons |
| --- | --- | --- | --- |
| `Edge.mk_add_unit` | Cube | part 1 | Both endpoints name the edge. |
| `Edge.range_toSym2`, `Edge.toSym2_injective` | Cube | part 1 | `Edge n` is in bijection with mathlib's edge set of $Q_n$. Not in the note; it anchors the edge type. |
| `Subcube.card_half` (one line) | Cube | part 2 | $\dim C^b_i = \dim C - 1$. |
| `Subcube.block_half_zero_eq_half_one` | Cube | part 2, l. 83, $E_j(C) = E_j(C+e_j)$ | Stated for the halves of a split; holds for every `i`. |
| `Subcube.pairwiseDisjoint_block` | Cube | part 2, l. 85, $\delta(C) = \bigsqcup_j E_j(C)$ | The disjointness used by Lemma B. |
| `CubeAut.adj_vertex_iff`, `bijective_vertex`, `verts_subcube`, `block_subcube` | Cube | part 1 and 2 | Cube automorphisms act on $Q_n$, subcubes and blocks. |
| `PointTy.map_injective`, `PointTy.map_comp` | Objects | (infrastructure) | Not in the note. |
| `theUnique_singleton` (one line) | Objects | TheUnique | |
| `image_flipAtom_input` | Objects | part 1, $\rho_F : \mathfrak G^t \to \mathfrak G^{t+\partial F}$ (E1) | On the neighbourhood form of the input. |
| `image_cubeAut_input` | Objects | part 1, $\hat\pi : \mathfrak G^t \to \mathfrak G^{\pi t}$ | $\pi t$ is given by a hypothesis $t'(\pi v) = t(v)$, since `CubeAut` has no inverse defined. |
| `ptAux_succ` (one line, `rfl`) | Points | l. 145-147 | |
| `pt_eq_pt_iff` | Points | **Lemma A**, first sentence | "differ on an even number of edges" is "the sums of $\ell$ and $\ell'$ over the block agree" (in $\mathbb Z_2$). Hypothesis $j \notin D(S)$. |
| `card_points` | Points | **Lemma A**, "exactly two point objects" | |
| `pt_update_ne`, `points_eq_pair` | Points | join facts: the two points are distinct; a flip of one edge exchanges them | Stated with `Function.update ℓ e (ℓ e + 1)` for $\ell + \delta_e$. |
| `map_flipAtom_ptAux` | Points | **Lemma A**, $\rho_F\,\mathrm{pt}(\ell) = \mathrm{pt}(\ell+F)$ | No hypotheses: it holds for every `d`, `S`, `j` (the recursion only uses flip-invariant sets of points). |
| `image_flipAtom_ptsAux` | Points | part 3.2, "Orbits": block points | The 2-set is fixed by every flip. |
| `map_cubeAut_ptAux` | Points | **Lemma A**, last clause | The transported labelling `ℓ'` is given by $\ell'(\pi e) = \ell(e)$. Hypotheses $\dim S = d$, $j \notin D(S)$. |
| `ptAux_half_zero_eq_half_one`, `points_half_zero_eq_half_one` | Points | join fact: the halves define the same two points for the shared block (l. 177-179) | The `ptAux` form is stronger: the same point for every labelling. |
| `ptAux_ne_of_ne` | Points | proof of Lemma A: points of disjoint blocks are distinct | **Stronger** than the note: stated for different blocks of the same dimension, which may overlap (review M4: $n=3$, $S=\{x_2=0,x_3=0\}$, $S'=\{x_1=0,x_3=0\}$, $j=3$). True: the atom support of a point is its whole block (`pointSupport_ptAux`). |
| `entryAux_succ` (one line, `rfl`) | Entries | l. 184 | |
| `entryAux_eq_tuplesOfValue` | Entries | **Lemma B**, $\nu_C = \{\ldots\}$ | See `tuplesOfValue` above. |
| `splitEntry_eq_tuplesOfValue` | Entries | **Lemma B**, $\nu^{(i)}_C = \{\ldots\}$ for every split | |
| `splitEntry_eq_splitEntry`, `entryAux_succ_eq_splitEntry` | Entries | join fact: the entry does not depend on the split; TheUnique succeeds (l. 209-210) | |
| `card_entry` | Entries | Lemma B, $\lvert\nu_C\rvert = 2^{k-1}$ for $k \ge 1$ | Written with $k = n - \dim C$. |
| `entry_top` | Entries | Lemma B, $\nu_V = \{\emptyset\}$ or $\emptyset$ | |
| `accepts_iff` | Entries | **Theorem** (l. 213) | **No hypothesis $n \ge 3$.** Audit 2 (D1) restricts the claim to $n \ge 3$ because of the preprocessing on the bare graph. The Lean objects are built from coordinates and labellings, not read off the bare graph, so the restriction does not arise for them. (An earlier version of this row cited the issue text for this; the issue does not say it, review M3.) Checked by evaluation for $n = 0, 1, 2$ (part 6). |
| `map_flipAtom_entryAux`, `map_cubeAut_entryAux` | Entries | part 3.2, "Equivariance holds because..." (l. 158-160); "Orbits" (l. 236-241) | Equivariance with the charge changed: $\rho_F\nu^t_C = \nu^{t+\partial F}_C$, $\hat\pi\nu^t_C = \nu^{\pi t}_{\pi C}$. |
| `entry_family_invariant` | Entries | "no order and no choice" | For $\varphi = \rho_F\hat\pi$ with $\partial F = t + \pi t$: $\varphi\,\nu_C = \nu_{\pi C}$. An earlier draft of this run assumed only "$\varphi$ maps the input to itself"; that is false for $n = 1$ (the input does not determine $t$ there), so the hypothesis is the charge equation. |
| `image_input_self` | Entries | part 1 | Such $\varphi$ preserve the input. |
| `exists_eq_flipAtom_comp_cubeAut` | Entries | part 1, $\mathrm{Aut}(\mathfrak G^t) = \{\rho_F\hat\pi : \partial F = t + \pi t\}$ | **Not confirmed by the A-04 audits**: sourced in the note through H-01 (Pago 2023, Section 3) and A-07 Lemma 1 (derived). Hypothesis $n \ge 3$. Stated for bijections of atoms that preserve the neighbourhood family, not for automorphisms of the graph $G^t$. |
| `entry_family_invariant_of_input` | Entries | "no order and no choice", for all automorphisms of the input | **Weaker** than the note (review M5): it concludes "some $C'$ of the same dimension", while the note's claim, and `entry_family_invariant` with `exists_eq_flipAtom_comp_cubeAut`, give $C' = \pi C$. Not changed, by the chair's ruling. $n \ge 3$ only through `exists_eq_flipAtom_comp_cubeAut`. |
| `card_vertex`, `card_edge`, `card_atom` | Sizes | part 1, $\lvert V\rvert$, $\lvert E\rvert$ | |
| `card_subcube` | Sizes | part 2, $\lvert\mathcal F\rvert = 3^n$ | |
| `card_blocks`, `card_blockPairs` | Sizes | Sizes, $n3^{n-1}$ blocks | The note's count is of distinct edge sets $E_j(S)$; the pairs $(S,j)$, $j \notin D(S)$, number $2n3^{n-1}$, since $E_j(S) = E_j(S+e_j)$. Both are stated. A first draft of this run counted pairs against $n3^{n-1}$; that was wrong ($n = 2$: 12 pairs, 6 blocks) and was corrected before hand-in. |
| `card_gadget` | Sizes | Sizes, leaves $2^n\cdot2^{n-1}$ | Per vertex, $n \ge 1$. |
| `card_splitElems`, `card_splitElem` | Sizes | Sizes, "at most $2d$ split elements and $4d$ pairs" | Per point: $d$ split elements of 2 pairs each. |
| `sum_card_entry` | Sizes | Sizes, $\frac12(5^n - 4^n - 1)$ non-leaf tuples | Written as $2\sum = 5^n - 4^n - 1$ over the subcubes with $1 \le \dim < n$. The "+1 if even" is `entry_top`. |

## 4. Not stated, and why

- **Transitive closures, rank, $O(5^n)$ activated objects, $20n^25^n$ (A-07).** They need a
  uniform type of hereditarily finite sets with a transitive closure. Attaches at the map
  `PointTy A d → Finsets A` (not defined).
- **Work of the join, number of stages.** They need a model of computation.
- **Flip orbits of the objects** (part 3.2, "Orbits"): the equivariance statements give them
  with a short argument; orbit sizes were not stated separately.
- **The labelling-free construction of the 2-sets** (perfect matchings, quarter test,
  l. 162-170) and its equality with `points S j`. It is what a program computes. It belongs
  with the program, not with Lemma A, and it was left out for time.
- **Proposition 3.1** (part 3.1). Not part of the scheme that works.

- **Also not stated** (review M8): part 1's "$\mathrm{Aut}(\mathfrak G^t)$ contains $\ker\partial$
  and maps onto $\mathrm{Aut}(Q_n)$" and the size $N = 2^n(n+2^{n-1})$; part 2's orbit size
  $\binom nd 2^{n-d}$; Lemma A's "the two points have disjoint element sets"; part 3.2's "each
  $q_j$ names its direction through its atom support" (the last is close to `pointSupport_ptAux`,
  added at the proof stage).
- **No statement that `CubeAut.subcube` is a bijection** (review M7). So the family form "the
  set $\{\nu_C\}$ is carried onto itself" is not stated; it follows from
  `entry_family_invariant` once that lemma exists. The same holds for the point 2-sets under
  $\rho_F\hat\pi$ (from `map_flipAtom_ptAux` and `map_cubeAut_ptAux`).

## 5. Where the omitted parts attach

- **The CFI graph $G^t$ over a general base graph** (`STATE.md` E1): `CFI/Graph.lean`,
  planned in `lean/README.md`. A lemma should identify its atoms and gadget neighbourhoods over
  $Q_n$ with `Atom n` and `input t`.
- **Preprocessing** (note part 5, A-07 Lemmas 1-7): reading `Vertex n`, `Edge n`, directions,
  `Subcube n` and blocks off the bare input. It would provide the maps that identify a set of
  atoms with `Atom n` up to an automorphism; `exists_eq_flipAtom_comp_cubeAut` is its
  interface.
- **The model of choiceless computation** (BGS): `Choiceless/`. A program would compute the
  objects of `Points.lean` and `Entries.lean` from `input t`; the equivariance statements are
  the invariance any such program must have.

## 6. Small cases (computed, not a proof)

`checks/L-06_small_cases.lean`, log `checks/L-06_small_cases.log`, evaluates the Lean
definitions by `decide` for $n \le 2$: `accepts_iff` ($n = 0, 1, 2$, all charges); Lemma B for
entries and for every split; `card_points`; `card_entry`; flip and cube-automorphism
equivariance of the entries; `ptAux_half_zero_eq_half_one`; `image_input_self`; and the counts.
For $n = 3$ the definitions are too slow to evaluate: `ptsAux` enumerates all $2^{12}$
labellings at every level. This checks that the definitions are not wrong in small cases; it
does not check the statements for $n \ge 3$.

## 7. Points for the reviewer

1. The representation (part 1).
2. "The other point" as `erase` (definition of `ptAux`).
3. `joinTuple`: "some element of `q`" in place of "the split-$i$ element of `q`".
4. `tuplesOfValue` in place of $\mathrm{val}$.
5. `accepts_iff` without $n \ge 3$.
6. `exists_eq_flipAtom_comp_cubeAut`: an unaudited claim of the note, stated with $n \ge 3$.
7. Hypotheses added for safety: `j ∉ S.free` in `pt_eq_pt_iff` and `card_points`;
   `j ∉ S.free` and `S.dim = d` in `map_cubeAut_ptAux` (only this one carries `hd`; corrected
   after review M2). They weaken the statements; the reviewer may ask to drop them where they
   are not needed.

## 8. Proof status (proof stage, run 2)

Build: `checks/L-06_build_proofs_1.log` (clean build, no error, no warning except `sorry`).
30 of the 50 reviewed statements are proved; 20 are open. None turned out false or blocked.
"Proved" means that `#print axioms` lists no `sorryAx`. No reviewed statement or definition was
changed (`git diff` shows only proofs, docstrings and added auxiliary lemmas).

| Lean name | File | Status |
| --- | --- | --- |
| `Edge.mk_add_unit` | Cube | proved; axioms `[propext, Classical.choice, Quot.sound]` or fewer |
| `Edge.range_toSym2` | Cube | open: not attempted (infrastructure; not used by the scheme) |
| `Edge.toSym2_injective` | Cube | open: not attempted (infrastructure) |
| `Subcube.card_half` | Cube | proved at the statement stage (one line) |
| `Subcube.block_half_zero_eq_half_one` | Cube | proved; axioms `[propext, Classical.choice, Quot.sound]` or fewer |
| `Subcube.pairwiseDisjoint_block` | Cube | proved; axioms `[propext, Classical.choice, Quot.sound]` or fewer |
| `CubeAut.adj_vertex_iff` | Cube | open: not attempted (cube automorphisms come after the core, by the chair's order) |
| `CubeAut.bijective_vertex` | Cube | proved; axioms `[propext, Classical.choice, Quot.sound]` or fewer |
| `CubeAut.verts_subcube` | Cube | open: not attempted (cube automorphisms) |
| `CubeAut.block_subcube` | Cube | open: not attempted (cube automorphisms) |
| `PointTy.map_injective` | Objects | proved; axioms `[propext, Classical.choice, Quot.sound]` or fewer |
| `PointTy.map_comp` | Objects | proved; axioms `[propext, Classical.choice, Quot.sound]` or fewer |
| `theUnique_singleton` | Objects | proved at the statement stage (one line) |
| `image_flipAtom_input` | Objects | proved; axioms `[propext, Classical.choice, Quot.sound]` or fewer |
| `image_cubeAut_input` | Objects | open: not attempted (cube automorphisms) |
| `ptAux_succ` | Points | proved at the statement stage (one line) |
| `pt_eq_pt_iff` | Points | proved; axioms `[propext, Classical.choice, Quot.sound]` or fewer |
| `card_points` | Points | proved; axioms `[propext, Classical.choice, Quot.sound]` or fewer |
| `pt_update_ne` | Points | proved; axioms `[propext, Classical.choice, Quot.sound]` or fewer |
| `points_eq_pair` | Points | proved; axioms `[propext, Classical.choice, Quot.sound]` or fewer |
| `map_flipAtom_ptAux` | Points | proved; axioms `[propext, Classical.choice, Quot.sound]` or fewer |
| `image_flipAtom_ptsAux` | Points | proved; axioms `[propext, Classical.choice, Quot.sound]` or fewer |
| `map_cubeAut_ptAux` | Points | open: not attempted (cube automorphisms); needs `verts_subcube`, `block_subcube` and the action of $\pi$ on halves |
| `ptAux_half_zero_eq_half_one` | Points | proved; axioms `[propext, Classical.choice, Quot.sound]` or fewer |
| `points_half_zero_eq_half_one` | Points | proved; axioms `[propext, Classical.choice, Quot.sound]` or fewer |
| `ptAux_ne_of_ne` | Points | proved; axioms `[propext, Classical.choice, Quot.sound]` or fewer |
| `entryAux_succ` | Entries | proved at the statement stage (one line) |
| `entryAux_eq_tuplesOfValue` | Entries | proved; axioms `[propext, Classical.choice, Quot.sound]` or fewer |
| `splitEntry_eq_tuplesOfValue` | Entries | proved; axioms `[propext, Classical.choice, Quot.sound]` or fewer |
| `splitEntry_eq_splitEntry` | Entries | proved; axioms `[propext, Classical.choice, Quot.sound]` or fewer |
| `entryAux_succ_eq_splitEntry` | Entries | proved; axioms `[propext, Classical.choice, Quot.sound]` or fewer |
| `card_entry` | Entries | open: not attempted; needs a count of `tuplesOfValue` (injectivity of $\ell \mapsto$ tuple modulo Lemma A) |
| `entry_top` | Entries | proved; axioms `[propext, Classical.choice, Quot.sound]` or fewer |
| `accepts_iff` | Entries | proved; axioms `[propext, Classical.choice, Quot.sound]` or fewer |
| `map_flipAtom_entryAux` | Entries | proved; axioms `[propext, Classical.choice, Quot.sound]` or fewer |
| `map_cubeAut_entryAux` | Entries | open: not attempted (cube automorphisms); follows Lemma B like `map_flipAtom_entryAux`, given `map_cubeAut_ptAux` |
| `entry_family_invariant` | Entries | open: follows from `map_flipAtom_entryAux`, `map_cubeAut_entryAux`, `PointTy.map_comp`; waits for `map_cubeAut_entryAux` |
| `image_input_self` | Entries | open: follows from `image_flipAtom_input` and `image_cubeAut_input`; waits for the latter |
| `exists_eq_flipAtom_comp_cubeAut` | Entries | open: not attempted; an unaudited claim of the note (part 1), the hardest statement of the file |
| `entry_family_invariant_of_input` | Entries | open: waits for `exists_eq_flipAtom_comp_cubeAut` and `entry_family_invariant` |
| `card_vertex` | Sizes | proved; axioms `[propext, Classical.choice, Quot.sound]` or fewer |
| `card_edge` | Sizes | open: not attempted (sizes come last) |
| `card_atom` | Sizes | open: not attempted (from `card_edge`) |
| `card_subcube` | Sizes | open: not attempted |
| `card_blocks` | Sizes | open: not attempted |
| `card_blockPairs` | Sizes | open: not attempted |
| `card_gadget` | Sizes | open: not attempted |
| `card_splitElems` | Sizes | proved; axioms `[propext, Classical.choice, Quot.sound]` or fewer |
| `card_splitElem` | Sizes | proved; axioms `[propext, Classical.choice, Quot.sound]` or fewer |
| `sum_card_entry` | Sizes | open: waits for `card_entry` and `card_subcube`-type counts |

Auxiliary lemmas added at the proof stage (not reviewed): in `Cube.lean`
`Edge.mk_eq_mk_of_eq_off`, `Edge.mk_eq_mk_iff`, `Subcube.mem_verts`, `mem_block`,
`base_mem_verts`, `verts_half`, `eq_zero_or_eq_one`, `verts_eq_union_half`,
`block_eq_union_half`, `disjoint_block_half`, `verts_of_dim_zero`, `block_half_ne`,
`dir_of_mem_block`, `low_of_mem_block_half`, `outer_half`, `sum_boundary`; in `Objects.lean`
`PointTy.map_succ`, `splitElems_ofSplitElems`, `ofSplitElems_splitElems`, `flipAtom_injective`,
`image_splitShape`; in `Points.lean` `image_ptsAux_eq`, `ptAux_congr`, `pointSupport` (a
definition: the edges of the atoms of a point), `pointSupport_succ`, `mem_ptsAux`,
`ptAux_mem_ptsAux`, `mem_splitElem`, `dim_half`, `not_mem_free_half`, `free_nonempty`,
`pointSupport_ptAux`, `eq_of_ptsAux_half_eq`, `zmod2_add_eq_add`, `zmod2_eq_of_ne_of_ne`,
`sum_block_half`, `sum_update_add_one`, `mk_base_mem_block`, `ptAux_eq_ptAux_iff` (Lemma A for
`ptAux` at every `d`), `ptsAux_eq_pair`, `zmod2_add_one_ne`; in `Entries.lean`
`ptAux_eq_of_eqOn`, `tuple_inter_ptsAux`, `exists_pair_mem_iff`, `ptsAux_half_zero_eq_half_one`,
`joinTuple_eq`, `exists_common_iff`, `zmod2_cancel`, `zmod2_add_one_of_ne`, `zmod2_transfer`,
`chargeSum_half`, `sum_boundary_half`, `join_tuplesOfValue` (the join of the right-hand sides
of Lemma B), `chargeSum_bdry` ($\sum_{v\in C}(\partial F)(v) = \sum_{e\in\delta(C)}F(e)$).
