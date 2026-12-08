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
  table onto itself: each entry goes to the entry of a subcube of the same dimension. Its last
  clause, that the top entry $\nu_V$ is fixed, is trivial (Lemma B: $\nu_V$ is $\{\emptyset\}$
  or $\emptyset$) and adds nothing about automorphisms.

## References

`STATE.md` item E1 (the CFI graph, convention of this repository). Note
`notes/a/A-04-hypercube-dp.md` of Team A, part 1 ("Input", "Automorphisms"), read in full.
Audit `ledger/2026-12-07-L-07-auditor-1.md`, item 6 (the degree argument) and item 8 (the
composition), read in full.

## Status

Issue L-08. Statements written first (`notes/l/L-08-statements.md`), then proved; no `sorry`.
The 8 statements are reviewed and the build is audited: `ledger/2026-12-07-L-08-auditor-1.md`,
pass. Its defect of reading, S1, was corrected in the docstrings in a later run of L-08
(`ledger/2026-12-07-L-08-formalizer-2.md`). Auxiliary lemmas in the namespace `GraphAux` were
added at the proof stage of L-08 and are not part of the statements.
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
    (inputGraph t).Adj (.inl a) (.inr x) ↔ a ∈ nbhd x.1.1 x.1.2 :=
  Iff.rfl

/-- Two atoms are never adjacent. -/
theorem inputGraph_not_adj_inl_inl (t : Charge n) (a b : Atom n) :
    ¬ (inputGraph t).Adj (.inl a) (.inl b) :=
  id

/-- Two gadget vertices are never adjacent. -/
theorem inputGraph_not_adj_inr_inr (t : Charge n) (x y : GadgetVertex t) :
    ¬ (inputGraph t).Adj (.inr x) (.inr y) :=
  id

/-! ### Auxiliary lemmas, added at the proof stage of L-08 -/

namespace GraphAux

/-- Added at the proof stage of L-08. -/
theorem inputGraph_adj_inr_inl (t : Charge n) (a : Atom n) (x : GadgetVertex t) :
    (inputGraph t).Adj (.inr x) (.inl a) ↔ a ∈ nbhd x.1.1 x.1.2 :=
  Iff.rfl

/-- Added at the proof stage of L-08. -/
theorem card_nbhd (v : Vertex n) (g : Fin n → ZMod 2) : (nbhd v g).card = n := by
  unfold nbhd
  rw [Finset.card_image_of_injective, Finset.card_univ, Fintype.card_fin]
  intro j k h
  exact congrArg (fun p : Atom n => p.1.dir) h

/-- Added at the proof stage of L-08. -/
theorem mem_star_iff {v : Vertex n} {e : Edge n} : e ∈ star v ↔ v = e.low ∨ v = e.high := by
  constructor
  · intro h
    by_cases hv : e.low = v
    · exact Or.inl hv.symm
    · exact Or.inr (AutAux.eq_add_unit_of_mem_star (AutAux.mem_star_low e) h hv)
  · rintro (rfl | rfl)
    · exact AutAux.mem_star_low e
    · refine AutAux.mem_star.2 ⟨e.dir, ?_⟩
      rw [Edge.high, Edge.mk_add_unit, Edge.mk_dir_low]

/-- Added at the proof stage of L-08. -/
theorem mem_nbhd_iff (v : Vertex n) (g : Fin n → ZMod 2) (a : Atom n) :
    a ∈ nbhd v g ↔ a.1 ∈ star v ∧ g a.1.dir = a.2 := by
  rw [AutAux.mem_nbhd]
  constructor
  · rintro ⟨j, rfl⟩
    exact ⟨AutAux.mk_mem_star j v, rfl⟩
  · rintro ⟨h1, h2⟩
    exact ⟨a.1.dir, by rw [AutAux.mk_dir_of_mem_star h1, h2]⟩

/-- The vectors with a given coordinate and a given sum number $2^{n-2}$ ($n \ge 2$). Added at
the proof stage of L-08. -/
theorem card_filter_coord_sum (hn : 2 ≤ n) (j : Fin n) (b s : ZMod 2) :
    (univ.filter fun g : Fin n → ZMod 2 => g j = b ∧ ∑ i, g i = s).card = 2 ^ (n - 2) := by
  obtain ⟨k, hkj⟩ : ∃ k : Fin n, k ≠ j := by
    obtain ⟨l, hl, -⟩ := AutAux.exists_ne_ne (n := n + 1) (by omega) ⟨0, by omega⟩ ⟨0, by omega⟩
    by_cases h0 : j = ⟨0, by omega⟩
    · exact ⟨⟨1, by omega⟩, fun h => by rw [h0] at h; simp at h⟩
    · exact ⟨⟨0, by omega⟩, fun h => h0 h.symm⟩
  have h1 := card_filter_eq_half (univ : Finset (Fin n → ZMod 2)) (fun g => g j)
    (fun g => g + unit j) (fun _ _ => Finset.mem_univ _)
    (fun g => Edge.add_unit_add_unit g j) (fun g => by simp [unit]) b
  have h2 := card_filter_eq_half (univ.filter fun g : Fin n → ZMod 2 => g j = b)
    (fun g => ∑ i, g i) (fun g => g + unit k)
    (fun g hg => by
      rw [Finset.mem_filter] at hg ⊢
      exact ⟨Finset.mem_univ _, by simp [unit, Ne.symm hkj, hg.2]⟩)
    (fun g => Edge.add_unit_add_unit g k)
    (fun g => by simp only [Pi.add_apply, Finset.sum_add_distrib, unit]; simp) s
  rw [Finset.filter_filter] at h2
  rw [Finset.card_univ, Fintype.card_fun, ZMod.card, Fintype.card_fin] at h1
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 2 := ⟨n - 2, by omega⟩
  simp only [Nat.add_sub_cancel, pow_succ] at h1 ⊢
  omega

/-- Added at the proof stage of L-08. -/
theorem lt_two_pow_pred (hn : 3 ≤ n) : n < 2 ^ (n - 1) := by
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 3 := ⟨n - 3, by omega⟩
  have := Nat.lt_two_pow_self (n := m)
  rw [show m + 3 - 1 = m + 2 by omega, pow_add]
  omega

/-- The dimension of the whole cube. Added at the proof stage of L-08. -/
theorem dim_top (n : ℕ) : (Subcube.top n).dim = n := by
  simp [Subcube.dim, Subcube.top]

/-- A cube automorphism fixes the whole cube. Added at the proof stage of L-08 (as in
`checks/audit_L-07_compose.lean`). -/
theorem subcube_top (π : CubeAut n) : π.subcube (Subcube.top n) = Subcube.top n := by
  apply Subcube.ext'
  · simp [CubeAut.subcube, Subcube.top]
  · funext k
    simp [CubeAut.subcube, Subcube.top]

end GraphAux

/-- The neighbourhoods of the gadget vertices of $G^t$ are exactly the sets of `input t`, the
structure on which the library's earlier statements are made. -/
theorem input_eq_image_nbhd (t : Charge n) :
    input t = univ.image fun x : GadgetVertex t => nbhd x.1.1 x.1.2 := by
  ext X
  rw [AutAux.mem_input, Finset.mem_image]
  constructor
  · rintro ⟨v, g, hg, rfl⟩
    exact ⟨⟨(v, g), hg⟩, Finset.mem_univ _, rfl⟩
  · rintro ⟨⟨⟨v, g⟩, hg⟩, -, rfl⟩
    exact ⟨v, g, hg, rfl⟩

/-- A gadget vertex has degree $n$. -/
theorem degree_inr (t : Charge n) (x : GadgetVertex t) : (inputGraph t).degree (.inr x) = n := by
  rw [← SimpleGraph.card_neighborFinset_eq_degree]
  have h : (inputGraph t).neighborFinset (.inr x) =
      (nbhd x.1.1 x.1.2).map Function.Embedding.inl := by
    ext w
    rw [SimpleGraph.mem_neighborFinset]
    cases w with
    | inl a => simp [GraphAux.inputGraph_adj_inr_inl]
    | inr y => simp [inputGraph_not_adj_inr_inr]
  rw [h, Finset.card_map, GraphAux.card_nbhd]

/-- An atom has degree $2^{n-1}$ ($n \ge 2$): $2^{n-2}$ gadget vertices at each end of its
edge. -/
theorem degree_inl (hn : 2 ≤ n) (t : Charge n) (a : Atom n) :
    (inputGraph t).degree (.inl a) = 2 ^ (n - 1) := by
  rw [← SimpleGraph.card_neighborFinset_eq_degree]
  have h : (inputGraph t).neighborFinset (.inl a) =
      (univ.filter fun x : GadgetVertex t => a ∈ nbhd x.1.1 x.1.2).map
        Function.Embedding.inr := by
    ext w
    rw [SimpleGraph.mem_neighborFinset]
    cases w with
    | inl b => simp [inputGraph_not_adj_inl_inl]
    | inr y => simp [inputGraph_adj_inl_inr]
  rw [h, Finset.card_map]
  let S : Vertex n → Finset (Fin n → ZMod 2) := fun v =>
    univ.filter fun g => g a.1.dir = a.2 ∧ ∑ i, g i = t v
  have hpairs : (univ.filter fun x : GadgetVertex t => a ∈ nbhd x.1.1 x.1.2).map
      (Function.Embedding.subtype _) =
      ({a.1.low} ×ˢ S a.1.low) ∪ ({a.1.high} ×ˢ S a.1.high) := by
    ext ⟨v, g⟩
    rw [Finset.mem_map, Finset.mem_union, Finset.mem_product, Finset.mem_product]
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_singleton, S]
    constructor
    · rintro ⟨⟨⟨v', g'⟩, hs⟩, hm, he⟩
      simp only [Function.Embedding.coe_subtype, Prod.mk.injEq] at he
      obtain ⟨rfl, rfl⟩ := he
      rw [GraphAux.mem_nbhd_iff, GraphAux.mem_star_iff] at hm
      obtain ⟨hv, hg⟩ := hm
      rcases hv with rfl | rfl
      · exact Or.inl ⟨rfl, hg, hs⟩
      · exact Or.inr ⟨rfl, hg, hs⟩
    · rintro (⟨rfl, hg, hs⟩ | ⟨rfl, hg, hs⟩)
      · refine ⟨⟨(_, g), hs⟩, ?_, rfl⟩
        rw [GraphAux.mem_nbhd_iff, GraphAux.mem_star_iff]
        exact ⟨Or.inl rfl, hg⟩
      · refine ⟨⟨(_, g), hs⟩, ?_, rfl⟩
        rw [GraphAux.mem_nbhd_iff, GraphAux.mem_star_iff]
        exact ⟨Or.inr rfl, hg⟩
  have hdisj : Disjoint ({a.1.low} ×ˢ S a.1.low) ({a.1.high} ×ˢ S a.1.high) := by
    rw [Finset.disjoint_left]
    rintro ⟨v, g⟩ h1 h2
    simp only [Finset.mem_product, Finset.mem_singleton] at h1 h2
    exact AutAux.ne_add_unit a.1.low a.1.dir (h1.1.symm.trans h2.1)
  rw [← Finset.card_map (Function.Embedding.subtype _), hpairs,
    Finset.card_union_of_disjoint hdisj, Finset.card_product, Finset.card_product,
    Finset.card_singleton, Finset.card_singleton,
    GraphAux.card_filter_coord_sum hn, GraphAux.card_filter_coord_sum hn]
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 2 := ⟨n - 2, by omega⟩
  simp only [Nat.add_sub_cancel, show m + 2 - 1 = m + 1 by omega, pow_succ]
  ring

namespace GraphAux

/-- An automorphism maps atoms to atoms ($n \ge 3$). Added at the proof stage of L-08. -/
theorem aut_inl (hn : 3 ≤ n) {t : Charge n} (γ : inputGraph t ≃g inputGraph t) (a : Atom n) :
    ∃ b, γ (.inl a) = .inl b := by
  rcases h : γ (.inl a) with b | y
  · exact ⟨b, rfl⟩
  · exfalso
    have hd := SimpleGraph.Iso.degree_eq γ (.inl a)
    rw [h, degree_inr, degree_inl (by omega)] at hd
    exact absurd hd (Nat.ne_of_lt (lt_two_pow_pred hn))

/-- An automorphism maps gadget vertices to gadget vertices ($n \ge 3$). Added at the proof
stage of L-08. -/
theorem aut_inr (hn : 3 ≤ n) {t : Charge n} (γ : inputGraph t ≃g inputGraph t)
    (x : GadgetVertex t) : ∃ y, γ (.inr x) = .inr y := by
  rcases h : γ (.inr x) with b | y
  · exfalso
    have hd := SimpleGraph.Iso.degree_eq γ (.inr x)
    rw [h, degree_inr, degree_inl (by omega)] at hd
    exact absurd hd.symm (Nat.ne_of_lt (lt_two_pow_pred hn))
  · exact ⟨y, rfl⟩

end GraphAux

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
  choose f hf using GraphAux.aut_inl hn γ
  choose f' hf' using GraphAux.aut_inl hn γ.symm
  have hl : ∀ a, f' (f a) = a := by
    intro a
    apply Sum.inl_injective
    rw [← hf', ← hf, RelIso.symm_apply_apply]
  have hr : ∀ a, f (f' a) = a := by
    intro a
    apply Sum.inl_injective
    rw [← hf, ← hf', RelIso.apply_symm_apply]
  let φ : Atom n ≃ Atom n := ⟨f, f', hl, hr⟩
  have hφ : ∀ a, φ a = f a := fun _ => rfl
  have hnb : ∀ x : GadgetVertex t, ∃ y : GadgetVertex t, γ (.inr x) = .inr y ∧
      (nbhd x.1.1 x.1.2).image φ = nbhd y.1.1 y.1.2 := by
    intro x
    obtain ⟨y, hy⟩ := GraphAux.aut_inr hn γ x
    refine ⟨y, hy, ?_⟩
    have key : ∀ a, a ∈ nbhd x.1.1 x.1.2 ↔ φ a ∈ nbhd y.1.1 y.1.2 := by
      intro a
      rw [← inputGraph_adj_inl_inr t a x, ← inputGraph_adj_inl_inr t (φ a) y,
        ← SimpleGraph.Iso.map_adj_iff γ, hy, hf, hφ]
    ext a'
    rw [Finset.mem_image]
    constructor
    · rintro ⟨a, ha, rfl⟩
      exact (key a).1 ha
    · intro ha'
      refine ⟨φ.symm a', (key _).2 ?_, φ.apply_symm_apply a'⟩
      rw [φ.apply_symm_apply]
      exact ha'
  refine ⟨φ, fun a => (hf a).trans (congrArg Sum.inl (hφ a).symm),
    fun x => (hnb x).imp fun _ h => h.1, ?_⟩
  have hsub : (input t).image (fun X => X.image φ) ⊆ input t := by
    intro X hX
    rw [Finset.mem_image] at hX
    obtain ⟨Y, hY, rfl⟩ := hX
    rw [input_eq_image_nbhd, Finset.mem_image] at hY
    obtain ⟨x, -, rfl⟩ := hY
    obtain ⟨y, -, hy⟩ := hnb x
    rw [hy, input_eq_image_nbhd]
    exact Finset.mem_image_of_mem _ (Finset.mem_univ y)
  exact Finset.eq_of_subset_of_card_le hsub
    (Finset.card_image_of_injective _ (Finset.image_injective φ.injective)).ge

/-- **Invariance of the table under every automorphism of the input graph** ($n \ge 3$).

*What it says.* Take any charge `t` and any automorphism `γ` of the bare, uncoloured input graph
$G^t$ (`inputGraph t`: atoms and gadget vertices, joined as in `STATE.md` E1, nothing else).
* `γ` maps atoms to atoms. `φ` is the bijection of the atoms it induces: the restriction of `γ`.
* **The content is the table clause.** There is a permutation `σ` of the subcubes of $Q_n$ that
  preserves dimension, such that `φ`, acting elementwise on points, tuples and entries
  (`PointTy.map φ`), maps the entry $\nu_C$ onto the entry $\nu_{\sigma C}$ for every subcube `C`
  (written `entryAux t d C` with `d = dim C`). So every entry goes to the entry of a subcube of
  the same dimension, and the table, as a family indexed by subcubes, is mapped onto itself.
* The last clause, "$\nu_V$ is mapped onto itself", is **trivial** and is not part of the
  content. It holds for every map of the atoms and every `n`, because by Lemma B (`entry_top`)
  the top entry $\nu_V$ is $\{\emptyset\}$ or $\emptyset$.

*What a reader may claim.* For $n \ge 3$ and every charge, the whole table of note A-04 is
invariant under every automorphism of the bare input graph, and its read-out decides the parity
of the total charge (`accepts_iff`). The entries are defined in Lean from cube coordinates and
labellings.

*What stays outside.*
* The choiceless (CPT/BGS) program in the model that would compute the table from the bare graph.
* Its bounds: steps, activated objects, transitive closures.
* Definability itself: invariance is necessary for it, not sufficient.
* Anything for $n \le 2$.
* That `σ` is the action of the cube part of `γ`. The statement does not say so; the proof
  builds `σ` that way. -/
theorem inputGraph_aut_table_invariant (hn : 3 ≤ n) (t : Charge n)
    (γ : inputGraph t ≃g inputGraph t) :
    ∃ (φ : Atom n ≃ Atom n) (σ : Subcube n ≃ Subcube n),
      (∀ a, γ (.inl a) = .inl (φ a)) ∧
      (∀ C, (σ C).dim = C.dim) ∧
      (∀ (d : ℕ) (C : Subcube n), C.dim = d →
        (entryAux t d C).image (fun τ => τ.image (PointTy.map φ d)) = entryAux t d (σ C)) ∧
      (entryAux t n (Subcube.top n)).image (fun τ => τ.image (PointTy.map φ n)) =
        entryAux t n (Subcube.top n) := by
  obtain ⟨φ, hφa, -, hφ⟩ := exists_atomEquiv_of_inputGraph_aut hn t γ
  obtain ⟨π, F, hφeq, hφt⟩ := exists_eq_flipAtom_comp_cubeAut hn t φ hφ
  have hfam : ∀ (d : ℕ) (C : Subcube n), C.dim = d →
      (entryAux t d C).image (fun τ => τ.image (PointTy.map φ d)) =
        entryAux t d (π.subcube C) := by
    intro d C hd
    rw [hφeq]
    exact entry_family_invariant π F t hφt d C hd
  refine ⟨φ, Equiv.ofBijective _ π.bijective_subcube, hφa, fun C => π.dim_subcube C, hfam, ?_⟩
  rw [hfam n _ (GraphAux.dim_top n), GraphAux.subcube_top]

end ComplexityTrails.CFI.Hypercube

/-! ## Axiom audit -/

#print axioms ComplexityTrails.CFI.Hypercube.input_eq_image_nbhd
#print axioms ComplexityTrails.CFI.Hypercube.degree_inr
#print axioms ComplexityTrails.CFI.Hypercube.degree_inl
#print axioms ComplexityTrails.CFI.Hypercube.exists_atomEquiv_of_inputGraph_aut
#print axioms ComplexityTrails.CFI.Hypercube.inputGraph_aut_table_invariant
