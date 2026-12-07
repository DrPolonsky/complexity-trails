import ComplexityTrails
open Lean Elab Command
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
  logInfo m!"ALL AXIOMS USED UNDER {p.getId} (internal names included): {axset.toList}"
#sorry_list ComplexityTrails.CFI.Hypercube
#sorry_list ComplexityTrails
