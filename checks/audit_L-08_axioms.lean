import ComplexityTrails
open Lean Elab Command

/-! Audit of L-08. Run from `lean/`: `lake env lean ../checks/audit_L-08_axioms.lean`. -/

elab "#axioms_of " ids:ident* : command => do
  for i in ids do
    let nm ← liftCoreM <| realizeGlobalConstNoOverload i
    let axs ← liftCoreM <| Lean.collectAxioms nm
    logInfo m!"AXIOMS {nm}: {axs.toList}"

/-- Every constant under the prefix that depends on `sorryAx`, and every axiom used. -/
elab "#sorry_list " p:ident : command => do
  let env ← getEnv
  let mut out : Array Name := #[]
  let mut axset : Array Name := #[]
  let mut cnt : Nat := 0
  for (nm, _) in env.constants.toList do
    if p.getId.isPrefixOf nm then
      cnt := cnt + 1
      let axs ← liftCoreM <| Lean.collectAxioms nm
      for a in axs do
        if !axset.contains a then axset := axset.push a
      if axs.contains ``sorryAx then out := out.push nm
  out := out.qsort (fun a b => a.toString < b.toString)
  logInfo m!"UNDER {p.getId}: {toString cnt} constants; SORRY {toString out.size}: {out.toList}"
  logInfo m!"ALL AXIOMS USED UNDER {p.getId}: {axset.toList}"

/-- The project constants reachable from the types of the given statements, unfolding the
types and values of definitions (not the proofs of theorems). -/
elab "#reach " ids:ident* : command => do
  let env ← getEnv
  let pre := `ComplexityTrails
  let mut seen : NameSet := {}
  let mut todo : Array Name := #[]
  for i in ids do
    let nm ← liftCoreM <| realizeGlobalConstNoOverload i
    let some ci := env.find? nm | throwError "unknown {nm}"
    for c in ci.type.getUsedConstants do todo := todo.push c
  while h : todo.size > 0 do
    let c := todo.back
    todo := todo.pop
    if seen.contains c then continue
    seen := seen.insert c
    if !pre.isPrefixOf c then continue
    match env.find? c with
    | some (.defnInfo d) =>
        for x in d.type.getUsedConstants do todo := todo.push x
        for x in d.value.getUsedConstants do todo := todo.push x
    | some (.inductInfo d) =>
        for x in d.type.getUsedConstants do todo := todo.push x
        for ctor in d.ctors do todo := todo.push ctor
    | some (.ctorInfo d) => for x in d.type.getUsedConstants do todo := todo.push x
    | some ci => for x in ci.type.getUsedConstants do todo := todo.push x
    | none => pure ()
  let proj := (seen.toList.filter fun c => pre.isPrefixOf c).toArray.qsort (fun a b => a.toString < b.toString)
  logInfo m!"REACH {toString proj.size}: {proj.toList}"

namespace ComplexityTrails.CFI.Hypercube

-- the 50 reviewed statements
#axioms_of Edge.mk_add_unit Edge.range_toSym2 Edge.toSym2_injective Subcube.card_half
  Subcube.block_half_zero_eq_half_one Subcube.pairwiseDisjoint_block CubeAut.adj_vertex_iff
  CubeAut.bijective_vertex CubeAut.verts_subcube CubeAut.block_subcube
  PointTy.map_injective PointTy.map_comp theUnique_singleton image_flipAtom_input image_cubeAut_input
  ptAux_succ pt_eq_pt_iff card_points pt_update_ne points_eq_pair map_flipAtom_ptAux
  image_flipAtom_ptsAux map_cubeAut_ptAux ptAux_half_zero_eq_half_one points_half_zero_eq_half_one
  ptAux_ne_of_ne
  entryAux_succ entryAux_eq_tuplesOfValue splitEntry_eq_tuplesOfValue splitEntry_eq_splitEntry
  entryAux_succ_eq_splitEntry card_entry entry_top accepts_iff map_flipAtom_entryAux
  map_cubeAut_entryAux entry_family_invariant image_input_self exists_eq_flipAtom_comp_cubeAut
  entry_family_invariant_of_input
  card_vertex card_edge card_atom card_subcube card_blocks card_blockPairs card_gadget
  card_splitElems card_splitElem sum_card_entry
-- the 8 statements of InputGraph.lean, its definitions and instance, and the 10 GraphAux lemmas
#axioms_of inputGraph_adj_inl_inr inputGraph_not_adj_inl_inl inputGraph_not_adj_inr_inr
  input_eq_image_nbhd degree_inr degree_inl exists_atomEquiv_of_inputGraph_aut
  inputGraph_aut_table_invariant
#axioms_of GadgetVertex inputGraph inputGraph.instDecidableRel
#axioms_of GraphAux.inputGraph_adj_inr_inl GraphAux.card_nbhd GraphAux.mem_star_iff GraphAux.mem_nbhd_iff
  GraphAux.card_filter_coord_sum GraphAux.lt_two_pow_pred GraphAux.dim_top GraphAux.subcube_top
  GraphAux.aut_inl GraphAux.aut_inr
-- the 50 statements: project constants reachable from their types
#reach Edge.mk_add_unit Edge.range_toSym2 Edge.toSym2_injective Subcube.card_half
  Subcube.block_half_zero_eq_half_one Subcube.pairwiseDisjoint_block CubeAut.adj_vertex_iff
  CubeAut.bijective_vertex CubeAut.verts_subcube CubeAut.block_subcube
  PointTy.map_injective PointTy.map_comp theUnique_singleton image_flipAtom_input image_cubeAut_input
  ptAux_succ pt_eq_pt_iff card_points pt_update_ne points_eq_pair map_flipAtom_ptAux
  image_flipAtom_ptsAux map_cubeAut_ptAux ptAux_half_zero_eq_half_one points_half_zero_eq_half_one
  ptAux_ne_of_ne
  entryAux_succ entryAux_eq_tuplesOfValue splitEntry_eq_tuplesOfValue splitEntry_eq_splitEntry
  entryAux_succ_eq_splitEntry card_entry entry_top accepts_iff map_flipAtom_entryAux
  map_cubeAut_entryAux entry_family_invariant image_input_self exists_eq_flipAtom_comp_cubeAut
  entry_family_invariant_of_input
  card_vertex card_edge card_atom card_subcube card_blocks card_blockPairs card_gadget
  card_splitElems card_splitElem sum_card_entry
-- project constants reachable from the types of the 8 new statements
#reach inputGraph_adj_inl_inr inputGraph_not_adj_inl_inl inputGraph_not_adj_inr_inr
  input_eq_image_nbhd degree_inr degree_inl exists_atomEquiv_of_inputGraph_aut
  inputGraph_aut_table_invariant
-- statements as elaborated
#check @accepts_iff
#check @inputGraph_aut_table_invariant
#check @exists_atomEquiv_of_inputGraph_aut
#check @degree_inl
#print GadgetVertex
#print inputGraph
end ComplexityTrails.CFI.Hypercube

#sorry_list ComplexityTrails.CFI.Hypercube
#sorry_list ComplexityTrails
