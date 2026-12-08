/-
Issue L-07. Released under the Apache License 2.0; see `lean/LICENSE`.
-/
module

public import ComplexityTrails.CFI.Hypercube.Objects
public import Mathlib.Combinatorics.SimpleGraph.Maps

/-!
# Automorphisms of $Q_n$ and of the input

Every declaration of this file was added at stage L-07, the proof of the last open statement
of L-06. None of them was part of the statement review of L-06.

(a) Every automorphism of the hypercube graph $Q_n$ is a cube automorphism
$x \mapsto a + x \circ \sigma^{-1}$. With `CubeAut.adj_vertex_iff` and
`CubeAut.bijective_vertex`: the automorphisms of $Q_n$ are exactly these maps. The group
structure $\mathbb F_2^n \rtimes \mathrm{Sym}_n$ is not stated.

(b) For $n \ge 3$, every bijection $\varphi$ of the atoms that maps the input for `t` onto itself
is $\rho_F \circ \hat\pi$ with $\partial F = t + \pi t$.

## Main statements

* `CubeAut.exists_vertex_eq_of_adj`: an injective map of the vertices that preserves adjacency
  is the action of a cube automorphism.
* `CubeAut.exists_vertex_eq_of_iso`: every graph automorphism of `cubeGraph n` is the action of
  a cube automorphism (part (a)).
* `CubeAut.bijective_subcube`: the action on subcubes is a bijection.
* `input_aut_eq_flipAtom_comp_cubeAut` (part (b)): the statement of the reviewed theorem
  `exists_eq_flipAtom_comp_cubeAut` of `Entries.lean`, which is proved from it.

## Proof of (a)

Let $\psi$ preserve adjacency and be injective. Put $\psi'(x) = \psi(x) - \psi(0)$. Then
$\psi'(e_j) = e_{\sigma j}$ for a permutation $\sigma$, and $\psi'(x) = x\circ\sigma^{-1}$ by
strong induction on the Hamming weight of $x$. For weight at least $2$ take $i \ne j$ in the
support of $x$. The vertices $x+e_i$, $x+e_j$, $x+e_i+e_j$ have smaller weight. The common
neighbours of $u+e_p$ and $u+e_q$, $p \ne q$, are $u$ and $u+e_p+e_q$ only
(`AutAux.unit_add_unit_eq_cases`). Injectivity excludes the second.

## Proof of (b)

* Two atoms *co-occur* if some set of the input contains both. For $n \ge 3$: $a$, $c$
  co-occur iff $a = c$, or their edges are distinct and share an end (`AutAux.cooccur_iff`).
  A third direction is needed to fix the parity of the gadget.
* $\varphi$ preserves co-occurrence in both directions (`AutAux.cooccur_map`).
* Two distinct atoms lie on the same edge iff they co-occur with the same atoms, apart from
  themselves. `AutAux.fst_eq_of_twin` is the direction "only if same edge"; the other direction
  is read off `AutAux.cooccur_iff` in the proof of `AutAux.fst_map_eq`. So $\varphi$ maps the two atoms of an edge to the two
  atoms of one edge (`AutAux.fst_map_eq`). This gives a bijection $\varepsilon$ of the edges,
  and $\varphi(e^b) = \varepsilon(e)^{b + c(e)}$.
* $\varphi$ maps the gadget neighbourhoods at $v$ to neighbourhoods at one vertex
  $\psi(v)$; so $\varepsilon$ maps the star of $v$ onto the star of $\psi(v)$. $\psi$ is
  injective and preserves adjacency, so $\psi = \pi$ for a cube automorphism, by (a); and
  $\varepsilon = \pi$ on edges.
* $F$ is $c$ transported along $\pi$. The charge condition follows from
  `image_cubeAut_input`, `image_flipAtom_input` and the injectivity of `input` in the charge.

## Implementation notes

mathlib (tag `v4.36.0`) has no hypercube graph and no theorem on its automorphisms; the word
"hypercube" occurs there only in docstrings (Coxeter matrix $B_n$, Hales-Jewett, shadows). The
library had only the inclusion of cube automorphisms (`CubeAut.adj_vertex_iff`).

## References

Note `notes/a/A-04-hypercube-dp.md` of Team A, part 1 ("Automorphisms"), read in full. The
argument of (b) follows Proposition 1.11 of note `notes/t/T-04-twist-note.md` of Team T
(statement and proof read): there the fibre partition is given; here, for the input over $Q_n$
with $n \ge 3$, the partition into edges is recovered from the input.

## Status

Issue L-07. Proofs complete, no `sorry`. Audited: `ledger/2026-12-07-L-07-auditor-1.md`,
pass; checked again, unchanged, in the audit of L-08. Its declarations are auxiliary to the
reviewed statements and had no statement review. Statuses are recorded in `ledger/`.
-/

@[expose] public section

namespace ComplexityTrails.CFI.Hypercube

open Finset

variable {n : ℕ}

/-! ### Auxiliary lemmas, added at stage L-07 -/

namespace AutAux

/-- Added at stage L-07. -/
theorem zmod2_cases (a : ZMod 2) : a = 0 ∨ a = 1 := by
  revert a; decide

/-- Added at stage L-07. -/
theorem zmod2_eq_one_of_ne_zero {a : ZMod 2} (h : a ≠ 0) : a = 1 := by
  revert a; decide

/-- Added at stage L-07. -/
theorem zmod2_eq_add_one_of_ne {a b : ZMod 2} (h : a ≠ b) : a = b + 1 := by
  revert a b; decide

/-- Added at stage L-07. -/
theorem zmod2_add_one_ne (a : ZMod 2) : a + 1 ≠ a := by
  revert a; decide

/-- Added at stage L-07. -/
theorem unit_apply (j k : Fin n) : unit j k = if k = j then 1 else 0 := by
  simp [unit, Pi.single_apply]

/-- A vertex differs from its neighbour in direction `j`. Added at stage L-07. -/
theorem ne_add_unit (x : Vertex n) (j : Fin n) : x ≠ x + unit j := by
  intro h
  have := congrFun h j
  simp only [Pi.add_apply, unit, Pi.single_eq_same] at this
  exact absurd this (by revert this; generalize x j = a; revert a; decide)

/-- Given three directions, one avoids two given ones. Added at stage L-07. -/
theorem exists_ne_ne (hn : 3 ≤ n) (j k : Fin n) : ∃ l : Fin n, l ≠ j ∧ l ≠ k := by
  have hcard : 1 < ((univ : Finset (Fin n)).erase j).card := by
    rw [Finset.card_erase_of_mem (mem_univ _), card_univ, Fintype.card_fin]
    omega
  obtain ⟨l, hl, hlk⟩ := Finset.exists_mem_ne hcard k
  exact ⟨l, Finset.ne_of_mem_erase hl, hlk⟩

/-- Added at stage L-07. -/
theorem mem_star {v : Vertex n} {e : Edge n} : e ∈ star v ↔ ∃ j, Edge.mk j v = e := by
  simp [star]

/-- Added at stage L-07. -/
theorem mk_mem_star (j : Fin n) (v : Vertex n) : Edge.mk j v ∈ star v :=
  mem_star.2 ⟨j, rfl⟩

/-- Added at stage L-07. -/
theorem mk_mem_star_add_unit (j : Fin n) (v : Vertex n) : Edge.mk j v ∈ star (v + unit j) :=
  mem_star.2 ⟨j, Edge.mk_add_unit j v⟩

/-- Added at stage L-07. -/
theorem mem_star_low (e : Edge n) : e ∈ star e.low :=
  mem_star.2 ⟨e.dir, Edge.mk_dir_low e⟩

/-- Added at stage L-07. -/
theorem mk_dir_of_mem_star {v : Vertex n} {e : Edge n} (h : e ∈ star v) :
    Edge.mk e.dir v = e := by
  obtain ⟨j, rfl⟩ := mem_star.1 h
  rfl

/-- Two different vertices that agree outside `j` differ by $e_j$. Added at stage L-07. -/
theorem eq_add_unit_of_eq_off {x y : Vertex n} {j : Fin n} (h : ∀ k, k ≠ j → x k = y k)
    (hne : x ≠ y) : y = x + unit j := by
  funext k
  by_cases hk : k = j
  · subst hk
    have hxy : x k ≠ y k := by
      intro hk'
      apply hne
      funext i
      by_cases hi : i = k
      · rw [hi]; exact hk'
      · exact h i hi
    simp only [Pi.add_apply, unit, Pi.single_eq_same]
    exact zmod2_eq_add_one_of_ne (Ne.symm hxy)
  · simp [unit, hk, h k hk]

/-- The two ends of an edge. Added at stage L-07. -/
theorem eq_add_unit_of_mem_star {x y : Vertex n} {e : Edge n} (hx : e ∈ star x)
    (hy : e ∈ star y) (hne : x ≠ y) : y = x + unit e.dir := by
  have h := (mk_dir_of_mem_star hx).trans (mk_dir_of_mem_star hy).symm
  exact eq_add_unit_of_eq_off (Edge.mk_eq_mk_iff.1 h) hne

/-- Two different vertices have at most one common edge. Added at stage L-07. -/
theorem eq_of_mem_star_of_mem_star {x y : Vertex n} {e e' : Edge n} (hne : x ≠ y)
    (hx : e ∈ star x) (hy : e ∈ star y) (hx' : e' ∈ star x) (hy' : e' ∈ star y) : e = e' := by
  have h1 := eq_add_unit_of_mem_star hx hy hne
  have h2 := eq_add_unit_of_mem_star hx' hy' hne
  have hd : e.dir = e'.dir := Edge.unit_injective (add_left_cancel (h1.symm.trans h2))
  rw [← mk_dir_of_mem_star hx, ← mk_dir_of_mem_star hx', hd]

/-- Adjacency in $Q_n$: $y = x + e_j$ for some `j`. Added at stage L-07. -/
theorem adj_iff {x y : Vertex n} : (cubeGraph n).Adj x y ↔ ∃ j, y = x + unit j := by
  constructor
  · intro h
    have hm : s(x, y) ∈ (cubeGraph n).edgeSet := h
    rw [← Edge.range_toSym2] at hm
    obtain ⟨e, he⟩ := hm
    simp only [Edge.toSym2, Edge.high, Sym2.eq_iff] at he
    rcases he with ⟨rfl, rfl⟩ | ⟨rfl, rfl⟩
    · exact ⟨e.dir, rfl⟩
    · exact ⟨e.dir, (Edge.add_unit_add_unit _ _).symm⟩
  · rintro ⟨j, rfl⟩
    exact Edge.hammingDist_add_unit x j

/-- For $n \ge 2$ a vertex is determined by its star. Added at stage L-07. -/
theorem star_injective (hn : 2 ≤ n) : Function.Injective (star (n := n)) := by
  intro x y h
  by_contra hne
  have h0 : Edge.mk ⟨0, by omega⟩ x ∈ star y := h ▸ mk_mem_star _ x
  have h1 : Edge.mk ⟨1, by omega⟩ x ∈ star y := h ▸ mk_mem_star _ x
  have e0 := eq_add_unit_of_mem_star (mk_mem_star _ x) h0 hne
  have e1 := eq_add_unit_of_mem_star (mk_mem_star _ x) h1 hne
  have := Edge.unit_injective (add_left_cancel (e0.symm.trans e1))
  simp [Edge.dir, Edge.mk] at this

/-! ### Part (a): automorphisms of $Q_n$ -/

/-- Added at stage L-07. -/
theorem hammingNorm_add_unit {x : Vertex n} {i : Fin n} (hi : x i ≠ 0) :
    hammingNorm (x + unit i) + 1 = hammingNorm x := by
  unfold hammingNorm
  have hs : (univ.filter fun k => (x + unit i) k ≠ 0) =
      (univ.filter fun k => x k ≠ 0).erase i := by
    ext k
    simp only [mem_filter, mem_univ, true_and, mem_erase, Pi.add_apply]
    by_cases hk : k = i
    · subst hk
      rw [zmod2_eq_one_of_ne_zero hi]
      simp only [unit, Pi.single_eq_same, ne_eq, not_true_eq_false, false_and, iff_false,
        not_not]
      decide
    · simp [unit, hk]
  rw [hs, Finset.card_erase_add_one (by simpa using hi)]

/-- Added at stage L-07. -/
theorem eq_unit_of_hammingNorm_eq_one {x : Vertex n} (h : hammingNorm x = 1) :
    ∃ j, x = unit j := by
  unfold hammingNorm at h
  obtain ⟨j, hj⟩ := Finset.card_eq_one.1 h
  refine ⟨j, funext fun k => ?_⟩
  have hk := congrArg (fun s => k ∈ s) hj
  simp only [mem_filter, mem_univ, true_and, mem_singleton, eq_iff_iff] at hk
  by_cases hkj : k = j
  · subst hkj
    simp [unit, zmod2_eq_one_of_ne_zero (hk.2 rfl)]
  · have : x k = 0 := by
      by_contra h'
      exact hkj (hk.1 h')
    simp [unit, hkj, this]

/-- Added at stage L-07. -/
theorem exists_two_of_two_le_hammingNorm {x : Vertex n} (h : 2 ≤ hammingNorm x) :
    ∃ i j, i ≠ j ∧ x i ≠ 0 ∧ x j ≠ 0 := by
  unfold hammingNorm at h
  obtain ⟨i, hi, j, hj, hij⟩ := Finset.one_lt_card.1 h
  simp only [mem_filter, mem_univ, true_and] at hi hj
  exact ⟨i, j, hij, hi, hj⟩

/-- The common neighbours of $u + e_p$ and $u + e_q$, $p \ne q$: if
$u + e_p + e_{k_1} = u + e_q + e_{k_2}$ then $k_1 = p$ (the vertex is $u$) or $k_1 = q$ (the
vertex is $u + e_p + e_q$). Added at stage L-07. -/
theorem unit_add_unit_eq_cases {p q k₁ k₂ : Fin n} (hpq : p ≠ q)
    (h : unit p + unit k₁ = unit q + unit k₂) : k₁ = p ∨ k₁ = q := by
  rcases eq_or_ne k₁ p with h1 | h1
  · exact Or.inl h1
  rcases eq_or_ne k₁ q with h2 | h2
  · exact Or.inr h2
  exfalso
  have e1 := congrFun h p
  have e2 := congrFun h q
  by_cases hk : p = k₂
  · subst hk
    simp [unit_apply, Ne.symm hpq, Ne.symm h2] at e2
  · simp [unit_apply, Ne.symm h1, hpq, hk] at e1

/-- Part (a), normalised: an injective map with $\psi(0) = 0$ that maps every edge to an edge
is $x \mapsto x \circ \sigma^{-1}$. Added at stage L-07. -/
theorem exists_perm_of_map_add_unit (ψ : Vertex n → Vertex n) (hinj : Function.Injective ψ)
    (h0 : ψ 0 = 0) (hstep : ∀ x j, ∃ k, ψ (x + unit j) = ψ x + unit k) :
    ∃ σ : Equiv.Perm (Fin n), ∀ x, ψ x = fun k => x (σ.symm k) := by
  have hunit : ∀ j, ∃ k, ψ (unit j) = unit k := by
    intro j
    obtain ⟨k, hk⟩ := hstep 0 j
    exact ⟨k, by simpa [h0] using hk⟩
  choose s hs using hunit
  have hsinj : Function.Injective s := by
    intro j j' h
    apply Edge.unit_injective
    apply hinj
    rw [hs, hs, h]
  let σ : Equiv.Perm (Fin n) := Equiv.ofBijective s (Finite.injective_iff_bijective.1 hsinj)
  have hσ : ∀ j, σ j = s j := fun j => rfl
  obtain ⟨τ, hτ⟩ : ∃ τ : Vertex n → Vertex n, ∀ x, τ x = fun k => x (σ.symm k) :=
    ⟨_, fun _ => rfl⟩
  have hτadd : ∀ x y, τ (x + y) = τ x + τ y := by
    intro x y
    simp only [hτ]
    rfl
  have hτunit : ∀ j, τ (unit j) = unit (s j) := by
    intro j
    rw [hτ, ← hσ]
    funext k
    simp only [unit_apply, Equiv.symm_apply_eq]
  refine ⟨σ, fun x => ?_⟩
  rw [← hτ]
  suffices H : ∀ m, ∀ x, hammingNorm x = m → ψ x = τ x from H _ x rfl
  intro m
  refine Nat.strong_induction_on m ?_
  intro m ih x hx
  rcases Nat.lt_or_ge m 2 with hm | hm
  · obtain rfl | rfl : m = 0 ∨ m = 1 := by omega
    · rw [hammingNorm_eq_zero.1 hx, h0, hτ]
      rfl
    · obtain ⟨j, rfl⟩ := eq_unit_of_hammingNorm_eq_one hx
      rw [hs, hτunit]
  · obtain ⟨i, j, hij, hi, hj⟩ := exists_two_of_two_le_hammingNorm (hx ▸ hm)
    have hj' : (x + unit i) j ≠ 0 := by
      simpa [unit, Pi.single_apply, Ne.symm hij] using hj
    have hw1 := hammingNorm_add_unit hi
    have hw2 := hammingNorm_add_unit hj
    have hw3 := hammingNorm_add_unit hj'
    have e1 : ψ (x + unit i) = τ x + unit (s i) := by
      rw [ih _ (by omega) (x + unit i) rfl, hτadd, hτunit]
    have e2 : ψ (x + unit j) = τ x + unit (s j) := by
      rw [ih _ (by omega) (x + unit j) rfl, hτadd, hτunit]
    have e3 : ψ (x + unit i + unit j) = τ x + unit (s i) + unit (s j) := by
      rw [ih _ (by omega) (x + unit i + unit j) rfl, hτadd, hτadd, hτunit, hτunit]
    obtain ⟨k₁, hk₁⟩ := hstep x i
    obtain ⟨k₂, hk₂⟩ := hstep x j
    have f1 : ψ x = τ x + unit (s i) + unit k₁ := by
      rw [← e1, hk₁, Edge.add_unit_add_unit]
    have f2 : ψ x = τ x + unit (s j) + unit k₂ := by
      rw [← e2, hk₂, Edge.add_unit_add_unit]
    have hpq : s i ≠ s j := hsinj.ne hij
    have hu : unit (s i) + unit k₁ = unit (s j) + unit k₂ := by
      have := f1.symm.trans f2
      rw [add_assoc, add_assoc] at this
      exact add_left_cancel this
    rcases unit_add_unit_eq_cases hpq hu with hk | hk
    · rw [f1, hk, Edge.add_unit_add_unit]
    · exfalso
      have heq : ψ x = ψ (x + unit i + unit j) := by rw [e3, f1, hk]
      have hx' := congrFun (hinj heq) i
      simp only [Pi.add_apply, unit, Pi.single_eq_same, Pi.single_eq_of_ne hij] at hx'
      revert hx'
      generalize x i = a
      revert a
      decide

end AutAux

/-- The image of $x + e_j$ under a cube automorphism. Added at stage L-07. -/
theorem CubeAut.vertex_add_unit (π : CubeAut n) (x : Vertex n) (j : Fin n) :
    π.vertex (x + unit j) = π.vertex x + unit (π.perm j) := by
  funext k
  simp only [CubeAut.vertex, Pi.add_apply, AutAux.unit_apply, Equiv.symm_apply_eq]
  ring

/-- **Part (a).** An injective map of the vertices of $Q_n$ that maps adjacent vertices to
adjacent vertices is $x \mapsto a + x \circ \sigma^{-1}$, the action of a cube automorphism.
Added at stage L-07. -/
theorem CubeAut.exists_vertex_eq_of_adj (ψ : Vertex n → Vertex n)
    (hinj : Function.Injective ψ)
    (hadj : ∀ x y, (cubeGraph n).Adj x y → (cubeGraph n).Adj (ψ x) (ψ y)) :
    ∃ π : CubeAut n, π.vertex = ψ := by
  obtain ⟨ψ', hψ'⟩ : ∃ ψ' : Vertex n → Vertex n, ∀ x, ψ' x = ψ x - ψ 0 := ⟨_, fun _ => rfl⟩
  have hinj' : Function.Injective ψ' := by
    intro x y h
    rw [hψ', hψ'] at h
    exact hinj (sub_left_injective h)
  have h0 : ψ' 0 = 0 := by rw [hψ', sub_self]
  have hstep : ∀ x j, ∃ k, ψ' (x + unit j) = ψ' x + unit k := by
    intro x j
    obtain ⟨k, hk⟩ := AutAux.adj_iff.1 (hadj x (x + unit j) (AutAux.adj_iff.2 ⟨j, rfl⟩))
    refine ⟨k, ?_⟩
    rw [hψ', hψ', hk]
    abel
  obtain ⟨σ, hσ⟩ := AutAux.exists_perm_of_map_add_unit ψ' hinj' h0 hstep
  refine ⟨⟨ψ 0, σ⟩, funext fun x => funext fun k => ?_⟩
  have := congrFun (hσ x) k
  rw [hψ'] at this
  simp only [Pi.sub_apply] at this
  simp only [CubeAut.vertex, ← this, sub_add_cancel]

/-- **Part (a)**, as a statement about mathlib's graph automorphisms: every automorphism of
$Q_n$ is the action of a cube automorphism. With `CubeAut.adj_vertex_iff` and
`CubeAut.bijective_vertex`, the automorphisms of $Q_n$ are exactly the cube automorphisms.
Added at stage L-07. -/
theorem CubeAut.exists_vertex_eq_of_iso (ψ : cubeGraph n ≃g cubeGraph n) :
    ∃ π : CubeAut n, π.vertex = ⇑ψ :=
  CubeAut.exists_vertex_eq_of_adj ψ ψ.injective fun _ _ h => ψ.map_adj_iff.2 h

/-- The action of a cube automorphism on subcubes is injective. Added at stage L-07. -/
theorem CubeAut.subcube_injective (π : CubeAut n) : Function.Injective π.subcube := by
  intro S S' h
  have hf : S.free = S'.free := by
    have := congrArg Subcube.free h
    simpa [CubeAut.free_subcube] using this
  apply Subcube.ext' hf
  funext i
  by_cases hi : i ∈ S.free
  · rw [S.base_free i hi, S'.base_free i (hf ▸ hi)]
  · have hk : π.perm i ∉ (π.subcube S).free := by simp [CubeAut.mem_free_subcube, hi]
    have hk' : π.perm i ∉ (π.subcube S').free := h ▸ hk
    have := congrArg (fun T : Subcube n => T.base (π.perm i)) h
    simp only [CubeAut.base_subcube_of_notMem π S hk,
      CubeAut.base_subcube_of_notMem π S' hk'] at this
    simpa [CubeAut.vertex] using this

/-- The action of a cube automorphism on subcubes is a bijection. Added at stage L-07. -/
theorem CubeAut.bijective_subcube (π : CubeAut n) : Function.Bijective π.subcube :=
  Finite.injective_iff_bijective.1 π.subcube_injective

/-! ### Part (b): automorphisms of the input -/

namespace AutAux

/-- Two atoms co-occur if some set of the input contains both. Added at stage L-07. -/
def cooccur (t : Charge n) (a c : Atom n) : Prop := ∃ X ∈ input t, a ∈ X ∧ c ∈ X

/-- Added at stage L-07. -/
theorem mem_input {t : Charge n} {X : Finset (Atom n)} :
    X ∈ input t ↔ ∃ v g, ∑ j, g j = t v ∧ nbhd v g = X := by
  simp [input, gadget]

/-- Added at stage L-07. -/
theorem mem_nbhd {v : Vertex n} {g : Fin n → ZMod 2} {a : Atom n} :
    a ∈ nbhd v g ↔ ∃ j, (Edge.mk j v, g j) = a := by
  simp [nbhd]

/-- The edges of a gadget neighbourhood at `v` form the star of `v`. Added at stage L-07. -/
theorem image_fst_nbhd (v : Vertex n) (g : Fin n → ZMod 2) :
    (nbhd v g).image Prod.fst = star v := by
  simp only [nbhd, star, Finset.image_image]
  rfl

/-- The neighbourhoods at one vertex determine the gadget vertex. Added at stage L-07 (the
same fact as `SizesAux.nbhd_injective`, which a later file proves). -/
theorem nbhd_injective (v : Vertex n) : Function.Injective (nbhd v) := by
  intro g g' h
  funext j
  have hm : ((Edge.mk j v, g j) : Atom n) ∈ nbhd v g' := by
    rw [← h]
    exact mem_nbhd.2 ⟨j, rfl⟩
  obtain ⟨j', hj'⟩ := mem_nbhd.1 hm
  have hd : j' = j := congrArg (fun p : Atom n => Edge.dir p.1) hj'
  subst hd
  exact (congrArg Prod.snd hj').symm

/-- Added at stage L-07. -/
theorem exists_sum_eq_of_pos (hn : 1 ≤ n) (s : ZMod 2) : ∃ g : Fin n → ZMod 2, ∑ i, g i = s :=
  ⟨Pi.single ⟨0, hn⟩ s, by simp⟩

/-- For $n \ge 3$, two values in two directions extend to a gadget of any parity. Added at
stage L-07. -/
theorem exists_sum_eq (hn : 3 ≤ n) {j k : Fin n} (hjk : j ≠ k) (b b' s : ZMod 2) :
    ∃ g : Fin n → ZMod 2, g j = b ∧ g k = b' ∧ ∑ i, g i = s := by
  obtain ⟨l, hlj, hlk⟩ := exists_ne_ne hn j k
  refine ⟨Pi.single j b + Pi.single k b' + Pi.single l (s - b - b'), ?_, ?_, ?_⟩
  · simp [hjk, Ne.symm hlj]
  · simp [Ne.symm hjk, Ne.symm hlk]
  · simp only [Pi.add_apply, Finset.sum_add_distrib]
    simp

/-- The input determines the charge ($n \ge 2$). Added at stage L-07. -/
theorem input_injective (hn : 2 ≤ n) {t s : Charge n} (h : input t = input s) : t = s := by
  funext v
  obtain ⟨g, hg⟩ := exists_sum_eq_of_pos (n := n) (by omega) (t v)
  have hX : nbhd v g ∈ input s := h ▸ mem_input.2 ⟨v, g, hg, rfl⟩
  obtain ⟨w, g', hg', hw⟩ := mem_input.1 hX
  have hvw : w = v := star_injective hn (by rw [← image_fst_nbhd w g', hw, image_fst_nbhd])
  subst hvw
  rw [← hg, ← hg', nbhd_injective w hw]

/-- Co-occurrence for $n \ge 3$: equal atoms, or atoms of two different edges with a common
end. Added at stage L-07. -/
theorem cooccur_iff (hn : 3 ≤ n) (t : Charge n) (a c : Atom n) :
    cooccur t a c ↔ a = c ∨ (a.1 ≠ c.1 ∧ ∃ v, a.1 ∈ star v ∧ c.1 ∈ star v) := by
  constructor
  · rintro ⟨X, hX, ha, hc⟩
    obtain ⟨v, g, -, rfl⟩ := mem_input.1 hX
    obtain ⟨j, rfl⟩ := mem_nbhd.1 ha
    obtain ⟨k, rfl⟩ := mem_nbhd.1 hc
    by_cases hjk : j = k
    · left
      rw [hjk]
    · right
      exact ⟨fun h => hjk (congrArg Edge.dir h), v, mk_mem_star j v, mk_mem_star k v⟩
  · rintro (rfl | ⟨hne, v, ha, hc⟩)
    · obtain ⟨e, b⟩ := a
      obtain ⟨k, hk, -⟩ := exists_ne_ne hn e.dir e.dir
      obtain ⟨g, hg1, -, hg3⟩ := exists_sum_eq hn (Ne.symm hk) b 0 (t e.low)
      have hm : ((e, b) : Atom n) ∈ nbhd e.low g :=
        mem_nbhd.2 ⟨e.dir, by rw [Edge.mk_dir_low, hg1]⟩
      exact ⟨nbhd e.low g, mem_input.2 ⟨e.low, g, hg3, rfl⟩, hm, hm⟩
    · obtain ⟨j, hj⟩ := mem_star.1 ha
      obtain ⟨k, hk⟩ := mem_star.1 hc
      have hjk : j ≠ k := fun h => hne (by rw [← hj, ← hk, h])
      obtain ⟨g, hg1, hg2, hg3⟩ := exists_sum_eq hn hjk a.2 c.2 (t v)
      refine ⟨nbhd v g, mem_input.2 ⟨v, g, hg3, rfl⟩, mem_nbhd.2 ⟨j, ?_⟩, mem_nbhd.2 ⟨k, ?_⟩⟩
      · rw [hj, hg1]
      · rw [hk, hg2]

/-- A bijection of the atoms that maps the input onto itself preserves co-occurrence, in both
directions. Added at stage L-07. -/
theorem cooccur_map {t : Charge n} {φ : Atom n ≃ Atom n}
    (hφ : (input t).image (fun X => X.image φ) = input t) (a c : Atom n) :
    cooccur t (φ a) (φ c) ↔ cooccur t a c := by
  constructor
  · rintro ⟨Y, hY, ha, hc⟩
    rw [← hφ, Finset.mem_image] at hY
    obtain ⟨X, hX, rfl⟩ := hY
    exact ⟨X, hX, φ.injective.mem_finset_image.1 ha, φ.injective.mem_finset_image.1 hc⟩
  · rintro ⟨X, hX, ha, hc⟩
    refine ⟨X.image φ, ?_, Finset.mem_image_of_mem _ ha, Finset.mem_image_of_mem _ hc⟩
    rw [← hφ]
    exact Finset.mem_image_of_mem (fun X => X.image φ) hX

/-- For $n \ge 3$, two different atoms that co-occur with the same atoms, apart from
themselves, lie on the same edge. Added at stage L-07. -/
theorem fst_eq_of_twin (hn : 3 ≤ n) (t : Charge n) {a a' : Atom n}
    (h : ∀ c, c ≠ a → c ≠ a' → (cooccur t a c ↔ cooccur t a' c)) : a.1 = a'.1 := by
  by_contra hfe
  by_cases hA : ∃ v, a.1 ∈ star v ∧ a'.1 ∈ star v
  · -- the edges meet: the other atom of `a.1` co-occurs with `a'` and not with `a`
    have hca : ((a.1, a.2 + 1) : Atom n) ≠ a :=
      fun h' => zmod2_add_one_ne a.2 (congrArg Prod.snd h' :)
    have hca' : ((a.1, a.2 + 1) : Atom n) ≠ a' := fun h' => hfe (congrArg Prod.fst h' :)
    have h1 : ¬ cooccur t a (a.1, a.2 + 1) := by
      rw [cooccur_iff hn]
      rintro (h' | ⟨h', -⟩)
      · exact hca h'.symm
      · exact h' rfl
    have h2 : cooccur t a' (a.1, a.2 + 1) := by
      rw [cooccur_iff hn]
      obtain ⟨v, hv, hv'⟩ := hA
      exact Or.inr ⟨fun h' => hfe h'.symm, v, hv', hv⟩
    exact h1 ((h _ hca hca').2 h2)
  · -- the edges do not meet: an edge at the low end of `a.1` that misses `a'.1`
    have hA' : ∀ v, a.1 ∈ star v → a'.1 ∉ star v := fun v hv hv' => hA ⟨v, hv, hv'⟩
    have hmeet : ∀ k, (∃ v, Edge.mk k a.1.low ∈ star v ∧ a'.1 ∈ star v) →
        a'.1 ∈ star (a.1.low + unit k) := by
      rintro k ⟨v, hv, hv'⟩
      by_cases hvu : a.1.low = v
      · subst hvu
        exact absurd hv' (hA' _ (mem_star_low a.1))
      · have := eq_add_unit_of_mem_star (mk_mem_star k a.1.low) hv hvu
        rw [this] at hv'
        exact hv'
    obtain ⟨f, hfu, hfa, hfa'⟩ : ∃ f : Edge n, f ∈ star a.1.low ∧ f ≠ a.1 ∧
        ¬ ∃ v, f ∈ star v ∧ a'.1 ∈ star v := by
      obtain ⟨k₁, hk₁, -⟩ := exists_ne_ne hn a.1.dir a.1.dir
      obtain ⟨k₂, hk₂, hk₁₂⟩ := exists_ne_ne hn a.1.dir k₁
      by_cases h1 : ∃ v, Edge.mk k₁ a.1.low ∈ star v ∧ a'.1 ∈ star v
      · by_cases h2 : ∃ v, Edge.mk k₂ a.1.low ∈ star v ∧ a'.1 ∈ star v
        · exfalso
          have m1 := hmeet k₁ h1
          have m2 := hmeet k₂ h2
          have hne12 : a.1.low + unit k₁ ≠ a.1.low + unit k₂ :=
            fun h' => hk₁₂ (Edge.unit_injective (add_left_cancel h')).symm
          have h3 := eq_add_unit_of_mem_star m1 m2 hne12
          rw [add_assoc] at h3
          have h4 := add_left_cancel h3
          by_cases hd : k₂ = a'.1.dir
          · have h6 := congrFun h4 k₁
            rw [← hd] at h6
            simp [unit_apply, Ne.symm hk₁₂] at h6
          · have h5 := congrFun h4 k₂
            simp [unit_apply, hk₁₂, hd] at h5
        · exact ⟨_, mk_mem_star k₂ _, fun h' => hk₂ (congrArg Edge.dir h'), h2⟩
      · exact ⟨_, mk_mem_star k₁ _, fun h' => hk₁ (congrArg Edge.dir h'), h1⟩
    have hca : ((f, 0) : Atom n) ≠ a := fun h' => hfa (congrArg Prod.fst h' :)
    have hca' : ((f, 0) : Atom n) ≠ a' := by
      intro h'
      have hf : a'.1 = f := (congrArg Prod.fst h').symm
      exact hfa' ⟨a.1.low, hfu, hf ▸ hfu⟩
    have h1 : cooccur t a (f, 0) := by
      rw [cooccur_iff hn]
      exact Or.inr ⟨fun h' => hfa h'.symm, a.1.low, mem_star_low a.1, hfu⟩
    have h2 : ¬ cooccur t a' (f, 0) := by
      rw [cooccur_iff hn]
      rintro (h' | ⟨-, v, hv', hv⟩)
      · exact hca' h'.symm
      · exact hfa' ⟨v, hv, hv'⟩
    exact h2 ((h _ hca hca').1 h1)

/-- For $n \ge 3$, a bijection of the atoms that maps the input onto itself maps the two atoms
of an edge to the two atoms of one edge. Added at stage L-07. -/
theorem fst_map_eq (hn : 3 ≤ n) {t : Charge n} {φ : Atom n ≃ Atom n}
    (hφ : (input t).image (fun X => X.image φ) = input t) {a a' : Atom n} (h : a.1 = a'.1) :
    (φ a).1 = (φ a').1 := by
  apply fst_eq_of_twin hn t
  intro c hc hc'
  obtain ⟨d, rfl⟩ := φ.surjective c
  have hd : a ≠ d := fun h' => hc (by rw [h'])
  have hd' : a' ≠ d := fun h' => hc' (by rw [h'])
  rw [cooccur_map hφ, cooccur_map hφ, cooccur_iff hn, cooccur_iff hn, h]
  simp only [hd, hd', false_or]

end AutAux

/-- **Part (b).** For $n \ge 3$, every bijection of the atoms that maps the input for `t` onto
itself is $\rho_F \circ \hat\pi$ with $\partial F = t + \pi t$. The statement is that of the
reviewed theorem `exists_eq_flipAtom_comp_cubeAut` (`Entries.lean`). Added at stage L-07. -/
theorem input_aut_eq_flipAtom_comp_cubeAut (hn : 3 ≤ n) (t : Charge n) (φ : Atom n ≃ Atom n)
    (hφ : (input t).image (fun X => X.image φ) = input t) :
    ∃ (π : CubeAut n) (F : Edge n → ZMod 2), ⇑φ = flipAtom F ∘ π.atom ∧
      ∀ v, t (π.vertex v) = t v + bdry F (π.vertex v) := by
  have hn2 : 2 ≤ n := by omega
  -- the edge map `ε` and the bit change `c`
  obtain ⟨ε, hεdef⟩ : ∃ ε : Edge n → Edge n, ∀ e, ε e = (φ (e, 0)).1 := ⟨_, fun _ => rfl⟩
  obtain ⟨c, hcdef⟩ : ∃ c : Edge n → ZMod 2, ∀ e, c e = (φ (e, 0)).2 := ⟨_, fun _ => rfl⟩
  have hε : ∀ a : Atom n, (φ a).1 = ε a.1 := by
    intro a
    rw [hεdef]
    exact AutAux.fst_map_eq hn hφ rfl
  have hφa : ∀ e b, φ (e, b) = (ε e, b + c e) := by
    intro e b
    rcases AutAux.zmod2_cases b with rfl | rfl
    · rw [hεdef, hcdef, zero_add]
    · have h1 : (φ (e, 1)).1 = ε e := hε (e, 1)
      have hne : φ (e, 1) ≠ φ (e, 0) := φ.injective.ne (by simp)
      have h2 : (φ (e, 1)).2 ≠ c e := by
        intro h2
        apply hne
        rw [hcdef] at h2
        exact Prod.ext (h1.trans (hεdef e)) h2
      refine Prod.ext h1 ?_
      show (φ (e, 1)).2 = 1 + c e
      rw [AutAux.zmod2_eq_add_one_of_ne h2, add_comm]
  have hεsurj : Function.Surjective ε := by
    intro e'
    refine ⟨(φ.symm (e', 0)).1, ?_⟩
    rw [← hε, Equiv.apply_symm_apply]
  have hεinj : Function.Injective ε := Finite.injective_iff_surjective.2 hεsurj
  -- the vertex map `ψ`: `ε` maps the star of `v` onto the star of `ψ v`
  have hstar : ∀ v, ∃ w, (star v).image ε = star w := by
    intro v
    obtain ⟨g, hg⟩ := AutAux.exists_sum_eq_of_pos (n := n) (by omega) (t v)
    have hX : (nbhd v g).image φ ∈ input t := by
      rw [← hφ]
      exact Finset.mem_image_of_mem (fun X => X.image φ) (AutAux.mem_input.2 ⟨v, g, hg, rfl⟩)
    obtain ⟨w, g', -, hw⟩ := AutAux.mem_input.1 hX
    refine ⟨w, ?_⟩
    rw [← AutAux.image_fst_nbhd w g', hw, ← AutAux.image_fst_nbhd v g, Finset.image_image,
      Finset.image_image]
    congr 1
    funext a
    exact (hε a).symm
  choose ψ hψ using hstar
  have hψinj : Function.Injective ψ := by
    intro x y h
    apply AutAux.star_injective hn2
    apply Finset.image_injective hεinj
    rw [hψ, hψ, h]
  have hmem : ∀ x e, e ∈ star x → ε e ∈ star (ψ x) := by
    intro x e he
    rw [← hψ]
    exact Finset.mem_image_of_mem ε he
  have hψadj : ∀ x y, (cubeGraph n).Adj x y → (cubeGraph n).Adj (ψ x) (ψ y) := by
    intro x y hxy
    obtain ⟨j, rfl⟩ := AutAux.adj_iff.1 hxy
    have h1 := hmem _ _ (AutAux.mk_mem_star j x)
    have h2 := hmem _ _ (AutAux.mk_mem_star_add_unit j x)
    exact AutAux.adj_iff.2
      ⟨_, AutAux.eq_add_unit_of_mem_star h1 h2 (hψinj.ne (AutAux.ne_add_unit x j))⟩
  -- part (a) gives the cube automorphism
  obtain ⟨π, hπ⟩ := CubeAut.exists_vertex_eq_of_adj ψ hψinj hψadj
  have hεπ : ∀ e, ε e = π.edge e := by
    intro e
    obtain ⟨j, x, rfl⟩ : ∃ j x, Edge.mk j x = e := ⟨e.dir, e.low, Edge.mk_dir_low e⟩
    have hne : π.vertex x ≠ π.vertex (x + unit j) :=
      π.bijective_vertex.1.ne (AutAux.ne_add_unit x j)
    apply AutAux.eq_of_mem_star_of_mem_star hne
    · rw [hπ]; exact hmem _ _ (AutAux.mk_mem_star j x)
    · rw [hπ]; exact hmem _ _ (AutAux.mk_mem_star_add_unit j x)
    · rw [CubeAut.edge_mk]; exact AutAux.mk_mem_star _ _
    · rw [CubeAut.edge_mk, CubeAut.vertex_add_unit]; exact AutAux.mk_mem_star_add_unit _ _
  -- the flip
  obtain ⟨F, hF⟩ := π.exists_transport c
  have hφeq : ⇑φ = flipAtom F ∘ π.atom := by
    funext a
    obtain ⟨e, b⟩ := a
    rw [Function.comp_apply, hφa, hεπ]
    simp only [flipAtom, CubeAut.atom, hF]
  refine ⟨π, F, hφeq, ?_⟩
  -- the charge condition
  obtain ⟨t', ht'⟩ : ∃ t' : Charge n, ∀ v, t' (π.vertex v) = t v :=
    ⟨fun w => t ((Equiv.ofBijective _ π.bijective_vertex).symm w), fun v => by
      simp only [Equiv.ofBijective_symm_apply_apply]⟩
  have hinput : input t = input (t' + bdry F) := by
    rw [← image_flipAtom_input F t', ← image_cubeAut_input π t t' ht', Finset.image_image]
    conv_lhs => rw [← hφ]
    congr 1
    funext X
    simp only [Function.comp_apply, Finset.image_image, hφeq]
  have htt := congrFun (AutAux.input_injective hn2 hinput)
  intro v
  rw [htt (π.vertex v), Pi.add_apply, ht']

end ComplexityTrails.CFI.Hypercube

/-! ## Axiom audit -/

#print axioms ComplexityTrails.CFI.Hypercube.CubeAut.exists_vertex_eq_of_adj
#print axioms ComplexityTrails.CFI.Hypercube.CubeAut.exists_vertex_eq_of_iso
#print axioms ComplexityTrails.CFI.Hypercube.CubeAut.bijective_subcube
#print axioms ComplexityTrails.CFI.Hypercube.input_aut_eq_flipAtom_comp_cubeAut
