/-
Issue L-06. Released under the Apache License 2.0; see `lean/LICENSE`.
-/
module

public import ComplexityTrails.CFI.Hypercube.Objects

/-!
# The point objects of an edge block (note A-04, part 3.2, Lemma A)

For a subcube $S$, a direction $j \notin D(S)$ and a labelling $\ell$, the point
$\mathrm{pt}_{S,j}(\ell)$ is defined by recursion on $d = \dim S$:
* $d = 0$, $E_j(S) = \{e\}$: the atom $\ell(e)$, that is $e^{\ell(e)}$;
* $d \ge 1$: $\{x_i(\ell) : i \in D(S)\}$ with $x_i(\ell) = \{\{a,b\},\{\bar a,\bar b\}\}$,
  where $a = \mathrm{pt}(\ell|_{E_j(S^0_i)})$, $b = \mathrm{pt}(\ell|_{E_j(S^1_i)})$, and the
  bar is the other point of the same block.

## Main definitions

* `ComplexityTrails.CFI.Hypercube.ptAux d S j ℓ`: the point, computed with `d` standing for
  $\dim S$ (recursion on `d`; the halves of `S` have dimension `d - 1`).
* `ComplexityTrails.CFI.Hypercube.ptsAux d S j`: the set of all points of the block, over all
  labellings.
* `ComplexityTrails.CFI.Hypercube.splitElem d S j i ℓ`: the split element $x_i(\ell)$.
* `ComplexityTrails.CFI.Hypercube.pt S j ℓ`, `points S j`: the same with `d = S.dim`.

"The other point of the same block" is the set of points of the half block with $a$ removed:
`(ptsAux d (S.half i 0) j).erase a`. Lemma A says it has one element, $\bar a$.

## Main statements

* `ptAux_succ`: the recursion step through `splitElem`. Proof: one line.
* `pt_eq_pt_iff` (Lemma A): $\mathrm{pt}(\ell) = \mathrm{pt}(\ell')$ iff $\ell, \ell'$ have the
  same sum on the block.
* `card_points` (Lemma A): every block has exactly two points.
* `pt_update_ne`, `points_eq_pair` (the join): flipping one edge of the block gives the other
  point, so the two points are $\mathrm{pt}(\ell)$ and $\mathrm{pt}(\ell + \delta_e)$.
* `map_flipAtom_ptAux` (Lemma A): $\rho_F\,\mathrm{pt}(\ell) = \mathrm{pt}(\ell + F)$.
* `map_cubeAut_ptAux` (Lemma A): $\hat\pi$ maps the points of $(S,j)$ to those of
  $(\pi S, \pi j)$.
* `image_flipAtom_points`: the 2-set of points of a block is fixed by every flip.
* `ptAux_half_zero_eq_half_one`, `points_half_zero_eq_half_one` (the join): the two halves of a
  split define the same points for the block they share.

## References

Note `notes/a/A-04-hypercube-dp.md` of Team A, part 3.2, read in full; audits
`ledger/2026-12-07-A-04-auditor-1.md` (section 3, Lemma A) and
`ledger/2026-12-07-A-04-auditor-2.md` of Team A, read in full.

## Status

Issue L-06. Statements, under review. The status is set by an audit and recorded in
`ledger/`, not here.
-/

@[expose] public section

namespace ComplexityTrails.CFI.Hypercube

open Finset

variable {n : ℕ}

/-- The point of the block $E_j(S)$ named by the labelling `ℓ`, with `d` standing for
$\dim S$. At `d + 1` it is the set of the split elements $x_i(\ell)$, $i \in D(S)$. -/
def ptAux : (d : ℕ) → Subcube n → Fin n → Labelling n → PointTy (Atom n) d
  | 0, S, j, ℓ => ((Edge.mk j S.base, ℓ (Edge.mk j S.base)) : Atom n)
  | d + 1, S, j, ℓ => PointTy.ofSplitElems <| S.free.image fun i =>
      let a : PointTy (Atom n) d := ptAux d (S.half i 0) j ℓ
      let b : PointTy (Atom n) d := ptAux d (S.half i 1) j ℓ
      let others₀ := (univ.image fun m => ptAux d (S.half i 0) j m).erase a
      let others₁ := (univ.image fun m => ptAux d (S.half i 1) j m).erase b
      insert ({a, b} : Finset (PointTy (Atom n) d))
        ((others₀ ×ˢ others₁).image fun p => ({p.1, p.2} : Finset (PointTy (Atom n) d)))

/-- All points of the block $E_j(S)$, over all labellings, with `d` standing for $\dim S$. -/
def ptsAux (d : ℕ) (S : Subcube n) (j : Fin n) : Finset (PointTy (Atom n) d) :=
  univ.image fun ℓ => ptAux d S j ℓ

/-- The split element $x_i(\ell) = \{\{a,b\},\{\bar a,\bar b\}\}$ of the point of $E_j(S)$
along `i`, with `d + 1` standing for $\dim S$. -/
def splitElem (d : ℕ) (S : Subcube n) (j i : Fin n) (ℓ : Labelling n) :
    Finset (Finset (PointTy (Atom n) d)) :=
  let a := ptAux d (S.half i 0) j ℓ
  let b := ptAux d (S.half i 1) j ℓ
  insert ({a, b} : Finset (PointTy (Atom n) d))
    ((((ptsAux d (S.half i 0) j).erase a) ×ˢ ((ptsAux d (S.half i 1) j).erase b)).image
      fun p => ({p.1, p.2} : Finset (PointTy (Atom n) d)))

/-- The recursion step through `splitElem`. Proof: one line. -/
theorem ptAux_succ (d : ℕ) (S : Subcube n) (j : Fin n) (ℓ : Labelling n) :
    ptAux (d + 1) S j ℓ = PointTy.ofSplitElems (S.free.image fun i => splitElem d S j i ℓ) :=
  rfl

/-- The point $\mathrm{pt}_{S,j}(\ell)$. Used for `j ∉ S.free`. -/
def pt (S : Subcube n) (j : Fin n) (ℓ : Labelling n) : PointTy (Atom n) S.dim :=
  ptAux S.dim S j ℓ

/-- The set of points of the block $E_j(S)$. Used for `j ∉ S.free`. -/
def points (S : Subcube n) (j : Fin n) : Finset (PointTy (Atom n) S.dim) :=
  ptsAux S.dim S j

/-- **Lemma A.** Two labellings give the same point iff they differ on an even number of
edges of the block, that is, iff their sums over the block agree. -/
theorem pt_eq_pt_iff (S : Subcube n) {j : Fin n} (hj : j ∉ S.free) (ℓ ℓ' : Labelling n) :
    pt S j ℓ = pt S j ℓ' ↔ ∑ e ∈ S.block j, ℓ e = ∑ e ∈ S.block j, ℓ' e := by
  sorry

/-- **Lemma A.** Each block has exactly two point objects. -/
theorem card_points (S : Subcube n) {j : Fin n} (hj : j ∉ S.free) :
    (points S j).card = 2 := by
  sorry

/-- Flipping one edge of the block changes the point. -/
theorem pt_update_ne (S : Subcube n) {j : Fin n} (hj : j ∉ S.free) (ℓ : Labelling n)
    {e : Edge n} (he : e ∈ S.block j) :
    pt S j (Function.update ℓ e (ℓ e + 1)) ≠ pt S j ℓ := by
  sorry

/-- The two points of a block are $\mathrm{pt}(\ell)$ and the point after one flip. -/
theorem points_eq_pair (S : Subcube n) {j : Fin n} (hj : j ∉ S.free) (ℓ : Labelling n)
    {e : Edge n} (he : e ∈ S.block j) :
    points S j = {pt S j ℓ, pt S j (Function.update ℓ e (ℓ e + 1))} := by
  sorry

/-- **Lemma A, flips.** $\rho_F\,\mathrm{pt}(\ell) = \mathrm{pt}(\ell + F)$. No hypothesis
on `d`, `S` or `j` is needed. -/
theorem map_flipAtom_ptAux (F : Edge n → ZMod 2) (d : ℕ) (S : Subcube n) (j : Fin n)
    (ℓ : Labelling n) :
    PointTy.map (flipAtom F) d (ptAux d S j ℓ) = ptAux d S j (ℓ + F) := by
  sorry

/-- The 2-set of points of a block is fixed by every flip. -/
theorem image_flipAtom_ptsAux (F : Edge n → ZMod 2) (d : ℕ) (S : Subcube n) (j : Fin n) :
    (ptsAux d S j).image (PointTy.map (flipAtom F) d) = ptsAux d S j := by
  sorry

/-- **Lemma A, cube automorphisms.** $\hat\pi$ maps the point of $(S, j)$ named by `ℓ` to
the point of $(\pi S, \sigma j)$ named by the transported labelling `ℓ'`. -/
theorem map_cubeAut_ptAux (π : CubeAut n) (d : ℕ) (S : Subcube n) (hd : S.dim = d)
    {j : Fin n} (hj : j ∉ S.free) (ℓ ℓ' : Labelling n) (hℓ : ∀ e, ℓ' (π.edge e) = ℓ e) :
    PointTy.map π.atom d (ptAux d S j ℓ) = ptAux d (π.subcube S) (π.perm j) ℓ' := by
  sorry

/-- The two halves of a split name the same point of the block they share, for every
labelling: $\mathrm{pt}_{C^0_i, i}(\ell) = \mathrm{pt}_{C^1_i, i}(\ell)$. -/
theorem ptAux_half_zero_eq_half_one (d : ℕ) (C : Subcube n) (i : Fin n) (ℓ : Labelling n) :
    ptAux d (C.half i 0) i ℓ = ptAux d (C.half i 1) i ℓ := by
  sorry

/-- The two halves of a split define the same two points for the block they share. -/
theorem points_half_zero_eq_half_one (C : Subcube n) (i : Fin n) :
    points (C.half i 0) i = points (C.half i 1) i := by
  sorry

/-- Points of different blocks are different. -/
theorem ptAux_ne_of_ne (d : ℕ) (S S' : Subcube n) (hS : S.dim = d) (hS' : S'.dim = d)
    {j j' : Fin n} (hj : j ∉ S.free) (hj' : j' ∉ S'.free) (hne : S.block j ≠ S'.block j')
    (ℓ ℓ' : Labelling n) :
    ptAux d S j ℓ ≠ ptAux d S' j' ℓ' := by
  sorry

end ComplexityTrails.CFI.Hypercube

/-! ## Axiom audit -/

#print axioms ComplexityTrails.CFI.Hypercube.ptAux_succ
#print axioms ComplexityTrails.CFI.Hypercube.pt_eq_pt_iff
#print axioms ComplexityTrails.CFI.Hypercube.card_points
#print axioms ComplexityTrails.CFI.Hypercube.pt_update_ne
#print axioms ComplexityTrails.CFI.Hypercube.points_eq_pair
#print axioms ComplexityTrails.CFI.Hypercube.map_flipAtom_ptAux
#print axioms ComplexityTrails.CFI.Hypercube.image_flipAtom_ptsAux
#print axioms ComplexityTrails.CFI.Hypercube.map_cubeAut_ptAux
#print axioms ComplexityTrails.CFI.Hypercube.ptAux_half_zero_eq_half_one
#print axioms ComplexityTrails.CFI.Hypercube.points_half_zero_eq_half_one
#print axioms ComplexityTrails.CFI.Hypercube.ptAux_ne_of_ne
