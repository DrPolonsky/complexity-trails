/-
Issue L-06. Released under the Apache License 2.0; see `lean/LICENSE`.
-/
module

public import ComplexityTrails.CFI.Hypercube.Points
public import ComplexityTrails.CFI.Hypercube.Aut

/-!
# The table over subcubes, the join, and the read-out (note A-04, part 3.2, Lemma B)

For each subcube $C$ the entry $\nu_C$ is a set of tuples; a tuple is a set
$\{q_j : j \in O(C)\}$ with $q_j$ a point of the block $E_j(C)$.
* Leaves: $\nu_{\{v\}} = \tau^t_v$.
* Split $i \in D(C)$ with halves $C^0, C^1$:
  $$\nu^{(i)}_C = \bigl\{\{q_j\}_{j\in O(C)} : \exists p\ \{p\}\cup\{a_j\}_j \in \nu_{C^0},\
  \{p\}\cup\{b_j\}_j \in \nu_{C^1},\ q_j = a_j \cdot_i b_j\bigr\},$$
  where $a_j \cdot_i b_j$ is the point of $E_j(C)$ whose split-$i$ element contains
  $\{a_j, b_j\}$.
* $\nu_C = \mathrm{TheUnique}\{\nu^{(i)}_C : i \in D(C)\}$.
* Read-out: accept iff $\nu_V \ne \emptyset$.

## Main definitions

* `ComplexityTrails.CFI.Hypercube.joinTuple d C i τ₀ τ₁`: the tuple $\{a_j \cdot_i b_j\}_j$.
* `ComplexityTrails.CFI.Hypercube.join d C i ν₀ ν₁`: $\nu^{(i)}_C$ from the entries of the
  halves.
* `ComplexityTrails.CFI.Hypercube.entryAux t d C`: $\nu_C$, with `d` standing for $\dim C$.
* `ComplexityTrails.CFI.Hypercube.splitEntry t d C i`: $\nu^{(i)}_C$, with `d + 1` standing
  for $\dim C$.
* `ComplexityTrails.CFI.Hypercube.entry t C`, `accepts t`: $\nu_C$ and the read-out.
* `ComplexityTrails.CFI.Hypercube.tuplesOfValue t d C`: the right-hand side of Lemma B, the
  tuples $\{\mathrm{pt}_{C,j}(\ell)\}_{j\in O(C)}$ over the labellings $\ell$ with
  $\sum_{e\in\delta(C)}\ell(e) = \sum_{v\in C}t(v)$.

## Main statements

* `entryAux_eq_tuplesOfValue`, `splitEntry_eq_tuplesOfValue` (Lemma B).
* `splitEntry_eq_splitEntry`, `entryAux_succ_eq_splitEntry` (the join): the entry does not
  depend on the split, and TheUnique succeeds.
* `card_entry` (Lemma B): $|\nu_C| = 2^{k-1}$ for $k = |O(C)| \ge 1$.
* `entry_top` (Lemma B): $\nu_V = \{\emptyset\}$ if $\sum_V t = 0$, and $\emptyset$ otherwise.
* `accepts_iff` (**Theorem**): the procedure accepts iff the total charge is even.
* `map_flipAtom_entryAux`, `map_cubeAut_entryAux`: equivariance of the entries under flips
  and lifted cube automorphisms.
* `entry_family_invariant`: for an atom bijection $\rho_F\hat\pi$ with
  $\partial F = t + \pi t$, each entry $\nu_C$ goes to $\nu_{\pi C}$. This is the formal form
  of "no order and no choice".
* `image_input_self`: such a bijection maps the input to itself.
* `exists_eq_flipAtom_comp_cubeAut` ($n \ge 3$; from note part 1, not audited under A-04):
  every bijection of the atoms that maps the input to itself is of that form. Proved at stage
  L-07 from `input_aut_eq_flipAtom_comp_cubeAut` (`Aut.lean`).
* `entry_family_invariant_of_input` ($n \ge 3$): invariance under every automorphism of the
  input.

## Implementation notes

* The note's "$\exists p$, $\{p\} \cup \{a_j\}_j \in \nu_{C^0}$ and $\{p\} \cup \{b_j\}_j \in
  \nu_{C^1}$" is: a tuple `τ₀ ∈ ν₀` and a tuple `τ₁ ∈ ν₁` with a common element `p` that is a
  point of the shared block $E_i(C^0) = E_i(C^1)$. The components $a_j$, $b_j$ are the
  elements of `τ₀`, `τ₁` that are points of $E_j(C^0)$, $E_j(C^1)$.
* $q_j = a_j \cdot_i b_j$ is taken as every point `q` of $E_j(C)$ with an element containing
  $\{a_j, b_j\}$. The note says "the split-$i$ element"; an element of `q` containing such a
  pair can only be its split-$i$ element (by the supports of the atoms), and Lemma A makes `q`
  unique. Both facts are consequences, not part of the definition.
* Lemma B's right-hand side uses $\mathrm{val}(q)$ via a reference labelling. Here it is the
  image of the labellings of the right boundary sum; the two agree by Lemma A, since the
  blocks of the boundary are disjoint. No reference labelling appears in a definition.

## References

Note `notes/a/A-04-hypercube-dp.md` of Team A, part 3.2, read in full; audits
`ledger/2026-12-07-A-04-auditor-1.md` (section 3) and `ledger/2026-12-07-A-04-auditor-2.md`
of Team A, read in full.

## Status

Issue L-06. Statements reviewed (`ledger/2026-12-07-L-06-auditor-1.md`, pass). Proof stage,
run 3 and issue L-07: every statement of this file has a proof and no `sorry` remains.
`exists_eq_flipAtom_comp_cubeAut` was closed at stage L-07 (proof in `Aut.lean`). Proofs
audited: `ledger/2026-12-07-L-06-auditor-2.md`, `ledger/2026-12-07-L-06-auditor-3.md` and
`ledger/2026-12-07-L-07-auditor-1.md`, all pass; checked again, unchanged, in the audit of L-08.
Auxiliary lemmas marked "added at the proof stage" or "added at stage L-07" are not part of
the review. Statuses are recorded in `ledger/`.
-/

@[expose] public section

namespace ComplexityTrails.CFI.Hypercube

open Finset

variable {n : ℕ}

/-- The joined tuple $\{a_j \cdot_i b_j\}_{j \in O(C)}$ of a tuple `τ₀` of the half $C^0_i$ and
a tuple `τ₁` of the half $C^1_i$, with `d + 1` standing for $\dim C$. -/
def joinTuple (d : ℕ) (C : Subcube n) (i : Fin n) (τ₀ τ₁ : Finset (PointTy (Atom n) d)) :
    Finset (PointTy (Atom n) (d + 1)) :=
  C.outer.biUnion fun j =>
    (ptsAux (d + 1) C j).filter fun q =>
      ∃ a ∈ τ₀ ∩ ptsAux d (C.half i 0) j, ∃ b ∈ τ₁ ∩ ptsAux d (C.half i 1) j,
        ∃ x ∈ PointTy.splitElems q, ({a, b} : Finset (PointTy (Atom n) d)) ∈ x

/-- The join $\nu^{(i)}_C$ of the entries `ν₀`, `ν₁` of the two halves along `i`: all pairs of
tuples with a common point `p` of the shared block $E_i(C^0_i)$, each joined by `joinTuple`.
The common `p` is the equality test of the note. -/
def join (d : ℕ) (C : Subcube n) (i : Fin n) (ν₀ ν₁ : Finset (Finset (PointTy (Atom n) d))) :
    Finset (Finset (PointTy (Atom n) (d + 1))) :=
  ((ν₀ ×ˢ ν₁).filter fun τ => ∃ p ∈ ptsAux d (C.half i 0) i, p ∈ τ.1 ∧ p ∈ τ.2).image
    fun τ => joinTuple d C i τ.1 τ.2

/-- The entry $\nu_C$, with `d` standing for $\dim C$: $\tau^t_v$ at a vertex, and TheUnique
of the joins over all splits above. -/
def entryAux (t : Charge n) : (d : ℕ) → Subcube n → Finset (Finset (PointTy (Atom n) d))
  | 0, C => gadget t C.base
  | d + 1, C => theUnique <| C.free.image fun i =>
      join d C i (entryAux t d (C.half i 0)) (entryAux t d (C.half i 1))

/-- The split entry $\nu^{(i)}_C$, with `d + 1` standing for $\dim C$. -/
def splitEntry (t : Charge n) (d : ℕ) (C : Subcube n) (i : Fin n) :
    Finset (Finset (PointTy (Atom n) (d + 1))) :=
  join d C i (entryAux t d (C.half i 0)) (entryAux t d (C.half i 1))

/-- The entry $\nu_C$. -/
def entry (t : Charge n) (C : Subcube n) : Finset (Finset (PointTy (Atom n) C.dim)) :=
  entryAux t C.dim C

/-- The read-out: accept iff $\nu_V \ne \emptyset$. -/
def accepts (t : Charge n) : Prop := (entry t (Subcube.top n)).Nonempty

instance (t : Charge n) : Decidable (accepts t) :=
  inferInstanceAs (Decidable (entry t (Subcube.top n)).Nonempty)

/-- The right-hand side of Lemma B: the tuples $\{\mathrm{pt}_{C,j}(\ell)\}_{j \in O(C)}$ of
all labellings with $\sum_{e \in \delta(C)} \ell(e) = \sum_{v \in C} t(v)$, with `d` standing
for $\dim C$. -/
def tuplesOfValue (t : Charge n) (d : ℕ) (C : Subcube n) :
    Finset (Finset (PointTy (Atom n) d)) :=
  (univ.filter fun ℓ : Labelling n => ∑ e ∈ C.boundary, ℓ e = chargeSum t C).image
    fun ℓ => C.outer.image fun j => ptAux d C j ℓ

/-- The recursion step through `splitEntry`. Proof: one line. -/
theorem entryAux_succ (t : Charge n) (d : ℕ) (C : Subcube n) :
    entryAux t (d + 1) C = theUnique (C.free.image fun i => splitEntry t d C i) :=
  rfl

/-! ### Auxiliary lemmas for Lemma B, added at the proof stage -/

theorem ptAux_eq_of_eqOn {d : ℕ} {S : Subcube n} (hd : S.dim = d) {j : Fin n}
    (hj : j ∉ S.free) {ℓ ℓ' : Labelling n} (h : ∀ e ∈ S.block j, ℓ e = ℓ' e) :
    ptAux d S j ℓ = ptAux d S j ℓ' :=
  (ptAux_eq_ptAux_iff d hd hj ℓ ℓ').2 (Finset.sum_congr rfl h)

/-- A tuple meets the points of one of its blocks in exactly its component there. -/
theorem tuple_inter_ptsAux {d : ℕ} {T : Subcube n} (hd : T.dim = d) {j : Fin n}
    (hj : j ∈ T.outer) (m : Labelling n) :
    (T.outer.image fun k => ptAux d T k m) ∩ ptsAux d T j = {ptAux d T j m} := by
  ext r
  simp only [Finset.mem_inter, Finset.mem_image, Finset.mem_singleton]
  constructor
  · rintro ⟨⟨k, hk, rfl⟩, hr⟩
    obtain ⟨m', hm'⟩ := mem_ptsAux.1 hr
    have hk' : k ∉ T.free := Finset.mem_compl.1 hk
    have hj' : j ∉ T.free := Finset.mem_compl.1 hj
    have := congrArg (pointSupport d) hm'
    rw [pointSupport_ptAux d hd hj', pointSupport_ptAux d hd hk'] at this
    have hkj : k = j := by
      have he := mk_base_mem_block T k
      rw [← this] at he
      exact Subcube.dir_of_mem_block he
    subst hkj
    rfl
  · rintro rfl
    exact ⟨⟨j, hj, rfl⟩, ptAux_mem_ptsAux _ _ _ _⟩

/-- The pair of points of `ℓ` on the two halves lies in a split element of the point of `m`
iff `ℓ` and `m` have the same sum on the block. -/
theorem exists_pair_mem_iff {d : ℕ} {C : Subcube n} (hd : C.dim = d + 1) {j i : Fin n}
    (hj : j ∉ C.free) (hi : i ∈ C.free) (m ℓ : Labelling n) :
    (∃ x ∈ PointTy.splitElems (ptAux (d + 1) C j m),
      ({ptAux d (C.half i 0) j ℓ, ptAux d (C.half i 1) j ℓ} : Finset (PointTy (Atom n) d)) ∈ x)
      ↔ ∑ e ∈ C.block j, m e = ∑ e ∈ C.block j, ℓ e := by
  have hIH : ∀ i ∈ C.free, ∀ b (m m' : Labelling n),
      ptAux d (C.half i b) j m = ptAux d (C.half i b) j m' ↔
        ∑ e ∈ (C.half i b).block j, m e = ∑ e ∈ (C.half i b).block j, m' e :=
    fun i hi b => ptAux_eq_ptAux_iff d (dim_half hd hi b) (not_mem_free_half hj i b)
  constructor
  · rintro ⟨x, hx, hab⟩
    rw [ptAux_succ, PointTy.splitElems_ofSplitElems, Finset.mem_image] at hx
    obtain ⟨i', hi', rfl⟩ := hx
    obtain ⟨p, hp, q, hq, hpq, hcase⟩ := mem_splitElem.1 hab
    have ha : ptAux d (C.half i 0) j ℓ ∈ ({p, q} : Finset _) := hpq ▸ by simp
    have hb : ptAux d (C.half i 1) j ℓ ∈ ({p, q} : Finset _) := hpq ▸ by simp
    simp only [Finset.mem_insert, Finset.mem_singleton] at ha hb
    have hp0 : ptAux d (C.half i 0) j ℓ = p ∧ i' = i := by
      rcases ha with ha | ha
      · have := eq_of_ptsAux_half_eq hd hj hi hi' (ptAux_mem_ptsAux _ _ _ _) hp ha
        exact ⟨ha, (Prod.mk.inj this).1.symm⟩
      · have := eq_of_ptsAux_half_eq hd hj hi hi' (ptAux_mem_ptsAux _ _ _ _) hq ha
        exact absurd (Prod.mk.inj this).2 (by decide)
    obtain ⟨hap, rfl⟩ := hp0
    have hbq : ptAux d (C.half i' 1) j ℓ = q := by
      rcases hb with hb | hb
      · have := eq_of_ptsAux_half_eq hd hj hi' hi' (ptAux_mem_ptsAux _ _ _ _) hp hb
        exact absurd (Prod.mk.inj this).2 (by decide)
      · exact hb
    subst hap hbq
    rw [sum_block_half hi' hj m, sum_block_half hi' hj ℓ]
    rcases hcase with ⟨h0, h1⟩ | ⟨h0, h1⟩
    · rw [(hIH i' hi' 0 _ _).1 h0, (hIH i' hi' 1 _ _).1 h1]
    · exact zmod2_add_eq_add (fun h => h0 ((hIH i' hi' 0 _ _).2 h.symm))
        (fun h => h1 ((hIH i' hi' 1 _ _).2 h.symm))
  · intro h
    rw [(ptAux_eq_ptAux_iff (d + 1) hd hj m ℓ).2 h]
    refine ⟨splitElem d C j i ℓ, ?_, by simp [splitElem]⟩
    rw [ptAux_succ, PointTy.splitElems_ofSplitElems]
    exact Finset.mem_image_of_mem _ hi

theorem ptsAux_half_zero_eq_half_one (d : ℕ) (C : Subcube n) (i : Fin n) :
    ptsAux d (C.half i 0) i = ptsAux d (C.half i 1) i := by
  unfold ptsAux
  simp only [ptAux_half_zero_eq_half_one]

/-- The joined tuple of two tuples of labellings `m₀`, `m₁` is the tuple of a labelling `ℓ`
that agrees with `m₀` on the blocks of the half `0` and with `m₁` on those of the half `1`. -/
theorem joinTuple_eq {d : ℕ} {C : Subcube n} (hd : C.dim = d + 1) {i : Fin n}
    (hi : i ∈ C.free) (m₀ m₁ ℓ : Labelling n)
    (h₀ : ∀ j ∈ C.outer, ∀ e ∈ (C.half i 0).block j, m₀ e = ℓ e)
    (h₁ : ∀ j ∈ C.outer, ∀ e ∈ (C.half i 1).block j, m₁ e = ℓ e) :
    joinTuple d C i ((C.half i 0).outer.image fun k => ptAux d (C.half i 0) k m₀)
        ((C.half i 1).outer.image fun k => ptAux d (C.half i 1) k m₁) =
      C.outer.image fun j => ptAux (d + 1) C j ℓ := by
  ext q
  simp only [joinTuple, Finset.mem_biUnion, Finset.mem_filter, Finset.mem_image]
  apply exists_congr
  intro j
  apply and_congr_right
  intro hj
  have hj' : j ∉ C.free := Finset.mem_compl.1 hj
  have hj0 : j ∈ (C.half i 0).outer := by
    rw [Subcube.outer_half hi]; exact Finset.mem_insert_of_mem hj
  have hj1 : j ∈ (C.half i 1).outer := by
    rw [Subcube.outer_half hi]; exact Finset.mem_insert_of_mem hj
  rw [tuple_inter_ptsAux (dim_half hd hi 0) hj0, tuple_inter_ptsAux (dim_half hd hi 1) hj1,
    ptAux_eq_of_eqOn (dim_half hd hi 0) (not_mem_free_half hj' i 0) (h₀ j hj),
    ptAux_eq_of_eqOn (dim_half hd hi 1) (not_mem_free_half hj' i 1) (h₁ j hj)]
  simp only [Finset.mem_singleton, exists_eq_left]
  constructor
  · rintro ⟨hq, hx⟩
    obtain ⟨m, rfl⟩ := mem_ptsAux.1 hq
    exact ((ptAux_eq_ptAux_iff (d + 1) hd hj' _ _).2
      ((exists_pair_mem_iff hd hj' hi m ℓ).1 hx)).symm
  · rintro rfl
    exact ⟨ptAux_mem_ptsAux _ _ _ _, (exists_pair_mem_iff hd hj' hi ℓ ℓ).2 rfl⟩

/-- The equality test of the join, on tuples of labellings. -/
theorem exists_common_iff {d : ℕ} {C : Subcube n} (hd : C.dim = d + 1) {i : Fin n}
    (hi : i ∈ C.free) (m₀ m₁ : Labelling n) :
    (∃ p ∈ ptsAux d (C.half i 0) i,
        p ∈ ((C.half i 0).outer.image fun k => ptAux d (C.half i 0) k m₀) ∧
        p ∈ ((C.half i 1).outer.image fun k => ptAux d (C.half i 1) k m₁)) ↔
      ptAux d (C.half i 0) i m₀ = ptAux d (C.half i 0) i m₁ := by
  have hi0 : i ∈ (C.half i 0).outer := by rw [Subcube.outer_half hi]; simp
  have hi1 : i ∈ (C.half i 1).outer := by rw [Subcube.outer_half hi]; simp
  constructor
  · rintro ⟨p, hp, h0, h1⟩
    have e0 : p ∈ (C.half i 0).outer.image (fun k => ptAux d (C.half i 0) k m₀) ∩
        ptsAux d (C.half i 0) i := Finset.mem_inter.2 ⟨h0, hp⟩
    rw [ptsAux_half_zero_eq_half_one] at hp
    have e1 : p ∈ (C.half i 1).outer.image (fun k => ptAux d (C.half i 1) k m₁) ∩
        ptsAux d (C.half i 1) i := Finset.mem_inter.2 ⟨h1, hp⟩
    rw [tuple_inter_ptsAux (dim_half hd hi 0) hi0, Finset.mem_singleton] at e0
    rw [tuple_inter_ptsAux (dim_half hd hi 1) hi1, Finset.mem_singleton] at e1
    rw [← e0, e1, ptAux_half_zero_eq_half_one]
  · intro h
    refine ⟨ptAux d (C.half i 0) i m₀, ptAux_mem_ptsAux _ _ _ _,
      Finset.mem_image_of_mem _ hi0, ?_⟩
    rw [h, ptAux_half_zero_eq_half_one]
    exact Finset.mem_image_of_mem _ hi1

theorem zmod2_cancel (c a b : ZMod 2) : c + a + (c + b) = a + b := by
  revert c a b; decide

theorem zmod2_add_one_of_ne {x y : ZMod 2} (h : x ≠ y) : x + 1 = y := by
  revert x y; decide

theorem zmod2_transfer {x a₀ a₁ s₀ s₁ : ZMod 2} (h₀ : x + a₀ = s₀) (h : a₀ + a₁ = s₀ + s₁) :
    x + a₁ = s₁ := by
  revert x a₀ a₁ s₀ s₁; decide

theorem chargeSum_half (t : Charge n) {C : Subcube n} {i : Fin n} (hi : i ∈ C.free) :
    chargeSum t C = chargeSum t (C.half i 0) + chargeSum t (C.half i 1) := by
  unfold chargeSum
  rw [Subcube.verts_eq_union_half hi, Finset.sum_union]
  rw [Finset.disjoint_left]
  intro x h0 h1
  rw [Subcube.verts_half hi, Finset.mem_filter] at h0 h1
  exact absurd (h0.2.symm.trans h1.2) (by decide)

theorem sum_boundary_half {C : Subcube n} {i : Fin n} (hi : i ∈ C.free) (b : ZMod 2)
    (m : Labelling n) :
    ∑ e ∈ (C.half i b).boundary, m e =
      ∑ e ∈ (C.half i b).block i, m e + ∑ j ∈ C.outer, ∑ e ∈ (C.half i b).block j, m e := by
  rw [Subcube.sum_boundary, Subcube.outer_half hi, Finset.sum_insert]
  simp [Subcube.outer, hi]

/-- The join of the right-hand sides of Lemma B is the right-hand side of Lemma B. -/
theorem join_tuplesOfValue (t : Charge n) {d : ℕ} {C : Subcube n} (hd : C.dim = d + 1)
    {i : Fin n} (hi : i ∈ C.free) :
    join d C i (tuplesOfValue t d (C.half i 0)) (tuplesOfValue t d (C.half i 1)) =
      tuplesOfValue t (d + 1) C := by
  have hiC : i ∉ C.outer := by simp [Subcube.outer, hi]
  have hblock : ∀ j ∈ C.outer, j ≠ i := fun j hj h => hiC (h ▸ hj)
  ext τ
  simp only [join, tuplesOfValue, Finset.mem_image, Finset.mem_filter, Finset.mem_product,
    Finset.mem_univ, true_and, Prod.exists]
  constructor
  · rintro ⟨τ₀, τ₁, ⟨⟨⟨m₀, hm₀, rfl⟩, ⟨m₁, hm₁, rfl⟩⟩, hp⟩, rfl⟩
    rw [exists_common_iff hd hi] at hp
    let ℓ : Labelling n := fun e => if e.low i = 0 then m₀ e else m₁ e
    have h₀ : ∀ j ∈ C.outer, ∀ e ∈ (C.half i 0).block j, m₀ e = ℓ e := by
      intro j hj e he
      have := Subcube.low_of_mem_block_half hi (hblock j hj).symm he
      simp [ℓ, this]
    have h₁ : ∀ j ∈ C.outer, ∀ e ∈ (C.half i 1).block j, m₁ e = ℓ e := by
      intro j hj e he
      have := Subcube.low_of_mem_block_half hi (hblock j hj).symm he
      simp [ℓ, this]
    refine ⟨ℓ, ?_, (joinTuple_eq hd hi m₀ m₁ ℓ h₀ h₁).symm⟩
    have hcut := (ptAux_eq_ptAux_iff d (dim_half hd hi 0) (by simp [Subcube.half]) m₀ m₁).1 hp
    rw [Subcube.block_half_zero_eq_half_one] at hcut
    rw [sum_boundary_half hi 0, Subcube.block_half_zero_eq_half_one] at hm₀
    rw [sum_boundary_half hi 1] at hm₁
    rw [Subcube.sum_boundary, chargeSum_half t hi, ← hm₀, ← hm₁, hcut, zmod2_cancel,
      ← Finset.sum_add_distrib]
    apply Finset.sum_congr rfl
    intro j hj
    rw [sum_block_half hi (Finset.mem_compl.1 hj),
      Finset.sum_congr rfl (h₀ j hj), Finset.sum_congr rfl (h₁ j hj)]
  · rintro ⟨ℓ, hℓ, rfl⟩
    -- correct `ℓ` on the cut block so that both halves get their own charge
    set c := ∑ e ∈ (C.half i 0).block i, ℓ e
    set A₀ := ∑ j ∈ C.outer, ∑ e ∈ (C.half i 0).block j, ℓ e
    set A₁ := ∑ j ∈ C.outer, ∑ e ∈ (C.half i 1).block j, ℓ e
    have e₀ := mk_base_mem_block (C.half i 0) i
    let ℓ' : Labelling n :=
      if c + A₀ = chargeSum t (C.half i 0) then ℓ
      else Function.update ℓ (Edge.mk i (C.half i 0).base)
        (ℓ (Edge.mk i (C.half i 0).base) + 1)
    have hoff : ∀ j ∈ C.outer, ∀ b, ∀ e ∈ (C.half i b).block j, ℓ' e = ℓ e := by
      intro j hj b e he
      simp only [ℓ']
      split_ifs
      · rfl
      · rw [Function.update_of_ne]
        intro h
        have h1 := Subcube.dir_of_mem_block he
        rw [h] at h1
        exact hblock j hj (h1.symm.trans rfl)
    have hc' : ∑ e ∈ (C.half i 0).block i, ℓ' e + A₀ = chargeSum t (C.half i 0) := by
      simp only [ℓ']
      split_ifs with h
      · exact h
      · rw [sum_update_add_one e₀, add_right_comm]
        exact zmod2_add_one_of_ne h
    have hA : A₀ + A₁ = chargeSum t (C.half i 0) + chargeSum t (C.half i 1) := by
      rw [← chargeSum_half t hi, ← hℓ, Subcube.sum_boundary, ← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl
      intro j hj
      rw [sum_block_half hi (Finset.mem_compl.1 hj)]
    have hA₀ : ∑ j ∈ C.outer, ∑ e ∈ (C.half i 0).block j, ℓ' e = A₀ :=
      Finset.sum_congr rfl fun j hj => Finset.sum_congr rfl (hoff j hj 0)
    have hA₁ : ∑ j ∈ C.outer, ∑ e ∈ (C.half i 1).block j, ℓ' e = A₁ :=
      Finset.sum_congr rfl fun j hj => Finset.sum_congr rfl (hoff j hj 1)
    have h0sum : ∑ e ∈ (C.half i 0).boundary, ℓ' e = chargeSum t (C.half i 0) := by
      rw [sum_boundary_half hi 0, hA₀, hc']
    have h1sum : ∑ e ∈ (C.half i 1).boundary, ℓ' e = chargeSum t (C.half i 1) := by
      rw [sum_boundary_half hi 1, hA₁, ← Subcube.block_half_zero_eq_half_one]
      exact zmod2_transfer hc' hA
    exact ⟨_, _, ⟨⟨⟨ℓ', h0sum, rfl⟩, ⟨ℓ', h1sum, rfl⟩⟩, (exists_common_iff hd hi ℓ' ℓ').2 rfl⟩,
      joinTuple_eq hd hi ℓ' ℓ' ℓ (fun j hj e he => hoff j hj 0 e he)
        (fun j hj e he => hoff j hj 1 e he)⟩

/-- The sum of $\partial F$ over a subcube is the sum of `F` over its boundary (inner edges
count twice). Added at the proof stage. -/
theorem chargeSum_bdry (F : Edge n → ZMod 2) {d : ℕ} {C : Subcube n} (hd : C.dim = d) :
    chargeSum (bdry F) C = ∑ e ∈ C.boundary, F e := by
  induction d generalizing C with
  | zero =>
    have hf : C.free = ∅ := Finset.card_eq_zero.1 hd
    have hout : C.outer = univ := by simp [Subcube.outer, hf]
    have hv := Subcube.verts_of_dim_zero hd
    rw [Subcube.sum_boundary, hout]
    simp [chargeSum, hv, bdry, Subcube.block]
  | succ d ih =>
    obtain ⟨i, hi⟩ := free_nonempty hd
    rw [chargeSum_half _ hi, ih (dim_half hd hi 0), ih (dim_half hd hi 1),
      sum_boundary_half hi 0, sum_boundary_half hi 1,
      Subcube.block_half_zero_eq_half_one, zmod2_cancel, ← Finset.sum_add_distrib,
      Subcube.sum_boundary]
    apply Finset.sum_congr rfl
    intro j hj
    rw [sum_block_half hi (Finset.mem_compl.1 hj)]

/-- **Lemma B**, for the entry. -/
theorem entryAux_eq_tuplesOfValue (t : Charge n) (d : ℕ) (C : Subcube n) (hd : C.dim = d) :
    entryAux t d C = tuplesOfValue t d C := by
  induction d generalizing C with
  | zero =>
    have hf : C.free = ∅ := Finset.card_eq_zero.1 hd
    have hout : C.outer = univ := by simp [Subcube.outer, hf]
    have hv := Subcube.verts_of_dim_zero hd
    have hblk : ∀ j, C.block j = {Edge.mk j C.base} := by simp [Subcube.block, hv]
    have hsum : ∀ ℓ : Labelling n, ∑ e ∈ C.boundary, ℓ e = ∑ j, ℓ (Edge.mk j C.base) := by
      intro ℓ
      rw [Subcube.sum_boundary, hout]
      simp [hblk]
    have hcs : chargeSum t C = t C.base := by simp [chargeSum, hv]
    show gadget t C.base = tuplesOfValue t 0 C
    unfold gadget tuplesOfValue nbhd
    apply Finset.Subset.antisymm
    · intro τ hτ
      obtain ⟨g, hg, rfl⟩ := Finset.mem_image.1 hτ
      rw [Finset.mem_filter] at hg
      apply Finset.mem_image.2
      refine ⟨fun e => g e.dir, Finset.mem_filter.2 ⟨Finset.mem_univ _, ?_⟩, ?_⟩
      · rw [hsum, hcs]; exact hg.2
      · rw [hout]; rfl
    · intro τ hτ
      obtain ⟨ℓ, hℓ, rfl⟩ := Finset.mem_image.1 hτ
      rw [Finset.mem_filter, hsum, hcs] at hℓ
      apply Finset.mem_image.2
      refine ⟨fun j => ℓ (Edge.mk j C.base), Finset.mem_filter.2 ⟨Finset.mem_univ _, hℓ.2⟩, ?_⟩
      rw [hout]; rfl
  | succ d ih =>
    obtain ⟨i0, hi0⟩ := free_nonempty hd
    have hs : ∀ i ∈ C.free, splitEntry t d C i = tuplesOfValue t (d + 1) C := by
      intro i hi
      unfold splitEntry
      rw [ih _ (dim_half hd hi 0), ih _ (dim_half hd hi 1), join_tuplesOfValue t hd hi]
    rw [entryAux_succ, Finset.image_congr (g := fun _ => tuplesOfValue t (d + 1) C) hs,
      Finset.image_const ⟨i0, hi0⟩, theUnique_singleton]

/-- **Lemma B**, for every split: $\nu^{(i)}_C$ is the set of tuples of the right value. -/
theorem splitEntry_eq_tuplesOfValue (t : Charge n) (d : ℕ) (C : Subcube n)
    (hd : C.dim = d + 1) {i : Fin n} (hi : i ∈ C.free) :
    splitEntry t d C i = tuplesOfValue t (d + 1) C := by
  unfold splitEntry
  rw [entryAux_eq_tuplesOfValue t d _ (dim_half hd hi 0),
    entryAux_eq_tuplesOfValue t d _ (dim_half hd hi 1), join_tuplesOfValue t hd hi]

/-- The entry does not depend on the split. -/
theorem splitEntry_eq_splitEntry (t : Charge n) (d : ℕ) (C : Subcube n)
    (hd : C.dim = d + 1) {i i' : Fin n} (hi : i ∈ C.free) (hi' : i' ∈ C.free) :
    splitEntry t d C i = splitEntry t d C i' := by
  rw [splitEntry_eq_tuplesOfValue t d C hd hi, splitEntry_eq_tuplesOfValue t d C hd hi']

/-- TheUnique succeeds: the entry is the split entry of every split. -/
theorem entryAux_succ_eq_splitEntry (t : Charge n) (d : ℕ) (C : Subcube n)
    (hd : C.dim = d + 1) {i : Fin n} (hi : i ∈ C.free) :
    entryAux t (d + 1) C = splitEntry t d C i := by
  rw [entryAux_eq_tuplesOfValue t (d + 1) C hd, splitEntry_eq_tuplesOfValue t d C hd hi]

/-- Added at the proof stage. -/
theorem zmod2_add_add_self (x y : ZMod 2) : x + y + y = x := by
  revert x y; decide

/-- If an involution of `A` changes the value of `f`, each value is taken on half of `A`.
Added at the proof stage. -/
theorem card_filter_eq_half {α : Type} (A : Finset α) (f : α → ZMod 2) (g : α → α)
    (hg : ∀ a ∈ A, g a ∈ A) (hgg : ∀ a, g (g a) = a) (hf : ∀ a, f (g a) = f a + 1)
    (c : ZMod 2) : 2 * (A.filter fun a => f a = c).card = A.card := by
  have h11 : ∀ x : ZMod 2, x + 1 + 1 = x := by decide
  have hne : ∀ x y : ZMod 2, ¬ x = y ↔ x = y + 1 := by decide
  have h1 : (A.filter fun a => f a = c).card = (A.filter fun a => f a = c + 1).card := by
    apply Finset.card_nbij' g g
    · intro a ha
      rw [Finset.mem_coe, Finset.mem_filter] at ha ⊢
      exact ⟨hg a ha.1, by rw [hf, ha.2]⟩
    · intro a ha
      rw [Finset.mem_coe, Finset.mem_filter] at ha ⊢
      exact ⟨hg a ha.1, by rw [hf, ha.2, h11]⟩
    · intro a _
      exact hgg a
    · intro a _
      exact hgg a
  have h2 := Finset.card_filter_add_card_filter_not (s := A) (fun a => f a = c)
  simp only [hne] at h2
  omega

/-- Two maps with the same fibres on `s` have images of the same size. Added at the proof
stage. -/
theorem card_image_eq_of_iff {α β γ : Type} [DecidableEq β] [DecidableEq γ] (s : Finset α)
    (f : α → β) (g : α → γ) (h : ∀ a ∈ s, ∀ b ∈ s, f a = f b ↔ g a = g b) :
    (s.image f).card = (s.image g).card := by
  have e1 : (s.image fun a => (f a, g a)).image Prod.fst = s.image f := by
    rw [Finset.image_image]; rfl
  have e2 : (s.image fun a => (f a, g a)).image Prod.snd = s.image g := by
    rw [Finset.image_image]; rfl
  have i1 : Set.InjOn Prod.fst ((s.image fun a => (f a, g a) : Finset (β × γ)) : Set (β × γ)) := by
    intro x hx y hy hxy
    rw [Finset.mem_coe, Finset.mem_image] at hx hy
    obtain ⟨a, ha, rfl⟩ := hx
    obtain ⟨b, hb, rfl⟩ := hy
    simp only at hxy
    rw [hxy, (h a ha b hb).1 hxy]
  have i2 : Set.InjOn Prod.snd ((s.image fun a => (f a, g a) : Finset (β × γ)) : Set (β × γ)) := by
    intro x hx y hy hxy
    rw [Finset.mem_coe, Finset.mem_image] at hx hy
    obtain ⟨a, ha, rfl⟩ := hx
    obtain ⟨b, hb, rfl⟩ := hy
    simp only at hxy
    rw [hxy, (h a ha b hb).2 hxy]
  rw [← e1, ← e2, Finset.card_image_of_injOn i1, Finset.card_image_of_injOn i2]

/-- The vectors that vanish outside `O` number $2^{|O|}$. Added at the proof stage. -/
theorem card_filter_outer_zero (O : Finset (Fin n)) :
    (univ.filter fun s : Fin n → ZMod 2 => ∀ j, j ∉ O → s j = 0).card = 2 ^ O.card := by
  have h : (univ.filter fun s : Fin n → ZMod 2 => ∀ j, j ∉ O → s j = 0) =
      Fintype.piFinset fun j => if j ∈ O then (univ : Finset (ZMod 2)) else {0} := by
    ext s
    simp only [Finset.mem_filter, Finset.mem_univ, true_and, Fintype.mem_piFinset]
    apply forall_congr'
    intro j
    split_ifs with hj <;> simp [hj]
  rw [h, Fintype.card_piFinset]
  have h2 : ∀ j, (if j ∈ O then (univ : Finset (ZMod 2)) else {0}).card =
      if j ∈ O then 2 else 1 := by
    intro j
    split_ifs <;> simp [ZMod.card]
  simp only [h2]
  rw [Finset.prod_ite_mem, Finset.univ_inter, Finset.prod_const]

/-- The count of the right-hand side of Lemma B. Added at the proof stage. -/
theorem card_tuplesOfValue (t : Charge n) (C : Subcube n) (hC : C.dim < n) :
    (tuplesOfValue t C.dim C).card = 2 ^ (n - C.dim - 1) := by
  unfold tuplesOfValue
  have key : ∀ ℓ ℓ' : Labelling n,
      (C.outer.image fun j => ptAux C.dim C j ℓ) = (C.outer.image fun j => ptAux C.dim C j ℓ') ↔
        (fun j => if j ∈ C.outer then ∑ e ∈ C.block j, ℓ e else 0) =
          (fun j => if j ∈ C.outer then ∑ e ∈ C.block j, ℓ' e else 0) := by
    intro ℓ ℓ'
    constructor
    · intro h
      funext j
      split_ifs with hj
      · have h1 := tuple_inter_ptsAux rfl hj ℓ
        rw [h, tuple_inter_ptsAux rfl hj ℓ'] at h1
        exact (ptAux_eq_ptAux_iff C.dim rfl (Finset.mem_compl.1 hj) ℓ ℓ').1
          (Finset.singleton_injective h1).symm
      · rfl
    · intro h
      apply Finset.image_congr
      intro j hj
      have := congrFun h j
      simp only [show j ∈ C.outer from hj, ite_true] at this
      exact (ptAux_eq_ptAux_iff C.dim rfl (Finset.mem_compl.1 hj) ℓ ℓ').2 this
  rw [card_image_eq_of_iff _ _ _ (fun a _ b _ => key a b)]
  have hbd : ∀ ℓ : Labelling n, ∑ e ∈ C.boundary, ℓ e =
      ∑ j ∈ C.outer, (if j ∈ C.outer then ∑ e ∈ C.block j, ℓ e else 0) := by
    intro ℓ
    rw [Subcube.sum_boundary]
    exact Finset.sum_congr rfl fun j hj => (ite_eq_left hj).symm
  have himg : (univ.filter fun ℓ : Labelling n => ∑ e ∈ C.boundary, ℓ e = chargeSum t C).image
      (fun ℓ j => if j ∈ C.outer then ∑ e ∈ C.block j, ℓ e else 0) =
      (univ.filter fun s : Fin n → ZMod 2 => ∀ j, j ∉ C.outer → s j = 0).filter
        (fun s => ∑ j ∈ C.outer, s j = chargeSum t C) := by
    ext s
    simp only [Finset.mem_image, Finset.mem_filter, Finset.mem_univ, true_and]
    constructor
    · rintro ⟨ℓ, hℓ, rfl⟩
      refine ⟨fun j hj => ite_eq_right hj, ?_⟩
      rw [← hℓ, hbd]
    · rintro ⟨h0, hs⟩
      refine ⟨fun e => if e = Edge.mk e.dir C.base then s e.dir else 0, ?_, ?_⟩
      · have hsel : (fun j => if j ∈ C.outer then ∑ e ∈ C.block j,
            (fun e => if e = Edge.mk e.dir C.base then s e.dir else 0) e else 0) = s := by
          funext j
          split_ifs with hj
          · rw [Finset.sum_congr rfl (g := fun e => if e = Edge.mk j C.base then s j else 0)]
            · rw [Finset.sum_ite_eq', ite_eq_left (mk_base_mem_block C j)]
            · intro e he
              simp only [Subcube.dir_of_mem_block he]
          · exact (h0 j hj).symm
        rw [hbd, ← hs]
        exact congrArg (fun s' => ∑ j ∈ C.outer, s' j) hsel
      · funext j
        split_ifs with hj
        · rw [Finset.sum_congr rfl (g := fun e => if e = Edge.mk j C.base then s j else 0)]
          · rw [Finset.sum_ite_eq', ite_eq_left (mk_base_mem_block C j)]
          · intro e he
            simp only [Subcube.dir_of_mem_block he]
        · exact (h0 j hj).symm
  rw [himg]
  have hO : C.outer.card = n - C.dim := by
    simp [Subcube.outer, Finset.card_compl, Subcube.dim]
  obtain ⟨j0, hj0⟩ : C.outer.Nonempty := Finset.card_pos.1 (by omega)
  have hhalf := card_filter_eq_half
    (univ.filter fun s : Fin n → ZMod 2 => ∀ j, j ∉ C.outer → s j = 0)
    (fun s => ∑ j ∈ C.outer, s j) (fun s => s + Pi.single j0 1)
    (by
      intro s hs
      rw [Finset.mem_filter] at hs ⊢
      refine ⟨Finset.mem_univ _, fun j hj => ?_⟩
      have hjj : j ≠ j0 := fun h => hj (h ▸ hj0)
      simp [hs.2 j hj, hjj])
    (by
      intro s
      funext j
      simp only [Pi.add_apply]
      exact zmod2_add_add_self _ _)
    (by
      intro s
      simp only [Pi.add_apply, Finset.sum_add_distrib, Finset.sum_pi_single', ite_eq_left hj0])
    (chargeSum t C)
  rw [card_filter_outer_zero, hO] at hhalf
  have hp : 2 ^ (n - C.dim) = 2 * 2 ^ (n - C.dim - 1) := by
    rw [← pow_succ']
    congr 1
    omega
  rw [hp] at hhalf
  exact Nat.eq_of_mul_eq_mul_left (by norm_num) hhalf

/-- **Lemma B**, size: $|\nu_C| = 2^{k-1}$ when $k = |O(C)| \ge 1$. -/
theorem card_entry (t : Charge n) (C : Subcube n) (hC : C.dim < n) :
    (entry t C).card = 2 ^ (n - C.dim - 1) := by
  unfold entry
  rw [entryAux_eq_tuplesOfValue t C.dim C rfl]
  exact card_tuplesOfValue t C hC

/-- **Lemma B** at the top: $\nu_V = \{\emptyset\}$ if $\sum_V t = 0$, and $\emptyset$
otherwise. -/
theorem entry_top (t : Charge n) :
    entry t (Subcube.top n) = if ∑ v, t v = 0 then {∅} else ∅ := by
  unfold entry
  rw [entryAux_eq_tuplesOfValue t _ _ rfl]
  have hout : (Subcube.top n).outer = ∅ := by simp [Subcube.outer, Subcube.top]
  have hbd : (Subcube.top n).boundary = ∅ := by simp [Subcube.boundary, hout]
  have hcs : chargeSum t (Subcube.top n) = ∑ v, t v := by
    simp [chargeSum, Subcube.verts, Subcube.top]
  unfold tuplesOfValue
  ext τ
  simp only [Finset.mem_image, Finset.mem_filter, Finset.mem_univ, true_and, hout, hbd, hcs,
    Finset.sum_empty, Finset.image_empty]
  split_ifs with h
  · simp [h, eq_comm]
  · simp [Ne.symm h]

/-- **Theorem.** The procedure accepts iff the total charge is even. No bound on `n` is
needed for the table; the bound $n \ge 3$ of the note concerns reading the cube off the
unordered input, which is not formalized here. -/
theorem accepts_iff (t : Charge n) : accepts t ↔ ∑ v, t v = 0 := by
  unfold accepts
  rw [entry_top]
  split_ifs with h
  · simp [h]
  · simp [h]

/-- Equivariance of the entries under a flip: $\rho_F\,\nu^t_C = \nu^{t+\partial F}_C$. -/
theorem map_flipAtom_entryAux (F : Edge n → ZMod 2) (t : Charge n) (d : ℕ) (C : Subcube n)
    (hd : C.dim = d) :
    (entryAux t d C).image (fun τ => τ.image (PointTy.map (flipAtom F) d)) =
      entryAux (t + bdry F) d C := by
  rw [entryAux_eq_tuplesOfValue t d C hd, entryAux_eq_tuplesOfValue (t + bdry F) d C hd]
  unfold tuplesOfValue
  rw [Finset.image_image]
  have hcs : chargeSum (t + bdry F) C = chargeSum t C + ∑ e ∈ C.boundary, F e := by
    unfold chargeSum
    rw [← chargeSum_bdry F hd]
    simp only [Pi.add_apply, Finset.sum_add_distrib, chargeSum]
  ext τ
  simp only [Finset.mem_image, Finset.mem_filter, Finset.mem_univ, true_and,
    Function.comp_def, Finset.image_image, map_flipAtom_ptAux, hcs]
  constructor
  · rintro ⟨ℓ, hℓ, rfl⟩
    refine ⟨ℓ + F, ?_, rfl⟩
    simp only [Pi.add_apply, Finset.sum_add_distrib, hℓ]
  · rintro ⟨ℓ, hℓ, rfl⟩
    refine ⟨ℓ - F, ?_, by simp⟩
    have h2 : ∑ e ∈ C.boundary, (ℓ - F) e =
        ∑ e ∈ C.boundary, ℓ e - ∑ e ∈ C.boundary, F e := by
      simp [Finset.sum_sub_distrib]
    rw [h2, hℓ, add_sub_cancel_right]

/-- The boundary sum of a transported labelling. Added at the proof stage. -/
theorem sum_boundary_cubeAut (π : CubeAut n) (C : Subcube n) (ℓ ℓ' : Labelling n)
    (h : ∀ e, ℓ' (π.edge e) = ℓ e) :
    ∑ e ∈ (π.subcube C).boundary, ℓ' e = ∑ e ∈ C.boundary, ℓ e := by
  rw [Subcube.sum_boundary, Subcube.sum_boundary, CubeAut.outer_subcube, Finset.sum_map]
  apply Finset.sum_congr rfl
  intro j _
  rw [Equiv.coe_toEmbedding, CubeAut.block_subcube,
    Finset.sum_image fun x _ y _ hxy => π.edge_injective hxy]
  exact Finset.sum_congr rfl fun e _ => h e

/-- The charge sum of a transported charge. Added at the proof stage. -/
theorem chargeSum_cubeAut (π : CubeAut n) (t t' : Charge n) (ht : ∀ v, t' (π.vertex v) = t v)
    (C : Subcube n) : chargeSum t' (π.subcube C) = chargeSum t C := by
  unfold chargeSum
  rw [CubeAut.verts_subcube, Finset.sum_image fun x _ y _ hxy => π.bijective_vertex.1 hxy]
  exact Finset.sum_congr rfl fun v _ => ht v

/-- Equivariance of the entries under a lifted cube automorphism:
$\hat\pi\,\nu^t_C = \nu^{\pi t}_{\pi C}$, where $(\pi t)(\pi v) = t(v)$. -/
theorem map_cubeAut_entryAux (π : CubeAut n) (t t' : Charge n)
    (ht : ∀ v, t' (π.vertex v) = t v) (d : ℕ) (C : Subcube n) (hd : C.dim = d) :
    (entryAux t d C).image (fun τ => τ.image (PointTy.map π.atom d)) =
      entryAux t' d (π.subcube C) := by
  have hd' : (π.subcube C).dim = d := (π.dim_subcube C).trans hd
  rw [entryAux_eq_tuplesOfValue t d C hd, entryAux_eq_tuplesOfValue t' d _ hd']
  unfold tuplesOfValue
  rw [Finset.image_image]
  have htup : ∀ ℓ ℓ' : Labelling n, (∀ e, ℓ' (π.edge e) = ℓ e) →
      (C.outer.image fun j => ptAux d C j ℓ).image (PointTy.map π.atom d) =
        (π.subcube C).outer.image fun j => ptAux d (π.subcube C) j ℓ' := by
    intro ℓ ℓ' h
    rw [Finset.image_image, CubeAut.outer_subcube, Finset.map_eq_image, Finset.image_image]
    apply Finset.image_congr
    intro j hj
    exact map_cubeAut_ptAux π d C hd (Finset.mem_compl.1 hj) ℓ ℓ' h
  ext τ
  simp only [Finset.mem_image, Finset.mem_filter, Finset.mem_univ, true_and, Function.comp_apply]
  constructor
  · rintro ⟨ℓ, hℓ, rfl⟩
    obtain ⟨ℓ', h'⟩ := π.exists_transport ℓ
    exact ⟨ℓ', by rw [sum_boundary_cubeAut π C ℓ ℓ' h', chargeSum_cubeAut π t t' ht]; exact hℓ,
      (htup ℓ ℓ' h').symm⟩
  · rintro ⟨ℓ', hℓ', rfl⟩
    refine ⟨fun e => ℓ' (π.edge e), ?_, htup _ ℓ' fun e => rfl⟩
    rw [← sum_boundary_cubeAut π C _ ℓ' (fun e => rfl), ← chargeSum_cubeAut π t t' ht]
    exact hℓ'

/-- The action of a composite, as a composite of functions. Added at the proof stage. -/
theorem map_comp_fun {A B C : Type} [DecidableEq B] [DecidableEq C] (f : A → B) (g : B → C)
    (d : ℕ) : PointTy.map (g ∘ f) d = PointTy.map g d ∘ PointTy.map f d := by
  funext q
  exact (PointTy.map_comp f g d q).symm

/-- **No order, no choice.** Let $\varphi = \rho_F \circ \hat\pi$ with
$\partial F = t + \pi t$, that is, $t(\pi v) = t(v) + (\partial F)(\pi v)$ for every `v`; these
are the automorphisms of the input for `t` (note part 1). Then $\varphi$ maps every entry
$\nu_C$ to the entry $\nu_{\pi C}$. Since $C \mapsto \pi C$ is a bijection of the subcubes
(`CubeAut.bijective_subcube`, added at stage L-07), $\varphi$ permutes the family of all
entries; that family form is a consequence of the two statements, not one Lean statement. -/
theorem entry_family_invariant (π : CubeAut n) (F : Edge n → ZMod 2) (t : Charge n)
    (hφ : ∀ v, t (π.vertex v) = t v + bdry F (π.vertex v))
    (d : ℕ) (C : Subcube n) (hd : C.dim = d) :
    (entryAux t d C).image (fun τ => τ.image (PointTy.map (flipAtom F ∘ π.atom) d)) =
      entryAux t d (π.subcube C) := by
  have hd' : (π.subcube C).dim = d := (π.dim_subcube C).trans hd
  have ht' : ∀ v, (t + bdry F) (π.vertex v) = t v := by
    intro v
    rw [Pi.add_apply, hφ v, zmod2_add_add_self]
  have hfun : (fun τ : Finset (PointTy (Atom n) d) =>
      τ.image (PointTy.map (flipAtom F ∘ π.atom) d)) =
      (fun τ => τ.image (PointTy.map (flipAtom F) d)) ∘
        (fun τ => τ.image (PointTy.map π.atom d)) := by
    funext τ
    simp only [Function.comp_apply, Finset.image_image, map_comp_fun]
  rw [hfun, ← Finset.image_image, map_cubeAut_entryAux π t (t + bdry F) ht' d C hd,
    map_flipAtom_entryAux F (t + bdry F) d _ hd']
  congr 1
  funext v
  simp only [Pi.add_apply, zmod2_add_add_self]

/-- A map $\rho_F \circ \hat\pi$ with $\partial F = t + \pi t$ maps the input for `t` to
itself. -/
theorem image_input_self (π : CubeAut n) (F : Edge n → ZMod 2) (t : Charge n)
    (hφ : ∀ v, t (π.vertex v) = t v + bdry F (π.vertex v)) :
    (input t).image (fun X => X.image (flipAtom F ∘ π.atom)) = input t := by
  have ht' : ∀ v, (t + bdry F) (π.vertex v) = t v := by
    intro v
    rw [Pi.add_apply, hφ v, zmod2_add_add_self]
  have hfun : (fun X : Finset (Atom n) => X.image (flipAtom F ∘ π.atom)) =
      (fun X => X.image (flipAtom F)) ∘ (fun X => X.image π.atom) := by
    funext X
    simp only [Function.comp_apply, Finset.image_image]
  rw [hfun, ← Finset.image_image, image_cubeAut_input π t (t + bdry F) ht',
    image_flipAtom_input]
  congr 1
  funext v
  simp only [Pi.add_apply, zmod2_add_add_self]

/-- The automorphisms of the input for `t` are the maps $\rho_F \circ \hat\pi$ with
$\partial F = t + \pi t$ (note part 1: sourced there from Pago 2023, Section 3, through the
sheet H-01; and A-07 Lemma 1 for $n \ge 3$). This is **not** one of the lemmas that the
A-04 audits confirmed: it belongs to the model of the input, where the preprocessing
attaches. It fails for $n = 1$, and for some charges at $n = 2$ (for $t = 0$, not for
$t = \delta_0$; computed in the statement review). -/
theorem exists_eq_flipAtom_comp_cubeAut (hn : 3 ≤ n) (t : Charge n) (φ : Atom n ≃ Atom n)
    (hφ : (input t).image (fun X => X.image φ) = input t) :
    ∃ (π : CubeAut n) (F : Edge n → ZMod 2), ⇑φ = flipAtom F ∘ π.atom ∧
      ∀ v, t (π.vertex v) = t v + bdry F (π.vertex v) := by
  exact input_aut_eq_flipAtom_comp_cubeAut hn t φ hφ

/-- **No order, no choice**, for every automorphism of the input ($n \ge 3$): every
bijection of the atoms that maps the input to itself maps each entry to an entry of a
subcube of the same dimension. Weaker than the note: the note's form names the subcube,
$C' = \pi C$ with $\pi$ the cube part of the bijection; that form follows from
`entry_family_invariant` and `exists_eq_flipAtom_comp_cubeAut`. -/
theorem entry_family_invariant_of_input (hn : 3 ≤ n) (t : Charge n) (φ : Atom n ≃ Atom n)
    (hφ : (input t).image (fun X => X.image φ) = input t) (d : ℕ) (C : Subcube n)
    (hd : C.dim = d) :
    ∃ C' : Subcube n, C'.dim = d ∧
      (entryAux t d C).image (fun τ => τ.image (PointTy.map φ d)) = entryAux t d C' := by
  obtain ⟨π, F, hφeq, hφt⟩ := exists_eq_flipAtom_comp_cubeAut hn t φ hφ
  refine ⟨π.subcube C, (π.dim_subcube C).trans hd, ?_⟩
  rw [hφeq]
  exact entry_family_invariant π F t hφt d C hd

end ComplexityTrails.CFI.Hypercube

/-! ## Axiom audit -/

#print axioms ComplexityTrails.CFI.Hypercube.entryAux_succ
#print axioms ComplexityTrails.CFI.Hypercube.entryAux_eq_tuplesOfValue
#print axioms ComplexityTrails.CFI.Hypercube.splitEntry_eq_tuplesOfValue
#print axioms ComplexityTrails.CFI.Hypercube.splitEntry_eq_splitEntry
#print axioms ComplexityTrails.CFI.Hypercube.entryAux_succ_eq_splitEntry
#print axioms ComplexityTrails.CFI.Hypercube.card_entry
#print axioms ComplexityTrails.CFI.Hypercube.entry_top
#print axioms ComplexityTrails.CFI.Hypercube.accepts_iff
#print axioms ComplexityTrails.CFI.Hypercube.map_flipAtom_entryAux
#print axioms ComplexityTrails.CFI.Hypercube.map_cubeAut_entryAux
#print axioms ComplexityTrails.CFI.Hypercube.entry_family_invariant
#print axioms ComplexityTrails.CFI.Hypercube.image_input_self
#print axioms ComplexityTrails.CFI.Hypercube.exists_eq_flipAtom_comp_cubeAut
#print axioms ComplexityTrails.CFI.Hypercube.entry_family_invariant_of_input
