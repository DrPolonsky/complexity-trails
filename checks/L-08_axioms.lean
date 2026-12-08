/- Issue L-08: axiom audit of the statements of `InputGraph.lean` (the bare input graph, the
bridge, and the invariance theorem), of the main theorem, and the `sorryAx` scan.
Run from `lean/` with `lake env lean ../checks/L-08_axioms.lean`. -/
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


-- The one theorem of L-08, and the bridge
#print axioms ComplexityTrails.CFI.Hypercube.inputGraph_aut_table_invariant
#print axioms ComplexityTrails.CFI.Hypercube.exists_atomEquiv_of_inputGraph_aut

-- The other statements of L-08
#print axioms ComplexityTrails.CFI.Hypercube.inputGraph_adj_inl_inr
#print axioms ComplexityTrails.CFI.Hypercube.inputGraph_not_adj_inl_inl
#print axioms ComplexityTrails.CFI.Hypercube.inputGraph_not_adj_inr_inr
#print axioms ComplexityTrails.CFI.Hypercube.input_eq_image_nbhd
#print axioms ComplexityTrails.CFI.Hypercube.degree_inr
#print axioms ComplexityTrails.CFI.Hypercube.degree_inl

-- The definitions of L-08
#print axioms ComplexityTrails.CFI.Hypercube.inputGraph
#print axioms ComplexityTrails.CFI.Hypercube.inputGraph.instDecidableRel

-- The main theorem of L-06, and the statement closed in L-07
#print axioms ComplexityTrails.CFI.Hypercube.accepts_iff
#print axioms ComplexityTrails.CFI.Hypercube.exists_eq_flipAtom_comp_cubeAut

-- The elaborated statement of the one theorem
#check @ComplexityTrails.CFI.Hypercube.inputGraph_aut_table_invariant

-- Auxiliary lemmas of L-08, and every constant that depends on sorryAx
#sorry_list ComplexityTrails.CFI.Hypercube.GraphAux
#sorry_list ComplexityTrails.CFI.Hypercube
#sorry_list ComplexityTrails
