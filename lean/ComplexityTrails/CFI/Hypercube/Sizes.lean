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

Issue L-06. Statements, under review. The status is set by an audit and recorded in
`ledger/`, not here.
-/

@[expose] public section

namespace ComplexityTrails.CFI.Hypercube

open Finset

variable {n : ℕ}

/-- $|V| = 2^n$. -/
theorem card_vertex : Fintype.card (Vertex n) = 2 ^ n := by
  sorry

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
  sorry

/-- A split element has two pairs. -/
theorem card_splitElem (d : ℕ) (S : Subcube n) (hd : S.dim = d + 1) {j i : Fin n}
    (hj : j ∉ S.free) (hi : i ∈ S.free) (ℓ : Labelling n) :
    (splitElem d S j i ℓ).card = 2 := by
  sorry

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
