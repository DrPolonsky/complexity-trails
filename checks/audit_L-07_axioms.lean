import ComplexityTrails
open Lean Elab Command

/-! Audit of L-07. Run from `lean/`: `lake env lean ../checks/audit_L-07_axioms.lean`. -/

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
-- the 40 declarations of Aut.lean
#axioms_of AutAux.zmod2_cases AutAux.zmod2_eq_one_of_ne_zero AutAux.zmod2_eq_add_one_of_ne
  AutAux.zmod2_add_one_ne AutAux.unit_apply AutAux.ne_add_unit AutAux.exists_ne_ne AutAux.mem_star
  AutAux.mk_mem_star AutAux.mk_mem_star_add_unit AutAux.mem_star_low AutAux.mk_dir_of_mem_star
  AutAux.eq_add_unit_of_eq_off AutAux.eq_add_unit_of_mem_star AutAux.eq_of_mem_star_of_mem_star
  AutAux.adj_iff AutAux.star_injective AutAux.hammingNorm_add_unit AutAux.eq_unit_of_hammingNorm_eq_one
  AutAux.exists_two_of_two_le_hammingNorm AutAux.unit_add_unit_eq_cases AutAux.exists_perm_of_map_add_unit
  CubeAut.vertex_add_unit CubeAut.exists_vertex_eq_of_adj CubeAut.exists_vertex_eq_of_iso
  CubeAut.subcube_injective CubeAut.bijective_subcube
  AutAux.cooccur AutAux.mem_input AutAux.mem_nbhd AutAux.image_fst_nbhd AutAux.nbhd_injective
  AutAux.exists_sum_eq_of_pos AutAux.exists_sum_eq AutAux.input_injective AutAux.cooccur_iff
  AutAux.cooccur_map AutAux.fst_eq_of_twin AutAux.fst_map_eq input_aut_eq_flipAtom_comp_cubeAut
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
-- project constants reachable from the types of the two key new statements
#reach CubeAut.exists_vertex_eq_of_iso input_aut_eq_flipAtom_comp_cubeAut
-- statements as elaborated
#check @accepts_iff
#check @map_cubeAut_entryAux
#check @entry_family_invariant
#check @image_input_self
#check @exists_eq_flipAtom_comp_cubeAut
#check @entry_family_invariant_of_input
#check @card_entry
#check @sum_card_entry
#check @card_blocks
#check @CubeAut.exists_vertex_eq_of_iso
#check @CubeAut.exists_vertex_eq_of_adj
#check @input_aut_eq_flipAtom_comp_cubeAut
#check @CubeAut.bijective_subcube
#print CubeAut.vertex
#print cubeGraph
#print input
#print gadget
#print nbhd
#print flipAtom
#print CubeAut.atom
end ComplexityTrails.CFI.Hypercube

#sorry_list ComplexityTrails.CFI.Hypercube
#sorry_list ComplexityTrails
