/-
Issue L-06. Small-case evaluation of the stated definitions (not a proof; n ≤ 2 only).
Run from `lean/`:  lake env lean ../checks/L-06_small_cases.lean
Each line must print `true`. Larger n are out of reach: `ptsAux` enumerates all
labellings of all edges (2^12 for n = 3) at every level of the recursion.
-/
import ComplexityTrails.CFI.Hypercube.Sizes
import Mathlib.Data.Fintype.Perm
open ComplexityTrails.CFI.Hypercube Finset

-- Theorem (accepts_iff), n = 0, 1, 2, all charges
#eval (decide (∀ t : Charge 0, accepts t ↔ ∑ v, t v = 0),
       decide (∀ t : Charge 1, accepts t ↔ ∑ v, t v = 0),
       decide (∀ t : Charge 2, accepts t ↔ ∑ v, t v = 0))
-- Lemma B for entries (entryAux_eq_tuplesOfValue), n = 1, 2, all charges and subcubes
#eval (decide (∀ t : Charge 1, ∀ C : Subcube 1, entryAux t C.dim C = tuplesOfValue t C.dim C),
       decide (∀ t : Charge 2, ∀ C : Subcube 2, entryAux t C.dim C = tuplesOfValue t C.dim C))
-- Lemma B for every split (splitEntry_eq_tuplesOfValue), n = 2
#eval decide (∀ t : Charge 2, ∀ C : Subcube 2, ∀ i ∈ C.free,
  splitEntry t (C.dim - 1) C i = tuplesOfValue t (C.dim - 1 + 1) C)
-- Lemma A, two points per block (card_points), n = 2
#eval decide (∀ S : Subcube 2, ∀ j : Fin 2, j ∉ S.free → (points S j).card = 2)
-- card_entry, n = 2
#eval decide (∀ t : Charge 2, ∀ C : Subcube 2, C.dim < 2 → (entry t C).card = 2 ^ (2 - C.dim - 1))
-- map_flipAtom_entryAux, n = 2, all flips
#eval decide (∀ t : Charge 2, ∀ C : Subcube 2, ∀ F : Edge 2 → ZMod 2,
  (entryAux t C.dim C).image (fun τ => τ.image (PointTy.map (flipAtom F) C.dim)) =
    entryAux (t + bdry F) C.dim C)
-- map_cubeAut_entryAux, n = 2, all cube automorphisms
#eval decide (∀ a : Vertex 2, ∀ σ : Equiv.Perm (Fin 2), ∀ t t' : Charge 2,
  (∀ v, t' ((CubeAut.mk a σ).vertex v) = t v) → ∀ C : Subcube 2,
  (entryAux t C.dim C).image (fun τ => τ.image (PointTy.map (CubeAut.mk a σ).atom C.dim)) =
    entryAux t' C.dim ((CubeAut.mk a σ).subcube C))
-- ptAux_half_zero_eq_half_one, n = 2
#eval decide (∀ C : Subcube 2, ∀ i : Fin 2, ∀ ℓ : Labelling 2,
  ptAux C.dim (C.half i 0) i ℓ = ptAux C.dim (C.half i 1) i ℓ)
-- image_input_self, n = 2
#eval decide (∀ a : Vertex 2, ∀ σ : Equiv.Perm (Fin 2), ∀ F : Edge 2 → ZMod 2, ∀ t : Charge 2,
  (∀ v, t ((CubeAut.mk a σ).vertex v) = t v + bdry F ((CubeAut.mk a σ).vertex v)) →
  (input t).image (fun X => X.image (flipAtom F ∘ (CubeAut.mk a σ).atom)) = input t)
-- counts, n = 2: subcubes, blocks, gadgets, sum of entry sizes
#eval (decide (Fintype.card (Subcube 2) = 3 ^ 2), decide (Fintype.card (Edge 2) = 2 * 2 ^ 1),
  decide (((univ.filter fun p : Subcube 2 × Fin 2 => p.2 ∉ p.1.free).image
    fun p => p.1.block p.2).card = 2 * 3 ^ 1),
  decide ((univ.filter fun p : Subcube 2 × Fin 2 => p.2 ∉ p.1.free).card = 2 * 2 * 3 ^ 1),
  decide (∀ t : Charge 2, ∀ v, (gadget t v).card = 2 ^ 1),
  decide (∀ t : Charge 2, 2 * ∑ C ∈ univ.filter (fun C : Subcube 2 => 1 ≤ C.dim ∧ C.dim < 2),
    (entry t C).card = 5 ^ 2 - 4 ^ 2 - 1))
