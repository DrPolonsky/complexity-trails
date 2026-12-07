-- L-06 audit: small-case evaluation (n <= 2). Run from lean/: lake env lean ../checks/audit_L-06_lean_tests.lean
import ComplexityTrails.CFI.Hypercube.Sizes
open ComplexityTrails.CFI.Hypercube Finset

-- the one-vertex charge
def δ1 (n : ℕ) : Charge n := fun v => if v = 0 then 1 else 0

-- acceptance differs between an even and an odd charge, n = 0, 1, 2
#eval (decide (accepts (0 : Charge 0)), decide (accepts (δ1 0)),
       decide (accepts (0 : Charge 1)), decide (accepts (δ1 1)),
       decide (accepts (0 : Charge 2)), decide (accepts (δ1 2)))
-- the top entry: {∅} for even, ∅ for odd, n = 2
#eval ((entry (0 : Charge 2) (Subcube.top 2)).card, (entry (δ1 2) (Subcube.top 2)).card,
       decide (entry (0 : Charge 2) (Subcube.top 2) = {∅}))
-- the two points of each block are distinct, and differ by a one-edge flip, n = 2
#eval decide (∀ S : Subcube 2, ∀ j : Fin 2, j ∉ S.free → ∀ ℓ : Labelling 2, ∀ e ∈ S.block j,
  pt S j (Function.update ℓ e (ℓ e + 1)) ≠ pt S j ℓ)
-- Lemma A, n = 2: pt ℓ = pt ℓ' iff equal sums on the block (all pairs of labellings)
#eval decide (∀ S : Subcube 2, ∀ j : Fin 2, j ∉ S.free → ∀ ℓ ℓ' : Labelling 2,
  (pt S j ℓ = pt S j ℓ' ↔ ∑ e ∈ S.block j, ℓ e = ∑ e ∈ S.block j, ℓ' e))
-- a 1-dim point has one split element with two pairs, n = 2
#eval decide (∀ S : Subcube 2, S.dim = 1 → ∀ j : Fin 2, j ∉ S.free → ∀ ℓ : Labelling 2,
  (PointTy.splitElems (ptAux 1 S j ℓ)).card = 1 ∧
  ∀ x ∈ PointTy.splitElems (ptAux 1 S j ℓ), x.card = 2 ∧ ∀ p ∈ x, p.card = 2)
-- entries of 1-dim subcubes have 2^(k-1) = 1 tuple, each with one point, n = 2
#eval decide (∀ t : Charge 2, ∀ C : Subcube 2, C.dim = 1 →
  (entryAux t 1 C).card = 1 ∧ ∀ τ ∈ entryAux t 1 C, τ.card = 1)
-- entries move under a single-edge flip iff the edge is in the boundary, n = 2
#eval decide (∀ C : Subcube 2, C.dim = 1 → ∀ e : Edge 2,
  ((entryAux 0 1 C).image (fun τ => τ.image (PointTy.map (flipAtom (Pi.single e 1)) 1))
     ≠ entryAux 0 1 C ↔ e ∈ C.boundary))
-- ptAux_ne_of_ne at n = 2, d = 0 and d = 1
#eval decide (∀ S S' : Subcube 2, S.dim = 1 → S'.dim = 1 → ∀ j j' : Fin 2, j ∉ S.free →
  j' ∉ S'.free → S.block j ≠ S'.block j' → ∀ ℓ ℓ' : Labelling 2, ptAux 1 S j ℓ ≠ ptAux 1 S' j' ℓ')
