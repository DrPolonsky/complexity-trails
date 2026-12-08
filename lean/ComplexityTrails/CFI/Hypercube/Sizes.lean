/-
Issue L-06. Released under the Apache License 2.0; see `lean/LICENSE`.
-/
module

public import ComplexityTrails.CFI.Hypercube.Entries

/-!
# Size bounds of the scheme (note A-04, part 3.2, "Sizes")

The counts of the note that can be stated about the objects themselves.

## Main statements

* `card_vertex`, `card_edge`, `card_atom`: $2^n$, $n2^{n-1}$, $n2^n$.
* `card_subcube`: $3^n$ subcubes.
* `card_blocks`: $n3^{n-1}$ blocks (distinct edge sets $E_j(S)$, $j \notin D(S)$);
  `card_blockPairs`: $2n3^{n-1}$ pairs $(S, j)$.
* `card_gadget`: $|\tau^t_v| = 2^{n-1}$ for $n \ge 1$.
* `card_splitElems`, `card_splitElem`: a point of a block of dimension $d \ge 1$ has $d$
  split elements, each with two pairs (with `card_points`: at most $2d$ split elements and
  $4d$ pairs per block).
* `sum_card_entry`: the non-leaf, non-top tuples number $\frac12(5^n - 4^n - 1)$.

## Not stated here

* Transitive closures, rank and the number of activated objects ($O(5^n)$, rank $O(n)$):
  they need a uniform type of hereditarily finite sets and its transitive closure.
* Work of the join ($O(n^3 9^n)$) and the number of stages: they need a model of
  computation (BGS programs). See the review sheet `notes/l/L-06-statements.md`.

## References

Note `notes/a/A-04-hypercube-dp.md` of Team A, part 3.2 ("Sizes"); audit
`ledger/2026-12-07-A-04-auditor-1.md` of Team A, section 5. Read in full.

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

/-! ### Auxiliary lemmas for the counts, added at the proof stage -/

namespace SizesAux

/-- A subcube as a word over $\{\ast, 0, 1\}$: `none` on the free directions, the fixed value
elsewhere. Added at the proof stage. -/
def word (S : Subcube n) : Fin n → Option (ZMod 2) :=
  fun k => if k ∈ S.free then none else some (S.base k)

/-- The subcube of a word. Added at the proof stage. -/
def ofWord (f : Fin n → Option (ZMod 2)) : Subcube n where
  free := univ.filter fun k => f k = none
  base k := (f k).getD 0
  base_free k hk := by
    rw [Finset.mem_filter] at hk
    simp [hk.2]

/-- Two subcubes with the same free set and the same base are equal. Added at the proof
stage. -/
theorem subcube_ext {S T : Subcube n} (hf : S.free = T.free) (hb : S.base = T.base) :
    S = T := by
  cases S; cases T; cases hf; cases hb; rfl

/-- Subcubes are the words over $\{\ast, 0, 1\}$. Added at the proof stage. -/
def equivWord : Subcube n ≃ (Fin n → Option (ZMod 2)) where
  toFun := word
  invFun := ofWord
  left_inv S := by
    apply subcube_ext
    · ext k
      by_cases hk : k ∈ S.free <;> simp [ofWord, word, hk]
    · funext k
      by_cases hk : k ∈ S.free
      · simp [ofWord, word, hk, S.base_free k hk]
      · simp [ofWord, word, hk]
  right_inv f := by
    funext k
    cases h : f k <;> simp [ofWord, word, h]

/-- Added at the proof stage. -/
theorem word_eq_none_iff (S : Subcube n) (k : Fin n) : word S k = none ↔ k ∈ S.free := by
  by_cases hk : k ∈ S.free <;> simp [word, hk]

/-- Added at the proof stage. -/
theorem word_mem_pair_iff (S : Subcube n) (k : Fin n) :
    word S k ∈ ({some 0, some 1} : Finset (Option (ZMod 2))) ↔ k ∉ S.free := by
  by_cases hk : k ∈ S.free
  · simp [word, hk]
  · simp [word, hk, Subcube.eq_zero_or_eq_one (S.base k)]

/-- Counting subcubes through their words. Added at the proof stage. -/
theorem card_filter_subcube (Q : Subcube n → Prop) [DecidablePred Q]
    (Q' : (Fin n → Option (ZMod 2)) → Prop) [DecidablePred Q'] (h : ∀ S, Q S ↔ Q' (word S)) :
    (univ.filter fun S => Q S).card = (univ.filter fun f => Q' f).card := by
  rw [← Fintype.card_subtype, ← Fintype.card_subtype]
  exact Fintype.card_congr (equivWord.subtypeEquiv h)

/-- Counting words coordinate by coordinate. Added at the proof stage. -/
theorem card_filter_forall (t : Fin n → Finset (Option (ZMod 2))) :
    (univ.filter fun f : Fin n → Option (ZMod 2) => ∀ k, f k ∈ t k).card =
      ∏ k, (t k).card := by
  rw [← Fintype.card_piFinset t]
  congr 1
  ext f
  simp [Fintype.mem_piFinset]

/-- Words with a given letter in a given set at one position. Added at the proof stage. -/
theorem card_filter_at (j : Fin n) (T : Finset (Option (ZMod 2))) :
    (univ.filter fun f : Fin n → Option (ZMod 2) => f j ∈ T).card = T.card * 3 ^ (n - 1) := by
  have h : (univ.filter fun f : Fin n → Option (ZMod 2) => f j ∈ T) =
      univ.filter fun f => ∀ k, f k ∈ (if k = j then T else univ) := by
    ext f
    simp only [Finset.mem_filter, Finset.mem_univ, true_and]
    constructor
    · intro hf k
      split_ifs with hk
      · subst hk; exact hf
      · exact Finset.mem_univ _
    · intro hf
      simpa using hf j
  rw [h, card_filter_forall]
  simp only [apply_ite Finset.card]
  rw [Finset.prod_ite]
  simp [Finset.filter_eq', Finset.filter_ne', Finset.card_univ, Fintype.card_option, ZMod.card]

/-- Counting pairs `(S, j)` direction by direction. Added at the proof stage. -/
theorem card_filter_prod (Q : Subcube n → Fin n → Prop) [∀ S j, Decidable (Q S j)] :
    (univ.filter fun p : Subcube n × Fin n => Q p.1 p.2).card =
      ∑ j, (univ.filter fun S : Subcube n => Q S j).card := by
  simp only [Finset.card_filter]
  rw [Fintype.sum_prod_type_right]

/-- Added at the proof stage. -/
theorem zmod2_not_eq_iff (x c : ZMod 2) : ¬ x = c ↔ x = c + 1 := by
  revert x c; decide

/-- Half of the vectors of $\mathbb Z_2^n$, $n \ge 1$, have a given sum. Added at the proof
stage. -/
theorem card_filter_sum_eq (hn : 1 ≤ n) (c : ZMod 2) :
    (univ.filter fun g : Fin n → ZMod 2 => ∑ j, g j = c).card = 2 ^ (n - 1) := by
  let j0 : Fin n := ⟨0, hn⟩
  have hle : ∀ c : ZMod 2, (univ.filter fun g : Fin n → ZMod 2 => ∑ j, g j = c).card ≤
      (univ.filter fun g : Fin n → ZMod 2 => ∑ j, g j = c + 1).card := by
    intro c
    apply Finset.card_le_card_of_injOn (fun g => g + Pi.single j0 1)
    · intro g hg
      simp only [Finset.coe_filter, Finset.mem_univ, true_and, Set.mem_ofPred_eq] at hg ⊢
      simp only [Pi.add_apply]
      rw [Finset.sum_add_distrib, hg]
      simp
    · intro g _ g' _ h
      simpa using h
  have hcc : ∀ c : ZMod 2, c + 1 + 1 = c := by decide
  have heq : (univ.filter fun g : Fin n → ZMod 2 => ∑ j, g j = c).card =
      (univ.filter fun g : Fin n → ZMod 2 => ∑ j, g j = c + 1).card :=
    le_antisymm (hle c) (by simpa [hcc] using hle (c + 1))
  have hsum := Finset.card_filter_add_card_filter_not (s := (univ : Finset (Fin n → ZMod 2)))
    (fun g => ∑ j, g j = c)
  have hneg : (univ.filter fun g : Fin n → ZMod 2 => ¬ ∑ j, g j = c) =
      univ.filter fun g => ∑ j, g j = c + 1 :=
    Finset.filter_congr fun g _ => zmod2_not_eq_iff _ _
  rw [hneg, ← heq, Finset.card_univ, Fintype.card_fun, ZMod.card, Fintype.card_fin] at hsum
  obtain ⟨m, rfl⟩ : ∃ m, n = m + 1 := ⟨n - 1, by omega⟩
  rw [pow_succ] at hsum
  simp only [Nat.add_sub_cancel]
  omega

/-- The neighbourhoods at one vertex determine the gadget vertex. Added at the proof stage. -/
theorem nbhd_injective (v : Vertex n) : Function.Injective (nbhd v) := by
  intro g g' h
  funext j
  have hm : ((Edge.mk j v, g j) : Atom n) ∈ nbhd v g' := by
    rw [← h]
    exact Finset.mem_image.2 ⟨j, Finset.mem_univ _, rfl⟩
  obtain ⟨j', -, hj'⟩ := Finset.mem_image.1 hm
  have hd : j' = j := congrArg (fun p : Atom n => Edge.dir p.1) hj'
  subst hd
  exact (congrArg Prod.snd hj').symm

/-- Added at the proof stage. -/
theorem free_subset_of_verts_eq {S T : Subcube n} (h : S.verts = T.verts) :
    S.free ⊆ T.free := by
  intro k hk
  by_contra hkT
  have hx : Function.update S.base k (T.base k + 1) ∈ S.verts := by
    rw [Subcube.mem_verts]
    intro i hi
    have hik : i ≠ k := fun h => hi (h ▸ hk)
    rw [Function.update_of_ne hik]
  rw [h, Subcube.mem_verts] at hx
  have := hx k hkT
  rw [Function.update_self] at this
  exact zmod2_add_one_ne _ this

/-- A subcube is determined by its vertices. Added at the proof stage. -/
theorem eq_of_verts_eq {S T : Subcube n} (h : S.verts = T.verts) : S = T := by
  have hf : S.free = T.free :=
    Finset.Subset.antisymm (free_subset_of_verts_eq h) (free_subset_of_verts_eq h.symm)
  apply subcube_ext hf
  funext k
  by_cases hk : k ∈ S.free
  · rw [S.base_free k hk, T.base_free k (hf ▸ hk)]
  · have hb := S.base_mem_verts
    rw [h, Subcube.mem_verts] at hb
    exact hb k (hf ▸ hk)

/-- The subcube `S` with its fixed value in direction `j` set to $0$. Added at the proof
stage. -/
def normal (S : Subcube n) (j : Fin n) : Subcube n where
  free := S.free
  base := Function.update S.base j 0
  base_free i hi := by
    by_cases hij : i = j
    · subst hij; simp
    · rw [Function.update_of_ne hij]; exact S.base_free i hi

/-- Moving `S` along `j` does not change its block in direction `j`. Added at the proof
stage. -/
theorem block_normal (S : Subcube n) (j : Fin n) : (normal S j).block j = S.block j := by
  ext e
  simp only [Subcube.mem_block]
  constructor
  · rintro ⟨x, hx, rfl⟩
    refine ⟨Function.update x j (S.base j), ?_,
      Edge.mk_eq_mk_of_eq_off fun k hk => by simp [hk]⟩
    rw [Subcube.mem_verts] at hx ⊢
    intro i hi
    by_cases hij : i = j
    · subst hij; simp
    · rw [Function.update_of_ne hij, hx i hi]
      simp [normal, hij]
  · rintro ⟨x, hx, rfl⟩
    refine ⟨Function.update x j 0, ?_, Edge.mk_eq_mk_of_eq_off fun k hk => by simp [hk]⟩
    rw [Subcube.mem_verts] at hx ⊢
    intro i hi
    by_cases hij : i = j
    · subst hij; simp [normal]
    · rw [Function.update_of_ne hij, hx i hi]
      simp [normal, hij]

/-- Two subcubes with base $0$ in direction `j` and the same block in direction `j` have the
same vertices. Added at the proof stage. -/
theorem verts_subset_of_block_eq {S T : Subcube n} {j : Fin n} (hS : j ∉ S.free)
    (hS0 : S.base j = 0) (hT : j ∉ T.free) (hT0 : T.base j = 0)
    (h : S.block j = T.block j) : S.verts ⊆ T.verts := by
  intro x hx
  have he : Edge.mk j x ∈ T.block j := h ▸ Subcube.mem_block.2 ⟨x, hx, rfl⟩
  obtain ⟨y, hy, hxy⟩ := Subcube.mem_block.1 he
  have hoff := Edge.mk_eq_mk_iff.1 hxy
  have hxy' : x = y := by
    funext k
    by_cases hk : k = j
    · subst hk
      rw [Subcube.mem_verts.1 hx k hS, Subcube.mem_verts.1 hy k hT, hS0, hT0]
    · exact (hoff k hk).symm
  exact hxy' ▸ hy

/-- The weight $2^{n - \dim C}$ letter by letter. Added at the proof stage. -/
def wt (o : Option (ZMod 2)) : ℕ := o.elim 1 fun _ => 2

/-- Added at the proof stage. -/
theorem dim_le (S : Subcube n) : S.dim ≤ n := by
  unfold Subcube.dim
  simpa using Finset.card_le_univ S.free

/-- Added at the proof stage. -/
theorem pow_eq_prod_wt (S : Subcube n) : 2 ^ (n - S.dim) = ∏ k, wt (word S k) := by
  have h : ∀ k, wt (word S k) = if k ∈ S.freeᶜ then 2 else 1 := by
    intro k
    by_cases hk : k ∈ S.free <;> simp [wt, word, hk]
  simp only [h]
  rw [Finset.prod_ite_mem, Finset.univ_inter, Finset.prod_const, Finset.card_compl,
    Fintype.card_fin]
  rfl

/-- $\sum_C 2^{n - \dim C} = 5^n$. Added at the proof stage. -/
theorem sum_weight : ∑ C : Subcube n, 2 ^ (n - C.dim) = 5 ^ n := by
  rw [Fintype.sum_equiv equivWord _ (fun f => ∏ k, wt (f k)) pow_eq_prod_wt,
    ← Fintype.sum_pow]
  congr 1

/-- The subcubes of dimension $0$ number $2^n$. Added at the proof stage. -/
theorem card_dim_zero : (univ.filter fun C : Subcube n => C.dim = 0).card = 2 ^ n := by
  rw [card_filter_subcube _ (fun f => ∀ k, f k ∈ ({some 0, some 1} : Finset (Option (ZMod 2))))]
  · rw [card_filter_forall]
    simp
  · intro S
    simp only [word_mem_pair_iff, Subcube.dim, Finset.card_eq_zero,
      Finset.eq_empty_iff_forall_notMem]

/-- The only subcube of dimension $n$ is the whole cube. Added at the proof stage. -/
theorem card_dim_top : (univ.filter fun C : Subcube n => C.dim = n).card = 1 := by
  rw [card_filter_subcube _ (fun f => ∀ k, f k ∈ ({none} : Finset (Option (ZMod 2))))]
  · rw [card_filter_forall]
    simp
  · intro S
    simp only [Finset.mem_singleton, word_eq_none_iff, Subcube.dim]
    rw [← Finset.eq_univ_iff_forall, ← Finset.card_eq_iff_eq_univ, Fintype.card_fin]

/-- $\sum_{1 \le \dim C < n} 2^{n - \dim C} = 5^n - 4^n - 1$. Added at the proof stage. -/
theorem sum_weight_filter :
    ∑ C ∈ univ.filter (fun C : Subcube n => 1 ≤ C.dim ∧ C.dim < n), 2 ^ (n - C.dim) =
      5 ^ n - 4 ^ n - 1 := by
  rcases Nat.eq_zero_or_pos n with rfl | hn
  · simp
  have hsplit := Finset.sum_filter_add_sum_filter_not univ
    (fun C : Subcube n => 1 ≤ C.dim ∧ C.dim < n) (fun C => 2 ^ (n - C.dim))
  rw [sum_weight] at hsplit
  have hnot : (univ.filter fun C : Subcube n => ¬ (1 ≤ C.dim ∧ C.dim < n)) =
      (univ.filter fun C : Subcube n => C.dim = 0) ∪
        (univ.filter fun C : Subcube n => C.dim = n) := by
    ext C
    simp only [Finset.mem_filter, Finset.mem_union, Finset.mem_univ, true_and]
    have := dim_le C
    omega
  have hdisj : Disjoint (univ.filter fun C : Subcube n => C.dim = 0)
      (univ.filter fun C : Subcube n => C.dim = n) := by
    rw [Finset.disjoint_filter]
    intro C _ h0 h1
    omega
  rw [hnot, Finset.sum_union hdisj] at hsplit
  have h0 : ∑ C ∈ univ.filter (fun C : Subcube n => C.dim = 0), 2 ^ (n - C.dim) = 4 ^ n := by
    rw [Finset.sum_congr rfl (g := fun _ => 2 ^ n)
      (fun C hC => by rw [(Finset.mem_filter.1 hC).2, Nat.sub_zero]),
      Finset.sum_const, card_dim_zero, smul_eq_mul, ← mul_pow]
    norm_num
  have h1 : ∑ C ∈ univ.filter (fun C : Subcube n => C.dim = n), 2 ^ (n - C.dim) = 1 := by
    rw [Finset.sum_congr rfl (g := fun _ => 1)
      (fun C hC => by rw [(Finset.mem_filter.1 hC).2, Nat.sub_self, pow_zero]),
      Finset.sum_const, card_dim_top, smul_eq_mul, mul_one]
  rw [h0, h1] at hsplit
  omega

end SizesAux

/-- $|V| = 2^n$. -/
theorem card_vertex : Fintype.card (Vertex n) = 2 ^ n := by
  simp [Vertex, ZMod.card]

/-- $|E| = n 2^{n-1}$. -/
theorem card_edge : Fintype.card (Edge n) = n * 2 ^ (n - 1) := by
  rw [Fintype.card_congr
    (Equiv.subtypeProdEquivSigmaSubtype fun (j : Fin n) (x : Vertex n) => x j = 0),
    Fintype.card_sigma]
  have h : ∀ j : Fin n, Fintype.card {x : Vertex n // x j = 0} = 2 ^ (n - 1) := by
    intro j
    rw [Fintype.card_subtype, ← Fintype.piFinset_univ, Fintype.card_filter_piFinset_const]
    simp [ZMod.card]
  simp [h]

/-- Two atoms per edge. -/
theorem card_atom : Fintype.card (Atom n) = n * 2 ^ n := by
  rw [Fintype.card_prod, card_edge, ZMod.card]
  rcases n with _ | n
  · simp
  · simp only [Nat.add_sub_cancel, pow_succ]
    ring

/-- $3^n$ subcubes. -/
theorem card_subcube : Fintype.card (Subcube n) = 3 ^ n := by
  rw [Fintype.card_congr SizesAux.equivWord]
  simp [Fintype.card_option, ZMod.card]

/-- $n 3^{n-1}$ blocks: the distinct edge sets $E_j(S)$, $j \notin D(S)$. The pairs
$(S, j)$ number twice as many, since $E_j(S) = E_j(S + e_j)$. -/
theorem card_blocks :
    ((univ.filter fun p : Subcube n × Fin n => p.2 ∉ p.1.free).image
      fun p => p.1.block p.2).card = n * 3 ^ (n - 1) := by
  have himg : ((univ.filter fun p : Subcube n × Fin n => p.2 ∉ p.1.free).image
      fun p => p.1.block p.2) =
      ((univ.filter fun p : Subcube n × Fin n => p.2 ∉ p.1.free ∧ p.1.base p.2 = 0).image
        fun p => p.1.block p.2) := by
    apply Finset.Subset.antisymm
    · intro B hB
      obtain ⟨⟨S, j⟩, hS, rfl⟩ := Finset.mem_image.1 hB
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hS
      refine Finset.mem_image.2 ⟨(SizesAux.normal S j, j), ?_, SizesAux.block_normal S j⟩
      simp [SizesAux.normal, hS]
    · intro B hB
      obtain ⟨⟨S, j⟩, hS, rfl⟩ := Finset.mem_image.1 hB
      simp only [Finset.mem_filter, Finset.mem_univ, true_and] at hS
      exact Finset.mem_image.2 ⟨(S, j), by simp [hS.1], rfl⟩
  rw [himg, Finset.card_image_of_injOn]
  · refine (SizesAux.card_filter_prod (fun S j => j ∉ S.free ∧ S.base j = 0)).trans ?_
    have h : ∀ j : Fin n,
        (univ.filter fun S : Subcube n => j ∉ S.free ∧ S.base j = 0).card = 3 ^ (n - 1) := by
      intro j
      rw [SizesAux.card_filter_subcube _
        (fun f => f j ∈ ({some 0} : Finset (Option (ZMod 2)))), SizesAux.card_filter_at]
      · simp
      · intro S
        by_cases hj : j ∈ S.free <;> simp [SizesAux.word, hj]
    simp [h]
  · rintro ⟨S, j⟩ hS ⟨T, k⟩ hT h
    simp only [Finset.coe_filter, Finset.mem_univ, true_and, Set.mem_ofPred_eq] at hS hT h
    have hjk : j = k := by
      have he := mk_base_mem_block S j
      rw [h] at he
      exact Subcube.dir_of_mem_block he
    subst hjk
    have hST : S = T := SizesAux.eq_of_verts_eq (Finset.Subset.antisymm
      (SizesAux.verts_subset_of_block_eq hS.1 hS.2 hT.1 hT.2 h)
      (SizesAux.verts_subset_of_block_eq hT.1 hT.2 hS.1 hS.2 h.symm))
    rw [hST]

/-- $2n 3^{n-1}$ pairs $(S, j)$ with $j \notin D(S)$. -/
theorem card_blockPairs :
    (univ.filter fun p : Subcube n × Fin n => p.2 ∉ p.1.free).card = 2 * n * 3 ^ (n - 1) := by
  refine (SizesAux.card_filter_prod (fun S j => j ∉ S.free)).trans ?_
  have h : ∀ j : Fin n, (univ.filter fun S : Subcube n => j ∉ S.free).card = 2 * 3 ^ (n - 1) := by
    intro j
    rw [SizesAux.card_filter_subcube _
      (fun f => f j ∈ ({some 0, some 1} : Finset (Option (ZMod 2)))), SizesAux.card_filter_at]
    · rfl
    · intro S
      exact (SizesAux.word_mem_pair_iff S j).symm
  simp only [h, Finset.sum_const, Finset.card_univ, Fintype.card_fin, smul_eq_mul]
  ring

/-- A leaf entry has $2^{n-1}$ gadget neighbourhoods. -/
theorem card_gadget (hn : 1 ≤ n) (t : Charge n) (v : Vertex n) :
    (gadget t v).card = 2 ^ (n - 1) := by
  unfold gadget
  rw [Finset.card_image_of_injective _ (SizesAux.nbhd_injective v),
    SizesAux.card_filter_sum_eq hn]

/-- A point of a block of dimension $d + 1$ has $d + 1$ split elements. -/
theorem card_splitElems (d : ℕ) (S : Subcube n) (hd : S.dim = d + 1) {j : Fin n}
    (hj : j ∉ S.free) (ℓ : Labelling n) :
    (PointTy.splitElems (ptAux (d + 1) S j ℓ)).card = d + 1 := by
  rw [ptAux_succ, PointTy.splitElems_ofSplitElems, Finset.card_image_of_injOn]
  · exact hd
  intro i hi i' hi' h
  simp only at h
  have hab : ({ptAux d (S.half i 0) j ℓ, ptAux d (S.half i 1) j ℓ} :
      Finset (PointTy (Atom n) d)) ∈ splitElem d S j i' ℓ := by
    rw [← h]; simp [splitElem]
  obtain ⟨p, hp, q, hq, hpq, -⟩ := mem_splitElem.1 hab
  have ha : ptAux d (S.half i 0) j ℓ ∈ ({p, q} : Finset _) := hpq ▸ by simp
  rw [Finset.mem_insert, Finset.mem_singleton] at ha
  rcases ha with ha | ha
  · exact (Prod.mk.inj (eq_of_ptsAux_half_eq hd hj hi hi' (ptAux_mem_ptsAux _ _ _ _) hp ha)).1
  · exact absurd (Prod.mk.inj (eq_of_ptsAux_half_eq hd hj hi hi' (ptAux_mem_ptsAux _ _ _ _)
      hq ha)).2 (by decide)

/-- A split element has two pairs. -/
theorem card_splitElem (d : ℕ) (S : Subcube n) (hd : S.dim = d + 1) {j i : Fin n}
    (hj : j ∉ S.free) (hi : i ∈ S.free) (ℓ : Labelling n) :
    (splitElem d S j i ℓ).card = 2 := by
  have h0 := mk_base_mem_block (S.half i 0) j
  have h1 := mk_base_mem_block (S.half i 1) j
  set e0 := Edge.mk j (S.half i 0).base
  set e1 := Edge.mk j (S.half i 1).base
  have s0 : ∑ e ∈ (S.half i 0).block j, ℓ e ≠
      ∑ e ∈ (S.half i 0).block j, Function.update ℓ e0 (ℓ e0 + 1) e := by
    rw [sum_update_add_one h0]; exact fun h => zmod2_add_one_ne _ h.symm
  have s1 : ∑ e ∈ (S.half i 1).block j, ℓ e ≠
      ∑ e ∈ (S.half i 1).block j, Function.update ℓ e1 (ℓ e1 + 1) e := by
    rw [sum_update_add_one h1]; exact fun h => zmod2_add_one_ne _ h.symm
  have ne0 := fun h => s0 ((ptAux_eq_ptAux_iff d (dim_half hd hi 0)
    (not_mem_free_half hj i 0) _ _).1 h)
  have ne1 := fun h => s1 ((ptAux_eq_ptAux_iff d (dim_half hd hi 1)
    (not_mem_free_half hj i 1) _ _).1 h)
  simp only [splitElem]
  rw [ptsAux_eq_pair d (dim_half hd hi 0) (not_mem_free_half hj i 0) s0,
    ptsAux_eq_pair d (dim_half hd hi 1) (not_mem_free_half hj i 1) s1,
    Finset.erase_insert_eq_erase, Finset.erase_insert_eq_erase,
    Finset.erase_eq_of_notMem (by simpa using ne0), Finset.erase_eq_of_notMem (by simpa using ne1)]
  simp only [Finset.singleton_product_singleton, Finset.image_singleton]
  rw [Finset.card_pair]
  intro h
  have hm : ptAux d (S.half i 0) j ℓ ∈
      ({ptAux d (S.half i 0) j (Function.update ℓ e0 (ℓ e0 + 1)),
        ptAux d (S.half i 1) j (Function.update ℓ e1 (ℓ e1 + 1))} : Finset _) := h ▸ by simp
  rw [Finset.mem_insert, Finset.mem_singleton] at hm
  rcases hm with hm | hm
  · exact ne0 hm
  · have := eq_of_ptsAux_half_eq hd hj hi hi (ptAux_mem_ptsAux _ _ _ _)
      (ptAux_mem_ptsAux _ _ _ _) hm
    exact absurd (Prod.mk.inj this).2 (by decide)

/-- The tuples of the entries of dimension between $1$ and $n - 1$ number
$\frac12(5^n - 4^n - 1)$. With the $2^n \cdot 2^{n-1}$ leaf tuples and the one top tuple of an
even charge these are all tuples. -/
theorem sum_card_entry (t : Charge n) :
    2 * ∑ C ∈ univ.filter (fun C : Subcube n => 1 ≤ C.dim ∧ C.dim < n), (entry t C).card =
      5 ^ n - 4 ^ n - 1 := by
  rw [Finset.mul_sum, ← SizesAux.sum_weight_filter]
  apply Finset.sum_congr rfl
  intro C hC
  rw [Finset.mem_filter] at hC
  rw [card_entry t C hC.2.2, ← pow_succ']
  congr 1
  omega

end ComplexityTrails.CFI.Hypercube

/-! ## Axiom audit -/

#print axioms ComplexityTrails.CFI.Hypercube.card_vertex
#print axioms ComplexityTrails.CFI.Hypercube.card_edge
#print axioms ComplexityTrails.CFI.Hypercube.card_atom
#print axioms ComplexityTrails.CFI.Hypercube.card_subcube
#print axioms ComplexityTrails.CFI.Hypercube.card_blocks
#print axioms ComplexityTrails.CFI.Hypercube.card_blockPairs
#print axioms ComplexityTrails.CFI.Hypercube.card_gadget
#print axioms ComplexityTrails.CFI.Hypercube.card_splitElems
#print axioms ComplexityTrails.CFI.Hypercube.card_splitElem
#print axioms ComplexityTrails.CFI.Hypercube.sum_card_entry
