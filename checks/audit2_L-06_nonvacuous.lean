import ComplexityTrails
open ComplexityTrails.CFI.Hypercube

/-! Audit 2 of the L-06 proofs: hypotheses of the statements closed in run 3, met on concrete
data, and the size statements evaluated for small `n`. Run from `lean/`. -/

-- n = 2: the translation by e_0, and the transposition of the two directions with a shift
def πt : CubeAut 2 := ⟨unit 0, 1⟩
def πs : CubeAut 2 := ⟨unit 1, Equiv.swap 0 1⟩
def δ00 : Charge 2 := fun v => if v = 0 then 1 else 0
-- F = the edge {00, 10}
def F0 : Edge 2 → ZMod 2 := fun e => if e = Edge.mk 0 0 then 1 else 0

-- the hypothesis of entry_family_invariant and image_input_self, with F ≠ 0
example : ∀ v, δ00 (πt.vertex v) = δ00 v + bdry F0 (πt.vertex v) := by decide
example : F0 ≠ 0 := by decide
-- the same pair applied to the statements
example (d : ℕ) (C : Subcube 2) (hd : C.dim = d) :=
  entry_family_invariant πt F0 δ00 (by decide) d C hd
example := image_input_self πt F0 δ00 (by decide)
-- a pair (π, F) that does not satisfy it: so the hypothesis is not automatic
example : ¬ ∀ v, δ00 (πt.vertex v) = δ00 v + bdry 0 (πt.vertex v) := by decide

-- map_cubeAut_entryAux: the transported charge exists for every π (here πs)
noncomputable def tr (π : CubeAut 2) (t : Charge 2) : Charge 2 :=
  fun w => t ((Equiv.ofBijective _ π.bijective_vertex).symm w)
theorem tr_spec (π : CubeAut 2) (t : Charge 2) : ∀ v, tr π t (π.vertex v) = t v := by
  intro v; simp [tr]
example (d : ℕ) (C : Subcube 2) (hd : C.dim = d) :=
  map_cubeAut_entryAux πs δ00 (tr πs δ00) (tr_spec πs δ00) d C hd
example := image_cubeAut_input πs δ00 (tr πs δ00) (tr_spec πs δ00)
-- map_cubeAut_ptAux: hd, hj, and the transported labelling
def S1 : Subcube 2 := ⟨{0}, 0, by decide⟩
example (ℓ : Labelling 2) : True := by
  obtain ⟨ℓ', h⟩ := πs.exists_transport ℓ
  have := map_cubeAut_ptAux πs 1 S1 (by decide) (j := 1) (by decide) ℓ ℓ' h
  trivial
-- card_gadget (1 ≤ n) and card_entry (dim C < n)
example := card_gadget (n := 2) (by decide) δ00 0
example := card_entry δ00 (Subcube.vertex (0 : Vertex 2)) (by decide)
-- exists_eq_flipAtom_comp_cubeAut: its hypothesis holds for the identity, n = 3
example (t : Charge 3) : (input t).image (fun X => X.image (Equiv.refl (Atom 3))) = input t := by
  simp

-- the size statements, evaluated by the compiled definitions
-- (left side, right side) for n = 1, 2, 3
#eval ((Finset.univ.filter fun p : Subcube 3 × Fin 3 => p.2 ∉ p.1.free).image
  fun p => p.1.block p.2).card  -- card_blocks: 3 * 3^2 = 27
#eval (Finset.univ.filter fun p : Subcube 3 × Fin 3 => p.2 ∉ p.1.free).card  -- 2*3*9 = 54
#eval (Finset.univ : Finset (Subcube 3)).card  -- 27
#eval (Finset.univ : Finset (Edge 3)).card  -- 3 * 4 = 12
#eval (Finset.univ : Finset (Atom 3)).card  -- 24
#eval (gadget (0 : Charge 3) 0).card  -- 4
-- sum_card_entry at n = 2, both charges δ00 and 0: 2 * (sum) = 25 - 16 - 1 = 8
#eval 2 * ∑ C ∈ Finset.univ.filter (fun C : Subcube 2 => 1 ≤ C.dim ∧ C.dim < 2), (entry δ00 C).card
#eval 2 * ∑ C ∈ Finset.univ.filter (fun C : Subcube 2 => 1 ≤ C.dim ∧ C.dim < 2), (entry 0 C).card
-- card_entry at n = 2: entries of the vertex subcubes have 2 tuples, of the edges 1
#eval (Finset.univ.filter fun C : Subcube 2 => C.dim < 2 ∧
  (entry δ00 C).card ≠ 2 ^ (2 - C.dim - 1)).card  -- 0
