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

Every statement of this file has a proof (proof stage, run 3); no `sorry` remains. The
proof marked "one line" dates from the statement stage.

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

Issue L-06. Statements reviewed (`ledger/2026-12-07-L-06-auditor-1.md`, pass). Proof stage,
run 3: every statement of this file has a proof and no `sorry` remains. Proofs audited:
`ledger/2026-12-07-L-06-auditor-2.md` (run 2) and `ledger/2026-12-07-L-06-auditor-3.md`
(run 3), both pass; the file was checked again, unchanged, in the audits of L-07 and L-08.
Auxiliary lemmas and definitions marked "added at the proof stage" are not part of the
review. Statuses are recorded in `ledger/`.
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

/-- An edge is the edge named by its direction and its low endpoint. Added at the proof
stage. -/
theorem mk_dir_low (e : Edge n) : mk e.dir e.low = e := by
  obtain ⟨⟨j, l⟩, hl⟩ := e
  simp only [mk, dir, low, Subtype.mk.injEq, Prod.mk.injEq, true_and]
  exact Function.update_eq_self_iff.2 hl.symm

/-- Added at the proof stage. -/
theorem zmod2_cases (a : ZMod 2) : a = 0 ∨ a = 1 := by
  revert a; decide

/-- Different directions have different unit vectors. Added at the proof stage. -/
theorem unit_injective : Function.Injective (unit (n := n)) := by
  intro j k h
  by_contra hjk
  have := congrFun h j
  simp only [unit, Pi.single_eq_same, Pi.single_eq_of_ne hjk] at this
  exact absurd this (by decide)

/-- Added at the proof stage. -/
theorem add_unit_add_unit (x : Vertex n) (j : Fin n) : x + unit j + unit j = x := by
  funext k
  simp only [Pi.add_apply]
  generalize x k = a
  generalize unit j k = b
  revert a b; decide

/-- The edge named by any endpoint, as a pair. Added at the proof stage. -/
theorem toSym2_mk (j : Fin n) (x : Vertex n) : toSym2 (mk j x) = s(x, x + unit j) := by
  rcases zmod2_cases (x j) with h | h
  · have hl : Function.update x j 0 = x := Function.update_eq_self_iff.2 h.symm
    show s(Function.update x j 0, Function.update x j 0 + unit j) = _
    rw [hl]
  · have hl : Function.update x j 0 = x + unit j := by
      funext k
      by_cases hk : k = j
      · subst hk
        simp only [Function.update_self, Pi.add_apply, unit, Pi.single_eq_same, h]
        decide
      · simp [unit, hk]
    show s(Function.update x j 0, Function.update x j 0 + unit j) = _
    rw [hl, add_unit_add_unit]
    exact Sym2.eq_swap

/-- The two endpoints of an edge are at Hamming distance one. Added at the proof stage. -/
theorem hammingDist_add_unit (x : Vertex n) (j : Fin n) : hammingDist x (x + unit j) = 1 := by
  unfold hammingDist
  rw [Finset.card_eq_one]
  refine ⟨j, ?_⟩
  ext k
  simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_singleton, Pi.add_apply]
  by_cases hk : k = j
  · subst hk
    simp only [unit, Pi.single_eq_same, iff_true]
    generalize x k = a
    revert a; decide
  · simp [unit, hk]

/-- The edges are exactly the edges of `cubeGraph n`, each once. -/
theorem range_toSym2 : Set.range (toSym2 (n := n)) = (cubeGraph n).edgeSet := by
  ext z
  induction z using Sym2.ind with
  | h x y =>
    simp only [Set.mem_range, SimpleGraph.mem_edgeSet]
    constructor
    · rintro ⟨e, he⟩
      have hadj : (cubeGraph n).Adj e.low e.high := hammingDist_add_unit e.low e.dir
      rw [← SimpleGraph.mem_edgeSet, ← he]
      exact hadj
    · intro h
      have h1 : hammingDist x y = 1 := h
      unfold hammingDist at h1
      obtain ⟨j, hj⟩ := Finset.card_eq_one.1 h1
      have hy : y = x + unit j := by
        funext k
        have hk := congrArg (fun s => k ∈ s) hj
        simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_singleton,
          eq_iff_iff] at hk
        by_cases hkj : k = j
        · subst hkj
          have hne : x k ≠ y k := hk.2 rfl
          simp only [Pi.add_apply, unit, Pi.single_eq_same]
          revert hne
          generalize x k = a
          generalize y k = b
          revert a b; decide
        · have heq : x k = y k := by
            by_contra hne; exact hkj (hk.1 hne)
          simp [unit, hkj, heq]
      exact ⟨mk j x, by rw [toSym2_mk, hy]⟩

theorem toSym2_injective : Function.Injective (toSym2 (n := n)) := by
  intro e e' h
  simp only [toSym2, high, Sym2.eq_iff] at h
  have e0 : e.low e.dir = 0 := e.2
  have e0' : e'.low e'.dir = 0 := e'.2
  rcases h with ⟨h1, h2⟩ | ⟨h1, h2⟩
  · rw [h1] at h2
    have hd := unit_injective (add_left_cancel h2)
    exact Subtype.ext (Prod.ext hd h1)
  · exfalso
    have hk : e.low e'.dir = 1 := by
      rw [h1]; simp [unit, e0']
    by_cases hd : e.dir = e'.dir
    · rw [← hd, e0] at hk; exact absurd hk (by decide)
    · have := congrFun h2 e'.dir
      simp only [Pi.add_apply, unit, Pi.single_eq_of_ne (Ne.symm hd), hk, e0', add_zero] at this
      exact absurd this (by decide)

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

/-- Two subcubes with the same free set and the same fixed values are equal. Added at the
proof stage. -/
theorem ext' {S S' : Subcube n} (hf : S.free = S'.free) (hb : S.base = S'.base) : S = S' := by
  obtain ⟨f, b, h⟩ := S
  obtain ⟨f', b', h'⟩ := S'
  simp only at hf hb
  subst hf hb
  rfl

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

/-! ### Auxiliary lemmas on cube automorphisms, added at the proof stage -/

/-- The image of the edge $\{x, x+e_j\}$ is $\{\pi x, \pi x + e_{\sigma j}\}$. -/
theorem edge_mk (π : CubeAut n) (j : Fin n) (x : Vertex n) :
    π.edge (Edge.mk j x) = Edge.mk (π.perm j) (π.vertex x) := by
  show Edge.mk (π.perm j) (π.vertex (Function.update x j 0)) = _
  apply Edge.mk_eq_mk_of_eq_off
  intro k hk
  have h : π.perm.symm k ≠ j := fun h => hk (by rw [← h, Equiv.apply_symm_apply])
  simp only [vertex, Function.update_of_ne h]

theorem edge_injective (π : CubeAut n) : Function.Injective π.edge := by
  intro e e' h
  rw [← Edge.mk_dir_low e, ← Edge.mk_dir_low e', edge_mk, edge_mk] at h
  have hd : π.perm e.dir = π.perm e'.dir := congrArg Edge.dir h
  have hd' : e.dir = e'.dir := π.perm.injective hd
  rw [hd, Edge.mk_eq_mk_iff] at h
  apply Subtype.ext
  apply Prod.ext hd'
  funext i
  by_cases hi : i = e.dir
  · have h1 : e.low i = 0 := hi ▸ e.2
    have h2 : e'.low i = 0 := by rw [hi, hd']; exact e'.2
    exact h1.trans h2.symm
  · have := h (π.perm i) (fun h' => hi (π.perm.injective (h'.trans hd.symm)))
    simpa [vertex, Edge.low] using this

theorem bijective_edge (π : CubeAut n) : Function.Bijective π.edge :=
  Finite.injective_iff_bijective.1 π.edge_injective

/-- Every labelling can be transported along a cube automorphism. -/
theorem exists_transport (π : CubeAut n) (ℓ : Edge n → ZMod 2) :
    ∃ ℓ' : Edge n → ZMod 2, ∀ e, ℓ' (π.edge e) = ℓ e :=
  ⟨fun e' => ℓ ((Equiv.ofBijective _ π.bijective_edge).symm e'), fun e => by
    simp only [Equiv.ofBijective_symm_apply_apply]⟩

theorem hammingDist_vertex (π : CubeAut n) (x y : Vertex n) :
    hammingDist (π.vertex x) (π.vertex y) = hammingDist x y := by
  unfold hammingDist
  conv_rhs => rw [← Finset.card_map π.perm.toEmbedding]
  congr 1
  ext k
  simp [vertex, Finset.mem_map_equiv]

theorem free_subcube (π : CubeAut n) (S : Subcube n) :
    (π.subcube S).free = S.free.map π.perm.toEmbedding := rfl

theorem mem_free_subcube (π : CubeAut n) (S : Subcube n) (k : Fin n) :
    k ∈ (π.subcube S).free ↔ π.perm.symm k ∈ S.free := by
  simp [free_subcube, Finset.mem_map_equiv]

theorem base_subcube_of_notMem (π : CubeAut n) (S : Subcube n) {k : Fin n}
    (hk : k ∉ (π.subcube S).free) : (π.subcube S).base k = π.vertex S.base k :=
  ite_eq_right_iff.2 fun h => absurd h hk

theorem dim_subcube (π : CubeAut n) (S : Subcube n) : (π.subcube S).dim = S.dim :=
  Finset.card_map _

theorem outer_subcube (π : CubeAut n) (S : Subcube n) :
    (π.subcube S).outer = S.outer.map π.perm.toEmbedding := by
  ext k
  simp [Subcube.outer, mem_free_subcube, Finset.mem_map_equiv]

/-- The image of a half is a half of the image; the half index changes by the shift:
$\pi(C^b_i) = (\pi C)^{b + a_{\sigma i}}_{\sigma i}$. -/
theorem subcube_half (π : CubeAut n) (S : Subcube n) (i : Fin n) (b : ZMod 2) :
    π.subcube (S.half i b) = (π.subcube S).half (π.perm i) (b + π.shift (π.perm i)) := by
  apply Subcube.ext'
  · simp [subcube, Subcube.half, Finset.map_erase]
  · funext k
    by_cases hk : k = π.perm i
    · subst hk
      simp [subcube, Subcube.half, vertex, Finset.mem_map_equiv]
    · have hk' : π.perm.symm k ≠ i := fun h => hk (by rw [← h]; simp)
      simp [subcube, Subcube.half, vertex, Finset.mem_map_equiv, hk, hk']

/-- A cube automorphism is an automorphism of $Q_n$. -/
theorem adj_vertex_iff (π : CubeAut n) (x y : Vertex n) :
    (cubeGraph n).Adj (π.vertex x) (π.vertex y) ↔ (cubeGraph n).Adj x y := by
  show hammingDist _ _ = 1 ↔ hammingDist _ _ = 1
  rw [hammingDist_vertex]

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
  ext x
  simp only [Subcube.mem_verts, Finset.mem_image]
  constructor
  · intro hx
    obtain ⟨y, rfl⟩ := π.bijective_vertex.2 x
    refine ⟨y, fun i hi => ?_, rfl⟩
    have hk : π.perm i ∉ (π.subcube S).free := by simp [mem_free_subcube, hi]
    have := hx (π.perm i) hk
    rw [base_subcube_of_notMem π S hk] at this
    simpa [vertex] using this
  · rintro ⟨y, hy, rfl⟩ k hk
    have hk' : π.perm.symm k ∉ S.free := fun h => hk ((mem_free_subcube π S k).2 h)
    rw [base_subcube_of_notMem π S hk]
    simp [vertex, hy _ hk']

/-- The action on edges maps blocks to blocks: $\pi E_j(S) = E_{\sigma j}(\pi S)$. -/
theorem block_subcube (π : CubeAut n) (S : Subcube n) (j : Fin n) :
    (π.subcube S).block (π.perm j) = (S.block j).image π.edge := by
  simp only [Subcube.block, verts_subcube, Finset.image_image]
  congr 1
  funext x
  simp [Function.comp, edge_mk]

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
