# The Lean library

Created by issue L-01. Team L writes here. This file fixes the versions, the names,
the folder layout and the conventions that every later Lean issue follows.

## Versions

| Item | Value |
| --- | --- |
| Lean | 4.36.0 (`leanprover/lean4:v4.36.0`, set in `lean-toolchain`) |
| Lake | 5.0.0-src+611c117 |
| mathlib | tag `v4.36.0`, commit `fc4f59e577feb1a4956671bc04ac18aaaf8cd842` |
| Pins | `lake-manifest.json` (batteries, aesop, Qq, plausible, ProofWidgets, importGraph, LeanSearchClient, Cli) |

`v4.36.0` was the newest stable mathlib tag on 7 Dec 2026. mathlib's master was then on
`v4.37.0-rc2`, a pre-release, which we do not follow.

To move to a newer mathlib: change `rev` in `lakefile.toml` and the line in
`lean-toolchain` to the new tag, run `lake update`, then `lake exe cache get`, then a
clean build. That is a run of its own, with a hand-in.

## Names (confirmed by the owner, 7 Dec 2026)

| What | Name |
| --- | --- |
| Lake package | `complexity-trails` (the repository's name) |
| Library and root folder | `ComplexityTrails` |
| Root namespace | `ComplexityTrails` |

Every declaration lives under `ComplexityTrails`. The namespace differs from mathlib's
and from those of Complexitylib: V1 opens `Complexity` and `Algebraic`, among others;
its successor `cslib-frontier` mostly `Cslib`. So we can import either one later
without clashes.

To rename, change two names separately.

- **The package.** The `name` on the first line of `lakefile.toml`, and the `"name"`
  field near the end of `lake-manifest.json` (written as `«new-name»` there).
- **The library and root namespace.** In `lakefile.toml`, the `name` under
  `[[lean_lib]]` and the entry in `defaultTargets`. Rename the folder
  `ComplexityTrails/` and the file `ComplexityTrails.lean`. Replace the string
  `ComplexityTrails` in every `.lean` file and in this README: besides `namespace`,
  `import` and the axiom audit, the name also occurs in docstrings, for example under
  `## Main statements`.

Then build from a clean state.

## Layout

One topic per file. Folders are named after topics, not after step numbers, because the
library is meant to outlast the plan. The table maps the steps of the project plan to
folders. Folders and namespaces are fixed. File names inside a folder are indicative;
the issue that creates a file may refine them.

```
lean/
  lakefile.toml  lean-toolchain  lake-manifest.json
  ComplexityTrails.lean          root: imports every module
  ComplexityTrails/
    Sanity.lean                  L-01: the toolchain check
    Bridge/                      L0, the graded interface (namespace ComplexityTrails.Bridge)
      Code.lean                    L-02: code classes with a cost and a denotation; the graded image
      StructureClass.lean          L-02: graded structure classes S_b, monotone in b
      Record.lean                  L-02: the cost-to-structure lemma, the record of a bridge, its conclusion
      Examples/                    small instances (namespace ComplexityTrails.Bridge.Examples)
        Junta.lean                 L-02: formulas, juntas and parity
    Chains/                      L1, chains over Z_2 on a graph (ComplexityTrails.Chains)
      Boundary.lean                the boundary map Z_2^E -> Z_2^V
      CycleSpace.lean              its kernel; its cokernel for a connected graph
      Tseitin.lean                 Tseitin systems
    CFI/                         L1, the CFI construction (ComplexityTrails.CFI)
      Graph.lean                   the graph G^t
      Flip.lean                    flips: G^t is isomorphic to G^(t + boundary F)
      Classification.lean          isomorphism types and the total charge
      Cohomology.lean              the gadget cover, H^0 and H^1 (after T-04)
      Hypercube/                   L-06: the scheme of note A-04 over Q_n (ComplexityTrails.CFI.Hypercube)
        Cube.lean                    Q_n, edges, directions, subcubes, halves, blocks, charges, cube automorphisms
        Objects.lean                 atoms, the input, flips, lifts; the graded sets PointTy; TheUnique
        Aut.lean                     L-07: Aut(Q_n) is the cube automorphisms; the automorphisms of the input (n >= 3)
        Points.lean                  the point objects of a block; Lemma A; the facts the join uses
        Entries.lean                 the join, the entries, the read-out; Lemma B; the Theorem; invariance
        Sizes.lean                   the counts of the note that concern the objects
        InputGraph.lean              L-08: the bare input graph G^t; its automorphisms (n >= 3); invariance of the table
    Contexts/                    L2, contexts and solution sets (ComplexityTrails.Contexts)
      Context.lean                 contexts and their maps
      SolutionFunctor.lean         the solution functor
      AdjointTriple.lean           projection, substitution, universal projection
      Augmented.lean               the augmented simplicial object, the extra degeneracy
      NoSelector.lean              the no-selector lemma
```

Issue L-02 merged the planned `Bridge/Semantics.lean` into `Bridge/Code.lean`, because
the denotation is one field of a code class, and added `Bridge/StructureClass.lean` for
the family $S_b$. An instance of the interface that belongs to a later step moves to that
step's folder when the folder exists.

Issue L-06 put the scheme of note A-04 under `CFI/Hypercube/`: it is a statement about CFI
graphs over one family of base graphs, and the general construction (`CFI/Graph.lean`,
`CFI/Flip.lean`) is planned beside it. The files there do not yet import a general CFI
graph; the input over $Q_n$ is defined directly (gadget neighbourhoods). When `CFI/Graph.lean`
exists, a lemma should identify the two. The model of choiceless computation, when it comes,
goes to `Choiceless/`; the objects of `CFI/Hypercube/` live in graded `Finset` types
(`PointTy`), and an equivariant embedding into mathlib's `Finsets` (ZFA without infinity,
`Mathlib.SetTheory.Lists`) is where that model would attach.

**State of `CFI/Hypercube/` (7 Dec 2026).**
- All 50 reviewed statements of L-06 and all 8 statements of L-08 are proved and audited. No
  `sorry` remains in the seven files, and each statement depends on at most `propext`,
  `Classical.choice` and `Quot.sound`.
- Audits:
  - L-06: statement review `ledger/2026-12-07-L-06-auditor-1.md`; proofs
    `ledger/2026-12-07-L-06-auditor-2.md` and `ledger/2026-12-07-L-06-auditor-3.md`.
  - L-07 (`Aut.lean`, and the last L-06 statement): `ledger/2026-12-07-L-07-auditor-1.md`.
  - L-08 (`InputGraph.lean`, statement review and build): `ledger/2026-12-07-L-08-auditor-1.md`.
  - All pass.
- `InputGraph.lean` defines the bare input graph directly, as a mathlib `SimpleGraph` over
  $Q_n$. `input_eq_image_nbhd` identifies it with the gadget neighbourhoods.
- Its theorem `inputGraph_aut_table_invariant`: for $n\ge3$ every automorphism of that graph
  maps the table onto itself. Its last clause, on $\nu_V$, is trivial (Lemma B).
- Not formal: the choiceless program in the model and its bounds.

Later steps get their own folders when they start: `Circuits/` (L3), `Choiceless/`
(L4), `Polymorphisms/` (L5), `CountingLogic/` (L6), `Calculus/` (L7).

Add every new file to `ComplexityTrails.lean`, so that `lake build` checks it.

## Statements and proofs

Statements and proofs live in the same topic file. The work runs in two stages.

1. **Statement stage.** The file holds the definitions and the main theorems. Every
   proof of a main theorem is `sorry`. The file builds; the `sorry` warnings are
   expected. The header's `## Status` section says "statements, under review" and names
   the issue. The hand-in names the commit to be reviewed.
2. **Statement review.** A second reader compares each definition and each main
   statement with its source or note. The verdict, with the commit, goes to `ledger/`.
3. **Proof stage.** Only proofs change: `sorry` is replaced, and auxiliary lemmas may be
   added. A change to a reviewed definition or statement needs a new review. The hand-in
   says "statements unchanged since commit ..."; the auditor checks it with
   `git diff <commit> -- <file>`.

When auxiliary material grows, move it to a file of its own that the topic file imports.

## Conventions

- **Module system.** mathlib is built for it. A file without `module` that imports
  mathlib still builds, but gets one warning per import. Every file starts with
  `module`, imports with `public import`, and puts its body in `public section`.
- **Definitions must be exposed.** Under the module system the body of a plain `def` is
  hidden from what a file exports. In other files `unfold`, `rfl`, `decide` and
  `simp [f]` on it fail. In its own file a public theorem proved by `rfl` fails too,
  while `by unfold f; rfl` and a `private` theorem succeed. Theorems about `f` that its
  file exports can be used everywhere. Tested in L-01 and its audit. Mark a definition
  `@[expose]` when other files or public `rfl` proofs must compute with it, or start a
  definition file with `@[expose] public section`, as mathlib does.
- **Names.** mathlib's rules: `UpperCamelCase` for types and structures, `lowerCamelCase`
  for definitions and terms, `snake_case` for theorems, named after their statement.
  File names are `UpperCamelCase`.
- **Options.** `autoImplicit` is off for the whole library (`lakefile.toml`).
- **Header.** Each file opens with a comment naming the issue, then a module docstring:
  `# Title`, `## Main definitions`, `## Main statements`, `## References` (DOI or arXiv
  identifier, with read depth), `## Status`. The status section names the stage
  (statements under review, or proofs complete). The status itself (`checked` and so on)
  is set by an audit and recorded in `ledger/`, never in the file before the audit.
- **Forbidden in a finished file:** `sorry`, `admit`, new `axiom` declarations,
  `native_decide` (it adds the axiom `Lean.ofReduceBool`), `implemented_by`. Plain
  `decide` is allowed.
- **Imports.** Import the mathlib modules a file needs, not all of `Mathlib`.

## Build from a clean state

```
cd lean
rm -rf .lake/build            # removes this library's build products only
lake exe cache get            # fetches mathlib's prebuilt files; never build mathlib
lake build 2>&1 | tee ../checks/<issue>_build.log
```

From a fresh clone the same commands work: Lake first fetches the packages pinned in
`lake-manifest.json`. Do not run `lake update` except to move to a new mathlib.

## Axiom audit

Every finished file ends with a block

```
/-! ## Axiom audit -/

#print axioms ComplexityTrails.Topic.main_theorem
```

listing the main theorems named in its header. `lake build` prints the result as `info:`
lines, also when it replays a file that is already built. For one file:

```
cd lean
lake env lean ComplexityTrails/Sanity.lean
```

The audit passes when every main theorem depends on at most `propext`,
`Classical.choice` and `Quot.sound`. `sorryAx`, `Lean.ofReduceBool`,
`Lean.trustCompiler` or any other name fails it. Copy the `info:` lines into the hand-in.

## Dependencies

mathlib only. Complexitylib is not a dependency; issue L-01 read its code and left the
decision to the chair (see the L-01 hand-ins in `ledger/`).

## Licence

The library is released under the Apache License 2.0 (owner's decision, 7 Dec 2026).
`LICENSE` holds the unmodified standard text from
<https://www.apache.org/licenses/LICENSE-2.0.txt>; `lakefile.toml` sets
`license = "Apache-2.0"`. The copyright holder is not yet named; the owner fills that in.
Each file's opening comment says "Released under the Apache License 2.0".

Code copied or adapted from another Apache-2.0 library (for example Complexitylib) keeps
its copyright line, says what was changed, and carries over any `NOTICE` entries.
