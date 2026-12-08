# L-08. Statement sheet: the bare input graph and invariance of the table

Formalizer, 7 Dec 2026. Stage: the statements were written before any proof, then proved in
the same run (part 4). They were reviewed and the build audited in
`ledger/2026-12-07-L-08-auditor-1.md` (pass). Its defects S1 to S3 are corrected here in a
later run (`ledger/2026-12-07-L-08-formalizer-2.md`); each correction is marked "(S1)", "(S2)"
or "(S3)".

**File.** `lean/ComplexityTrails/CFI/Hypercube/InputGraph.lean`, namespace
`ComplexityTrails.CFI.Hypercube`. It imports `Entries.lean`, and through it `Aut.lean`, and
mathlib's `Mathlib.Combinatorics.SimpleGraph.Finite`.

The statement-stage copy has SHA-256
`db4660fdc81dea1659caf5447e66e02bd35b71e7416b5444e7e7036eecdbfab3`. At that stage every proof
below was `sorry`. The file was compiled with `lake env lean` and gave 8 `sorry` warnings and
no error.

**Sources.**
- `STATE.md` E1 (the CFI graph $G^t$, the convention of this repository): read in full.
- `notes/a/A-04-hypercube-dp.md`, part 1: read in full.
- Audit `ledger/2026-12-07-L-07-auditor-1.md`, items 6 and 8: read in full.

**What existed.** The library had no CFI graph as a graph. `CFI/Graph.lean` is planned in
`lean/README.md` but does not exist. Until now the input was the set `input t` of gadget
neighbourhoods (`Objects.lean`). mathlib gives `SimpleGraph`, `≃g`, `degree`,
`neighborFinset`, and `SimpleGraph.Iso.degree_eq`.

## 1. Definitions

| Lean | Reading | Source |
| --- | --- | --- |
| `GadgetVertex t` | Pairs $(v,g)$ with $v\in\mathbb Z_2^n$, $g:[n]\to\mathbb Z_2$, $\sum_jg(j)=t(v)$ | E1: one gadget vertex per set $S$ of edges at $v$ with $\lvert S\rvert\equiv t(v)$. Here $S=\{e_j(v):g(j)=1\}$, so $\lvert S\rvert\equiv\sum_jg(j)$. The map $g\mapsto S$ is a bijection, since the $n$ edges at $v$ have distinct directions. |
| `inputGraph t` | The `SimpleGraph` on `Atom n ⊕ GadgetVertex t`. Atom $a$ and gadget vertex $(v,g)$ are adjacent iff $a\in$ `nbhd v g` $=\{e_j(v)^{g(j)}:j\}$. No atom-atom edge, no gadget-gadget edge. | E1: $S$ is joined to $e^1$ for $e\in S$ and to $e^0$ for the other edges at $v$. That is $e_j(v)^{g(j)}$. There is no edge $e^0e^1$ (E1's convention, not Pago's). |
| `inputGraph.instDecidableRel` | Decidability of the adjacency, needed for degrees | (infrastructure) |

**Uncoloured.** The vertex type is a sum type, so every vertex carries a label (an atom
$(e,b)$ or a pair $(v,g)$). An automorphism is any bijection `γ : inputGraph t ≃g inputGraph t`
of the whole vertex type that preserves adjacency in both directions. It need not respect the
sum, the labels, the pairing $e^0,e^1$, the directions or any order. The labels name the
vertices; they are not structure the automorphism must keep.

## 2. Statements

| # | Lean name | Statement (plain words) |
| --- | --- | --- |
| 1 | `inputGraph_adj_inl_inr` | Atom $a$ is adjacent to gadget vertex $x=(v,g)$ iff $a\in$ `nbhd v g`. |
| 2 | `inputGraph_not_adj_inl_inl` | Two atoms are not adjacent. |
| 3 | `inputGraph_not_adj_inr_inr` | Two gadget vertices are not adjacent. |
| 4 | `input_eq_image_nbhd` | `input t` is the set of neighbourhoods of the gadget vertices of $G^t$. So the earlier structure is exactly "$G^t$ seen through the neighbourhoods of its gadget vertices". |
| 5 | `degree_inr` | Every gadget vertex has degree $n$. |
| 6 | `degree_inl` ($n\ge2$) | Every atom has degree $2^{n-1}$: the atom $e^b$, $e=\{u,w\}$, is adjacent to the $2^{n-2}$ gadget vertices at $u$ with $g(\mathrm{dir}\,e)=b$, and to as many at $w$. |
| 7 | `exists_atomEquiv_of_inputGraph_aut` ($n\ge3$), **the bridge** | For every automorphism $\gamma$ of $G^t$ there is a bijection $\varphi$ of the atoms with three properties: $\gamma(a)=\varphi(a)$ for every atom $a$ (atoms go to atoms); $\gamma$ sends every gadget vertex to a gadget vertex; and $\varphi$ maps `input t` onto itself. The last is the notion of automorphism of `Aut.lean` and `Entries.lean`. |
| 8 | `inputGraph_aut_table_invariant` ($n\ge3$), **the one theorem** | See below. |

**The degree argument (for 7).** An automorphism preserves degrees (mathlib,
`SimpleGraph.Iso.degree_eq`). By 5 and 6 a gadget vertex has degree $n$ and an atom has
degree $2^{n-1}$. For $n\ge3$, $n<2^{n-1}$ (for example $3<4$ and $4<8$), so no automorphism
sends an atom to a gadget vertex or a gadget vertex to an atom. For $n=2$ both degrees are $2$,
and for $n=1$ both are $1$. The audit of L-07 found by code that automorphisms mixing the sorts
exist at $n=2$.

**The one theorem (8)**, quoted:

```lean
theorem inputGraph_aut_table_invariant (hn : 3 ≤ n) (t : Charge n)
    (γ : inputGraph t ≃g inputGraph t) :
    ∃ (φ : Atom n ≃ Atom n) (σ : Subcube n ≃ Subcube n),
      (∀ a, γ (.inl a) = .inl (φ a)) ∧
      (∀ C, (σ C).dim = C.dim) ∧
      (∀ (d : ℕ) (C : Subcube n), C.dim = d →
        (entryAux t d C).image (fun τ => τ.image (PointTy.map φ d)) = entryAux t d (σ C)) ∧
      (entryAux t n (Subcube.top n)).image (fun τ => τ.image (PointTy.map φ n)) =
        entryAux t n (Subcube.top n)
```

*Reading.* Let $n\ge3$, let $t$ be any charge, and let $\gamma$ be any automorphism of the bare,
uncoloured graph $G^t$. Then:
- $\gamma$ maps atoms to atoms. Call $\varphi$ the bijection of the atoms it induces.
- $\varphi$ acts on hereditarily finite objects over the atoms elementwise. On points this is
  `PointTy.map φ d`; on tuples, `τ.image`; on entries, the image of the entries.
- **The content is the table clause.** There is a permutation $\sigma$ of the subcubes of
  $Q_n$ that preserves dimension, with $\varphi(\nu_C)=\nu_{\sigma C}$ for every subcube $C$.
  Here $\nu_C$ is `entryAux t d C` with $d=\dim C$. So every entry goes to the entry of a subcube
  of the same dimension, and the table, as a family indexed by subcubes, is mapped onto itself.
- The last clause, $\varphi(\nu_V)=\nu_V$, is **trivial** and is not part of the content. It
  holds for every map of the atoms and every $n$, with no automorphism hypothesis, because by
  Lemma B (`entry_top`) $\nu_V$ is $\{\emptyset\}$ or $\emptyset$, and both are fixed by every
  elementwise map. The audit proved this (`checks/audit_L-08_reading.lean`, `audit_top_trivial`).
  (S1)

*What a reader may claim* (in the auditor's words, S1). For $n\ge3$ and every charge, the whole
table is invariant under every automorphism of the bare input graph, and its read-out decides
the parity (`accepts_iff`).

*What it does not say.*
- It does not formalize a choiceless (CPT/BGS) program that computes the entries from the bare
  graph. In Lean the entries are defined from cube coordinates and labellings.
- It gives no bound on steps, activated objects, rank or transitive closures.
- Invariance is necessary for objects that such a program activates. It is not sufficient, and
  it is not a construction of the program.
- Nothing is said for $n\le2$.
- It does not say that $\sigma$ is the action of the cube part of $\gamma$. The proof builds
  $\sigma$ that way, but the statement does not record it. (S1)
- The output `accepts t` is a property of $t$ alone, and the fourth clause is trivial. Neither
  says anything about automorphisms. (S1)

*Why the statement has this form.*
- `entryAux t d C` is used with a hypothesis `C.dim = d`, as in the reviewed
  `entry_family_invariant`. The type of `entry t C` depends on `C.dim`, so an equation between
  `entry t C` and `entry t (σ C)` would need a cast.
- $\sigma$ is an `Equiv`, so "mapped onto itself" is part of the statement and not a further
  lemma. In the proof, $\sigma$ is $C\mapsto\pi C$ for the cube automorphism $\pi$ underlying
  $\varphi$.
- The fourth clause follows from the third with $\sigma V=V$. It also follows from Lemma B
  alone, for every map of the atoms: $\nu_V$ is $\{\emptyset\}$ or $\emptyset$ (`entry_top`).
  So it carries no information about automorphisms. Dropping it, or replacing it by
  $\sigma V=V$, would change the statement and needs a review. (S3)

**How 8 is proved (plan).** Theorem 7 gives $\varphi$. The reviewed
`exists_eq_flipAtom_comp_cubeAut` (L-07) gives $\varphi=\rho_F\hat\pi$ with
$\partial F=t+\pi t$. The reviewed `entry_family_invariant` gives $\varphi\nu_C=\nu_{\pi C}$.
Then `CubeAut.bijective_subcube` and `CubeAut.dim_subcube` give $\sigma$, and $\pi V=V$ gives
the top. This is the composition the audit checked outside the library
(`checks/audit_L-07_compose.lean`), now preceded by the bridge.

## 3. Not stated

- The converse of the bridge: every bijection of the atoms that maps `input t` onto itself
  extends to an automorphism of $G^t$. It holds, since a gadget vertex is determined by its
  neighbourhood (`AutAux.nbhd_injective`, `AutAux.star_injective`). It is not needed for
  invariance.
- Pago's convention with the edge $e^0e^1$; general base graphs (`CFI/Graph.lean`).
- Invariance of the point 2-sets as one family statement.
- The lift $\forall\pi\,\exists F$ with $\partial F=t+\pi t$.

## 4. Proof status

- **Every statement of parts 1 and 2 has a proof.** No `sorry` remains in `InputGraph.lean`.
- **Statements unchanged.** `checks/L-08_decls.log` compares the statement-stage copy (SHA-256
  above) with the final file, declaration by declaration:
  - the statement-stage file has 11 declarations (2 definitions, 1 instance, 8 theorems): 0
    changed, 0 missing. The log says "12": its parser also counted a docstring line that begins
    with the word "structure". That pseudo-entry compared equal too. (S2)
  - The statement-stage copy is now kept in the repository at
    `checks/L-08_stage/InputGraph.lean`, so the comparison can be rerun. (S2)
  - imports equal;
  - 10 new declarations, all theorems in the namespace `GraphAux`, each marked "Added at the
    proof stage of L-08".
- **Axioms** (`checks/L-08_axioms.log`). Each statement depends on at most `propext`,
  `Classical.choice` and `Quot.sound`. No constant under `ComplexityTrails.CFI.Hypercube`
  depends on `sorryAx`.
- **Build.** The clean build is in `checks/L-08_build.log`, exit 0. Its only `sorry` warnings
  are in L-02's `Bridge`.
- **Kernel replay.** `checks/L-08_replay.log`, exit 0.
- The six earlier Hypercube files are byte-identical to the state audited for L-07.
- **The proofs follow the plan of part 2.** The atom degree is counted as $2^{n-2}+2^{n-2}$,
  over the two ends of the edge (`GraphAux.card_filter_coord_sum`). That the two degrees
  differ is `GraphAux.lt_two_pow_pred`: $n<2^{n-1}$ for $n\ge3$.

