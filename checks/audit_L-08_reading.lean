import ComplexityTrails
open ComplexityTrails.CFI.Hypercube

/-! Audit of L-08 (outside the library): how strong is `inputGraph_aut_table_invariant`?
Run from `lean/`. -/

variable {n : ℕ}

/-- (1) The first conjunct pins `φ` to `γ`: two bijections satisfying it are equal. -/
theorem audit_phi_unique (t : Charge n) (γ : inputGraph t ≃g inputGraph t) (φ φ' : Atom n ≃ Atom n)
    (h : ∀ a, γ (.inl a) = .inl (φ a)) (h' : ∀ a, γ (.inl a) = .inl (φ' a)) : φ = φ' :=
  Equiv.ext fun a => Sum.inl_injective ((h a).symm.trans (h' a))

/-- (2) The fourth conjunct holds for EVERY map `f` of the atoms, automorphism or not, and for
every `n`: by Lemma B the top entry is `{∅}` or `∅`, and both are fixed by any elementwise map. -/
theorem audit_top_trivial (t : Charge n) (f : Atom n → Atom n) :
    (entryAux t n (Subcube.top n)).image (fun τ => τ.image (PointTy.map f n)) =
      entryAux t n (Subcube.top n) := by
  rw [entryAux_eq_tuplesOfValue t n _ (by simp [Subcube.dim, Subcube.top])]
  have hout : (Subcube.top n).outer = ∅ := by simp [Subcube.outer, Subcube.top]
  unfold tuplesOfValue
  simp [hout, Finset.image_image, Function.comp_def]

#print axioms audit_phi_unique
#print axioms audit_top_trivial

/-! (3) Negative control for the third conjunct: a bijection of the atoms that is not an
automorphism (it swaps the label-0 atoms of two disjoint edges) maps no leaf entry onto a leaf
entry, at n = 3. Computed by evaluation, not proved. -/
def decV (m : ℕ) : Vertex 3 := fun k => (((m >>> k.val) % 2 : ℕ) : ZMod 2)
def e₁ : Edge 3 := Edge.mk 0 (decV 0)   -- {000, 100}
def e₂ : Edge 3 := Edge.mk 0 (decV 6)   -- {011, 111}, disjoint from e₁
def swapφ : Atom 3 ≃ Atom 3 := Equiv.swap (e₁, 0) (e₂, 0)
def tδ : Charge 3 := fun v => if v = 0 then 1 else 0
-- for each charge (0 and δ_000) and each vertex v: is the image of ν_{v} under swapφ the leaf
-- entry of some vertex w?  (list over v = 0..7)
#eval (List.range 8).map fun v => (List.range 8).any fun w =>
  decide ((entryAux (0 : Charge 3) 0 (Subcube.vertex (decV v))).image
      (fun τ => τ.image (PointTy.map swapφ 0)) = entryAux (0 : Charge 3) 0 (Subcube.vertex (decV w)))
#eval (List.range 8).map fun v => (List.range 8).any fun w =>
  decide ((entryAux tδ 0 (Subcube.vertex (decV v))).image
      (fun τ => τ.image (PointTy.map swapφ 0)) = entryAux tδ 0 (Subcube.vertex (decV w)))
-- positive control: a genuine automorphism (flip of the 4-cycle at 000 in directions 0,1 composed
-- with nothing): leaf entries go to leaf entries
def cyc : Edge 3 → ZMod 2 := fun e =>
  if e = Edge.mk 0 (decV 0) ∨ e = Edge.mk 1 (decV 0) ∨ e = Edge.mk 0 (decV 2) ∨ e = Edge.mk 1 (decV 1)
  then 1 else 0
#eval (List.range 8).map fun v => (List.range 8).any fun w =>
  decide ((entryAux tδ 0 (Subcube.vertex (decV v))).image
      (fun τ => τ.image (PointTy.map (flipAtom cyc) 0)) = entryAux tδ 0 (Subcube.vertex (decV w)))
