# Z-01: the bridge template tested on three bridges

Scout run of 7 Dec 2026. Entries tested:
`catalogue/entries/B-002-affine-systems-fpc.md` (XOR-SAT against FPC, sourced),
`B-003-smale-root-finding.md` (Smale 1987, sourced),
`B-004-splicing-lemma.md` (derived in the planning session).
`catalogue/TEMPLATE.md` and B-001 were not edited. Everything below is a proposal.
(Corrected in run 3: that sentence holds for run 1. In run 2 both files were edited: the
template by the chair's ruling, B-001 brought into the revised template.)

**Ruling (added in run 2).** The chair ruled on these proposals in
`ledger/2026-12-07-Z-01-chair-1.md` (main checkout); `catalogue/TEMPLATE.md` now follows
that ruling. Factual claims found wrong by the audit `ledger/2026-12-07-Z-01-auditor-1.md`
are corrected below and marked "corrected in run 2"; the proposals are unchanged.

## How each field fared

| Field | B-002 | B-003 | B-004 | Verdict |
| --- | --- | --- | --- | --- |
| Setting | fits | no class question; real-number problem | fits loosely | ambiguous |
| Code class and cost | fits | fits | two code classes: circuits analysed, and analysts | missing a slot |
| Extension | fits | a selector of a relation | two extensions: of the circuit and of the analyst | fits with a note |
| Naturality | isomorphism invariance | continuity on pieces, not a group | an equivalence relation, not a group | name too narrow |
| Cost-to-structure lemma | the paper cites it (Hella 1996); its own work is the obstruction | fits; printed statement off by one | fits | needs a "who proves it" slot |
| Structure class, free of codes | fits | fits | cannot be free of codes | rule fails for code-against-black-box |
| Obstruction | fits | fits; rests on Fuchs 1970, cited | conditional; not part of the lemma | needs "conditional on" |
| Status | literature: proved; project: sourced | same | project: derived | two statuses are mixed in one field |
| Oracle test | "oracle on strings" does not apply to unordered structures | does not apply to real trees | lemma survives; the corollary used as obstruction relativizes as an implication, and its hypothesis fails relative to an oracle that makes SAT easy (corrected in run 2) | ambiguous; two answers needed |
| Natural-proofs test | not determined | not applicable | not applicable, because the structure class is a property of functionals on codes and has no truth table (the entry now says the same; corrected in run 2) | presupposes truth tables |
| Unique-witness test | many solutions on the solvable side; obstruction lives in the family (wording corrected in run 2) | not applicable: multiplicity forced by $S(d)$; obstruction lives in the family | passes by construction | test conflates two questions |
| Cost-sensitivity test | outside $S_k$ for every $k$, yet a real bound | graded in $d$; threshold $\varepsilon(d)$ | fine | literal wording misclassifies B-001 and B-002 |
| Reach | fits | fits | fits | fine |
| Codes for the synthesis | fits | fits | fits | fine |
| Lean statement | fits | fits | fits | fine |
| Sources | three versions with three numberings | the publisher's scan, re-hosted on a course page (run 1 said "not the publisher's"; corrected in run 2) | internal record only | needs "version read" |

## Fields that did not fit

1. **Structure class "free of codes".** For B-004 the structure is a property of a
   functional on codes relative to the map $C\mapsto[C]$. It cannot be stated without
   codes. The whole "code against black box" cluster will have this shape.
   *Proposal:* "free of codes, or stated relative to the semantics map; say which".
2. **One code class.** B-004 has codes that are analysed (circuits, cost = size) and
   codes that analyse (algorithms, cost = time). *Proposal:* split "Code class and
   cost" into "Codes bounded by the cost" and "Objects they act on".
3. **Naturality as "maps the extension must respect".** Smale's constraint is
   continuity on pieces; B-004's is an equivalence relation. *Proposal:* rename the
   field "Invariance or regularity" and list group, equivalence relation, continuity,
   or substitutions.
4. **Natural-proofs test.** It presupposes Boolean functions with truth tables. It does
   not apply to real-number trees (B-003), to functionals on codes (B-004), and only
   after adaptation to queries on unordered structures (B-001, B-002). *Proposal:*
   allow the answer "not applicable, because ..." as distinct from "not determined";
   for queries on structures define the table as the list over isomorphism types of
   size $n$.

## Fields that are missing

5. **Who proves the lemma.** In B-002 the cost-to-structure lemma is Hella's theorem,
   cited by the paper, which itself proves only the obstruction. An entry should say
   which part its source supplies. *Proposal:* add "Source of the lemma" and "Source of
   the obstruction", each with read depth.
6. **Main theorem.** The composed bound (Theorem 9 of ABD; Smale's
   $>(\log_2 d)^{2/3}$) has no field. *Proposal:* add "Resulting bound".
7. **Version read and numbering.** ABD has three versions (preprint NI07002, ICALP 2007,
   TCS 2009) with different numbers for the same lemma (7, 3, 9; the journal number
   checked in run 2). *Proposal:* add
   "Version read" to Sources, with the numbering used.
8. **Parameters and thresholds.** $\mathrm{tw}(H)>k$; $\varepsilon<\varepsilon(d)$;
   $n+2$ calls. *Proposal:* add "Parameters", or require them in the lemma field.
9. **Unverified steps.** CLAUDE.md rule 10 asks to say what is unverified wherever it
   is used. *Proposal:* add a field "Unverified steps", one line each.
10. **Selector or decision.** T4 needs this flag in every entry. *Proposal:* add it to
    "Extension".
11. **Upper bound.** Whether the bound is tight, or what the best algorithm costs.
    Neither B-002 nor B-003 records it. *Proposal:* add "Known upper bound", "not
    recorded" allowed.

## Fields that are ambiguous

12. **Status.** The template mixes the status of the result in the literature with the
    project's status (rule 4 of CLAUDE.md). B-002 is proved in print and sourced here;
    B-004 is derived here. *Proposal:* two sub-fields, "In the literature" and "In the
    project".
13. **Oracle test.** "An oracle on strings" has no meaning for logics on unordered
    structures or for real-number trees. And the lemma and the obstruction can answer
    differently (B-004: the lemma survives; for the corollary used as obstruction the
    implication relativizes, but its hypothesis fails relative to an oracle that makes
    SAT easy; corrected in run 2). *Proposal:*
    "Add a primitive that makes the target cheap for the unrestricted version of the
    model, keeping the model's invariance. Does the lemma survive? Does the
    obstruction?"
14. **Unique-witness test.** It asks two things at once: does the obstruction survive
    restriction to one witness, and does it live in the family of instances. Smale's
    problem has $d!$ witnesses on every instance, forced by the symmetry; the
    obstruction is the monodromy of the family, yet no unique-witness version exists.
    (Corrected in run 3: this is wrong. Inputs with a single root of multiplicity $d$,
    $(z-c)^d$, are usable and have one witness, and on them no branch is needed; so the
    obstruction does not survive the restriction. See B-003, part (c), and the second
    audit, defect 1. The proposal below is unchanged.)
    ABD's systems have many solutions; the obstruction is the cokernel class. Both are
    family invariants; neither passes the literal test. *Proposal:* record (a) the
    witness multiplicity and whether symmetry forces it, (b) where the obstruction
    lives (one fibre, or the family: cokernel class, monodromy), (c) the result on the
    unique-witness subfamily, if one exists. For T3: the chair should rule whether
    B-003 counts as "a bound that fails the unique-witness test and stands". The
    scout's reading: it does not, because the test is not applicable to it. (Run 3: that
    reading rested on the error marked above; the second ruling lists B-003 as a
    candidate refuter of T3, with no ruling on the hypothesis.)
15. **Cost-sensitivity test.** "If the target is outside $S_b$ for every $b$, the result
    excludes the object and bounds nothing." Read literally, this classifies B-001 and
    B-002 as no-gos: solvability is outside $S_k$ for every $k$. B-001 itself says the
    opposite, rightly: the instances grow with $k$. *Proposal:* record the function
    $b(n)$, the least cost that suffices, or the bound proved, on inputs of size $n$.
    Call it a no-go only when the target fails at some fixed size for every $b$, as for
    the selectors of E6.
16. **Setting.** "The class question and its complete problem" does not fit Smale (no
    class question) or the splicing lemma (a hypothesis, not a class). *Proposal:*
    "The question, and its complete or universal problem if there is one".

## Agreement between plan and template

17. The project plan (lines 49 to 62) has one row "Tests" and no "Codes for the
    synthesis" or "Entered by"; `catalogue/TEMPLATE.md` has four test rows and both
    extra fields. The plan's Status lists proved, conditional, open; the template adds
    derived. Harmless; the template should be the reference.

## Flags against B-001 and STATE.md

- **E8.** (a) Status says the lemma was "computed". No script or log for it is in
  `checks/`; the record names `round19_checks.zip`, which is not in the repository. By
  `ops/PROTOCOL.md` the status is derived. (b) *Corrected in run 2.* E8 claims only
  that the search finds a point with $n+2$ calls, and claims no running time. For that
  claim neither polynomial time for $A$ nor the size bound on splices is needed. Of the
  assumptions that E8 leaves out, two bear on it: $A$ is total, and $C$, $C'$ have the
  same number of inputs; E8's "functional on circuits" can be read as total. The claim
  also needs extensionality, which E8 states, and determinism, implicit in "functional"
  (corrected in run 3). The call count $n+2$
  agrees with the proof. (c) It cites Conjecture 5.1 of Barak and
  others; the record says the 2001 version, the plan's identifier is the 2012 journal
  version; the number was not checked against the identifier.
- **E5.** Consistent with what was read: ABD prove non-definability in
  $C^\omega_{\infty\omega}$, stronger than FPC, for every non-trivial finite abelian
  group and three variables per equation. The row "all others: no, unconditionally"
  matches the claim of ABD's introduction (unary type), whose theorem (§6) was not
  read. The FPC row for Horn, dual Horn and 2-SAT is not covered by what was read.
- **E2, row 3** (Tseitin, CFI: not definable). Consistent with ABD Lemmas 5 and 7 of
  the preprint (journal Lemmas 7 and 9). ABD's solvable systems have
  $\lvert G\rvert^{\lvert E\rvert-\lvert V\rvert+1}$ solutions (derived in run 1;
  checked by the audit's code), so they sit in row 3, not row 2.
- **B-001.** No conflict of fact found. Its cost-sensitivity answer contradicts the
  literal wording of test 4 (item 15): the wording should change, not B-001. Its oracle
  test speaks of "the numeric sort"; the same reading holds for B-002, and it is the
  project's reading, without a source.
- **Smale, Theorem A as printed.** Off by one (covering number $\le$ branches, where the
  proof gives $\le$ branches $+1$); confirmed by the audit. If any project document
  quotes Theorem A, it should quote the corrected form. *Corrected in run 2:* run 1 said
  the main theorem is unaffected. That was wrong. As printed, Proposition 3 and the Main
  Theorem fail at $d=2$ (the auditor's finding, not audited) and at $d=1$ (derived in
  run 2). The off-by-one is not the cause; Proposition 3 is. See B-003, "For which $d$
  each statement can stand".

## Theme observations, for the chair

- **T4.** Smale 1987 bounds a selector (an ordering of approximate roots), in a model
  that reads its input, unconditionally. A candidate counterexample to T4 as worded,
  besides Proposition U, depending on what "reads its input" means for real trees.
  (Corrected in run 3. B-003 records: as printed, the Main Theorem fails at $d=1$ and
  $d=2$; for other $d$ it is not determined; the source's chain, with Theorem A
  corrected, gives it at those $d$ where Proposition 3 holds, provided Proposition 2 and
  the relations quoted from Fuchs hold. The first ruling listed B-003 as a case for T3
  and T4; the second ruling lists it as a candidate refuter of T3 and keeps it a case for
  T4.)
- **E6 and Smale.** E6: no symmetric selector at any cost. Smale: no continuous root
  selector, but a bound once branches are counted. The cost is the number of pieces
  needed to break the symmetry. This suggests a remedy for test 4 besides "change the
  object": keep the object and count pieces. Unverified as a pattern; one example.
