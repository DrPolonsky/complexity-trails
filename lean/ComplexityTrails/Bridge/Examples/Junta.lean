/-
Issue L-02. Released under the Apache License 2.0; see `lean/LICENSE`.
-/
module

public import ComplexityTrails.Bridge.Record
public import Mathlib.Data.Fintype.Card
public import Mathlib.Logic.Function.DependsOn

/-!
# A small bridge: formulas, juntas and parity

An instance of the interface, to show that it can be inhabited. It needs no theory
beyond counting.

* **Code class and cost.** Boolean formulas over $n$ variables with variables,
  constants, negation and conjunction. The cost is the number of leaves labelled by a
  variable.
* **Extension.** The Boolean function $\{0,1\}^n \to \{0,1\}$ that a formula computes.
* **Structure class.** $S_b$ is the set of $b$-juntas: functions that depend only on
  some set of at most $b$ variables (mathlib's `DependsOn`). The definition does not
  mention formulas.
* **Cost-to-structure lemma.** A formula with at most $b$ variable leaves computes a
  $b$-junta: it depends only on the variables at its leaves.
* **Obstruction.** For $b < n$, parity of $n$ bits is not a $b$-junta: some variable is
  outside the set, and flipping it changes the parity.
* **Conclusion.** Every formula for parity of $n$ bits has at least $n$ variable leaves.

The bound is weak; the point is the shape.

## Main definitions

* `ComplexityTrails.Bridge.Examples.Formula n`: Boolean formulas over `Fin n`.
* `ComplexityTrails.Bridge.Examples.formulaCodes n`: the code class.
* `ComplexityTrails.Bridge.Examples.junta n`: the structure class of juntas.
* `ComplexityTrails.Bridge.Examples.parity n`: parity of `n` bits.
* `ComplexityTrails.Bridge.Examples.parityRecord n b h`: the record of the bridge.

## Main statements

* `ComplexityTrails.Bridge.Examples.isCostToStructure_junta`: the lemma. Proof open.
* `ComplexityTrails.Bridge.Examples.parity_not_mem_junta`: the obstruction. Proof open.
* `ComplexityTrails.Bridge.Examples.le_leaves_of_eval_eq_parity`: the conclusion,
  $n \le$ the number of variable leaves. Proof open.

## Implementation notes

* Formulas are defined here, in an example file, and not in a `Formulas/` or
  `Circuits/` folder: the library's formulas and circuits are step L3 and later.
* Parity is the oddness of the number of true bits, so that the obstruction counts.

## References

None. Elementary.

## Status

Issue L-02. Statements, under review. Three proofs are open (`sorry`). The status is set
by an audit and recorded in `ledger/`, not here.
-/

@[expose] public section

namespace ComplexityTrails.Bridge.Examples

/-- Boolean formulas over the variables `Fin n`: variables, constants, negation and
conjunction. -/
inductive Formula (n : ℕ) : Type where
  /-- The variable `i`. -/
  | var : Fin n → Formula n
  /-- A constant. -/
  | const : Bool → Formula n
  /-- Negation. -/
  | not : Formula n → Formula n
  /-- Conjunction. -/
  | and : Formula n → Formula n → Formula n

namespace Formula

variable {n : ℕ}

/-- The number of leaves labelled by a variable. -/
def leaves : Formula n → ℕ
  | var _ => 1
  | const _ => 0
  | not φ => leaves φ
  | and φ ψ => leaves φ + leaves ψ

/-- The value of a formula under an assignment of the variables. -/
def eval : Formula n → (Fin n → Bool) → Bool
  | var i, x => x i
  | const c, _ => c
  | not φ, x => !(eval φ x)
  | and φ ψ, x => eval φ x && eval ψ x

end Formula

/-- The code class: formulas over `n` variables, with the number of variable leaves as
cost and the computed Boolean function as extension. -/
def formulaCodes (n : ℕ) : CodeClass (Formula n) ℕ ((Fin n → Bool) → Bool) where
  cost := Formula.leaves
  denote := Formula.eval

/-- The structure class of juntas: at `b`, the Boolean functions on `n` variables that
depend only on some set of at most `b` variables. -/
def junta (n : ℕ) : StructureClass ℕ ((Fin n → Bool) → Bool) where
  toFun b := {f | ∃ s : Finset (Fin n), s.card ≤ b ∧ DependsOn f (s : Set (Fin n))}
  monotone' := fun _ _ h _ ⟨s, hs, hf⟩ => ⟨s, le_trans hs h, hf⟩

/-- Parity of `n` bits: true iff the number of true bits is odd. -/
def parity (n : ℕ) (x : Fin n → Bool) : Bool :=
  decide ((Finset.univ.filter fun i => x i = true).card % 2 = 1)

/-- The cost-to-structure lemma: a formula with at most `b` variable leaves computes a
`b`-junta. -/
theorem isCostToStructure_junta (n : ℕ) :
    IsCostToStructure (formulaCodes n) (junta n) := by
  sorry

/-- The obstruction: for `b < n`, parity of `n` bits is not a `b`-junta. -/
theorem parity_not_mem_junta {n b : ℕ} (h : b < n) : parity n ∉ junta n b := by
  sorry

/-- The record of the bridge, for a bound `b < n`. -/
def parityRecord (n b : ℕ) (h : b < n) : Record (Formula n) ℕ ((Fin n → Bool) → Bool) where
  codes := formulaCodes n
  structureClass := junta n
  isCostToStructure := isCostToStructure_junta n
  target := parity n
  bound := b
  obstruction := parity_not_mem_junta h

/-- The conclusion: every formula that computes parity of `n` bits has at least `n`
variable leaves. -/
theorem le_leaves_of_eval_eq_parity {n : ℕ} (φ : Formula n) (h : φ.eval = parity n) :
    n ≤ φ.leaves := by
  sorry

end ComplexityTrails.Bridge.Examples

/-! ## Axiom audit -/

#print axioms ComplexityTrails.Bridge.Examples.isCostToStructure_junta
#print axioms ComplexityTrails.Bridge.Examples.parity_not_mem_junta
#print axioms ComplexityTrails.Bridge.Examples.le_leaves_of_eval_eq_parity
