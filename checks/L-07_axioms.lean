/- Issue L-07: axiom audit. First the two statements closed in this run and the main theorem;
then all 50 reviewed statements of L-06; then the new declarations of `Aut.lean`; then every
constant that depends on `sorryAx`, under the Hypercube namespace and in the whole library.
Run from `lean/` with `lake env lean ../checks/L-07_axioms.lean`. -/
import ComplexityTrails
open Lean Elab Command

/-- Lists the constants under a prefix that depend on `sorryAx`, and all axioms used. -/
elab "#sorry_list " p:ident : command => do
  let env ← getEnv
  let mut out : Array Name := #[]
  let mut axset : Array Name := #[]
  for (nm, _) in env.constants.toList do
    if p.getId.isPrefixOf nm then
      let axs ← liftCoreM <| Lean.collectAxioms nm
      for a in axs do
        if !axset.contains a then axset := axset.push a
      if axs.contains ``sorryAx then out := out.push nm
  out := out.qsort (fun a b => a.toString < b.toString)
  logInfo m!"SORRY {toString out.size}: {out.toList}"
  logInfo m!"ALL AXIOMS USED UNDER {p.getId}: {axset.toList}"


-- The two statements closed by L-07, and the main theorem
#print axioms ComplexityTrails.CFI.Hypercube.exists_eq_flipAtom_comp_cubeAut
#print axioms ComplexityTrails.CFI.Hypercube.entry_family_invariant_of_input
#print axioms ComplexityTrails.CFI.Hypercube.accepts_iff

-- All 50 reviewed statements of L-06
#print axioms ComplexityTrails.CFI.Hypercube.Edge.mk_add_unit
#print axioms ComplexityTrails.CFI.Hypercube.Edge.range_toSym2
#print axioms ComplexityTrails.CFI.Hypercube.Edge.toSym2_injective
#print axioms ComplexityTrails.CFI.Hypercube.Subcube.card_half
#print axioms ComplexityTrails.CFI.Hypercube.Subcube.block_half_zero_eq_half_one
#print axioms ComplexityTrails.CFI.Hypercube.Subcube.pairwiseDisjoint_block
#print axioms ComplexityTrails.CFI.Hypercube.CubeAut.adj_vertex_iff
#print axioms ComplexityTrails.CFI.Hypercube.CubeAut.bijective_vertex
#print axioms ComplexityTrails.CFI.Hypercube.CubeAut.verts_subcube
#print axioms ComplexityTrails.CFI.Hypercube.CubeAut.block_subcube
#print axioms ComplexityTrails.CFI.Hypercube.PointTy.map_injective
#print axioms ComplexityTrails.CFI.Hypercube.PointTy.map_comp
#print axioms ComplexityTrails.CFI.Hypercube.theUnique_singleton
#print axioms ComplexityTrails.CFI.Hypercube.image_flipAtom_input
#print axioms ComplexityTrails.CFI.Hypercube.image_cubeAut_input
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

-- New declarations of Aut.lean (added at stage L-07)
#print axioms ComplexityTrails.CFI.Hypercube.CubeAut.exists_vertex_eq_of_adj
#print axioms ComplexityTrails.CFI.Hypercube.CubeAut.exists_vertex_eq_of_iso
#print axioms ComplexityTrails.CFI.Hypercube.CubeAut.vertex_add_unit
#print axioms ComplexityTrails.CFI.Hypercube.CubeAut.subcube_injective
#print axioms ComplexityTrails.CFI.Hypercube.CubeAut.bijective_subcube
#print axioms ComplexityTrails.CFI.Hypercube.input_aut_eq_flipAtom_comp_cubeAut
#sorry_list ComplexityTrails.CFI.Hypercube.AutAux

-- Every constant that depends on sorryAx
#sorry_list ComplexityTrails.CFI.Hypercube
#sorry_list ComplexityTrails
