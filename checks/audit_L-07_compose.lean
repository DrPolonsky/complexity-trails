import ComplexityTrails
open ComplexityTrails.CFI.Hypercube

/-! Audit of L-07 (outside the library; nothing here is part of `ComplexityTrails`).
Does invariance of the whole table under every automorphism of the input follow from the
library's theorems in a few lines? -/

variable {n : ℕ}

/-- The family form: for `n ≥ 3`, every bijection of the atoms that maps the input onto itself
permutes the entries along a bijection of the subcubes. -/
theorem audit_table_invariant (hn : 3 ≤ n) (t : Charge n) (φ : Atom n ≃ Atom n)
    (hφ : (input t).image (fun X => X.image φ) = input t) :
    ∃ π : CubeAut n, Function.Bijective π.subcube ∧
      ∀ d (C : Subcube n), C.dim = d →
        (entryAux t d C).image (fun τ => τ.image (PointTy.map φ d)) = entryAux t d (π.subcube C) := by
  obtain ⟨π, F, hφeq, hφt⟩ := exists_eq_flipAtom_comp_cubeAut hn t φ hφ
  refine ⟨π, π.bijective_subcube, fun d C hd => ?_⟩
  rw [hφeq]
  exact entry_family_invariant π F t hφt d C hd

/-- A cube automorphism fixes the whole cube as a subcube. -/
theorem audit_subcube_top (π : CubeAut n) : π.subcube (Subcube.top n) = Subcube.top n := by
  apply Subcube.ext'
  · simp [CubeAut.subcube, Subcube.top]
  · funext k
    simp [CubeAut.subcube, Subcube.top]

/-- The top entry `ν_V` is fixed by every automorphism of the input (`n ≥ 3`). -/
theorem audit_top_invariant (hn : 3 ≤ n) (t : Charge n) (φ : Atom n ≃ Atom n)
    (hφ : (input t).image (fun X => X.image φ) = input t) :
    (entryAux t n (Subcube.top n)).image (fun τ => τ.image (PointTy.map φ n)) =
      entryAux t n (Subcube.top n) := by
  obtain ⟨π, F, hφeq, hφt⟩ := exists_eq_flipAtom_comp_cubeAut hn t φ hφ
  have hd : (Subcube.top n).dim = n := by simp [Subcube.dim, Subcube.top]
  rw [hφeq, entry_family_invariant π F t hφt n _ hd, audit_subcube_top]

#print axioms audit_table_invariant
#print axioms audit_top_invariant
