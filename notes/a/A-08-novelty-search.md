# A-08. Novelty search for the result of A-04

Scout note, 7 Dec 2026. Third run. It follows the failed first audit
(`ledger/2026-12-07-A-08-auditor-1.md`) and the passed second audit
(`ledger/2026-12-07-A-08-auditor-2.md`). A fourth run (§10, not yet audited) adds the
dissertations of Schalthöfer and Pakusa and the journal version of PSS.

**Status.** **Sourced** for what the opened sources say, with the read depth given for
each. The arguments marked "derived" are mine and are not audited. The search is a
search, not a proof of absence. Rule 6 applies: no sentence below says that anything is
new.

**Scope of the repository's result, by the chair's ruling.**
- **Convention.** The result of A-04 is claimed for one convention of the CFI graph
  only: the convention of `STATE.md` E1. The input is uncoloured, it is the bare graph,
  there is **no edge between the two atoms $e^0,e^1$ of a pair**, and $n\ge3$. This is
  the scope given in `notes/a/A-04-hypercube-dp.md` (working tree, lines 32–33).
- **The literature's convention is the other one.**
  - Pago's CFI graphs contain the edge $\{e_0,e_1\}$ for every base edge. Dissertation
    §5.1, p. 90: "we connect $e_0$ and $e_1$ to ensure that no automorphism of $G^S$ can
    tear apart the edge-gadgets". The same sentence is in 2302.05426, p. 8.
  - The open question of Section 2 is posed for these structures $(H^S_n)$.
  - (Fourth run, §10.7.) This holds for the hypercube question only. PSS (TOCL 2018, §3)
    and Schalthöfer (dissertation, §5.1) use the convention of E1, without the edge. Their
    theorem for unordered base graphs and their statements that the general case is open
    are for that convention.
- **Consequence.** The repository's result does not yet cover statement (s1) as the
  literature poses it.
- **A-10.** A separate issue will treat the other convention.

**Method.** Local text was extracted page by page with Ghostscript (`txtwrite`). Pages
are PDF pages unless "printed" is said. For the dissertation, the 2023 arXiv paper and
the 2016 LIPIcs paper, printed and PDF numbers coincide. For the SIGLOG issue,
printed = PDF − 3.

## 1. The statements searched for

- **(s1)** The CFI query over hypercubes, as unordered structures, is definable in
  choiceless polynomial time (with or without counting).
  - This is the literature's statement, for Pago's structures $(H^S_n)$, which have the
    $e_0e_1$ edge.
  - The repository's result (A-04, convention E1, no $e^0e^1$ edge) does not yet cover
    it (see the scope paragraph above).
- **(s2)** Its negation, or a conjecture or belief that it fails, or its statement as an
  open problem.
- **(s3)** The construction: dynamic programming over subcubes; the boundary of a subcube
  split into blocks of parallel edges; for each block two objects that stand for its two
  parities, built without an order as unions over all split directions; halves joined by
  an equality test on the shared block.
- **(s4)** More generally:
  - a symmetric polynomial-size representation of the parity of unlabelled bits indexed
    by the vertices of a cube, or by another structure with a symmetric recursive
    decomposition;
  - algorithms for the CFI query outside the classes for which lower bounds are known.

## 2. What the literature says about hypercubes and this query

Short quotations are copied from the extracted text, with spacing restored.

### 2.1 Pago, CSL 2021: arXiv 2401.07147 (doi 10.4230/LIPIcs.CSL.2021.33)

**Identifier.** The arXiv API gives the title "Choiceless Computation and Symmetry:
Limitations of Definability", sole author Benedikt Pago, posted 2024-01-13, with the
comment "Appeared at CSL 2021". This matches the citation.

**Read.** Pp. 1–6 and p. 26 (references) in full text. Proofs (Sections 4–6) not read.

- **Theorem 2 (p. 4).** Fix, for each $n$, an ordered partition of $\{0,1\}^n$ whose
  parts have size $O(n)$. Then the orbits of these partitions under $\mathrm{Aut}(H_n)$
  grow super-polynomially in $2^n$.
- **Corollary 3 (p. 4).** No CPT program computes, in every hypercube, a total preorder
  with classes of size $O(\log|H_n|)$. This holds for any h.f. set representing such a
  preorder.
- **Abstract, p. 1.** "CFI on unordered hypercubes is a PTIME-problem which provably
  cannot be tackled with the state-of-the-art choiceless algorithmic techniques."
- **P. 2.** "if CFI on unordered structures is solvable in CPT, entirely new choiceless
  algorithmic techniques are needed to show this."
- **P. 6.** "Our lower bound is a first piece of evidence that the CFI problem on
  hypercubes is hard (and maybe even unsolvable) for CPT and we believe that it deserves
  further investigation."

### 2.2 Pago 2021: arXiv 2107.03778, withdrawn

**Identifier and withdrawal.** The arXiv listing page (`arxiv.org/abs/2107.03778`, read
7 Dec 2026) gives the following.
- "This paper has been withdrawn by Benedikt Pago."
- Title: "Choiceless Polynomial Time, Symmetric Circuits and Cai-Fürer-Immerman Graphs".
- Submission history:
  - "[v1] Thu, 8 Jul 2021 11:41:02 UTC (50 KB)";
  - "[v2] Wed, 8 Feb 2023 16:05:18 UTC (1 KB) (withdrawn)".
- Comments field: "replaced with a substantially improved and augmented version". This is
  the only stated reason. The listing does not name the replacement.
- License: "No license for this version due to withdrawn".
- `arxiv.org/pdf/2107.03778v2` returns HTTP 404.

arXiv 2302.05426 v1 was posted on the same day, at 16:02:39 UTC (arXiv API). That it is
the replacement is my inference from the date and the content (2.3), not a statement of
the listing.

The first run of this note called v2 "a replacement, not a withdrawal". That was wrong;
A-04 part 6 was right. The local copy of v1 is
`sources/pdf/Pago-2021-CPT-symmetric-circuits-CFI-arXiv2107.03778v1.pdf`.

**Read (v1).** Pp. 1–3, p. 11 (Definition 3.7), p. 12, pp. 15–17, p. 22, p. 24 and
p. 32 in full text. Sections 6–7 not read beyond the statements.

**What v1 contains.**
- **Definition 3.7 (p. 11), smooth sets.** For every $x\in\mathrm{tc}(\mu)$,
  $\mathrm{Stab}_E(x)\neq\mathbb F_2^E$. Moreover, for every $x\in\mathrm{tc}(\mu)$ and
  every connected component $y$ of $x$:
  1. the flip orbit of $y$ has size 2;
  2. if $z\in y$ and $\rho_F$ moves an even number of the components of $z$, then
     $\rho_F(z)\in y$.
- **Theorem 5.3 (p. 16), lower-bound direction.** It is stated under three assumptions.
  The first is that Theorem 5.1 holds for non-smooth sets, or that every CPT program for
  the query has an equivalent one that activates only smooth sets.
- **Theorem 5.4 (p. 16), upper-bound direction.** CPT decides the parity on inputs
  $(G^S,C)$, where $C$ is an XOR circuit over the vertices with:
  - root $\bigoplus_{v}X_v$;
  - fan-in dimension $O(\log|G^S|)$;
  - $C$ a tree;
  - path rank $O(\log|G^S|)$.

  The text adds that the theorem applies when such a circuit is CPT-definable.
  Corollary 5.5 (p. 17) states the case of hierarchically partitioned polylogarithmic
  classes. Theorem 5.6 (p. 17) states linear systems of logarithmic rank.
- **Hypercubes in v1.**
  - P. 12: "over interesting graph classes (e.g. hypercubes), objects with large
    support also have large CFI-support."
  - P. 32, open question (1): "Is there a graph class (e.g. hypercubes?) where we can
    prove super-polynomial lower bounds on the orbit-size of circuits satisfying the
    properties from Theorem 5.3?"

**What survives in the author's later work** (searched in the full texts of
arXiv 2302.05426 and of the dissertation).
- **The lower-bound direction survives, in changed form.**
  - Smooth sets are replaced by CFI-symmetric sets: 2302.05426, Definition 17, p. 15;
    Theorem 21 (translation into XOR circuits, proof p. 20); Theorem 31; Theorem 67
    (p. 46).
  - In the dissertation: Definition 8.2.2 (p. 147), Theorem 8.5.2 (cited p. 187),
    Theorem 8.6.2 (p. 187).
  - The word "smooth" occurs in neither text.
- **The upper-bound direction does not appear.** The strings "path rank", "path-rank",
  "logarithmic rank" and "hierarchical" occur in neither text.
- **The dissertation's survey of positive results.** Section 6.1 (pp. 99–105, table of
  contents p. 8) covers ordered, preordered and large-degree base graphs. Polylogarithmic
  preorders occur only on pp. 136–137, as a possible future *lower* bound for preorders.
- **Citations of v1.**
  - The dissertation does not cite v1: its title does not occur anywhere in the
    extracted text of the dissertation.
  - Lichter and Schweitzer (2205.14003v3, ref. [28], p. 78) cite v1 only for the
    automorphism structure of unordered CFI graphs (p. 73).

**Consequence.** Theorem 5.4 is in a preprint withdrawn by its author. It is not restated
in the later works opened here. It is not used below as an established result or as the
nearest source.

### 2.3 Pago 2023: arXiv 2302.05426v1; MFCS 2023, doi 10.4230/LIPIcs.MFCS.2023.73

**Identifier.** Title "Lower bounds for Choiceless Polynomial Time via Symmetric
XOR-circuits", Benedikt Pago, posted 2023-02-08, v1 only (arXiv API). OpenAlex also lists
an RWTH record, doi 10.18154/rwth-2023-03543; I did not open it.

**Read.** Pp. 1–4, 11, 15, 20, 46–48 and 59–61 of arXiv v1 in full text. MFCS version:
pp. 2, 3 and 12. Proofs not read.

- **P. 2.** "we come close to showing that the CFI-query over unordered hypercubes is
  undefinable by any CPT-algorithm from the general class we are considering." The MFCS
  version, p. 3, has the same sentence.
- **P. 3.** The class "contains all the currently known ones".
- **P. 4.** It is open whether the symmetric-basis class is larger, "but it could also be
  that every CPT-algorithm for the CFI-query is equivalent to a CFI-symmetric one".
- **Definition 9 (p. 11).** $\mu_n$ is super-symmetric if its orbit under all edge flips
  is at most $\mathrm{poly}(|G^S_n|)$.
- **Theorem 67 (p. 46).** If a super-symmetric and CFI-symmetric CPT program decides the
  query on all hypercube CFI structures, then XOR circuits over $H_n$ exist with:
  - size and orbit polynomial in $2^n$;
  - sensitivity to $\Omega(2^n/n^{1.5})$ edges;
  - fan-in dimension $O(n)$.
- **Pp. 47–48.**
  - Tree-like circuits: "we do not have a proof that tree-like circuits with the required
    orbit size do not exist, but we suspect that trees are not symmetric enough."
  - The halved-hypercube circuit has orbit 1, but every input reaches the root an even
    number of times.
- **Pp. 59–61.**
  - "progress towards showing that no CFI-symmetric CPT-algorithm defines the CFI-query
    over unordered hypercubes".
  - On tree-like circuits: "We hope the answer will turn out to be negative."

### 2.4 Pago, dissertation, "Limitations of choiceless computation", RWTH Aachen 2023

**Identifier.** doi 10.18154/RWTH-2023-08153, resolved through the DataCite API on 7 Dec
2026:
- title "Limitations of choiceless computation";
- creator "Pago, Benedikt Thomas";
- year 2023;
- landing page `publications.rwth-aachen.de/record/964180`.

The title page of the copy used (`logic.rwth-aachen.de/pub/pago/diss.pdf`, local
`sources/pdf/Pago-PhD-thesis-RWTH-diss-logic.rwth-aachen.de.pdf`, 257 pages) gives the
same title and author. It also gives oral examination 12 July 2023, referees Grädel and
Dawar. That the RWTH record serves the same file was not checked: the record page
returned a bot check, which I did not pass.

**Read.** Pp. 3, 8, 21–25, 28–29, 96–97, 113, 136–137, 143, 147–149, 187–188 and
210–212 in full text. Chapters 7–9 proofs not read.

- **Open.**
  - P. 3 (abstract): "However, the general unordered case remains open."
  - P. 113: "on CFI-structures over hypercubes, the status of the CFI-query is open and
    the failure of the preorder-based algorithm on unordered hypercube CFI-graphs can be
    taken as an indication that these instances are hard for CPT."
- **Conjecture of hardness, not restricted to a class of algorithms.**
  - P. 97 (Section 5.3, last sentence): "We will get back to hypercube CFI-structures in
    Chapter 7 and in more detail in Chapter 9; based on our results, we conjecture that
    the CFI-query on the structures $(H^S_n)_{n\in\mathbb N}$ is a particularly hard
    problem for CPT."
  - Note on wording: the conjecture says "particularly hard problem for CPT". It does not
    say "not CPT-definable".
- **Conjecture of non-definability, restricted to CFI-symmetric algorithms.**
  - P. 25: "we cannot definitely say at the moment that the CFI-query over hypercubes is
    not definable by a CFI-symmetric algorithm. However, we conjecture that this is the
    case".
- **Candidate.**
  - P. 22: Chapter 7 "establishes the CFI-query over unordered n-dimensional hypercubes
    as a potential candidate problem that might not be CPT-definable."
  - P. 28: hypercube CFI graphs, "which we suggest as a candidate for separating CPT from
    Ptime".
- **Origin of the example.** P. 29 (acknowledgements): the idea to study CFI graphs over
  hypercubes "as a hard example for CPT" is credited to Wied Pakusa.
- **Definitions.**
  - Definition 8.1.3 (p. 143): super-symmetric means orbit under all flips at most
    $\mathrm{poly}(|G^S|)$.
  - Definition 8.2.4 (p. 148): a program is CFI-symmetric if it activates a CFI-symmetric
    $\mu$ "(and this set $\mu$ is necessary for deciding the CFI-query)". The text calls
    this clause "not very precise".
- **Speculation, p. 149.** "we speculate that CFI-symmetry is no true restriction, i.e.
  that the class of 'super-symmetric CFI-algorithms' is a subclass of the CFI-symmetric
  ones."
- **Pp. 187, 211–212.** Belief that circuit lower bounds are a viable route. Tree-like
  circuits with orbit above one are left open.

### 2.5 Dawar and Pago, SIGLOG News 11(2), April 2024 (doi 10.1145/3665453.3665459)

**Copy.** The open copy is the full issue on `siglog.org`, saved as
`sources/pdf/SIGLOG-News-11-2-April-2024-issue-with-Dawar-Pago-logic-for-P.pdf`. The
title, authors and affiliations are on PDF p. 38.

**Read.** Printed pp. 52–56 (PDF pp. 55–59) in full text. The rest of the survey was not
read.

- **Printed p. 52, Theorem 6.3.** CPT defines the CFI query over base graphs that are
  linearly ordered, preordered with classes of size $O(\log|V|)$, or "contain a vertex of
  degree $\Omega(|V|)$". The text continues: "pushing this idea beyond the base graphs
  mentioned in the above theorem, in particular to completely unordered ones, seems
  challenging."
- **Printed p. 54.** "this result establishes the CFI query over unordered hypercubes as
  an instance that beats the current techniques. Whether it beats CPT as a whole is
  unknown so far."
- **Printed p. 55.** The circuit route rules out CPT sentences "at least not using a
  'parity-tracking' h.f. set, which is the only technique known so far".
- **Printed p. 56, Section 7.** "For CPT, progress on size lower bounds for certain
  symmetric circuits (or circuit-like structures), particularly over the automorphism
  group of hypercubes, would be highly useful towards a separation from P."

### 2.6 Pago, ESSLLI 2025 slides

**Read.** Lectures 1–5 in full text. Lectures 1 and 5 are saved in `sources/pdf/`.
Lectures 1–4 do not mention hypercubes.

Lecture 5, "Choiceless Polynomial Time":
- **Slide 19 (PDF p. 48).** A table of the cases for which the CFI query is definable:
  ordered (DRR 2008); preordered with log classes and linear degree (PSS 2018). The last
  row reads "General unordered base graphs ?".
- **Slide 25 (PDF pp. 70–74).** "But: It seems plausible that CPT cannot distinguish
  unordered CFI graphs, e.g. over n-dimensional hypercubes."

### 2.7 Pakusa, Schalthöfer, Selman, CSL 2016 (doi 10.4230/LIPIcs.CSL.2016.19)

**Read.** Pp. 19:1–19:11 in full text. P. 19:10 was read as a rendered image; a later
Ghostscript extraction of that page gives its text too (6018 bytes, with Definition 12
and Lemma 13). The first run's remark that its text layer is empty was wrong. Section 7
(sequence-like objects) and the appendix not read. The TOCL 2018 version (doi
10.1145/3154456) was opened in the fourth run: §10.4(a). Its Theorems 5.1 and 6.1 are
Theorems 1 and 15 here, with the same content.

- **Hypercubes.** No occurrence of "hypercube" or "cube".
- **Abstract.** "the CFI query over general graphs remains one of the few known examples
  for which CPT-definability is open."
- **Theorem 1 (p. 19:7).** Connected preordered base graphs with classes of size at most
  $\log|V|$.
- **Theorem 15 (p. 19:10).** Maximal degree $\ge|V|/k$, with sets of constant rank.
- The construction of these pages is compared with (s3) in Section 5, item 1.

### 2.8 Two 2026 deposits found by the audit

#### (a) Liston, Zenodo, November 2026

**Identifier.** "Choiceless polynomial time on graphs of maximum degree three:
finite-field linear algebra versus canonical towers".
- Author as given: "Matthew Liston".
- Concept DOI 10.5281/zenodo.24048226; version DOI 10.5281/zenodo.24048227.
- Issued 2026-11-07 (DataCite); record created 2026-11-08 (Zenodo API). Version 1,
  CC BY 4.0.

**Files.** `degree-three-cpt-v1.pdf` (local copy
`sources/pdf/Liston-2026-CPT-max-degree-three-towers.pdf`, same size, 823839 bytes) and
`degree-three-cpt-v1.zip`. I downloaded the zip into an isolated scratch folder and read
it as text. I ran none of its programs.

**Read.**
- PDF: pp. 1, 12, 30, 31 and 33 in full text; pp. 9 and 32 in part.
- Searched in the PDF text, the TeX source and every text file of the zip: "hypercube",
  "CFI quer", "subcube".

**Status as stated by the deposit (p. 1).** "The proofs in this deposit were produced by
AI models"; "There has been no human refereeing yet, and there is no machine-checked
formal proof."

**Every passage that bears on hypercubes or on this query.**
- **P. 30.** Pago's preorder theorem is restated: "CPT cannot compute preorders with
  logarithmically bounded classes on every hypercube [Pag21, Thm. 2, Cor. 3], a
  functional obstruction that the paper distinguishes from nondefinability of a Boolean
  query".
- **P. 33** (Section 9.3, the finite checks), on `checks/referees_0711_checks.py`: "The
  same program also checks, in a second part, small presentations for a different result
  of the program (the CFI query over hypercubes), which this paper does not use."
- **`README.txt` (in the zip).** Its "second part checks small presentations for a
  different result of the program (CFI over hypercubes), which the paper does not use."
- **The script itself** (`checks/referees_0711_checks.py`, in the zip).
  - Docstring, first line: "Claude's own spot checks of the two referee repairs (7 Nov).
    Independent code; the referees' programs were not run."
  - Docstring, item 1: "Tower referee, Section 8: …" (the tower record of this deposit).
  - Docstring, item 2: "Hypercube referee, Section 8.2: the small endpoint-matching CFI
    presentations (m = 0..3): even and odd parities give different uncoloured graphs for
    m <= 2, and for m = 3 configurations lie on 3 six-cycles, feet on 2."
  - The code builds the even and odd uncoloured CFI graphs over $Q_m$, $m=0,\dots,3$, in
    a presentation without an edge inside each pair. It counts sizes, connected
    components, and, for $m=3$, 6-cycles per vertex.
  - Recorded output (`referees_0711_out.txt`):
    - $m=1$: components $[2,4]$ against $[3,3]$;
    - $m=2$: $[12,12]$ against $[24]$;
    - $m=3$: $[80]$ against $[80]$, 32 six-cycles each, configuration vertices on 3 and
      "feet" on 2.
- **The rerun** (`checks/rerun-2026-11-07/`, in the zip).
  - `RERUN_LOG.txt`, lines 651–657: the script was rerun in a separate session. The
    hypercube part of the output is printed at line 656.
  - Line 657: "OK referees_0711_rerun_out.txt vs recorded referees_0711_out.txt",
    sha256 `55d3100f…`.
  - `referees_0711_rerun_out.txt` is byte-identical to `referees_0711_out.txt` (checked
    here with `cmp`).

**A passage on cubic graphs, not on hypercubes.** Remark 2.4 (3), in Section 2.6, PDF
p. 13 (TeX line 494): "The records leave open … whether CPT defines the ordinary CFI
query over unordered cubic base graphs, which Theorem 6 does not decide".
- "Cubic" means 3-regular base graphs here. The passage is not about hypercubes. It is
  listed only because it concerns the CFI query.
- The first and second runs placed it wrongly: a later Ghostscript extraction of p. 13
  gives the text.

**What the deposit shows about the standing of the hypercube result, as of its date.**
- **A written record existed.** The deposit names "a different result of the program
  (the CFI query over hypercubes)" (p. 33; README).
- **A referee report on it existed by 7 Nov 2026, and it contained a repair.**
  - The released script calls itself a spot check of "the two referee repairs (7 Nov)".
  - Its item 2 cites "Hypercube referee, Section 8.2".
  - So a referee report on a hypercube record, with at least a Section 8.2, existed by
    7 Nov 2026. A repair is attached to that section, and the script checks part of it
    for $m\le3$.
  - The verdict of that report is not given.
- **The kind of referee.**
  - The deposit does not say who refereed the hypercube record.
  - The only description of the program's referees is on p. 1, for the records of this
    deposit: "independent AI referees, OpenAI models run in sessions separate from the
    ones that produced the proofs".
  - Nothing in the deposit mentions a human referee for any record. P. 1: "There has been
    no human refereeing yet".
- **What is released of it.** Only the small check, its recorded output and the
  byte-identical rerun.
- So the result is not merely planned: a written and refereed record of it existed.

**What it still does not say.**
- It does not state the result.
- It does not say whether the result is a definability or a non-definability result.
  The small check compares even and odd graphs for $m\le3$; it does not show a
  direction, and none is guessed here.
- It does not say in which logic the result is.
- It does not say whether the result is proved, or what the referee concluded.
- It does not say whether the record will be released, or when.
- The record and the hypercube referee report are not in the deposit. Its file list
  contains two referee reports; neither is a hypercube report, and both mention
  hypercubes only in restating Pago's preorder theorem.
- **Convention.** The check's graphs have one pair of "feet" per endpoint of each cube
  edge (code lines 86–140). The feet with the same bit are joined across the edge, and
  there is no edge inside a pair.
  - This is neither Pago's convention (the $e_0e_1$ edge) nor exactly E1 (one pair per
    edge).
  - The deposit does not say for which convention the result itself is stated.

I found no other deposit or text of that result: the Zenodo searches in 3.1 return no
hypercube item of this author.

#### (b) OpenAI (organisation), Valency, 2026

**Identifier.** "Choiceless polynomial time with counting does not capture polynomial
time".
- Creator as given: "OpenAI" (organisational).
- doi 10.83295/w6f2-js7n, publisher Valency, issued 2026-10-06 (DataCite). The paper is
  dated "September 23, 2026" on p. 1.
- The open PDF is in the repository linked from the DOI record
  (`github.com/openai/math`, commit `adc7f12…`, file `paper.pdf`, 34 pages). It was read
  from there and not saved to `sources/pdf/`.
- Not refereed: the record type is "Preprint". The deposit (a) calls it "the recent
  OpenAI preprint", "none of them refereed by humans" (p. 1).

**Read.** Pp. 1–5 in full text. "hypercube", "CFI" and "Cai" searched in all pages.

**Claims.**
- **Theorem 1 (p. 3).** A query $Q$ (consistency of a linear system over $\mathbb F_3$,
  in a fixed vocabulary of eight binary relations) is decidable in polynomial time but
  not definable in "full choiceless polynomial time with counting".
- **Corollary 3 (p. 3).** $Q$ is definable in fixed-point logic with counting extended by
  solvability over $\mathbb F_3$, and by rank over $\mathbb F_3$.
- The witnesses are grid structures (Section 2).

**Hypercubes.** They occur once, on p. 4. Pago's theorem is restated: "no such program
constructs, on every hypercube with N vertices, a total preorder with classes of size
O(logN)". These are called "functional obstructions, not nondefinability of a Boolean
query". P. 4 also says that Pago's circuit "hypotheses differ, so that argument does not
establish nondefinability for the entire restricted algorithm class."

**The CFI query over hypercubes.** The paper says nothing about it.

### 2.9 Lichter and Schweitzer, CPT with witnessed symmetric choice

**Identifiers.** arXiv 2205.14003v3; LICS 2022, doi 10.1145/3531130.3533348; journal
version doi 10.1145/3648104 (2024, Semantic Scholar), not opened. The logic is CPT with
counting: Card is in the signature (p. 6).

**Read.** P. 1, pp. 6, 16–17, 73–74 and 78 in full text.

**The statements used.**
- **Definition 11 (p. 16).** $K$ has $L$-distinguishable $k$-orbits if one $L$-formula
  $\Phi(\iota,x,y)$, for every $A\in K$ and every tuple $\bar a$, defines a total preorder
  on $k$-tuples whose classes are the $k$-orbits of $(A,\bar a)$.
- **Lemma 14 (p. 17).** An $L$-definable complete invariant (Definition 12: a term
  $s(\iota)$ with $s(\bar a)=s(\bar b)$ iff $(A,\bar a)\cong(B,\bar b)$) gives
  $L$-distinguishable $k$-orbits for every $k$.
- **Lemma 63 (p. 73).** If the base graphs have CPT-distinguishable 2-orbits, then
  $\mathrm{CFI}(K)$ is ready for individualization in CPT.
- **Corollary 64 (p. 74).** "For every class of possibly colored base graphs K with
  CPT-distinguishable orbits, CPT+WSC defines the CFI-query."
- **Corollary 65 (p. 74).** An example class: a cycle of cliques. The paper does not
  name hypercubes.

**What it gives for hypercubes (derived here, not audited).**

*Claim.* For $n\ge3$, the class $\{Q_n\}$ has a CPT-definable complete invariant. So by
Lemma 14 it has CPT-distinguishable 2-orbits, and by Corollary 64, **CPT+WSC defines the
CFI query over hypercubes.**

*Argument.*
1. Let $\bar a=(a_1,\dots,a_k)$. For a coordinate $i$ let
   $P_i=\{j:(a_j)_i\neq(a_1)_i\}\subseteq\{2,\dots,k\}$.
2. Since $\mathrm{Aut}(Q_n)=\mathbb F_2^n\rtimes\mathrm{Sym}_n$,
   $(Q_n,\bar a)\cong(Q_{n'},\bar b)$ iff $n=n'$ and the functions
   $S\mapsto|\{i:P_i=S\}|$ agree. Proof: translate $a_1$ and $b_1$ to $0$; then a
   permutation of coordinates must carry the columns of $\bar a$ onto those of $\bar b$.
3. CPT computes this function.
   - The $n$ direction classes are the transitive closure of "opposite in a 4-cycle"
     (as in A-04 part 5).
   - $a_j$ and $a_1$ differ in direction $D$ iff they lie in different components of
     $Q_n$ minus the edges of $D$. This is a fixed point.
   - The counts use Card.
   - The function is a set of pairs (set of indices, ordinal), and the indices refer to
     positions in $\bar a$.
4. Lemma 14 then applies.

*Caveats.*
- I have not checked that the hypotheses of Lemma 63 hold for uncoloured hypercube CFI
  graphs. Its proof recovers the base graph through the sets $C_u$ of vertices of origin
  $u$. A-04 part 5 and the second audit of A-04 give first-order definitions of gadgets
  and pairs for $n\ge3$, derived.
- **Not checked either: the presentation of the CFI graphs.** Lichter and Schweitzer
  define them differently (p. 72):
  - one pair of edge vertices $u_{(u,v),0},u_{(u,v),1}$ for every *directed* base edge;
  - every gadget even ($\sum\bar a=0$);
  - the twist on the edges: $u_{(u,v),i}$ is joined to $u_{(v,u),j}$ iff
    $i+j=g(\{u,v\})$.

  Pago's convention (one pair per edge, the $e_0e_1$ edge, twist on vertex gadgets) and
  the E1 convention (one pair per edge, no $e^0e^1$ edge) are different presentations.
  Using Corollary 64 for either needs one of two further steps, neither named nor proved
  here:
  - that the CFI query in that presentation reduces to theirs by a CPT-interpretation
    (in both directions, or at least from it to theirs);
  - or that the proofs of Lemma 63 and Corollary 64 go through for that presentation.
- This is a result about CPT+WSC, a different logic. It says nothing about CPT.

## 3. The search

### 3.1 Places and terms

**P1. arXiv API** (metadata only; arXiv has no full-text search). 23 queries:
- `all:"choiceless polynomial time" AND all:hypercube`, and the same with `hypercubes`;
- `all:"Cai-Furer-Immerman" AND all:hypercube`;
- `abs:CFI AND abs:hypercube(s)`;
- `abs:choiceless` (all hits from 2021 on listed);
- `abs:"Cai-Furer-Immerman" OR abs:"Cai-Fürer-Immerman"`;
- `abs:"CFI graphs" OR …` (14 hits);
- `all:choiceless AND all:subcube(s)`;
- `all:"choiceless polynomial time" AND all:"dynamic programming"`;
- `all:choiceless AND all:torsor`;
- `all:choiceless AND all:decompositions`;
- `all:"Cai-Furer-Immerman" AND all:decompositions`;
- `abs:"super-symmetric"`;
- `ti:"subspace-invariant"`;
- `ti:"symmetric formulas" OR ti:"symmetric circuits"`;
- `abs:"symmetric" AND abs:"XOR" AND abs:circuits`;
- `abs:Tseitin AND abs:"hypercube"`;
- `abs:"hereditarily finite" AND abs:parity`;
- `abs:"Weisfeiler" AND abs:"hypercube" AND abs:CFI`;
- `abs:"symmetric circuits" AND abs:parity`.

**P2. Web search**, 9 queries. These include "Choiceless Polynomial Time CFI query
hypercubes open problem"; "choiceless polynomial time Cai-Fürer-Immerman unordered
hypercube algorithm subcubes symmetric construction"; "isomorphism-invariant algorithm
parity hypercube 'union over all' splits dimensions recursive symmetric hereditarily
finite sets CFI"; "symmetric polynomial-size representation parity of bits indexed by
hypercube vertices …"; "Tseitin formulas hypercube graph symmetric proof system …";
"Limitations of Choiceless Computation Pago dissertation … DOI".

**P3. Citing lists.** Semantic Scholar: 2401.07147, 2302.05426 and 2107.03778 (empty).

**P4. Reference lists.** 2401.07147, 2302.05426, ESSLLI lecture 5.

**P5. Local full text** of 41 PDFs (the 38 of the first run, plus the Liston deposit,
the OpenAI preprint and Rossman 1806.04831), and the text files of the deposit's zip.
Strings searched: "hypercube", "cube", "subcube", "sub-cube", "torsor", "tree-like",
"halv", "smooth", "path rank", "path-rank", "logarithmic rank", "hierarchical",
"polylogarithmic", "DRR-algorithm", "super-symmetric", "CFI quer".

**P6. Zenodo API** (added in this run), 11 queries:
- `"choiceless polynomial time" AND hypercube(s)`;
- `"Cai-Furer-Immerman" AND hypercube`;
- `CFI AND hypercube AND choiceless`;
- `choiceless AND subcube`;
- `choiceless AND "dynamic programming"`;
- `"choiceless polynomial time" AND decompositions`;
- `"choiceless polynomial time"` (4 hits, all by Liston);
- `"Cai-Fürer-Immerman"` (4 hits);
- `"CFI query" OR "CFI-query" OR "CFI graphs"` (5 hits);
- `Liston AND hypercube` (0).

**P7. OpenAlex** (added in this run). Search: "choiceless polynomial time hypercube" (9), "Cai-Furer-
Immerman hypercube" (23), "CFI query hypercubes choiceless" (3), "choiceless polynomial
time subcubes" (0), "choiceless polynomial time all decompositions parity" (20).
Full-text filter: `"choiceless" "subcube"` (0), `"CFI" "subcubes" "choiceless"` (0),
`"choiceless polynomial time" "hypercube"` (7).

**P8. DataCite** (added in this run). The dissertation DOI; `"choiceless polynomial time" AND
hypercube*` (5, all by Pago); `"Cai-Fürer-Immerman" AND hypercube*` (5, the same);
`choiceless AND subcube*` (0); `"choiceless polynomial time" AND decomposition*` (0).

**P9. Full text of three further sources** (added in the fourth run, §10.3): PSS TOCL
2018, Schalthöfer's dissertation, Pakusa's dissertation. Terms: hypercube, cube, subcube,
Q_n, n-dimensional, unordered, CFI, Cai, degree, logarithm, linear degree, logarithmic
degree, maximal degree, large degree, bounded degree, three-regular, cubic, open,
conjecture, symmetric, dynamic programming, decomposition, all decompositions, all
possible decompositions, "for some (all)", union over, treewidth, tree-width, torsor,
halv, parallel edges; German: Würfel, Hyperwürfel, ungeordnet, offen, Vermutung,
Zerlegung. Script and log: `checks/A-08_scout4_fulltext_search.py`, `.log`.

### 3.2 Hits not already in Section 2

- OpenAlex and DataCite return the items of Section 2 and items without CPT content on
  hypercubes. Examples: Ferrarotti et al. 2018; Atserias, Fijalkow 2023; Oberwolfach
  report 2025.
- None states (s1) or (s3).
- Not opened, by title: Laubner's thesis (doi 10.18452/16335). Schalthöfer's thesis (doi
  10.18154/rwth-2020-00549) was opened in the fourth run (§10).

## 4. Result per statement

- **(s1).** No source found after a search under: the P1 to P8 terms above for (s1),
  namely "choiceless polynomial time" with hypercube(s), Cai-Fürer-Immerman with
  hypercube, CFI with hypercube(s), and "CFI query" with choiceless. Places: arXiv
  metadata, web, Semantic Scholar citing lists, reference lists, local full text,
  Zenodo, OpenAlex (metadata and full text), DataCite; and (fourth run, P9) the full text
  of PSS TOCL 2018 and of the dissertations of Schalthöfer and Pakusa, under the P9 terms.
  - **Fourth run (§10.5, derived).** No theorem in these three sources covers unordered
    hypercubes. The large-degree theorem (PSS Theorem 6.1, Schalthöfer Theorem 5.15) needs
    a vertex of degree at least $|V|/k$ for a fixed $k$; $Q_n$ meets this for finitely
    many $n$ only. The preorder theorems (PSS and Schalthöfer Theorem 5.1; Pakusa Theorems
    5.12, 6.13) need a preorder in the input.
  - The Liston deposit (10.5281/zenodo.24048226, p. 33) mentions "a different result of
    the program (the CFI query over hypercubes)" without stating it. Its check script
    shows that a refereed record of that result existed by 7 Nov 2026 (2.8(a)). Its
    direction and logic are not stated.
  - For the stronger logic CPT+WSC: found in Lichter, Schweitzer, arXiv 2205.14003v3,
    Corollary 64, p. 74, which states that CPT+WSC defines the CFI query on every class
    of base graphs with CPT-distinguishable orbits. That hypercubes have this property is
    derived here (2.9), not in print as far as found. The transfer to the presentation of
    Pago or of E1 is not checked (2.9, Caveats).
  - **Scope.** The repository's own result (A-04) is claimed for the convention of E1
    only. It does not yet cover (s1) as the literature states it, for Pago's structures
    with the $e_0e_1$ edge (see the scope paragraph at the head of the note; A-10).
- **(s2).** Found in:
  - Dawar, Pago, SIGLOG News 11(2) 2024, doi 10.1145/3665453.3665459, printed p. 54,
    which states: "Whether it beats CPT as a whole is unknown so far." This is a
    statement that the question is **open**.
  - Pago, dissertation, doi 10.18154/RWTH-2023-08153:
    - p. 3: "the general unordered case remains open";
    - p. 113: "the status of the CFI-query is open";
    - p. 97: "we conjecture that the CFI-query on the structures $(H^S_n)$ is a
      particularly hard problem for CPT" (**conjecture of hardness for CPT**, no class
      restriction);
    - p. 25: "we conjecture that this is the case", that is, not definable by a
      **CFI-symmetric** algorithm.
  - Pago, arXiv 2401.07147 (CSL 2021), p. 6, which states the problem is "hard (and
    maybe even unsolvable) for CPT" (**belief**).
  - Pago, ESSLLI 2025 lecture 5, slide 25, which states: "It seems plausible that CPT
    cannot distinguish unordered CFI graphs, e.g. over n-dimensional hypercubes"
    (**belief**). Slide 19 lists "General unordered base graphs ?".
  - Pago, arXiv 2302.05426, Theorem 67 (p. 46) with pp. 2 and 59. These state a
    conditional circuit lower bound for super-symmetric and CFI-symmetric programs, which
    "come close" to non-definability for that class.
  - **Fourth run (§10.4): open in general, not stated for hypercubes.** These say that
    the CFI query over general or unordered base graphs is open; none names hypercubes.
    - PSS, TOCL 2018 (doi 10.1145/3154456), pp. 7:1 and 7:3; p. 7:26 names bounded degree
      and three-regular graphs as the benchmark.
    - Schalthöfer, dissertation (doi 10.18154/rwth-2020-00549), p. 83 ("the general case
      is still open") and p. 122.
    - Pakusa, dissertation (RWTH 2015, no DOI found), printed p. 160: open "when we start
      from unordered cubic graphs".
- **(s3), the device of two parity objects built over all decompositions.** Found in:
  - Pakusa, Schalthöfer, Selman, CSL 2016, doi 10.4230/LIPIcs.CSL.2016.19,
    Definition 4 (p. 19:8). It defines $\mu_M=\{\mu_{N,w}:N\in\mathcal M,\ N\uplus\{w\}=M\}$
    and $\tilde\mu_M$ alike, over all one-vertex decompositions.
  - The same paper, Section 6, p. 19:11. It states: "Since the choice of N and v does not
    affect the resulting sets, $\mu_M$ can be computed by simultaneously using all these
    decompositions of M."
  - (Fourth run.) The same device in the journal version, TOCL 2018, Definitions 5.4 and
    6.4 and p. 7:12; and in Schalthöfer's dissertation, Definitions 5.5, 5.11, 5.18 and
    p. 99 ("the unique result of all replacements with respect to any decomposition").
  - (Fourth run.) The two-point contraction alone, along a preorder: Pakusa's
    dissertation, hyperterm addition (printed p. 120) and Lemma 5.8 (printed p. 122);
    see §10.6 item 3.
- **(s3), the rest of the construction.** For the subcube index family, blocks of
  parallel edges with two point objects each, halving splits, and the equality join on
  the shared block: no source found after a search under: subcube(s), sub-cube,
  "dynamic programming" with choiceless, torsor, decompositions with choiceless or
  Cai-Fürer-Immerman, "union over all" splits, halving. Places: arXiv metadata, web,
  local full text (41 PDFs), Zenodo, OpenAlex (metadata and full text), DataCite; and
  (fourth run, P9) the full text of PSS TOCL 2018 and of the dissertations of Schalthöfer
  and Pakusa, under the terms subcube, cube, dynamic programming, all decompositions,
  "for some (all)", union over, torsor, halv, parallel edges, decomposition.
- **(s4).**
  - Found in: Rossman, arXiv 1806.04831v4 (LMCS 15(3:3) 2019), p. 3, §1, which states
    "a well-known recursive construction of depth d + 1 circuits for $\mathrm{parity}_n$"
    on "disjoint blocks of variables", and (abstract, p. 1) that these formulas are
    invariant under the even-weight flip subspace. The inputs are labelled; there is no
    symmetry of the index set. §2.3 was not read.
  - Found in: Dawar, Grädel, Kullmann, Pago, arXiv 2504.16820v1, Definition 14 and
    Appendix C.1 (pp. 22–23), which state polynomial-size IPS refutations of the CFI
    equations over 3-regular graphs, symmetric under the flip group $\Gamma$ only.
  - For a parity representation symmetric under all of $\mathrm{Aut}(Q_n)$, and for a
    CPT algorithm for the CFI query on an unordered family outside DRR 2008 and PSS
    2016: no source found. (Fourth run: the dissertations of Schalthöfer and Pakusa add
    no unordered family beyond PSS; Pakusa's printed p. 160 mentions complete graphs and
    graphs with bounded colours, §10.4(c).) The search was under these terms:
    - arXiv metadata (P1): `ti:"subspace-invariant"`; `ti:"symmetric formulas" OR
      ti:"symmetric circuits"`; `abs:"symmetric" AND abs:"XOR" AND abs:circuits`;
      `abs:Tseitin AND abs:"hypercube"`; `abs:"hereditarily finite" AND abs:parity`;
      `abs:"Weisfeiler" AND abs:"hypercube" AND abs:CFI`; `abs:"symmetric circuits" AND
      abs:parity`; `abs:"super-symmetric"`.
    - Web (P2): "symmetric polynomial-size representation parity of bits indexed by
      hypercube vertices invariant under hypercube automorphisms"; "Tseitin formulas
      hypercube graph symmetric proof system resolution symmetry rule lower bound".
    - Local full text (P5): "tree-like", "halv", "smooth", "super-symmetric".
    - OpenAlex (P7): "choiceless polynomial time all decompositions parity"; full-text
      filter `"choiceless polynomial time" "hypercube"`.

## 5. The nearest constructions, and how each differs from (s3)

### 1. Pakusa, Schalthöfer, Selman 2016: the nearest source for the device

**Read:** pp. 19:6–19:11, full text.

*The same.*
- Two parity objects are defined over all decompositions, with no decomposition chosen.
  PSS Definition 4: $\mu_M$ is the set of the objects $\mu_{N,w}$ over all
  $N\uplus\{w\}=M$, and each $\mu_{N,w}$ pairs the pair of objects of $N$ with the pair of the added vertex
  ($\{\langle\mu_N,\tau_w\rangle,\langle\tilde\mu_N,\tilde\tau_w\rangle\}$).
  - A-04's block point $\mathrm{pt}_{S,j}=\{x_i:i\in D(S)\}$, with
    $x_i=\{\{a,b\},\{\bar a,\bar b\}\}$, is this device, up to the difference stated
    next. Halves play the role of $(N,\{w\})$.
  - **A difference within the device: which object is which.**
    - In PSS the two objects are named by the input. The full graph contains all of
      $v^*$, the CFI graph only $v^*_T$ (p. 19:6). So $\tau_v$ (the neighbourhoods
      present) and $\tilde\tau_v$ (the rest) are told apart (Definition 2). By induction
      $\mu_M$ and $\tilde\mu_M$ are told apart too, and each $\mu_{N,w}$ is formed from
      known objects.
    - In A-04 the two block points are not named by the input: $e^0$ and $e^1$ are
      symmetric. A split-$i$ element is one of the two perfect matchings between the
      point 2-sets of the halves. Which split-$i$ element goes with which split-$i'$
      element is not given.
    - A-04 therefore needs a gluing step: it compares the split elements through the
      quarter blocks (A-04 part 3.2, "Choiceless construction") to group them into the
      two points. PSS has no such step and needs none.
    - The result per statement in §4 ((s3), "no source found" for the two point objects)
      is unaffected.
- Results that do not depend on the decomposition are computed through all
  decompositions at once (PSS p. 19:11). A-04's entry
  $\nu_C=\mathrm{TheUnique}\{\nu^{(i)}_C\}$ is this device, made explicit by TheUnique.
- The entry as the set of all combinations of the right parity.
  - PSS §6: $\mu_M$ is the set of sets of $\tau_v,\tilde\tau_v$ with an even number of
    $\tilde\tau_v$ (p. 19:11).
  - A-04 Lemma B: $\nu_C$ is the set of all tuples of block points of the right value.
- The proofs are by induction on the index set (PSS Lemma 10; A-04 Lemmas A and B).

*Different.*
- **Index family.**
  - PSS: the sets $M$ between consecutive unions of colour classes (Definition 3, which
    needs a preorder), or all subsets of $V$ (§6). Neither is closed under
    $\mathrm{Aut}(Q_n)$ with polynomial size.
  - A-04: the $3^n$ subcubes of $Q_n$, a family closed under $\mathrm{Aut}(Q_n)$.
- **Decomposition.**
  - PSS splits off one vertex, $M=N\uplus\{w\}$, an asymmetric split. It uses ordered
    pairs $\langle\mu_N,\tau_w\rangle$.
  - A-04 splits a subcube into two halves along a direction, a symmetric split. It uses
    unordered pairs.
- **What is combined.**
  - PSS combines vertex-gadget objects $\tau_v$ (neighbourhoods with a parity bit,
    Definition 2).
  - A-04's block points combine edge atoms $e^0,e^1$ of a block of parallel edges. Its
    entries combine one block point per outside direction. Its leaves are the gadget
    neighbourhoods $\tau^t_v$, as in DRR.
- **Cuts.**
  - PSS labels the edges of each cut $(N,\{v\})$ during the construction. The map
    $B_{v,N}$ is applied through all gadget vertices $v^X$ at once (Lemma 7, p. 19:9;
    Definition 8). The parity is read off a set over $\{0,1\}$ (Definition 12,
    Lemma 13, p. 19:10).
  - A-04 never labels. The boundary of a subcube stays over atoms, grouped into at most
    $n$ blocks with two point objects each. The halves of a split share one block, and
    the join is an equality test on its point. The read-out is $\nu_V\neq\emptyset$.
  - A-04 part 3.1, Proposition 3.1 (derived, audited as a statement about orbits)
    explains why the PSS labelling does not transfer to halving splits. A labelling of a
    halving cut of a $d$-subcube has orbit at least $2^{2^{d-1}-1}$.

*Can (s3) be obtained from the PSS theorems by a short argument? I see none (derived).*
- PSS Theorem 1 needs a preorder with classes of size at most $\log|V|$. For $Q_n$ no
  such preorder is CPT-definable (2401.07147, Corollary 3).
- PSS Theorem 15 needs maximal degree $\ge|V|/k$. $Q_n$ has degree $n=\log_2|V|$.
- PSS Definition 4 with the subcube family is not defined: subcubes are not closed under
  removing one vertex, and a halving cut has no single gadget that labels it.
- So the note of A-04 should cite PSS Definition 4 and p. 19:11 for the device. It should
  not present the scheme as an instance of a PSS theorem.

### 2. DRR 2008 (ordered base graphs)

One nested object is built along a linear order of the vertices, and read out by
substitution along that order (PSS p. 19:7 restates it; A-01). (s3) uses no order.

### 3. Pago, arXiv 2107.03778v1, Theorem 5.4, in a withdrawn preprint (2.2)

Recursion along a supplied or CPT-definable tree XOR circuit over the vertices. A
subcube recursion with one fixed split per node is such a tree, but it uses one split
per node, which (s3) avoids. The first audit sketches (derived, not audited, not checked
here) that such trees have orbit at least $n!/2^n$ under $\mathrm{Aut}(Q_n)$. Because
the preprint is withdrawn and its upper bound is not restated later, this is recorded
for completeness only.

### 4. Pago 2023, pp. 47–48: the halved-hypercube circuit

A fully symmetric XOR DAG in which inputs cancel. (s3) is also a DAG of orbit 1 under
$\mathrm{Sym}_n$, but its multi-path node is a set over all splits whose members agree,
not an XOR gate.
- The first audit of A-04 states that the block points of even dimension $d\ge2$ fail
  Definition 17(1) of 2302.05426, and fail condition 2 of Definition 3.7 of 2107.03778v1.
- I read both definitions (2.2, 2.3). I did not re-derive their application.

### 5. Flip-symmetric parity objects

Both are symmetric under flips only. (s3) is symmetric under flips and $\mathrm{Sym}_n$.
- Rossman 1806.04831: invariant formulas over labelled inputs, fixed disjoint blocks.
- Dawar, Grädel, Kullmann, Pago 2504.16820: IPS refutations symmetric under flips.

### 6. Proof systems with symmetry for Tseitin formulas over hypercubes or grids

- Schweitzer, Seebach 2021: no "cube" in the text.
- Gaevoy 2026 (MFCS 2026, LIPIcs 97): small symmetries, Tseitin formulas, no hypercube.
- No source found on Tseitin formulas over hypercubes in a symmetric proof system, after
  a search under `abs:Tseitin AND abs:"hypercube"` (arXiv) and "Tseitin formulas
  hypercube graph symmetric proof system resolution symmetry rule lower bound" (web).

### 7. Lichter, Schweitzer, Corollary 64

Not a construction of (s3)'s kind. It decides the query in the stronger logic CPT+WSC
by witnessed choice and canonisation. It applies to hypercubes if the derived argument of
2.9 is right, and if Lemma 63 and the change of presentation (2.9, Caveats) go through.

### 8. Schalthöfer, dissertation 2019 (fourth run)

The thesis form of the PSS device (Definitions 5.11, 5.18, p. 99). Differences from (s3)
as in item 1. Details: §10.6 item 1.

### 9. Pakusa, dissertation 2015, hyperterms (fourth run)

The same two-point contraction as A-04's split element, with ordered pairs, applied along
a linear preorder with a fixed bracketing. No union over splits, no gluing step, read-out
by substitution along the order. Details: §10.6 item 3.

## 6. What an expert should be asked, if the owner decides to ask one

Asked in this order.

1. **Convention, first.**
   - The repository's result is claimed for the convention of `STATE.md` E1 only:
     uncoloured, the bare graph, no edge between $e^0$ and $e^1$, $n\ge3$.
   - The open question in the literature is posed for Pago's structures $(H^S_n)$, which
     have the $e_0e_1$ edge (dissertation p. 90; 2302.05426 p. 8).
   - Does the expert regard the two conventions as giving the same problem for CPT? If
     so, by what reduction, and does it work over unordered hypercubes without counting?
   - If not, which convention does the expert mean when stating the question open?
   - (A separate issue, A-10, treats the other convention in this repository.)
   - (Fourth run, §10.7.) PSS 2018 and Schalthöfer 2019 state their results and their
     open problem in the convention of E1, without the edge.
2. **Correctness.**
   - Is the program of A-04 part 3.2 correct in the convention of E1?
   - Does it run within the step and object bounds of CPT without counting, including
     the preprocessing of part 5 on the uncoloured CFI graph?
3. **Consistency with lower bounds.** Is there a known lower bound that it would
   contradict?
   - For example 2302.05426, Theorems 67 and 68.
   - Or the support lower bound of DRR 2008, as used in dissertation Theorem 6.2.7.
4. **Known or not.** Is this program, or a CPT algorithm for the CFI query over unordered
   hypercubes in either convention, known to the expert, in print or not?
   - A Zenodo deposit of November 2026 (Liston, doi 10.5281/zenodo.24048226, p. 33 and
     its check script) refers to "a different result of the program (the CFI query over
     hypercubes)". It had a "Hypercube referee" report by 7 Nov 2026, but the result is
     not public and its direction is not stated.
   - Does the expert know that result?
5. **The PSS device.**
   - Is the use of the set over all decompositions (PSS 2016, Definition 4 and p. 19:11)
     with subcubes, unlabelled edge blocks and an equality join a known variant?
   - Is it covered by an argument the expert knows?
6. **The withdrawn preprint.** arXiv 2107.03778 was withdrawn on 8 Feb 2023, with the
   comment "replaced with a substantially improved and augmented version". Is its
   tree-circuit upper bound (v1, Theorem 5.4) still held to be correct? Where, if
   anywhere, is it stated now?
7. **Class membership.**
   - Is the A-04 program CFI-symmetric in the sense of dissertation Definition 8.2.4,
     given its "necessary" clause?
   - If it is not, does it bear on the speculation of dissertation p. 149?
   - Does it have the symmetric basis property of 2302.05426, Theorems 32 and 33?
8. **CPT+WSC.** Do hypercubes satisfy the hypothesis of Lichter, Schweitzer,
   Corollary 64? Does it carry over to the presentation used (see 2.9)? If both, CPT+WSC
   already defines the query.

**Authors of the cited sources, by their relation to the question.**
- Wrote on the CFI query over hypercubes itself:
  - Benedikt Pago: 2401.07147, 2302.05426, the withdrawn 2107.03778, the dissertation,
    ESSLLI 2025.
  - Anuj Dawar: SIGLOG 2024, with Pago.
- Credited with proposing hypercubes as a hard example: Wied Pakusa (dissertation p. 29).
- Mentions an unreleased result on it: Matthew Liston, the Zenodo deposit.
- Wrote on the device or on the methods, not on hypercubes (no "cube" in their cited
  works):
  - Wied Pakusa, Svenja Schalthöfer, Erkal Selman: PSS 2016 and TOCL 2018; the
    dissertations of Schalthöfer (2019) and Pakusa (2015). No "cube" in any of them
    (§10.3).
  - Anuj Dawar, David Richerby, Benjamin Rossman: DRR 2008.
  - Moritz Lichter, Pascal Schweitzer: CPT+WSC, Corollary 64.

Any contact is the owner's decision.

## 7. Not opened, or not verified

**Opened in the fourth run (§10).** Pakusa's thesis (RWTH 2015; no DOI found);
Schalthöfer's thesis (doi 10.18154/rwth-2020-00549), whose Chapter 5 does contain the PSS
results and the device of 5.1; PSS, TOCL 2018 (doi 10.1145/3154456). All three were
supplied by the owner.

**Not opened.**
- Lichter's thesis, TU Darmstadt 2023, doi 10.26083/tuprints-00024244: not attempted.
- Laubner's thesis, doi 10.18452/16335: not attempted.
- Dahan, dissertation 2025, and Liston, Zenodo 10.5281/zenodo.24024480: seen in an
  OpenAlex listing only (§10.8).
- Grädel, Grohe 2015 (doi 10.1007/978-3-319-23534-9_11): not attempted.
- The journal version of Lichter, Schweitzer (doi 10.1145/3648104): not attempted.
- The "Hypercube referee" record cited by the Liston deposit: not in the deposit.

**Not used.** Google Scholar and dblp.

**Not verified.**
- The derived argument of 2.9 (hypercubes and CPT-distinguishable orbits). Also not
  checked: that Lemma 63 applies to uncoloured hypercube CFI graphs, and that the
  presentation of Lichter and Schweitzer (directed edge pairs, twist on edges) transfers
  to Pago's or to E1.
- The "no short argument from PSS" in 5.1 is my reading, not audited.
- The first audit's orbit remark on subcube trees.
- That the RWTH record 964180 serves the same file as `logic.rwth-aachen.de/pub/pago/diss.pdf`.
- (Fourth run.) The answer of §10.5 and the comparisons of §10.6 are derived, not
  audited. That the RWTH records 780280 and RWTH-2016-00839 serve the copies used.
  Pago's Corollary 3, used in §10.5 item 2, was not re-read in that run.

## 8. Changes after the first audit

- **D1.** 2107.03778 recorded as withdrawn (8 Feb 2023, stated comment "replaced with a
  substantially improved and augmented version"). It is removed as nearest source and as
  a positive result. What survives in 2302.05426 and the dissertation is given with pages
  (2.2).
- **D2.** Dissertation p. 97 conjecture of hardness for CPT, without class restriction,
  added beside the p. 25 conjecture for CFI-symmetric algorithms. Pp. 28 and 113 added.
  2.4 and 4 (s2) restated.
- **D3.** PSS 2016 Definition 4 (p. 19:8) and §6 p. 19:11 read in full text. They are
  listed as "found in" for the device of (s3), with an exact comparison (5.1) and the
  question of a short derivation.
- **D4.** Dissertation identifier: doi 10.18154/RWTH-2023-08153, resolved through
  DataCite.
- **D5.** SIGLOG pages corrected: "only technique known so far" on printed p. 55;
  Section 7 on printed p. 56. The read depth now covers printed pp. 52–56.
- **D6.** 2107.03778 p. 12 hypercube remark added. Definition 3.7 now states its first
  clause.
- **D7.** The word "new" removed from the expert questions. Every "no source found" now
  names its terms and places.
- **D8.** Expert questions redrafted: correctness first, then lower bounds, then known
  or not, the PSS device, the withdrawal, class membership, CPT+WSC.
- **D9.** Rossman 1806.04831 now read on pp. 1 and 3 in full text, and quoted from p. 3.
  §2.3 is still unread.
- **D10.** Zenodo, OpenAlex (metadata and full text) and DataCite searched. The Liston
  deposit and the OpenAI preprint were read and reported (2.8). The theses of Lichter and
  Schalthöfer are named with DOIs as not opened.

## 9. Changes after the second audit

- **D11.** 2.8(a) now quotes the script's first docstring line ("spot checks of the two
  referee repairs (7 Nov)") and the rerun (`RERUN_LOG.txt` lines 651–657;
  `referees_0711_rerun_out.txt`, byte-identical).
  - It states what the deposit shows: a written record existed, and a "Hypercube
    referee" report with a Section 8.2 and a repair existed by 7 Nov 2026. The deposit
    names no referee for this record; its only description of the program's referees is
    AI models (p. 1).
  - It states what the deposit still does not say: the result, its direction, its logic,
    whether it is proved, the verdict, and the release.
  - The sentence "does not say whether the result is done or planned" is removed.
- **D12.** Remark 2.4 (3) placed on PDF p. 13. It is marked as concerning 3-regular
  ("cubic") base graphs, not hypercubes.
- **D13.** 5.1: the difference within the device is added. PSS's two objects are named
  by the input; A-04's block points are not, so A-04 needs the gluing step through
  quarter blocks, which PSS lacks.
- **D14.** 2.7: the remark that p. 19:10 has an empty text layer is withdrawn.
- **D15.** 2.9 Caveats: the second unchecked step is named, the change of presentation.
  Lichter and Schweitzer use directed edge pairs, even gadgets and a twist on edges.
  Repeated in §4 (s1), §5 item 7, §6 Q8 and §7.
- **D16.** §4 (s4): the terms and places are now listed.
- **D17.**
  - §6 Q4 now asks about the deposit's hypercube result.
  - The author list is now headed "Authors of the cited sources, by their relation to
    the question", and split by whether the cited work treats hypercubes.
- **D18** (chair's ruling).
  - The head of the note states the scope: the A-04 result is claimed for the convention
    of E1 only (no $e^0e^1$ edge).
  - The literature's question is for Pago's structures with the $e_0e_1$ edge
    (dissertation p. 90; 2302.05426 p. 8).
  - (s1) is kept as the literature's statement, with a note that the repository's result
    does not yet cover it (§1, §4 (s1)).
  - The convention is the first question for an expert (§6 Q1), and A-10 is named.

## 10. Fourth run, 7 Dec 2026: the two dissertations and the journal version of PSS

The owner supplied the three files of 10.1. **Status.** Sourced for what the sources
say, with the read depth of 10.2. The answer of 10.5 and the comparisons of 10.6 are
**derived** (argued here, not audited).

**Method.** Text was extracted page by page with Ghostscript (`txtwrite`). The term
search is a script with its log: `checks/A-08_scout4_fulltext_search.py` and
`checks/A-08_scout4_fulltext_search.log`. Rerun:
`python3 -I checks/A-08_scout4_fulltext_search.py <sources/pdf> <empty scratch folder>`.
Every passage used below was then read in context.

### 10.1 Identifiers and copies

- **PSS, journal version.** doi 10.1145/3154456, resolved through Crossref on 7 Dec 2026:
  - title "Definability of Cai-Fürer-Immerman Problems in Choiceless Polynomial Time";
  - authors Pakusa, Schalthöfer, Selman; issued 9 Feb 2018; ACM TOCL 19(2);
  - the PDF says Article 7, 27 pages. Printed page 7:$N$ is PDF page $N$.
  - Copy: `sources/pdf/Pakusa-Schalthoefer-Selman-2018-definability-CFI-CPT-TOCL19-published-ACM.pdf`.
- **Schalthöfer, dissertation.** doi 10.18154/rwth-2020-00549, resolved through DataCite
  on 7 Dec 2026:
  - title "Choiceless computation and logic" (translated title "Auswahlfreie
    Berechnungsmodelle und Logik"); creator Schalthöfer, Svenja; type Dissertation;
  - publicationYear 2020, issued 2019, available 24 Jan 2019; landing page
    `publications.rwth-aachen.de/record/780280`.
  - Title page of the copy: the same title and author; referees Grädel and Dawar; oral
    examination 24 Jan 2019. 182 PDF pages; printed page = PDF page.
  - Copy: `sources/pdf/Schalthoefer-2019-PhD-thesis-choiceless-computation-and-logic-RWTH-780280.pdf`.
- **Pakusa, dissertation.** No DOI found.
  - DataCite has no record under the title, and returns 404 for 10.18154/RWTH-2016-00839.
  - OpenAlex lists the work without a DOI, with the RWTH id "RWTH-2016-00839" and the
    year 2015.
  - Title page: Wied Pakusa, "Linear Equation Systems and the Search for a Logical
    Characterisation of Polynomial Time", RWTH Aachen; referees Grädel, Otto, Dawar; oral
    examination 7 Dec 2015. Schalthöfer's bibliography ([50], p. 181) cites it with the
    year 2016.
  - 181 PDF pages; printed page = PDF page − 8. Pages are printed below unless "PDF" is
    said.
  - Copy: `sources/pdf/Pakusa-2015-PhD-thesis-linear-equation-systems-RWTH-Pakusa16.pdf`.
- Not checked: that the RWTH records serve the same files as the copies used.

### 10.2 Read depth

- **PSS, journal.** Pp. 7:1–7:14 and 7:24–7:26 in full text. Pp. 7:15–7:23 (the proofs of
  Section 7) searched by term only. The conference version (CSL 2016) was re-opened only
  to match the numbering (10.4(a)).
- **Schalthöfer.**
  - Full text: pp. 3, 5, 7–10, 13–16, 29, 34–39, 83–104, 121–123.
  - In the context of the matches: pp. 12, 32, 73–74, 176.
  - Searched by term only: pp. 105–120 (proof of the tuple lower bound) and Chapters 3, 4
    and 6.
  - Pp. 93, 94, 99 and 100 contain invalid UTF-8 in the extraction; they were read after
    cleaning. PDF pp. 2, 4, 6, 18, 82, 124 have no text layer; rendered, they are blank.
- **Pakusa.**
  - Full text: PDF pp. 1, 3, 5, 7–8 (title, abstracts, contents); printed pp. 1–2, 14–18,
    99–100, 113–128, 133–140, 143–145, 158–163.
  - In the context of the matches: printed pp. 8–13.
  - Searched by term only: the rest.
  - Printed p. 100 (PDF 108) has no text layer. It was read as a rendered image: Figure
    4.3 and the isomorphisms of $\mathrm{CFI}_q$ structures; no hypercube. PDF pp. 2, 4, 6,
    28, 76, 172, 174 have no text layer; rendered, they are blank.

### 10.3 Terms searched

In every page of all three sources, ignoring whitespace, case and ligatures (log above):
hypercube, cube, subcube, Q_n, n-dimensional, unordered, CFI, Cai, degree, logarithm,
linear degree, logarithmic degree, maximal degree, large degree, bounded degree,
three-regular, cubic, open, conjecture, symmetric, dynamic programming, decomposition,
all decompositions, all possible decompositions, "for some (all)", union over, treewidth,
tree-width, torsor, halv, parallel edges; German: Würfel, Hyperwürfel, ungeordnet,
offen, Vermutung, Zerlegung.

- **No hit in any of the three:** hypercube, cube, subcube, Q_n, n-dimensional, linear
  degree, logarithmic degree, dynamic programming, halv, parallel edges, union over,
  Würfel, Hyperwürfel, ungeordnet, Zerlegung.
- Only the abstracts ("Zusammenfassung") are in German. "offen" and "Vermutung" occur only
  there, on general questions.
- "cubic" occurs once, in Pakusa, printed p. 160 (10.4(c)). "torsor" has two false hits in
  Pakusa ("operators or", joined by the removal of spaces). Other false hits of this kind
  exist ("cfi" inside "specific"). They cannot hide a hit, so the zero counts stand.
- "treewidth" and "tree-width" occur only in passages on fixed-point logic with counting
  (Schalthöfer p. 10; Pakusa printed pp. 8, 144), not on the CFI query.

### 10.4 What each source proves about the CFI query

#### (a) Pakusa, Schalthöfer, Selman, TOCL 2018

**Convention** (§3, p. 7:6).
- The base graph $G=(V,E)$ is connected. The full graph has a vertex gadget
  $\{v^X:X\subseteq E(v)\}$ for each $v$, and an edge gadget $\{e^0,e^1\}$ for each $e$.
  $v^X$ is joined to $e^1$ for $e\in X$ and to $e^0$ for the other $e\in E(v)$.
- $G^T$ is the induced subgraph on all edge vertices and, at each $v$, the $v^X$ with
  $|X|$ odd if $v\in T$ and even otherwise.
- No edge joins $e^0$ and $e^1$. There are no colours unless $G$ is preordered; then the
  preorder induces an order on the CFI graph (p. 7:7).
- This is the convention of E1 (`STATE.md`). A-10 §1.5 already records this for PSS 2018.
- Logic: CPT with Card, unless stated otherwise (p. 7:5).

**Theorems.**
- **Theorem 5.1** (p. 7:8). Base graphs: connected, with a total preorder in the input,
  every colour class of size at most $\log|V|$. Then CPT defines the CFI query over this
  class.
- **Theorem 6.1** (p. 7:11; read also in the rendered page). Fix $k\in\mathbb N$. Base
  graphs: $G=(V,E)$, no order, with maximal degree at least $|V|/k$. Then CPT defines the
  CFI query over these graphs, with sets of a constant rank that does not depend on $k$.
  - Lemma 6.8 (p. 7:13): if $G$ has a vertex of degree at least $|V|/k$, the final object
    $\nu^T_V$ can be built in CPT from the input $G^T$.
  - Its proof: the gadget of that vertex has $2^{|V|/k-1}$ elements, so all $2^{|V|}$
    subsets of $V$ are polynomially many in $|G^T|$. P. 7:4 and p. 7:12 explain the method
    the same way.
- **Theorem 7.25** (p. 7:25). A CPT program that activates only strongly supported sets
  cannot decide the CFI query over ordered complete graphs. Corollary 7.26: PIL without
  congruences cannot define the CFI query over complete graphs.
- **Numbering against CSL 2016.** CSL Theorem 1, Lemma 7, Corollary 11, Theorem 15,
  Lemmas 16 and 17, Theorem 23 and Corollary 24 are TOCL Theorem 5.1, Lemma 5.7,
  Corollary 5.11, Theorem 6.1, Lemmas 6.7 and 6.8, Theorem 7.25 and Corollary 7.26.
  - The statements of Theorems 1/5.1 and 15/6.1 agree in content.
  - CSL Theorem 23 says "over complete graphs" and fixes the bound $n^q$; TOCL Theorem 7.25
    says "over ordered complete graphs".

**Open problems.**
- Abstract (p. 7:1): "definability of the CFI-query over general graphs remains open".
- P. 7:3: it is open whether CPT expresses the CFI problem over general graphs. Also open
  there: isomorphism of graphs of bounded degree, and linear systems over finite fields.
- Conclusion (p. 7:26): a CPT procedure for arbitrary graphs "remains desirable". Since
  graphs with vertices of linear degree are covered, graphs of bounded degree,
  "especially the possibly simpler case of three-regular graphs", are named as the
  benchmark.

**Hypercubes, logarithmic degree.** No occurrence.

#### (b) Schalthöfer, dissertation, 2019

Chapter 5 is the thesis version of PSS. P. 16 says its results "were published in
[51, 52]", the CSL and the TOCL papers.

**Convention** (§5.1, p. 85). The same as PSS: "the version of the construction given in
[23, 49]" (DRR 2008; Otto's book). No $e^0e^1$ edge. A preorder on $G$ induces a preorder
on the CFI graph (p. 86).

**Theorems.**
- **Theorem 5.1** (p. 90; read also in the rendered page). Fix $c\in\mathbb N$. Base
  graphs: connected and $f$-bounded with $f\colon|G|\mapsto c\log|\mathbf G|$, where
  $\mathbf G$ is the CFI graph over $G$. Then CPT defines the CFI query over this class.
  - "$f$-bounded" presupposes a total preorder in the input (p. 29: a preordered structure
    is $f$-bounded if every colour class is of size $f(|A|)$).
  - It differs from PSS Theorem 5.1 only in the bound: $c\log$ of the size of the CFI
    graph, instead of $\log|V|$.
- **Theorem 5.15** (p. 98) is PSS Theorem 6.1: maximal degree at least $|V|/k$, constant
  rank not depending on $k$. Lemma 5.23 (p. 100): for every $k$ a CPT term builds the final
  object over every CFI graph whose base graph has a vertex of degree at least $|V|/k$.
- **Informal forms of the same hypothesis.**
  - P. 15: "whenever the CFI graphs are sufficiently large compared to the underlying
    graphs, CPT can define the CFI query using only sets of bounded rank".
  - P. 84: "this is possible for any class of underlying graphs where at least one vertex
    of sufficiently large degree is present".
  - The formal statement of both is Theorem 5.15.
- **Corollary 5.24** (p. 101). CPT captures PTIME on the class of CFI graphs over complete
  graphs.
- **Theorem 5.51** (p. 121) is PSS Theorem 7.25.

**Open problems.**
- P. 83: CFI-definability in CPT is known for some instances, "whereas the general case is
  still open".
- Conclusion, p. 122: "it is not obvious how—and if—these techniques can be extended to
  prove expressibility of the CFI query over more general classes of graphs".
- P. 176 (Chapter 6): the CFI query over ordered, and then general, graphs in CLogspace,
  as a natural question.

**Hypercubes, logarithmic degree.** No occurrence.

#### (c) Pakusa, dissertation, 2015

**Convention.** The thesis defines generalised CFI structures $\mathrm{CFI}_q(G,\vec d)$
(§4.4.2, printed p. 99).
- $G$ is ordered and connected. There is one class of $q$ copies per *directed* edge.
- A cycle relation $C$ on each class; for $q=2$ it joins the two copies.
- An inverse relation $I$ between the classes of $(v,w)$ and $(w,v)$; a gadget relation
  $R$ from equation nodes; a linear preorder $\preceq$ in the vocabulary.
- For $q=2$ this is said to give the original CFI graphs (printed p. 138).
- It is neither the convention of E1 nor Pago's.

**Theorems.**
- **Theorem 5.12** (printed p. 126). CPT defines the solvability of cyclic linear equation
  systems (CES).
  - Definition 5.1 (printed p. 115): a CES has a linear preorder on its variables, and each
    class of equivalent variables has a cyclic constraint.
  - The CFI isomorphism problem "can be rephrased" as a CES over $\mathbb Z_2$ (printed
    p. 113).
  - Printed p. 134: preordered systems with classes of size 2 (no cyclic constraint)
    already contain "the linear equation systems for CFI-graphs".
- **Theorem 6.13** (printed p. 158). CPT captures PTIME on structures with Abelian colours.
  - Definition 6.1 (printed p. 137): a linear preorder on the universe, and on each colour
    class an ordered Abelian group acting transitively.
  - $\mathrm{CFI}_q(G,\vec d)$ over ordered connected $G$ are such structures (printed
    pp. 138–139).
  - Corollary 6.14: CPT captures PTIME on every class with 2-bounded colours.
  - Theorem 6.8 (printed p. 145): $f$-bounded colours with $f(n)!\in O(n^c)$, and an Abelian
    automorphism group on each colour class, give Abelian colours.

**Open problems.**
- Printed p. 160 (§6.3): "we strongly made use of the fact that the underlying graph was
  ordered. Actually it is open whether the CFI-query can be defined in Choiceless
  Polynomial Time also when we start from unordered cubic graphs".
- The same paragraph says that the CFI problem is CPT-definable over some classes, "like
  complete graphs or graphs with bounded colours".
- Printed p. 13 states without qualification that CPT expresses the CFI query, citing DRR.
  Printed p. 160 gives the qualification.

**Hypercubes, logarithmic degree.** No occurrence.

### 10.5 Does a theorem in these sources cover the unordered hypercubes? No (derived)

$Q_n$ has $|V|=2^n$ vertices, all of degree $n$. Its CFI graph (convention of E1 and PSS)
has $2^n\cdot2^{n-1}+2\cdot n2^{n-1}=2^{2n-1}+n2^n$ vertices.

1. **Large degree** (PSS Theorem 6.1; Schalthöfer Theorem 5.15 and Lemma 5.23).
   - $Q_n$ has a vertex of degree at least $|V|/k$ iff $n\ge2^n/k$, that is $2^n\le kn$.
     For each fixed $k$ this holds for finitely many $n$ only. So the family $\{Q_n\}$ lies
     in none of these classes. Schalthöfer's Lemma 5.23 gives one CPT term for each $k$,
     not one term for all $k$.
   - The method fails too. It activates all $2^{|V|}=2^{2^n}$ subsets of $V$. The input has
     about $2^{2n-1}$ vertices, and $2^{2^n}$ is not bounded by a polynomial in $2^{2n}$.
   - The informal sentences of Schalthöfer pp. 15 and 84 are made precise by Theorem 5.15
     and add nothing.
2. **Preorder with small classes** (PSS Theorem 5.1; Schalthöfer Theorem 5.1).
   - Both need a total preorder in the input, with classes of size at most $\log|V|=n$, or
     at most $c\log|\mathbf G|=O(n)$.
   - The unordered hypercube carries no preorder. Given one with classes of size $O(n)$,
     Theorem 5.1 would apply; that is a different input.
   - CPT cannot produce such a preorder: by Pago 2401.07147, Corollary 3 (§2.1; not re-read
     in this run), no CPT program computes one on every hypercube.
3. **Abelian and bounded colours, CES** (Pakusa Theorems 5.12, 6.8, 6.13, Corollary 6.14).
   All need a linear preorder in the input, and their CFI structures are over ordered base
   graphs. Unordered hypercube CFI graphs are not in these classes. For Corollary 6.14 and
   Theorem 6.8 the class sizes fail as well, even with an order on the base graph: the
   induced preorder has each gadget, of $2^{n-1}$ vertices, as a class, and
   $(2^{n-1})!$ is not polynomial in the size.
4. **Complete graphs** (Schalthöfer Corollary 5.24; the lower bound PSS Theorem 7.25): not
   hypercubes.

**Answer.** No theorem in the three sources covers the CFI query over unordered
hypercubes, in any convention. None mentions hypercubes. Their statements of open problems
concern the general unordered case. They name graphs of bounded degree, three-regular
graphs (PSS) and unordered cubic graphs (Pakusa) as the next cases. Logarithmic degree is
not named.

### 10.6 Constructions compared with (s3)

1. **Schalthöfer, the thesis form of the PSS device.**
   - Definition 5.11 (p. 95): $\lambda_W$ is the set of the results over all decompositions
     $W=U\uplus\{v\}$ and all gadget vertices $v^X$. Each result labels the cut through
     $v^X$ (the map $L^{\mathrm{cut}}$, Definition 5.10, p. 94).
   - Definition 5.18 and p. 99, for all subsets: the result is the same for every
     decomposition, and "$\mu_W$ can be defined as the unique result of all replacements
     with respect to any decomposition". This is the device that A-04 makes explicit with
     TheUnique.
   - Differences, as in 5.1: one-vertex splits; the index family is all subsets of $V$
     (polynomial only under the large-degree hypothesis) or the sets consistent with the
     preorder; the cut is labelled through gadget vertices; the two objects are named by
     the input ($\tau_v$ against $\tilde\tau_v$, Definition 5.2). No subcubes, no block
     points, no equality join.
2. **PSS, journal.** Definitions 5.4, 5.8, 6.2, 6.4 and p. 7:12 ("Since the choice of N and
   v does not affect the resulting sets, $\mu_M$ can be computed by simultaneously using
   all these decompositions of M") are the journal forms of the conference passages
   compared in 5.1. Nothing beyond 5.1.
3. **Pakusa, hyperterms** (§5.2, printed pp. 118–125).
   - Addition: $Q\oplus_zR=\{\langle Q^{+z_1},R^{+z_2}\rangle:z_1+z_2=z\}$ (printed p. 120).
     For $d=2$, $z=0$ it is $\{\langle Q,R\rangle,\langle Q^{+1},R^{+1}\rangle\}$. This is
     the same two-point contraction as A-04's split element
     $x_i=\{\{a,b\},\{\bar a,\bar b\}\}$, except for ordered pairs.
   - Lemma 5.8 (printed p. 122): the orbit of a hyperterm under the shift group lies in its
     $d$ shifts. For $d=2$ these are two objects, as in A-04 Lemma A.
   - **Order.** $\oplus$ is not associative and is applied left to right (printed p. 120).
     Linear terms are translated block by block along the preorder (printed pp. 127–128).
     A-04 forms a block point as a union over all split directions, with unordered pairs
     and no order.
   - **Gluing.** Each hyperterm is built along one bracketing, fixed by the preorder, so
     nothing is compared across bracketings. A-04 builds the split elements for every
     direction and needs the gluing step through quarter blocks.
   - **Read-out.** Pakusa evaluates a constant hyperterm by substituting values block by
     block along the preorder (Lemma 5.11, printed p. 125), and solves hyperequations by
     Gaussian elimination along the order (§5.3). A-04 joins by an equality test on the
     shared block and reads off $\nu_V\neq\emptyset$.
   - **Index family.** Classes of a preordered set of variables; no cube structure.
4. **Not found in the three sources:** an index family of subcubes; blocks of parallel
   edges; two unlabelled point objects per block built as a union over all split
   directions; a join by an equality test. No source found after the full-text search of
   10.3.

### 10.7 Bearing on the scope paragraph (for the chair)

- PSS (journal §3, p. 7:6) and Schalthöfer (§5.1, p. 85) use the convention of E1: no
  $e^0e^1$ edge, uncoloured over unordered bases. Their theorem for unordered base graphs
  (6.1; 5.15) and their open-problem statements (p. 7:1, p. 7:3; p. 83) are for this
  convention.
- Pakusa's open-problem statement (printed p. 160) fixes no presentation. His own CFI
  structures are a third presentation (10.4(c)).
- The hypercube question is posed only by Pago and by Dawar and Pago (§2), for Pago's
  convention.
- So the head sentence "The literature's convention is the other one" holds for the
  hypercube question. It does not hold for the CFI literature as a whole. The ruling D18 is
  not changed here.

### 10.8 Seen in a search result, not opened

Both turned up in an OpenAlex title search for Pakusa's thesis. Neither identifier was
resolved, and neither was opened.
- A. Dahan, "The role of permutation groups in the search for a logic for polynomial time",
  2025, doi 10.70675/6580621fzc058z4510z92bfz47a9c1acb1bd (as listed by OpenAlex).
- M. Liston, Zenodo, doi 10.5281/zenodo.24024480, "Choiceless polynomial time with
  counting and finite-field linear algebra does not capture polynomial …" (title truncated
  in the listing). A different record from the deposit of 2.8(a)
  (10.5281/zenodo.24048226).

### 10.9 Changes made in this run

- **D19.** §10 added.
- **D20.** The head of the note, 2.7, 3.1 (P9), 3.2, §4, §5 (items 8 and 9), §6 Q1 and §7
  updated to point to §10.
