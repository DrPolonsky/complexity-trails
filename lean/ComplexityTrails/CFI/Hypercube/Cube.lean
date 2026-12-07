/-
Issue L-06. Released under the Apache License 2.0; see `lean/LICENSE`.
-/
module

public import Mathlib.Algebra.BigOperators.Group.Finset.Basic
public import Mathlib.Combinatorics.SimpleGraph.Basic
public import Mathlib.Data.Fintype.Pi
public import Mathlib.Data.Fintype.Prod
public import Mathlib.Data.ZMod.Basic
public import Mathlib.InformationTheory.Hamming

/-!
# The hypercube $Q_n$, its subcubes and their edge blocks

The combinatorial setting of the scheme of note A-04 (Team A), parts 1 and 2.

Vertices of $Q_n$ are the vectors $\mathbb Z_2^n$. The edge $\{x, x+e_j\}$ has direction
$j$. A subcube is given by its set $D$ of free directions and its fixed values outside
$D$. For $j \notin D$ the *block* $E_j(C)$ is the set of the $2^{\dim C}$ parallel edges
$\{x, x+e_j\}$, $x \in C$. A *charge* is a map $t : \mathbb Z_2^n \to \mathbb Z_2$.

## Main definitions

* `ComplexityTrails.CFI.Hypercube.Vertex n`: the type `Fin n → ZMod 2`.
* `ComplexityTrails.CFI.Hypercube.unit j`: the unit vector $e_j$.
* `ComplexityTrails.CFI.Hypercube.cubeGraph n`: $Q_n$ as a mathlib `SimpleGraph`, adjacency
  at Hamming distance one.
* `ComplexityTrails.CFI.Hypercube.Edge n`: an edge, stored as its direction and its endpoint
  with coordinate $0$ in that direction. `Edge.mk j x` is the edge $\{x, x+e_j\}$.
* `ComplexityTrails.CFI.Hypercube.Subcube n`: free set, fixed values (normalised to $0$ on
  the free set). `Subcube.verts`, `Subcube.dim`, `Subcube.outer` ($O(C)$),
  `Subcube.half C i b` ($C^b_i$), `Subcube.block C j` ($E_j(C)$), `Subcube.boundary`
  ($\delta(C)$), `Subcube.top` ($V$), `Subcube.vertex v` ($\{v\}$).
* `ComplexityTrails.CFI.Hypercube.chargeSum t C`: $\sum_{v\in C} t(v)$.
* `ComplexityTrails.CFI.Hypercube.bdry F`: the boundary $\partial F$ of an edge vector.
* `ComplexityTrails.CFI.Hypercube.CubeAut n`: a cube automorphism $x \mapsto a + x\circ\sigma^{-1}$,
  with its actions on vertices, directions, edges and subcubes.

## Main statements

All proofs are open (`sorry`) unless marked "one line".

* `Edge.mk_add_unit`: $\{x+e_j, x\} = \{x, x+e_j\}$.
* `Edge.range_toSym2`: the edges are exactly mathlib's edge set of `cubeGraph n`.
* `CubeAut.adj_vertex_iff`: a cube automorphism is a graph automorphism.
* `Subcube.block_half_zero_eq_half_one`: the two halves of a split share their block in the
  split direction, $E_i(C^0_i) = E_i(C^1_i)$.
* `Subcube.card_half`: a half has dimension $\dim C - 1$.

## Implementation notes

mathlib (tag `v4.36.0`) has no hypercube graph and no subcubes. It has Hamming distance
(`Mathlib.InformationTheory.Hamming`), simple graphs, `Finset`, `ZMod 2`. The vertex type
`Fin n → ZMod 2` makes translations additions and $e_j$ `Pi.single j 1`.

## References

Note `notes/a/A-04-hypercube-dp.md` of Team A, parts 1 and 2, read in full.

## Status

Issue L-06. Statements reviewed (`ledger/2026-12-07-L-06-auditor-1.md`, pass); proof stage
in progress (run 2), some proofs open (`sorry`). Auxiliary lemmas marked "added at the proof
stage" are not part of the review. The status is set by an audit and recorded in
`ledger/`, not here.
-/

@[expose] public section

namespace ComplexityTrails.CFI.Hypercube

open Finset

/-- The vertices of $Q_n$: vectors over $\mathbb Z_2$. -/
abbrev Vertex (n : ℕ) : Type := Fin n → ZMod 2

variable {n : ℕ}

/-- The unit vector $e_j$. -/
def unit (j : Fin n) : Vertex n := Pi.single j 1

/-- The hypercube $Q_n$: two vertices are adjacent iff they differ in one coordinate. -/
def cubeGraph (n : ℕ) : SimpleGraph (Vertex n) where
  Adj x y := hammingDist x y = 1
  symm := ⟨fun x y (h : hammingDist x y = 1) => by rwa [hammingDist_comm]⟩
  loopless := ⟨fun x (h : hammingDist x x = 1) => by simp [hammingDist_self] at h⟩

/-- An edge of $Q_n$: its direction `j` and its endpoint `low` with `low j = 0`. The other
endpoint is `low + unit j`. Storing the endpoint with coordinate $0$ is a normal form, not a
choice: it is determined by the edge. -/
abbrev Edge (n : ℕ) : Type := {p : Fin n × Vertex n // p.2 p.1 = 0}

namespace Edge

/-- Decidable equality of edges, as a named instance (it keeps instance terms small). -/
instance instDecidableEq : DecidableEq (Edge n) :=
  inferInstanceAs (DecidableEq {p : Fin n × Vertex n // p.2 p.1 = 0})

/-- The direction of an edge. -/
def dir (e : Edge n) : Fin n := e.1.1

/-- The endpoint with coordinate $0$ in the direction of the edge. -/
def low (e : Edge n) : Vertex n := e.1.2

/-- The endpoint with coordinate $1$ in the direction of the edge. -/
def high (e : Edge n) : Vertex n := e.low + unit e.dir

/-- The edge $\{x, x+e_j\}$, for any endpoint `x`. -/
def mk (j : Fin n) (x : Vertex n) : Edge n :=
  ⟨(j, Function.update x j 0), by simp⟩

/-- The edge as an unordered pair of vertices. -/
def toSym2 (e : Edge n) : Sym2 (Vertex n) := s(e.low, e.high)

/-- Two vertices that agree outside coordinate `j` name the same edge of direction `j`.
Added at the proof stage. -/
theorem mk_eq_mk_of_eq_off {j : Fin n} {x y : Vertex n} (h : ∀ k, k ≠ j → x k = y k) :
    mk j x = mk j y := by
  simp only [mk, Subtype.mk.injEq, Prod.mk.injEq, true_and]
  funext k
  by_cases hk : k = j
  · simp [hk]
  · simp [hk, h k hk]

/-- Two vertices name the same edge of direction `j` iff they agree outside `j`.
Added at the proof stage. -/
theorem mk_eq_mk_iff {j : Fin n} {x y : Vertex n} :
    mk j x = mk j y ↔ ∀ k, k ≠ j → x k = y k := by
  refine ⟨fun h k hk => ?_, mk_eq_mk_of_eq_off⟩
  have h2 := congrArg (fun e : Edge n => e.1.2 k) h
  simpa [mk, Function.update_of_ne hk] using h2

/-- Both endpoints name the same edge: $\{x+e_j, x\} = \{x, x+e_j\}$. -/
theorem mk_add_unit (j : Fin n) (x : Vertex n) : mk j (x + unit j) = mk j x :=
  mk_eq_mk_of_eq_off fun k hk => by simp [unit, hk]

/-- The edges are exactly the edges of `cubeGraph n`, each once. -/
theorem range_toSym2 : Set.range (toSym2 (n := n)) = (cubeGraph n).edgeSet := by
  sorry

theorem toSym2_injective : Function.Injective (toSym2 (n := n)) := by
  sorry

end Edge

/-- The star of `v`: the $n$ edges at `v`, one per direction. -/
def star (v : Vertex n) : Finset (Edge n) := univ.image fun j => Edge.mk j v

/-- A subcube of $Q_n$: a set `free` of free directions and the values `base` of the other
coordinates. `base` is $0$ on `free`, so that a subcube has one representation. -/
structure Subcube (n : ℕ) where
  /-- The free directions $D$. -/
  free : Finset (Fin n)
  /-- The fixed values; only the values outside `free` matter. -/
  base : Vertex n
  base_free : ∀ i ∈ free, base i = 0

namespace Subcube

/-- Subcubes as a subtype of pairs, for the finiteness instance. -/
def equivSubtype :
    Subcube n ≃ {p : Finset (Fin n) × Vertex n // ∀ i ∈ p.1, p.2 i = 0} where
  toFun S := ⟨(S.free, S.base), S.base_free⟩
  invFun p := ⟨p.1.1, p.1.2, p.2⟩
  left_inv _ := rfl
  right_inv _ := rfl

instance : Fintype (Subcube n) := Fintype.ofEquiv _ equivSubtype.symm

instance : DecidableEq (Subcube n) := equivSubtype.decidableEq

/-- The vertices of a subcube. -/
def verts (S : Subcube n) : Finset (Vertex n) :=
  univ.filter fun x => ∀ i, i ∉ S.free → x i = S.base i

/-- The dimension $d = |D|$. -/
def dim (S : Subcube n) : ℕ := S.free.card

/-- The outer directions $O(C) = [n] \setminus D$. -/
def outer (S : Subcube n) : Finset (Fin n) := S.freeᶜ

/-- The half $C^b_i$ of `S` along `i`: coordinate `i` fixed to `b`. Used for `i ∈ S.free`. -/
def half (S : Subcube n) (i : Fin n) (b : ZMod 2) : Subcube n where
  free := S.free.erase i
  base := Function.update S.base i b
  base_free k hk := by
    rw [Finset.mem_erase] at hk
    rw [Function.update_of_ne hk.1]
    exact S.base_free k hk.2

/-- The block $E_j(S) = \{\{x, x+e_j\} : x \in S\}$. Used for `j ∉ S.free`. -/
def block (S : Subcube n) (j : Fin n) : Finset (Edge n) := S.verts.image (Edge.mk j)

/-- The boundary $\delta(S)$: the union of the blocks in the outer directions. -/
def boundary (S : Subcube n) : Finset (Edge n) := S.outer.biUnion S.block

/-- The whole cube $V$. -/
def top (n : ℕ) : Subcube n := ⟨univ, 0, fun _ _ => rfl⟩

/-- The subcube $\{v\}$. -/
def vertex (v : Vertex n) : Subcube n := ⟨∅, v, by simp⟩

/-- A half has dimension one less. Proof: one line. -/
theorem card_half (S : Subcube n) {i : Fin n} (hi : i ∈ S.free) (b : ZMod 2) :
    (S.half i b).dim + 1 = S.dim :=
  Finset.card_erase_add_one hi

/-! ### Auxiliary lemmas, added at the proof stage -/

theorem mem_verts {S : Subcube n} {x : Vertex n} :
    x ∈ S.verts ↔ ∀ i, i ∉ S.free → x i = S.base i := by
  simp [verts]

theorem mem_block {S : Subcube n} {j : Fin n} {e : Edge n} :
    e ∈ S.block j ↔ ∃ x ∈ S.verts, Edge.mk j x = e := by
  simp [block]

theorem base_mem_verts (S : Subcube n) : S.base ∈ S.verts :=
  mem_verts.2 fun _ _ => rfl

/-- The vertices of a half. -/
theorem verts_half {S : Subcube n} {i : Fin n} (hi : i ∈ S.free) (b : ZMod 2) :
    (S.half i b).verts = S.verts.filter fun x => x i = b := by
  ext x
  simp only [mem_verts, Finset.mem_filter, half, Finset.mem_erase, not_and_or, ne_eq,
    not_not]
  constructor
  · intro h
    refine ⟨fun k hk => ?_, ?_⟩
    · have hki : k ≠ i := fun h' => hk (h' ▸ hi)
      rw [h k (Or.inr hk), Function.update_of_ne hki]
    · rw [h i (Or.inl rfl), Function.update_self]
  · rintro ⟨h, hb⟩ k hk
    by_cases hki : k = i
    · subst hki; rw [Function.update_self, hb]
    · rw [Function.update_of_ne hki]
      exact h k (hk.resolve_left hki)

theorem eq_zero_or_eq_one (a : ZMod 2) : a = 0 ∨ a = 1 := by
  revert a; decide

/-- A point of the cube lies in one of the two halves. -/
theorem verts_eq_union_half {S : Subcube n} {i : Fin n} (hi : i ∈ S.free) :
    S.verts = (S.half i 0).verts ∪ (S.half i 1).verts := by
  rw [verts_half hi, verts_half hi, ← Finset.filter_or]
  ext x
  simp [eq_zero_or_eq_one (x i)]

/-- The block of a subcube is the union of the blocks of its two halves. -/
theorem block_eq_union_half (S : Subcube n) {i : Fin n} (hi : i ∈ S.free) (j : Fin n) :
    S.block j = (S.half i 0).block j ∪ (S.half i 1).block j := by
  simp only [block]
  rw [verts_eq_union_half hi, Finset.image_union]

/-- The two blocks of the halves are disjoint. -/
theorem disjoint_block_half (S : Subcube n) {i j : Fin n} (hi : i ∈ S.free)
    (hj : j ∉ S.free) : Disjoint ((S.half i 0).block j) ((S.half i 1).block j) := by
  rw [Finset.disjoint_left]
  intro e he0 he1
  obtain ⟨x, hx, rfl⟩ := mem_block.1 he0
  obtain ⟨y, hy, hxy⟩ := mem_block.1 he1
  rw [verts_half hi, Finset.mem_filter] at hx hy
  have hij : i ≠ j := fun h => hj (h ▸ hi)
  have := Edge.mk_eq_mk_iff.1 hxy i hij
  rw [hx.2, hy.2] at this
  exact absurd this (by decide)

/-- A vertex of a 0-dimensional subcube is its base. -/
theorem verts_of_dim_zero {S : Subcube n} (h : S.dim = 0) : S.verts = {S.base} := by
  have hf : S.free = ∅ := Finset.card_eq_zero.1 h
  ext x
  simp only [mem_verts, hf, Finset.notMem_empty, not_false_eq_true, forall_const,
    Finset.mem_singleton]
  exact ⟨fun h => funext h, fun h k => h ▸ rfl⟩

/-- The blocks of different halves of the same subcube are different. -/
theorem block_half_ne {S : Subcube n} {i i' : Fin n} (hi : i ∈ S.free) (hi' : i' ∈ S.free)
    {j : Fin n} (hj : j ∉ S.free) {c c' : ZMod 2} (hne : (i, c) ≠ (i', c')) :
    (S.half i c).block j ≠ (S.half i' c').block j := by
  intro hb
  have hi'j : i' ≠ j := fun h => hj (h ▸ hi')
  -- a vertex of `S.half i c` whose coordinate `i'` is not `c'`
  obtain ⟨x, hx, hxi'⟩ : ∃ x ∈ (S.half i c).verts, x i' ≠ c' := by
    by_cases hii : i = i'
    · subst hii
      have hcc : c ≠ c' := fun h => hne (by rw [h])
      refine ⟨Function.update S.base i c, ?_, by simpa using hcc⟩
      rw [verts_half hi, Finset.mem_filter, mem_verts]
      refine ⟨fun k hk => ?_, by simp⟩
      rw [Function.update_of_ne (fun h : k = i => hk (h ▸ hi))]
    · refine ⟨Function.update (Function.update S.base i c) i' (c' + 1), ?_, by simp⟩
      rw [verts_half hi, Finset.mem_filter, mem_verts]
      refine ⟨fun k hk => ?_, ?_⟩
      · rw [Function.update_of_ne (fun h : k = i' => hk (h ▸ hi')),
          Function.update_of_ne (fun h : k = i => hk (h ▸ hi))]
      · rw [Function.update_of_ne hii, Function.update_self]
  have he : Edge.mk j x ∈ (S.half i' c').block j := hb ▸ mem_block.2 ⟨x, hx, rfl⟩
  obtain ⟨y, hy, hxy⟩ := mem_block.1 he
  rw [verts_half hi', Finset.mem_filter] at hy
  exact hxi' ((Edge.mk_eq_mk_iff.1 hxy i' hi'j).symm.trans hy.2)

/-- The two halves of a split share their block in the split direction:
$E_i(C^0_i) = E_i(C^1_i)$. -/
theorem block_half_zero_eq_half_one (S : Subcube n) (i : Fin n) :
    (S.half i 0).block i = (S.half i 1).block i := by
  have key : ∀ (b : ZMod 2) (x : Vertex n), x ∈ (S.half i b).verts →
      x + unit i ∈ (S.half i (b + 1)).verts := by
    intro b x hx
    rw [mem_verts] at hx ⊢
    intro k hk
    have hxk := hx k hk
    by_cases hki : k = i
    · subst hki
      simp only [half, Function.update_self] at hxk ⊢
      simp [unit, hxk]
    · simp only [half, Function.update_of_ne hki] at hxk ⊢
      simp [unit, hki, hxk]
  ext e
  simp only [mem_block]
  constructor
  · rintro ⟨x, hx, rfl⟩
    exact ⟨x + unit i, by simpa using key 0 x hx, Edge.mk_add_unit i x⟩
  · rintro ⟨x, hx, rfl⟩
    have h11 : (1 : ZMod 2) + 1 = 0 := by decide
    exact ⟨x + unit i, by simpa [h11] using key 1 x hx, Edge.mk_add_unit i x⟩

/-- The edges of a block have its direction. Added at the proof stage. -/
theorem dir_of_mem_block {S : Subcube n} {j : Fin n} {e : Edge n} (he : e ∈ S.block j) :
    e.dir = j := by
  obtain ⟨x, -, rfl⟩ := mem_block.1 he
  rfl

/-- The low endpoint of an edge of a block of a half, in a direction other than the split.
Added at the proof stage. -/
theorem low_of_mem_block_half {S : Subcube n} {i j : Fin n} (hi : i ∈ S.free) (hij : i ≠ j)
    {b : ZMod 2} {e : Edge n} (he : e ∈ (S.half i b).block j) : e.low i = b := by
  obtain ⟨x, hx, rfl⟩ := mem_block.1 he
  rw [verts_half hi, Finset.mem_filter] at hx
  simp [Edge.low, Edge.mk, Function.update_of_ne hij, hx.2]

/-- The outer directions of a half. Added at the proof stage. -/
theorem outer_half {S : Subcube n} {i : Fin n} (hi : i ∈ S.free) (b : ZMod 2) :
    (S.half i b).outer = insert i S.outer := by
  ext k
  simp only [outer, half, Finset.mem_compl, Finset.mem_erase, Finset.mem_insert]
  by_cases hk : k = i
  · subst hk; simp [hi]
  · simp [hk]

/-- The blocks of the boundary are pairwise disjoint. -/
theorem pairwiseDisjoint_block (S : Subcube n) :
    (S.outer : Set (Fin n)).PairwiseDisjoint S.block := by
  intro j _ k _ hjk
  rw [Function.onFun, Finset.disjoint_left]
  intro e hj hk
  exact hjk ((dir_of_mem_block hj).symm.trans (dir_of_mem_block hk))

/-- The sum over the boundary, block by block. Added at the proof stage. -/
theorem sum_boundary (S : Subcube n) (ℓ : Edge n → ZMod 2) :
    ∑ e ∈ S.boundary, ℓ e = ∑ j ∈ S.outer, ∑ e ∈ S.block j, ℓ e :=
  Finset.sum_biUnion S.pairwiseDisjoint_block

end Subcube

/-- A charge: one bit per vertex. -/
abbrev Charge (n : ℕ) : Type := Vertex n → ZMod 2

/-- The sum of a charge over a subcube, $\sum_{v\in C} t(v)$. -/
def chargeSum (t : Charge n) (S : Subcube n) : ZMod 2 := ∑ v ∈ S.verts, t v

/-- The boundary $\partial F$ of an edge vector: $(\partial F)(v) = \sum_{e \ni v} F(e)$. -/
def bdry (F : Edge n → ZMod 2) : Charge n := fun v => ∑ j, F (Edge.mk j v)

/-- A cube automorphism $x \mapsto a + x \circ \sigma^{-1}$: coordinate `σ k` of the image is
coordinate `k` of `x`, plus `shift`. -/
structure CubeAut (n : ℕ) where
  /-- The translation $a$. -/
  shift : Vertex n
  /-- The permutation $\sigma$ of the directions. -/
  perm : Equiv.Perm (Fin n)

namespace CubeAut

/-- The action on vertices. -/
def vertex (π : CubeAut n) (x : Vertex n) : Vertex n :=
  fun k => x (π.perm.symm k) + π.shift k

/-- The action on edges: $\{x, x+e_j\} \mapsto \{\pi x, \pi x + e_{\sigma j}\}$. -/
def edge (π : CubeAut n) (e : Edge n) : Edge n := Edge.mk (π.perm e.dir) (π.vertex e.low)

/-- The action on subcubes. -/
def subcube (π : CubeAut n) (S : Subcube n) : Subcube n where
  free := S.free.map π.perm.toEmbedding
  base k := if k ∈ S.free.map π.perm.toEmbedding then 0 else π.vertex S.base k
  base_free _ hk := by simp only [hk, ↓reduceIte]

/-- A cube automorphism is an automorphism of $Q_n$. -/
theorem adj_vertex_iff (π : CubeAut n) (x y : Vertex n) :
    (cubeGraph n).Adj (π.vertex x) (π.vertex y) ↔ (cubeGraph n).Adj x y := by
  sorry

/-- The action on vertices is a bijection. -/
theorem bijective_vertex (π : CubeAut n) : Function.Bijective π.vertex := by
  constructor
  · intro x y h
    funext k
    have := congrFun h (π.perm k)
    simpa [CubeAut.vertex] using this
  · intro y
    refine ⟨fun k => y (π.perm k) - π.shift (π.perm k), ?_⟩
    funext k
    simp [CubeAut.vertex]

/-- The action on subcubes maps vertex sets to vertex sets. -/
theorem verts_subcube (π : CubeAut n) (S : Subcube n) :
    (π.subcube S).verts = S.verts.image π.vertex := by
  sorry

/-- The action on edges maps blocks to blocks: $\pi E_j(S) = E_{\sigma j}(\pi S)$. -/
theorem block_subcube (π : CubeAut n) (S : Subcube n) (j : Fin n) :
    (π.subcube S).block (π.perm j) = (S.block j).image π.edge := by
  sorry

end CubeAut

end ComplexityTrails.CFI.Hypercube

/-! ## Axiom audit -/

#print axioms ComplexityTrails.CFI.Hypercube.Edge.mk_add_unit
#print axioms ComplexityTrails.CFI.Hypercube.Edge.range_toSym2
#print axioms ComplexityTrails.CFI.Hypercube.Edge.toSym2_injective
#print axioms ComplexityTrails.CFI.Hypercube.Subcube.card_half
#print axioms ComplexityTrails.CFI.Hypercube.Subcube.block_half_zero_eq_half_one
#print axioms ComplexityTrails.CFI.Hypercube.Subcube.pairwiseDisjoint_block
#print axioms ComplexityTrails.CFI.Hypercube.CubeAut.adj_vertex_iff
#print axioms ComplexityTrails.CFI.Hypercube.CubeAut.bijective_vertex
#print axioms ComplexityTrails.CFI.Hypercube.CubeAut.verts_subcube
#print axioms ComplexityTrails.CFI.Hypercube.CubeAut.block_subcube
