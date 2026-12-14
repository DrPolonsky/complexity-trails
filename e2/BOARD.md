# Board

Chairs alone edit this file. One issue is one run. Split an issue that proves too
large; never delete one. Status: open, running, handed-in, audited-pass,
audited-fail, stuck, superseded.

Every hand-in goes to `ledger/` in the format of `ledger/README.md`.

This is the board of expedition 2. The text from "Teams:" to the end of 6.3 is
section 6 of `EXPEDITION-2.md`, copied at setup on 8 Dec 2026; the numbers 6.1 to
6.3 are those of the kit. The root `BOARD.md` is the board of expedition 1 and is
frozen.

Teams: **M** thresholds (trail C2). **K** composition and depth (statement half of
C1; the target). **R** reach and barriers (C2). **P** presentations (C6). **L** Lean.
**Z** scouting and the map. Team M comes first.

A **statement sheet** lists, for each definition and theorem that the issue names: its
number in the source, the statement in our notation with every parameter and with the
quantifiers in order, the version read, and the page. No proofs. One line on anything
the abstract says that the full text qualifies.

## Team M: thresholds

| ID | Issue | The hand-in must contain | Needs | Status |
| --- | --- | --- | --- | --- |
| M-01 | Scout. Read Allender, Koucký 2010 in full (journal) | Statement sheet: the self-reducibility property; the main theorem with size measure, depth blow-up, uniformity; the corollary for formula evaluation; what is said on natural proofs; versions compared | | audited-pass on the second audit (run 190): sourced, read in an author copy of the journal version; four earlier versions opened and compared; the published journal text and the conference version not opened (no open copy). Three minor defects open, listed in `2026-12-08-M-01-auditor-2.md` |
| M-02 | Scout. Read Chen, Tell 2019 in full | Statement sheet: both bootstrapping theorems with constants and functions; the bound of Impagliazzo, Paturi, Saks 1997 read in its source | | audited-pass on the second audit (run 188): sourced. Chen, Tell read in full in the report version, the conference version not opened (no open copy); Impagliazzo, Paturi, Saks in an author copy of the journal version. Two minor defects open, listed in `2026-12-08-M-02-auditor-2.md`. The scout's three doubts about the sources stay in the sheet, marked |
| M-03 | Scout. Read Lipton, Williams 2013 in full (journal) | Statement sheet: the self-reduction of circuit evaluation with size, depth and advice; the amplification theorem; where the depth stays nearly linear; versions compared | | audited-pass on the second audit (run 192): sourced (version read: the authors' copy of the journal version, full text); the publisher's journal text and the conference version not opened (no open copy); the scout's derivations are marked "derived". Three minor defects open, listed in `2026-12-08-M-03-auditor-2.md`. Chair's ruling on the version read: `2026-12-08-M-03-chair-1.md` |
| M-04 | Scout. Magnification sheet I: Oliveira, Santhanam 2018; Oliveira, Pich, Santhanam 2021 | One row per theorem: problem, model, basis, measure, threshold, conclusion, the best bound in that model as the paper reports it | | audited-pass on the third audit (run 212), after the chair's ruling `2026-12-08-M-04-chair-1.md`: sourced at the depth "sections" (every magnification theorem and its definitions read in the full text): Oliveira, Pich, Santhanam in the journal version; Oliveira, Santhanam in the report version and the accepted manuscript, the published conference text not opened (no open copy). One minor defect open, listed in `2026-12-08-M-04-auditor-3.md`. The scout's doubt about one shrinkage bound is marked in the rows that use it |
| M-05 | Scout. Magnification sheet II: McKay, Murray, Williams 2019; Chen, Jin, Williams 2019 and 2020 | As M-04 | | audited-pass on the second audit (run 231): sourced; Chen, Jin, Williams 2019 and 2020 at the depth "sections" in their published texts (open copies), McKay, Murray, Williams 2019 in the authors' copy, its published text not opened (no open copy). Five minor defects open, listed in `2026-12-09-M-05-auditor-2.md` |
| M-06 | Scout. Read Chen and others 2022 in full (journal) | Statement sheet: the definition of the locality barrier; which magnification theorems are shown local; which techniques are shown to localize; the stated exceptions | | audited-pass on the second audit (run 209): sourced from the journal version of record (an open copy in an institutional repository). Not read in full: Section 1, Section 2.5, the statements of Section 5, Appendix A and the references were read in the journal; the rest was compared with the manuscript by a letter comparison, and the audit found nothing there that the items of the issue lack. Nine minor defects open, listed in `2026-12-08-M-06-auditor-2.md` |
| M-07 | Scout, then builder. Is an amplification theorem with a superlinear size threshold in print for $\mathsf{NC}^1$ against $\mathsf{P}$? | The search record under at least five names; the nearest sources, with Murray, Williams 2017 and tree evaluation among them; then the theorem with its sheet, or a written reason why the self-reduction of circuit evaluation gives none (N16) | M-03 | audited-pass on the second audit (run 251): the answer is a theorem in print with its sheet, Allender, Koucký 2010, Theorem 4.5 (sourced, read in the published text); its hypothesis bounds size at logarithmic depth; the steps from the printed theorem to $\mathsf P\not\subseteq\mathsf{NC}^1$ are the scout's, derived, and the audit finds them correct. No builder run is needed. Three minor defects open, listed in `2026-12-09-M-07-auditor-2.md` |
| M-08 | Builder. Seeds S-D and S-pad (N15) | Proof or refutation with exact parameters; for S-D the source if it is in print | | builder's note `notes/m/M-08-constant-depth-and-padding.md` audited-pass on its first audit (run 260): no major defect, thirteen minor, listed in `2026-12-09-M-08-auditor-4.md`; every numbered statement read step by step and confirmed, the depth reduction and the padding lemma also by independent code. Statements derived, audited once; no ruling yet. The scout note `notes/m/M-08-prior-art.md`: audited-pass on its third audit (run 257) |
| M-09 | Scout. The amplification phenomenon for provability in Chen, Li, Oliveira 2024 | Exact statements: which bounds, which theories; the relation to the rows of the ledger | | open |
| M-10 | Builder. The threshold ledger | The table of 6.1; every cell with a source at full-text depth or a status | M-01 to M-08, K-02, K-03 | audited-pass on the second audit (run 282): `notes/m/M-10-threshold-ledger.md`, derived (each cell restates an audited sheet or a ruled note, with its status there), computed for the arithmetic of its one claim. Eight minor defects open, listed in `2026-12-13-M-10-auditor-2.md`. Column 11 waits for P-03 |

## Team K: composition and depth

| ID | Issue | The hand-in must contain | Needs | Status |
| --- | --- | --- | --- | --- |
| K-01 | Scout. Read Karchmer, Wigderson 1990 in full | Statement sheet: depth equals communication; the monotone version; the bound for connectivity | | open |
| K-02 | Scout. Read Karchmer, Raz, Wigderson 1995 in full (journal) | Statement sheet: the conjecture in the authors' form; the theorem that it implies the separation, with parameters and the function used; the universal relation; versions compared | | audited-pass on the third audit (run 194), after the chair's ruling `2026-12-08-K-02-chair-1.md`: sourced, read in full in an author copy of the journal version; the printed journal text and the conference version not opened (no open copy). The sentence of p. 7 on "the examples in the previous section" has two readings; the sheet records both and chooses neither |
| K-03 | Scout. The composition table | One row per proved composition theorem: outer, inner, notion of composition, bound, source at full-text depth. The sources of N6, and those marked "to locate" in trail C1 | | done: split into K-03a (audited-pass, run 208) and K-03b (audited-pass, run 236), both under "Follow-up issues" |
| K-04 | Builder. Seed S-K (N7) in full | Definitions; the proposition with every parameter; the proof; the threshold $\omega(\log m)$ and what $C\log m$ gives; the comparison with K-02; the novelty protocol | K-02 | **proved**, by the chair's ruling `2026-12-09-K-04-chair-2.md`: the numbered statements of `notes/k/K-04-composition-form.md` listed there, on a first audit (run 213), two diff reads (runs 223, 232) and a blind referee (run 227). Lemma 1U and the membership in logspace-uniform $\mathsf{NC}^2$ stay derived, sketch. Three minor defects open, listed in `2026-12-09-K-04-auditor-7.md`. The scout note `notes/k/K-04-prior-art.md`: audited-pass on its third audit (run 220) |
| K-05 | Builder. Seeds S-K' and N9 | The oracle-gate formulation with its cost conventions; its equivalence with S-K; a lemma saying what the cubic bound charges for; what is proved for two random levels | K-03, K-04, M-06 | **proved**, by the chair's ruling `2026-12-09-K-05-chair-2.md`: the numbered statements of `notes/k/K-05-oracle-gates-and-the-atom.md` listed there, on a second audit (run 250) and a blind referee (run 255). The depth form of the cubic bound stays derived, on a marked reading of one printed bound; the lemma on adversary bounds stays derived. Thirteen minor defects open, listed in the two hand-ins |
| K-06 | Builder. The note for gate E2-1: "Bridge needed for $\mathsf{NC}^1$ against $\mathsf{P}$" | As 6.2 | K-04, K-05, M-10 | stuck (three fails: runs 298, 308, 320). Chair's rulings `2026-12-13-K-06-chair-1.md` and `2026-12-14-K-06-chair-2.md`. By ruling 2 one last builder run, limited to the one major and four minor defects of `2026-12-14-K-06-auditor-3.md`, with the sentence that failed three times replaced by the file's own sentences; then a diff read by the same auditor. Ruling 2 says how the issue ends |
| K-07 | Scout. Tree evaluation | Cook and others 2012; Cook, Mertz 2024; one exposition; Williams 2025. The conjectured bound that failed; the restricted models where it holds; the cost per level; what is known or conjectured for the formula depth of tree evaluation; whether the method has any analogue for depth |  | open; moved up by `WP-K1-ADD2.md` (13 Dec): it runs before K-29 |
| K-08 | Computation. Small cases of composition | A scout run first for published tables. Exact $D$ and $L$ of $f\diamond g$ for small $f,g$ up to symmetry, as far as exact methods reach; say where they stop. The tables of $D(f\diamond g)-D(f)-D(g)$ and of $L(f\diamond g)/(L(f)L(g))$. Script and log in `checks/` | | open |
| K-09 | Scout. The monotone world | Karchmer, Wigderson 1990; Raz, McKenzie 1999. Where each proof uses monotonicity. One page | K-01 | open |

## Team R: reach and barriers

| ID | Issue | The hand-in must contain | Needs | Status |
| --- | --- | --- | --- | --- |
| R-01 | Builder. The reach table | One row per proved lemma: counting; simulation and hierarchy; gate elimination; Nechiporuk; Khrapchenko; shrinkage; Karchmer-Wigderson; Valiant's depth reduction; Hopcroft, Paul, Valiant; Impagliazzo, Paturi, Saks; the switching lemma. Columns: code class; the cost where it stops; the wall: locality with $\beta$ and cost convention, naturalness with the pseudo-random functions, relativization with the oracle; a proof or a source per cell. Start from root `notes/z/Z-06-unrestricted-bridges.md` | M-06, R-02 | split by the chair's ruling `2026-12-13-R-01-chair-3.md`, after four fails (runs 263, 289, 301, 310): the record (the conventions, the table of cells, the four lemmas) is R-01a, under "Follow-up issues"; the reading columns (Sections 3 and 4: the wall that stops each row, the entries on X2) go to R-04 as a draft, not audited. Rulings 1 and 2: `2026-12-13-R-01-chair-1.md`, `2026-12-13-R-01-chair-2.md` |
| R-02 | Scout. Natural proofs for formulas | Razborov, Rudich in full; the assumptions that give pseudo-random functions in $\mathsf{NC}^1$ and $\mathsf{TC}^0$, with sources; which formula bounds the literature calls natural | | audited-pass on the fourth audit (run 261), after the chair's rulings `2026-12-09-R-02-chair-1.md` and `-chair-2.md`: sourced for every statement the sheet records, with the version read (Razborov, Rudich in full in an author copy of the journal text); its items 6 and 7 are a search record, open at the end: three audits each found a source the sheet lacked, and a source found later goes into a follow-up issue. Three minor defects open, listed in `2026-12-09-R-02-auditor-4.md` |
| R-03 | Scout. Impagliazzo, Kabanets, Kolokolova 2009 in full, and the draft of Arora, Impagliazzo, Vazirani | Statement sheet: local checkability; what is shown independent of which axioms; versions | | open |
| R-04 | Builder. Hypotheses X1 and X2 against the ledger and the reach table | A verdict per row; the refuters that were looked for | M-10, R-01 | open; by the chair's ruling `2026-12-13-R-01-chair-3.md` it takes the reading columns of R-01 as a draft: `notes/r/R-04-reading-columns-draft.md` (made by run 313; not audited; it failed four audits as part of R-01), with the open defects named in its head and three questions for the owner: the two readings of 'circuits' in X2, the function of each oracle gate under test 5, and survival with a loss. Needs R-01a in place of R-01 |
| R-05 | Builder. The first-principles memo | As 6.3. After gate E2-1 | gate E2-1 | open |

## Team P: presentations

| ID | Issue | The hand-in must contain | Needs | Status |
| --- | --- | --- | --- | --- |
| P-01 | Scout. Royer 1997, journal version, held in `sources/pdf/` | Statement sheet: Definitions 10, 11, 15, 16; Propositions 9, 12, 13, 17; Remarks 14, 20, 22; the conference version compared | | open |
| P-02 | Scout. Chapman, Williams 2021 in full | Identifier resolved first. Statement sheet: the hypotheses and Theorems 2 to 11 | | open |
| P-03 | Builder. The analysis column of the ledger | Per model and size: the best results on satisfiability, counting, learning and derandomization that read the code; whether each comes from the lower-bound proof; a verdict on X4 | M-10, P-02 | open |
| P-04 | Builder. Propositions B1 and D1 (N23) | Proof or refutation; the exact access models | | open |
| P-05 | Scout. Watch | Ilango's follow-up to ePrint 2025/1296; new versions of the September 2026 preprints and of the Zenodo deposit named in Checkpoint 6 | | open |

## Team L: Lean

| ID | Issue | The hand-in must contain | Needs | Status |
| --- | --- | --- | --- | --- |
| L-20 | Scout. Prior formalizations | Communication complexity, formulas, depth, the Karchmer-Wigderson theorem: in mathlib and elsewhere; what `lean/ComplexityTrails` already offers | | open |
| L-21 | Formalizer. Statements: formula, depth, the relation $KW_f$, protocol, $D(f)=\mathrm{CC}(KW_f)$ | Statements that build with proofs open; a statement review against K-01 | K-01, L-20 | open |
| L-22 | Formalizer. Proof of L-21 | Build log; axiom audit | L-21 | open |
| L-23 | Formalizer. Composition | $f\diamond g$; $D(f\diamond g)\le D(f)+D(g)$; the parameter lemma of K-04 after its audit | K-04, L-21 | open |

## Team Z: scouting and the map

| ID | Issue | The hand-in must contain | Needs | Status |
| --- | --- | --- | --- | --- |
| Z-20 | Scout. Themes memo of expedition 1 | For T1 to T8: what the root charter, `notes/z/` and the checkpoints support: confirmed, refuted, narrowed, no verdict. One page. No fresh reading of papers | | open |
| Z-21 | Scout. Catalogue entries, one per run, with the three added fields | Karchmer-Wigderson; shrinkage and Andreev's function; Nechiporuk; Allender-Koucký; Lipton-Williams; Raz-McKenzie; tree evaluation as a bridge that fails for unrestricted code | the matching sheets | open |
| Z-22 | Scout. Trail sheet C3 | Two pages: the question; five anchors with resolved identifiers, read at least to the abstract; three first issues; a kill criterion | | open; not before gate E2-1 |
| Z-23 | Scout. Trail sheet C4 | As Z-22 | | open; not before gate E2-1 |
| Z-24 | Scout. Trail sheet C5 | As Z-22, with the open issues of the root board listed | | open; not before gate E2-1 |
| Z-25 | Scout. Trail sheet C7 | As Z-22 | M-09 | open; not before gate E2-1 |
| Z-26 | Formalizer. Trail C5: build the Lean files that the September 2026 preprint claims | Build log; which statements build; axiom audit | the owner's word | open; not scheduled |

## 6.1 The threshold ledger (issue M-10)

One row per separation and model. Columns:

1. Separation.
2. Problem.
3. Model, basis, size measure, depth, uniformity.
4. The threshold that would separate, with source and theorem number.
5. The best proved bound in the same model and measure, with source.
6. The gap, in one phrase.
7. The self-reduction or compression that sets the threshold.
8. Local witness: fan-in, size, cost convention; or "none found".
9. Natural-proofs status.
10. Relativization status.
11. Analysis counterpart (issue P-03).

Seed rows. All cells are seeds from section 5.

| Separation | Problem | Model and measure | Threshold | Best proved | Gap |
| --- | --- | --- | --- | --- | --- |
| $\mathsf{TC}^0$ against $\mathsf{NC}^1$ | formula evaluation | threshold circuits of depth $d$, wires | $n^{1+c^{-d}}$ for a small fixed $c>1$ (N11); $n^{1+\varepsilon}$ for all $d$ (N10) | $n^{1+c^{-d}}$ with $c\approx2.41$ | the constant $c$ |
| $\mathsf{NC}^1$ against $\mathsf{P}$ | iterated composition $T_{m,k}$ | De Morgan formulas, depth | gain $\omega(\log m)$ per level (N7) | $(3-o(1))\log n$ in total; one random level charged (N9) | from $O(\log m)$ to $\omega(\log m)$ per level |
| $\mathsf{NC}^1$ against $\mathsf{P}$ | any function in $\mathsf{P}$ | unbounded fan-in, depth $d$, size | $\exp(n^{\varepsilon_d})$ with $d\varepsilon_d\to\infty$ (N15) | $\varepsilon_d=1/(d-1)$ | the decay of the exponent |
| $\mathsf{NC}$ against $\mathsf{P}$ | circuit evaluation | fan-in 2, size and depth | size $n^{1+\varepsilon}$ at depth $n^{1-o(1)}$ (N12) | $3.1n-o(n)$ at any depth (N20) | from linear to $n^{1+\varepsilon}$ |
| $\mathsf{NC}^1$ against $\mathsf{EXP}$ | Gap-MKtP | formulas, leaves | $N^{2+\varepsilon}$ full basis; $N^{3+\varepsilon}$ De Morgan (N13) | as the paper reports | $\varepsilon$ |
| $\mathsf{P}/\mathrm{poly}$ against $\mathsf{NP}$ | Gap-MCSP | circuits, gates | $N^{1+\varepsilon}$ (N13) | linear | $\varepsilon$ |
| $\mathsf{L}$ against $\mathsf{P}$ | tree evaluation | space | not an amplification: the conjectured bound $\Omega(\log^2 n)$ failed (N17) | upper bound $O(\log n\log\log n)$ | recorded as a failed route |

## 6.2 The note "Bridge needed for $\mathsf{NC}^1$ against $\mathsf{P}$" (issue K-06)

At most four pages, for a reader outside.

1. The target and its exact reformulations (N2).
2. The step from code to extension, which is exact (N3).
3. The forms of the missing lemma, each with its status after audit: composition
   (N7, N8), circuit evaluation (N12), constant depth (N15).
4. The atom: the weakest unproved case (N9).
5. What is in print, with read depths; what is ours, with the novelty protocol.
6. A recommendation for the working target, with the reasons against it.

## 6.3 The first-principles memo (issue R-05, after gate E2-1)

Seven questions. Each answer is a statement with a proof, a source, or the status
"open".

1. **The atom.** In the sharpest form, what is the weakest unproved statement?
2. **What any proof must do.** For each wall (locality, naturalness, relativization,
   monotonicity): "a proof of the atom cannot be of kind X", with proof or source.
3. **Coordination as a lower-bound resource.** List every proved case where structure
   across levels is forced: direct sums and products in communication, lifting, the
   universal relation. For each, which hypothesis fails for functions.
4. **The shape of a counterexample.** A formula family for iterated composition with
   depth $O(\log m)$ per level. Which savings are known: is there any $f,g$ with
   $D(f\diamond g)<D(f)+D(g)-O(1)$? Why the method of Cook and Mertz needs memory that
   is reused, and whether depth has an analogue.
5. **The lens.** The relation $KW_f$ is defined from the extension. Composition gives
   a family of relations tied by restriction. State the naturality that the conjecture
   asserts: that an optimal protocol for $KW_{f\diamond g}$ may be taken to factor
   through the product structure. Is that statement equivalent to the conjecture, or
   stronger?
6. **The analysis counterpart.** Satisfiability and learning for formulas of
   iterated-composition shape.
7. **Unprovability.** What the results of N22 say about proving the atom in weak
   theories. Record only.

## Follow-up issues

Proposed by hand-ins, or split off by the chair, and added by the chair.

| ID | Issue | The hand-in must contain | Needs | Status |
| --- | --- | --- | --- | --- |
| K-03a | Scout. The composition table, part 1. Split off K-03 by the chair on 8 Dec: K-03 names eleven sources, too many for one run | Rows as in K-03 for: Håstad 1998 with Tal 2014; Edmonds and others 2001; Gavinsky and others 2017; Dinur, Meir 2018; Koroth, Meir (to locate) | | audited-pass on the second audit (run 208): sourced, each theorem read in the full text of the version named in the sheet (author copies, report versions, one publisher copy); printed journal and conference texts not opened; two rows of Koroth, Meir rest on lemmas whose proofs the version read defers. Seven minor defects open, listed in `2026-12-08-K-03a-auditor-2.md` |
| K-03b | Scout. The composition table, part 2. Split off K-03 by the chair on 8 Dec | Rows as in K-03 for: de Rezende and others 2024; Meir 2025; Mihajlin, Smal (to locate); Filmus, Meir, Tal (to locate); Wu (to locate) | | audited-pass on the third audit (run 236), after the chair's ruling `2026-12-09-K-03b-chair-1.md`: sourced at the depth "sections", each row read in the version that the sheet names (the latest with an open copy; the journal text of Meir 2025 not opened). No defect open. The scout's doubts about two printed derivations of Mihajlin, Smal are marked in the rows that use them |
| M-11 | Scout. Compare the audited sheet of M-02 with the STOC 2019 text of Chen, Tell (the owner's copy in `sources/pdf/`). Owed by the ruling `2026-12-08-M-03-chair-1.md`, items 4 and 5; this comparison comes first | For each statement of the sheet that comes from Chen, Tell: the same in the proceedings text, or the difference, with the page there; items of the proceedings text that the report lacks, and the reverse; a verdict on whether the words "version read" can be dropped | M-02 | handed-in (run 264); not audited |
| M-12 | Scout. Compare the audited sheet of M-01 with the published J. ACM text of Allender, Koucký (the owner's copy) | As M-11, for every statement of the sheet | M-01 | handed-in (run 265); not audited |
| M-13 | Scout. Compare the audited sheet of M-03 with the published journal text of Lipton, Williams (the owner's copy) | As M-11, for every statement of the sheet | M-03 | handed-in (run 266); not audited |
| M-14 | Scout, then builder (small). Does the item of the abstracts of 2018 and 2019, "Gap-MKtP $\notin\mathsf{TC}^0[N^{1+\varepsilon}]$ gives $\mathsf{EXP}\not\subseteq\mathsf{TC}^0[\mathrm{poly}]$", follow from item 4 of Theorem 1.1 of Oliveira, Pich, Santhanam 2021? By the ruling `2026-12-08-M-04-chair-1.md` | The derivation of `2026-12-08-M-04-auditor-1.md` checked step by step, with the definitions of the classes as the paper gives them; or the step that fails | M-04 | open |
| K-10 | Scout. Compare the audited sheet of K-02 with the printed journal text of Karchmer, Raz, Wigderson (the owner's copy, a scan) | As M-11, for every statement of the sheet; the sentence of p. 7 with its two readings, as printed | K-02 | handed-in (run 267); not audited |
| K-11 | Scout. Prior art for kernel K1 | A sheet with one row per claim of N24 to N30: found in print (source, place, exact statement, model: monotone or with negations), or "no source found after a search under: ...". At least: Krichevskii 1964 and Hansel 1964 (the bound $n\log n$: for which formulas; the exact value for $n$ not a power of two); Khrapchenko 1971 in the degree form; the place and wording of Pudlák's example in Karchmer, Raz, Wigderson 1995; Laplante, Lee, Szegedy 2006 and Ueno 2012 on the recursive majority of three; Feder and others 1995, Karchmer, Kushilevitz, Nisan 1995 and Newman 1991 (is N29 there, or the saving of N27 for direct sums); Newman, Ragde, Wigderson 1990; Chukhin and others 2026 in full, with a row for the composition table. Read depth for each |  | audited-pass on the third audit (run 288), after the chair's ruling `2026-12-13-K-11-chair-1.md`: sourced for every statement the sheet records, with the version and copy read; its rows "no source found" are a search record, open at the end; printed passages are listed beside the seeds without ranking, and whether one is the same device as N29 is left to K-14. Six minor defects open, listed in `2026-12-13-K-11-auditor-3.md` |
| K-12 | Builder. Seeds N26 and N27 in full: the $k$-level protocol | Definitions; Lemmas 26.1 and 26.2 and Theorem 27 with every constant; $n$ not a power of two; the monotone and the general statement; the size corollary; the points 1 to 3 and 8 of section 4 of `WP-K1.md` answered one by one; a verdict table | K-11 | **proved** for the numbered statements listed in the chair's ruling `2026-12-13-K-12-chair-1.md` (Theorem 27: $D_m(T^{\diamond k})\le kb+6k+\lceil\log b\rceil+1$; Theorem 6.1 for general $n$; Corollary 8.1 on size; the lemmas), after an audit (run 279) and a blind referee (run 286); three groups keep a weaker status, named there. Nothing is ruled on what is in print. Five minor defects open, listed in `2026-12-13-K-12-referee-1.md` |
| K-13 | Builder. Kernel K1: lower bounds and the constant per level | N25 (a) and (b) with proofs; whether both hold together; a per-level constant above 1, or the obstacle (to try: Krichevskii's argument for iterates; graph entropy; the linear-programming bound); a scheme below 6 per level (blocks of $s$ levels with one announcement each; other shapes), or the reason why not; item 6 of N28 checked; N39, claims 1 to 3 (added by `WP-K1-ADD1.md`, 13 Dec) | K-11, K-12 | open |
| K-14 | Builder. One-sided coins: N29 and N30 | The definition; Lemma 29.1 and Corollary 29.2 with proofs; N30 as a theorem with constants, or the step that fails; the kernel that is not monotone; threshold $t$ by perfect hashing; the existential kernels of N34, claims 2 to 5; the novelty protocol | K-11 | audited-pass on its fourth audit (run 316), after the chair's rulings `2026-12-13-K-14-chair-1.md` and `2026-12-13-K-14-chair-2.md`: `notes/k/K-14-one-sided-coins.md`, status derived. The blind referee (run 315): minor revision: every numbered statement of sections 1 to 4 and 6 to 9 and Proposition 5.2 true and proved; one unnumbered sentence false, six slips. The repair run is handed in (run 319) and merged; the referee's second reading is running (run 321); then the chair's ruling. Nothing is ruled proved yet. One gap is kept and marked (claim 4 of N34 with the cost of the general game, and for kernels that are not monotone) |
| K-15 | Computation. Kernel K1 | (i) `checks/K-15_k1_protocol_check.py` re-run, log filed, and its exhaustive part extended as far as it goes. (ii) Exact $D$ and $L$ of $T_2^n$ for $n\le8$ as far as exact methods reach, against the value from memory $n\lfloor\log n\rfloor+2(n-2^{\lfloor\log n\rfloor})$. (iii) For $T_2^3\diamond T_2^3$ and $T_2^4\diamond T_2^4$: a scout run first for published values; the best formulas found; the bounds $4^2$ and $6^2$ of N25 (b); the check that $D(T_2^4\diamond T_2^4)=6$. (iv) The distribution of the largest path cost of a random system for $k\le16$, against $c^*=4.4035$. (v) The table of item 4 of N28; N39, claim 4 (added by `WP-K1-ADD1.md`, 13 Dec) | K-08 may absorb (ii) and (iii) | first run audited-pass (run 281). Second run, for claim 4 of N39: handed in (run 295, continuing run 292, which the crash of the machine cut) and merged into `team/k`: `notes/k/K-15b-tiny-bases.md`, status computed, with derived parts; two cells not settled; not audited; its audit is owed |
| K-16 | Builder. One page for the owner: what kernel K1 says about the bridge | N28 and N31 after the audits, in the terms of the note K-06: what is charged once; what per level; the ceiling; what replaces K1 as the small case; one paragraph for the catalogue on a test "is the excess of union-bound type" | K-12, K-14 | open |
| K-17 | Scout, then builder. Second wave, on the owner's word. Threshold $t$ under iteration | The one-level bounds in print for $T_t^n$, with models (Friedman 1986; Boppana 1985; Radhakrishnan 1997; Newman, Ragde, Wigderson 1990); the iterated bound of N30 with splitters (Naor, Schulman, Srinivasan 1995); the gap between $O(t)$ and $\log t$ per level | K-14 | open |
| K-18 | Scout. Kernels under self-composition: the table of N33 | Each row checked against the audited sheets (K-02, K-03a, K-03b) or against the source at full-text depth; the doubling factors of N32 for each row; a row added for every kernel with a proved bound on $h\diamond h$ or on $h^{\diamond k}$; composition and direct sum kept apart; a row for Chukhin and others 2026 once K-11 has read it; claim 6 of N34 against the sheets | K-11 | audited-pass on the second audit (run 280): sourced for the verdicts read in a sheet or a source, with the depth each row states; derived for the scout's doubling factors and its one induction. Three minor defects open, listed in `2026-12-13-K-18-auditor-2.md`. Owed: the row for Chukhin and others 2026, once K-11 is audited; row 5, once K-12 and K-13 are ruled |
| K-19 | Builder. Seeds N35 to N37: the budget of free doublings, self-similar families, the small table | The claims with proofs; in N37 the parameters and the depth of the selector; a light novelty protocol for claim 2 of N36 | | open |
| K-20 | Builder. Mute rows: N38 | Claim 1 with its proof and the two cases written out; claims 2 and 3; the reduction of claim 4 on the page of the paper, and the place where it fails without monotonicity; claim 5 against the sheets; the novelty protocol (first places: Karchmer, Raz, Wigderson 1995, Section 5; the introductions of Gavinsky and others 2017 and of Meir 2025) | K-18 | open |
| K-21 | Scout, then builder. The square of a random kernel: N40 | Scout: claim 5 row by row from the sheets and from Chukhin and others 2026; whether any bound on $F\diamond F$ for a random $F$ beyond claim 2 is in print. Builder: claims 2, 3, 4 with proofs; the constants of claim 1 from a source | K-11, K-18 | open |
| K-22 | Scout. Statement sheet for the state-sum separations | N41 at full depth from `paper.pdf` and the TeX, one row per numbered statement with its place; the exact hypotheses of the price theorem from the companion paper, with the place; the definitions of the four classes in `lean/ComparatorChallenges/ArithmeticHierarchy.lean` set beside the standard ones, term by term; for each row of N41 whether a Lean counterpart exists; any public review of the two papers since 24 Nov 2026; a registry search for identifiers |  | audited-fail on its first audit (run 304): one major defect and sixteen minor, listed in `2026-12-13-K-22-auditor-1.md`. The second scout run is running (run 317), with the `github` tag of rule 5; then a diff read by the auditor of run 304. The draft of the analysis session (`notes/k/K-22-DRAFT-state-sums-and-idempotence.md`) stays a seed |
| K-23 | Scout. Prior art for N43 to N45 | Functional lower bounds (Grigoriev, Razborov 1998; Forbes, Kumar, Saptharishi 2016): the models and the statements; set-multilinearisation at low degree (Raz 2013): the statement and its range; set-multilinear and multilinear bounds for iterated matrix multiplication (Tavenas, Limaye, Srinivasan 2022; Raz 2009); multilinear and read-$k$ Boolean circuits (Jukna 2025; Ponnuswami, Venkateswaran 2004; Sengupta, Venkateswaran); the monotone results named in N41, item 15. The novelty protocol for N44, claims 1, 2 and 9, and for N45, claims 2 to 4 | K-22 | open |
| K-24 | Builder. N43 to N45 with proofs | N43, claims 2 to 6; N44, claims 1 to 4 and 9, with the gate counts; N45, claims 1 to 5; for N45, claim 3, the number of summands that the proof of the cut lemma allows, on the page; a verdict table | K-23 | open |
| K-25 | Computation. Idempotence checks | `checks/K-25_idempotence_check.py` re-run, log filed; extended to the $3\times3$ grid on $W$ and to $q=3$ on the cycle; the formal part by a second method | | open; the given script ran clean once for the chair at intake, log filed; that is not a builder run and is not audited |
| K-26 | Computation, on the owner's word only (cost unknown, likely large). Reproduce the Lean check of `strict_inclusions` | The steps of `lean/ComparatorChallenges/README.md` for `ArithmeticHierarchy.json` at the commit of section 0; the toolchain; time and memory used; the verdict of the comparator and the axioms it reports. Before any build: an estimate of the cost from the size of the import closure of `OAI.Hierarchy.Strict` | K-22 | open; not scheduled: only on the owner's word |
| Z-27 | Scout. Duality for preorders that charge local maps | What is in print on spectral theorems for preordered semirings beyond restriction of tensors; whether any covers Boolean functions under $\diamond$ with projections as the preorder; the hypotheses that fail if none does | | open |
| K-27 | Builder. The anatomy of a refuter: N47 to N49 | N47, claims 1 to 3, with proofs; N48, claims 1, 2 and 4, with proofs and the exact constants; N49, claims 1 and 2, with the count of kernels and of formulas written out | K-18 | open; the short scout run before the builder run is handed in (run 307), on `team/k`: `notes/k/K-27-prior-art.md`, status claimed sourced at the depth 'sections', with search records; not audited. Owed: its audit, and the builder run with that note in its brief |
| K-28 | Builder. The one-bit obstruction: N51 to N55 | N51, claims 1 to 4; N52, claim 1 as a lemma, and claim 4 checked against the lemma on one-sided coins of the package; N53, claims 1 to 3 with the constants; N54, claims 1 to 3; N55, claims 1 to 3 with the rank argument written out, and claim 5 either written out or marked as not obtained | K-27 | open |
| K-29 | Scout. What is in print for N50, N53 and N56 | The multiplexer relation in Meir 2020 and in Edmonds and others 2001: the definition (are the two functions promised equal), the completeness statement, what is proved; the ceilings of N56, claim 6 (ii), each from its source with the exact statement; the three known cases of N56, claim 5, each with the hypothesis on the inner part; whether the remark of N53, claim 5, on the choice among live rows is in print | K-07, K-21 | open |
| K-30 | Computation. Tiny squares | (i) The two programs for N57 re-run, logs filed. (ii) The depth of $\mathrm{MAJ}_3\diamond\mathrm{MAJ}_3$ over the basis with negations: depth 5 decided, by the SAT program with longer limits or by records on all 512 inputs with refinement. (iii) The exact number of leaves of the same function. (iv) The same two numbers for every kernel on 3 bits, up to symmetry | K-15 | open |
| R-06 | Scout. The method of the two unrefereed preprints of row 11 of the reach table. Added by the chair's ruling `2026-12-13-R-01-chair-2.md`, on a proposal of the audit of run 301 | For the two preprints that `notes/m/M-08-prior-art.md`, section 4.1, records for constant depth: whether the bounds are proved by a switching lemma or by another method; any statement in print on the naturalness, the locality or the relativization of that method; versions; read depth | R-01 | open |
| R-07 | Scout, then builder. The counting bound for formulas with oracle gates. Added by the same ruling | Lemma F of `notes/k/K-05-oracle-gates-and-the-atom.md` (the counting bound in leaves) when gates of fan-in $n^{\beta}$ that compute arbitrary functions are allowed, in the sense of Section 0.1 of the reach table: a statement with its proof under each cost convention, or the step that fails; what is in print (first place: the proof of Theorem 48 (2) of Chen and others 2022, sheet M-06) | R-01 | open |
| K-31 | Scout. The hash family behind Lemma 1 of Feder, Kushilevitz, Naor, Nisan 1995. Added by the chair's ruling `2026-12-13-K-14-chair-1.md`, on a finding of the audit of run 305 that is held in the repository | The statement and its proof as printed, in every version with an open copy; the sources it cites for the family; whether the counterexample of `ledger/2026-12-13-K-14-auditor-2.md` (defect N2) applies to the statement as printed; any correction in print; read depth | K-14 | open |
| R-01a | Builder. The reach table as a record. Split off R-01 by the chair's ruling `2026-12-13-R-01-chair-3.md` | `notes/r/R-01-reach-table.md` without its Sections 3 and 4: one row per proved lemma of R-01, with the code class, the bounds as recorded and, for locality, naturalness and relativization, what the audited files record, a proof or a source per cell; the four lemmas of the note; no wall named as the stop of a row and no verdict on X2 | M-06, R-02 | audited-fail on its first audit (run 318): two major defects (two cells that class) and eight minor, listed in `2026-12-14-R-01a-auditor-1.md`; the move of the reading columns word for word and the lemmas unchanged, by the auditor. Reopened: the second builder run is running (run 322); then a diff read by the same auditor. This is the reach table of gate E2-1 |

## Chair's notes

- **Numbering (kit, S6).** Issues of Teams M, K, R and P start at 01. Team L continues
  at L-20 and Team Z at Z-20. Catalogue entries continue at B-040; B-038 and B-039
  stay unused. Hand-ins keep the name format of `ledger/README.md`. Runs and blocks
  are counted on from expedition 1: the first run of expedition 2 is run 176, in
  block 5.
- **Expedition 1 (kit, S7).** Its open issues stay open on the root `BOARD.md`, which
  is frozen. They belong to trail C5. None is scheduled. Checkpoint 6 lists them.
- **Layout.** Each team works in a git worktree `.wt/<team>` on branch `team/<team>`:
  m, k, r, p, l, z. The folder `.wt/` is excluded locally and is not in the
  repository. Agents do not run git. The chair commits each hand-in to the team
  branch, merges to `main` with `--no-ff` and pushes. Between merges a worktree's copy
  of this file goes stale: agents read this file at the repository root.
- **Run branches for builders (the chair's call of 8 Dec, on the owner's suggestion).**
  From run 202 on, a builder works in a worktree of its own, `.wt/run-<N>`, on a branch
  `run/<N>-<issue>` that the chair cuts from the team branch. The builder commits its
  own files there as it goes, at least after each section, and never pushes, merges,
  or touches another branch or worktree. At hand-in the chair merges the run branch
  into the team branch with `--no-ff` and removes the worktree. A formalizer commits
  on `team/l` in `.wt/l`, because the build cache lives there. Scouts and auditors
  still write in the team worktree and do not run git: their runs are short, and they
  save their one file early and after each section. The chair extends run branches to
  scouts if the first builder runs go well.
- **Slides and talks (the chair, 9 Dec, asked by the audit of run 244).** Slides or a
  recorded talk that an author has posted are recorded as a source of the kind
  "slides", with their address and date. They are not a paper: a statement read only
  there is not "sourced" as a theorem. But a row of a search note may not say "no
  source found" while such slides state the thing; the row names the slides, marked as
  slides, and beside them the nearest paper.
- **Order (chair opening, step 3; rule 2 of "Rules added for expedition 2").** Wave 1
  is scouts only: M-01 to M-06, K-01, K-02, R-02, P-01, P-02, Z-20. M-01, M-02, M-03
  and K-02 go first. Every issue that asks for a proof, a construction or a statement
  of our own gets a scout run before its first builder run.
- **Sources.** Identifiers and read depths at kickoff are in Appendix D of
  `EXPEDITION-2.md`. The glossary is its Appendix C.
- **Work package K1 (the owner's word of 13 Dec, 14:35 EST).** The owner put
  `WP-K1.md` in the root and said: act as its section 0 says. Done by the chair on
  13 Dec: the script is `checks/K-15_k1_protocol_check.py`, run once, all assertions
  passed, log beside it; its log differs from the analysis session's log
  (`checks/K-15_k1_protocol_check.analysis-session.log`) in the seconds only. Seeds
  N24 to N34 are appended to `e2/STATE.md` word for word. Issues K-11 to K-18 are in
  "Follow-up issues". Gate E2-K1 is in `ops/PROTOCOL.md`. No number was taken; nothing
  is renumbered. The seeds are claims of the analysis session, like N1 to N23: a
  hand-in proves, corrects or refutes them and does not use them. No hand-in cites
  `WP-K1.md` as a source for a statement in print.
- **Order with the package (the chair, 13 Dec; the owner's word decides).** Wave A:
  K-11, K-15, K-18 at once, K-12 after K-11 (a scout before a builder). Wave B: K-14,
  K-13. Wave C: K-16; K-17 only on the owner's word. The work owed before the package
  is not displaced: M-10, the second run of R-01, the audits of M-11, M-12, M-13 and
  K-10, and K-06 run beside it, one or two at a time, until the owner says otherwise.
  K-13 and K-17 wait for gate E2-K1.
- **Addendum 1 to package K1 (the owner's word of 13 Dec, 15:30 EST).** The owner
  put `WP-K1-ADD1.md` in the root and said: act as its section 0 says. Done by the
  chair: seeds N35 to N40 are appended to `e2/STATE.md` word for word; issues K-19 to
  K-21 are in "Follow-up issues"; the hand-ins of K-13 and K-15 are extended as the
  file says. No number was taken. Section 1 of the file rules on nothing; the chair
  names it in the dispatches of K-11, K-12 and K-14. The first run of K-15 was handed
  in before the addendum: claim 4 of N39 is a second run of K-15, after its audit.
  By rule 2 of "Rules added for expedition 2", K-19 and K-20 each get a short scout
  run before the builder run, since both ask for statements of our own with a novelty
  protocol; K-21 starts with its scout run as the file says. Order: after wave A,
  side by side with the rest, as the owner's word of 13 Dec, 14:43, has it.
- **The crash of 13 Dec (the chair, 13 Dec, 20:18 EST).** The owner's machine went
  down at about 19:58 EST and was up again at about 20:00. The chair's session and its
  agents were lost with it. A new chair session took over at 20:10 on the owner's word
  ("survey the damage and pick up the pieces carefully"). Found: the repository intact
  (`git fsck` clean, no lock, no merge in progress); three commits of `main` and the
  branches `team/k`, `team/m`, `team/r` not yet pushed. Run 290 (K-14) had handed in
  on its run branch at 19:58 and is merged. Runs 292, 293 and 294 were cut; what each
  left on disk is committed as it stood and marked as not handed in (run log). Agents
  of the lost session cannot be resumed by their IDs. So each cut run is continued or
  made anew by a fresh agent with a full brief: runs 295, 296 and 298. The scratch
  folder of the lost session was cleared at the restart; nothing of record was kept
  there. The ruling on R-01 names "the auditor of the second audit" for the third
  audit: that agent is lost too, and a fresh auditor will make the diff read with the
  second audit in hand.
- **The draft note K-22 (the owner's word of 13 Dec, 20:10 EST).** The owner put
  `K-22-DRAFT-state-sums-and-idempotence.md` and `K-25_idempotence_check.py` into the
  root and said: "dropped two new files from an analysis session ran in parallel. feel
  free to edit+move. Do process the K-22 note." Done by the chair on 13 Dec:
  - Both files are committed unchanged at their new places (commit `3025791`): the note
    in `notes/k/`, the script in `checks/`. Then one paragraph of the chair was added at
    the head of the note, and in the script only the place of its two output files was
    changed.
  - The script ran once. No Python of the machine has numpy, so it ran as
    `uv run --python 3.13 --with numpy python checks/K-25_idempotence_check.py`
    (Python 3.13.18, numpy 2.5.5): all assertions passed; log and JSON are beside it;
    every cell of the table of section 9 of the note is reproduced. A rerun by the
    chair is not an audit.
  - Seeds N41 to N46 are appended to `e2/STATE.md` word for word, with the notation
    paragraph. A script compared the copy with the committed draft.
  - Issues K-22 to K-26 and Z-27 are in "Follow-up issues", their cells word for word.
    No number was taken. In those rows a path under `lean/` is a path of the source
    repository, not of ours.
  - The seeds are claims of the analysis session, like N1 to N40. N41 reports a source
    that nobody in a team has opened. Until K-22 is audited nothing of it is "sourced",
    and no hand-in cites the draft as a source.
  - The source has no DOI and no arXiv number known to the draft (rule 5 of
    `CLAUDE.md`). K-22 searches the registries; failing that it cites repository, full
    commit hash, path and date, and the chair reports this to the owner. Reported in
    Checkpoint 16. The owner's word of 13 Dec, 23:00 EST: "for citation, use "github"
    tag where you would use DOI or arXiv. Update Rule 5 accordingly." Done by the chair:
    rule 5 of `CLAUDE.md` and "Sources" of `ops/PROTOCOL.md` now name the tag
    `github:<owner>/<repository>@<full commit hash>`, with the path of the file. The
    form of the tag is the chair's; the owner may set another. The sheet of K-22 takes
    the tag in its second run.
  - Not covered by a proposed row: N42, and N46, items 1 to 4. The chair names N42 and
    N46, item 1, in the dispatch of K-22 for a check against the source. Their
    mathematics waits for K-24 or for a later row; the owner's word decides.
  - The catalogue entry that the draft proposes is not entered. It waits for the audit
    of K-22. K-26 runs only on the owner's word.
  - Order: K-22 (scout, then audit) at once. K-25 and Z-27 need nothing and run when a
    place is free. K-23 after K-22; K-24 after K-23.
- **The second crash of 13 Dec (the chair, 13 Dec, 22:40 EST).** The chair's session
  ended at about 20:48 EST with one run in flight. The owner's word: it crashed, and
  memory was the cause. The machine was restarted at about 22:19, by its system reports.
  A new chair session took over at 22:22 on the owner's word ("our session crashed
  again. orient yourself, report on the damage, try to pick up the pieces. I dropped 5
  new files into the repo root, move them where appropriate. then proceed with the
  work."). Found:
  - The repository intact: `git fsck` clean, no lock, no merge in progress. One file
    not committed, in `.wt/r`.
  - Two hand-ins that the lost session had committed on `team/k` at 20:48 and was
    writing to the board when it ended: run 297 (the audit of K-14) and run 299 (the
    scout run of K-22). The board has them now, in the words the lost chair had
    prepared; the new chair checked those words against the two hand-ins.
  - Run 300 (the third audit of R-01) cut. Its file is committed as it stood (commit
    `d3d62f4` on `team/r`): two major defects written down, no verdict, the minor
    defects not begun. The audit is made anew by a fresh auditor as run 301. That
    auditor makes its own list first and reads the cut file only afterwards, as a
    colleague's unreviewed draft.
  - No job of the lost session was left running.
  - A text extraction of a paper lay in the repository root (`j2.txt`, written at 15:41
    by a run of the afternoon). It is moved beside its PDF in `sources/pdf/`, which git
    ignores.
  - `main` and the branches `team/k`, `team/m`, `team/r` are ahead of the remote. The
    session's permission mode refuses `git push`. The push is left to the owner, who
    said on 13 Dec at about 22:48 that the owner pushes.
- **Memory (the owner's word of 13 Dec, 22:25 EST).** The owner: memory use crashed the
  machine; the team held more than 50 GB; keep within 40 GB when possible. The words in
  full and the chair's reading are in `ops/LOAD.md`. Done by the chair on 13 Dec:
  - `tools/mem_watch.py`, wired in `.claude/settings.json` beside the usage watch: a
    line at each prompt, a notice at 30 GB, a cap for each job, a guard that stops the
    largest job at 40 GB. Its self-test passes.
  - The rule is `ops/LOAD.md`, section "Memory". The common briefs in `prompts/` and the
    four role files carry it. Lesson 7 of `ops/LESSONS.md`.
  - For this board: at most one run of the kind "computation" at a time. An audit of a
    computation counts as one. The briefs of such runs name a cap and ask for the
    largest size of each table before a search starts.
  - The chair's reading of the transcripts, not a measurement: in both crashes a second
    run of K-15 was in flight, and its closure program ran several cases side by side
    under time limits only.
- **Addendum 2 to package K1 (the owner's word of 13 Dec, 22:22 EST).** The owner put
  `WP-K1-ADD2.md` and four more files in the root and said: move them where
  appropriate, then proceed with the work. The chair acts as section 0 of the file
  says, as with the package and its first addendum. This time the owner's word does
  not name section 0; the chair says so in its report. Done by the chair on 13 Dec:
  - The five files are committed unchanged (commit `715958a`). The addendum stays in
    the root, beside `WP-K1.md` and `WP-K1-ADD1.md`. The two programs are
    `checks/K-30_maj3sq_mono_check.py` and `checks/K-30_tiny_square_depth.py`. The two
    logs of the analysis session are `checks/K-30_maj3sq_mono_check.analysis-session.log`
    and `checks/K-30_maj3sq_mono_depth.analysis-session.log`.
  - The file names three programs. The C program `maj3sq_mono_depth.c` was not among
    the five files; its log was. The chair reported it, and the owner added the program
    on 13 Dec at about 22:48 ("dropped the file. intake (move) it and i push."). It is
    committed unchanged as `checks/K-30_maj3sq_mono_depth.c` (commit `383a88f`). Its header
    asks for a compiler with OpenMP.
  - The chair ran none of the programs. They wait for K-30, under the memory rule.
  - Seeds N47 to N57 are appended to `e2/STATE.md` word for word, with the paragraph
    "Words" of section 0. A script compared the copy with the committed file.
  - Issues K-27 to K-30 are in "Follow-up issues", their cells word for word. No number
    was taken. Nothing is renumbered.
  - K-07 is moved up: it runs before K-29.
  - The seeds are claims of the analysis session, like N1 to N46. No hand-in cites
    `WP-K1-ADD2.md` as a source for a statement in print. Its section 5 lists sources
    that the analysis session did not read in full: they are leads for K-29.
  - The file says that K-27 and K-28 need no scout. Rule 2 of "Rules added for
    expedition 2" asks for a scout run before a builder run on statements of our own.
    The chair's call, as with K-19 and K-20 under addendum 1: a short scout run comes
    first for each, unless the owner says that the file's line holds. Put to the owner
    in the report of 13 Dec. The owner's answer, 13 Dec, about 22:48: "go ahead with
    short scout runs."
  - Order: K-07, then K-29. K-30 takes the computation place after the audit of the
    second run of K-15, whose open cell it takes up. K-27 after its scout run; K-28
    after K-27. The work owed for the gates is not displaced.
- **Work package K2 (the chair, 14 Dec, 02:35 EST).** A file `WP-K2.md` stood in the
  repository root when the chair went on after the reset of 02:30. Its date is 14 Dec,
  00:00. The owner had said nothing to the chair about it. Its section 0 says that the
  owner puts the file in the root and then tells the chair to read it in full and to
  act as its section 0 says, and that the owner says what share of the runs "the game"
  gets. Done by the chair:
  - The file is committed unchanged in the root (commit `6f0bc95`). The chair read
    sections 0 to 4 and 9 to 11.
  - Nothing else is done. No seed is appended (the file brings N58 and N59), no issue
    is added (K-32 to K-35), no gate is recorded (E2-K2), none of its four files is
    created, and the cell of addendum 2 that it withdraws stands. All of this waits
    for the owner's word, which the chair asks for in its report.
  - What the chair runs meanwhile under words already given serves the package too:
    K-07, and the short scout run of K-28. The rows of its two builder lines say by
    themselves "not before the owner's word on the share".

## Run log, block 5 (standard; from 8 Dec, 18:05; expedition 2, wave 1)

By the owner's word of 8 Dec, about 17:57 EST (`ops/LOAD.md`), the count of the day
starts fresh and the usage watch is the limit that binds. Up to 4 agents at once.

| Run | Issue | Role | Hand-in | Result |
| --- | --- | --- | --- | --- |
| 176 | M-01 | scout | `2026-12-08-M-01-scout-1.md` | handed in, 18:13: sourced from the author copy of the journal version, full text; three report versions opened and compared. Not audited yet. No open copy of the published journal text or of the conference version |
| 177 | M-02 | scout | `2026-12-08-M-02-scout-1.md` | handed in, 18:13: sourced at the depth "sections": Chen, Tell from the report version (no open copy of the conference version); Impagliazzo, Paturi, Saks from an author copy of the journal version, compared with the 1993 conference version. Not audited yet |
| 178 | M-03 | scout | `2026-12-08-M-03-scout-1.md` | handed in, 18:11: sourced from the authors' copy of the journal version, full text. Not audited yet. No open copy of the publisher's journal text or of the conference version |
| 179 | K-02 | scout | `2026-12-08-K-02-scout-1.md` | handed in, 18:11: sourced from an author copy of the journal version, full text. Not audited yet. No open copy of the printed journal text or of the conference version |
| 180 | M-03 | auditor, first | `2026-12-08-M-03-auditor-1.md` | fail, 18:25: two major defects (D1: the sheet says the paper prints two cases of seed S-L, and it does not; D2: a question listed as open that the paper settles), twelve minor. Lemma 3.1, Theorem 1.1, the depth term, the numbers and pages are confirmed, by the auditor |
| 181 | K-02 | auditor, first | `2026-12-08-K-02-auditor-1.md` | fail, 18:24: one major defect (M1: a ranking of the forms of the missing lemma that the source does not support), twelve minor. Every theorem number, page, quotation and formula of the sheet matches the author copy, by the auditor |
| 182 | M-01 | auditor, first | `2026-12-08-M-01-auditor-1.md` | fail, 18:25: one major defect (the sheet names the proof system $S^1_2$ where the source, p. 32, has $S^2_2$; the page was read from extracted text), nine minor. Definitions 3.1 and 3.2, Theorem 4.2, Corollaries 4.3 and 4.4, Proposition 3.9, the encoding, the pages and the seed verdicts are confirmed, by the auditor |
| 183 | M-02 | auditor, first | `2026-12-08-M-02-auditor-1.md` | fail, 18:24: two major defects (A1: a difference between the two versions of Impagliazzo, Paturi, Saks is reported wrongly, and the real one is missing; A2: Chen, Tell read at the depth "sections" where the issue asks for the full text), eight minor. The theorem statements, constants, quantifier order and pages of Sections 1, 2 and 4 of the sheet are confirmed, by the auditor |
| 184 | M-01 | scout, second run (the defects of run 182) | `2026-12-08-M-01-scout-2.md` | handed in, 19:26: all ten defects taken up, none disputed; $S^2_2$ confirmed on the page image; the preprint of May 2008 added as a version; formulas reread on page images; the seed check now has one verdict per item. Not audited yet |
| 185 | M-02 | scout, second run (the defects of run 183) | `2026-12-08-M-02-scout-2.md` | handed in, 19:23: all ten defects taken up, none disputed; Chen, Tell now read in full in the report version; three inferences of the scout moved out of the sheet into proposed follow-ups. Not audited yet |
| 186 | M-03 | scout, second run (the defects of run 180) | `2026-12-08-M-03-scout-2.md` | handed in, 19:28: all fourteen defects taken up, none disputed, two notes against the audit; the verdict on seed S-L is now "not found", with the derivation kept apart; a preliminary version of 2012 added. Not audited yet |
| 187 | K-02 | scout, second run (the defects of run 181) | `2026-12-08-K-02-scout-2.md` | handed in, 19:23: all thirteen defects taken up, none disputed; the ranking remark removed and replaced by the passages where the paper relates its forms; a second ranking of the same kind removed; forms G, H, I added. The publisher page did not open for the scout. Not audited yet |
| 188 | M-02 | auditor, second (the diff) | `2026-12-08-M-02-auditor-2.md` | pass, 19:27: all ten defects of the first audit closed, each checked against the source; no major defect; two minor ones (N1: a page number; N2: Proposition 35 replaces only the middle-layer parity gates, the sheet says every gate) |
| 189 | K-02 | auditor, second (the diff) | `2026-12-08-K-02-auditor-2.md` | fail, 19:28: none of the thirteen defects of the first audit open; one new major defect (N1: an unmarked gloss on which results a sentence of p. 7 means), three new minor |
| 190 | M-01 | auditor, second (the diff) | `2026-12-08-M-01-auditor-2.md` | pass, 19:33: all ten defects of the first audit closed, each checked against the files; no major defect; three minor ones (a method claim about page images; "size" called unspecified where p. 5 defines it as wires; two basis cells on NOT gates) |
| 191 | M-06 | scout | `2026-12-08-M-06-scout-1.md` | handed in, 19:42: sourced from the accepted manuscript of the journal version (an institutional repository), items 1 to 6 in the full text, some proofs skimmed; the journal version of record not opened (no open copy). Not audited yet |
| 192 | M-03 | auditor, second (the diff) | `2026-12-08-M-03-auditor-2.md` | pass, 19:34: all fourteen defects of the first audit closed, each fix holds in the source; no major defect; three minor ones. Of the scout's two notes against the first audit the first stands, the second in part |
| 193 | K-02 | scout, third run (N1 to N4, by the chair's ruling) | `2026-12-08-K-02-scout-3.md` | handed in, 19:30: N1 to N4 taken up, none disputed; the gloss removed, the sentence of p. 7 quoted, both readings recorded as readings; only those four places changed, by the scout. Not audited yet |
| 194 | K-02 | auditor, third (the diff of four places) | `2026-12-08-K-02-auditor-3.md` | pass, 19:32: N1 to N4 fixed, each checked against the source; the diff touches only those four places; no new defect. The scout's note against the second audit stands (a count on p. 6); it does not change N1 |
| 195 | K-03a | scout | `2026-12-08-K-03a-scout-1.md` | handed in, 19:46: sourced at the depth "sections" for each of the five papers and Tal 2014, in author copies, report versions and one publisher copy; the identifier of Koroth, Meir located and resolved; printed journal and conference texts not opened. Not audited yet |
| 196 | M-04 | scout | `2026-12-08-M-04-scout-1.md` | handed in, 19:49: sourced at the depth "sections": Oliveira, Santhanam 2018 in the report version and the accepted manuscript of the conference paper; Oliveira, Pich, Santhanam 2021 in the journal version. Not audited yet |
| 197 | K-04 | scout (what is in print, before the builder) | `2026-12-08-K-04-scout-1.md` | handed in, 19:50: sourced for the statements read (one source in full, ten by sections); a table that sets each part of N7 and N8 beside the nearest statement in print, or "no source found" with the search terms; the table is derived. Not audited yet |
| 198 | M-06 | auditor, first | `2026-12-08-M-06-auditor-1.md` | fail, 20:24: three major defects (the journal version of record has an open copy and was not read; it renumbers the items from Theorem 36 on and adds text; one bound misread from the text layer), eleven minor. Against the manuscript every other statement compared matches, by the auditor |
| 199 | M-04 | auditor, first | `2026-12-08-M-04-auditor-1.md` | fail, 20:25: one major defect (an unmarked judgement of the scout that one item of the abstract has no counterpart in the body, with a seed verdict that rests on it), seven minor. All table rows, the definitions and the version differences agree with the sources, and no numbered magnification theorem is missing, by the auditor |
| 200 | K-03a | auditor, first | `2026-12-08-K-03a-auditor-1.md` | fail, 20:19, partial: the auditor stopped on a notice of the usage watch. Three major defects (a bound of Dinur, Meir misread; an open problem misstated; a condition of Gavinsky and others misread), six minor. Not checked: Edmonds and others, Koroth, Meir, parts of Gavinsky and others, the version tables |
| 201 | K-04 | auditor of the scout note | `2026-12-08-K-04-auditor-1.md` | fail, 20:23: two major defects (two rows say "no source found" although the note itself records a passage of Edmonds and others that bears on them; versions not searched for three sources), ten minor. Cut short by a notice of the usage watch: the auditor's own search for nearer sources was limited |
| 202 | M-06 | scout, second run (a fresh scout; the defects of run 198) | `2026-12-08-M-06-scout-2.md` | handed in, 22:58 by its hand-in: all fourteen defects taken up, none disputed; the sheet follows the journal version of record (an open copy in an institutional repository), with a table from the old numbers to the new; what the journal adds is recorded. Not audited yet |
| 203 | K-03a | scout, second run (a fresh scout; the defects of run 200) | `2026-12-08-K-03a-scout-2.md` | handed in, 22:59 by its hand-in: all nine defects taken up, none disputed; every row read again on page images; claims stated without proof added; the versions of one report settled from the files. Not audited yet |
| 204 | K-04 | scout, second run on the note (a fresh scout; the defects of run 201) | `2026-12-08-K-04-scout-2.md` | handed in, 23:05 by its hand-in: all twelve defects taken up, none disputed, one detail of the audit corrected; versions listed for every source; two rows rewritten and seven given passages they had missed; sources added. Not audited yet |
| 205 | M-04 | scout, second run (a fresh scout; the defects of run 199) | `2026-12-08-M-04-scout-2.md` | handed in, 22:57: all eight defects taken up, none disputed; the judgement removed and the printed items recorded; the seed verdict changed; a doubt carried to six rows. Not audited yet |
| 206 | K-04 | builder, first run (on a run branch) | `K-04-builder-1.md`, dated by the clock at hand-in | handed in on `team/k` as `2026-12-08-K-04-builder-1.md`: every statement derived; two scripts with logs; five commits on the run branch. Corrections to the seed claimed in claims 3, 4 and 6. Not audited yet |
| 207 | M-04 | auditor, second (a fresh auditor; the diff) | `2026-12-08-M-04-auditor-2.md` | fail, 23:10: the eight defects of the first audit fixed; one new major defect (N1: the verdict "confirmed" for a seed clause that is printed in abstracts of earlier versions only), three new minor |
| 208 | K-03a | auditor, second (a fresh auditor; the diff and the parts the first audit did not reach) | `2026-12-08-K-03a-auditor-2.md` | pass: all nine defects of the first audit fixed, each checked in the source; the parts the first audit left out match the sources; no major defect; seven minor ones |
| 209 | M-06 | auditor, second (a fresh auditor; the journal version) | `2026-12-08-M-06-auditor-2.md` | pass: the copy is the version of record; every formula of the tables matches the journal page images; the table of old and new numbers is right; all fourteen defects of the first audit fixed; no major defect; nine minor ones, among them changes between the versions that the sheet does not list and a read depth short of "in full" |
| 210 | M-04 | scout, third run (N1 to N4, by the chair's ruling) | `2026-12-08-M-04-scout-3.md` | handed in: N1 to N4 taken up, none disputed; the verdict set as the ruling says; only those places changed, by the scout. Not audited yet |
| 211 | K-04 | auditor of the scout note, second (a fresh auditor) | `2026-12-08-K-04-auditor-2.md` | fail: the twelve defects of the first audit fixed; three new major defects (the auditor found a source for the selector of claim 1 and two for the oracle-gate reading of N8, where the note says "no source found"; one source read in a manuscript although its version of record is open), seven new minor |
| 212 | M-04 | auditor, third (the diff of four places) | `2026-12-08-M-04-auditor-3.md` | pass: N1 to N4 fixed, each checked against the papers; the verdict is the one the ruling sets; nothing else changed; one minor defect |
| 213 | K-04 | auditor of the builder's note, first | `K-04-auditor-3.md`, dated by the clock at hand-in | pass: no false statement, no unmarked gap, no forbidden use; Lemma 1 and the parameter lemmas confirmed by independent code, the thresholds 16 and 128 sharp; the builder's scripts rerun byte for byte; ten minor defects. Not checked: the logspace machine of the uniformity lemma, which is a sketch |
| 214 | M-05 | scout | `M-05-scout-1.md`, dated by the clock at hand-in | handed in as `2026-12-08-M-05-scout-1.md`: sourced; one paper read in full in the authors' copy, two at the depth "sections" in their report versions; the published conference texts not opened (no open copy). Not audited yet |
| 215 | K-03b | scout | `K-03b-scout-1.md`, dated by the clock at hand-in | handed in as `2026-12-08-K-03b-scout-1.md`: sourced at the depth "sections" for five papers; two identifiers located (Filmus, Meir, Tal; Wu); one journal text has no open copy. Not audited yet |
| 216 | K-04 | scout, third run on the note (by the chair's ruling) | `K-04-scout-3.md`, dated by the clock at hand-in | handed in as `2026-12-08-K-04-scout-3.md`: all ten defects taken up, none disputed; the two rows rewritten from the sources the audit named; one source brought to its version of record. Not audited yet |
| 217 | K-05 | scout (what is in print, before the builder) | `K-05-scout-1.md`, dated by the clock at hand-in | handed in as `2026-12-08-K-05-scout-1.md`: sourced for the statements read in eight sources, with read depth per source; two tables that set each part of N8 and each sentence of N9 beside the nearest statement in print, derived. Not audited yet |
| 218 | M-05 | auditor, first | `M-05-auditor-1.md`, dated by the clock at hand-in | fail: two major defects (later versions with open copies were missed for two of the papers; one statement of the first paper on exact MCSP has no row, and three verdicts rest on its absence), six minor. All table rows, quantifiers and proved bounds agree with the sources outside those defects, by the auditor |
| 219 | K-03b | auditor, first | `K-03b-auditor-1.md`, dated by the clock at hand-in | fail: six major defects (a reduction stated the wrong way round; a bound of Wu copied without one term, so that a doubt of the scout does not stand; two proved lower bounds without a row; a threshold misread; earlier versions not compared), twenty-one minor. The seed verdicts hold. The auditor used two helper agents, against the count of agents at once; the briefs now forbid it |
| 220 | K-04 | auditor of the scout note, third (the diff, and one more search) | `K-04-auditor-4.md`, dated by the clock at hand-in | pass: all ten defects of the second audit fixed, each checked against its source; the two rewritten rows read their sources correctly; six more queries of the auditor found nothing nearer for the rows that still say "no source found"; four minor defects |
| 221 | K-04 | builder, second run (on a run branch): the minor defects of run 213 and the section on what is in print | `K-04-builder-2.md`, dated by the clock at hand-in | handed in as `2026-12-08-K-04-builder-2.md`, merged from its run branch: m1 to m9 fixed, none disputed; m10 concerns the first hand-in, which is a record; the parameter script now checks every inequality and passes; Section 11 restates the audited scout note. Not audited yet |
| 222 | K-03b | scout, second run (the defects of run 219) | `K-03b-scout-2.md`, dated by the clock at hand-in | handed in as `2026-12-09-K-03b-scout-2.md`: all twenty-seven defects taken up, none disputed; rows added by a stated rule; earlier versions compared; one seed verdict changed by the chair's ruling on abstracts. Not audited yet |
| 223 | K-04 | auditor of the builder's note, second (a fresh auditor; the diff) | `K-04-auditor-5.md`, dated by the clock at hand-in | pass: m1 to m9 fixed; m10 concerns a record; every statement change is one the defects required and is correct; the parameter script checks every inequality with no slack; both scripts rerun to their logs; Sections 10 and 11 agree with the audited sheet and note; six new minor defects |
| 224 | K-03b | auditor, second (a fresh auditor) | `K-03b-auditor-2.md`, dated by the clock at hand-in | fail: five of the six major defects of the first audit fixed, the sixth for four of five papers; one new major defect (the account of the earlier versions of one paper is wrong: they state the main theorems for other problems), sixteen minor. The added rows, the sampled unchanged rows and all seed verdicts hold |
| 225 | K-05 | auditor of the scout note, first | `K-05-auditor-1.md`, dated by the clock at hand-in | fail: six major defects (nearer sources that the repository already holds were missed for three rows on oracle gates; two rows say "no source found" although recorded passages bear on them; one claim has no source; one inference rests on a lemma that does not cover the measure; one journal version with an open copy not sought; one reading stands unmarked among the sourced statements), ten minor. The statements taken from the sources match the full text |
| 226 | M-05 | scout, second run (a fresh scout; the defects of run 218) | `M-05-scout-2.md`, dated by the clock at hand-in | handed in as `2026-12-09-M-05-scout-2.md`: both major defects and the six minor ones taken up, none disputed; two papers now read in their published texts, with a table from the old numbers to the new; the missing statement has its row, as a sentence of the introduction. Not audited yet |
| 227 | K-04 | auditor, blind referee (no sight of the earlier audits; own proofs and own code) | `K-04-auditor-6.md`, dated by the clock at hand-in | pass: every numbered statement confirmed by the referee's own proof; the circuits and the parameter lemmas confirmed by its own code; the uniformity lemma is a sketch and is marked as one; no major defect; six minor ones, among them one summary line that drops a range and is false below it |
| 228 | K-03b | scout, third run (a fresh scout; by the chair's ruling) | `2026-12-09-K-03b-scout-3.md` | handed in as `2026-12-09-K-03b-scout-3.md`: the major defect and the minor ones taken up, none disputed; the versions of one paper compared statement by statement on page images; one doubt of the scout about a printed derivation carried to every place that uses its theorem. Not audited yet |
| 229 | K-05 | scout, second run on the note (a fresh scout; the defects of run 225) | `2026-12-09-K-05-scout-2.md` | handed in as `2026-12-09-K-05-scout-2.md`: all sixteen defects taken up, none disputed; rows rewritten from passages that audited sheets of the repository already hold; one unsourced claim removed; the scout's own inference set apart. Not audited yet |
| 230 | K-04 | builder, third run (a fresh builder, on a run branch): the minor defects of runs 223 and 227 | `2026-12-09-K-04-builder-3.md` | handed in as `2026-12-09-K-04-builder-3.md`, merged from its run branch: the twelve minor defects repaired in wording and marks; no numbered statement and no proof changed; two defects disputed in part, with reasons. Not audited yet |
| 231 | M-05 | auditor, second (a fresh auditor) | `2026-12-09-M-05-auditor-2.md` | pass: both published copies came by open routes; both major defects fixed; the moved rows, pages and number maps agree with the published texts on page images; no major defect; five minor ones, the gravest: two threshold sentences of the first paper without a row |
| 232 | K-04 | auditor (the referee of run 227, now for the diff of the third builder run) | `2026-12-09-K-04-auditor-7.md` | pass: the twelve defects fixed; no numbered statement and no proof changed; every line of Sections 0 and 9 true as written; the builder's two partial disputes stand; three new minor defects |
| 233 | R-02 | scout | `2026-12-09-R-02-scout-1.md` | handed in as `2026-12-09-R-02-scout-1.md`: sourced; Razborov, Rudich read in full in an author copy of the journal text; the other sources at the depth "sections". Not audited yet |
| 234 | K-05 | auditor of the scout note, second (the auditor of run 225; the diff) | `2026-12-09-K-05-auditor-2.md` | fail: fifteen of the sixteen defects of the first audit fixed, the rewritten rows correct; two major defects (one source still called "sourced" from a preprint while its journal version is unread; one row omits the nearest printed account, in a file the note already cites), four new minor |
| 235 | M-07 | scout (the search, before the builder) | `2026-12-09-M-07-scout-1.md` | handed in as `2026-12-09-M-07-scout-1.md`: sourced; one source read in full, four at the depth "sections"; twelve queries under eight names recorded; the answer names a theorem in print, with one step marked as the scout's own; two tables, derived. Not audited yet |
| 236 | K-03b | auditor, third (the auditor of run 224; the diff) | `2026-12-09-K-03b-auditor-3.md` | pass: the major defect fixed, checked on page images of four versions; all minor defects fixed; the scout's doubt holds and is marked; the rule for rows applied evenly; no defect open, none new |
| 237 | K-05 | scout, third run on the note (by the chair's ruling) | `2026-12-09-K-05-scout-3.md` | handed in as `2026-12-09-K-05-scout-3.md`: the six defects taken up, none disputed; the status of one source worded as the ruling says; the row on the cubic bound rewritten from the page the audit named; six more passages recorded after a sweep of the cited files. Not audited yet |
| 238 | M-08 | scout (what is in print, before the builder) | `2026-12-09-M-08-scout-1.md` | handed in as `2026-12-09-M-08-scout-1.md`: sourced for the statements recorded, each with its version read; a table that sets each part of the two seeds beside the nearest statement in print, derived. Not audited yet |
| 239 | K-05 | auditor of the scout note, third (the auditor of runs 225 and 234; the diff) | `2026-12-09-K-05-auditor-3.md` | pass: D1 and D2 fixed, the ruled wording in every place; n1 to n4 fixed; the six passages of the sweep match their pages; nothing else changed; two new minor defects, both in one row |
| 240 | R-02 | auditor, first | `2026-12-09-R-02-auditor-1.md` | fail: three major defects (two papers that say which formula bounds are natural and where the barrier sits were missed; one section claimed as read was read only in part, and its statements have no row), fifteen minor. The part on Razborov, Rudich holds against the full author copy, by the auditor |
| 241 | K-05 | builder, first run (on a run branch) | `2026-12-09-K-05-builder-1.md` | handed in as `2026-12-09-K-05-builder-1.md`, merged from its run branch: every numbered statement derived; two scripts with logs; corrections to seed N8 in three places and a refutation of one sentence of seed N9 are claimed. Not audited yet |
| 242 | K-05 | auditor of the builder's note, first | `2026-12-09-K-05-auditor-4.md` | fail: two major defects (the definition of a method that stays valid with oracle gates does not tie the fan-in of the gates to the input length, so the limitation claimed is false as stated; the corrected form given for one sentence of N9 is itself false, by lemmas of the same note), seven minor. Most numbered lemmas confirmed, several by independent code; both builder scripts reproduce their logs |
| 243 | M-07 | auditor of the scout note, first | `2026-12-09-M-07-auditor-1.md` | fail: two major defects (the step from the printed theorem to a statement about $\mathsf P$ is not the one the note names, since the class of the source is non-uniform; three rows are classed as "size alone" though their hypothesis bounds size at logarithmic depth), eight minor. The theorem named as the answer is of the asked form; the auditor's own search found no other |
| 244 | M-08 | auditor of the scout note, first | `2026-12-09-M-08-auditor-1.md` | fail: four major defects (nearer sources missed for the consequence of the depth reduction and for the reading of the padding form, in works cited on pages the scout read and in a passage its own search pattern matches; one part searched under fewer than three names; one wrong statement about an audited sheet), fifteen minor |
| 245 | R-02 | scout, second run (a fresh scout; the defects of run 240) | `2026-12-09-R-02-scout-2.md` | handed in as `2026-12-09-R-02-scout-2.md`: the three major and the fifteen minor defects taken up, none disputed; two more papers read and one section read to its end; thirteen more queries recorded. Not audited yet |
| 246 | K-05 | builder, second run (a fresh builder, on a run branch): the defects of run 242 | `2026-12-09-K-05-builder-2.md` | handed in as `2026-12-09-K-05-builder-2.md`, merged from its run branch: no defect disputed; the definition, lemma and corollary on robust methods withdrawn and replaced by an exact form with the fan-in tied to the input length; the corrected form of one sentence of N9 restated in three cases; the seven minor defects taken up. Not audited yet |
| 247 | M-08 | scout, second run on the note (a fresh scout; the defects of run 244) | `2026-12-09-M-08-scout-2.md` | handed in as `2026-12-09-M-08-scout-2.md`: the four major and the fifteen minor defects taken up, none disputed; sources added for the consequence of the depth reduction and for the reading of the padding form, one of them slides, marked as slides; at least three recorded queries for each row that still says "no source found". Not audited yet |
| 248 | R-02 | auditor, second (a fresh auditor) | `2026-12-09-R-02-auditor-2.md` | fail: none of the defects of the first audit open; one new major defect, found by the auditor's own search (a paper that derives a natural property from the lower-bound proofs for De Morgan formulas and for branching programs is missed, and one row of the seed check contradicts it), five minor |
| 249 | M-07 | scout, second run on the note (a fresh scout; the defects of run 243) | `2026-12-09-M-07-scout-2.md` | handed in as `2026-12-09-M-07-scout-2.md`: the ten defects taken up, one adopted in part with a reason and one page of the audit corrected; the steps from the printed theorem to the asked form written out, each marked as printed or as the scout's; Table A classed again; six rows added from audited sheets. Not audited yet |
| 250 | K-05 | auditor of the builder's note, second (a fresh auditor) | `2026-12-09-K-05-auditor-5.md` | pass: both major defects repaired; the new definition withstands the degenerate cases; the new lemmas confirmed by proof and by independent code; the three cases of the corrected sentence of N9 true and marked; both builder scripts rerun byte for byte; seven minor defects |
| 251 | M-07 | auditor of the scout note, second (a fresh auditor) | `2026-12-09-M-07-auditor-2.md` | pass: all ten defects of the first audit fixed; every step marked "printed" is on the page cited, every step marked as the scout's is correct; the classing of Table A agrees with the sources; three minor defects |
| 252 | M-08 | auditor of the scout note, second (a fresh auditor) | `2026-12-09-M-08-auditor-2.md` | fail: the four major and fifteen minor defects of the first audit fixed; one new major defect (one added source was read in an earlier version; a later open version corrects its statement to the converse, and the latest omits it), seven minor. Five searches of the auditor found no nearer source for the rows that say "no source found" |
| 253 | R-02 | scout, third run (a fresh scout; by the chair's ruling) | `2026-12-09-R-02-scout-3.md` | handed in as `2026-12-09-R-02-scout-3.md`, status partial: the missed source read and given its rows; the five minor defects fixed; the sweep of Appendix D done, the sweep of the reference lists not finished, with the stopping point named; five more statements found by the sweep. Not audited yet |
| 254 | M-08 | scout, third run on the note (a fresh scout; by the chair's ruling) | `2026-12-09-M-08-scout-3.md` | handed in as `2026-12-09-M-08-scout-3.md`: the major defect and the seven minor ones taken up, none disputed; six versions of the source in question read, the row rewritten from the latest that holds the statement and marked unrefereed; versions of the other added sources checked. Not audited yet |
| 255 | K-05 | auditor, blind referee (no sight of the earlier audits; own proofs and own code) | `2026-12-09-K-05-auditor-6.md` | pass: every numbered statement confirmed by the referee's own proof, most also by its own code; the definition of a robust method withstands the degenerate choices; six minor defects |
| 256 | R-02 | auditor, third (a fresh auditor; the diff and one more search) | `2026-12-09-R-02-auditor-3.md` | fail: the defects of the second audit closed, the rows added by the sweep say what their sources say; one more missed source found by the auditor's own search (a survey that states the consequence of natural proofs for formulas of size below cubic), four minor |
| 257 | M-08 | auditor of the scout note, third (the auditor of run 252; the diff) | `2026-12-09-M-08-auditor-3.md` | pass: the major defect fixed, the versions match the files on page images; six of the seven minor defects fixed, one wording left; the version checks hold; three minor defects open |
| 258 | M-08 | builder, first run (on a run branch) | `2026-12-09-M-08-builder-1.md` | handed in as `2026-12-09-M-08-builder-1.md`, merged from its run branch: every statement derived; two scripts on small cases. Claims: the depth reduction right as stated, with constants; its consequence right but more than needed; the proved exponent corrected; the padding inequality sharpened and its reading made an equivalence. Not audited yet |
| 259 | R-02 | scout, fourth run (by the chair's ruling 2) | `2026-12-09-R-02-scout-4.md` | handed in as `2026-12-09-R-02-scout-4.md`: the missed source read and given its rows; the four minor defects fixed; seventeen works opened in a second sweep, one more barrier statement added. Not audited yet |
| 260 | M-08 | auditor of the builder's note, first | `2026-12-09-M-08-auditor-4.md` | pass: every numbered statement confirmed step by step; the depth reduction tested by independent code on 292 circuits, the padding lemma on 258 functions; the builder's scripts rerun byte for byte; the correction of the proved exponent is right; thirteen minor defects |
| 261 | R-02 | auditor, fourth (the auditor of run 256; the diff, no new search) | `2026-12-09-R-02-auditor-4.md` | pass (a diff read, no search of its own, by the ruling): the missed source and the four minor defects fixed, every statement taken from the added sources matches; three minor defects |
| 262 | R-01 | builder, first run (on a run branch) | `2026-12-09-R-01-builder-1.md` | handed in as `2026-12-09-R-01-builder-1.md`, merged from its run branch: the table with a file and place, "derived" or "to be sourced" in every cell; four statements of the builder's own, one of them a sketch; ten follow-up issues proposed for the sources not yet read. Not audited yet |
| 263 | R-01 | auditor, first | `2026-12-09-R-01-auditor-1.md` | fail: six major defects (one row's own bound contradicts a sentence on refuters; one lemma of the builder has a false step under one cost convention; the mark of an open search is dropped in six rows; one stop misnamed; one wall rests on a corollary whose hypothesis no file supports for that method; one quotation without its hypothesis), twenty-one minor. Every cell checked against the sheets |
| 264 | M-11 | scout | `2026-12-09-M-11-scout-1.md` | handed in: the proceedings text read in full; it holds the abstract and Sections 1 and 2 of the report; the sheet's statements from that part are the same in content, the rest is absent there. Not audited yet |
| 265 | M-12 | scout | `2026-12-09-M-12-scout-1.md` | handed in: every statement of the sheet found in the published text, same in content; a page map. Not audited yet |
| 266 | M-13 | scout | `2026-12-09-M-13-scout-1.md` | handed in: every statement of the sheet the same in content in the published text; eleven numbers differ; one formula in a proof differs. Not audited yet |
| 267 | K-10 | scout | `2026-12-09-K-10-scout-1.md` | handed in: every statement of the sheet the same in content in the printed text, with small corrections of wording and of one sentence on references. Not audited yet |
| 268 | K-11 | scout | `2026-12-13-K-11-scout-1.md` | handed in as `2026-12-13-K-11-scout-1.md`: a row per claim of N24 to N30; the one-level bound found in print for De Morgan formulas; one claim of N24 corrected; for N27 and N29 no source found after the searches listed, with a nearest source named; five sources not opened. Not audited yet |
| 269 | K-18 | scout | `2026-12-13-K-18-scout-1.md` | handed in as `2026-12-13-K-18-scout-1.md`: every row of N33 given a verdict against the sheets or a source; several rows corrected; six rows added; doubling factors computed by the scout (derived). Not audited yet |
| 270 | K-15 | builder, computation (on a run branch) | `2026-12-13-K-15-builder-1.md` | handed in as `2026-12-13-K-15-builder-1.md`, merged from its run branch: the given script reruns identically and is read critically (three limits named); an extension on real inputs; exact values of small cases; the tables of parts (iv) and (v). Not audited yet |
| 271 | M-10 | builder (on a run branch) | `2026-12-13-M-10-builder-1.md` | handed in as `2026-12-13-M-10-builder-1.md`, merged from its run branch: the ledger with the target rows set apart, eighteen further rows, a list of corrections of the seed rows, one claim of the builder with a script. Not audited yet |
| 272 | K-18 | auditor, first | `2026-12-13-K-18-auditor-1.md` | fail: two major defects (one verdict rests on an abstract where the issue asks for the full text; one row marked corrected where the sheets support only not determined), thirteen minor; the doubling factors recomputed and right |
| 273 | K-11 | auditor, first | `2026-12-13-K-11-auditor-1.md` | fail: five major defects (one paper not read in full as the issue asks, and a nearer printed case for the lemma of N29 sits in its unread section; open journal versions not read; one open book chapter missed that bears on the exact value for threshold 2; one model misquoted), thirteen minor. For the protocol of N27 the auditor's own search found no source |
| 274 | M-10 | auditor, first | `2026-12-13-M-10-auditor-1.md` | fail: three major defects (the best proved bound for the target understated; one row copies a gap and a local witness onto forms for other problems; one step called not recorded that a proved lemma gives), eighteen minor; the builder's own claim confirmed step by step and by independent code |
| 275 | K-12 | builder, first run (on a run branch) | `2026-12-13-K-12-builder-1.md` | handed in as `2026-12-13-K-12-builder-1.md`, merged from its run branch: Theorem 27 claimed as stated, with the size corollary and general $n$; one definition of N26 corrected; three holes in the proof of Lemma 26.1 filled; the protocol-to-formula step proved in the note, its source owed by K-01. Not audited yet |
| 276 | K-18 | scout, second run (the scout of run 269) | `2026-12-13-K-18-scout-2.md` | handed in as `2026-12-13-K-18-scout-2.md`: all fifteen defects reported fixed, none disputed; one row added. Not audited yet |
| 277 | M-10 | builder, second run (the builder of run 271; on a run branch) | `2026-12-13-M-10-builder-2.md` | handed in as `2026-12-13-M-10-builder-2.md`, merged from its run branch: all twenty-one defects reported fixed, none disputed; the rows the audit had not checked gone through by the builder, three more of them corrected. Not audited yet |
| 278 | K-11 | scout, second run (the scout of run 268) | `2026-12-13-K-11-scout-2.md` | handed in as `2026-12-13-K-11-scout-2.md`: all eighteen defects reported fixed, one of them in part (three later versions are open by licence but answer a script with a bot check); one paper now read in full, its nearest passage set beside N29 term by term. Not audited yet |
| 279 | K-12 | auditor, first | `2026-12-13-K-12-auditor-1.md` | pass: the theorem, the protocol-to-formula lemma, the general-$n$ theorem and the size corollary confirmed, the protocol played in independent code on real inputs, the probabilities recomputed exactly; eight minor defects |
| 280 | K-18 | auditor, second (the auditor of run 272; the diff) | `2026-12-13-K-18-auditor-2.md` | pass (a diff read): all fifteen defects fixed, each checked in the source or sheet; the added row holds; three new minor defects |
| 281 | K-15 | auditor, first | `2026-12-13-K-15-auditor-1.md` | pass: every builder script rerun, every exact cell of part (ii) reproduced by independent code, all 32 formulas verified, the reading of the given script confirmed line by line; five minor defects |
| 282 | M-10 | auditor, second (the auditor of run 274; the diff) | `2026-12-13-M-10-auditor-2.md` | pass (a diff read): all twenty-one defects fixed; the chain for the best proved bound rests on statements ruled proved, checked with independent code; the sixteen rows left unchecked before now checked; eight new minor defects |
| 283 | K-11 | auditor, second (the auditor of run 273; the diff) | `2026-12-13-K-11-auditor-2.md` | fail (a diff read): all five major defects of the first audit fixed, twelve of thirteen minor; one new major (a second passage of the same paper, which the audit holds nearer to the lemma of N29 than the one the sheet calls nearest), seven minor |
| 284 | R-01 | builder, second run (the builder of run 262; on a run branch) | `2026-12-13-R-01-builder-2.md` | handed in as `2026-12-13-R-01-builder-2.md`, merged from its run branch: all twenty-seven defects reported fixed, none disputed; one lemma restated and reproved under the second cost convention; two rows now "not determined"; further places changed in a search of the whole note. Not audited yet |
| 285 | K-12 | builder, repair of the minor defects (the builder of run 275; on a run branch) | `2026-12-13-K-12-builder-2.md` | handed in as `2026-12-13-K-12-builder-2.md`, merged from its run branch: all eight minor defects repaired; eight further steps closed with proofs or exact checks; no numbered statement changed |
| 286 | K-12 | blind referee | `2026-12-13-K-12-referee-1.md` | minor revision (blind referee): every numbered statement true and proved; no counterexample; the bound reached and never exceeded in an independent implementation; five minor gaps |
| 287 | K-11 | scout, third run (the scout of run 268), by the ruling | `2026-12-13-K-11-scout-3.md` | handed in as `2026-12-13-K-11-scout-3.md`: the eight defects reported fixed; the second passage and the source it credits recorded with a term-by-term table; no ranking left. Not audited yet |
| 288 | K-11 | auditor, third (the auditor of run 273; the diff, no search) | `2026-12-13-K-11-auditor-3.md` | pass (a diff read, no search of its own, by the ruling): the eight defects fixed, each checked on page images or in the author copies; no ranking left; six new minor defects |
| 289 | R-01 | auditor, second (the diff and the whole note) | `2026-12-13-R-01-auditor-2.md` | fail: the repaired lemma confirmed step by step and by an exhaustive computation; five of six major and nineteen minor defects of the first audit fixed; two major defects of one kind (a row classed where the quoted files do not carry the classing), nine minor |
| 290 | K-14 | builder, first run (on a run branch) | `2026-12-13-K-14-builder-1.md` | handed in as `2026-12-13-K-14-builder-1.md`, at 19:58 by its clock; merged from its run branch by the chair after the crash of the machine: every numbered statement derived, one script with its log; corrections to seeds N29, N30 and N34 are claimed, and decisions on three printed passages that are the builder's readings. Not audited yet |
| 291 | K-06 | builder, first run (on a run branch) | `2026-12-13-K-06-builder-1.md` | handed in as `2026-12-13-K-06-builder-1.md`, merged from its run branch: the six parts in four pages, an annex with file, place and status for every statement, a proposal marked as the builder's. Not audited yet |
| 292 | K-15 | builder, second run (on a run branch) | `2026-12-13-K-15-builder-2.md` | cut by the crash of the machine at about 19:58: seven files in progress saved by the chair on the run branch (commit 228f888); no note, no hand-in. Continued by a fresh builder as run 295 |
| 293 | R-01 | builder, third run (the builder of run 284; on a run branch), by the ruling | `2026-12-13-R-01-builder-3.md` | cut by the crash of the machine at about 19:58: the note in progress saved by the chair on the run branch (commit cdd06a0), with changes for A1, A2, B4, B5, B8 and B9 in the header, Section 0.1 and seven rows of the table; Sections 3 and 4 not reached; no hand-in. The builder of run 284 cannot be resumed. Continued by a fresh builder as run 296 |
| 294 | K-06 | auditor, first | `2026-12-13-K-06-auditor-1.md` | cut by the crash of the machine at about 19:58: a stub of the hand-in saved by the chair on `team/k` (commit 296b7e1); it lists what was read and holds no verdict and no defect. The audit is made anew by a fresh auditor as run 298 |
| 295 | K-15 | builder, second run continued (a fresh builder, on the run branch of run 292) | `2026-12-13-K-15-builder-2.md` | handed in as `2026-12-13-K-15-builder-2.md`, at 20:46; merged from its run branch: every cell of the table of claim 4 of N39 settled and in agreement with the seed, except two: for parity of 9 bits only 7 or 8 is established where the seed says 7, and for the square of the majority of three the value 4 is excluded, so that 5 or 6 remains; the depth of parity of 5 bits is 6 by a complete search; the files of the cut attempt taken over, read and rerun, two long logs excepted. Not audited yet |
| 296 | R-01 | builder, third run continued (a fresh builder, on the run branch of run 293), by the ruling | `2026-12-13-R-01-builder-3.md` | handed in as `2026-12-13-R-01-builder-3.md`, at 20:31; merged from its run branch: A1, A2 and B1 to B9 reported fixed, none disputed; Sections 3 and 4 rewritten under item 2 of the ruling, so that no row keeps a named wall or a 'fits'; both readings of 'circuits' carried through every row; a list 'recorded, no row'; of the twelve changes of the cut attempt five kept and seven corrected. Not audited yet |
| 297 | K-14 | auditor, first | `2026-12-13-K-14-auditor-1.md` | fail: three major defects (one claim of N34 under iteration applies the theorem for monotone kernels with a cost taken from the general game, an unmarked gap; the decision that one printed passage is the same device rests on a step that fails and on a page that was not read; the reason given for one 'no' on another printed theorem is false), eighteen minor. The lemmas, the corollary, the theorem for monotone kernels with its constants, the theorem for kernels that are not monotone and the proposition on random families confirmed step by step, every constant recomputed by independent code, the builder's script rerun to an identical log, by the auditor |
| 298 | K-06 | auditor, first, made anew (a fresh auditor) | `2026-12-13-K-06-auditor-1.md` | fail: six major defects (part 6 claims a proved locality answer for the oracle-gate form, where the proved corollary covers only the composition form; five further groups of facts in part 6 that parts 1 to 5 do not carry, three of them stronger than or contrary to their files; two target rows of the ledger left out of the body), nineteen minor. Parts 1 to 5 and 7 match their files with no status above its ruling, the builder's three derivations check, the page count reruns to four pages, by the auditor |
| 299 | K-22 | scout | `2026-12-13-K-22-scout-1.md` | handed in as `2026-12-13-K-22-scout-1.md`, at 20:47: status claimed sourced, at the depths the sheet states: the first preprint read in full in its TeX files and its PDF of 21 pages, the companion on pp. 1 to 9 of 86, the Lean files as text; nothing built or run. The hand-in says: the repository, the commit and every named file exist as the draft says, in one version; no DOI and no arXiv number found after the searches listed; thirteen numbered statements; the price theorem of the companion differs from its quotation in nine listed points; several sentences of seed N41 corrected and two not found. Not audited yet |
| 300 | R-01 | auditor, third (a fresh auditor: the auditor of run 289 was lost in the crash; the diff, no search) | `2026-12-13-R-01-auditor-3.md` | cut when the chair's session ended at about 20:48 (the second crash of the machine): the hand-in in progress saved by the chair on `team/r` (commit d3d62f4), with two major defects written down (C1, C2), no verdict, the minor defects not begun. The auditor cannot be resumed. The audit is made anew by a fresh auditor as run 301 |
| 301 | R-01 | auditor, third, made anew (a fresh auditor; run 300 was cut; the diff, no search) | `2026-12-13-R-01-auditor-3.md` | fail: every defect of the second audit fixed at the place named, the four lemmas unchanged, the script rerun to an identical log; three major defects (a claim of completeness in a cell that the third run did not change; one row excluded as a whole where its cells class only one of its two bounds; a sentence about the whole table that one cell contradicts), seven minor. One major defect comes from the cut draft of run 300 and was confirmed by the auditor's own check; the draft's other point the auditor had found independently |
| 302 | K-06 | builder, second run (a fresh builder, on a run branch): the defects of run 298 | `2026-12-13-K-06-builder-2.md` | handed in as `2026-12-13-K-06-builder-2.md`, at 23:05; merged from its run branch: the six major and nineteen minor defects reported addressed, none disputed; every fact of part 6 now stated in parts 1 to 5 at the strength of its file, by the builder; two rows of the ledger added to part 3; the recommended form kept, with one more reason against it; the body brought back to four pages by cutting prose and moving two lists to an annex. Not audited yet |
| 303 | K-14 | builder, second run (a fresh builder, on a run branch): the defects of run 297 | `2026-12-13-K-14-builder-2.md` | handed in as `2026-12-13-K-14-builder-2.md`, merged from its run branch: the three major and eighteen minor defects reported fixed, none disputed; claim 4 of N34 split into a statement for one level and a statement under iteration with the cost of the monotone game, the rest a marked gap; the section on printed passages redone on page images, with the decisions on two passages changed; five statements added; the script extended and rerun. Not audited yet |
| 304 | K-22 | auditor, first | `2026-12-13-K-22-auditor-1.md` | fail: one major defect (the sheet lists a difference between the Lean definitions and the survey's that the survey does not have: there the degree bound is a standing condition), sixteen minor. The thirteen numbered statements with hypotheses and pages, the price theorem of the companion with the nine differences, every row of the manifest, the commit and the path histories, the registry searches rerun and the Lean names by a text search confirmed, some by sample, by the auditor |
| 305 | K-14 | auditor, second (a fresh auditor; the diff and the new statements) | `2026-12-13-K-14-auditor-2.md` | fail: two of the three major defects and the eighteen minor ones of the first audit fixed, the third in part; three new major defects, all in the section on what is in print (the stated meaning of 'implies' is not the one used, and one answer rests on a lemma other than the one it names; a proposition rests on a printed lemma that the auditor finds false as printed, by a small counterexample of its own; a quotation is cut at the point on which a reading depends), six minor. The new and changed statements outside that section confirmed by step-by-step reading and by independent code; the builder's script rerun to an identical log |
| 306 | R-01 | builder, fourth run (a fresh builder, on a run branch), by ruling 2: the ten defects of run 301 | `2026-12-13-R-01-builder-4.md` | handed in as `2026-12-13-R-01-builder-4.md`, at 23:18; merged from its run branch: the ten defects reported fixed, none disputed; row 11 split by bound; the counting bound for formulas entered and left not determined; the question on the function of each oracle gate carried as two marked readings; a list of the sentences about the whole table, each made a list of rows or dropped; the four lemmas unchanged, the script rerun to an identical log. Not audited yet |
| 307 | K-27 | scout, short run (what is in print for N47 to N49, before the builder) | `2026-12-13-K-27-scout-1.md` | handed in as `2026-12-13-K-27-scout-1.md`, at 23:20: status claimed sourced at the depth 'sections' for the printed statements recorded, and a search record, open at the end, for every row 'no source found'; all six items worked, none at full depth; no source read in full. The hand-in says: no printed statement found is the same as a claim of the seeds; nearest passages are recorded for each item, among them the carry-save adders that the seed names from memory. Not audited yet |
| 308 | K-06 | auditor, second (a fresh auditor; the diff and the rearranged body, with the page count rerun) | `2026-12-13-K-06-auditor-2.md` | fail: five of the six major defects of the first audit fixed, the sixth back in a new form; three new major defects (a sentence that says of a list of composition theorems what its file says of a shorter list, and a reason against that is stronger than its file; a cell of the table of part 6 whose status word stands above its file; a proved statement that the ledger names for the composition form left out), eleven minor. The page count rerun by the auditor: four pages, less than one line to spare |
| 309 | K-14 | builder, third run (the builder of run 303, on a run branch), by ruling 1: section 5 and six minor defects | `2026-12-13-K-14-builder-3.md` | handed in as `2026-12-13-K-14-builder-3.md`, at 23:24; merged from its run branch: N1 to N3 and n1 to n6 reported fixed, none disputed; section 5 rewritten to the rule of the ruling, with no relation word left, by the builder; one proposition withdrawn after the builder's own check of the audit's counterexample on the page images, with one sentence that records the check; no numbered statement outside section 5 changed, by the builder. Not audited yet |
| 310 | R-01 | auditor, fourth (the auditor of run 301; the diff, no search), by ruling 2 | `2026-12-13-R-01-auditor-4.md` | fail: the ten defects of the third audit fixed, the four lemmas unchanged, the script rerun to an identical log; three new major defects (two rows read 'not determined' under the new readings where their own naturalness cells exclude them; a list of the survival statements of the table that leaves out two rows; the locality of one row treated as settled under one of two readings), seven minor. By the auditor: two of the major defects are in Sections 3 and 4, the third in Section 0.1; Section 2 has no defect and Section 1 minor ones only |
| 311 | K-14 | auditor, third (the auditor of run 305; the diff, no search), by ruling 1 | `2026-12-13-K-14-auditor-3.md` | fail: none of the nine defects of the second audit still open; one new major defect (a row of a table in section 5 rests on two bullets of a printed page that the section does not quote, against the rule of the ruling; the auditor finds the row true of the page), seven minor. The one proposition of section 5 confirmed; the withdrawn proposition gone from every place; no numbered statement outside section 5 changed; the script rerun to its log |
| 312 | K-06 | builder, third run (the builder of run 302, on a run branch), by ruling 1: three major defects and the minor ones of run 308 | `2026-12-14-K-06-builder-3.md` | handed in as `2026-12-14-K-06-builder-3.md`, at 02:49; merged from its run branch: the three major defects and ten minor ones reported fixed, none disputed; the proved per-level statement of the composition form added to part 3; the table of tests and the section on the work of 13 Dec moved to annexes; the body at four pages by the builder's count; the recommended form unchanged. Not audited yet |
| 313 | R-01a | builder (the builder of run 306, on a run branch), by ruling 3 on R-01: the move of the reading columns to a draft for R-04, and the defects of run 310 that fall in what stays | `2026-12-14-R-01a-builder-1.md` | handed in as `2026-12-14-R-01a-builder-1.md`, at 02:42; merged from its run branch: Sections 3 and 4 and the reading rules that only they used moved to `notes/r/R-04-reading-columns-draft.md`, word for word by the builder's check script; in what stays, three defects of the fourth audit reported fixed and the class words taken out of the cells; seven defects went with the draft, named in its head; the lemmas unchanged, the script rerun to its log. Not audited yet |
| 314 | K-14 | builder, fourth run (the builder of runs 303 and 309, on a run branch), by ruling 2: one major and seven minor defects of run 311, in section 5 | `2026-12-14-K-14-builder-4.md` | handed in as `2026-12-14-K-14-builder-4.md`, at 02:38; merged from its run branch: the one major and seven minor defects reported fixed, none disputed; the printed words on which each row of section 5 rests are quoted, by the builder; no row dropped, one remark inside a row cut; no numbered statement changed, the script unchanged. Not audited yet |
| 315 | K-14 | blind referee (a fresh auditor, no sight of the audits; sections 1 to 4 and 6 to 9 and Proposition 5.2, from a frozen copy at commit 2b08900), by ruling 2 | `2026-12-14-K-14-referee-1.md` | minor revision (blind referee, from a frozen copy at commit 2b08900): every numbered statement of sections 1 to 4 and 6 to 9 and Proposition 5.2 true and proved, each proof read line by line, the central lemmas and the two theorems checked by an implementation of its own; one unnumbered sentence of section 2 false under the note's own definitions, with a counterexample; six slips that change no numbered statement; the marked gap marked wherever it is stated, nothing rests on it |
| 316 | K-14 | auditor, fourth (the auditor of runs 305 and 311; the diff, no search), by ruling 2 | `2026-12-14-K-14-auditor-4.md` | pass (a diff read, no search of its own): the one major and seven minor defects of the third audit fixed, each checked in the note and on the page; every added quotation matches its page word for word; every row of the tables of section 5 rests on quoted words and is true of them; nothing new; no numbered statement outside section 5 changed; two new minor defects |
| 317 | K-22 | scout, second run (a fresh scout): the defects of run 304, and the github tag of rule 5 | `2026-12-14-K-22-scout-2.md` | running |
| 318 | R-01a | auditor (the auditor of runs 301 and 310): what stays after the split, by ruling 3 | `2026-12-14-R-01a-auditor-1.md` | fail: the move word for word, checked by the auditor itself; the lemmas, the list 'recorded, no row' and both scripts unchanged; of the defects of the fourth audit that fall in what stays, three fixed and one in part; two new major defects (two cells that give the note's own verdict or name a stop in the note's own word: the rule that a cell does not class was applied to one column only), eight minor |
| 319 | K-14 | builder, repair run after the referee (the builder of runs 303, 309 and 314, on a run branch): the points of the referee's report and two minor defects of run 316 | `2026-12-14-K-14-builder-5.md` | handed in as `2026-12-14-K-14-builder-5.md`, at 02:53; merged from its run branch: the referee's counterexample confirmed by the builder's own check; the false sentence replaced by a true one for the measure of one named player and a proved bound for the minimum over both; the slips and the two minor defects of the fourth audit fixed; the wording of one numbered item narrowed, its proof unchanged; one check added to the script. Not read by the referee yet |
| 320 | K-06 | auditor, third (the auditor of run 308; the diff, no search, with the page count rerun), by ruling 1 | `2026-12-14-K-06-auditor-3.md` | fail (a diff read): two of the three major defects and ten minor ones of the second audit fixed, the third major in one half; one new major defect (the sentence on what the composition theorems give says of a list what its file says of a shorter list, and the file derives a gain from one lemma of the longer list), four minor. Four pages, reproduced; part 6 holds what section 6.2 asks, and nothing was cut, by the auditor |
| 321 | K-14 | blind referee, second reading (the referee of run 315): the revision, from a second frozen copy at commit ea0fa84 with its diff | `2026-12-14-K-14-referee-2.md` | running |
| 322 | R-01a | builder, second run (the builder of runs 306 and 313, on a run branch): the defects of run 318 | `2026-12-14-R-01a-builder-2.md` | running |
