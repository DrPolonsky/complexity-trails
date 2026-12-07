/-
Issue L-02. Released under the Apache License 2.0; see `lean/LICENSE`.
-/
module

public import Mathlib.Data.Set.Image
public import Mathlib.Order.Hom.Basic

/-!
# Codes with a cost and a denotation

Part 1 and part 2 of a bridge (`CHARTER.md`): a class of codes with a cost, and what a
code denotes, its extension.

A code class on a type `C` of codes has a cost `cost : C → B` in an ordered type `B`
and a denotation `denote : C → E` into a type `E` of extensions. The *graded image*
sends a bound $b$ to the set of extensions of the codes of cost at most $b$,
$$\mathrm{image}(b) = \{[\![c]\!] \mid \mathrm{cost}(c) \le b\}.$$
It grows with $b$, so it is a bundled monotone map `B →o Set E` (mathlib's `OrderHom`).

## Main definitions

* `ComplexityTrails.Bridge.CodeClass C B E`: a cost `C → B` and a denotation `C → E`.
* `ComplexityTrails.Bridge.CodeClass.image`: the graded image, as `B →o Set E`.

## Main statements

* `ComplexityTrails.Bridge.CodeClass.mem_image_iff`: membership in the graded image.
  Proof: one line (`Iff.rfl`).

## Implementation notes

* **Unbundled types.** The type `C` of codes, the type `B` of costs and the type `E` of
  extensions are parameters, not fields. This avoids a universe bump, and an instance
  is written as `CodeClass Circuit ℕ ((Fin n → Bool) → Bool)` and so on. A subclass of
  codes (monotone circuits, symmetric programs) is a code class on a subtype.
* **Cost and denotation in one structure.** The layout of L-01 planned a separate
  `Semantics.lean`. The denotation is one field, so it lives here, and this file is the
  one topic "codes with cost and semantics" of the issue.
* **The order on costs** is not part of the structure. Statements that need it ask for
  `[Preorder B]`. See `ComplexityTrails/Bridge/Record.lean` for why a preorder, and
  not a linear order, is the default.
* **Extensions** are elements of an arbitrary type `E`. A function, a query on
  structures, an operation on solutions or a selector of solutions is each a choice of
  `E`: for instance `(Fin n → Bool) → Bool`, a predicate on a type of structures, a map
  `Sol → Sol → Sol`, or a map from instances to `Option` of a solution. Partial
  extensions use `Part` or `Option` inside `E`.

## Left open

* **Uniformity.** A family of codes, one for each input length, is a code of a code
  class whose `C` is a type of families and whose `B` is a type of cost functions. No
  uniformity condition is built in.
* **Composition of codes** (hypothesis T6 of `CHARTER.md`). No operation on codes is
  part of the structure. A later file may add one with a cost that is subadditive and a
  denotation that is a homomorphism; see `ComplexityTrails/Bridge/StructureClass.lean`.
* **Naturality** (a group or a category acting on codes and on extensions) is not part
  of the structure.

## References

None. The interface follows `CHARTER.md` (the four parts of a bridge) and
`docs/reference/project-plan.md`, section "Codes and costs".

## Status

Issue L-02. Statements, under review. The status is set by an audit and recorded in
`ledger/`, not here.
-/

@[expose] public section

namespace ComplexityTrails.Bridge

universe u v w

/-- A class of codes: on a type `C` of codes, a cost in `B` and a denotation in `E`. -/
structure CodeClass (C : Type u) (B : Type v) (E : Type w) where
  /-- The cost of a code: size, number of variables, length, a bound of a program. -/
  cost : C → B
  /-- The extension of a code: what it denotes. -/
  denote : C → E

namespace CodeClass

variable {C : Type u} {B : Type v} {E : Type w}

/-- The graded image of a code class: to a bound `b` it assigns the set of extensions of
the codes of cost at most `b`. It grows with `b`. -/
def image [Preorder B] (K : CodeClass C B E) : B →o Set E where
  toFun b := K.denote '' {c | K.cost c ≤ b}
  monotone' := fun _ _ h _ ⟨c, hc, he⟩ => ⟨c, le_trans hc h, he⟩

/-- An extension lies in the graded image at `b` iff some code of cost at most `b`
denotes it. Proof: one line. -/
theorem mem_image_iff [Preorder B] (K : CodeClass C B E) (b : B) (e : E) :
    e ∈ K.image b ↔ ∃ c, K.cost c ≤ b ∧ K.denote c = e :=
  Iff.rfl

end CodeClass

end ComplexityTrails.Bridge

/-! ## Axiom audit -/

#print axioms ComplexityTrails.Bridge.CodeClass.mem_image_iff
