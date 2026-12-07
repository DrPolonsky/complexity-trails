/-
Issue L-06. Released under the Apache License 2.0; see `lean/LICENSE`.
-/
module

public import ComplexityTrails.CFI.Hypercube.Entries

/-!
# Size bounds of the scheme (note A-04, part 3.2, "Sizes")

The counts of the note that can be stated about the objects themselves.

## Main statements

* `card_vertex`, `card_edge`, `card_atom`: $2^n$, $n2^{n-1}$, $n2^n$.
* `card_subcube`: $3^n$ subcubes.
* `card_blocks`: $n3^{n-1}$ blocks (distinct edge sets $E_j(S)$, $j \notin D(S)$);
  `card_blockPairs`: $2n3^{n-1}$ pairs $(S, j)$.
* `card_gadget`: $|\tau^t_v| = 2^{n-1}$ for $n \ge 1$.
* `card_splitElems`, `card_splitElem`: a point of a block of dimension $d \ge 1$ has $d$
  split elements, each with two pairs (with `card_points`: at most $2d$ split elements and
  $4d$ pairs per block).
* `sum_card_entry`: the non-leaf, non-top tuples number $\frac12(5^n - 4^n - 1)$.

## Not stated here

* Transitive closures, rank and the number of activated objects ($O(5^n)$, rank $O(n)$):
  they need a uniform type of hereditarily finite sets and its transitive closure.
* Work of the join ($O(n^3 9^n)$) and the number of stages: they need a model of
  computation (BGS programs). See the review sheet `notes/l/L-06-statements.md`.

## References

Note `notes/a/A-04-hypercube-dp.md` of Team A, part 3.2 ("Sizes"); audit
`ledger/2026-12-07-A-04-auditor-1.md` of Team A, section 5. Read in full.

## Status

Issue L-06. Statements reviewed (`ledger/2026-12-07-L-06-auditor-1.md`, pass); proof stage
in progress (run 2), some proofs open (`sorry`). Auxiliary lemmas marked "added at the proof
stage" are not part of the review. The status is set by an audit and recorded in
`ledger/`, not here.
-/

@[expose] public section

namespace ComplexityTrails.CFI.Hypercube

open Finset

variable {n : ℕ}

/-- $|V| = 2^n$. -/
theorem card_vertex : Fintype.card (Vertex n) = 2 ^ n := by
  simp [Vertex, ZMod.card]

/-- $|E| = n 2^{n-1}$. -/
theorem card_edge : Fintype.card (Edge n) = n * 2 ^ (n - 1) := by
  sorry

/-- Two atoms per edge. -/
theorem card_atom : Fintype.card (Atom n) = n * 2 ^ n := by
  sorry

/-- $3^n$ subcubes. -/
theorem card_subcube : Fintype.card (Subcube n) = 3 ^ n := by
  sorry

/-- $n 3^{n-1}$ blocks: the distinct edge sets $E_j(S)$, $j \notin D(S)$. The pairs
$(S, j)$ number twice as many, since $E_j(S) = E_j(S + e_j)$. -/
theorem card_blocks :
    ((univ.filter fun p : Subcube n × Fin n => p.2 ∉ p.1.free).image
      fun p => p.1.block p.2).card = n * 3 ^ (n - 1) := by
  sorry

/-- $2n 3^{n-1}$ pairs $(S, j)$ with $j \notin D(S)$. -/
theorem card_blockPairs :
    (univ.filter fun p : Subcube n × Fin n => p.2 ∉ p.1.free).card = 2 * n * 3 ^ (n - 1) := by
  sorry

/-- A leaf entry has $2^{n-1}$ gadget neighbourhoods. -/
theorem card_gadget (hn : 1 ≤ n) (t : Charge n) (v : Vertex n) :
    (gadget t v).card = 2 ^ (n - 1) := by
  sorry

/-- A point of a block of dimension $d + 1$ has $d + 1$ split elements. -/
theorem card_splitElems (d : ℕ) (S : Subcube n) (hd : S.dim = d + 1) {j : Fin n}
    (hj : j ∉ S.free) (ℓ : Labelling n) :
    (PointTy.splitElems (ptAux (d + 1) S j ℓ)).card = d + 1 := by
  rw [ptAux_succ, PointTy.splitElems_ofSplitElems, Finset.card_image_of_injOn]
  · exact hd
  intro i hi i' hi' h
  simp only at h
  have hab : ({ptAux d (S.half i 0) j ℓ, ptAux d (S.half i 1) j ℓ} :
      Finset (PointTy (Atom n) d)) ∈ splitElem d S j i' ℓ := by
    rw [← h]; simp [splitElem]
  obtain ⟨p, hp, q, hq, hpq, -⟩ := mem_splitElem.1 hab
  have ha : ptAux d (S.half i 0) j ℓ ∈ ({p, q} : Finset _) := hpq ▸ by simp
  rw [Finset.mem_insert, Finset.mem_singleton] at ha
  rcases ha with ha | ha
  · exact (Prod.mk.inj (eq_of_ptsAux_half_eq hd hj hi hi' (ptAux_mem_ptsAux _ _ _ _) hp ha)).1
  · exact absurd (Prod.mk.inj (eq_of_ptsAux_half_eq hd hj hi hi' (ptAux_mem_ptsAux _ _ _ _)
      hq ha)).2 (by decide)

/-- A split element has two pairs. -/
theorem card_splitElem (d : ℕ) (S : Subcube n) (hd : S.dim = d + 1) {j i : Fin n}
    (hj : j ∉ S.free) (hi : i ∈ S.free) (ℓ : Labelling n) :
    (splitElem d S j i ℓ).card = 2 := by
  have h0 := mk_base_mem_block (S.half i 0) j
  have h1 := mk_base_mem_block (S.half i 1) j
  set e0 := Edge.mk j (S.half i 0).base
  set e1 := Edge.mk j (S.half i 1).base
  have s0 : ∑ e ∈ (S.half i 0).block j, ℓ e ≠
      ∑ e ∈ (S.half i 0).block j, Function.update ℓ e0 (ℓ e0 + 1) e := by
    rw [sum_update_add_one h0]; exact fun h => zmod2_add_one_ne _ h.symm
  have s1 : ∑ e ∈ (S.half i 1).block j, ℓ e ≠
      ∑ e ∈ (S.half i 1).block j, Function.update ℓ e1 (ℓ e1 + 1) e := by
    rw [sum_update_add_one h1]; exact fun h => zmod2_add_one_ne _ h.symm
  have ne0 := fun h => s0 ((ptAux_eq_ptAux_iff d (dim_half hd hi 0)
    (not_mem_free_half hj i 0) _ _).1 h)
  have ne1 := fun h => s1 ((ptAux_eq_ptAux_iff d (dim_half hd hi 1)
    (not_mem_free_half hj i 1) _ _).1 h)
  simp only [splitElem]
  rw [ptsAux_eq_pair d (dim_half hd hi 0) (not_mem_free_half hj i 0) s0,
    ptsAux_eq_pair d (dim_half hd hi 1) (not_mem_free_half hj i 1) s1,
    Finset.erase_insert_eq_erase, Finset.erase_insert_eq_erase,
    Finset.erase_eq_of_notMem (by simpa using ne0), Finset.erase_eq_of_notMem (by simpa using ne1)]
  simp only [Finset.singleton_product_singleton, Finset.image_singleton]
  rw [Finset.card_pair]
  intro h
  have hm : ptAux d (S.half i 0) j ℓ ∈
      ({ptAux d (S.half i 0) j (Function.update ℓ e0 (ℓ e0 + 1)),
        ptAux d (S.half i 1) j (Function.update ℓ e1 (ℓ e1 + 1))} : Finset _) := h ▸ by simp
  rw [Finset.mem_insert, Finset.mem_singleton] at hm
  rcases hm with hm | hm
  · exact ne0 hm
  · have := eq_of_ptsAux_half_eq hd hj hi hi (ptAux_mem_ptsAux _ _ _ _)
      (ptAux_mem_ptsAux _ _ _ _) hm
    exact absurd (Prod.mk.inj this).2 (by decide)

/-- The tuples of the entries of dimension between $1$ and $n - 1$ number
$\frac12(5^n - 4^n - 1)$. With the $2^n \cdot 2^{n-1}$ leaf tuples and the one top tuple of an
even charge these are all tuples. -/
theorem sum_card_entry (t : Charge n) :
    2 * ∑ C ∈ univ.filter (fun C : Subcube n => 1 ≤ C.dim ∧ C.dim < n), (entry t C).card =
      5 ^ n - 4 ^ n - 1 := by
  sorry

end ComplexityTrails.CFI.Hypercube

/-! ## Axiom audit -/

#print axioms ComplexityTrails.CFI.Hypercube.card_vertex
#print axioms ComplexityTrails.CFI.Hypercube.card_edge
#print axioms ComplexityTrails.CFI.Hypercube.card_atom
#print axioms ComplexityTrails.CFI.Hypercube.card_subcube
#print axioms ComplexityTrails.CFI.Hypercube.card_blocks
#print axioms ComplexityTrails.CFI.Hypercube.card_blockPairs
#print axioms ComplexityTrails.CFI.Hypercube.card_gadget
#print axioms ComplexityTrails.CFI.Hypercube.card_splitElems
#print axioms ComplexityTrails.CFI.Hypercube.card_splitElem
#print axioms ComplexityTrails.CFI.Hypercube.sum_card_entry
