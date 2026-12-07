/-
Issue L-02. Released under the Apache License 2.0; see `lean/LICENSE`.
-/
module

public import Mathlib.Data.Set.Basic
public import Mathlib.Order.Hom.Basic

/-!
# Graded structure classes

Part 3 of a bridge (`CHARTER.md`) needs a class $S_b$ of extensions for each cost bound
$b$, defined without mentioning codes. A *structure class* is such a family that grows
with $b$: $b \le b'$ implies $S_b \subseteq S_{b'}$. It is mathlib's bundled monotone
map `B →o Set E`, so the order, the lattice operations and the coercion to a function
come from mathlib.

Monotonicity costs no generality. For any family $S$ define
$$\hat S_b = \{e \mid e \in S_{b'} \text{ for every } b' \ge b\}.$$
Then $\hat S$ is monotone, $\hat S_b \subseteq S_b$, and a cost-to-structure lemma holds
for $\hat S$ iff it holds for $S$ (`ComplexityTrails.Bridge.isCostToStructure_ofFamily_iff`
in `ComplexityTrails/Bridge/Record.lean`). So an obstruction against $S_b$ is one
against $\hat S_b$ too.

## Main definitions

* `ComplexityTrails.Bridge.StructureClass B E`: the type `B →o Set E`.
* `ComplexityTrails.Bridge.StructureClass.ofFamily`: the largest monotone family below a
  given family, $\hat S$ above.

## Main statements

* `ComplexityTrails.Bridge.StructureClass.ofFamily_subset`: $\hat S_b \subseteq S_b$.
  Proof: one line.
* `ComplexityTrails.Bridge.StructureClass.not_mem_of_le`: if $e \notin S_b$ and
  $b' \le b$ then $e \notin S_{b'}$. An obstruction at a bound holds at every smaller
  bound. Proof: one line.

## Implementation notes

* **Monotone, as required by the issue.** The conclusion of a bridge,
  `ComplexityTrails.Bridge.not_cost_le_of_not_mem`, does not use monotonicity. It is
  required here because it costs nothing (see above), it lets an obstruction pass to
  smaller bounds, and it gives the pointwise order and lattice of `B →o Set E`.
* **"Defined without mentioning codes"** is not a formal condition. Lean cannot tell a
  structure class defined by an invariant from the graded image of the codes, which
  always satisfies the lemma (`ComplexityTrails.Bridge.isCostToStructure_image`). The
  statement review must judge the definition of each `S`.

## Left open

* **Composition** (hypothesis T6 of `CHARTER.md`). When extensions form a monoid under
  composition and costs add, "respects composition" would say $1 \in S_0$ and
  $S_a \cdot S_b \subseteq S_{a+b}$. This is mathlib's `SetLike.GradedMonoid`
  (`Mathlib.Algebra.GradedMonoid`), for a family of submonoid-like sets. It is not used
  here, because no instance of this issue needs it.
* **Invariance.** For a group acting on extensions, each $S_b$ invariant under the
  action. Not built.

## References

None. See `CHARTER.md`, "Purpose" and hypothesis T6.

## Status

Issue L-02. Statements, under review. The status is set by an audit and recorded in
`ledger/`, not here.
-/

@[expose] public section

namespace ComplexityTrails.Bridge

universe v w

/-- A graded structure class: for each cost bound `b` a set `S b` of extensions, growing
with `b`. It is mathlib's bundled monotone map `B →o Set E`. -/
abbrev StructureClass (B : Type v) (E : Type w) [Preorder B] : Type (max v w) :=
  B →o Set E

namespace StructureClass

variable {B : Type v} {E : Type w} [Preorder B]

/-- The largest monotone family below a family `S`: at `b`, the extensions that lie in
`S b'` for every `b' ≥ b`. -/
def ofFamily (S : B → Set E) : StructureClass B E where
  toFun b := {e | ∀ b', b ≤ b' → e ∈ S b'}
  monotone' := fun _ _ h _ he b' hb' => he b' (le_trans h hb')

/-- The family `ofFamily S` lies below `S`. Proof: one line. -/
theorem ofFamily_subset (S : B → Set E) (b : B) : ofFamily S b ⊆ S b :=
  fun _ he => he b le_rfl

/-- An obstruction at a bound is one at every smaller bound. Proof: one line. -/
theorem not_mem_of_le (S : StructureClass B E) {e : E} {b b' : B} (h : b' ≤ b)
    (he : e ∉ S b) : e ∉ S b' :=
  fun he' => he (S.monotone h he')

end StructureClass

end ComplexityTrails.Bridge

/-! ## Axiom audit -/

#print axioms ComplexityTrails.Bridge.StructureClass.ofFamily_subset
#print axioms ComplexityTrails.Bridge.StructureClass.not_mem_of_le
