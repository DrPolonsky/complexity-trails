/-
Issue L-02. Released under the Apache License 2.0; see `lean/LICENSE`.
-/
module

public import ComplexityTrails.Bridge.Code
public import ComplexityTrails.Bridge.StructureClass

/-!
# The record of a bridge

The four parts of a bridge (`CHARTER.md`) and the displayed implication
$$\mathrm{cost}(c)\le b \Rightarrow [\![c]\!]\in S_b,\qquad f\notin S_b,\qquad
\text{hence } \mathrm{cost}(c)>b \text{ for every code } c \text{ of } f.$$

A *cost-to-structure lemma* for a code class $K$ and a family $S$ says: for every code
$c$ and every bound $b$, $\mathrm{cost}(c) \le b$ implies $[\![c]\!] \in S_b$. The
bundled form `CostToStructure` carries the code class, the structure class and the proof.
The *record of a bridge* adds a target $f$, a bound $b$ and the obstruction
$f \notin S_b$. Its conclusion: no code of $f$ has cost at most $b$; for a linear order on
costs, every code of $f$ costs more than $b$.

The fields match the catalogue template (`catalogue/TEMPLATE.md`): code class and cost
(`codes.cost`), extension (`codes.denote`), structure class (`structureClass`),
cost-to-structure lemma (`isCostToStructure`), obstruction (`target`, `bound`,
`obstruction`).

## Main definitions

* `ComplexityTrails.Bridge.IsCostToStructure K S`: the statement of a cost-to-structure
  lemma, for a family `S : B → Set E`.
* `ComplexityTrails.Bridge.CostToStructure C B E`: a code class, a structure class and a
  cost-to-structure lemma between them.
* `ComplexityTrails.Bridge.Record C B E`: the record of a bridge.

## Main statements

* `ComplexityTrails.Bridge.isCostToStructure_iff_image_le`: the lemma holds iff the
  graded image of the codes lies below `S`, bound by bound. Proof open.
* `ComplexityTrails.Bridge.isCostToStructure_image`: the graded image itself always
  satisfies the lemma. Proof: one line.
* `ComplexityTrails.Bridge.isCostToStructure_ofFamily_iff`: the lemma holds for a family
  iff it holds for the largest monotone family below it. Proof open.
* `ComplexityTrails.Bridge.not_cost_le_of_not_mem`: the displayed implication. Proof:
  one line.
* `ComplexityTrails.Bridge.Record.not_cost_le`: the conclusion of a record: no code of the
  target has cost at most the bound. Proof: one line.
* `ComplexityTrails.Bridge.Record.bound_lt_cost`: for a linear order on costs, every code
  of the target costs more than the bound. Proof: one line.

## Implementation notes

* **Costs in a preorder.** The conclusion in general is $\neg(\mathrm{cost}(c) \le b)$.
  It equals $\mathrm{cost}(c) > b$ only for a linear order, which `Record.bound_lt_cost`
  asks for. Costs with several parameters (width and depth, the bounds of a choiceless
  program) carry the product order, and costs as functions of the input length carry
  the pointwise order or domination for large inputs; these are not linear.
* **One bound per record.** A record holds one bound. An obstruction for every bound,
  or for a bound depending on a size, is a family of records. The cost-sensitivity test
  of `CHARTER.md` is about how this family depends on the bound.
* **The lemma for every bound.** `IsCostToStructure` quantifies over all bounds, as
  in the charter. A lemma proved only for some bounds is a lemma for a smaller code
  class or a different cost.
* **Content of a bridge.** The graded image always satisfies the lemma
  (`isCostToStructure_image`), so a record with `structureClass := codes.image` is valid
  and says only "no code of cost at most `b` denotes `f`". That `S` is defined without
  codes is checked by the statement review, not by Lean.

## Left open

* Composition of codes and the grading of composition (hypothesis T6): see
  `ComplexityTrails/Bridge/StructureClass.lean`.
* Naturality: where a group or a category of contexts acts on codes and extensions, the
  lemma would be stated for invariant structure classes. Not built.
* The four tests of `CHARTER.md` are not formalized.

## References

None. See `CHARTER.md`, "Purpose", and `catalogue/TEMPLATE.md`.

## Status

Issue L-02. Statements, under review. Two proofs are open (`sorry`). The status is set
by an audit and recorded in `ledger/`, not here.
-/

@[expose] public section

namespace ComplexityTrails.Bridge

universe u v w

variable {C : Type u} {B : Type v} {E : Type w}

/-- The statement of a cost-to-structure lemma: for every code `c` and bound `b`,
`cost c ≤ b` implies that the extension of `c` lies in `S b`. -/
def IsCostToStructure [Preorder B] (K : CodeClass C B E) (S : B → Set E) : Prop :=
  ∀ c b, K.cost c ≤ b → K.denote c ∈ S b

/-- The lemma holds iff the graded image of the codes lies in `S`, bound by bound. -/
theorem isCostToStructure_iff_image_le [Preorder B] (K : CodeClass C B E)
    (S : StructureClass B E) : IsCostToStructure K S ↔ K.image ≤ S := by
  sorry

/-- The graded image of a code class satisfies the lemma. Proof: one line. -/
theorem isCostToStructure_image [Preorder B] (K : CodeClass C B E) :
    IsCostToStructure K K.image :=
  fun c _ h => ⟨c, h, rfl⟩

/-- The lemma holds for a family iff it holds for the largest monotone family below
it. So requiring structure classes to be monotone loses no lemma. -/
theorem isCostToStructure_ofFamily_iff [Preorder B] (K : CodeClass C B E)
    (S : B → Set E) :
    IsCostToStructure K (StructureClass.ofFamily S) ↔ IsCostToStructure K S := by
  sorry

/-- The displayed implication of `CHARTER.md`: given the lemma and an obstruction
`f ∉ S b`, no code of `f` has cost at most `b`. Proof: one line. -/
theorem not_cost_le_of_not_mem [Preorder B] {K : CodeClass C B E} {S : B → Set E}
    (h : IsCostToStructure K S) {f : E} {b : B} (hf : f ∉ S b) {c : C}
    (hc : K.denote c = f) : ¬ K.cost c ≤ b :=
  fun hle => hf (hc ▸ h c b hle)

/-- A cost-to-structure lemma, bundled: a code class, a graded structure class, and the
proof that cost at most `b` puts the extension in the class at `b`. -/
structure CostToStructure (C : Type u) (B : Type v) (E : Type w) [Preorder B] where
  /-- Parts 1 and 2: the code class with its cost and its denotation. -/
  codes : CodeClass C B E
  /-- The structure class $S$. -/
  structureClass : StructureClass B E
  /-- Part 3: the cost-to-structure lemma. -/
  isCostToStructure : IsCostToStructure codes structureClass

/-- The record of a bridge: a cost-to-structure lemma, a target, a bound, and the
obstruction that the target is not in the structure class at that bound. -/
structure Record (C : Type u) (B : Type v) (E : Type w) [Preorder B]
    extends CostToStructure C B E where
  /-- The target $f$. -/
  target : E
  /-- The bound $b$. -/
  bound : B
  /-- Part 4: the obstruction, $f \notin S_b$. -/
  obstruction : target ∉ structureClass bound

namespace Record

/-- The conclusion of a bridge: no code of the target has cost at most the bound.
Proof: one line. -/
theorem not_cost_le [Preorder B] (r : Record C B E) {c : C}
    (hc : r.codes.denote c = r.target) : ¬ r.codes.cost c ≤ r.bound :=
  not_cost_le_of_not_mem r.isCostToStructure r.obstruction hc

/-- The conclusion for a linear order on costs: every code of the target costs more than
the bound. Proof: one line. -/
theorem bound_lt_cost [LinearOrder B] (r : Record C B E) {c : C}
    (hc : r.codes.denote c = r.target) : r.bound < r.codes.cost c :=
  lt_of_not_ge (r.not_cost_le hc)

end Record

end ComplexityTrails.Bridge

/-! ## Axiom audit -/

#print axioms ComplexityTrails.Bridge.isCostToStructure_iff_image_le
#print axioms ComplexityTrails.Bridge.isCostToStructure_image
#print axioms ComplexityTrails.Bridge.isCostToStructure_ofFamily_iff
#print axioms ComplexityTrails.Bridge.not_cost_le_of_not_mem
#print axioms ComplexityTrails.Bridge.Record.not_cost_le
#print axioms ComplexityTrails.Bridge.Record.bound_lt_cost
