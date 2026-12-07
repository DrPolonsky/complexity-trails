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

Issue L-06. Statements, under review. The status is set by an audit and recorded in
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

/-- Both endpoints name the same edge: $\{x+e_j, x\} = \{x, x+e_j\}$. -/
theorem mk_add_unit (j : Fin n) (x : Vertex n) : mk j (x + unit j) = mk j x := by
  sorry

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

/-- The two halves of a split share their block in the split direction:
$E_i(C^0_i) = E_i(C^1_i)$. -/
theorem block_half_zero_eq_half_one (S : Subcube n) (i : Fin n) :
    (S.half i 0).block i = (S.half i 1).block i := by
  sorry

/-- The blocks of the boundary are pairwise disjoint. -/
theorem pairwiseDisjoint_block (S : Subcube n) :
    (S.outer : Set (Fin n)).PairwiseDisjoint S.block := by
  sorry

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
  sorry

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
