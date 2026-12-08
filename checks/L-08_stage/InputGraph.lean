/-
Issue L-08. Released under the Apache License 2.0; see `lean/LICENSE`.
-/
module

public import ComplexityTrails.CFI.Hypercube.Entries
public import Mathlib.Combinatorics.SimpleGraph.Finite

/-!
# The bare input graph and the invariance of the table

The input of note A-04 is the CFI graph $G^t$ over $Q_n$ in the convention of `STATE.md` E1:
two atoms $e^0, e^1$ per edge; at each vertex $v$ one gadget vertex for each set $S$ of edges at
$v$ with $|S| \equiv t(v)$; the gadget vertex $S$ is joined to $e^1$ for $e \in S$ and to $e^0$
for the other edges at $v$. No other edges, no colours, no order.

So far the library modelled the input as the set `input t` of gadget neighbourhoods, and an
automorphism as a bijection of the atoms that maps `input t` onto itself. This file defines the
bare graph itself and connects the two notions.

## Main definitions

* `GadgetVertex t`: the gadget vertices of $G^t$. The gadget vertex at `v` given by
  `g : Fin n → ZMod 2`, with $\sum_j g(j) = t(v)$, is the set $S = \{e_j(v) : g(j) = 1\}$.
* `inputGraph t`: $G^t$ as a mathlib `SimpleGraph` on `Atom n ⊕ GadgetVertex t`. An atom and a
  gadget vertex are adjacent iff the atom lies in the neighbourhood `nbhd v g`. Two atoms are
  never adjacent, and two gadget vertices are never adjacent.

## Main statements

* `inputGraph_adj_inl_inr`, `inputGraph_not_adj_inl_inl`, `inputGraph_not_adj_inr_inr`: the
  adjacency.
* `input_eq_image_nbhd`: the gadget neighbourhoods of `inputGraph t` are exactly `input t`.
* `degree_inr`, `degree_inl`: a gadget vertex has degree $n$; an atom has degree $2^{n-1}$
  ($n \ge 2$).
* `exists_atomEquiv_of_inputGraph_aut` (the bridge, $n \ge 3$): every automorphism of the bare
  graph maps atoms to atoms and gadget vertices to gadget vertices, and its restriction to the
  atoms is a bijection that maps `input t` onto itself.
* `inputGraph_aut_table_invariant` ($n \ge 3$): every automorphism of the bare graph maps the
  table of entries onto itself, and fixes the top entry $\nu_V$, whose non-emptiness is the
  output.

## References

`STATE.md` item E1 (the CFI graph, convention of this repository). Note
`notes/a/A-04-hypercube-dp.md` of Team A, part 1 ("Input", "Automorphisms"), read in full.
Audit `ledger/2026-12-07-L-07-auditor-1.md`, item 6 (the degree argument) and item 8 (the
composition), read in full.

## Status

Issue L-08. Statements under review (`notes/l/L-08-statements.md`).
-/

@[expose] public section

namespace ComplexityTrails.CFI.Hypercube

open Finset

variable {n : ℕ}

/-- The gadget vertices of $G^t$: a vertex `v` of $Q_n$ and `g : Fin n → ZMod 2` with
$\sum_j g(j) = t(v)$. In `STATE.md` E1 this is the set $S = \{e_j(v) : g(j) = 1\}$ of edges at
`v`, with $|S| \equiv t(v)$. -/
abbrev GadgetVertex (t : Charge n) : Type :=
  {p : Vertex n × (Fin n → ZMod 2) // ∑ j, p.2 j = t p.1}

/-- The bare input graph $G^t$ (`STATE.md` E1), uncoloured: the vertices are the atoms and the
gadget vertices. The gadget vertex `x = (v, g)` is adjacent to the atoms of `nbhd v g`, that is
to $e_j(v)^{g(j)}$ for every direction `j`. There are no other edges. -/
def inputGraph (t : Charge n) : SimpleGraph (Atom n ⊕ GadgetVertex t) where
  Adj u w := match u, w with
    | .inl a, .inr x => a ∈ nbhd x.1.1 x.1.2
    | .inr x, .inl a => a ∈ nbhd x.1.1 x.1.2
    | _, _ => False
  symm := ⟨fun u w h => by cases u <;> cases w <;> exact h⟩
  loopless := ⟨fun u h => by cases u <;> exact h⟩

/-- Decidability of the adjacency, as a named instance. -/
instance inputGraph.instDecidableRel (t : Charge n) : DecidableRel (inputGraph t).Adj :=
  fun u w => match u, w with
    | .inl a, .inr x => inferInstanceAs (Decidable (a ∈ nbhd x.1.1 x.1.2))
    | .inr x, .inl a => inferInstanceAs (Decidable (a ∈ nbhd x.1.1 x.1.2))
    | .inl _, .inl _ => isFalse id
    | .inr _, .inr _ => isFalse id

/-- An atom and a gadget vertex are adjacent iff the atom is in the gadget's neighbourhood. -/
theorem inputGraph_adj_inl_inr (t : Charge n) (a : Atom n) (x : GadgetVertex t) :
    (inputGraph t).Adj (.inl a) (.inr x) ↔ a ∈ nbhd x.1.1 x.1.2 := by
  sorry

/-- Two atoms are never adjacent. -/
theorem inputGraph_not_adj_inl_inl (t : Charge n) (a b : Atom n) :
    ¬ (inputGraph t).Adj (.inl a) (.inl b) := by
  sorry

/-- Two gadget vertices are never adjacent. -/
theorem inputGraph_not_adj_inr_inr (t : Charge n) (x y : GadgetVertex t) :
    ¬ (inputGraph t).Adj (.inr x) (.inr y) := by
  sorry

/-- The neighbourhoods of the gadget vertices of $G^t$ are exactly the sets of `input t`, the
structure on which the library's earlier statements are made. -/
theorem input_eq_image_nbhd (t : Charge n) :
    input t = univ.image fun x : GadgetVertex t => nbhd x.1.1 x.1.2 := by
  sorry

/-- A gadget vertex has degree $n$. -/
theorem degree_inr (t : Charge n) (x : GadgetVertex t) : (inputGraph t).degree (.inr x) = n := by
  sorry

/-- An atom has degree $2^{n-1}$ ($n \ge 2$): $2^{n-2}$ gadget vertices at each end of its
edge. -/
theorem degree_inl (hn : 2 ≤ n) (t : Charge n) (a : Atom n) :
    (inputGraph t).degree (.inl a) = 2 ^ (n - 1) := by
  sorry

/-- **The bridge** ($n \ge 3$). Every automorphism `γ` of the bare graph $G^t$ maps atoms to
atoms and gadget vertices to gadget vertices (their degrees $2^{n-1}$ and $n$ differ). Its
restriction `φ` to the atoms is a bijection that maps the set `input t` of gadget
neighbourhoods onto itself, which is the notion of automorphism used in `Aut.lean` and
`Entries.lean`. -/
theorem exists_atomEquiv_of_inputGraph_aut (hn : 3 ≤ n) (t : Charge n)
    (γ : inputGraph t ≃g inputGraph t) :
    ∃ φ : Atom n ≃ Atom n, (∀ a, γ (.inl a) = .inl (φ a)) ∧
      (∀ x : GadgetVertex t, ∃ y : GadgetVertex t, γ (.inr x) = .inr y) ∧
      (input t).image (fun X => X.image φ) = input t := by
  sorry

/-- **Invariance of the table under every automorphism of the input graph** ($n \ge 3$).

*What it says.* Take any charge `t` and any automorphism `γ` of the bare, uncoloured input graph
$G^t$ (`inputGraph t`: atoms and gadget vertices, joined as in `STATE.md` E1, nothing else).
Then:
* `γ` maps atoms to atoms; `φ` is the bijection of the atoms it induces;
* there is a permutation `σ` of the subcubes of $Q_n$ that preserves dimension, such that `φ`,
  acting on tuples and entries elementwise (`PointTy.map φ`), maps the entry $\nu_C$ onto the
  entry $\nu_{\sigma C}$ for every subcube `C` (written `entryAux t d C` with `d = dim C`). So
  the table, as a family indexed by subcubes, is mapped onto itself;
* the top entry $\nu_V$ is mapped onto itself. The output of the procedure is "$\nu_V$ is
  non-empty" (`accepts`, `accepts_iff`), so the output object is unchanged.

*What it does not say.* It is a statement about the objects of note A-04, defined in Lean from
cube coordinates and labellings. It does not formalize a choiceless (CPT/BGS) program that
computes them from the bare graph, nor any bound on the number of steps, of activated objects or
of transitive closures. Invariance is a necessary condition for objects activated by such a
program, not a construction of the program. It says nothing for $n \le 2$. -/
theorem inputGraph_aut_table_invariant (hn : 3 ≤ n) (t : Charge n)
    (γ : inputGraph t ≃g inputGraph t) :
    ∃ (φ : Atom n ≃ Atom n) (σ : Subcube n ≃ Subcube n),
      (∀ a, γ (.inl a) = .inl (φ a)) ∧
      (∀ C, (σ C).dim = C.dim) ∧
      (∀ (d : ℕ) (C : Subcube n), C.dim = d →
        (entryAux t d C).image (fun τ => τ.image (PointTy.map φ d)) = entryAux t d (σ C)) ∧
      (entryAux t n (Subcube.top n)).image (fun τ => τ.image (PointTy.map φ n)) =
        entryAux t n (Subcube.top n) := by
  sorry

end ComplexityTrails.CFI.Hypercube

/-! ## Axiom audit -/

#print axioms ComplexityTrails.CFI.Hypercube.input_eq_image_nbhd
#print axioms ComplexityTrails.CFI.Hypercube.degree_inr
#print axioms ComplexityTrails.CFI.Hypercube.degree_inl
#print axioms ComplexityTrails.CFI.Hypercube.exists_atomEquiv_of_inputGraph_aut
#print axioms ComplexityTrails.CFI.Hypercube.inputGraph_aut_table_invariant
