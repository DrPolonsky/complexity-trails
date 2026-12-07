/-
Issue L-01. Released under the Apache License 2.0; see `lean/LICENSE`.
-/
module

public import Mathlib.Algebra.CharP.Two
public import Mathlib.Data.ZMod.Basic

/-!
# Sanity check of the toolchain

This file shows that the project builds against mathlib and that the axiom audit runs.
It states and proves one trivial fact about $\mathbb{Z}_2$, the field over which the
chains of step L1 live: every element is its own negative.

## Main statements

* `ComplexityTrails.Sanity.zmod_two_add_self`: in `ZMod 2`, `x + x = 0`, by mathlib's
  characteristic-two lemma.
* `ComplexityTrails.Sanity.zmod_two_add_self_decide`: the same fact, by evaluation.

## Status

Issue L-01. Proofs complete, no `sorry`. The status is set by an audit and recorded in
`ledger/`, not here. No statement review is needed: the file carries no project claim.
-/

public section

namespace ComplexityTrails.Sanity

/-- In `ZMod 2` every element is its own additive inverse. Proved by mathlib's lemma for
rings of characteristic two. -/
theorem zmod_two_add_self (x : ZMod 2) : x + x = 0 :=
  CharTwo.add_self_eq_zero x

/-- The same fact, proved by `decide`, which checks both elements of `ZMod 2`.
`#print axioms` reports `propext`, `Classical.choice` and `Quot.sound` for this theorem.
For the quantifier, `#synth` finds the instance `Fintype.decidableForallFintype`, applied
to `ZMod.decidableEq 2` and `ZMod.fintype 2`. `#print axioms` on these constants reports
`propext`, `Classical.choice` and `Quot.sound` for `Fintype.decidableForallFintype` and
for `ZMod.fintype`, and no axiom for `ZMod.decidableEq`. Tested with `#synth` and
`#print axioms` on Lean 4.36.0 and mathlib `v4.36.0`, in issue L-02. -/
theorem zmod_two_add_self_decide : ∀ x : ZMod 2, x + x = 0 := by
  decide

end ComplexityTrails.Sanity

/-! ## Axiom audit -/

#print axioms ComplexityTrails.Sanity.zmod_two_add_self
#print axioms ComplexityTrails.Sanity.zmod_two_add_self_decide
