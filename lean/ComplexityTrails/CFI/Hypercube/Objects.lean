/-
Issue L-06. Released under the Apache License 2.0; see `lean/LICENSE`.
-/
module

public import ComplexityTrails.CFI.Hypercube.Cube

/-!
# Atoms, the input, and the graded sets of the scheme

The objects of the scheme of note A-04 are hereditarily finite sets over the atoms
$e^0, e^1$ of the CFI graph. This file fixes the atoms, the input (the gadget
neighbourhoods $\tau^t_v$), the two kinds of atom bijections (flips and lifted cube
automorphisms), and the types in which the objects live.

## Main definitions

* `ComplexityTrails.CFI.Hypercube.Atom n`: the atom $e^b$ is the pair `(e, b)`.
* `ComplexityTrails.CFI.Hypercube.Labelling n`: a map `Edge n → ZMod 2`; it names the atom
  $e^{\ell(e)}$ of every edge.
* `ComplexityTrails.CFI.Hypercube.flipAtom F`: the flip $\rho_F$, $e^b \mapsto e^{b+F(e)}$.
* `ComplexityTrails.CFI.Hypercube.CubeAut.atom π`: the lift $\hat\pi$, $e^b \mapsto \pi(e)^b$.
* `ComplexityTrails.CFI.Hypercube.nbhd v g`, `gadget t v`, `input t`: the neighbourhood of
  the gadget vertex at `v` given by `g`, the set $\tau^t_v$, and the whole input.
* `ComplexityTrails.CFI.Hypercube.PointTy A d`: the type of the point objects of a block of
  dimension `d` over atoms `A`. `PointTy A 0 = A`;
  `PointTy A (d+1) = Finset (Finset (Finset (PointTy A d)))` (sets of split elements; a split
  element is a set of unordered pairs).
* `ComplexityTrails.CFI.Hypercube.PointTy.map f d`: the action of a map of atoms.
* `ComplexityTrails.CFI.Hypercube.theUnique`: TheUnique of a set of sets, $\emptyset$ unless the
  set is a singleton.

## Main statements

* `ComplexityTrails.CFI.Hypercube.theUnique_singleton`: TheUnique $\{a\} = a$.
* `ComplexityTrails.CFI.Hypercube.PointTy.map_injective`: an injective map of atoms acts
  injectively.
* `ComplexityTrails.CFI.Hypercube.PointTy.map_comp`: the action is functorial.
* `ComplexityTrails.CFI.Hypercube.image_flipAtom_input`: $\rho_F$ maps the input for $t$ to
  the input for $t + \partial F$.
* `ComplexityTrails.CFI.Hypercube.image_cubeAut_input`: $\hat\pi$ maps the input for $t$ to
  the input for $\pi t$.

## Implementation notes

**Representation of sets.** A *graded* representation: the objects of dimension `d` live in
the type `PointTy A d`, built from `Finset` by recursion on `d`; tuples are
`Finset (PointTy A d)` and entries `Finset (Finset (PointTy A d))`. Reasons:
* `Finset` is extensional, has decidable equality, and has the whole mathlib API. Two objects
  are equal iff they are equal as sets, as in the note.
* The action of a map of atoms is `PointTy.map`, by `Finset.image` at each level. "No order
  and no choice" becomes a statement: every object is equivariant under the atom bijections
  $\rho_F$ and $\hat\pi$ (see `Points.lean` and `Entries.lean`).
* The definitions only use set formation, images, filters, membership and equality. No
  `Classical.choose`, no order on atoms or on directions enters a definition. (mathlib's
  `Finset` lemmas use classical logic in proofs; that does not reach the objects.)

Alternatives considered.
* A uniform type of hereditarily finite sets with atoms: mathlib's `Finsets α`
  (`Mathlib.SetTheory.Lists`, "ZFA without infinity"), a quotient of `Lists α` by
  extensional equivalence. Its API is small (membership, equivalence, decidability); it has no
  image, union or functorial map, so every step of the scheme would need new lemmas. It is
  the natural target of an injective, equivariant map `PointTy A d → Finsets A`, which is
  where a model of choiceless computation (BGS) would attach.
* mathlib's `ZFSet`/`PSet`: pure sets, no atoms; atoms would have to be coded, and the action
  of an atom bijection is then not a map of the type.
* A nested inductive `| atom : A → HF A | set : Finset (HF A) → HF A` is rejected by Lean
  (nesting through a quotient). A version through `List` needs its own extensional quotient.

The graded representation fits this scheme because the depth of every object is fixed by its
dimension. It does not give one type for all objects at once; mixing dimensions (the note
never does) would need the uniform type.

## References

Note `notes/a/A-04-hypercube-dp.md` of Team A, part 1 and part 3.2, read in full.
`STATE.md` item E1 (the CFI graph, convention of this repository).

## Status

Issue L-06. Statements, under review. The status is set by an audit and recorded in
`ledger/`, not here.
-/

@[expose] public section

namespace ComplexityTrails.CFI.Hypercube

open Finset

variable {n : ℕ}

/-- The atoms of the CFI graph: $e^b$ is the pair `(e, b)`. -/
abbrev Atom (n : ℕ) : Type := Edge n × ZMod 2

/-- Decidable equality of atoms, as a named instance (it keeps instance terms small). -/
instance Atom.instDecidableEq : DecidableEq (Atom n) :=
  inferInstanceAs (DecidableEq (Edge n × ZMod 2))

/-- A labelling of the edges: it names the atom $e^{\ell(e)}$ of every edge. A labelling of
a block is the restriction of a labelling of all edges. -/
abbrev Labelling (n : ℕ) : Type := Edge n → ZMod 2

/-- The flip $\rho_F$ of a set of edges `F` (given as an indicator): $e^b \mapsto e^{b+F(e)}$. -/
def flipAtom (F : Edge n → ZMod 2) (a : Atom n) : Atom n := (a.1, a.2 + F a.1)

/-- The lift $\hat\pi$ of a cube automorphism to atoms: $e^b \mapsto \pi(e)^b$. -/
def CubeAut.atom (π : CubeAut n) (a : Atom n) : Atom n := (π.edge a.1, a.2)

/-- The neighbourhood of the gadget vertex at `v` given by `g`: the atoms $e_j(v)^{g(j)}$,
where $e_j(v)$ is the edge at `v` of direction `j`. In `STATE.md` E1 the gadget vertex is the
set $S = \{e_j(v) : g(j) = 1\}$, joined to $e^1$ for $e \in S$ and to $e^0$ otherwise. -/
def nbhd (v : Vertex n) (g : Fin n → ZMod 2) : Finset (Atom n) :=
  univ.image fun j => (Edge.mk j v, g j)

/-- $\tau^t_v$: the neighbourhoods of the gadget vertices at `v`, those with
$\sum_j g(j) = t(v)$, that is $|S| \equiv t(v)$. -/
def gadget (t : Charge n) (v : Vertex n) : Finset (Finset (Atom n)) :=
  (univ.filter fun g : Fin n → ZMod 2 => ∑ j, g j = t v).image (nbhd v)

/-- The input, with gadget vertices replaced by their neighbourhoods (note part 1). -/
def input (t : Charge n) : Finset (Finset (Atom n)) := univ.biUnion (gadget t)

/-- The type of point objects of a block of dimension `d` over atoms `A`: an atom for
`d = 0`; for `d + 1` a set of split elements, each a set of unordered pairs of points of
dimension `d`. -/
def PointTy (A : Type) : ℕ → Type
  | 0 => A
  | d + 1 => Finset (Finset (Finset (PointTy A d)))

namespace PointTy

/-- Decidable equality of point objects, by recursion on the dimension. -/
def decEqAux (A : Type) [DecidableEq A] : (d : ℕ) → DecidableEq (PointTy A d)
  | 0 => inferInstanceAs (DecidableEq A)
  | d + 1 =>
    haveI := decEqAux A d
    inferInstanceAs (DecidableEq (Finset (Finset (Finset (PointTy A d)))))

instance instDecidableEq (A : Type) [DecidableEq A] (d : ℕ) : DecidableEq (PointTy A d) :=
  decEqAux A d

/-- A point object of dimension `d + 1` as its set of split elements (the identity). -/
def splitElems {A : Type} {d : ℕ} (q : PointTy A (d + 1)) :
    Finset (Finset (Finset (PointTy A d))) := q

/-- A set of split elements as a point object of dimension `d + 1` (the identity). -/
def ofSplitElems {A : Type} {d : ℕ} (x : Finset (Finset (Finset (PointTy A d)))) :
    PointTy A (d + 1) := x

/-- The action of a map of atoms on point objects: `f` on atoms, `Finset.image` above. -/
def map {A B : Type} [DecidableEq B] (f : A → B) : (d : ℕ) → PointTy A d → PointTy B d
  | 0, a => f a
  | d + 1, q => ofSplitElems <|
      (splitElems q).image fun x => x.image fun p => p.image (map f d)

/-- An injective map of atoms acts injectively. -/
theorem map_injective {A B : Type} [DecidableEq B] {f : A → B}
    (hf : Function.Injective f) (d : ℕ) : Function.Injective (map f d) := by
  sorry

/-- The action is functorial. -/
theorem map_comp {A B C : Type} [DecidableEq B] [DecidableEq C] (f : A → B) (g : B → C)
    (d : ℕ) (q : PointTy A d) : map g d (map f d q) = map (g ∘ f) d q := by
  sorry

end PointTy

/-- TheUnique of a set of sets: its element if it is a singleton, $\emptyset$ otherwise.
Written as the union of the set, so no element is chosen. -/
def theUnique {α : Type} [DecidableEq α] (s : Finset (Finset α)) : Finset α :=
  if s.card = 1 then s.biUnion id else ∅

/-- TheUnique $\{a\} = a$. Proof: one line. -/
theorem theUnique_singleton {α : Type} [DecidableEq α] (a : Finset α) :
    theUnique {a} = a := by
  simp [theUnique]

/-- The flip $\rho_F$ maps the input for `t` to the input for $t + \partial F$
(`STATE.md` E1). -/
theorem image_flipAtom_input (F : Edge n → ZMod 2) (t : Charge n) :
    (input t).image (fun X => X.image (flipAtom F)) = input (t + bdry F) := by
  sorry

/-- The lift $\hat\pi$ maps the input for `t` to the input for $\pi t$, the charge
$t'$ with $t'(\pi v) = t(v)$. -/
theorem image_cubeAut_input (π : CubeAut n) (t t' : Charge n)
    (ht : ∀ v, t' (π.vertex v) = t v) :
    (input t).image (fun X => X.image π.atom) = input t' := by
  sorry

end ComplexityTrails.CFI.Hypercube

/-! ## Axiom audit -/

#print axioms ComplexityTrails.CFI.Hypercube.PointTy.map_injective
#print axioms ComplexityTrails.CFI.Hypercube.PointTy.map_comp
#print axioms ComplexityTrails.CFI.Hypercube.theUnique_singleton
#print axioms ComplexityTrails.CFI.Hypercube.image_flipAtom_input
#print axioms ComplexityTrails.CFI.Hypercube.image_cubeAut_input
