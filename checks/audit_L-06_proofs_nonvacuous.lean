import ComplexityTrails
open ComplexityTrails.CFI.Hypercube

-- A 1-dimensional subcube of Q_2: free {0}, base 0; outer direction 1.
def S1 : Subcube 2 := ⟨{0}, 0, by decide⟩
def V0 : Subcube 2 := Subcube.vertex 0
def V1 : Subcube 2 := Subcube.vertex (unit 1)

-- hypotheses of the proved statements, discharged on concrete data
example : (1 : Fin 2) ∉ S1.free := by decide
example : S1.dim = 0 + 1 := by decide
example : (0 : Fin 2) ∈ S1.free := by decide
example : (Subcube.top 2).dim = 1 + 1 := by decide
example : V0.dim = 0 ∧ V1.dim = 0 := by decide
example : V0.block 0 ≠ V1.block 0 := by decide
example : Edge.mk 1 (0 : Vertex 2) ∈ S1.block 1 := by decide

-- the theorems applied to them (they typecheck, so the hypotheses are met)
example (ℓ ℓ' : Labelling 2) := pt_eq_pt_iff S1 (j := 1) (by decide) ℓ ℓ'
example := card_points S1 (j := 1) (by decide)
example (t : Charge 2) := splitEntry_eq_tuplesOfValue t 1 (Subcube.top 2) (by decide) (i := 0) (by decide)
example (ℓ ℓ' : Labelling 2) := ptAux_ne_of_ne 0 V0 V1 (by decide) (by decide) (j := 0) (j' := 0)
  (by decide) (by decide) (by decide) ℓ ℓ'

-- the read-out evaluated by the compiled definitions, against the parity, n = 0, 1, 2, all charges
-- (number of charges where they disagree; number of charges; number accepted)
#eval ((Finset.univ.filter fun t : Charge 0 => decide (accepts t) != decide (∑ v, t v = 0)).card,
  (Finset.univ : Finset (Charge 0)).card, (Finset.univ.filter fun t : Charge 0 => decide (accepts t)).card)
#eval ((Finset.univ.filter fun t : Charge 1 => decide (accepts t) != decide (∑ v, t v = 0)).card,
  (Finset.univ : Finset (Charge 1)).card, (Finset.univ.filter fun t : Charge 1 => decide (accepts t)).card)
#eval ((Finset.univ.filter fun t : Charge 2 => decide (accepts t) != decide (∑ v, t v = 0)).card,
  (Finset.univ : Finset (Charge 2)).card, (Finset.univ.filter fun t : Charge 2 => decide (accepts t)).card)
