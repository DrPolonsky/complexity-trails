/-
Issue L-06. Released under the Apache License 2.0; see `lean/LICENSE`.
-/
module

public import ComplexityTrails.CFI.Hypercube.Points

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
  every bijection of the atoms that maps the input to itself is of that form.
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

Issue L-06. Statements, under review. The status is set by an audit and recorded in
`ledger/`, not here.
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

/-- **Lemma B**, for the entry. -/
theorem entryAux_eq_tuplesOfValue (t : Charge n) (d : ℕ) (C : Subcube n) (hd : C.dim = d) :
    entryAux t d C = tuplesOfValue t d C := by
  sorry

/-- **Lemma B**, for every split: $\nu^{(i)}_C$ is the set of tuples of the right value. -/
theorem splitEntry_eq_tuplesOfValue (t : Charge n) (d : ℕ) (C : Subcube n)
    (hd : C.dim = d + 1) {i : Fin n} (hi : i ∈ C.free) :
    splitEntry t d C i = tuplesOfValue t (d + 1) C := by
  sorry

/-- The entry does not depend on the split. -/
theorem splitEntry_eq_splitEntry (t : Charge n) (d : ℕ) (C : Subcube n)
    (hd : C.dim = d + 1) {i i' : Fin n} (hi : i ∈ C.free) (hi' : i' ∈ C.free) :
    splitEntry t d C i = splitEntry t d C i' := by
  sorry

/-- TheUnique succeeds: the entry is the split entry of every split. -/
theorem entryAux_succ_eq_splitEntry (t : Charge n) (d : ℕ) (C : Subcube n)
    (hd : C.dim = d + 1) {i : Fin n} (hi : i ∈ C.free) :
    entryAux t (d + 1) C = splitEntry t d C i := by
  sorry

/-- **Lemma B**, size: $|\nu_C| = 2^{k-1}$ when $k = |O(C)| \ge 1$. -/
theorem card_entry (t : Charge n) (C : Subcube n) (hC : C.dim < n) :
    (entry t C).card = 2 ^ (n - C.dim - 1) := by
  sorry

/-- **Lemma B** at the top: $\nu_V = \{\emptyset\}$ if $\sum_V t = 0$, and $\emptyset$
otherwise. -/
theorem entry_top (t : Charge n) :
    entry t (Subcube.top n) = if ∑ v, t v = 0 then {∅} else ∅ := by
  sorry

/-- **Theorem.** The procedure accepts iff the total charge is even. No bound on `n` is
needed for the table; the bound $n \ge 3$ of the note concerns reading the cube off the
unordered input, which is not formalized here. -/
theorem accepts_iff (t : Charge n) : accepts t ↔ ∑ v, t v = 0 := by
  sorry

/-- Equivariance of the entries under a flip: $\rho_F\,\nu^t_C = \nu^{t+\partial F}_C$. -/
theorem map_flipAtom_entryAux (F : Edge n → ZMod 2) (t : Charge n) (d : ℕ) (C : Subcube n)
    (hd : C.dim = d) :
    (entryAux t d C).image (fun τ => τ.image (PointTy.map (flipAtom F) d)) =
      entryAux (t + bdry F) d C := by
  sorry

/-- Equivariance of the entries under a lifted cube automorphism:
$\hat\pi\,\nu^t_C = \nu^{\pi t}_{\pi C}$, where $(\pi t)(\pi v) = t(v)$. -/
theorem map_cubeAut_entryAux (π : CubeAut n) (t t' : Charge n)
    (ht : ∀ v, t' (π.vertex v) = t v) (d : ℕ) (C : Subcube n) (hd : C.dim = d) :
    (entryAux t d C).image (fun τ => τ.image (PointTy.map π.atom d)) =
      entryAux t' d (π.subcube C) := by
  sorry

/-- **No order, no choice.** Let $\varphi = \rho_F \circ \hat\pi$ with
$\partial F = t + \pi t$, that is, $t(\pi v) = t(v) + (\partial F)(\pi v)$ for every `v`; these
are the automorphisms of the input for `t` (note part 1). Then $\varphi$ maps every entry
$\nu_C$ to the entry $\nu_{\pi C}$, so the family of all entries is invariant. -/
theorem entry_family_invariant (π : CubeAut n) (F : Edge n → ZMod 2) (t : Charge n)
    (hφ : ∀ v, t (π.vertex v) = t v + bdry F (π.vertex v))
    (d : ℕ) (C : Subcube n) (hd : C.dim = d) :
    (entryAux t d C).image (fun τ => τ.image (PointTy.map (flipAtom F ∘ π.atom) d)) =
      entryAux t d (π.subcube C) := by
  sorry

/-- A map $\rho_F \circ \hat\pi$ with $\partial F = t + \pi t$ maps the input for `t` to
itself. -/
theorem image_input_self (π : CubeAut n) (F : Edge n → ZMod 2) (t : Charge n)
    (hφ : ∀ v, t (π.vertex v) = t v + bdry F (π.vertex v)) :
    (input t).image (fun X => X.image (flipAtom F ∘ π.atom)) = input t := by
  sorry

/-- The automorphisms of the input for `t` are the maps $\rho_F \circ \hat\pi$ with
$\partial F = t + \pi t$ (note part 1: sourced there from Pago 2023, Section 3, through the
sheet H-01; and A-07 Lemma 1 for $n \ge 3$). This is **not** one of the lemmas that the
A-04 audits confirmed: it belongs to the model of the input, where the preprocessing
attaches. It fails for $n = 1$ and $n = 2$. -/
theorem exists_eq_flipAtom_comp_cubeAut (hn : 3 ≤ n) (t : Charge n) (φ : Atom n ≃ Atom n)
    (hφ : (input t).image (fun X => X.image φ) = input t) :
    ∃ (π : CubeAut n) (F : Edge n → ZMod 2), ⇑φ = flipAtom F ∘ π.atom ∧
      ∀ v, t (π.vertex v) = t v + bdry F (π.vertex v) := by
  sorry

/-- **No order, no choice**, for every automorphism of the input ($n \ge 3$): every
bijection of the atoms that maps the input to itself maps each entry to an entry of a
subcube of the same dimension. -/
theorem entry_family_invariant_of_input (hn : 3 ≤ n) (t : Charge n) (φ : Atom n ≃ Atom n)
    (hφ : (input t).image (fun X => X.image φ) = input t) (d : ℕ) (C : Subcube n)
    (hd : C.dim = d) :
    ∃ C' : Subcube n, C'.dim = d ∧
      (entryAux t d C).image (fun τ => τ.image (PointTy.map φ d)) = entryAux t d C' := by
  sorry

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
