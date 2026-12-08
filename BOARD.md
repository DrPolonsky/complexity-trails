# Board

Chairs alone edit this file. One issue is one run. Split an issue that proves too
large; never delete one. Status: open, running, handed-in, audited-pass,
audited-fail, stuck, superseded.

Every hand-in goes to `ledger/` in the format of `ledger/README.md`.

## Team T: the twist

| ID | Issue | The hand-in must contain | Needs | Status |
| --- | --- | --- | --- | --- |
| T-01 | Audit Lemma 4.2 of Gurevich and Shelah 1996 from the full text (arXiv math/9411236) | Statement sheet for Defs 2.1.1, 2.3.1, 4.1 to 4.5, Lemmas 4.1, 4.2, 4.5, Thms 3.1, 4.1; a verdict on step 4 of Proposition U | | audited-pass on the second audit (five minor defects, listed in `2026-12-07-T-01-auditor-2.md`) |
| T-02 | Write Proposition U in full | Definitions, the feet-system as an interpretation with its dimension and variable count, the self-reduction, the proof, the exact relation of $k$ to meagerness | T-01 | **Proposition U proved, with no condition**: the chair's rulings `2026-12-07-T-02-chair-1.md` and `-chair-2.md`, on the audits T-03, T-07 (run 101), T-08 (run 122) and T-09 (run 138). Every ingredient is written out and audited here |
| T-03 | Audit T-02 | Verdict with reasons; a recomputation with independent code | T-02 | handed-in: pass. By the chair's note, not audited again |
| T-04 | The twist note | Classification of CFI graphs and the cohomological form, both with proofs; local triviality; comparison with the 1992 paper read in full; Q9 | | audited-pass on the second audit: its theorems are proved (six minor defects, listed in `2026-12-07-T-04-auditor-2.md`) |
| T-05 | Novelty search for E1 and Proposition U | Search terms, sources opened, what each says; Holm's thesis, Grädel and Pakusa 2019, Dawar and others 2013 | | stuck (two fails; each time an auditor found a nearer source). Chair's ruling `2026-12-07-T-05-chair-1.md`: audited-pass on the third audit (the diff). The note with its three audits is the evidence |
| T-06 | The kernel and cokernel table beyond the two-element field | A conjectured table for $\mathbb{Z}_p$, $\mathbb{Z}_{p^k}$, finite abelian groups, with evidence; the place of Lichter 2023 | T-04 | audited-pass on the second audit (run 109; three minor defects). The table as a whole is conjectured; each cell carries its own audited mark |

## Team H: hypercubes

| ID | Issue | The hand-in must contain | Needs | Status |
| --- | --- | --- | --- | --- |
| H-01 | Read Pago 2023 in full | Statement sheet: Defs 6, 8, 9, 17, 19; Thms 1, 2, 31, 67, 75; the open questions with their dependencies | | audited-pass; sheet corrected in run 18 |
| H-02 | Subgroups of small index in the symmetric and hyperoctahedral groups | Precise statements with sources; what a polynomial orbit allows over $Q_n$ | H-01 | audited-pass on the second audit: parts 1 and 2 sourced, part 3 stays derived (eight minor defects, listed in `2026-12-07-H-02-auditor-2.md`) |
| H-03 | Computation over small hypercubes | For $n\le 5$: orbits of vectors of the edge space, invariant subspaces, fan-in dimension of symmetric XOR-circuits; script and log in `checks/` | H-01 | audited-pass on the second audit: computed, confirmed by two independent codes (seven minor defects, listed in `2026-12-07-H-03-auditor-2.md`) |
| H-04 | Rank the open questions | A proposal for gate 1 with reasons | H-01 to H-03 | audited-pass on the second audit (twelve minor defects) |

## Team A: algorithms

| ID | Issue | The hand-in must contain | Needs | Status |
| --- | --- | --- | --- | --- |
| A-01 | Read Dawar, Richerby, Rossman 2008 in full | The algorithm restated as a computation of the class by flip-invariant sets; where the order is used | | audited-pass twice; the propositions of part 3 are proved (audit of run 34; eight minor defects listed there) |
| A-02 | Read Pakusa, Schalthöfer, Selman 2018 and Abu Zaid and others 2014 | What a preorder with small classes pays for; the view by dynamic programming over subsets | | audited-pass on the second audit (run 85; nine minor defects). Statuses per statement in `2026-12-07-A-02-auditor-2.md` |
| A-03 | Unique-solution systems without an order | A choiceless algorithm, or the reason the known methods fail (Q3) | A-02, T-02 | open |
| A-04 | CFI over hypercubes by dynamic programming over subsets of directions | An algorithm, or an obstruction | A-01, H-01 | audited-pass twice. The lemmas and the theorem are proved; the size is polynomial; holds for dimension at least 3. Definable in choiceless polynomial time: **proved** (`2026-12-07-A-07-chair-3.md`) |

## Team S: solvers

| ID | Issue | The hand-in must contain | Needs | Status |
| --- | --- | --- | --- | --- |
| S-01 | "SAT as augmentation" in full | From the analysis record, Round 19: contexts, the solution functor, the adjoint triple, the augmented simplicial object, the extra degeneracy | reference export | audited-pass on the second audit (run 86; three minor defects). Proved: the statements listed in `2026-12-07-S-01-auditor-2.md`. Derived: 7.9.4(b), the rest of 9.2. Not proved, sources unread: 6.4, 7.7, 9.3(a) |
| S-02 | Schaefer's classes under symmetric solvers | Statements with proofs or with sources read in full | | audited-pass on the second audit (run 87); one moderate defect of wording to correct before the corrections go into `STATE.md` E5 |
| S-03 | The symmetric Rice question | A query model for FPC analysts, examples, then a proof or a counterexample (Q7) | S-02 | open |
| S-04 | Operations in place of selectors | Polymorphisms and the adjoint triple; Börner and others 2009 read in full | S-01 | open |
| S-05 | Name-parametric terms | A calculus sketch with names and finite sets, the free theorem, a comparison with CPT (Q8); Beeri, Milo, Ta-Shma 1996; Bojańczyk and others 2013; Buneman and others 1995 | | audited-pass on the second audit (run 88; six minor defects). Proved under the hypothesis on names: Lemmas 1 and 2, the theorem, the corollary on E6. Derived: Lemma 2′, the inclusions of part 4. Conjectured: 4.5. Q8 stays open |

## Team L: Lean

| ID | Issue | The hand-in must contain | Needs | Status |
| --- | --- | --- | --- | --- |
| L-01 | Initialize the Lean project | Current Lean 4 and mathlib; a reading of Complexitylib's code and a decision on depending on it; a passing build | | stuck (two fails; the second on one sentence). Chair's ruling `2026-12-07-L-01-chair-1.md`: third attempt folded into L-02 |
| L-02 | The graded interface L0 | A statement file: codes with cost, semantics, the record of a bridge | L-01 | handed-in: statements build, five proofs open; statement review held for the usage window |
| L-03 | Library step L1 | Statements for the boundary map, the cycle space, the CFI graph, the classification; then proofs | L-01, T-04 | open |
| L-04 | Library step L2 | Statements for contexts, the solution functor, the no-selector lemma; then proofs | L-01, S-01 | open |

## Team Z: scouting

| ID | Issue | The hand-in must contain | Needs | Status |
| --- | --- | --- | --- | --- |
| Z-01 | Catalogue setup | The template tested on three bridges: XOR-SAT against FPC, Smale 1987, the splicing lemma | | stuck (two fails; the second on B-003 only). Template accepted. Chair's ruling `2026-12-07-Z-01-chair-2.md`: narrow third attempt handed in (run 51); audited-pass on the third audit (run 89; eight minor defects, corrections owed) |
| Z-02 | The symmetry cluster | Entries from Anderson and Dawar 2016 and Dawar and Wilsenach 2020, read in full | Z-01 | audited-pass (run 127); corrected (run 143) |
| Z-03 | The hiding cluster | Entries from Ilango 2025, Ilango ECCC TR25-190, Krajíček 2026, Krajíček arXiv 2604.04830, Rudich 1997, Ren, Wang, Zhong 2026; a search for the announced refutation of the scaled-down Rice conjecture | Z-01 | open |
| Z-04 | The affine exception | Where linear algebra defeats a structural obstruction: FPC, bounded width, resolution, sums of squares, the overlap gap; a test of T8 (Q10) | Z-01 | stuck after two fails; by the chair's ruling `2026-12-07-Z-04-chair-1.md` audited-pass on the third audit (run 158; three minor wording defects). T8: confirmed so far for decision problems; in print in substance; its wording in the charter waits for the owner |
| Z-05 | Positioning | A memo against "Structure and Power" (Abramsky 2022) and game comonads | Z-01 | open |
| Z-06 | Bridges for unrestricted Boolean code | The table of `STATE.md` E9 verified from the sources | Z-01 | audited-pass on the second audit (run 152); the table is entered in `STATE.md`; two derivations on row 1 stay derived |

## Follow-up issues

Proposed by hand-ins and added by the chair. Sources of the proposals: the hand-ins and
audits of Z-01, A-01, H-01 and L-01.

| ID | Issue | The hand-in must contain | Needs | Status |
| --- | --- | --- | --- | --- |
| Z-07 | Read Hella 1996 in full (doi 10.1006/inco.1996.0070) | The cost-to-structure lemma of B-001 and B-002 as its source states it, with read depth | an open copy, or one from the owner | audited-pass on the second audit (run 111; seven minor defects). B-001 and B-002 rest on Otto 1997 and one step proved here |
| Z-08 | Read Fuchs 1970, the source of the relations that Smale 1987 quotes on p. 88 | The relations as stated; the cup length; what it means for the bound of B-003 | Z-01 | open |
| Z-09 | Catalogue entry for Dawar, Richerby, Rossman 2008, Thm 23 with Thm 33 | One entry in the revised template | Z-01, A-01 | open |
| S-06 | Novelty search for the splicing lemma | Search terms, sources opened, what each says | Z-01 | audited-pass on the second audit (run 146): the lemma is found in substance in print, by specialization (Boyle, Chung, Pass, full version, section 6.1) |
| A-05 | Compare the restatement of A-01 with the preorder algorithm of A-02 | One note: what the two share and where they part | A-01, A-02 | open |
| H-05 | The strong form of Theorem 75 of Pago 2023 | Whether the form that Lemma 80 needs follows; the proof of Lemma 74 and its appendix read in full | H-01 | audited-pass (five minor defects, listed in `2026-12-07-H-05-auditor-1.md`) |
| A-06 | The gap in the proof of Thm 40 of Dawar, Richerby, Rossman 2008, found by the audit of A-01 | The gap stated exactly; a repair or a counterexample; the effect on Theorem 29 of Pago 2023, which rests on that proof | A-01, H-01 | audited-pass; corrected in run 58. The repair stays derived; one new remark of the builder on Thm 29 is not audited |
| A-07 | The choiceless program for the scheme of A-04, written out | The program in the model of the source, with the preprocessing defined without choices, the bounds on steps and active objects, and the defects of both audits of A-04 corrected | A-04 | **proved**: the chair's third ruling `2026-12-07-A-07-chair-3.md`, after the suspension of the second: the gluing lemma is written out and the referee's audit of the revision passed |
| A-08 | Novelty search for the result of A-04 | Search terms, sources opened, what each says: is the CFI query over hypercubes known to be definable or not definable in choiceless polynomial time; is the construction in print | A-04 | audited-pass on the second audit (one moderate and seven minor defects; corrections in run 76). Sections 10 to 13: audited-pass on the fourth audit (run 112; seven minor defects, corrections in run 121) |
| A-10 | The scheme of A-04 and its program in the other convention for the CFI graph, the one the literature uses, with an edge between the two atoms of a pair | The preprocessing, the program and the theorem restated for that convention, or the step that fails | A-07 | audited-pass twice (runs 80, 96; four minor defects of wording left). Theorem A: **proved** (`2026-12-07-A-07-chair-3.md`) |
| A-09 | Which base graphs admit the scheme of A-04 | The property used, stated without hypercubes; examples and non-examples | A-07 | audited-pass on the third audit (run 166). **Proved** by the chair's ruling of 7 Dec on that audit: the generalized lemmas of §2.2 and the product lemma with its connectivity condition. **Derived**: the abstract theorem (the generalized program is not written; definability from the bare graph is proved for hypercubes only). Three minor wording defects owed |
| L-06 | Lean statements for the scheme of A-04 | Statements of the lemmas and the theorem; then proofs | A-04 (twice audited) | **checked**: all 50 statements (build audits of runs 83, 120, 144): the main theorem for every dimension and charge, Lemma A, Lemma B, the sizes of the table, the automorphisms of the hypercube and of the input, equivariance of the table |
| L-05 | Read `leanprover/cslib` at the tag that matches our mathlib | What it provides; a recommendation on depending on it | L-01 | open |
| T-07 | A primary source for the inclusion of fixed-point logic with counting in $C^\omega_{\infty\omega}$ on finite structures | The statement and its proof read in the full text; the definition of the logic used; whether it is the one T-02 needs; the sentence Proposition U may then carry | T-02 | audited-pass (run 101); the inclusion is sourced and proved for inflationary and least fixed points; corrections to the note running (run 107) |
| T-08 | Lemma 4.2 of Gurevich and Shelah, in the form Proposition U uses (item 6.1 of T-02), written as a proof in the repository; and the sentence for fixed-point logic with counting entered in T-02 | The statement for the segment hypergraph with its parameters; a complete proof following the journal's, every cited lemma of the paper stated with page; T-02 items 3.4, 5 and 9 updated | T-01, T-02, T-07 | audited-pass (run 122): **proved** |
| H-08 | Dixon and Mortimer, Section 5.2, from the owner's book scan | Theorems 5.2A and 5.2B as the book states them; what changes in H-02 | H-02 | audited-pass (run 99); edits applied to H-02 (run 104) |
| H-09 | The unread inputs of Lemma 74 of Pago 2023 | Which results the proof needs; each read in full or listed for the owner; the unstated fact proved or sourced | H-05 | audited-pass (run 98; five minor defects) |
| H-10 | Lemma 74 of Pago 2023 written as one proof | One note with the statement and the complete proof, each outside input cited to the page read; the defects of the audit of H-09 corrected | H-05, H-09 | **proved** by the chair's ruling of 7 Dec on the audit of run 113: Lemma 74 of Pago 2023, in a uniform form with explicit thresholds, on three statements of Dixon and Mortimer read in the page image (Thm 5.3A(iii), Thm 5.6A, Cor. 3.3A), whose proofs are not checked here |
| H-06 | Definition 19 of Pago 2023 on the sets that the program of A-07 activates | Which activated sets are CFI-symmetric, with what CFI-support; proof or computation | A-07 ruled proved | audited-pass (run 125; five minor defects; corrections in run 149). Its theorem takes the status of A-04 and A-07, on which it rests |
| H-07 | Symmetric bases and Theorems 32 and 33 of Pago 2023 on the same sets | Whether the paper's theorems reach the scheme | H-06 | open |
| T-09 | The proof of Theorem 3.1 of Gurevich and Shelah (existence of odd meager hypergraphs), checked and written out | The statement; a complete proof with explicit parameters; where the printed proof goes through or not; a sanity computation with explicit examples | T-01 | audited-pass (run 138): **proved** |
| A-11 | One self-contained write-up of the hypercube theorem for an expert | Statement, construction with an example, proofs, choicelessness, relation to known work, evidence and its limits, questions; every claim with its status | A-07 ruled | audited-pass on the second audit (run 170). The fixes P1 to P3 are applied (run 171); the diff read passed with three wording items Q1 to Q3 (run 172); these are applied and the chair checked the three strings (run 173). The text is in the form the audit allows to be published. The owner's word of 8 Dec: "publish" means push; no expert for now |
| A-12 | A third, independent referee audit of the scheme and the program, without sight of earlier audits | Correctness, choicelessness, bounds; an own implementation on the relabelled bare graph; a referee's verdict and the places an expert would push | A-07 ruled | audited twice (runs 132, 157): pass; accept |
| L-07 | The last two Lean statements of L-06: the automorphisms of the hypercube and of the input | Proofs with no statement changed, or the exact remaining goal | L-06 | **checked** (run 144: pass) |
| L-08 | The invariance theorem as one Lean statement, for the bare graph | One theorem: for dimension at least 3 the table and the output are invariant under every automorphism of the input graph, vertices and one relation, nothing else; with the bridge from that graph to the notion used so far | L-07 | **checked** (run 156: pass): for dimension at least 3 and every charge the whole table is invariant under every automorphism of the bare input graph. Docstring to correct: the clause on the top entry is trivial |
| A-13 | The preprint "Choiceless polynomial time with counting does not capture polynomial time" (doi 10.83295/w6f2-js7n, September 2026, unrefereed) against the scheme of A-04 | The preprint's theorem and witness structures read in full; whether the scheme, or its abstract form in A-09 carried to $\mathbb F_3$, applies to those structures; if it does, where the two texts conflict; the standing of the open problem in the charter | A-07 ruled, A-09 | audited-pass (run 159); corrected (run 167). The scheme does not run on the preprints' witness structures for box regions (derived); no conflict between the texts; the charter wording waits for the owner |

## Calibration block

The first four runs are T-01, H-01, A-01 and Z-01.

## Chair's notes

- **Layout.** Each team works in a git worktree `.wt/<team>` on branch `team/<x>`.
  The folder `.wt/` is excluded locally and is not in the repository. Agents do not
  run git. The chair commits each hand-in to the team branch and merges to `main`
  after a passed audit.
- **Sources.** Downloaded PDFs go to `sources/pdf/` of the main checkout. All teams
  share it. Git ignores it.
- **T-03** is the audit of T-02. Its hand-in is not audited again.
- **Role files.** `.claude/agents/` and `.gitignore` were missing from the bootstrap
  commit. They were restored unchanged from the kit archive on 7 Dec 2026.
- **Owner's decisions of 7 Dec 2026** (details in `ops/LOAD.md`).
  - Full throttle for 72 hours. 60 runs is not a hard limit. The five-hour usage
    window still binds: the chair throttles near its end.
  - At a gate only the gated lines stop. The other lines keep running.
  - Lean library: package `complexity-trails`, root namespace `ComplexityTrails`.
  - Licence of the Lean library: Apache 2.0. To be applied by L-02.
- **Pacing, 7 Dec, 02:12.** The window that began at 01:40 is, by the chair's count,
  about three quarters committed. From here gate-path runs go out as they become
  ready. Held until they have landed, or until the reset at about 06:40: the second
  audits of A-02, S-01, S-02 and S-05, the statement review of L-02, the audit of
  A-04, and Z-02 to Z-09 with S-06.
- **Window exhausted, 7 Dec, about 02:14.** Runs 43 to 51 and the audits 37 and 42
  were in flight and are cut off; each resumes from its saved state after the reset
  at about 06:40. See checkpoint 1.
- **Profile standard from 7 Dec, 11:40** (the owner's edit of `ops/LOAD.md`). The
  window ran out again at about 07:55; runs 70 to 73 were cut off and are resumed
  first. Up to 4 agents at once, about 9 runs a day. In rotation: H and A until
  gate 1 is prepared, then T-06. Everything listed as held stays held.
- **Gate 1 reached, 7 Dec, 11:55.** `notes/gates/gate-1.md`. By the owner's
  instruction only the gated lines stop: no new dispatch for Team T or Team H until
  the owner decides. The run on T-06 in flight finishes; its audit waits. Teams A, L,
  S and Z continue at the profile `standard`.
- **The day's runs are spent, 7 Dec, 12:30** (profile `standard`). Checkpoint 3. Owed
  first on the next day, in this order: the correction of A-07 (defects A1, A3) and a
  check of its diff; the audit of the Lean build of L-06; the corrections of A-10;
  then the held audits (A-02, S-01, S-02, S-05, the review of L-02, Z-01).
- **Gate 1 decided, 7 Dec, about 16:17** (the owner, in conversation: proceed with the
  chair's plan).
  - Proposition U is accepted as audited. The one open point is the primary source for
    the inclusion of fixed-point logic with counting (T-07).
  - Team H takes Case A of `notes/h/H-04-ranking.md`: H-06 and H-07, once A-07 is ruled
    proved. Meanwhile the two repairs: H-08 and H-09.
  - The expert: held until the correction of A-07 is checked and the Lean build is
    audited. The owner reads the core of `notes/a/A-04-hypercube-dp.md` first.
  - Team T and Team H are released. The audit of T-06 goes out.
- **Profile burst from 7 Dec, about 16:15** (the owner's edit of `ops/LOAD.md`, and in
  conversation): runs are not limited; the chair throttles at 97 to 98 percent of the
  usage window so that checkpoints land in good order. The chair cannot read the meter.
  It counts runs since the session began at about 15:50 and asks the owner for a
  reading from about 25 runs on.
- **Sources from the owner, 7 Dec, 15:45 and 16:15.** Ten files; listed in
  `sources/README.md`. The J. Algebra file is Pálfy 1982, not Babai, Cameron, Pálfy
  1982; H-09 decides whether it serves.
- **Ruling on A-07, 7 Dec, 17:19.** The Theorem of the choiceless program is
  proved: `ledger/2026-12-07-A-07-chair-1.md`. With it Theorem A of A-10 is proved. This
  answers Q4 of `STATE.md` for hypercubes of dimension at least 3. Nothing leaves the
  repository without the owner.
- **Ruling on Proposition U, 7 Dec, 16:58.** After the audit of T-07 the
  proposition holds for fixed-point logic with counting (inflationary or monotone least
  fixed points, number ranges fixed by the size) on the same footing as for
  $C^\omega_{\infty\omega}$. Both forms rest on two things only: Theorem 3.1 of Gurevich
  and Shelah (sourced; its proof not checked here) and item 6.1 of T-02, the journal's
  Lemma 4.2 read for the segment hypergraph, which two audits followed in the journal
  but which is not written out here. T-08 writes it out. When T-08 passes its audit the
  chair rules Proposition U proved, on one sourced theorem.
- **Owner's decisions, 7 Dec, about 23:30.** The wording of T8 in the charter is
  adopted as the auditor of Z-04 proposed it; function problems are outside T8. The
  wording of the "open half" of the charter is kept for later (a todo; the proposed text
  is in `notes/a/A-13-separation-preprint-against-the-scheme.md`, §7). No expert for now.
  The profile is `standard`. A usage watch is installed (`tools/usage_watch.py`). The
  owner asks for the work to be pushed and published; the chair asks what "published"
  covers before anything leaves the repository.
- **Ruling on A-09, 7 Dec.** On the third audit: the lemmas of its §2.2 (A*, G*, C*, B*)
  and the product lemma are proved. The abstract theorem stays derived and conditional.
  No family other than hypercubes is claimed to be decided choicelessly.
- **Lesson, 7 Dec.** The chair twice wrote a summary count of defects into a ruling and
  was twice corrected from the notes' own logs. A ruling points to the record; it does
  not summarize it by a count.
- **Ruling on citations, 7 Dec.** Rule 10 bans model names in documents. An
  organisation named as the author of a cited text is a bibliographic fact and is cited
  as the source gives it.
- **Third ruling on A-07, 7 Dec, 23:00.** The hypercube theorem is proved:
  `ledger/2026-12-07-A-07-chair-3.md`, which names every ingredient, its written proof
  and its audits.
- **Ruling on the splicing lemma, 7 Dec.** Search and count: proved (written proof in
  `notes/s/S-06-splicing-novelty.md` §3.1, audited in run 146). The size bound on splices:
  derived. In print in substance, by specialization.
- **Ruling on Proposition U, third part, 7 Dec.** Proved with no condition:
  `ledger/2026-12-07-T-02-chair-2.md`, which names each ingredient, its written proof and
  its audit.
- **Ruling on unrefereed claims, 7 Dec.** A text that is not refereed by people and not
  checked here is recorded as a claim, with its standing as the source gives it. It is
  not a proved bound for the purposes of the hypotheses T1 to T8 and changes no status.
  This holds for the two preprints of September 2026 on choiceless polynomial time and
  for the Zenodo deposits of 2026.
- **Second ruling on A-07, 7 Dec.** "Proved" is suspended until the gluing lemma is
  written out and audited: `ledger/2026-12-07-A-07-chair-2.md`. No error was found. A
  ruling of "proved" must name, for every lemma the proof cites, where it is proved.
- **The charter, 7 Dec, 17:48.** By the owner's authorization the refuter column of T3
  is reworded: a bound refutes T3 only if its obstruction is an invariant of one instance
  or one solution set; failing the unique-witness test does not refute.
- **Merge, 7 Dec, 17:48.** All six team branches are merged to `main`, with every
  hand-in of block 2. This includes six hand-ins whose audits are still owed (H-06, A-09,
  Z-02, Z-04, Z-06, S-06); their status on the board is unchanged by the merge.
- **Ruling on Proposition U, second part, 7 Dec, 17:39.** Proved, for
  $C^\omega_{\infty\omega}$ and for fixed-point logic with counting, conditional on
  Theorem 3.1 of Gurevich and Shelah alone: `ledger/2026-12-07-T-02-chair-1.md`.
- **Ruling on Lemma 74, second part, 7 Dec, about 17:30.** On the audit of H-10 (pass)
  Lemma 74 of Pago 2023 is proved, in the form of `notes/h/H-10-lemma74-proof.md`. With
  H-05 the form that Lemma 80 needs is proved. Row L88-1c(i) of the H-05 note carries a
  bound that is unjustified in general; H-10 supersedes it, and the H-05 note is to say
  so. The background ruling is extended to Lagrange's theorem and the orbit–stabiliser
  theorem.
- **Ruling on background, 7 Dec.** The Jordan–Hölder theorem, the isomorphism theorems
  and Stirling's bounds count as standard background. A note names them as such and
  needs no source read for them.
- **Ruling on Lemma 74, 7 Dec.** The audit of H-09 found no step missing. The status
  "proved" needs one written proof in the repository (protocol, evidence table). H-10
  writes it in one note; its audit decides.
- **Ruling on partial credit.** When an audit fails a hand-in but confirms some of
  its statements, no status changes yet. The confirmed statements take their status
  when the reworked hand-in passes.
- **Ruling on the `Run` line of hand-ins.** `ledger/README.md` asks for the model
  family; `CLAUDE.md` rule 10 bans model names in documents. A hand-in points to its
  role file ("as set in `.claude/agents/<role>.md`") and names nothing more.

## Run log, block 1 (burst; 60 runs planned, not a hard limit by the owner's word of 7 Dec)

Builder, scout, formalizer and auditor runs count. Hand-ins are in `ledger/`.

| # | Issue | Role | Hand-in | Result |
| --- | --- | --- | --- | --- |
| 1 | T-01 | scout | `2026-12-07-T-01-scout-1.md` | sourced; step 4 "yes after four changes"; audit pending |
| 2 | H-01 | scout | `2026-12-07-H-01-scout-1.md` | sourced; five differences from E4; audit pending |
| 3 | A-01 | scout | `2026-12-07-A-01-scout-1.md` | sourced (preprint), part 3 derived; audit pending |
| 4 | Z-01 | scout | `2026-12-07-Z-01-scout-1.md` | partial; audit pending |
| 5 | T-01 | auditor | `2026-12-07-T-01-auditor-1.md` | fail: a hypothesis of Thm 1.1 dropped; "$k$-meager 2-multipede" not defined in the paper, a fifth change to step 4 needed |
| 6 | H-01 | auditor | `2026-12-07-H-01-auditor-1.md` | pass, six minor defects |
| 7 | A-01 | auditor | `2026-12-07-A-01-auditor-1.md` | pass, minor defects; part 3 a correct sketch; gap found in the proof of Thm 40 of the source |
| 8 | Z-01 | auditor | `2026-12-07-Z-01-auditor-1.md` | fail: B-002 pass, B-003 and B-004 fail |
| 9 | T-04 | builder | `2026-12-07-T-04-builder-1.md` | derived, sourced, computed; three corrections to E1; audit pending |
| 10 | T-05 | scout | `2026-12-07-T-05-scout-1.md` | sourced; the decision half of Proposition U found in substance in Bodirsky and Rydval; audit pending |
| 11 | A-02 | scout | `2026-12-07-A-02-scout-1.md` | sourced (conference version and an authors' copy), part 4 derived; audit pending |
| 12 | S-01 | builder | `2026-12-07-S-01-builder-1.md` | derived; four corrections to the record; audit pending |
| 13 | S-02 | scout | `2026-12-07-S-02-scout-1.md` | derived on sourced statements; five corrections to E5; audit pending |
| 14 | S-05 | builder | `2026-12-07-S-05-builder-1.md` | derived and sourced; two source copies of unknown origin; audit pending |
| 15 | L-01 | formalizer | `2026-12-07-L-01-formalizer-1.md` | checked (build); audit pending |
| 16 | L-01 | auditor | `2026-12-07-L-01-auditor-1.md` | fail: the source of an axiom misstated; counts for the outside library wrong. Build, versions, layout confirmed |
| 17 | T-01 | scout, second run | `2026-12-07-T-01-scout-2.md` | all eight defects answered; step 4 "yes after five changes"; second audit pending |
| 18 | H-01 | scout, second run | `2026-12-07-H-01-scout-2.md` | all six defects corrected; audited remarks added; merged |
| 19 | H-02 | scout | `2026-12-07-H-02-scout-1.md` | sourced (parts 1, 2), derived (part 3); audit pending |
| 20 | H-03 | builder | `2026-12-07-H-03-builder-1.md` | computed for dimensions 2 to 5; audit pending |
| 21 | A-02 | auditor | `2026-12-07-A-02-auditor-1.md` | fail: statements transcribed correctly; a count off by one, an entry bound false, part 4 fails, part 5 unclear |
| 22 | Z-01 | scout, second run | `2026-12-07-Z-01-scout-2.md` | entries reworked, template revised, B-001 in the revised form; second audit pending |
| 23 | A-01 | scout, second run | `2026-12-07-A-01-scout-2.md` | defects corrected; part 3 written as proofs; agrees that Thm 40 has a gap |
| 24 | A-04 | builder | `2026-12-07-A-04-builder-1.md` | derived and computed for dimensions 2 to 7: a scheme over subcubes that the builder could not break. Unaudited; two audits running |
| 25 | S-01 | auditor | `2026-12-07-S-01-auditor-1.md` | fail: the written proof of one identity is wrong (the identity is true); one correction to the record is false; most propositions can count as proved |
| 26 | S-02 | auditor | `2026-12-07-S-02-auditor-1.md` | fail: lemmas and propositions hold; one statement too wide, one claim not in its source; seven corrections to E5 stand |
| 27 | A-06 | builder | `2026-12-07-A-06-builder-1.md` | derived: the gap is real; a computed counterexample for pairs; a repair sketch; audit pending |
| 28 | T-04 | auditor | `2026-12-07-T-04-auditor-1.md` | fail: the main theorems are proved step by step and recomputed; two remarks wrong, two conjectures ill-posed or already settled, two source statements misreported, the 1992 paper not read in full |
| 29 | T-05 | auditor | `2026-12-07-T-05-auditor-1.md` | fail: an earlier, nearer source for Proposition U missed (Bodirsky, Pakusa, Rydval 2020, arXiv 2002.09451v1, Prop. 4.10); the "defines the solution" half follows from the decision half; no source found for the cohomological form of E1 |
| 30 | S-05 | auditor | `2026-12-07-S-05-auditor-1.md` | fail: the free theorem holds only if names are atoms apart from all other values, which the note omits; three source statements misreported |
| 31 | T-01 | auditor, second audit | `2026-12-07-T-01-auditor-2.md` | pass, five minor defects; step 4 stands after five changes, conditional on two unsourced results |
| 32 | L-01 | formalizer, second run | `2026-12-07-L-01-formalizer-2.md` | nine defects corrected; names and licence applied; clean build; second audit pending |
| 33 | Z-01 | auditor, second audit | `2026-12-07-Z-01-auditor-2.md` | fail on B-003 (one answer false); template, B-001, B-002, B-004 pass; both small-degree arguments on the source stand |
| 34 | A-01 | auditor, second audit (the proofs of part 3) | `2026-12-07-A-01-auditor-2.md` | pass: part 3 proved, checked step by step and by independent code; eight minor defects |
| 35 | H-05 | builder | `2026-12-07-H-05-builder-1.md` | derived: the needed form follows from Lemma 74; one step of the appendix not confirmed; audit running (run 48) |
| 36 | L-01 | auditor, second audit | `2026-12-07-L-01-auditor-2.md` | fail on one sentence about the source of an axiom; build, licence and eight earlier defects confirmed |
| 37 | H-02 | auditor | `2026-12-07-H-02-auditor-1.md` | fail: the range of a classical theorem misdescribed in two of three quotations; the search not recorded as the protocol asks; one derived claim not confirmed. Orbit sizes and examples recomputed and confirmed |
| 38 | A-02 | scout, second run | `2026-12-07-A-02-scout-2.md` | all defects answered; part 4 rewritten; second audit held |
| 39 | H-03 | auditor | `2026-12-07-H-03-auditor-1.md` | fail on one defect (pairs printed as gates); orbits, lattice and all nine circuit families confirmed by independent code |
| 40 | S-02 | scout, second run | `2026-12-07-S-02-scout-2.md` | defects answered; a new lemma and proposition on selectors for whole rows; second audit held |
| 41 | S-01 | builder, second run | `2026-12-07-S-01-builder-2.md` | both major defects answered; E6 shown to need extensionality, with an example; second audit held |
| 42 | A-06 | auditor | `2026-12-07-A-06-auditor-1.md` | pass, eight defects: both defects of the published proof are real; the counterexample to homogeneity for pairs confirmed by independent code; Pago's Thm 29 inherits one defect and has one of its own; the repair stays derived |
| 43 | T-02 | builder | `2026-12-07-T-02-builder-1.md` | derived: both halves with proofs; a formula with $k_0$ variables needs a $(3k_0+2)$-meager hypergraph; the decision half is a corollary of a proposition in print; one inclusion sourced only at second hand |
| 44 | S-05 | builder, second run | `2026-12-07-S-05-builder-2.md` | all thirteen defects answered; the hypothesis on names stated; second audit held |
| 45 | T-04 | builder, second run | `2026-12-07-T-04-builder-2.md` | all eight defects answered; a new proposition and a new corollary with proofs; the 1992 paper read in full; second audit pending |
| 46 | T-05 | scout, second run | `2026-12-07-T-05-scout-2.md` | the decision half of Proposition U is in print (later version of the paper); the first version's proof has a gap; no source found for the cohomological form of E1; second audit pending |
| 47 | L-02 | formalizer | `2026-12-07-L-02-formalizer-1.md` | partial by design: statements written and building; step 0 done; statement review held |
| 48 | H-05 | auditor | `2026-12-07-H-05-auditor-1.md` | pass, five minor defects: the implication from Lemma 74 to the form Lemma 80 needs is proved; Lemma 74's own proof stays derived, resting on two results not read |
| 49 | A-04 | auditor (proofs) | `2026-12-07-A-04-auditor-1.md` | pass, seven minor defects: no error found; both lemmas and the theorem hold step by step; own implementation from the bare graph correct for dimensions 2 to 7; size polynomial. The choiceless program is not written out |
| 50 | A-04 | auditor (independent implementation) | `2026-12-07-A-04-auditor-2.md` | pass for dimension at least 3: implemented from the note alone on the renamed unordered graph without choices; correct up to dimension 8; closed under automorphisms; growth as claimed. Five defects |
| 51 | Z-01 | scout, third run | `2026-12-07-Z-01-scout-3.md` | B-003 corrected and listed as a candidate refuter of T3; minor defects answered; third audit held |
| 52 | H-03 | builder, second run | `2026-12-07-H-03-builder-2.md` | the count corrected; no audited number changed; second audit pending |
| 53 | H-02 | scout, second run | `2026-12-07-H-02-scout-2.md` | defects answered; one claim withdrawn; disagrees with the first audit on one quotation; second audit pending |
| 54 | T-04 | auditor, second audit | `2026-12-07-T-04-auditor-2.md` | pass, six minor defects: all defects of the first audit resolved; classification, cohomological form, local triviality and the Q9 theorems proved |
| 55 | H-03 | auditor, second audit | `2026-12-07-H-03-auditor-2.md` | pass, seven minor defects; the count recounted by a second code; no confirmed number changed |
| 56 | T-03 | auditor (the audit of T-02) | `2026-12-07-T-03-auditor-1.md` | pass, nine minor defects: Proposition U stands for $C^\omega_{\infty\omega}$; the form for fixed-point logic with counting is conditional on an inclusion not read in a primary source; independent code confirms the interpretation and the count $3k_0+2$ |
| 57 | T-05 | auditor, second audit | `2026-12-07-T-05-auditor-2.md` | fail: local triviality is in print as folklore for 2-connected graphs, missed by the note; the part on Proposition U matches the sources; the gap in the first version's proof is real |
| 59 | H-02 | auditor, second audit | `2026-12-07-H-02-auditor-2.md` | pass, eight minor defects: the classical theorem reaches about $N^{1/2}$; above it only Pago's Lemma 74 and Thm 75 apply; one quotation in the literature omits an exception, shown by enumeration |
| 60 | A-07 | builder | `2026-12-07-A-07-builder-1.md` | derived: the program written out for dimension at least 3, no counting; preprocessing by first-order definitions with proofs; explicit bounds on steps and active objects; runs on the bare input for dimensions 3 to 7; audit pending |
| 61 | A-08 | scout | `2026-12-07-A-08-scout-1.md` | sourced: the literature states the question as open and gives beliefs that it is hard; no source found for the result or the construction after the listed searches; audit pending |
| 62 | T-05 | scout, third run | `2026-12-07-T-05-scout-3.md` | the folklore lemma placed: local triviality follows from it in one line; six minor defects corrected |
| 63 | T-05 | auditor, third audit (the diff only) | `2026-12-07-T-05-auditor-3.md` | pass, seven minor defects: the lemma reported correctly; both one-line derivations of local triviality hold |
| 64 | H-04 | builder | `2026-12-07-H-04-builder-1.md` | derived: a ranking in two cases; recommends the question on symmetric bases, tested first on the objects of A-04; audit pending |
| 65 | A-08 | auditor | `2026-12-07-A-08-auditor-1.md` | fail: the question is open in the literature and conjectured hard without restriction; the key device (a set over all decompositions) is in print for vertex sets with labelled cuts; the note's nearest source is a withdrawn preprint; a 2026 deposit mentions an unreleased result on the same query |
| 66 | L-06 | formalizer | `2026-12-07-L-06-formalizer-1.md` | partial by design: definitions complete, 50 statements building, the definitions evaluated for dimension at most 2; statement review pending |
| 67 | H-04 | auditor | `2026-12-07-H-04-auditor-1.md` | fail: the standing of A-04 overstated; one claimed equivalence holds in one direction only; one statement contradicts the audit of A-06. The restated questions, the gap table and several remarks are supported |
| 68 | A-07 | auditor | `2026-12-07-A-07-auditor-1.md` | fail on one false bound on the work; every construct is in the model, no choice, no counting; the bounds on steps and active objects hold; the auditor's own run of the program text agrees for dimensions 3 to 7. Two proofs to complete |
| 69 | A-08 | scout, second run | `2026-12-07-A-08-scout-2.md` | the question is stated as open and conjectured hard; the device is in print for another index family; no source found for the table over subcubes, the blocks and the equality join; a 2026 deposit names a result on the same query without stating it; second audit pending |
| 70 | L-06 | auditor (statement review) | `2026-12-07-L-06-auditor-1.md` | pass at the statement stage: every definition defines the note's object; the main theorem is stated for every dimension and charge; a transcription agrees with the reference implementation |
| 71 | A-08 | auditor, second audit | `2026-12-07-A-08-auditor-2.md` | pass: the question is stated as open, conjectured hard without restriction, conjectured not definable only for a class; one device in print for another index family; no source found for the table over subcubes, the blocks and the equality join; a deposit of November 2026 names a result on the query and does not state it |
| 72 | A-07 | builder, second run | `2026-12-07-A-07-builder-2.md` | the work bound withdrawn and recounted; consistency of updates proved mode by mode; one proof written in full; second audit pending |
| 73 | H-04 | builder, second run | `2026-12-07-H-04-builder-2.md` | all defects answered; statuses of A-04 and A-07 as the record gives them; recommends testing the paper's definitions on the sets the program activates; second audit pending |
| 74 | T-06 | builder | `2026-12-07-T-06-builder-1.md` | conjectured as a whole: some cells sourced, some derived with gaps named, some open; audit held at the gate |
| 75 | H-04 | auditor, second audit | `2026-12-07-H-04-auditor-2.md` | pass, twelve minor defects: no status raised; the recommendation is sound if the program runs on the paper's structures |
| 77 | L-06 | formalizer, proof stage | `2026-12-07-L-06-formalizer-2.md` | 30 of 50 statements proved with no open proof beneath them: the main theorem for every dimension and charge, Lemma A, Lemma B, the join facts, equivariance under flips. Open: the statements on cube automorphisms and most of the sizes. Not audited |
| 78 | A-07 | auditor, second audit | `2026-12-07-A-07-auditor-2.md` | pass, one moderate and seven minor defects: no error found; every construct in the model, no choice, no counting; steps and active objects recounted from the text; the auditor's own interpreter, which refuses clashing steps, agrees for dimensions 3 to 7. Two lemmas cite each other; to be written as one induction before the theorem is ruled proved |
| 79 | A-10 | builder | `2026-12-07-A-10-builder-1.md` | derived: the literature's structures differ from E1 only by the edge inside each pair; the two define each other for dimension at least 3; one extra step; audit pending |
| 80 | A-10 | auditor | `2026-12-07-A-10-auditor-1.md` | pass: the definition is that of Pago 2023 and of the dissertation exactly; the translation stands; own generator agrees for dimensions 2 to 8. The survey's looser presentation is not covered |
| 76 | A-08 | scout, third run | `2026-12-07-A-08-scout-3.md` | eight defects corrected; the convention stated at the head of the note |
| 58 | A-06 | builder, second run | `2026-12-07-A-06-builder-2.md` | eight defects corrected; without the support bound only the sensitivity items of four theorems are lost |

The window reset at 06:40. Runs 37, 42 to 51 were resumed from their saved state at
06:42.

Runs 7 to 10, 12 to 14 were cut off by the five-hour usage window at about 01:12 and
resumed from their saved state at 01:42.

## Run log, block 2 (burst; from 7 Dec, 16:20)

| # | Issue | Role | Hand-in | Result |
| --- | --- | --- | --- | --- |
| 81 | A-07 | builder, third run (defects A1, A3) | `2026-12-07-A-07-builder-3.md` | derived: A1 to A8 corrected; Lemmas 7 and 8 written as one induction on the step number over an explicit schedule; the initial condition stated; no new mathematics; one sentence the audit suggested is not literally true and was reworded. Check of the diff running (run 97) |
| 97 | A-07 | auditor, third audit (the diff) | `2026-12-07-A-07-auditor-3.md` | pass, six minor defects: no error; Lemmas 7 and 8 as one induction are correct and not circular; the schedule is right for every dimension at least 3 and matches two runners step by step for dimensions 3 to 7. One sentence owed before the ruling (B5: fix the mode constants as the von Neumann ordinals). Correction running (run 118) |
| 118 | A-07 | builder, fourth run (B1 to B5) | `2026-12-07-A-07-builder-4.md` | B1 to B5 corrected; no program text, bound or statement changed. The chair read the diff and ruled: `2026-12-07-A-07-chair-1.md` |
| 123 | H-06 | builder | `2026-12-07-H-06-builder-1.md` | derived and computed (dimensions 3 to 7): every activated set of large support fails Def 17; the CFI-symmetric ones have support at most $2(n-1)$; so the program is not CFI-symmetric in the support reading of Def 19, and the premise of Thms 1, 31, 67 fails at every dimension from 3; no contradiction with Thm 2 arises. Two corrections to A-04 and H-04 proposed. Audit owed |
| 124 | A-09 | builder | `2026-12-07-A-09-builder-1.md` | derived, small cases computed: the scheme needs an invariant, definable family of vertex sets closed under halving with an edge labelling of $O(\log N)$ labels per boundary; admit: Hamming graphs, tori, products, folded and halved cubes (definability from the bare graph not checked); do not: complete and complete bipartite graphs; undecided: expanders, random 3-regular graphs. Audit owed |
| 119 | A-10 | builder, third run (E1 to E4) | `2026-12-07-A-10-builder-3.md` | wording corrected; no theorem or proof step changed; the bound of one extra object restated for the mode constants that A-07 now fixes |
| 82 | A-10 | builder, second run (corrections; three presentations) | `2026-12-07-A-10-builder-2.md` | derived: seven defects corrected; the structures of the two algorithm papers, without their preorder, are those of E1 and are covered for dimension at least 3; the 2024 survey fixes no presentation for unordered base graphs; Theorem B holds for Pago's convention only. Audit running (run 96) |
| 96 | A-10 | auditor, second audit (the changes) | `2026-12-07-A-10-auditor-2.md` | pass, four minor defects: no error found; without their preorder the graphs of the two algorithm papers are the E1 graph exactly; Theorem A covers Pago's graphs and the E1 graphs for dimension at least 3; Theorem B covers Pago's graphs only, from dimension 2; not covered: the survey's presentation (ordered only) and the 1992-style presentation. All conditional on the A-07 Theorem |
| 83 | L-06 | auditor (the Lean build) | `2026-12-07-L-06-auditor-2.md` | pass, three minor defects: clean build; 30 of 50 statements free of `sorryAx`; the main theorem, for every dimension and charge, rests on the three standard axioms only; statements unchanged since the review. Not covered: the program of A-07, cube automorphisms, the sizes |
| 84 | T-07 | scout | `2026-12-07-T-07-scout-1.md` | sourced: Otto 1997, Cor. 4.20 (p. 108), with its proof chain read in an author's copy; a sketch in Grädel and Otto 1993, Lemma 3.2; a sketch in Cai, Fürer, Immerman 1992, Remark 7.2; the definition is the one T-02 points to; a bridge to the other definitions derived. Audit running (run 101) |
| 101 | T-07 | auditor | `2026-12-07-T-07-auditor-1.md` | pass: Cor. 4.20 of Otto 1997 is stated correctly and T-02's use is within its hypothesis; a direct proof of the inclusion for inflationary and for monotone least fixed points is written out in the hand-in. One major defect confined to the note's bridge lemma: it fails for partial fixed points (a counterexample on two elements); T-02 does not use that case. Six minor defects. The inclusion is no longer a condition on Proposition U |
| 107 | T-07 | scout, second run (corrections) | `2026-12-07-T-07-scout-2.md` | corrections made: the bridge lemma limited to inflationary and monotone least fixed points; the audit's direct proof in the note; the allowed sentence in section 7. To be checked together with T-08 by its auditor |
| 108 | T-08 | builder | `2026-12-07-T-08-builder-1.md` | derived and computed: the journal proof goes through in the form T-02 uses; every auxiliary statement proved in the note; only definitions taken from the paper; nine small slips in the printed proof, none a gap; small cases agree and the test has teeth. T-02 updated. Proposition U now rests on this lemma and on Thm 3.1 (sourced). Audit running (run 122) |
| 122 | T-08 | auditor | `2026-12-07-T-08-auditor-1.md` | pass, five minor defects, none in a proof step: the lemma matches item 6.1 of T-02 in every parameter and covers both uses; every step checks against the journal; the proof is by induction on formulas, so no game form has to be matched; own computation agrees up to 4 variables on 69 elements. The chair ruled: `2026-12-07-T-02-chair-1.md` |
| 85 | A-02 | auditor, second audit | `2026-12-07-A-02-auditor-2.md` | pass, nine minor defects: all twelve earlier defects resolved; the journal version agrees with the conference version in every statement used and keeps one misprint, shown by test; the owner's copy of Abu Zaid and others is the authors' copy again. The entry of E2, row 2, for choiceless polynomial time stays derived: it needs counting, holds for multipede systems only, and no source read supports "open otherwise" |
| 86 | S-01 | auditor, second audit | `2026-12-07-S-01-auditor-2.md` | pass, three minor defects: both major defects resolved; the no-selector lemma needs extensionality, with the example confirmed by hand and by code; the list of statements that may be ruled proved is in the hand-in; 6.4, 7.7 and 9.3(a) rest on unread sources |
| 87 | S-02 | auditor, second audit | `2026-12-07-S-02-auditor-2.md` | pass, one moderate defect (three selector cells need "and in no class above") and minor ones: all eight earlier defects resolved; the lemma and proposition on selectors hold, by independent code; Thm 22 and Cor. 23 of Atserias, Bulatov, Dawar lack the core hypothesis as printed, with a counterexample; the bounded-width theorem for cores is now sourced from Barto and Kozik; the corrections to E5 stand |
| 88 | S-05 | auditor, second audit | `2026-12-07-S-05-auditor-2.md` | pass, six minor and two trivial defects: all thirteen earlier defects resolved; the free theorem holds under the hypothesis that names are atoms apart from all other values, and the hypothesis is needed for the clocked form; the published text of Beeri, Milo, Ta-Shma matches the preprint. On Q8 nothing is proved |
| 89 | Z-01 | auditor, third audit | `2026-12-07-Z-01-auditor-3.md` | pass, eight minor defects: B-003 now correct and agrees with the source; the printed theorem fails at degrees 1 and 2, by a second argument; B-003 does not refute T3: its bound is false at degrees 1 and 2 and not established from degree 3 on (rests on Fuchs, unread: Z-08). Proposal for the owner: the refuter column of T3 should test "lives in the family" |
| 90 | Z-07 | scout | `2026-12-07-Z-07-scout-1.md` | sourced (full text): the lemma is Cor. 5.9 with Prop. 5.11; joining them is one derived step; no off-by-one in this source; the game of B-002 is not the form the source prints; the source gives the inclusion for one-sorted fixed-point logic only, by reference. Audit running (run 95) |
| 95 | Z-07 | auditor | `2026-12-07-Z-07-auditor-1.md` | fail: the sheet reports the source accurately, but the derived step is false at two variables (the 6-cycle against two triangles, computed); the game the source prints is strictly harder for the second player than the game of B-002; the auditor finds Prop. 5.11 of the source false as printed for 2 and 3 variables, which needs a second check before it is recorded as a finding. Rework running (run 103) |
| 103 | Z-07 | scout, second run | `2026-12-07-Z-07-scout-2.md` | sourced: the audit's three claims recomputed and confirmed; no shift by one in the source's game; Prop. 5.11 of the source fails at 2 and 3 variables under the reading of its Def. 3.1, and holds under another reading under which Cor. 5.9 fails; the false step withdrawn; the lemma of B-001 and B-002 now rests on Otto 1997 with one derived step. Second audit running (run 111) |
| 111 | Z-07 | auditor, second audit | `2026-12-07-Z-07-auditor-2.md` | pass, seven minor defects: all eight earlier defects resolved; the statements of Otto 1997 match the source; the derived step (the second player wins the game of B-002, hence equivalence in the counting logic) is proved; the statement on Prop. 5.11 of Hella 1996 under two readings of its Def. 3.1 is exact, confirmed by two independent runs |
| 91 | T-06 | auditor | `2026-12-07-T-06-auditor-1.md` | fail on two cells: rank logic decides systems over a fixed group of squarefree exponent, so that cell is not open; one argument for a rank-logic cell fails at a step, though its conclusion holds by computation. The lemmas, propositions, finite claims and all quoted statements check. Eleven minor defects. Rework running (run 102) |
| 102 | T-06 | builder, second run | `2026-12-07-T-06-builder-2.md` | derived: rank logic decides systems over a fixed group of squarefree exponent, by a splitting lemma; the open cell reduced to cyclic factors of prime-power order; the failed argument repaired by another route; all minor defects answered; one cell added beyond the audit's list. The table stays conjectured. Second audit running (run 109) |
| 109 | T-06 | auditor, second audit | `2026-12-07-T-06-auditor-2.md` | pass, three minor defects: both major defects and all minor ones resolved; the splitting lemma, the reduction of the open cell to cyclic groups of prime-power order, the repaired cell and the added cell hold step by step, by independent code and against the sources. One mark to lower (a survey sentence, not a primary source) |
| 92 | H-08 | scout | `2026-12-07-H-08-scout-1.md` | sourced (Section 5.2 in full, from page images): Thms 5.2A and 5.2B with all cases; case (ii) is in the book for every $r\le n/2$, so the omission is in two quotations; the book proves 5.2A and leaves 5.2B as an exercise; sixteen edits proposed for H-02. Audit running (run 99) |
| 99 | H-08 | auditor | `2026-12-07-H-08-auditor-1.md` | pass, one moderate and three minor defects: both theorems match the scan; the twelve exceptions and case (ii) confirmed by independent code; the quotations in Babai 2015 (Thm 8.4.2) and in Harman and Kalinov omit a case, each with a counterexample that meets all hypotheses; Thm 5.2B stays a statement only, the book gives no proof. Edits to H-02: fifteen of sixteen, three of them amended. Application running (run 104) |
| 104 | H-08 | scout, second run (the edits to H-02) | `2026-12-07-H-08-scout-2.md` | fifteen audited edits applied to H-02, three as amended; H-08 corrected; no status raised. The edits were audited before they were applied; the application is not audited again |
| 93 | H-09 | scout | `2026-12-07-H-09-scout-1.md` | sourced and derived: the supplied Pálfy paper is not the one cited and cannot replace it; Babai, Cameron, Pálfy 1982 not read (the publisher refuses scripts); the book reports it with another hypothesis and bound than the paper's Lemma 89; replacements for every outside input written from Dixon and Mortimer, Thms 5.2A, 3.3B, 5.3A, 5.6A. Audit running (run 98) |
| 98 | H-09 | auditor | `2026-12-07-H-09-auditor-1.md` | pass, five minor defects: every quoted statement matches the page images; the replacement lemma, the corollary, the unstated fact (sharp at $m\ge9$) and the replacement for Case 3 hold; thresholds recomputed. No mathematical step of Lemma 74 is missing. Not yet proved in the protocol's sense: the proof is spread over three texts (H-10) |
| 105 | H-10 | builder | `2026-12-07-H-10-builder-1.md` | derived: a complete proof in one note, in a uniform form with $c=1/(e2^k)$ and explicit thresholds; no gap found; one step of the paper and of the audited repair of H-05 (a bound that needs an invariant set) is unjustified in general and is replaced by a weaker bound that suffices. Audit running (run 113) |
| 113 | H-10 | auditor | `2026-12-07-H-10-auditor-1.md` | pass, five minor defects: every step holds; the case splits and the induction are complete; the criticism of the paper's bound is right and the replacement suffices; every threshold reproduced by independent code; no failure on 52 groups. The audited repair of H-05 used the same unjustified bound and its audit passed it |
| 94 | A-08 | scout, fourth run (the two dissertations) | `2026-12-07-A-08-scout-4.md` | sourced: in the journal paper and the two dissertations no theorem covers unordered hypercubes (the degree condition fails; the others need a preorder in the input); nearest devices named with their differences; open problem stated there for general and for cubic graphs; two items seen in a listing and not opened. Audit running (run 100) |
| 100 | A-08 | auditor, third audit (section 10) | `2026-12-07-A-08-auditor-3.md` | fail on three moderate defects; the core sentence stands: every theorem on the query in the three sources was read in full text and none covers unordered hypercubes. Defects: Pago's Corollary 3 is about the hypercube as input, not the CFI graph; the hyperterm device has a published source (Abu Zaid and others 2014) and is nearer to the scheme's block points than the note says; two works that pose the question do not use Pago's convention. The second Zenodo record says nothing on the query; one 2025 dissertation not openable. Rework running (run 106) |
| 106 | A-08 | scout, fifth run | `2026-12-07-A-08-scout-5.md` | reworked: the hyperterms of Abu Zaid and others 2014 (Def. 8, Lemma 10) are the nearest published source for the block points, and their addition over $\mathbb Z_2$ is the scheme's split step; they differ by ordered pairs and one bracketing fixed by the preorder; no source found for the union over bracketings, the gluing, the table over subcubes and the equality join. Fourth audit running (run 112) |
| 112 | A-08 | auditor, fourth audit (the rework) | `2026-12-07-A-08-auditor-4.md` | pass, seven minor defects: the earlier defects resolved; a union over one-vertex splits is in print (Pakusa, Schalthöfer, Selman), so "no source for a union over bracketings" must be narrowed; three more devices of Abu Zaid and others to be named; a fourth presentation of the CFI graph to be listed. No short derivation of the scheme from their theorems on the natural routes: each needs an object whose orbit is not polynomial (derived; not a proof that no reduction exists). Corrections running (run 121) |
| 121 | A-08 | scout, sixth run (E1 to E7) | `2026-12-07-A-08-scout-6.md` | E1 to E7 corrected: "no source found" limited to the union over all halving splits of a subcube by direction, with unnamed shift pairs and the gluing; the questions for an expert rewritten, the two known devices first. Not audited again (minor corrections) |
| 110 | L-06 | formalizer, proof stage, second run (the remaining 20) | `2026-12-07-L-06-formalizer-3.md` | 18 of 20 closed: 48 of 50 statements on the three standard axioms; Lemma A and Lemma B complete; the number of table tuples formally $O(5^n)$; invariance under cube automorphisms proved. Open: one statement that needs the automorphism group of the hypercube, and one that follows from it. No statement changed. Audit running (run 120) |
| 120 | L-06 | auditor (the build, second) | `2026-12-07-L-06-auditor-3.md` | pass, three minor defects: clean build; 48 of 50 statements on the three standard axioms, replayed by the kernel checker; all reviewed declarations unchanged; the new auxiliary definitions occur in proofs only; the sizes agree with the note and with an enumeration to dimension 6. Not formal: that the listed cube automorphisms are all of them; the program of A-07; the active objects in the model |
| 114 | Z-02 | scout | `2026-12-07-Z-02-scout-1.md` | sourced: B-005 (Anderson and Dawar: the support theorem and the translations) and B-006 (Dawar and Wilsenach: the permanent bound, the determinant upper bound), both read in full; both support T5; B-006 meets the refuter column of T3 as worded and not under the reading proposed in run 89; two slips in the sources reported, one with a computed counterexample. Audit owed (held: the window) |
| 115 | Z-04 | scout | `2026-12-07-Z-04-scout-1.md` | sourced and derived: T8 confirmed so far and narrowed in four ways (logics that contain counting; decision problems only, with Rossman 2010, Thm 6.1 as the nearest refuter for function problems; the twist is in the instances, not the template; it may sit deep in the cokernel); four of five settings fail exactly on abelian equations, the overlap gap is the exception; entries B-020 to B-022; one attribution in E9 wrong. Audit owed (held: the window) |
| 116 | Z-06 | scout | `2026-12-07-Z-06-scout-1.md` | sourced: seven of eight rows of E9 read from the sources; two verified with precisions, five corrected (rows 1, 3, 6, 7, 8); row 2 not reached, no open copy; entries B-030 to B-036; the run took about 75 minutes, over the limit. Audit owed (held: the window) |
| 117 | S-06 | scout | `2026-12-07-S-06-scout-1.md` | sourced: the spliced circuits and the binary search are in print in Boyle, Chung, Pass (ePrint 2013/650, Thm 6.2, Lemma 6.3), for a probabilistic adversary on obfuscated circuits and with a bound on the number of differing inputs; neither statement implies the other; no source found for the deterministic form with $n+2$ calls; four sources not opened. Audit owed (held: the window) |

The usage window ran out at about 16:35, without a reading at 97 percent: the chair
cannot see the meter, and this window had begun at 11:40. Runs 84, 85, 88, 91 and 95 to
100 were cut off and resumed from their saved state at 16:42. A fresh window began at
16:40; the chair counts runs from there.

## Run log, block 3 (burst; from 7 Dec, 17:50, after the owner's reset of the usage figures)

| # | Issue | Role | Hand-in | Result |
| --- | --- | --- | --- | --- |
| 125 | H-06 | auditor | `2026-12-07-H-06-auditor-1.md` | pass, five minor defects: the proofs hold for every dimension from 3; an own implementation of Def 17 agrees row by row for dimensions 3 to 6; the undecided reading of Def 19 is decided by the texts (the support reading); **no theorem of the paper or of the dissertation has hypotheses the program meets and a conclusion it contradicts**; the support theorem (Thm 29) is met by the points of blocks of dimension $n-2$. Under the support reading the dissertation's conjecture (p. 25) that the query is not definable by a CFI-symmetric algorithm is untouched; its conjecture of hardness (p. 97) is what the theorem answers. Corrections running (run 149) |
| 149 | H-06 | builder, second run (m1 to m5) | `2026-12-07-H-06-builder-2.md` | corrected; a new lemma on the support of points of blocks of dimension $n-2$ ($2^{n-2}\le s\le 2^{n-2}+n$), derived and computed for dimensions 4 to 6, not audited; a section listing every lower-bound statement of the two texts against the program |
| 126 | A-09 | auditor | `2026-12-07-A-09-auditor-1.md` | fail: the abstract theorem stands as derived and conditional; the product lemma is false as stated (a counterexample), the criterion for Cayley graphs is false (it omits definability and invariance), the torus row is wrong at side 4, and the builder's equivariance test cannot detect a system that is not invariant. An own engine gives the correct parity on 18 base graphs. Rework running (run 148) |
| 148 | A-09 | builder, second run | `2026-12-07-A-09-builder-2.md` | reworked: the theorem is conditional on definability from the bare CFI graph, proved for hypercubes only; the product lemma restated with a condition (connected commuting-splits graph in each region) and proved for products of complete graphs, paths and cycles; Cayley systems admit only with gluing and invariance; the torus excluded at side 4; invariance tested against the full automorphism group on all examples. Second audit running (run 154) |
| 154 | A-09 | auditor, second audit | `2026-12-07-A-09-auditor-2.md` | pass, two moderate defects to fix before anything is ruled: the status of the hypercube case must follow the rulings; the generalized gluing lemma that the abstract theorem needs (for refinements into 3 and 4 pieces and their transitive closure) is not written out and not listed as missing. All fourteen earlier defects resolved; the product lemma with its connectivity condition has a complete proof; no counterexample among 13109 random products. Corrections running (run 162) |
| 162 | A-09 | builder, third run (F1 to F7) | `2026-12-07-A-09-builder-3.md` | derived: a generalized gluing lemma (G*) with Lemmas A*, C*, B* written out, each step of the hypercube proof carried over with a table of which hypothesis replaces which property; the generalized program text is not written, and the theorem says so; "admits" is used for hypercubes only. Third audit running (run 166) |
| 166 | A-09 | auditor, third audit (the generalized lemmas) | `2026-12-07-A-09-auditor-3.md` | pass, three minor wording defects: the generalized Lemmas A*, G*, C*, B* hold step by step; the clauses hold on all 15272 commuting split pairs of thirteen examples and fail on all 1590 non-commuting ones; examples built to fail one hypothesis fail exactly there. Nothing beyond hypercubes is decided choicelessly |
| 127 | Z-02 | auditor | `2026-12-07-Z-02-auditor-1.md` | pass, with corrections owed: every source statement in B-005 and B-006 matches the full text; both reported slips confirmed by independent code, and two more found; under the reworded T3 the entry B-006 is not a refuter; B-005 overstates its support for T5. Corrections running (run 143) |
| 143 | Z-02 | scout, second run (corrections) | `2026-12-07-Z-02-scout-2.md` | all twelve defects corrected; under the reworded T3 neither entry is a refuter; four slips in the two sources recorded with the audit's computations. Not audited again (corrections after a pass) |
| 128 | Z-04 | auditor | `2026-12-07-Z-04-auditor-1.md` | fail on three major defects; every sourced statement matches its source and no refuter of T8 was found. Defects: unrefereed preprints of September 2026 that claim a problem in polynomial time not definable in choiceless polynomial time with counting are missed, though one is recorded in `notes/a/A-08-novelty-search.md` 2.8, so three sentences of the note are false as of today; the printed form of T8 (Bodirsky and Rydval; Pakusa's dissertation) is not cited; "fails exactly when" is overstated for the overlap gap. Rework running (run 142) |
| 141 | A-13 | scout | `2026-12-07-A-13-scout-1.md` | sourced and derived: two preprints of 23 and 24 Sep 2026 (doi 10.83295/w6f2-js7n; 10.83295/pybe-sguw), an organisation as author, produced by an AI model by their repository's account, no referee named. The first claims an $\mathbb F_3$ system on 3-dimensional grids with Heisenberg groups on edge states that is not definable in choiceless polynomial time with counting. The scheme does not apply to those structures (derived): every base-level property holds, but Lemma A fails, since an object that fixes a block's value has orbit at least $3^{r+1}$ in the number $r$ of rim faces. Neither text states anything the hypercube theorem contradicts. Nothing more is released on the unstated hypercube result. Audit running (run 159) |
| 159 | A-13 | auditor | `2026-12-07-A-13-auditor-1.md` | pass, two major defects of wording and nine minor: every statement matches the PDFs but one; the orbit lemma is correct step by step; own code confirms the orbits at side 2 and the codimension at sides 3 to 6; every split system made of boxes has a cut of large rim, and no other family tried runs, so the obstruction is not an artefact of boxes, though not proved for every family. The two texts concern comparable logics and do not conflict. Defects: the limit to box regions is dropped in three places; the proposed charter text credits the second preprint with the first's claim and drops that the question is open in the refereed literature. Corrections running (run 167) |
| 167 | A-13 | scout, second run (corrections) | `2026-12-07-A-13-scout-2.md` | corrected: the answer is stated for box regions only, as derived; the auditor's argument on boxes and its list of other families taken in, credited; the audit's exact sentences for the charter and for A-11 quoted. Not audited again (corrections after a pass) |
| 142 | Z-04 | scout, second run | `2026-12-07-Z-04-scout-2.md` | reworked: T8 confirmed so far with one narrowing (decision problems only) and is in print in substance (Bodirsky and Rydval v8, p. 2; Pakusa's dissertation, pp. 69, 73); the unrefereed claims of 2026 added as claims, each hard pair a twist over an abelian group; the overlap gap stated in one direction. Second audit running (run 150) |
| 150 | Z-04 | auditor, second audit | `2026-12-07-Z-04-auditor-2.md` | fail on one sentence in two places ("Rossman's is the only non-definability result": Pago, CSL 2021, is another); ten of eleven defects resolved; all 2026 claims reported correctly, each hard pair an abelian twist, Liston's Theorem B included; an exact wording for T8 proposed for the owner. Stuck after two fails; ruling `2026-12-07-Z-04-chair-1.md`: a narrow third attempt (run 155) |
| 155 | Z-04; B-004 | scout, third run (narrow); the audited rows of B-004 | `2026-12-07-Z-04-scout-3.md` | the sentence corrected in the note and in B-022 (Pago, CSL 2021, Cor. 3, read); rows added; the auditor's wording of T8 carried unchanged; B-004 carries the audited rows. Check of the diff running (run 158) |
| 158 | Z-04 | auditor, third audit (the diff) | `2026-12-07-Z-04-auditor-3.md` | pass, three minor wording defects: the sentence is corrected and true as of today; the new rows match their sources; nothing else changed; B-004 is faithful to the audited text |
| 129 | Z-06 | auditor | `2026-12-07-Z-06-auditor-1.md` | fail on five major defects: three of the scout's corrections to row 1 are themselves wrong (the lemma allows linear dimension; the limit is stated in the source; the cited limit covers gadget compositions only); row 8 misses that amortized size vanishes with fan-out; one oracle test is answered in a held source. The corrections to rows 3 and 4 stand. Row 2 partly verified from the 1982 journal text. Two of the audit's own points rest on unaudited derivations. Rework running (run 145) |
| 145 | Z-06 | scout, second run | `2026-12-07-Z-06-scout-2.md` | reworked: all thirteen defects accepted; the auditor's two derivations checked step by step and agreed; a new entry B-037 from Karp and Lipton 1982, Thm 6.1; the proposed table of E9 now matches the auditor's in substance. Second audit running (run 152) |
| 152 | Z-06 | auditor, second audit | `2026-12-07-Z-06-auditor-2.md` | pass, one moderate and five minor defects: twelve of thirteen defects fixed; the slip in Li and Yang confirmed against the original lemma; the auditor repaired its own unproved step on gadget compositions and tested it; B-037 matches the source. The chair entered the audit's table into `STATE.md` ("E9 as audited"). Two derivations on row 1 await a second reader |
| 130 | S-06 | auditor | `2026-12-07-S-06-auditor-1.md` | fail: no nearer source, but the comparison is wrong: with the identity as obfuscator and a deterministic extensional functional, the argument of Boyle, Chung, Pass, section 6.1, gives the lemma in a few lines with $n+2$ calls. **The splicing lemma is in print in substance.** An older use of the same search in another setting: Rivest and Schapire 1993, section 4.5. Rework running (run 140) |
| 140 | S-06 | scout, second run | `2026-12-07-S-06-scout-2.md` | reworked: the specialization written out in nine steps and confirmed by an own script; the deterministic form adds only the absence of a bound on differing inputs and an exact call count; the same search read in Rivest and Schapire 1993; texts proposed for E8 and B-004. Second audit running (run 146) |
| 146 | S-06 | auditor, second audit | `2026-12-07-S-06-auditor-2.md` | pass, four minor defects: the specialization is correct step by step; $n+1$ calls suffice when the hypothesis is given and not checked, and the shorter search errs when it fails; the report of Rivest and Schapire matches the source; exact texts for E8 and B-004 given. The chair entered E8 into `STATE.md` and ruled the search and count proved; the size bound on splices stays derived. The edits to B-004 are owed by Team Z |
| 131 | T-09 | builder | `2026-12-07-T-09-builder-1.md` | derived and computed: the printed proof goes through; eleven small defects, among them one step never stated (an independence, which holds); oddness comes from a deterministic theorem of the paper, not from a rank argument; explicit parameters and failure bounds; explicit odd meager examples for $l=2,3,5$ found by another process and verified. Audit running (run 138) |
| 138 | T-09 | auditor | `2026-12-07-T-09-auditor-1.md` | pass, four minor defects, none in a proof step: the statement is the journal's; the deterministic theorem is proved in the note; the four estimates and the unstated independence hold; the failure bounds recomputed in exact arithmetic; the three examples verified by own code. The chair ruled: `2026-12-07-T-02-chair-2.md` |
| 153 | T-09, T-02 | builder (wording corrections; statuses to the ruling) | `2026-12-07-T-09-builder-2.md` | done: the three notes read as the ruling does; the audit's reduction taken into T-09 as a lemma; the count of small slips in the printed existence proof is thirteen, not eleven |
| 132 | A-12 | auditor (referee, blind to earlier audits) | `2026-12-07-A-12-auditor-1.md` | pass, minor revision: no error, no hidden choice; an own implementation on the relabelled bare graph agrees object by object for dimensions 3 to 7 and is invariant under random automorphisms. One moderate defect: the gluing lemma is used and has no written proof in either note. One defect in the program text: conditionals without closing marks, with a second reading that never halts. The chair suspended "proved": `2026-12-07-A-07-chair-2.md`. Revision running (run 147) |
| 147 | A-04, A-07 | builder (the revision asked by the referee) | `2026-12-07-A-04-builder-2.md` | derived: the gluing lemma (Lemma G) stated and proved for every case with no appeal to computation (blocks of dimension at least 2; the quarter set of a split element is the set of the 8 transversals of the four quarter blocks with its value); a proposition that the construction by matchings and classes gives the points, by induction; the definition of points and Lemma A as one recursion, with no citation from A-07; the program's conditionals closed; the promise stated. A script agrees up to dimension 7. Audit by the referee running (run 157) |
| 157 | A-04, A-07 | auditor (the referee of A-12, on the revision) | `2026-12-07-A-12-auditor-2.md` | pass; as referee: accept. Lemma G and Proposition C are complete written proofs, case by case; cited by number where A-07 uses them; no cycle between the notes; the program text has one reading and its 46 update rules are unchanged; nothing is used without a written proof. Six editorial defects. The chair restored "proved": `2026-12-07-A-07-chair-3.md` |
| 160 | A-04, A-07 | builder (editorial N1 to N6) | `2026-12-07-A-04-builder-3.md` | N1 to N6 corrected; Proposition C presented as one recursion; status lines set to the third ruling. The diff is 166 insertions and 90 deletions, more than editorial in size, and touches the text the ruling rests on: the referee checks it (run 163) |
| 163 | A-04, A-07 | auditor (the referee; the editorial diff) | `2026-12-07-A-12-auditor-3.md` | the diff is exact: no statement weakened, no proof step dropped, no line of the program, guard, range or bound changed; "proved" unaffected. Fail on one point only: the audit record "one error and one gap", in both notes and in the chair's third ruling, is incomplete; the notes' own logs record more defects, all closed. The chair corrected its ruling. Notes being corrected (run 165) |
| 165 | A-04, A-07 | builder (the audit record; two trivial points) | `2026-12-07-A-04-builder-4.md` | the record in both notes now lists every defect found and closed with the audit that found each; the builder notes that the chair's corrected sentence still miscounted (six audits, not five; more than one correction outside the theorem). The chair corrected the ruling a second time and gives no count |
| 161 | A-11 | builder, second run (the write-up brought up to the revised notes) | `2026-12-07-A-11-builder-2.md` | rewritten, about 8700 words: a claim paragraph at the top; the promise in every statement; a section answering the referee's three points; Lemma G condensed from the audited text; H-06 as audited; the Lean results; the exact audit record. Audit running (run 164) |
| 164 | A-11 | auditor | `2026-12-07-A-11-auditor-1.md` | fail: the mathematics is right (sections 4 to 6 match the audited notes; the worked example, the diagrams and every bound pass 51 checks of own code), but the text may not be shown outside as it stands. One major defect (the audit record), six moderate (the definition of active objects omits a clause; one Lean tag too wide; the paragraph on significance names the wrong logic and lacks a status mark; "answered" is too strong for the conjecture of p. 97; one referee question unanswered; the program text missing), seventeen minor. Rework running (run 168) |
| 168 | A-11 | builder, third run | `2026-12-07-A-11-builder-3.md` | every defect corrected: the audit record copied from the notes with no count; the model's definitions quoted from the source; Lean tagged clause by clause; the question on the union of Pakusa, Schalthöfer, Selman stated as open; "bears on" for the conjecture of p. 97; a status on every sentence of the paragraph on significance; the program text as an appendix. About 10800 words. Second audit running (run 170) |
| 169 | L-08 | formalizer (docstrings) | `2026-12-07-L-08-formalizer-2.md` | docstrings, README and sheet corrected as the audit asked; clean build; the code of all seven files unchanged after stripping comments. Not audited again (comments only) |
| 170 | A-11 | auditor, second audit | `2026-12-07-A-11-auditor-2.md` | pass, three minor defects (P1 to P3) to fix before publication, then a diff read suffices: one sentence on the preprints not allowed by the audit of A-13; six time-bound phrases to be set to the state on the day of publication; one citation to the dissertation that the record has only for the 2023 paper. All earlier defects resolved; the appendix is a verbatim copy of the program text (232 of 232 lines) |
| 133 | A-11 | builder | `2026-12-07-A-11-builder-1.md` | derived: about 7800 words, twelve sections, a worked example at dimension 3; no mathematics changed; the gluing lemma written out in more detail than its source; four points listed for the referee, among them whether the theorem transfers to the form of the model used by Pago (not verified). Its audit waits for the referee audit A-12, so that both can be answered in one revision |
| 134 | L-07 | formalizer | `2026-12-07-L-07-formalizer-1.md` | all 50 statements of L-06 free of `sorryAx`; no reviewed statement changed; a new file proves that every automorphism of $Q_n$ is a translation composed with a coordinate permutation, and that every automorphism of the input is a flip composed with the lift of a cube automorphism, for dimension at least 3. Audit running (run 144) |
| 144 | L-07 | auditor (the build, third) | `2026-12-07-L-07-auditor-1.md` | pass, two minor wording defects: clean build; all 50 reviewed statements on the three standard axioms, replayed by the kernel checker; every reviewed declaration unchanged. Formal now: every automorphism of $Q_n$ is a translation composed with a coordinate permutation; for dimension at least 3 every bijection of the atoms preserving the set of gadget neighbourhoods is a flip composed with a lifted cube automorphism (false at dimension 2). Invariance of the whole table and of the output under every such automorphism follows by composing three library theorems; it is not yet one library statement. Not formal: the step from the graph with gadget vertices to that notion; the program in the model. L-08 running (run 151) |
| 151 | L-08 | formalizer | `2026-12-07-L-08-formalizer-1.md` | done, not yet reviewed or audited: the bare input graph defined as a graph on atoms and gadget vertices; a bridge by degrees (gadget vertices have degree $n$, atoms $2^{n-1}$); one theorem `inputGraph_aut_table_invariant`: for dimension at least 3 every automorphism of the bare graph maps the table to itself and fixes the top entry. Clean build; the three standard axioms. Statement review and build audit running (run 156) |
| 156 | L-08 | auditor (statement review and build) | `2026-12-07-L-08-auditor-1.md` | pass, one defect of reading and two minor: the Lean graph equals the reference generator and an own transcription of E1, vertex for vertex and edge for edge, for all 16 charges at dimension 2 and all 256 at dimension 3; the theorem pins the action on atoms to the automorphism; the table clause is substantive (a bijection that is not an automorphism fails it); the clause on the top entry is trivial and must not be presented as content. Clean build; 50 of 50 and 8 of 8 on the three standard axioms |
| 135 | T-08, T-06 | builder (wording corrections) | `2026-12-07-T-08-builder-2.md` | all listed defects corrected in T-08, T-02 and T-06; no proof step or statement changed; the note headers updated to the audits and the ruling (accepted by the chair) |
| 136 | S-02, S-01, S-05 | builder (wording corrections; text proposed for E5, E6) | `2026-12-07-S-02-scout-3.md` | every listed defect corrected; one proof step of S-05 spelled out as asked; the replacement text for E5 and E6 written. Check of the diff and of the proposed text running (run 137) |
| 137 | S-02, S-01, S-05 | auditor (the diff and the proposed text) | `2026-12-07-S-02-auditor-3.md` | pass: every defect corrected and nothing else changed; the rewritten step of S-05 is a valid proof; the auditor withdraws one of its own defects; one false sentence introduced by the corrections (F1, with a counterexample); the proposed text may be entered with rewordings R1 to R7. Final text running (run 139) |
| 139 | S-02 | builder (F1; R1 to R7) | `2026-12-07-S-02-scout-4.md` | the false sentence corrected; the final text written with the audit's rewordings. The chair entered it into `STATE.md` ("E5 and E6 as audited") |


The usage window ran out at about 18:45, at 31 runs started or resumed in it, below
the mark of 36 the chair had set from the earlier rate; the runs of this window were
heavier. Runs 141, 147, 151, 152, 154 and 155 were cut off and resumed from their saved
state at 22:41, after the reset at 22:40. The chair counts runs from there and holds at
about 25.

## Run log, block 4 (standard; 8 Dec, from 11:30; consolidation at the owner's word)

| Run | Issue | Role | Hand-in | Result |
| --- | --- | --- | --- | --- |
| 171 | A-11 | builder, fourth run (P1 to P3) | `2026-12-08-A-11-builder-4.md` | P1 to P3 applied; two phrases on A-09 also brought up to the record; no mathematical statement changed; Appendix A unchanged |
| 172 | A-11 | auditor, third (the diff) | `2026-12-08-A-11-auditor-3.md` | pass, three minor wording items (Q1 to Q3): nine hunks, all listed; every dated phrase true of the board on 8 Dec; the appendix still a verbatim copy; a check of the three strings by the chair suffices |
| 173 | A-11 | builder, fifth run (Q1 to Q3) | `2026-12-08-A-11-builder-4.md`, "Fifth run" | applied word for word, with the optional naming of the product lemma. The chair checked the three strings in the file |
| 174 | A-09 | builder (G1 to G3; status sync) | `2026-12-08-A-09-builder-4.md` | G1 to G3 applied; the sentence on what Lemma G* uses added, with (H1) and (H3) named (the builder's reading, not audited); the note's status lines set to the ruling of 7 Dec. Not audited (wording, as the third audit allows). No ruling on primality or on the factor statements of §2.1: they read "with a written proof" |
| 175 | Z-04; sources | scout | `2026-12-08-Z-04-scout-4.md` | the three wording fixes applied (one citation now Theorem 13 of Pago, CSL 2021, statement read); `sources/README.md` lists all 145 files of `sources/pdf/`. Seen, not changed: Z-04 l. 567 gives pp. 33:1 to 33:21, the held copy has 33:26; four byte-identical duplicate pairs; one 248-byte bot-check page under a Pakusa thesis name, which is not a source |

Not done, by the chair's choice: the two minor wording defects of the L-07 hand-in (R1,
R2) stay as recorded in `2026-12-07-L-07-auditor-1.md`; a hand-in is a record and is not
rewritten. The chair wrote `ops/LESSONS.md` for the next chair.

