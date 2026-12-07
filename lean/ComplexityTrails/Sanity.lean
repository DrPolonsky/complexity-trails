/-
Issue L-01. Licence: not yet chosen; see `lean/README.md`.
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

Checked (issue L-01). No statement review is needed: the file carries no project claim.
-/

public section

namespace ComplexityTrails.Sanity

/-- In `ZMod 2` every element is its own additive inverse. Proved by mathlib's lemma for
rings of characteristic two. -/
theorem zmod_two_add_self (x : ZMod 2) : x + x = 0 :=
  CharTwo.add_self_eq_zero x

/-- The same fact, proved by deciding all four cases with `decide`. The decision procedure
for equality in `ZMod 2` comes from mathlib, so the proof still depends on the standard
axioms; see the audit below. -/
theorem zmod_two_add_self_decide : ∀ x : ZMod 2, x + x = 0 := by
  decide

end ComplexityTrails.Sanity

/-! ## Axiom audit -/

#print axioms ComplexityTrails.Sanity.zmod_two_add_self
#print axioms ComplexityTrails.Sanity.zmod_two_add_self_decide
