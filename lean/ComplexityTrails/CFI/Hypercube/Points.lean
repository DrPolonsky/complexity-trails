/-
Issue L-06. Released under the Apache License 2.0; see `lean/LICENSE`.
-/
module

public import ComplexityTrails.CFI.Hypercube.Objects
public import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise

/-!
# The point objects of an edge block (note A-04, part 3.2, Lemma A)

For a subcube $S$, a direction $j \notin D(S)$ and a labelling $\ell$, the point
$\mathrm{pt}_{S,j}(\ell)$ is defined by recursion on $d = \dim S$:
* $d = 0$, $E_j(S) = \{e\}$: the atom $\ell(e)$, that is $e^{\ell(e)}$;
* $d \ge 1$: $\{x_i(\ell) : i \in D(S)\}$ with $x_i(\ell) = \{\{a,b\},\{\bar a,\bar b\}\}$,
  where $a = \mathrm{pt}(\ell|_{E_j(S^0_i)})$, $b = \mathrm{pt}(\ell|_{E_j(S^1_i)})$, and the
  bar is the other point of the same block.

## Main definitions

* `ComplexityTrails.CFI.Hypercube.ptAux d S j ℓ`: the point, computed with `d` standing for
  $\dim S$ (recursion on `d`; the halves of `S` have dimension `d - 1`).
* `ComplexityTrails.CFI.Hypercube.ptsAux d S j`: the set of all points of the block, over all
  labellings.
* `ComplexityTrails.CFI.Hypercube.splitElem d S j i ℓ`: the split element $x_i(\ell)$.
* `ComplexityTrails.CFI.Hypercube.pt S j ℓ`, `points S j`: the same with `d = S.dim`.

"The other point of the same block" is the set of points of the half block with $a$ removed:
`(ptsAux d (S.half i 0) j).erase a`. Lemma A says it has one element, $\bar a$.

## Main statements

* `ptAux_succ`: the recursion step through `splitElem`. Proof: one line.
* `pt_eq_pt_iff` (Lemma A): $\mathrm{pt}(\ell) = \mathrm{pt}(\ell')$ iff $\ell, \ell'$ have the
  same sum on the block.
* `card_points` (Lemma A): every block has exactly two points.
* `pt_update_ne`, `points_eq_pair` (the join): flipping one edge of the block gives the other
  point, so the two points are $\mathrm{pt}(\ell)$ and $\mathrm{pt}(\ell + \delta_e)$.
* `map_flipAtom_ptAux` (Lemma A): $\rho_F\,\mathrm{pt}(\ell) = \mathrm{pt}(\ell + F)$.
* `map_cubeAut_ptAux` (Lemma A): $\hat\pi$ maps the points of $(S,j)$ to those of
  $(\pi S, \pi j)$.
* `image_flipAtom_ptsAux`: the 2-set of points of a block is fixed by every flip.
* `ptAux_half_zero_eq_half_one`, `points_half_zero_eq_half_one` (the join): the two halves of a
  split define the same points for the block they share.

## References

Note `notes/a/A-04-hypercube-dp.md` of Team A, part 3.2, read in full; audits
`ledger/2026-12-07-A-04-auditor-1.md` (section 3, Lemma A) and
`ledger/2026-12-07-A-04-auditor-2.md` of Team A, read in full.

## Status

Issue L-06. Statements reviewed (`ledger/2026-12-07-L-06-auditor-1.md`, pass). Proof stage,
run 3: every statement of this file has a proof and no `sorry` remains. Proofs audited:
`ledger/2026-12-07-L-06-auditor-2.md` (run 2) and `ledger/2026-12-07-L-06-auditor-3.md`
(run 3), both pass; the file was checked again, unchanged, in the audits of L-07 and L-08.
Auxiliary lemmas and definitions marked "added at the proof stage" are not part of the
review. Statuses are recorded in `ledger/`.
-/

@[expose] public section

namespace ComplexityTrails.CFI.Hypercube

open Finset

variable {n : ℕ}

/-- The point of the block $E_j(S)$ named by the labelling `ℓ`, with `d` standing for
$\dim S$. At `d + 1` it is the set of the split elements $x_i(\ell)$, $i \in D(S)$. -/
def ptAux : (d : ℕ) → Subcube n → Fin n → Labelling n → PointTy (Atom n) d
  | 0, S, j, ℓ => ((Edge.mk j S.base, ℓ (Edge.mk j S.base)) : Atom n)
  | d + 1, S, j, ℓ => PointTy.ofSplitElems <| S.free.image fun i =>
      let a : PointTy (Atom n) d := ptAux d (S.half i 0) j ℓ
      let b : PointTy (Atom n) d := ptAux d (S.half i 1) j ℓ
      let others₀ := (univ.image fun m => ptAux d (S.half i 0) j m).erase a
      let others₁ := (univ.image fun m => ptAux d (S.half i 1) j m).erase b
      insert ({a, b} : Finset (PointTy (Atom n) d))
        ((others₀ ×ˢ others₁).image fun p => ({p.1, p.2} : Finset (PointTy (Atom n) d)))

/-- All points of the block $E_j(S)$, over all labellings, with `d` standing for $\dim S$. -/
def ptsAux (d : ℕ) (S : Subcube n) (j : Fin n) : Finset (PointTy (Atom n) d) :=
  univ.image fun ℓ => ptAux d S j ℓ

/-- The split element $x_i(\ell) = \{\{a,b\},\{\bar a,\bar b\}\}$ of the point of $E_j(S)$
along `i`, with `d + 1` standing for $\dim S$. -/
def splitElem (d : ℕ) (S : Subcube n) (j i : Fin n) (ℓ : Labelling n) :
    Finset (Finset (PointTy (Atom n) d)) :=
  let a := ptAux d (S.half i 0) j ℓ
  let b := ptAux d (S.half i 1) j ℓ
  insert ({a, b} : Finset (PointTy (Atom n) d))
    ((((ptsAux d (S.half i 0) j).erase a) ×ˢ ((ptsAux d (S.half i 1) j).erase b)).image
      fun p => ({p.1, p.2} : Finset (PointTy (Atom n) d)))

/-- The recursion step through `splitElem`. Proof: one line. -/
theorem ptAux_succ (d : ℕ) (S : Subcube n) (j : Fin n) (ℓ : Labelling n) :
    ptAux (d + 1) S j ℓ = PointTy.ofSplitElems (S.free.image fun i => splitElem d S j i ℓ) :=
  rfl

/-- The point $\mathrm{pt}_{S,j}(\ell)$. Used for `j ∉ S.free`. -/
def pt (S : Subcube n) (j : Fin n) (ℓ : Labelling n) : PointTy (Atom n) S.dim :=
  ptAux S.dim S j ℓ

/-- The set of points of the block $E_j(S)$. Used for `j ∉ S.free`. -/
def points (S : Subcube n) (j : Fin n) : Finset (PointTy (Atom n) S.dim) :=
  ptsAux S.dim S j

/-! ### Auxiliary material for Lemma A, added at the proof stage -/

/-- The edges of the atoms of a point object. Added at the proof stage. -/
def pointSupport : (d : ℕ) → PointTy (Atom n) d → Finset (Edge n)
  | 0, a => {(a : Atom n).1}
  | d + 1, q => (PointTy.splitElems q).biUnion fun x => x.biUnion fun p => p.biUnion
      (pointSupport d)

theorem pointSupport_succ (d : ℕ) (q : PointTy (Atom n) (d + 1)) :
    pointSupport (d + 1) q =
      (PointTy.splitElems q).biUnion fun x => x.biUnion fun p => p.biUnion (pointSupport d) :=
  rfl

theorem mem_ptsAux {d : ℕ} {T : Subcube n} {j : Fin n} {r : PointTy (Atom n) d} :
    r ∈ ptsAux d T j ↔ ∃ m, ptAux d T j m = r := by
  simp [ptsAux]

theorem ptAux_mem_ptsAux (d : ℕ) (T : Subcube n) (j : Fin n) (m : Labelling n) :
    ptAux d T j m ∈ ptsAux d T j :=
  mem_ptsAux.2 ⟨m, rfl⟩

/-- Membership in a split element: a pair `{p, q}` with `p` a point of the half `0` and `q`
a point of the half `1`, either the pair of `ℓ` or a pair of two other points. -/
theorem mem_splitElem {d : ℕ} {S : Subcube n} {j i : Fin n} {ℓ : Labelling n}
    {x : Finset (PointTy (Atom n) d)} :
    x ∈ splitElem d S j i ℓ ↔
      ∃ p ∈ ptsAux d (S.half i 0) j, ∃ q ∈ ptsAux d (S.half i 1) j, x = {p, q} ∧
        ((p = ptAux d (S.half i 0) j ℓ ∧ q = ptAux d (S.half i 1) j ℓ) ∨
          (p ≠ ptAux d (S.half i 0) j ℓ ∧ q ≠ ptAux d (S.half i 1) j ℓ)) := by
  simp only [splitElem, Finset.mem_insert, Finset.mem_image, Finset.mem_product,
    Finset.mem_erase, Prod.exists]
  constructor
  · rintro (rfl | ⟨p, q, ⟨⟨hp, hp'⟩, hq, hq'⟩, rfl⟩)
    · exact ⟨_, ptAux_mem_ptsAux _ _ _ _, _, ptAux_mem_ptsAux _ _ _ _, rfl, Or.inl ⟨rfl, rfl⟩⟩
    · exact ⟨p, hp', q, hq', rfl, Or.inr ⟨hp, hq⟩⟩
  · rintro ⟨p, hp, q, hq, rfl, (⟨rfl, rfl⟩ | ⟨hp', hq'⟩)⟩
    · exact Or.inl rfl
    · exact Or.inr ⟨p, q, ⟨⟨hp', hp⟩, hq', hq⟩, rfl⟩

theorem dim_half {S : Subcube n} {d : ℕ} (hd : S.dim = d + 1) {i : Fin n} (hi : i ∈ S.free)
    (b : ZMod 2) : (S.half i b).dim = d := by
  have := S.card_half hi b
  omega

theorem not_mem_free_half {S : Subcube n} {j : Fin n} (hj : j ∉ S.free) (i : Fin n)
    (b : ZMod 2) : j ∉ (S.half i b).free :=
  fun h => hj (Finset.mem_of_mem_erase h)

theorem free_nonempty {S : Subcube n} {d : ℕ} (hd : S.dim = d + 1) : S.free.Nonempty :=
  Finset.card_pos.1 (by unfold Subcube.dim at hd; omega)

/-- The support of a point of a block is the block. -/
theorem pointSupport_ptAux (d : ℕ) {S : Subcube n} (hd : S.dim = d) {j : Fin n}
    (hj : j ∉ S.free) (ℓ : Labelling n) :
    pointSupport d (ptAux d S j ℓ) = S.block j := by
  induction d generalizing S ℓ with
  | zero =>
    show ({Edge.mk j S.base} : Finset (Edge n)) = S.block j
    simp [Subcube.block, Subcube.verts_of_dim_zero hd]
  | succ d ih =>
    have hpts : ∀ i ∈ S.free, ∀ b, ∀ r ∈ ptsAux d (S.half i b) j,
        pointSupport d r = (S.half i b).block j := by
      intro i hi b r hr
      obtain ⟨m, rfl⟩ := mem_ptsAux.1 hr
      exact ih (dim_half hd hi b) (not_mem_free_half hj i b) m
    obtain ⟨i0, hi0⟩ := free_nonempty hd
    apply Finset.Subset.antisymm
    · intro e he
      rw [pointSupport_succ, ptAux_succ, PointTy.splitElems_ofSplitElems] at he
      simp only [Finset.mem_biUnion, Finset.mem_image] at he
      obtain ⟨x, ⟨i, hi, rfl⟩, p, hp, r, hr, her⟩ := he
      obtain ⟨p0, hp0, q0, hq0, rfl, -⟩ := mem_splitElem.1 hp
      rw [S.block_eq_union_half hi j, Finset.mem_union]
      rcases Finset.mem_insert.1 hr with rfl | hr
      · exact Or.inl (hpts i hi 0 _ hp0 ▸ her)
      · rw [Finset.mem_singleton] at hr
        subst hr
        exact Or.inr (hpts i hi 1 _ hq0 ▸ her)
    · intro e he
      rw [S.block_eq_union_half hi0 j, Finset.mem_union] at he
      rw [pointSupport_succ, ptAux_succ, PointTy.splitElems_ofSplitElems]
      simp only [Finset.mem_biUnion, Finset.mem_image]
      refine ⟨splitElem d S j i0 ℓ, ⟨i0, hi0, rfl⟩, _, Finset.mem_insert_self _ _, ?_⟩
      rcases he with he | he
      · refine ⟨ptAux d (S.half i0 0) j ℓ, by simp, ?_⟩
        rwa [ih (dim_half hd hi0 0) (not_mem_free_half hj i0 0)]
      · refine ⟨ptAux d (S.half i0 1) j ℓ, by simp, ?_⟩
        rwa [ih (dim_half hd hi0 1) (not_mem_free_half hj i0 1)]

/-- Points of different halves are different. -/
theorem eq_of_ptsAux_half_eq {d : ℕ} {S : Subcube n} (hd : S.dim = d + 1) {j : Fin n}
    (hj : j ∉ S.free) {i i' : Fin n} (hi : i ∈ S.free) (hi' : i' ∈ S.free) {c c' : ZMod 2}
    {r r' : PointTy (Atom n) d} (hr : r ∈ ptsAux d (S.half i c) j)
    (hr' : r' ∈ ptsAux d (S.half i' c') j) (h : r = r') : (i, c) = (i', c') := by
  by_contra hne
  obtain ⟨m, rfl⟩ := mem_ptsAux.1 hr
  obtain ⟨m', rfl⟩ := mem_ptsAux.1 hr'
  have := congrArg (pointSupport d) h
  rw [pointSupport_ptAux d (dim_half hd hi c) (not_mem_free_half hj i c),
    pointSupport_ptAux d (dim_half hd hi' c') (not_mem_free_half hj i' c')] at this
  exact Subcube.block_half_ne hi hi' hj hne this

theorem zmod2_add_eq_add {x y z w : ZMod 2} (h1 : x ≠ z) (h2 : y ≠ w) : x + y = z + w := by
  revert x y z w; decide

theorem zmod2_eq_of_ne_of_ne {x y z : ZMod 2} (h1 : x ≠ y) (h2 : z ≠ y) : x = z := by
  revert x y z; decide

theorem sum_block_half {S : Subcube n} {i j : Fin n} (hi : i ∈ S.free) (hj : j ∉ S.free)
    (ℓ : Labelling n) :
    ∑ e ∈ S.block j, ℓ e =
      ∑ e ∈ (S.half i 0).block j, ℓ e + ∑ e ∈ (S.half i 1).block j, ℓ e := by
  rw [S.block_eq_union_half hi j, Finset.sum_union (S.disjoint_block_half hi hj)]

theorem sum_update_add_one {s : Finset (Edge n)} {e : Edge n} (he : e ∈ s) (ℓ : Labelling n) :
    ∑ x ∈ s, Function.update ℓ e (ℓ e + 1) x = ∑ x ∈ s, ℓ x + 1 := by
  rw [Finset.sum_update_of_mem he, ← Finset.add_sum_erase s ℓ he,
    Finset.sdiff_singleton_eq_erase]
  ring

theorem mk_base_mem_block (S : Subcube n) (j : Fin n) : Edge.mk j S.base ∈ S.block j :=
  Subcube.mem_block.2 ⟨S.base, S.base_mem_verts, rfl⟩

/-- Lemma A, the core, by induction on the dimension. -/
theorem ptAux_eq_ptAux_iff (d : ℕ) {S : Subcube n} (hd : S.dim = d) {j : Fin n}
    (hj : j ∉ S.free) (ℓ ℓ' : Labelling n) :
    ptAux d S j ℓ = ptAux d S j ℓ' ↔ ∑ e ∈ S.block j, ℓ e = ∑ e ∈ S.block j, ℓ' e := by
  induction d generalizing S ℓ ℓ' with
  | zero =>
    show ((Edge.mk j S.base, ℓ (Edge.mk j S.base)) : Atom n) =
      (Edge.mk j S.base, ℓ' (Edge.mk j S.base)) ↔ _
    simp [Subcube.block, Subcube.verts_of_dim_zero hd]
  | succ d ih =>
    -- the two points of a half block
    have hpair : ∀ i ∈ S.free, ∀ b (m m' : Labelling n),
        ∑ e ∈ (S.half i b).block j, m e ≠ ∑ e ∈ (S.half i b).block j, m' e →
        ptsAux d (S.half i b) j = {ptAux d (S.half i b) j m, ptAux d (S.half i b) j m'} := by
      intro i hi b m m' hmm
      ext r
      simp only [mem_ptsAux, Finset.mem_insert, Finset.mem_singleton]
      constructor
      · rintro ⟨m'', rfl⟩
        by_cases h : ∑ e ∈ (S.half i b).block j, m'' e = ∑ e ∈ (S.half i b).block j, m e
        · exact Or.inl ((ih (dim_half hd hi b) (not_mem_free_half hj i b) _ _).2 h)
        · exact Or.inr ((ih (dim_half hd hi b) (not_mem_free_half hj i b) _ _).2
            (zmod2_eq_of_ne_of_ne h (Ne.symm hmm)))
      · rintro (rfl | rfl)
        · exact ⟨m, rfl⟩
        · exact ⟨m', rfl⟩
    have hIH : ∀ i ∈ S.free, ∀ b (m m' : Labelling n),
        ptAux d (S.half i b) j m = ptAux d (S.half i b) j m' ↔
          ∑ e ∈ (S.half i b).block j, m e = ∑ e ∈ (S.half i b).block j, m' e :=
      fun i hi b => ih (dim_half hd hi b) (not_mem_free_half hj i b)
    -- the split element when the half sums differ
    have hsplit : ∀ i ∈ S.free, ∀ m m' : Labelling n,
        ∑ e ∈ (S.half i 0).block j, m e ≠ ∑ e ∈ (S.half i 0).block j, m' e →
        ∑ e ∈ (S.half i 1).block j, m e ≠ ∑ e ∈ (S.half i 1).block j, m' e →
        splitElem d S j i m = {{ptAux d (S.half i 0) j m, ptAux d (S.half i 1) j m},
          {ptAux d (S.half i 0) j m', ptAux d (S.half i 1) j m'}} := by
      intro i hi m m' h0 h1
      have ne0 : ptAux d (S.half i 0) j m ≠ ptAux d (S.half i 0) j m' :=
        fun h => h0 ((hIH i hi 0 _ _).1 h)
      have ne1 : ptAux d (S.half i 1) j m ≠ ptAux d (S.half i 1) j m' :=
        fun h => h1 ((hIH i hi 1 _ _).1 h)
      simp only [splitElem]
      rw [hpair i hi 0 m m' h0, hpair i hi 1 m m' h1, Finset.erase_insert_eq_erase,
        Finset.erase_insert_eq_erase, Finset.erase_eq_of_notMem (by simpa using ne0),
        Finset.erase_eq_of_notMem (by simpa using ne1)]
      simp
    constructor
    · -- equal points give equal sums
      intro hpt
      obtain ⟨i0, hi0⟩ := free_nonempty hd
      have hx : splitElem d S j i0 ℓ ∈ PointTy.splitElems (ptAux (d + 1) S j ℓ') := by
        rw [← hpt, ptAux_succ, PointTy.splitElems_ofSplitElems]
        exact Finset.mem_image_of_mem _ hi0
      rw [ptAux_succ, PointTy.splitElems_ofSplitElems, Finset.mem_image] at hx
      obtain ⟨i', hi', hxi⟩ := hx
      have hab : ({ptAux d (S.half i0 0) j ℓ, ptAux d (S.half i0 1) j ℓ} :
          Finset (PointTy (Atom n) d)) ∈ splitElem d S j i' ℓ' := by
        rw [hxi]; simp [splitElem]
      obtain ⟨p, hp, q, hq, hpq, hcase⟩ := mem_splitElem.1 hab
      have ha : ptAux d (S.half i0 0) j ℓ ∈ ({p, q} : Finset _) := hpq ▸ by simp
      have hb : ptAux d (S.half i0 1) j ℓ ∈ ({p, q} : Finset _) := hpq ▸ by simp
      simp only [Finset.mem_insert, Finset.mem_singleton] at ha hb
      -- identify the split and the halves through supports
      have hp0 : ptAux d (S.half i0 0) j ℓ = p ∧ i' = i0 := by
        rcases ha with ha | ha
        · have := eq_of_ptsAux_half_eq hd hj hi0 hi' (ptAux_mem_ptsAux _ _ _ _) hp ha
          exact ⟨ha, (Prod.mk.inj this).1.symm⟩
        · have := eq_of_ptsAux_half_eq hd hj hi0 hi' (ptAux_mem_ptsAux _ _ _ _) hq ha
          exact absurd (Prod.mk.inj this).2 (by decide)
      obtain ⟨hap, rfl⟩ := hp0
      have hbq : ptAux d (S.half i' 1) j ℓ = q := by
        rcases hb with hb | hb
        · have := eq_of_ptsAux_half_eq hd hj hi' hi' (ptAux_mem_ptsAux _ _ _ _) hp hb
          exact absurd (Prod.mk.inj this).2 (by decide)
        · exact hb
      subst hap hbq
      rw [sum_block_half hi' hj ℓ, sum_block_half hi' hj ℓ']
      rcases hcase with ⟨h0, h1⟩ | ⟨h0, h1⟩
      · rw [(hIH i' hi' 0 _ _).1 h0, (hIH i' hi' 1 _ _).1 h1]
      · exact zmod2_add_eq_add (fun h => h0 ((hIH i' hi' 0 _ _).2 h))
          (fun h => h1 ((hIH i' hi' 1 _ _).2 h))
    · -- equal sums give equal points
      intro hsum
      rw [ptAux_succ, ptAux_succ]
      congr 1
      apply Finset.image_congr
      intro i hi
      rw [sum_block_half hi hj ℓ, sum_block_half hi hj ℓ'] at hsum
      by_cases h0 : ∑ e ∈ (S.half i 0).block j, ℓ e = ∑ e ∈ (S.half i 0).block j, ℓ' e
      · have h1 : ∑ e ∈ (S.half i 1).block j, ℓ e = ∑ e ∈ (S.half i 1).block j, ℓ' e := by
          rw [h0] at hsum; exact add_left_cancel hsum
        simp only [splitElem, (hIH i hi 0 _ _).2 h0, (hIH i hi 1 _ _).2 h1]
      · have h1 : ∑ e ∈ (S.half i 1).block j, ℓ e ≠ ∑ e ∈ (S.half i 1).block j, ℓ' e := by
          intro h1; rw [h1] at hsum; exact h0 (add_right_cancel hsum)
        simp only
        rw [hsplit i hi ℓ ℓ' h0 h1, hsplit i hi ℓ' ℓ (Ne.symm h0) (Ne.symm h1),
          Finset.pair_comm]

/-- **Lemma A.** Two labellings give the same point iff they differ on an even number of
edges of the block, that is, iff their sums over the block agree. -/
theorem pt_eq_pt_iff (S : Subcube n) {j : Fin n} (hj : j ∉ S.free) (ℓ ℓ' : Labelling n) :
    pt S j ℓ = pt S j ℓ' ↔ ∑ e ∈ S.block j, ℓ e = ∑ e ∈ S.block j, ℓ' e :=
  ptAux_eq_ptAux_iff S.dim rfl hj ℓ ℓ'

/-- The set of points of a block is the pair of the points of two labellings of different
sums. Added at the proof stage. -/
theorem ptsAux_eq_pair (d : ℕ) {S : Subcube n} (hd : S.dim = d) {j : Fin n}
    (hj : j ∉ S.free) {m m' : Labelling n}
    (hmm : ∑ e ∈ S.block j, m e ≠ ∑ e ∈ S.block j, m' e) :
    ptsAux d S j = {ptAux d S j m, ptAux d S j m'} := by
  ext r
  simp only [mem_ptsAux, Finset.mem_insert, Finset.mem_singleton]
  constructor
  · rintro ⟨m'', rfl⟩
    by_cases h : ∑ e ∈ S.block j, m'' e = ∑ e ∈ S.block j, m e
    · exact Or.inl ((ptAux_eq_ptAux_iff d hd hj _ _).2 h)
    · exact Or.inr ((ptAux_eq_ptAux_iff d hd hj _ _).2
        (zmod2_eq_of_ne_of_ne h (Ne.symm hmm)))
  · rintro (rfl | rfl)
    · exact ⟨m, rfl⟩
    · exact ⟨m', rfl⟩

theorem zmod2_add_one_ne (x : ZMod 2) : x + 1 ≠ x := by
  revert x; decide

/-- **Lemma A.** Each block has exactly two point objects. -/
theorem card_points (S : Subcube n) {j : Fin n} (hj : j ∉ S.free) :
    (points S j).card = 2 := by
  have hne : ∑ e ∈ S.block j, (0 : Labelling n) e ≠
      ∑ e ∈ S.block j, Function.update (0 : Labelling n) (Edge.mk j S.base)
        ((0 : Labelling n) (Edge.mk j S.base) + 1) e := by
    rw [sum_update_add_one (mk_base_mem_block S j)]
    exact fun h => zmod2_add_one_ne _ h.symm
  unfold points
  rw [ptsAux_eq_pair S.dim rfl hj hne, Finset.card_pair]
  exact fun h => hne ((ptAux_eq_ptAux_iff S.dim rfl hj _ _).1 h)

/-- Flipping one edge of the block changes the point. -/
theorem pt_update_ne (S : Subcube n) {j : Fin n} (hj : j ∉ S.free) (ℓ : Labelling n)
    {e : Edge n} (he : e ∈ S.block j) :
    pt S j (Function.update ℓ e (ℓ e + 1)) ≠ pt S j ℓ := by
  intro h
  rw [pt_eq_pt_iff S hj, sum_update_add_one he] at h
  exact zmod2_add_one_ne _ h

/-- The two points of a block are $\mathrm{pt}(\ell)$ and the point after one flip. -/
theorem points_eq_pair (S : Subcube n) {j : Fin n} (hj : j ∉ S.free) (ℓ : Labelling n)
    {e : Edge n} (he : e ∈ S.block j) :
    points S j = {pt S j ℓ, pt S j (Function.update ℓ e (ℓ e + 1))} := by
  apply ptsAux_eq_pair S.dim rfl hj
  rw [sum_update_add_one he]
  exact fun h => zmod2_add_one_ne _ h.symm

/-- If a map moves each point of a block as a translation of labellings does, it fixes the
set of points. Added at the proof stage. -/
theorem image_ptsAux_eq (d : ℕ) (T : Subcube n) (j : Fin n)
    {g : PointTy (Atom n) d → PointTy (Atom n) d} (F : Labelling n)
    (h : ∀ m, g (ptAux d T j m) = ptAux d T j (m + F)) :
    (ptsAux d T j).image g = ptsAux d T j := by
  unfold ptsAux
  rw [Finset.image_image]
  ext x
  simp only [Finset.mem_image, Finset.mem_univ, true_and, Function.comp_apply, h]
  constructor
  · rintro ⟨m, rfl⟩
    exact ⟨m + F, rfl⟩
  · rintro ⟨m, rfl⟩
    exact ⟨m - F, by simp⟩

/-- **Lemma A, flips.** $\rho_F\,\mathrm{pt}(\ell) = \mathrm{pt}(\ell + F)$. No hypothesis
on `d`, `S` or `j` is needed. -/
theorem map_flipAtom_ptAux (F : Edge n → ZMod 2) (d : ℕ) (S : Subcube n) (j : Fin n)
    (ℓ : Labelling n) :
    PointTy.map (flipAtom F) d (ptAux d S j ℓ) = ptAux d S j (ℓ + F) := by
  induction d generalizing S j ℓ with
  | zero => rfl
  | succ d ih =>
    rw [ptAux_succ, ptAux_succ, PointTy.map_succ, PointTy.splitElems_ofSplitElems,
      Finset.image_image]
    congr 1
    apply Finset.image_congr
    intro i _
    simp only [Function.comp_apply, splitElem]
    rw [image_splitShape (PointTy.map_injective (flipAtom_injective F) d), ih, ih,
      image_ptsAux_eq d _ j F (ih _ j), image_ptsAux_eq d _ j F (ih _ j)]

/-- The 2-set of points of a block is fixed by every flip. -/
theorem image_flipAtom_ptsAux (F : Edge n → ZMod 2) (d : ℕ) (S : Subcube n) (j : Fin n) :
    (ptsAux d S j).image (PointTy.map (flipAtom F) d) = ptsAux d S j :=
  image_ptsAux_eq d S j F (map_flipAtom_ptAux F d S j)

/-- The shape of a split element does not depend on the order of the two halves. Added at
the proof stage. -/
theorem splitShape_comm {α : Type} [DecidableEq α] (a b : α) (P Q : Finset α) :
    insert ({a, b} : Finset α)
        (((P.erase a) ×ˢ (Q.erase b)).image fun p => ({p.1, p.2} : Finset α)) =
      insert ({b, a} : Finset α)
        (((Q.erase b) ×ˢ (P.erase a)).image fun p => ({p.1, p.2} : Finset α)) := by
  rw [Finset.pair_comm a b]
  congr 1
  ext x
  simp only [Finset.mem_image, Finset.mem_product, Prod.exists]
  constructor
  · rintro ⟨p, q, ⟨hp, hq⟩, rfl⟩
    exact ⟨q, p, ⟨hq, hp⟩, Finset.pair_comm _ _⟩
  · rintro ⟨q, p, ⟨hq, hp⟩, rfl⟩
    exact ⟨p, q, ⟨hp, hq⟩, Finset.pair_comm _ _⟩

/-- If the lift moves each point of a block as the transport of labellings does, it maps the
set of points of the block onto the set of points of the image block. Added at the proof
stage. -/
theorem image_ptsAux_cubeAut (π : CubeAut n) (d : ℕ) (T : Subcube n) (j : Fin n)
    (h : ∀ ℓ ℓ' : Labelling n, (∀ e, ℓ' (π.edge e) = ℓ e) →
      PointTy.map π.atom d (ptAux d T j ℓ) = ptAux d (π.subcube T) (π.perm j) ℓ') :
    (ptsAux d T j).image (PointTy.map π.atom d) = ptsAux d (π.subcube T) (π.perm j) := by
  ext r
  simp only [ptsAux, Finset.mem_image, Finset.mem_univ, true_and, exists_exists_eq_and]
  constructor
  · rintro ⟨m, rfl⟩
    obtain ⟨m', hm'⟩ := π.exists_transport m
    exact ⟨m', (h m m' hm').symm⟩
  · rintro ⟨m', rfl⟩
    exact ⟨fun e => m' (π.edge e), h _ m' fun e => rfl⟩

/-- **Lemma A, cube automorphisms.** $\hat\pi$ maps the point of $(S, j)$ named by `ℓ` to
the point of $(\pi S, \sigma j)$ named by the transported labelling `ℓ'`. -/
theorem map_cubeAut_ptAux (π : CubeAut n) (d : ℕ) (S : Subcube n) (hd : S.dim = d)
    {j : Fin n} (hj : j ∉ S.free) (ℓ ℓ' : Labelling n) (hℓ : ∀ e, ℓ' (π.edge e) = ℓ e) :
    PointTy.map π.atom d (ptAux d S j ℓ) = ptAux d (π.subcube S) (π.perm j) ℓ' := by
  induction d generalizing S j ℓ ℓ' with
  | zero =>
    have hf : S.free = ∅ := Finset.card_eq_zero.1 hd
    have hb : (π.subcube S).base = π.vertex S.base := by
      funext k
      exact CubeAut.base_subcube_of_notMem π S (by simp [CubeAut.free_subcube, hf])
    show ((π.edge (Edge.mk j S.base), ℓ (Edge.mk j S.base)) : Atom n) =
      (Edge.mk (π.perm j) (π.subcube S).base, ℓ' (Edge.mk (π.perm j) (π.subcube S).base))
    rw [hb, ← CubeAut.edge_mk, hℓ]
  | succ d ih =>
    have hih : ∀ i ∈ S.free, ∀ b (m m' : Labelling n), (∀ e, m' (π.edge e) = m e) →
        PointTy.map π.atom d (ptAux d (S.half i b) j m) =
          ptAux d ((π.subcube S).half (π.perm i) (b + π.shift (π.perm i))) (π.perm j) m' := by
      intro i hi b m m' hm
      rw [← CubeAut.subcube_half]
      exact ih (S.half i b) (dim_half hd hi b) (not_mem_free_half hj i b) m m' hm
    have hpts : ∀ i ∈ S.free, ∀ b, (ptsAux d (S.half i b) j).image (PointTy.map π.atom d) =
        ptsAux d ((π.subcube S).half (π.perm i) (b + π.shift (π.perm i))) (π.perm j) := by
      intro i hi b
      rw [← CubeAut.subcube_half]
      exact image_ptsAux_cubeAut π d _ j
        (ih (S.half i b) (dim_half hd hi b) (not_mem_free_half hj i b))
    rw [ptAux_succ, ptAux_succ, PointTy.map_succ, PointTy.splitElems_ofSplitElems,
      Finset.image_image, CubeAut.free_subcube, Finset.map_eq_image, Finset.image_image]
    congr 1
    apply Finset.image_congr
    intro i hi
    simp only [Function.comp_apply, splitElem]
    rw [image_splitShape (PointTy.map_injective π.atom_injective d), hih i hi 0 ℓ ℓ' hℓ,
      hih i hi 1 ℓ ℓ' hℓ, hpts i hi 0, hpts i hi 1]
    rcases Subcube.eq_zero_or_eq_one (π.shift (π.perm i)) with hc | hc
    · rw [hc, add_zero, add_zero]
      rfl
    · have h11 : (1 : ZMod 2) + 1 = 0 := by decide
      rw [hc, zero_add, h11]
      exact splitShape_comm _ _ _ _

/-- Two subcubes with the same free set whose fixed values agree outside `j` name the same
points of their blocks in direction `j`. Added at the proof stage. -/
theorem ptAux_congr (d : ℕ) {S S' : Subcube n} {j : Fin n} (hf : S.free = S'.free)
    (hb : ∀ k, k ≠ j → S.base k = S'.base k) (ℓ : Labelling n) :
    ptAux d S j ℓ = ptAux d S' j ℓ := by
  induction d generalizing S S' ℓ with
  | zero =>
    have h : Edge.mk j S.base = Edge.mk j S'.base := Edge.mk_eq_mk_of_eq_off hb
    show ((Edge.mk j S.base, ℓ (Edge.mk j S.base)) : Atom n) =
      (Edge.mk j S'.base, ℓ (Edge.mk j S'.base))
    rw [h]
  | succ d ih =>
    have key : ∀ (i : Fin n) (b : ZMod 2) (m : Labelling n),
        ptAux d (S.half i b) j m = ptAux d (S'.half i b) j m := by
      intro i b m
      apply ih
      · simp [Subcube.half, hf]
      · intro k hk
        simp only [Subcube.half, Function.update_apply]
        split_ifs
        · rfl
        · exact hb k hk
    simp only [ptAux, key, hf]

/-- The two halves of a split name the same point of the block they share, for every
labelling: $\mathrm{pt}_{C^0_i, i}(\ell) = \mathrm{pt}_{C^1_i, i}(\ell)$. -/
theorem ptAux_half_zero_eq_half_one (d : ℕ) (C : Subcube n) (i : Fin n) (ℓ : Labelling n) :
    ptAux d (C.half i 0) i ℓ = ptAux d (C.half i 1) i ℓ :=
  ptAux_congr (S := C.half i 0) (S' := C.half i 1) d rfl
    (fun k hk => by simp [Subcube.half, Function.update_of_ne hk]) ℓ

/-- The two halves of a split define the same two points for the block they share. -/
theorem points_half_zero_eq_half_one (C : Subcube n) (i : Fin n) :
    points (C.half i 0) i = points (C.half i 1) i := by
  unfold points ptsAux
  simp only [ptAux_half_zero_eq_half_one]
  rfl

/-- Points of different blocks are different. Stronger than the note's "points of disjoint
blocks are distinct": two different blocks of one direction and one dimension may overlap. -/
theorem ptAux_ne_of_ne (d : ℕ) (S S' : Subcube n) (hS : S.dim = d) (hS' : S'.dim = d)
    {j j' : Fin n} (hj : j ∉ S.free) (hj' : j' ∉ S'.free) (hne : S.block j ≠ S'.block j')
    (ℓ ℓ' : Labelling n) :
    ptAux d S j ℓ ≠ ptAux d S' j' ℓ' := by
  intro h
  have := congrArg (pointSupport d) h
  rw [pointSupport_ptAux d hS hj, pointSupport_ptAux d hS' hj'] at this
  exact hne this

end ComplexityTrails.CFI.Hypercube

/-! ## Axiom audit -/

#print axioms ComplexityTrails.CFI.Hypercube.ptAux_succ
#print axioms ComplexityTrails.CFI.Hypercube.pt_eq_pt_iff
#print axioms ComplexityTrails.CFI.Hypercube.card_points
#print axioms ComplexityTrails.CFI.Hypercube.pt_update_ne
#print axioms ComplexityTrails.CFI.Hypercube.points_eq_pair
#print axioms ComplexityTrails.CFI.Hypercube.map_flipAtom_ptAux
#print axioms ComplexityTrails.CFI.Hypercube.image_flipAtom_ptsAux
#print axioms ComplexityTrails.CFI.Hypercube.map_cubeAut_ptAux
#print axioms ComplexityTrails.CFI.Hypercube.ptAux_half_zero_eq_half_one
#print axioms ComplexityTrails.CFI.Hypercube.points_half_zero_eq_half_one
#print axioms ComplexityTrails.CFI.Hypercube.ptAux_ne_of_ne
