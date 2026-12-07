import ComplexityTrails
open Lean Elab Command

/-- For every constant whose name starts with the given prefix, the axioms it depends on. -/
elab "#audit_axioms " p:ident : command => do
  let env ← getEnv
  let pre := p.getId
  let mut names : Array Name := #[]
  for (nm, _) in env.constants.toList do
    if pre.isPrefixOf nm && !nm.isInternal then names := names.push nm
  names := names.qsort (fun a b => a.toString < b.toString)
  let mut nSorry : Nat := 0
  let mut odd : Array (Name × Array Name) := #[]
  for nm in names do
    let axs ← liftCoreM <| Lean.collectAxioms nm
    if axs.contains ``sorryAx then nSorry := nSorry + 1
    let extra := axs.filter fun a => !(a == ``propext || a == ``Classical.choice || a == ``Quot.sound || a == ``sorryAx)
    if extra.size > 0 then odd := odd.push (nm, extra)
  logInfo m!"constants under {pre}: {toString names.size}; with sorryAx: {toString nSorry}; with an axiom outside propext/choice/Quot.sound/sorryAx: {toString odd.size} {odd.toList}"

#audit_axioms ComplexityTrails.CFI.Hypercube

/-- The axioms of a list of constants, one line each. -/
elab "#axioms_of " ids:ident* : command => do
  for i in ids do
    let nm ← liftCoreM <| realizeGlobalConstNoOverload i
    let axs ← liftCoreM <| Lean.collectAxioms nm
    logInfo m!"AXIOMS {nm}: {axs.toList}"

namespace ComplexityTrails.CFI.Hypercube
-- the 30 statements listed as proved
#axioms_of Edge.mk_add_unit Subcube.card_half Subcube.block_half_zero_eq_half_one
  Subcube.pairwiseDisjoint_block CubeAut.bijective_vertex PointTy.map_injective PointTy.map_comp
  theUnique_singleton image_flipAtom_input ptAux_succ pt_eq_pt_iff card_points pt_update_ne
  points_eq_pair map_flipAtom_ptAux image_flipAtom_ptsAux ptAux_half_zero_eq_half_one
  points_half_zero_eq_half_one ptAux_ne_of_ne entryAux_succ entryAux_eq_tuplesOfValue
  splitEntry_eq_tuplesOfValue splitEntry_eq_splitEntry entryAux_succ_eq_splitEntry entry_top
  accepts_iff map_flipAtom_entryAux card_vertex card_splitElems card_splitElem
-- the 20 statements listed as open
#axioms_of Edge.range_toSym2 Edge.toSym2_injective CubeAut.adj_vertex_iff CubeAut.verts_subcube
  CubeAut.block_subcube image_cubeAut_input map_cubeAut_ptAux card_entry map_cubeAut_entryAux
  entry_family_invariant image_input_self exists_eq_flipAtom_comp_cubeAut
  entry_family_invariant_of_input card_edge card_atom card_subcube card_blocks card_blockPairs
  card_gadget sum_card_entry
-- auxiliary lemmas the main chain uses
#axioms_of ptAux_eq_ptAux_iff pointSupport_ptAux join_tuplesOfValue joinTuple_eq exists_common_iff
  exists_pair_mem_iff chargeSum_bdry eq_of_ptsAux_half_eq Subcube.block_half_ne
-- the definitions themselves
#axioms_of accepts entry entryAux join joinTuple ptAux ptsAux splitElem gadget input theUnique
  tuplesOfValue Subcube.top chargeSum
-- the statements as elaborated
#check @accepts_iff
#check @pt_eq_pt_iff
#check @card_points
#check @entryAux_eq_tuplesOfValue
#check @splitEntry_eq_tuplesOfValue
#print accepts
#print entry
#print Subcube.top
end ComplexityTrails.CFI.Hypercube
