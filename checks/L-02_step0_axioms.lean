/-
Issue L-02, step 0 (chair's ruling on L-01). Which instance decides the quantifier in
`ComplexityTrails.Sanity.zmod_two_add_self_decide`, and what `#print axioms` reports for
it and for its arguments. Run from `lean/`:
  lake env lean ../checks/L-02_step0_axioms.lean
-/
import ComplexityTrails.Sanity

#synth Decidable (∀ x : ZMod 2, x + x = 0)
#synth DecidableEq (ZMod 2)
#synth Fintype (ZMod 2)
/- The arguments of the instance found for the quantifier, checked by `rfl`. -/
example : (inferInstance : Decidable (∀ x : ZMod 2, x + x = 0)) =
    @Fintype.decidableForallFintype (ZMod 2) (fun x => x + x = 0)
      (fun a => ZMod.decidableEq 2 (a + a) 0) (ZMod.fintype 2) := rfl
#print axioms Fintype.decidableForallFintype
#print axioms ZMod.fintype
#print axioms ZMod.decidableEq
#print axioms ComplexityTrails.Sanity.zmod_two_add_self_decide

/- L-02: where `Classical.choice` appears in the Bridge statements (trace only). -/
#synth Preorder (Set ℕ)
#synth CompleteLattice (Set ℕ)
#print axioms ChainCompletePartialOrder.instOfCompleteLattice
#print axioms Set.instCompleteAtomicBooleanAlgebra
#print axioms Set.image
#print axioms OrderHom.instFunLike
